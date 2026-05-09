"""V4 Pipeline — Stage 4: Import CSV files into OTM Access database.

Usage:
    python automation_v4/csv_to_db.py --db automation_v4/db_output/YAHAB_TestsDefinitions_64_65_75.data
    python automation_v4/csv_to_db.py --db path/to/output.data --force

Reads CSV files from automation_v4/stage3_csv/output/ and inserts into the
Access database. Uses 32-bit PowerShell + Jet OLEDB (same as create_otm_test.py).

Options:
    --db <path>     Target database file (REQUIRED)
    --force         Delete existing tests before inserting
    --dry-run       Show what would be inserted without touching DB
"""

import sys
import csv
import json
import subprocess
import tempfile
from pathlib import Path
from datetime import datetime

REPO_ROOT = Path(__file__).resolve().parent.parent
CSV_DIR = REPO_ROOT / "automation_v4" / "stage3_csv" / "output"
DB_PASSWORD = "Y8&j3*Eq7!OsN#"
PS32 = r"C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"


def read_csv(filename):
    """Read a CSV file and return list of row dicts."""
    path = CSV_DIR / filename
    if not path.exists():
        print(f"  ERROR: {path} not found")
        return []
    with open(path, "r", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def _ps_param(name, value, param_type="String"):
    """Generate PowerShell AddWithValue line."""
    if value == "NULL" or value == "" and param_type != "String":
        return f"$cmd.Parameters.AddWithValue('{name}', [DBNull]::Value) | Out-Null"
    if param_type == "Byte":
        return f"$cmd.Parameters.AddWithValue('{name}', [byte]{value}) | Out-Null"
    if param_type == "Int16":
        return f"$cmd.Parameters.AddWithValue('{name}', [int16]{value}) | Out-Null"
    if param_type == "Int32":
        return f"$cmd.Parameters.AddWithValue('{name}', [int]{value}) | Out-Null"
    if param_type == "Double":
        return f"$cmd.Parameters.AddWithValue('{name}', [double]{value}) | Out-Null"
    if param_type == "Boolean":
        return f"$cmd.Parameters.AddWithValue('{name}', [bool]${value}) | Out-Null"
    if param_type == "Var":
        return f"$cmd.Parameters.AddWithValue('{name}', ${value}) | Out-Null"
    # String — sanitize for PS single-quoted strings
    safe = str(value).replace("'", "''")
    return f"$cmd.Parameters.AddWithValue('{name}', '{safe}') | Out-Null"


def _identity_cmd(var_name):
    """Generate PS lines to get last auto-increment ID."""
    return [
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'SELECT @@IDENTITY'",
        f"${var_name} = [int]$cmd.ExecuteScalar()",
    ]


def generate_delete_ps(test_num, lines):
    """Generate PS to delete a test and capture its sequence position."""
    lines += [
        f"# Delete existing test {test_num}",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'SELECT TestListId FROM TestList WHERE TestNumber = ?'",
        _ps_param("p1", str(test_num)),
        "$reader = $cmd.ExecuteReader()",
        "if ($reader.Read()) {",
        "    $delTestId = [int]$reader['TestListId']",
        "    $reader.Close()",
        "",
        "    # Capture sequence position before delete",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'SELECT Pos FROM SequenceTestsLink WHERE TestId = ? AND SequenceId = 1'",
        _ps_param("p1", "delTestId", "Var"),
        "    $reader2 = $cmd.ExecuteReader()",
        "    $oldSeqPos = -1",
        "    if ($reader2.Read()) { $oldSeqPos = [int]$reader2['Pos'] }",
        "    $reader2.Close()",
        "",
        "    # Get step IDs for child table cleanup",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'SELECT TestStepsId FROM TestSteps WHERE TestId = ?'",
        _ps_param("p1", "delTestId", "Var"),
        "    $reader3 = $cmd.ExecuteReader()",
        "    $stepIds = @()",
        "    while ($reader3.Read()) { $stepIds += [int]$reader3['TestStepsId'] }",
        "    $reader3.Close()",
        "",
        "    # Delete child records",
        "    foreach ($sid in $stepIds) {",
        "        $cmd = $conn.CreateCommand()",
        "        $cmd.Transaction = $trans",
        "        $cmd.CommandText = 'DELETE FROM StepVariablesIn WHERE StepId = ?'",
        _ps_param("p1", "sid", "Var"),
        "        $cmd.ExecuteNonQuery() | Out-Null",
        "        $cmd = $conn.CreateCommand()",
        "        $cmd.Transaction = $trans",
        "        $cmd.CommandText = 'DELETE FROM StepVariablesOut WHERE StepId = ?'",
        _ps_param("p1", "sid", "Var"),
        "        $cmd.ExecuteNonQuery() | Out-Null",
        "    }",
        "",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'DELETE FROM LocalVars WHERE TestId = ?'",
        _ps_param("p1", "delTestId", "Var"),
        "    $cmd.ExecuteNonQuery() | Out-Null",
        "",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'DELETE FROM TestSteps WHERE TestId = ?'",
        _ps_param("p1", "delTestId", "Var"),
        "    $cmd.ExecuteNonQuery() | Out-Null",
        "",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'DELETE FROM SequenceTestArguments WHERE SequenceTestsLinkId IN (SELECT SequenceTestsLinkId FROM SequenceTestsLink WHERE TestId = ?)'",
        _ps_param("p1", "delTestId", "Var"),
        "    $cmd.ExecuteNonQuery() | Out-Null",
        "",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'DELETE FROM SequenceTestsLink WHERE TestId = ?'",
        _ps_param("p1", "delTestId", "Var"),
        "    $cmd.ExecuteNonQuery() | Out-Null",
        "",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'DELETE FROM TestArgumentsIn WHERE TestId = ?'",
        _ps_param("p1", "delTestId", "Var"),
        "    $cmd.ExecuteNonQuery() | Out-Null",
        "",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'DELETE FROM TestArgumentsOut WHERE TestId = ?'",
        _ps_param("p1", "delTestId", "Var"),
        "    $cmd.ExecuteNonQuery() | Out-Null",
        "",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'DELETE FROM TestList WHERE TestListId = ?'",
        _ps_param("p1", "delTestId", "Var"),
        "    $cmd.ExecuteNonQuery() | Out-Null",
        f"    Write-Host 'Deleted test {test_num} (Id=' $delTestId ')'",
        "} else {",
        "    $reader.Close()",
        "    $oldSeqPos = -1",
        f"    Write-Host 'Test {test_num} not found in DB (new insert)'",
        "}",
        "",
    ]


def generate_insert_ps(test_num, testlist_row, steps, varin_all, varout_all,
                        localvars, seqlink, lines):
    """Generate PS to insert a test from CSV data."""

    # --- Ensure lookups exist ---
    lines += [
        "# Ensure Ohm unit exists",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'SELECT COUNT(*) FROM UnitList WHERE Name = ?'",
        _ps_param("p1", "Ohm"),
        "$ohmCount = $cmd.ExecuteScalar()",
        "if ($ohmCount -eq 0) {",
        "    $cmd2 = $conn.CreateCommand()",
        "    $cmd2.Transaction = $trans",
        "    $cmd2.CommandText = 'INSERT INTO UnitList (Name, Pos) VALUES (?, ?)'",
        _ps_param("p1", "Ohm"),
        _ps_param("p2", "10", "Int32"),
        "    $cmd2.ExecuteNonQuery() | Out-Null",
        "}",
        "",
        "# Ensure SequenceList exists",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'SELECT COUNT(*) FROM SequenceList WHERE SequenceListId = 1'",
        "if ([int]$cmd.ExecuteScalar() -eq 0) {",
        "    $cmd2 = $conn.CreateCommand()",
        "    $cmd2.Transaction = $trans",
        "    $cmd2.CommandText = 'INSERT INTO SequenceList (SequenceListId, Name, DefaultSequence, UpdateDate, IncludeInSequenceSelection, Pos, ParentId, SequenceType) VALUES (1, ''YAHAB_ATP'', 1, Now(), 1, 0, 0, 0)'",
        "    $cmd2.ExecuteNonQuery() | Out-Null",
        "}",
        "",
    ]

    # --- TestList ---
    r = testlist_row
    lines += [
        f"# Insert TestList for test {test_num}",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'INSERT INTO TestList (DisplayName, TestType, AbortOnFailure, UpdateDate, AssociateWithUUT, SubTest, ExcludeMechanismDisable, DisplayInToolbar, TestNumber, Remark) VALUES (?, 2, 0, Now(), 0, 0, 0, 0, ?, ?)'",
        _ps_param("p1", r["DisplayName"]),
        _ps_param("p2", r["TestNumber"]),
        _ps_param("p3", r["Remark"]),
        "$cmd.ExecuteNonQuery() | Out-Null",
    ]
    lines += _identity_cmd("testId")
    lines += [f"Write-Host 'Created test {test_num} (Id=' $testId ')'", ""]

    # --- LocalVars ---
    lv_id_map = {}  # pos -> PS variable name
    for lv in localvars:
        lv_pos = lv["Pos"]
        safe_name = str(lv["Name"]).replace("'", "''")
        lines += [
            "$cmd = $conn.CreateCommand()",
            "$cmd.Transaction = $trans",
            "$cmd.CommandText = 'INSERT INTO LocalVars (TestId, Name, VarType, VarValue, Pos, VarPrecision, UpdateDate) VALUES (?, ?, 1, ?, ?, 1, Now())'",
            _ps_param("p_testId", "testId", "Var"),
            _ps_param("p_name", safe_name),
            _ps_param("p_val", "0.0"),
            _ps_param("p_pos", str(lv_pos), "Int16"),
            "$cmd.ExecuteNonQuery() | Out-Null",
        ]
        var_name = f"localVarId{lv_pos}"
        lines += _identity_cmd(var_name)
        lv_id_map[str(lv_pos)] = var_name
        lines.append("")

    # --- TestSteps ---
    step_id_map = {}  # pos -> PS variable name
    for step in steps:
        pos = step["Pos"]
        step_var = f"stepId_{pos}"

        # Handle SubTest: resolve SubTestId at runtime
        sub_test_num = step.get("SubTestNum", "0")
        is_subtest = str(step.get("StepType", "0")) == "13"

        if is_subtest and sub_test_num and str(sub_test_num) != "0":
            lines += [
                f"# Resolve SubTestId for test {sub_test_num}",
                "$cmd = $conn.CreateCommand()",
                "$cmd.Transaction = $trans",
                "$cmd.CommandText = 'SELECT TestListId, DisplayName FROM TestList WHERE TestNumber = ?'",
                _ps_param("p_subNum", str(sub_test_num)),
                "$reader = $cmd.ExecuteReader()",
                "if ($reader.Read()) {",
                "    $subTestId = [int]$reader['TestListId']",
                "    $subTestName = $reader['DisplayName'].ToString()",
                "} else {",
                f"    $subTestId = 0",
                f"    $subTestName = 'TEST_{sub_test_num}'",
                "}",
                "$reader.Close()",
                "",
            ]

        # Determine NULL fields
        phase_val = "NULL" if step["StepPhase"] == "NULL" else step["StepPhase"]
        cond_val = "NULL" if step["Condition"] == "NULL" else step["Condition"]

        lines += [
            f"# Step {pos}: {str(step['StepName'])[:50]}",
            "$cmd = $conn.CreateCommand()",
            "$cmd.Transaction = $trans",
            "$cmd.CommandText = 'INSERT INTO TestSteps ("
            "StepActive, TestId, StepName, DllPath, ClassName, FunctionName, "
            "RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, "
            "InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, "
            "StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, "
            "CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, "
            "SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, "
            "FailureMessage, FullFunctionName, LogMode, AddCaption2Report, "
            "EnableExclude, ConsiderErrorAsDone, "
            "RepeatStepUntilValueInCriteriaNumOfRepeatitions, "
            "RepeatStepUntilValueInCriteriaDelay, "
            "ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, "
            "ClassVariableType, ClassVariableId, HelpFileLink"
            ") VALUES ("
            "?, ?, ?, ?, ?, ?, "
            "0, 0, "
            "0, ?, 0, Now(), ?, "
            "?, ?, NULL, NULL, ?, "
            "?, ?, ?, "
            "0, 0, 63, "
            "?, ?, 0, ?, "
            "1, 0, "
            "1, 0.1, "
            "6, 0, "
            "6, 0, ?)'",
        ]
        lines.append(_ps_param("p_active", str(step["StepActive"]), "Byte"))
        lines.append(_ps_param("p_testId", "testId", "Var"))

        # Step name: use resolved SubTest name if applicable
        if is_subtest and sub_test_num and str(sub_test_num) != "0":
            lines.append("$cmd.Parameters.AddWithValue('p_name', $subTestName) | Out-Null")
        else:
            lines.append(_ps_param("p_name", step["StepName"]))

        lines.append(_ps_param("p_dll", step["DllPath"]))
        lines.append(_ps_param("p_class", step["ClassName"]))
        lines.append(_ps_param("p_func", step["FunctionName"]))
        lines.append(_ps_param("p_pos", str(pos), "Int16"))
        lines.append(_ps_param("p_stepType", str(step["StepType"]), "Int16"))
        lines.append(_ps_param("p_stepNum", str(step.get("StepNumber", ""))))
        lines.append(_ps_param("p_flow", str(step.get("FlowControlSteps", ""))))

        if is_subtest and sub_test_num and str(sub_test_num) != "0":
            lines.append("$cmd.Parameters.AddWithValue('p_subTestId', $subTestId) | Out-Null")
        else:
            lines.append(_ps_param("p_subTestId", str(sub_test_num), "Int32"))

        lines.append(_ps_param("p_comp", str(step.get("CompilationFileName", ""))))
        lines.append(_ps_param("p_diagActive", step["DiagnosticRemarkActive"], "Boolean"))
        lines.append(_ps_param("p_diag", step["DiagnosticRemark"]))
        lines.append(_ps_param("p_failMsg", "Step failed."))
        lines.append(_ps_param("p_fullFunc", step["FullFunctionName"]))
        lines.append(_ps_param("p_caption", str(step["AddCaption2Report"]), "Byte"))
        lines.append(_ps_param("p_help", ""))
        lines += [
            "$cmd.ExecuteNonQuery() | Out-Null",
        ]
        lines += _identity_cmd(step_var)
        step_id_map[str(pos)] = step_var
        lines.append("")

    # --- StepVariablesIn ---
    for vi in varin_all:
        step_pos = vi["StepPos"]
        step_var = step_id_map.get(str(step_pos), "0")
        gv_id = vi.get("GlobalVarId", "")
        lv_pos = vi.get("LocalVarPos", "")

        if gv_id and str(gv_id) != "":
            # GlobalVar input
            lines += [
                "$cmd = $conn.CreateCommand()",
                "$cmd.Transaction = $trans",
                "$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, GlobalVarId, VarUnit, VarPrecision, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 0, 2, Now())'",
                _ps_param("p_stepId", step_var, "Var"),
                _ps_param("p_name", vi["Name"]),
                _ps_param("p_disp", vi["DisplayName"]),
                _ps_param("p_val", vi["VarValue"]),
                _ps_param("p_type", vi["VarTypeName"]),
                _ps_param("p_gvId", str(gv_id), "Int32"),
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]
        elif lv_pos and str(lv_pos) != "":
            # LocalVar input
            lv_var = lv_id_map.get(str(lv_pos), "0")
            lines += [
                "$cmd = $conn.CreateCommand()",
                "$cmd.Transaction = $trans",
                "$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, LocalVarId, VarUnit, VarPrecision, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, 2, Now())'",
                _ps_param("p_stepId", step_var, "Var"),
                _ps_param("p_name", vi["Name"]),
                _ps_param("p_disp", vi["DisplayName"]),
                _ps_param("p_val", vi["VarValue"]),
                _ps_param("p_type", vi["VarTypeName"]),
                _ps_param("p_lvId", lv_var, "Var"),
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]
        else:
            # Basic input (no var linking)
            lines += [
                "$cmd = $conn.CreateCommand()",
                "$cmd.Transaction = $trans",
                "$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'",
                _ps_param("p_stepId", step_var, "Var"),
                _ps_param("p_name", vi["Name"]),
                _ps_param("p_disp", vi["DisplayName"]),
                _ps_param("p_val", vi["VarValue"]),
                _ps_param("p_type", vi["VarTypeName"]),
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]

    # --- StepVariablesOut ---
    for vo in varout_all:
        step_pos = vo["StepPos"]
        step_var = step_id_map.get(str(step_pos), "0")
        gv_id = vo.get("GlobalVarId", "")
        lv_pos = vo.get("LocalVarPos", "")
        comp = int(vo.get("VarComparisonTypes", 0))

        # Build the value for VarMins/VarMaxs
        mins_val = vo.get("VarMins", "")
        maxs_val = vo.get("VarMaxs", "")

        # Determine LocalVarId PS variable
        lv_var = ""
        if lv_pos and str(lv_pos) != "":
            lv_var = lv_id_map.get(str(lv_pos), "")

        # Build INSERT with ALL required fields (no NULLs for critical fields)
        has_gv = gv_id and str(gv_id) != ""
        has_lv = lv_var != ""

        # Columns and values
        cols = ("StepId, Name, DisplayName, VarTypeName, "
                "VarMins, VarMaxs, VarComparisonTypes, "
                "MinPhrase, MaxPhrase, "
                "MinPhraseCompilationFileName, MaxPhraseCompilationFileName, "
                "VarMinsCriteriaVars, VarMaxsCriteriaVars, "
                "Record, CompactReport, StatusReport, VarVisible, VarPrecision, "
                "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, "
                "LoopCondition, VarDescription, VarUnit")

        if has_gv:
            cols += ", GlobalVarId"
        if has_lv:
            cols += ", LocalVarId"
        cols += ", UpdateDate"

        placeholders = ("?, ?, ?, ?, "
                       "?, ?, ?, "
                       "?, ?, "
                       "?, ?, "
                       "0, 0, "
                       "?, ?, ?, ?, 2, "
                       "10, ?, 0, 0, "
                       "0, ?, ?")
        if has_gv:
            placeholders += ", ?"
        if has_lv:
            placeholders += ", ?"
        placeholders += ", Now()"

        lines += [
            "$cmd = $conn.CreateCommand()",
            "$cmd.Transaction = $trans",
            f"$cmd.CommandText = 'INSERT INTO StepVariablesOut ({cols}) VALUES ({placeholders})'",
            _ps_param("p_stepId", step_var, "Var"),
            _ps_param("p_name", vo["Name"]),
            _ps_param("p_disp", vo["DisplayName"]),
            _ps_param("p_type", vo["VarTypeName"]),
        ]

        # VarMins/VarMaxs — could be numeric or string
        if mins_val != "" and mins_val is not None:
            lines.append(_ps_param("p_mins", str(mins_val)))
        else:
            lines.append("$cmd.Parameters.AddWithValue('p_mins', [DBNull]::Value) | Out-Null")
        if maxs_val != "" and maxs_val is not None:
            lines.append(_ps_param("p_maxs", str(maxs_val)))
        else:
            lines.append("$cmd.Parameters.AddWithValue('p_maxs', [DBNull]::Value) | Out-Null")

        lines.append(_ps_param("p_comp", str(comp), "Int32"))
        lines.append(_ps_param("p_minPh", "NA"))
        lines.append(_ps_param("p_maxPh", "NA"))
        lines.append(_ps_param("p_minPhFile", "NA"))
        lines.append(_ps_param("p_maxPhFile", "NA"))
        lines.append(_ps_param("p_record", str(vo.get("Record", 0)), "Int32"))
        lines.append(_ps_param("p_compact", str(vo.get("CompactReport", 0)), "Int32"))
        lines.append(_ps_param("p_status", str(vo.get("StatusReport", 0)), "Int32"))
        lines.append(_ps_param("p_visible", str(vo.get("VarVisible", 1)), "Int32"))
        lines.append(_ps_param("p_isRet", str(vo.get("IsReturnValue", 0)), "Int32"))
        lines.append(_ps_param("p_varDesc", ""))
        lines.append(_ps_param("p_unit", str(vo.get("VarUnit", 0)), "Int32"))

        if has_gv:
            lines.append(_ps_param("p_gvId", str(gv_id), "Int32"))
        if has_lv:
            lines.append(_ps_param("p_lvId", lv_var, "Var"))

        lines += ["$cmd.ExecuteNonQuery() | Out-Null", ""]

    # --- SequenceTestsLink ---
    lines += [
        "# SequenceTestsLink",
        "if ($oldSeqPos -ge 0) {",
        "    $seqPos = $oldSeqPos",
        "} else {",
        "    $cmd = $conn.CreateCommand()",
        "    $cmd.Transaction = $trans",
        "    $cmd.CommandText = 'SELECT MAX(Pos) FROM SequenceTestsLink WHERE SequenceId = 1'",
        "    $maxPos = $cmd.ExecuteScalar()",
        "    if ($maxPos -is [DBNull]) { $seqPos = 0 } else { $seqPos = [int]$maxPos + 1 }",
        "}",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'INSERT INTO SequenceTestsLink (SequenceId, TestId, Pos, UpdateDate, TestDisplayName) VALUES (1, ?, ?, Now(), ?)'",
        _ps_param("p_testId", "testId", "Var"),
        _ps_param("p_pos", "seqPos", "Var"),
        _ps_param("p_name", seqlink.get("TestDisplayName", "")),
        "$cmd.ExecuteNonQuery() | Out-Null",
        f"Write-Host 'Inserted test {test_num} with' {len(steps)} 'steps at seq pos' $seqPos",
        "",
    ]


def run_powershell(script_content):
    """Execute a PowerShell script using 32-bit PS."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".ps1", delete=False,
                                      encoding="utf-8") as f:
        f.write(script_content)
        script_path = f.name

    try:
        result = subprocess.run(
            [PS32, "-ExecutionPolicy", "Bypass", "-File", script_path],
            capture_output=True, text=True, timeout=300
        )
        if result.stdout:
            print(result.stdout)
        if result.stderr:
            print("STDERR:", result.stderr)
        return result.returncode
    finally:
        Path(script_path).unlink(missing_ok=True)


def main():
    args = sys.argv[1:]

    # Parse flags
    force = "--force" in args
    dry_run = "--dry-run" in args
    db_path = None
    for i, a in enumerate(args):
        if a == "--db" and i + 1 < len(args):
            db_path = Path(args[i + 1])

    if not db_path:
        print("ERROR: --db <path> is required")
        print("Usage: python csv_to_db.py --db path/to/output.data [--force]")
        return 1

    if not db_path.exists():
        print(f"ERROR: DB file not found: {db_path}")
        return 1

    # Read all CSVs
    print(f"Reading CSVs from {CSV_DIR}/")
    testlist = read_csv("TestList.csv")
    teststeps = read_csv("TestSteps.csv")
    varin = read_csv("StepVariablesIn.csv")
    varout = read_csv("StepVariablesOut.csv")
    localvars = read_csv("LocalVars.csv")
    seqlinks = read_csv("SequenceTestsLink.csv")

    if not testlist:
        print("ERROR: No test data in CSVs")
        return 1

    test_nums = [r["TestNumber"] for r in testlist]
    print(f"Found {len(testlist)} tests: {', '.join(test_nums)}")
    print(f"Total: {len(teststeps)} steps, {len(varin)} inputs, {len(varout)} outputs")
    print(f"Target DB: {db_path}")
    print()

    # Build PowerShell script
    lines = [
        "# V4 Pipeline — CSV to DB import",
        f"# Generated: {datetime.now().isoformat()}",
        f"# Tests: {', '.join(test_nums)}",
        "",
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{db_path.resolve()}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "$conn.Open()",
        "Write-Host 'Connected to database!'",
        "",
        "$trans = $conn.BeginTransaction()",
        "",
    ]

    # Process each test
    for tl_row in testlist:
        test_num = tl_row["TestNumber"]

        # Filter rows for this test
        t_steps = [r for r in teststeps if r["TestNumber"] == test_num]
        t_varin = [r for r in varin if r["TestNumber"] == test_num]
        t_varout = [r for r in varout if r["TestNumber"] == test_num]
        t_lvars = [r for r in localvars if r["TestNumber"] == test_num]
        t_seqlink = next((r for r in seqlinks if r["TestNumber"] == test_num), {})

        if force:
            generate_delete_ps(test_num, lines)

        generate_insert_ps(test_num, tl_row, t_steps, t_varin, t_varout,
                           t_lvars, t_seqlink, lines)

    # Commit and close
    lines += [
        "$trans.Commit()",
        "$conn.Close()",
        "Write-Host 'All tests inserted successfully!'",
    ]

    script = "\n".join(lines)

    if dry_run:
        print("=== DRY RUN — PowerShell script: ===")
        # Just show summary, not full script
        for tl_row in testlist:
            tn = tl_row["TestNumber"]
            n_steps = len([r for r in teststeps if r["TestNumber"] == tn])
            n_in = len([r for r in varin if r["TestNumber"] == tn])
            n_out = len([r for r in varout if r["TestNumber"] == tn])
            print(f"  Test {tn}: {tl_row['DisplayName']} — {n_steps} steps, {n_in} inputs, {n_out} outputs")
        print("\nNo changes made (dry-run).")
        return 0

    print("Executing PowerShell import...")
    rc = run_powershell(script)
    if rc != 0:
        print(f"ERROR: PowerShell exited with code {rc}")
        return 1

    print("\nDone!")
    return 0


if __name__ == "__main__":
    sys.exit(main())
