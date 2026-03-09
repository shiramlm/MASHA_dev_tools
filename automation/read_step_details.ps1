# Read test 31 details from database to verify creation
$dbPassword = 'Y8&j3*Eq7!OsN#'
$dbPath = 'c:\Users\User\Documents\GitHub\MASHA\Orion\OTM\DB\UUTs\YAHAB\YAHAB_TestsDefinitions.data'
$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'
$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)
$conn.Open()

# Find TEST_31
$cmd = $conn.CreateCommand()
$cmd.CommandText = 'SELECT * FROM TestList WHERE DisplayName = ?'
$cmd.Parameters.AddWithValue('p1', 'TEST_31') | Out-Null
$reader = $cmd.ExecuteReader()
if ($reader.Read()) {
    Write-Host '=== TEST_31 ==='
    Write-Host ('  Id=' + $reader['TestListId'].ToString())
    Write-Host ('  Name=' + $reader['DisplayName'])
    Write-Host ('  TestNumber=' + $reader['TestNumber'])
    Write-Host ('  Remark=' + $reader['Remark'])
    $testId = $reader['TestListId']
}
$reader.Close()

# Read steps
Write-Host ''
Write-Host '=== Steps ==='
$cmd2 = $conn.CreateCommand()
$cmd2.CommandText = 'SELECT TestStepsId, StepActive, StepName, DllPath, ClassName, FunctionName, Pos, FullFunctionName FROM TestSteps WHERE TestId = ? ORDER BY Pos'
$cmd2.Parameters.AddWithValue('p1', $testId) | Out-Null
$reader2 = $cmd2.ExecuteReader()
$count = 0
while ($reader2.Read()) {
    $id = $reader2['TestStepsId']
    $active = $reader2['StepActive']
    $name = $reader2['StepName']
    $dll = $reader2['DllPath']
    $cls = $reader2['ClassName']
    $func = $reader2['FunctionName']
    $pos = $reader2['Pos']
    $full = $reader2['FullFunctionName']
    $activeStr = if ($active -eq 1) { 'Y' } else { 'N' }
    Write-Host ('  ' + $pos.ToString().PadRight(4) + $activeStr.PadRight(3) + $id.ToString().PadRight(5) + $name.ToString().PadRight(35) + $func.ToString().PadRight(20) + $cls)
    $count++
}
$reader2.Close()
Write-Host ('Total steps: ' + $count.ToString())

# Read input variables
Write-Host ''
Write-Host '=== Step Input Variables ==='
$cmd3 = $conn.CreateCommand()
$cmd3.CommandText = 'SELECT vi.StepVariablesInId, vi.StepId, vi.Name, vi.VarValue, ts.FunctionName, ts.Pos FROM StepVariablesIn vi INNER JOIN TestSteps ts ON vi.StepId = ts.TestStepsId WHERE ts.TestId = ? ORDER BY ts.Pos, vi.StepVariablesInId'
$cmd3.Parameters.AddWithValue('p1', $testId) | Out-Null
$reader3 = $cmd3.ExecuteReader()
$varCount = 0
while ($reader3.Read()) {
    $pos = $reader3['Pos']
    $func = $reader3['FunctionName']
    $name = $reader3['Name']
    $val = $reader3['VarValue']
    Write-Host ('  Step ' + $pos.ToString().PadRight(4) + $func.ToString().PadRight(15) + $name.ToString().PadRight(15) + '= ' + $val)
    $varCount++
}
$reader3.Close()
Write-Host ('Total input vars: ' + $varCount.ToString())

# Read output variables
Write-Host ''
Write-Host '=== Step Output Variables ==='
$cmd4 = $conn.CreateCommand()
$cmd4.CommandText = 'SELECT vo.StepVariablesOutId, vo.StepId, vo.Name, vo.VarTypeName, ts.FunctionName, ts.Pos FROM StepVariablesOut vo INNER JOIN TestSteps ts ON vo.StepId = ts.TestStepsId WHERE ts.TestId = ? ORDER BY ts.Pos, vo.StepVariablesOutId'
$cmd4.Parameters.AddWithValue('p1', $testId) | Out-Null
$reader4 = $cmd4.ExecuteReader()
$outCount = 0
while ($reader4.Read()) {
    $pos = $reader4['Pos']
    $func = $reader4['FunctionName']
    $name = $reader4['Name']
    $typeName = $reader4['VarTypeName']
    Write-Host ('  Step ' + $pos.ToString().PadRight(4) + $func.ToString().PadRight(15) + $name.ToString().PadRight(15) + '(' + $typeName + ')')
    $outCount++
}
$reader4.Close()
Write-Host ('Total output vars: ' + $outCount.ToString())

$conn.Close()
