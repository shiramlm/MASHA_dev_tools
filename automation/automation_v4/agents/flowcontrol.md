# Agent: Flow Control (runs 10th)

## Purpose
Identify and classify flow control patterns in the TXT source that need to be
implemented in OTM. The legacy TPG system used `case`, `label`, `select`, and `return`
for branching and loops. OTM uses different constructs (If/Else/EndIf, While, DoWhile).

This agent mostly FLAGS issues — complex flow control needs manual OTM work.

## Background: Legacy Flow Control Keywords

### `label` — Jump Target
A label marks a position in the sequence that can be jumped TO.
```
label |RETRY_START
```
Labels themselves don't execute anything. They're just markers.

### `case` — Conditional Jump
A case tests a condition and jumps to a label if the condition is met.
```
case |MEAS=PAR4 |PASS_LABEL |PASS |MASK
```
Means: if the measurement result equals the expected value, jump to PASS_LABEL.

Special case types:
- `case |UNCOND |label` — unconditional jump (always jumps, like GOTO)
- `case |MEAS=PAR4 |label |PASS |var` — compare measurement against variable
- `case |MEAS>PAR4 |label |value |var` — greater-than comparison

### `select` — Multi-Way Branch
Starts a selection block (like switch/case in C).
```
select |variable
  case |value1 |label1
  case |value2 |label2
```

### `return` — Return from Subroutine
Returns from a `call` subroutine back to the caller.

### `call` — Subroutine Call
- `call |UNCOND |name |description |0` — unconditional call to subroutine 0 (standard results)
- `call |UNCOND |name |description |109` — call to test 109 as sub-test

## OTM StepType Reference (learned from test 45)

OTM uses StepType values to define flow control. These were extracted from test 45
(locked, manually built, verified working):

| StepType | Name | OTM Behavior | Condition Field |
|----------|------|-------------|-----------------|
| 0 | Normal | Regular step (wrapper, system, etc.) | NULL |
| 2 | End While | Closes a While block, jumps back to While | NULL |
| 4 | Label/Group | Label marker or step group header | NULL |
| 6 | End If | Closes an If or If/Else block | NULL |
| 7 | Else | Else branch of an If block | NULL |
| 14 | If | Conditional — executes next block if condition is true | `Locals.486>3` |
| 15 | While | Loop — repeats block while condition is true | `Locals.487<10` |
| 19 | Break | Exits the innermost While loop | NULL |

**Condition syntax:** Uses `Locals.{LocalVarId}` (e.g., `Locals.487<10` means LocalVar ID 487 < 10).
For compound conditions: `Abs(Locals.490)>=0.2 AND Abs(Locals.490)<=1.1`

### Full While Loop Example (from test 45, steps 5-19):
```
Step 5:  StepType=15  Condition="Locals.487<10"     ← While(CYCLE < 10)
Step 6:  StepType=0   TST_YAHAB read                ← first measurement
Step 8:  StepType=0   TST_YAHAB read                ← second measurement
Step 9:  StepType=0   Math.Sub                      ← delta = reading2 - reading1
Step 10: StepType=0   Math.ABS                      ← abs(delta)
Step 11: StepType=14  Condition="Abs(Locals.490)>=0.2 AND Abs(Locals.490)<=1.1"  ← If(in range)
Step 12: StepType=7                                 ← Else (out of range)
Step 13: StepType=0   Math.Add (FL Counter++)       ← increment failure counter
Step 14: StepType=14  Condition="Locals.486>3"      ← If(too many failures)
Step 15: StepType=19                                ← Break (exit While)
Step 16: StepType=6                                 ← End If
Step 17: StepType=6                                 ← End If
Step 18: StepType=0   Math.Add (Counter++)          ← increment loop counter
Step 19: StepType=2                                 ← End While (jump back to step 5)
```

## Flow Control Patterns in Tests

### Pattern A: If/Else (simple conditional)
Two case statements — one conditional, one unconditional — with two labels.
```
TXT:
  case  |MEAS=PAR4 |PASS_LBL |PASS |RESULT     ← if RESULT == PASS, skip to PASS_LBL
  ... (failure steps) ...                         ← else: do these
  case  |UNCOND    |END_LBL                      ← skip past the pass block
  label |PASS_LBL                                ← pass: jump target
  ... (pass steps) ...
  label |END_LBL                                 ← end: both paths continue here

OTM equivalent:
  StepType=14 (If)     Condition="Locals.{ResultVarId}=={expected}"
  StepType=7  (Else)
  ... failure steps ...
  StepType=6  (End If)
```
**Status: CAN_AUTOMATE** — Reference: test 109

### Pattern B: While Loop (backward jump with counter)
Label appears BEFORE the case (backward jump = loop).
```
TXT:
  set    |COUNTER  |10                   ← init loop counter
  label  |RETRY                          ← loop start (= While position)
  ... (measurement steps) ...
  calculate |minus |COUNTER |1 |COUNTER  ← decrement counter
  case   |MEAS>PAR4 |RETRY |0 |COUNTER  ← if COUNTER > 0, jump back to RETRY

OTM equivalent (from test 45):
  StepType=0   SetValue(CYCLE = 0)          ← init counter
  StepType=15  While  Condition="Locals.{CounterId}<10"  ← loop start
  ... measurement steps ...
  StepType=0   Math.Add(CYCLE = CYCLE + 1)  ← increment counter
  StepType=2   End While                    ← jump back to While
```

**With Break (from test 45):**
```
  StepType=15  While(CYCLE < 10)
    ... measure, compare ...
    StepType=14  If(delta in range)        ← measurement OK
    StepType=7   Else                      ← measurement BAD
      StepType=0   Add(FAIL_COUNT++)
      StepType=14  If(FAIL_COUNT > 3)      ← too many failures
        StepType=19  Break                 ← exit the While loop
      StepType=6   End If
    StepType=6   End If
    StepType=0   Add(CYCLE++)
  StepType=2   End While
```

**Status: CAN_AUTOMATE** using test 45 as template.
Condition uses `Locals.{LocalVarId}` syntax.

### Pattern C: Skip-on-Match (single retry, NOT a loop)
This is the most common pattern. It's a **single retry** — if the hardware already
has the right value, skip the corrective pulse. The case jumps FORWARD to the label.

**Full block structure (6 steps):**
```
TXT:
  Step 1:  SET_DG_PLS |SET A |1 |1 |171          ← send 171 pulses to counter
  Step 2:  TST_YAHAB  |$00C4 |$108A |MASK-1 |- |OK   ← read register (preliminary)
  Step 3:  case |MEAS=PAR 4|LABEL|L110-3|$5500   ← if result == $5500, SKIP to L110-3
  Step 4:  SET_DG_PLS |SET A |1 |1 |171          ← NOT $5500 → retry: send pulses again
  Step 5:  label L110-3                           ← continue point (both paths merge)
  Step 6:  TST_YAHAB  |$00C4 |$108A |MASK-1 |- |$5500  ← actual measurement with criteria
```

**Logic:**
1. Send pulses to counter
2. Read the register (preliminary check, result="OK" means just read it)
3. If result already == $5500 → skip retry (jump forward to label)
4. If NOT == $5500 → send pulses again (single retry)
5. Label: both paths merge here
6. Read register with actual criteria ($5500) — this is the real pass/fail

**This is NOT If/Else and NOT a loop.** The case jumps FORWARD (to the label
that comes AFTER the retry step). It's skip-on-match: "if already correct, skip retry."

**OTM equivalent:**
```
  StepType=0   SET_DG_PLS (send pulses)
  StepType=0   TST_YAHAB Read (preliminary — result="OK" = just read)
  StepType=14  If(Status != expected)         ← if NOT matching, enter retry block
  StepType=0     SET_DG_PLS (retry pulse)     ← only runs if check failed
  StepType=6   End If                         ← label position: continue
  StepType=0   TST_YAHAB Read (actual measurement with criteria)
```

**Test 110 has 8 such blocks:**

| Block | Pulses | Expected | Label | TXT Lines |
|-------|--------|----------|-------|-----------|
| 1 | 1 | $FF80 | L110-1 | 27-32 |
| 2 | 170 | $AA80 | L110-2 | 35-40 |
| 3 | 171 | $5500 | L110-3 | 42-47 |
| 4 | 170 | $0000 | L110-4 | 49-54 |
| 5 | 170 | $0000 | L110-6 | 62-67 |
| 6 | 171 | $0000 | L110-7 | 69-74 |
| 7 | 170 | $0000 | L110-8 | 76-81 |
| 8 | 2 | $0000 | L110-9 | 83-88 |

**Status: CAN_AUTOMATE** — each block becomes If(Status != expected) / retry / EndIf.

## What to Check

### 1. Find Missing Flow Control
Scan all TXT lines for `case`, `label`, `select`, `return` keywords.
These lines are SKIPPED during JSON generation (create_otm_test.py ignores them).
Report how many are missing and what patterns they form.

### 2. Classify Each Pattern
For each case/label pair, determine which pattern it is (A, B, or C).
Report: "Pattern A (If/Else) at lines 45-52, Pattern B (Retry Loop) at lines 97-129"

### 3. call with Numeric Parameter
`call |UNCOND |name |desc |109` means "call test 109 as sub-test".
This should be StepType=13 (SubTest) in OTM, NOT InfoMessage.
`call |UNCOND |name |desc |0` is the standard results display — can stay as InfoMessage.

### 4. Linear Tests (No Flow Control)
Many tests have zero case/label lines — they are purely sequential.
Report: "No flow control — test is linear" and mark as PASS.

## Master Reference: flow_control_detailed.md
**`automation_v3/flow_control_detailed.md`** (70KB) contains the complete OTM translation
for EVERY test with flow control. It includes:
- Step-by-step OTM translation with StepType values
- Line-by-line TXT→OTM mapping tables
- Flow diagrams for each algorithm
- Pattern catalog with 7+ pattern types

**Before implementing flow control for any test, READ this file first.**
It has the exact implementation plan for tests: 1, 7, 8, 9, 14, 15, 34, 45, 48, 49,
58, 60, 69, 73, 78, 90, 106, 109, 110.

## Additional Reference Documentation
These docs in `docs/` contain analysis that should also be consulted:

- **`docs/FLOW_CONTROL_ANALYSIS.md`** — 6 flow archetypes:
  - A: Manual ABS (absolute value calc)
  - B: Timeout Loop (scope/DMM with counter)
  - C: Bisection/Servo Calibration (complex)
  - D: Offset Removal + Stepped Measurement
  - E: Digital I/O Mask Pattern (write, read back, compare)
  - F: Failure Counter (count failures, check at end)

- **`docs/FLOW_CONTROL_REFERENCE.md`** — 6 CASE types with syntax:
  - `MEAS=PAR 4` (78 uses) — equality check
  - `pass` (14 uses) — previous step passed
  - `fail` (3 uses) — previous step failed
  - `fail last` (4 uses) — iteration failure
  - `uncond` (13 uses) — unconditional jump (GOTO)
  - `MEAS/PAR 4` (2 uses) — UNKNOWN (division? modulo? tests 45, 110 only)

- **`docs/COMPLEXITY_ANALYSIS.md`** — test complexity tiers, global variable catalog

### Solved Examples (locked tests — DO NOT modify, use as reference):
- **Test 109** — If/Else/EndIf (simple conditional)
- **Test 45** — While+Break loop with CICKLE counter
- **Test 69** — DoWhile loop

### Open Questions
- `MEAS/PAR 4` case type — only 2 uses (tests 45, 110). Unknown semantics.
- `ai_start` — 4 uses, possibly analog input initialization

## What NOT to Check
- Does not verify measurement steps (→ yahab, dmm, digital agents)
- Does not fix variable references (→ dataflow agent)
- Does not clean text (→ messages agent)
