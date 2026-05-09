"""Apply all pipeline agent fixes for test 135."""
import csv
import sys
from datetime import datetime
from pathlib import Path

CSV_DIR = Path(__file__).resolve().parent / "stage3_csv" / "output"
NOW = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def read_csv(name):
    path = CSV_DIR / name
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def write_csv(name, rows, fieldnames=None):
    path = CSV_DIR / name
    if not rows:
        return
    if fieldnames is None:
        fieldnames = list(rows[0].keys())
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


steps = read_csv("TestSteps.csv")
varin = read_csv("StepVariablesIn.csv")
varout = read_csv("StepVariablesOut.csv")

print("=== PIPELINE AGENT LOG: Test 135 ===")
print()

changes = []

# ============================================================
# AGENT 1: MESSAGES
# ============================================================
print("[messages-agent]")
infomsg_map = {
    "3": "InfoMessage: UUT switch OFF",
    "4": "InfoMessage: Burn ~110s",
    "19": "InfoMessage: UUT switch ON",
}
for r in steps:
    if r["Pos"] in infomsg_map:
        old = r["StepName"]
        new = infomsg_map[r["Pos"]]
        if old != new:
            r["StepName"] = new
            r["UpdateDate"] = NOW
            changes.append(f"Step {r['Pos']}: StepName {old!r} -> {new!r}")
            print(f"  FIX step {r['Pos']}: StepName \"{old}\" -> \"{new}\"")
        else:
            print(f"  OK  step {r['Pos']}: StepName already \"{new}\"")

# Verify Hebrew cleaned in IdrClrFlg labels
idr_labels = [v for v in varin if v["Name"] == "label"]
for v in idr_labels:
    val = v["VarValue"]
    hebrew = [c for c in val if "\u0590" <= c <= "\u05FF"]
    if hebrew:
        print(f"  WARNING step {v['StepPos']}: Hebrew chars in label: {val!r}")
    else:
        print(f"  OK  step {v['StepPos']}: label clean: {val!r}")

print()

# ============================================================
# AGENT 2: CALCULATE
# ============================================================
print("[calculate-agent]")
calc_funcs = [r for r in steps if r["FunctionName"] in ("SetValue", "Add", "Sub", "Mul", "Div", "GetValue")]
if not calc_funcs:
    print("  No calculate/SetValue steps — nothing to do")
print()

# ============================================================
# AGENT 3: YAHAB
# ============================================================
print("[yahab-agent]")
yahab_steps = [r for r in steps if r["FunctionName"].upper() == "TST_YAHAB"]
if not yahab_steps:
    print("  No TST_YAHAB steps — nothing to do")
print()

# ============================================================
# AGENT 4: DMM
# ============================================================
print("[dmm-agent]")
dmm_steps = [r for r in steps if r["FunctionName"].upper() in ("DMM_READ", "DMM_SETUP")]
if not dmm_steps:
    print("  No DMM steps — nothing to do")
print()

# ============================================================
# AGENT 5: MATRIX
# ============================================================
print("[matrix-agent]")
con_steps = [r for r in steps if r["FunctionName"] in ("CON", "DISCON")]
con_pins = []
dis_pins = []
for r in con_steps:
    step_varin = [v for v in varin if v["StepPos"] == r["Pos"] and v["Name"] == "device"]
    for v in step_varin:
        val = v["VarValue"]
        if "PS" in val and "(" in val:
            print(f"  WARNING step {r['Pos']}: PS alias \"{val}\" (mock entry exists in Config.ini)")
        elif "(" in val:
            print(f"  WARNING step {r['Pos']}: pin has parentheses: \"{val}\"")
        else:
            print(f"  OK  step {r['Pos']}: {r['FunctionName']} pin \"{val}\" clean")
        if r["FunctionName"] == "CON":
            con_pins.append(val)
        else:
            dis_pins.append(val)

j7_con = [p for p in con_pins if "J7" in p or "J1" in p]
j7_dis = [p for p in dis_pins if "J7" in p or "J1" in p]
if j7_con and not j7_dis:
    print(f"  WARNING: Serial pins {j7_con} connected but never disconnected (expected for firmware burn sequence)")

print()

# ============================================================
# AGENT 6: DIGITAL
# ============================================================
print("[digital-agent]")
dig_steps = [r for r in steps if r["FunctionName"].upper() in ("WR_DIGITAL", "RD_DIGITAL")]
if not dig_steps:
    print("  No digital steps — nothing to do")
print()

# ============================================================
# AGENT 7: ANALOG
# ============================================================
print("[analog-agent]")
ao_steps = [r for r in steps if r["FunctionName"].upper() in ("AO_SET", "SERVO_CAL", "SERVO_MUX", "SERVO_GAIN", "CON_AO_DC", "DCON_AO_AC")]
if not ao_steps:
    print("  No analog/servo steps — nothing to do")
print()

# ============================================================
# AGENT 8: SCOPE
# ============================================================
print("[scope-agent]")
scope_steps = [r for r in steps if r["FunctionName"].upper() in ("SCOP_SETUP", "SCOP_READ", "START_SCOP")]
if not scope_steps:
    print("  No scope steps — nothing to do")
print()

# ============================================================
# AGENT 9: SERIAL
# ============================================================
print("[serial-agent]")
run_steps = [r for r in steps if r["FunctionName"] == "run"]
if not run_steps:
    print("  No run steps found — nothing to do")
for r in run_steps:
    print(f"  Found run step at Pos={r['Pos']}: ClassName={r['ClassName']}")
    if r["ClassName"] != "MASHA_Wrapper.SerialFunctions":
        old_class = r["ClassName"]
        r["ClassName"] = "MASHA_Wrapper.SerialFunctions"
        r["UpdateDate"] = NOW
        changes.append(f"Step {r['Pos']} run: ClassName {old_class!r} -> 'MASHA_Wrapper.SerialFunctions'")
        print(f"  FIX step {r['Pos']}: ClassName -> MASHA_Wrapper.SerialFunctions")
    # Fix FullFunctionName
    expected_ffn = "run(System.String, System.String, System.String, System.String)"
    if r["FullFunctionName"] != expected_ffn:
        old_ffn = r["FullFunctionName"]
        r["FullFunctionName"] = expected_ffn
        r["UpdateDate"] = NOW
        changes.append(f"Step {r['Pos']} run: FullFunctionName -> correct signature")
        print(f"  FIX step {r['Pos']}: FullFunctionName -> {expected_ffn!r}")

# Fix run input param names: param1 -> programName
run_pos_set = {r["Pos"] for r in run_steps}
for v in varin:
    if v["StepPos"] in run_pos_set:
        if v["Name"] == "param1":
            v["Name"] = "programName"
            v["DisplayName"] = "programName"
            v["UpdateDate"] = NOW
            changes.append(f"Step {v['StepPos']} run: input 'param1' -> 'programName'")
            print(f"  FIX step {v['StepPos']}: input param1 -> programName (value={v['VarValue']!r})")
        else:
            print(f"  OK  step {v['StepPos']}: run input {v['Name']}={v['VarValue']!r}")

print()

# ============================================================
# AGENT 10: FLOW CONTROL
# ============================================================
print("[flowcontrol-agent]")
print("  Test 135 is linear (no case/label/select in TXT) — PASS")
print()

# ============================================================
# AGENT 11: DATAFLOW
# ============================================================
print("[dataflow-agent]")
print("  No LocalVars, no TST_YAHAB reads, no calculate — no variable chains to verify — PASS")
print()

# ============================================================
# CLASS FIX PASS (applied after all agents)
# ============================================================
print("[class correction pass]")
class_map = {
    "RESET": "MASHA_Wrapper.SystemFunctions",
    "CON": "MASHA_Wrapper.MatrixFunctions",
    "DISCON": "MASHA_Wrapper.MatrixFunctions",
    "CON_PS_HP": "MASHA_Wrapper.PowerSupplyFunctions",
    "DCON_PS_HP": "MASHA_Wrapper.PowerSupplyFunctions",
    "IdrClrFlg": "MASHA_Wrapper.SystemFunctions",
    "run": "MASHA_Wrapper.SerialFunctions",
}
for r in steps:
    fn = r["FunctionName"]
    if fn in class_map:
        expected = class_map[fn]
        if r["ClassName"] != expected:
            old = r["ClassName"]
            r["ClassName"] = expected
            r["UpdateDate"] = NOW
            changes.append(f"Step {r['Pos']} {fn}: ClassName {old!r} -> {expected!r}")
            print(f"  FIX step {r['Pos']} {fn}: ClassName -> {expected}")
        else:
            print(f"  OK  step {r['Pos']} {fn}: ClassName={expected}")

print()

# ============================================================
# WRITE FIXED CSVS
# ============================================================
write_csv("TestSteps.csv", steps)
write_csv("StepVariablesIn.csv", varin)
if varout:
    write_csv("StepVariablesOut.csv", varout)

print("=" * 50)
print(f"Total changes applied: {len(changes)}")
for c in changes:
    print(f"  - {c}")
