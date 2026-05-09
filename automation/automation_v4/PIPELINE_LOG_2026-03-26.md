# Pipeline Run Log — 2026-03-26

## Tests Processed: 23, 64, 65, 75

## Pipeline Flow
```
all_step_plans.md → plan_to_csv.py (raw CSVs)
  → pipeline-agent per test (12 sub-agents fix CSVs)
    → validate_csv.py (15 checks, 1285 total) → PASSED
      → csv_to_db.py (pending user approval)
```

## Agent Fixes Applied

### Test 23 — D/A Reference Voltages (20 steps, 3 LocalVars)
| Agent | Fix | Count |
|-------|-----|-------|
| calculate | Wait intervalSec: SEC→seconds, MIL→ms/1000 | 4 rows |
| dmm | ClassName: `MASHA_Wrapper.MASHA_Wrapper` → correct classes | 11 rows |
| dataflow | LocalVars VarPrecision: 1→2 | 3 rows |
| **Total** | | **18 fixes** |

### Test 64 — I/O-1 Outputs (61 steps)
| Agent | Fix | Count |
|-------|-----|-------|
| validator | Removed spurious LocalVar "none \| Flow Control: none" | 1 row |
| **Total** | | **1 fix** |

### Test 65 — I/O-2 Outputs (51 steps)
| Agent | Fix | Count |
|-------|-----|-------|
| matrix | CON_MAT StepName: "was CON_READ" → signal names | 2 rows |
| digital | RD_DIGITAL HIGH/LOW: complementary bit pattern corrected | 8 rows |
| **Total** | | **10 fixes** |

Note: yahab-agent changed VariableBase 10→16 for hex display (4 rows), but reverted to 10 for safety (no verified baseline for VariableBase=16).

### Test 75 — Gyro Discrete (23 steps)
| Agent | Fix | Count |
|-------|-----|-------|
| messages | Hebrew text cleaned in idr/IdrClrFlg params | 3 rows |
| yahab | Structural: removed spurious DMM_SETUP, fixed WRITE values, restored missing Wait | 5 rows |
| **Total** | | **8 fixes** |

## Plan Fixes Applied
- `all_step_plans.md` line 637: Test 23 step count 18→20

## Validation Results
15/15 checks passed, 1285 total checks, 0 errors.

## Files Modified
- `automation_v4/stage3_csv/output/TestSteps.csv`
- `automation_v4/stage3_csv/output/StepVariablesIn.csv`
- `automation_v4/stage3_csv/output/StepVariablesOut.csv`
- `automation_v4/stage3_csv/output/LocalVars.csv`
- `automation_v4/all_step_plans.md` (step count fix)
