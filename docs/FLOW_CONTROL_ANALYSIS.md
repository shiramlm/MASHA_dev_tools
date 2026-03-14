# Flow Control & Advanced Patterns in Legacy Tests

## Overview

Out of 142 test files, most are simple linear sequences (hardware call → delay → measure → next).
However, **~40 tests** use advanced flow control patterns that require special handling in OTM translation.

This document catalogs all flow control patterns found, which tests use them, and how to translate each to OTM.

---

## Pattern Inventory

### 1. `comp_param` — Inline Tolerance Comparison
**392 occurrences across 40 files**

```
comp_param |expected |TOL ± |tolerance |MEASURED |result
```

**What it does:** Computes `expected ± tolerance` range, checks if MEASURED is within.

**NOT a DLL call** — this is criteria logic. In OTM it should become:
- The previous step's `StepVariablesOut` with `VarMins` / `VarMaxs`
- OR: `MeasurementFunctions.comp_param()` DLL call returning bool (current approach)

**Top files:**
| File | Test Name | Count | Usage Pattern |
|------|-----------|-------|---------------|
| 46.txt | DC Inputs to A/D | 86 | Stepped DC voltage checks on A/D channels |
| 48.txt | Resolvers Test | 58 | Angle accuracy checks (±0.05° tolerance) |
| 42.txt | — | 33 | — |
| 50.txt | — | 16 | — |
| 80.txt | — | 16 | — |
| 90.txt | Gyro Mirror Loop 3 | 13 | Servo calibration range checks |
| 87.txt | — | 13 | — |
| 95.txt | — | 13 | — |
| 93.txt | — | 12 | — |
| 84.txt | — | 12 | — |

**Common comp_param signatures seen:**
| Expected | Tolerance | Actual Range | Purpose |
|----------|-----------|--------------|---------|
| 5 | ±5 | [0, 10] | Sign check (value ≥ 0?) — used for ABS pattern |
| 0.85 | ±0.65 | [0.2, 1.5] | A/D stability (consecutive readings differ by 0.2–1.5) |
| -2.48 | ±0.1 | [-2.58, -2.38] | DC offset verification |
| various | ±0.05 | tight | Resolver angle accuracy |

---

### 2. `case` — Conditional Branching
**134 occurrences across 21 files**

```
case |MEAS=PAR 4 |LABEL |target_label |value |result
```

**What it does:** If previous step's measurement result equals `value` (param4), jump to `target_label`.

**Translation to OTM:** Use OTM Condition step or StepPhase branching.

**Top files:**
| File | Test Name | Cases | Labels | Pattern |
|------|-----------|-------|--------|---------|
| 90.txt | Gyro Mirror Loop 3 | 23 | 10 | Bisection loops for servo calibration |
| 69.txt | Gyro Supply Voltages | 18 | 18 | Timeout loops around SCOP_READ |
| 48.txt | Resolvers Test | 12 | 12 | Angle measurement branching |
| 110.txt | I/O-1 Inputs | 11 | 10 | Digital port read/compare branching |
| 60.txt | Azimuth Current Amplifier | 9 | 9 | Timeout loops for scope measurements |
| 106.txt | Write to Elevation | 9 | 3 | Signed measurement adjustment loops |
| 6.txt | — | 9 | — | — |
| 45.txt | — | 8 | 8 | — |
| 58.txt | — | 6 | 6 | — |

---

### 3. `calculate` — Math Operations
**371 occurrences across 34 files**

```
calculate |operation |operand1 |operand2 |result_var |
```

Operations: `minus` (subtract), `plus` (add), `multiply`, `divide`

**Translation to OTM:** `SystemSteps.Math.Sub()` / `Math.Add()` / `Math.Mul()` / `Math.Div()`

**Top files:**
| File | Test Name | Count | Primary Use |
|------|-----------|-------|-------------|
| 46.txt | DC Inputs to A/D | 84 | Offset removal (measured - offset) |
| 60.txt | Azimuth Current Amplifier | 37 | Voltage step calculations |
| 90.txt | Gyro Mirror Loop 3 | 33 | Servo gain adjustments |
| 58.txt | — | 22 | — |
| 57.txt | Azimuth Gyro Transducer | 16 | — |
| 50.txt | — | 12 | — |
| 93.txt | — | 12 | — |
| 87.txt | — | 13 | — |
| 95.txt | — | 13 | — |
| 84.txt | — | 12 | — |

---

### 4. `call` / `return` — Subroutine Calls
**116 call occurrences across 96 files**

```
call |UNCOND |test_number |1 |0 |
return |2 | | | |
```

**Most tests have exactly 1 `call`** — typically calling a standard results display subroutine at the end. Only **test 108** is an outlier with **19 calls** (calling test 109 as subroutine 18 times).

**Translation to OTM:** OTM supports test-to-test calls via SequenceTestsLink, but the subroutine pattern (call → return with shared variables) needs GlobalVars.

---

### 5. `tst` — Variable Assertion
**101 occurrences across 19 files**

```
tst |variable_name | | | |tolerance_name |
```

**What it does:** Checks a variable value against a named tolerance from TOL.TXT.

**Translation to OTM:** Criteria check on a GlobalVar — `VarMins`/`VarMaxs` from `tolerance_mapping.json`.

**Top files:**
| File | Test Name | Count |
|------|-----------|-------|
| 60.txt | Azimuth Current Amplifier | 24 |
| 90.txt | Gyro Mirror Loop 3 | 8 |
| 57.txt | Azimuth Gyro Transducer | 8 |
| 69.txt | Gyro Supply Voltages | 6 |
| 58.txt | — | 6 |
| 106.txt | Write to Elevation | 5 |
| 54.txt | — | 4 |
| 66.txt | — | 4 |

---

### 6. `set` — Variable Assignment
**143 occurrences across 33 files**

```
set |variable_name |value_or_variable | | |
```

**Translation to OTM:** OTM SetVariable or GlobalVars assignment.

**Top files:**
| File | Test Name | Count | Variables Set |
|------|-----------|-------|---------------|
| 108.txt | AC Input to A/D | 23 | RG-1, RG-2, CICKLE-FL, MEASURE-1..30 |
| 34.txt | I/O-2 Discrete Inputs | 16 | MASK-1, MASK-2, COUNT |
| 110.txt | I/O-1 Inputs | 14 | MASK, COUNT, TIME |
| 64.txt | I/O-1 Outputs | 10 | — |
| 90.txt | Gyro Mirror Loop 3 | 9 | RG, COUNT, ADJUST-1, OFFSET |

---

## Complex Flow Patterns (Ranked)

### Tier 1: Very Complex (need careful OTM design)

| Rank | File | Test Name | case | label | calc | comp | tst | set | call | Total |
|------|------|-----------|------|-------|------|------|-----|-----|------|-------|
| 1 | 90 | Gyro Mirror Loop 3 | 23 | 10 | 33 | 13 | 8 | 9 | 1 | **97** |
| 2 | 46 | DC Inputs to A/D | 0 | 0 | 84 | 86 | 0 | 3 | 1 | **174** |
| 3 | 60 | Azimuth Current Amplifier | 9 | 9 | 37 | 0 | 24 | 6 | 1 | **86** |
| 4 | 48 | Resolvers Test | 12 | 12 | 0 | 58 | 0 | 6 | 1 | **89** |
| 5 | 110 | I/O-1 Inputs | 11 | 10 | 0 | 0 | 0 | 14 | 1 | **36** |

### Tier 2: Moderately Complex

| Rank | File | Test Name | case | label | calc | comp | tst | set | call |
|------|------|-----------|------|-------|------|------|-----|-----|------|
| 6 | 69 | Gyro Supply Voltages | 18 | 18 | 0 | 0 | 6 | 6 | 1 |
| 7 | 108 | AC Input to A/D Card | 0 | 0 | 0 | 2 | 2 | 23 | 19 |
| 8 | 106 | Write to Elevation | 9 | 3 | 5 | 2 | 5 | 3 | 0 |
| 9 | 58 | — | 6 | 6 | 22 | 3 | 6 | 4 | 1 |
| 10 | 57 | Azimuth Gyro Transducer | 0 | 0 | 16 | 0 | 8 | 3 | 1 |

### Tier 3: Simple with Some Flow

| File | Pattern |
|------|---------|
| 45, 50, 80, 84, 87, 93, 95 | comp_param only (linear check sequences) |
| 34, 64 | set + case (digital I/O mask patterns) |
| 54, 66 | tst only (simple variable assertions) |
| 42 | comp_param heavy but linear |

---

## Identified Flow Archetypes

### Archetype A: Manual ABS (Absolute Value)
**Files:** 109 (subroutine), called from 108

```
calculate  |minus    |RG-2   |RG-1    |MEASURED     ← subtract
comp_param |5        |TOL ±  |5       |MEASURED     ← sign check: [0, 10]
case       |MEAS=PAR4|LABEL  |SKIP    |1            ← if positive, skip negate
calculate  |multiply |MEASURED|-1     |MEASURED     ← negate
label      |SKIP     |
```

**OTM Translation:** Replace entire block with `Math.Abs()` if available, or implement as condition step.

---

### Archetype B: Timeout Loop (Scope/DMM)
**Files:** 60, 69, 58, 102, 98

```
set        |rg-TIME  |0                              ← reset counter
label      |LOOP-TOP |
SCOP_READ  | ...     |                |MEASURED      ← read measurement
calculate  |plus     |rg-TIME |1      |rg-TIME       ← increment counter
comp_param |50       |TOL ±   |50     |rg-TIME       ← timeout at 100?
case       |MEAS=PAR4|LABEL   |LOOP-TOP|0            ← if not timed out, loop
```

**OTM Translation:** OTM has built-in retry/timeout mechanisms for steps. Can use step timeout + retry count.

---

### Archetype C: Bisection / Servo Calibration Loop
**Files:** 90, 106

```
set        |RG       |initial_value
set        |ADJUST-1 |0.1
label      |LOOP     |
AO_SET     | ...     |RG                             ← set voltage
TST_YAHAB  | ...     |MEASURED                       ← read A/D
calculate  |minus    |MEASURED|OFFSET |RESULT         ← remove offset
comp_param |target   |TOL ±   |range  |RESULT         ← check range
case       |MEAS=PAR4|LABEL   |DONE   |1              ← if in range, done
calculate  |plus/minus|RG     |ADJUST-1|RG            ← adjust voltage
case       |...      |LABEL   |LOOP   |...            ← loop back
label      |DONE     |
```

**OTM Translation:** Complex — may need OTM loop construct with condition, or implement as DLL method that encapsulates the entire calibration.

---

### Archetype D: Offset Removal + Stepped Measurement
**Files:** 46, 50, 84, 87, 93, 95

```
TST_YAHAB  | ...     |OFFSET                         ← read baseline offset
AO_SET     | ...     |voltage_step                   ← set test voltage
TST_YAHAB  | ...     |MEASURED                       ← read at test point
calculate  |minus    |MEASURED|OFFSET |RESULT         ← remove offset
comp_param |expected |TOL ±   |tol    |RESULT         ← check result
```

**OTM Translation:** Mostly linear, comp_param becomes criteria on the calculate step's output.

---

### Archetype E: Digital I/O Mask Pattern
**Files:** 34, 64, 110

```
set        |MASK     |$expected_bits
WR_DIGITAL | ...     |data                           ← write port
TST_YAHAB  | ...     |MEASURED                       ← read back
case       |MEAS=PAR4|LABEL   |PASS   |MASK          ← compare with expected
```

**OTM Translation:** TST_YAHAB output criteria with expected mask value.

---

### Archetype F: Failure Counter
**Files:** 108, 109 (subroutine pattern)

```
set        |CICKLE-FL|0                              ← reset failure counter
... (repeated measurement block calling subroutine 109) ...
tst        |CICKLE-FL|          |     |     |3 ERRORS ← max 3 failures allowed
```

Test 109 increments `CICKLE-FL` on each failed comparison:
```
calculate  |plus     |CICKLE-FL|1    |CICKLE-FL      ← count failure
```

**OTM Translation:** Use OTM GlobalVar for counter, increment via Math.Add on failure branch.

---

## Global Variables Catalog

Variables that need to be in OTM's `GlobalVars` table for cross-step / cross-test sharing:

| Variable | Used In | Purpose |
|----------|---------|---------|
| MEASURED | 108, 109, 46, 60, 90, 106, + many | Current measurement result |
| RG-1 | 108, 109 | Register value 1 (A/D reading pair) |
| RG-2 | 108, 109 | Register value 2 (A/D reading pair) |
| CICKLE-FL | 108, 109, 46 | Failure counter |
| RG | 90, 106 | Servo voltage setpoint (calibration variable) |
| RG-RESULT | 90 | Calibration result storage |
| COUNT | 34, 64, 110 | Loop/iteration counter |
| ADJUST-1 | 90 | Servo adjustment step size |
| OFFSET | 46, 90, 106 | Baseline offset measurement |
| OFFSET1 / OFFSET2 / OFFSET3 | 60, 90 | Multiple offset storage |
| rg-TIME | 60, 69 | Timeout loop counter |
| MASK / MASK-1 / MASK-2 | 34, 110 | Expected digital I/O bit patterns |
| MEASURE-1..10, MEASURE-21..30 | 108 | A/D reading storage (10 per channel) |
| RESULT-END / RESULT1-END / RESULT2-END | 48, 60, 90 | Final computed results |
| TIME | 60, 110 | Timing variable |

---

## Recommendations for OTM Translation

1. **comp_param as criteria (not DLL call):** For simple linear sequences (Archetype D), comp_param should become VarMins/VarMaxs on the previous step. For conditional branches (Archetypes A, B, C), keep as DLL call returning bool.

2. **Subroutine pattern (108→109):** OTM can call other tests, but shared GlobalVars must be pre-populated. Consider inlining test 109 logic using Math.Abs.

3. **Timeout loops (Archetype B):** Replace with OTM step retry + timeout settings rather than manual loop.

4. **Bisection loops (Archetype C):** Most complex pattern. Consider implementing as a single DLL method (e.g., `ServoFunctions.CalibrateServo()`) that encapsulates the entire loop internally.

5. **Failure counters:** Use OTM GlobalVars + Math.Add on failure branch.

6. **Priority order for implementation:**
   - Tier 3 tests first (simple, mostly linear)
   - Tier 2 next (moderate complexity, known patterns)
   - Tier 1 last (need architectural decisions on loops/calibration)
