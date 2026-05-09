"""
V4 Pipeline — Agent Runner for Test 126.
Runs all 12 agents in sequence on the CSVs in automation_v4/stage3_csv/output/126/
Applies fixes and writes back corrected CSVs.
"""

import csv
import os
from datetime import datetime

BASE = os.path.join(os.path.dirname(__file__), "stage3_csv", "output", "126")
TS = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# ─── CSV helpers ──────────────────────────────────────────────────────────────

def read_csv(name):
    path = os.path.join(BASE, name)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

def write_csv(name, rows, fieldnames=None):
    path = os.path.join(BASE, name)
    if fieldnames is None and rows:
        fieldnames = list(rows[0].keys())
    elif fieldnames is None:
        fieldnames = []
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        if rows:
            w.writerows(rows)

VARS_OUT_FIELDS = [
    "TestNumber", "StepPos", "OutputPos", "Name", "DisplayName",
    "VarTypeName", "VarValue", "VarMins", "VarMaxs",
    "VarComparisonTypes", "VarUnit", "VarPrecision",
    "Record", "CompactReport", "VarVisible", "StatusReport",
    "MinPhrase", "MaxPhrase",
    "MinPhraseCompilationFileName", "MaxPhraseCompilationFileName",
    "VarMinsCriteriaVars", "VarMaxsCriteriaVars",
    "VariableBase", "IsReturnValue", "RecordOnFailure",
    "ArgOutVarId", "LoopCondition", "VarDescription",
    "GlobalVarId", "LocalVarId", "LocalVarPos",
    "AddCaption2Report", "UpdateDate",
]

# ─── Agent log ────────────────────────────────────────────────────────────────

agent_tags = {}

def tag(agent, status, changes, details):
    agent_tags[agent] = {"status": status, "changes": changes, "details": details}
    print(f"\n[{agent.upper()}] {status} — {changes} change(s)")
    for d in details:
        print(f"  {d}")


# ─── AGENT 1: MESSAGES ────────────────────────────────────────────────────────

def agent_messages():
    steps = read_csv("TestSteps.csv")
    vars_in = read_csv("StepVariablesIn.csv")
    changes = []

    # TXT remark context (from 126.txt analysis):
    # Lines before step 2 (RD_DIGITAL): remark "---" (separator only → empty after clean)
    # Lines before step 3 (TST_YAHAB): remark "---" (separator)
    # Lines before step 5 (RD_DIGITAL): no remark between step 3 and 5
    # Lines before step 6 (TST_YAHAB): remark "---" (separator)
    # Lines before step 8 (RD_DIGITAL): remark "------" + Hebrew "RESET test"
    # Lines before step 9 (TST_YAHAB): remark "RESET test" (already set)
    # Lines before step 10 (TST_YAHAB): remark "Sent RESET via Port 1980..." (already set)
    # Lines before step 12 (TST_YAHAB): remark "+++" (separator only)
    # Lines before step 14 (RD_DIGITAL): remark "+++" (separator only)

    # Build remark context from TXT (post-cleaning):
    # step 1 (idr): no remark before it (separator *** only → empty)
    # step 2 (RD_DIGITAL pos=2): preceding remark is separator → empty
    # step 3 (TST_YAHAB pos=3): preceding remark is separator → empty
    # step 5 (RD_DIGITAL pos=5): inherited → empty
    # step 6 (TST_YAHAB pos=6): preceding remark is separator → empty
    # step 8 (RD_DIGITAL pos=8): separator + Hebrew "RESET test" → "RESET test"
    # step 9 (TST_YAHAB pos=9): remark "RESET test" → already set correctly
    # step 10 (TST_YAHAB pos=10): remark "Sent RESET via Port 1980 of the card I/O_INT" → already set
    # step 12 (TST_YAHAB pos=12): remark "++" (separator) → inherits previous = "Sent RESET via Port 1980 of the card I/O_INT"
    # step 14 (RD_DIGITAL pos=14): remark "++" (separator) → inherits = "Sent RESET via Port 1980 of the card I/O_INT"

    # Per TXT reading: after the RESET operations, the separators "+++" separate sections
    # but the last meaningful remark before step 12 was "Sent RESET via Port 1980 of the card I/O_INT"
    # Since separators strip to empty, the inherited remark carries forward.

    step_remarks = {
        "1":  ("", False),   # idr - no remark
        "2":  ("", False),   # RD_DIGITAL - separator only
        "3":  ("", False),   # TST_YAHAB - separator only
        "5":  ("", False),   # RD_DIGITAL - no new remark
        "6":  ("", False),   # TST_YAHAB - separator only
        "8":  ("RESET test", True),  # from Hebrew "בדיקת RESET" → "RESET test"
        "9":  ("RESET test", True),  # already set in CSV
        "10": ("Sent RESET via Port 1980 of the card I/O_INT", True),  # already set
        "11": ("", False),   # Wait
        "12": ("Sent RESET via Port 1980 of the card I/O_INT", True),  # inherited from step 10
        "13": ("", False),   # Wait
        "14": ("Sent RESET via Port 1980 of the card I/O_INT", True),  # inherited
        "15": ("Standard result display", True),  # already set
    }

    # Fix idr input: "A: Init" is already clean. Verify.
    for v in vars_in:
        if v["StepPos"] == "1" and v["Name"] == "label":
            if "א" in v["VarValue"] or "ת" in v["VarValue"]:
                v["VarValue"] = "A: Init"
                changes.append("Step 1: cleaned Hebrew in idr label")

    # Apply DiagnosticRemarks
    for step in steps:
        pos = step["Pos"]
        if pos in step_remarks:
            remark, active = step_remarks[pos]
            # Only update if current value differs or active flag differs
            current_remark = step.get("DiagnosticRemark", "")
            current_active = step.get("DiagnosticRemarkActive", "False")
            want_active = "True" if active else "False"
            if current_remark != remark or current_active != want_active:
                # Only set non-empty remarks (don't override existing correct ones)
                if remark and step["FunctionName"] not in ("Wait",):
                    step["DiagnosticRemark"] = remark
                    step["DiagnosticRemarkActive"] = "True"
                    changes.append(f"Step {pos}: set DiagnosticRemark = '{remark}'")

    write_csv("TestSteps.csv", steps)
    write_csv("StepVariablesIn.csv", vars_in)

    details = changes if changes else ["No Hebrew found — all fields already clean"]
    tag("messages", "DONE", len(changes), details)


# ─── AGENT 2: CALCULATE ───────────────────────────────────────────────────────

def agent_calculate():
    steps = read_csv("TestSteps.csv")
    changes = []

    # Test 126 has no set/calculate/tst steps.
    # Step 15 (call UNCOND → InfoMessage) is correct — call with 0 stays InfoMessage.
    # No SetValue, no Math.Add/Sub, no GetValue steps.

    # Verify step 15 is InfoMessage (call UNCOND 0 = standard results display)
    for step in steps:
        if step["Pos"] == "15":
            if step["FunctionName"] != "InfoMessage":
                changes.append(f"Step 15: expected InfoMessage, got {step['FunctionName']}")
            else:
                pass  # correct

    tag("calculate", "DONE", len(changes),
        changes if changes else ["No set/calculate/tst steps — test is purely sequential. Step 15 (call UNCOND) correctly mapped to InfoMessage."])


# ─── AGENT 3: YAHAB ───────────────────────────────────────────────────────────

def agent_yahab():
    steps = read_csv("TestSteps.csv")
    vars_out = read_csv("StepVariablesOut.csv")
    changes = []

    # TST_YAHAB steps in test 126:
    # Step 3: $00C5, $007E, $0001, -, OK  (WRITE)
    # Step 6: $00C5, $007E, $0000, -, OK  (WRITE)
    # Step 9: $00C5, $007E, $0001, -, OK  (WRITE)
    # Step 10: $00D5, $1980, $0100, -, OK  (WRITE)
    # Step 12: $00D5, $1980, 0, -, OK      (WRITE)

    # All are WRITE commands ($00C5, $00D5) → Row 3 is hidden

    def make_yahab_outputs(test_num, step_pos, expected_status, is_write):
        """Create 3 output rows for a TST_YAHAB step."""
        rows = []

        # Row 1 — YahabResult parent (always hidden)
        rows.append({
            "TestNumber": test_num,
            "StepPos": str(step_pos),
            "OutputPos": "0",
            "Name": "<-- RetVal",
            "DisplayName": "<-- RetVal",
            "VarTypeName": "YahabResult",
            "VarValue": "",
            "VarMins": "",
            "VarMaxs": "",
            "VarComparisonTypes": "0",
            "VarUnit": "0",
            "VarPrecision": "2",
            "Record": "0",
            "CompactReport": "0",
            "VarVisible": "0",
            "StatusReport": "0",
            "MinPhrase": "NA",
            "MaxPhrase": "NA",
            "MinPhraseCompilationFileName": "NA",
            "MaxPhraseCompilationFileName": "NA",
            "VarMinsCriteriaVars": "0",
            "VarMaxsCriteriaVars": "0",
            "VariableBase": "10",
            "IsReturnValue": "1",
            "RecordOnFailure": "0",
            "ArgOutVarId": "0",
            "LoopCondition": "0",
            "VarDescription": "",
            "GlobalVarId": "",
            "LocalVarId": "",
            "LocalVarPos": "",
            "AddCaption2Report": "0",
            "UpdateDate": TS,
        })

        # Row 2 — Status (String, criteria here)
        rows.append({
            "TestNumber": test_num,
            "StepPos": str(step_pos),
            "OutputPos": "1",
            "Name": "<-- RetVal/Status",
            "DisplayName": "<-- RetVal/Status",
            "VarTypeName": "String",
            "VarValue": "",
            "VarMins": expected_status,
            "VarMaxs": expected_status,
            "VarComparisonTypes": "1",
            "VarUnit": "0",
            "VarPrecision": "2",
            "Record": "1",
            "CompactReport": "1",
            "VarVisible": "1",
            "StatusReport": "0",
            "MinPhrase": "NA",
            "MaxPhrase": "NA",
            "MinPhraseCompilationFileName": "NA",
            "MaxPhraseCompilationFileName": "NA",
            "VarMinsCriteriaVars": "0",
            "VarMaxsCriteriaVars": "0",
            "VariableBase": "10",
            "IsReturnValue": "0",
            "RecordOnFailure": "0",
            "ArgOutVarId": "0",
            "LoopCondition": "0",
            "VarDescription": "",
            "GlobalVarId": "",
            "LocalVarId": "",
            "LocalVarPos": "",
            "AddCaption2Report": "0",
            "UpdateDate": TS,
        })

        # Row 3 — Value (Double); hidden for write, visible for read
        vis = "0" if is_write else "1"
        rec = "0" if is_write else "1"
        compact = "0" if is_write else "1"
        rows.append({
            "TestNumber": test_num,
            "StepPos": str(step_pos),
            "OutputPos": "2",
            "Name": "<-- RetVal/Value",
            "DisplayName": "<-- RetVal/Value",
            "VarTypeName": "Double",
            "VarValue": "",
            "VarMins": "",
            "VarMaxs": "",
            "VarComparisonTypes": "0",
            "VarUnit": "0",
            "VarPrecision": "2",
            "Record": rec,
            "CompactReport": compact,
            "VarVisible": vis,
            "StatusReport": "0",
            "MinPhrase": "NA",
            "MaxPhrase": "NA",
            "MinPhraseCompilationFileName": "NA",
            "MaxPhraseCompilationFileName": "NA",
            "VarMinsCriteriaVars": "0",
            "VarMaxsCriteriaVars": "0",
            "VariableBase": "10",
            "IsReturnValue": "0",
            "RecordOnFailure": "0",
            "ArgOutVarId": "0",
            "LoopCondition": "0",
            "VarDescription": "",
            "GlobalVarId": "",
            "LocalVarId": "",
            "LocalVarPos": "",
            "AddCaption2Report": "0",
            "UpdateDate": TS,
        })
        return rows

    # WRITE commands: $00C5, $00C7, $00D5 → is_write=True
    WRITE_CMDS = {"$00C5", "$00C7", "$00D5"}

    vars_in = read_csv("StepVariablesIn.csv")
    # Build command lookup
    cmd_by_step = {}
    for v in vars_in:
        if v["Name"] == "command":
            cmd_by_step[v["StepPos"]] = v["VarValue"]

    new_vars_out = list(vars_out)  # start from existing (empty)

    for step in steps:
        if step["FunctionName"] == "TST_YAHAB":
            pos = step["Pos"]
            cmd = cmd_by_step.get(pos, "$00C5")
            is_write = cmd in WRITE_CMDS
            expected = "OK"  # all test 126 YAHAB steps expect OK (write mode)

            # Fix class name
            if step["ClassName"] != "MASHA_Wrapper.YahabFunctions":
                step["ClassName"] = "MASHA_Wrapper.YahabFunctions"
                changes.append(f"Step {pos}: ClassName → MASHA_Wrapper.YahabFunctions")

            # Fix step name to include address and write/read direction
            addr_row = next((v for v in vars_in if v["StepPos"] == pos and v["Name"] == "address"), None)
            addr = addr_row["VarValue"] if addr_row else "?"
            action = "Write" if is_write else "Read"
            # Keep existing DiagnosticRemark in name if already set
            existing_remark = step.get("DiagnosticRemark", "")
            if existing_remark:
                new_name = f"YAHAB {action} {addr}: {existing_remark}"
            else:
                new_name = f"YAHAB {action} {addr}"
            if step["StepName"] != new_name:
                step["StepName"] = new_name
                changes.append(f"Step {pos}: StepName → '{new_name}'")

            # Add 3-row output
            new_rows = make_yahab_outputs("126", pos, expected, is_write)
            new_vars_out.extend(new_rows)
            changes.append(f"Step {pos}: Added 3-row TST_YAHAB output (WRITE, expect={expected})")

    write_csv("TestSteps.csv", steps)
    write_csv("StepVariablesOut.csv", new_vars_out, fieldnames=VARS_OUT_FIELDS)

    tag("yahab", "DONE", len(changes), changes)


# ─── AGENT 4: DMM ────────────────────────────────────────────────────────────

def agent_dmm():
    # Test 126 has NO DMM steps
    tag("dmm", "DONE", 0, ["No DMM_SETUP or DMM_READ steps in test 126 — skip"])


# ─── AGENT 5: MATRIX ──────────────────────────────────────────────────────────

def agent_matrix():
    # Test 126 has NO CON_MAT or DISCON_MAT steps
    # Only CON/DISCON pin connections via idr which is SystemFunctions
    # No matrix pins to verify
    tag("matrix", "DONE", 0, ["No CON_MAT/DISCON_MAT steps — no matrix pins to verify"])


# ─── AGENT 6: DIGITAL ────────────────────────────────────────────────────────

def agent_digital():
    steps = read_csv("TestSteps.csv")
    vars_out = read_csv("StepVariablesOut.csv")
    vars_in = read_csv("StepVariablesIn.csv")
    changes = []

    # TXT RD_DIGITAL lines:
    # Step 2: RD_DIGITAL |A-J1/41 |1 | | |LOW   → pin=J1-41, expected=LOW (0,0,BULEAN)
    # Step 5: RD_DIGITAL |A-J1/41 |1 | | |HIGH  → pin=J1-41, expected=HIGH (1,1,BULEAN)
    # Step 8: RD_DIGITAL |A-J1/41 |1 | | |LOW   → pin=J1-41, expected=LOW
    # Step 14: RD_DIGITAL |A-J1/41 |1 | | |LOW  → pin=J1-41, expected=LOW

    # Note: param2 in CSV is expectedValue=1 (the bitCount=1 was mapped as expectedValue per RD_DIGITAL signature)
    # The TOLERANCE (LOW/HIGH) is from the TXT result column.
    # Plan says: step 2 → LOW, step 5 → HIGH, step 8 → LOW, step 14 → LOW

    rd_tolerances = {
        "2": "LOW",
        "5": "HIGH",
        "8": "LOW",
        "14": "LOW",
    }

    rd_tol_values = {
        "HIGH": ("1", "1"),  # VarMins, VarMaxs
        "LOW":  ("0", "0"),
    }

    for step in steps:
        if step["FunctionName"] == "RD_DIGITAL":
            pos = step["Pos"]
            tol_name = rd_tolerances.get(pos, "LOW")
            vmin, vmax = rd_tol_values[tol_name]

            # Fix ClassName
            if step["ClassName"] != "MASHA_Wrapper.DigitalFunctions":
                step["ClassName"] = "MASHA_Wrapper.DigitalFunctions"
                changes.append(f"Step {pos}: ClassName → MASHA_Wrapper.DigitalFunctions")

            # Fix step name: "RD: J1-41 {tol_name}"
            new_name = f"RD: J1-41 {tol_name}"
            if step["StepName"] != new_name:
                step["StepName"] = new_name
                changes.append(f"Step {pos}: StepName → '{new_name}'")

            # Add output row for RD_DIGITAL (String return value with criteria)
            # Check if output already exists for this step
            existing = [r for r in vars_out if r.get("StepPos") == pos]
            if not existing:
                out_row = {
                    "TestNumber": "126",
                    "StepPos": pos,
                    "OutputPos": "0",
                    "Name": "<-- RetVal",
                    "DisplayName": new_name,
                    "VarTypeName": "String",
                    "VarValue": "",
                    "VarMins": vmin,
                    "VarMaxs": vmax,
                    "VarComparisonTypes": "1",
                    "VarUnit": "0",
                    "VarPrecision": "2",
                    "Record": "1",
                    "CompactReport": "1",
                    "VarVisible": "1",
                    "StatusReport": "0",
                    "MinPhrase": "NA",
                    "MaxPhrase": "NA",
                    "MinPhraseCompilationFileName": "NA",
                    "MaxPhraseCompilationFileName": "NA",
                    "VarMinsCriteriaVars": "0",
                    "VarMaxsCriteriaVars": "0",
                    "VariableBase": "10",
                    "IsReturnValue": "1",
                    "RecordOnFailure": "0",
                    "ArgOutVarId": "0",
                    "LoopCondition": "0",
                    "VarDescription": "",
                    "GlobalVarId": "",
                    "LocalVarId": "",
                    "LocalVarPos": "",
                    "AddCaption2Report": "1",
                    "UpdateDate": TS,
                }
                vars_out.append(out_row)
                changes.append(f"Step {pos}: Added RD_DIGITAL output row (tol={tol_name}, {vmin}..{vmax} BULEAN)")

    # Fix idr ClassName
    for step in steps:
        if step["FunctionName"] == "idr":
            if step["ClassName"] != "MASHA_Wrapper.SystemFunctions":
                step["ClassName"] = "MASHA_Wrapper.SystemFunctions"
                changes.append(f"Step {step['Pos']}: ClassName → MASHA_Wrapper.SystemFunctions (idr)")

    write_csv("TestSteps.csv", steps)
    write_csv("StepVariablesOut.csv", vars_out, fieldnames=VARS_OUT_FIELDS)

    tag("digital", "DONE", len(changes), changes)


# ─── AGENT 7: ANALOG ─────────────────────────────────────────────────────────

def agent_analog():
    # Test 126 has no AO/servo/counter steps
    tag("analog", "DONE", 0, ["No analog output, servo, or counter steps — skip"])


# ─── AGENT 8: SCOPE ──────────────────────────────────────────────────────────

def agent_scope():
    # Test 126 has no scope steps
    tag("scope", "DONE", 0, ["No SCOP_SETUP/SCOP_READ/START_SCOP steps — skip"])


# ─── AGENT 9: SERIAL ──────────────────────────────────────────────────────────

def agent_serial():
    # Test 126 has no run/firmware steps
    tag("serial", "DONE", 0, ["No run/firmware steps — skip"])


# ─── AGENT 10: FLOW CONTROL ──────────────────────────────────────────────────

def agent_flowcontrol():
    # From TXT scan of 126.txt:
    # No case/label/select/return lines found
    # Step 15: call |UNCOND |...|0 → InfoMessage (standard results display) — CORRECT
    tag("flowcontrol", "DONE", 0, [
        "No case/label/select/return flow control in test 126 — test is linear",
        "Step 15: call UNCOND 0 → InfoMessage (standard results display) — correct",
    ])


# ─── AGENT 11: DATAFLOW ──────────────────────────────────────────────────────

def agent_dataflow():
    steps = read_csv("TestSteps.csv")
    vars_out = read_csv("StepVariablesOut.csv")
    changes = []

    # Test 126: no LocalVars, no variable chains to verify
    # idr → no output vars
    # TST_YAHAB → all WRITE mode, no direction variable → no LocalVar linking needed
    # RD_DIGITAL → output is String result (pass/fail check), no downstream variable use
    # All variable chains are self-contained

    # Check: no orphaned LocalVar references
    # LocalVars CSV has "** None" → no vars defined, consistent with no set/calculate steps

    # Verify all YAHAB steps are WRITE (direction="-") — no read outputs that might link
    vars_in = read_csv("StepVariablesIn.csv")
    for v in vars_in:
        if v["Name"] == "direction" and v["VarValue"] not in ("-", ""):
            changes.append(f"WARNING: Step {v['StepPos']} TST_YAHAB has direction={v['VarValue']!r} — may need LocalVar output")

    tag("dataflow", "DONE", len(changes),
        changes if changes else [
            "No variable chains in test 126 — all TST_YAHAB are WRITE mode",
            "LocalVars: None (correct — no set/calculate steps)",
            "RD_DIGITAL outputs: pass/fail String comparison (no downstream use)",
        ])


# ─── AGENT 12: VALIDATOR ──────────────────────────────────────────────────────

def agent_validator():
    steps = read_csv("TestSteps.csv")
    vars_out = read_csv("StepVariablesOut.csv")
    vars_in = read_csv("StepVariablesIn.csv")
    errors = []
    warnings = []

    # Check 1: NULL field scan on StepVariablesOut
    required_not_null = ["MinPhrase", "MaxPhrase", "MinPhraseCompilationFileName",
                         "MaxPhraseCompilationFileName", "VarMinsCriteriaVars", "VarMaxsCriteriaVars"]
    for row in vars_out:
        pos = row.get("StepPos", "?")
        for field in required_not_null:
            val = row.get(field, None)
            if val is None or val == "" or val == "NULL":
                if field in ["MinPhrase", "MaxPhrase"]:
                    errors.append(f"ERROR: Step {pos} output '{row.get('Name')}' — {field} is NULL/empty (must be 'NA')")

    # Check 2: VariableBase = 10 for all outputs
    for row in vars_out:
        if row.get("VariableBase", "10") not in ("10", ""):
            errors.append(f"ERROR: Step {row['StepPos']} output — VariableBase={row['VariableBase']} (must be 10)")

    # Check 3: StepPhase=NULL, Condition=NULL
    for step in steps:
        if step.get("StepPhase", "NULL") not in ("NULL", ""):
            errors.append(f"ERROR: Step {step['Pos']} StepPhase={step['StepPhase']!r} (must be NULL)")
        if step.get("Condition", "NULL") not in ("NULL", ""):
            errors.append(f"ERROR: Step {step['Pos']} Condition={step['Condition']!r} (must be NULL)")

    # Check 4: DLL + Class + Function valid
    class_map = {
        "idr": "MASHA_Wrapper.SystemFunctions",
        "RD_DIGITAL": "MASHA_Wrapper.DigitalFunctions",
        "TST_YAHAB": "MASHA_Wrapper.YahabFunctions",
        "Wait": "TestExecutive.SystemSteps",
        "InfoMessage": "TestExecutive.MessagesBoxes",
    }
    for step in steps:
        fn = step["FunctionName"]
        expected_class = class_map.get(fn)
        if expected_class and step["ClassName"] != expected_class:
            errors.append(f"ERROR: Step {step['Pos']} {fn} — ClassName={step['ClassName']!r} (expected {expected_class!r})")

    # Check 5: DiagnosticRemark cleanliness
    hebrew_range = range(0x0590, 0x0600)
    bad_chars = ["***", "---", "===", "+++", '"']
    for step in steps:
        remark = step.get("DiagnosticRemark", "")
        for bc in bad_chars:
            if bc in remark:
                warnings.append(f"WARNING: Step {step['Pos']} DiagnosticRemark contains '{bc}': {remark!r}")
        if any(ord(c) in hebrew_range for c in remark):
            errors.append(f"ERROR: Step {step['Pos']} DiagnosticRemark contains Hebrew: {remark!r}")

    # Check 6: TST_YAHAB has exactly 3 output rows per step
    yahab_steps = [s["Pos"] for s in steps if s["FunctionName"] == "TST_YAHAB"]
    for pos in yahab_steps:
        rows = [r for r in vars_out if r.get("StepPos") == pos]
        if len(rows) != 3:
            errors.append(f"ERROR: Step {pos} TST_YAHAB has {len(rows)} output rows (expected 3)")

    # Check 7: RD_DIGITAL has exactly 1 output row per step
    rd_steps = [s["Pos"] for s in steps if s["FunctionName"] == "RD_DIGITAL"]
    for pos in rd_steps:
        rows = [r for r in vars_out if r.get("StepPos") == pos]
        if len(rows) != 1:
            errors.append(f"ERROR: Step {pos} RD_DIGITAL has {len(rows)} output rows (expected 1)")
        else:
            row = rows[0]
            if row.get("VarComparisonTypes") != "1":
                errors.append(f"ERROR: Step {pos} RD_DIGITAL output VarComparisonTypes={row.get('VarComparisonTypes')} (must be 1)")
            if row.get("VarMins") == row.get("VarMaxs") == "":
                errors.append(f"ERROR: Step {pos} RD_DIGITAL output VarMins/VarMaxs are empty (need LOW=0/HIGH=1)")

    # Check 8: Agent tags complete
    required_agents = ["messages", "calculate", "yahab", "dmm", "matrix",
                        "digital", "analog", "scope", "serial",
                        "flowcontrol", "dataflow"]
    for ag in required_agents:
        if ag not in agent_tags:
            errors.append(f"ERROR: Agent '{ag}' missing from pipeline")

    # Check 9: Row 2 of YAHAB — VarMins == VarMaxs
    for row in vars_out:
        if row.get("Name") == "<-- RetVal/Status" and row.get("VarTypeName") == "String":
            if row.get("VarMins") != row.get("VarMaxs"):
                errors.append(f"ERROR: Step {row['StepPos']} YAHAB Row2 VarMins≠VarMaxs ({row['VarMins']!r} vs {row['VarMaxs']!r})")

    status = f"PASS — ready to deploy" if not errors else f"FAIL — {len(errors)} error(s)"
    details = errors + warnings
    if not details:
        details = [
            "Check 1 PASS: All MinPhrase/MaxPhrase = NA",
            "Check 2 PASS: All VariableBase = 10",
            "Check 3 PASS: StepPhase=NULL, Condition=NULL on all steps",
            "Check 4 PASS: All ClassName values correct",
            "Check 5 PASS: No Hebrew/separators in DiagnosticRemarks",
            "Check 6 PASS: All TST_YAHAB steps have 3 output rows",
            "Check 7 PASS: All RD_DIGITAL steps have 1 output row with criteria",
            "Check 8 PASS: All 11 agents completed",
            "Check 9 PASS: YAHAB Row2 VarMins == VarMaxs",
        ]

    tag("validator", status, 0, details)


# ─── MAIN ────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    print("=" * 60)
    print("MASHA V4 Pipeline — Test 126: CPU1:DSP Initialization")
    print("=" * 60)

    agent_messages()
    agent_calculate()
    agent_yahab()
    agent_dmm()
    agent_matrix()
    agent_digital()
    agent_analog()
    agent_scope()
    agent_serial()
    agent_flowcontrol()
    agent_dataflow()
    agent_validator()

    print("\n" + "=" * 60)
    print("PIPELINE COMPLETE")
    print("=" * 60)
    print(f"\nOutput CSVs: automation_v4/stage3_csv/output/126/")
    print("\nAgent Summary:")
    for agent, info in agent_tags.items():
        print(f"  {agent:15s} {info['status']} ({info['changes']} changes)")
