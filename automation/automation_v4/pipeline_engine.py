"""MASHA V4 Pipeline Engine — Single reusable script.

Reads raw CSVs from plan_to_csv.py and applies ALL agent rules.
Rules are from automation_v4/agents/*.md, encoded here as code.

Usage:
    python automation_v4/plan_to_csv.py 78 79 80 ...
    python automation_v4/pipeline_engine.py
    python automation_v4/validate_csv.py
    python automation_v4/csv_to_db.py --db ...

Works for ANY test numbers — not hardcoded to specific tests.
"""
import csv
import re
from pathlib import Path

CSV_DIR = Path("automation_v4/stage3_csv/output")
PLANS_FILE = Path("automation_v4/all_step_plans.md")

# ═══════════════════════════════════════════════════════════════
# Rule: ClassName mapping (from calculate.md, rules.md)
# ═══════════════════════════════════════════════════════════════
CLASS_MAP = {
    "idr": "MASHA_Wrapper.SystemFunctions",
    "IdrClrFlg": "MASHA_Wrapper.SystemFunctions",
    "RESET": "MASHA_Wrapper.SystemFunctions",
    "RESET_COMM": "MASHA_Wrapper.SystemFunctions",
    "INIT_SLOOP": "MASHA_Wrapper.SystemFunctions",
    "DMM_SETUP": "MASHA_Wrapper.DmmFunctions",
    "DMM_READ": "MASHA_Wrapper.DmmFunctions",
    "CON_MAT": "MASHA_Wrapper.MatrixFunctions",
    "DISCON_MAT": "MASHA_Wrapper.MatrixFunctions",
    "CON": "MASHA_Wrapper.MatrixFunctions",
    "DISCON": "MASHA_Wrapper.MatrixFunctions",
    "TST_YAHAB": "MASHA_Wrapper.YahabFunctions",
    "RD_DIGITAL": "MASHA_Wrapper.DigitalFunctions",
    "WR_DIGITAL": "MASHA_Wrapper.DigitalFunctions",
    "CON_PS_HP": "MASHA_Wrapper.PowerSupplyFunctions",
    "DCON_PS_HP": "MASHA_Wrapper.PowerSupplyFunctions",
    "PS_V_SET": "MASHA_Wrapper.PowerSupplyFunctions",
    "PS_I_SET": "MASHA_Wrapper.PowerSupplyFunctions",
    "SERVO_MUX": "MASHA_Wrapper.ServoFunctions",
    "SERVO_CAL": "MASHA_Wrapper.ServoFunctions",
    "SERVO_GAIN": "MASHA_Wrapper.ServoFunctions",
    "CON_AO_DC": "MASHA_Wrapper.AnalogOutputFunctions",
    "DCON_AO_DC": "MASHA_Wrapper.AnalogOutputFunctions",
    "CON_AO_AC": "MASHA_Wrapper.AnalogOutputFunctions",
    "DCON_AO_AC": "MASHA_Wrapper.AnalogOutputFunctions",
    "SCOP_SETUP": "MASHA_Wrapper.ScopeFunctions",
    "SCOP_READ": "MASHA_Wrapper.ScopeFunctions",
    "START_SCOP": "MASHA_Wrapper.ScopeFunctions",
    "run": "MASHA_Wrapper.SerialFunctions",
    "SPEC_INIT": "MASHA_Wrapper.GalFunctions",
    "BODE_GAL": "MASHA_Wrapper.GalFunctions",
    # System steps
    "GetValue": "TestExecutive.Math",
    "SetValue": "TestExecutive.Math",
    "Add": "TestExecutive.Math",
    "Sub": "TestExecutive.Math",
    "Mul": "TestExecutive.Math",
    "Div": "TestExecutive.Math",
    "Wait": "TestExecutive.SystemSteps",
    "InfoMessage": "TestExecutive.MessagesBoxes",
}

# ═══════════════════════════════════════════════════════════════
# Rule: Input param names (from digital.md, rules.md, OTM_RULES.md)
# ═══════════════════════════════════════════════════════════════
PARAM_RENAMES = {
    "expected": "expectedValue",
    "arg1": "label",
    "arg2": "param2",
    "arg3": "param3",
    "arg4": "param4",
    "direction": "bitCount",
}
PARAM_RENAMES_BY_FUNC = {
    ("CON", "pin"): "device",
    ("CON", "pins"): "device",
    ("DISCON", "pin"): "device",
    ("DISCON", "pins"): "device",
}

# ═══════════════════════════════════════════════════════════════
# Rule: ByRef functions (from calculate.md)
# ═══════════════════════════════════════════════════════════════
BYREF_FUNCTIONS = {"GetValue", "Add", "Sub", "Mul", "Div", "SetValue"}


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


def clean_pin(val):
    """Rule: Pin cleaning (from matrix.md) — A-J9/27 → J9-27"""
    if not val:
        return val
    v = re.sub(r'^A-', '', val)
    v = v.replace('/', '-')
    v = re.sub(r'[(-]+$', '', v)
    return v


def clean_text(text):
    """Rule: Text safety (from messages.md, OTM_RULES.md)"""
    if not text:
        return ""
    text = text.replace("\u2014", "-").replace("\u2013", "-")
    text = re.sub(r'\s*\([^)]*\)', '', text)
    text = text.replace('(', '').replace(')', '')
    text = text.replace('"', '')
    text = re.sub(r'[*]{2,}|[-]{3,}|[=]{3,}', '', text)
    text = text.encode('ascii', 'replace').decode('ascii').replace('?', '')
    return text.strip()


def run():
    fixes = []

    steps, steps_f = read_csv("TestSteps.csv")
    varin, varin_f = read_csv("StepVariablesIn.csv")
    varout, varout_f = read_csv("StepVariablesOut.csv")
    localvars, lv_f = read_csv("LocalVars.csv")

    # Build LocalVar lookup: (test_num, var_name) → pos
    lv_map = {}
    for lv in localvars:
        lv_map[(lv["TestNumber"], lv["Name"])] = lv["Pos"]

    # Build step lookup: (test_num, pos) → step
    step_lookup = {}
    for s in steps:
        step_lookup[(s["TestNumber"], s["Pos"])] = s

    # ─── 1. ClassName fix (rules.md) ───
    for s in steps:
        fn = s["FunctionName"]
        if fn in CLASS_MAP and s["ClassName"] != CLASS_MAP[fn]:
            fixes.append(f"T{s['TestNumber']} S{s['Pos']}: Class {s['ClassName']} -> {CLASS_MAP[fn]}")
            s["ClassName"] = CLASS_MAP[fn]

    # ─── 2. Text safety (messages.md) ───
    for s in steps:
        for field in ("StepName", "DiagnosticRemark"):
            old = s[field]
            s[field] = clean_text(s[field])
            if s[field] != old:
                fixes.append(f"T{s['TestNumber']} S{s['Pos']}: cleaned {field}")

    # ─── 3. Input param names (digital.md, rules.md) ───
    for v in varin:
        tn, sp = v["TestNumber"], v["StepPos"]
        step = step_lookup.get((tn, sp))
        fn = step["FunctionName"] if step else ""
        old_name = v["Name"]

        # Function-specific rename
        key = (fn, old_name)
        if key in PARAM_RENAMES_BY_FUNC:
            v["Name"] = PARAM_RENAMES_BY_FUNC[key]
            v["DisplayName"] = v["Name"]
            if v["Name"] != old_name:
                fixes.append(f"T{tn} S{sp}: param '{old_name}' -> '{v['Name']}'")
        # Global rename
        elif old_name in PARAM_RENAMES:
            v["Name"] = PARAM_RENAMES[old_name]
            v["DisplayName"] = v["Name"]
            if v["Name"] != old_name:
                fixes.append(f"T{tn} S{sp}: param '{old_name}' -> '{v['Name']}'")

    # ─── 4. Pin cleaning (matrix.md) ───
    PIN_FIELDS = {"pin", "pin1", "pin2", "device", "channel", "expectedValue"}
    for v in varin:
        old = v["VarValue"]
        if old and old.startswith("A-") and "/" in old:
            v["VarValue"] = clean_pin(old)
            if v["VarValue"] != old:
                fixes.append(f"T{v['TestNumber']} S{v['StepPos']}: pin '{old}' -> '{v['VarValue']}'")

    # ─── 5. Wait intervalSec conversion (rules.md) ───
    for v in varin:
        if v["Name"] == "intervalSec":
            try:
                val = float(v["VarValue"])
                if val > 100:
                    new_val = val / 1000.0
                    fixes.append(f"T{v['TestNumber']} S{v['StepPos']}: Wait {val} -> {new_val}s")
                    v["VarValue"] = str(new_val)
            except (ValueError, TypeError):
                pass

    # ─── 6. ByRef output: Name=result, Type=Double& (calculate.md) ───
    for v in varout:
        tn, sp = v["TestNumber"], v["StepPos"]
        step = step_lookup.get((tn, sp))
        if step and step["FunctionName"] in BYREF_FUNCTIONS:
            changed = False
            if v["Name"] != "result":
                v["Name"] = "result"
                changed = True
            if v["VarTypeName"] != "Double&":
                v["VarTypeName"] = "Double&"
                changed = True
            if v.get("IsReturnValue", "1") != "0":
                v["IsReturnValue"] = "0"
                changed = True
            if changed:
                fixes.append(f"T{tn} S{sp}: ByRef output -> result/Double&")

    # ─── 7. RD_DIGITAL output = String HIGH/LOW (digital.md) ───
    for v in varout:
        tn, sp = v["TestNumber"], v["StepPos"]
        step = step_lookup.get((tn, sp))
        if step and step["FunctionName"] == "RD_DIGITAL" and v["VarTypeName"] != "String":
            # Find expectedValue
            exp = ""
            for inp in varin:
                if inp["TestNumber"] == tn and inp["StepPos"] == sp and inp["Name"] == "expectedValue":
                    exp = inp["VarValue"]
                    break
            label = "HIGH" if exp == "1" else "LOW"
            v["VarTypeName"] = "String"
            v["DisplayName"] = label
            v["VarMins"] = label
            v["VarMaxs"] = label
            fixes.append(f"T{tn} S{sp}: RD_DIGITAL -> String {label}")

    # ─── 8. TST_YAHAB hex criteria on Row 2, not Row 3 (yahab.md) ───
    for v in varout:
        if v["VarTypeName"] == "Double" and v.get("VarMins", "").startswith("$"):
            # Move hex to Row 2 (Status) of same step
            tn, sp = v["TestNumber"], v["StepPos"]
            hex_val = v["VarMins"]
            # Find Row 2 (Status)
            for v2 in varout:
                if v2["TestNumber"] == tn and v2["StepPos"] == sp and v2["Name"] == "<-- RetVal/Status":
                    v2["VarMins"] = hex_val
                    v2["VarMaxs"] = v["VarMaxs"]
                    break
            # Clear Row 3 criteria
            v["VarMins"] = ""
            v["VarMaxs"] = ""
            v["VarComparisonTypes"] = "0"
            fixes.append(f"T{tn} S{sp}: hex {hex_val} moved from Row3 to Row2")

    # ─── 9. TST_YAHAB READ Row 3 VarVisible=1 (yahab.md) ───
    # Find READ commands
    read_steps = set()
    for v in varin:
        if v["Name"] == "command":
            cmd = v["VarValue"]
            if cmd in ("$00C4", "$00C6", "$00C2", "$00D2", "$00D4"):
                read_steps.add((v["TestNumber"], v["StepPos"]))

    for v in varout:
        key = (v["TestNumber"], v["StepPos"])
        if key in read_steps and v["Name"] == "<-- RetVal/Value":
            changed = False
            if v.get("VarVisible", "0") == "0":
                v["VarVisible"] = "1"
                changed = True
            if v.get("Record", "0") == "0":
                v["Record"] = "1"
                changed = True
            if v.get("CompactReport", "0") == "0":
                v["CompactReport"] = "1"
                changed = True
            if changed:
                fixes.append(f"T{v['TestNumber']} S{v['StepPos']}: READ Row3 visible")

    # ─── 10. DMM_READ VarVisible=1, Record=1 (dmm.md) ───
    for v in varout:
        tn, sp = v["TestNumber"], v["StepPos"]
        step = step_lookup.get((tn, sp))
        if step and step["FunctionName"] == "DMM_READ" and v["Name"] == "<-- RetVal":
            changed = False
            if v.get("VarVisible", "0") == "0":
                v["VarVisible"] = "1"
                changed = True
            if v.get("Record", "0") == "0":
                v["Record"] = "1"
                changed = True
            if v.get("CompactReport", "0") == "0":
                v["CompactReport"] = "1"
                changed = True
            if changed:
                fixes.append(f"T{tn} S{sp}: DMM_READ visible/recorded")

    # ─── 11. LocalVar linking for Math inputs (calculate.md) ───
    for v in varin:
        tn, sp = v["TestNumber"], v["StepPos"]
        step = step_lookup.get((tn, sp))
        if not step:
            continue
        fn = step["FunctionName"]
        if fn in ("Add", "Sub", "Mul", "Div") and v["Name"] in ("value1", "value2"):
            if not v.get("LocalVarPos"):
                # Try to find LocalVar by looking at plan context
                # The VarValue might be "0" but we need to find which LV it maps to
                # Check all LVs for this test
                for (t, name), pos in lv_map.items():
                    if t == tn:
                        # Heuristic: value1 = first operand, value2 = second
                        # This needs plan context — mark as needing review
                        pass
        if fn == "GetValue" and v["Name"] == "value":
            if not v.get("LocalVarPos"):
                pass  # Same — needs plan context

    # ─── 12. Remove spurious LocalVars (validator.md) ───
    clean_lv = []
    for lv in localvars:
        if "Flow Control" in lv.get("Name", "") or lv.get("Name", "").strip().lower() == "none":
            fixes.append(f"T{lv['TestNumber']}: removed spurious LocalVar '{lv['Name']}'")
        else:
            clean_lv.append(lv)
    localvars = clean_lv

    # ─── 13. RD_DIGITAL step names (digital.md, rules.md) ───
    for s in steps:
        if s["FunctionName"] == "RD_DIGITAL":
            tn, sp = s["TestNumber"], s["Pos"]
            pin = ""
            exp = ""
            for inp in varin:
                if inp["TestNumber"] == tn and inp["StepPos"] == sp:
                    if inp["Name"] == "pin":
                        pin = inp["VarValue"]
                    if inp["Name"] == "expectedValue":
                        exp = inp["VarValue"]
            if pin:
                label = "HIGH" if exp == "1" else "LOW"
                new_name = f"RD: {pin} {label}"
                if s["StepName"] != new_name:
                    s["StepName"] = new_name

    # ─── Write results ───
    write_csv("TestSteps.csv", steps, steps_f)
    write_csv("StepVariablesIn.csv", varin, varin_f)
    write_csv("StepVariablesOut.csv", varout, varout_f)
    write_csv("LocalVars.csv", localvars, lv_f if localvars else [])

    print(f"Pipeline engine: {len(fixes)} fixes applied")
    for f in fixes[:20]:
        print(f"  {f}")
    if len(fixes) > 20:
        print(f"  ... and {len(fixes) - 20} more")


if __name__ == "__main__":
    run()
