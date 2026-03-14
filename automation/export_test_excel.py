"""
Export test TXT files to Excel format for TPD / mirror review.
Includes: line number, legacy function, parameters, OTM equivalent, global variables, notes.

Usage:
    python automation/export_test_excel.py 108 109
    python automation/export_test_excel.py 108 109 -o output.xlsx
"""

import sys
import os
import re
import json
import argparse
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.dirname(SCRIPT_DIR)
TXT_DIR = os.path.join(REPO_ROOT, "TXT_OUTPUT")
NAMES_FILE = os.path.join(SCRIPT_DIR, "all_sequence_names_en.json")
FUNC_MAP_FILE = os.path.join(SCRIPT_DIR, "function_mapping.json")
TOL_MAP_FILE = os.path.join(SCRIPT_DIR, "tolerance_mapping.json")

# Known global variables used across tests
KNOWN_GLOBALS = {
    "RG-1", "RG-2", "MEASURED", "CICKLE-FL",
    "MEASURE-1", "MEASURE-2", "MEASURE-3", "MEASURE-4", "MEASURE-5",
    "MEASURE-6", "MEASURE-7", "MEASURE-8", "MEASURE-9", "MEASURE-10",
    "MEASURE-21", "MEASURE-22", "MEASURE-23", "MEASURE-24", "MEASURE-25",
    "MEASURE-26", "MEASURE-27", "MEASURE-28", "MEASURE-29", "MEASURE-30",
}

# OTM equivalents for legacy flow functions
OTM_EQUIVALENTS = {
    "test": "OTM Test Header",
    "idr": "SystemFunctions.idr (DLL)",
    "IdrClrFlg": "SystemFunctions.IdrClrFlg (DLL)",
    "screen": "OTM Screen config",
    "remark": "Comment",
    "delay": "SystemSteps.Wait()",
    "set": "OTM SetVariable",
    "label": "OTM Label",
    "case": "OTM Condition/Branch",
    "call": "OTM Call Subroutine",
    "return": "OTM Return",
    "test_end": "OTM Test End",
    "tst": "OTM Criteria Check",
    "calculate": {
        "minus": "Math.Sub(A, B) → Result",
        "plus": "Math.Add(A, B) → Result",
        "multiply": "Math.Mul(A, B) → Result",
        "divide": "Math.Div(A, B) → Result",
    },
    "comp_param": "Criteria on previous step (VarMins/VarMaxs)",
    "CON": "YavFunctions.CON (DLL)",
    "DISCON": "YavFunctions.DISCON (DLL)",
    "CON_AO_AC": "AnalogOutputFunctions.CON_AO_AC (DLL)",
    "CON_AO_DC": "AnalogOutputFunctions.CON_AO_DC (DLL)",
    "DCON_AO_DC": "AnalogOutputFunctions.DCON_AO_DC (DLL)",
    "DMM_SETUP": "DmmFunctions.DMM_SETUP (DLL)",
    "DMM_READ": "DmmFunctions.DMM_READ (DLL) → RetVal",
    "TST_YAHAB": "YahabFunctions.TST_YAHAB (DLL)",
}


def parse_txt_line(line):
    """Parse a pipe-delimited TXT line into function + params."""
    parts = [p.strip() for p in line.split("|")]
    # Remove empty trailing parts
    while parts and parts[-1] == "":
        parts.pop()
    func = parts[0] if parts else ""
    params = parts[1:] if len(parts) > 1 else []
    # Pad to 5 params
    while len(params) < 5:
        params.append("")
    return func, params[:5]


def find_globals_in_params(params):
    """Find global variable names referenced in parameters."""
    found = []
    for p in params:
        p = p.strip()
        if p in KNOWN_GLOBALS:
            found.append(p)
    return found


def get_otm_equivalent(func, params):
    """Get OTM equivalent description for a legacy function."""
    if func in OTM_EQUIVALENTS:
        equiv = OTM_EQUIVALENTS[func]
        if isinstance(equiv, dict):
            # calculate with sub-operations
            op = params[0].lower() if params else ""
            return equiv.get(op, f"Math.{op.capitalize()}()")
        return equiv
    return f"{func} (DLL)"


def get_notes(func, params, result):
    """Generate contextual notes for a step."""
    notes = []
    if func == "comp_param":
        try:
            exp = float(params[0])
            tol = float(params[2])
            lo = exp - tol
            hi = exp + tol
            notes.append(f"Range: [{lo}, {hi}]")
            if exp == 5 and tol == 5:
                notes.append("Sign check (is value >= 0?)")
            elif exp == 0.85 and tol == 0.65:
                notes.append("A/D stability check (consecutive diff 0.2-1.5)")
        except (ValueError, IndexError):
            pass
        if result:
            notes.append(f"Expected: {result}")
    elif func == "case":
        if params[0] == "MEAS=PAR 4":
            target = params[2] if len(params) > 2 else "?"
            val = params[3] if len(params) > 3 else "?"
            notes.append(f"If prev result == {val}, jump to {target}")
    elif func == "calculate":
        op = params[0] if params else ""
        a = params[1] if len(params) > 1 else ""
        b = params[2] if len(params) > 2 else ""
        out = params[3] if len(params) > 3 else ""
        notes.append(f"{out} = {a} {op} {b}")
    elif func == "call" and params[0] == "UNCOND":
        test_num = params[1] if len(params) > 1 else "?"
        notes.append(f"Call test {test_num} (subroutine)")
    elif func == "set":
        var = params[0]
        val = params[1] if len(params) > 1 else ""
        notes.append(f"{var} = {val}")
    elif func == "tst":
        var = params[0]
        tol_name = params[4] if len(params) > 4 else ""
        if tol_name:
            notes.append(f"Check {var} against tolerance '{tol_name}'")
        else:
            notes.append(f"Check {var}")
    elif func == "TST_YAHAB":
        addr = params[0]
        data = params[1]
        out_var = params[3] if len(params) > 3 else ""
        notes.append(f"Read YAHAB reg {addr}/{data}")
        if out_var:
            notes.append(f"→ {out_var}")
    elif func == "CON_AO_AC":
        notes.append(f"AC output: {params[0]} @ {params[1]}")
    elif func == "CON_AO_DC":
        notes.append(f"DC output: pin={params[0]}, V={params[1]}")
    elif func == "delay":
        unit = params[0]
        val = params[1] if len(params) > 1 else ""
        if unit == "SEC":
            notes.append(f"Wait {val} seconds")
        elif unit == "MIL":
            notes.append(f"Wait {val} ms")
    elif func == "remark":
        # Don't add notes for remarks - the text IS the note
        pass
    return "; ".join(notes)


def create_test_sheet(wb, test_num, txt_path, names):
    """Create a worksheet for one test."""
    name_info = names.get(str(test_num), {})
    en_name = name_info.get("name_en", f"Test {test_num}")
    # Excel forbids: \ / * ? : [ ]
    safe_name = re.sub(r'[\\/*?:\[\]]', '-', en_name)
    sheet_name = f"{test_num}_{safe_name}"[:31]

    ws = wb.create_sheet(title=sheet_name)

    # Styles
    header_font = Font(bold=True, size=11, color="FFFFFF")
    header_fill = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
    remark_fill = PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid")
    global_fill = PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid")
    comp_fill = PatternFill(start_color="FCE4EC", end_color="FCE4EC", fill_type="solid")
    flow_fill = PatternFill(start_color="E3F2FD", end_color="E3F2FD", fill_type="solid")
    wrapper_fill = PatternFill(start_color="F3E5F5", end_color="F3E5F5", fill_type="solid")
    thin_border = Border(
        left=Side(style='thin'), right=Side(style='thin'),
        top=Side(style='thin'), bottom=Side(style='thin')
    )

    # Headers
    headers = ["Line", "Function", "P1", "P2", "P3", "P4", "Result",
               "OTM Equivalent", "Global Variables", "Notes"]
    col_widths = [6, 14, 16, 14, 12, 14, 10, 35, 20, 45]

    for col, (header, width) in enumerate(zip(headers, col_widths), 1):
        cell = ws.cell(row=1, column=col, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal='center', wrap_text=True)
        cell.border = thin_border
        ws.column_dimensions[get_column_letter(col)].width = width

    # Title row
    ws.insert_rows(1)
    title_cell = ws.cell(row=1, column=1, value=f"Test {test_num}: {en_name}")
    title_cell.font = Font(bold=True, size=14)
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=len(headers))

    # Parse TXT file
    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()

    row = 3  # Start after header rows
    for line_num, line in enumerate(lines, 1):
        line = line.strip()
        if not line:
            continue

        func, params = parse_txt_line(line)
        result = params[4] if len(params) > 4 else ""
        if not result and len(params) >= 5:
            result = params[4]

        otm_equiv = get_otm_equivalent(func, params)
        globals_used = find_globals_in_params(params)
        notes = get_notes(func, params, result)

        # Write row
        values = [line_num, func, params[0], params[1], params[2], params[3],
                  result, otm_equiv, ", ".join(globals_used), notes]

        for col, val in enumerate(values, 1):
            cell = ws.cell(row=row, column=col, value=val)
            cell.border = thin_border
            cell.alignment = Alignment(wrap_text=True, vertical='top')

            # Color coding by function type
            if func == "remark":
                cell.fill = remark_fill
            elif func in ("comp_param", "tst"):
                cell.fill = comp_fill
            elif func in ("set", "case", "label", "call", "return", "calculate",
                          "delay", "test", "test_end", "screen"):
                cell.fill = flow_fill
            elif func in ("TST_YAHAB", "DMM_SETUP", "DMM_READ", "CON", "DISCON",
                           "CON_AO_AC", "CON_AO_DC", "DCON_AO_DC"):
                cell.fill = wrapper_fill

            # Highlight global variable cells
            if col == 9 and globals_used:
                cell.fill = global_fill
                cell.font = Font(bold=True)

        row += 1

    # Freeze panes (freeze header rows)
    ws.freeze_panes = "A3"

    # Add legend at bottom
    row += 2
    ws.cell(row=row, column=1, value="Legend:").font = Font(bold=True, size=11)
    row += 1
    legend = [
        ("Yellow", remark_fill, "Remark/Comment"),
        ("Pink", comp_fill, "Comparison/Criteria (comp_param, tst)"),
        ("Blue", flow_fill, "OTM Flow (set, case, label, calculate, delay)"),
        ("Purple", wrapper_fill, "DLL Wrapper Call (hardware)"),
        ("Green", global_fill, "Global Variable reference"),
    ]
    for label, fill, desc in legend:
        cell = ws.cell(row=row, column=1, value=label)
        cell.fill = fill
        ws.cell(row=row, column=2, value=desc)
        row += 1

    return ws


def main():
    parser = argparse.ArgumentParser(description="Export MASHA test files to Excel")
    parser.add_argument("tests", nargs="+", type=int, help="Test numbers to export")
    parser.add_argument("-o", "--output", help="Output Excel file path")
    args = parser.parse_args()

    # Load names
    names = {}
    if os.path.exists(NAMES_FILE):
        with open(NAMES_FILE, "r", encoding="utf-8") as f:
            names = json.load(f)

    # Default output name
    if not args.output:
        test_ids = "_".join(str(t) for t in args.tests)
        args.output = os.path.join(REPO_ROOT, f"tests_{test_ids}_export.xlsx")

    wb = Workbook()
    # Remove default sheet
    wb.remove(wb.active)

    for test_num in args.tests:
        txt_path = os.path.join(TXT_DIR, f"{test_num}.txt")
        if not os.path.exists(txt_path):
            print(f"WARNING: {txt_path} not found, skipping test {test_num}")
            continue
        create_test_sheet(wb, test_num, txt_path, names)
        print(f"Added test {test_num}")

    wb.save(args.output)
    print(f"\nExcel saved: {args.output}")


if __name__ == "__main__":
    main()
