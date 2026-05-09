import csv, re, sys

base = "automation_v4/stage3_csv/output/96/"

def load_csv(name):
    with open(base + name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

steps   = load_csv("TestSteps.csv")
inputs  = load_csv("StepVariablesIn.csv")
outputs = load_csv("StepVariablesOut.csv")
localvars = load_csv("LocalVars.csv")
testlist  = load_csv("TestList.csv")

errors   = []
warnings = []
ok_checks = []

heb = re.compile(r"[\u0590-\u05FF]")

# Check 1: StepPhase and Condition = NULL
for row in steps:
    pos = row["Pos"]
    if row["StepPhase"] not in ("NULL", ""):
        errors.append(f"Step {pos}: StepPhase={repr(row['StepPhase'])} must be NULL")
    if row["Condition"] not in ("NULL", ""):
        errors.append(f"Step {pos}: Condition={repr(row['Condition'])} must be NULL")
ok_checks.append("StepPhase/Condition = NULL for all steps")

# Check 2: DiagnosticRemark clean
for row in steps:
    pos = row["Pos"]
    remark = row["DiagnosticRemark"]
    if heb.search(remark):
        errors.append(f"Step {pos}: Hebrew in DiagnosticRemark: {repr(remark)}")
    for sep in ["***", "---", "==="]:
        if sep in remark:
            errors.append(f"Step {pos}: Separator in DiagnosticRemark: {repr(remark)}")
    if '"' in remark:
        errors.append(f"Step {pos}: Quote in DiagnosticRemark: {repr(remark)}")
    if "''" in remark:
        warnings.append(f"Step {pos}: '' artifact in DiagnosticRemark: {repr(remark)}")
ok_checks.append("DiagnosticRemark: no Hebrew/separators/quotes")

# Check 3: Output row NA fields
for row in outputs:
    pos = row["StepPos"]
    for f in ["MinPhrase", "MaxPhrase", "MinPhraseCompilationFileName", "MaxPhraseCompilationFileName"]:
        if row.get(f, "") != "NA":
            errors.append(f"Step {pos} out: {f}={repr(row.get(f,''))} should be NA")
    for f in ["VarMinsCriteriaVars", "VarMaxsCriteriaVars"]:
        if row.get(f, "") != "0":
            errors.append(f"Step {pos} out: {f}={repr(row.get(f,''))} should be 0")
    if row.get("VariableBase", "") != "10":
        errors.append(f"Step {pos} out: VariableBase={repr(row.get('VariableBase',''))} should be 10")
ok_checks.append("Output phrase/criteria/base fields correct")

# Check 4: YAHAB 3-row pattern
yahab_pos = [r["Pos"] for r in steps if r["FunctionName"] == "TST_YAHAB"]
for pos in yahab_pos:
    outs = [r for r in outputs if r["StepPos"] == pos]
    if len(outs) != 3:
        errors.append(f"YAHAB step {pos}: {len(outs)} output rows (expected 3)")
        continue
    r1, r2, r3 = outs
    if r1["VarTypeName"] != "YahabResult":
        errors.append(f"YAHAB step {pos} Row1: type={r1['VarTypeName']} (need YahabResult)")
    if r1["IsReturnValue"] != "1":
        errors.append(f"YAHAB step {pos} Row1: IsReturnValue={r1['IsReturnValue']} (need 1)")
    if not (r1["Record"] == "0" and r1["CompactReport"] == "0" and r1["VarVisible"] == "0"):
        errors.append(f"YAHAB step {pos} Row1: should be hidden")
    if r2["VarTypeName"] != "String":
        errors.append(f"YAHAB step {pos} Row2: type={r2['VarTypeName']} (need String)")
    if r2["VarComparisonTypes"] != "1":
        errors.append(f"YAHAB step {pos} Row2: VarComparisonTypes={r2['VarComparisonTypes']} (need 1)")
    if r2["VarMins"] != r2["VarMaxs"]:
        errors.append(f"YAHAB step {pos} Row2: VarMins != VarMaxs ({r2['VarMins']} vs {r2['VarMaxs']})")
    if not r2["VarMins"]:
        errors.append(f"YAHAB step {pos} Row2: VarMins empty")
    if r3["VarTypeName"] != "Double":
        errors.append(f"YAHAB step {pos} Row3: type={r3['VarTypeName']} (need Double)")
ok_checks.append("YAHAB 3-row output: YahabResult/String/Double pattern correct")

# Check 5: DMM_READ outputs
dmm_pos = [r["Pos"] for r in steps if r["FunctionName"] == "DMM_READ"]
for pos in dmm_pos:
    outs = [r for r in outputs if r["StepPos"] == pos]
    if len(outs) != 1:
        errors.append(f"DMM_READ step {pos}: {len(outs)} output rows (expected 1)")
        continue
    out = outs[0]
    if out["VarTypeName"] != "Double":
        errors.append(f"DMM_READ step {pos}: type={out['VarTypeName']} (need Double)")
    if out["VarComparisonTypes"] != "1":
        errors.append(f"DMM_READ step {pos}: VarComparisonTypes={out['VarComparisonTypes']} (need 1)")
    if out["Record"] != "1" or out["CompactReport"] != "1" or out["VarVisible"] != "1":
        errors.append(f"DMM_READ step {pos}: not visible (Record/CompactReport/VarVisible must be 1)")
    if not out["VarMins"] or not out["VarMaxs"]:
        errors.append(f"DMM_READ step {pos}: VarMins/VarMaxs empty")
    if out.get("LocalVarPos", "") == "":
        errors.append(f"DMM_READ step {pos}: LocalVarPos empty (store_mes not linked)")
    if out["IsReturnValue"] != "1":
        errors.append(f"DMM_READ step {pos}: IsReturnValue={out['IsReturnValue']} (need 1)")
ok_checks.append("DMM_READ outputs: Double, criteria, visible, LocalVar linked")

# Check 6: Sub operand order (value1=MEASURED pos1, value2=OFFSET1 pos0)
sub_pos = [r["Pos"] for r in steps if r["FunctionName"] == "Sub"]
for pos in sub_pos:
    ins = [r for r in inputs if r["StepPos"] == pos]
    if len(ins) >= 2:
        v1 = ins[0].get("LocalVarPos", "")
        v2 = ins[1].get("LocalVarPos", "")
        if v1 != "1" or v2 != "0":
            errors.append(f"Sub step {pos}: operand order wrong (v1 lvpos={v1}, v2 lvpos={v2}; need 1,0=MEASURED,OFFSET1)")
ok_checks.append("Math.Sub operand order: value1=MEASURED(1), value2=OFFSET1(0)")

# Check 7: Sub output linked to RESULT-END (pos2)
for pos in sub_pos:
    outs = [r for r in outputs if r["StepPos"] == pos]
    if outs:
        if outs[0].get("LocalVarPos", "") != "2":
            errors.append(f"Sub step {pos}: output LocalVarPos={outs[0].get('LocalVarPos','')} (need 2=RESULT-END)")
ok_checks.append("Math.Sub outputs linked to RESULT-END (LocalVarPos=2)")

# Check 8: LocalVars present
lv_names = [r["Name"] for r in localvars]
for expected in ["OFFSET1", "MEASURED", "RESULT-END"]:
    if expected not in lv_names:
        errors.append(f"LocalVar {expected} missing")
ok_checks.append("LocalVars: OFFSET1, MEASURED, RESULT-END present")

# Check 9: No Hebrew anywhere
all_texts = []
for row in steps:
    all_texts += [row["StepName"], row["DiagnosticRemark"]]
for row in inputs:
    all_texts.append(row.get("VarValue", ""))
for row in outputs:
    all_texts += [row.get("DisplayName", ""), row.get("VarDescription", "")]
for t in all_texts:
    if heb.search(t):
        errors.append(f"Hebrew in text field: {repr(t[:60])}")
ok_checks.append("No Hebrew characters in any field")

# Check 10: comp_param steps have correct output (VarMins=VarMaxs=1, VarComparisonTypes=1)
cp_pos = [r["Pos"] for r in steps if r["FunctionName"] == "comp_param"]
for pos in cp_pos:
    outs = [r for r in outputs if r["StepPos"] == pos]
    if outs:
        out = outs[0]
        if out["VarMins"] != "1" or out["VarMaxs"] != "1":
            errors.append(f"comp_param step {pos}: VarMins/VarMaxs should be 1,1 (got {out['VarMins']},{out['VarMaxs']})")
        if out["VarComparisonTypes"] != "1":
            errors.append(f"comp_param step {pos}: VarComparisonTypes should be 1")
ok_checks.append("comp_param outputs: VarMins=VarMaxs=1, VarComparisonTypes=1")

# Print report
print("=== VALIDATION REPORT: test 96 (Azimuth Counter Offset) ===")
print()
if errors:
    print(f"ERRORS ({len(errors)}):")
    for e in errors:
        print(f"  ERROR: {e}")
else:
    print("ERRORS: (none)")
print()
if warnings:
    print(f"WARNINGS ({len(warnings)}):")
    for w in warnings:
        print(f"  WARNING: {w}")
else:
    print("WARNINGS: (none)")
print()
print(f"PASSED CHECKS ({len(ok_checks)}):")
for o in ok_checks:
    print(f"  OK: {o}")
print()
total = len(errors) + len(warnings)
if total == 0:
    print("STATUS: PASS - ready for DB insertion")
else:
    print(f"STATUS: {len(errors)} errors, {len(warnings)} warnings")
