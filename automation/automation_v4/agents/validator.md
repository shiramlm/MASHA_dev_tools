# Agent: Validator (runs LAST — 12th)

## What It Does
Final gate check. READ-ONLY — does not modify the JSON.
Verifies all fixes are correct, all fields are valid, no regressions.

## Input
JSON from dataflow agent (all fixes applied).

## What It Checks (in order)

### Check 1: DEMO Comparison
If this is test 900 → verify no changes were made.
If not → verify the field patterns match DEMO format.

### Check 2: NULL Field Scan
For every output row in every step:
- MinPhrase must be "NA" (not NULL)
- MaxPhrase must be "NA" (not NULL)
- VariableBase must be 10
- All other NOT-NULL fields from rules.md

For every step:
- StepPhase must be NULL (not 0)
- Condition must be NULL (not "")

### Check 3: DLL + Class + Function Exist
For every wrapper step:
- Cross-reference against function_mapping.json
- If Class = Function (e.g., RS422-DIS = RS422-DIS) → ERROR: bad mapping
- If function not in function_mapping → ERROR: function not found

### Check 4: Remark Cleanliness
For every DiagnosticRemark:
- No `***`, `---`, `===` separators
- No `"` quotes
- No Hebrew characters (U+0590-U+05FF)
- No `?????` remnants

### Check 5: Agent Tags Complete
Every agent must have a tag in agent_tags.
If any agent is missing → ERROR: pipeline incomplete.

### Check 6: Count Summary
Count total:
- Steps with issues
- Output rows with wrong fields
- Missing LocalVars
- Flow control gaps

## Output
Final JSON + tag:
```json
{
  "agent_tags": {
    "validator": {
      "status": "3 ERRORS, 5 WARNINGS",
      "changes": 0,
      "details": [
        "ERROR: Step 12 DLL function RS422-DIS not found",
        "ERROR: Step 4 MinPhrase is NULL",
        "WARNING: Step 59 DiagnosticRemark contains +++"
      ]
    }
  }
}
```

If 0 errors → status = "PASS — ready to deploy"
If errors → status = "FAIL — N errors must be fixed"

## Does NOT Do
- Does NOT modify the JSON (read-only check)
- Does NOT deploy to DB
- Does NOT fix anything — only reports
