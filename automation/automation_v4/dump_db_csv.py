"""V4 Pipeline — Dump DB content to CSV for review/validation.

Usage:
    python automation_v4/dump_db_csv.py --db path/to/file.data 64 65 75
    python automation_v4/dump_db_csv.py --db path/to/file.data --all

Reads the specified tests from the OTM Access DB and writes CSV files
to automation_v4/stage3_csv/output/. These CSVs reflect exactly what's
in the DB — use them for review and validation.
"""

import sys
import csv
import json
import subprocess
import tempfile
from pathlib import Path
from datetime import datetime

REPO_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = REPO_ROOT / "automation_v4" / "stage3_csv" / "output"
DB_PASSWORD = "Y8&j3*Eq7!OsN#"
PS32 = r"C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"


def dump_tests_to_csv(db_path, test_nums):
    """Read test data from DB and write CSV files."""

    test_nums_str = ",".join(f"'{t}'" for t in test_nums)

    ps_script = f"""
$dbPath = '{db_path}'
$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password={DB_PASSWORD};'
$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)
$conn.Open()

# Get TestListIds for requested tests
$testMap = @{{}}
$cmd = $conn.CreateCommand()
$cmd.CommandText = "SELECT TestListId, TestNumber, DisplayName, Remark, TestType FROM TestList WHERE TestNumber IN ({test_nums_str}) ORDER BY TestNumber"
$r = $cmd.ExecuteReader()
while ($r.Read()) {{
    $tn = $r['TestNumber'].ToString()
    $tid = [int]$r['TestListId']
    $testMap[$tn] = $tid
    Write-Host ("TESTLIST|" + $tn + "|" + $r['DisplayName'] + "|" + $r['Remark'] + "|" + $r['TestType'])
}}
$r.Close()

foreach ($tn in $testMap.Keys | Sort-Object) {{
    $tid = $testMap[$tn]

    # Steps
    $cmd = $conn.CreateCommand()
    $cmd.CommandText = "SELECT * FROM TestSteps WHERE TestId = $tid ORDER BY Pos"
    $r = $cmd.ExecuteReader()
    while ($r.Read()) {{
        $stepId = $r['TestStepsId']
        $pos = $r['Pos']
        $name = $r['StepName']
        $dll = $r['DllPath']
        $cls = $r['ClassName']
        $func = $r['FunctionName']
        $fullFunc = $r['FullFunctionName']
        $active = $r['StepActive']
        $stepType = $r['StepType']
        $diag = $r['DiagnosticRemark']
        $diagActive = $r['DiagnosticRemarkActive']
        $caption = $r['AddCaption2Report']
        Write-Host ("STEP|$tn|$stepId|$pos|$name|$dll|$cls|$func|$fullFunc|$active|$stepType|$diag|$diagActive|$caption")
    }}
    $r.Close()

    # Step IDs for variable queries
    $cmd = $conn.CreateCommand()
    $cmd.CommandText = "SELECT TestStepsId, Pos FROM TestSteps WHERE TestId = $tid ORDER BY Pos"
    $r = $cmd.ExecuteReader()
    $stepIds = @{{}}
    while ($r.Read()) {{
        $stepIds[[int]$r['TestStepsId']] = [int]$r['Pos']
    }}
    $r.Close()

    # Inputs
    foreach ($sid in ($stepIds.Keys | Sort-Object)) {{
        $spos = $stepIds[$sid]
        $cmd = $conn.CreateCommand()
        $cmd.CommandText = "SELECT * FROM StepVariablesIn WHERE StepId = $sid ORDER BY StepVariablesInId"
        $r = $cmd.ExecuteReader()
        $ipos = 0
        while ($r.Read()) {{
            $vname = $r['Name']
            $vdisp = $r['DisplayName']
            $vval = $r['VarValue']
            $vtype = $r['VarTypeName']
            $gv = $r['GlobalVarId']
            $lv = $r['LocalVarId']
            $unit = $r['VarUnit']
            Write-Host ("VARIN|$tn|$spos|$ipos|$vname|$vdisp|$vval|$vtype|$gv|$lv|$unit")
            $ipos++
        }}
        $r.Close()
    }}

    # Outputs
    foreach ($sid in ($stepIds.Keys | Sort-Object)) {{
        $spos = $stepIds[$sid]
        $cmd = $conn.CreateCommand()
        $cmd.CommandText = "SELECT * FROM StepVariablesOut WHERE StepId = $sid ORDER BY StepVariablesOutId"
        $r = $cmd.ExecuteReader()
        $opos = 0
        while ($r.Read()) {{
            $vname = $r['Name']
            $vdisp = $r['DisplayName']
            $vtype = $r['VarTypeName']
            $mins = $r['VarMins']
            $maxs = $r['VarMaxs']
            $comp = $r['VarComparisonTypes']
            $rec = $r['Record']
            $compact = $r['CompactReport']
            $stat = $r['StatusReport']
            $vis = $r['VarVisible']
            $unit = $r['VarUnit']
            $isRet = $r['IsReturnValue']
            $minPh = $r['MinPhrase']
            $maxPh = $r['MaxPhrase']
            $gv = $r['GlobalVarId']
            $lv = $r['LocalVarId']
            $base = $r['VariableBase']
            Write-Host ("VAROUT|$tn|$spos|$opos|$vname|$vdisp|$vtype|$mins|$maxs|$comp|$rec|$compact|$stat|$vis|$unit|$isRet|$minPh|$maxPh|$gv|$lv|$base")
            $opos++
        }}
        $r.Close()
    }}

    # LocalVars
    $cmd = $conn.CreateCommand()
    $cmd.CommandText = "SELECT * FROM LocalVars WHERE TestId = $tid ORDER BY Pos"
    $r = $cmd.ExecuteReader()
    while ($r.Read()) {{
        $lvname = $r['Name']
        $lvpos = $r['Pos']
        Write-Host ("LOCALVAR|$tn|$lvname|$lvpos")
    }}
    $r.Close()

    # SequenceTestsLink
    $cmd = $conn.CreateCommand()
    $cmd.CommandText = "SELECT * FROM SequenceTestsLink WHERE TestId = $tid"
    $r = $cmd.ExecuteReader()
    while ($r.Read()) {{
        $seqId = $r['SequenceId']
        $seqPos = $r['Pos']
        $seqName = $r['TestDisplayName']
        Write-Host ("SEQLINK|$tn|$seqId|$seqPos|$seqName")
    }}
    $r.Close()
}}

$conn.Close()
Write-Host "DONE"
"""

    with tempfile.NamedTemporaryFile(mode="w", suffix=".ps1", delete=False,
                                      encoding="utf-8") as f:
        f.write(ps_script)
        script_path = f.name

    try:
        result = subprocess.run(
            [PS32, "-ExecutionPolicy", "Bypass", "-File", script_path],
            capture_output=True, text=True, timeout=300
        )
        output = result.stdout
        if result.returncode != 0:
            print(f"ERROR: PowerShell exited with code {result.returncode}")
            if result.stderr:
                print(result.stderr[:500])
            return False
    finally:
        Path(script_path).unlink(missing_ok=True)

    # Parse output into CSV rows
    testlist_rows = []
    teststeps_rows = []
    varin_rows = []
    varout_rows = []
    localvars_rows = []
    seqlink_rows = []

    for line in output.strip().split("\n"):
        line = line.strip()
        if not line or line == "DONE":
            continue
        parts = line.split("|")
        tag = parts[0]

        if tag == "TESTLIST":
            testlist_rows.append({
                "TestNumber": parts[1], "DisplayName": parts[2],
                "Remark": parts[3], "TestType": parts[4],
            })
        elif tag == "STEP":
            teststeps_rows.append({
                "TestNumber": parts[1], "StepId": parts[2], "Pos": parts[3],
                "StepName": parts[4], "DllPath": parts[5], "ClassName": parts[6],
                "FunctionName": parts[7], "FullFunctionName": parts[8],
                "StepActive": parts[9], "StepType": parts[10],
                "DiagnosticRemark": parts[11], "DiagnosticRemarkActive": parts[12],
                "AddCaption2Report": parts[13],
            })
        elif tag == "VARIN":
            varin_rows.append({
                "TestNumber": parts[1], "StepPos": parts[2], "InputPos": parts[3],
                "Name": parts[4], "DisplayName": parts[5], "VarValue": parts[6],
                "VarTypeName": parts[7], "GlobalVarId": parts[8],
                "LocalVarId": parts[9], "VarUnit": parts[10],
            })
        elif tag == "VAROUT":
            varout_rows.append({
                "TestNumber": parts[1], "StepPos": parts[2], "OutputPos": parts[3],
                "Name": parts[4], "DisplayName": parts[5], "VarTypeName": parts[6],
                "VarMins": parts[7], "VarMaxs": parts[8],
                "VarComparisonTypes": parts[9], "Record": parts[10],
                "CompactReport": parts[11], "StatusReport": parts[12],
                "VarVisible": parts[13], "VarUnit": parts[14],
                "IsReturnValue": parts[15], "MinPhrase": parts[16],
                "MaxPhrase": parts[17], "GlobalVarId": parts[18],
                "LocalVarId": parts[19], "VariableBase": parts[20],
            })
        elif tag == "LOCALVAR":
            localvars_rows.append({
                "TestNumber": parts[1], "Name": parts[2], "Pos": parts[3],
            })
        elif tag == "SEQLINK":
            seqlink_rows.append({
                "TestNumber": parts[1], "SequenceId": parts[2],
                "Pos": parts[3], "TestDisplayName": parts[4],
            })

    # Write CSVs
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    def write(filename, rows):
        if not rows:
            return
        path = OUTPUT_DIR / filename
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0].keys())
            writer.writeheader()
            writer.writerows(rows)
        print(f"  {filename}: {len(rows)} rows")

    print(f"\nWriting CSVs to {OUTPUT_DIR}/")
    write("TestList.csv", testlist_rows)
    write("TestSteps.csv", teststeps_rows)
    write("StepVariablesIn.csv", varin_rows)
    write("StepVariablesOut.csv", varout_rows)
    write("LocalVars.csv", localvars_rows)
    write("SequenceTestsLink.csv", seqlink_rows)

    return True


def main():
    args = sys.argv[1:]

    db_path = None
    for i, a in enumerate(args):
        if a == "--db" and i + 1 < len(args):
            db_path = Path(args[i + 1])

    if not db_path:
        print("Usage: python dump_db_csv.py --db path/to/file.data <test_nums...> [--all]")
        return 1

    if not db_path.exists():
        print(f"ERROR: DB not found: {db_path}")
        return 1

    test_nums = [a for a in args if a.isdigit()]

    if "--all" in args:
        print("TODO: --all not yet implemented, specify test numbers")
        return 1

    if not test_nums:
        print("No test numbers specified")
        return 1

    print(f"Dumping {len(test_nums)} test(s) from {db_path}")
    success = dump_tests_to_csv(str(db_path.resolve()), test_nums)
    print("\nDone!" if success else "\nFailed!")
    return 0 if success else 1


if __name__ == "__main__":
    sys.exit(main())
