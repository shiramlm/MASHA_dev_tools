"""
parse_tests.py - Test Sequence Parser for MASHA OTM Automation

Reads TXT_OUTPUT files and function_mapping.json to produce structured JSON
"recipes" for OTM test configuration.

Usage:
    python parse_tests.py              # Parse all TXT files
    python parse_tests.py 50           # Parse only test 50
    python parse_tests.py 1 20 50      # Parse specific tests
"""

import json
import os
import sys
from collections import defaultdict
from pathlib import Path

# --- Configuration ---
BASE_DIR = Path(__file__).resolve().parent.parent
TXT_OUTPUT_DIR = BASE_DIR / "TXT_OUTPUT"
MAPPING_FILE = Path(__file__).resolve().parent / "function_mapping.json"
OUTPUT_DIR = Path(__file__).resolve().parent / "tests"

# Known variable names that appear as parameter values (not literals)
KNOWN_VARIABLES = {
    "MEASURED", "RESULT-END", "RG-RESULT", "RG", "RG-2",
    "OFFSET1", "OFFSET2", "OFFSET3", "OFFSET4", "OFFSET5",
    "OFFSET4-1", "OFFSET5-1", "COUNT", "FAIL-CNT",
}

# Device names that appear in CON_MAT, DISCON_MAT, etc.
KNOWN_DEVICES = {
    "DMM-1", "SCOPE", "SCOP-CH1", "SCOP-CH2",
    "SPEC-CH1", "SPEC-CH2", "SCP-CH1", "SCP-CH2",
    "CNTR-CH1", "CNTR-CH2",
}


def load_mapping(filepath):
    """Load the function mapping JSON."""
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)


def parse_line(line):
    """Parse a pipe-delimited TXT_OUTPUT line.

    Format: FunctionName |Param1     |Param2     |Param3     |Param4     |Result     |

    Returns: (func_name, [param1, param2, param3, param4], result)
    """
    parts = line.split("|")

    func_name = parts[0].strip() if parts else ""

    # Extract params 1-4 and result (column 5)
    raw_params = []
    for i in range(1, min(5, len(parts))):
        raw_params.append(parts[i].strip())
    while len(raw_params) < 4:
        raw_params.append("")

    result = parts[5].strip() if len(parts) > 5 else ""

    return func_name, raw_params, result


def classify_param_value(value):
    """Classify a parameter value type."""
    if not value or value == "EMPTY":
        return "empty"
    if value.startswith("$"):
        return "hex"
    if value in KNOWN_VARIABLES:
        return "variable"
    try:
        float(value.rstrip("Vv"))
        return "numeric"
    except ValueError:
        pass
    if value.startswith("A-J"):
        return "pin"
    if value in KNOWN_DEVICES:
        return "device"
    return "string"


def build_step(line_num, func_name, raw_params, result, func_info):
    """Build a structured step dictionary with OTM configuration instructions."""
    step = {
        "line": line_num,
        "function": func_name,
    }

    # Clean params - remove empty trailing params
    clean_params = []
    for p in raw_params:
        if p and p != "EMPTY":
            clean_params.append(p)
        else:
            clean_params.append(None)

    # Remove trailing Nones
    while clean_params and clean_params[-1] is None:
        clean_params.pop()

    if not func_info:
        step["category"] = "unknown"
        step["params"] = {f"param{i+1}": v for i, v in enumerate(clean_params) if v}
        if result:
            step["result"] = result
        return step

    category = func_info.get("category", "unknown")
    step["category"] = category

    if category == "wrapper":
        step["class"] = func_info["class"]
        step["method"] = func_info["method"]

        # Map positional params to named params using the mapping
        named_params = {}
        param_defs = func_info.get("parameters", [])
        for i, p_def in enumerate(param_defs):
            if i < len(raw_params) and raw_params[i] and raw_params[i] != "EMPTY":
                named_params[p_def["name"]] = raw_params[i]

        step["named_params"] = named_params

        # Build OTM instruction
        otm = func_info.get("otm_config", {})
        step["otm_instruction"] = {
            "dll": otm.get("dll"),
            "class": otm.get("class"),
            "function": otm.get("function"),
            "inputs": [
                {"name": p_def["name"], "value": named_params.get(p_def["name"])}
                for p_def in param_defs
                if p_def["name"] in named_params
            ],
            "outputs": [
                {"name": op["name"], "type": op["type"]}
                for op in func_info.get("output_parameters", [])
            ],
        }

        if result:
            step["result"] = result
            step["otm_instruction"]["expected_result"] = result

    elif category == "wrapper_pending":
        step["params"] = {f"param{i+1}": v for i, v in enumerate(clean_params) if v}
        if result:
            step["result"] = result
        step["note"] = "Wrapper method not yet implemented"
        step["otm_instruction"] = {
            "dll": "MASHA_Wrapper.dll",
            "class": None,
            "function": func_name,
            "note": "Needs C# wrapper implementation before OTM configuration",
        }

    elif category == "otm_flow":
        step["params"] = {f"param{i+1}": v for i, v in enumerate(clean_params) if v}
        if result:
            step["result"] = result
        step["otm_note"] = _get_otm_flow_instruction(func_name, clean_params, result)

    elif category == "unresolvable":
        step["params"] = {f"param{i+1}": v for i, v in enumerate(clean_params) if v}
        step["note"] = "Unresolvable CMD_* artifact from binary conversion - skip"

    return step


def _get_otm_flow_instruction(func_name, params, result):
    """Generate human-readable OTM instruction for flow control functions."""
    instructions = {
        "test": "Set test number in OTM test header",
        "test_end": "End of test block",
        "remark": "Add as comment/remark in OTM step",
        "label": "Define jump label target",
        "call": "Call subroutine sequence",
        "return": "Return from subroutine",
        "case": "Conditional branch based on previous result",
        "set": "Set OTM variable value",
        "screen": "Configure screen display",
        "delay": f"Wait {params[1] if len(params) > 1 and params[1] else '?'} {params[0] if params and params[0] else '?'}",
        "delay_sec": f"Wait {params[0] if params and params[0] else '?'} seconds",
        "select": "Select error parameter",
        "select_rd": "Read selection result",
        "run": "Run another test sequence",
        "ai_start": "Start AI/expert system module",
        "beep": "Audible alert",
        "dummy": "No-operation placeholder",
        "chng_tps": "Change Test Program Set",
        "set_attr": "Set test attribute",
        "open_test": "Open test by number",
        "show_param": "Display parameter on screen",
        "mask_param": "Apply bitwise mask to parameter",
        "report_prm": "Report parameter value",
        "new_report": "Start new report section",
        "get": "Get user input",
        "get_read": "Read user input result",
        "get_passwd": "Get password input",
        "set_dscrpt": "Set test description",
        "quit&run": "Quit current and run another TPS",
        "dec_failur": "Decrement failure counter",
        "push_param": "Push parameters for multi-param command",
        "tst_loop": "Loop measurement test",
        "op_linear": "Linear arithmetic operation on parameters",
    }
    return instructions.get(func_name, f"OTM built-in: {func_name}")


def parse_test_file(filepath, mapping):
    """Parse a single TXT_OUTPUT file into a structured test recipe."""
    functions_map = mapping.get("functions", {})

    steps = []
    test_number = None
    test_remarks = []
    variables_used = set()
    devices_used = set()
    pins_used = set()
    measurement_points = []
    wrapper_count = 0
    otm_flow_count = 0
    pending_count = 0
    unresolvable_count = 0

    with open(filepath, "r", encoding="utf-8") as f:
        for line_num, line in enumerate(f, 1):
            line = line.rstrip("\n")
            if not line.strip():
                continue

            func_name, raw_params, result = parse_line(line)
            if not func_name:
                continue

            func_info = functions_map.get(func_name)
            step = build_step(line_num, func_name, raw_params, result, func_info)
            steps.append(step)

            # Track statistics
            cat = step.get("category", "unknown")
            if cat == "wrapper":
                wrapper_count += 1
            elif cat == "otm_flow":
                otm_flow_count += 1
            elif cat == "wrapper_pending":
                pending_count += 1
            elif cat == "unresolvable":
                unresolvable_count += 1

            # Extract test number from 'test' function
            if func_name == "test":
                p1 = raw_params[0] if raw_params else ""
                if p1 and p1 not in ("", "EMPTY"):
                    test_number = p1

            # Collect remarks for test description
            if func_name == "remark":
                remark_text = raw_params[0] if raw_params else ""
                if remark_text and not remark_text.startswith("-") and not remark_text.startswith("="):
                    test_remarks.append(remark_text)

            # Track variables
            for p in raw_params:
                if p and p in KNOWN_VARIABLES:
                    variables_used.add(p)
            if result and result in KNOWN_VARIABLES:
                variables_used.add(result)

            # Track devices
            for p in raw_params:
                if p and (p in KNOWN_DEVICES or p.startswith("dmm") or p.startswith("DMM")):
                    devices_used.add(p)

            # Track pins
            for p in raw_params:
                if p and p.startswith("A-J"):
                    pins_used.add(p)

            # Track measurement points
            if func_name == "comp_param":
                measurement_points.append({
                    "step": line_num,
                    "function": "comp_param",
                    "expected": raw_params[0] if raw_params else None,
                    "tolerance_type": raw_params[1] if len(raw_params) > 1 else None,
                    "tolerance": raw_params[2] if len(raw_params) > 2 else None,
                    "measured_variable": raw_params[3] if len(raw_params) > 3 else None,
                    "pass_criteria": result,
                })
            elif func_name == "tst":
                measurement_points.append({
                    "step": line_num,
                    "function": "tst",
                    "variable": raw_params[0] if raw_params else None,
                    "expected_with_tolerance": raw_params[1] if len(raw_params) > 1 else None,
                    "pass_criteria": result,
                })

    # Determine test purpose from early remarks
    purpose_remarks = [r for r in test_remarks[:5] if len(r) > 5]
    test_purpose = purpose_remarks[0] if purpose_remarks else None

    return {
        "test_file": filepath.name,
        "test_number": test_number,
        "test_purpose": test_purpose,
        "total_steps": len(steps),
        "step_summary": {
            "wrapper_functions": wrapper_count,
            "otm_flow_functions": otm_flow_count,
            "wrapper_pending": pending_count,
            "unresolvable": unresolvable_count,
        },
        "steps": steps,
        "measurement_points": measurement_points,
        "variables_used": sorted(variables_used),
        "devices_used": sorted(devices_used),
        "pins_used": sorted(pins_used),
    }


def main():
    print("=== MASHA Test Sequence Parser ===\n")

    # Load mapping
    print(f"Loading mapping from: {MAPPING_FILE}")
    mapping = load_mapping(MAPPING_FILE)
    print(f"  Loaded {len(mapping.get('functions', {}))} function definitions\n")

    # Determine which files to parse
    if len(sys.argv) > 1:
        test_numbers = sys.argv[1:]
        txt_files = []
        for num in test_numbers:
            path = TXT_OUTPUT_DIR / f"{num}.txt"
            if path.exists():
                txt_files.append(path)
            else:
                print(f"Warning: {path} not found")
    else:
        txt_files = sorted(
            [f for f in TXT_OUTPUT_DIR.glob("*.txt") if f.stem.isdigit()],
            key=lambda f: int(f.stem),
        )

    print(f"Parsing {len(txt_files)} test files...\n")

    # Ensure output directory exists
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # Parse all files
    summary = []
    for txt_file in txt_files:
        try:
            test_data = parse_test_file(txt_file, mapping)

            # Write JSON output
            output_path = OUTPUT_DIR / f"{txt_file.stem}.json"
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(test_data, f, indent=2, ensure_ascii=False)

            summary.append({
                "file": txt_file.name,
                "test_number": test_data["test_number"],
                "steps": test_data["total_steps"],
                "wrapper": test_data["step_summary"]["wrapper_functions"],
                "otm_flow": test_data["step_summary"]["otm_flow_functions"],
                "pending": test_data["step_summary"]["wrapper_pending"],
                "measurements": len(test_data["measurement_points"]),
                "purpose": test_data.get("test_purpose", ""),
            })

            print(f"  {txt_file.name:10s} -> {output_path.name:10s}  "
                  f"(steps={test_data['total_steps']:3d}, "
                  f"wrapper={test_data['step_summary']['wrapper_functions']:3d}, "
                  f"measures={len(test_data['measurement_points']):2d})")

        except Exception as e:
            print(f"  ERROR parsing {txt_file.name}: {e}")

    # Write summary file
    summary_path = OUTPUT_DIR / "_summary.json"
    with open(summary_path, "w", encoding="utf-8") as f:
        json.dump({
            "total_tests": len(summary),
            "total_steps": sum(s["steps"] for s in summary),
            "total_wrapper_calls": sum(s["wrapper"] for s in summary),
            "total_measurements": sum(s["measurements"] for s in summary),
            "tests": summary,
        }, f, indent=2, ensure_ascii=False)

    print(f"\n  Summary written to: {summary_path}")
    print(f"\n=== Parsed {len(summary)} test files ===")
    print(f"  Total steps: {sum(s['steps'] for s in summary)}")
    print(f"  Total wrapper calls: {sum(s['wrapper'] for s in summary)}")
    print(f"  Total measurement points: {sum(s['measurements'] for s in summary)}")


if __name__ == "__main__":
    main()
