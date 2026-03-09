$dbPassword = 'Y8&j3*Eq7!OsN#'
$dbPath = 'c:\Users\User\Documents\GitHub\MASHA\Orion\OTM\DB\UUTs\YAHAB\YAHAB_TestsDefinitions.data'
$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'
$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)
$conn.Open()

Write-Host '=== TEST SUMMARY ==='
$cmd = $conn.CreateCommand()
$cmd.CommandText = 'SELECT t.TestListId, t.DisplayName, t.TestNumber FROM TestList t ORDER BY t.TestListId'
$r = $cmd.ExecuteReader()
$testIds = @{}
while ($r.Read()) {
    $tid = $r['TestListId']
    $name = $r['DisplayName'].ToString()
    $num = $r['TestNumber']
    $testIds[$tid] = $name
    Write-Host ('  ' + $tid.ToString().PadRight(4) + $name)
}
$r.Close()

Write-Host ''
Write-Host '=== STEP COUNTS ==='
foreach ($tid in ($testIds.Keys | Sort-Object)) {
    $name = $testIds[$tid]

    $cmd = $conn.CreateCommand()
    $cmd.CommandText = 'SELECT COUNT(*) FROM TestSteps WHERE TestId = ' + $tid.ToString() + ' AND StepActive = 1'
    $active = $cmd.ExecuteScalar()

    $cmd = $conn.CreateCommand()
    $cmd.CommandText = 'SELECT COUNT(*) FROM TestSteps WHERE TestId = ' + $tid.ToString() + ' AND StepActive = 0'
    $inactive = $cmd.ExecuteScalar()

    $cmd = $conn.CreateCommand()
    $cmd.CommandText = 'SELECT COUNT(*) FROM StepVariablesIn WHERE StepId IN (SELECT TestStepsId FROM TestSteps WHERE TestId = ' + $tid.ToString() + ')'
    $inCount = $cmd.ExecuteScalar()

    $cmd = $conn.CreateCommand()
    $cmd.CommandText = 'SELECT COUNT(*) FROM StepVariablesOut WHERE StepId IN (SELECT TestStepsId FROM TestSteps WHERE TestId = ' + $tid.ToString() + ')'
    $outCount = $cmd.ExecuteScalar()

    $total = [int]$active + [int]$inactive
    Write-Host ('  ' + $name.PadRight(15) + '| steps=' + $total.ToString().PadRight(5) + '(active=' + $active.ToString() + ' inactive=' + $inactive.ToString() + ') | inputs=' + $inCount.ToString().PadRight(5) + '| outputs=' + $outCount.ToString())
}

Write-Host ''
Write-Host '=== TEST_31: INIT_SCU push_param inputs ==='
$cmd = $conn.CreateCommand()
$cmd.CommandText = 'SELECT s.Pos, s.StepName, v.Name, v.VarValue FROM TestSteps s INNER JOIN StepVariablesIn v ON s.TestStepsId = v.StepId WHERE s.TestId = 5 AND s.StepName LIKE ' + "'%INIT_SCU%'" + ' ORDER BY s.Pos, v.StepVariablesInId'
$r = $cmd.ExecuteReader()
while ($r.Read()) {
    Write-Host ('  pos=' + $r['Pos'].ToString().PadRight(4) + '| ' + $r['Name'].ToString().PadRight(15) + '= ' + $r['VarValue'])
}
$r.Close()

Write-Host ''
Write-Host '=== TEST_31: Expected results (StepVariablesOut) ==='
$cmd = $conn.CreateCommand()
$cmd.CommandText = 'SELECT s.Pos, s.StepName, v.Name, v.VarMins, v.VarMaxs FROM TestSteps s INNER JOIN StepVariablesOut v ON s.TestStepsId = v.StepId WHERE s.TestId = 5 ORDER BY s.Pos'
$r = $cmd.ExecuteReader()
while ($r.Read()) {
    $mins = $r['VarMins']
    $maxs = $r['VarMaxs']
    if ($mins -ne [DBNull]::Value) {
        Write-Host ('  pos=' + $r['Pos'].ToString().PadRight(4) + '| ' + $r['StepName'].ToString().PadRight(30) + '| ' + $r['Name'].ToString().PadRight(20) + '| min=' + $mins.ToString() + ' max=' + $maxs.ToString())
    } else {
        Write-Host ('  pos=' + $r['Pos'].ToString().PadRight(4) + '| ' + $r['StepName'].ToString().PadRight(30) + '| ' + $r['Name'].ToString().PadRight(20) + '| (no constraints)')
    }
}
$r.Close()

Write-Host ''
Write-Host '=== TEST_50: First 10 steps ==='
$cmd = $conn.CreateCommand()
$cmd.CommandText = 'SELECT TOP 10 TestStepsId, StepActive, Pos, StepName, ClassName, FunctionName FROM TestSteps WHERE TestId = 7 ORDER BY Pos'
$r = $cmd.ExecuteReader()
while ($r.Read()) {
    $act = if ($r['StepActive'] -eq 1) { 'Y' } else { 'N' }
    Write-Host ('  pos=' + $r['Pos'].ToString().PadRight(4) + '| act=' + $act + ' | ' + $r['StepName'].ToString().PadRight(35) + '| ' + $r['ClassName'].ToString().PadRight(35) + '| ' + $r['FunctionName'])
}
$r.Close()

Write-Host ''
Write-Host '=== TEST_82: Pending steps (inactive) ==='
$cmd = $conn.CreateCommand()
$cmd.CommandText = 'SELECT Pos, StepName, FunctionName FROM TestSteps WHERE TestId = 9 AND StepActive = 0 ORDER BY Pos'
$r = $cmd.ExecuteReader()
while ($r.Read()) {
    Write-Host ('  pos=' + $r['Pos'].ToString().PadRight(4) + '| ' + $r['StepName'].ToString().PadRight(40) + '| ' + $r['FunctionName'])
}
$r.Close()

$conn.Close()
Write-Host ''
Write-Host 'Done!'
