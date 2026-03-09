"""
create_otm_from_excel.py - Create OTM tests from the OTM Mirror Excel file.

Reads the verified MASHA_OTM_Mirror.xlsx and inserts tests into the OTM
Access database using the same 32-bit PowerShell approach as create_otm_test.py.

Usage:
    python automation/create_otm_from_excel.py 31                   # Create test 31
    python automation/create_otm_from_excel.py 19 20 21 22 23       # Multiple tests
    python automation/create_otm_from_excel.py 31 --force            # Delete + recreate
    python automation/create_otm_from_excel.py 31 --dry-run          # Preview without inserting
    python automation/create_otm_from_excel.py --list                # List tests in Excel
    python automation/create_otm_from_excel.py --excel path.xlsx     # Custom Excel file
"""

import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

try:
    from openpyxl import load_workbook
except ImportError:
    print("ERROR: openpyxl not installed. Run: pip install openpyxl")
    sys.exit(1)

# === Paths ===
BASE_DIR = Path(__file__).resolve().parent.parent
AUTOMATION_DIR = Path(__file__).resolve().parent
DEFAULT_EXCEL = BASE_DIR / "reports" / "MASHA_OTM_Mirror.xlsx"
TOLERANCE_FILE = AUTOMATION_DIR / "tolerance_mapping.json"
NAMES_FILE = AUTOMATION_DIR / "all_sequence_names_en.json"

# Database config (same as create_otm_test.py)
DB_DIR = BASE_DIR / "Orion" / "OTM" / "DB" / "UUTs" / "YAHAB"
DB_FILE = DB_DIR / "YAHAB_TestsDefinitions.data"
DB_PASSWORD = "Y8&j3*Eq7!OsN#"
PS32_PATH = r"C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"

# OTM constants
RETURN_VALUE_FUNCTIONS = {"DMM_READ", "SCOP_READ"}
SYSTEM_DLL = r"\SystemSteps\SystemSteps.dll"

# Unit map: unit name -> OTM UnitList ID
UNIT_MAP = {
    "VOLT": 1, "VDC": 1, "VAC": 1,
    "SEC": 4, "HZ": 3, "%": 7,
    "OHM": -1,  # Dynamic - resolved via $ohmUnitId
    "BULEAN": 0,
}


# === Excel Parsing ===

def load_excel(excel_path):
    """Load Excel workbook."""
    return load_workbook(str(excel_path), read_only=True)


def list_tests_in_excel(wb):
    """List all tests in the Excel file from the Index sheet."""
    ws = wb["Index"]
    tests = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[0] is not None:
            tests.append({
                "num": row[0],
                "name": row[1],
                "steps": row[2],
                "measurements": row[3],
                "pending": row[4],
                "issues": row[5],
                "status": row[6],
            })
    return tests


def find_test_sheet(wb, test_num):
    """Find the sheet for a given test number."""
    prefix = f"{test_num}_"
    for name in wb.sheetnames:
        if name == "Index":
            continue
        if name.startswith(prefix) or name == str(test_num):
            return wb[name]
    return None


def parse_inputs(inputs_str):
    """Parse semicolon-separated inputs back to list of dicts.

    Format: 'name=value:type; name=value:type'
    """
    if not inputs_str or inputs_str == "(InfoMessage defaults)":
        return [], inputs_str == "(InfoMessage defaults)"

    inputs = []
    for part in inputs_str.split("; "):
        part = part.strip()
        if not part:
            continue
        # Parse name=value:type
        if "=" in part:
            name, rest = part.split("=", 1)
            if ":" in rest:
                value, typ = rest.rsplit(":", 1)
            else:
                value = rest
                typ = "String"
            inputs.append({"name": name.strip(), "value": value.strip(), "type": typ.strip()})
        else:
            inputs.append({"name": part, "value": "", "type": "String"})
    return inputs, False


def parse_test_sheet(ws):
    """Parse an Excel test sheet into step data list."""
    steps = []
    headers = None

    for row_idx, row in enumerate(ws.iter_rows(values_only=True)):
        if row_idx == 0:
            headers = list(row)
            continue

        # Map row values to header names
        data = {}
        for i, val in enumerate(row):
            if i < len(headers):
                data[headers[i]] = val

        pos = data.get("#")
        if pos is None:
            continue  # Skip empty rows

        inputs_str = data.get("Inputs", "")
        inputs, is_infomsg_defaults = parse_inputs(str(inputs_str) if inputs_str else "")

        step = {
            "pos": int(pos),
            "name": str(data.get("StepName", "") or ""),
            "function": str(data.get("Function", "") or ""),
            "class": str(data.get("Class", "") or ""),
            "dll": str(data.get("DLL", "") or ""),
            "active": int(data.get("Active", 1) or 1),
            "diagnostic_remark": str(data.get("DiagnosticRemark", "") or ""),
            "inputs": inputs,
            "is_infomsg_defaults": is_infomsg_defaults,
            "out_name": str(data.get("Output Name", "") or ""),
            "out_display": str(data.get("Output DisplayName", "") or ""),
            "var_mins": data.get("VarMins"),
            "var_maxs": data.get("VarMaxs"),
            "unit": str(data.get("Unit", "") or ""),
            "comparison": data.get("Comparison"),
            "tolerance_name": str(data.get("Tolerance Name", "") or ""),
            "local_var": str(data.get("LOCAL VAR", "") or ""),
            "category": str(data.get("Category", "") or ""),
            "issues": str(data.get("Issues", "") or ""),
        }
        steps.append(step)

    return steps


# === InfoMessage defaults (same as create_otm_test.py) ===

INFOMESSAGE_DEFAULTS = [
    {"name": "formCaption", "value": "", "type": "String"},
    {"name": "messageCaption", "value": "", "type": "String"},
    {"name": "messageBody", "value": "", "type": "String"},
    {"name": "messageCaptionFontName", "value": "Tahoma", "type": "String"},
    {"name": "messageCaptionFontSize", "value": "16", "type": "Double"},
    {"name": "messageCaptionForeColor", "value": "0", "type": "Int32"},
    {"name": "messageBodyFontName", "value": "Tahoma", "type": "String"},
    {"name": "messageBodyFontSize", "value": "16", "type": "Double"},
    {"name": "messageBodyForeColor", "value": "0", "type": "Int32"},
    {"name": "formTopMost", "value": "0", "type": "Byte"},
    {"name": "formBackColor", "value": "15790320", "type": "Int32"},
    {"name": "beepIntervalMsec", "value": "1000", "type": "Int32"},
    {"name": "beepNumberOfRepetitions", "value": "0", "type": "Int32"},
    {"name": "image", "value": "", "type": "String"},
    {"name": "imagePath", "value": "", "type": "String"},
    {"name": "imageSizeWidth", "value": "250", "type": "Int32"},
    {"name": "imageSizeHeight", "value": "200", "type": "Int32"},
    {"name": "formWidth", "value": "-1", "type": "Int32"},
    {"name": "formHeight", "value": "-1", "type": "Int32"},
    {"name": "autoCloseTime", "value": "0", "type": "Double"},
    {"name": "buttonCaption", "value": "OK", "type": "String"},
    {"name": "buttonFontName", "value": "Tahoma", "type": "String"},
    {"name": "buttonFontSize", "value": "9.75", "type": "Double"},
    {"name": "buttonBackColor", "value": "16777215", "type": "Int32"},
    {"name": "formPosX", "value": "-1", "type": "Int32"},
    {"name": "formPosY", "value": "-1", "type": "Int32"},
]

INFOMESSAGE_FULL_SIGNATURE = (
    "InfoMessage(System.String, System.String, System.String, System.String, "
    "Double, Int32, System.String, Double, Int32, System.String, System.String, "
    "Double, Int32, Int32, Int32, Byte, Int32, Int32, Int32, System.String, "
    "System.String, Int32, Int32, Int32, Int32, Double)"
)


# === PowerShell Generation ===

def _sanitize_for_ps(s):
    if s is None:
        return ""
    s = str(s)
    SYMBOL_MAP = {"±": "+-", "≤": "<=", "≥": ">=", "°": "deg", "µ": "u", "Ω": "Ohm"}
    result = []
    for ch in s:
        if ord(ch) < 128:
            result.append(ch)
        elif ch in SYMBOL_MAP:
            result.append(SYMBOL_MAP[ch])
        else:
            result.append("?")
    return "".join(result)


def _ps_add_param(lines, name, value, param_type="String"):
    if param_type == "Int32":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [int]{value}) | Out-Null")
    elif param_type == "Int16":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [int16]{value}) | Out-Null")
    elif param_type == "Byte":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [byte]{value}) | Out-Null")
    elif param_type == "Boolean":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [bool]${value}) | Out-Null")
    elif param_type == "Double":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [double]{value}) | Out-Null")
    elif param_type == "Var":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', ${value}) | Out-Null")
    else:
        safe = str(value).replace("'", "''")
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', '{safe}') | Out-Null")


def _build_identity_cmd(lines, var_name):
    lines.append("$cmd = $conn.CreateCommand()")
    lines.append("$cmd.Transaction = $trans")
    lines.append("$cmd.CommandText = 'SELECT' + ' @@IDENTITY'")
    lines.append(f"${var_name} = $cmd.ExecuteScalar()")


def _build_full_function_name(step):
    """Get FullFunctionName from step data.

    For InfoMessage: use the known signature.
    For Wait: full SystemSteps.Wait signature
    For SetTimer: 'SetTimer()' (legacy, prefer Wait)
    For Add: 'Add(Double, Double, Double ByRef)'
    For wrapper functions: 'FuncName(params...)' from Excel data.
    """
    func = step["function"]
    if func == "InfoMessage":
        return INFOMESSAGE_FULL_SIGNATURE
    if func == "Wait":
        return "Wait(Double, System.String, Byte, TestExecutive.SystemSteps+ProgessTypes, TestExecutive.SystemSteps+CountTypes, Byte)"
    if func == "SetTimer":
        return "SetTimer()"
    if func in ("Add", "Sub", "Mul", "Div"):
        return f"{func}(Double, Double, Double ByRef)"
    # For wrapper functions, reconstruct from inputs (only non-out params)
    input_types = []
    for inp in step["inputs"]:
        t = inp.get("type", "String")
        if not t.endswith("&"):
            input_types.append(t if "." in t else f"System.{t}" if t == "String" else t)
    return f"{func}({', '.join(input_types)})"


def generate_ps_script(test_num, test_name, steps, local_vars, dry_run=False, seq_pos=None):
    """Generate PowerShell script to insert test from Excel data."""

    remark = _sanitize_for_ps(test_name.split("_", 1)[1] if "_" in test_name else test_name)

    lines = [
        "# Auto-generated OTM test insertion script (from Excel)",
        f"# Test: {test_name} #{test_num}",
        f"# Generated: {datetime.now().isoformat()}",
        "",
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{DB_FILE}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "",
    ]

    if dry_run:
        lines.append("# DRY RUN - showing step data only")
        lines.append("Write-Host '=== DRY RUN ==='")
        for sd in steps:
            safe_name = _sanitize_for_ps(sd["name"])[:50]
            diag = _sanitize_for_ps(sd.get("diagnostic_remark", ""))
            diag_str = f' [Remark: {diag[:40]}]' if diag else ''
            lines.append(f"Write-Host 'STEP {sd['pos']}: [{sd['category']}] {safe_name} -> Class={sd['class']} Func={sd['function']}{diag_str}'")
            for inp in sd.get("inputs", []):
                lines.append(f"Write-Host '  IN: {inp.get('name', '?')}={_sanitize_for_ps(str(inp.get('value', '?')))}'")
            if sd.get("out_name"):
                lines.append(f"Write-Host '  OUT: {sd['out_name']} Display={_sanitize_for_ps(sd.get('out_display', ''))}'")
            if sd.get("var_mins") is not None and sd.get("var_mins") != "":
                lines.append(f"Write-Host '  LIMITS: {sd['var_mins']} .. {sd['var_maxs']} {sd['unit']}'")
            if sd.get("local_var"):
                lines.append(f"Write-Host '  STORE -> {sd['local_var']}'")
        return "\n".join(lines)

    lines += [
        "$conn.Open()",
        "Write-Host 'Connected to database!'",
        "",
        "# Check if test already exists",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT COUNT(*) FROM TestList WHERE TestNumber = ?'",
        f"$cmd.Parameters.AddWithValue('p1', '{test_num}') | Out-Null",
        "$existing = $cmd.ExecuteScalar()",
        "if ($existing -gt 0) {",
        f"    Write-Host 'ERROR: Test #{test_num} already exists! Use --force to recreate.'",
        "    $conn.Close()",
        "    exit 1",
        "}",
        "",
        "# Ensure Ohm unit exists",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT COUNT(*) FROM UnitList WHERE Name = ?'",
        "$cmd.Parameters.AddWithValue('p1', 'Ohm') | Out-Null",
        "$ohmCount = $cmd.ExecuteScalar()",
        "if ($ohmCount -eq 0) {",
        "    $cmd2 = $conn.CreateCommand()",
        "    $cmd2.CommandText = 'INSERT INTO UnitList (Name, Pos) VALUES (?, ?)'",
        "    $cmd2.Parameters.AddWithValue('p1', 'Ohm') | Out-Null",
        "    $cmd2.Parameters.AddWithValue('p2', [int]10) | Out-Null",
        "    $cmd2.ExecuteNonQuery() | Out-Null",
        "}",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT UnitListId FROM UnitList WHERE Name = ?'",
        "$cmd.Parameters.AddWithValue('p1', 'Ohm') | Out-Null",
        "$ohmUnitId = [byte]$cmd.ExecuteScalar()",
        "",
        "# Begin transaction",
        "$trans = $conn.BeginTransaction()",
        "",
        "# Insert test into TestList",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'INSERT INTO TestList (DisplayName, TestType, AbortOnFailure, UpdateDate, AssociateWithUUT, SubTest, ExcludeMechanismDisable, DisplayInToolbar, TestNumber, Remark) VALUES (?, 2, 0, Now(), 0, 0, 0, 0, ?, ?)'",
    ]
    _ps_add_param(lines, "p1", _sanitize_for_ps(test_name))
    _ps_add_param(lines, "p2", str(test_num))
    _ps_add_param(lines, "p3", remark)
    lines += [
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
    ]
    _build_identity_cmd(lines, "testId")
    lines.append(f"Write-Host ('Created test ' + $testId.ToString() + ': {_sanitize_for_ps(test_name)}')")
    lines.append("")

    # Insert LocalVars
    if local_vars:
        lines.append("# Insert local variables")
        for var_name, var_pos in sorted(local_vars.items(), key=lambda x: x[1]):
            safe_name = _sanitize_for_ps(var_name)
            lines += [
                "$cmd = $conn.CreateCommand()",
                "$cmd.Transaction = $trans",
                "$cmd.CommandText = 'INSERT INTO LocalVars (TestId, Name, VarType, VarValue, Pos, VarPrecision, UpdateDate) VALUES (?, ?, 1, ?, ?, 1, Now())'",
            ]
            _ps_add_param(lines, "p_testId", "testId", "Var")
            _ps_add_param(lines, "p_name", safe_name)
            _ps_add_param(lines, "p_val", "0.0")
            _ps_add_param(lines, "p_pos", var_pos, "Int16")
            lines += [
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]
            _build_identity_cmd(lines, f"localVarId{var_pos}")
        lines.append("")

    # Insert steps
    for sd in steps:
        step_name = _sanitize_for_ps(sd["name"])
        func = sd["function"]
        cls = sd["class"]
        dll = sd["dll"]
        pos = sd["pos"]
        step_active = sd["active"]

        safe_comment = _sanitize_for_ps(sd["name"])[:50]
        lines.append(f"# Step {pos}: {safe_comment}")

        # Determine full function name
        full_func = _build_full_function_name(sd)

        # Determine AddCaption2Report
        is_dmm_read = func.upper() == "DMM_READ"
        add_caption = 1 if (is_dmm_read and sd.get("diagnostic_remark")) else 0

        lines += [
            "$cmd = $conn.CreateCommand()",
            "$cmd.Transaction = $trans",
            "$cmd.CommandText = 'INSERT INTO TestSteps ("
            "StepActive, TestId, StepName, DllPath, ClassName, FunctionName, "
            "RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, "
            "InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, "
            "StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, "
            "CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, "
            "SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, "
            "FailureMessage, FullFunctionName, LogMode, AddCaption2Report, "
            "EnableExclude, ConsiderErrorAsDone, "
            "RepeatStepUntilValueInCriteriaNumOfRepeatitions, "
            "RepeatStepUntilValueInCriteriaDelay, "
            "ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, "
            "ClassVariableType, ClassVariableId, HelpFileLink"
            ") VALUES ("
            "?, ?, ?, ?, ?, ?, "
            "0, 0, "
            "0, ?, 0, Now(), 0, "
            "?, ?, NULL, NULL, 0, "
            "?, ?, ?, "
            "0, 0, 63, "
            "?, ?, 0, ?, "
            "1, 0, "
            "1, 0.1, "
            "6, 0, "
            "6, 0, ?)'",
        ]
        _ps_add_param(lines, "p_active", step_active, "Byte")
        _ps_add_param(lines, "p_testId", "testId", "Var")
        _ps_add_param(lines, "p_name", step_name)
        _ps_add_param(lines, "p_dll", dll)
        _ps_add_param(lines, "p_class", cls)
        _ps_add_param(lines, "p_func", func)
        _ps_add_param(lines, "p_pos", pos, "Int16")
        _ps_add_param(lines, "p_stepNum", "")
        _ps_add_param(lines, "p_flow", "")
        _ps_add_param(lines, "p_comp", "")
        diag_remark = sd.get("diagnostic_remark", "")
        diag_active = "True" if diag_remark else "False"
        _ps_add_param(lines, "p_diagActive", diag_active, "Boolean")
        _ps_add_param(lines, "p_diag", _sanitize_for_ps(diag_remark))
        _ps_add_param(lines, "p_failMsg", "Step failed.")
        _ps_add_param(lines, "p_fullFunc", full_func)
        _ps_add_param(lines, "p_caption", add_caption, "Byte")
        _ps_add_param(lines, "p_help", "")
        lines += [
            "$cmd.ExecuteNonQuery() | Out-Null",
            "",
        ]
        _build_identity_cmd(lines, "stepId")
        lines.append("")

        # Insert input variables
        actual_inputs = sd["inputs"]
        if sd.get("is_infomsg_defaults"):
            # Reconstruct full InfoMessage inputs from Excel caption/body
            actual_inputs = list(INFOMESSAGE_DEFAULTS)
            # Merge any parsed key inputs (messageCaption, messageBody)
            for parsed in sd["inputs"]:
                for ai in actual_inputs:
                    if ai["name"] == parsed["name"]:
                        ai["value"] = parsed["value"]
                        break

        for i, inp in enumerate(actual_inputs):
            inp_name = inp.get("name", f"param{i+1}")
            inp_value = _sanitize_for_ps(str(inp.get("value", "")))
            inp_type = inp.get("type", "String")

            # Check if this input reads from a local variable
            lv_pos = None
            if local_vars and inp_name in ("value1", "value2") and func == "Add":
                # For Add steps, value1 reads from first local var, value2 from second
                lv_names = sorted(local_vars.keys(), key=lambda k: local_vars[k])
                idx = 0 if inp_name == "value1" else 1
                if idx < len(lv_names):
                    lv_pos = local_vars[lv_names[idx]]

            if lv_pos is not None:
                lines += [
                    "$cmd = $conn.CreateCommand()",
                    "$cmd.Transaction = $trans",
                    "$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, LocalVarId, VarUnit, VarPrecision, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, 2, Now())'",
                ]
                _ps_add_param(lines, "p_stepId", "stepId", "Var")
                _ps_add_param(lines, "p_name", inp_name)
                _ps_add_param(lines, "p_disp", inp_name)
                _ps_add_param(lines, "p_val", inp_value)
                _ps_add_param(lines, "p_type", inp_type)
                _ps_add_param(lines, "p_localVarId", f"localVarId{lv_pos}", "Var")
            else:
                lines += [
                    "$cmd = $conn.CreateCommand()",
                    "$cmd.Transaction = $trans",
                    "$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'",
                ]
                _ps_add_param(lines, "p_stepId", "stepId", "Var")
                _ps_add_param(lines, "p_name", inp_name)
                _ps_add_param(lines, "p_disp", inp_name)
                _ps_add_param(lines, "p_val", inp_value)
                _ps_add_param(lines, "p_type", inp_type)
            lines += [
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]

        # Insert output variables / criteria
        out_name = sd.get("out_name", "")
        out_display = sd.get("out_display", "")
        var_mins = sd.get("var_mins")
        var_maxs = sd.get("var_maxs")
        unit_name = sd.get("unit", "")
        comparison = sd.get("comparison")
        has_criteria = (var_mins is not None and var_mins != "" and
                        var_maxs is not None and var_maxs != "" and
                        comparison == 1)

        func_upper = func.upper()
        is_ret_val = func_upper in RETURN_VALUE_FUNCTIONS

        # Check if output stores to local variable
        has_local_var = bool(sd.get("local_var")) and sd["local_var"] in local_vars
        lv_suffix_fields = ", LocalVarId" if has_local_var else ""
        lv_suffix_values = ", ?" if has_local_var else ""

        if out_name and has_criteria:
            # Output with criteria (VarMins/VarMaxs/VarComparisonTypes=1)
            unit_id = UNIT_MAP.get(unit_name, 0)
            has_unit = unit_id != 0

            if has_unit:
                sql_fields = ("StepId, Name, DisplayName, VarTypeName, "
                              "VarMins, VarMaxs, VarComparisonTypes, VarUnit, "
                              "Record, CompactReport, StatusReport, VarPrecision, VarVisible, "
                              "MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, "
                              "VarMinsCriteriaVars, VarMaxsCriteriaVars, "
                              "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                              "UpdateDate" + lv_suffix_fields)
                sql_values = ("?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, 10, ?, 0, 0, 0, ?, Now()"
                              + lv_suffix_values)
            else:
                sql_fields = ("StepId, Name, DisplayName, VarTypeName, "
                              "VarMins, VarMaxs, VarComparisonTypes, "
                              "Record, CompactReport, StatusReport, VarPrecision, VarVisible, "
                              "MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, "
                              "VarMinsCriteriaVars, VarMaxsCriteriaVars, "
                              "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                              "UpdateDate" + lv_suffix_fields)
                sql_values = ("?, ?, ?, ?, ?, ?, 1, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, 10, ?, 0, 0, 0, ?, Now()"
                              + lv_suffix_values)

            # Determine VarTypeName from output
            var_type_name = _get_var_type_name(func_upper, out_name, is_ret_val)

            lines += [
                "$cmd = $conn.CreateCommand()",
                "$cmd.Transaction = $trans",
                f"$cmd.CommandText = 'INSERT INTO StepVariablesOut ({sql_fields}) VALUES ({sql_values})'",
            ]
            _ps_add_param(lines, "p_stepId", "stepId", "Var")
            _ps_add_param(lines, "p_name", out_name)
            _ps_add_param(lines, "p_disp", _sanitize_for_ps(out_display))
            _ps_add_param(lines, "p_type", var_type_name)
            _ps_add_param(lines, "p_min", float(var_mins), "Double")
            _ps_add_param(lines, "p_max", float(var_maxs), "Double")
            if has_unit:
                if unit_id == -1:  # OHM - dynamic
                    _ps_add_param(lines, "p_unit", "ohmUnitId", "Var")
                else:
                    _ps_add_param(lines, "p_unit", unit_id, "Byte")
            _ps_add_param(lines, "p_record", 1, "Byte")
            _ps_add_param(lines, "p_compactReport", 1, "Byte")
            _ps_add_param(lines, "p_precision", 2, "Byte")
            _ps_add_param(lines, "p_visible", 1, "Byte")
            _ps_add_param(lines, "p_minPhrase", "NA")
            _ps_add_param(lines, "p_maxPhrase", "NA")
            _ps_add_param(lines, "p_minPhraseComp", "NA")
            _ps_add_param(lines, "p_maxPhraseComp", "NA")
            _ps_add_param(lines, "p_isRetVal", 1 if is_ret_val else 0, "Byte")
            _ps_add_param(lines, "p_varDesc", "")
            if has_local_var:
                lv_pos = local_vars[sd["local_var"]]
                _ps_add_param(lines, "p_localVarId", f"localVarId{lv_pos}", "Var")
            lines += [
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]

        elif out_name and not has_criteria:
            # Output without criteria (record only)
            var_type_name = _get_var_type_name(func_upper, out_name, is_ret_val)
            lines += [
                "$cmd = $conn.CreateCommand()",
                "$cmd.Transaction = $trans",
                "$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, Record, "
                "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                "UpdateDate) VALUES (?, ?, ?, ?, 0, 10, ?, 0, 0, 0, ?, Now())'",
            ]
            _ps_add_param(lines, "p_stepId", "stepId", "Var")
            _ps_add_param(lines, "p_name", out_name)
            _ps_add_param(lines, "p_disp", _sanitize_for_ps(out_display))
            _ps_add_param(lines, "p_type", var_type_name)
            _ps_add_param(lines, "p_isRetVal", 1 if is_ret_val else 0, "Byte")
            _ps_add_param(lines, "p_varDesc", "")
            lines += [
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]

        elif not out_name and has_criteria:
            # Standalone criteria (no DLL output, just expected result)
            unit_id = UNIT_MAP.get(unit_name, 0)
            has_unit = unit_id != 0
            tol_name = sd.get("tolerance_name", "")

            if has_unit:
                sql_fields = ("StepId, Name, DisplayName, VarMins, VarMaxs, VarComparisonTypes, "
                              "VarTypeName, VarUnit, Record, CompactReport, StatusReport, VarVisible, "
                              "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                              "UpdateDate")
                sql_values = "?, ?, ?, ?, ?, 1, ?, ?, ?, ?, ?, ?, 10, 0, 0, 0, 0, ?, Now()"
            else:
                sql_fields = ("StepId, Name, DisplayName, VarMins, VarMaxs, VarComparisonTypes, "
                              "VarTypeName, Record, CompactReport, StatusReport, VarVisible, "
                              "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                              "UpdateDate")
                sql_values = "?, ?, ?, ?, ?, 1, ?, ?, ?, ?, ?, 10, 0, 0, 0, 0, ?, Now()"

            lines += [
                "$cmd = $conn.CreateCommand()",
                "$cmd.Transaction = $trans",
                f"$cmd.CommandText = 'INSERT INTO StepVariablesOut ({sql_fields}) VALUES ({sql_values})'",
            ]
            _ps_add_param(lines, "p_stepId", "stepId", "Var")
            _ps_add_param(lines, "p_name", "expected_result")
            disp = f"{tol_name} ({unit_name})" if unit_name else tol_name
            _ps_add_param(lines, "p_disp", _sanitize_for_ps(disp))
            _ps_add_param(lines, "p_min", float(var_mins), "Double")
            _ps_add_param(lines, "p_max", float(var_maxs), "Double")
            _ps_add_param(lines, "p_type", "Numeric")
            if has_unit:
                if unit_id == -1:
                    _ps_add_param(lines, "p_unit", "ohmUnitId", "Var")
                else:
                    _ps_add_param(lines, "p_unit", unit_id, "Byte")
            _ps_add_param(lines, "p_record", 1, "Byte")
            _ps_add_param(lines, "p_compactReport", 1, "Byte")
            _ps_add_param(lines, "p_statusReport", 1, "Byte")
            _ps_add_param(lines, "p_visible", 1, "Byte")
            _ps_add_param(lines, "p_varDesc", "")
            lines += [
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]

    # Add to default sequence
    if seq_pos is not None:
        lines += [
            "# Add test to default sequence (reusing old position)",
            f"$newPos = {seq_pos}",
        ]
    else:
        lines += [
            "# Add test to default sequence",
            "$cmd = $conn.CreateCommand()",
            "$cmd.Transaction = $trans",
            "$cmd.CommandText = 'SELECT MAX(Pos) FROM SequenceTestsLink WHERE SequenceId = 1'",
            "$maxPos = $cmd.ExecuteScalar()",
            "if ($maxPos -eq [DBNull]::Value) { $maxPos = -1 }",
            "$newPos = [int]$maxPos + 1",
        ]
    lines += [
        "",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'INSERT INTO SequenceTestsLink (SequenceId, TestId, Pos, UpdateDate) VALUES (1, ?, ?, Now())'",
    ]
    _ps_add_param(lines, "p_testId", "testId", "Var")
    _ps_add_param(lines, "p_pos", "newPos", "Var")
    lines += [
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "# Commit",
        "$trans.Commit()",
        f"Write-Host 'Successfully created {_sanitize_for_ps(test_name)} with {len(steps)} steps!'",
        "$conn.Close()",
    ]

    return "\n".join(lines)


def _get_var_type_name(func_upper, out_name, is_ret_val):
    """Determine OTM VarTypeName for an output."""
    if is_ret_val:
        return "Double"  # Return value - no & suffix
    if out_name == "result" and func_upper == "ADD":
        return "Double&"
    if out_name == "result" and func_upper == "TST_YAHAB":
        return "String&"
    if out_name == "pass":
        return "Boolean"
    return "Double&"


def run_powershell(script_content):
    """Run a PowerShell script with 32-bit PowerShell."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".ps1", delete=False, encoding="utf-8-sig") as f:
        f.write(script_content)
        script_path = f.name

    try:
        result = subprocess.run(
            [PS32_PATH, "-ExecutionPolicy", "Bypass", "-File", script_path],
            capture_output=True,
            timeout=180,
        )
        stdout = result.stdout.decode("utf-8", errors="replace")
        stderr = result.stderr.decode("utf-8", errors="replace")
        if stdout:
            print(stdout)
        if stderr:
            print("ERRORS:", stderr, file=sys.stderr)
        return result.returncode
    finally:
        os.unlink(script_path)


def delete_test_get_pos(test_num):
    """Delete a test and return its old sequence position."""
    lines = [
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{DB_FILE}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "$conn.Open()",
        "",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT TestListId, DisplayName FROM TestList WHERE TestNumber = ?'",
        f"$cmd.Parameters.AddWithValue('p1', '{test_num}') | Out-Null",
        "$reader = $cmd.ExecuteReader()",
        "if (-not $reader.Read()) {",
        f"    Write-Host 'Test #{test_num} not found.'",
        "    $reader.Close()",
        "    $conn.Close()",
        "    exit 0",
        "}",
        "$testId = $reader['TestListId']",
        "$testName = $reader['DisplayName']",
        "$reader.Close()",
        "",
        "# Get old sequence position",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT Pos FROM SequenceTestsLink WHERE TestId = ? AND SequenceId = 1'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$oldPos = $cmd.ExecuteScalar()",
        "if ($oldPos -ne $null -and $oldPos -ne [DBNull]::Value) {",
        "    Write-Host ('OLD_SEQ_POS:' + $oldPos.ToString())",
        "}",
        "",
        "$trans = $conn.BeginTransaction()",
        "",
        "# Delete step variables",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM StepVariablesIn WHERE StepId IN (SELECT TestStepsId FROM TestSteps WHERE TestId = ?)'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM StepVariablesOut WHERE StepId IN (SELECT TestStepsId FROM TestSteps WHERE TestId = ?)'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "# Delete local variables",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM LocalVars WHERE TestId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "# Delete steps",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM TestSteps WHERE TestId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$del = $cmd.ExecuteNonQuery()",
        "",
        "# Delete sequence link",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM SequenceTestsLink WHERE TestId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "# Delete test",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM TestList WHERE TestListId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "$trans.Commit()",
        f"Write-Host ('Deleted ' + $testName + ' #{test_num} with ' + $del.ToString() + ' steps')",
        "$conn.Close()",
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".ps1", delete=False, encoding="utf-8-sig") as f:
        f.write("\n".join(lines))
        script_path = f.name

    old_pos = None
    try:
        result = subprocess.run(
            [PS32_PATH, "-ExecutionPolicy", "Bypass", "-File", script_path],
            capture_output=True,
            timeout=180,
        )
        stdout = result.stdout.decode("utf-8", errors="replace")
        stderr = result.stderr.decode("utf-8", errors="replace")
        if stdout:
            print(stdout)
            for line in stdout.split("\n"):
                if "OLD_SEQ_POS:" in line:
                    try:
                        old_pos = int(line.split("OLD_SEQ_POS:")[1].strip())
                    except (ValueError, IndexError):
                        pass
        if stderr:
            print("ERRORS:", stderr, file=sys.stderr)
    finally:
        os.unlink(script_path)

    return old_pos


# === Main ===

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Create OTM tests from Excel mirror")
    parser.add_argument("tests", nargs="*", type=int, help="Test numbers to create")
    parser.add_argument("--excel", type=str, help="Excel file path (default: reports/MASHA_OTM_Mirror.xlsx)")
    parser.add_argument("--force", action="store_true", help="Delete existing test before creating")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be inserted without executing")
    parser.add_argument("--list", action="store_true", help="List tests available in Excel")
    args = parser.parse_args()

    excel_path = Path(args.excel) if args.excel else DEFAULT_EXCEL
    if not excel_path.exists():
        print(f"ERROR: Excel file not found: {excel_path}")
        print("Run reports/generate_otm_mirror.py first to generate the Excel.")
        sys.exit(1)

    wb = load_excel(excel_path)

    if args.list:
        tests = list_tests_in_excel(wb)
        print(f"{'#':>4}  {'Name':<35} {'Steps':>5} {'Issues':>6} {'Status'}")
        print("-" * 80)
        for t in tests:
            print(f"{t['num']:>4}  {t['name']:<35} {t['steps']:>5} {t['issues']:>6} {t['status']}")
        return

    if not args.tests:
        print("ERROR: Specify test numbers to create.")
        parser.print_help()
        sys.exit(1)

    # Load sequence names for test naming
    names = {}
    if NAMES_FILE.exists():
        with open(NAMES_FILE, "r", encoding="utf-8") as f:
            names = json.load(f)

    for test_num in args.tests:
        print(f"\n{'='*60}")
        print(f"Processing test {test_num}")
        print(f"{'='*60}")

        ws = find_test_sheet(wb, test_num)
        if not ws:
            print(f"  ERROR: No sheet found for test {test_num}")
            continue

        steps = parse_test_sheet(ws)
        if not steps:
            print(f"  WARNING: No steps found for test {test_num}")
            continue

        # Collect local variables from LOCAL VAR column
        local_vars = {}
        for sd in steps:
            lv = sd.get("local_var", "")
            if lv and lv not in local_vars:
                local_vars[lv] = len(local_vars)

        # Build test name
        name_entry = names.get(str(test_num), {})
        en_name = name_entry.get("name_en", "")
        if en_name:
            test_name = f"{test_num}_{en_name}"
        else:
            test_name = ws.title

        print(f"  Name: {test_name}")
        print(f"  Steps: {len(steps)}")
        print(f"  Local vars: {len(local_vars)}")

        # Check for issues
        issues = [sd for sd in steps if sd.get("issues")]
        if issues and not args.dry_run:
            print(f"  WARNING: {len(issues)} steps have issues. Review in Excel first.")
            for sd in issues:
                print(f"    Step {sd['pos']}: {sd['issues']}")

        seq_pos = None
        if args.force and not args.dry_run:
            print(f"  Deleting existing test {test_num}...")
            seq_pos = delete_test_get_pos(test_num)
            if seq_pos is not None:
                print(f"  Reusing sequence position: {seq_pos}")

        ps_script = generate_ps_script(
            test_num, test_name, steps, local_vars,
            dry_run=args.dry_run, seq_pos=seq_pos
        )

        if args.dry_run:
            print(f"\n  --- DRY RUN ---")
            run_powershell(ps_script)
        else:
            print(f"  Inserting into database...")
            rc = run_powershell(ps_script)
            if rc == 0:
                print(f"  SUCCESS: Test {test_num} created.")
            else:
                print(f"  FAILED: PowerShell returned code {rc}")


if __name__ == "__main__":
    main()
