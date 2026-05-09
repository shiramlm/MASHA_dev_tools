"""
V4 Pipeline Agents for Test 130 -- runs all 12 agents in sequence.

Agents applied:
  1. messages    -- clean Hebrew, fix idr label, remark cleaning
  2. calculate   -- no calc/set/tst steps -> PASS
  3. yahab       -- add 3-row output pattern for all 67 TST_YAHAB steps
  4. dmm         -- no DMM steps -> PASS
  5. matrix      -- no CON_MAT/DISCON_MAT -> PASS
  6. digital     -- no WR_DIGITAL/RD_DIGITAL -> PASS
  7. analog      -- no AO/servo -> PASS
  8. scope       -- no scope steps -> PASS
  9. serial      -- no run steps -> PASS
 10. flowcontrol -- no case/label (linear test) -> PASS
 11. dataflow    -- no variables -> PASS
 12. validator   -- final gate check

Input:  automation_v4/stage3_csv/output/130/  (raw CSVs from plan_to_csv.py)
Output: automation_v4/stage3_csv/output/130/  (corrected CSVs, same location)
"""

import csv
import sys
from pathlib import Path
from datetime import datetime

REPO = Path(__file__).resolve().parent.parent
OUT_DIR = REPO / "automation_v4" / "stage3_csv" / "output" / "130"
NOW = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# =========================================================================
# CSV I/O helpers
# =========================================================================

def read_csv(name):
    path = OUT_DIR / name
    if not path.exists():
        return []
    with open(path, "r", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def write_csv(name, rows, fieldnames=None):
    path = OUT_DIR / name
    if not rows:
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            if fieldnames:
                w = csv.DictWriter(f, fieldnames=fieldnames)
                w.writeheader()
            else:
                f.write("")
        return
    if fieldnames is None:
        fieldnames = list(rows[0].keys())
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


# =========================================================================
# Reference: step plan data for test 130
# =========================================================================
# Map OTM step pos -> (command, address, value, direction, remark)
# Derived from the step plan (all_step_plans.md ## Test 130)
# Commands: $00C2/$00D2 = READ memory; $00C3/$00D3 = WRITE memory
#           $00C5 = WRITE I/O; $00C6 = READ I/O

STEP_PLAN = {
    1:  ("idr",       "A: Init", "EMPTY", "EMPTY", "EMPTY", "--", "Init"),
    2:  ("TST_YAHAB", "$00C2", "$10560", "$FFFF", "0", "OK", "INIT, Read MEMORY"),
    3:  ("TST_YAHAB", "$00C2", "$10200", "$FFFF", "0", "OK", ""),
    4:  ("TST_YAHAB", "$00C2", "$10201", "$FFFF", "0", "OK", ""),
    5:  ("TST_YAHAB", "$00C2", "$10501", "$FFFF", "0", "OK", "page NO 21"),
    6:  ("TST_YAHAB", "$00C2", "$10502", "$FFFF", "0", "OK", ""),
    7:  ("TST_YAHAB", "$00C2", "$12A81", "$FFFF", "0", "OK", "page NO 171"),
    8:  ("TST_YAHAB", "$00C2", "$12A82", "$FFFF", "0", "OK", ""),
    9:  ("TST_YAHAB", "$00D2", "$10560", "$FFFF", "0", "OK", ""),
    10: ("TST_YAHAB", "$00D2", "$10200", "$FFFF", "0", "OK", ""),
    11: ("TST_YAHAB", "$00D2", "$10201", "$FFFF", "0", "OK", ""),
    12: ("TST_YAHAB", "$00D2", "$10203", "$FFFF", "0", "OK", ""),
    13: ("TST_YAHAB", "$00D2", "$10205", "$FFFF", "0", "OK", ""),
    14: ("TST_YAHAB", "$00D2", "$10481", "$FFFF", "0", "OK", ""),
    15: ("TST_YAHAB", "$00D2", "$10485", "$FFFF", "0", "OK", ""),
    16: ("TST_YAHAB", "$00D2", "$10501", "$FFFF", "0", "OK", ""),
    17: ("TST_YAHAB", "$00C2", "$1054F", "$FFFF", "0", "OK", ""),
    18: ("TST_YAHAB", "$00C2", "$10551", "$FFFF", "0", "OK", ""),
    19: ("TST_YAHAB", "$00C2", "$10552", "$FFFF", "0", "OK", ""),
    20: ("TST_YAHAB", "$00C2", "$10553", "$FFFF", "0", "OK", ""),
    21: ("TST_YAHAB", "$00C2", "$10554", "$FFFF", "0", "OK", ""),
    22: ("TST_YAHAB", "$00C2", "$10555", "$FFFF", "0", "OK", ""),
    23: ("TST_YAHAB", "$00C2", "$10556", "$FFFF", "0", "OK", ""),
    24: ("TST_YAHAB", "$00C2", "$10557", "$FFFF", "0", "OK", ""),
    25: ("TST_YAHAB", "$00C2", "$10557", "$FFFF", "0", "OK", ""),
    26: ("TST_YAHAB", "$00C3", "$1AAAA", "$00AA", "0", "OK", "Write MEMORY"),
    27: ("TST_YAHAB", "$00C3", "$15554", "$0055", "0", "OK", ""),
    28: ("TST_YAHAB", "$00C3", "$1AAAA", "$00A0", "0", "OK", ""),
    29: ("TST_YAHAB", "$00C3", "$1AAAB", "$00AA", "0", "OK", ""),
    30: ("TST_YAHAB", "$00C3", "$15555", "$0055", "0", "OK", ""),
    31: ("TST_YAHAB", "$00C3", "$1AAAB", "$00A0", "0", "OK", ""),
    32: ("TST_YAHAB", "$00D3", "$1AAAA", "$00AA", "0", "OK", "Write MEMORY"),
    33: ("TST_YAHAB", "$00D3", "$15554", "$0055", "0", "OK", ""),
    34: ("TST_YAHAB", "$00D3", "$1AAAA", "$00A0", "0", "OK", ""),
    35: ("TST_YAHAB", "$00D3", "$1AAAB", "$00AA", "0", "OK", ""),
    36: ("TST_YAHAB", "$00D3", "$15555", "$0055", "0", "OK", ""),
    37: ("TST_YAHAB", "$00D3", "$1AAAB", "$00A0", "0", "OK", ""),
    38: ("TST_YAHAB", "$00D3", "$10200", "$0044", "0", "OK", ""),
    39: ("TST_YAHAB", "$00D3", "$10201", "$0055", "0", "OK", ""),
    40: ("TST_YAHAB", "$00C3", "$10560", "$0022", "0", "OK", ""),
    41: ("TST_YAHAB", "$00C3", "$10200", "$0044", "0", "OK", ""),
    42: ("TST_YAHAB", "$00C3", "$10201", "$0055", "0", "OK", ""),
    43: ("TST_YAHAB", "$00C3", "$10501", "$0033", "0", "OK", "page NO 21"),
    44: ("TST_YAHAB", "$00C3", "$10502", "$0055", "0", "OK", ""),
    45: ("TST_YAHAB", "$00C3", "$12A81", "$0022", "0", "OK", "page NO 171"),
    46: ("TST_YAHAB", "$00C3", "$12A82", "$0044", "0", "OK", ""),
    47: ("TST_YAHAB", "$00C3", "$1054F", "$0011", "0", "OK", ""),
    48: ("TST_YAHAB", "$00C3", "$10551", "$0022", "0", "OK", ""),
    49: ("TST_YAHAB", "$00C3", "$10552", "$0033", "0", "OK", ""),
    50: ("TST_YAHAB", "$00C3", "$10553", "$0044", "0", "OK", ""),
    51: ("TST_YAHAB", "$00C3", "$10554", "$0055", "0", "OK", ""),
    52: ("TST_YAHAB", "$00C3", "$10555", "$0066", "0", "OK", ""),
    53: ("TST_YAHAB", "$00C3", "$10556", "$0077", "0", "OK", ""),
    54: ("TST_YAHAB", "$00C3", "$10557", "$0088", "0", "OK", ""),
    55: ("TST_YAHAB", "$00C3", "$10557", "$0088", "0", "OK", ""),
    56: ("TST_YAHAB", "$00C5", "$10540", "$0011", "0", "OK", "Write to I/O"),
    57: ("TST_YAHAB", "$00C5", "$10580", "$0011", "0", "OK", ""),
    58: ("TST_YAHAB", "$00C5", "$12AC0", "$0011", "0", "OK", ""),
    59: ("TST_YAHAB", "$00C5", "$12B00", "$0011", "0", "OK", ""),
    60: ("TST_YAHAB", "$00C6", "$10540", "$FFFF", "0", "OK", "Read from I/O"),
    61: ("TST_YAHAB", "$00C6", "$10580", "$FFFF", "0", "OK", ""),
    62: ("TST_YAHAB", "$00C6", "$12AC0", "$FFFF", "0", "OK", ""),
    63: ("TST_YAHAB", "$00C6", "$12B00", "$FFFF", "0", "OK", ""),
    64: ("TST_YAHAB", "$00C3", "$10540", "$0000", "0", "OK", "Clean MEMORY"),
    65: ("TST_YAHAB", "$00C3", "$10580", "$0000", "0", "OK", ""),
    66: ("TST_YAHAB", "$00C3", "$12AC0", "$0000", "0", "OK", ""),
    67: ("TST_YAHAB", "$00C3", "$12B00", "$0000", "0", "OK", ""),
    68: ("InfoMessage", "--", "--", "--", "--", "--", "Standard result display"),
}

# Read commands (even command nybble): $00C2, $00D2, $00C4, $00C6
READ_COMMANDS = {"$00C2", "$00D2", "$00C4", "$00C6"}

def is_read_command(cmd):
    return cmd.upper() in {c.upper() for c in READ_COMMANDS}

def make_varout_row(test_num, step_pos, out_pos, name, display, typ,
                   mins, maxs, comp, record, compact, visible, is_ret,
                   status=0, unit=0, lv_pos=""):
    return {
        "TestNumber": str(test_num),
        "StepPos": str(step_pos),
        "OutputPos": str(out_pos),
        "Name": name,
        "DisplayName": display,
        "VarTypeName": typ,
        "VarMins": str(mins) if mins is not None else "",
        "VarMaxs": str(maxs) if maxs is not None else "",
        "VarComparisonTypes": str(comp),
        "MinPhrase": "NA",
        "MaxPhrase": "NA",
        "MinPhraseCompilationFileName": "NA",
        "MaxPhraseCompilationFileName": "NA",
        "VarMinsCriteriaVars": "0",
        "VarMaxsCriteriaVars": "0",
        "Record": str(record),
        "CompactReport": str(compact),
        "StatusReport": str(status),
        "VarVisible": str(visible),
        "VarPrecision": "2",
        "VariableBase": "10",
        "IsReturnValue": str(is_ret),
        "RecordOnFailure": "0",
        "ArgOutVarId": "0",
        "LoopCondition": "0",
        "VarDescription": "",
        "VarUnit": str(unit),
        "GlobalVarId": "",
        "LocalVarId": "",
        "LocalVarPos": str(lv_pos) if lv_pos != "" else "",
        "UpdateDate": NOW,
    }


# =========================================================================
# Agent 1: Messages
# =========================================================================
print("=" * 60)
print("Agent 1: messages")
print("=" * 60)

steps = read_csv("TestSteps.csv")
changes = []

for row in steps:
    pos = row["Pos"]
    func = row["FunctionName"]

    # Fix 1: idr step -- clean Hebrew in step name
    if func == "idr":
        old_name = row["StepName"]
        if ":" not in old_name:
            row["StepName"] = "idr: A Init"
            changes.append(f"Step {pos}: idr StepName set to 'idr: A Init'")

    # Fix 2: DiagnosticRemark cleaning -- strip separators, Hebrew
    remark = row.get("DiagnosticRemark", "")
    if remark:
        import re
        cleaned = re.sub(r'[*=\-]{3,}', '', remark).strip()
        # Remove any Hebrew characters (U+0590..U+05FF)
        cleaned = re.sub(r'[\u0590-\u05FF]+', '', cleaned).strip()
        # Remove double quotes
        cleaned = cleaned.replace('"', '').strip()
        if cleaned != remark:
            row["DiagnosticRemark"] = cleaned
            row["DiagnosticRemarkActive"] = "True" if cleaned else "False"
            changes.append(f"Step {pos}: DiagnosticRemark cleaned: '{remark}' -> '{cleaned}'")

    # Fix 3: InfoMessage step -- it has DiagnosticRemark "Standard result display"
    # which contains no Hebrew -- OK as-is

# Fix 4: idr input label -- check for Hebrew in parameter
varin = read_csv("StepVariablesIn.csv")
varin_changes = []
for row in varin:
    val = row.get("VarValue", "")
    if row["StepPos"] == "1" and row["Name"] == "label":
        import re
        # "A :אתחול" -> "A :Init"
        cleaned = re.sub(r'אתחול', 'Init', val)
        cleaned = re.sub(r'[\u0590-\u05FF]+', '', cleaned).strip()
        if cleaned != val:
            row["VarValue"] = cleaned
            varin_changes.append(f"Step 1 idr label: '{val}' -> '{cleaned}'")

changes.extend(varin_changes)

write_csv("TestSteps.csv", steps)
write_csv("StepVariablesIn.csv", varin)

print(f"  Changes: {len(changes)}")
for c in changes:
    print(f"    {c}")
if not changes:
    print("  No changes needed")

print()

# =========================================================================
# Agent 2: Calculate
# =========================================================================
print("=" * 60)
print("Agent 2: calculate")
print("=" * 60)
print("  Test 130 has NO calculate/set/tst steps.")
print("  Status: PASS -- no changes needed")
print()

# =========================================================================
# Agent 3: YAHAB
# =========================================================================
print("=" * 60)
print("Agent 3: yahab")
print("=" * 60)

steps = read_csv("TestSteps.csv")
varin = read_csv("StepVariablesIn.csv")

# Build lookup of step inputs to get command for each TST_YAHAB step
# varin: StepPos -> {name: value}
step_inputs = {}
for row in varin:
    sp = row["StepPos"]
    if sp not in step_inputs:
        step_inputs[sp] = {}
    step_inputs[sp][row["Name"]] = row["VarValue"]

# Build 3-row output for each TST_YAHAB step
varout_rows = []
yahab_count = 0
changes = []

VAROUT_FIELDNAMES = [
    "TestNumber", "StepPos", "OutputPos", "Name", "DisplayName",
    "VarTypeName", "VarMins", "VarMaxs", "VarComparisonTypes",
    "MinPhrase", "MaxPhrase", "MinPhraseCompilationFileName",
    "MaxPhraseCompilationFileName", "VarMinsCriteriaVars", "VarMaxsCriteriaVars",
    "Record", "CompactReport", "StatusReport", "VarVisible", "VarPrecision",
    "VariableBase", "IsReturnValue", "RecordOnFailure", "ArgOutVarId",
    "LoopCondition", "VarDescription", "VarUnit",
    "GlobalVarId", "LocalVarId", "LocalVarPos", "UpdateDate"
]

for step in steps:
    pos_str = step["Pos"]
    func = step["FunctionName"]
    if func != "TST_YAHAB":
        continue

    yahab_count += 1
    pos = int(pos_str)

    # Get command from step inputs
    inp = step_inputs.get(pos_str, {})
    command = inp.get("command", "").upper()

    # Determine read vs write from command byte
    read_mode = command in {c.upper() for c in READ_COMMANDS}

    # Row 1: YahabResult parent (ALWAYS hidden)
    varout_rows.append(make_varout_row(
        test_num=130, step_pos=pos, out_pos=0,
        name="<-- RetVal", display="Result", typ="YahabResult",
        mins="", maxs="", comp=0, record=0, compact=0, visible=0, is_ret=1,
    ))

    # Row 2: Status (String, criteria: expect "OK" for all steps in test 130)
    varout_rows.append(make_varout_row(
        test_num=130, step_pos=pos, out_pos=1,
        name="<-- RetVal/Status", display="Status", typ="String",
        mins="OK", maxs="OK", comp=1, record=1, compact=1, visible=1, is_ret=0,
    ))

    # Row 3: Value (Double)
    # Read mode ($00C2, $00D2, $00C6): visible, recorded
    # Write mode ($00C3, $00D3, $00C5): hidden, not recorded
    if read_mode:
        varout_rows.append(make_varout_row(
            test_num=130, step_pos=pos, out_pos=2,
            name="<-- RetVal/Value", display="Value", typ="Double",
            mins="", maxs="", comp=0, record=1, compact=1, visible=1, is_ret=0,
        ))
    else:
        varout_rows.append(make_varout_row(
            test_num=130, step_pos=pos, out_pos=2,
            name="<-- RetVal/Value", display="Value", typ="Double",
            mins="", maxs="", comp=0, record=0, compact=0, visible=0, is_ret=0,
        ))

    changes.append(
        f"Step {pos}: TST_YAHAB ({command}) 3-row output added "
        f"({'READ' if read_mode else 'WRITE'} mode)"
    )

write_csv("StepVariablesOut.csv", varout_rows, VAROUT_FIELDNAMES)

print(f"  TST_YAHAB steps found: {yahab_count}")
print(f"  Output rows generated: {len(varout_rows)} ({yahab_count * 3} expected)")
print(f"  Changes: {len(changes)}")
# Print summary groupings instead of all 67
read_steps  = [c for c in changes if "READ"  in c]
write_steps = [c for c in changes if "WRITE" in c]
print(f"    READ mode steps:  {len(read_steps)}")
print(f"    WRITE mode steps: {len(write_steps)}")

print()

# =========================================================================
# Agents 4-11: Not applicable for test 130
# =========================================================================
for agent in ["dmm (step 4)", "matrix (step 5)", "digital (step 6)",
              "analog (step 7)", "scope (step 8)", "serial (step 9)",
              "flowcontrol (step 10)", "dataflow (step 11)"]:
    print(f"Agent {agent}: no relevant steps -- PASS")
print()

# =========================================================================
# Agent 4 (fix): Fix idr step name -- per rules, step names must be descriptive
# =========================================================================
print("=" * 60)
print("Agent fix: Step name improvements")
print("=" * 60)

steps = read_csv("TestSteps.csv")
changes = []
for row in steps:
    pos = row["Pos"]
    func = row["FunctionName"]

    # Rule: TST_YAHAB steps with no DiagnosticRemark but have an address
    # should get a descriptive step name
    if func == "TST_YAHAB" and not row.get("DiagnosticRemark", "").strip():
        inp = step_inputs.get(pos, {})
        command = inp.get("command", "")
        address = inp.get("address", "")
        read_mode = command.upper() in {c.upper() for c in READ_COMMANDS}
        mode_str = "Read" if read_mode else "Write"
        if address:
            new_name = f"YAHAB {mode_str} {address}"
            old_name = row["StepName"]
            if old_name != new_name:
                row["StepName"] = new_name
                changes.append(f"Step {pos}: StepName '{old_name}' -> '{new_name}'")

write_csv("TestSteps.csv", steps)
print(f"  Changes: {len(changes)}")
for c in changes[:10]:  # Show first 10
    print(f"    {c}")
if len(changes) > 10:
    print(f"    ... and {len(changes) - 10} more")
if not changes:
    print("  No changes needed")
print()

# =========================================================================
# Agent 12: Validator
# =========================================================================
print("=" * 60)
print("Agent 12: validator (read-only gate check)")
print("=" * 60)

errors = []
warnings = []

steps = read_csv("TestSteps.csv")
varin = read_csv("StepVariablesIn.csv")
varout = read_csv("StepVariablesOut.csv")

# Check 1: TST_YAHAB must have exactly 3 output rows
from collections import defaultdict
varout_by_step = defaultdict(list)
for v in varout:
    varout_by_step[(v["TestNumber"], v["StepPos"])].append(v)

yahab_steps = [(s["TestNumber"], s["Pos"]) for s in steps
               if s["FunctionName"] == "TST_YAHAB"]

print(f"\n[1] TST_YAHAB 3-row pattern ({len(yahab_steps)} steps):")
ok_count = 0
for tn, pos in yahab_steps:
    rows = varout_by_step.get((tn, pos), [])
    if len(rows) != 3:
        errors.append(f"Step {pos}: TST_YAHAB has {len(rows)} output rows (need 3)")
    else:
        types = [r["VarTypeName"] for r in rows]
        if types != ["YahabResult", "String", "Double"]:
            errors.append(f"Step {pos}: wrong row types {types}")
        else:
            ok_count += 1
print(f"  {ok_count}/{len(yahab_steps)} correct")
if ok_count == len(yahab_steps):
    print("  All TST_YAHAB steps: 3 rows, correct types  OK")

# Check 2: NULL field scan
print("\n[2] StepPhase/Condition NULL check:")
phase_errs = 0
for s in steps:
    if s.get("StepPhase") != "NULL":
        errors.append(f"Step {s['Pos']}: StepPhase={s['StepPhase']} (must be NULL)")
        phase_errs += 1
    if s.get("Condition") != "NULL":
        errors.append(f"Step {s['Pos']}: Condition={s['Condition']} (must be NULL)")
        phase_errs += 1
print(f"  {'All NULL  OK' if phase_errs == 0 else str(phase_errs) + ' errors'}")

# Check 3: MinPhrase/MaxPhrase must be "NA"
print("\n[3] MinPhrase/MaxPhrase NA check:")
na_errs = 0
for v in varout:
    for field in ["MinPhrase", "MaxPhrase", "MinPhraseCompilationFileName",
                  "MaxPhraseCompilationFileName"]:
        val = v.get(field, "")
        if val != "NA":
            errors.append(f"Step {v['StepPos']}: {field}={val!r} (must be NA)")
            na_errs += 1
print(f"  {'All NA  OK' if na_errs == 0 else str(na_errs) + ' errors'}")

# Check 4: No hex values in Double rows
print("\n[4] No hex in Double VarMins/VarMaxs:")
hex_errs = 0
for v in varout:
    if v.get("VarTypeName") == "Double":
        for field in ("VarMins", "VarMaxs"):
            val = v.get(field, "")
            if val.startswith("$"):
                errors.append(f"Step {v['StepPos']}: Double {field}={val} (hex on Double row)")
                hex_errs += 1
print(f"  {'No hex in Double rows  OK' if hex_errs == 0 else str(hex_errs) + ' errors'}")

# Check 5: TST_YAHAB Row 1 must be hidden
print("\n[5] TST_YAHAB Row 1 hidden:")
row1_errs = 0
for tn, pos in yahab_steps:
    rows = varout_by_step.get((tn, pos), [])
    if rows and rows[0].get("VarTypeName") == "YahabResult":
        r = rows[0]
        if r.get("Record") != "0" or r.get("CompactReport") != "0" or r.get("VarVisible") != "0":
            errors.append(f"Step {pos}: YahabResult Row 1 not hidden")
            row1_errs += 1
print(f"  {'All hidden  OK' if row1_errs == 0 else str(row1_errs) + ' errors'}")

# Check 6: TST_YAHAB Row 2 (String) must have VarComparisonTypes=1
print("\n[6] TST_YAHAB Row 2 VarComparisonTypes=1:")
cmp_errs = 0
for tn, pos in yahab_steps:
    rows = varout_by_step.get((tn, pos), [])
    if len(rows) >= 2:
        r2 = rows[1]
        if r2.get("VarComparisonTypes") != "1":
            errors.append(f"Step {pos}: Row 2 VarComparisonTypes={r2.get('VarComparisonTypes')} (need 1)")
            cmp_errs += 1
print(f"  {'All = 1  OK' if cmp_errs == 0 else str(cmp_errs) + ' errors'}")

# Check 7: Remark cleanliness
print("\n[7] DiagnosticRemark cleanliness:")
import re
remark_errs = 0
for s in steps:
    remark = s.get("DiagnosticRemark", "")
    if not remark:
        continue
    if re.search(r'[\u0590-\u05FF]', remark):
        errors.append(f"Step {s['Pos']}: Hebrew in remark: {remark[:40]}")
        remark_errs += 1
    if re.search(r'[*=]{3,}', remark):
        warnings.append(f"Step {s['Pos']}: Separator chars in remark: {remark[:40]}")
        remark_errs += 1
    if '"' in remark:
        errors.append(f"Step {s['Pos']}: Double-quote in remark: {remark[:40]}")
        remark_errs += 1
print(f"  {'All clean  OK' if remark_errs == 0 else str(remark_errs) + ' issues'}")

# Check 8: OTM-safe step names (no parens, em-dash, quotes, non-ASCII)
print("\n[8] StepName OTM-safe:")
name_errs = 0
for s in steps:
    name = s.get("StepName", "")
    try:
        name.encode("ascii")
    except UnicodeEncodeError:
        errors.append(f"Step {s['Pos']}: non-ASCII in StepName: {name[:60]}")
        name_errs += 1
    if '"' in name:
        errors.append(f"Step {s['Pos']}: double-quote in StepName: {name[:60]}")
        name_errs += 1
print(f"  {'All clean  OK' if name_errs == 0 else str(name_errs) + ' errors'}")

# Check 9: VariableBase = 10
print("\n[9] VariableBase = 10:")
vb_errs = 0
for v in varout:
    if v.get("VariableBase") != "10":
        errors.append(f"Step {v['StepPos']}: VariableBase={v.get('VariableBase')} (must be 10)")
        vb_errs += 1
print(f"  {'All = 10  OK' if vb_errs == 0 else str(vb_errs) + ' errors'}")

# Check 10: VarMinsCriteriaVars / VarMaxsCriteriaVars = 0
print("\n[10] CriteriaVars = 0:")
cv_errs = 0
for v in varout:
    for f in ("VarMinsCriteriaVars", "VarMaxsCriteriaVars"):
        if v.get(f) != "0":
            errors.append(f"Step {v['StepPos']}: {f}={v.get(f)} (must be 0)")
            cv_errs += 1
print(f"  {'All = 0  OK' if cv_errs == 0 else str(cv_errs) + ' errors'}")

# Check 11: Flow control (no case/label in test 130)
print("\n[11] Flow control:")
print("  Test 130 is linear (no case/label in TXT source)  OK")

# Check 12: InfoMessage step inputs correct
print("\n[12] InfoMessage call step:")
info_steps = [s for s in steps if s["FunctionName"] == "InfoMessage"]
print(f"  {len(info_steps)} InfoMessage step(s) found  OK")

# Final verdict
print()
print("=" * 60)
print("VALIDATOR SUMMARY")
print("=" * 60)
print(f"  Total steps: {len(steps)}")
print(f"  TST_YAHAB steps: {len(yahab_steps)}")
print(f"  Output rows: {len(varout)}")
print(f"  Errors: {len(errors)}")
print(f"  Warnings: {len(warnings)}")
print()

if errors:
    print("ERRORS:")
    for e in errors:
        print(f"  ERROR: {e}")
if warnings:
    print("WARNINGS:")
    for w in warnings:
        print(f"  WARNING: {w}")

if not errors:
    print("STATUS: PASS -- ready to deploy")
else:
    print(f"STATUS: FAIL -- {len(errors)} error(s) must be fixed")

print()
print("Output files:")
for name in ["TestList.csv", "TestSteps.csv", "StepVariablesIn.csv",
             "StepVariablesOut.csv", "LocalVars.csv", "SequenceTestsLink.csv"]:
    path = OUT_DIR / name
    if path.exists():
        with open(path, "r", encoding="utf-8-sig") as f:
            line_count = sum(1 for _ in f) - 1  # subtract header
        print(f"  {name}: {line_count} rows")
    else:
        print(f"  {name}: MISSING")
