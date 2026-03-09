# Read OTM database using 32-bit Jet OLEDB
# Must be run with 32-bit PowerShell: C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe

$dbPassword = "Y8&j3*Eq7!OsN#"

# Connect to YAHAB TestsDefinitions
$dbPath = "c:\Users\User\Documents\GitHub\MASHA\Orion\OTM\DB\UUTs\YAHAB\YAHAB_TestsDefinitions.data"
$connStr = "Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=$dbPath;Persist Security Info=False;Jet OLEDB:Database Password=$dbPassword;"
$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)
$conn.Open()
Write-Host "Connected to YAHAB_TestsDefinitions.data!"

# Read TestList
Write-Host "`n=== TestList ==="
$cmd = $conn.CreateCommand()
$cmd.CommandText = "SELECT * FROM TestList ORDER BY TestListId"
$reader = $cmd.ExecuteReader()
while ($reader.Read()) {
    Write-Host "  Id=$($reader['TestListId']) Name='$($reader['DisplayName'])' Type=$($reader['TestType']) Number='$($reader['TestNumber'])' Remark='$($reader['Remark'])'"
}
$reader.Close()

# Read TestSteps
Write-Host "`n=== TestSteps ==="
$cmd2 = $conn.CreateCommand()
$cmd2.CommandText = "SELECT TestStepsId, StepActive, TestId, StepName, DllPath, ClassName, FunctionName, Pos, StepType, FullFunctionName, StepNumber FROM TestSteps ORDER BY TestId, Pos"
$reader2 = $cmd2.ExecuteReader()
$count = 0
while ($reader2.Read()) {
    $id = $reader2["TestStepsId"]
    $active = $reader2["StepActive"]
    $testId = $reader2["TestId"]
    $name = $reader2["StepName"]
    $dll = $reader2["DllPath"]
    $cls = $reader2["ClassName"]
    $func = $reader2["FunctionName"]
    $pos = $reader2["Pos"]
    $stepType = $reader2["StepType"]
    $fullFunc = $reader2["FullFunctionName"]
    $stepNum = $reader2["StepNumber"]
    Write-Host "  Step $id : TestId=$testId Pos=$pos Active=$active Type=$stepType Num='$stepNum' Name='$name' DLL='$dll' Class='$cls' Func='$func' Full='$fullFunc'"
    $count++
}
$reader2.Close()
Write-Host "Total steps: $count"

# Read StepVariablesIn
Write-Host "`n=== StepVariablesIn ==="
$cmd3 = $conn.CreateCommand()
$cmd3.CommandText = "SELECT * FROM StepVariablesIn ORDER BY StepId"
$reader3 = $cmd3.ExecuteReader()
$count2 = 0
while ($reader3.Read()) {
    $id = $reader3["StepVariablesInId"]
    $stepId = $reader3["StepId"]
    $name = $reader3["Name"]
    $dispName = $reader3["DisplayName"]
    $val = $reader3["VarValue"]
    $typeName = $reader3["VarTypeName"]
    $unit = $reader3["VarUnit"]
    $optional = $reader3["VarOptional"]
    Write-Host "  VarIn $id : StepId=$stepId Name='$name' Display='$dispName' Value='$val' Type='$typeName' Unit='$unit' Optional=$optional"
    $count2++
}
$reader3.Close()
Write-Host "Total input vars: $count2"

# Read StepVariablesOut
Write-Host "`n=== StepVariablesOut ==="
$cmd4 = $conn.CreateCommand()
$cmd4.CommandText = "SELECT * FROM StepVariablesOut ORDER BY StepId"
$reader4 = $cmd4.ExecuteReader()
$count3 = 0
while ($reader4.Read()) {
    $id = $reader4["StepVariablesOutId"]
    $stepId = $reader4["StepId"]
    $name = $reader4["Name"]
    $dispName = $reader4["DisplayName"]
    $mins = $reader4["VarMins"]
    $maxs = $reader4["VarMaxs"]
    $comp = $reader4["VarComparisonTypes"]
    $typeName = $reader4["VarTypeName"]
    $record = $reader4["Record"]
    $loopCond = $reader4["LoopCondition"]
    Write-Host "  VarOut $id : StepId=$stepId Name='$name' Display='$dispName' Mins='$mins' Maxs='$maxs' Comp='$comp' Type='$typeName' Record=$record Loop=$loopCond"
    $count3++
}
$reader4.Close()
Write-Host "Total output vars: $count3"

# Read GlobalVars
Write-Host "`n=== GlobalVars ==="
$cmd5 = $conn.CreateCommand()
$cmd5.CommandText = "SELECT * FROM GlobalVars ORDER BY Pos"
$reader5 = $cmd5.ExecuteReader()
while ($reader5.Read()) {
    $id = $reader5["GlobalVarsId"]
    $name = $reader5["Name"]
    $varType = $reader5["VarType"]
    $val = $reader5["VarValue"]
    $desc = $reader5["Description"]
    Write-Host "  Var $id : Name='$name' Type=$varType Value='$val' Desc='$desc'"
}
$reader5.Close()

# Read SequenceList
Write-Host "`n=== SequenceList ==="
$cmd6 = $conn.CreateCommand()
$cmd6.CommandText = "SELECT * FROM SequenceList"
$reader6 = $cmd6.ExecuteReader()
while ($reader6.Read()) {
    Write-Host "  Seq $($reader6['SequenceListId']) : Name='$($reader6['Name'])' Criteria='$($reader6['CriteriaFilePath'])' Default=$($reader6['DefaultSequence'])"
}
$reader6.Close()

# Read SequenceTestsLink
Write-Host "`n=== SequenceTestsLink ==="
$cmd7 = $conn.CreateCommand()
$cmd7.CommandText = "SELECT * FROM SequenceTestsLink ORDER BY SequenceId, Pos"
$reader7 = $cmd7.ExecuteReader()
while ($reader7.Read()) {
    Write-Host "  Link $($reader7['SequenceTestsLinkId']) : SeqId=$($reader7['SequenceId']) TestId=$($reader7['TestId']) Pos=$($reader7['Pos']) DisplayName='$($reader7['TestDisplayName'])'"
}
$reader7.Close()

$conn.Close()
Write-Host "`nDone!"
