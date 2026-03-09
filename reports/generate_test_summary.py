"""
Generate MASHA Test Procedure Document (Excel).
One tab per test. Measurement steps named by pins.
Measurement cycles (CON_MAT -> delay -> DMM_READ -> DISCON_MAT) merged into single rows.

Usage:
    python reports/generate_test_summary.py
    python reports/generate_test_summary.py --test 19 20 21 22 23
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

BASE_DIR = Path(__file__).resolve().parent.parent
TESTS_DIR = BASE_DIR / "automation" / "tests"
TOLERANCE_FILE = BASE_DIR / "automation" / "tolerance_mapping.json"
NAMES_FILE = BASE_DIR / "automation" / "all_sequence_names_en.json"
OUTPUT_FILE = Path(__file__).resolve().parent / "MASHA_Test_Procedures.xlsx"

# ───────── helpers ─────────

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def is_separator(text):
    if not text:
        return True
    stripped = text.strip()
    if not stripped:
        return True
    if all(c in "-*= " for c in stripped):
        return True
    return False


def resolve_tolerance(tol_name, tolerances):
    tol_data = tolerances.get("tolerances", tolerances)
    tol = tol_data.get(tol_name)
    if not tol:
        return None
    return tol.get("lower", ""), tol.get("upper", ""), tol.get("units", "")


def format_range(lower, upper, units):
    if not lower and not upper:
        return ""
    if units == "BULEAN":
        if lower == "1" and upper == "1":
            return "TRUE (boolean)"
        if lower == "0" and upper == "0":
            return "FALSE (boolean)"
        return f"{lower} to {upper} (boolean)"
    if lower == "-99999999":
        return "Any value (always passes)"
    return f"{lower} to {upper} {units}"


def format_failure(tol_name, lower, upper, units):
    if not tol_name:
        return ""
    if tol_name == "OK":
        return "Always passes"
    if units == "BULEAN":
        if lower == "1" and upper == "1":
            return "FAIL if result is FALSE"
        return "FAIL if result is TRUE"
    return f"FAIL if outside [{lower}, {upper}] {units}"


def get_param_value(step, named_key, param_index=None):
    """Get a parameter from named_params or fallback to params.paramN.
    Checks: named_params[named_key] → named_params[paramN] → params[paramN]."""
    np = step.get("named_params", {})
    if np and named_key in np:
        return np[named_key]
    # Fallback: check paramN in named_params (generic keys)
    if np and param_index and f"param{param_index}" in np:
        return np[f"param{param_index}"]
    p = step.get("params", {})
    if param_index and f"param{param_index}" in p:
        return p[f"param{param_index}"]
    return ""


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


DMM_MODE_NAMES = {
    "VDC": "DC Voltage",
    "VAC": "AC Voltage",
    "R-2-WIRES": "2-Wire Resistance",
    "R-4-WIRES": "4-Wire Resistance",
    "IDC": "DC Current",
    "IAC": "AC Current",
    "FREQ": "Frequency",
}

# Functions to skip entirely (no value for procedure document)
SKIP_FUNCTIONS = {"test", "test_end", "ai_start", "set_attr"}

# Noise functions to skip when doing lookahead for InfoMessage context
_NOISE_FUNCS = {"remark", "screen", "delay", "IdrClrFlg", "idr",
                "test", "test_end", "dummy", "set", "set_attr"}

# Screen number → message semantics (from legacy RADA TPG system)
# Power connector for YAHAB is always J8 (physical input power connector)
_POWER_CONNECTOR = "J8"


def _get_test_voltage(steps):
    """Extract voltage from the first CON_PS_HP in the test."""
    for s in steps:
        if s.get("function") == "CON_PS_HP":
            np = s.get("named_params", {})
            p = s.get("params", {})
            return np.get("voltage", p.get("param1", ""))
    return ""


def _get_preceding_remark(steps, idx):
    """Get the last non-separator remark text before index idx."""
    for j in range(idx - 1, max(idx - 6, -1), -1):
        s = steps[j]
        if s.get("function") == "remark":
            txt = s.get("params", {}).get("param1", "")
            if not is_separator(txt):
                return txt
        elif s.get("function") not in ("screen", "remark"):
            break
    return ""


def _build_info_message(steps, idx):
    """
    Determine InfoMessage step name and action text from screen number
    and surrounding context. Screen numbers have fixed semantics in the
    legacy RADA TPG system:
      40 = connect input voltage (operator manually connects power to J8)
      41 = disconnect input voltage (operator removes power from J8)
      44 = verify cable connections (setup prompt before test)
      49 = disconnect power from UUT (before DCON_PS_HP)
      81-84 = specific cable/port connection instructions
      50 = NO STOP (informational, not IN KEY - already filtered)
    """
    screen_num = steps[idx].get("params", {}).get("param1", "")
    voltage = _get_test_voltage(steps)
    preceding_remark = _get_preceding_remark(steps, idx)

    # Screen 40: Connect input voltage (power ON)
    if screen_num == "40":
        msg_type = "switch ON msg"
        v_str = f" {voltage}" if voltage else ""
        msg_action = f"connect input voltage{v_str} to {_POWER_CONNECTOR}"
        return msg_type, msg_action

    # Screen 41: Disconnect input voltage (power OFF)
    if screen_num == "41":
        msg_type = "switch OFF msg"
        v_str = f" {voltage}" if voltage else ""
        msg_action = f"disconnect input voltage{v_str} from {_POWER_CONNECTOR}"
        return msg_type, msg_action

    # Screen 49: Disconnect power from UUT (before DCON_PS_HP)
    if screen_num == "49":
        msg_type = "disconnect msg"
        v_str = f" {voltage}" if voltage else ""
        msg_action = f"disconnect power supply{v_str} from UUT"
        return msg_type, msg_action

    # Screen 44: Verify cable connections / setup prompt
    if screen_num == "44":
        msg_type = "setup msg"
        msg_action = "verify cable connections, press key to continue"
        return msg_type, msg_action

    # Screens 81-84: Specific cable/port prompts
    if screen_num in ("81", "82", "83", "84"):
        msg_type = f"cable msg (screen {screen_num})"
        msg_action = f"connect required cables (screen {screen_num}), press key to continue"
        return msg_type, msg_action

    # Unknown screen number: use context-based detection
    msg_type = "switch msg"
    is_on = None

    for j in range(idx + 1, min(idx + 12, len(steps))):
        nf = steps[j].get("function", "")
        if nf in ("CON_PS_HP", "CON"):
            is_on = True
            break
        if nf in ("DCON_PS_HP", "DISCON"):
            is_on = False
            break
        if nf in ("CON_MAT", "DMM_READ"):
            is_on = False
            break
        if nf in _NOISE_FUNCS:
            continue
        break

    if is_on is True:
        msg_type = "switch ON msg"
        v_str = f" {voltage}" if voltage else ""
        msg_action = f"connect input voltage{v_str} to {_POWER_CONNECTOR}"
    elif is_on is False:
        msg_type = "switch OFF msg"
        v_str = f" {voltage}" if voltage else ""
        msg_action = f"disconnect input voltage{v_str} from {_POWER_CONNECTOR}"
    else:
        msg_action = f"operator prompt (screen {screen_num}), wait for key press"

    return msg_type, msg_action


def _build_friendly_name(func, np, p, last_signal):
    """Build a human-readable friendly name for the fallback (all other functions)."""
    # np = named_params or params dict, p = params dict
    if not isinstance(np, dict):
        np = {}
    if not isinstance(p, dict):
        p = {}

    # ── Digital I/O ──
    if func == "WR_DIGITAL":
        pin = clean_pin(np.get("address", p.get("param1", "")))
        val = np.get("value", p.get("param2", ""))
        on_off = "ON" if val == "1" else "OFF" if val == "0" else val
        return f"Digital Write: {pin} {on_off}" if pin else "Digital Write"
    if func == "RD_DIGITAL":
        pin = clean_pin(np.get("address", p.get("param1", "")))
        return f"Digital Read: {pin}" if pin else "Digital Read"

    # ── Analog Output ──
    if func == "CON_AO_DC":
        ch = clean_pin(np.get("channel", p.get("param1", "")))
        v = np.get("voltage", p.get("param2", ""))
        return f"AO DC ON: {ch} {v}" if ch else "AO DC ON"
    if func == "DCON_AO_DC":
        ch = clean_pin(np.get("channel", p.get("param1", "")))
        return f"AO DC OFF: {ch}" if ch else "AO DC OFF"
    if func == "AO_SET":
        pin = clean_pin(np.get("pin", p.get("param1", "")))
        v = np.get("voltage", p.get("param2", ""))
        return f"AO Set: {pin} {v}" if pin else "AO Set"
    if func == "CON_AO_AC":
        amp = np.get("amplitude", p.get("param1", ""))
        freq = np.get("frequency", p.get("param2", ""))
        return f"AO AC ON: {amp} @ {freq}" if amp else "AO AC ON"
    if func == "DCON_AO_AC":
        ch = clean_pin(np.get("channel", p.get("param1", "")))
        return f"AO AC OFF: {ch}" if ch else "AO AC OFF"

    # ── Scope (function names may use _ or - : SCOP_READ / SCOP-READ) ──
    if func in ("SCOP_SETUP", "SCOP-SETUP"):
        ch_raw = np.get("channel", p.get("param1", ""))
        ch_num = re.sub(r'.*CH', 'CH', ch_raw) if ch_raw else ""
        vrange = np.get("voltageRange", p.get("param2", ""))
        coupling = np.get("coupling", p.get("param4", ""))
        return f"Scope Setup: {ch_num} {vrange} {coupling}".strip()
    if func in ("SCOP_READ", "SCOP-READ"):
        ch_raw = np.get("channel", p.get("param1", ""))
        ch_num = re.sub(r'.*CH', 'CH', ch_raw) if ch_raw else ""
        meas = np.get("measureType", p.get("param2", ""))
        sig = last_signal or ""
        return f"Scope {meas}: {sig} [{ch_num}]".strip() if sig else f"Scope {meas} [{ch_num}]"
    if func in ("START_SCOP", "START-SCOP"):
        ch_raw = np.get("channel", p.get("param1", ""))
        ch_num = re.sub(r'.*CH', 'CH', ch_raw) if ch_raw else ""
        level = np.get("triggerLevel", p.get("param2", ""))
        return f"Scope Trigger: {ch_num} @ {level}" if level else f"Scope Trigger: {ch_num}"

    # ── Servo ──
    if func == "SERVO_MUX":
        ch = np.get("channel", p.get("param1", ""))
        return f"Servo MUX: {ch}" if ch else "Servo MUX"
    if func == "SERVO_GAIN":
        ch = np.get("channel", p.get("param1", ""))
        gain = np.get("gain", p.get("param2", ""))
        return f"Servo Gain: {ch} {gain}" if ch else "Servo Gain"
    if func == "SERVO_CAL":
        ch = np.get("channel", p.get("param1", ""))
        p1 = np.get("param1", p.get("param2", ""))
        p2 = np.get("param2", p.get("param3", ""))
        return f"Servo Cal: {ch}" if ch else "Servo Cal"

    # ── Counter / Pulse ──
    if func == "TC_SETUP":
        mode = np.get("mode", p.get("param1", ""))
        return f"Counter Setup: {mode}" if mode else "Counter Setup"
    if func == "TC_READ":
        return f"Counter Read: {last_signal}" if last_signal else "Counter Read"
    if func == "SET_DG_PLS":
        target = clean_pin(np.get("target", p.get("param1", "")))
        return f"Pulse: {target}" if target else "Digital Pulse"

    # ── Power Supply (CON_PS / DCON_PS) ──
    if func == "CON_PS":
        supply = np.get("supply_name", p.get("param1", ""))
        v = np.get("voltage", p.get("param2", ""))
        return f"PS ON: {supply} {v}".strip() if supply else "PS ON"
    if func == "DCON_PS":
        supply = np.get("supply", p.get("param1", ""))
        return f"PS OFF: {supply}" if supply else "PS OFF"

    # ── Resolver ──
    if func == "RO_SET":
        resolver = np.get("resolver", p.get("param1", ""))
        v = np.get("voltage", p.get("param2", ""))
        angle = np.get("angle", p.get("param3", ""))
        return f"Resolver Set: {resolver} {v} @ {angle}" if resolver else "Resolver Set"
    if func == "CON_RO":
        resolver = p.get("param1", "")
        pins = clean_pin(p.get("param2", ""))
        return f"Resolver ON: {resolver} to {pins}" if pins else f"Resolver ON: {resolver}"
    if func == "DISCON_RO":
        resolver = p.get("param1", "")
        return f"Resolver OFF: {resolver}" if resolver else "Resolver OFF"
    if func == "CON_VREF":
        resolver = p.get("param1", "")
        ref = p.get("param2", "")
        return f"Ref Voltage: {resolver} {ref}" if resolver else "Ref Voltage"
    if func == "CON_DO_10":
        p1 = p.get("param1", "")
        p2 = p.get("param2", "")
        return f"10V Interface: {p1} {p2}".strip()

    # ── System ──
    if func == "RESET":
        mode = p.get("param1", "")
        return f"System Reset: {mode}" if mode else "System Reset"
    if func == "RESET_COMM":
        return "Reset Communications"
    if func == "INIT_SLOOP":
        return "Init Loop (legacy)"
    if func == "SPEC_INIT":
        f_name = p.get("param1", "")
        return f"Spectrum Init: {f_name}" if f_name else "Spectrum Init"
    if func == "INIT_SCU":
        return "Init SCU"
    if func == "INIT_FIFO":
        return "Init FIFO"
    if func == "START_FIFO":
        return "Start FIFO"
    if func == "STOP_FIFO":
        return "Stop FIFO"
    if func == "INIT_GAL":
        return "Init GAL"
    if func == "GALMASTR":
        return "GAL Master"
    if func == "GALSLAVE":
        return "GAL Slave"
    if func == "GAL_MEAS":
        return f"GAL Measure: {last_signal}" if last_signal else "GAL Measure"
    if func == "BODE_GAL":
        return "GAL Bode Plot"

    # ── Communication ──
    if func == "RS232_INIT":
        return "RS-232 Init"
    if func == "RS232_ST":
        return "RS-232 Status"
    if func == "RS422_TXD":
        return "RS-422 Transmit"
    if func in ("RS422-DIS", "RS422_DIS"):
        return "RS-422 Disconnect"
    if func == "INIT_SDLC":
        return "Init SDLC"
    if func == "COMSLFTEST":
        return "COMS Loopback Test"
    if func == "FLIR_TX_RX":
        return "FLIR TX/RX"

    # ── Other pending ──
    if func == "CON_READ":
        return f"Connect and Read: {last_signal}" if last_signal else "Connect and Read"
    if func == "COMPARE_RD":
        return f"Compare Read: {last_signal}" if last_signal else "Compare Read"
    if func == "BUZ_MST_RD":
        return "Buzzer Master Read"
    if func == "BUZ_MST_WR":
        return "Buzzer Master Write"
    if func == "RI_01_RD":
        return "Read Interface 01"
    if func == "DUMPTIME":
        return "Dump Timing"
    if func == "READ_SHAFT":
        return f"Read Shaft: {last_signal}" if last_signal else "Read Shaft"
    if func == "CON_10V":
        return "Connect 10V"
    if func == "DISCON_10V":
        return "Disconnect 10V"

    # ── Generic fallback ──
    return func


def build_procedure_rows(steps, tolerances):
    """
    Walk through steps with lookahead, merging measurement cycles.
    """
    rows = []
    dmm_mode = ""
    dmm_mode_human = ""
    dmm_range = ""
    signal_stack = []
    last_signal = ""
    pending_pins = None      # (pin1, pin2)
    pending_device = ""
    pending_delay = None     # absorbed delay between CON_MAT and DMM_READ

    i = 0
    while i < len(steps):
        step = steps[i]
        func = step.get("function", "")
        cat = step.get("category", "")
        result = step.get("result", "")

        # ── Skip noise ──
        if func in SKIP_FUNCTIONS:
            i += 1
            continue

        # ── DISCON_MAT: absorbed into DMM_READ row ──
        if func == "DISCON_MAT":
            i += 1
            continue

        # ── Remark: accumulate signal names ──
        if func == "remark":
            text = step.get("params", {}).get("param1", "")
            if is_separator(text):
                i += 1
                continue
            signal_stack.append(text)
            i += 1
            continue

        # ── screen: differentiate operator message vs noise ──
        if func == "screen":
            p = step.get("params", {})
            screen_num = p.get("param1", "")
            screen_mode = p.get("param2", "")
            if screen_mode == "IN KEY":
                msg_type, msg_action = _build_info_message(steps, i)
                rows.append(make_row(
                    step_name=msg_type,
                    friendly_name=msg_type,
                    action=msg_action,
                    function="InfoMessage",
                    category="Operator",
                    no_number=True,
                ))
            # screen 50 NO STOP etc. → skip
            i += 1
            continue

        # ── DMM_SETUP ──
        if func == "DMM_SETUP":
            np = step.get("named_params", {})
            dmm_mode = np.get("mode", "")
            dmm_range = np.get("range", "")
            dmm_mode_human = DMM_MODE_NAMES.get(dmm_mode, dmm_mode)
            rows.append(make_row(
                step_name=f"Configure DMM: {dmm_mode_human}",
                friendly_name=f"DMM Setup: {dmm_mode_human} [{dmm_range}]",
                action=f"Set DMM to {dmm_mode_human}, Range: {dmm_range}, Resolution: {np.get('resolution', '')}",
                meas_type=dmm_mode,
                function="DMM_SETUP",
                category="Setup",
            ))
            i += 1
            continue

        # ── CON_MAT: store pending, absorb next delay if 200ms ──
        if func == "CON_MAT":
            np = step.get("named_params", {})
            pending_pins = (clean_pin(np.get("pin1", "")), clean_pin(np.get("pin2", "")))
            pending_device = clean_pin(np.get("device", ""))
            if signal_stack:
                last_signal = " / ".join(signal_stack)
                signal_stack.clear()
            # Lookahead: absorb delay MIL 200 before DMM_READ
            if i + 1 < len(steps):
                next_step = steps[i + 1]
                if (next_step.get("function") == "delay" and
                    next_step.get("params", {}).get("param1") == "MIL"):
                    pending_delay = next_step.get("params", {}).get("param2", "")
                    i += 1  # skip the delay
            i += 1
            continue

        # ── DMM_READ: THE measurement step ──
        if func == "DMM_READ":
            if signal_stack:
                last_signal = signal_stack[-1]
                signal_stack.clear()

            if pending_pins:
                pin1, pin2 = pending_pins
                pins_str = f"{pin1}  <->  {pin2}"
                step_name = f"{pin1}  to  {pin2}"
                friendly = f"{last_signal}: {pin1} to {pin2}" if last_signal else f"{pin1} to {pin2}"
                action = f"Measure {dmm_mode_human} between {pin1} and {pin2}"
                if pending_delay:
                    action += f" (settle {pending_delay}ms)"
            else:
                pins_str = ""
                step_name = last_signal or "DMM Read"
                friendly = f"{last_signal}: Measure {dmm_mode_human}" if last_signal else f"Measure {dmm_mode_human}"
                action = f"Measure {dmm_mode_human} (no matrix)"

            tol = resolve_tolerance(result, tolerances)
            exp_range = format_range(*tol) if tol else ""
            failure = format_failure(result, *tol) if tol else ""

            rows.append(make_row(
                step_name=step_name,
                friendly_name=friendly,
                action=action,
                signal=last_signal,
                pins=pins_str,
                meas_type=dmm_mode_human,
                expected_range=exp_range,
                tolerance=result,
                on_failure=failure,
                function="CON_MAT, DMM_READ, DISCON_MAT" if pending_pins else "DMM_READ",
                category="Measurement",
                status="wrapper" if cat == "wrapper" else "pending",
                caption=last_signal or "Result",
            ))
            pending_pins = None
            pending_delay = None
            i += 1
            continue

        # ── PS_READ, TC_READ ──
        if func in ("PS_READ", "TC_READ"):
            if signal_stack:
                last_signal = " / ".join(signal_stack)
                signal_stack.clear()
            tol = resolve_tolerance(result, tolerances)
            exp_range = format_range(*tol) if tol else ""
            failure = format_failure(result, *tol) if tol else ""
            dev = "Power Supply" if func == "PS_READ" else "Counter"
            friendly_dev = "PS" if func == "PS_READ" else "Counter"
            friendly = f"{friendly_dev} Read: {last_signal}" if last_signal else f"{friendly_dev} Read"
            rows.append(make_row(
                step_name=f"Read {dev}",
                friendly_name=friendly,
                action=f"Read {dev} value",
                signal=last_signal, meas_type=dev,
                expected_range=exp_range, tolerance=result,
                on_failure=failure, function=func,
                category="Measurement",
                caption=last_signal or "Result",
            ))
            i += 1
            continue

        # ── TST_YAHAB ──
        if func == "TST_YAHAB":
            if signal_stack:
                last_signal = " / ".join(signal_stack)
                signal_stack.clear()
            tol = resolve_tolerance(result, tolerances)
            exp_range = format_range(*tol) if tol else ""
            failure = format_failure(result, *tol) if tol else ""
            np = step.get("named_params", {})
            cmd = np.get("command", get_param_value(step, "command", 1))
            addr = np.get("address", get_param_value(step, "address", 2))
            val = np.get("value", get_param_value(step, "value", 3))
            cmd_type = "Write" if cmd == "$00C5" or cmd == "$00D5" else "Read" if cmd == "$00C4" else cmd
            action_desc = f"{cmd_type} port {addr}, data={val}" if addr else "Test YAHAB register I/O"
            friendly = f"YAHAB {cmd_type} {addr}: {last_signal}" if last_signal and addr else \
                       f"YAHAB {cmd_type}: {last_signal}" if last_signal else \
                       f"YAHAB {cmd_type} {addr}" if addr else "YAHAB Register"
            rows.append(make_row(
                step_name=f"YAHAB: {last_signal}" if last_signal else "YAHAB Register",
                friendly_name=friendly,
                action=action_desc,
                signal=last_signal, meas_type="Register I/O",
                expected_range=exp_range, tolerance=result,
                on_failure=failure, function=func,
                category="Measurement",
                status="wrapper" if cat == "wrapper" else "pending",
                caption=last_signal or "Result",
            ))
            i += 1
            continue

        # ── comp_param ──
        if func == "comp_param":
            if signal_stack:
                last_signal = " / ".join(signal_stack)
                signal_stack.clear()
            np = step.get("named_params", {})
            expected = np.get("expected", "?")
            tol_val = np.get("tolerance", "")
            try:
                exp_f, tol_f = float(expected), float(tol_val)
                range_str = f"{exp_f - tol_f} to {exp_f + tol_f}"
            except ValueError:
                range_str = f"{expected} +/- {tol_val}"
            friendly = f"{last_signal}: {expected} +/- {tol_val}" if last_signal else f"Compare: {expected} +/- {tol_val}"
            rows.append(make_row(
                step_name=f"Compare: {last_signal}" if last_signal else f"Compare: {expected} +/- {tol_val}",
                friendly_name=friendly,
                action=f"Compare measurement to {expected} +/- {tol_val}",
                signal=last_signal, meas_type="Comparison",
                expected_range=range_str, tolerance=result or "inline",
                on_failure=f"FAIL if outside {range_str}",
                function="comp_param", category="Measurement",
                caption=last_signal or "Result",
            ))
            i += 1
            continue

        # ── tst ──
        if func == "tst":
            if signal_stack:
                last_signal = " / ".join(signal_stack)
                signal_stack.clear()
            var = get_param_value(step, "variable", 1)
            tol = resolve_tolerance(result, tolerances)
            exp_range = format_range(*tol) if tol else ""
            failure = format_failure(result, *tol) if tol else ""
            friendly = f"Check {last_signal} [{result}]" if last_signal else f"Check {var} [{result}]"
            rows.append(make_row(
                step_name=f"Check: {last_signal}" if last_signal else f"Check {var}",
                friendly_name=friendly,
                action=f"Verify {var} against tolerance {result}",
                signal=last_signal, meas_type="Check",
                expected_range=exp_range, tolerance=result,
                on_failure=failure, function="tst",
                category="Measurement",
                status="wrapper" if cat == "wrapper" else "pending",
                caption=last_signal or "Result",
            ))
            i += 1
            continue

        # ── CON_PS_HP: handle both named_params and params ──
        if func == "CON_PS_HP":
            v = get_param_value(step, "voltage", 1) or "?"
            curr = get_param_value(step, "currentLimit", 4) or get_param_value(step, "current", 4) or "?"
            rows.append(make_row(
                step_name=f"Power ON: {v} / {curr}",
                friendly_name=f"Power ON: {v} @ {curr}",
                action=f"Turn on power supply at {v}, current limit {curr}",
                meas_type="Power Supply", function="CON_PS_HP",
                category="Power",
                status="wrapper" if cat == "wrapper" else "pending",
            ))
            i += 1
            continue

        if func == "DCON_PS_HP":
            rows.append(make_row(
                step_name="Power OFF",
                friendly_name="Power OFF",
                action="Turn off and disconnect power supply",
                meas_type="Power Supply", function="DCON_PS_HP",
                category="Power",
            ))
            i += 1
            continue

        if func == "PS_V_SET":
            v = get_param_value(step, "voltage", 1) or "?"
            rows.append(make_row(
                step_name=f"Set Voltage: {v}",
                friendly_name=f"Set Voltage: {v}",
                action=f"Set power supply output to {v}",
                meas_type="Power Supply", function="PS_V_SET",
                category="Power",
            ))
            i += 1
            continue

        if func == "PS_I_SET":
            curr = get_param_value(step, "current", 1) or "?"
            rows.append(make_row(
                step_name=f"Set Current: {curr}",
                friendly_name=f"Set Current: {curr}",
                action=f"Set power supply current limit to {curr}",
                meas_type="Power Supply", function="PS_I_SET",
                category="Power",
            ))
            i += 1
            continue

        # ── CON / DISCON (matrix group connect/disconnect) ──
        if func == "CON":
            dev = clean_pin(get_param_value(step, "device", 1) or "")
            if signal_stack:
                last_signal = " / ".join(signal_stack)
                signal_stack.clear()
            rows.append(make_row(
                step_name=f"Relay ON: {dev}" if dev else "Relay ON",
                friendly_name=f"Relay ON: {dev}" if dev else "Relay ON",
                action=f"Execute CON with {dev}",
                signal=last_signal, function="CON",
                category="Command",
                status="wrapper" if cat == "wrapper" else "pending",
            ))
            i += 1
            continue

        if func == "DISCON":
            dev = clean_pin(get_param_value(step, "device", 1) or "")
            rows.append(make_row(
                step_name=f"Relay OFF: {dev}" if dev else "Relay OFF",
                friendly_name=f"Relay OFF: {dev}" if dev else "Relay OFF",
                action=f"Disconnect device/pin group {dev}",
                function="DISCON", category="Command",
                status="wrapper" if cat == "wrapper" else "pending",
            ))
            i += 1
            continue

        # ── delay (only standalone delays, not absorbed ones) ──
        if func == "delay":
            p = step.get("params", {})
            unit = p.get("param1", "")
            val = p.get("param2", "")
            if unit == "MIL":
                desc = f"{val} ms"
            elif unit == "SEC":
                desc = f"{val} sec"
            else:
                desc = f"{val} {unit}"
            rows.append(make_row(
                step_name=f"Wait {desc}",
                friendly_name=f"Wait {desc}",
                action=f"Delay {desc}",
                function="Wait", category="Flow",
                status="flow",
            ))
            i += 1
            continue

        # ── IdrClrFlg / idr ──
        if func in ("IdrClrFlg", "idr"):
            label = get_param_value(step, "label", 1)
            friendly = "Init: Clear Flags" if func == "IdrClrFlg" else "Init: IDR Status"
            rows.append(make_row(
                step_name="Clear flags and initialize",
                friendly_name=friendly,
                action="Clear flags and initialize" + (f" ({label})" if label else ""),
                function=func, category="Init",
            ))
            i += 1
            continue

        # ── store_mes: measurement step OR absorbed ──
        if func == "store_mes":
            var_name = get_param_value(step, "variableName", 4)

            # Pattern: CON_MAT → delay → store_mes → DISCON_MAT
            # store_mes IS the measurement (reads DMM + stores result)
            if pending_pins:
                if signal_stack:
                    last_signal = signal_stack[-1]
                    signal_stack.clear()
                pin1, pin2 = pending_pins
                pins_str = f"{pin1}  <->  {pin2}"
                step_name = f"{pin1}  to  {pin2}"
                friendly = f"{last_signal}: {pin1} to {pin2} (store)" if last_signal else f"{pin1} to {pin2} (store)"
                action = f"Measure {dmm_mode_human} between {pin1} and {pin2}"
                if pending_delay:
                    action += f" (settle {pending_delay}ms)"

                tol = resolve_tolerance(result, tolerances)
                exp_range = format_range(*tol) if tol else ""
                failure = format_failure(result, *tol) if tol else ""

                rows.append(make_row(
                    step_name=step_name,
                    friendly_name=friendly,
                    action=action,
                    signal=last_signal,
                    pins=pins_str,
                    meas_type=dmm_mode_human or "DC Voltage",
                    expected_range=exp_range,
                    tolerance=result,
                    on_failure=failure,
                    function="CON_MAT, store_mes, DISCON_MAT",
                    category="Measurement",
                    local_var=var_name,
                    caption=last_signal or "Result",
                ))
                pending_pins = None
                pending_delay = None
                i += 1
                continue

            # No pending_pins: absorb into the last meaningful output row
            target = None
            for j in range(len(rows) - 1, -1, -1):
                if rows[j]["category"] not in ("Flow", "Init"):
                    target = rows[j]
                    break
            if target is None and rows:
                target = rows[-1]
            if target:
                target["local_var"] = var_name
                target["phantom_after"] = target.get("phantom_after", 0) + 1
            i += 1
            continue

        # ── calculate ──
        if func == "calculate":
            p = step.get("params", {})
            op = p.get("param1", "")
            a = p.get("param2", "")
            b = p.get("param3", "")
            dest = p.get("param4", "")
            # Map operation to OTM function name and symbol
            _OP_MAP = {"plus": ("Add", "+"), "minus": ("Subtract", "-"),
                       "mul": ("Multiply", "*"), "div": ("Divide", "/")}
            otm_func, op_sym = _OP_MAP.get(op, (op.capitalize(), op))
            rows.append(make_row(
                step_name=f"{a} {op_sym} {b}",
                friendly_name=f"{dest} = {a} {op_sym} {b}" if dest else f"{a} {op_sym} {b}",
                action=f"Calculate {dest} = {a} {op} {b}",
                signal=last_signal, meas_type="Calculation",
                function=otm_func, category="Data",
                status="pending" if cat == "wrapper_pending" else "wrapper",
            ))
            i += 1
            continue

        # ── case / label / call ──
        if func in ("case", "label", "call", "goto", "set"):
            p = step.get("params", {})
            if func == "case":
                cond = p.get("param1", "")
                target = p.get("param3", "")
                friendly = f"If {cond} then {target}"
                rows.append(make_row(
                    step_name=f"If {cond} -> {target}",
                    friendly_name=friendly,
                    action=f"Branch: if {cond} then jump to {target}",
                    function="case", category="Flow", status="flow",
                ))
            elif func == "label":
                lbl = p.get('param1', '')
                rows.append(make_row(
                    step_name=f"Label: {lbl}",
                    friendly_name=f"Label: {lbl}",
                    action="Jump target label",
                    function="label", category="Flow", status="flow",
                ))
            elif func == "call":
                sub_name = p.get("param2", "")
                rows.append(make_row(
                    step_name=f"Call: {sub_name}" if sub_name else "Call subroutine",
                    friendly_name=f"Call: {sub_name}" if sub_name else "Call subroutine",
                    action="Call subroutine",
                    function="call", category="Flow", status="flow",
                ))
            # set, goto → skip
            i += 1
            continue

        # ── push_param: silently absorb ──
        if func == "push_param":
            i += 1
            continue

        # ── dummy: skip ──
        if func == "dummy":
            i += 1
            continue

        # ── All other functions ──
        if signal_stack:
            last_signal = " / ".join(signal_stack)
            signal_stack.clear()

        np = step.get("named_params", step.get("params", {}))
        p = step.get("params", {})
        tol = resolve_tolerance(result, tolerances) if result else None
        exp_range = format_range(*tol) if tol else ""
        failure = format_failure(result, *tol) if tol else ""

        params_brief = ""
        if np and isinstance(np, dict):
            params_brief = ", ".join(str(v) for v in np.values() if v)

        impl_note = " [NOT IMPLEMENTED]" if cat == "wrapper_pending" else ""
        status = "wrapper" if cat == "wrapper" else ("pending" if cat == "wrapper_pending" else "flow")

        # ── Build friendly name per function ──
        friendly = _build_friendly_name(func, np, p, last_signal)

        rows.append(make_row(
            step_name=f"{func}" + (f"({params_brief})" if params_brief else "") + impl_note,
            friendly_name=friendly,
            action=f"Execute {func}" + (f" with {params_brief}" if params_brief else ""),
            signal=last_signal,
            expected_range=exp_range, tolerance=result,
            on_failure=failure, function=func,
            category="Command" if cat != "otm_flow" else "Flow",
            status=status,
        ))
        i += 1

    return rows


def make_row(step_name="", friendly_name="", action="", signal="", pins="",
             meas_type="", expected_range="", tolerance="", on_failure="",
             function="", category="", status="wrapper", no_number=False,
             phantom_before=0, phantom_after=0, local_var="", caption=""):
    """
    phantom_before: hidden steps before this row that consume step numbers.
    phantom_after: hidden steps after this row that consume step numbers
                   (e.g., store_mes absorbed into DMM_READ).
    local_var: variable name from absorbed store_mes step.
    caption: signal remark text (from remark buffer).
    """
    return {
        "step_name": step_name, "friendly_name": friendly_name,
        "action": action, "signal": signal,
        "pins": pins, "meas_type": meas_type, "expected_range": expected_range,
        "tolerance": tolerance, "on_failure": on_failure, "function": function,
        "category": category, "status": status, "no_number": no_number,
        "phantom_before": phantom_before, "phantom_after": phantom_after,
        "local_var": local_var, "caption": caption,
    }


# ───────── Excel formatting ─────────

HEADER_FILL = PatternFill(start_color="2F5496", end_color="2F5496", fill_type="solid")
HEADER_FONT = Font(bold=True, color="FFFFFF", size=11, name="Calibri")
THIN_BORDER = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin"),
)

CATEGORY_FILLS = {
    "Measurement": PatternFill(start_color="E2EFDA", end_color="E2EFDA", fill_type="solid"),
    "Setup":       PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid"),
    "Power":       PatternFill(start_color="FFF2CC", end_color="FFF2CC", fill_type="solid"),
    "Init":        PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid"),
    "Flow":        PatternFill(start_color="F2F2F2", end_color="F2F2F2", fill_type="solid"),
    "Data":        PatternFill(start_color="E4DFEC", end_color="E4DFEC", fill_type="solid"),
    "Command":     PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid"),
    "Operator":    PatternFill(start_color="FFD966", end_color="FFD966", fill_type="solid"),
}
PENDING_FONT = Font(italic=True, color="CC0000", name="Calibri")

HEADERS = [
    "#", "Step Name", "Friendly Name", "Action Description", "Signal Name",
    "Pins (Pin1 <-> Pin2)", "Measurement Type", "Expected Range",
    "Tolerance", "On Failure", "OTM Function", "LOCAL VAR", "Caption"
]
COL_WIDTHS = [6, 34, 38, 50, 22, 32, 18, 25, 14, 30, 30, 16, 24]


def write_headers(ws, row=1):
    for col, h in enumerate(HEADERS, 1):
        cell = ws.cell(row=row, column=col, value=h)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN_BORDER


def build_procedure_sheet(wb, test_data, test_num, test_name, tolerances):
    safe_name = re.sub(r'[\\/?*\[\]:]+', '-', test_name).strip('-')
    sheet_title = f"{test_num}_{safe_name}"[:31]
    ws = wb.create_sheet(title=sheet_title)

    write_headers(ws)
    proc_rows = build_procedure_rows(test_data.get("steps", []), tolerances)

    step_num = 0
    excel_row = 1
    for row in proc_rows:
        excel_row += 1
        # InfoMessage / no_number rows don't get a step number
        if row.get("no_number"):
            num_val = ""
        else:
            # Account for hidden/merged steps
            step_num += row.get("phantom_before", 0)
            step_num += 1
            num_val = step_num
            # phantom_after: hidden steps after this row (e.g., absorbed store_mes)
            step_num += row.get("phantom_after", 0)

        data = [
            num_val, row["step_name"], row.get("friendly_name", ""),
            row["action"], row["signal"],
            row["pins"], row["meas_type"], row["expected_range"],
            row["tolerance"], row["on_failure"], row["function"],
            row.get("local_var", ""), row.get("caption", ""),
        ]
        fill = CATEGORY_FILLS.get(row["category"])
        is_pending = row["status"] == "pending"

        for col, val in enumerate(data, 1):
            cell = ws.cell(row=excel_row, column=col, value=val)
            cell.border = THIN_BORDER
            cell.alignment = Alignment(wrap_text=True, vertical="top")
            if fill:
                cell.fill = fill
            if is_pending:
                cell.font = PENDING_FONT

    for idx, w in enumerate(COL_WIDTHS, 1):
        ws.column_dimensions[get_column_letter(idx)].width = w
    ws.freeze_panes = "A2"
    return len(proc_rows)


def build_index_sheet(wb, test_info_list):
    ws = wb.active
    ws.title = "Index"
    idx_headers = [
        "Test #", "Test Name", "Purpose", "Procedure Steps",
        "Measurements", "Pending", "DMM Modes", "Devices", "Pins"
    ]
    for col, h in enumerate(idx_headers, 1):
        cell = ws.cell(row=1, column=col, value=h)
        cell.font = HEADER_FONT
        cell.fill = HEADER_FILL
        cell.alignment = Alignment(horizontal="center", wrap_text=True)
        cell.border = THIN_BORDER

    for i, info in enumerate(test_info_list, 2):
        data = [
            info["num"], info["name"], info["purpose"],
            info["proc_steps"], info["measurements"],
            info["pending"], info["dmm_modes"],
            info["devices"], info["pin_count"],
        ]
        for col, val in enumerate(data, 1):
            cell = ws.cell(row=i, column=col, value=val)
            cell.border = THIN_BORDER
            cell.alignment = Alignment(vertical="top", wrap_text=True)

    widths = [8, 28, 28, 14, 14, 10, 20, 25, 8]
    for idx, w in enumerate(widths, 1):
        ws.column_dimensions[get_column_letter(idx)].width = w
    ws.freeze_panes = "A2"


# ───────── main ─────────

def main():
    parser = argparse.ArgumentParser(description="Generate MASHA Test Procedure Document")
    parser.add_argument("--test", nargs="+", type=int, help="Specific test numbers")
    parser.add_argument("--output", type=str, help="Output file path")
    args = parser.parse_args()

    tolerances = load_json(TOLERANCE_FILE)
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
        steps = data.get("steps", [])
        proc_step_count = build_procedure_sheet(wb, data, test_num, test_name, tolerances)

        # Stats
        meas_funcs = {"DMM_READ", "PS_READ", "TC_READ", "comp_param", "tst", "TST_YAHAB"}
        meas_count = sum(1 for s in steps if s.get("function") in meas_funcs)
        pending_count = sum(1 for s in steps if s.get("category") == "wrapper_pending")
        dmm_modes = sorted(set(
            s.get("named_params", {}).get("mode", "")
            for s in steps if s.get("function") == "DMM_SETUP"
        ))
        devices = sorted(set(
            s.get("named_params", {}).get("device", "")
            for s in steps if s.get("function") in ("CON_MAT", "DISCON_MAT")
            and s.get("named_params", {}).get("device")
        ))
        pins = set()
        for s in steps:
            if s.get("function") in ("CON_MAT", "DISCON_MAT"):
                np = s.get("named_params", {})
                if np.get("pin1"): pins.add(np["pin1"])
                if np.get("pin2"): pins.add(np["pin2"])

        test_info_list.append({
            "num": int(test_num) if test_num.isdigit() else test_num,
            "name": test_name, "purpose": data.get("test_purpose", ""),
            "proc_steps": proc_step_count, "measurements": meas_count,
            "pending": pending_count,
            "dmm_modes": ", ".join(m for m in dmm_modes if m) or "None",
            "devices": ", ".join(devices) or "None",
            "pin_count": len(pins),
        })

    test_info_list.sort(key=lambda x: x["num"] if isinstance(x["num"], int) else 9999)
    build_index_sheet(wb, test_info_list)
    wb.move_sheet("Index", offset=-len(wb.sheetnames) + 1)
    wb.save(str(output_path))
    print(f"\nGenerated: {output_path}")
    print(f"  {len(test_info_list)} tests, {len(wb.sheetnames)} sheets")


if __name__ == "__main__":
    main()
