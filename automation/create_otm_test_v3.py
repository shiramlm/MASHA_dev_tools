"""
create_otm_test.py - Create OTM tests by writing directly to the Access database.

Reads parsed test JSON recipes (from automation/tests/) and inserts them into
the OTM TestsDefinitions.data Access database.

Since the database is Jet 4.0 (32-bit) and Python is 64-bit, this script
generates a PowerShell script and executes it with 32-bit PowerShell.

Usage:
    python create_otm_test.py 31              # Create test 31
    python create_otm_test.py 31 32 33        # Create multiple tests
    python create_otm_test.py --all           # Create all parsed tests
    python create_otm_test.py 31 --dry-run    # Show SQL without executing
    python create_otm_test.py --list          # List existing tests in DB

Target database:
    Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data
"""

import json
import os
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

# --- Configuration ---
BASE_DIR = Path(__file__).resolve().parent.parent
AUTOMATION_DIR = Path(__file__).resolve().parent
TESTS_DIR = AUTOMATION_DIR / "tests"
MAPPING_FILE = AUTOMATION_DIR / "function_mapping.json"
TOLERANCE_FILE = AUTOMATION_DIR / "tolerance_mapping.json"
SEQUENCE_NAMES_FILE = AUTOMATION_DIR / "all_sequence_names_en.json"

# Database paths
DB_DIR = BASE_DIR / "Orion" / "OTM" / "DB" / "UUTs" / "YAHAB"
DB_FILE = DB_DIR / "YAHAB_TestsDefinitions.data"

# OTM DLL path as it appears on the target machine
OTM_DLL_PATH = r"\MASHA\MASHA_Wrapper.dll"

# Database password (extracted from SystemSteps.dll)
DB_PASSWORD = "Y8&j3*Eq7!OsN#"

# 32-bit PowerShell path
PS32_PATH = r"C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"

# OTM namespace
NAMESPACE = "MASHA_Wrapper"

# Step type constants (from SystemSteps.xml)
STEP_TYPE_NORMAL = 0
STEP_TYPE_FLOW_CONTROL = 1

# Functions whose C# signature returns a value (e.g. public double DMM_READ())
# rather than using an out parameter (e.g. public void PS_READ(string, out double result)).
# OTM represents return values as Name="<-- RetVal", Type="Double" (no & suffix).
# Confirmed from working DEMO test (TestId=23) in reference DB.
RETURN_VALUE_FUNCTIONS = {"DMM_READ"}

# Screen number to operator message mapping (from TR_yahab and sequence_names.txt)
# IN KEY screens pause for operator action; NO STOP screens are status-only
SCREEN_MESSAGES = {
    "15": "status display",
    "40": "connect input voltage 24V to J8, switch ON (גע)",
    "41": "switch OFF (תק)",
    "44": "connect cables",
    "49": "disconnect cables",
    "50": "status display",
    "82": "gyro elevation control setup",
    "83": "gyro azimuth control setup",
}

# System step: Set Timer (injected after idr step in every test)
SET_TIMER_STEP = {
    "name": "Set Timer",
    "dll": r"\SystemSteps\SystemSteps.dll",
    "class": "TestExecutive.TimeManager",
    "function": "SetTimer",
    "inputs": [{"name": "timerId", "value": "1", "type": "Int32"}],
    "outputs": [],
    "expected_result": "",
    "tolerance": None,
    "category": "system",
    "diagnostic_remark": "",
}

# Map tolerance units to OTM UnitList IDs
UNIT_MAP = {
    "VOLT": 1,
    "SEC": 4,
    "HZ": 3,
    "%": 7,
    "OHM": -1,  # Dynamic - resolved at runtime via $ohmUnitId PS variable
}


def load_mapping():
    """Load function_mapping.json."""
    with open(MAPPING_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def load_tolerances():
    """Load tolerance_mapping.json."""
    with open(TOLERANCE_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("tolerances", {})


def load_test_recipe(test_num):
    """Load a parsed test JSON recipe."""
    recipe_path = TESTS_DIR / f"{test_num}.json"
    if not recipe_path.exists():
        raise FileNotFoundError(f"Test recipe not found: {recipe_path}")
    with open(recipe_path, "r", encoding="utf-8") as f:
        return json.load(f)


def escape_sql(value):
    """Escape a string value for SQL insertion."""
    if value is None:
        return "NULL"
    s = str(value).replace("'", "''")
    return f"'{s}'"


def _resolve_tolerance(expected_result, tolerances):
    """Resolve a tolerance name to numeric min/max/unit values."""
    if not expected_result or expected_result == "OK":
        return None
    tol = tolerances.get(expected_result)
    if not tol:
        return None
    try:
        tol_min = float(tol["lower"])
        tol_max = float(tol["upper"])
    except (ValueError, TypeError):
        return None
    units = tol.get("units", "")
    unit_id = UNIT_MAP.get(units, 0)
    return {"min": tol_min, "max": tol_max, "units": units, "unit_id": unit_id}


def _otm_output_type(dll_type, is_return_value=False):
    """Map DLL output parameter type to OTM VarTypeName.

    Return-value functions (DMM_READ): 'double' -> 'Double' (no & suffix)
    Out-parameter functions (PS_READ): 'double' -> 'Double&'
    """
    t = dll_type.lower()
    suffix = "" if is_return_value else "&"
    if "double" in t:
        return f"Double{suffix}"
    if "int" in t:
        return f"Int32{suffix}"
    if "bool" in t:
        return "Boolean"
    return "String"


def build_test_sql(test_num, recipe, mapping, tolerances=None):
    """Build SQL statements to insert a complete test into the OTM database.

    Returns a list of (description, sql_statement) tuples.
    """
    statements = []
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    functions_map = mapping.get("functions", {})

    # Use test_purpose as DisplayName if available, otherwise TEST_{num}
    test_purpose = recipe.get("test_purpose", "")
    if test_purpose and len(test_purpose) > 3 and not test_purpose.startswith("*"):
        test_name = test_purpose
        remark = test_purpose
    else:
        test_name = f"TEST_{test_num}"
        # Find first meaningful remark
        remark = ""
        for step in recipe.get("steps", []):
            if step.get("function") == "remark":
                r = step.get("params", {}).get("param1", "")
                if r and len(r) > 5 and not r.startswith("-") and not r.startswith("*") and not r.startswith("="):
                    remark = r
                    break

    # 1. Insert into TestList
    statements.append((
        f"Create test '{test_name}'",
        f"INSERT INTO TestList (DisplayName, TestType, AbortOnFailure, UpdateDate, "
        f"AssociateWithUUT, SubTest, ExcludeMechanismDisable, DisplayInToolbar, "
        f"TestNumber, Remark) VALUES ("
        f"{escape_sql(test_name)}, 2, 0, {escape_sql(now)}, "
        f"0, 0, 0, 0, "
        f"{escape_sql(str(test_num))}, {escape_sql(remark)})"
    ))

    # 2. Get new TestId (we'll use SELECT @@IDENTITY in PowerShell)
    # For now, build step insertion using placeholder $testId

    # 3. Build steps
    # wrapper -> active step with DLL/Class/Function
    # wrapper_pending -> inactive step with params pre-filled
    # otm_flow -> remarks, delays, push_param buffer

    # Pre-pass: build DMM_READ caption map from preceding remarks.
    # This ensures each DMM_READ gets the correct signal name regardless of
    # intermediate wrapper steps (like CON_MAT) that would drain the remark buffer.
    dmm_read_captions = {}  # line_number -> signal_name
    _last_remark = ""
    for step in recipe.get("steps", []):
        func = step.get("function", "")
        if func == "remark":
            text = step.get("params", {}).get("param1", "").strip()
            if text and not text.startswith("-") and not text.startswith("=") and not text.startswith("*"):
                _last_remark = text
        elif func.upper() == "DMM_READ":
            if _last_remark:
                dmm_read_captions[step.get("line")] = _last_remark

    pos = 0
    steps_data = []
    push_param_buffer = []  # Accumulates params from push_param calls
    remark_buffer = []  # Accumulates remarks to attach to next real step

    for step in recipe.get("steps", []):
        func_name = step.get("function", "")
        category = step.get("category", "unknown")

        if category == "wrapper":
            # This step calls a wrapper DLL function
            cls = step.get("class", "")
            method = step.get("method", func_name)
            result = step.get("result", "")
            otm_inst = step.get("otm_instruction", {})

            full_class = otm_inst.get("class", f"{NAMESPACE}.{cls}")
            dll = OTM_DLL_PATH
            func = otm_inst.get("function", method)

            # Merge push_param buffer into inputs
            inputs = list(otm_inst.get("inputs", []))
            if push_param_buffer:
                pushed_inputs = [{"name": f"pushed_p{i+1}", "value": v}
                                 for i, v in enumerate(push_param_buffer)]
                inputs = pushed_inputs + inputs
                push_param_buffer = []

            # Drain remark buffer
            diag_remark = " | ".join(remark_buffer) if remark_buffer else ""
            remark_buffer = []

            expected = otm_inst.get("expected_result", result)
            tolerance = _resolve_tolerance(expected, tolerances or {})

            # DMM_READ: use pre-built caption map (resolves signal name from preceding remark)
            is_dmm_read = func.upper() == "DMM_READ" if func else False
            if is_dmm_read and step.get("line") in dmm_read_captions:
                effective_remark = dmm_read_captions[step.get("line")]
            else:
                effective_remark = diag_remark

            step_info = {
                "name": func_name,
                "dll": dll,
                "class": full_class,
                "function": func,
                "inputs": inputs,
                "outputs": otm_inst.get("outputs", []),
                "expected_result": expected,
                "tolerance": tolerance,
                "pos": pos,
                "category": "wrapper",
                "diagnostic_remark": effective_remark,
                "add_caption": is_dmm_read,
            }
            steps_data.append(step_info)
            pos += 1

        elif category == "wrapper_pending":
            # Pending wrapper - insert as inactive step with params pre-filled
            raw_params = step.get("params", {})
            result = step.get("result", "")

            # Build inputs from raw_params + push_param buffer
            inputs = []
            if push_param_buffer:
                inputs = [{"name": f"pushed_p{i+1}", "value": v}
                          for i, v in enumerate(push_param_buffer)]
                push_param_buffer = []
            for key in sorted(raw_params.keys()):
                val = raw_params[key]
                if val and val != "EMPTY":
                    inputs.append({"name": key, "value": val})

            # Drain remark buffer
            diag_remark = " | ".join(remark_buffer) if remark_buffer else ""
            remark_buffer = []

            tolerance = _resolve_tolerance(result, tolerances or {})

            # DMM_READ: use pre-built caption map
            is_dmm_read = func_name.upper() == "DMM_READ"
            if is_dmm_read and step.get("line") in dmm_read_captions:
                effective_remark = dmm_read_captions[step.get("line")]
            else:
                effective_remark = diag_remark

            step_info = {
                "name": f"{func_name} [PENDING]",
                "dll": OTM_DLL_PATH,
                "class": "",
                "function": func_name,
                "inputs": inputs,
                "outputs": [],
                "expected_result": result,
                "tolerance": tolerance,
                "pos": pos,
                "category": "pending",
                "diagnostic_remark": effective_remark,
                "add_caption": is_dmm_read,
            }
            steps_data.append(step_info)
            pos += 1

        elif category == "otm_flow":
            if func_name == "push_param":
                # Accumulate params for the next command
                params = step.get("params", {})
                for key in sorted(params.keys()):
                    val = params[key]
                    if val and val != "EMPTY":
                        push_param_buffer.append(val)

            elif func_name == "remark":
                remark_text = step.get("params", {}).get("param1", "")
                if remark_text and not remark_text.startswith("-") and not remark_text.startswith("=") and not remark_text.startswith("*"):
                    remark_buffer.append(remark_text.strip())
            elif func_name == "screen":
                screen_num = step.get("params", {}).get("param1", "")
                screen_mode = step.get("params", {}).get("param2", "")
                msg = SCREEN_MESSAGES.get(screen_num, f"screen {screen_num}")

                if screen_mode == "IN KEY":
                    # Operator must acknowledge - create a visible step
                    diag_remark = " | ".join(remark_buffer) if remark_buffer else ""
                    remark_buffer = []
                    step_info = {
                        "name": f"Operator: {msg}",
                        "dll": "",
                        "class": "",
                        "function": "",
                        "inputs": [],
                        "outputs": [],
                        "expected_result": "",
                        "pos": pos,
                        "category": "operator_message",
                        "diagnostic_remark": diag_remark if diag_remark else msg,
                    }
                    steps_data.append(step_info)
                    pos += 1
                else:
                    # NO STOP - just add to remark buffer as context
                    if msg and msg != "status display":
                        remark_buffer.append(msg)

            elif func_name == "delay":
                unit = step.get("params", {}).get("param1", "SEC")
                val = step.get("params", {}).get("param2", "1")
                # Drain remark buffer
                diag_remark = " | ".join(remark_buffer) if remark_buffer else ""
                remark_buffer = []

                step_info = {
                    "name": f"Delay {val} {unit}",
                    "dll": "",
                    "class": "",
                    "function": "",
                    "inputs": [],
                    "outputs": [],
                    "expected_result": "",
                    "pos": pos,
                    "category": "delay",
                    "diagnostic_remark": diag_remark,
                }
                steps_data.append(step_info)
                pos += 1

    # Inject Set Timer system step after idr (or at position 0 if not found)
    insert_pos = 0
    for i, sd in enumerate(steps_data):
        if sd["name"] == "idr":
            insert_pos = i + 1
            break
    timer_step = dict(SET_TIMER_STEP, pos=insert_pos)
    steps_data.insert(insert_pos, timer_step)
    # Renumber positions
    for i, sd in enumerate(steps_data):
        sd["pos"] = i

    return statements, steps_data


def _sanitize_for_ps(s):
    """Remove or replace characters that break PowerShell string parsing."""
    if s is None:
        return ""
    s = str(s)
    # Replace Hebrew and non-ASCII chars with ASCII description
    result = []
    for ch in s:
        if ord(ch) < 128:
            result.append(ch)
        else:
            result.append("?")
    return "".join(result)


def _sql_escape(s):
    """Escape a string for SQL single-quoted strings."""
    if s is None:
        return ""
    return str(s).replace("'", "''")


def _ps_add_param(lines, name, value, param_type="String"):
    """Add an OleDb parameter to the current command."""
    if param_type == "Int32":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [int]{value}) | Out-Null")
    elif param_type == "Int16":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [int16]{value}) | Out-Null")
    elif param_type == "Byte":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [byte]{value}) | Out-Null")
    elif param_type == "Boolean":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [bool]${value}) | Out-Null")
    elif param_type == "Double":
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', [double]{value}) | Out-Null")
    elif param_type == "Var":
        # Variable reference - use PS variable directly
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', ${value}) | Out-Null")
    else:
        # String - escape for PS single-quoted string
        safe = str(value).replace("'", "''")
        lines.append(f"$cmd.Parameters.AddWithValue('{name}', '{safe}') | Out-Null")


def _build_identity_cmd(lines, var_name, use_transaction=True):
    """Helper to get @@IDENTITY into a variable."""
    lines.append("$cmd = $conn.CreateCommand()")
    if use_transaction:
        lines.append("$cmd.Transaction = $trans")
    # Use here-string to avoid @@ parsing issues
    lines.append("$cmd.CommandText = 'SELECT' + ' @@IDENTITY'")
    lines.append(f"${var_name} = $cmd.ExecuteScalar()")


def generate_powershell_script(test_num, recipe, mapping, dry_run=False, tolerances=None, seq_pos=None, seq_names=None):
    """Generate a PowerShell script that inserts a test into the Access DB."""
    statements, steps_data = build_test_sql(test_num, recipe, mapping, tolerances)

    # Test name: {num}_{EnglishName} from sequence_names, fallback to test_purpose
    en_name = None
    if seq_names and str(test_num) in seq_names:
        en_name = seq_names[str(test_num)].get("name_en", "")
    if en_name:
        test_name = f"{test_num}_{en_name}"
        remark = en_name
    else:
        test_purpose = recipe.get("test_purpose", "")
        if test_purpose and len(test_purpose) > 3 and not test_purpose.startswith("*"):
            test_name = f"{test_num}_{_sanitize_for_ps(test_purpose)}"
            remark = _sanitize_for_ps(test_purpose)
        else:
            test_name = f"TEST_{test_num}"
            remark = ""
            for step in recipe.get("steps", []):
                if step.get("function") == "remark":
                    r = step.get("params", {}).get("param1", "")
                    if r and len(r) > 5 and not r.startswith("-") and not r.startswith("*") and not r.startswith("="):
                        remark = _sanitize_for_ps(r)
                        break

    lines = [
        "# Auto-generated OTM test insertion script",
        f"# Test: {test_name} #{test_num} (from TXT_OUTPUT/{test_num}.txt)",
        f"# Generated: {datetime.now().isoformat()}",
        "",
    ]

    # Use single-quoted strings throughout to avoid PS variable interpolation
    lines += [
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{DB_FILE}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "",
    ]

    if dry_run:
        lines.append("# DRY RUN - showing SQL only")
        lines.append("Write-Host '=== DRY RUN ==='")
        for sd in steps_data:
            safe_name = _sanitize_for_ps(sd["name"])[:50]
            diag = _sanitize_for_ps(sd.get('diagnostic_remark', ''))
            diag_str = f' [Remark: {diag[:40]}]' if diag else ''
            lines.append(f"Write-Host 'STEP {sd['pos']}: [{sd['category']}] {safe_name} -> Class={sd['class']} Func={sd['function']}{diag_str}'")
            for inp in sd.get("inputs", []):
                lines.append(f"Write-Host '  IN: {inp.get('name', '?')}={_sanitize_for_ps(str(inp.get('value', '?')))}'")
            for out in sd.get("outputs", []):
                lines.append(f"Write-Host '  OUT: {out.get('name', '?')} ({out.get('type', '?')})'")
            tol = sd.get("tolerance")
            if tol:
                lines.append(f"Write-Host '  LIMITS: {tol['min']} .. {tol['max']} {tol['units']}'")
            elif sd.get("expected_result") and sd["expected_result"] != "OK":
                lines.append(f"Write-Host '  EXPECTED: {_sanitize_for_ps(sd['expected_result'])} (unresolved)'")
    else:
        lines += [
            "$conn.Open()",
            "Write-Host 'Connected to database!'",
            "",
            "# Check if test already exists (by TestNumber)",
            "$cmd = $conn.CreateCommand()",
            "$cmd.CommandText = 'SELECT COUNT(*) FROM TestList WHERE TestNumber = ?'",
            f"$cmd.Parameters.AddWithValue('p1', '{test_num}') | Out-Null",
            "$existing = $cmd.ExecuteScalar()",
            "if ($existing -gt 0) {",
            f"    Write-Host 'ERROR: Test #{test_num} already exists! Delete it first.'",
            "    $conn.Close()",
            "    exit 1",
            "}",
            "",
            "# Ensure Ohm unit exists in UnitList",
            "$cmd = $conn.CreateCommand()",
            "$cmd.CommandText = 'SELECT COUNT(*) FROM UnitList WHERE Name = ?'",
            "$cmd.Parameters.AddWithValue('p1', 'Ohm') | Out-Null",
            "$ohmCount = $cmd.ExecuteScalar()",
            "if ($ohmCount -eq 0) {",
            "    $cmd2 = $conn.CreateCommand()",
            "    $cmd2.CommandText = 'INSERT INTO UnitList (Name, Pos) VALUES (?, ?)'",
            "    $cmd2.Parameters.AddWithValue('p1', 'Ohm') | Out-Null",
            "    $cmd2.Parameters.AddWithValue('p2', [int]10) | Out-Null",
            "    $cmd2.ExecuteNonQuery() | Out-Null",
            "    Write-Host 'Added Ohm unit to UnitList'",
            "}",
            "$cmd = $conn.CreateCommand()",
            "$cmd.CommandText = 'SELECT UnitListId FROM UnitList WHERE Name = ?'",
            "$cmd.Parameters.AddWithValue('p1', 'Ohm') | Out-Null",
            "$ohmUnitId = [byte]$cmd.ExecuteScalar()",
            "",
            "# Begin transaction",
            "$trans = $conn.BeginTransaction()",
            "",
            "# Insert test into TestList",
            "$cmd = $conn.CreateCommand()",
            "$cmd.Transaction = $trans",
            "$cmd.CommandText = 'INSERT INTO TestList (DisplayName, TestType, AbortOnFailure, UpdateDate, AssociateWithUUT, SubTest, ExcludeMechanismDisable, DisplayInToolbar, TestNumber, Remark) VALUES (?, 2, 0, Now(), 0, 0, 0, 0, ?, ?)'",
        ]
        _ps_add_param(lines, "p1", test_name)
        _ps_add_param(lines, "p2", str(test_num))
        _ps_add_param(lines, "p3", remark)
        lines += [
            "$cmd.ExecuteNonQuery() | Out-Null",
            "",
        ]

        # Get new TestId
        _build_identity_cmd(lines, "testId")
        lines.append("Write-Host ('Created test ' + $testId.ToString() + ': " + test_name + "')")
        lines.append("")

        # Insert steps
        for sd in steps_data:
            step_active = 1 if sd["category"] != "pending" else 0
            step_name = _sanitize_for_ps(sd["name"])
            dll = sd["dll"]
            cls = sd["class"]
            func = sd["function"]
            pos = sd["pos"]

            safe_comment = _sanitize_for_ps(sd["name"])[:50]
            lines.append(f"# Step {pos}: {safe_comment}")

            # Use parameterized INSERT with all required fields
            lines += [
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
                "0, ?, 0, Now(), 0, "
                "?, ?, NULL, NULL, 0, "
                "?, ?, ?, "
                "0, 0, 63, "
                "?, ?, 0, ?, "
                "1, 0, "
                "1, 0.1, "
                "6, 0, "
                "6, 0, ?)'",
            ]
            _ps_add_param(lines, "p_active", step_active, "Byte")
            _ps_add_param(lines, "p_testId", "testId", "Var")
            _ps_add_param(lines, "p_name", step_name)
            _ps_add_param(lines, "p_dll", dll)
            _ps_add_param(lines, "p_class", cls)
            _ps_add_param(lines, "p_func", func)
            _ps_add_param(lines, "p_pos", pos, "Int16")
            _ps_add_param(lines, "p_stepNum", "")
            _ps_add_param(lines, "p_flow", "")
            # StepPhase and Condition are NULL literals in SQL (not parameterized)
            _ps_add_param(lines, "p_comp", "")
            diag_remark = sd.get("diagnostic_remark", "")
            diag_active = "True" if diag_remark else "False"
            _ps_add_param(lines, "p_diagActive", diag_active, "Boolean")
            _ps_add_param(lines, "p_diag", _sanitize_for_ps(diag_remark))
            _ps_add_param(lines, "p_failMsg", "Step failed.")
            _ps_add_param(lines, "p_fullFunc", f"{func}()" if func else "")
            add_caption = 1 if sd.get("add_caption") else 0
            _ps_add_param(lines, "p_caption", add_caption, "Byte")
            _ps_add_param(lines, "p_help", "")
            lines += [
                "$cmd.ExecuteNonQuery() | Out-Null",
                "",
            ]

            # Get step ID
            _build_identity_cmd(lines, "stepId")
            lines.append("")

            # Insert input variables for this step
            for i, inp in enumerate(sd.get("inputs", [])):
                inp_name = inp.get("name", f"param{i+1}")
                inp_value = _sanitize_for_ps(str(inp.get("value", "")))
                inp_type = inp.get("type", "String")

                lines += [
                    "$cmd = $conn.CreateCommand()",
                    "$cmd.Transaction = $trans",
                    "$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'",
                ]
                _ps_add_param(lines, "p_stepId", "stepId", "Var")
                _ps_add_param(lines, "p_name", inp_name)
                _ps_add_param(lines, "p_disp", inp_name)
                _ps_add_param(lines, "p_val", inp_value)
                _ps_add_param(lines, "p_type", inp_type)
                lines += [
                    "$cmd.ExecuteNonQuery() | Out-Null",
                    "",
                ]

            # Insert output variables and expected results for this step
            outputs = sd.get("outputs", [])
            expected = sd.get("expected_result", "")
            tolerance = sd.get("tolerance")

            if outputs and tolerance:
                # Merged output: combine DLL output with tolerance criteria + report flags
                # Creates one StepVariablesOut record with criteria, unit, and Full Report + Status Report
                out = outputs[0]
                out_type = out.get("type", "")
                diag = sd.get("diagnostic_remark", "")
                caption = diag if diag else sd["function"].lower()

                func_upper = sd.get("function", "").upper()
                is_ret_val = func_upper in RETURN_VALUE_FUNCTIONS
                out_name = "<-- RetVal" if is_ret_val else out.get("name", "output1")
                var_type_name = _otm_output_type(out_type, is_return_value=is_ret_val)

                has_unit = tolerance.get("unit_id") and tolerance["unit_id"] != 0
                if has_unit:
                    sql_fields = ("StepId, Name, DisplayName, VarTypeName, "
                                  "VarMins, VarMaxs, VarComparisonTypes, VarUnit, "
                                  "Record, CompactReport, StatusReport, VarPrecision, VarVisible, "
                                  "MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, "
                                  "VarMinsCriteriaVars, VarMaxsCriteriaVars, "
                                  "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                                  "UpdateDate")
                    sql_values = "?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, 10, ?, 0, 0, 0, ?, Now()"
                else:
                    sql_fields = ("StepId, Name, DisplayName, VarTypeName, "
                                  "VarMins, VarMaxs, VarComparisonTypes, "
                                  "Record, CompactReport, StatusReport, VarPrecision, VarVisible, "
                                  "MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, "
                                  "VarMinsCriteriaVars, VarMaxsCriteriaVars, "
                                  "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                                  "UpdateDate")
                    sql_values = "?, ?, ?, ?, ?, ?, 1, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, 10, ?, 0, 0, 0, ?, Now()"

                lines += [
                    "$cmd = $conn.CreateCommand()",
                    "$cmd.Transaction = $trans",
                    f"$cmd.CommandText = 'INSERT INTO StepVariablesOut ({sql_fields}) VALUES ({sql_values})'",
                ]
                _ps_add_param(lines, "p_stepId", "stepId", "Var")
                _ps_add_param(lines, "p_name", out_name)
                _ps_add_param(lines, "p_disp", caption)
                _ps_add_param(lines, "p_type", var_type_name)
                _ps_add_param(lines, "p_min", tolerance["min"], "Double")
                _ps_add_param(lines, "p_max", tolerance["max"], "Double")
                if has_unit:
                    if tolerance["unit_id"] == -1:  # Dynamic unit (OHM)
                        _ps_add_param(lines, "p_unit", "ohmUnitId", "Var")
                    else:
                        _ps_add_param(lines, "p_unit", tolerance["unit_id"], "Byte")
                _ps_add_param(lines, "p_record", 1, "Byte")
                _ps_add_param(lines, "p_compactReport", 1, "Byte")
                _ps_add_param(lines, "p_precision", 2, "Byte")
                _ps_add_param(lines, "p_visible", 1, "Byte")
                _ps_add_param(lines, "p_minPhrase", "NA")
                _ps_add_param(lines, "p_maxPhrase", "NA")
                _ps_add_param(lines, "p_minPhraseComp", "NA")
                _ps_add_param(lines, "p_maxPhraseComp", "NA")
                _ps_add_param(lines, "p_isRetVal", 1 if is_ret_val else 0, "Byte")
                _ps_add_param(lines, "p_varDesc", "")
                lines += [
                    "$cmd.ExecuteNonQuery() | Out-Null",
                    "",
                ]

                # Insert any remaining outputs beyond the first
                for i, out in enumerate(outputs[1:], 1):
                    out_name = out.get("name", f"output{i+1}")
                    out_type = out.get("type", "")
                    var_type = _otm_output_type(out_type)
                    lines += [
                        "$cmd = $conn.CreateCommand()",
                        "$cmd.Transaction = $trans",
                        "$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, Record, "
                        "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                        "UpdateDate) VALUES (?, ?, ?, ?, 0, 10, 0, 0, 0, 0, ?, Now())'",
                    ]
                    _ps_add_param(lines, "p_stepId", "stepId", "Var")
                    _ps_add_param(lines, "p_name", out_name)
                    _ps_add_param(lines, "p_disp", out_name)
                    _ps_add_param(lines, "p_type", var_type)
                    _ps_add_param(lines, "p_varDesc", "")
                    lines += [
                        "$cmd.ExecuteNonQuery() | Out-Null",
                        "",
                    ]

            else:
                # Regular outputs without tolerance - insert without criteria
                func_upper = sd.get("function", "").upper()
                is_ret_val = func_upper in RETURN_VALUE_FUNCTIONS
                for i, out in enumerate(outputs):
                    raw_name = out.get("name", f"output{i+1}")
                    out_name = "<-- RetVal" if (is_ret_val and i == 0) else raw_name
                    out_type = out.get("type", "")
                    var_type = _otm_output_type(out_type, is_return_value=(is_ret_val and i == 0))
                    is_ret_byte = 1 if (is_ret_val and i == 0) else 0
                    lines += [
                        "$cmd = $conn.CreateCommand()",
                        "$cmd.Transaction = $trans",
                        "$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, Record, "
                        "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                        "UpdateDate) VALUES (?, ?, ?, ?, 0, 10, ?, 0, 0, 0, ?, Now())'",
                    ]
                    _ps_add_param(lines, "p_stepId", "stepId", "Var")
                    _ps_add_param(lines, "p_name", out_name)
                    _ps_add_param(lines, "p_disp", out_name)
                    _ps_add_param(lines, "p_type", var_type)
                    _ps_add_param(lines, "p_isRetVal", is_ret_byte, "Byte")
                    _ps_add_param(lines, "p_varDesc", "")
                    lines += [
                        "$cmd.ExecuteNonQuery() | Out-Null",
                        "",
                    ]

                # Standalone expected result (no DLL outputs to merge with)
                if expected and expected != "OK":
                    if tolerance:
                        has_unit = tolerance.get("unit_id") and tolerance["unit_id"] != 0
                        if has_unit:
                            sql_fields = ("StepId, Name, DisplayName, VarMins, VarMaxs, VarComparisonTypes, "
                                          "VarTypeName, VarUnit, Record, CompactReport, StatusReport, VarVisible, "
                                          "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                                          "UpdateDate")
                            sql_values = "?, ?, ?, ?, ?, 1, ?, ?, ?, ?, ?, ?, 10, 0, 0, 0, 0, ?, Now()"
                        else:
                            sql_fields = ("StepId, Name, DisplayName, VarMins, VarMaxs, VarComparisonTypes, "
                                          "VarTypeName, Record, CompactReport, StatusReport, VarVisible, "
                                          "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                                          "UpdateDate")
                            sql_values = "?, ?, ?, ?, ?, 1, ?, ?, ?, ?, ?, 10, 0, 0, 0, 0, ?, Now()"
                        lines += [
                            "$cmd = $conn.CreateCommand()",
                            "$cmd.Transaction = $trans",
                            f"$cmd.CommandText = 'INSERT INTO StepVariablesOut ({sql_fields}) VALUES ({sql_values})'",
                        ]
                        _ps_add_param(lines, "p_stepId", "stepId", "Var")
                        _ps_add_param(lines, "p_name", "expected_result")
                        _ps_add_param(lines, "p_disp", f"{expected} ({tolerance['units']})" if tolerance["units"] else expected)
                        _ps_add_param(lines, "p_min", tolerance["min"], "Double")
                        _ps_add_param(lines, "p_max", tolerance["max"], "Double")
                        _ps_add_param(lines, "p_type", "Numeric")
                        if has_unit:
                            if tolerance["unit_id"] == -1:
                                _ps_add_param(lines, "p_unit", "ohmUnitId", "Var")
                            else:
                                _ps_add_param(lines, "p_unit", tolerance["unit_id"], "Byte")
                        _ps_add_param(lines, "p_record", 1, "Byte")
                        _ps_add_param(lines, "p_compactReport", 1, "Byte")
                        _ps_add_param(lines, "p_statusReport", 1, "Byte")
                        _ps_add_param(lines, "p_visible", 1, "Byte")
                        _ps_add_param(lines, "p_varDesc", "")
                    else:
                        safe_expected = _sanitize_for_ps(str(expected))
                        lines += [
                            "$cmd = $conn.CreateCommand()",
                            "$cmd.Transaction = $trans",
                            "$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarMins, VarMaxs, VarComparisonTypes, VarTypeName, Record, "
                            "VariableBase, IsReturnValue, RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription, "
                            "UpdateDate) VALUES (?, ?, ?, ?, ?, 0, ?, 0, 10, 0, 0, 0, 0, ?, Now())'",
                        ]
                        _ps_add_param(lines, "p_stepId", "stepId", "Var")
                        _ps_add_param(lines, "p_name", "expected_result")
                        _ps_add_param(lines, "p_disp", "Expected Result")
                        _ps_add_param(lines, "p_min", safe_expected)
                        _ps_add_param(lines, "p_max", safe_expected)
                        _ps_add_param(lines, "p_type", "String")
                        _ps_add_param(lines, "p_varDesc", "")
                    lines += [
                        "$cmd.ExecuteNonQuery() | Out-Null",
                        "",
                    ]

        # Add to default sequence
        if seq_pos is not None:
            # Reuse a specific position (e.g. from --force delete)
            lines += [
                "# Add test to default sequence (reusing old position)",
                f"$newPos = {seq_pos}",
            ]
        else:
            lines += [
                "# Add test to default sequence",
                "$cmd = $conn.CreateCommand()",
                "$cmd.Transaction = $trans",
                "$cmd.CommandText = 'SELECT MAX(Pos) FROM SequenceTestsLink WHERE SequenceId = 1'",
                "$maxPos = $cmd.ExecuteScalar()",
                "if ($maxPos -eq [DBNull]::Value) { $maxPos = -1 }",
                "$newPos = [int]$maxPos + 1",
            ]
        lines += [
            "",
            "$cmd = $conn.CreateCommand()",
            "$cmd.Transaction = $trans",
            "$cmd.CommandText = 'INSERT INTO SequenceTestsLink (SequenceId, TestId, Pos, UpdateDate) VALUES (1, ?, ?, Now())'",
        ]
        _ps_add_param(lines, "p_testId", "testId", "Var")
        _ps_add_param(lines, "p_pos", "newPos", "Var")
        lines += [
            "$cmd.ExecuteNonQuery() | Out-Null",
            "",
            "# Commit",
            "$trans.Commit()",
            f"Write-Host 'Successfully created {test_name} with {len(steps_data)} steps!'",
            "$conn.Close()",
        ]

    return "\n".join(lines)


def run_powershell(script_content):
    """Run a PowerShell script with 32-bit PowerShell."""
    # Write script to temp file
    with tempfile.NamedTemporaryFile(mode="w", suffix=".ps1", delete=False, encoding="utf-8") as f:
        f.write(script_content)
        script_path = f.name

    try:
        result = subprocess.run(
            [PS32_PATH, "-ExecutionPolicy", "Bypass", "-File", script_path],
            capture_output=True,
            timeout=180,
        )
        stdout = result.stdout.decode("utf-8", errors="replace")
        stderr = result.stderr.decode("utf-8", errors="replace")
        if stdout:
            print(stdout)
        if stderr:
            print("ERRORS:", stderr, file=sys.stderr)
        return result.returncode
    finally:
        os.unlink(script_path)


def delete_test(test_num):
    """Delete a test by its TestNumber from the database."""
    lines = [
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{DB_FILE}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "$conn.Open()",
        "",
        "# Find the test by TestNumber",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT TestListId, DisplayName FROM TestList WHERE TestNumber = ?'",
        f"$cmd.Parameters.AddWithValue('p1', '{test_num}') | Out-Null",
        "$reader = $cmd.ExecuteReader()",
        "if (-not $reader.Read()) {",
        f"    Write-Host 'Test #{test_num} not found.'",
        "    $reader.Close()",
        "    $conn.Close()",
        "    exit 0",
        "}",
        "$testId = $reader['TestListId']",
        "$testName = $reader['DisplayName']",
        "$reader.Close()",
        "",
        "$trans = $conn.BeginTransaction()",
        "",
        "# Delete step variables first (referential integrity)",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM StepVariablesIn WHERE StepId IN (SELECT TestStepsId FROM TestSteps WHERE TestId = ?)'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM StepVariablesOut WHERE StepId IN (SELECT TestStepsId FROM TestSteps WHERE TestId = ?)'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "# Delete steps",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM TestSteps WHERE TestId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$del = $cmd.ExecuteNonQuery()",
        "",
        "# Delete sequence link",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM SequenceTestsLink WHERE TestId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "# Delete test",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM TestList WHERE TestListId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "$trans.Commit()",
        f"Write-Host ('Deleted ' + $testName + ' #{test_num} (Id=' + $testId.ToString() + ') with ' + $del.ToString() + ' steps')",
        "$conn.Close()",
    ]
    rc = run_powershell("\n".join(lines))
    # Parse old sequence position from PS output (captured by run_powershell's stdout)
    # The PS script prints OLD_SEQ_POS:<n> before deletion
    return rc


def delete_test_get_pos(test_num):
    """Delete a test and return its old sequence position (or None).

    Wraps delete_test but also captures OLD_SEQ_POS from PS output.
    """
    # Build the same PS script as delete_test, but capture output ourselves
    lines = [
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{DB_FILE}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "$conn.Open()",
        "",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT TestListId, DisplayName FROM TestList WHERE TestNumber = ?'",
        f"$cmd.Parameters.AddWithValue('p1', '{test_num}') | Out-Null",
        "$reader = $cmd.ExecuteReader()",
        "if (-not $reader.Read()) {",
        f"    Write-Host 'Test #{test_num} not found.'",
        "    $reader.Close()",
        "    $conn.Close()",
        "    exit 0",
        "}",
        "$testId = $reader['TestListId']",
        "$testName = $reader['DisplayName']",
        "$reader.Close()",
        "",
        "# Get old sequence position before deleting",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT Pos FROM SequenceTestsLink WHERE TestId = ? AND SequenceId = 1'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$oldPos = $cmd.ExecuteScalar()",
        "if ($oldPos -ne $null -and $oldPos -ne [DBNull]::Value) {",
        "    Write-Host ('OLD_SEQ_POS:' + $oldPos.ToString())",
        "}",
        "",
        "$trans = $conn.BeginTransaction()",
        "",
        "# Delete step variables",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM StepVariablesIn WHERE StepId IN (SELECT TestStepsId FROM TestSteps WHERE TestId = ?)'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM StepVariablesOut WHERE StepId IN (SELECT TestStepsId FROM TestSteps WHERE TestId = ?)'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "# Delete steps",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM TestSteps WHERE TestId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$del = $cmd.ExecuteNonQuery()",
        "",
        "# Delete sequence link",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM SequenceTestsLink WHERE TestId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "# Delete test",
        "$cmd = $conn.CreateCommand()",
        "$cmd.Transaction = $trans",
        "$cmd.CommandText = 'DELETE FROM TestList WHERE TestListId = ?'",
        "$cmd.Parameters.AddWithValue('p1', $testId) | Out-Null",
        "$cmd.ExecuteNonQuery() | Out-Null",
        "",
        "$trans.Commit()",
        f"Write-Host ('Deleted ' + $testName + ' #{test_num} (Id=' + $testId.ToString() + ') with ' + $del.ToString() + ' steps')",
        "$conn.Close()",
    ]

    with tempfile.NamedTemporaryFile(mode="w", suffix=".ps1", delete=False, encoding="utf-8") as f:
        f.write("\n".join(lines))
        script_path = f.name

    old_pos = None
    try:
        result = subprocess.run(
            [PS32_PATH, "-ExecutionPolicy", "Bypass", "-File", script_path],
            capture_output=True,
            timeout=180,
        )
        stdout = result.stdout.decode("utf-8", errors="replace")
        stderr = result.stderr.decode("utf-8", errors="replace")
        if stdout:
            print(stdout)
            for line in stdout.split("\n"):
                if "OLD_SEQ_POS:" in line:
                    try:
                        old_pos = int(line.split("OLD_SEQ_POS:")[1].strip())
                    except (ValueError, IndexError):
                        pass
        if stderr:
            print("ERRORS:", stderr, file=sys.stderr)
    finally:
        os.unlink(script_path)

    return old_pos


def list_existing_tests():
    """List existing tests in the database."""
    lines = [
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{DB_FILE}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "$conn.Open()",
        "",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT t.TestListId, t.DisplayName, t.TestNumber, t.Remark FROM TestList t ORDER BY t.TestListId'",
        "$reader = $cmd.ExecuteReader()",
        "Write-Host 'ID  | Name                 | Number | Remark'",
        "Write-Host '----|----------------------|--------|--------'",
        "while ($reader.Read()) {",
        "    $id = $reader['TestListId'].ToString().PadRight(4)",
        "    $name = $reader['DisplayName'].ToString().PadRight(21)",
        "    $num = $reader['TestNumber'].ToString().PadRight(7)",
        "    $remark = $reader['Remark']",
        "    Write-Host ($id + '| ' + $name + '| ' + $num + '| ' + $remark)",
        "}",
        "$reader.Close()",
        "",
        "# Count steps per test",
        "$cmd2 = $conn.CreateCommand()",
        "$cmd2.CommandText = 'SELECT TestId, COUNT(*) AS Cnt FROM TestSteps GROUP BY TestId'",
        "$reader2 = $cmd2.ExecuteReader()",
        "Write-Host ''",
        "Write-Host 'Step counts:'",
        "while ($reader2.Read()) {",
        "    Write-Host ('  TestId=' + $reader2['TestId'].ToString() + ' Steps=' + $reader2['Cnt'].ToString())",
        "}",
        "$reader2.Close()",
        "$conn.Close()",
    ]
    return run_powershell("\n".join(lines))


def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python create_otm_test.py <test_num> [test_num2 ...]")
        print("  python create_otm_test.py --all")
        print("  python create_otm_test.py --list")
        print("  python create_otm_test.py <test_num> --dry-run")
        print("  python create_otm_test.py <test_num> --delete")
        print("  python create_otm_test.py <test_num> --force  (delete+recreate)")
        print()
        print("Creates OTM tests by inserting records into the Access database.")
        print(f"Database: {DB_FILE}")
        return 1

    dry_run = "--dry-run" in sys.argv
    force = "--force" in sys.argv
    delete_mode = "--delete" in sys.argv
    args = [a for a in sys.argv[1:] if not a.startswith("--")]

    if "--list" in sys.argv:
        return list_existing_tests()

    if delete_mode:
        for num in args:
            delete_test(num)
        return 0

    # Load mapping, tolerances, and sequence names
    mapping = load_mapping()
    tolerances = load_tolerances()
    seq_names = {}
    if SEQUENCE_NAMES_FILE.exists():
        with open(SEQUENCE_NAMES_FILE, encoding="utf-8") as f:
            seq_names = json.load(f)
    print(f"Loaded {len(mapping.get('functions', {}))} function definitions, {len(tolerances)} tolerances")

    if "--all" in sys.argv:
        test_files = sorted(
            [f for f in TESTS_DIR.glob("*.json") if f.stem.isdigit()],
            key=lambda f: int(f.stem),
        )
        test_nums = [int(f.stem) for f in test_files]
    else:
        test_nums = [int(a) for a in args]

    print(f"Processing {len(test_nums)} test(s)...")

    for test_num in test_nums:
        try:
            recipe = load_test_recipe(test_num)
            print(f"\n{'='*60}")
            print(f"Test {test_num}: {recipe.get('test_purpose', 'N/A')}")
            print(f"  Total TXT steps: {recipe['total_steps']}")
            print(f"  Wrapper steps: {recipe['step_summary']['wrapper_functions']}")
            print(f"  Pending steps: {recipe['step_summary']['wrapper_pending']}")

            old_seq_pos = None
            if force:
                old_seq_pos = delete_test_get_pos(test_num)

            ps_script = generate_powershell_script(test_num, recipe, mapping, dry_run=dry_run, tolerances=tolerances, seq_pos=old_seq_pos, seq_names=seq_names)

            if dry_run:
                print("\n--- DRY RUN ---")
                print(ps_script)
            else:
                rc = run_powershell(ps_script)
                if rc != 0:
                    print(f"  FAILED with exit code {rc}")
                    return rc

        except FileNotFoundError as e:
            print(f"  ERROR: {e}")
        except Exception as e:
            print(f"  ERROR processing test {test_num}: {e}")
            import traceback
            traceback.print_exc()

    print(f"\n{'='*60}")
    print("Done!")
    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
