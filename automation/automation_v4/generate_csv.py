"""V4 Pipeline — Stage 3: Generate CSV files from JSON test recipes.

Usage:
    python automation_v4/generate_csv.py 64 65 75
    python automation_v4/generate_csv.py --all

Reads JSON recipes from automation/tests/*.json, applies the same transformation
logic as create_otm_test.py (build_test_sql), and writes CSV files to
automation_v4/stage3_csv/output/.

CSV files generated:
    TestList.csv, TestSteps.csv, StepVariablesIn.csv, StepVariablesOut.csv,
    LocalVars.csv, SequenceTestsLink.csv
"""

import sys
import os
import csv
import json
from pathlib import Path
from datetime import datetime

# Add automation/ to path so we can import from create_otm_test
REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "automation"))

import create_otm_test as cot

OUTPUT_DIR = REPO_ROOT / "automation_v4" / "stage3_csv" / "output"
TESTS_DIR = REPO_ROOT / "automation" / "tests"
SEQUENCE_NAMES_FILE = REPO_ROOT / "automation" / "all_sequence_names_en.json"

# DB column definitions — these match the INSERT statements in create_otm_test.py exactly

TESTLIST_COLUMNS = [
    "TestNumber", "DisplayName", "TestType", "AbortOnFailure",
    "AssociateWithUUT", "SubTest", "ExcludeMechanismDisable",
    "DisplayInToolbar", "Remark", "UpdateDate"
]

TESTSTEPS_COLUMNS = [
    "TestNumber", "Pos", "StepActive", "StepName", "DllPath", "ClassName",
    "FunctionName", "RepeatStepUntilValueInCriteria",
    "RepeatStepUntilValueInCriteriaTimeout", "InCaseOfFailure",
    "StepArchiveType", "StepType", "StepNumber", "FlowControlSteps",
    "StepPhase", "Condition", "SubTestNum", "CompilationFileName",
    "DiagnosticRemarkActive", "DiagnosticRemark",
    "SaveThreadIdInVarType", "SaveThreadIdInVarId", "ManualFailureAction",
    "FailureMessage", "FullFunctionName", "LogMode", "AddCaption2Report",
    "EnableExclude", "ConsiderErrorAsDone",
    "RepeatStepUntilValueInCriteriaNumOfRepeatitions",
    "RepeatStepUntilValueInCriteriaDelay",
    "ConstructorInstantSavedInVariableType",
    "ConstructorInstantSavedInVariableId",
    "ClassVariableType", "ClassVariableId", "HelpFileLink", "UpdateDate"
]

STEPVARIABLESIN_COLUMNS = [
    "TestNumber", "StepPos", "InputPos", "Name", "DisplayName", "VarValue",
    "VarTypeName", "GlobalVarId", "LocalVarPos", "VarUnit", "VarPrecision",
    "UpdateDate"
]

STEPVARIABLESOUT_COLUMNS = [
    "TestNumber", "StepPos", "OutputPos", "Name", "DisplayName", "VarTypeName",
    "VarMins", "VarMaxs", "VarComparisonTypes", "MinPhrase", "MaxPhrase",
    "MinPhraseCompilationFileName", "MaxPhraseCompilationFileName",
    "VarMinsCriteriaVars", "VarMaxsCriteriaVars",
    "Record", "CompactReport", "StatusReport", "VarVisible", "VarPrecision",
    "VariableBase", "IsReturnValue", "RecordOnFailure", "ArgOutVarId",
    "LoopCondition", "VarDescription", "VarUnit",
    "GlobalVarId", "LocalVarPos", "AddCaption2Report", "UpdateDate"
]

LOCALVARS_COLUMNS = [
    "TestNumber", "Name", "VarType", "VarValue", "Pos", "VarPrecision",
    "UpdateDate"
]

SEQLINK_COLUMNS = [
    "TestNumber", "SequenceId", "Pos", "TestDisplayName", "UpdateDate"
]


def _resolve_test_name(test_num, recipe, seq_names):
    """Resolve test display name — same logic as generate_powershell_script."""
    en_name = None
    if seq_names and str(test_num) in seq_names:
        en_name = seq_names[str(test_num)].get("name_en", "")
    if en_name:
        return f"{test_num}_{en_name}", en_name

    test_purpose = recipe.get("test_purpose", "")
    if test_purpose and len(test_purpose) > 3 and not test_purpose.startswith("*"):
        clean = cot._sanitize_for_ps(test_purpose)
        return f"{test_num}_{clean}", clean

    return f"TEST_{test_num}", ""


def _otm_output_type(dll_type, is_return_value=False):
    """Map DLL output type to OTM VarTypeName."""
    return cot._otm_output_type(dll_type, is_return_value)


# OHM unit has ID=-1 in UNIT_MAP (sentinel for runtime lookup).
# Resolve it here since we know the actual DB value.
OHM_UNIT_ID = 11  # From UnitList table in OTM DB


def _resolve_unit_id(unit_id):
    """Resolve sentinel unit IDs to actual DB values."""
    if unit_id == -1:
        return OHM_UNIT_ID
    return unit_id


def generate_csv_for_test(test_num, mapping, tolerances, seq_names,
                          testlist_rows, teststeps_rows, varin_rows,
                          varout_rows, localvars_rows, seqlink_rows):
    """Process one test and append rows to the CSV data lists."""

    recipe = cot.load_test_recipe(test_num)
    if not recipe:
        print(f"  ERROR: No recipe for test {test_num}")
        return False

    # Core transformation — same logic as create_otm_test.py
    statements, steps_data, local_vars = cot.build_test_sql(
        test_num, recipe, mapping, tolerances
    )

    test_name, remark = _resolve_test_name(test_num, recipe, seq_names)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # --- TestList ---
    testlist_rows.append({
        "TestNumber": str(test_num),
        "DisplayName": test_name,
        "TestType": 2,
        "AbortOnFailure": 0,
        "AssociateWithUUT": 0,
        "SubTest": 0,
        "ExcludeMechanismDisable": 0,
        "DisplayInToolbar": 0,
        "Remark": remark,
        "UpdateDate": now,
    })

    # --- LocalVars ---
    for var_name, var_pos in sorted(local_vars.items(), key=lambda x: x[1]):
        localvars_rows.append({
            "TestNumber": str(test_num),
            "Name": var_name,
            "VarType": 1,
            "VarValue": "0.0",
            "Pos": var_pos,
            "VarPrecision": 1,
            "UpdateDate": now,
        })

    # --- TestSteps + Variables ---
    for sd in steps_data:
        step_active = 0 if sd.get("step_active") is False or sd["category"] == "pending" else 1
        step_type = sd.get("step_type", cot.STEP_TYPE_NORMAL)
        sub_test_num = sd.get("sub_test_num", 0)
        diag_remark = sd.get("diagnostic_remark", "")
        diag_active = "True" if diag_remark else "False"
        full_func = sd.get("full_function", f"{sd['function']}()" if sd["function"] else "")
        add_caption = 1 if sd.get("add_caption") else 0

        teststeps_rows.append({
            "TestNumber": str(test_num),
            "Pos": sd["pos"],
            "StepActive": step_active,
            "StepName": sd["name"],
            "DllPath": sd["dll"],
            "ClassName": sd["class"],
            "FunctionName": sd["function"],
            "RepeatStepUntilValueInCriteria": 0,
            "RepeatStepUntilValueInCriteriaTimeout": 0,
            "InCaseOfFailure": 0,
            "StepArchiveType": 0,
            "StepType": step_type,
            "StepNumber": "",
            "FlowControlSteps": "",
            "StepPhase": "NULL",
            "Condition": "NULL",
            "SubTestNum": sub_test_num,
            "CompilationFileName": "",
            "DiagnosticRemarkActive": diag_active,
            "DiagnosticRemark": diag_remark,
            "SaveThreadIdInVarType": 0,
            "SaveThreadIdInVarId": 0,
            "ManualFailureAction": 63,
            "FailureMessage": "Step failed.",
            "FullFunctionName": full_func,
            "LogMode": 0,
            "AddCaption2Report": add_caption,
            "EnableExclude": 1,
            "ConsiderErrorAsDone": 0,
            "RepeatStepUntilValueInCriteriaNumOfRepeatitions": 1,
            "RepeatStepUntilValueInCriteriaDelay": 0.1,
            "ConstructorInstantSavedInVariableType": 6,
            "ConstructorInstantSavedInVariableId": 0,
            "ClassVariableType": 6,
            "ClassVariableId": 0,
            "HelpFileLink": "",
            "UpdateDate": now,
        })

        # --- StepVariablesIn ---
        is_subtest = step_type == cot.STEP_TYPE_SUBTEST
        inputs = sd.get("inputs", [])
        for i, inp in enumerate(inputs):
            inp_name = inp.get("name", f"param{i+1}")
            inp_value = cot._clean_input_value(str(inp.get("value", "")))
            inp_type = inp.get("type", "String")
            lv_pos = inp.get("local_var_pos")
            gv_id = inp.get("global_var_id")

            row = {
                "TestNumber": str(test_num),
                "StepPos": sd["pos"],
                "InputPos": i,
                "Name": inp_name,
                "DisplayName": inp_name,
                "VarValue": inp_value,
                "VarTypeName": inp_type,
                "GlobalVarId": gv_id if gv_id is not None else "",
                "LocalVarPos": lv_pos if lv_pos is not None else "",
                "VarUnit": 0 if gv_id is not None else (1 if lv_pos is not None else ""),
                "VarPrecision": 2,
                "UpdateDate": now,
            }
            varin_rows.append(row)

        # --- StepVariablesOut ---
        outputs = sd.get("outputs", [])
        tolerance = sd.get("tolerance")
        expected = sd.get("expected_result", "")
        func_upper = sd.get("function", "").upper()

        # TST_YAHAB: 3-row YahabResult decomposition pattern
        if func_upper == "TST_YAHAB":
            # Detect read vs write from command
            cmd_val = ""
            direction = ""
            for inp in sd.get("inputs", []):
                if inp.get("name") == "command":
                    cmd_val = inp.get("value", "")
                if inp.get("name") == "direction":
                    direction = inp.get("value", "")
            is_read_cmd = cmd_val in ("$00C4", "$00C6")
            is_write_cmd = not is_read_cmd
            has_local_var = sd.get("local_var_pos") is not None
            yahab_value_criteria = sd.get("yahab_value_criteria")

            # Row 1: Parent YahabResult — hidden, not in reports
            varout_rows.append(_make_varout_row(
                test_num, sd["pos"], 0, "<-- RetVal",
                "Result", "YahabResult",
                mins="", maxs="", comp=0,
                record=0, compact=0, status=0, visible=0,
                is_ret=1, unit=0, gv_id="", lv_pos="",
                caption=0, now=now
            ))

            # Row 2: Status (String) — always "OK" for TST_YAHAB
            # The specific criteria (hex values, tolerances) go to Row 3 (Value)
            varout_rows.append(_make_varout_row(
                test_num, sd["pos"], 1, "<-- RetVal/Status",
                "Status", "String",
                mins="OK", maxs="OK", comp=1,
                record=1, compact=1, status=0, visible=1,
                is_ret=0, unit=0, gv_id="", lv_pos="",
                caption=0, now=now
            ))

            # Row 3: Value (Double) — for reads: record + criteria; for writes: hidden
            val_record = 1 if (has_local_var or yahab_value_criteria or is_read_cmd) else 0
            val_compact = 1 if (has_local_var or yahab_value_criteria or is_read_cmd) else 0
            val_visible = 0 if is_write_cmd else 1
            val_display = sd.get("yahab_var_display", "Value") if has_local_var else "Value"
            lv_pos_val = sd.get("local_var_pos", "")

            if yahab_value_criteria:
                # comp_param absorbed criteria (numeric range)
                varout_rows.append(_make_varout_row(
                    test_num, sd["pos"], 2, "<-- RetVal/Value",
                    val_display, "Double",
                    mins=yahab_value_criteria["min"], maxs=yahab_value_criteria["max"], comp=1,
                    record=val_record, compact=val_compact, status=0, visible=1,
                    is_ret=0, unit=0, gv_id="", lv_pos=lv_pos_val if lv_pos_val != "" else "",
                    caption=0, now=now
                ))
            elif is_read_cmd and expected and expected != "OK":
                # Read command with hex expected value (e.g., "$80", "$8000")
                # Put the expected value as exact-match criteria on Row 3
                varout_rows.append(_make_varout_row(
                    test_num, sd["pos"], 2, "<-- RetVal/Value",
                    val_display, "Double",
                    mins=expected, maxs=expected, comp=1,
                    record=val_record, compact=val_compact, status=0, visible=1,
                    is_ret=0, unit=0, gv_id="", lv_pos=lv_pos_val if lv_pos_val != "" else "",
                    caption=0, now=now
                ))
            else:
                varout_rows.append(_make_varout_row(
                    test_num, sd["pos"], 2, "<-- RetVal/Value",
                    val_display, "Double",
                    mins="", maxs="", comp=0,
                    record=val_record, compact=val_compact, status=0, visible=val_visible,
                    is_ret=0, unit=0, gv_id="", lv_pos=lv_pos_val if lv_pos_val != "" else "",
                    caption=0, now=now
                ))

        elif is_subtest:
            # SubTest outputs: GlobalVar linking
            for j, out in enumerate(outputs):
                gv_id = out.get("global_var_id", 0)
                varout_rows.append(_make_varout_row(
                    test_num, sd["pos"], j, out.get("name", ""),
                    out.get("name", ""), out.get("type", "Numeric"),
                    mins="", maxs="", comp=0,
                    record=0, compact=0, status=0, visible=1,
                    is_ret=0, unit=0, gv_id=gv_id, lv_pos="",
                    caption=0, now=now
                ))
        elif outputs and outputs[0].get("global_var_id") is not None and not tolerance:
            # SetValue/GetValue with GlobalVar
            out = outputs[0]
            gv_id = out["global_var_id"]
            var_type = _otm_output_type(out.get("type", "Double&"))
            varout_rows.append(_make_varout_row(
                test_num, sd["pos"], 0, out.get("name", "result"),
                out.get("name", "result"), var_type,
                mins="", maxs="", comp=0,
                record=0, compact=0, status=0, visible=1,
                is_ret=0, unit=0, gv_id=gv_id, lv_pos="",
                caption=0, now=now
            ))
        elif tolerance:
            # DMM_READ or tst with tolerance criteria
            out = outputs[0] if outputs else {"name": "result", "type": "double"}
            is_ret = 1 if sd["function"] in cot.RETURN_VALUE_FUNCTIONS else 0
            out_name = "<-- RetVal" if is_ret else out.get("name", "result")
            var_type = _otm_output_type(out.get("type", "Double"), is_ret)

            # DisplayName from effective_remark or tolerance name
            display = sd.get("effective_remark", "") or tolerance.get("name", "result")

            # Unit lookup
            unit_name = tolerance.get("units", "")
            unit_id = _resolve_unit_id(cot.UNIT_MAP.get(unit_name, 0))

            lv_pos_out = sd.get("store_local_var_pos", "")

            varout_rows.append(_make_varout_row(
                test_num, sd["pos"], 0, out_name,
                display, var_type,
                mins=tolerance["min"], maxs=tolerance["max"], comp=1,
                record=1, compact=1, status=0, visible=1,
                is_ret=is_ret, unit=unit_id, gv_id="", lv_pos=lv_pos_out,
                caption=add_caption, now=now
            ))
        elif expected == "OK" or expected == "PASS":
            # Boolean pass/fail
            out = outputs[0] if outputs else {"name": "result", "type": "double"}
            is_ret = 1 if sd["function"] in cot.RETURN_VALUE_FUNCTIONS else 0
            out_name = "<-- RetVal" if is_ret else out.get("name", "result")
            var_type = _otm_output_type(out.get("type", "Double"), is_ret)
            display = sd.get("effective_remark", "Result")

            varout_rows.append(_make_varout_row(
                test_num, sd["pos"], 0, out_name,
                display, var_type,
                mins=1, maxs=1, comp=1,
                record=1, compact=1, status=0, visible=1,
                is_ret=is_ret, unit=0, gv_id="", lv_pos="",
                caption=add_caption, now=now
            ))
        elif outputs:
            # Generic output (no criteria)
            for j, out in enumerate(outputs):
                is_ret = 1 if sd["function"] in cot.RETURN_VALUE_FUNCTIONS else 0
                out_name = "<-- RetVal" if is_ret and j == 0 else out.get("name", "result")
                var_type = _otm_output_type(out.get("type", "Double"), is_ret and j == 0)

                lv_pos_out = sd.get("store_local_var_pos", "") if j == 0 else ""
                display = sd.get("effective_remark", out.get("name", "Result"))

                varout_rows.append(_make_varout_row(
                    test_num, sd["pos"], j, out_name,
                    display, var_type,
                    mins="", maxs="", comp=0,
                    record=0, compact=0, status=0, visible=1,
                    is_ret=is_ret if j == 0 else 0, unit=0,
                    gv_id="", lv_pos=lv_pos_out,
                    caption=0, now=now
                ))

        # (TST_YAHAB 3-row pattern handled above)

    # --- SequenceTestsLink ---
    seqlink_rows.append({
        "TestNumber": str(test_num),
        "SequenceId": 1,
        "Pos": "",  # Will be resolved at DB insert time
        "TestDisplayName": test_name,
        "UpdateDate": now,
    })

    print(f"  Test {test_num}: {test_name} — {len(steps_data)} steps, {len(local_vars)} local vars")
    return True


def _make_varout_row(test_num, step_pos, out_pos, name, display, var_type,
                     mins, maxs, comp, record, compact, status, visible,
                     is_ret, unit, gv_id, lv_pos, caption, now):
    """Build a StepVariablesOut row dict with all required fields."""
    return {
        "TestNumber": str(test_num),
        "StepPos": step_pos,
        "OutputPos": out_pos,
        "Name": name,
        "DisplayName": display,
        "VarTypeName": var_type,
        "VarMins": mins,
        "VarMaxs": maxs,
        "VarComparisonTypes": comp,
        "MinPhrase": "NA",
        "MaxPhrase": "NA",
        "MinPhraseCompilationFileName": "NA",
        "MaxPhraseCompilationFileName": "NA",
        "VarMinsCriteriaVars": 0,
        "VarMaxsCriteriaVars": 0,
        "Record": record,
        "CompactReport": compact,
        "StatusReport": status,
        "VarVisible": visible,
        "VarPrecision": 2,
        "VariableBase": 10,
        "IsReturnValue": is_ret,
        "RecordOnFailure": 0,
        "ArgOutVarId": 0,
        "LoopCondition": 0,
        "VarDescription": "",
        "VarUnit": unit,
        "GlobalVarId": gv_id,
        "LocalVarPos": lv_pos,
        "AddCaption2Report": caption,
        "UpdateDate": now,
    }


def write_csvs(testlist_rows, teststeps_rows, varin_rows, varout_rows,
               localvars_rows, seqlink_rows):
    """Write all CSV files to output directory."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    def write_csv(filename, columns, rows):
        path = OUTPUT_DIR / filename
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=columns)
            writer.writeheader()
            writer.writerows(rows)
        print(f"  {filename}: {len(rows)} rows")

    write_csv("TestList.csv", TESTLIST_COLUMNS, testlist_rows)
    write_csv("TestSteps.csv", TESTSTEPS_COLUMNS, teststeps_rows)
    write_csv("StepVariablesIn.csv", STEPVARIABLESIN_COLUMNS, varin_rows)
    write_csv("StepVariablesOut.csv", STEPVARIABLESOUT_COLUMNS, varout_rows)
    write_csv("LocalVars.csv", LOCALVARS_COLUMNS, localvars_rows)
    write_csv("SequenceTestsLink.csv", SEQLINK_COLUMNS, seqlink_rows)


def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_csv.py <test_numbers...> [--all]")
        return 1

    # Load resources
    mapping = cot.load_mapping()
    tolerances = cot.load_tolerances()
    seq_names = {}
    if SEQUENCE_NAMES_FILE.exists():
        with open(SEQUENCE_NAMES_FILE, encoding="utf-8") as f:
            seq_names = json.load(f)

    print(f"Loaded {len(mapping.get('functions', {}))} functions, {len(tolerances)} tolerances")

    # Determine test numbers
    if "--all" in sys.argv:
        test_nums = sorted(
            int(f.stem) for f in TESTS_DIR.glob("*.json") if f.stem.isdigit()
        )
    else:
        test_nums = [int(a) for a in sys.argv[1:] if a.isdigit()]

    if not test_nums:
        print("No test numbers specified")
        return 1

    print(f"Generating CSVs for {len(test_nums)} test(s)...\n")

    # Collect all rows
    testlist_rows = []
    teststeps_rows = []
    varin_rows = []
    varout_rows = []
    localvars_rows = []
    seqlink_rows = []

    ok = 0
    for num in test_nums:
        success = generate_csv_for_test(
            num, mapping, tolerances, seq_names,
            testlist_rows, teststeps_rows, varin_rows,
            varout_rows, localvars_rows, seqlink_rows
        )
        if success:
            ok += 1

    print(f"\nWriting CSVs to {OUTPUT_DIR}/")
    write_csvs(testlist_rows, teststeps_rows, varin_rows, varout_rows,
               localvars_rows, seqlink_rows)

    print(f"\nDone! {ok}/{len(test_nums)} tests processed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
