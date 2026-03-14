# MASHA Test Sequence Complexity Analysis

**Date:** 2026-03-12
**Scope:** 142 TXT sequence files (converted from legacy RADA TPG binary .SEQ format)
**Purpose:** Client-facing summary of complexity findings and open questions for effort estimation

---

## Background

All 142 test sequence files were fully analyzed to identify patterns beyond simple linear test steps.
The analysis revealed several complexity categories with varying impact on the OTM migration effort.

---

## Complexity Findings — By Severity

### ✅ Known & Solved — No Uncertainty

| Pattern | Count | Notes |
|---------|-------|-------|
| Hardware calls (TST_YAHAB, DMM, Scope, etc.) | ~7,000 lines | Fully implemented in wrapper |
| Math operations (`calculate` +/-/×/÷) | 371 uses | Mapped to OTM Math steps |
| Inline criteria (`comp_param`) | 392 uses | Mapped to VarMins/VarMaxs |
| Conditionals & jumps (`case` / `label`) | 134 branches, 93 labels | Mapped to OTM If/Else/End If |
| Subroutine calls (`call` / `return`) | Only 2 pairs: 108→109, 105→59 | Extremely rare |

---

### ⚠️ Known But Not Yet Implemented — Planned Work

| Pattern | Count | OTM Equivalent |
|---------|-------|----------------|
| `store_mes` — save measurement to variable | 188 uses, 40+ files | GlobalVar / LocalVar assignment |
| `set` — initialize variable | 143 uses, 33 files | Math.Copy or GlobalVar write |
| `tst` — assert variable against tolerance | 101 uses, 19 files | If + criteria on computed variable |
| `screen` — display screen to operator | 194 uses | Ignore or convert to OTM Message step |
| Global variables (MEASURED, OFFSET1-3, MASK, etc.) | ~15 named vars | Must be declared as OTM GlobalVars |

> **Key insight:** These are all repeating patterns.
> Solving one example solves the entire group.

#### Global Variables That Must Exist in OTM

| Variable | Used In | Purpose |
|----------|---------|---------|
| `MEASURED` | 30+ files | Current measurement result |
| `RESULT-END` | 46+ files | Final result after calculation |
| `OFFSET1` / `OFFSET2` / `OFFSET3` | 18+ files | Calibration baseline |
| `MASK` / `MASK-1מונה` / `MASK-2מונה` | 19+ files | Digital I/O bit pattern |
| `rg-TIME` | 8 files | Timeout loop counter |
| `CICKLE-FL` | 5 files | User failure counter |
| `RG-1` / `RG-2` | 108, 109 | Values passed into subroutine |

---

### 🔴 Open Questions — No Certainty

| Pattern | Count | What Is Unknown |
|---------|-------|-----------------|
| `MEAS/PAR 4` case type | 6 uses (tests 45, 110) | Equality? Division? Modulo? Loop-exit after N iterations? |
| `CMD_*` direct register commands | 200+ uses | What do CMD_3210000–3210565 actually do? |
| `ai_start` special init mode | 4 uses (test 1 only) | Purpose unknown |

---

## Inter-Sequence Dependencies

Only **2 numeric subroutine relationships** exist across all 142 files:

| Caller | Callee | # Calls | Pattern |
|--------|--------|---------|---------|
| Test 108 | Test 109 | 18× | Test 109 is a reusable ABS/failure-counter subroutine |
| Test 105 | Test 59 | 1× | Test 59 is a resolver calibration setup sequence |

Additionally, **91 out of 142 tests** end with a call to a legacy named subroutine:
```
call |UNCOND |קטע סטנדרט|התחלת הקטע|0 |
```
This "Standard Section" displayed results in the legacy TPG system.
In OTM, results display is automatic — **this call can be safely ignored.**

---

## Complexity Tier Distribution

| Tier | # Files | Description | Effort |
|------|---------|-------------|--------|
| **Simple** — fully linear, no flow control | 46 | Straightforward step sequence | Near-automatic |
| **Minimal** — only a single `call` at end | 30 | Standard section call only | Automatic |
| **Moderate** — conditions + small loops | 61 | Repeating patterns, one example covers all | Medium |
| **Very Complex** — full algorithms | 5 | Tests 46, 48, 60, 90, 108 | Manual, individual |

> **76 files (54%)** — simple/minimal, fully automatable
> **61 files (43%)** — repeating patterns, one solved example = group solved
> **5 files (3%)** — individually complex, require manual design

---

## The 5 Most Complex Tests

| Test | Name | Why Complex |
|------|------|-------------|
| **90** | Gyro Mirror Loop 3 | Bisection servo calibration loop: 23 cases, 10 labels, 33 calculates, nested averaging |
| **46** | DC A/D Card | 10 repeated offset-removal blocks: 84 calculates, 86 comp_param |
| **48** | Resolvers | Angle measurement branching: 12 cases, 12 labels, 58 comp_param |
| **60** | Azimuth Current Amplifier | Timeout loops with failure counting: 9 cases, 37 calculates, 24 tst |
| **108** | AC A/D Card | Subroutine pattern: 18 calls to test 109, 23 set statements |

Test 90 is the most complex — it contains a full bisection algorithm for servo calibration embedded inside the test sequence.

---

## Open Questions Detail

### Q1: What does `MEAS/PAR 4` mean?
Appears in 6 places only (tests 45 and 110).
Visually similar to `MEAS=PAR 4` (equality check) but with `/` instead of `=`.
Suspected meaning: loop-exit condition after N iterations.
**To resolve:** Run test 45 on real hardware and observe behavior.

### Q2: What do `CMD_3210000–3210565` commands do?
200+ direct register write commands using legacy RADA TPG addressing.
Possible scenarios:
- Hardware initialization (can be ignored in OTM — done by drivers)
- Active test stimulation (must be translated)
- Configuration that maps to existing wrapper functions

**To resolve:** RADA TPG technical documentation or register map.

### Q3: Is the "Standard Section" subroutine needed in OTM?
91 sequences end with `call |UNCOND |קטע סטנדרט`. In legacy TPG this displayed results.
In OTM, results display is built-in.
**Recommendation:** Ignore entirely — confirm with test engineer that no special display logic is required.

### Q4: What does `ai_start` do?
Only 4 uses, all in test 1. Possible modes: AUTOMATIC, MANUAL, CLOSE CASE, RESULT.
Too rare to investigate now.
**Recommendation:** Defer — handle when test 1 is translated.

---

## Bottom Line for Effort Estimation

The migration complexity is **manageable and front-loaded**:

1. The **repeating-pattern principle** applies strongly here — solve `store_mes`, `set`, `tst`, and GlobalVars once, and 61 moderate-complexity files are covered.
2. The **5 very complex tests** each require individual analysis and manual OTM design — but they are known and bounded.
3. The **3 open questions** carry real uncertainty. `MEAS/PAR 4` in particular affects test 45 (which itself is a moderately complex file with loops). Resolution requires either hardware testing or legacy documentation.
4. `CMD_*` commands are the biggest unknown — their purpose determines whether 200+ steps need translation or can be dropped entirely.

---

## Pattern Frequency Reference (Top Functions)

| Rank | Function | Count | Category |
|------|----------|-------|----------|
| 1 | `remark` | 3,189 | Documentation |
| 2 | `TST_YAHAB` | 1,404 | Measurement (A/D) |
| 3 | `delay` | 1,193 | Timing |
| 4 | `comp_param` | 392 | Criteria |
| 5 | `calculate` | 371 | Math |
| 6 | `DISCON_MAT` / `CON_MAT` | 365 / 359 | Matrix routing |
| 7 | `CON` | 217 | Connection |
| 8 | `screen` | 194 | Legacy display |
| 9 | `store_mes` | 188 | Variable storage |
| 10 | `CON_AO_DC` | 171 | Analog output |
| 11 | `WR_DIGITAL` | 163 | Digital I/O |
| 12 | `AO_SET` | 159 | Analog output value |
| 13 | `DMM_READ` | 151 | DMM measurement |
| 14 | `set` | 143 | Variable assignment |
| 15 | `case` | 134 | Flow control |
| 16 | `call` | 116 | Subroutine call |
| 17 | `tst` | 101 | Variable assertion |
| 18 | `label` | 93 | Jump target |
