# Tests 94, 95 — comp_param Absorption Fix

## Status: PENDING
## Date: 2026-03-31

## Problem
comp_param lines appear as separate DLL steps calling MeasurementFunctions.comp_param.
This is WRONG. comp_param is NOT a DLL function — it's criteria that should be
absorbed into the PREVIOUS step's output (the calculate step that produces RESULT-END).

## The Pattern (repeats many times)
```
TXT:
  calculate  |minus  |MEASURED  |OFFSET1  |RESULT-END|
  comp_param |-6.12  |TOL +/-   |0.2      |RESULT-END|PASS

Current CSV (WRONG):
  Step N:   Math.Sub  MEASURED - OFFSET1 -> RESULT-END  (no criteria)
  Step N+1: comp_param -6.12 +/- 0.2                    (separate step)

Should be (CORRECT):
  Step N:   Math.Sub  MEASURED - OFFSET1 -> RESULT-END
            Output: VarMins=-6.32, VarMaxs=-5.92, VarComparisonTypes=1
  (no comp_param step at all)
```

## How comp_param works
`comp_param |center |TOL +/- |tolerance |variable |PASS`
- Lower = center - tolerance
- Upper = center + tolerance
- These become VarMins/VarMaxs on the PREVIOUS step's output row
- The comp_param step itself is DELETED

## Test 94 — 4 comp_param to absorb

| CSV Step | comp_param | Center | Tol | VarMins | VarMaxs | Absorb Into |
|----------|-----------|--------|-----|---------|---------|-------------|
| 22 | -6.12 +/- 0.2 | -6.12 | 0.2 | -6.32 | -5.92 | Step 21 (Math.Sub) |
| 28 | 6.12 +/- 0.2 | 6.12 | 0.2 | 5.92 | 6.32 | Step 27 (Math.Sub) |
| 34 | -3.4 +/- 0.1 | -3.4 | 0.1 | -3.5 | -3.3 | Step 33 (Math.Sub) |
| 40 | 3.4 +/- 0.1 | 3.4 | 0.1 | 3.3 | 3.5 | Step 39 (Math.Sub) |

### Fix in OTM for test 94:
1. DELETE steps 22, 28, 34, 40 (comp_param rows)
2. On step 21 output (RESULT-END): set VarMins=-6.32, VarMaxs=-5.92, VarComparisonTypes=1, Unit=VOLT
3. On step 27 output (RESULT-END): set VarMins=5.92, VarMaxs=6.32, VarComparisonTypes=1, Unit=VOLT
4. On step 33 output (RESULT-END): set VarMins=-3.5, VarMaxs=-3.3, VarComparisonTypes=1, Unit=VOLT
5. On step 39 output (RESULT-END): set VarMins=3.3, VarMaxs=3.5, VarComparisonTypes=1, Unit=VOLT

## Test 95 — 13 comp_param to absorb

| CSV Step | comp_param | Center | Tol | VarMins | VarMaxs | Absorb Into |
|----------|-----------|--------|-----|---------|---------|-------------|
| 20 | -9V +/- 0.25 | -9 | 0.25 | -9.25 | -8.75 | Step 19 (Math.Sub) |
| 27 | 9V +/- 0.25 | 9 | 0.25 | 8.75 | 9.25 | Step 26 (Math.Sub) |
| 34 | -5V +/- 0.14 | -5 | 0.14 | -5.14 | -4.86 | Step 33 (Math.Sub) |
| 41 | 5V +/- 0.14 | 5 | 0.14 | 4.86 | 5.14 | Step 40 (Math.Sub) |
| 49 | -9V +/- 0.25 | -9 | 0.25 | -9.25 | -8.75 | Step 48 (Math.Sub) |
| 56 | 9V +/- 0.25 | 9 | 0.25 | 8.75 | 9.25 | Step 55 (Math.Sub) |
| 63 | -5V +/- 0.14 | -5 | 0.14 | -5.14 | -4.86 | Step 62 (Math.Sub) |
| 70 | 5V +/- 0.14 | 5 | 0.14 | 4.86 | 5.14 | Step 69 (Math.Sub) |
| 85 | -5V +/- 0.15 | -5 | 0.15 | -5.15 | -4.85 | Step 84 (Math.Sub) |
| 92 | 5V +/- 0.15 | 5 | 0.15 | 4.85 | 5.15 | Step 91 (Math.Sub) |
| 99 | 2.5V +/- 0.1 | 2.5 | 0.1 | 2.4 | 2.6 | Step 98 (Math.Sub) | ← note: center is 3.75 in TXT! |
| 106 | -2.5V +/- 0.1 | -2.5 | 0.1 | -2.6 | -2.4 | Step 105 (Math.Sub) | ← note: center is -3.75 in TXT! |
| 119 | 5V +/- 0.1 | 5 | 0.1 | 4.9 | 5.1 | Step 118 (Math.Sub) |

### IMPORTANT — Check center values!
The CSV might have wrong center values. Cross-check with TXT:
- TXT line 136: comp_param |3.75 |TOL +/- |0.1 → VarMins=3.65, VarMaxs=3.85
- TXT line 145: comp_param |-3.75 |TOL +/- |0.1 → VarMins=-3.85, VarMaxs=-3.65
- CSV step 99 says 2.5 but TXT says 3.75! Verify which is correct.
- CSV step 106 says -2.5 but TXT says -3.75! Verify which is correct.

### Fix in OTM for test 95:
1. DELETE all 13 comp_param steps
2. On each preceding Math step's output (RESULT-END):
   - Set VarMins = center - tolerance
   - Set VarMaxs = center + tolerance
   - Set VarComparisonTypes = 1
   - Set Unit = VOLT
3. Verify center values against TXT source (see warning above)

## Output Row Fields (on the Math step)
When absorbing comp_param, the Math step needs an output row for RESULT-END:
| Field | Value |
|-------|-------|
| VarName | RESULT-END |
| DisplayName | (from remark, e.g. "AZ POS ERR OUT") |
| Type | Double |
| VarComparisonTypes | 1 |
| VarMins | center - tolerance |
| VarMaxs | center + tolerance |
| VarUnit | VOLT |
| Record | 1 |
| CompactReport | 1 |
| VarVisible | 1 |
| StatusReport | 0 |
| MinPhrase | NA |
| MaxPhrase | NA |

## Source Reference
- Test 94 TXT: TXT_OUTPUT/94.txt (73 lines, 4x comp_param)
- Test 95 TXT: TXT_OUTPUT/95.txt (171 lines, 13x comp_param)
- Rule: CLAUDE.md "comp_param is NOT a DLL function — it's criteria"
