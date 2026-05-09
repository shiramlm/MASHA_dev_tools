"""Generate complete CSVs for test 40 - D/A Card Outputs."""
import csv
import os
from datetime import datetime

OUT_DIR = os.path.dirname(os.path.abspath(__file__))
DATE = "2026-03-29 00:00:00"
DLL_W = r"\MASHA\MASHA_Wrapper.dll"
DLL_S = r"\SystemSteps\SystemSteps.dll"
WAIT_SIG = "Wait(Double, System.String, Byte, TestExecutive.SystemSteps+ProgessTypes, TestExecutive.SystemSteps+CountTypes, Byte)"
TST_SIG  = "TST_YAHAB(System.String, System.String, System.String, System.String)"
IDR_SIG  = "idr(System.String, System.String, System.String, System.String)"
CLR_SIG  = "IdrClrFlg(System.String, System.String, System.String, System.String)"
DMR_SIG  = "DMM_READ()"
DMS_SIG  = "DMM_SETUP(System.String, System.String, System.String)"
CON_SIG  = "CON_MAT(System.String, System.String, System.String)"
DIS_SIG  = "DISCON_MAT(System.String, System.String, System.String)"
MSG_SIG  = "InfoMessage(System.String, System.String, System.String, System.String, Double, Int32, System.String, Double, Int32, System.String, System.String, Double, Int32, Int32, Int32, Byte, Int32, Int32, Int32, System.String, System.String, Int32, Int32, Int32, Int32, Double)"

steps = []   # (pos, active, name, dll, cls, func, fullsig, steptype, remark_active, remark, addcaption)
inputs = []  # (steppos, inputpos, name, display, value, type)
outputs = [] # (steppos, outputpos, name, display, type, mins, maxs, comp, rec, compact, vis, unit, isret, lv_id, lv_pos)

def step(pos, active, name, dll, cls, func, sig, remark, addcaption=0, steptype=0):
    ractive = "True" if remark else "False"
    steps.append([40, pos, active, name, dll, cls, func, sig, steptype,
                  "NULL", "NULL", 0, ractive, remark, addcaption, 63, "Step failed.", DATE])

def inp(pos, ipos, name, value, vtype="String"):
    inputs.append([40, pos, ipos, name, name, value, vtype, "", "", "", "", 2, DATE])

def wait_inp(pos, secs):
    inp(pos, 0, "intervalSec", str(secs), "Double")
    inp(pos, 1, "caption", "", "String")
    inp(pos, 2, "showProgressBar", "0", "Byte")
    inp(pos, 3, "progessType", "0", "Int32")
    inp(pos, 4, "countType", "0", "Int32")
    inp(pos, 5, "showElapsedTime", "0", "Byte")

def yahab_inp(pos, cmd, addr, val, direction):
    inp(pos, 0, "command", cmd)
    inp(pos, 1, "address", addr)
    inp(pos, 2, "value", val)
    inp(pos, 3, "direction", direction)

def yahab_out_write(pos):
    # Row 1: YahabResult parent (hidden)
    outputs.append([40, pos, 0, "<-- RetVal", "Result", "YahabResult", "", "", 0,
                    "NA","NA","NA","NA", 0, 0, 0, 0, 0, 0, 2, 10, 1, 0, 0, 0, "", 0, "", "", "", DATE])
    # Row 2: Status String OK
    outputs.append([40, pos, 1, "<-- RetVal/Status", "Status", "String", "OK", "OK", 1,
                    "NA","NA","NA","NA", 0, 0, 1, 1, 0, 1, 2, 10, 0, 0, 0, 0, "", 0, "", "", "", DATE])
    # Row 3: Value Double hidden (WRITE mode)
    outputs.append([40, pos, 2, "<-- RetVal/Value", "Value", "Double", "", "", 0,
                    "NA","NA","NA","NA", 0, 0, 0, 0, 0, 0, 2, 10, 0, 0, 0, 0, "", 0, "", "", "", DATE])

def yahab_out_read(pos, mins="", maxs="", comp=0, lv_pos=""):
    # Row 1: parent hidden
    outputs.append([40, pos, 0, "<-- RetVal", "Result", "YahabResult", "", "", 0,
                    "NA","NA","NA","NA", 0, 0, 0, 0, 0, 0, 2, 10, 1, 0, 0, 0, "", 0, "", "", "", DATE])
    # Row 2: Status String OK
    outputs.append([40, pos, 1, "<-- RetVal/Status", "Status", "String", "OK", "OK", 1,
                    "NA","NA","NA","NA", 0, 0, 1, 1, 0, 1, 2, 10, 0, 0, 0, 0, "", 0, "", "", "", DATE])
    # Row 3: Value Double visible (READ mode), with criteria if given
    comp_val = comp
    rec = 1; compact = 1; vis = 1
    outputs.append([40, pos, 2, "<-- RetVal/Value", "Value", "Double", str(mins) if mins != "" else "", str(maxs) if maxs != "" else "", comp_val,
                    "NA","NA","NA","NA", 0, 0, rec, compact, 0, vis, 2, 10, 0, 0, 0, 0, "", 0, "", "", str(lv_pos) if lv_pos != "" else "", DATE])

def dmm_read_out(pos, display, mins, maxs, unit=1):
    outputs.append([40, pos, 0, "<-- RetVal", display, "Double", str(mins), str(maxs), 1,
                    "NA","NA","NA","NA", 0, 0, 1, 1, 0, 1, 2, 10, 0, 0, 0, 0, "", unit, "", "", "", DATE])

def idr_inp(pos, label):
    inp(pos, 0, "label", label)
    inp(pos, 1, "param2", "EMPTY")
    inp(pos, 2, "param3", "EMPTY")
    inp(pos, 3, "param4", "EMPTY")

def dmm_setup_inp(pos):
    inp(pos, 0, "mode", "VDC")
    inp(pos, 1, "range", "AUTO-DMM")
    inp(pos, 2, "resolution", "MID")

def con_mat_inp(pos, dev, pin1, pin2):
    inp(pos, 0, "device", dev)
    inp(pos, 1, "pin1", pin1)
    inp(pos, 2, "pin2", pin2)

def info_inp(pos, caption, message):
    inp(pos, 0, "formCaption", caption)
    inp(pos, 1, "message", message)
    inp(pos, 2, "Img", "", )
    inp(pos, 3, "font", "Tahoma")
    inp(pos, 4, "fontSize", "16", "Double")
    inp(pos, 5, "okBtnText", "1", "Int32")
    inp(pos, 6, "btn2", "")
    inp(pos, 7, "btn2Font", "0", "Double")
    inp(pos, 8, "btn2Text", "0", "Int32")
    inp(pos, 9, "btn3", "")
    inp(pos, 10, "btn4", "")
    inp(pos, 11, "btn4Font", "0", "Double")
    inp(pos, 12, "btn4Text", "0", "Int32")
    inp(pos, 13, "yesNoQuestion", "0", "Int32")
    inp(pos, 14, "yesBtnText", "0", "Int32")
    inp(pos, 15, "noBtnText", "0", "Int32")
    inp(pos, 16, "cancelBtnText", "0", "Byte")
    inp(pos, 17, "msgBoxDelay", "0", "Int32")
    inp(pos, 18, "showType", "2", "Int32")
    inp(pos, 19, "msgBoxBtnCnt", "1", "Int32")
    inp(pos, 20, "extraText", "")
    inp(pos, 21, "extraText2", "")
    inp(pos, 22, "top", "0", "Int32")
    inp(pos, 23, "left", "0", "Int32")
    inp(pos, 24, "width", "0", "Int32")
    inp(pos, 25, "height", "0", "Int32")
    inp(pos, 26, "msgBoxDelay2", "0", "Double")

# ── Step 1: idr init ──
pos = 1
step(pos, 1, "idr: A :Init", DLL_W, "MASHA_Wrapper.SystemFunctions", "idr", IDR_SIG, "Init")
idr_inp(pos, "A :Init")

# ── Step 2: screen 50 NO STOP (disabled) ──
pos = 2
step(pos, 0, "Status display (disabled)", DLL_S, "TestExecutive.MessagesBoxes", "InfoMessage", MSG_SIG, "")
info_inp(pos, "Status", "Test in progress... Please wait.")

# ── Step 3: DMM_SETUP ──
pos = 3
step(pos, 1, "DMM_SETUP: VDC AUTO-DMM MID", DLL_W, "MASHA_Wrapper.DmmFunctions", "DMM_SETUP", DMS_SIG, "")
dmm_setup_inp(pos)

# ── DAC sweep helper ──
# Returns the next available pos
def dac_sweep(pos, dac_addr, pin, voltage, tol_min, tol_max, remark, has_2nd_delay=True):
    """One sweep: WRITE, Wait200ms, CON_MAT, [Wait200ms], DMM_READ, DISCON_MAT"""
    display = f"{voltage}(DAC)"
    # WRITE
    step(pos, 1, f"YAHAB Write {dac_addr}: {voltage} DAC", DLL_W, "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", TST_SIG, remark)
    yahab_inp(pos, "$00C7", dac_addr, voltage, "-")
    yahab_out_write(pos)
    pos += 1
    # Wait 200ms
    step(pos, 1, "Wait 0.2s", DLL_S, "TestExecutive.SystemSteps", "Wait", WAIT_SIG, remark)
    wait_inp(pos, 0.2)
    pos += 1
    # CON_MAT
    step(pos, 1, f"Matrix ON: {pin} to J4-28", DLL_W, "MASHA_Wrapper.MatrixFunctions", "CON_MAT", CON_SIG, remark)
    con_mat_inp(pos, "DMM-1", pin, "J4-28")
    pos += 1
    if has_2nd_delay:
        step(pos, 1, "Wait 0.2s", DLL_S, "TestExecutive.SystemSteps", "Wait", WAIT_SIG, remark)
        wait_inp(pos, 0.2)
        pos += 1
    # DMM_READ
    step(pos, 1, f"READ: {display}", DLL_W, "MASHA_Wrapper.DmmFunctions", "DMM_READ", DMR_SIG, remark, addcaption=1)
    dmm_read_out(pos, display, tol_min, tol_max, unit=1)
    pos += 1
    # DISCON_MAT
    step(pos, 1, f"Matrix OFF: {pin} to J4-28", DLL_W, "MASHA_Wrapper.MatrixFunctions", "DISCON_MAT", DIS_SIG, remark)
    con_mat_inp(pos, "DMM-1", pin, "J4-28")
    pos += 1
    return pos

# DAC voltage sweep tolerances
voltages = [
    ("-9V",  "-9.02", "-8.98"),
    ("-6V",  "-6.02", "-5.98"),
    ("-3V",  "-3.02", "-2.98"),
    ("0V",   "-0.02", "0.02"),
    ("3V",   "2.98",  "3.02"),
    ("6V",   "5.98",  "6.02"),
    ("9V",   "8.98",  "9.02"),
]

# DAC groups: (addr, pin, remark_label, special_no_2nd_delay_at_voltage_index)
dac_groups = [
    ("$1FCFE", "J7-25", "MEASURE DAC2",  None),
    ("$2FCFE", "J7-54", "MEASURE DAC3",  None),
    ("$F3FB",  "J4-36", "MEASURE DAC5",  5),    # index 5 = 6V has no 2nd delay
    ("$1CFEF", "J7-32", "MEASURE DAC10", None),
    ("$2CFEF", "J7-53", "MEASURE DAC11", None),
    ("$3FBF",  "J7-37", "MEASURE DAC13", None),
    ("$23FBF", "J7-36", "MEASURE DAC15", None),
]

pos = 4
for dac_addr, pin, remark, no_delay_idx in dac_groups:
    for vi, (voltage, tol_min, tol_max) in enumerate(voltages):
        has_2nd = (no_delay_idx is None) or (vi != no_delay_idx)
        pos = dac_sweep(pos, dac_addr, pin, voltage, tol_min, tol_max, remark, has_2nd_delay=has_2nd)

# ── DAC BIT section ──
dac_bit_remark = "DAC BIT, MEASURE DAC7"
read_s24_remark = "READ FROM S24 (A/D)"

# WRITE +9V to DAC7
step(pos, 1, "YAHAB Write $2F3FB: 9V DAC7", DLL_W, "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", TST_SIG, dac_bit_remark)
yahab_inp(pos, "$00C7", "$2F3FB", "9V", "-")
yahab_out_write(pos)
pos += 1

# Wait 200ms
step(pos, 1, "Wait 0.2s", DLL_S, "TestExecutive.SystemSteps", "Wait", WAIT_SIG, dac_bit_remark)
wait_inp(pos, 0.2)
pos += 1

# READ $4079 into MEASURED, criteria -4.5+/-0.13 = [-4.63, -4.37]
# tst and comp_param both absorbed into Row 3
step(pos, 1, "YAHAB Read $4079: READ FROM S24 (A/D)", DLL_W, "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", TST_SIG, read_s24_remark)
yahab_inp(pos, "$00C6", "$4079", "-", "MEASURED")
yahab_out_read(pos, mins=-4.63, maxs=-4.37, comp=1, lv_pos=0)
pos += 1

# WRITE -9V to DAC7
step(pos, 1, "YAHAB Write $2F3FB: -9V DAC7", DLL_W, "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", TST_SIG, read_s24_remark)
yahab_inp(pos, "$00C7", "$2F3FB", "-9V", "-")
yahab_out_write(pos)
pos += 1

# Wait 200ms
step(pos, 1, "Wait 0.2s", DLL_S, "TestExecutive.SystemSteps", "Wait", WAIT_SIG, read_s24_remark)
wait_inp(pos, 0.2)
pos += 1

# READ $4079 into MEASURED, criteria 4.5+/-0.13 = [4.37, 4.63]
step(pos, 1, "YAHAB Read $4079: READ FROM S24 (A/D)", DLL_W, "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", TST_SIG, read_s24_remark)
yahab_inp(pos, "$00C6", "$4079", "-", "MEASURED")
yahab_out_read(pos, mins=4.37, maxs=4.63, comp=1, lv_pos=0)
pos += 1

# ── WRITE TO DACs section ──
write_dacs = [
    ("$1FCFE", "WRITE TO DACs, DAC2 (check U2)"),
    ("$F3FB",  "DAC5 (check U5)"),
    ("$1CFEF", "DAC10 (check U1)"),
    ("$3FBF",  "DAC13 (check U4)"),
]
for addr, remark in write_dacs:
    step(pos, 1, f"YAHAB Write {addr}: 3V", DLL_W, "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", TST_SIG, remark)
    yahab_inp(pos, "$00C7", addr, "3V", "-")
    yahab_out_write(pos)
    pos += 1

# ── RESET section ──
reset_remark = "Sent RESET via Port 1980 of the card I/O_INT"

step(pos, 1, "YAHAB Write $1980: RESET $0100", DLL_W, "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", TST_SIG, reset_remark)
yahab_inp(pos, "$00D5", "$1980", "$0100", "-")
yahab_out_write(pos)
pos += 1

step(pos, 1, "Wait 1s", DLL_S, "TestExecutive.SystemSteps", "Wait", WAIT_SIG, reset_remark)
wait_inp(pos, 1.0)
pos += 1

step(pos, 1, "YAHAB Write $1980: Clear RESET", DLL_W, "MASHA_Wrapper.YahabFunctions", "TST_YAHAB", TST_SIG, reset_remark)
yahab_inp(pos, "$00D5", "$1980", "0", "-")
yahab_out_write(pos)
pos += 1

step(pos, 1, "Wait 25s", DLL_S, "TestExecutive.SystemSteps", "Wait", WAIT_SIG, reset_remark)
wait_inp(pos, 25.0)
pos += 1

# ── READ FROM DACs (post-reset, expect 0V = [-0.5, 0.5]) ──
post_reset_dacs = [
    ("J7-25", "READ FROM DACs, DAC2 (check U2)"),
    ("J4-36", "DAC5 (check U5)"),
    ("J7-32", "DAC10 (check U1)"),
    ("J7-37", "DAC13 (check U4)"),
]
for pin, remark in post_reset_dacs:
    step(pos, 1, f"Matrix ON: {pin} to J4-28", DLL_W, "MASHA_Wrapper.MatrixFunctions", "CON_MAT", CON_SIG, remark)
    con_mat_inp(pos, "DMM-1", pin, "J4-28")
    pos += 1
    step(pos, 1, "Wait 0.2s", DLL_S, "TestExecutive.SystemSteps", "Wait", WAIT_SIG, remark)
    wait_inp(pos, 0.2)
    pos += 1
    step(pos, 1, "READ: 0V(DAC reset)", DLL_W, "MASHA_Wrapper.DmmFunctions", "DMM_READ", DMR_SIG, remark, addcaption=1)
    dmm_read_out(pos, "0V", -0.5, 0.5, unit=1)
    pos += 1
    step(pos, 1, f"Matrix OFF: {pin} to J4-28", DLL_W, "MASHA_Wrapper.MatrixFunctions", "DISCON_MAT", DIS_SIG, remark)
    con_mat_inp(pos, "DMM-1", pin, "J4-28")
    pos += 1

# ── Cleanup ──
# Hebrew יציה ממתח → "Exit voltage"
exit_remark = "Exit voltage"
init_remark = "Init"
std_remark  = "Standard results display"

step(pos, 1, "IdrClrFlg: Exit voltage", DLL_W, "MASHA_Wrapper.SystemFunctions", "IdrClrFlg", CLR_SIG, exit_remark)
idr_inp(pos, "Exit voltage")
pos += 1

step(pos, 1, "idr: Exit voltage", DLL_W, "MASHA_Wrapper.SystemFunctions", "idr", IDR_SIG, exit_remark)
idr_inp(pos, "Exit voltage")
pos += 1

step(pos, 1, "IdrClrFlg: Exit voltage", DLL_W, "MASHA_Wrapper.SystemFunctions", "IdrClrFlg", CLR_SIG, exit_remark)
idr_inp(pos, "Exit voltage")
pos += 1

step(pos, 1, "IdrClrFlg: A :Init", DLL_W, "MASHA_Wrapper.SystemFunctions", "IdrClrFlg", CLR_SIG, init_remark)
idr_inp(pos, "A :Init")
pos += 1

step(pos, 1, "idr: A :Init", DLL_W, "MASHA_Wrapper.SystemFunctions", "idr", IDR_SIG, init_remark)
idr_inp(pos, "A :Init")
pos += 1

# ── Standard results display (call UNCOND 0) ──
step(pos, 1, "Standard results display", DLL_S, "TestExecutive.MessagesBoxes", "InfoMessage", MSG_SIG, std_remark)
info_inp(pos, "Results", "Standard results display section")
pos += 1

total_steps = pos - 1
print(f"Total steps generated: {total_steps}")

# ── Write CSV files ──
STEPS_HEADER = ["TestNumber","Pos","StepActive","StepName","DllPath","ClassName",
                "FunctionName","FullFunctionName","StepType","StepPhase","Condition",
                "SubTestNum","DiagnosticRemarkActive","DiagnosticRemark","AddCaption2Report",
                "ManualFailureAction","FailureMessage","UpdateDate"]

INPUTS_HEADER = ["TestNumber","StepPos","InputPos","Name","DisplayName","VarValue",
                 "VarTypeName","GlobalVarId","LocalVarId","LocalVarPos","VarUnit","VarPrecision","UpdateDate"]

OUTPUTS_HEADER = ["TestNumber","StepPos","OutputPos","Name","DisplayName","VarTypeName",
                  "VarMins","VarMaxs","VarComparisonTypes","MinPhrase","MaxPhrase",
                  "MinPhraseCompilationFileName","MaxPhraseCompilationFileName",
                  "VarMinsCriteriaVars","VarMaxsCriteriaVars","Record","CompactReport",
                  "StatusReport","VarVisible","VarPrecision","VariableBase","IsReturnValue",
                  "RecordOnFailure","ArgOutVarId","LoopCondition","VarDescription",
                  "VarUnit","GlobalVarId","LocalVarId","LocalVarPos","UpdateDate"]

def write_csv(filename, header, rows):
    path = os.path.join(OUT_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        for r in rows:
            w.writerow(r)
    print(f"  Wrote {filename}: {len(rows)} rows")

write_csv("TestSteps.csv", STEPS_HEADER, steps)
write_csv("StepVariablesIn.csv", INPUTS_HEADER, inputs)
write_csv("StepVariablesOut.csv", OUTPUTS_HEADER, outputs)
print("Done.")
