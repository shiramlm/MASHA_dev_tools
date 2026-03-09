# OTM Report Analysis - 2026-03-09

## Reports Analyzed
- `2026-03-09-00-01-46_error_ID-24_full.pdf` (12 tests: 1 passed, 7 failed, 4 errors)
- `2026-03-09-00-12-14_error_ID-26_full.pdf` (4 tests: 0 passed, 0 failed, 4 errors)

---

## ISSUE CATEGORY 1: Pin Name `(SR` Suffix (BLOCKING - 34 test files affected)

### Problem
Legacy TXT files contain pin names with `(SR` suffix, e.g., `A-J7/22(SR`, `A-J1/27(SR`.
After `clean_pin()` processing, they become `J7-22(SR`, `J1-27(SR` - but Config.ini has no `(SR` entries.

### Affected Tests (from TXT_OUTPUT)
34 files: 28, 33, 34, 35, 44, 45, 48, 50, 57, 61, 62, 65, 77, 79, 80, 98, 104, 105, 108, 110, 128, 129, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142

### Unique `(SR` pins found
`J7-22(SR`, `J7-21(SR`, `J7-33(SR`, `J7-47(SR`, `J1-27(SR`, `J1-28(SR` (and possibly others)

### Fix Needed
1. Determine what `(SR` means (likely "Servo Relay" - a hardware designation)
2. **Option A**: Strip `(SR...` suffix in `clean_pin()` and add base pins (J7-22, J7-21, etc.) to Config.ini
3. **Option B**: Add full `J7-22(SR` entries to Config.ini if they map to different relays than J7-22
4. Regenerate JSON recipes after fix

### Where to Fix
- `automation/create_otm_test.py` → `clean_pin()` function (line ~270)
- `MASHA_Wrapper/Config.ini` → add missing J7-22, J7-21, J7-33, J7-47 pin mappings
- `automation/parse_tests.py` → if pin cleaning should happen at parse stage

---

## ISSUE CATEGORY 2: `+5V(PS-02)` Pin (BLOCKING - 26 test files affected)

### Problem
`+5V(PS-02)` is used in CON/DISCON operations across 26 tests. It represents a power supply connection via the matrix, but Config.ini has no entry for it.

### Affected Tests
12, 13, 16, 19, 20, 28, 33, 36, 57, 61, 62, 63, 128, 129, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142

### Fix Needed
1. Determine what physical relay `+5V(PS-02)` maps to (second power supply +5V output?)
2. Add to Config.ini [MATRIX_PINS] with correct Card:Relay mapping
3. OR: if this is a virtual PS connection (not matrix), handle differently in wrapper code

---

## ISSUE CATEGORY 3: `MUXS-x INP` Relay Names (Test 66 and others)

### Problem
`SERVO_MUX` function receives relay names like `MUXS-2 INP` which need to be connected via the relay card. The `ConnectMux()` method is **not implemented** (has TODO).

### Affected Tests
54, 58, 60, 66, 89, 90 (files containing `MUXS` references)

### Fix Needed
1. Map `MUXS-x INP` relay names to physical relays in Config.ini (or a separate MUX section)
2. Implement `ConnectMux()` in `ServoFunctions.cs` to actually drive the relay
3. Currently: SERVO_MUX logs the call but does nothing

---

## ISSUE CATEGORY 4: Test 69 - Missing Scope Pins (BLOCKING)

### Problem
Test 69 (GYRO AC voltage test) uses pins `J3-65`, `J3-66`, `J3-76`, `J3-85`, `J4-28` in CON_MAT/DISCON_MAT operations. None of these exist in Config.ini [MATRIX_PINS].

### Additional Issues
- Pin names in recipe still use old `A-J3/65` format (not cleaned to `J3-65`)
- `SCOP_SETUP` steps marked as `wrapper_pending` in JSON, but the C# code IS implemented in `ScopeFunctions.cs` - JSON needs regeneration with updated `function_mapping.json`

### Fix Needed
1. Add J3-65, J3-66, J3-76, J3-85, J4-28 to Config.ini with Card:Relay mappings
2. Clean pin names in recipe (or fix in `parse_tests.py` / `create_otm_test.py`)
3. Regenerate 69.json after fixing function_mapping for SCOP_SETUP classification

---

## ISSUE CATEGORY 5: Test 109 - Did NOT Load (TRACKING)

### Status
Test 109 was NOT included in the OTM run. User reports it didn't load.

### Analysis
Test 109 is a subroutine (19 steps) for absolute difference measurement.
Uses 3 `calculate` operations (minus, multiply, plus) which are `wrapper_pending`.

### Possible Load Failure Causes
1. `calculate` function class (`CalculationFunctions`) doesn't exist in wrapper - OTM may fail to load the DLL method
2. Test may not be inserted in DB at all (check with `--list`)
3. OR: test IS in DB but references non-existent DLL class, causing OTM load error

### Action Required
- Verify test 109 exists in DB: `python automation/create_otm_test.py --list`
- If missing, insert: `python automation/create_otm_test.py 109`
- `calculate` → should map to SystemSteps `Math.Add/Sub/Mul/Div` (not a custom wrapper class)
- Check if `function_mapping.json` has correct mapping for `calculate`

---

## ISSUE CATEGORY 6: `J2-24-42` Pin (Test 901 AO_DEMO, Test 22)

### Problem
Pin `J2-24-42` not found in Config.ini. Appears in AO_DEMO (test 901) and test 22.

### Fix Needed
This is likely a multi-pin connector range (J2 pins 24 through 42). Need to determine:
- Is this a single relay that connects all those pins?
- Or should it be broken into individual pins?

---

## ISSUE CATEGORY 7: Measurement Value Anomalies

### Test 66 (Mirror Tacho Channel)
All 10 measurements returned `0.0` (not overflow, literally zero). This means:
- Power supply IS connected (reading 0V, not overflow)
- But UUT is not producing expected voltages (5V, 24V, 26VAC, etc.)
- **Observation**: May need more time to wait after power-on before measuring. Consider adding delay steps or increasing existing delays.

### Test 26 (-15V Power Supply)
All voltage measurements read `0.0` or `0.06V`. Expected: 10V, -10V, 14-16V, -14.25 to -15.75V.
- The PS appears connected (no overflow) but output is near zero
- **Possible cause**: PS not turned on, or wrong PS channel being measured
- **Note**: The `result` field showing 0.06V (calculated +-10V sum) passes within [-0.02, 0.02] tolerance in one case - this confirms DMM is reading, just reading 0V from the circuit

### Test 901 (AO_DEMO)
- `AO 5V output` = 0.04V (expected 4.75-5.25V) - AO output not reaching UUT
- Two measurements show 24V where 4.75-5.25V or 7.6-9.6V expected - PS voltage not being changed (still at 24V from init)

---

## ISSUE CATEGORY 8: GPIB Not Found (Test 133)

### Error
`Cannot parse DMM response as double: "GPIB Not Found!;An unknown error occurr"`

### Analysis
DMM communication via GPIB failed entirely. This is a hardware/connection issue, not a code issue.
Possible causes:
- GPIB cable disconnected
- GPIB address wrong
- NI-VISA/GPIB driver issue

---

## SUMMARY TABLE

| # | Issue | Severity | Tests Affected | Type |
|---|-------|----------|---------------|------|
| 1 | `(SR` pin suffix | BLOCKING | 34 files | Config + Code |
| 2 | `+5V(PS-02)` missing | BLOCKING | 26 files | Config |
| 3 | `MUXS-x INP` not implemented | BLOCKING | 6 files | Code |
| 4 | Test 69 missing scope pins | BLOCKING | 1 file | Config |
| 5 | Test 109 not loading | TRACKING | 1 file | Investigation |
| 6 | `J2-24-42` pin | BLOCKING | 2 files | Config |
| 7 | Values all zero (tests 66, 26) | OBSERVATION | 2 tests | Hardware/Timing |
| 8 | GPIB Not Found | OBSERVATION | 1 test | Hardware |

## RECOMMENDED FIX ORDER
1. **`+5V(PS-02)`** - affects 26 tests, likely simple Config.ini addition
2. **`(SR` suffix** - affects 34 tests, needs `clean_pin()` fix + Config.ini additions
3. **Test 69 pins** - J3-65/66/76/85 + J4-28 in Config.ini
4. **`J2-24-42`** - Config.ini addition
5. **SERVO_MUX implementation** - ConnectMux() in ServoFunctions.cs
6. **Test 109** - investigate load failure
7. **Timing/delays** - tests 66, 26 may need post-power-on wait time
