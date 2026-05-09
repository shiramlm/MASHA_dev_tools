"""V4 Pipeline — Validation: Validate CSV files before DB insertion.

Usage:
    python automation_v4/validate_csv.py

Checks:
  1. Step counts match step plans
  2. TST_YAHAB has 3 output rows (not 1)
  3. No invalid unit IDs (-1, 255)
  4. StepPhase/Condition are NULL (not empty string or 0)
  5. Critical StepVariablesOut fields are not NULL (MinPhrase, MaxPhrase, etc.)
  6. No orphan SetValue for hex values (should be absorbed into TST_YAHAB)
  7. No screen NO STOP / Progressbar.Display steps
  8. RetVal naming correct for return-value functions

Runs AFTER generate_csv.py and BEFORE csv_to_db.py.
"""

import re
import csv
import sys
from pathlib import Path
from collections import defaultdict

REPO_ROOT = Path(__file__).resolve().parent.parent
CSV_DIR = REPO_ROOT / "automation_v4" / "stage3_csv" / "output"
PLANS_FILE = REPO_ROOT / "automation_v4" / "all_step_plans.md"

RETURN_VALUE_FUNCTIONS = {"DMM_READ", "SCOP_READ", "TST_YAHAB", "START_SCOP", "CON_READ"}


def read_csv(filename):
    path = CSV_DIR / filename
    if not path.exists():
        return []
    with open(path, "r", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def extract_plan_step_counts(plans_file):
    counts = {}
    if not plans_file.exists():
        return counts
    with open(plans_file, "r", encoding="utf-8") as f:
        content = f.read()
    sections = re.split(r'(?=## Test \d+)', content)
    for section in sections:
        header = re.match(r'## Test (\d+)', section)
        if not header:
            continue
        test_num = header.group(1)
        steps_match = re.search(r'Steps:\s*(\d+)', section)
        if steps_match:
            counts[test_num] = int(steps_match.group(1))
    return counts


def main():
    errors = []
    warnings = []

    steps = read_csv("TestSteps.csv")
    varout = read_csv("StepVariablesOut.csv")
    testlist = read_csv("TestList.csv")

    if not steps:
        print("ERROR: No CSV data found. Run generate_csv.py first.")
        return 1

    test_nums = sorted(set(r["TestNumber"] for r in testlist), key=int)
    print(f"V4 Pipeline Validation — {len(test_nums)} test(s)")
    print("=" * 60)

    # --- Check 1: Step counts vs plan ---
    plan_counts = extract_plan_step_counts(PLANS_FILE)
    csv_step_counts = defaultdict(int)
    for s in steps:
        csv_step_counts[s["TestNumber"]] += 1

    print("\n[1] Step counts vs plan:")
    for tn in test_nums:
        csv_c = csv_step_counts.get(tn, 0)
        plan_c = plan_counts.get(tn)
        if plan_c is None:
            print(f"  Test {tn}: {csv_c} steps (no plan)")
        elif csv_c == plan_c:
            print(f"  Test {tn}: {csv_c} steps  OK")
        else:
            diff = csv_c - plan_c
            sign = "+" if diff > 0 else ""
            errors.append(f"Test {tn}: step count {csv_c} vs plan {plan_c} ({sign}{diff})")
            print(f"  Test {tn}: {csv_c} vs plan {plan_c}  MISMATCH ({sign}{diff})")

    # --- Check 2: TST_YAHAB must have 3 output rows ---
    print("\n[2] TST_YAHAB 3-row pattern:")
    yahab_steps = [(s["TestNumber"], s["Pos"]) for s in steps
                   if s["FunctionName"].upper() == "TST_YAHAB"]
    varout_by_step = defaultdict(list)
    for v in varout:
        key = (v["TestNumber"], v["StepPos"])
        varout_by_step[key].append(v)

    yahab_ok = 0
    for tn, pos in yahab_steps:
        rows = varout_by_step.get((tn, pos), [])
        if len(rows) != 3:
            errors.append(f"Test {tn} step {pos}: TST_YAHAB has {len(rows)} output rows (need 3)")
            print(f"  Test {tn} step {pos}: {len(rows)} rows  ERROR (need 3)")
        else:
            # Check row types
            types = [r["VarTypeName"] for r in rows]
            if types != ["YahabResult", "String", "Double"]:
                errors.append(f"Test {tn} step {pos}: wrong row types {types}")
                print(f"  Test {tn} step {pos}: types {types}  ERROR")
            else:
                yahab_ok += 1
    if yahab_ok:
        print(f"  {yahab_ok} TST_YAHAB steps OK")

    # --- Check 3: No invalid unit IDs ---
    print("\n[3] Unit IDs:")
    bad_units = []
    for v in varout:
        uid = v.get("VarUnit", "0")
        try:
            uid_int = int(uid) if uid != "" else 0
        except ValueError:
            uid_int = -999
        if uid_int < 0 or uid_int > 200:
            bad_units.append(f"Test {v['TestNumber']} step {v['StepPos']}: VarUnit={uid}")
    if bad_units:
        for b in bad_units:
            errors.append(b)
            print(f"  {b}  ERROR")
    else:
        print(f"  All unit IDs valid  OK")

    # --- Check 4: StepPhase/Condition must be NULL ---
    print("\n[4] StepPhase/Condition NULL:")
    phase_errors = 0
    for s in steps:
        if s.get("StepPhase", "NULL") != "NULL":
            phase_errors += 1
            errors.append(f"Test {s['TestNumber']} step {s['Pos']}: StepPhase={s['StepPhase']} (must be NULL)")
        if s.get("Condition", "NULL") != "NULL":
            phase_errors += 1
            errors.append(f"Test {s['TestNumber']} step {s['Pos']}: Condition={s['Condition']} (must be NULL)")
    if phase_errors:
        print(f"  {phase_errors} errors")
    else:
        print(f"  All NULL  OK")

    # --- Check 5: Critical NOT-NULL fields in StepVariablesOut ---
    print("\n[5] Critical NOT-NULL fields (MinPhrase, MaxPhrase, etc.):")
    null_errors = 0
    for v in varout:
        for field in ["MinPhrase", "MaxPhrase", "MinPhraseCompilationFileName",
                       "MaxPhraseCompilationFileName"]:
            val = v.get(field, "NA")
            if val != "NA":
                null_errors += 1
                errors.append(f"Test {v['TestNumber']} step {v['StepPos']}: {field}={val} (must be NA)")
    if null_errors:
        print(f"  {null_errors} errors")
    else:
        print(f"  All NA  OK")

    # --- Check 6: No hex SetValue (should be absorbed) ---
    print("\n[6] Hex SetValue absorption:")
    hex_setvalue = []
    for s in steps:
        if s["FunctionName"] == "SetValue" and s["StepName"].startswith("Set "):
            # Check if the value looks like a hex ($xxxx)
            name = s["StepName"]
            if "= $" in name:
                hex_setvalue.append(f"Test {s['TestNumber']} step {s['Pos']}: {name}")
    if hex_setvalue:
        for h in hex_setvalue:
            errors.append(h + " (should be absorbed into TST_YAHAB)")
            print(f"  {h}  ERROR")
    else:
        print(f"  No hex SetValue steps  OK")

    # --- Check 7: No Progressbar.Display (screen NO STOP should be skipped) ---
    print("\n[7] Screen NO STOP / Progressbar:")
    pb_steps = [s for s in steps if s["FunctionName"] == "Display"
                and "Progressbar" in s.get("ClassName", "")]
    if pb_steps:
        for p in pb_steps:
            errors.append(f"Test {p['TestNumber']} step {p['Pos']}: Progressbar.Display (should be skipped)")
            print(f"  Test {p['TestNumber']} step {p['Pos']}  ERROR")
    else:
        print(f"  No Progressbar steps  OK")

    # --- Check 8: RetVal naming ---
    print("\n[8] RetVal naming:")
    retval_errors = 0
    for v in varout:
        tn, sp = v["TestNumber"], v["StepPos"]
        # Find the function for this step
        step_func = ""
        for s in steps:
            if s["TestNumber"] == tn and s["Pos"] == sp:
                step_func = s["FunctionName"].upper()
                break
        if step_func in RETURN_VALUE_FUNCTIONS:
            if v["OutputPos"] == "0" and v["Name"] != "<-- RetVal":
                retval_errors += 1
                errors.append(f"Test {tn} step {sp}: Name={v['Name']} (must be '<-- RetVal')")
    if retval_errors:
        print(f"  {retval_errors} errors")
    else:
        print(f"  All correct  OK")

    # --- Check 9: StepName / DiagnosticRemark OTM-safe ---
    print("\n[9] StepName/DiagnosticRemark OTM-safe:")
    text_errors = 0
    for s in steps:
        for field in ("StepName", "DiagnosticRemark"):
            val = s.get(field, "")
            if not val:
                continue
            if "(" in val or ")" in val:
                text_errors += 1
                errors.append(f"Test {s['TestNumber']} step {s['Pos']}: {field} has parentheses: {val[:60]}")
            if "\u2014" in val or "\u2013" in val:
                text_errors += 1
                errors.append(f"Test {s['TestNumber']} step {s['Pos']}: {field} has em/en-dash")
            if '"' in val:
                text_errors += 1
                errors.append(f"Test {s['TestNumber']} step {s['Pos']}: {field} has double-quotes")
            try:
                val.encode('ascii')
            except UnicodeEncodeError:
                text_errors += 1
                errors.append(f"Test {s['TestNumber']} step {s['Pos']}: {field} has non-ASCII chars: {val[:60]}")
    if text_errors:
        print(f"  {text_errors} errors")
    else:
        print(f"  All clean  OK")

    # --- Check 10: StepVariablesOut NOT-NULL fields (Bug 1 — 6 fields cause NullReferenceException) ---
    print("\n[10] StepVariablesOut critical NOT-NULL fields:")
    null_field_errors = 0
    required_fields = {
        "VariableBase": "10", "IsReturnValue": None,  # 0 or 1
        "RecordOnFailure": "0", "ArgOutVarId": "0",
        "LoopCondition": "0",
    }
    for v in varout:
        for field, expected in required_fields.items():
            val = v.get(field, "")
            if val == "" or val is None:
                null_field_errors += 1
                errors.append(f"Test {v['TestNumber']} step {v['StepPos']}: {field} is empty/NULL (must have value)")
            elif expected and val != expected:
                null_field_errors += 1
                errors.append(f"Test {v['TestNumber']} step {v['StepPos']}: {field}={val} (expected {expected})")
    if null_field_errors:
        print(f"  {null_field_errors} errors")
    else:
        print(f"  All fields populated  OK")

    # --- Check 11: TST_YAHAB Row 1 must be hidden (Record=0, Compact=0, Visible=0) ---
    print("\n[11] TST_YAHAB Row 1 hidden:")
    row1_errors = 0
    for tn, pos in yahab_steps:
        rows = varout_by_step.get((tn, pos), [])
        if rows and rows[0].get("VarTypeName") == "YahabResult":
            r = rows[0]
            if r.get("Record", "0") != "0" or r.get("CompactReport", "0") != "0" or r.get("VarVisible", "0") != "0":
                row1_errors += 1
                errors.append(f"Test {tn} step {pos}: YahabResult Row 1 not hidden (Record={r.get('Record')}, Compact={r.get('CompactReport')}, Visible={r.get('VarVisible')})")
    if row1_errors:
        print(f"  {row1_errors} errors")
    else:
        print(f"  All Row 1 hidden  OK")

    # --- Check 12: DMM_READ Name must be '<-- RetVal' (Bug 5) ---
    print("\n[12] DMM_READ RetVal naming:")
    dmm_retval_errors = 0
    dmm_steps = [(s["TestNumber"], s["Pos"]) for s in steps
                 if s["FunctionName"].upper() == "DMM_READ"]
    for tn, pos in dmm_steps:
        rows = varout_by_step.get((tn, pos), [])
        if rows and rows[0].get("Name") != "<-- RetVal":
            dmm_retval_errors += 1
            errors.append(f"Test {tn} step {pos}: DMM_READ Name='{rows[0].get('Name')}' (must be '<-- RetVal>')")
    if dmm_retval_errors:
        print(f"  {dmm_retval_errors} errors")
    else:
        print(f"  All correct  OK")

    # --- Check 14: RD_DIGITAL must have expectedValue populated ---
    print("\n[14] RD_DIGITAL expectedValue:")
    varin = read_csv("StepVariablesIn.csv")
    rd_steps = [(s["TestNumber"], s["Pos"]) for s in steps
                if s["FunctionName"].upper() == "RD_DIGITAL"]
    rd_errors = 0
    for tn, pos in rd_steps:
        step_inputs = [v for v in varin if v["TestNumber"] == tn and v["StepPos"] == pos]
        names = {v["Name"]: v["VarValue"] for v in step_inputs}
        if "expectedValue" not in names:
            rd_errors += 1
            errors.append(f"Test {tn} step {pos}: RD_DIGITAL missing 'expectedValue' input (has: {list(names.keys())})")
        elif not names["expectedValue"]:
            rd_errors += 1
            errors.append(f"Test {tn} step {pos}: RD_DIGITAL 'expectedValue' is empty")
    if rd_errors:
        print(f"  {rd_errors} errors")
    else:
        print(f"  All populated  OK ({len(rd_steps)} steps)")

    # --- Check 15: RD_DIGITAL output must be String type (not Double) ---
    print("\n[15] RD_DIGITAL output type:")
    rd_type_errors = 0
    for tn, pos in rd_steps:
        rows = varout_by_step.get((tn, pos), [])
        for r in rows:
            if r.get("VarTypeName") == "Double" and r.get("VarComparisonTypes") == "1":
                mins = r.get("VarMins", "")
                if mins in ("0", "1"):
                    rd_type_errors += 1
                    errors.append(f"Test {tn} step {pos}: RD_DIGITAL output Type=Double (should be String with HIGH/LOW)")
    if rd_type_errors:
        print(f"  {rd_type_errors} errors")
    else:
        print(f"  All String type  OK")

    # --- Check 16: ByRef functions output Name="result", Type="Double&" ---
    print("\n[16] ByRef output naming:")
    byref_funcs = {"GetValue", "Add", "Sub", "Mul", "Div", "SetValue"}
    byref_errors = 0
    for v in varout:
        tn, sp = v["TestNumber"], v["StepPos"]
        for s in steps:
            if s["TestNumber"] == tn and s["Pos"] == sp and s["FunctionName"] in byref_funcs:
                if v["Name"] != "result":
                    byref_errors += 1
                    errors.append(f"Test {tn} step {sp}: {s['FunctionName']} output Name='{v['Name']}' (must be 'result')")
                if v["VarTypeName"] != "Double&":
                    byref_errors += 1
                    errors.append(f"Test {tn} step {sp}: {s['FunctionName']} output Type='{v['VarTypeName']}' (must be 'Double&')")
                break
    if byref_errors:
        print(f"  {byref_errors} errors")
    else:
        print(f"  All correct  OK")

    # --- Check 17: No hex ($) values in Double output rows ---
    print("\n[17] No hex in Double fields:")
    hex_double_errors = 0
    for v in varout:
        if v.get("VarTypeName") == "Double" and v.get("VarMins", "").startswith("$"):
            hex_double_errors += 1
            errors.append(f"Test {v['TestNumber']} step {v['StepPos']}: VarMins='{v['VarMins']}' in Double field (hex must go on String row)")
        if v.get("VarTypeName") == "Double" and v.get("VarMaxs", "").startswith("$"):
            hex_double_errors += 1
            errors.append(f"Test {v['TestNumber']} step {v['StepPos']}: VarMaxs='{v['VarMaxs']}' in Double field")
    if hex_double_errors:
        print(f"  {hex_double_errors} errors")
    else:
        print(f"  No hex in Double fields  OK")

    # --- Check 18: Function-specific input param names ---
    print("\n[18] Input param names match DLL:")
    param_rules = {
        "CON": {"device"},       # NOT "pin"
        "DISCON": {"device"},    # NOT "pin"
        "RD_DIGITAL": {"pin", "expectedValue"},  # NOT "expected"
        "WR_DIGITAL": {"pin", "value", "bitCount"},  # NOT "direction"
    }
    param_errors = 0
    for s in steps:
        fn = s["FunctionName"]
        if fn not in param_rules:
            continue
        expected_names = param_rules[fn]
        step_inputs = [v for v in varin if v["TestNumber"] == s["TestNumber"] and v["StepPos"] == s["Pos"]]
        for v in step_inputs:
            if v["Name"] not in expected_names:
                param_errors += 1
                errors.append(f"Test {s['TestNumber']} step {s['Pos']}: {fn} input '{v['Name']}' not in {expected_names}")
    if param_errors:
        print(f"  {param_errors} errors")
    else:
        print(f"  All correct  OK")

    # --- Check 19: No uncleaned pin names (A-Jx/xx format) ---
    print("\n[19] Pin names cleaned:")
    pin_errors = 0
    for v in varin:
        val = v.get("VarValue", "")
        if val.startswith("A-") and "/" in val:
            pin_errors += 1
            errors.append(f"Test {v['TestNumber']} step {v['StepPos']}: uncleaned pin '{val}' (should be {val.replace('A-','').replace('/','-')})")
    if pin_errors:
        print(f"  {pin_errors} errors")
    else:
        print(f"  All clean  OK")

    # --- Check 13: VarMins/VarMaxs populated when VarComparisonTypes=1 ---
    print("\n[13] Criteria completeness (comp=1 must have mins+maxs):")
    criteria_errors = 0
    for v in varout:
        if v.get("VarComparisonTypes", "0") == "1":
            mins = v.get("VarMins", "")
            maxs = v.get("VarMaxs", "")
            if not mins or not maxs:
                criteria_errors += 1
                errors.append(f"Test {v['TestNumber']} step {v['StepPos']}: comp=1 but VarMins='{mins}', VarMaxs='{maxs}'")
    if criteria_errors:
        print(f"  {criteria_errors} errors")
    else:
        print(f"  All complete  OK")

    # --- Summary ---
    print("\n" + "=" * 60)
    if errors:
        print(f"FAILED: {len(errors)} error(s) found!")
        for e in errors:
            print(f"  - {e}")
        return 1
    else:
        total_checks = (len(test_nums) + len(yahab_steps) + len(varout)
                        + len(steps) * 2 + len(varout) * 4 + len(steps))
        print(f"PASSED: All checks OK ({total_checks} checks)")
        return 0


if __name__ == "__main__":
    sys.exit(main())
