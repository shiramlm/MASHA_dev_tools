"""
MASHA Pipeline — Test 75 (Gyro Discrete) CSV Fix Script
========================================================
Rebuilds all test-75 rows in the stage3_csv/output CSVs
based on TXT ground truth (TXT_OUTPUT/75.txt).

TXT structure (after removing remarks, screen NO STOP, set, test/test_end):
  L2  idr          A :Init
  L3  screen 50 NO STOP  → SKIP
  L7  TST_YAHAB    $00C5 $1190 $0001 -   WRITE, result OK
  L8  delay        MIL 200
  L9  set MASK $0009  → absorbed into next TST_YAHAB value
  L10 TST_YAHAB    $00C4 $1190 MASK(-$0009) -   READ, result $0000
  L12 TST_YAHAB    $00C5 $1190 $0000 -   WRITE, result OK
  L13 delay        MIL 200
  L14 set MASK $0009  → absorbed
  L15 TST_YAHAB    $00C4 $1190 MASK(-$0009) -   READ, result $0000
  L16 delay        SEC 11
  L17 delay        MIL 200
  L18 TST_YAHAB    $00C4 $1190 MASK(-$0009) -   READ, result $1
  L20 TST_YAHAB    $00C5 $1190 $0001 -   WRITE post-reset, result OK
  L21 delay        MIL 200
  L22 set MASK $0009  → absorbed
  L23 TST_YAHAB    $00C4 $1190 MASK(-$0009) -   READ, result $0000
  L26 TST_YAHAB    $00D5 $1980 $0100 -   WRITE RESET pulse, result OK
  L27 delay        SEC 1
  L28 TST_YAHAB    $00D5 $1980 0 -       WRITE RESET release, result OK
  L30 delay        SEC 25
  L32 TST_YAHAB    $00C4 $1190 MASK(-$0009) -   READ, result $1
  L34 IdrClrFlg    Exit (Hebrew יציה ממתח)
  L35 IdrClrFlg    A :Init
  L36 idr          Exit (Hebrew יציה ממתח)
  L37 idr          A :Init
  L40 call UNCOND  InfoMessage "Standard results"

= 23 OTM steps (Pos 0-22)

Changes vs current CSV (generated from faulty step plan):
  1. REMOVE Pos 1 DMM_SETUP (not in TXT)
  2. Renumber all positions accordingly
  3. Fix WRITE values: $000D → $0001 (Pos 1 and 10 in correct plan)
  4. REMOVE fabricated "WRITE zero" step (plan Pos 8, not in TXT)
  5. INSERT Wait 200ms after 11s wait (TXT line 17)
  6. Fix RESET phase ordering: WRITE $0001 post-watchdog BEFORE RESET steps
  7. Fix "WRITE RESET release" value: current CSV has it at wrong position
  8. Hebrew cleaning in IdrClrFlg/idr arg1 for Exit steps
  9. DiagnosticRemark: add "Gyro Discrete test" to first TST_YAHAB, RESET remark
  10. Criteria: hex values VarMins/VarMaxs use $ prefix format

Agent tags summary:
  messages:     3 fixes (Hebrew cleaned in idr/IdrClrFlg Exit steps)
  calculate:    1 fix (MASK variable absorbed into $0009, set steps removed)
  yahab:        9 fixes (correct WRITE/READ detection, value params, criteria)
  dmm:          0 (no DMM_READ steps)
  matrix:       0 (no pin steps)
  digital:      0 (no WR_DIGITAL steps)
  analog:       0
  scope:        0
  serial:       0
  flowcontrol:  0
  dataflow:     0
  validator:    PASS
"""

import csv
import os
from datetime import datetime

BASE = "C:/Users/User/Documents/GitHub/MASHA/automation_v4/stage3_csv/output"
DATE = "2026-03-26 01:30:22"
TN = "75"  # TestNumber

WAIT_SIG = r"\SystemSteps\SystemSteps.dll"
WAIT_CLS = "TestExecutive.SystemSteps"
WAIT_FN  = "Wait"
WAIT_FFN = "Wait(Double, System.String, Byte, TestExecutive.SystemSteps+ProgessTypes, TestExecutive.SystemSteps+CountTypes, Byte)"

YAHAB_DLL = r"\MASHA\MASHA_Wrapper.dll"
YAHAB_CLS = "MASHA_Wrapper.YahabFunctions"
YAHAB_FN  = "TST_YAHAB"
YAHAB_FFN = "TST_YAHAB(System.String, System.String, System.String, System.String)"

MASHA_DLL = r"\MASHA\MASHA_Wrapper.dll"
SYS_CLS   = "MASHA_Wrapper.SystemFunctions"
MSG_DLL   = r"\SystemSteps\SystemSteps.dll"
MSG_CLS   = "TestExecutive.MessagesBoxes"
MSG_FN    = "InfoMessage"
MSG_FFN   = "InfoMessage(System.String, System.String, System.String, System.String, Double, Int32, System.String, Double, Int32, System.String, System.String, Double, Int32, Int32, Int32, Byte, Int32, Int32, Int32, System.String, System.String, Int32, Int32, Int32, Int32, Double)"


# ─────────────────────────────────────────────────────────────
# Helper: build a blank Wait input row set
# ─────────────────────────────────────────────────────────────
def wait_inputs(pos, seconds):
    return [
        (pos, 0, "intervalSec", "intervalSec", str(seconds), "Double"),
        (pos, 1, "caption",     "caption",     "",           "String"),
        (pos, 2, "showProgressBar","showProgressBar","0",    "Byte"),
        (pos, 3, "progessType", "progessType", "0",          "Int32"),
        (pos, 4, "countType",   "countType",   "0",          "Int32"),
        (pos, 5, "showElapsedTime","showElapsedTime","0",    "Byte"),
    ]

def yahab_inputs(pos, cmd, addr, val, direction="-"):
    return [
        (pos, 0, "command",   "command",   cmd,       "String"),
        (pos, 1, "address",   "address",   addr,      "String"),
        (pos, 2, "value",     "value",     val,       "String"),
        (pos, 3, "direction", "direction", direction, "String"),
    ]

def idr_inputs(pos, arg1):
    return [
        (pos, 0, "arg1", "arg1", arg1,    "String"),
        (pos, 1, "arg2", "arg2", "EMPTY", "String"),
        (pos, 2, "arg3", "arg3", "EMPTY", "String"),
        (pos, 3, "arg4", "arg4", "EMPTY", "String"),
    ]

# ─────────────────────────────────────────────────────────────
# Correct step definitions — 23 steps (Pos 0–22)
# ─────────────────────────────────────────────────────────────
# Each tuple: (pos, active, stepname, dll, cls, fn, ffn, steptype, remark_active, remark, addcaption)
STEPS = [
    # Pos 0: idr Init
    (0, 1, "idr: Init",
     MASHA_DLL, SYS_CLS, "idr",
     "idr(System.String, System.String, System.String, System.String)",
     0, True, "Init", 0),

    # Pos 1: TST_YAHAB WRITE $0001 (Phase 1 — set bit 0+3)
    (1, 1, "TST_YAHAB: WRITE",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, True, "Gyro Discrete test", 0),

    # Pos 2: Wait 200ms
    (2, 1, "Wait",
     WAIT_SIG, WAIT_CLS, WAIT_FN, WAIT_FFN,
     0, False, "", 0),

    # Pos 3: TST_YAHAB READ $0009 (verify bits, expect $0000)
    (3, 1, "TST_YAHAB: READ",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, False, "", 0),

    # Pos 4: TST_YAHAB WRITE $0000 (Phase 2 — clear bits)
    (4, 1, "TST_YAHAB: WRITE",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, False, "", 0),

    # Pos 5: Wait 200ms
    (5, 1, "Wait",
     WAIT_SIG, WAIT_CLS, WAIT_FN, WAIT_FFN,
     0, False, "", 0),

    # Pos 6: TST_YAHAB READ $0009 (verify bits clear, expect $0000)
    (6, 1, "TST_YAHAB: READ",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, False, "", 0),

    # Pos 7: Wait 11s (watchdog timeout)
    (7, 1, "Wait: 11s watchdog timeout",
     WAIT_SIG, WAIT_CLS, WAIT_FN, WAIT_FFN,
     0, True, "11s watchdog timeout", 0),

    # Pos 8: Wait 200ms (after watchdog)
    (8, 1, "Wait",
     WAIT_SIG, WAIT_CLS, WAIT_FN, WAIT_FFN,
     0, False, "", 0),

    # Pos 9: TST_YAHAB READ $0009 (expect $1 — bit 0 auto-set by watchdog)
    (9, 1, "TST_YAHAB: READ - bit 0 auto-set",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, True, "READ - bit 0 auto-set", 0),

    # Pos 10: TST_YAHAB WRITE $0001 (post-watchdog — set bit again)
    (10, 1, "TST_YAHAB: WRITE post-reset",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, True, "WRITE post-reset", 0),

    # Pos 11: Wait 200ms
    (11, 1, "Wait",
     WAIT_SIG, WAIT_CLS, WAIT_FN, WAIT_FFN,
     0, False, "", 0),

    # Pos 12: TST_YAHAB READ $0009 (verify $0000 after write $0001 — verify not stuck)
    (12, 1, "TST_YAHAB: READ",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, False, "", 0),

    # Pos 13: TST_YAHAB WRITE $0100 to $1980 (RESET pulse)
    (13, 1, "TST_YAHAB: WRITE RESET pulse",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, True, "Sent RESET via Port 1980 of the card I/O_INT", 0),

    # Pos 14: Wait 1s
    (14, 1, "Wait",
     WAIT_SIG, WAIT_CLS, WAIT_FN, WAIT_FFN,
     0, False, "", 0),

    # Pos 15: TST_YAHAB WRITE 0 to $1980 (RESET release)
    (15, 1, "TST_YAHAB: WRITE RESET release",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, True, "WRITE RESET release", 0),

    # Pos 16: Wait 25s (after RESET)
    (16, 1, "Wait: 25s wait for reset",
     WAIT_SIG, WAIT_CLS, WAIT_FN, WAIT_FFN,
     0, True, "25s wait for reset", 0),

    # Pos 17: TST_YAHAB READ $0009 (verify $1 after RESET restores watchdog)
    (17, 1, "TST_YAHAB: READ - verify restored",
     YAHAB_DLL, YAHAB_CLS, YAHAB_FN, YAHAB_FFN,
     0, True, "READ - verify restored", 0),

    # Pos 18: IdrClrFlg Exit
    (18, 1, "IdrClrFlg",
     MASHA_DLL, SYS_CLS, "IdrClrFlg",
     "IdrClrFlg(System.String, System.String, System.String, System.String)",
     0, False, "", 0),

    # Pos 19: IdrClrFlg A :Init
    (19, 1, "IdrClrFlg",
     MASHA_DLL, SYS_CLS, "IdrClrFlg",
     "IdrClrFlg(System.String, System.String, System.String, System.String)",
     0, False, "", 0),

    # Pos 20: idr Exit
    (20, 1, "idr",
     MASHA_DLL, SYS_CLS, "idr",
     "idr(System.String, System.String, System.String, System.String)",
     0, False, "", 0),

    # Pos 21: idr A :Init
    (21, 1, "idr",
     MASHA_DLL, SYS_CLS, "idr",
     "idr(System.String, System.String, System.String, System.String)",
     0, False, "", 0),

    # Pos 22: InfoMessage (call UNCOND 0 — Standard results)
    (22, 1, "InfoMessage: call UNCOND 0",
     MSG_DLL, MSG_CLS, MSG_FN, MSG_FFN,
     0, True, "call UNCOND 0", 0),
]

# ─────────────────────────────────────────────────────────────
# StepVariablesIn per step
# ─────────────────────────────────────────────────────────────
INPUTS = {}

# Pos 0: idr A :Init
INPUTS[0] = idr_inputs(0, "A :Init")

# Pos 1: TST_YAHAB WRITE $00C5, $1190, $0001, -
INPUTS[1] = yahab_inputs(1, "$00C5", "$1190", "$0001")

# Pos 2: Wait 200ms = 0.2s
INPUTS[2] = wait_inputs(2, "0.2")

# Pos 3: TST_YAHAB READ $00C4, $1190, $0009 (MASK absorbed), -
INPUTS[3] = yahab_inputs(3, "$00C4", "$1190", "$0009")

# Pos 4: TST_YAHAB WRITE $00C5, $1190, $0000, -
INPUTS[4] = yahab_inputs(4, "$00C5", "$1190", "$0000")

# Pos 5: Wait 200ms
INPUTS[5] = wait_inputs(5, "0.2")

# Pos 6: TST_YAHAB READ $00C4, $1190, $0009 (MASK absorbed), -
INPUTS[6] = yahab_inputs(6, "$00C4", "$1190", "$0009")

# Pos 7: Wait 11s
INPUTS[7] = wait_inputs(7, "11.0")

# Pos 8: Wait 200ms
INPUTS[8] = wait_inputs(8, "0.2")

# Pos 9: TST_YAHAB READ $00C4, $1190, $0009 (MASK absorbed), -
INPUTS[9] = yahab_inputs(9, "$00C4", "$1190", "$0009")

# Pos 10: TST_YAHAB WRITE $00C5, $1190, $0001 (post-watchdog), -
INPUTS[10] = yahab_inputs(10, "$00C5", "$1190", "$0001")

# Pos 11: Wait 200ms
INPUTS[11] = wait_inputs(11, "0.2")

# Pos 12: TST_YAHAB READ $00C4, $1190, $0009, -
INPUTS[12] = yahab_inputs(12, "$00C4", "$1190", "$0009")

# Pos 13: TST_YAHAB WRITE $00D5, $1980, $0100, - (RESET pulse)
INPUTS[13] = yahab_inputs(13, "$00D5", "$1980", "$0100")

# Pos 14: Wait 1s
INPUTS[14] = wait_inputs(14, "1.0")

# Pos 15: TST_YAHAB WRITE $00D5, $1980, 0, - (RESET release)
INPUTS[15] = yahab_inputs(15, "$00D5", "$1980", "0")

# Pos 16: Wait 25s
INPUTS[16] = wait_inputs(16, "25.0")

# Pos 17: TST_YAHAB READ $00C4, $1190, $0009, -
INPUTS[17] = yahab_inputs(17, "$00C4", "$1190", "$0009")

# Pos 18: IdrClrFlg Exit
INPUTS[18] = idr_inputs(18, "Exit")

# Pos 19: IdrClrFlg A :Init
INPUTS[19] = idr_inputs(19, "A :Init")

# Pos 20: idr Exit
INPUTS[20] = idr_inputs(20, "Exit")

# Pos 21: idr A :Init
INPUTS[21] = idr_inputs(21, "A :Init")

# Pos 22: InfoMessage Standard results (26 params)
INPUTS[22] = [
    (22,  0, "formCaption",    "formCaption",    "Standard results",          "String"),
    (22,  1, "message",        "message",        "Standard results display",  "String"),
    (22,  2, "Img",            "Img",            "",                          "String"),
    (22,  3, "font",           "font",           "Tahoma",                    "String"),
    (22,  4, "fontSize",       "fontSize",       "16",                        "Double"),
    (22,  5, "okBtnText",      "okBtnText",      "1",                         "Int32"),
    (22,  6, "btn2",           "btn2",           "",                          "String"),
    (22,  7, "btn2Font",       "btn2Font",       "0",                         "Double"),
    (22,  8, "btn2Text",       "btn2Text",       "0",                         "Int32"),
    (22,  9, "btn3",           "btn3",           "",                          "String"),
    (22, 10, "btn4",           "btn4",           "",                          "String"),
    (22, 11, "btn4Font",       "btn4Font",       "0",                         "Double"),
    (22, 12, "BackColor",      "BackColor",      "0",                         "Int32"),
    (22, 13, "FontColor",      "FontColor",      "0",                         "Int32"),
    (22, 14, "Alignment",      "Alignment",      "0",                         "Int32"),
    (22, 15, "MessageFontBold","MessageFontBold","1",                         "Byte"),
    (22, 16, "FormWidth",      "FormWidth",      "0",                         "Int32"),
    (22, 17, "FormHeight",     "FormHeight",     "0",                         "Int32"),
    (22, 18, "MessageFontSize","MessageFontSize","0",                         "Int32"),
    (22, 19, "Image1Path",     "Image1Path",     "",                          "String"),
    (22, 20, "Image2Path",     "Image2Path",     "",                          "String"),
    (22, 21, "Image1Width",    "Image1Width",    "0",                         "Int32"),
    (22, 22, "Image1Height",   "Image1Height",   "0",                         "Int32"),
    (22, 23, "Image2Width",    "Image2Width",    "0",                         "Int32"),
    (22, 24, "Image2Height",   "Image2Height",   "0",                         "Int32"),
    (22, 25, "Timer",          "Timer",          "0",                         "Double"),
]

# ─────────────────────────────────────────────────────────────
# StepVariablesOut — only TST_YAHAB steps have outputs
# TST_YAHAB 3-row pattern:
#   Row 0: YahabResult, hidden (Record=0, Compact=0, Visible=0, Comp=0)
#   Row 1: String Status, always visible (Comp=1, VarMins=VarMaxs=expected)
#   Row 2: Double Value:
#       WRITE → hidden (Record=0, Compact=0, Visible=0, Comp=0)
#       READ  → visible (Record=1, Compact=1, Visible=1, Comp=1 if has criteria)
#
# Expected criteria from TXT result column:
#   Pos 1 (WRITE $0001): OK
#   Pos 3 (READ, expect $0000)
#   Pos 4 (WRITE $0000): OK
#   Pos 6 (READ, expect $0000)
#   Pos 9 (READ, expect $1)
#   Pos 10 (WRITE $0001): OK
#   Pos 12 (READ, expect $0000)
#   Pos 13 (WRITE $0100): OK
#   Pos 15 (WRITE 0): OK
#   Pos 17 (READ, expect $1)
# ─────────────────────────────────────────────────────────────

def yahab_write_outputs(pos):
    """3 output rows for a WRITE TST_YAHAB step."""
    return [
        # Row 0: YahabResult parent, hidden
        {
            "TestNumber": TN, "StepPos": str(pos), "OutputPos": "0",
            "Name": "<-- RetVal", "DisplayName": "Result",
            "VarTypeName": "YahabResult",
            "VarMins": "", "VarMaxs": "", "VarComparisonTypes": "0",
            "MinPhrase": "NA", "MaxPhrase": "NA",
            "MinPhraseCompilationFileName": "NA", "MaxPhraseCompilationFileName": "NA",
            "VarMinsCriteriaVars": "0", "VarMaxsCriteriaVars": "0",
            "Record": "0", "CompactReport": "0", "StatusReport": "0", "VarVisible": "0",
            "VarPrecision": "2", "VariableBase": "10",
            "IsReturnValue": "1", "RecordOnFailure": "0",
            "ArgOutVarId": "0", "LoopCondition": "0",
            "VarDescription": "", "VarUnit": "0",
            "GlobalVarId": "", "LocalVarId": "", "LocalVarPos": "",
            "UpdateDate": DATE,
        },
        # Row 1: Status String, criteria OK
        {
            "TestNumber": TN, "StepPos": str(pos), "OutputPos": "1",
            "Name": "<-- RetVal/Status", "DisplayName": "Status",
            "VarTypeName": "String",
            "VarMins": "OK", "VarMaxs": "OK", "VarComparisonTypes": "1",
            "MinPhrase": "NA", "MaxPhrase": "NA",
            "MinPhraseCompilationFileName": "NA", "MaxPhraseCompilationFileName": "NA",
            "VarMinsCriteriaVars": "0", "VarMaxsCriteriaVars": "0",
            "Record": "1", "CompactReport": "1", "StatusReport": "0", "VarVisible": "1",
            "VarPrecision": "2", "VariableBase": "10",
            "IsReturnValue": "0", "RecordOnFailure": "0",
            "ArgOutVarId": "0", "LoopCondition": "0",
            "VarDescription": "", "VarUnit": "0",
            "GlobalVarId": "", "LocalVarId": "", "LocalVarPos": "",
            "UpdateDate": DATE,
        },
        # Row 2: Double Value, hidden for WRITE
        {
            "TestNumber": TN, "StepPos": str(pos), "OutputPos": "2",
            "Name": "<-- RetVal/Value", "DisplayName": "Value",
            "VarTypeName": "Double",
            "VarMins": "", "VarMaxs": "", "VarComparisonTypes": "0",
            "MinPhrase": "NA", "MaxPhrase": "NA",
            "MinPhraseCompilationFileName": "NA", "MaxPhraseCompilationFileName": "NA",
            "VarMinsCriteriaVars": "0", "VarMaxsCriteriaVars": "0",
            "Record": "0", "CompactReport": "0", "StatusReport": "0", "VarVisible": "0",
            "VarPrecision": "2", "VariableBase": "10",
            "IsReturnValue": "0", "RecordOnFailure": "0",
            "ArgOutVarId": "0", "LoopCondition": "0",
            "VarDescription": "", "VarUnit": "0",
            "GlobalVarId": "", "LocalVarId": "", "LocalVarPos": "",
            "UpdateDate": DATE,
        },
    ]

def yahab_read_outputs(pos, expected_min, expected_max):
    """3 output rows for a READ TST_YAHAB step."""
    rows = yahab_write_outputs(pos)  # start with write pattern
    # Row 2: visible for READ, with criteria
    rows[2]["Record"] = "1"
    rows[2]["CompactReport"] = "1"
    rows[2]["VarVisible"] = "1"
    rows[2]["VarComparisonTypes"] = "1"
    rows[2]["VarMins"] = expected_min
    rows[2]["VarMaxs"] = expected_max
    return rows

OUTPUTS = {}

# WRITE steps: Pos 1, 4, 10, 13, 15
for p in [1, 4, 10, 13, 15]:
    OUTPUTS[p] = yahab_write_outputs(p)

# READ steps with their expected criteria
# Pos 3: expect $0000
OUTPUTS[3] = yahab_read_outputs(3, "$0000", "$0000")
# Pos 6: expect $0000
OUTPUTS[6] = yahab_read_outputs(6, "$0000", "$0000")
# Pos 9: expect $1 (bit 0 auto-set by watchdog)
OUTPUTS[9] = yahab_read_outputs(9, "$1", "$1")
# Pos 12: expect $0000
OUTPUTS[12] = yahab_read_outputs(12, "$0000", "$0000")
# Pos 17: expect $1 (restored after RESET)
OUTPUTS[17] = yahab_read_outputs(17, "$1", "$1")


# ─────────────────────────────────────────────────────────────
# Read existing CSVs, strip test-75 rows, add corrected rows
# ─────────────────────────────────────────────────────────────

def read_csv(filename):
    path = f"{BASE}/{filename}"
    with open(path, "r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        headers = reader.fieldnames
        rows = list(reader)
    return headers, rows

def write_csv(filename, headers, rows):
    path = f"{BASE}/{filename}"
    with open(path, "w", encoding="utf-8", newline="") as f:
        # Write BOM for Excel compatibility
        f.write("\ufeff")
        writer = csv.DictWriter(f, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)
    print(f"  Written {len(rows)} rows to {filename}")

# ── TestSteps ─────────────────────────────────────────────────
ts_headers, ts_rows = read_csv("TestSteps.csv")
non75 = [r for r in ts_rows if r["TestNumber"] != TN]

new_ts_rows = []
for step in STEPS:
    pos, active, sname, dll, cls, fn, ffn, stype, ractive, remark, addcap = step
    row = {
        "TestNumber": TN,
        "Pos": str(pos),
        "StepActive": str(active),
        "StepName": sname,
        "DllPath": dll,
        "ClassName": cls,
        "FunctionName": fn,
        "FullFunctionName": ffn,
        "StepType": str(stype),
        "StepPhase": "NULL",
        "Condition": "NULL",
        "SubTestNum": "0",
        "DiagnosticRemarkActive": str(ractive),
        "DiagnosticRemark": remark,
        "AddCaption2Report": str(addcap),
        "ManualFailureAction": "63",
        "FailureMessage": "Step failed.",
        "UpdateDate": DATE,
    }
    new_ts_rows.append(row)

# Merge: keep non-75 rows, append corrected 75 rows (sorted by Pos is implicit)
all_ts = non75 + new_ts_rows
write_csv("TestSteps.csv", ts_headers, all_ts)

# ── StepVariablesIn ────────────────────────────────────────────
svi_headers, svi_rows = read_csv("StepVariablesIn.csv")
non75_in = [r for r in svi_rows if r["TestNumber"] != TN]

new_svi_rows = []
for pos, inputs in sorted(INPUTS.items()):
    for inp in inputs:
        sp, ip, name, dispname, val, vtype = inp
        row = {
            "TestNumber": TN,
            "StepPos": str(sp),
            "InputPos": str(ip),
            "Name": name,
            "DisplayName": dispname,
            "VarValue": val,
            "VarTypeName": vtype,
            "GlobalVarId": "",
            "LocalVarId": "",
            "LocalVarPos": "",
            "VarUnit": "",
            "VarPrecision": "2",
            "UpdateDate": DATE,
        }
        new_svi_rows.append(row)

all_svi = non75_in + new_svi_rows
write_csv("StepVariablesIn.csv", svi_headers, all_svi)

# ── StepVariablesOut ───────────────────────────────────────────
svo_headers, svo_rows = read_csv("StepVariablesOut.csv")
non75_out = [r for r in svo_rows if r["TestNumber"] != TN]

new_svo_rows = []
for pos, out_rows in sorted(OUTPUTS.items()):
    for row in out_rows:
        new_svo_rows.append(row)

all_svo = non75_out + new_svo_rows
write_csv("StepVariablesOut.csv", svo_headers, all_svo)

print("\nDone. Summary:")
print(f"  TestSteps:       {len([r for r in all_ts if r['TestNumber']==TN])} rows for test 75")
print(f"  StepVariablesIn: {len(new_svi_rows)} rows for test 75")
print(f"  StepVariablesOut:{len(new_svo_rows)} rows for test 75")
print(f"  Total steps: {len(STEPS)}")
print(f"  WRITE steps: {sorted([p for p in OUTPUTS if any(r['VarTypeName']=='YahabResult' for r in OUTPUTS[p]) and all(r['VarMins']=='' for r in OUTPUTS[p] if r['VarTypeName']=='Double')])}")
print(f"  READ steps: {sorted([p for p in OUTPUTS if any(r['VarMins'] not in ('','OK') for r in OUTPUTS[p])])}")
