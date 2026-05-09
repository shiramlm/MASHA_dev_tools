# MASHA V4 Pipeline — Version 0.2

**Locked: 2026-03-27**
**Status: STABLE — verified and approved**

## Pipeline Flow
```
all_step_plans.md (source of truth)
  → plan_to_csv.py (raw CSVs, multi-format parser)
    → apply_agent_fixes.py (agent rule fixes)
      → validate_csv.py (18 checks, blocks on failure)
        → csv_to_db.py (insert into .data from clean base)
```

## Validated On
- Tests: 23, 64, 65, 75
- 3 reproducible runs — identical output (13,410,304 bytes)
- 18/18 validation checks pass (1285 total checks)
- 54 agent fixes applied per run

## Rules Encoded (OTM_RULES.md)
1. TestSteps: StepPhase=NULL, Condition=NULL, ManualFailureAction=63
2. StepVariablesOut: 6 NOT-NULL fields (MinPhrase=NA, VariableBase=10, etc.)
3. TST_YAHAB: 3-row pattern (YahabResult hidden, Status with criteria, Value)
4. TST_YAHAB hex criteria: on Row 2 (String), NOT Row 3 (Double)
5. Text safety: no parentheses, no em-dash, no quotes, no non-ASCII
6. ByRef functions: Name="result", Type="Double&", IsReturnValue=0
7. RetVal functions: Name="<-- RetVal", IsReturnValue=1
8. RD_DIGITAL: Type=String, mins=HIGH/LOW, expectedValue param name
9. Wait: intervalSec in seconds (>100 = milliseconds, divide by 1000)
10. Input param names match DLL (function-specific: CON→device, idr→label, etc.)

## Files (automation_v4/)
- `plan_to_csv.py` — multi-format parser with param name fixes
- `apply_agent_fixes.py` — agent rule safety net (54 fixes)
- `validate_csv.py` — 18 validation checks
- `csv_to_db.py` — CSV → Access DB via 32-bit PowerShell
- `OTM_RULES.md` — complete OTM field rules reference
- `agents/*.md` — 16 agent rule files (source of domain knowledge)
- `all_step_plans.md` — 102 test step plans (single source of truth)

## DB Files
- `db_input/YAHAB_TestsDefinitions_atp_v0.1.data` — clean baseline (NEVER modify)
- `db_output/YAHAB_TestsDefinitions_atp_v0.2.data` — output with tests 23, 64, 65, 75
- `db_output/YAHAB_TestsDefinitions_atp_v0.3.data` — v0.2 + tests 78-100 (22 tests)

## Locked Tests (pipeline-verified, NEVER regenerate)
23, 64, 65, 75
