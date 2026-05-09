# Agent: Extractor (runs BEFORE all — Step 0)

## What It Does
Takes the OTM Access database (.data file) and extracts each test into a separate JSON file.
This is the starting point of the pipeline — creates the JSONs that all other agents work on.

## Input
- DB file in `automation_v2/db_input/YAHAB_TestsDefinitions.data`
- List of test numbers to extract (or --all)

## Step 1: Connect to DB
- Uses 32-bit PowerShell (Jet 4.0 driver)
- DB password: from config
- Read-only — does NOT modify the DB

## Step 2: For Each Test, Extract ALL Tables
Query these tables and include ALL fields (not just the ones we know about):

### TestList (test header)
```sql
SELECT * FROM TestList WHERE TestNumber = '{N}'
```
→ TestListId, DisplayName, TestNumber, Remark, TestType, etc.

### TestSteps (all steps in order)
```sql
SELECT * FROM TestSteps WHERE TestId = {TestListId} ORDER BY Pos
```
→ Every field: TestStepsId, Pos, StepName, StepActive, DllPath, ClassName,
   FunctionName, StepType, DiagnosticRemark, DiagnosticRemarkActive,
   AddCaption2Report, StepPhase, Condition, ManualFailureAction,
   EnableExclude, FullFunctionName, SubTestId, etc.

### StepVariablesIn (inputs per step)
```sql
SELECT * FROM StepVariablesIn WHERE StepId IN ({step_ids}) ORDER BY StepId, Pos
```
→ Caption, Value, Unit, Type, VarTypeName, GlobalVar, LocalVar, etc.

### StepVariablesOut (outputs per step)
```sql
SELECT * FROM StepVariablesOut WHERE StepId IN ({step_ids}) ORDER BY StepId, Pos
```
→ ALL fields: Name, DisplayName, VarTypeName, VarComparisonTypes, VarMins, VarMaxs,
   VarUnit, Record, CompactReport, VarVisible, VarPrecision, StatusReport,
   MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName,
   VarMinsCriteriaVars, VarMaxsCriteriaVars, VariableBase, IsReturnValue,
   RecordOnFailure, ArgOutVarId, LoopCondition, VarDescription,
   LocalVar, GlobalVar, AddCaption2Report, etc.

### LocalVars (test-level variables)
```sql
SELECT * FROM LocalVars WHERE TestId = {TestListId} ORDER BY Pos
```
→ LocalVarId, Name, Pos, VarTypeName, etc.

### SequenceTestsLink (position in sequence)
```sql
SELECT * FROM SequenceTestsLink WHERE TestId = {TestListId}
```
→ Pos, SequenceListId

## Step 3: Build JSON Structure
Group inputs and outputs by their StepId so each step has its own arrays:

```json
{
  "test_number": 110,
  "test_info": {
    "TestListId": 580,
    "DisplayName": "110_I/O-1 Inputs",
    "TestNumber": "110",
    "Remark": "I/O-1 Inputs",
    "TestType": 2
  },
  "total_steps": 278,
  "steps": [
    {
      "TestStepsId": 12345,
      "Pos": 0,
      "StepName": "Init: IDR Status",
      "StepActive": 1,
      "DllPath": "\\MASHA\\MASHA_Wrapper.dll",
      "ClassName": "MASHA_Wrapper.SystemFunctions",
      "FunctionName": "idr",
      "StepType": 1,
      "DiagnosticRemark": "",
      "DiagnosticRemarkActive": "True",
      "AddCaption2Report": 0,
      "StepPhase": null,
      "Condition": null,
      "inputs": [
        {"Caption": "label", "Value": "A :?????", "Unit": "", "Type": "String"}
      ],
      "outputs": []
    },
    {
      "Pos": 3,
      "StepName": "Set MASK-1???? = $FF80",
      "ClassName": "TestExecutive.Math",
      "FunctionName": "SetValue",
      "inputs": [
        {"Caption": "value", "Value": "$FF80", "Type": "Double"}
      ],
      "outputs": [
        {"Caption": "result", "Name": "result", "Type": "Double&",
         "LocalVar": null, "GlobalVar": null,
         "Record": 0, "CompactReport": 0, "VarVisible": 1}
      ]
    }
  ],
  "local_vars": [
    {"LocalVarId": 100, "Name": "OFFSET", "Pos": 0, "VarTypeName": "Double"}
  ],
  "sequence_link": {
    "Pos": 15,
    "SequenceListId": 1
  },
  "agent_tags": {}
}
```

## Step 4: Write Output
For each test, write to:
```
automation_v2/workfiles/{test_number}/input.json
```

## Step 5: Create Status Summary
Write `automation_v2/workfiles/extraction_summary.json`:
```json
{
  "extracted": "2026-03-20T10:00:00",
  "db_file": "YAHAB_TestsDefinitions.data",
  "total_tests": 144,
  "locked_tests": 29,
  "extracted_tests": 115,
  "test_list": [1, 2, 3, ..., 142]
}
```

## Important Rules
- Extract ALL fields from every table — do not skip any column
- Preserve NULL values as null in JSON (not 0, not "", not "NULL")
- Preserve exact data types (numbers as numbers, strings as strings)
- Do NOT modify any data — this is a raw extraction
- The agent_tags section starts empty — agents fill it later

## Does NOT Do
- Does not fix anything — pure extraction
- Does not interpret TXT files
- Does not write to the DB
- Does not skip locked tests (extract them too — agents will decide what to do)
