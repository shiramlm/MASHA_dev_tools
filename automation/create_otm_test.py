"""
create_otm_test.py - Create OTM tests by writing directly to the Access database.

Reads parsed test JSON recipes (from automation/tests/) and inserts them into
the OTM TestsDefinitions.data Access database.

Since the database is Jet 4.0 (32-bit) and Python is 64-bit, this script
generates a PowerShell script and executes it with 32-bit PowerShell.

Usage:
    python create_otm_test.py 31              # Create test 31
    python create_otm_test.py 31 32 33        # Create multiple tests
    python create_otm_test.py --all           # Create all parsed tests
    python create_otm_test.py 31 --dry-run    # Show SQL without executing
    python create_otm_test.py --list          # List existing tests in DB

Target database:
    Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data
"""

import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

# --- Configuration ---
BASE_DIR = Path(__file__).resolve().parent.parent
AUTOMATION_DIR = Path(__file__).resolve().parent
TESTS_DIR = AUTOMATION_DIR / "tests"
MAPPING_FILE = AUTOMATION_DIR / "function_mapping.json"
TOLERANCE_FILE = AUTOMATION_DIR / "tolerance_mapping.json"
SEQUENCE_NAMES_FILE = AUTOMATION_DIR / "all_sequence_names_en.json"

# Database paths
DB_DIR = BASE_DIR / "Orion" / "OTM" / "DB" / "UUTs" / "YAHAB"
DB_FILE = DB_DIR / "YAHAB_TestsDefinitions.data"

# OTM DLL path as it appears on the target machine
OTM_DLL_PATH = r"\MASHA\MASHA_Wrapper.dll"

# Database password (extracted from SystemSteps.dll)
DB_PASSWORD = "Y8&j3*Eq7!OsN#"

# 32-bit PowerShell path
PS32_PATH = r"C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"

# OTM namespace
NAMESPACE = "MASHA_Wrapper"

# Step type constants (from SystemSteps.xml)
STEP_TYPE_NORMAL = 0
STEP_TYPE_FLOW_CONTROL = 1

# Functions whose C# signature returns a value (e.g. public double DMM_READ())
# rather than using an out parameter (e.g. public void PS_READ(string, out double result)).
# OTM represents return values as Name="<-- RetVal", Type="Double" (no & suffix).
# Confirmed from working DEMO test (TestId=23) in reference DB.
RETURN_VALUE_FUNCTIONS = {"DMM_READ", "SCOP_READ", "TST_YAHAB"}

# C# method signatures extracted from MASHA_Wrapper source.
# Maps function name -> list of (paramName, dotnetType) tuples.
# Used to build FullFunctionName and proper StepVariablesIn names.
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
    "DMM_READ": [],  # returns double, no input params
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
                  ("value", "System.String"), ("direction", "System.String")],
    "WR_DIGITAL": [("pin", "System.String"), ("value", "System.String"), ("bitCount", "System.String")],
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
    "IdrClrFlg": [("label", "System.String"), ("param2", "System.String"),
                  ("param3", "System.String"), ("param4", "System.String")],
    "idr": [("label", "System.String"), ("param2", "System.String"),
            ("param3", "System.String"), ("param4", "System.String")],
    "RESET": [("mode", "System.String")],
    "RESET_COMM": [],
    "INIT_SLOOP": [],
    "run": [("programName", "System.String"), ("param2", "System.String"),
            ("param3", "System.String"), ("param4", "System.String")],
    "quit_run": [("programName", "System.String"), ("param2", "System.String"),
                 ("param3", "System.String")],
}


def _build_full_function_name(func_name):
    """Build FullFunctionName with .NET type signature from CS_SIGNATURES.

    e.g. 'CON_PS_HP' -> 'CON_PS_HP(System.String, System.String, System.String, System.String)'
    """
    sig = CS_SIGNATURES.get(func_name)
    if sig is not None:
        # Only include input params (exclude out params marked with &)
        input_types = [t for _, t in sig if not t.endswith("&")]
        return f"{func_name}({', '.join(input_types)})"
    return f"{func_name}()"


def _map_param_names(func_name, generic_inputs):
    """Map generic param names (param1, param2...) to real C# parameter names.

    Returns a new list of input dicts with corrected 'name' fields.
    """
    sig = CS_SIGNATURES.get(func_name)
    if not sig:
        return generic_inputs

    # Only input params (not out params)
    input_params = [(name, typ) for name, typ in sig if not typ.endswith("&")]

    result = []
    for i, inp in enumerate(generic_inputs):
        new_inp = dict(inp)
        old_name = inp.get("name", "")
        # Map pushed_p1/param1 style to real name
        if old_name.startswith("pushed_p") or old_name.startswith("param"):
            try:
                idx = int(old_name.replace("pushed_p", "").replace("param", "")) - 1
                if 0 <= idx < len(input_params):
                    new_inp["name"] = input_params[idx][0]
            except ValueError:
                pass
        elif i < len(input_params) and old_name not in [p[0] for p in input_params]:
            # If name doesn't already match a known param, map by position
            new_inp["name"] = input_params[i][0]
        result.append(new_inp)
    return result


# Screen number to operator message mapping (from TR_yahab and sequence_names.txt)
# IN KEY screens pause for operator action; NO STOP screens are status-only
# caption = short label (from Excel Signal column), body = full instruction
# remark = DiagnosticRemark text shown in OTM step (matches original message intent)
SCREEN_MESSAGES = {
    "15": {"caption": "status display", "body": "status display", "remark": "status display"},
    "40": {"caption": "Switch to OFF", "body": "Move front panel switch to OFF position", "remark": "Move front panel switch to OFF"},
    "41": {"caption": "Switch to ON", "body": "Move front panel switch to ON position", "remark": "Move front panel switch to ON"},
    "42": {"caption": "LED check ON", "body": "Is the LED next to the switch lit? Y/N", "remark": "Check LED is ON"},
    "43": {"caption": "LED check OFF", "body": "Is the LED next to the switch off? Y/N", "remark": "Check LED is OFF"},
    "44": {"caption": "UUT switch OFF", "body": "Move UUT power switch to OFF (upper position)", "remark": "UUT power switch OFF"},
    "49": {"caption": "UUT switch ON", "body": "Move UUT power switch to ON (lower position)", "remark": "UUT power switch ON"},
    "50": {"caption": "status display", "body": "Test in progress... Please wait.", "remark": "status display"},
    "81": {"caption": "Burn ~270s", "body": "After pressing key, firmware burn will take ~270 seconds", "remark": "Firmware burn ~270s"},
    "82": {"caption": "Burn ~110s", "body": "After pressing key, firmware burn will take ~110 seconds", "remark": "Firmware burn ~110s"},
    "83": {"caption": "Burn ~270s", "body": "After pressing key, firmware burn will take ~270 seconds", "remark": "Firmware burn ~270s"},
    "84": {"caption": "Burn ~30s", "body": "After pressing key, firmware burn will take ~30 seconds", "remark": "Firmware burn ~30s"},
}

# OTM System Steps DLL path (from SystemSteps.dll)
SYSTEM_DLL = r"\SystemSteps\SystemSteps.dll"

# Functions/steps to SKIP entirely (legacy markers not needed in OTM)
SKIP_FUNCTIONS = {"test_end", "dummy"}

# InfoMessage default parameters (from reference DB DONE.data)
# These are the 26 input params for TestExecutive.MessagesBoxes.InfoMessage
INFOMESSAGE_DEFAULTS = [
    {"name": "formCaption", "value": "", "type": "String"},
    {"name": "messageCaption", "value": "", "type": "String"},         # <-- filled per screen
    {"name": "messageBody", "value": "", "type": "String"},            # <-- filled per screen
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

# Progressbar.Display parameters (9 inputs) for status display screens (NO STOP)
# TestExecutive.Progressbar.Display — shows progress form with message
PROGRESSBAR_DEFAULTS = [
    {"name": "formCaption", "value": "", "type": "String"},           # <-- filled per screen
    {"name": "message", "value": "", "type": "String"},               # <-- filled per screen
    {"name": "pbMax", "value": "100", "type": "Int32"},
    {"name": "fontSize", "value": "16", "type": "Int32"},
    {"name": "topMost", "value": "False", "type": "Boolean"},
    {"name": "formPosX", "value": "-1", "type": "Int32"},
    {"name": "formPosY", "value": "-1", "type": "Int32"},
    {"name": "formWidth", "value": "-1", "type": "Int32"},
    {"name": "formHeight", "value": "-1", "type": "Int32"},
]

PROGRESSBAR_FULL_SIGNATURE = (
    "Display(System.String, System.String, Int32, Int32, "
    "Boolean, Int32, Int32, Int32, Int32)"
)

# SelectionMessage parameters (44 inputs + 1 out) for Yes/No operator questions
# TestExecutive.MessagesBoxes.SelectionMessage — returns buttonPressed (1=Yes, 2=No)
SELECTIONMESSAGE_DEFAULTS = [
    {"name": "formCaption", "value": "", "type": "String"},
    {"name": "messageCaption", "value": "", "type": "String"},         # <-- filled per screen
    {"name": "messageBody", "value": "", "type": "String"},            # <-- filled per screen
    {"name": "messageCaptionFontName", "value": "Tahoma", "type": "String"},
    {"name": "messageCaptionFontSize", "value": "16", "type": "Int32"},
    {"name": "messageCaptionForeColor", "value": "0", "type": "Int32"},
    {"name": "messageBodyFontName", "value": "Tahoma", "type": "String"},
    {"name": "messageBodyFontSize", "value": "16", "type": "Int32"},
    {"name": "messageBodyForeColor", "value": "0", "type": "Int32"},
    {"name": "button1Caption", "value": "Yes", "type": "String"},
    {"name": "button1FontName", "value": "Tahoma", "type": "String"},
    {"name": "button1FontSize", "value": "9.75", "type": "Double"},
    {"name": "button1BackColor", "value": "16777215", "type": "Int32"},
    {"name": "button2Caption", "value": "No", "type": "String"},
    {"name": "button2FontName", "value": "Tahoma", "type": "String"},
    {"name": "button2FontSize", "value": "9.75", "type": "Double"},
    {"name": "button2BackColor", "value": "16777215", "type": "Int32"},
    {"name": "button3Caption", "value": "-1", "type": "String"},
    {"name": "button3FontName", "value": "Tahoma", "type": "String"},
    {"name": "button3FontSize", "value": "9.75", "type": "Double"},
    {"name": "button3BackColor", "value": "16777215", "type": "Int32"},
    {"name": "button4Caption", "value": "-1", "type": "String"},
    {"name": "button4FontName", "value": "Tahoma", "type": "String"},
    {"name": "button4FontSize", "value": "9.75", "type": "Double"},
    {"name": "button4BackColor", "value": "16777215", "type": "Int32"},
    {"name": "button5Caption", "value": "-1", "type": "String"},
    {"name": "button5FontName", "value": "Tahoma", "type": "String"},
    {"name": "button5FontSize", "value": "9.75", "type": "Double"},
    {"name": "button5BackColor", "value": "16777215", "type": "Int32"},
    {"name": "formPosX", "value": "-1", "type": "Int32"},
    {"name": "formPosY", "value": "-1", "type": "Int32"},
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
    {"name": "autoCloseDefaultButton", "value": "1", "type": "Int32"},
]

SELECTIONMESSAGE_FULL_SIGNATURE = (
    "SelectionMessage(Int32&, System.String, System.String, System.String, "
    "System.String, Int32, Int32, System.String, Int32, Int32, "
    "System.String, System.String, Double, Int32, "
    "System.String, System.String, Double, Int32, "
    "System.String, System.String, Double, Int32, "
    "System.String, System.String, Double, Int32, "
    "System.String, System.String, Double, Int32, "
    "Int32, Int32, Byte, Int32, Int32, Int32, "
    "System.String, System.String, Int32, Int32, Int32, Int32, Double, Int32)"
)

# Map tolerance units to OTM UnitList IDs
UNIT_MAP = {
    "VOLT": 1,
    "SEC": 4,
    "HZ": 3,
    "%": 7,
    "OHM": -1,  # Dynamic - resolved at runtime via $ohmUnitId PS variable
}


def _is_separator(text):
    """Check if a remark is a visual separator line (e.g., '------', '======', '***').

    Returns False for signal names that start with '-' (like '-10V').
    """
    stripped = text.strip()
    if not stripped:
        return True
    return all(c in "-=* " for c in stripped)


def _clean_remark(text):
    """Clean remark text for use as DiagnosticRemark.

    Strips leading/trailing separator characters (*-=), quotes, and
    Hebrew characters (which become ??? in PowerShell).
    Translates known Hebrew phrases to English before stripping.
    Returns empty string for pure separators or pure Hebrew.
    """
    if not text:
        return ""
    import re
    # Strip leading/trailing separator chars and whitespace
    cleaned = text.strip().strip("*-=").strip()
    # Remove all double-quote characters
    cleaned = cleaned.replace('"', '').strip()
    # Translate known Hebrew phrases to English BEFORE stripping
    _heb_translations = {
        "ספק מתח ל": "connect PS to",
        "נתק מתח מה": "disconnect PS from",
        "הפעלה של תוכנת צריבה": "Running firmware burn",
        "קטע סטנדרטי לחיווי תוצאות בדיקה": "Standard results display",
        "קטע סטנדרט": "Standard results",
        "התחלת הקטע": "start of segment",
        "יציה ממתח": "Exit from voltage",
        "אתחול": "Init",
    }
    for heb, eng in _heb_translations.items():
        if heb in cleaned:
            cleaned = cleaned.replace(heb, eng)
    # Remove any remaining Hebrew characters (U+0590-U+05FF)
    cleaned = re.sub(r'[\u0590-\u05FF]+', '', cleaned).strip()
    # Clean up leftover punctuation/whitespace from Hebrew removal
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()
    cleaned = cleaned.strip('-:').strip()
    return cleaned


def inp_map_get(inputs, key):
    """Get a value from an inputs list by name."""
    for inp in inputs:
        if inp.get("name") == key:
            return inp.get("value", "")
    return ""


DMM_MODE_NAMES = {
    "VDC": "DC Voltage",
    "VAC": "AC Voltage",
    "OHM": "2-Wire Resistance",
    "R-2-WIRES": "2-Wire Resistance",
    "OHMF": "4-Wire Resistance",
    "R-4-WIRES": "4-Wire Resistance",
    "IDC": "DC Current",
    "IAC": "AC Current",
    "FREQ": "Frequency",
}


def clean_pin(pin):
    """Clean a pin name: remove 'A-' prefix before J, replace '/' with '-', remove trailing GND.

    Only transforms values that look like actual pin names (A-J pattern).
    Handles compound values like 'SR:A-J1/40' or '+5V(PS-01)'.
    Strips legacy suffixes like '(SR' (Servo Relay designation).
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
    # Strip legacy suffixes like (SR, (SR), (xx
    s = re.sub(r'\([A-Za-z]+\)?$', '', s)
    return s


def _clean_input_value(value):
    """Clean pin names in input parameter values for OTM display.

    Applies clean_pin to values that look like pins (A-J pattern),
    including semicolon-separated multi-pin values like 'A-J3/19;21'.
    Leaves non-pin values (voltages, modes, etc.) unchanged.
    """
    if not value:
        return value
    v = str(value).strip()
    # Check if it looks like a pin value
    if re.match(r'^(SR:)?A-J\d', v):
        return clean_pin(v)
    return v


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

    # --- Serial / Firmware ---
    if fu == "RUN":
        prog = params.get("programName") or inp_map.get("programName", "") or params.get("param1", "")
        return f"Firmware Burn: {prog}" if prog else "Firmware Burn"
    if fu == "QUIT_RUN":
        prog = params.get("programName") or inp_map.get("programName", "") or params.get("param1", "")
        return f"Quit & Run: {prog}" if prog else "Quit & Run"

    # Fallback: use function name as-is
    return func_name


def load_mapping():
    """Load function_mapping.json."""
    with open(MAPPING_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def load_tolerances():
    """Load tolerance_mapping.json."""
    with open(TOLERANCE_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("tolerances", {})


def load_test_recipe(test_num):
    """Load a parsed test JSON recipe."""
    recipe_path = TESTS_DIR / f"{test_num}.json"
    if not recipe_path.exists():
        raise FileNotFoundError(f"Test recipe not found: {recipe_path}")
    with open(recipe_path, "r", encoding="utf-8") as f:
        return json.load(f)


def escape_sql(value):
    """Escape a string value for SQL insertion."""
    if value is None:
        return "NULL"
    s = str(value).replace("'", "''")
    return f"'{s}'"


def _resolve_tolerance(expected_result, tolerances):
    """Resolve a tolerance name to numeric min/max/unit values."""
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
    """Map DLL output parameter type to OTM VarTypeName.

    Return-value functions (DMM_READ): 'double' -> 'Double' (no & suffix)
    Out-parameter functions (PS_READ): 'double' -> 'Double&'
    Unknown type on a return-value function defaults to Double (all our
    return-value functions — DMM_READ, SCOP_READ, TST_YAHAB — return double).
    """
    t = dll_type.lower()
    suffix = "" if is_return_value else "&"
    if "double" in t:
        return f"Double{suffix}"
    if "int" in t:
        return f"Int32{suffix}"
    if "bool" in t:
        return "Boolean"
    if is_return_value:
        return "Double"  # unknown type on return-value function → Double
    return "String"


def build_test_sql(test_num, recipe, mapping, tolerances=None):
    """Build SQL statements to insert a complete test into the OTM database.

    Returns a list of (description, sql_statement) tuples.
    """
    statements = []
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    functions_map = mapping.get("functions", {})

    # Use test_purpose as DisplayName if available, otherwise TEST_{num}
    test_purpose = recipe.get("test_purpose", "")
    if test_purpose and len(test_purpose) > 3 and not test_purpose.startswith("*"):
        test_name = test_purpose
        remark = test_purpose
    else:
        test_name = f"TEST_{test_num}"
        # Find first meaningful remark
        remark = ""
        for step in recipe.get("steps", []):
            if step.get("function") == "remark":
                r = step.get("params", {}).get("param1", "")
                if r and len(r) > 5 and not _is_separator(r):
                    remark = r
                    break

    # 1. Insert into TestList
    statements.append((
        f"Create test '{test_name}'",
        f"INSERT INTO TestList (DisplayName, TestType, AbortOnFailure, UpdateDate, "
        f"AssociateWithUUT, SubTest, ExcludeMechanismDisable, DisplayInToolbar, "
        f"TestNumber, Remark) VALUES ("
        f"{escape_sql(test_name)}, 2, 0, {escape_sql(now)}, "
        f"0, 0, 0, 0, "
        f"{escape_sql(str(test_num))}, {escape_sql(remark)})"
    ))

    # 2. Get new TestId (we'll use SELECT @@IDENTITY in PowerShell)
    # For now, build step insertion using placeholder $testId

    # 3. Build steps
    # wrapper -> active step with DLL/Class/Function
    # wrapper_pending -> inactive step with params pre-filled
    # otm_flow -> remarks, delays, push_param buffer

    # Pre-pass: build DMM_READ caption map from preceding remarks.
    # This ensures each DMM_READ gets the correct signal name regardless of
    # intermediate wrapper steps (like CON_MAT) that would drain the remark buffer.
    dmm_read_captions = {}  # line_number -> signal_name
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
    push_param_buffer = []  # Accumulates params from push_param calls
    remark_buffer = []  # Accumulates remarks to attach to next real step
    last_con_mat_pins = None  # (pin1, pin2) from last CON_MAT for DMM_READ naming
    last_signal_remark = ""  # Last non-separator remark text (signal name)
    last_dmm_mode = ""  # Last DMM mode for descriptive names
    local_vars = {}  # var_name -> local_var_pos (0-based), for store_mes linking
    skip_next_tst = False  # When tst is absorbed into preceding Add step

    # Track if we're in the trailing cleanup block (after last DISCON/DCON)
    # Reference DB ends after last measurement + DISCON, skips trailing IdrClrFlg/call/test_end
    trailing_cleanup = False

    all_steps = recipe.get("steps", [])
    for step_idx, step in enumerate(all_steps):
        func_name = step.get("function", "")
        category = step.get("category", "unknown")

        # Skip legacy init/cleanup functions not needed in OTM
        if func_name in SKIP_FUNCTIONS:
            continue

        # Handle 'run' as wrapper DLL step (categorized as otm_flow in JSON but is a DLL call)
        if category == "otm_flow" and func_name == "run":
            category = "wrapper"
            # Reconstruct named_params from params for wrapper handling
            params = step.get("params", {})
            step["named_params"] = {
                "programName": params.get("param1", ""),
                "param2": params.get("param2", "0"),
                "param3": params.get("param3", "0"),
                "param4": params.get("param4", "0"),
            }
            step["otm_instruction"] = {
                "dll": "MASHA_Wrapper.dll",
                "class": f"{NAMESPACE}.SerialFunctions",
                "function": "run",
                "inputs": [{"name": k, "value": v} for k, v in step["named_params"].items()],
                "outputs": [],
            }
            step["category"] = "wrapper"
            # Fall through to wrapper handling below

        # Skip tst if it was absorbed into the preceding Add step
        if skip_next_tst and func_name == "tst":
            skip_next_tst = False
            continue

        if category == "wrapper" and func_name == "store_mes":
            # Absorb store_mes into preceding DMM_READ step (no separate OTM step).
            # store_mes saves the DMM reading into a local variable; in OTM this is
            # handled by the DMM_READ output variable's LocalVarId.
            var_name = step.get("named_params", {}).get("variableName", "")
            if not var_name:
                var_name = step.get("params", {}).get("param4", "")
            if var_name and steps_data:
                # Register local variable (assign sequential position)
                if var_name not in local_vars:
                    local_vars[var_name] = len(local_vars)
                # Find the last DMM_READ step and annotate with local var info
                for prev in reversed(steps_data):
                    if prev.get("function", "").upper() == "DMM_READ":
                        prev["store_variable"] = var_name
                        prev["local_var_pos"] = local_vars[var_name]
                        break
            # Drain remark buffer (store_mes doesn't carry its own remark to next step)
            remark_buffer = []
            continue

        elif func_name.lower() == "calculate" and category in ("wrapper_pending", "wrapper"):
            # Replace calculate with OTM SystemSteps Math functions
            # TXT: calculate plus var1 var2 result → Add(value1, value2, out result)
            # TXT: calculate minus var1 var2 result → Sub(value1, value2, out result)
            # TXT: calculate multiply var1 var2 result → Mul(value1, value2, out result)
            # TXT: calculate divide var1 var2 result → Div(value1, value2, out result)
            raw_params = step.get("params", {}) if category == "wrapper_pending" else {}
            named = step.get("named_params", {})
            operation = named.get("param1", raw_params.get("param1", "plus")).lower()

            # Map legacy operation names to OTM Math functions
            CALC_OP_MAP = {
                "plus": ("Add", "Add(Double, Double, Double ByRef)"),
                "minus": ("Sub", "Sub(Double, Double, Double ByRef)"),
                "multiply": ("Mul", "Mul(Double, Double, Double ByRef)"),
                "divide": ("Div", "Div(Double, Double, Double ByRef)"),
            }
            math_func, math_sig = CALC_OP_MAP.get(operation, ("Add", "Add(Double, Double, Double ByRef)"))

            diag_remark = ", ".join(remark_buffer) if remark_buffer else ""
            remark_buffer = []

            # Link inputs to local variables if they exist
            # In TXT: calculate plus MEASURED_H MEASURED_L → reads from local vars
            calc_inputs = [
                {"name": "value1", "value": "", "type": "Double"},
                {"name": "value2", "value": "", "type": "Double"},
            ]
            # Map local vars by position: value1 → first local var, value2 → second
            lv_names = sorted(local_vars.keys(), key=lambda k: local_vars[k])
            for i, inp in enumerate(calc_inputs):
                if i < len(lv_names):
                    inp["local_var_pos"] = local_vars[lv_names[i]]

            # Look ahead: if next meaningful step is tst, absorb its tolerance
            # into this calculate step (no separate tst step in OTM)
            calc_name = math_func
            calc_result = step.get("result", "")
            calc_tolerance = _resolve_tolerance(calc_result, tolerances or {})
            for next_step in all_steps[step_idx + 1:]:
                nf = next_step.get("function", "")
                nc = next_step.get("category", "")
                if nf in SKIP_FUNCTIONS:
                    continue  # skip irrelevant steps
                if nf == "tst":
                    # Absorb tst: use its result/tolerance and descriptive name
                    tst_result = next_step.get("result", "")
                    tst_tol = _resolve_tolerance(tst_result, tolerances or {})
                    if tst_tol:
                        calc_tolerance = tst_tol
                        calc_result = tst_result
                    calc_name = f"Check: {tst_result}" if tst_result else "Check"
                    skip_next_tst = True
                break  # only look at the immediate next meaningful step

            step_info = {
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
            }
            steps_data.append(step_info)
            push_param_buffer = []
            pos += 1

        elif category == "wrapper":
            # This step calls a wrapper DLL function
            cls = step.get("class", "")
            method = step.get("method", func_name)
            result = step.get("result", "")
            otm_inst = step.get("otm_instruction", {})

            full_class = otm_inst.get("class", f"{NAMESPACE}.{cls}")
            # Ensure namespace prefix (OTM needs fully qualified class name)
            if full_class and "." not in full_class:
                full_class = f"{NAMESPACE}.{full_class}"
            dll = OTM_DLL_PATH
            func = otm_inst.get("function", method)

            # Merge push_param buffer into inputs
            inputs = list(otm_inst.get("inputs", []))
            if push_param_buffer:
                pushed_inputs = [{"name": f"pushed_p{i+1}", "value": v}
                                 for i, v in enumerate(push_param_buffer)]
                inputs = pushed_inputs + inputs
                push_param_buffer = []

            # Map generic param names (param1, pushed_p1) to real C# parameter names
            inputs = _map_param_names(func, inputs)

            # Drain remark buffer
            diag_remark = ", ".join(remark_buffer) if remark_buffer else ""
            remark_buffer = []

            expected = otm_inst.get("expected_result", result)
            tolerance = _resolve_tolerance(expected, tolerances or {})

            # DMM_READ: use pre-built caption map (resolves signal name from preceding remark)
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
                last_dmm_mode = named.get("mode") or inp_map_get(inputs, "mode") or ""

            # Track CON_MAT pins for DMM_READ/SCOP_READ naming
            if func.upper() == "CON_MAT":
                named = step.get("named_params", {})
                p1 = named.get("pin1") or inp_map_get(inputs, "pin1")
                p2 = named.get("pin2") or inp_map_get(inputs, "pin2")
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

            step_info = {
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
                "signal_remark": effective_remark,
                "add_caption": is_dmm_read and bool(effective_remark),
            }
            steps_data.append(step_info)
            pos += 1

        elif category == "wrapper_pending":
            # Pending wrapper - insert as inactive step with params pre-filled
            raw_params = step.get("params", {})
            result = step.get("result", "")

            # Build inputs from raw_params + push_param buffer
            inputs = []
            if push_param_buffer:
                inputs = [{"name": f"pushed_p{i+1}", "value": v}
                          for i, v in enumerate(push_param_buffer)]
                push_param_buffer = []
            for key in sorted(raw_params.keys()):
                val = raw_params[key]
                if val and val != "EMPTY":
                    inputs.append({"name": key, "value": val})

            # Map generic param names to real C# parameter names
            inputs = _map_param_names(func_name, inputs)

            # Drain remark buffer
            diag_remark = ", ".join(remark_buffer) if remark_buffer else ""
            remark_buffer = []

            tolerance = _resolve_tolerance(result, tolerances or {})

            # DMM_READ: use pre-built caption map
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

            step_info = {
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
                "signal_remark": effective_remark,
                "add_caption": is_dmm_read and bool(effective_remark),
            }
            steps_data.append(step_info)
            pos += 1

        elif category == "otm_flow":
            if func_name == "push_param":
                # Accumulate params for the next command
                params = step.get("params", {})
                for key in sorted(params.keys()):
                    val = params[key]
                    if val and val != "EMPTY":
                        push_param_buffer.append(val)

            elif func_name == "remark":
                remark_text = step.get("params", {}).get("param1", "")
                if remark_text and not _is_separator(remark_text):
                    cleaned = _clean_remark(remark_text)
                    if cleaned:
                        remark_buffer.append(cleaned)
                        last_signal_remark = cleaned
            elif func_name == "screen":
                screen_num = step.get("params", {}).get("param1", "")
                screen_mode = step.get("params", {}).get("param2", "")
                msg_info = SCREEN_MESSAGES.get(screen_num)
                if isinstance(msg_info, dict):
                    msg_caption = msg_info["caption"]
                    msg_body = msg_info["body"]
                    msg_remark = msg_info.get("remark", msg_body)
                else:
                    # Fallback for unknown screens
                    msg_caption = msg_info or f"screen {screen_num}"
                    msg_body = msg_caption
                    msg_remark = msg_caption

                if screen_mode == "Y/N":
                    # Yes/No question - use SelectionMessage (returns buttonPressed)
                    diag_remark = ", ".join(remark_buffer) if remark_buffer else ""
                    remark_buffer = []

                    sel_inputs = []
                    for p in SELECTIONMESSAGE_DEFAULTS:
                        inp = dict(p)
                        if inp["name"] == "messageCaption":
                            inp["value"] = msg_caption
                        elif inp["name"] == "messageBody":
                            inp["value"] = msg_body
                        sel_inputs.append(inp)

                    # Output: buttonPressed (1=Yes, 2=No), expect 1 (Yes) for pass
                    sel_outputs = [{
                        "name": "buttonPressed",
                        "type": "Int32&",
                    }]
                    # Tolerance: 1 <= buttonPressed <= 1 (must press Yes)
                    sel_tolerance = {
                        "min": 1, "max": 1,
                        "units": "", "unit_id": 0,
                    }

                    step_info = {
                        "name": msg_caption,
                        "dll": SYSTEM_DLL,
                        "class": "TestExecutive.MessagesBoxes",
                        "function": "SelectionMessage",
                        "full_function": SELECTIONMESSAGE_FULL_SIGNATURE,
                        "inputs": sel_inputs,
                        "outputs": sel_outputs,
                        "tolerance": sel_tolerance,
                        "expected_result": "",
                        "pos": pos,
                        "category": "system",
                        "diagnostic_remark": diag_remark if diag_remark else msg_remark,
                        "signal_remark": msg_caption,
                        "add_caption": True,
                    }
                    steps_data.append(step_info)
                    pos += 1
                elif screen_mode == "IN KEY":
                    # Operator must acknowledge - use OTM InfoMessage system step
                    diag_remark = ", ".join(remark_buffer) if remark_buffer else ""
                    remark_buffer = []

                    # Build InfoMessage inputs with message-specific caption/body
                    info_inputs = []
                    for p in INFOMESSAGE_DEFAULTS:
                        inp = dict(p)
                        if inp["name"] == "messageCaption":
                            inp["value"] = msg_caption
                        elif inp["name"] == "messageBody":
                            inp["value"] = msg_body
                        info_inputs.append(inp)

                    step_info = {
                        "name": msg_caption,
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
                    }
                    steps_data.append(step_info)
                    pos += 1
                else:
                    # NO STOP - status display using Progressbar.Display
                    diag_remark = ", ".join(remark_buffer) if remark_buffer else ""
                    remark_buffer = []

                    pb_inputs = []
                    for p in PROGRESSBAR_DEFAULTS:
                        inp = dict(p)
                        if inp["name"] == "formCaption":
                            inp["value"] = msg_caption
                        elif inp["name"] == "message":
                            inp["value"] = msg_body if msg_body else msg_caption
                        pb_inputs.append(inp)

                    step_info = {
                        "name": msg_caption if msg_caption else "Status display",
                        "dll": SYSTEM_DLL,
                        "class": "TestExecutive.Progressbar",
                        "function": "Display",
                        "full_function": PROGRESSBAR_FULL_SIGNATURE,
                        "inputs": pb_inputs,
                        "outputs": [],
                        "expected_result": "",
                        "pos": pos,
                        "category": "system",
                        "diagnostic_remark": diag_remark if diag_remark else msg_remark,
                    }
                    steps_data.append(step_info)
                    pos += 1

            elif func_name == "delay":
                # Replace delay with OTM SystemSteps.Wait
                # Convert delay params to seconds for Wait(intervalSec, caption, ...)
                diag_remark = ", ".join(remark_buffer) if remark_buffer else ""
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
                caption = f"Delay: {val}{'ms' if unit == 'MIL' else 's'}"

                step_info = {
                    "name": caption,
                    "dll": SYSTEM_DLL,
                    "class": "TestExecutive.SystemSteps",
                    "function": "Wait",
                    "full_function": "Wait(Double, System.String, Byte, TestExecutive.SystemSteps+ProgessTypes, TestExecutive.SystemSteps+CountTypes, Byte)",
                    "inputs": [
                        {"name": "intervalSec", "value": str(interval), "type": "Double"},
                        {"name": "caption", "value": caption, "type": "String"},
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
                }
                steps_data.append(step_info)
                pos += 1

            elif func_name == "call":
                # Legacy subroutine call - create InfoMessage noting the call
                call_params = step.get("params", {})
                seq_name = call_params.get("param2", call_params.get("param1", "subroutine"))
                diag_remark = ", ".join(remark_buffer) if remark_buffer else ""
                remark_buffer = []
                # Clean Hebrew from remark (becomes ??? in PS)
                diag_remark = _clean_remark(diag_remark) if diag_remark else ""

                # Clean Hebrew from subroutine name for display
                clean_seq_name = _clean_remark(seq_name) or "results display"
                call_caption = f"Call: {clean_seq_name}"
                info_inputs = []
                for p in INFOMESSAGE_DEFAULTS:
                    inp = dict(p)
                    if inp["name"] == "messageCaption":
                        inp["value"] = call_caption
                    elif inp["name"] == "messageBody":
                        inp["value"] = f"Legacy subroutine call: {clean_seq_name}"
                    info_inputs.append(inp)

                step_info = {
                    "name": call_caption,
                    "dll": SYSTEM_DLL,
                    "class": "TestExecutive.MessagesBoxes",
                    "function": "InfoMessage",
                    "full_function": INFOMESSAGE_FULL_SIGNATURE,
                    "inputs": info_inputs,
                    "outputs": [],
                    "expected_result": "",
                    "pos": pos,
                    "category": "system",
                    "diagnostic_remark": diag_remark if diag_remark else call_caption,
                }
                steps_data.append(step_info)
                pos += 1

            elif func_name == "set":
                # Legacy variable assignment - create SetValue step
                set_params = step.get("params", {})
                var_name = set_params.get("param1", "")
                var_value = set_params.get("param2", "")
                diag_remark = ", ".join(remark_buffer) if remark_buffer else ""
                remark_buffer = []

                set_caption = f"Set {_sanitize_for_ps(var_name)} = {_sanitize_for_ps(var_value)}"
                info_inputs = []
                for p in INFOMESSAGE_DEFAULTS:
                    inp = dict(p)
                    if inp["name"] == "messageCaption":
                        inp["value"] = set_caption
                    elif inp["name"] == "messageBody":
                        inp["value"] = set_caption
                    info_inputs.append(inp)

                step_info = {
                    "name": set_caption,
                    "dll": SYSTEM_DLL,
                    "class": "TestExecutive.MessagesBoxes",
                    "function": "InfoMessage",
                    "full_function": INFOMESSAGE_FULL_SIGNATURE,
                    "inputs": info_inputs,
                    "outputs": [],
                    "expected_result": "",
                    "pos": pos,
                    "category": "system",
                    "diagnostic_remark": diag_remark if diag_remark else set_caption,
                    "step_active": False,  # Disabled - legacy variable, not functional in OTM
                }
                steps_data.append(step_info)
                pos += 1

            elif func_name == "test":
                # Legacy test boundary marker - skip (OTM handles test boundaries)
                pass

    # Renumber positions
    for i, sd in enumerate(steps_data):
        sd["pos"] = i

    return statements, steps_data, local_vars


def _sanitize_for_ps(s):
    """Remove or replace characters that break PowerShell string parsing.

    Keeps common math/engineering symbols (±, ≤, ≥, °, µ) that are valid in
    Access strings. Only replaces Hebrew and other problematic chars.
    """
    if s is None:
        return ""
    s = str(s)
    # Replace common math symbols with ASCII equivalents, then drop remaining non-ASCII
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


def _sql_escape(s):
    """Escape a string for SQL single-quoted strings."""
    if s is None:
        return ""
    return str(s).replace("'", "''")


def _ps_add_param(lines, name, value, param_type="String"):
    """Add an OleDb parameter to the current command."""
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
        # Variable reference - use PS variable directly
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', ${value}) | Out-Null")
    else:
        # String - escape for PS single-quoted string
        safe = str(value).replace("'", "''")
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', '{safe}') | Out-Null")


def _build_identity_cmd(lines, var_name, use_transaction=True):
    """Helper to get @@IDENTITY into a variable."""
    lines.append("$cmd = $conn.CreateCommand()")
    if use_transaction:
        lines.append("$cmd.Transaction = $trans")
    # Use here-string to avoid @@ parsing issues
    lines.append("$cmd.CommandText = 'SELECT' + ' @@IDENTITY'")
    lines.append(f"${var_name} = $cmd.ExecuteScalar()")


def generate_powershell_script(test_num, recipe, mapping, dry_run=False, tolerances=None, seq_pos=None, seq_names=None):
    """Generate a PowerShell script that inserts a test into the Access DB."""
    statements, steps_data, local_vars = build_test_sql(test_num, recipe, mapping, tolerances)

    # Test name: {num}_{EnglishName} from sequence_names, fallback to test_purpose
    en_name = None
    if seq_names and str(test_num) in seq_names:
        en_name = seq_names[str(test_num)].get("name_en", "")
    if en_name:
        test_name = f"{test_num}_{en_name}"
        remark = en_name
    else:
        test_purpose = recipe.get("test_purpose", "")
        if test_purpose and len(test_purpose) > 3 and not test_purpose.startswith("*"):
            test_name = f"{test_num}_{_sanitize_for_ps(test_purpose)}"
            remark = _sanitize_for_ps(test_purpose)
        else:
            test_name = f"TEST_{test_num}"
            remark = ""
            for step in recipe.get("steps", []):
                if step.get("function") == "remark":
                    r = step.get("params", {}).get("param1", "")
                    if r and len(r) > 5 and not _is_separator(r):
                        remark = _sanitize_for_ps(r)
                        break

    lines = [
        "# Auto-generated OTM test insertion script",
        f"# Test: {test_name} #{test_num} (from TXT_OUTPUT/{test_num}.txt)",
        f"# Generated: {datetime.now().isoformat()}",
        "",
    ]

    # Use single-quoted strings throughout to avoid PS variable interpolation
    lines += [
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{DB_FILE}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "",
    ]

    if dry_run:
        lines.append("# DRY RUN - showing SQL only")
        lines.append("Write-Host '=== DRY RUN ==='")
        for sd in steps_data:
            safe_name = _sanitize_for_ps(sd["name"])[:50]
            diag = _sanitize_for_ps(sd.get('diagnostic_remark', ''))
            diag_str = f' [Remark: {diag[:40]}]' if diag else ''
            lines.append(f"Write-Host 'STEP {sd['pos']}: [{sd['category']}] {safe_name} -> Class={sd['class']} Func={sd['function']}{diag_str}'")
            for inp in sd.get("inputs", []):
                lines.append(f"Write-Host '  IN: {inp.get('name', '?')}={_sanitize_for_ps(str(inp.get('value', '?')))}'")
            for out in sd.get("outputs", []):
                lines.append(f"Write-Host '  OUT: {out.get('name', '?')} ({out.get('type', '?')})'")
            tol = sd.get("tolerance")
            if tol:
                lines.append(f"Write-Host '  LIMITS: {tol['min']} .. {tol['max']} {tol['units']}'")
            elif sd.get("expected_result") and sd["expected_result"] != "OK":
                lines.append(f"Write-Host '  EXPECTED: {_sanitize_for_ps(sd['expected_result'])} (unresolved)'")
            if sd.get("store_variable"):
                lines.append(f"Write-Host '  STORE -> {sd['store_variable']}'")
    else:
        lines += [
            "$conn.Open()",
            "Write-Host 'Connected to database!'",
            "",
            "# Check if test already exists (by TestNumber)",
            "$cmd = $conn.CreateCommand()",
            "$cmd.CommandText = 'SELECT COUNT(*) FROM TestList WHERE TestNumber = ?'",
            f"$cmd.Parameters.AddWithValue('p1', '{test_num}') | Out-Null",
            "$existing = $cmd.ExecuteScalar()",
            "if ($existing -gt 0) {",
            f"    Write-Host 'ERROR: Test #{test_num} already exists! Delete it first.'",
            "    $conn.Close()",
            "    exit 1",
            "}",
            "",
            "# Ensure Ohm unit exists in UnitList",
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
            "    Write-Host 'Added Ohm unit to UnitList'",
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
        _ps_add_param(lines, "p1", test_name)
        _ps_add_param(lines, "p2", str(test_num))
        _ps_add_param(lines, "p3", remark)
        lines += [
            "$cmd.ExecuteNonQuery() | Out-Null",
            "",
        ]

        # Get new TestId
        _build_identity_cmd(lines, "testId")
        lines.append("Write-Host ('Created test ' + $testId.ToString() + ': " + test_name + "')")
        lines.append("")

        # Insert LocalVars (for store_mes variable linking)
        if local_vars:
            lines.append("# Insert local variables")
            # Sort by position to get sequential IDs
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
                # Get the LocalVarsId for linking
                _build_identity_cmd(lines, f"localVarId{var_pos}")
            lines.append("")

        # Insert steps
        for sd in steps_data:
            step_active = 0 if sd.get("step_active") is False or sd["category"] == "pending" else 1
            step_name = _sanitize_for_ps(sd["name"])
            dll = sd["dll"]
            cls = sd["class"]
            func = sd["function"]
            pos = sd["pos"]

            safe_comment = _sanitize_for_ps(sd["name"])[:50]
            lines.append(f"# Step {pos}: {safe_comment}")

            # Use parameterized INSERT with all required fields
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
            # StepPhase and Condition are NULL literals in SQL (not parameterized)
            _ps_add_param(lines, "p_comp", "")
            diag_remark = sd.get("diagnostic_remark", "")
            diag_active = "True" if diag_remark else "False"
            _ps_add_param(lines, "p_diagActive", diag_active, "Boolean")
            _ps_add_param(lines, "p_diag", _sanitize_for_ps(diag_remark))
            _ps_add_param(lines, "p_failMsg", "Step failed.")
            # System steps have explicit full_function signatures; wrapper steps use "Func()"
            full_func = sd.get("full_function", f"{func}()" if func else "")
            _ps_add_param(lines, "p_fullFunc", full_func)
            add_caption = 1 if sd.get("add_caption") else 0
            _ps_add_param(lines, "p_caption", add_caption, "Byte")
            _ps_add_param(lines, "p_help", "")
            lines += [
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]

            # Get step ID
            _build_identity_cmd(lines, "stepId")
            lines.append("")

            # Insert input variables for this step
            for i, inp in enumerate(sd.get("inputs", [])):
                inp_name = inp.get("name", f"param{i+1}")
                inp_value = _sanitize_for_ps(_clean_input_value(str(inp.get("value", ""))))
                inp_type = inp.get("type", "String")
                lv_pos = inp.get("local_var_pos")

                if lv_pos is not None and local_vars:
                    # Input reads from a local variable - include LocalVarId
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

            # Insert output variables and expected results for this step
            outputs = sd.get("outputs", [])
            expected = sd.get("expected_result", "")
            tolerance = sd.get("tolerance")

            if outputs and tolerance:
                # Merged output: combine DLL output with tolerance criteria + report flags
                # Creates one StepVariablesOut record with criteria, unit, and Full Report + Status Report
                out = outputs[0]
                out_type = out.get("type", "")
                signal = sd.get("signal_remark", "")
                # For system steps (Add), output DisplayName is the param name (e.g. "result")
                # For wrapper steps (DMM_READ), DisplayName is the signal name from remark
                # If no signal remark, leave empty (not pins, not function name)
                if sd.get("category") == "system":
                    caption = out.get("name", "result")
                else:
                    caption = signal if signal else "Result"

                func_upper = sd.get("function", "").upper()
                is_ret_val = func_upper in RETURN_VALUE_FUNCTIONS
                out_name = "<-- RetVal" if is_ret_val else out.get("name", "output1")
                var_type_name = _otm_output_type(out_type, is_return_value=is_ret_val)

                has_unit = tolerance.get("unit_id") and tolerance["unit_id"] != 0
                has_local_var = sd.get("local_var_pos") is not None and local_vars
                lv_suffix_fields = ", LocalVarId" if has_local_var else ""
                lv_suffix_values = ", ?" if has_local_var else ""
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

                lines += [
                    "$cmd = $conn.CreateCommand()",
                    "$cmd.Transaction = $trans",
                    f"$cmd.CommandText = 'INSERT INTO StepVariablesOut ({sql_fields}) VALUES ({sql_values})'",
                ]
                _ps_add_param(lines, "p_stepId", "stepId", "Var")
                _ps_add_param(lines, "p_name", out_name)
                _ps_add_param(lines, "p_disp", caption)
                _ps_add_param(lines, "p_type", var_type_name)
                _ps_add_param(lines, "p_min", tolerance["min"], "Double")
                _ps_add_param(lines, "p_max", tolerance["max"], "Double")
                if has_unit:
                    if tolerance["unit_id"] == -1:  # Dynamic unit (OHM)
                        _ps_add_param(lines, "p_unit", "ohmUnitId", "Var")
                    else:
                        _ps_add_param(lines, "p_unit", tolerance["unit_id"], "Byte")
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
                    _ps_add_param(lines, "p_localVarId", f"localVarId{sd['local_var_pos']}", "Var")
                lines += [
                    "$cmd.ExecuteNonQuery() | Out-Null",
                    "",
                ]

                # Insert any remaining outputs beyond the first
                for i, out in enumerate(outputs[1:], 1):
                    out_name = out.get("name", f"output{i+1}")
                    out_type = out.get("type", "")
                    var_type = _otm_output_type(out_type)
                    lines += [
                        "$cmd = $conn.CreateCommand()",
                        "$cmd.Transaction = $trans",
                        "$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, Record, "
                        "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                        "UpdateDate) VALUES (?, ?, ?, ?, 0, 10, 0, 0, 0, 0, ?, Now())'",
                    ]
                    _ps_add_param(lines, "p_stepId", "stepId", "Var")
                    _ps_add_param(lines, "p_name", out_name)
                    _ps_add_param(lines, "p_disp", out_name)
                    _ps_add_param(lines, "p_type", var_type)
                    _ps_add_param(lines, "p_varDesc", "")
                    lines += [
                        "$cmd.ExecuteNonQuery() | Out-Null",
                        "",
                    ]

            else:
                # Regular outputs without tolerance - insert without criteria
                func_upper = sd.get("function", "").upper()
                is_ret_val = func_upper in RETURN_VALUE_FUNCTIONS
                for i, out in enumerate(outputs):
                    raw_name = out.get("name", f"output{i+1}")
                    out_name = "<-- RetVal" if (is_ret_val and i == 0) else raw_name
                    out_type = out.get("type", "")
                    var_type = _otm_output_type(out_type, is_return_value=(is_ret_val and i == 0))
                    is_ret_byte = 1 if (is_ret_val and i == 0) else 0
                    lines += [
                        "$cmd = $conn.CreateCommand()",
                        "$cmd.Transaction = $trans",
                        "$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, Record, "
                        "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                        "UpdateDate) VALUES (?, ?, ?, ?, 0, 10, ?, 0, 0, 0, ?, Now())'",
                    ]
                    _ps_add_param(lines, "p_stepId", "stepId", "Var")
                    _ps_add_param(lines, "p_name", out_name)
                    _ps_add_param(lines, "p_disp", out_name)
                    _ps_add_param(lines, "p_type", var_type)
                    _ps_add_param(lines, "p_isRetVal", is_ret_byte, "Byte")
                    _ps_add_param(lines, "p_varDesc", "")
                    lines += [
                        "$cmd.ExecuteNonQuery() | Out-Null",
                        "",
                    ]

                # Standalone expected result (no DLL outputs to merge with)
                if expected and expected != "OK":
                    if tolerance:
                        has_unit = tolerance.get("unit_id") and tolerance["unit_id"] != 0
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
                        _ps_add_param(lines, "p_disp", f"{expected} ({tolerance['units']})" if tolerance["units"] else expected)
                        _ps_add_param(lines, "p_min", tolerance["min"], "Double")
                        _ps_add_param(lines, "p_max", tolerance["max"], "Double")
                        _ps_add_param(lines, "p_type", "Numeric")
                        if has_unit:
                            if tolerance["unit_id"] == -1:
                                _ps_add_param(lines, "p_unit", "ohmUnitId", "Var")
                            else:
                                _ps_add_param(lines, "p_unit", tolerance["unit_id"], "Byte")
                        _ps_add_param(lines, "p_record", 1, "Byte")
                        _ps_add_param(lines, "p_compactReport", 1, "Byte")
                        _ps_add_param(lines, "p_statusReport", 1, "Byte")
                        _ps_add_param(lines, "p_visible", 1, "Byte")
                        _ps_add_param(lines, "p_varDesc", "")
                    else:
                        safe_expected = _sanitize_for_ps(str(expected))
                        lines += [
                            "$cmd = $conn.CreateCommand()",
                            "$cmd.Transaction = $trans",
                            "$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarMins, VarMaxs, VarComparisonTypes, VarTypeName, Record, "
                            "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                            "UpdateDate) VALUES (?, ?, ?, ?, ?, 0, ?, 0, 10, 0, 0, 0, 0, ?, Now())'",
                        ]
                        _ps_add_param(lines, "p_stepId", "stepId", "Var")
                        _ps_add_param(lines, "p_name", "expected_result")
                        _ps_add_param(lines, "p_disp", "Expected Result")
                        _ps_add_param(lines, "p_min", safe_expected)
                        _ps_add_param(lines, "p_max", safe_expected)
                        _ps_add_param(lines, "p_type", "String")
                        _ps_add_param(lines, "p_varDesc", "")
                    lines += [
                        "$cmd.ExecuteNonQuery() | Out-Null",
                        "",
                    ]

        # Add to default sequence
        if seq_pos is not None:
            # Reuse a specific position (e.g. from --force delete)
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
            f"Write-Host 'Successfully created {test_name} with {len(steps_data)} steps!'",
            "$conn.Close()",
        ]

    return "\n".join(lines)


def run_powershell(script_content):
    """Run a PowerShell script with 32-bit PowerShell."""
    # Write script to temp file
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


def delete_test(test_num):
    """Delete a test by its TestNumber from the database."""
    lines = [
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{DB_FILE}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "$conn.Open()",
        "",
        "# Find the test by TestNumber",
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
        "$trans = $conn.BeginTransaction()",
        "",
        "# Delete step variables first (referential integrity)",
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
        f"Write-Host ('Deleted ' + $testName + ' #{test_num} (Id=' + $testId.ToString() + ') with ' + $del.ToString() + ' steps')",
        "$conn.Close()",
    ]
    rc = run_powershell("\n".join(lines))
    # Parse old sequence position from PS output (captured by run_powershell's stdout)
    # The PS script prints OLD_SEQ_POS:<n> before deletion
    return rc


def delete_test_get_pos(test_num):
    """Delete a test and return its old sequence position (or None).

    Wraps delete_test but also captures OLD_SEQ_POS from PS output.
    """
    # Build the same PS script as delete_test, but capture output ourselves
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
        "# Get old sequence position before deleting",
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
        f"Write-Host ('Deleted ' + $testName + ' #{test_num} (Id=' + $testId.ToString() + ') with ' + $del.ToString() + ' steps')",
        "$conn.Close()",
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".ps1", delete=False, encoding="utf-8") as f:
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


def list_existing_tests():
    """List existing tests in the database."""
    lines = [
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{DB_FILE}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "$conn.Open()",
        "",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT t.TestListId, t.DisplayName, t.TestNumber, t.Remark FROM TestList t ORDER BY t.TestListId'",
        "$reader = $cmd.ExecuteReader()",
        "Write-Host 'ID  | Name                 | Number | Remark'",
        "Write-Host '----|----------------------|--------|--------'",
        "while ($reader.Read()) {",
        "    $id = $reader['TestListId'].ToString().PadRight(4)",
        "    $name = $reader['DisplayName'].ToString().PadRight(21)",
        "    $num = $reader['TestNumber'].ToString().PadRight(7)",
        "    $remark = $reader['Remark']",
        "    Write-Host ($id + '| ' + $name + '| ' + $num + '| ' + $remark)",
        "}",
        "$reader.Close()",
        "",
        "# Count steps per test",
        "$cmd2 = $conn.CreateCommand()",
        "$cmd2.CommandText = 'SELECT TestId, COUNT(*) AS Cnt FROM TestSteps GROUP BY TestId'",
        "$reader2 = $cmd2.ExecuteReader()",
        "Write-Host ''",
        "Write-Host 'Step counts:'",
        "while ($reader2.Read()) {",
        "    Write-Host ('  TestId=' + $reader2['TestId'].ToString() + ' Steps=' + $reader2['Cnt'].ToString())",
        "}",
        "$reader2.Close()",
        "$conn.Close()",
    ]
    return run_powershell("\n".join(lines))


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python create_otm_test.py <test_num> [test_num2 ...]")
        print("  python create_otm_test.py --all")
        print("  python create_otm_test.py --list")
        print("  python create_otm_test.py <test_num> --dry-run")
        print("  python create_otm_test.py <test_num> --delete")
        print("  python create_otm_test.py <test_num> --force  (delete+recreate)")
        print()
        print("Creates OTM tests by inserting records into the Access database.")
        print(f"Database: {DB_FILE}")
        return 1

    dry_run = "--dry-run" in sys.argv
    force = "--force" in sys.argv
    delete_mode = "--delete" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]

    if "--list" in sys.argv:
        return list_existing_tests()

    if delete_mode:
        for num in args:
            delete_test(num)
        return 0

    # Load mapping, tolerances, and sequence names
    mapping = load_mapping()
    tolerances = load_tolerances()
    seq_names = {}
    if SEQUENCE_NAMES_FILE.exists():
        with open(SEQUENCE_NAMES_FILE, encoding="utf-8") as f:
            seq_names = json.load(f)
    print(f"Loaded {len(mapping.get('functions', {}))} function definitions, {len(tolerances)} tolerances")

    if "--all" in sys.argv:
        test_files = sorted(
            [f for f in TESTS_DIR.glob("*.json") if f.stem.isdigit()],
            key=lambda f: int(f.stem),
        )
        test_nums = [int(f.stem) for f in test_files]
    else:
        test_nums = [int(a) for a in args]

    print(f"Processing {len(test_nums)} test(s)...")

    for test_num in test_nums:
        try:
            recipe = load_test_recipe(test_num)
            print(f"\n{'='*60}")
            print(f"Test {test_num}: {recipe.get('test_purpose', 'N/A')}")
            print(f"  Total TXT steps: {recipe['total_steps']}")
            print(f"  Wrapper steps: {recipe['step_summary']['wrapper_functions']}")
            print(f"  Pending steps: {recipe['step_summary']['wrapper_pending']}")

            old_seq_pos = None
            if force:
                old_seq_pos = delete_test_get_pos(test_num)

            ps_script = generate_powershell_script(test_num, recipe, mapping, dry_run=dry_run, tolerances=tolerances, seq_pos=old_seq_pos, seq_names=seq_names)

            if dry_run:
                print("\n--- DRY RUN ---")
                print(ps_script)
            else:
                rc = run_powershell(ps_script)
                if rc != 0:
                    print(f"  FAILED with exit code {rc}")
                    return rc

        except FileNotFoundError as e:
            print(f"  ERROR: {e}")
        except Exception as e:
            print(f"  ERROR processing test {test_num}: {e}")
            import traceback
            traceback.print_exc()

    print(f"\n{'='*60}")
    print("Done!")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
