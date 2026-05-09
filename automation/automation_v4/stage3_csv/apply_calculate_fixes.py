#!/usr/bin/env python3
"""
Calculate Agent Fixes - apply all variable/math step fixes to CSV files.
Run from: automation_v4/stage3_csv/
"""

import csv
import io
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "output")

# ============================================================
# LocalVar position maps (from LocalVars.csv analysis)
# ============================================================

LOCAL_VAR_POS = {
    80: {
        "OFFSET1": 0, "OFFSET1-1": 1, "OFFSET3": 2, "OFFSET4": 3,
        "OFFSET5": 4, "RG-RESULT": 5, "RESULT-END": 6, "MEASURED": 7,
    },
    82: {"OFFSET1": 0, "MEASURED": 1, "RESULT-END": 2},
    83: {"OFFSET1": 0, "MEASURED": 1, "RESULT-END": 2},
    84: {"OFFSET1": 0, "RG-RESULT": 1, "RESULT-END": 2},
    85: {"OFFSET1": 0, "RG-RESULT": 1, "RESULT-END": 2},
    86: {"OFFSET1": 0, "MEASURED": 1, "RESULT-END": 2},
    87: {"OFFSET1": 0, "RG-RESULT": 1, "MEASURED": 2, "RESULT-END": 3},
    88: {"OFFSET1": 0, "RG-RESULT": 1, "RESULT-END": 2},
    89: {"OFFSET1": 0, "OFFSET2": 1, "MEASURED": 2, "RESULT-END": 3},
    90: {
        "RG": 0, "RG-RESULT": 1, "COUNT": 2, "MEASURED": 3,
        "OFFSET1": 4, "OFFSET2": 5, "OFFSET1-1": 8, "ADJUST-1": 9,
        "AGND-OUT": 10, "AGND-IN": 11,
        "RG1-1": 12, "RG1-2": 13, "RG1-3": 14, "RG1-4": 15, "RG1-5": 16,
        "RG1": 17, "RG1-end": 18,
        "MEASURED-1": 19, "MEASURED-2": 20, "MEASURED-3": 21, "MEASURED-4": 22,
        "RESLT1-END": 23, "RESLT2-END": 24,
    },
    92: {"OFFSET1": 0, "MEASURED": 1, "RESULT-END": 2},
    93: {"OFFSET1": 0, "MEASURED": 1, "RESULT-END": 2},
    94: {"OFFSET1": 0, "MEASURED": 1, "RESULT-END": 2},
    95: {"OFFSET1": 0, "MEASURED": 1, "RESULT-END": 2},
    96: {"OFFSET1": 0, "MEASURED": 1, "RESULT-END": 2},
    97: {"OFFSET2": 0, "MEASURED": 1, "RESULT-END": 2},
}

# ============================================================
# Sub step: (test, step_pos) -> (value1_var, value2_var, result_var)
# ============================================================

SUB_OPERANDS = {
    # Test 80
    (80, 73):  ("RG-RESULT", "OFFSET1",   "RESULT-END"),
    (80, 80):  ("RG-RESULT", "OFFSET4",   "RESULT-END"),
    (80, 83):  ("RG-RESULT", "OFFSET5",   "RESULT-END"),
    (80, 89):  ("RG-RESULT", "OFFSET1-1", "RESULT-END"),
    (80, 96):  ("RG-RESULT", "OFFSET3",   "RESULT-END"),
    (80, 104): ("RG-RESULT", "OFFSET1",   "RESULT-END"),
    (80, 111): ("RG-RESULT", "OFFSET4",   "RESULT-END"),
    (80, 114): ("RG-RESULT", "OFFSET5",   "RESULT-END"),
    (80, 120): ("RG-RESULT", "OFFSET1-1", "RESULT-END"),
    (80, 127): ("RG-RESULT", "OFFSET3",   "RESULT-END"),
    # Test 82
    (82, 37):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (82, 44):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (82, 51):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (82, 58):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (82, 65):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (82, 72):  ("MEASURED", "OFFSET1", "RESULT-END"),
    # Test 83
    (83, 37):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (83, 44):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (83, 51):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (83, 58):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (83, 65):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (83, 72):  ("MEASURED", "OFFSET1", "RESULT-END"),
    # Test 84 - Sub steps (TXT: RG-RESULT - OFFSET1 -> RESULT-END)
    (84, 23):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 31):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 40):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 48):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 57):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 65):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 74):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 82):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 91):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 99):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 108): ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (84, 116): ("RG-RESULT", "OFFSET1", "RESULT-END"),
    # Test 85
    (85, 22):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (85, 30):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (85, 38):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    # Test 86
    (86, 15):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (86, 24):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (86, 33):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (86, 42):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (86, 51):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (86, 60):  ("MEASURED", "OFFSET1", "RESULT-END"),
    # Test 87
    (87, 19):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 27):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 35):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 43):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 52):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 60):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 68):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 76):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 91):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 98):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 105): ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 112): ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (87, 125): ("RG-RESULT", "OFFSET1", "RESULT-END"),
    # Test 88
    (88, 24):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (88, 32):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (88, 40):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    (88, 48):  ("RG-RESULT", "OFFSET1", "RESULT-END"),
    # Test 89
    (89, 42):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (89, 45):  ("MEASURED", "OFFSET2", "RESULT-END"),
    (89, 50):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (89, 53):  ("MEASURED", "OFFSET2", "RESULT-END"),
    # Test 90 Sub
    (90, 107): ("MEASURED", "OFFSET1", "RESULT-END"),  # calculate |minus |MEASURED |OFFSET1 |RESULT-END
    (90, 115): ("MEASURED", "OFFSET1", "RESULT-END"),
    (90, 228): ("MEASURED-1", "RG1-end", "MEASURED-2"),
    (90, 234): ("MEASURED-3", "RG1-end", "MEASURED-4"),
    # Test 92
    (92, 20):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (92, 27):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (92, 34):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (92, 41):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (92, 48):  ("MEASURED", "OFFSET1", "RESULT-END"),
    # Test 93
    (93, 20):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 28):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 36):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 44):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 53):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 61):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 69):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 77):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 86):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 94):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 102): ("MEASURED", "OFFSET1", "RESULT-END"),
    (93, 110): ("MEASURED", "OFFSET1", "RESULT-END"),
    # Test 94
    (94, 21):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (94, 27):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (94, 33):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (94, 39):  ("MEASURED", "OFFSET1", "RESULT-END"),
    # Test 95
    (95, 20):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 27):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 34):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 41):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 49):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 56):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 63):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 70):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 85):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 92):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 99):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 106): ("MEASURED", "OFFSET1", "RESULT-END"),
    (95, 119): ("MEASURED", "OFFSET1", "RESULT-END"),
    # Test 96
    (96, 16):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (96, 23):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (96, 30):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (96, 37):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (96, 44):  ("MEASURED", "OFFSET1", "RESULT-END"),
    (96, 51):  ("MEASURED", "OFFSET1", "RESULT-END"),
    # Test 97
    (97, 16):  ("MEASURED", "OFFSET2", "RESULT-END"),
    (97, 22):  ("MEASURED", "OFFSET2", "RESULT-END"),
    (97, 28):  ("MEASURED", "OFFSET2", "RESULT-END"),
    (97, 34):  ("MEASURED", "OFFSET2", "RESULT-END"),
    (97, 40):  ("MEASURED", "OFFSET2", "RESULT-END"),
    (97, 46):  ("MEASURED", "OFFSET2", "RESULT-END"),
}

# Mul/Add/Div operands for test 90
# (test, step_pos) -> (value1_var_or_literal, value2_var_or_literal, result_var)
# None means use literal (already in VarValue, not a LocalVar)
MUL_ADD_DIV_OPERANDS = {
    (90, 38):  ("RG-RESULT", None,       "RG-RESULT"),  # Mul RG-RESULT * -15 -> RG-RESULT
    (90, 39):  ("RG-RESULT", "RG",       "RG"),         # Add RG-RESULT + RG -> RG
    (90, 165): (None,        None,       "AGND-OUT"),   # Div OFFSET(S2)/-0.465 -> AGND-OUT (OFFSET is unnamed pos 6)
    (90, 166): ("AGND-OUT",  None,       "AGND-IN"),    # Div AGND-OUT/-14 -> AGND-IN
    (90, 167): ("OFFSET1",   "AGND-IN",  "OFFSET1-1"),  # Add OFFSET1+AGND-IN -> OFFSET1-1
    (90, 229): ("MEASURED-2", None,      "RESLT1-END"), # Div MEASURED-2/-0.465 -> RESLT1-END
    (90, 235): ("MEASURED-4", None,      "RESLT2-END"), # Div MEASURED-4/-0.465 -> RESLT2-END
}

# SetValue output LocalVar: (test, step_pos) -> result_var
SETVALUE_OUTPUT_VAR = {
    (80, 50):  "OFFSET1",
    (90, 5):   "RG",
    (90, 6):   "COUNT",
    (90, 31):  "RG",
    (90, 32):  "RG-RESULT",
    (90, 33):  "COUNT",
    (90, 128): "OFFSET1",
    (90, 178): "ADJUST-1",
    (90, 179): "COUNT",
    (90, 224): "RG1-end",
}

# GetValue step input: (test, step_pos) -> var_name (what variable to read)
GETVALUE_INPUT_VAR = {
    # Test 82: tst reads RESULT-END
    (82, 38): "RESULT-END", (82, 45): "RESULT-END", (82, 52): "RESULT-END",
    (82, 59): "RESULT-END", (82, 66): "RESULT-END", (82, 73): "RESULT-END",
    # Test 84: GetValue reads RESULT-END
    (84, 24): "RESULT-END", (84, 32): "RESULT-END", (84, 41): "RESULT-END",
    (84, 49): "RESULT-END", (84, 58): "RESULT-END", (84, 66): "RESULT-END",
    (84, 75): "RESULT-END", (84, 83): "RESULT-END", (84, 92): "RESULT-END",
    (84, 100): "RESULT-END", (84, 109): "RESULT-END", (84, 117): "RESULT-END",
    # Test 85
    (85, 23): "RESULT-END", (85, 31): "RESULT-END", (85, 39): "RESULT-END",
    # Test 86
    (86, 16): "RESULT-END", (86, 25): "RESULT-END", (86, 34): "RESULT-END",
    (86, 43): "RESULT-END", (86, 52): "RESULT-END", (86, 61): "RESULT-END",
    # Test 87
    (87, 20): "RESULT-END", (87, 28): "RESULT-END", (87, 36): "RESULT-END",
    (87, 44): "RESULT-END", (87, 53): "RESULT-END", (87, 61): "RESULT-END",
    (87, 69): "RESULT-END", (87, 77): "RESULT-END", (87, 92): "RESULT-END",
    (87, 99): "RESULT-END", (87, 106): "RESULT-END", (87, 113): "RESULT-END",
    (87, 126): "RESULT-END",
    # Test 88
    (88, 25): "RESULT-END", (88, 33): "RESULT-END", (88, 41): "RESULT-END",
    (88, 49): "RESULT-END",
    # Test 90
    (90, 230): "RESLT1-END", (90, 236): "RESLT2-END",
    # Test 97
    (97, 17): "RESULT-END", (97, 23): "RESULT-END", (97, 29): "RESULT-END",
    (97, 35): "RESULT-END", (97, 41): "RESULT-END", (97, 47): "RESULT-END",
}

# VarMins/VarMaxs for Sub outputs in tests 80, 82, 83 ONLY.
# For tests 84-88: criteria belong on the NEXT GetValue step, NOT the Sub output.
# The Sub output for 84-88 only needs LocalVarPos set (handled via SUB_OPERANDS).
# (test, step_pos) -> (mins, maxs, display_name)
SUB_OUT_CRITERIA = {
    # Test 80 Sub outputs (comp_param from DiagnosticRemark)
    (80, 73):  (-1.9, -1.5,  "comp_param: -1.7 +/- 0.2"),
    (80, 80):  (-1.12, -0.62,"comp_param: -0.87 +/- 0.25"),
    (80, 83):  (-0.6, -0.3,  "comp_param: -0.45 +/- 0.15"),
    (80, 89):  (-0.6, -0.3,  "comp_param: -0.45 +/- 0.15"),
    (80, 96):  (-1.12, -0.62,"comp_param: -0.87 +/- 0.25"),
    (80, 104): (1.5,  1.9,   "comp_param: 1.7 +/- 0.2"),
    (80, 111): (0.62, 1.12,  "comp_param: 0.87 +/- 0.25"),
    (80, 114): (0.3,  0.6,   "comp_param: 0.45 +/- 0.15"),
    (80, 120): (0.3,  0.6,   "comp_param: 0.45 +/- 0.15"),
    (80, 127): (0.62, 1.12,  "comp_param: 0.87 +/- 0.25"),
    # Test 82 Sub outputs (tst criteria from StepName e.g. "tst: 0.5+/-0.1V")
    (82, 37):  (0.4,  0.6,   "0.5 +/-0.1V"),
    (82, 44):  (0.8,  1.2,   "1 +/-0.2V"),
    (82, 51):  (1.2,  1.8,   "1.5 +/-0.3V"),
    (82, 58):  (-0.6, -0.4,  "-0.5 +/-0.1V"),
    (82, 65):  (-1.2, -0.8,  "-1 +/-0.2V"),
    (82, 72):  (-1.8, -1.2,  "-1.5 +/-0.3V"),
    # Test 83 Sub outputs (comp_param from displayname)
    (83, 37):  (-0.6, -0.4,  "comp_param: -0.5 +/- 0.1"),
    (83, 44):  (-1.2, -0.8,  "comp_param: -1 +/- 0.2"),
    (83, 51):  (-1.7, -1.3,  "comp_param: -1.5 +/- 0.2"),
    (83, 58):  (0.4,  0.6,   "comp_param: 0.5 +/- 0.1"),
    (83, 65):  (0.8,  1.2,   "comp_param: 1 +/- 0.2"),
    (83, 72):  (1.3,  1.7,   "comp_param: 1.5 +/- 0.2"),
}

# ============================================================
# STEP 1: Fix TestSteps.csv — replace GetValue class
# ============================================================

def fix_test_steps():
    path = os.path.join(OUTPUT_DIR, "TestSteps.csv")
    changes = []
    out_lines = []
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

    header = rows[0]
    class_idx = header.index("ClassName")
    func_idx = header.index("FunctionName")
    tn_idx = header.index("TestNumber")
    pos_idx = header.index("Pos")

    for i, row in enumerate(rows):
        if i == 0:
            out_lines.append(row)
            continue

        if (row[func_idx] == "GetValue" and
                row[class_idx] == "TestExecutive.SystemSteps"):
            changes.append(f"  TestSteps line {i+1}: Test {row[tn_idx]} Pos {row[pos_idx]}: "
                           f"ClassName SystemSteps -> Math")
            row[class_idx] = "TestExecutive.Math"
        out_lines.append(row)

    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(out_lines)

    print(f"TestSteps.csv: {len(changes)} GetValue class fixes")
    for c in changes:
        print(c)

# ============================================================
# STEP 2: Fix StepVariablesIn.csv
# ============================================================

def fix_step_variables_in():
    path = os.path.join(OUTPUT_DIR, "StepVariablesIn.csv")
    changes = []
    out_lines = []

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

    header = rows[0]
    tn_idx = header.index("TestNumber")
    sp_idx = header.index("StepPos")
    ip_idx = header.index("InputPos")
    name_idx = header.index("Name")
    val_idx = header.index("VarValue")
    lp_idx = header.index("LocalVarPos")

    for i, row in enumerate(rows):
        if i == 0:
            out_lines.append(row)
            continue
        tn = int(row[tn_idx])
        sp = int(row[sp_idx])
        ip = int(row[ip_idx])
        name = row[name_idx]
        key = (tn, sp)
        lv = LOCAL_VAR_POS.get(tn, {})

        # --- Sub value1 / value2 ---
        if key in SUB_OPERANDS and name in ("value1", "value2"):
            v1var, v2var, _ = SUB_OPERANDS[key]
            target_var = v1var if name == "value1" else v2var
            new_pos = lv.get(target_var, "")
            if new_pos != "" and row[lp_idx] != str(new_pos):
                changes.append(
                    f"  StepVarIn line {i+1}: Test {tn} Pos {sp} {name}: "
                    f"LocalVarPos '' -> {new_pos} ({target_var})"
                )
                row[lp_idx] = str(new_pos)

        # --- GetValue value ---
        elif key in GETVALUE_INPUT_VAR and name == "value":
            target_var = GETVALUE_INPUT_VAR[key]
            new_pos = lv.get(target_var, "")
            if new_pos != "" and row[lp_idx] != str(new_pos):
                changes.append(
                    f"  StepVarIn line {i+1}: Test {tn} Pos {sp} value: "
                    f"LocalVarPos '' -> {new_pos} ({target_var})"
                )
                row[lp_idx] = str(new_pos)

        # --- SetValue value (fix "0, output->LocalVar " noise) ---
        elif key in SETVALUE_OUTPUT_VAR and name == "value":
            # Clean VarValue if it has the placeholder
            if "output->LocalVar" in row[val_idx]:
                target_var = SETVALUE_OUTPUT_VAR[key]
                # Extract actual value - defaults to 0 for most set steps
                # Special case: test 90 Pos224 is OFFSET(S6) which is a reference
                if tn == 90 and sp == 224:
                    new_val = "OFFSET(S6)"
                else:
                    new_val = "0"
                changes.append(
                    f"  StepVarIn line {i+1}: Test {tn} Pos {sp} value: "
                    f"VarValue '{row[val_idx]}' -> '{new_val}'"
                )
                row[val_idx] = new_val

        # --- Mul/Add/Div value1 / value2 ---
        elif key in MUL_ADD_DIV_OPERANDS and name in ("value1", "value2"):
            v1var, v2var, _ = MUL_ADD_DIV_OPERANDS[key]
            if name == "value1":
                target_var = v1var
            else:
                target_var = v2var
            if target_var is not None:
                new_pos = lv.get(target_var, "")
                if new_pos != "" and row[lp_idx] != str(new_pos):
                    changes.append(
                        f"  StepVarIn line {i+1}: Test {tn} Pos {sp} {name}: "
                        f"LocalVarPos '' -> {new_pos} ({target_var})"
                    )
                    row[lp_idx] = str(new_pos)

        out_lines.append(row)

    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(out_lines)

    print(f"\nStepVariablesIn.csv: {len(changes)} fixes")
    for c in changes:
        print(c)

# ============================================================
# STEP 3: Fix StepVariablesOut.csv
# ============================================================

def fix_step_variables_out():
    path = os.path.join(OUTPUT_DIR, "StepVariablesOut.csv")
    changes = []
    out_lines = []

    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

    header = rows[0]
    tn_idx = header.index("TestNumber")
    sp_idx = header.index("StepPos")
    name_idx = header.index("Name")
    disp_idx = header.index("DisplayName")
    type_idx = header.index("VarTypeName")
    mins_idx = header.index("VarMins")
    maxs_idx = header.index("VarMaxs")
    comp_idx = header.index("VarComparisonTypes")
    rec_idx = header.index("Record")
    cpt_idx = header.index("CompactReport")
    vis_idx = header.index("VarVisible")
    lp_idx = header.index("LocalVarPos")
    irv_idx = header.index("IsReturnValue")

    for i, row in enumerate(rows):
        if i == 0:
            out_lines.append(row)
            continue
        tn = int(row[tn_idx])
        sp = int(row[sp_idx])
        name = row[name_idx]
        key = (tn, sp)
        lv = LOCAL_VAR_POS.get(tn, {})

        # --- Sub output (result) ---
        if key in SUB_OPERANDS and name == "result":
            _, _, result_var = SUB_OPERANDS[key]
            new_pos = lv.get(result_var, "")

            # Fix LocalVarPos
            if new_pos != "" and row[lp_idx] != str(new_pos):
                changes.append(
                    f"  StepVarOut line {i+1}: Test {tn} Pos {sp} Sub result: "
                    f"LocalVarPos '{row[lp_idx]}' -> {new_pos} ({result_var})"
                )
                row[lp_idx] = str(new_pos)

            # Fix VarMins/VarMaxs/criteria only for tests 80, 82, 83
            # (tests 84-88 have criteria on the NEXT GetValue step, not here)
            if key in SUB_OUT_CRITERIA:
                mins, maxs, disp_new = SUB_OUT_CRITERIA[key]
                if row[mins_idx] != str(mins):
                    changes.append(
                        f"  StepVarOut line {i+1}: Test {tn} Pos {sp} Sub result: "
                        f"VarMins '' -> {mins}"
                    )
                    row[mins_idx] = str(mins)
                if row[maxs_idx] != str(maxs):
                    row[maxs_idx] = str(maxs)
                if row[comp_idx] != "1":
                    row[comp_idx] = "1"
                if row[rec_idx] != "1":
                    row[rec_idx] = "1"
                if row[cpt_idx] != "1":
                    row[cpt_idx] = "1"
                if row[vis_idx] != "1":
                    row[vis_idx] = "1"
                # Update DisplayName to actual result variable name
                if row[disp_idx] != result_var:
                    row[disp_idx] = result_var

        # --- GetValue output (result) ---
        elif key in GETVALUE_INPUT_VAR and name == "result":
            # GetValue output already has criteria in most cases
            # Just fix LocalVarPos to link to RESULT-END (or whichever var)
            target_var = GETVALUE_INPUT_VAR[key]
            new_pos = lv.get(target_var, "")
            if new_pos != "" and row[lp_idx] != str(new_pos):
                changes.append(
                    f"  StepVarOut line {i+1}: Test {tn} Pos {sp} GetValue result: "
                    f"LocalVarPos '{row[lp_idx]}' -> {new_pos} ({target_var})"
                )
                row[lp_idx] = str(new_pos)
            # Ensure IsReturnValue=0 for GetValue output
            if row[irv_idx] != "0":
                row[irv_idx] = "0"

        # --- SetValue output (result) ---
        elif key in SETVALUE_OUTPUT_VAR and name == "result":
            target_var = SETVALUE_OUTPUT_VAR[key]
            new_pos = lv.get(target_var, "")
            if new_pos != "" and row[lp_idx] != str(new_pos):
                changes.append(
                    f"  StepVarOut line {i+1}: Test {tn} Pos {sp} SetValue result: "
                    f"LocalVarPos '{row[lp_idx]}' -> {new_pos} ({target_var})"
                )
                row[lp_idx] = str(new_pos)
            # SetValue output type should be Double& (already set in most cases)

        # --- Mul/Add/Div output (result) ---
        elif key in MUL_ADD_DIV_OPERANDS and name == "result":
            _, _, result_var = MUL_ADD_DIV_OPERANDS[key]
            if result_var is not None:
                new_pos = lv.get(result_var, "")
                if new_pos != "" and row[lp_idx] != str(new_pos):
                    changes.append(
                        f"  StepVarOut line {i+1}: Test {tn} Pos {sp} Math result: "
                        f"LocalVarPos '{row[lp_idx]}' -> {new_pos} ({result_var})"
                    )
                    row[lp_idx] = str(new_pos)

        out_lines.append(row)

    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(out_lines)

    print(f"\nStepVariablesOut.csv: {len(changes)} fixes")
    for c in changes:
        print(c)

# ============================================================
# Main
# ============================================================

if __name__ == "__main__":
    print("=== Calculate Agent Fixes ===\n")
    fix_test_steps()
    fix_step_variables_in()
    fix_step_variables_out()
    print("\n=== Done ===")
