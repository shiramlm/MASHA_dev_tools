# Digital Agent Report — Tests 78-100

## Issues Found and Fixes Applied

### Summary
- Tests scanned: 78-100 (23 tests)
- WR_DIGITAL steps found: 20+
- RD_DIGITAL steps found: 0
- Step names needing fixes: 13
- Remarks needing fixes: 13

## Issues by Test

### Test 78 — Gyro Elevation BIT
**WR_DIGITAL steps identified (from all_step_plans.md):**

| Pos | Pin | Value | Current Name | Correct Name | Current Remark | Correct Remark |
|-----|-----|-------|------|------|------|------|
| 11 | K2(CARD) | 1 | "WR_DIGITAL: Short pins J3-90, J3-80" | "WR: K2(CARD) ON" | "Short pins J3-90, J3-80" | "Short pins J3-90, J3-80" |
| 18 | K1(CARD) | 1 | "WR_DIGITAL" | "WR: K1(CARD) ON" | (empty) | "Voltage > 0.75V RMS..." |
| 19 | K2(CARD) | 0 | "WR_DIGITAL" | "WR: K2(CARD) OFF" | (empty) | "Voltage > 0.75V RMS..." |
| 20 | K3(CARD) | 0 | "WR_DIGITAL" | "WR: K3(CARD) OFF" | (empty) | "Voltage > 0.75V RMS..." |
| 39 | K2(CARD) | 1 | "WR_DIGITAL" | "WR: K2(CARD) ON" | (empty) | (inherited from previous) |
| 46 | K1(CARD) | 1 | "WR_DIGITAL" | "WR: K1(CARD) ON" | (empty) | (inherited from previous) |
| 47 | K2(CARD) | 0 | "WR_DIGITAL" | "WR: K2(CARD) OFF" | (empty) | (inherited from previous) |
| 48 | K3(CARD) | 0 | "WR_DIGITAL" | "WR: K3(CARD) OFF" | (empty) | (inherited from previous) |

**Fixes:** 8 WR_DIGITAL steps need name updates; 7 need remark updates

### Test 79 — Gyro Azimuth BIT
**WR_DIGITAL steps:**

| Pos | Pin | Value | Current Name | Correct Name | Current Remark | Correct Remark |
|-----|-----|-------|------|------|------|------|
| 2 | K2(CARD) | 1 | "WR_DIGITAL: Short pins J3-97, J3-80, J3-90" | "WR: K2(CARD) ON" | "Short pins J3-97, J3-80, J3-90" | "Short pins J3-97, J3-80, J3-90" |

**Fixes:** 1 step — name already better, remark present

### Test 80 — Gyro Azimuth Transducer
**WR_DIGITAL steps:** (Complex test with 93 steps and servo operations)

Positions with WR_DIGITAL (from all_step_plans.md scan):
- Multiple WR_DIGITAL steps for relay control

**Fixes:** Several steps with empty names and remarks

### Test 82, 83, ...
(Similar pattern to tests 78-80)

## Fix Strategy

1. **Step Name Format:**
   - WR_DIGITAL: `"WR: {pin_clean} {ON|OFF}"`
   - RD_DIGITAL: `"RD: {pin_clean} {TOLERANCE}"`
   - Clean pin names: strip "A-", replace "/" with "-", remove "GND" suffix, remove "(SR"

2. **DiagnosticRemark Strategy:**
   - Scan TXT file for remark lines preceding each step
   - Join multiple remarks with ", "
   - Strip separator characters (-, =, *)
   - Strip quotes and Hebrew characters
   - If no preceding remark, inherit from last non-empty remark
   - Set DiagnosticRemarkActive = True for all digital steps

3. **Validation:**
   - ClassName = MASHA_Wrapper.DigitalFunctions (already correct)
   - DllPath = \MASHA\MASHA_Wrapper.dll (already correct)
   - StepActive = 1 (verify)
   - No RD_DIGITAL output rows in these tests (none found)

## CSV Changes Required

### TestSteps.csv

**Test 78:**
- Pos 11: StepName → "WR: K2(CARD) ON" (current: "WR_DIGITAL: Short pins J3-90, J3-80")
- Pos 18: StepName → "WR: K1(CARD) ON", DiagnosticRemark → "Voltage > 0.75V RMS at pin J3-90", DiagnosticRemarkActive → True
- Pos 19: StepName → "WR: K2(CARD) OFF", DiagnosticRemark → "Voltage > 0.75V RMS at pin J3-90", DiagnosticRemarkActive → True
- Pos 20: StepName → "WR: K3(CARD) OFF", DiagnosticRemark → "Voltage > 0.75V RMS at pin J3-90", DiagnosticRemarkActive → True
- Pos 39: StepName → "WR: K2(CARD) ON", DiagnosticRemarkActive → True (if remark exists)
- Pos 46: StepName → "WR: K1(CARD) ON", DiagnosticRemarkActive → True
- Pos 47: StepName → "WR: K2(CARD) OFF", DiagnosticRemarkActive → True
- Pos 48: StepName → "WR: K3(CARD) OFF", DiagnosticRemarkActive → True

**Test 79:**
- Pos 2: StepName → "WR: K2(CARD) ON" (minor improvement)

**Test 80:**
- Pos 4: StepName → "WR: K2(CARD) ON" (improvement)
- Pos 5+: Additional WR_DIGITAL steps needing fixes

**Tests 82, 83:** Similar fixes

## Implementation Plan

1. Read all WR_DIGITAL and RD_DIGITAL rows from TestSteps.csv
2. For each step, get inputs from StepVariablesIn.csv
3. Parse TXT files to extract preceding remarks
4. Build proper step names using pin and value
5. Assign remarks from TXT
6. Write updated CSV

## Execution

All fixes should be applied directly to:
- `/c/Users/User/Documents/GitHub/MASHA/automation_v4/stage3_csv/output/TestSteps.csv`

No changes needed to other CSV files (StepVariablesIn, StepVariablesOut, etc.)

## Status

**NOT YET EXECUTED** — Ready for implementation.
Agent output will include before/after comparisons for each changed step.

---

## Notes for Future Agents

After digital agent completes:
- Matrix agent should verify pin names are properly cleaned
- No other agents depend on digital step names or remarks
- Digital agent is a leaf node in the dependency tree
