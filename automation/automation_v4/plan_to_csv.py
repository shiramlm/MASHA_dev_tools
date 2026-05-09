"""V4 Pipeline — Stage 1: Parse step plans into CSV files.

Multi-format parser — detects table layout per test section and normalizes.

Usage:
    python automation_v4/plan_to_csv.py 64 65 75
    python automation_v4/plan_to_csv.py --all
    python automation_v4/plan_to_csv.py --list          # List parseable tests

Reads test step plans from automation_v4/all_step_plans.md and generates
CSV files in automation_v4/stage3_csv/output/.

Self-contained — no imports from automation/.
"""

import re
import csv
import sys
from pathlib import Path
from datetime import datetime

SCRIPT_DIR = Path(__file__).resolve().parent
PLANS_FILE = SCRIPT_DIR / "all_step_plans.md"
OUTPUT_DIR = SCRIPT_DIR / "stage3_csv" / "output"

# ═══════════════════════════════════════════════════════════════════
# Constants
# ═══════════════════════════════════════════════════════════════════

DLL_WRAPPER = r"\MASHA\MASHA_Wrapper.dll"
DLL_SYSTEM = r"\SystemSteps\SystemSteps.dll"
NAMESPACE = "MASHA_Wrapper"

CLASS_MAP = {
    "SystemFunctions": f"{NAMESPACE}.SystemFunctions",
    "InitFunctions": f"{NAMESPACE}.SystemFunctions",  # alias
    "DmmFunctions": f"{NAMESPACE}.DmmFunctions",
    "MeasurementFunctions": f"{NAMESPACE}.MeasurementFunctions",
    "MatrixFunctions": f"{NAMESPACE}.MatrixFunctions",
    "SwitchingFunctions": f"{NAMESPACE}.MatrixFunctions",  # alias
    "YahabFunctions": f"{NAMESPACE}.YahabFunctions",
    "DigitalFunctions": f"{NAMESPACE}.DigitalFunctions",
    "PowerSupplyFunctions": f"{NAMESPACE}.PowerSupplyFunctions",
    "ServoFunctions": f"{NAMESPACE}.ServoFunctions",
    "AnalogOutputFunctions": f"{NAMESPACE}.AnalogOutputFunctions",
    "ScopeFunctions": f"{NAMESPACE}.ScopeFunctions",
    "SerialFunctions": f"{NAMESPACE}.SerialFunctions",
    "CounterFunctions": f"{NAMESPACE}.CounterFunctions",
    "GalFunctions": f"{NAMESPACE}.GalFunctions",
    "ScuFunctions": f"{NAMESPACE}.ScuFunctions",
    "BusFunctions": f"{NAMESPACE}.BusFunctions",
    "ResolverFunctions": f"{NAMESPACE}.ResolverFunctions",
    # System steps
    "SystemSteps": "TestExecutive.SystemSteps",
    "TestExecutive.SystemSteps": "TestExecutive.SystemSteps",
    "MessagesBoxes": "TestExecutive.MessagesBoxes",
    "Math": "TestExecutive.Math",
    "TestExecutive.Math": "TestExecutive.Math",
    "Progressbar": "TestExecutive.Progressbar",
}

FUNC_SIGNATURES = {
    "idr": "idr(System.String, System.String, System.String, System.String)",
    "IdrClrFlg": "IdrClrFlg(System.String, System.String, System.String, System.String)",
    "DMM_SETUP": "DMM_SETUP(System.String, System.String, System.String)",
    "DMM_READ": "DMM_READ()",
    "CON_MAT": "CON_MAT(System.String, System.String, System.String)",
    "DISCON_MAT": "DISCON_MAT(System.String, System.String, System.String)",
    "CON": "CON(System.String)",
    "DISCON": "DISCON(System.String)",
    "TST_YAHAB": "TST_YAHAB(System.String, System.String, System.String, System.String)",
    "RD_DIGITAL": "RD_DIGITAL(System.String, System.String)",
    "WR_DIGITAL": "WR_DIGITAL(System.String, System.String, System.String)",
    "CON_PS_HP": "CON_PS_HP(System.String, System.String, System.String, System.String)",
    "DCON_PS_HP": "DCON_PS_HP()",
    "PS_V_SET": "PS_V_SET(System.String)",
    "PS_I_SET": "PS_I_SET(System.String)",
    "PS_READ": "PS_READ(System.String, Double ByRef)",
    "CON_READ": "CON_READ()",
    "SCOP_SETUP": "SCOP_SETUP(System.String, System.String, System.String, System.String)",
    "SCOP_READ": "SCOP_READ()",
    "START_SCOP": "START_SCOP()",
    "RESET": "RESET(System.String)",
    "RESET_COMM": "RESET_COMM()",
    "INIT_SLOOP": "INIT_SLOOP()",
    "RS422_DIS": "RS422_DIS()",
    "store_mes": "store_mes(System.String, System.String, System.String, System.String)",
    "comp_param": "comp_param(System.String, System.String, System.String, System.String, System.String)",
    "run": "run(System.String, System.String, System.String, System.String)",
    "SERVO_MUX": "SERVO_MUX(System.String, System.String)",
    "SERVO_CAL": "SERVO_CAL(System.String, System.String)",
    "SERVO_GAIN": "SERVO_GAIN(System.String, System.String)",
    "CON_AO_DC": "CON_AO_DC(System.String, System.String)",
    "DCON_AO_DC": "DCON_AO_DC(System.String)",
    "DCON_AO_AC": "DCON_AO_AC()",
    "CON_AO_AC": "CON_AO_AC(System.String, System.String, System.String)",
    "SPEC_INIT": "SPEC_INIT(System.String, System.String)",
    "BODE_GAL": "BODE_GAL(System.String, System.String)",
    # System steps
    "Wait": "Wait(Double, System.String, Byte, TestExecutive.SystemSteps+ProgessTypes, TestExecutive.SystemSteps+CountTypes, Byte)",
    "InfoMessage": "InfoMessage(System.String, System.String, System.String, System.String, Double, Int32, System.String, Double, Int32, System.String, System.String, Double, Int32, Int32, Int32, Byte, Int32, Int32, Int32, System.String, System.String, Int32, Int32, Int32, Int32, Double)",
    "SetValue": "SetValue(Double)",
    "GetValue": "GetValue(Double ByRef)",
    "Add": "Add(Double, Double, Double ByRef)",
    "Sub": "Sub(Double, Double, Double ByRef)",
    "Mul": "Mul(Double, Double, Double ByRef)",
    "Div": "Div(Double, Double, Double ByRef)",
}

UNIT_MAP = {
    "VOLT": 1, "VDC": 1, "VAC": 1, "V": 1,
    "AMPER": 2, "A": 2,
    "HZ": 3, "HEZ": 3,
    "SEC": 4,
    "MSEC": 5,
    "USEC": 6,
    "%": 7,
    "RAD": 8,
    "MRAD": 9,
    "OHM": 11,
    "MVOLT": 12,
    "BULEAN": 0,
    "INT": 0,
    "HEX": 0,
}

INFOMESSAGE_DEFAULTS = [
    ("formCaption", "Message", "String"),
    ("message", "", "String"),
    ("Img", "", "String"),
    ("font", "Tahoma", "String"),
    ("fontSize", "16", "Double"),
    ("okBtnText", "1", "Int32"),
    ("btn2", "", "String"),
    ("btn2Font", "0", "Double"),
    ("btn2Text", "0", "Int32"),
    ("btn3", "", "String"),
    ("btn4", "", "String"),
    ("btn4Font", "0", "Double"),
    ("BackColor", "0", "Int32"),
    ("FontColor", "0", "Int32"),
    ("Alignment", "0", "Int32"),
    ("MessageFontBold", "1", "Byte"),
    ("FormWidth", "0", "Int32"),
    ("FormHeight", "0", "Int32"),
    ("MessageFontSize", "0", "Int32"),
    ("Image1Path", "", "String"),
    ("Image2Path", "", "String"),
    ("Image1Width", "0", "Int32"),
    ("Image1Height", "0", "Int32"),
    ("Image2Width", "0", "Int32"),
    ("Image2Height", "0", "Int32"),
    ("Timer", "0", "Double"),
]

WAIT_DEFAULTS = [
    ("intervalSec", "0", "Double"),
    ("caption", "", "String"),
    ("showProgressBar", "0", "Byte"),
    ("progessType", "0", "Int32"),
    ("countType", "0", "Int32"),
    ("showElapsedTime", "0", "Byte"),
]


# ═══════════════════════════════════════════════════════════════════
# Format Detection
# ═══════════════════════════════════════════════════════════════════

def detect_format(header_cells):
    """Detect table format from header cells.
    Returns format name and column mapping dict.
    """
    h = "|".join(c.lower().strip() for c in header_cells)

    # Format C: 11 cols — Step|OTM Type|DLL/System|Method|P1|P2|P3|P4|Result|Remark|Notes
    if "p1" in h and "p2" in h:
        return "C", {
            "pos": _find_col(header_cells, ["step", "#"]),
            "type": _find_col(header_cells, ["otm type", "type"]),
            "dll": _find_col(header_cells, ["dll / system", "dll/system"]),
            "method": _find_col(header_cells, ["method"]),
            "p1": _find_col(header_cells, ["p1"]),
            "p2": _find_col(header_cells, ["p2"]),
            "p3": _find_col(header_cells, ["p3"]),
            "p4": _find_col(header_cells, ["p4"]),
            "output": _find_col(header_cells, ["result/tol", "result"]),
            "remark": _find_col(header_cells, ["diagnosticremark", "remark"]),
            "notes": _find_col(header_cells, ["notes"]),
        }

    # Format F: 7 cols with separate Criteria column
    if _has_col(header_cells, "criteria") and _has_col(header_cells, "outputs"):
        return "F", {
            "pos": _find_col(header_cells, ["#", "pos", "step"]),
            "type": _find_col(header_cells, ["otm type", "type"]),
            "class_method": _find_col(header_cells, ["dll / class.method", "dll/class.method",
                                                       "dll/class/method"]),
            "inputs": _find_col(header_cells, ["inputs", "params / details", "params"]),
            "output": _find_col(header_cells, ["outputs"]),
            "criteria": _find_col(header_cells, ["criteria"]),
            "remark": _find_col(header_cells, ["diagnosticremark", "remark"]),
        }

    # Format E: # | Type | Function | DLL/Class.Method | Params | Output
    if _has_col(header_cells, "function") and _has_col(header_cells, "type"):
        return "E", {
            "pos": _find_col(header_cells, ["#", "pos", "step"]),
            "type": _find_col(header_cells, ["type"]),
            "function": _find_col(header_cells, ["function"]),
            "class_method": _find_col(header_cells, ["dll/class.method", "dll/class/method"]),
            "inputs": _find_col(header_cells, ["params / details", "params", "inputs"]),
            "output": _find_col(header_cells, ["output / criteria", "output/criteria",
                                                "outputs/criteria"]),
        }

    # Format D: # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagRemark | Notes
    if _has_col(header_cells, "otm type") and _has_col(header_cells, "dll/class/method"):
        return "D", {
            "pos": _find_col(header_cells, ["#", "pos", "step"]),
            "type": _find_col(header_cells, ["otm type"]),
            "class_method": _find_col(header_cells, ["dll/class/method"]),
            "inputs": _find_col(header_cells, ["inputs"]),
            "output": _find_col(header_cells, ["outputs"]),
            "remark": _find_col(header_cells, ["diagnosticremark", "remark"]),
            "notes": _find_col(header_cells, ["notes"]),
        }

    # Format H: Step|OTM Type|DLL/Class/Method|Inputs|Outputs|Notes (no DiagRemark)
    if _has_col(header_cells, "otm type") and _has_col(header_cells, "dll/class/method"):
        return "H", {
            "pos": _find_col(header_cells, ["step", "#", "pos"]),
            "type": _find_col(header_cells, ["otm type"]),
            "class_method": _find_col(header_cells, ["dll/class/method"]),
            "inputs": _find_col(header_cells, ["inputs"]),
            "output": _find_col(header_cells, ["outputs"]),
            "notes": _find_col(header_cells, ["notes"]),
        }

    # Format A/B: Pos | Function | DLL/Class or Class.Method | Inputs | Output | Remark
    # These are 6-column formats
    return "AB", {
        "pos": _find_col(header_cells, ["pos", "step", "#"]),
        "function": _find_col(header_cells, ["function"]),
        "class_method": _find_col(header_cells, ["dll/class", "class.method",
                                                   "dll/class/method"]),
        "inputs": _find_col(header_cells, ["inputs"]),
        "output": _find_col(header_cells, ["outputs/criteria", "output / criteria",
                                            "output/criteria"]),
        "remark": _find_col(header_cells, ["remark"]),
    }


def _find_col(cells, names):
    """Find column index matching any of the given names (case-insensitive)."""
    for i, c in enumerate(cells):
        cl = c.strip().lower()
        for name in names:
            if cl == name or cl == name.replace(" ", ""):
                return i
    return -1


def _has_col(cells, name):
    """Check if header has a column matching name."""
    return _find_col(cells, [name]) >= 0


def _cell(cells, idx):
    """Safely get cell value by index."""
    if idx < 0 or idx >= len(cells):
        return ""
    return cells[idx].strip()


# ═══════════════════════════════════════════════════════════════════
# Row Normalization — converts any format to a common dict
# ═══════════════════════════════════════════════════════════════════

def normalize_row(cells, fmt_name, col_map):
    """Convert a row from any format to a normalized dict with keys:
    pos, function, class_method, inputs_str, output_str, remark, notes, raw_type
    """
    row = {
        "pos": -1,
        "function": "",
        "class_method": "",
        "inputs_str": "",
        "output_str": "",
        "remark": "",
        "notes": "",
        "raw_type": "",
    }

    # Parse position
    pos_str = _cell(cells, col_map.get("pos", -1))
    try:
        row["pos"] = int(pos_str)
    except (ValueError, TypeError):
        return None  # Not a data row (header, separator, sub-row, range)

    if fmt_name == "C":
        # 11-column format: combine DLL/System + Method into class_method
        dll_sys = _cell(cells, col_map.get("dll", -1))
        method = _cell(cells, col_map.get("method", -1))
        raw_type = _cell(cells, col_map.get("type", -1))
        row["raw_type"] = raw_type

        # Combine P1-P4 into inputs string
        p1 = _cell(cells, col_map.get("p1", -1))
        p2 = _cell(cells, col_map.get("p2", -1))
        p3 = _cell(cells, col_map.get("p3", -1))
        p4 = _cell(cells, col_map.get("p4", -1))
        params = [p for p in [p1, p2, p3, p4] if p and p != "--"]
        row["inputs_str"] = ", ".join(f'"{p}"' for p in params) if params else ""

        # Resolve class_method
        if dll_sys and method and dll_sys != "--":
            row["class_method"] = f"{dll_sys}.{method}" if "." not in dll_sys else dll_sys
            if method and method != "--":
                row["function"] = method
        elif method and method != "--":
            row["function"] = method
            row["class_method"] = method

        row["output_str"] = _cell(cells, col_map.get("output", -1))
        row["remark"] = _cell(cells, col_map.get("remark", -1))
        row["notes"] = _cell(cells, col_map.get("notes", -1))

    elif fmt_name == "F":
        # 7-column with separate Criteria column
        raw_type = _cell(cells, col_map.get("type", -1))
        row["raw_type"] = raw_type
        row["class_method"] = _cell(cells, col_map.get("class_method", -1))
        row["inputs_str"] = _cell(cells, col_map.get("inputs", -1))
        out = _cell(cells, col_map.get("output", -1))
        crit = _cell(cells, col_map.get("criteria", -1))
        # Combine output + criteria
        row["output_str"] = f"{out} | {crit}" if crit and crit != "--" else out
        row["remark"] = _cell(cells, col_map.get("remark", -1))

    elif fmt_name == "E":
        # 6-column with Type + Function separate
        raw_type = _cell(cells, col_map.get("type", -1))
        row["raw_type"] = raw_type
        func = _cell(cells, col_map.get("function", -1))
        row["function"] = func
        row["class_method"] = _cell(cells, col_map.get("class_method", -1))
        row["inputs_str"] = _cell(cells, col_map.get("inputs", -1))
        row["output_str"] = _cell(cells, col_map.get("output", -1))

    elif fmt_name in ("D", "H"):
        raw_type = _cell(cells, col_map.get("type", -1))
        row["raw_type"] = raw_type
        row["class_method"] = _cell(cells, col_map.get("class_method", -1))
        row["inputs_str"] = _cell(cells, col_map.get("inputs", -1))
        row["output_str"] = _cell(cells, col_map.get("output", -1))
        row["remark"] = _cell(cells, col_map.get("remark", -1))
        row["notes"] = _cell(cells, col_map.get("notes", -1))

    else:  # AB
        row["function"] = _cell(cells, col_map.get("function", -1))
        row["class_method"] = _cell(cells, col_map.get("class_method", -1))
        row["inputs_str"] = _cell(cells, col_map.get("inputs", -1))
        row["output_str"] = _cell(cells, col_map.get("output", -1))
        row["remark"] = _cell(cells, col_map.get("remark", -1))

    # Clean up dashes
    for key in ("inputs_str", "output_str", "remark", "notes"):
        if row[key] in ("--", "—", "-"):
            row[key] = ""

    # Resolve function name from class_method if not set
    if not row["function"] and row["class_method"]:
        row["function"] = _extract_func_from_class_method(row["class_method"])

    return row


def _extract_func_from_class_method(cm):
    """Extract function name from 'ClassName.FuncName' or 'Namespace.ClassName.FuncName'."""
    if not cm or cm == "--":
        return ""
    parts = cm.replace("(", ".").split(".")
    # Filter out namespace/class prefixes, return last meaningful part
    for p in reversed(parts):
        p = p.strip()
        if p and p not in ("MASHA_Wrapper", "TestExecutive"):
            return p
    return cm.split(".")[-1].strip()


# ═══════════════════════════════════════════════════════════════════
# Class / DLL Resolution
# ═══════════════════════════════════════════════════════════════════

def resolve_class_dll(class_method_str, function_name=""):
    """Resolve class_method string to (dll, full_class, func_name).
    Handles: 'MatrixFunctions.CON_MAT', 'MASHA_Wrapper.SystemFunctions',
             'TestExecutive.SystemSteps', 'SystemSteps.Wait', etc.
    """
    cm = class_method_str.strip()
    if not cm or cm == "--":
        # Fallback: try to resolve from function name alone
        return _resolve_func_only(function_name)

    # Remove any parentheses content
    cm = re.sub(r'\(.*\)', '', cm).strip()

    # Split on dots
    parts = [p.strip() for p in cm.split(".") if p.strip()]

    if len(parts) >= 3:
        # e.g. MASHA_Wrapper.SystemFunctions.idr
        class_part = parts[-2]
        func = parts[-1]
    elif len(parts) == 2:
        class_part = parts[0]
        func = parts[1]
    elif len(parts) == 1:
        # Just a class or function name
        if parts[0] in CLASS_MAP:
            return (DLL_SYSTEM if CLASS_MAP[parts[0]].startswith("TestExecutive") else DLL_WRAPPER,
                    CLASS_MAP[parts[0]], function_name)
        return _resolve_func_only(function_name or parts[0])
    else:
        return _resolve_func_only(function_name)

    # Override func from explicit function_name if provided and different
    if function_name and function_name != func and function_name != "--":
        func = function_name

    full_class = CLASS_MAP.get(class_part, f"{NAMESPACE}.{class_part}")

    if full_class.startswith("TestExecutive."):
        dll = DLL_SYSTEM
    else:
        dll = DLL_WRAPPER

    return dll, full_class, func


def _resolve_func_only(func_name):
    """Resolve function name to DLL/class when no class info available."""
    fn = func_name.strip()
    if not fn:
        return DLL_WRAPPER, "", ""

    # Known mappings
    func_class_map = {
        "idr": "SystemFunctions", "IdrClrFlg": "SystemFunctions",
        "RESET": "SystemFunctions", "RESET_COMM": "SystemFunctions",
        "INIT_SLOOP": "SystemFunctions", "RS422_DIS": "SerialFunctions",
        "DMM_SETUP": "DmmFunctions", "DMM_READ": "DmmFunctions",
        "CON_MAT": "MatrixFunctions", "DISCON_MAT": "MatrixFunctions",
        "CON": "MatrixFunctions", "DISCON": "MatrixFunctions",
        "TST_YAHAB": "YahabFunctions",
        "RD_DIGITAL": "DigitalFunctions", "WR_DIGITAL": "DigitalFunctions",
        "CON_PS_HP": "PowerSupplyFunctions", "DCON_PS_HP": "PowerSupplyFunctions",
        "PS_V_SET": "PowerSupplyFunctions", "PS_I_SET": "PowerSupplyFunctions",
        "PS_READ": "PowerSupplyFunctions",
        "SERVO_MUX": "ServoFunctions", "SERVO_CAL": "ServoFunctions",
        "SERVO_GAIN": "ServoFunctions",
        "CON_AO_DC": "AnalogOutputFunctions", "DCON_AO_DC": "AnalogOutputFunctions",
        "CON_AO_AC": "AnalogOutputFunctions", "DCON_AO_AC": "AnalogOutputFunctions",
        "SCOP_SETUP": "ScopeFunctions", "SCOP_READ": "ScopeFunctions",
        "START_SCOP": "ScopeFunctions",
        "CON_READ": "MeasurementFunctions",
        "SPEC_INIT": "GalFunctions", "BODE_GAL": "GalFunctions",
        "run": "SerialFunctions",
        "store_mes": "MeasurementFunctions",
        "comp_param": "MeasurementFunctions",
        # System steps
        "Wait": "SystemSteps", "InfoMessage": "MessagesBoxes",
        "SetValue": "Math", "GetValue": "SystemSteps",
        "Add": "Math", "Sub": "Math", "Mul": "Math", "Div": "Math",
    }
    short_class = func_class_map.get(fn, "")
    if short_class:
        full_class = CLASS_MAP.get(short_class, f"{NAMESPACE}.{short_class}")
        dll = DLL_SYSTEM if full_class.startswith("TestExecutive.") else DLL_WRAPPER
        return dll, full_class, fn
    return DLL_WRAPPER, "", fn


# ═══════════════════════════════════════════════════════════════════
# Input / Output Parsing
# ═══════════════════════════════════════════════════════════════════

# Plan parameter names → C# DLL parameter names (must match for OTM to bind)
# Global param name fixes (applies to ALL functions)
_FIX_PARAM_NAMES = {
    "expected": "expectedValue",  # RD_DIGITAL
    "arg1": "label",              # idr/IdrClrFlg
    "arg2": "param2",             # idr/IdrClrFlg
    "arg3": "param3",             # idr/IdrClrFlg
    "arg4": "param4",             # idr/IdrClrFlg
    "direction": "bitCount",      # WR_DIGITAL param3
}

# Function-specific param name fixes (only for specific functions)
# Key = (function_name, plan_param_name) → correct DLL param name
_FIX_PARAM_NAMES_BY_FUNC = {
    ("CON", "pin"): "device",
    ("CON", "pins"): "device",
    ("DISCON", "pin"): "device",
    ("DISCON", "pins"): "device",
}


def _clean_pin(value):
    """Clean TXT pin format to OTM format: A-J9/27 → J9-27"""
    if not value:
        return value
    # Strip A- prefix
    v = re.sub(r'^A-', '', value)
    # Replace / with -
    v = v.replace('/', '-')
    # Strip trailing special chars like ( ) -
    v = re.sub(r'[(-]+$', '', v)
    return v

# Fields that contain pin values and need cleaning
_PIN_FIELDS = {"pin", "pin1", "pin2", "device", "channel", "expectedValue"}
# Functions where pin cleaning applies
_PIN_FUNCTIONS = {"CON", "DISCON", "CON_MAT", "DISCON_MAT", "RD_DIGITAL",
                  "WR_DIGITAL", "CON_AO_DC", "DCON_AO_DC", "DCON_AO_AC", "CON_AO_AC"}


def parse_inputs(inputs_str, function_name=""):
    """Parse input parameters from various formats."""
    if not inputs_str or inputs_str in ("—", "--", "-"):
        return []

    inputs = []

    # Format: name="value" pairs
    kv_matches = list(re.finditer(r'(\w+)\s*=\s*"([^"]*)"', inputs_str))
    if kv_matches:
        for m in kv_matches:
            name = m.group(1)
            val = m.group(2)
            # Fix parameter name: first check function-specific, then global
            func_key = (function_name, name)
            if func_key in _FIX_PARAM_NAMES_BY_FUNC:
                name = _FIX_PARAM_NAMES_BY_FUNC[func_key]
            else:
                name = _FIX_PARAM_NAMES.get(name, name)
            # Clean pin values: A-J9/27 → J9-27
            if function_name in _PIN_FUNCTIONS and name in _PIN_FIELDS:
                val = _clean_pin(val)
            inputs.append((name, val, "String"))
        return inputs

    # Format: bare quoted strings: "val1", "val2", ...
    quoted = re.findall(r'"([^"]*)"', inputs_str)
    if quoted:
        param_names = _get_param_names(function_name, len(quoted))
        for i, val in enumerate(quoted):
            name = param_names[i] if i < len(param_names) else f"param{i+1}"
            # Clean pin values
            if function_name in _PIN_FUNCTIONS and name in _PIN_FIELDS:
                val = _clean_pin(val)
            inputs.append((name, val, "String"))
        return inputs

    # Format: Wait — "500 ms", "1 SEC", "200ms", "25s", etc.
    wait_match = re.match(r'^(\d+(?:\.\d+)?)\s*(ms|msec|s|sec|SEC|MIL)?\s*$', inputs_str, re.I)
    if wait_match and function_name in ("Wait", "delay"):
        val = float(wait_match.group(1))
        unit = (wait_match.group(2) or "ms").upper()
        if unit in ("MS", "MSEC", "MIL"):
            val = val / 1000.0
        return [("intervalSec", str(val), "Double")]

    return inputs


def _get_param_names(func_name, count):
    """Get parameter names for a function."""
    param_map = {
        "idr": ["label", "param2", "param3", "param4"],
        "IdrClrFlg": ["label", "param2", "param3", "param4"],
        "DMM_SETUP": ["mode", "range", "resolution"],
        "CON_MAT": ["device", "pin1", "pin2"],
        "DISCON_MAT": ["device", "pin1", "pin2"],
        "CON": ["device"],
        "DISCON": ["device"],
        "TST_YAHAB": ["command", "address", "value", "direction"],
        "RD_DIGITAL": ["pin", "expectedValue"],
        "WR_DIGITAL": ["pin", "value", "bitCount"],
        "CON_PS_HP": ["voltage", "connection", "reference", "currentLimit"],
        "PS_V_SET": ["voltage"],
        "PS_I_SET": ["current"],
        "RESET": ["mode"],
        "SERVO_MUX": ["mux1", "mux2", "mux3", "mux4"],
        "SERVO_CAL": ["channel", "param1", "param2"],
        "SERVO_GAIN": ["channel", "value"],
        "CON_AO_DC": ["channel", "voltage"],
        "DCON_AO_DC": ["channel"],
        "SCOP_SETUP": ["param1", "param2", "param3", "param4"],
        "run": ["param1", "param2", "param3", "param4"],
        "SPEC_INIT": ["file", "param"],
        "BODE_GAL": ["file", "param"],
        "store_mes": ["device", "channel", "index", "variableName"],
        "comp_param": ["param1", "param2", "param3", "param4", "param5"],
    }
    names = param_map.get(func_name, [])
    while len(names) < count:
        names.append(f"param{len(names)+1}")
    return names


def parse_output(output_str, yahab_rows, row_data=None):
    """Parse output/criteria into list of output dicts.
    row_data: the normalized row dict for context.
    """
    outputs = []

    if not output_str:
        output_str = ""

    # Clean
    output_str = output_str.strip()
    if output_str in ("--", "—", "-", ""):
        output_str = ""

    # YAHAB 3-row pattern (from sub-rows)
    if yahab_rows:
        return parse_yahab_outputs(yahab_rows, output_str)

    # Check for store_mes absorption in ALL text fields (output, notes, remark)
    # The var link may be in the Notes column (format C) or output column
    all_text = output_str
    if row_data:
        for field in ("notes", "remark"):
            extra = row_data.get(field, "")
            if extra:
                all_text = f"{all_text} {extra}"

    var_link = _parse_var_link(all_text, row_data)
    if var_link:
        # If we found a var link, also try to extract criteria from output_str
        if output_str and var_link[0].get("comp", 0) == 0:
            criteria = _extract_criteria_from_notes({"output_str": output_str})
            if criteria:
                var_link[0]["mins"] = criteria["mins"]
                var_link[0]["maxs"] = criteria["maxs"]
                var_link[0]["comp"] = 1
                var_link[0]["unit"] = criteria["unit"]
        return var_link

    # Format: "PASS (1<=X<=1)" or "HIGH [1≤X≤1] BULEAN" — handle both ASCII <= and Unicode ≤
    # MUST check before generic [min≤X≤max] pattern!
    pass_match = re.match(r'(PASS|HIGH|LOW)\s*[\(\[]([\d.]+)\s*[≤<=]+\s*X\s*[≤<=]+\s*([\d.]+)[\)\]]\s*(\w+)?',
                          output_str)
    if pass_match:
        label = pass_match.group(1)
        mins = pass_match.group(2)
        maxs = pass_match.group(3)
        unit_name = pass_match.group(4) or ""
        if label in ("HIGH", "LOW"):
            outputs.append(_make_output(
                name="<-- RetVal", display=label, typ="String",
                mins=label, maxs=label, comp=1, record=1, compact=1, is_ret=1,
            ))
        else:
            unit_id = UNIT_MAP.get(unit_name, UNIT_MAP.get("BULEAN", 0))
            outputs.append(_make_output(
                name="<-- RetVal", display="result", typ="Double",
                mins=mins, maxs=maxs, comp=1, record=1, compact=1,
                unit=unit_id, is_ret=1,
            ))
        return outputs

    # RetVal with criteria: various formats
    # Format: "RetVal: [min≤X≤max] UNIT, DisplayName=..."
    retval_match = re.search(r'\[([^≤\]]+)≤X≤([^≤\]]+)\]\s*(\w+)?', output_str)
    if retval_match:
        mins = retval_match.group(1).strip()
        maxs = retval_match.group(2).strip()
        unit_name = retval_match.group(3) or ""
        unit_id = UNIT_MAP.get(unit_name, 0)
        display = _extract_display_name(output_str) or "result"
        outputs.append(_make_output(
            name="<-- RetVal", display=display, typ="Double",
            mins=mins, maxs=maxs, comp=1, record=1, compact=1,
            unit=unit_id, is_ret=1,
        ))
        return outputs

    # Format: "criteria OK (-99999999<=X<=999999999 INT)"
    ok_match = re.search(r'(-?\d+)\s*<=\s*X\s*<=\s*(-?\d+)\s*(\w+)?', output_str)
    if ok_match:
        mins = ok_match.group(1)
        maxs = ok_match.group(2)
        unit_name = ok_match.group(3) or ""
        unit_id = UNIT_MAP.get(unit_name, 0)
        outputs.append(_make_output(
            name="<-- RetVal", display="result", typ="Double",
            mins=mins, maxs=maxs, comp=1, record=1, compact=1,
            unit=unit_id, is_ret=1,
        ))
        return outputs

    # Format: "[min, max] UNIT" (comma-separated)
    bracket_match = re.search(r'\[([^,\]]+),\s*([^\]]+)\]\s*(\w+)?', output_str)
    if bracket_match:
        mins = bracket_match.group(1).strip()
        maxs = bracket_match.group(2).strip()
        unit_name = bracket_match.group(3) or ""
        unit_id = UNIT_MAP.get(unit_name, 0)
        display = _extract_display_name(output_str) or "result"
        outputs.append(_make_output(
            name="<-- RetVal", display=display, typ="Double",
            mins=mins, maxs=maxs, comp=1, record=1, compact=1,
            unit=unit_id, is_ret=1,
        ))
        return outputs

    # Format: "WRITE, 3 rows, Status=OK" (TST_YAHAB shorthand)
    if "3 rows" in output_str.lower() or "yahabresult" in output_str.lower():
        return _parse_yahab_shorthand(output_str)

    return outputs


def _parse_var_link(output_str, row_data):
    """Parse store_mes absorbed output: 'VARNAME (LocalVar)' or 'VARNAME (GlobalVar)'."""
    if not output_str:
        return None

    # Format: "OFFSET (GlobalVar)" or "measured H (LocalVar)"
    gv_match = re.search(r'(\S+(?:\s+\S+)?)\s*\(GlobalVar\)', output_str)
    lv_match = re.search(r'(\S+(?:\s+\S+)?)\s*\(LocalVar\)', output_str)

    # Also: "RetVal -> varname (LocalVar); DisplayName=..."
    arrow_match = re.search(r'RetVal\s*->\s*(.+?)\s*\((LocalVar|GlobalVar)\)', output_str)

    if arrow_match:
        var_name = arrow_match.group(1).strip()
        var_type = arrow_match.group(2)
        display = _extract_display_name(output_str) or var_name
        # Also extract criteria from the rest
        criteria = _extract_criteria_from_notes(row_data) if row_data else None
        out = _make_output(
            name="<-- RetVal", display=display, typ="Double",
            mins=criteria["mins"] if criteria else "",
            maxs=criteria["maxs"] if criteria else "",
            comp=1 if criteria else 0,
            record=1, compact=1, unit=criteria["unit"] if criteria else 0,
            is_ret=1,
        )
        out["_local_var"] = var_name if var_type == "LocalVar" else ""
        out["_global_var"] = var_name if var_type == "GlobalVar" else ""
        return [out]

    if gv_match:
        var_name = gv_match.group(1).strip()
        display = _extract_display_name(output_str) or var_name
        out = _make_output(
            name="<-- RetVal", display=display, typ="Double",
            comp=0, record=1, compact=1, is_ret=1,
        )
        out["_global_var"] = var_name
        return [out]

    if lv_match:
        var_name = lv_match.group(1).strip()
        display = _extract_display_name(output_str) or var_name
        out = _make_output(
            name="<-- RetVal", display=display, typ="Double",
            comp=0, record=1, compact=1, is_ret=1,
        )
        out["_local_var"] = var_name
        return [out]

    return None


def _extract_criteria_from_notes(row_data):
    """Extract criteria [min, max] UNIT from notes/output/remark fields."""
    if not row_data:
        return None
    # Check multiple fields for criteria patterns
    for field in ("output_str", "notes", "remark"):
        text = row_data.get(field, "")
        if not text:
            continue
        # [min≤X≤max] UNIT
        m = re.search(r'\[([^≤\]]+)≤X≤([^≤\]]+)\]\s*(\w+)?', text)
        if m:
            return {"mins": m.group(1).strip(), "maxs": m.group(2).strip(),
                    "unit": UNIT_MAP.get(m.group(3) or "", 0)}
        # [min, max] UNIT
        m = re.search(r'\[([^,\]]+),\s*([^\]]+)\]\s*(\w+)?', text)
        if m:
            return {"mins": m.group(1).strip(), "maxs": m.group(2).strip(),
                    "unit": UNIT_MAP.get(m.group(3) or "", 0)}
        # min<=X<=max
        m = re.search(r'(-?[\d.]+)\s*<=\s*X\s*<=\s*(-?[\d.]+)\s*(\w+)?', text)
        if m:
            return {"mins": m.group(1), "maxs": m.group(2),
                    "unit": UNIT_MAP.get(m.group(3) or "", 0)}
    return None


def _extract_display_name(text):
    """Extract DisplayName="..." from text."""
    m = re.search(r'DisplayName="([^"]*)"', text)
    return m.group(1) if m else ""


# Functions that return via ByRef out parameter (not return value)
# Output Name must be "result", Type must be "Double&", IsReturnValue=0
BYREF_FUNCTIONS = {"GetValue", "Add", "Sub", "Mul", "Div", "SetValue"}


def _make_output(name="<-- RetVal", display="result", typ="Double",
                 mins="", maxs="", comp=0, record=0, compact=0,
                 status=0, visible=1, is_ret=1, unit=0):
    """Create a standardized output dict."""
    return {
        "name": name, "display": display, "type": typ,
        "mins": str(mins) if mins != "" else "",
        "maxs": str(maxs) if maxs != "" else "",
        "comp": comp, "record": record, "compact": compact,
        "status": status, "visible": visible if comp else 0,
        "is_ret": is_ret, "unit": unit,
        "min_phrase": "NA", "max_phrase": "NA",
        "_local_var": "", "_global_var": "",
    }


def _parse_yahab_shorthand(output_str):
    """Parse TST_YAHAB shorthand like 'WRITE, 3 rows, Status=OK' or 'YahabResult: OK'."""
    outputs = []

    # Row 1: YahabResult parent (always hidden)
    outputs.append(_make_output(
        name="<-- RetVal", display="Result", typ="YahabResult",
        comp=0, record=0, compact=0, visible=0, is_ret=1,
    ))

    # Row 2: Status
    outputs.append(_make_output(
        name="<-- RetVal/Status", display="Status", typ="String",
        mins="OK", maxs="OK", comp=1, record=1, compact=1, is_ret=0,
    ))

    # Row 3: Value — hex criteria go on Row 2 (String), NOT Row 3 (Double)
    hex_match = re.search(r'\$([0-9A-Fa-f]+)', output_str)
    if hex_match and "WRITE" not in output_str.upper():
        hex_val = f"${hex_match.group(1)}"
        # Move hex to Row 2 (Status)
        outputs[1]["mins"] = hex_val
        outputs[1]["maxs"] = hex_val
        # Row 3: visible, records value, NO criteria
        outputs.append(_make_output(
            name="<-- RetVal/Value", display="Value", typ="Double",
            comp=0, record=1, compact=1, is_ret=0,
        ))
    elif "WRITE" in output_str.upper():
        outputs.append(_make_output(
            name="<-- RetVal/Value", display="Value", typ="Double",
            comp=0, record=0, compact=0, visible=0, is_ret=0,
        ))
    else:
        outputs.append(_make_output(
            name="<-- RetVal/Value", display="Value", typ="Double",
            comp=0, record=1, compact=1, is_ret=0,
        ))

    return outputs


def parse_yahab_outputs(yahab_rows, output_str=""):
    """Parse YAHAB ↳ Row lines into 3 output rows."""
    outputs = []

    for row_line in yahab_rows:
        cells = [c.strip() for c in row_line.split("|")]
        # Find the cell with ↳ Row
        row_text = ""
        criteria_text = ""
        for i, c in enumerate(cells):
            if "↳ Row" in c or "Row 1" in c or "Row 2" in c or "Row 3" in c:
                row_text = c
                criteria_text = cells[i + 1] if i + 1 < len(cells) else ""
                break

        if "Row 1" in row_text or "YahabResult" in row_text:
            outputs.append(_make_output(
                name="<-- RetVal", display="Result", typ="YahabResult",
                comp=0, record=0, compact=0, visible=0, is_ret=1,
            ))
        elif "Row 2" in row_text or "Status" in row_text:
            # Check for non-OK expected values
            mins_match = re.search(r'VarMins="?([^",\s]+)"?', criteria_text)
            maxs_match = re.search(r'VarMaxs="?([^",\s]+)"?', criteria_text)
            mins_val = mins_match.group(1) if mins_match else "OK"
            maxs_val = maxs_match.group(1) if maxs_match else "OK"
            outputs.append(_make_output(
                name="<-- RetVal/Status", display="Status", typ="String",
                mins=mins_val, maxs=maxs_val,
                comp=1, record=1, compact=1, is_ret=0,
            ))
        elif "Row 3" in row_text or "Value" in row_text:
            if "hidden" in criteria_text.lower() or "write" in criteria_text.lower():
                outputs.append(_make_output(
                    name="<-- RetVal/Value", display="Value", typ="Double",
                    comp=0, record=0, compact=0, visible=0, is_ret=0,
                ))
            else:
                mins_match = re.search(r'VarMins=([^,\s]+)', criteria_text)
                maxs_match = re.search(r'VarMaxs=([^,\s]+)', criteria_text)
                unit_match = re.search(r'unit=(\w+)', criteria_text)
                mins = mins_match.group(1) if mins_match else ""
                maxs = maxs_match.group(1) if maxs_match else ""
                unit_name = unit_match.group(1) if unit_match else ""
                unit_id = UNIT_MAP.get(unit_name, 0)
                record = 1 if "Record=1" in criteria_text else 0
                compact = 1 if "CompactReport=1" in criteria_text else 0
                lv_match = re.search(r'LocalVar\s*=\s*(\S+)', criteria_text)

                # CRITICAL: hex criteria ($xxxx) are STRINGS — they CANNOT go on
                # Row 3 (Double type). Move them to Row 2 (Status, String type).
                # Row 3 just records the numeric value without criteria.
                is_hex = (mins.startswith("$") if mins else False)
                if is_hex:
                    # Move hex criteria to Row 2 (find and update it)
                    for prev_out in outputs:
                        if prev_out["name"] == "<-- RetVal/Status":
                            prev_out["mins"] = mins
                            prev_out["maxs"] = maxs
                            break
                    # Row 3: visible, records value, but NO criteria
                    out = _make_output(
                        name="<-- RetVal/Value", display="Value", typ="Double",
                        comp=0, record=record or 1, compact=compact or 1,
                        is_ret=0, unit=unit_id,
                    )
                else:
                    # Numeric criteria (non-hex) can stay on Row 3
                    out = _make_output(
                        name="<-- RetVal/Value", display="Value", typ="Double",
                        mins=mins, maxs=maxs, comp=1 if mins else 0,
                        record=record or 1, compact=compact or 1,
                        is_ret=0, unit=unit_id,
                    )
                if lv_match:
                    out["_local_var"] = lv_match.group(1)
                outputs.append(out)

    # If we didn't get 3 rows, pad
    while len(outputs) < 3:
        if len(outputs) == 0:
            outputs.append(_make_output(
                name="<-- RetVal", display="Result", typ="YahabResult",
                comp=0, record=0, compact=0, visible=0, is_ret=1,
            ))
        elif len(outputs) == 1:
            outputs.append(_make_output(
                name="<-- RetVal/Status", display="Status", typ="String",
                mins="OK", maxs="OK", comp=1, record=1, compact=1, is_ret=0,
            ))
        elif len(outputs) == 2:
            outputs.append(_make_output(
                name="<-- RetVal/Value", display="Value", typ="Double",
                comp=0, record=0, compact=0, visible=0, is_ret=0,
            ))

    return outputs


# ═══════════════════════════════════════════════════════════════════
# Special Step Type Detection
# ═══════════════════════════════════════════════════════════════════

def _clean_remark(text):
    """Clean remark text for OTM compatibility.
    - Remove parenthesized plan annotations like (MASK absorbed)
    - Replace em-dash and other special chars with plain dash
    - Strip double-quotes
    - Strip separator chars (***,---,===)
    """
    if not text:
        return ""
    # Replace em-dash, en-dash with plain dash
    text = text.replace("\u2014", "-").replace("\u2013", "-")
    # Remove ALL parenthesized content — OTM interprets () as function signature
    text = re.sub(r'\s*\([^)]*\)', '', text)
    # Also strip any remaining unmatched ( or )
    text = text.replace('(', '').replace(')', '')
    # Strip double-quotes
    text = text.replace('"', '')
    # Strip separator chars
    text = re.sub(r'[*]{2,}|[-]{3,}|[=]{3,}', '', text)
    # Strip any remaining non-ASCII characters (Hebrew, special Unicode)
    text = text.encode('ascii', 'replace').decode('ascii').replace('?', '')
    return text.strip()


def classify_step(row):
    """Classify a normalized row into step type info.
    Returns dict with: step_type, is_system, is_flow, is_math, is_skip, etc.
    """
    func = row["function"].lower().strip()
    cm = row["class_method"].lower().strip()
    raw_type = row["raw_type"].lower().strip()
    inputs = row["inputs_str"].lower().strip()
    notes = row["notes"].lower().strip()

    info = {
        "step_type": 0,  # 0=normal DLL, 13=SubTest
        "is_system": False,
        "is_flow": False,
        "is_math": False,
        "is_skip": False,
        "is_wait": False,
        "is_infomsg": False,
        "is_setvalue": False,
        "is_getvalue": False,
        "is_store_mes_absorbed": False,
        "is_disabled": False,
        "math_op": "",       # "Add", "Sub", "Mul", "Div"
    }

    # Skip rows
    if func in ("skip", "--", "") and "skip" in raw_type:
        info["is_skip"] = True
        return info

    # comp_param absorbed — NOT a step, criteria go on previous step's output
    if "comp_param" in func or "comp_param" in raw_type:
        info["is_skip"] = True
        return info

    # screen NO STOP — skip entirely (status display, no operator action)
    if "screen" in func and ("skipped" in raw_type or "skip" in notes or "no stop" in func or "no stop" in inputs):
        info["is_skip"] = True
        return info
    if "screen 50" in func:
        info["is_skip"] = True
        return info

    # Flow control
    if func in ("if", "endif", "else", "goto", "while", "endwhile", "label") or \
       raw_type in ("flow",) or "↳ goto" in func or "goto" in func.lower():
        info["is_flow"] = True
        info["is_skip"] = True  # Flow control not yet supported — skip
        return info

    if "**[l" in func.lower() or "label" in raw_type:
        info["is_flow"] = True
        info["is_skip"] = True
        return info

    # Disabled steps
    if "disabled" in func or "disabled" in raw_type:
        info["is_disabled"] = True
        info["is_skip"] = True
        return info

    # Return/end
    if "(return)" in func or func == "return":
        info["is_skip"] = True
        return info

    # Wait / delay
    if func in ("wait", "delay") or "wait" in cm:
        info["is_wait"] = True
        info["is_system"] = True
        return info

    # Math operations — check func, cm, AND raw_type
    for op in ("add", "sub", "mul", "div"):
        if f"math.{op}" in func or f"math.{op}" in cm or func == op or \
           f"math.{op}" in raw_type:
            info["is_math"] = True
            info["math_op"] = op.capitalize()
            info["is_system"] = True
            return info

    # SetValue
    if "setvalue" in func.lower() or "setvalue" in cm.lower():
        info["is_setvalue"] = True
        info["is_system"] = True
        return info

    # GetValue
    if "getvalue" in func or "getvalue" in cm or "getvalue" in raw_type or \
       (raw_type == "otm flow" and "getvalue" in cm):
        info["is_getvalue"] = True
        info["is_system"] = True
        return info

    # InfoMessage / SubTest
    if "infomessage" in func.lower() or "infomessage" in cm.lower() or \
       func == "infomessage" or raw_type == "infomessage":
        info["is_infomsg"] = True
        info["is_system"] = True
        # Check if it's a SubTest
        if "subtest" in cm.lower() or "subtest" in raw_type.lower() or \
           "call" in notes:
            info["step_type"] = 0  # Keep as InfoMessage for now
        return info

    # store_mes absorbed
    if "store_mes absorbed" in raw_type or "store_mes absorbed" in cm:
        info["is_store_mes_absorbed"] = True

    return info


# ═══════════════════════════════════════════════════════════════════
# LocalVars Extraction
# ═══════════════════════════════════════════════════════════════════

def parse_localvars(section):
    """Extract LocalVar names from test section header or ### LocalVars subsection."""
    names = []

    # Pattern 1: "LocalVars: name1, name2, name3" in header line
    m = re.search(r'LocalVars:\s*(.+)', section, re.MULTILINE)
    if m:
        raw = m.group(1).strip()
        if raw.lower() in ("none", "(none)", "—", "--", ""):
            return []
        # Split by comma, strip parenthetical notes
        for part in raw.split(","):
            name = re.sub(r'\s*\(.*?\)\s*', '', part).strip()
            if name and name.lower() not in ("none", ""):
                names.append(name)

    # Pattern 2: "### LocalVars" section
    lv_section = re.search(r'###\s*LocalVars\s*\n(.+?)(?=\n###|\n---|\Z)', section, re.DOTALL)
    if lv_section and not names:
        raw = lv_section.group(1).strip()
        for part in raw.split(","):
            name = re.sub(r'\s*\(.*?\)\s*', '', part).strip()
            if name and name.lower() not in ("none", ""):
                names.append(name)

    return names


# ═══════════════════════════════════════════════════════════════════
# Math Operation Parsing
# ═══════════════════════════════════════════════════════════════════

def parse_math_inputs(inputs_str, math_op):
    """Parse Math.Add/Sub inputs: 'var1, var2 -> result' or 'value1=X, value2=Y, result=Z'."""
    # Format: "value1=MEASURED, value2=OFFSET1, result=RESULT-END"
    kv = dict(re.findall(r'(\w+)\s*=\s*(\S+)', inputs_str))
    if "value1" in kv:
        return kv.get("value1", ""), kv.get("value2", ""), kv.get("result", "")

    # Format: "RG-RESULT, OFFSET -> RESULT-END"
    arrow_match = re.match(r'(.+?)\s*->\s*(\S+)', inputs_str)
    if arrow_match:
        operands = [x.strip() for x in arrow_match.group(1).split(",")]
        result = arrow_match.group(2).strip()
        return operands[0] if operands else "", operands[1] if len(operands) > 1 else "", result

    # Format: "measured H | measured L | MEASURED" (pipe-separated)
    if "|" in inputs_str:
        parts = [p.strip() for p in inputs_str.split("|")]
        return parts[0] if parts else "", parts[1] if len(parts) > 1 else "", parts[2] if len(parts) > 2 else ""

    # Format: "measured H, measured L, MEASURED" (comma-separated, 3 items)
    parts = [p.strip().strip('"') for p in inputs_str.split(",")]
    if len(parts) >= 3:
        return parts[0], parts[1], parts[2]

    return "", "", ""


def parse_getvalue_input(inputs_str):
    """Parse GetValue input: 'variable="MEASURED"' or 'RESULT-END' or just a var name."""
    # Format: variable="name"
    m = re.search(r'variable\s*=\s*"?([^"]+)"?', inputs_str)
    if m:
        return m.group(1).strip()
    # Just a variable name
    clean = inputs_str.strip().strip('"')
    if clean and clean not in ("--", "—", "-"):
        return clean
    return ""


def parse_getvalue_criteria(output_str, row_data=None):
    """Parse GetValue criteria from output/criteria columns."""
    combined = output_str
    if row_data:
        for field in ("notes", "remark"):
            extra = row_data.get(field, "")
            if extra:
                combined = f"{combined} {extra}"

    # [min, max] UNIT
    m = re.search(r'\[([^,\]]+),\s*([^\]]+)\]\s*(\w+)?', combined)
    if m:
        return m.group(1).strip(), m.group(2).strip(), UNIT_MAP.get(m.group(3) or "", 0)

    # min<=X<=max UNIT
    m = re.search(r'(-?[\d.]+)\s*<=\s*X?\s*<=\s*(-?[\d.]+)\s*(\w+)?', combined)
    if m:
        return m.group(1), m.group(2), UNIT_MAP.get(m.group(3) or "", 0)

    # [min≤X≤max] UNIT
    m = re.search(r'\[([^≤\]]+)≤X≤([^≤\]]+)\]\s*(\w+)?', combined)
    if m:
        return m.group(1).strip(), m.group(2).strip(), UNIT_MAP.get(m.group(3) or "", 0)

    return "", "", 0


# ═══════════════════════════════════════════════════════════════════
# Main Parser
# ═══════════════════════════════════════════════════════════════════

def parse_plans(plans_file, requested_tests=None):
    """Parse all_step_plans.md and extract test sections."""
    with open(plans_file, "r", encoding="utf-8") as f:
        content = f.read()

    sections = re.split(r'(?=^## Test \d+)', content, flags=re.MULTILINE)
    tests = {}
    for section in sections:
        m = re.match(r'^## Test (\d+)', section)
        if not m:
            continue
        test_num = m.group(1)
        if requested_tests and test_num not in requested_tests:
            continue
        tests[test_num] = section
    return tests


def parse_test_section(test_num, section):
    """Parse a single test section into structured data."""
    # Extract step count
    steps_match = re.search(r'Steps:\s*(\d+)', section)
    expected_steps = int(steps_match.group(1)) if steps_match else 0

    # Extract test name
    name_match = re.match(r'## Test \d+ [—–-]+ (.+)', section)
    if not name_match:
        name_match = re.match(r'## Test \d+ -- (.+)', section)
    test_name = f"{test_num}_{name_match.group(1).strip()}" if name_match else f"TEST_{test_num}"

    # Extract LocalVars
    local_var_names = parse_localvars(section)

    # Find table header and detect format
    lines = section.split("\n")
    fmt_name = None
    col_map = None
    header_found = False

    steps = []
    current_step = None
    yahab_rows = []
    warnings = []

    for line_idx, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue

        cells = [c.strip() for c in stripped.split("|")]
        # Remove empty first/last cells from leading/trailing pipes
        if cells and cells[0] == "":
            cells = cells[1:]
        if cells and cells[-1] == "":
            cells = cells[:-1]

        if len(cells) < 3:
            continue

        # Detect header row
        if not header_found:
            first_lower = cells[0].lower().strip()
            if first_lower in ("pos", "step", "#", "---", "-----"):
                if "---" in first_lower:
                    continue  # Separator row
                fmt_name, col_map = detect_format(cells)
                header_found = True
                continue
            continue

        # Skip separator rows (|---|---|...)
        if all(c.replace("-", "").strip() == "" for c in cells):
            continue

        # Check for YAHAB sub-rows (↳)
        if "↳" in stripped:
            yahab_rows.append(stripped)
            continue

        # Check for section headers (bold **)
        if cells[0].strip() == "" and any("**" in c for c in cells):
            continue

        # Check for step ranges (20-45)
        pos_str = cells[col_map.get("pos", 0)] if col_map else cells[0]
        if "-" in pos_str and not pos_str.startswith("-"):
            range_match = re.match(r'^(\d+)\s*-\s*(\d+)$', pos_str.strip())
            if range_match:
                warnings.append(f"Step range {pos_str} — not individually parseable, skipping")
                continue

        # Try to normalize the row
        row = normalize_row(cells, fmt_name, col_map)
        if row is None:
            # Could be a sub-row or unparseable
            if "↳" in stripped or "Row" in stripped:
                yahab_rows.append(stripped)
            continue

        # Flush previous step's YAHAB rows
        if current_step and yahab_rows:
            current_step["yahab_rows"] = yahab_rows
            yahab_rows = []

        current_step = {
            "pos": row["pos"],
            "function": row["function"],
            "class_method": row["class_method"],
            "inputs_str": row["inputs_str"],
            "output_str": row["output_str"],
            "remark": row["remark"],
            "notes": row["notes"],
            "raw_type": row.get("raw_type", ""),
            "yahab_rows": [],
        }
        steps.append(current_step)

    # Flush last step's YAHAB rows
    if current_step and yahab_rows:
        current_step["yahab_rows"] = yahab_rows

    if warnings:
        for w in warnings:
            print(f"    WARNING: {w}")

    return {
        "test_num": test_num,
        "test_name": test_name,
        "expected_steps": expected_steps,
        "steps": steps,
        "local_var_names": local_var_names,
        "format": fmt_name or "unknown",
    }


# ═══════════════════════════════════════════════════════════════════
# CSV Generation
# ═══════════════════════════════════════════════════════════════════

def build_wait_inputs(seconds):
    inputs = []
    for name, default, typ in WAIT_DEFAULTS:
        val = str(seconds) if name == "intervalSec" else default
        inputs.append((name, val, typ))
    return inputs


def build_infomessage_inputs(caption, body):
    inputs = []
    for name, default, typ in INFOMESSAGE_DEFAULTS:
        if name == "formCaption":
            val = caption
        elif name == "message":
            val = body
        else:
            val = default
        inputs.append((name, val, typ))
    return inputs


def generate_csvs(test_data_list):
    """Generate CSV files from parsed test data."""
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    testlist_rows = []
    teststeps_rows = []
    varin_rows = []
    varout_rows = []
    localvars_rows = []
    seqlink_rows = []

    for td in test_data_list:
        test_num = td["test_num"]
        test_name = td["test_name"]
        local_var_names = td.get("local_var_names", [])

        # Build LocalVar name → position mapping
        lv_name_to_pos = {}
        for i, lv_name in enumerate(local_var_names):
            lv_name_to_pos[lv_name] = i
            localvars_rows.append({
                "TestNumber": test_num, "Name": lv_name,
                "VarType": 1, "VarValue": "0.0", "Pos": i,
                "VarPrecision": 1, "UpdateDate": now,
            })

        testlist_rows.append({
            "TestNumber": test_num, "DisplayName": test_name,
            "TestType": 2, "Remark": test_name.split("_", 1)[1] if "_" in test_name else "",
            "UpdateDate": now,
        })

        # Pre-process: absorb comp_param criteria into the previous step
        for i, step in enumerate(td["steps"]):
            func_lower = step["function"].lower()
            if "comp_param" in func_lower or "comp_param" in step.get("raw_type", "").lower():
                # Find the previous non-skip step
                if i > 0:
                    prev = td["steps"][i - 1]
                    # Extract tolerance from comp_param's output/remark
                    criteria = _extract_criteria_from_notes(step)
                    if criteria:
                        prev["_comp_param_mins"] = criteria["mins"]
                        prev["_comp_param_maxs"] = criteria["maxs"]
                        prev["_comp_param_unit"] = criteria["unit"]
                    # Also try from the inputs/remark
                    remark = step.get("remark", "") or step.get("notes", "")
                    if remark:
                        prev["_comp_param_remark"] = remark

        for step in td["steps"]:
            pos = step["pos"]
            func = step["function"]
            class_method = step["class_method"]
            inputs_str = step["inputs_str"]
            output_str = step["output_str"]
            remark = step["remark"]
            notes = step.get("notes", "")

            # Classify step
            info = classify_step(step)

            if info["is_skip"]:
                continue

            # Resolve DLL / Class / Function
            if info["is_wait"]:
                dll, full_class, func_name = DLL_SYSTEM, "TestExecutive.SystemSteps", "Wait"
            elif info["is_math"]:
                dll, full_class, func_name = DLL_SYSTEM, "TestExecutive.Math", info["math_op"]
            elif info["is_setvalue"]:
                dll, full_class, func_name = DLL_SYSTEM, "TestExecutive.Math", "SetValue"
            elif info["is_getvalue"]:
                dll, full_class, func_name = DLL_SYSTEM, "TestExecutive.SystemSteps", "GetValue"
            elif info["is_infomsg"]:
                dll, full_class, func_name = DLL_SYSTEM, "TestExecutive.MessagesBoxes", "InfoMessage"
            else:
                dll, full_class, func_name = resolve_class_dll(class_method, func)

            full_func = FUNC_SIGNATURES.get(func_name, f"{func_name}()")

            # Diagnostic remark — clean for OTM
            diag_remark = _clean_remark(remark) if remark else ""
            diag_active = "True" if diag_remark else "False"

            # Add caption for DMM_READ
            add_caption = 1 if func_name == "DMM_READ" and diag_remark else 0

            # Step name — also cleaned
            step_display = f"{func_name}: {diag_remark}" if diag_remark else func_name

            teststeps_rows.append({
                "TestNumber": test_num, "Pos": pos, "StepActive": 1,
                "StepName": step_display,
                "DllPath": dll, "ClassName": full_class,
                "FunctionName": func_name,
                "FullFunctionName": full_func,
                "StepType": info["step_type"],
                "StepPhase": "NULL", "Condition": "NULL",
                "SubTestNum": 0,
                "DiagnosticRemarkActive": diag_active,
                "DiagnosticRemark": diag_remark,
                "AddCaption2Report": add_caption,
                "ManualFailureAction": 63,
                "FailureMessage": "Step failed.",
                "UpdateDate": now,
            })

            # --- Build Inputs ---
            parsed_inputs = []

            if info["is_wait"]:
                inp = parse_inputs(inputs_str, "Wait")
                if inp:
                    try:
                        sec = float(inp[0][1])
                    except (ValueError, IndexError):
                        # Try to parse raw time string: "200 ms", "1 SEC", etc.
                        wm = re.match(r'(\d+(?:\.\d+)?)\s*(ms|msec|s|sec|mil)?',
                                      inputs_str.strip(), re.I)
                        if wm:
                            sec = float(wm.group(1))
                            unit = (wm.group(2) or "ms").upper()
                            if unit in ("MS", "MSEC", "MIL"):
                                sec = sec / 1000.0
                        else:
                            sec = 0
                else:
                    # Try raw string: "2000", "200 ms", "50 s"
                    wm = re.match(r'(\d+(?:\.\d+)?)\s*(ms|msec|s|sec|mil)?',
                                  inputs_str.strip(), re.I)
                    if wm:
                        sec = float(wm.group(1))
                        unit = (wm.group(2) or "ms").upper()
                        if unit in ("MS", "MSEC", "MIL"):
                            sec = sec / 1000.0
                    else:
                        sec = 0
                parsed_inputs = build_wait_inputs(sec)

            elif info["is_math"]:
                op = info["math_op"]
                val1, val2, result_var = parse_math_inputs(inputs_str, op)
                # Inputs: value1 and value2 linked to LocalVars
                v1_lv = lv_name_to_pos.get(val1, "")
                v2_lv = lv_name_to_pos.get(val2, "")
                for i, (name, val, lv_pos) in enumerate([
                    ("value1", val1, v1_lv),
                    ("value2", val2, v2_lv),
                ]):
                    varin_rows.append({
                        "TestNumber": test_num, "StepPos": pos, "InputPos": i,
                        "Name": name, "DisplayName": name,
                        "VarValue": "0", "VarTypeName": "Double",
                        "GlobalVarId": "", "LocalVarId": "",
                        "LocalVarPos": str(lv_pos) if lv_pos != "" else "",
                        "VarUnit": "", "VarPrecision": 2,
                        "UpdateDate": now,
                    })
                # Output: result linked to LocalVar
                # Check if comp_param was absorbed into this step
                cp_mins = step.get("_comp_param_mins", "")
                cp_maxs = step.get("_comp_param_maxs", "")
                cp_unit = step.get("_comp_param_unit", 0)
                cp_remark = step.get("_comp_param_remark", "")
                has_criteria = bool(cp_mins)
                result_lv = lv_name_to_pos.get(result_var, "")
                varout_rows.append({
                    "TestNumber": test_num, "StepPos": pos, "OutputPos": 0,
                    "Name": "result",
                    "DisplayName": cp_remark or result_var or "result",
                    "VarTypeName": "Double&",
                    "VarMins": cp_mins, "VarMaxs": cp_maxs,
                    "VarComparisonTypes": 1 if has_criteria else 0,
                    "MinPhrase": "NA", "MaxPhrase": "NA",
                    "MinPhraseCompilationFileName": "NA",
                    "MaxPhraseCompilationFileName": "NA",
                    "VarMinsCriteriaVars": 0, "VarMaxsCriteriaVars": 0,
                    "Record": 1 if has_criteria else 0,
                    "CompactReport": 1 if has_criteria else 0,
                    "StatusReport": 0,
                    "VarVisible": 1 if has_criteria else 0,
                    "VarPrecision": 2, "VariableBase": 10,
                    "IsReturnValue": 1,
                    "RecordOnFailure": 0, "ArgOutVarId": 0,
                    "LoopCondition": 0, "VarDescription": "",
                    "VarUnit": cp_unit,
                    "GlobalVarId": "", "LocalVarId": "",
                    "LocalVarPos": str(result_lv) if result_lv != "" else "",
                    "UpdateDate": now,
                })
                continue  # Skip normal input/output processing

            elif info["is_getvalue"]:
                var_name = parse_getvalue_input(inputs_str)
                lv_pos = lv_name_to_pos.get(var_name, "")
                # Single input: value from LocalVar
                varin_rows.append({
                    "TestNumber": test_num, "StepPos": pos, "InputPos": 0,
                    "Name": "value", "DisplayName": "value",
                    "VarValue": "0", "VarTypeName": "Double",
                    "GlobalVarId": "", "LocalVarId": "",
                    "LocalVarPos": str(lv_pos) if lv_pos != "" else "",
                    "VarUnit": "", "VarPrecision": 2,
                    "UpdateDate": now,
                })
                # Output: result with criteria
                mins, maxs, unit_id = parse_getvalue_criteria(output_str, step)
                display = _extract_display_name(output_str + " " + notes) or var_name or "result"
                varout_rows.append({
                    "TestNumber": test_num, "StepPos": pos, "OutputPos": 0,
                    "Name": "result", "DisplayName": display,
                    "VarTypeName": "Double&",
                    "VarMins": mins, "VarMaxs": maxs,
                    "VarComparisonTypes": 1 if mins else 0,
                    "MinPhrase": "NA", "MaxPhrase": "NA",
                    "MinPhraseCompilationFileName": "NA",
                    "MaxPhraseCompilationFileName": "NA",
                    "VarMinsCriteriaVars": 0, "VarMaxsCriteriaVars": 0,
                    "Record": 1, "CompactReport": 1,
                    "StatusReport": 0, "VarVisible": 1,
                    "VarPrecision": 2, "VariableBase": 10,
                    "IsReturnValue": 1,
                    "RecordOnFailure": 0, "ArgOutVarId": 0,
                    "LoopCondition": 0, "VarDescription": "",
                    "VarUnit": unit_id,
                    "GlobalVarId": "", "LocalVarId": "",
                    "LocalVarPos": "",
                    "UpdateDate": now,
                })
                continue  # Skip normal processing

            elif info["is_setvalue"]:
                # Parse variable name and value
                val_match = re.search(r'value\s*=\s*"?([^"]*)"?', inputs_str)
                var_match = re.search(r'variable\s*=\s*"?([^"]*)"?', inputs_str)
                val = val_match.group(1) if val_match else "0"
                var_name = var_match.group(1) if var_match else ""
                # Input: the value
                varin_rows.append({
                    "TestNumber": test_num, "StepPos": pos, "InputPos": 0,
                    "Name": "value", "DisplayName": "value",
                    "VarValue": val, "VarTypeName": "Double",
                    "GlobalVarId": "", "LocalVarId": "",
                    "LocalVarPos": "", "VarUnit": "", "VarPrecision": 2,
                    "UpdateDate": now,
                })
                # Output: result linked to LocalVar
                lv_pos = lv_name_to_pos.get(var_name, "")
                varout_rows.append({
                    "TestNumber": test_num, "StepPos": pos, "OutputPos": 0,
                    "Name": "result", "DisplayName": var_name or "result",
                    "VarTypeName": "Double&",
                    "VarMins": "", "VarMaxs": "", "VarComparisonTypes": 0,
                    "MinPhrase": "NA", "MaxPhrase": "NA",
                    "MinPhraseCompilationFileName": "NA",
                    "MaxPhraseCompilationFileName": "NA",
                    "VarMinsCriteriaVars": 0, "VarMaxsCriteriaVars": 0,
                    "Record": 0, "CompactReport": 0,
                    "StatusReport": 0, "VarVisible": 0,
                    "VarPrecision": 2, "VariableBase": 10,
                    "IsReturnValue": 1,
                    "RecordOnFailure": 0, "ArgOutVarId": 0,
                    "LoopCondition": 0, "VarDescription": "",
                    "VarUnit": 0,
                    "GlobalVarId": "", "LocalVarId": "",
                    "LocalVarPos": str(lv_pos) if lv_pos != "" else "",
                    "UpdateDate": now,
                })
                continue

            elif info["is_infomsg"]:
                caption = ""
                body = ""
                # Try to extract caption/body from inputs
                cap_match = re.search(r'[Cc]aption="([^"]*)"', inputs_str)
                body_match = re.search(r'[Bb]ody="([^"]*)"', inputs_str)
                if cap_match:
                    caption = cap_match.group(1)
                if body_match:
                    body = body_match.group(1)
                if not caption:
                    # Use first quoted string as caption
                    quoted = re.findall(r'"([^"]*)"', inputs_str)
                    if quoted:
                        caption = quoted[0]
                        body = quoted[1] if len(quoted) > 1 else ""
                parsed_inputs = build_infomessage_inputs(caption, body)

            else:
                # Normal DLL function
                parsed_inputs = parse_inputs(inputs_str, func_name)

            # Write inputs
            for i, (inp_name, inp_val, inp_type) in enumerate(parsed_inputs):
                varin_rows.append({
                    "TestNumber": test_num, "StepPos": pos, "InputPos": i,
                    "Name": inp_name, "DisplayName": inp_name,
                    "VarValue": inp_val, "VarTypeName": inp_type,
                    "GlobalVarId": "", "LocalVarId": "",
                    "LocalVarPos": "",
                    "VarUnit": "", "VarPrecision": 2,
                    "UpdateDate": now,
                })

            # --- Build Outputs ---
            parsed_outputs = parse_output(output_str, step.get("yahab_rows", []), step)
            for j, out in enumerate(parsed_outputs):
                lv_pos = ""
                lv_name = out.get("_local_var", "")
                gv_name = out.get("_global_var", "")
                # Try LocalVar first, then fall back to GlobalVar name in LocalVars
                if lv_name and lv_name in lv_name_to_pos:
                    lv_pos = str(lv_name_to_pos[lv_name])
                elif gv_name and gv_name in lv_name_to_pos:
                    lv_pos = str(lv_name_to_pos[gv_name])

                varout_rows.append({
                    "TestNumber": test_num, "StepPos": pos, "OutputPos": j,
                    "Name": out["name"], "DisplayName": out["display"],
                    "VarTypeName": out["type"],
                    "VarMins": out["mins"], "VarMaxs": out["maxs"],
                    "VarComparisonTypes": out["comp"],
                    "MinPhrase": out["min_phrase"], "MaxPhrase": out["max_phrase"],
                    "MinPhraseCompilationFileName": "NA",
                    "MaxPhraseCompilationFileName": "NA",
                    "VarMinsCriteriaVars": 0, "VarMaxsCriteriaVars": 0,
                    "Record": out["record"], "CompactReport": out["compact"],
                    "StatusReport": out["status"], "VarVisible": out.get("visible", 1),
                    "VarPrecision": 2, "VariableBase": 10,
                    "IsReturnValue": out["is_ret"],
                    "RecordOnFailure": 0, "ArgOutVarId": 0,
                    "LoopCondition": 0, "VarDescription": "",
                    "VarUnit": out["unit"],
                    "GlobalVarId": "", "LocalVarId": "",
                    "LocalVarPos": lv_pos,
                    "UpdateDate": now,
                })

        seqlink_rows.append({
            "TestNumber": test_num, "SequenceId": 1, "Pos": "",
            "TestDisplayName": test_name, "UpdateDate": now,
        })

    # Write CSVs
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    def write_csv_file(filename, rows, fieldnames=None):
        path = OUTPUT_DIR / filename
        if not rows:
            with open(path, "w", newline="", encoding="utf-8-sig") as f:
                f.write("")
            print(f"  {filename}: 0 rows")
            return
        if fieldnames is None:
            fieldnames = list(rows[0].keys())
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
        print(f"  {filename}: {len(rows)} rows")

    print(f"\nWriting CSVs to {OUTPUT_DIR}/")
    write_csv_file("TestList.csv", testlist_rows)
    write_csv_file("TestSteps.csv", teststeps_rows)
    write_csv_file("StepVariablesIn.csv", varin_rows)
    write_csv_file("StepVariablesOut.csv", varout_rows)
    write_csv_file("LocalVars.csv", localvars_rows)
    write_csv_file("SequenceTestsLink.csv", seqlink_rows)


# ═══════════════════════════════════════════════════════════════════
# Main
# ═══════════════════════════════════════════════════════════════════

def main():
    if len(sys.argv) < 2:
        print("Usage: python plan_to_csv.py <test_numbers...> [--all] [--list]")
        return 1

    list_mode = "--list" in sys.argv

    if not PLANS_FILE.exists():
        print(f"ERROR: {PLANS_FILE} not found")
        return 1

    if list_mode:
        tests = parse_plans(PLANS_FILE)
        print(f"Tests with plans in {PLANS_FILE.name}: {len(tests)}")
        for tn in sorted(tests.keys(), key=int):
            section = tests[tn]
            name_m = re.match(r'## Test \d+ [—–-]+ (.+)', section) or \
                     re.match(r'## Test \d+ -- (.+)', section)
            name = name_m.group(1).strip() if name_m else "?"
            steps_m = re.search(r'Steps:\s*(\d+)', section)
            steps_c = steps_m.group(1) if steps_m else "?"
            lv = parse_localvars(section)
            lv_str = f"  LocalVars: {', '.join(lv)}" if lv else ""
            print(f"  {tn:>4}: {name} ({steps_c} steps){lv_str}")
        return 0

    requested = None
    if "--all" not in sys.argv:
        requested = set(a for a in sys.argv[1:] if a.isdigit())

    print(f"Parsing step plans from {PLANS_FILE.name}")
    tests = parse_plans(PLANS_FILE, requested)

    if not tests:
        print("No matching tests found in step plans")
        return 1

    test_data_list = []
    for test_num in sorted(tests.keys(), key=int):
        td = parse_test_section(test_num, tests[test_num])
        actual = len(td["steps"])
        expected = td["expected_steps"]
        fmt = td["format"]
        lv = td["local_var_names"]
        lv_str = f"  LV: {', '.join(lv)}" if lv else ""
        skipped = expected - actual if expected > actual else 0
        status = "OK" if actual == expected else f"MISMATCH ({actual} vs {expected})"
        if skipped > 0:
            status += f" [{skipped} skipped]"
        print(f"  Test {test_num}: {td['test_name']} — {actual} steps [{fmt}] {status}{lv_str}")
        test_data_list.append(td)

    generate_csvs(test_data_list)
    print(f"\nDone! {len(test_data_list)} test(s) processed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
