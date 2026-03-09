"""
Generate OTM Mirror Excel - 1:1 reflection of OTM database structure.

Each test = one tab, each OTM step = one row.
Includes validation flags for issues that need human review.

Usage:
    python reports/generate_otm_mirror.py                          # All 142 tests
    python reports/generate_otm_mirror.py --test 19 20 21 22 23    # Specific tests
    python reports/generate_otm_mirror.py --output custom.xlsx     # Custom output
    python reports/generate_otm_mirror.py --test 19 --validate     # Show validation issues
"""

import json
import re
import sys
import argparse
from pathlib import Path

try:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
except ImportError:
    print("ERROR: openpyxl not installed. Run: pip install openpyxl")
    sys.exit(1)

# === Paths ===
BASE_DIR = Path(__file__).resolve().parent.parent
AUTOMATION_DIR = BASE_DIR / "automation"
TESTS_DIR = AUTOMATION_DIR / "tests"
MAPPING_FILE = AUTOMATION_DIR / "function_mapping.json"
TOLERANCE_FILE = AUTOMATION_DIR / "tolerance_mapping.json"
NAMES_FILE = AUTOMATION_DIR / "all_sequence_names_en.json"
OUTPUT_FILE = Path(__file__).resolve().parent / "MASHA_OTM_Mirror.xlsx"

# === OTM Constants (from create_otm_test.py) ===
OTM_DLL_PATH = r"\MASHA\MASHA_Wrapper.dll"
SYSTEM_DLL = r"\SystemSteps\SystemSteps.dll"
NAMESPACE = "MASHA_Wrapper"
RETURN_VALUE_FUNCTIONS = {"DMM_READ", "SCOP_READ"}
SKIP_FUNCTIONS = {"IdrClrFlg", "idr", "test_end"}

# Unit map: tolerance unit name -> OTM UnitList ID
UNIT_MAP = {
    "VOLT": 1, "VDC": 1, "VAC": 1,
    "SEC": 4,
    "HZ": 3,
    "%": 7,
    "OHM": 10,  # Ohm unit ID in OTM
    "BULEAN": 0,
}

# C# method signatures (from create_otm_test.py)
CS_SIGNATURES = {
    "CON_PS_HP": [("voltage", "System.String"), ("connection", "System.String"),
                  ("reference", "System.String"), ("currentLimit", "System.String")],
    "DCON_PS_HP": [],
    "CON_PS": [("supply_name", "System.String"), ("voltage", "Double")],
    "DCON_PS": [("supply", "System.String")],
    "PS_V_SET": [("voltage", "System.String")],
    "PS_I_SET": [("current", "System.String")],
    "PS_READ": [("param", "System.String"), ("result", "Double&")],
    "CON_10V": [("connector", "System.String")],
    "DISCON_10V": [("connector", "System.String")],
    "CON_DO_10": [("param1", "System.String"), ("param2", "System.String")],
    "CON_VREF": [("resolver", "System.String"), ("reference", "System.String"), ("enable", "System.String")],
    "RO_SET": [("resolver", "System.String"), ("voltage", "System.String"), ("angle", "System.String")],
    "DMM_SETUP": [("mode", "System.String"), ("range", "System.String"), ("resolution", "System.String")],
    "DMM_READ": [],
    "CON_MAT": [("device", "System.String"), ("pin1", "System.String"), ("pin2", "System.String")],
    "DISCON_MAT": [("device", "System.String"), ("pin1", "System.String"), ("pin2", "System.String")],
    "CON": [("device", "System.String")],
    "DISCON": [("device", "System.String")],
    "comp_param": [("expected", "System.String"), ("toleranceType", "System.String"),
                   ("tolerance", "System.String"), ("measured", "System.String"), ("pass", "Boolean&")],
    "tst": [("variable", "System.String"), ("expectedWithTolerance", "System.String"), ("pass", "Boolean&")],
    "store_mes": [("device", "System.String"), ("channel", "System.String"),
                  ("index", "System.String"), ("variableName", "System.String")],
    "TST_YAHAB": [("command", "System.String"), ("address", "System.String"),
                  ("value", "System.String"), ("direction", "System.String"), ("result", "System.String&")],
    "WR_DIGITAL": [("pin", "System.String"), ("value", "System.String"), ("bitCount", "System.String")],
    "RD_DIGITAL": [("pin", "System.String"), ("result", "System.String&")],
    "SCOP_SETUP": [("channel", "System.String"), ("voltageRange", "System.String"),
                   ("timeBase", "System.String"), ("coupling", "System.String")],
    "SCOP_READ": [("channel", "System.String"), ("measureType", "System.String"),
                  ("threshold", "System.String"), ("edge", "System.String")],
    "START_SCOP": [("channel", "System.String"), ("triggerLevel", "System.String"),
                   ("triggerSlope", "System.String")],
    "SERVO_GAIN": [("channel", "System.String"), ("gain", "System.String")],
    "SERVO_MUX": [("mux1", "System.String"), ("mux2", "System.String"),
                  ("mux3", "System.String"), ("mux4", "System.String")],
    "SERVO_CAL": [("channel", "System.String"), ("param1", "System.String"), ("param2", "System.String")],
    "CON_AO_DC": [("channel", "System.String"), ("voltage", "System.String")],
    "DCON_AO_DC": [("channel", "System.String")],
    "CON_AO_AC": [("amplitude", "System.String"), ("frequency", "System.String")],
    "DCON_AO_AC": [("channel", "System.String")],
    "AO_SET": [("pin", "System.String"), ("voltage", "System.String")],
    "TC_SETUP": [("mode", "System.String"), ("levelA", "System.String"),
                 ("levelB", "System.String"), ("programCode", "System.String")],
    "TC_READ": [("result", "Double&")],
    "SET_DG_PLS": [("target", "System.String"), ("bitCount", "System.String"),
                   ("level", "System.String"), ("duration", "System.String")],
    "RESET": [("mode", "System.String")],
    "RESET_COMM": [],
    "INIT_SLOOP": [],
}

# Screen messages (from create_otm_test.py)
SCREEN_MESSAGES = {
    "15": {"caption": "status display", "body": "status display", "remark": "status display"},
    "40": {"caption": "Switch ON", "body": "connect input voltage 24V to J8", "remark": "connect input voltage 24V to J8, switch ON"},
    "41": {"caption": "switch OFF", "body": "Disconnect input voltage 24V to J8", "remark": "switch OFF"},
    "44": {"caption": "connect cables", "body": "connect cables", "remark": "connect cables"},
    "49": {"caption": "disconnect cables", "body": "disconnect cables", "remark": "disconnect cables"},
    "50": {"caption": "status display", "body": "status display", "remark": "status display"},
    "82": {"caption": "gyro elevation control setup", "body": "gyro elevation control setup", "remark": "gyro elevation control setup"},
    "83": {"caption": "gyro azimuth control setup", "body": "gyro azimuth control setup", "remark": "gyro azimuth control setup"},
}

# InfoMessage signature
INFOMESSAGE_FULL_SIGNATURE = (
    "InfoMessage(System.String, System.String, System.String, System.String, "
    "Double, Int32, System.String, Double, Int32, System.String, System.String, "
    "Double, Int32, Int32, Int32, Byte, Int32, Int32, Int32, System.String, "
    "System.String, Int32, Int32, Int32, Int32, Double)"
)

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

DMM_MODE_NAMES = {
    "VDC": "DC Voltage", "VAC": "AC Voltage",
    "OHM": "2-Wire Resistance", "R-2-WIRES": "2-Wire Resistance",
    "OHMF": "4-Wire Resistance", "R-4-WIRES": "4-Wire Resistance",
    "IDC": "DC Current", "IAC": "AC Current", "FREQ": "Frequency",
}


# === Helpers ===

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def _is_separator(text):
    stripped = text.strip()
    if not stripped:
        return True
    return all(c in "-=* " for c in stripped)


def _build_full_function_name(func_name):
    sig = CS_SIGNATURES.get(func_name)
    if sig is not None:
        input_types = [t for _, t in sig if not t.endswith("&")]
        return f"{func_name}({', '.join(input_types)})"
    return f"{func_name}()"


def _map_param_names(func_name, generic_inputs):
    sig = CS_SIGNATURES.get(func_name)
    if not sig:
        return generic_inputs
    input_params = [(name, typ) for name, typ in sig if not typ.endswith("&")]
    result = []
    for i, inp in enumerate(generic_inputs):
        new_inp = dict(inp)
        old_name = inp.get("name", "")
        if old_name.startswith("pushed_p") or old_name.startswith("param"):
            try:
                idx = int(old_name.replace("pushed_p", "").replace("param", "")) - 1
                if 0 <= idx < len(input_params):
                    new_inp["name"] = input_params[idx][0]
            except ValueError:
                pass
        elif i < len(input_params) and old_name not in [p[0] for p in input_params]:
            new_inp["name"] = input_params[i][0]
        result.append(new_inp)
    return result


def _resolve_tolerance(expected_result, tolerances):
    if not expected_result or expected_result == "OK":
        return None
    tol = tolerances.get(expected_result)
    if not tol:
        return None
    try:
        tol_min = float(tol["lower"])
        tol_max = float(tol["upper"])
    except (ValueError, TypeError):
        return None
    units = tol.get("units", "")
    unit_id = UNIT_MAP.get(units, 0)
    return {"min": tol_min, "max": tol_max, "units": units, "unit_id": unit_id}


def _otm_output_type(dll_type, is_return_value=False):
    t = dll_type.lower()
    suffix = "" if is_return_value else "&"
    if "double" in t:
        return f"Double{suffix}"
    if "int" in t:
        return f"Int32{suffix}"
    if "bool" in t:
        return "Boolean"
    return "String"


def clean_pin(pin):
    """Clean a pin name: remove 'A-' prefix before J, replace '/' with '-', remove trailing GND.

    Only transforms values that look like actual pin names (A-J pattern).
    Handles compound values like 'SR:A-J1/40'.
    """
    if not pin:
        return pin
    s = pin.strip()
    # Handle SR: prefix (e.g., SR:A-J1/40)
    if s.startswith("SR:"):
        return "SR:" + clean_pin(s[3:])
    # Only clean if it looks like a pin (starts with A-J)
    if not re.match(r'^A-J\d', s):
        return s
    s = s[2:]  # Remove A- prefix
    s = s.replace("/", "-")
    if s.endswith("GND"):
        s = s[:-3]
    return s


def _descriptive_name(func_name, inputs, named_params=None, expected_result="",
                      last_con_mat_pins=None, last_signal_remark="",
                      last_dmm_mode=""):
    """Generate a human-readable step name based on suggested_name_rules_1."""
    params = named_params or {}
    inp_map = {i.get("name", ""): i.get("value", "") for i in inputs}
    fu = func_name.upper()

    # --- System / Init ---
    if fu == "IDRCLRFLG":
        return "Init: Clear Flags"
    if fu == "IDR":
        return "Init: IDR Status"
    if fu == "RESET":
        mode = params.get("param1") or inp_map.get("mode", "") or inp_map.get("param1", "")
        return f"System Reset: {mode}" if mode else "System Reset"
    if fu == "RESET_COMM":
        return "Reset Communications"
    if fu == "INIT_SLOOP":
        return "Init Loop (legacy)"

    # --- DMM ---
    if fu == "DMM_SETUP":
        mode = params.get("mode") or inp_map.get("mode", "")
        rng = params.get("range") or inp_map.get("range", "") or params.get("param2") or inp_map.get("param2", "")
        mode_desc = DMM_MODE_NAMES.get(mode.upper(), mode)
        return f"DMM Setup: {mode_desc} [{rng}]" if rng else f"DMM Setup: {mode_desc}"
    if fu == "DMM_READ":
        signal = last_signal_remark or ""
        if last_con_mat_pins:
            p1 = clean_pin(last_con_mat_pins[0])
            p2 = clean_pin(last_con_mat_pins[1])
            if signal:
                return f"{signal}: {p1} to {p2}"
            return f"{p1} to {p2}"
        if signal:
            mode_desc = DMM_MODE_NAMES.get(last_dmm_mode.upper(), last_dmm_mode) if last_dmm_mode else ""
            if mode_desc:
                return f"{signal}: Measure {mode_desc}"
            return f"{signal}: DMM Read"
        return "DMM Read"

    # --- Power Supply ---
    if fu == "CON_PS_HP":
        voltage = params.get("param1") or inp_map.get("voltage", "") or inp_map.get("param1", "")
        current = params.get("param4") or inp_map.get("currentLimit", "") or inp_map.get("param4", "")
        return f"Power ON: {voltage} @ {current}"
    if fu == "DCON_PS_HP":
        return "Power OFF"
    if fu == "PS_V_SET":
        v = params.get("param1") or inp_map.get("voltage", "") or inp_map.get("param1", "")
        return f"Set Voltage: {v}"
    if fu == "PS_I_SET":
        v = params.get("param1") or inp_map.get("current", "") or inp_map.get("param1", "")
        return f"Set Current: {v}"
    if fu == "PS_READ":
        signal = last_signal_remark or "Output Voltage"
        return f"PS Read: {signal}"
    if fu == "CON_PS":
        supply = params.get("param1") or inp_map.get("supply_name", "") or inp_map.get("param1", "")
        v = params.get("param2") or inp_map.get("voltage", "") or inp_map.get("param2", "")
        return f"PS ON: {supply} @ {v}"
    if fu == "DCON_PS":
        supply = params.get("param1") or inp_map.get("supply", "") or inp_map.get("param1", "")
        return f"PS OFF: {supply}"

    # --- Matrix / Switching ---
    if fu == "CON":
        device = params.get("device") or inp_map.get("device", "")
        return f"Relay ON: {clean_pin(device)}"
    if fu == "DISCON":
        device = params.get("device") or inp_map.get("device", "")
        return f"Relay OFF: {clean_pin(device)}"
    if fu == "CON_MAT":
        pin1 = params.get("pin1") or inp_map.get("pin1", "")
        pin2 = params.get("pin2") or inp_map.get("pin2", "")
        return f"Matrix ON: {clean_pin(pin1)} to {clean_pin(pin2)}"
    if fu == "DISCON_MAT":
        pin1 = params.get("pin1") or inp_map.get("pin1", "")
        pin2 = params.get("pin2") or inp_map.get("pin2", "")
        return f"Matrix OFF: {clean_pin(pin1)} to {clean_pin(pin2)}"

    # --- Analog Output ---
    if fu == "CON_AO_DC":
        ch = params.get("param1") or inp_map.get("channel", "") or inp_map.get("param1", "")
        v = params.get("param2") or inp_map.get("voltage", "") or inp_map.get("param2", "")
        return f"AO DC ON: {clean_pin(ch)} {v}"
    if fu == "DCON_AO_DC":
        ch = params.get("param1") or inp_map.get("channel", "") or inp_map.get("param1", "")
        return f"AO DC OFF: {clean_pin(ch)}"
    if fu == "CON_AO_AC":
        amp = params.get("param1") or inp_map.get("amplitude", "") or inp_map.get("param1", "")
        freq = params.get("param2") or inp_map.get("frequency", "") or inp_map.get("param2", "")
        return f"AO AC ON: {amp} @ {freq}"
    if fu == "DCON_AO_AC":
        ch = params.get("param1") or inp_map.get("channel", "") or inp_map.get("param1", "")
        return f"AO AC OFF: {clean_pin(ch)}"
    if fu == "AO_SET":
        pin = params.get("param1") or inp_map.get("pin", "") or inp_map.get("param1", "")
        v = params.get("param2") or inp_map.get("voltage", "") or inp_map.get("param2", "")
        return f"AO Set: {clean_pin(pin)} {v}"

    # --- Scope ---
    if fu == "SCOP_SETUP":
        ch = params.get("channel") or inp_map.get("channel", "")
        rng = params.get("param2") or inp_map.get("voltageRange", "") or inp_map.get("param2", "")
        coupling = params.get("param4") or inp_map.get("coupling", "") or inp_map.get("param4", "")
        ch_num = re.sub(r'.*CH', '', ch) if ch else ""
        return f"Scope Setup: CH{ch_num} {rng} {coupling}".strip()
    if fu == "SCOP_READ":
        meas = params.get("param2") or inp_map.get("measureType", "") or inp_map.get("param2", "")
        ch = params.get("param1") or inp_map.get("channel", "") or inp_map.get("param1", "")
        ch_num = re.sub(r'.*CH', '', ch) if ch else ""
        signal = last_signal_remark or ""
        if signal:
            return f"Scope {meas}: {signal} [CH{ch_num}]"
        return f"Scope {meas} [CH{ch_num}]"
    if fu == "START_SCOP":
        ch = params.get("param1") or inp_map.get("channel", "") or inp_map.get("param1", "")
        level = params.get("param2") or inp_map.get("triggerLevel", "") or inp_map.get("param2", "")
        ch_num = re.sub(r'.*CH', '', ch) if ch else ""
        return f"Scope Trigger: CH{ch_num} @ {level}"

    # --- Digital I/O ---
    if fu == "WR_DIGITAL":
        pin = params.get("param1") or inp_map.get("pin", "") or inp_map.get("param1", "")
        val = params.get("param2") or inp_map.get("value", "") or inp_map.get("param2", "")
        on_off = "ON" if str(val) == "1" else "OFF" if str(val) == "0" else val
        return f"Digital Write: {clean_pin(pin)} {on_off}"
    if fu == "RD_DIGITAL":
        pin = params.get("param1") or inp_map.get("pin", "") or inp_map.get("param1", "")
        return f"Digital Read: {clean_pin(pin)}"

    # --- Servo ---
    if fu == "SERVO_MUX":
        ch = params.get("param1") or inp_map.get("mux1", "") or inp_map.get("param1", "")
        return f"Servo MUX: {ch}"
    if fu == "SERVO_GAIN":
        ch = params.get("param1") or inp_map.get("channel", "") or inp_map.get("param1", "")
        gain = params.get("param2") or inp_map.get("gain", "") or inp_map.get("param2", "")
        return f"Servo Gain: {ch} = {gain}"
    if fu == "SERVO_CAL":
        ch = params.get("param1") or inp_map.get("channel", "") or inp_map.get("param1", "")
        p1 = params.get("param2") or inp_map.get("param1", "") or inp_map.get("param2", "")
        p2 = params.get("param3") or inp_map.get("param2", "") or inp_map.get("param3", "")
        return f"Servo Cal: {ch} [{p1} to {p2}]"

    # --- Counter / Pulse ---
    if fu == "TC_SETUP":
        mode = params.get("param1") or inp_map.get("mode", "") or inp_map.get("param1", "")
        return f"Counter Setup: {mode}"
    if fu == "TC_READ":
        signal = last_signal_remark or "pulse width"
        return f"Counter Read: {signal}"
    if fu == "SET_DG_PLS":
        target = params.get("param1") or inp_map.get("target", "") or inp_map.get("param1", "")
        dur = params.get("param2") or inp_map.get("bitCount", "") or inp_map.get("param2", "")
        return f"Pulse: {clean_pin(target)} [{dur}]" if dur else f"Pulse: {clean_pin(target)}"

    # --- Resolver ---
    if fu == "RO_SET":
        resolver = params.get("param1") or inp_map.get("resolver", "") or inp_map.get("param1", "")
        v = params.get("param2") or inp_map.get("voltage", "") or inp_map.get("param2", "")
        angle = params.get("param3") or inp_map.get("angle", "") or inp_map.get("param3", "")
        return f"Resolver Set: {resolver} = {v} @ {angle} deg"
    if fu == "CON_VREF":
        resolver = params.get("param1") or inp_map.get("resolver", "") or inp_map.get("param1", "")
        ref = params.get("param2") or inp_map.get("reference", "") or inp_map.get("param2", "")
        return f"Ref Voltage: {resolver} {ref}"
    if fu == "CON_DO_10":
        p1 = params.get("param1") or inp_map.get("param1", "")
        p2 = params.get("param2") or inp_map.get("param2", "")
        return f"10V Interface: {p1} {p2}"

    # --- Measurement checks ---
    if fu == "TST_YAHAB":
        signal = last_signal_remark or ""
        addr = params.get("param2") or inp_map.get("address", "") or inp_map.get("param2", "")
        direction = params.get("param4") or inp_map.get("direction", "") or inp_map.get("param4", "")
        rw = "Read" if direction and direction.upper().startswith("R") else "Write"
        if signal:
            return f"YAHAB {rw} {addr}: {signal}"
        return f"YAHAB {rw} {addr}"
    if fu == "COMP_PARAM":
        expected = params.get("param1") or inp_map.get("expected", "") or inp_map.get("param1", "")
        tol = params.get("param3") or inp_map.get("tolerance", "") or inp_map.get("param3", "")
        signal = last_signal_remark or ""
        if signal:
            return f"{signal}: {expected}+/-{tol}"
        return f"Compare: {expected}+/-{tol}"
    if fu == "TST":
        signal = last_signal_remark or ""
        tol_name = expected_result or ""
        if signal:
            return f"Check {signal} [{tol_name}]" if tol_name else f"Check {signal}"
        return f"Check: {tol_name}" if tol_name else "Check"

    # --- Data / Calculation ---
    if fu == "CALCULATE":
        op = params.get("param1") or inp_map.get("param1", "")
        var1 = params.get("param2") or inp_map.get("param2", "")
        var2 = params.get("param3") or inp_map.get("param3", "")
        op_sym = {"plus": "+", "minus": "-", "multiply": "*", "divide": "/"}.get(op.lower(), op)
        return f"{var1} {op_sym} {var2}"

    return func_name


def _inp_map_get(inputs, key):
    for inp in inputs:
        if inp.get("name") == key:
            return inp.get("value", "")
    return ""


def _format_inputs(inputs):
    """Format inputs list as semicolon-separated string for Excel."""
    PIN_PARAM_NAMES = {"pin1", "pin2", "device", "channel", "pin", "target",
                       "connector", "supply_name"}
    parts = []
    for inp in inputs:
        name = inp.get("name", "?")
        value = str(inp.get("value", ""))
        typ = inp.get("type", "String")
        # Clean pin values
        if name in PIN_PARAM_NAMES or (value.startswith("A-J") and "/" in value):
            value = clean_pin(value)
        parts.append(f"{name}={value}:{typ}")
    return "; ".join(parts)


# === Core: Build OTM steps from JSON recipe ===
# This mirrors build_test_sql() from create_otm_test.py exactly

def build_otm_steps(recipe, tolerances, functions_map):
    """Process JSON recipe into OTM step data (same logic as create_otm_test.py)."""

    # Pre-pass: DMM_READ caption map
    dmm_read_captions = {}
    _last_remark = ""
    for step in recipe.get("steps", []):
        func = step.get("function", "")
        if func == "remark":
            text = step.get("params", {}).get("param1", "").strip()
            if text and not _is_separator(text):
                _last_remark = text
        elif func.upper() == "DMM_READ":
            if _last_remark:
                dmm_read_captions[step.get("line")] = _last_remark

    pos = 0
    steps_data = []
    push_param_buffer = []
    remark_buffer = []
    last_con_mat_pins = None
    last_signal_remark = ""
    last_dmm_mode = ""
    local_vars = {}
    skip_next_tst = False

    all_steps = recipe.get("steps", [])
    for step_idx, step in enumerate(all_steps):
        func_name = step.get("function", "")
        category = step.get("category", "unknown")

        if func_name in SKIP_FUNCTIONS:
            continue
        if category == "otm_flow" and func_name == "call":
            continue
        if skip_next_tst and func_name == "tst":
            skip_next_tst = False
            continue

        # --- store_mes: absorb into preceding DMM_READ ---
        if category == "wrapper" and func_name == "store_mes":
            var_name = step.get("named_params", {}).get("variableName", "")
            if not var_name:
                var_name = step.get("params", {}).get("param4", "")
            if var_name and steps_data:
                if var_name not in local_vars:
                    local_vars[var_name] = len(local_vars)
                for prev in reversed(steps_data):
                    if prev.get("function", "").upper() == "DMM_READ":
                        prev["store_variable"] = var_name
                        prev["local_var_pos"] = local_vars[var_name]
                        break
            remark_buffer = []
            continue

        # --- calculate -> OTM Math.Add/Sub/Mul/Div ---
        elif func_name.lower() == "calculate" and category in ("wrapper_pending", "wrapper"):
            raw_params = step.get("params", {}) if category == "wrapper_pending" else {}
            named = step.get("named_params", {})
            operation = named.get("param1", raw_params.get("param1", "plus")).lower()

            CALC_OP_MAP = {
                "plus": ("Add", "Add(Double, Double, Double ByRef)"),
                "minus": ("Sub", "Sub(Double, Double, Double ByRef)"),
                "multiply": ("Mul", "Mul(Double, Double, Double ByRef)"),
                "divide": ("Div", "Div(Double, Double, Double ByRef)"),
            }
            math_func, math_sig = CALC_OP_MAP.get(operation, ("Add", "Add(Double, Double, Double ByRef)"))

            diag_remark = " | ".join(remark_buffer) if remark_buffer else ""
            remark_buffer = []

            calc_inputs = [
                {"name": "value1", "value": "", "type": "Double"},
                {"name": "value2", "value": "", "type": "Double"},
            ]
            lv_names = sorted(local_vars.keys(), key=lambda k: local_vars[k])
            for i, inp in enumerate(calc_inputs):
                if i < len(lv_names):
                    inp["local_var_pos"] = local_vars[lv_names[i]]

            calc_result = step.get("result", "")
            calc_tolerance = _resolve_tolerance(calc_result, tolerances)
            calc_name = math_func
            for next_step in all_steps[step_idx + 1:]:
                nf = next_step.get("function", "")
                nc = next_step.get("category", "")
                if nf in SKIP_FUNCTIONS or (nc == "otm_flow" and nf == "call"):
                    continue
                if nf == "tst":
                    tst_result = next_step.get("result", "")
                    tst_tol = _resolve_tolerance(tst_result, tolerances)
                    if tst_tol:
                        calc_tolerance = tst_tol
                        calc_result = tst_result
                    calc_name = f"Check {last_signal_remark} [{tst_result}]" if last_signal_remark else (f"Check: {tst_result}" if tst_result else "Check")
                    skip_next_tst = True
                break

            steps_data.append({
                "name": calc_name,
                "dll": SYSTEM_DLL,
                "class": "TestExecutive.Math",
                "function": math_func,
                "full_function": math_sig,
                "inputs": calc_inputs,
                "outputs": [{"name": "result", "type": "Double&"}],
                "expected_result": calc_result,
                "tolerance": calc_tolerance,
                "pos": pos,
                "category": "system",
                "diagnostic_remark": diag_remark,
                "caption": last_signal_remark or "Result",
            })
            push_param_buffer = []
            pos += 1

        # --- wrapper: active DLL step ---
        elif category == "wrapper":
            cls = step.get("class", "")
            method = step.get("method", func_name)
            result = step.get("result", "")
            otm_inst = step.get("otm_instruction", {})

            full_class = otm_inst.get("class", f"{NAMESPACE}.{cls}")
            if full_class and "." not in full_class:
                full_class = f"{NAMESPACE}.{full_class}"
            dll = OTM_DLL_PATH
            func = otm_inst.get("function", method)

            inputs = list(otm_inst.get("inputs", []))
            if push_param_buffer:
                pushed_inputs = [{"name": f"pushed_p{i+1}", "value": v}
                                 for i, v in enumerate(push_param_buffer)]
                inputs = pushed_inputs + inputs
                push_param_buffer = []

            inputs = _map_param_names(func, inputs)
            diag_remark = " | ".join(remark_buffer) if remark_buffer else ""
            remark_buffer = []

            expected = otm_inst.get("expected_result", result)
            tolerance = _resolve_tolerance(expected, tolerances)

            is_dmm_read = func.upper() == "DMM_READ" if func else False
            if is_dmm_read and step.get("line") in dmm_read_captions:
                effective_remark = dmm_read_captions[step.get("line")]
            else:
                effective_remark = diag_remark

            # Track last signal remark
            if effective_remark:
                last_signal_remark = effective_remark

            # Track DMM mode
            if func.upper() == "DMM_SETUP":
                named = step.get("named_params", {})
                last_dmm_mode = named.get("mode") or _inp_map_get(inputs, "mode") or ""

            if func.upper() == "CON_MAT":
                named = step.get("named_params", {})
                p1 = named.get("pin1") or _inp_map_get(inputs, "pin1")
                p2 = named.get("pin2") or _inp_map_get(inputs, "pin2")
                if p1 and p2:
                    last_con_mat_pins = (p1, p2)

            # Build diagnostic_remark with clean pin names for failure identification
            pin_remark = ""
            if last_con_mat_pins:
                pin_remark = f"{clean_pin(last_con_mat_pins[0])}  to  {clean_pin(last_con_mat_pins[1])}"

            desc_name = _descriptive_name(
                func_name, inputs,
                named_params=step.get("named_params"),
                expected_result=expected,
                last_con_mat_pins=last_con_mat_pins,
                last_signal_remark=last_signal_remark,
                last_dmm_mode=last_dmm_mode,
            )

            # Caption = signal remark (for measurement steps)
            caption = ""
            meas_funcs = {"DMM_READ", "PS_READ", "TC_READ", "SCOP_READ", "TST_YAHAB", "COMP_PARAM", "TST"}
            if func.upper() in meas_funcs:
                caption = last_signal_remark or "Result"

            steps_data.append({
                "name": desc_name,
                "dll": dll,
                "class": full_class,
                "function": func,
                "full_function": _build_full_function_name(func),
                "inputs": inputs,
                "outputs": otm_inst.get("outputs", []),
                "expected_result": expected,
                "tolerance": tolerance,
                "pos": pos,
                "category": "wrapper",
                "diagnostic_remark": pin_remark if pin_remark else effective_remark,
                "add_caption": is_dmm_read and bool(effective_remark),
                "caption": caption,
            })
            pos += 1

        # --- wrapper_pending: inactive step ---
        elif category == "wrapper_pending":
            raw_params = step.get("params", {})
            result = step.get("result", "")

            inputs = []
            if push_param_buffer:
                inputs = [{"name": f"pushed_p{i+1}", "value": v}
                          for i, v in enumerate(push_param_buffer)]
                push_param_buffer = []
            for key in sorted(raw_params.keys()):
                val = raw_params[key]
                if val and val != "EMPTY":
                    inputs.append({"name": key, "value": val})

            inputs = _map_param_names(func_name, inputs)
            diag_remark = " | ".join(remark_buffer) if remark_buffer else ""
            remark_buffer = []

            tolerance = _resolve_tolerance(result, tolerances)

            is_dmm_read = func_name.upper() == "DMM_READ"
            if is_dmm_read and step.get("line") in dmm_read_captions:
                effective_remark = dmm_read_captions[step.get("line")]
            else:
                effective_remark = diag_remark

            # Track last signal remark
            if effective_remark:
                last_signal_remark = effective_remark

            # Build diagnostic_remark with clean pin names for failure identification
            pin_remark = ""
            if last_con_mat_pins:
                pin_remark = f"{clean_pin(last_con_mat_pins[0])}  to  {clean_pin(last_con_mat_pins[1])}"

            desc_name = _descriptive_name(
                func_name, inputs,
                named_params=raw_params,
                expected_result=result,
                last_con_mat_pins=last_con_mat_pins,
                last_signal_remark=last_signal_remark,
                last_dmm_mode=last_dmm_mode,
            )

            # Caption = signal remark (for measurement steps)
            caption = ""
            meas_funcs = {"DMM_READ", "PS_READ", "TC_READ", "SCOP_READ", "TST_YAHAB", "COMP_PARAM", "TST"}
            if func_name.upper() in meas_funcs:
                caption = last_signal_remark or "Result"

            steps_data.append({
                "name": f"{desc_name} [PENDING]",
                "dll": OTM_DLL_PATH,
                "class": "",
                "function": func_name,
                "full_function": _build_full_function_name(func_name),
                "inputs": inputs,
                "outputs": [],
                "expected_result": result,
                "tolerance": tolerance,
                "pos": pos,
                "category": "pending",
                "diagnostic_remark": pin_remark if pin_remark else effective_remark,
                "add_caption": is_dmm_read and bool(effective_remark),
                "caption": caption,
            })
            pos += 1

        # --- otm_flow ---
        elif category == "otm_flow":
            if func_name == "push_param":
                params = step.get("params", {})
                for key in sorted(params.keys()):
                    val = params[key]
                    if val and val != "EMPTY":
                        push_param_buffer.append(val)

            elif func_name == "remark":
                remark_text = step.get("params", {}).get("param1", "")
                if remark_text and not _is_separator(remark_text):
                    remark_buffer.append(remark_text.strip())
                    last_signal_remark = remark_text.strip()

            elif func_name == "screen":
                screen_num = step.get("params", {}).get("param1", "")
                screen_mode = step.get("params", {}).get("param2", "")
                msg_info = SCREEN_MESSAGES.get(screen_num)
                if isinstance(msg_info, dict):
                    msg_caption = msg_info["caption"]
                    msg_body = msg_info["body"]
                    msg_remark = msg_info.get("remark", msg_body)
                else:
                    msg_caption = msg_info or f"screen {screen_num}"
                    msg_body = msg_caption
                    msg_remark = msg_caption

                if screen_mode == "IN KEY":
                    diag_remark = " | ".join(remark_buffer) if remark_buffer else ""
                    remark_buffer = []

                    info_inputs = []
                    for p in INFOMESSAGE_DEFAULTS:
                        inp = dict(p)
                        if inp["name"] == "messageCaption":
                            inp["value"] = msg_caption
                        elif inp["name"] == "messageBody":
                            inp["value"] = msg_body
                        info_inputs.append(inp)

                    steps_data.append({
                        "name": "SelectionMessage",
                        "dll": SYSTEM_DLL,
                        "class": "TestExecutive.MessagesBoxes",
                        "function": "InfoMessage",
                        "full_function": INFOMESSAGE_FULL_SIGNATURE,
                        "inputs": info_inputs,
                        "outputs": [],
                        "expected_result": "",
                        "pos": pos,
                        "category": "system",
                        "diagnostic_remark": diag_remark if diag_remark else msg_remark,
                        "caption": "",
                    })
                    pos += 1
                else:
                    if msg_remark and msg_remark != "status display":
                        remark_buffer.append(msg_remark)

            elif func_name == "delay":
                diag_remark = " | ".join(remark_buffer) if remark_buffer else ""
                remark_buffer = []
                delay_params = step.get("params", {})
                unit = delay_params.get("param1", "SEC").upper()
                val = delay_params.get("param2", "1")
                try:
                    interval = float(val)
                    if unit == "MIL":
                        interval = interval / 1000.0
                except ValueError:
                    interval = 1.0
                caption_text = f"Delay: {val}{'ms' if unit == 'MIL' else 's'}"
                steps_data.append({
                    "name": caption_text,
                    "dll": SYSTEM_DLL,
                    "class": "TestExecutive.SystemSteps",
                    "function": "Wait",
                    "full_function": "Wait(Double, System.String, Byte, TestExecutive.SystemSteps+ProgessTypes, TestExecutive.SystemSteps+CountTypes, Byte)",
                    "inputs": [
                        {"name": "intervalSec", "value": str(interval), "type": "Double"},
                        {"name": "caption", "value": caption_text, "type": "String"},
                        {"name": "showProgressbar", "value": "1", "type": "Byte"},
                        {"name": "progressType", "value": "0", "type": "Int32"},
                        {"name": "countType", "value": "0", "type": "Int32"},
                        {"name": "allowTheUserToSkip", "value": "1", "type": "Byte"},
                    ],
                    "outputs": [],
                    "expected_result": "",
                    "pos": pos,
                    "category": "system",
                    "diagnostic_remark": diag_remark,
                    "caption": "",
                })
                pos += 1

    # Renumber positions
    for i, sd in enumerate(steps_data):
        sd["pos"] = i

    return steps_data, local_vars


# === Validation ===

def validate_step(sd, tolerances):
    """Validate a single OTM step, return list of issue strings."""
    issues = []

    # 1. Missing tolerance
    expected = sd.get("expected_result", "")
    if expected and expected != "OK" and not sd.get("tolerance"):
        issues.append(f"MISSING TOLERANCE: '{expected}'")

    # 2. Pending function
    if sd["category"] == "pending":
        issues.append("NOT IMPLEMENTED (wrapper_pending)")

    # 3. Missing signal name on DMM_READ
    func_upper = sd.get("function", "").upper()
    if func_upper == "DMM_READ" and not sd.get("diagnostic_remark"):
        issues.append("NO SIGNAL NAME (no remark before DMM_READ)")

    # 4. Missing parameters (skip intentionally empty ones)
    # InfoMessage has many defaults that are intentionally empty
    # Math.Add reads from LocalVars (value is empty by design)
    skip_empty_params = set()
    if func_upper == "INFOMESSAGE":
        skip_empty_params = {"formCaption", "image", "imagePath", "messageCaptionFontName",
                             "messageBodyFontName", "formTopMost", "formBackColor",
                             "beepIntervalMsec", "beepNumberOfRepetitions",
                             "imageSizeWidth", "imageSizeHeight", "formWidth", "formHeight",
                             "autoCloseTime", "buttonCaption", "buttonFontName",
                             "buttonFontSize", "buttonBackColor", "formPosX", "formPosY",
                             "messageCaptionFontSize", "messageCaptionForeColor",
                             "messageBodyFontSize", "messageBodyForeColor"}
    if func_upper == "ADD":
        skip_empty_params = {"value1", "value2"}  # Read from LocalVars
    for inp in sd.get("inputs", []):
        name = inp.get("name", "?")
        if name in skip_empty_params:
            continue
        val = str(inp.get("value", ""))
        if val in ("?", ""):
            issues.append(f"MISSING PARAM: {name}")

    # 5. InfoMessage with unknown screen
    if func_upper == "INFOMESSAGE":
        for inp in sd.get("inputs", []):
            if inp.get("name") == "messageCaption" and inp.get("value", "").startswith("screen "):
                issues.append("UNKNOWN SCREEN NUMBER (no message mapping)")

    # 6. Empty class for non-pending wrapper step
    if sd["category"] == "wrapper" and not sd.get("class"):
        issues.append("EMPTY CLASS NAME")

    return issues


# === Excel Output ===

HEADER_FILL = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11, name="Calibri")
THIN_BORDER = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin"),
)

CATEGORY_FILLS = {
    "wrapper":  PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid"),  # green
    "system":   PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid"),  # blue
    "pending":  PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid"),  # orange
}
ISSUE_FILL = PatternFill(start_color="FFC7CE", end_color="FFC7CE", fill_type="solid")  # red
PENDING_FONT = Font(italic=True, color="CC0000", name="Calibri")

HEADERS = [
    "#",                    # A - Pos (0-based)
    "StepName",             # B - Human-readable step name
    "Function",             # C - FunctionName
    "Class",                # D - ClassName
    "DLL",                  # E - DllPath
    "Active",               # F - StepActive (1/0)
    "DiagnosticRemark",     # G - Pin names for failure identification
    "Inputs",               # H - Semicolon-separated inputs
    "Output Name",          # I - StepVariablesOut.Name
    "Output DisplayName",   # J - StepVariablesOut.DisplayName
    "VarMins",              # K - Min criteria
    "VarMaxs",              # L - Max criteria
    "Unit",                 # M - Unit name
    "Comparison",           # N - VarComparisonTypes (1/0)
    "Tolerance Name",       # O - Original tolerance name from recipe
    "LOCAL VAR",            # P - store_mes variable name
    "Category",             # Q - wrapper/system/pending
    "Issues",               # R - Validation flags
    "Caption",              # S - Signal remark (from remark buffer)
]
COL_WIDTHS = [5, 36, 16, 30, 30, 7, 30, 50, 16, 24, 10, 10, 8, 10, 14, 14, 10, 40, 24]


def write_headers(ws, row=1):
    for col, h in enumerate(HEADERS, 1):
        cell = ws.cell(row=row, column=col, value=h)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN_BORDER


def build_otm_mirror_sheet(wb, test_num, test_name, recipe, tolerances, functions_map):
    """Create one Excel tab for a test - 1:1 OTM mirror."""
    safe_name = re.sub(r'[\\/?*\[\]:]+', '-', test_name).strip('-')
    sheet_title = f"{test_num}_{safe_name}"[:31]
    ws = wb.create_sheet(title=sheet_title)

    write_headers(ws)
    steps_data, local_vars = build_otm_steps(recipe, tolerances, functions_map)

    total_issues = 0
    for row_idx, sd in enumerate(steps_data):
        excel_row = row_idx + 2  # Row 1 = headers

        # Resolve output fields
        outputs = sd.get("outputs", [])
        tolerance = sd.get("tolerance")
        func_upper = sd.get("function", "").upper()
        is_ret_val = func_upper in RETURN_VALUE_FUNCTIONS

        out_name = ""
        out_display = ""
        var_mins = ""
        var_maxs = ""
        unit_name = ""
        comparison = ""

        if outputs and tolerance:
            out = outputs[0]
            out_name = "<-- RetVal" if is_ret_val else out.get("name", "output1")
            diag = sd.get("diagnostic_remark", "")
            if sd.get("category") == "system":
                out_display = out.get("name", "result")
            else:
                out_display = diag if diag else sd["function"].lower()
            var_mins = tolerance["min"]
            var_maxs = tolerance["max"]
            unit_name = tolerance["units"]
            comparison = 1
        elif outputs:
            out = outputs[0]
            out_name = "<-- RetVal" if is_ret_val else out.get("name", "output1")
            out_display = out_name
        elif sd.get("expected_result") and sd["expected_result"] != "OK" and tolerance:
            var_mins = tolerance["min"]
            var_maxs = tolerance["max"]
            unit_name = tolerance["units"]
            comparison = 1

        # Validate
        issues = validate_step(sd, tolerances)
        total_issues += len(issues)
        issues_str = "; ".join(issues) if issues else ""

        # Format inputs (skip InfoMessage defaults for readability)
        if func_upper == "INFOMESSAGE":
            # Only show caption and body, not all 26 defaults
            key_inputs = [inp for inp in sd.get("inputs", [])
                          if inp.get("name") in ("messageCaption", "messageBody")
                          and inp.get("value")]
            inputs_str = _format_inputs(key_inputs) if key_inputs else "(InfoMessage defaults)"
        else:
            inputs_str = _format_inputs(sd.get("inputs", []))

        step_active = 0 if sd["category"] == "pending" else 1
        local_var = sd.get("store_variable", "")

        data = [
            sd["pos"],                          # A: #
            sd["name"],                         # B: StepName
            sd["function"],                     # C: Function
            sd["class"],                        # D: Class
            sd["dll"],                          # E: DLL
            step_active,                        # F: Active
            sd.get("diagnostic_remark", ""),     # G: DiagnosticRemark (pins for failure)
            inputs_str,                         # H: Inputs
            out_name,                           # I: Output Name
            out_display,                        # J: Output DisplayName
            var_mins,                           # K: VarMins
            var_maxs,                           # L: VarMaxs
            unit_name,                          # M: Unit
            comparison,                         # N: Comparison
            sd.get("expected_result", ""),       # O: Tolerance Name
            local_var,                          # P: LOCAL VAR
            sd["category"],                     # Q: Category
            issues_str,                         # R: Issues
            sd.get("caption", ""),              # S: Caption (signal remark)
        ]

        fill = CATEGORY_FILLS.get(sd["category"])
        is_pending = sd["category"] == "pending"

        for col, val in enumerate(data, 1):
            cell = ws.cell(row=excel_row, column=col, value=val)
            cell.border = THIN_BORDER
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if col == len(data) and issues:  # Issues column
                cell.fill = ISSUE_FILL
                cell.font = Font(color="CC0000", name="Calibri")
            elif fill:
                cell.fill = fill
            if is_pending and col not in (len(data),):
                cell.font = PENDING_FONT

    for idx, w in enumerate(COL_WIDTHS, 1):
        ws.column_dimensions[get_column_letter(idx)].width = w
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = f"A1:{get_column_letter(len(HEADERS))}{len(steps_data) + 1}"

    return len(steps_data), total_issues


def build_index_sheet(wb, test_info_list):
    ws = wb.active
    ws.title = "Index"
    idx_headers = ["Test #", "Test Name", "Steps", "Measurements", "Pending",
                   "Issues", "Status"]
    for col, h in enumerate(idx_headers, 1):
        cell = ws.cell(row=1, column=col, value=h)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN_BORDER

    for i, info in enumerate(test_info_list, 2):
        status = "READY" if info["issues"] == 0 else f"REVIEW ({info['issues']} issues)"
        data = [info["num"], info["name"], info["steps"],
                info["measurements"], info["pending"], info["issues"], status]
        for col, val in enumerate(data, 1):
            cell = ws.cell(row=i, column=col, value=val)
            cell.border = THIN_BORDER
            cell.alignment = Alignment(vertical="top", wrap_text=True)
            if col == 7 and info["issues"] > 0:  # Status column
                cell.fill = ISSUE_FILL

    widths = [8, 32, 8, 12, 10, 8, 22]
    for idx, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(idx)].width = w
    ws.freeze_panes = "A2"


# === Main ===

def main():
    parser = argparse.ArgumentParser(description="Generate OTM Mirror Excel")
    parser.add_argument("--test", nargs="+", type=int, help="Specific test numbers")
    parser.add_argument("--output", type=str, help="Output file path")
    parser.add_argument("--validate", action="store_true", help="Print validation issues to console")
    args = parser.parse_args()

    tolerances_data = load_json(TOLERANCE_FILE)
    tolerances = tolerances_data.get("tolerances", {})
    functions_map = load_json(MAPPING_FILE).get("functions", {})
    names = load_json(NAMES_FILE) if NAMES_FILE.exists() else {}

    if args.test:
        test_files = [TESTS_DIR / f"{n}.json" for n in args.test]
    else:
        test_files = sorted(
            [f for f in TESTS_DIR.glob("*.json") if f.stem.isdigit()],
            key=lambda p: int(p.stem)
        )

    output_path = Path(args.output) if args.output else OUTPUT_FILE
    wb = Workbook()
    test_info_list = []

    for tf in test_files:
        if not tf.exists():
            print(f"  SKIP: {tf.name} not found")
            continue
        test_num = tf.stem
        data = load_json(tf)
        name_entry = names.get(test_num, {})
        test_name = name_entry.get("name_en", data.get("test_purpose", f"TEST_{test_num}"))
        if not test_name:
            test_name = f"TEST_{test_num}"

        print(f"  Processing test {test_num}: {test_name}")
        step_count, issue_count = build_otm_mirror_sheet(
            wb, test_num, test_name, data, tolerances, functions_map
        )

        # Count measurements & pending
        steps_data, _ = build_otm_steps(data, tolerances, functions_map)
        meas_funcs = {"DMM_READ", "PS_READ", "TC_READ", "SCOP_READ", "TST_YAHAB"}
        meas_count = sum(1 for s in steps_data
                         if s["function"].upper() in meas_funcs)
        pending_count = sum(1 for s in steps_data if s["category"] == "pending")

        if args.validate and issue_count > 0:
            print(f"    {issue_count} issues found:")
            for sd in steps_data:
                issues = validate_step(sd, tolerances)
                for iss in issues:
                    print(f"      Step {sd['pos']}: {iss}")

        test_info_list.append({
            "num": int(test_num) if test_num.isdigit() else test_num,
            "name": test_name,
            "steps": step_count,
            "measurements": meas_count,
            "pending": pending_count,
            "issues": issue_count,
        })

    test_info_list.sort(key=lambda x: x["num"] if isinstance(x["num"], int) else 9999)
    build_index_sheet(wb, test_info_list)
    wb.move_sheet("Index", offset=-len(wb.sheetnames) + 1)
    wb.save(str(output_path))
    print(f"\nGenerated: {output_path}")
    print(f"  {len(test_info_list)} tests, {len(wb.sheetnames)} sheets")

    total_issues = sum(t["issues"] for t in test_info_list)
    if total_issues > 0:
        print(f"  {total_issues} total issues need review (use --validate for details)")


if __name__ == "__main__":
    main()
