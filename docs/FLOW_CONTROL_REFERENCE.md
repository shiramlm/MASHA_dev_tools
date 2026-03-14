# Flow Control Complete Reference

## 1. CASE — All Branching Types

| Type | Syntax | Count | Meaning | Files |
|------|--------|-------|---------|-------|
| `MEAS=PAR 4` | `case \|MEAS=PAR 4\|LABEL\|target\|value` | 78 | If previous step result **equals** value → jump | 45,48,60,69,90,102,106,108,109,110 |
| `pass` | `case \|pass\|LABEL\|target\|0` | 14 | If previous step **passed** → jump | 45,49,58,60,69,106 |
| `fail` | `case \|fail\|LABEL\|target\|0` | 3 | If previous step **failed** → jump | 60 |
| `fail last` | `case \|fail last\|LABEL\|target\|0` | 4 | If **last iteration** failed → jump | 1,7,9,15 |
| `uncond` | `case \|uncond\|LABEL\|target\|0` | 13 | **Always** jump (like goto) | 90,106 |
| `MEAS/PAR 4` | `case \|MEAS/PAR 4\|LABEL\|target\|value` | 2 | If result **divided by** value → jump? | 45,110 |
| `L-01-01` | `case \|L-01-01\|...` | 9 | Register-based? (legacy, file 6 only) | 6 |
| *(empty)* | `case \| \| \| \| \|` | 11 | Placeholder / no-op | 102 |

### What does "pass" vs "MEAS=PAR 4" mean?

**`case |pass |LABEL |L46-2 |0`** = "If the previous step returned PASS (boolean true), jump to L46-2"
- Used after `comp_param` or `tst` — checks boolean pass/fail result
- The `0` in param4 is ignored (or means "check for pass=true")

**`case |MEAS=PAR 4 |LABEL |L109-1 |1`** = "If the previous step's measurement equals param4 value (1), jump to L109-1"
- Used after `comp_param` — the `1` means "result == 1 (true/pass)"
- More explicit version of `case |pass`

**`case |MEAS/PAR 4 |LABEL |L46-1 |10`** = "If measurement divided by 10?" — unclear, only 2 uses
- Possibly: "if CICKLE counter reached 10, jump back to loop top"
- **NEEDS INVESTIGATION IN TRAIL**

### OTM Translation (learned from your test 109)

| Legacy | OTM |
|--------|-----|
| `case \|pass\|LABEL\|target\|0` | `If(Locals.result)` + `End if` |
| Block between case and label | Inside If body |
| `case \|pass` + `dec_failur` + code + `label` | `If` / `Else` / `End if` |
| `case \|uncond\|LABEL\|target` | Unconditional - possibly OTM `GoTo`? |
| `case \|MEAS=PAR 4\|LABEL\|target\|value` | `If(Locals.result == value)` ? |

---

## 2. LABELS — Jump Targets

106 labels across 21 files. Naming convention: `L{test_number}-{sequence}`.

Labels are paired with `case` statements. In OTM → replaced by `If`/`Else`/`End if` structure.

---

## 3. dec_failur — Failure Counter Decrement

**20 uses across 7 files:** 14, 45, 49, 58, 60, 69, 106

```
case       |pass      |LABEL     |L106-3    |0         |FAIL
dec_failur |1         |
```

Always appears immediately after a `case` with result=FAIL. Decrements the internal failure counter.

**No `inc_failur` exists** — only decrement.

**Note:** This is separate from `CICKLE-FL` (user variable incremented via `calculate plus`). `dec_failur` is a built-in TPG mechanism.

**OTM equivalent:** Unknown — needs TRAIL investigation. Possibly OTM's built-in failure tracking?

---

## 4. GLOBAL VARIABLES — Complete Catalog

### Must be GlobalVars (used across multiple tests)

| Variable | Files | Purpose |
|----------|-------|---------|
| **MEASURED** | 30+ files | Current measurement result |
| **RESULT-END** | 46+ files | Final computed test result |
| **OFFSET1** | 18+ files | Calibration offset #1 |
| **OFFSET2** | 8 files | Calibration offset #2 |
| **OFFSET3** | 6 files | Calibration offset #3 |
| **MASK** | 19 files | Digital I/O bit pattern |
| **OFFSET** | 6 files | Generic baseline offset |
| **rg-TIME** | 8 files | Timeout loop counter |
| **COUNT** | 7 files | Loop iteration counter |
| **CICKLE-FL** | 5 files (45,108,109) | Failure counter (user-level) |
| **CICKLE** | 3 files (45,108,109) | Loop cycle counter |
| **RG** | 4 files (90,106) | Servo voltage setpoint |
| **RG-RESULT** | 3 files (60,90,106) | Register result accumulator |
| **ATP/PART** | 4 files (3,4,5,17) | Test identification |
| **RG-1** | 2 files (108,109) | Register pair value 1 |
| **RG-2** | 2 files (108,109) | Register pair value 2 |
| **SHIFT** | 2 files (34) | Bit shift counter |
| **TIME** | 1 file (60) | Timing variable |

### Likely Local (single-test only)

| Variable | File | Purpose |
|----------|------|---------|
| ADJUST-1 | 90 | Servo step size |
| AGND-IN, AGND-OUT | 90 | Analog ground refs |
| MEASURED-1..4 | 90 | Intermediate measurements |
| RG1, RG1-1..5, RG1-end | 90 | Register sub-values |
| RESLT1-END, RESLT2-END | 90 | Dual result storage |
| OFFSET(S2), OFFSET(S6) | 90 | Named offsets |
| OFFSET4, OFFSET4-1, OFFSET5 | 50 | Extra offsets |
| OFFSET1-1 | 80,90 | Offset variant |
| DAC, ADRESS | 40,46 | D/A address variables |
| SEQ NO., STRING NO. | 46,51 | Sequence tracking |
| MEASURE-1..30 | 108 | A/D sample storage |
| measured H, measured L | 23 | High/low measurements |
| MASK-1מונה, MASK-2מונה | 110 | Hebrew-named mask counters |
| MEASUR(A/D | 60 | A/D measurement |
| again | 14 | Retry flag |

---

## 5. OPEN QUESTIONS (Need TRAIL Investigation)

| # | Question | Where to see it | Status |
|---|----------|-----------------|--------|
| 1 | `case \|pass\|LABEL` — does OTM If(Locals.result) handle this? | Test 109 TRAIL | **Partially answered** |
| 2 | `case \|MEAS/PAR 4\|LABEL\|target\|10` — what does division mean? | Test 45 line 38 | **Unknown** |
| 3 | `dec_failur` — OTM equivalent? Built-in failure tracking? | Tests 45,106 | **Unknown** |
| 4 | `case \|uncond\|LABEL` — OTM GoTo or always-true If? | Test 90,106 | **Unknown** |
| 5 | `case \|fail\|LABEL` — If(!Locals.result)? | Test 60 | **Unknown** |
| 6 | `case \|fail last\|LABEL` — check previous iteration? | Tests 1,7,9,15 | **Unknown** |
| 7 | `ai_start \|CLOSE CASE\|0` — what is this? | Test 1 | **Unknown** |
| 8 | If/Else/End if ordering — your 109 has End if before Else? | Test 109 TRAIL | **Testing** |
| 9 | How are GlobalVars bound to Math.Sub inputs? (empty value in dump) | Test 109 TRAIL | **Unknown** |
| 10 | `tst \|CICKLE\| \| \| \|OK` — what tolerance is "OK"? | Test 45 | **Unknown** |
| 11 | `tst \|MEASURED\| \| \| \|0.65±0.45` — inline tolerance parsing? | Test 45 | **Unknown** |
| 12 | `call \|UNCOND\|קטע סטנדרט\|התחלת הקטע\|0` — Hebrew subroutine? | ~96 tests | **Unknown** |

---

## 6. SUGGESTED TRAIL EXPERIMENTS

### Priority 1: Test 45 (same patterns as 109, but with loops + dec_failur)
- ABS pattern (already known → Math.ABS)
- `case |pass|LABEL` branching
- `dec_failur` — how to handle in OTM?
- `CICKLE` loop counter (iterate 10 times)
- `CICKLE-FL` failure counter (max 3)
- `tst |MEASURED| | | |0.65±0.45` — inline tolerance
- `case |MEAS/PAR 4|LABEL|L46-1|10` — the mystery division case

### Priority 2: Test 106 (bisection servo loop)
- `case |uncond|LABEL` — unconditional jump (goto)
- `case |pass|LABEL` + `dec_failur`
- Loop that adjusts RG ±0.1 until measurement in range
- How to build a servo calibration loop in OTM?

### Priority 3: Test 69 (timeout loop with scope)
- `rg-TIME` counter for timeout
- SCOP_READ in a loop
- Multiple measurement blocks
- `dec_failur` usage

### Priority 4: Test 110 (digital I/O mask)
- `case |MEAS=PAR 4|LABEL|target|$FF80` — hex mask comparison
- `case |MEAS/PAR 4` — the division case again
- MASK variable operations
