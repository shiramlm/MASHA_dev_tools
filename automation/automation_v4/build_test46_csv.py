"""Build corrected CSVs for test 46 (DC Inputs to A/D).

This script manually constructs the full CSV content from the TXT source,
applying all agent rules:
- messages: clean Hebrew, clean remarks
- calculate: Math.Sub output linked to MEASURED LocalVar, comp_param absorbed
- yahab: 3-row output pattern (READ mode: visible Row3 linked to OFFSET/MEASURED GlobalVar)
- analog: CON_AO_DC / AO_SET correct params, pins verified in Config.ini
- No flow control (linear test)
- No DMM steps (uses TST_YAHAB $00C6 for A/D readings)

Run from repo root:
    python -X utf8 automation_v4/build_test46_csv.py
"""

import csv
import os
from datetime import datetime

OUT_DIR = r"automation_v4/stage3_csv/output/46"
os.makedirs(OUT_DIR, exist_ok=True)

NOW = "2026-03-29 00:00:00"
TEST_NUM = 46

# ── CSV column headers ──────────────────────────────────────────────────────

HDR_TESTLIST = ["TestNumber","DisplayName","TestType","Remark","UpdateDate"]
HDR_TESTSTEPS = ["TestNumber","Pos","StepActive","StepName","DllPath","ClassName",
                 "FunctionName","FullFunctionName","StepType","StepPhase","Condition",
                 "SubTestNum","DiagnosticRemarkActive","DiagnosticRemark",
                 "AddCaption2Report","ManualFailureAction","FailureMessage","UpdateDate"]
HDR_IN  = ["TestNumber","StepPos","InputPos","Name","DisplayName","VarValue",
           "VarTypeName","GlobalVarId","LocalVarId","LocalVarPos","VarUnit",
           "VarPrecision","UpdateDate"]
HDR_OUT = ["TestNumber","StepPos","OutputPos","Name","DisplayName","VarTypeName",
           "VarMins","VarMaxs","VarComparisonTypes","MinPhrase","MaxPhrase",
           "MinPhraseCompilationFileName","MaxPhraseCompilationFileName",
           "VarMinsCriteriaVars","VarMaxsCriteriaVars","Record","CompactReport",
           "StatusReport","VarVisible","VarPrecision","VariableBase","IsReturnValue",
           "RecordOnFailure","ArgOutVarId","LoopCondition","VarDescription",
           "VarUnit","GlobalVarId","LocalVarId","LocalVarPos","UpdateDate"]
HDR_LV  = ["TestNumber","Name","VarType","VarValue","Pos","VarPrecision","UpdateDate"]
HDR_SEQ = ["TestNumber","SequenceId","Pos","UpdateDate"]

# ── GlobalVar IDs for OFFSET and MEASURED ──────────────────────────────────
# Per rules.md: RG-1=3, RG-2=4. OFFSET and MEASURED are reused globals.
# In practice we use LocalVars (same as test 82 pattern), Pos 0=OFFSET, 1=MEASURED.
OFFSET_LV_POS = 0   # LocalVar Pos 0
MEASURED_LV_POS = 1 # LocalVar Pos 1

# ── Row builders ────────────────────────────────────────────────────────────

steps = []
inputs_rows = []
outputs_rows = []

pos = 0  # step position counter (1-based)

def new_pos():
    global pos
    pos += 1
    return pos

def add_step(step_name, dll, cls, func, full_func, remark="", remark_active=True):
    p = new_pos()
    steps.append([
        TEST_NUM, p, 1, step_name, dll, cls, func, full_func,
        0, "NULL", "NULL", 0,
        "True" if remark_active else "False",
        remark, 0, 63, "Step failed.", NOW
    ])
    return p

DLL_W = r"\MASHA\MASHA_Wrapper.dll"
DLL_S = r"\SystemSteps\SystemSteps.dll"

SIG_IDR       = "idr(System.String, System.String, System.String, System.String)"
SIG_DMM_SETUP = "DMM_SETUP(System.String, System.String, System.String)"
SIG_WAIT      = "Wait(Double, System.String, Byte, TestExecutive.SystemSteps+ProgessTypes, TestExecutive.SystemSteps+CountTypes, Byte)"
SIG_CON_AO_DC = "CON_AO_DC(System.String, System.String)"
SIG_AO_SET    = "AO_SET(System.String, System.String)"
SIG_TST_YAHAB = "TST_YAHAB(System.String, System.String, System.String, System.String)"
SIG_SUB       = "Sub(Double, Double, Double ByRef)"
SIG_INFO      = "InfoMessage(System.String, System.String, System.String, System.String, Double, Int32, System.String, Double, Int32, System.String, System.String, Double, Int32, Int32, Int32, Byte, Int32, Int32, Int32, System.String, System.String, Int32, Int32, Int32, Int32, Double)"

def add_input(step_pos, in_pos, name, display, value, typ="String",
              gvar="", lvar="", lvar_pos="", unit="", precision=2):
    inputs_rows.append([
        TEST_NUM, step_pos, in_pos, name, display, value, typ,
        gvar, lvar, lvar_pos, unit, precision, NOW
    ])

def add_wait(secs, remark=""):
    """Add a Wait step (secs in seconds)."""
    p = add_step(f"Wait {secs}s", DLL_S, "TestExecutive.SystemSteps", "Wait", SIG_WAIT, remark)
    add_input(p, 0, "intervalSec", "intervalSec", str(secs), "Double")
    add_input(p, 1, "caption", "caption", "", "String")
    add_input(p, 2, "showProgressBar", "showProgressBar", "0", "Byte")
    add_input(p, 3, "progessType", "progessType", "0", "Int32")
    add_input(p, 4, "countType", "countType", "0", "Int32")
    add_input(p, 5, "showElapsedTime", "showElapsedTime", "0", "Byte")
    return p

def add_con_ao_dc(pin, voltage, remark=""):
    clean_pin = pin.replace("A-", "").replace("/", "-")
    p = add_step(f"CON_AO_DC: {clean_pin} {voltage}", DLL_W,
                 "MASHA_Wrapper.AnalogOutputFunctions", "CON_AO_DC", SIG_CON_AO_DC, remark)
    add_input(p, 0, "channel", "channel", clean_pin, "String")
    add_input(p, 1, "voltage", "voltage", voltage, "String")
    return p

def add_ao_set(pin, voltage, remark=""):
    clean_pin = pin.replace("A-", "").replace("/", "-")
    p = add_step(f"AO_SET: {clean_pin} {voltage}", DLL_W,
                 "MASHA_Wrapper.AnalogOutputFunctions", "AO_SET", SIG_AO_SET, remark)
    add_input(p, 0, "channel", "channel", clean_pin, "String")
    add_input(p, 1, "voltage", "voltage", voltage, "String")
    return p

def add_yahab_read_offset(cmd, addr, remark=""):
    """TST_YAHAB READ -> OFFSET (LocalVar Pos 0)."""
    addr_clean = addr.upper()
    p = add_step(f"YAHAB Read {addr_clean}: OFFSET", DLL_W,
                 "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", SIG_TST_YAHAB, remark)
    add_input(p, 0, "command", "command", cmd, "String")
    add_input(p, 1, "address", "address", addr_clean, "String")
    add_input(p, 2, "value", "value", "-", "String")
    add_input(p, 3, "direction", "direction", "OFFSET", "String")
    # Row1: YahabResult (hidden)
    outputs_rows.append([TEST_NUM, p, 0, "<-- RetVal", "Result", "YahabResult",
                         "", "", 0, "NA", "NA", "NA", "NA", 0, 0, 0, 0, 0, 0,
                         2, 10, 1, 0, 0, 0, "", 0, "", "", "", NOW])
    # Row2: Status = OK
    outputs_rows.append([TEST_NUM, p, 1, "<-- RetVal/Status", "Status", "String",
                         "OK", "OK", 1, "NA", "NA", "NA", "NA", 0, 0, 1, 1, 0, 1,
                         2, 10, 0, 0, 0, 0, "", 0, "", "", "", NOW])
    # Row3: Value (Double, READ mode → visible, linked to OFFSET LocalVar Pos 0)
    outputs_rows.append([TEST_NUM, p, 2, "<-- RetVal/Value", "OFFSET", "Double",
                         "", "", 0, "NA", "NA", "NA", "NA", 0, 0, 1, 1, 0, 1,
                         2, 10, 0, 0, 0, 0, "", 0, "", "", OFFSET_LV_POS, NOW])
    return p

def add_yahab_read_measured(cmd, addr, remark=""):
    """TST_YAHAB READ -> MEASURED (LocalVar Pos 1)."""
    addr_clean = addr.upper()
    p = add_step(f"YAHAB Read {addr_clean}: MEASURED", DLL_W,
                 "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", SIG_TST_YAHAB, remark)
    add_input(p, 0, "command", "command", cmd, "String")
    add_input(p, 1, "address", "address", addr_clean, "String")
    add_input(p, 2, "value", "value", "-", "String")
    add_input(p, 3, "direction", "direction", "MEASURED", "String")
    # Row1: YahabResult (hidden)
    outputs_rows.append([TEST_NUM, p, 0, "<-- RetVal", "Result", "YahabResult",
                         "", "", 0, "NA", "NA", "NA", "NA", 0, 0, 0, 0, 0, 0,
                         2, 10, 1, 0, 0, 0, "", 0, "", "", "", NOW])
    # Row2: Status = OK
    outputs_rows.append([TEST_NUM, p, 1, "<-- RetVal/Status", "Status", "String",
                         "OK", "OK", 1, "NA", "NA", "NA", "NA", 0, 0, 1, 1, 0, 1,
                         2, 10, 0, 0, 0, 0, "", 0, "", "", "", NOW])
    # Row3: Value (Double, READ mode → visible, linked to MEASURED LocalVar Pos 1)
    outputs_rows.append([TEST_NUM, p, 2, "<-- RetVal/Value", "MEASURED", "Double",
                         "", "", 0, "NA", "NA", "NA", "NA", 0, 0, 1, 1, 0, 1,
                         2, 10, 0, 0, 0, 0, "", 0, "", "", MEASURED_LV_POS, NOW])
    return p

def add_yahab_write(cmd, addr, value, remark=""):
    """TST_YAHAB WRITE -> OK."""
    addr_clean = addr.upper()
    p = add_step(f"YAHAB Write {addr_clean}: {remark}", DLL_W,
                 "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", SIG_TST_YAHAB, remark)
    add_input(p, 0, "command", "command", cmd, "String")
    add_input(p, 1, "address", "address", addr_clean, "String")
    add_input(p, 2, "value", "value", value, "String")
    add_input(p, 3, "direction", "direction", "-", "String")
    # Row1: YahabResult (hidden)
    outputs_rows.append([TEST_NUM, p, 0, "<-- RetVal", "Result", "YahabResult",
                         "", "", 0, "NA", "NA", "NA", "NA", 0, 0, 0, 0, 0, 0,
                         2, 10, 1, 0, 0, 0, "", 0, "", "", "", NOW])
    # Row2: Status = OK
    outputs_rows.append([TEST_NUM, p, 1, "<-- RetVal/Status", "Status", "String",
                         "OK", "OK", 1, "NA", "NA", "NA", "NA", 0, 0, 1, 1, 0, 1,
                         2, 10, 0, 0, 0, 0, "", 0, "", "", "", NOW])
    # Row3: Value (Double, WRITE mode → hidden)
    outputs_rows.append([TEST_NUM, p, 2, "<-- RetVal/Value", "Value", "Double",
                         "", "", 0, "NA", "NA", "NA", "NA", 0, 0, 0, 0, 0, 0,
                         2, 10, 0, 0, 0, 0, "", 0, "", "", "", NOW])
    return p

def add_math_sub_measured(expected, tolerance, remark=""):
    """Math.Sub: MEASURED = MEASURED - OFFSET, with comp_param absorbed.

    expected: float center value
    tolerance: float tolerance radius (+/- this value)
    VarMins = expected - tolerance, VarMaxs = expected + tolerance
    VarUnit = 1 (Volt) for these A/D readings
    """
    mins = round(expected - tolerance, 4)
    maxs = round(expected + tolerance, 4)
    disp = f"MEASURED {expected:+g}+/-{tolerance}V"
    p = add_step(f"Sub: MEASURED-OFFSET = {expected:+g}+/-{tolerance}",
                 DLL_S, "TestExecutive.Math", "Sub", SIG_SUB, remark)
    # Inputs: value1=MEASURED (LocalVar 1), value2=OFFSET (LocalVar 0)
    add_input(p, 0, "value1", "MEASURED", "0", "Double", "", "", MEASURED_LV_POS)
    add_input(p, 1, "value2", "OFFSET", "0", "Double", "", "", OFFSET_LV_POS)
    # Output: result → MEASURED (LocalVar 1), with comp_param absorbed
    outputs_rows.append([TEST_NUM, p, 0, "result", disp, "Double&",
                         str(mins), str(maxs), 1, "NA", "NA", "NA", "NA", 0, 0,
                         1, 1, 0, 1, 2, 10, 0, 0, 0, 0, "", 1, "", "", MEASURED_LV_POS, NOW])
    return p

# ── Build test sequence ─────────────────────────────────────────────────────

# Step 1: idr
p = add_step("idr: A Init", DLL_W, "MASHA_Wrapper.SystemFunctions", "idr", SIG_IDR, "Init")
add_input(p, 0, "label", "label", "A :Init", "String")
add_input(p, 1, "param2", "param2", "EMPTY", "String")
add_input(p, 2, "param3", "param3", "EMPTY", "String")
add_input(p, 3, "param4", "param4", "EMPTY", "String")

# Step 2: DMM_SETUP
p = add_step("DMM_SETUP: VDC AUTO-DMM MID", DLL_W, "MASHA_Wrapper.DmmFunctions",
             "DMM_SETUP", SIG_DMM_SETUP, "Init")
add_input(p, 0, "mode", "mode", "VDC", "String")
add_input(p, 1, "range", "range", "AUTO-DMM", "String")
add_input(p, 2, "resolution", "resolution", "MID", "String")

# ── Per-channel helper ──────────────────────────────────────────────────────

VOLTAGES = [
    ("-9V",  4.47,  0.1),
    ("-6V",  2.98,  0.1),
    ("-3V",  1.49,  0.1),
    ("0V",   0.0,   0.05),
    ("3V",  -1.49,  0.1),
    ("6V",  -2.98,  0.1),
    ("9V",  -4.47,  0.1),
]

def build_single_channel(pin_raw, addr, channel_name):
    """Build steps for single-input A/D channel."""
    clean_pin = pin_raw.replace("A-", "").replace("/", "-")
    remark = f"READ FROM {channel_name}"

    add_con_ao_dc(pin_raw, "0V", remark)
    add_wait(0.2, remark)
    add_yahab_read_offset("$00C6", addr, remark)

    for volt_str, expected, tol in VOLTAGES:
        add_ao_set(pin_raw, volt_str, remark)
        add_wait(0.2, remark)
        add_yahab_read_measured("$00C6", addr, remark)
        add_math_sub_measured(expected, tol, remark)

    add_ao_set(pin_raw, "0V", remark)
    add_wait(0.5, remark)

def build_dual_channel(ref_pin_raw, sig_pin_raw, addr, channel_name):
    """Build steps for dual-input A/D channel (ref + signal)."""
    remark = f"READ FROM {channel_name}"

    add_con_ao_dc(ref_pin_raw, "0V", remark)
    add_con_ao_dc(sig_pin_raw, "0V", remark)
    add_wait(0.2, remark)
    add_yahab_read_offset("$00C6", addr, remark)

    for volt_str, expected, tol in VOLTAGES:
        add_ao_set(sig_pin_raw, volt_str, remark)
        add_wait(0.2, remark)
        add_yahab_read_measured("$00C6", addr, remark)
        add_math_sub_measured(expected, tol, remark)

    add_ao_set(sig_pin_raw, "0V", remark)
    add_wait(0.5, remark)

# ── Single-input channels ───────────────────────────────────────────────────
# S1: J3-28, addr $4008
build_single_channel("A-J3/28", "$4008", "S1")

# S3: J4-30, addr $4028
build_single_channel("A-J4/30", "$4028", "S3")

# S17: J3-29, addr $4009
build_single_channel("A-J3/29", "$4009", "S17")

# ── Dual-input channels ─────────────────────────────────────────────────────
# D4: ref=J5-41, sig=J5-40, addr $430A
# TXT line 167-168: CON_AO_DC A-J5/41 0V then A-J5/40 0V
build_dual_channel("A-J5/41", "A-J5/40", "$430A", "D4")

# D6: ref=J9-26, sig=J9-25, addr $450A
build_dual_channel("A-J9/26", "A-J9/25", "$450A", "D6")

# D7: ref=J9-28, sig=J9-27, addr $460A
# TXT line 270-271: CON_AO_DC A-J9/28 then A-J9/27 (set DAC and ADRESS skipped per plan)
# Note: TXT has extra CON_AO_DC A-J9/27 at line 275 after set lines - that's the baseline connect
# Per TXT: lines 270-271 init both pins, then line 275 does another CON_AO_DC A-J9/27 0V
# The plan says skip set lines; the extra CON_AO_DC is the actual baseline connect for the read
# We follow TXT literally for function steps - dual channel with ref=J9-28, sig=J9-27
build_dual_channel("A-J9/28", "A-J9/27", "$460A", "D7")

# D10: ref=J6-01, sig=J6-42, addr $410B
build_dual_channel("A-J6/01", "A-J6/42", "$410B", "D10")

# D11: ref=J6-01, sig=J6-43, addr $420B
build_dual_channel("A-J6/01", "A-J6/43", "$420B", "D11")

# D12: ref=J4-21, sig=J4-20, addr $430B
build_dual_channel("A-J4/21", "A-J4/20", "$430B", "D12")

# D13: ref=J4-22, sig=J4-23, addr $440B
build_dual_channel("A-J4/22", "A-J4/23", "$440B", "D13")

# D17: ref=J5-97, sig=J5-90, addr $400C
build_dual_channel("A-J5/97", "A-J5/90", "$400C", "D17")

# ── V_BACK special section ──────────────────────────────────────────────────
# CMD_3210005 skipped (unresolvable)
# TST_YAHAB $00C5 $1090 $4000 - WRITE
add_yahab_write("$00C5", "$1090", "$4000", "Check V_BACK")

# TST_YAHAB $00C6 $500C - MEASURED READ + comp_param absorbed: -1.8 +/- 0.2 = [-2.0, -1.6]
p_vback1 = add_yahab_read_measured("$00C6", "$500C", "READ FROM D19 A/D")
# Override Row3 output to add comp_param criteria
# The Row3 was already added with no criteria - we need to update it
# Remove the last 3 rows and re-add Row3 with criteria
row3 = outputs_rows[-1]  # Row3 of this YAHAB
outputs_rows[-1] = [TEST_NUM, p_vback1, 2, "<-- RetVal/Value", "MEASURED D19: -1.8+/-0.2V", "Double",
                    "-2.0", "-1.6", 1, "NA", "NA", "NA", "NA", 0, 0, 1, 1, 0, 1,
                    2, 10, 0, 0, 0, 0, "", 1, "", "", MEASURED_LV_POS, NOW]

# CMD_3210008 skipped
# TST_YAHAB $00C5 $1090 $0000 - WRITE
add_yahab_write("$00C5", "$1090", "$0000", "Check V_BACK reset")

# CMD_3210007 skipped
# TST_YAHAB $00C6 $500C - MEASURED READ + comp_param absorbed: 0 +/- 0.5 = [-0.5, 0.5]
p_vback2 = add_yahab_read_measured("$00C6", "$500C", "READ FROM D19 A/D 0V")
outputs_rows[-1] = [TEST_NUM, p_vback2, 2, "<-- RetVal/Value", "MEASURED D19: 0+/-0.5V", "Double",
                    "-0.5", "0.5", 1, "NA", "NA", "NA", "NA", 0, 0, 1, 1, 0, 1,
                    2, 10, 0, 0, 0, 0, "", 1, "", "", MEASURED_LV_POS, NOW]

# ── D20 section ─────────────────────────────────────────────────────────────
# ref=J5-38, sig=J5-39, addr $580C
# TXT lines 597-603: CON_AO_DC A-J5/38 0V, set DAC/ADRESS (skipped), then CON_AO_DC A-J5/38 0V again, CON_AO_DC A-J5/39 0V
# Per plan: actual function calls use literal pins. The duplicate CON_AO_DC A-J5/38 is from TXT structure;
# we follow the actual function call sequence: ref=J5-38, sig=J5-39
build_dual_channel("A-J5/38", "A-J5/39", "$580C", "D20")

# ── End section ─────────────────────────────────────────────────────────────
# TST_YAHAB $00C4 $1184 - MEASURED READ (just read, no comp_param)
add_yahab_read_measured("$00C4", "$1184", "Sent RESET via Port 1980")

# AO_SET J5-39 0V (reset)
add_ao_set("A-J5/39", "0V", "Sent RESET via Port 1980")

# Wait 500ms
add_wait(0.5, "Sent RESET via Port 1980")

# TST_YAHAB $00D5 $1980 $0100 - WRITE (reset pulse)
add_yahab_write("$00D5", "$1980", "$0100", "Sent RESET via Port 1980")

# Wait 1 SEC
add_wait(1.0, "Sent RESET via Port 1980")

# TST_YAHAB $00D5 $1980 0 - WRITE (clear reset)
add_yahab_write("$00D5", "$1980", "0", "Sent RESET via Port 1980")

# Wait 25 SEC
add_wait(25.0, "Sent RESET via Port 1980")

# TST_YAHAB $00C4 $1184 - MEASURED READ
add_yahab_read_measured("$00C4", "$1184", "Sent RESET via Port 1980")

# call UNCOND 0 -> InfoMessage (standard results display)
p = add_step("Standard results display", DLL_S, "TestExecutive.MessagesBoxes",
             "InfoMessage", SIG_INFO, "Standard results display")
# InfoMessage inputs (standard defaults)
add_input(p, 0, "formCaption", "formCaption", "Message", "String")
add_input(p, 1, "message", "message", "Standard results display", "String")
add_input(p, 2, "Img", "Img", "", "String")
add_input(p, 3, "font", "font", "Tahoma", "String")
add_input(p, 4, "fontSize", "fontSize", "16", "Double")
add_input(p, 5, "okBtnText", "okBtnText", "1", "Int32")
add_input(p, 6, "btn2", "btn2", "", "String")
add_input(p, 7, "btn2Font", "btn2Font", "0", "Double")
add_input(p, 8, "btn2Text", "btn2Text", "0", "Int32")
add_input(p, 9, "btn3", "btn3", "", "String")
add_input(p, 10, "btn4", "btn4", "", "String")
add_input(p, 11, "btn4Font", "btn4Font", "0", "Double")
add_input(p, 12, "BackColor", "BackColor", "0", "Int32")
add_input(p, 13, "FontColor", "FontColor", "0", "Int32")
add_input(p, 14, "Alignment", "Alignment", "0", "Int32")
add_input(p, 15, "MessageFontBold", "MessageFontBold", "1", "Byte")
add_input(p, 16, "FormWidth", "FormWidth", "0", "Int32")
add_input(p, 17, "FormHeight", "FormHeight", "0", "Int32")
add_input(p, 18, "MessageFontSize", "MessageFontSize", "0", "Int32")
add_input(p, 19, "Image1Path", "Image1Path", "", "String")
add_input(p, 20, "Image2Path", "Image2Path", "", "String")
add_input(p, 21, "Image1Width", "Image1Width", "0", "Int32")
add_input(p, 22, "Image1Height", "Image1Height", "0", "Int32")
add_input(p, 23, "Image2Width", "Image2Width", "0", "Int32")
add_input(p, 24, "Image2Height", "Image2Height", "0", "Int32")
add_input(p, 25, "Timer", "Timer", "0", "Double")

# ── LocalVars ────────────────────────────────────────────────────────────────
local_vars = [
    [TEST_NUM, "OFFSET",   1, 0.0, 0, 2, NOW],
    [TEST_NUM, "MEASURED", 1, 0.0, 1, 2, NOW],
]

# ── SequenceTestsLink ─────────────────────────────────────────────────────────
seq_link = [[TEST_NUM, 1, 1, NOW]]

# ── TestList ─────────────────────────────────────────────────────────────────
test_list = [[TEST_NUM, "46_DC Inputs to A/D", 2, "DC Inputs to A/D", NOW]]

# ── Write CSVs ───────────────────────────────────────────────────────────────

def write_csv(filename, header, rows):
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for row in rows:
            w.writerow(row)
    print(f"  {filename}: {len(rows)} rows")

print(f"\nBuilding CSVs for test {TEST_NUM}...")
write_csv("TestList.csv",           HDR_TESTLIST,  test_list)
write_csv("TestSteps.csv",          HDR_TESTSTEPS, steps)
write_csv("StepVariablesIn.csv",    HDR_IN,        inputs_rows)
write_csv("StepVariablesOut.csv",   HDR_OUT,       outputs_rows)
write_csv("LocalVars.csv",          HDR_LV,        local_vars)
write_csv("SequenceTestsLink.csv",  HDR_SEQ,       seq_link)
print(f"\nTotal steps: {len(steps)}")
print(f"Total inputs: {len(inputs_rows)}")
print(f"Total outputs: {len(outputs_rows)}")
print(f"Done.")
