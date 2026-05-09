# Agent: Builder (runs AFTER all — Final Step)

## What It Does
Takes the corrected JSON files (after all agents finished) and writes them back
into a NEW OTM Access database file. This is the last step of the pipeline.

## Input
- Corrected JSON files from `workfiles/{test_number}/final.json`
- Only tests where validator status = "PASS" or user approved
- Original DB file as template (for structure, sequences, global vars)

## Step 1: Check Readiness
For each test to build:
1. Read `final.json`
2. Check `agent_tags.validator.status` — must be "PASS" or user-approved
3. If validator says "FAIL" → skip this test, report why
4. If test is locked → skip (keep original DB data)

## Step 2: Create Output DB
- Copy the original .data file to a NEW file: `db_output/YAHAB_TestsDefinitions_fixed.data`
- This is the working copy — original is NEVER modified
- All writes go to the copy

## Step 3: For Each Approved Test, Write Back
For each test:
1. DELETE existing test data from the output DB:
   - StepVariablesOut WHERE StepId IN (steps of this test)
   - StepVariablesIn WHERE StepId IN (steps of this test)
   - TestSteps WHERE TestId = this test
   - LocalVars WHERE TestId = this test
   (Keep TestList and SequenceTestsLink — just update steps)

2. INSERT corrected data from the JSON:
   - Insert TestSteps in Pos order
   - For each step: insert StepVariablesIn rows
   - For each step: insert StepVariablesOut rows
   - Insert LocalVars
   - Use parameterized queries (? with AddWithValue) to avoid escaping issues

3. Verify step count matches:
   - Count steps in DB after insert
   - Compare with JSON total_steps
   - If mismatch → ROLLBACK this test, report error

## Step 4: Preserve Locked Tests
Locked tests are NOT touched. Their original DB data stays exactly as-is.
The builder only writes tests that went through the pipeline and passed validation.

## Step 5: Verify DEMO #900
After all writes:
1. Dump DEMO #900 from the output DB
2. Compare against the original extraction
3. If ANY field changed → ERROR: DEMO was modified (should be impossible but verify)

## Step 6: Produce Build Report
Write `db_output/build_report.json`:
```json
{
  "built": "2026-03-20T15:00:00",
  "source_db": "db_input/YAHAB_TestsDefinitions.data",
  "output_db": "db_output/YAHAB_TestsDefinitions_fixed.data",
  "tests_written": 87,
  "tests_skipped_locked": 29,
  "tests_skipped_failed": 14,
  "tests_skipped_manual": 12,
  "demo_verified": true,
  "details": [
    {"test": 110, "status": "WRITTEN", "steps": 278},
    {"test": 46, "status": "WRITTEN", "steps": 427},
    {"test": 45, "status": "SKIPPED_LOCKED"},
    {"test": 90, "status": "SKIPPED_MANUAL", "reason": "flowcontrol: 3 retry loops need manual build"}
  ]
}
```

## Output Files
```
automation_v2/
├── db_input/
│   └── YAHAB_TestsDefinitions.data          ← original (READ ONLY)
├── db_output/
│   ├── YAHAB_TestsDefinitions_fixed.data    ← corrected DB (new file)
│   └── build_report.json                    ← what was written
```

## Important Rules
- NEVER modify the original DB in db_input/ — always create a new copy
- Use 32-bit PowerShell for all DB writes (Jet 4.0)
- Use parameterized queries for ALL values (no string concatenation in SQL)
- Preserve SequenceTestsLink positions (don't create gaps)
- NULL values in JSON → NULL in DB (not 0, not "")
- Empty string "" in JSON → parameterized empty string in DB

## Safety Checks Before Writing
1. Validator passed (or user explicitly approved)
2. DEMO #900 untouched
3. Locked tests untouched
4. Step count matches
5. No orphan StepVariablesIn/Out (every row has a valid StepId)

## Does NOT Do
- Does not fix any data — only writes what the agents already corrected
- Does not deploy to the target machine (user copies the .data file manually)
- Does not modify original DB
