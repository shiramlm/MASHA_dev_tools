"""Apply agent rules to fix raw CSVs from plan_to_csv.py.

Reads agent rules from automation_v4/agents/*.md and applies fixes.
This replaces ad-hoc fixing — every fix is traceable to an agent rule.
"""
import csv
import re
from pathlib import Path

CSV_DIR = Path("automation_v4/stage3_csv/output")

def read_csv(name):
    path = CSV_DIR / name
    with open(path, "r", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    return rows, list(rows[0].keys()) if rows else []

def write_csv(name, rows, fields):
    path = CSV_DIR / name
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

fixes = []

# ─── Load CSVs ───
steps, steps_f = read_csv("TestSteps.csv")
varin, varin_f = read_csv("StepVariablesIn.csv")
varout, varout_f = read_csv("StepVariablesOut.csv")
localvars, lv_f = read_csv("LocalVars.csv")

# ─── Fix 1 (calculate.md): GetValue class = TestExecutive.Math ───
for s in steps:
    if s["FunctionName"] == "GetValue" and s["ClassName"] != "TestExecutive.Math":
        fixes.append(f"Test {s['TestNumber']} step {s['Pos']}: GetValue class {s['ClassName']} -> TestExecutive.Math")
        s["ClassName"] = "TestExecutive.Math"
        s["FullFunctionName"] = "GetValue(Double ByRef)"

# ─── Fix 2 (calculate.md): Add/Sub class = TestExecutive.Math ───
for s in steps:
    if s["FunctionName"] in ("Add", "Sub", "Mul", "Div") and s["ClassName"] != "TestExecutive.Math":
        fixes.append(f"Test {s['TestNumber']} step {s['Pos']}: {s['FunctionName']} class -> TestExecutive.Math")
        s["ClassName"] = "TestExecutive.Math"

# ─── Fix 3 (calculate.md): SetValue class = TestExecutive.Math ───
for s in steps:
    if s["FunctionName"] == "SetValue" and s["ClassName"] != "TestExecutive.Math":
        fixes.append(f"Test {s['TestNumber']} step {s['Pos']}: SetValue class -> TestExecutive.Math")
        s["ClassName"] = "TestExecutive.Math"

# ─── Fix 4 (rules.md): ClassName must be correct per function ───
CLASS_MAP = {
    "idr": "MASHA_Wrapper.SystemFunctions",
    "IdrClrFlg": "MASHA_Wrapper.SystemFunctions",
    "RESET": "MASHA_Wrapper.SystemFunctions",
    "RESET_COMM": "MASHA_Wrapper.SystemFunctions",
    "DMM_SETUP": "MASHA_Wrapper.DmmFunctions",
    "DMM_READ": "MASHA_Wrapper.DmmFunctions",
    "CON_MAT": "MASHA_Wrapper.MatrixFunctions",
    "DISCON_MAT": "MASHA_Wrapper.MatrixFunctions",
    "CON": "MASHA_Wrapper.MatrixFunctions",
    "DISCON": "MASHA_Wrapper.MatrixFunctions",
    "TST_YAHAB": "MASHA_Wrapper.YahabFunctions",
    "RD_DIGITAL": "MASHA_Wrapper.DigitalFunctions",
    "WR_DIGITAL": "MASHA_Wrapper.DigitalFunctions",
}
for s in steps:
    fn = s["FunctionName"]
    if fn in CLASS_MAP and s["ClassName"] != CLASS_MAP[fn]:
        fixes.append(f"Test {s['TestNumber']} step {s['Pos']}: {fn} class {s['ClassName']} -> {CLASS_MAP[fn]}")
        s["ClassName"] = CLASS_MAP[fn]

# ─── Fix 4a: Clean ALL pin values (A-Jx/xx → Jx-xx) ───
import re as _re
def _clean_pin(val):
    if not val: return val
    v = _re.sub(r'^A-', '', val)
    v = v.replace('/', '-')
    v = _re.sub(r'[(-]+$', '', v)
    return v

for v in varin:
    old = v["VarValue"]
    if old and old.startswith("A-") and "/" in old:
        new = _clean_pin(old)
        fixes.append(f"Test {v['TestNumber']} step {v['StepPos']}: pin '{old}' -> '{new}'")
        v["VarValue"] = new

# ─── Fix 5a: CON/DISCON input name pin -> device (function-specific) ───
for v in varin:
    if v["Name"] in ("pin", "pins"):
        for s in steps:
            if s["TestNumber"] == v["TestNumber"] and s["Pos"] == v["StepPos"] and s["FunctionName"] in ("CON", "DISCON"):
                fixes.append(f"Test {v['TestNumber']} step {v['StepPos']}: CON/DISCON input 'pin' -> 'device'")
                v["Name"] = "device"
                v["DisplayName"] = "device"
                break

# ─── Fix 5b (digital.md): RD_DIGITAL input name expected -> expectedValue ───
for v in varin:
    if v["Name"] == "expected":
        # Find the step to verify it's RD_DIGITAL
        for s in steps:
            if s["TestNumber"] == v["TestNumber"] and s["Pos"] == v["StepPos"] and s["FunctionName"] == "RD_DIGITAL":
                fixes.append(f"Test {v['TestNumber']} step {v['StepPos']}: input 'expected' -> 'expectedValue'")
                v["Name"] = "expectedValue"
                v["DisplayName"] = "expectedValue"
                break

# ─── Fix 6 (digital.md): RD_DIGITAL output = String HIGH/LOW ───
for v in varout:
    # Find step
    for s in steps:
        if s["TestNumber"] == v["TestNumber"] and s["Pos"] == v["StepPos"] and s["FunctionName"] == "RD_DIGITAL":
            if v["VarTypeName"] != "String":
                # Find expected value from inputs
                exp_val = ""
                for inp in varin:
                    if inp["TestNumber"] == v["TestNumber"] and inp["StepPos"] == v["StepPos"] and inp["Name"] == "expectedValue":
                        exp_val = inp["VarValue"]
                        break
                label = "HIGH" if exp_val == "1" else "LOW"
                fixes.append(f"Test {v['TestNumber']} step {v['StepPos']}: RD_DIGITAL output Double -> String {label}")
                v["VarTypeName"] = "String"
                v["DisplayName"] = label
                v["VarMins"] = label
                v["VarMaxs"] = label
            break

# ─── Fix 7 (rules.md): Clean StepName and DiagnosticRemark ───
def clean_text(text):
    if not text:
        return ""
    text = text.replace("\u2014", "-").replace("\u2013", "-")
    text = re.sub(r'\s*\([^)]*\)', '', text)
    text = text.replace('(', '').replace(')', '')
    text = text.replace('"', '')
    text = re.sub(r'[*]{2,}|[-]{3,}|[=]{3,}', '', text)
    text = text.encode('ascii', 'replace').decode('ascii').replace('?', '')
    return text.strip()

for s in steps:
    old_name = s["StepName"]
    old_remark = s["DiagnosticRemark"]
    s["StepName"] = clean_text(s["StepName"])
    s["DiagnosticRemark"] = clean_text(s["DiagnosticRemark"])
    if s["StepName"] != old_name:
        fixes.append(f"Test {s['TestNumber']} step {s['Pos']}: cleaned StepName")
    if s["DiagnosticRemark"] != old_remark:
        fixes.append(f"Test {s['TestNumber']} step {s['Pos']}: cleaned DiagnosticRemark")

# ─── Fix 8: Remove spurious LocalVars (parser artifact) ───
clean_lv = []
for lv in localvars:
    if "Flow Control" in lv.get("Name", "") or "none" == lv.get("Name", "").strip().lower():
        fixes.append(f"Test {lv['TestNumber']}: removed spurious LocalVar '{lv['Name']}'")
    else:
        clean_lv.append(lv)
localvars = clean_lv

# ─── Fix 9a: Wait intervalSec must be in seconds (plan P1 may be ms) ───
for v in varin:
    if v["Name"] == "intervalSec":
        val = float(v["VarValue"])
        # If value > 100, it's likely milliseconds — convert to seconds
        # (longest real wait is 25s; anything > 100 is clearly ms)
        if val > 100:
            new_val = val / 1000.0
            fixes.append(f"Test {v['TestNumber']} step {v['StepPos']}: Wait intervalSec {val} -> {new_val}s (was ms)")
            v["VarValue"] = str(new_val)

# ─── Fix 9b (calculate.md): GetValue/Add/Sub output Name="result", Type="Double&" ───
for v in varout:
    for s in steps:
        if s["TestNumber"] == v["TestNumber"] and s["Pos"] == v["StepPos"]:
            fn = s["FunctionName"]
            if fn in ("GetValue", "Add", "Sub", "Mul", "Div"):
                if v["Name"] != "result" or v["VarTypeName"] != "Double&":
                    fixes.append(f"Test {v['TestNumber']} step {v['StepPos']}: {fn} output Name->result, Type->Double&, IsRet->0")
                    v["Name"] = "result"
                    v["VarTypeName"] = "Double&"
                    v["IsReturnValue"] = "0"
            break

# ─── Fix 10 (rules.md): Step names per function type ───
for s in steps:
    fn = s["FunctionName"]
    pos = s["Pos"]
    tn = s["TestNumber"]

    if fn == "RD_DIGITAL":
        # Find pin and expected value
        pin = ""
        exp = ""
        for inp in varin:
            if inp["TestNumber"] == tn and inp["StepPos"] == pos:
                if inp["Name"] == "pin": pin = inp["VarValue"]
                if inp["Name"] == "expectedValue": exp = inp["VarValue"]
        label = "HIGH" if exp == "1" else "LOW"
        new_name = f"RD: {pin} {label}"
        if s["StepName"] != new_name:
            fixes.append(f"Test {tn} step {pos}: StepName -> '{new_name}'")
            s["StepName"] = new_name

    elif fn == "TST_YAHAB":
        # Find command and address
        cmd = ""
        addr = ""
        for inp in varin:
            if inp["TestNumber"] == tn and inp["StepPos"] == pos:
                if inp["Name"] == "command": cmd = inp["VarValue"]
                if inp["Name"] == "address": addr = inp["VarValue"]
        is_read = cmd in ("$00C4", "$00C6", "$00C2", "$00D2", "$00D4")
        rw = "Read" if is_read else "Write"
        remark = s["DiagnosticRemark"]
        new_name = f"YAHAB {rw} {addr}"
        if remark and remark not in (rw.upper(), "READ", "WRITE"):
            new_name = f"YAHAB {rw} {addr}: {remark}"
        if s["StepName"] != new_name:
            s["StepName"] = new_name

# ─── Write fixed CSVs ───
write_csv("TestSteps.csv", steps, steps_f)
write_csv("StepVariablesIn.csv", varin, varin_f)
write_csv("StepVariablesOut.csv", varout, varout_f)
write_csv("LocalVars.csv", localvars, lv_f if localvars else [])

print(f"Applied {len(fixes)} fixes:")
for f in fixes:
    print(f"  {f}")
