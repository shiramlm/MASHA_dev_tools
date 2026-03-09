"""
dump_otm_test.py - Diagnostic tool to read and display OTM test data from the Access database.

Reads test definitions from the YAHAB TestsDefinitions.data file and displays
all fields in a readable format for comparison and debugging.

Uses 32-bit PowerShell to access the Jet 4.0 database.

Usage:
    python dump_otm_test.py                # List all tests
    python dump_otm_test.py 20             # Dump test #20 details
    python dump_otm_test.py 20 --full      # Include all fields (verbose)
    python dump_otm_test.py --db path.data # Use specific database file
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

# --- Configuration ---
BASE_DIR = Path(__file__).resolve().parent.parent
DB_DIR = BASE_DIR / "Orion" / "OTM" / "DB" / "UUTs" / "YAHAB"
DB_FILE = DB_DIR / "YAHAB_TestsDefinitions.data"
DB_PASSWORD = "Y8&j3*Eq7!OsN#"
PS32_PATH = r"C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"


def _safe_print(text):
    """Print text, replacing characters that can't be encoded in the console."""
    try:
        print(text)
    except UnicodeEncodeError:
        safe = text.encode(sys.stdout.encoding or "utf-8", errors="replace").decode(sys.stdout.encoding or "utf-8", errors="replace")
        print(safe)


def run_ps(script_content):
    """Run a PowerShell script with 32-bit PowerShell and return output."""
    with tempfile.NamedTemporaryFile(mode="w", suffix=".ps1", delete=False, encoding="utf-8") as f:
        f.write(script_content)
        script_path = f.name
    try:
        result = subprocess.run(
            [PS32_PATH, "-ExecutionPolicy", "Bypass", "-File", script_path],
            capture_output=True,
            timeout=60,
        )
        stdout = result.stdout.decode("utf-8", errors="replace")
        stderr = result.stderr.decode("utf-8", errors="replace")
        if stderr:
            print(f"PS ERRORS: {stderr}", file=sys.stderr)
        return stdout
    finally:
        os.unlink(script_path)


def ps_connect(db_path):
    """Return PowerShell lines to open the database connection."""
    return [
        f"$dbPassword = '{DB_PASSWORD}'",
        f"$dbPath = '{db_path}'",
        "$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'",
        "$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)",
        "$conn.Open()",
    ]


def list_tests(db_path):
    """List all tests in the database."""
    lines = ps_connect(db_path) + [
        "",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT t.TestListId, t.DisplayName, t.TestNumber, t.Remark, t.TestType FROM TestList t ORDER BY t.TestListId'",
        "$reader = $cmd.ExecuteReader()",
        "while ($reader.Read()) {",
        "    $id = $reader['TestListId'].ToString().PadRight(6)",
        "    $name = $reader['DisplayName'].ToString().PadRight(25)",
        "    $num = $reader['TestNumber'].ToString().PadRight(8)",
        "    $type = $reader['TestType'].ToString().PadRight(6)",
        "    $remark = $reader['Remark']",
        "    Write-Host ($id + $name + $num + $type + $remark)",
        "}",
        "$reader.Close()",
        "",
        "# Count steps per test",
        "Write-Host ''",
        "Write-Host 'Step counts:'",
        "$cmd2 = $conn.CreateCommand()",
        "$cmd2.CommandText = 'SELECT ts.TestId, tl.DisplayName, COUNT(*) AS Cnt FROM TestSteps ts INNER JOIN TestList tl ON ts.TestId = tl.TestListId GROUP BY ts.TestId, tl.DisplayName'",
        "$reader2 = $cmd2.ExecuteReader()",
        "while ($reader2.Read()) {",
        "    Write-Host ('  ' + $reader2['DisplayName'].ToString().PadRight(25) + ' ' + $reader2['Cnt'].ToString() + ' steps')",
        "}",
        "$reader2.Close()",
        "$conn.Close()",
    ]
    output = run_ps("\n".join(lines))
    print(f"{'ID':<6}{'Name':<25}{'Number':<8}{'Type':<6}Remark")
    print("-" * 80)
    print(output)


def dump_test(db_path, test_num, full=False):
    """Dump all details for a specific test."""
    lines = ps_connect(db_path) + [
        "",
        "# Find test",
        "$cmd = $conn.CreateCommand()",
        f"$cmd.CommandText = 'SELECT * FROM TestList WHERE TestNumber = ''{test_num}'''",
        "$reader = $cmd.ExecuteReader()",
        "if (-not $reader.Read()) {",
        f"    Write-Host 'TEST_NOT_FOUND:{test_num}'",
        "    $reader.Close()",
        "    $conn.Close()",
        "    exit 0",
        "}",
        "$testId = $reader['TestListId']",
        "$testName = $reader['DisplayName']",
        "$testRemark = $reader['Remark']",
        "$testType = $reader['TestType']",
        "$reader.Close()",
        "",
        "Write-Host ('TEST_HEADER|' + $testId.ToString() + '|' + $testName + '|' + $testRemark + '|' + $testType.ToString())",
        "",
        "# Get all steps",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT * FROM TestSteps WHERE TestId = ' + $testId.ToString() + ' ORDER BY Pos'",
        "$reader = $cmd.ExecuteReader()",
        "while ($reader.Read()) {",
        "    $stepId = $reader['TestStepsId']",
        "    $pos = $reader['Pos']",
        "    $name = $reader['StepName']",
        "    $active = $reader['StepActive']",
        "    $dll = $reader['DllPath']",
        "    $cls = $reader['ClassName']",
        "    $func = $reader['FunctionName']",
        "    $stepType = $reader['StepType']",
        "    $diag = $reader['DiagnosticRemark']",
        "    $diagActive = $reader['DiagnosticRemarkActive']",
        "    $caption = $reader['AddCaption2Report']",
        "    $fullFunc = $reader['FullFunctionName']",
        "    $failMsg = $reader['FailureMessage']",
        "    $failAction = $reader['ManualFailureAction']",
        "    $logMode = $reader['LogMode']",
        "    $cond = $reader['Condition']",
        "    $exclude = $reader['EnableExclude']",
        "    Write-Host ('STEP|' + $stepId.ToString() + '|' + $pos.ToString() + '|' + $name + '|' + $active.ToString() + '|' + $dll + '|' + $cls + '|' + $func + '|' + $stepType.ToString() + '|' + $diag + '|' + $diagActive.ToString() + '|' + $caption.ToString() + '|' + $fullFunc + '|' + $failAction.ToString() + '|' + $logMode.ToString() + '|' + $cond + '|' + $exclude.ToString())",
        "}",
        "$reader.Close()",
        "",
        "# Get all input variables",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT svi.*, ts.Pos AS StepPos FROM StepVariablesIn svi INNER JOIN TestSteps ts ON svi.StepId = ts.TestStepsId WHERE ts.TestId = ' + $testId.ToString() + ' ORDER BY ts.Pos, svi.StepVariablesInId'",
        "$reader = $cmd.ExecuteReader()",
        "while ($reader.Read()) {",
        "    $stepId = $reader['StepId']",
        "    $stepPos = $reader['StepPos']",
        "    $name = $reader['Name']",
        "    $disp = $reader['DisplayName']",
        "    $val = $reader['VarValue']",
        "    $type = $reader['VarTypeName']",
        "    Write-Host ('VAR_IN|' + $stepPos.ToString() + '|' + $stepId.ToString() + '|' + $name + '|' + $disp + '|' + $val + '|' + $type)",
        "}",
        "$reader.Close()",
        "",
        "# Get all output variables",
        "$cmd = $conn.CreateCommand()",
        "$cmd.CommandText = 'SELECT svo.*, ts.Pos AS StepPos FROM StepVariablesOut svo INNER JOIN TestSteps ts ON svo.StepId = ts.TestStepsId WHERE ts.TestId = ' + $testId.ToString() + ' ORDER BY ts.Pos, svo.StepVariablesOutId'",
        "$reader = $cmd.ExecuteReader()",
        "while ($reader.Read()) {",
        "    $stepId = $reader['StepId']",
        "    $stepPos = $reader['StepPos']",
        "    $name = $reader['Name']",
        "    $disp = $reader['DisplayName']",
        "    $type = $reader['VarTypeName']",
        "    $mins = $reader['VarMins']",
        "    $maxs = $reader['VarMaxs']",
        "    $comp = $reader['VarComparisonTypes']",
        "    $unit = $reader['VarUnit']",
        "    $record = $reader['Record']",
        "    $compact = $reader['CompactReport']",
        "    $status = $reader['StatusReport']",
        "    $vis = $reader['VarVisible']",
        "    $prec = $reader['VarPrecision']",
        "    $minP = $reader['MinPhrase']",
        "    $maxP = $reader['MaxPhrase']",
        "    $base = $reader['VariableBase']",
        "    $retVal = $reader['IsReturnValue']",
        "    $recFail = $reader['RecordOnFailure']",
        "    Write-Host ('VAR_OUT|' + $stepPos.ToString() + '|' + $stepId.ToString() + '|' + $name + '|' + $disp + '|' + $type + '|' + $mins.ToString() + '|' + $maxs.ToString() + '|' + $comp.ToString() + '|' + $unit.ToString() + '|' + $record.ToString() + '|' + $compact.ToString() + '|' + $status.ToString() + '|' + $vis.ToString() + '|' + $prec.ToString() + '|' + $minP + '|' + $maxP + '|' + $base.ToString() + '|' + $retVal.ToString() + '|' + $recFail.ToString())",
        "}",
        "$reader.Close()",
        "$conn.Close()",
    ]

    output = run_ps("\n".join(lines))

    # Parse and display
    steps = []
    vars_in = []
    vars_out = []
    header = None

    for line in output.strip().split("\n"):
        line = line.strip()
        if not line:
            continue
        if line.startswith("TEST_NOT_FOUND:"):
            print(f"Test #{test_num} not found in database.")
            print(f"Database: {db_path}")
            return
        parts = line.split("|")
        if parts[0] == "TEST_HEADER":
            header = parts[1:]
        elif parts[0] == "STEP":
            steps.append(parts[1:])
        elif parts[0] == "VAR_IN":
            vars_in.append(parts[1:])
        elif parts[0] == "VAR_OUT":
            vars_out.append(parts[1:])

    if not header:
        print(f"Could not parse test data. Raw output:\n{output}")
        return

    # Display header
    print(f"\n{'='*80}")
    print(f"TEST #{test_num}: {header[1]}")
    print(f"  TestListId: {header[0]}")
    print(f"  Remark: {header[2]}")
    print(f"  TestType: {header[3]}")
    print(f"{'='*80}")

    # Display steps
    print(f"\n--- Steps ({len(steps)} total) ---")
    print(f"{'Pos':<5}{'Active':<7}{'Name':<30}{'Class':<35}{'Func':<20}{'DiagRemark'}")
    print("-" * 130)
    for s in steps:
        # s: stepId, pos, name, active, dll, class, func, stepType, diag, diagActive, caption, fullFunc, failAction, logMode, cond, exclude
        pos = s[1]
        name = s[2][:29]
        active = s[3]
        cls = s[5][:34] if s[5] else ""
        func = s[6][:19] if s[6] else ""
        diag = s[8][:40] if s[8] else ""
        caption_flag = " [CAP]" if s[10] == "1" else ""
        _safe_print(f"{pos:<5}{active:<7}{name:<30}{cls:<35}{func:<20}{diag}{caption_flag}")

    # Display input variables
    if vars_in:
        print(f"\n--- Input Variables ({len(vars_in)} total) ---")
        print(f"{'Step':<6}{'Name':<20}{'Value':<30}{'Type':<15}{'DisplayName'}")
        print("-" * 90)
        for v in vars_in:
            # v: stepPos, stepId, name, disp, value, type
            step = v[0]
            name = v[2][:19]
            disp = v[3][:19] if len(v) > 3 else ""
            val = v[4][:29] if len(v) > 4 else ""
            vtype = v[5][:14] if len(v) > 5 else ""
            _safe_print(f"{step:<6}{name:<20}{val:<30}{vtype:<15}{disp}")

    # Display output variables
    if vars_out:
        print(f"\n--- Output Variables ({len(vars_out)} total) ---")
        print(f"{'Step':<6}{'Name':<15}{'DisplayName':<30}{'Type':<10}{'Min':<12}{'Max':<12}{'Comp':<6}{'Unit':<6}{'Rec':<5}{'Stat':<5}{'MinPh':<8}{'MaxPh':<8}{'Base'}")
        print("-" * 140)
        for v in vars_out:
            # v: stepPos, stepId, name, disp, type, mins, maxs, comp, unit, record, compact, status, visible, precision, minPhrase, maxPhrase, base, retVal, recFail
            step = v[0]
            name = v[2][:14]
            disp = v[3][:29] if len(v) > 3 else ""
            vtype = v[4][:9] if len(v) > 4 else ""
            mins = v[5][:11] if len(v) > 5 else ""
            maxs = v[6][:11] if len(v) > 6 else ""
            comp = v[7] if len(v) > 7 else ""
            unit = v[8] if len(v) > 8 else ""
            rec = v[9] if len(v) > 9 else ""
            stat = v[11] if len(v) > 11 else ""
            minp = v[14][:7] if len(v) > 14 else ""
            maxp = v[15][:7] if len(v) > 15 else ""
            base = v[16] if len(v) > 16 else ""
            _safe_print(f"{step:<6}{name:<15}{disp:<30}{vtype:<10}{mins:<12}{maxs:<12}{comp:<6}{unit:<6}{rec:<5}{stat:<5}{minp:<8}{maxp:<8}{base}")

    print(f"\n{'='*80}")


def main():
    db_path = DB_FILE
    full_mode = False
    test_nums = []

    # Simple argument parsing
    i = 1
    while i < len(sys.argv):
        arg = sys.argv[i]
        if arg == "--full":
            full_mode = True
        elif arg == "--db" and i + 1 < len(sys.argv):
            i += 1
            db_path = Path(sys.argv[i])
        elif arg.startswith("--"):
            pass  # skip unknown flags
        else:
            test_nums.append(arg)
        i += 1

    if not db_path.exists():
        # Try DEMO file as fallback
        demo_path = db_path.parent / f"{db_path.stem}_DEMO{db_path.suffix}"
        if demo_path.exists():
            print(f"Note: Main DB not found, using DEMO: {demo_path.name}")
            db_path = demo_path
        else:
            print(f"Error: Database not found: {db_path}")
            print(f"Use --db <path> to specify a different database file.")
            return 1

    if not test_nums:
        list_tests(db_path)
    else:
        for test_num in test_nums:
            dump_test(db_path, test_num, full=full_mode)

    return 0


if __name__ == "__main__":
    sys.exit(main() or 0)
