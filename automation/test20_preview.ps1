# Auto-generated OTM test insertion script
# Test: Conductivity #20 (from TXT_OUTPUT/20.txt)
# Generated: 2026-02-23T17:21:15.975926

$dbPassword = 'Y8&j3*Eq7!OsN#'
$dbPath = 'C:\Users\User\Documents\GitHub\MASHA\Orion\OTM\DB\UUTs\YAHAB\YAHAB_TestsDefinitions.data'
$connStr = 'Provider=Microsoft.Jet.OLEDB.4.0;OLE DB Services=-1;Data Source=' + $dbPath + ';Persist Security Info=False;Jet OLEDB:Database Password=' + $dbPassword + ';'
$conn = New-Object System.Data.OleDb.OleDbConnection($connStr)

$conn.Open()
Write-Host 'Connected to database!'

# Check if test already exists (by TestNumber)
$cmd = $conn.CreateCommand()
$cmd.CommandText = 'SELECT COUNT(*) FROM TestList WHERE TestNumber = ?'
$cmd.Parameters.AddWithValue('p1', '20') | Out-Null
$existing = $cmd.ExecuteScalar()
if ($existing -gt 0) {
    Write-Host 'ERROR: Test #20 already exists! Delete it first.'
    $conn.Close()
    exit 1
}

# Ensure Ohm unit exists in UnitList
$cmd = $conn.CreateCommand()
$cmd.CommandText = 'SELECT COUNT(*) FROM UnitList WHERE Name = ?'
$cmd.Parameters.AddWithValue('p1', 'Ohm') | Out-Null
$ohmCount = $cmd.ExecuteScalar()
if ($ohmCount -eq 0) {
    $cmd2 = $conn.CreateCommand()
    $cmd2.CommandText = 'INSERT INTO UnitList (Name, Pos) VALUES (?, ?)'
    $cmd2.Parameters.AddWithValue('p1', 'Ohm') | Out-Null
    $cmd2.Parameters.AddWithValue('p2', [int]10) | Out-Null
    $cmd2.ExecuteNonQuery() | Out-Null
    Write-Host 'Added Ohm unit to UnitList'
}
$cmd = $conn.CreateCommand()
$cmd.CommandText = 'SELECT UnitListId FROM UnitList WHERE Name = ?'
$cmd.Parameters.AddWithValue('p1', 'Ohm') | Out-Null
$ohmUnitId = [byte]$cmd.ExecuteScalar()

# Begin transaction
$trans = $conn.BeginTransaction()

# Insert test into TestList
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestList (DisplayName, TestType, AbortOnFailure, UpdateDate, AssociateWithUUT, SubTest, ExcludeMechanismDisable, DisplayInToolbar, TestNumber, Remark) VALUES (?, 2, 0, Now(), 0, 0, 0, 0, ?, ?)'
$cmd.Parameters.AddWithValue('p1', 'Conductivity') | Out-Null
$cmd.Parameters.AddWithValue('p2', '20') | Out-Null
$cmd.Parameters.AddWithValue('p3', 'Conductivity') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$testId = $cmd.ExecuteScalar()
Write-Host ('Created test ' + $testId.ToString() + ': Conductivity')

# Step 0: IdrClrFlg
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'IdrClrFlg') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.SystemFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'IdrClrFlg') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]0) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'IdrClrFlg()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'label') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'label') | Out-Null
$cmd.Parameters.AddWithValue('p_val', '???? ????') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 1: idr
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'idr') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.SystemFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'idr') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]1) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'idr()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'label') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'label') | Out-Null
$cmd.Parameters.AddWithValue('p_val', '???? ????') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 2: Set Timer
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'Set Timer') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\SystemSteps\SystemSteps.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'TestExecutive.TimeManager') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'SetTimer') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]2) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'SetTimer()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'timerId') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'timerId') | Out-Null
$cmd.Parameters.AddWithValue('p_val', '1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Int32') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 3: Delay 1 SEC
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'Delay 1 SEC') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '') | Out-Null
$cmd.Parameters.AddWithValue('p_class', '') | Out-Null
$cmd.Parameters.AddWithValue('p_func', '') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]3) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', '') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

# Step 4: DMM_SETUP
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_SETUP') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_SETUP') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]4) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_SETUP()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'mode') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'mode') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'R-2-WIRES') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'range') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'range') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'AUTO-DMM') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'resolution') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'resolution') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'MID') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 5: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]5) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/25') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 6: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]6) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'dmm_read') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 7: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]7) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/25') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 8: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]8) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/32') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 9: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]9) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'dmm_read') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 10: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]10) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/32') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 11: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]11) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/07') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 12: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]12) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'dmm_read') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 13: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]13) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/07') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 14: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]14) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/93') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 15: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]15) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'dmm_read') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 16: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]16) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/93') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 17: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]17) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GND 5V') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/57') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 18: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]18) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GND 5V') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GND 5V') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 19: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]19) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/57') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 20: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]20) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'MIRR.TACHO.LO') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J3/54') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 21: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]21) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'MIRR.TACHO.LO') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'MIRR.TACHO.LO') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 22: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]22) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J3/54') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J8/C;D') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 23: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]23) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'TXDA_2') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/27') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/04') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 24: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]24) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'TXDA_2') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'TXDA_2') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 25: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]25) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/27') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/04') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 26: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]26) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'RXDA_2') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/18') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 27: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]27) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'RXDA_2') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'RXDA_2') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 28: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]28) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/18') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 29: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]29) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL A+') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 30: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]30) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL A+') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL A+') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 31: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]31) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 32: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]32) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/62') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 33: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]33) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL A+') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL A+') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 34: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]34) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/62') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 35: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]35) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/27') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 36: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]36) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL A+') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL A+') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 37: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]37) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/27') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 38: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]38) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL A-') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/06') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 39: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]39) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL A-') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL A-') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 40: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]40) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/08') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 41: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]41) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/51') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 42: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]42) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL A-') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL A-') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 43: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]43) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/51') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 44: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]44) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 45: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]45) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL A-') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL A-') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 46: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]46) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 47: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]47) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL B+') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 48: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]48) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL B+') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL B+') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 49: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]49) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 50: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]50) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/04') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 51: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]51) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL B+') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL B+') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 52: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]52) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/04') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 53: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]53) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/30') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 54: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]54) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL B+') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL B+') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 55: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]55) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/30') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 56: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]56) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL B-') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/18') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 57: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]57) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL B-') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL B-') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 58: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]58) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/18') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 59: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]59) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/18') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 60: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]60) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL B-') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL B-') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 61: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]61) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/18') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 62: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]62) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/18') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 63: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]63) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'GAL B-') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'GAL B-') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 64: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]64) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/28') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J7/18') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 65: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]65) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'SPU_ON') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/39') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/64') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 66: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]66) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'SPU_ON') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'SPU_ON') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 67: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]67) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/39') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/64') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 68: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]68) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'TV_V SYNC') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/46') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/65') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 69: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]69) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'TV_V SYNC') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'TV_V SYNC') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 70: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]70) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J1/46') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/65') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 71: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]71) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/81') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 72: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]72) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'TV_V SYNC') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'TV_V SYNC') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 73: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]73) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J2/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/81') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 74: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]74) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'KOAH -10V') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/11') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/35') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 75: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]75) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'KOAH -10V') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'KOAH -10V') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 76: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]76) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/11') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/35') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 77: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]77) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'KOAH +10V') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/36') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 78: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]78) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'KOAH +10V') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'KOAH +10V') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 79: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]79) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/12') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/36') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 80: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]80) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'POT CEN/-TACHO') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/13') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/25') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 81: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]81) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'POT CEN/-TACHO') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'POT CEN/-TACHO') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 82: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]82) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/13') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/25') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 83: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]83) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'POT CEN/+TACHO') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/26') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 84: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]84) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'POT CEN/+TACHO') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'POT CEN/+TACHO') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 85: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]85) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/14') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/26') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 86: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]86) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'SPARE-RELAY KOACH') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/16') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 87: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]87) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'SPARE-RELAY KOACH') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'SPARE-RELAY KOACH') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 88: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]88) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/15') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/16') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 89: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]89) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'CONNECT GAGASH\+R') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/29') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/08') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 90: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]90) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'CONNECT GAGASH\+R') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'CONNECT GAGASH\+R') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 91: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]91) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/29') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J5/08') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 92: CON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'CON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]92) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'COMS_RET') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'CON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J9/20') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/16GND') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 93: DMM_READ
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.DmmFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DMM_READ') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]93) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$True) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', 'COMS_RET') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DMM_READ()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesOut (StepId, Name, DisplayName, VarTypeName, VarMins, VarMaxs, VarComparisonTypes, VarUnit, Record, CompactReport, StatusReport, VarPrecision, VarVisible, MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, VarMinsCriteriaVars, VarMaxsCriteriaVars, UpdateDate) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 0, 0, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'result') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'COMS_RET') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'Double&') | Out-Null
$cmd.Parameters.AddWithValue('p_min', [double]-5.0) | Out-Null
$cmd.Parameters.AddWithValue('p_max', [double]30.0) | Out-Null
$cmd.Parameters.AddWithValue('p_unit', $ohmUnitId) | Out-Null
$cmd.Parameters.AddWithValue('p_record', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_compactReport', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_precision', [byte]2) | Out-Null
$cmd.Parameters.AddWithValue('p_visible', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_minPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhrase', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_minPhraseComp', 'NA') | Out-Null
$cmd.Parameters.AddWithValue('p_maxPhraseComp', 'NA') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 94: DISCON_MAT
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON_MAT') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]94) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON_MAT()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'DMM-1') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin1') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J9/20') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'pin2') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A-J4/16GND') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 95: DISCON
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'DISCON') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.MatrixFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'DISCON') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]95) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'DISCON()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'device') | Out-Null
$cmd.Parameters.AddWithValue('p_val', '+5V(PS-02)') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 96: IdrClrFlg
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'IdrClrFlg') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.SystemFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'IdrClrFlg') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]96) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'IdrClrFlg()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'label') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'label') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'A :?????') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Step 97: IdrClrFlg
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO TestSteps (StepActive, TestId, StepName, DllPath, ClassName, FunctionName, RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, InCaseOfFailure, Pos, StepArchiveType, UpdateDate, StepType, StepNumber, FlowControlSteps, StepPhase, Condition, SubTestId, CompilationFileName, DiagnosticRemarkActive, DiagnosticRemark, SaveThreadIdInVarType, SaveThreadIdInVarId, ManualFailureAction, FailureMessage, FullFunctionName, LogMode, AddCaption2Report, EnableExclude, ConsiderErrorAsDone, RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, ClassVariableType, ClassVariableId, HelpFileLink) VALUES (?, ?, ?, ?, ?, ?, 0, 0, 0, ?, 0, Now(), 0, ?, ?, 0, ?, 0, ?, ?, ?, 0, 0, 63, ?, ?, 0, ?, 1, 0, 1, 0.1, 6, 0, 6, 0, ?)'
$cmd.Parameters.AddWithValue('p_active', [byte]1) | Out-Null
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'IdrClrFlg') | Out-Null
$cmd.Parameters.AddWithValue('p_dll', '\MASHA\MASHA_Wrapper.dll') | Out-Null
$cmd.Parameters.AddWithValue('p_class', 'MASHA_Wrapper.SystemFunctions') | Out-Null
$cmd.Parameters.AddWithValue('p_func', 'IdrClrFlg') | Out-Null
$cmd.Parameters.AddWithValue('p_pos', [int16]97) | Out-Null
$cmd.Parameters.AddWithValue('p_stepNum', '') | Out-Null
$cmd.Parameters.AddWithValue('p_flow', '') | Out-Null
$cmd.Parameters.AddWithValue('p_cond', '') | Out-Null
$cmd.Parameters.AddWithValue('p_comp', '') | Out-Null
$cmd.Parameters.AddWithValue('p_diagActive', [bool]$False) | Out-Null
$cmd.Parameters.AddWithValue('p_diag', '') | Out-Null
$cmd.Parameters.AddWithValue('p_failMsg', 'Step failed.') | Out-Null
$cmd.Parameters.AddWithValue('p_fullFunc', 'IdrClrFlg()') | Out-Null
$cmd.Parameters.AddWithValue('p_caption', [byte]0) | Out-Null
$cmd.Parameters.AddWithValue('p_help', '') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT' + ' @@IDENTITY'
$stepId = $cmd.ExecuteScalar()

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, UpdateDate) VALUES (?, ?, ?, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_stepId', $stepId) | Out-Null
$cmd.Parameters.AddWithValue('p_name', 'label') | Out-Null
$cmd.Parameters.AddWithValue('p_disp', 'label') | Out-Null
$cmd.Parameters.AddWithValue('p_val', 'B :?????') | Out-Null
$cmd.Parameters.AddWithValue('p_type', 'String') | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Add test to default sequence
$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'SELECT MAX(Pos) FROM SequenceTestsLink WHERE SequenceId = 1'
$maxPos = $cmd.ExecuteScalar()
if ($maxPos -eq [DBNull]::Value) { $maxPos = -1 }
$newPos = [int]$maxPos + 1

$cmd = $conn.CreateCommand()
$cmd.Transaction = $trans
$cmd.CommandText = 'INSERT INTO SequenceTestsLink (SequenceId, TestId, Pos, UpdateDate) VALUES (1, ?, ?, Now())'
$cmd.Parameters.AddWithValue('p_testId', $testId) | Out-Null
$cmd.Parameters.AddWithValue('p_pos', $newPos) | Out-Null
$cmd.ExecuteNonQuery() | Out-Null

# Commit
$trans.Commit()
Write-Host 'Successfully created Conductivity with 98 steps!'
$conn.Close()