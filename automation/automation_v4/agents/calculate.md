# Agent: Calculate (runs 2nd)

## Purpose
Verify and fix all math, variable assignment, and variable check steps.
Covers: `set` → SetValue, `calculate` → Add/Sub/Mul/Div, `tst` → GetValue,
`call N` → SubTest.

## Background

### `set` in TXT → SetValue in OTM
The TXT line `set |MASK |$0080` means: create a variable named MASK, store $0080 in it.
In OTM this becomes `TestExecutive.Math.SetValue`:
- DLL: `SystemSteps\SystemSteps.dll`
- Class: `TestExecutive.Math`
- Function: `SetValue`
- Input: value = "$0080"
- Output: result → linked to LocalVar "MASK"

**Critical:** If the output is NOT linked to a LocalVar, the value is lost.
Subsequent steps that reference MASK will get nothing. This is a silent failure —
the test runs but measurements use zero instead of the mask value.

### `calculate` in TXT → Math.Add/Sub/Mul/Div
```
calculate |plus     |VAR1 |VAR2 |RESULT   → Add(VAR1, VAR2) → RESULT
calculate |minus    |VAR1 |VAR2 |RESULT   → Sub(VAR1, VAR2) → RESULT
calculate |multiply |VAR1 |VAR2 |RESULT   → Mul(VAR1, VAR2) → RESULT
calculate |divide   |VAR1 |VAR2 |RESULT   → Div(VAR1, VAR2) → RESULT
```

**CRITICAL for Sub and Div:** Operand order matters!
`calculate |minus |MEASURED |OFFSET |MEASURED` means MEASURED = MEASURED - OFFSET.
- value1 (first operand) = MEASURED (TXT param 2)
- value2 (second operand) = OFFSET (TXT param 3)
If inputs are swapped, the result is wrong (OFFSET - MEASURED instead).
Add and Mul are commutative — order doesn't matter.

### `tst` in TXT → Tolerance on preceding step (PREFERRED) or GetValue

`tst |VARIABLE |TOLERANCE` checks a variable against a tolerance.

**PREFERRED: Absorb into preceding step.** If tst immediately follows a Sub/Add/Mul/Div
and checks the SAME variable that the calculation produced — put the tolerance
directly on the calculation's output. No GetValue step needed.

```
BEFORE (2 steps — WRONG):
  Step N:   Sub → RESULT-END (no criteria)
  Step N+1: GetValue → reads RESULT-END, checks [-0.002, 0.002]

AFTER (1 step — CORRECT):
  Step N:   Sub → RESULT-END, VarMins=-0.002, VarMaxs=0.002, VarComparisonTypes=1
  (Step N+1 DELETED — redundant, tolerance is already on the value it checks)
```

**KEEP GetValue as separate step ONLY when:**
- The value being checked was NOT produced by the immediately preceding step
- The result is used by flow control (If condition references it)
- Multiple steps need to check the same variable at different points

Same principle as comp_param and store_mes: **don't create an extra step just for tolerance — put it on the value it checks.**

### `call N` in TXT → SubTest
`call |UNCOND |name |desc |109` means call test 109 as a sub-test.
In OTM: StepType = 13 (SubTest), SubTestId = the TestListId of test 109.
`call |UNCOND |name |desc |0` is the standard results display — stays as InfoMessage.

## What to Check (go through EVERY step)

### 1. set → SetValue (not InfoMessage)
Every step that came from a TXT `set` line must be:
- Class: `TestExecutive.Math` (NOT `TestExecutive.MessagesBoxes`)
- Function: `SetValue` (NOT `InfoMessage`)

If it's mapped as InfoMessage → report as ERROR. This was a known bug.

### 2. SetValue Output Must Link to LocalVar
Every SetValue step must have an output row with:
- Caption: "result"
- Type: "Double&"
- LocalVarId: linked to a LocalVar with the variable name

If LocalVarId = 0 or NULL → the variable value is LOST at runtime.
If the LocalVar doesn't exist in the local_vars array → report as ERROR.

### 3. Math Output Must Link to LocalVar (result stored back)
Every Add/Sub/Mul/Div step stores its result in a variable. The TXT tells us WHICH variable:
```
calculate |multiply |RG-RESULT |-15 |RG-RESULT
                     ↑ input1    ↑ input2  ↑ OUTPUT variable
```
This means: `RG-RESULT = RG-RESULT × -15.0` — the result goes back into RG-RESULT.

The output row MUST have its LocalVar linked to the variable named in TXT param 4 (the result).
If LocalVarId = 0 → the calculation result is LOST. Subsequent steps that read this variable
will get the OLD value, not the updated one.

**Common pattern (voltage scaling + accumulation):**
```
Step 1:  DMM_READ → store_mes → RG-RESULT          ← measure voltage
Step 2:  Mul: RG-RESULT = RG-RESULT × -15.0        ← scale to engineering units
Step 3:  Add: RG = RG + RG-RESULT                  ← accumulate in RG
```
If step 2's output is not linked to RG-RESULT → step 3 adds the raw voltage, not the scaled value.

### 4. String SetValue Absorption (CRITICAL — eliminates unnecessary steps)

When `set` assigns a STRING value (hex, text, or any non-numeric), and that variable
is ONLY used as an input argument to a subsequent function → **DO NOT create a SetValue
step. Put the string value directly in the function's input.**

This is a GENERAL rule — applies to ANY string variable, not just MASK.

**Pattern to detect:**
```
set |VARNAME |VALUE          ← assigns a string to VARNAME
...
FUNCTION |... |VARNAME |...  ← VARNAME appears as input argument
```

**If VARNAME is only used as a function input → ABSORB:**
- Delete the SetValue step entirely
- Replace VARNAME in the function's input with the actual VALUE
- No LocalVar needed

**Examples:**
```
BEFORE (2 steps):
  SetValue(MASK = "$0080")              ← DELETE
  TST_YAHAB($00C4, $108E, MASK, -)     ← MASK is just "$0080"

AFTER (1 step):
  TST_YAHAB($00C4, $108E, "$0080", -)  ← value placed directly

BEFORE (2 steps):
  SetValue(ADRESS = "$400A")            ← DELETE
  TST_YAHAB($00C6, ADRESS, -, MEASURED) ← ADRESS is just "$400A"

AFTER (1 step):
  TST_YAHAB($00C6, "$400A", -, MEASURED) ← value placed directly
```

**When NOT to absorb (keep SetValue + LocalVar):**
- Variable is used in `calculate` (math operation) — needs numeric LocalVar
- Variable changes value AND the same value is read by multiple function calls
  with other `set` calls in between (changing variable = needs state tracking)
- Variable is used in `tst` (tolerance check) — needs LocalVar for GetValue

**Type rule (if keeping SetValue):**
When the value starts with `$` (hex prefix), output type MUST be `String&` not `Double&`.
`$0080` as Double becomes `128.0` → TST_YAHAB sends `"128"` → WRONG.

### 5. MASK Absorption — Specific Application of Rule 4

MASK is the most common case of String SetValue absorption.
`set |MASK |$XXXX` is ALWAYS followed by `TST_YAHAB ... |MASK|` — MASK is NEVER
used in calculate, tst, or any other function. Always absorb.

**Rule: Can the MASK value be placed directly in TST_YAHAB's input?**

**ABSORB** (delete SetValue, put hex directly in TST_YAHAB input) when ANY of:
- MASK is set once, used once → put value directly
- MASK is set once, used many times with **same value** → put same value in each YAHAB input
- MASK is set to different values, each used once → each YAHAB gets its own value

**KEEP LocalVar** only when:
- MASK **changes value** between uses AND the same value is read 2+ times
  (i.e., a single set feeds multiple YAHAB calls, then changes to a different value that also feeds multiple calls)

```
ABSORB example (test 64):
  set |MASK |$0080                        ← DELETE this step
  TST_YAHAB |$C4 |$108A |MASK            ← change to: value="$0080"
  set |MASK |$8000                        ← DELETE
  TST_YAHAB |$C4 |$108A |MASK            ← change to: value="$8000"

ABSORB example (test 75 — same value repeated):
  set |MASK |$0009                        ← DELETE
  TST_YAHAB |$C4 |$1190 |MASK            ← change to: value="$0009"
  TST_YAHAB |$C4 |$1190 |MASK            ← change to: value="$0009"
  set |MASK |$0009                        ← DELETE (same value again!)
  TST_YAHAB |$C4 |$1190 |MASK            ← change to: value="$0009"

KEEP example (test 110 — value changes AND reused):
  set |MASK |$0042                        ← KEEP (value used 2x below)
  TST_YAHAB |$C4 |$108A |MASK            ← uses $0042
  TST_YAHAB |$C4 |$108A |MASK            ← uses $0042 again
  set |MASK |$002F                        ← KEEP (value used 4x below)
  TST_YAHAB ... |MASK                     ← uses $002F (×4)
```

**Per-test decisions:**

| Test | Pattern | Decision |
|------|---------|----------|
| 64 | 10 different values, each used once | **ABSORB ALL** — saves 10 steps |
| 65 | Same value $8080 set 3×, used 3× | **ABSORB ALL** — saves 3 steps |
| 75 | Same value $0009 set 3×, used 5× | **ABSORB ALL** — saves 3 steps |
| 39, 58, 100 | 1:1 pattern | **ABSORB ALL** |
| 35 | Set once, used 14× (same value) | **ABSORB ALL** — saves 1 step |
| 110 | Values change AND reused 2-4× | **KEEP LocalVar** |
| 78 | Values change AND reused | **KEEP LocalVar** |
| 34 | Values change AND reused | **KEEP LocalVar** |

**Important:** MASK is NEVER used outside of TST_YAHAB. It is always the 3rd parameter
(`value` in C# signature). It is never used in DMM_READ, calculate, or any other function.
Verified across all 142 tests.

**Implementation for the agent:**
When analyzing a `set` step where variable name is `MASK` (plain, not MASK-1/MASK-2):
1. Scan forward to find all TST_YAHAB calls that use MASK before the next `set MASK`
2. If count == 1 → produce db_fix: delete the SetValue step, put hex value in TST_YAHAB input
3. If count > 1 → keep SetValue, ensure String type, ensure LocalVar linked

### 6. Sub/Div Operand Order (CRITICAL)
For every Sub or Div step, read the original TXT line:
```
calculate |minus |MEASURED |OFFSET |MEASURED
```
- inputs[0] (value1) MUST be MEASURED (TXT param 2)
- inputs[1] (value2) MUST be OFFSET (TXT param 3)

If reversed → report as ERROR with the correct order.

### 7. call N → SubTest
If a step came from `call |UNCOND |...|N` where N is a number > 0:
- StepType must be 13 (SubTest)
- SubTestId must be the TestListId of test N
- If it's InfoMessage instead → report as ERROR

Exception: `call |UNCOND |...|0` is standard results display, OK as InfoMessage.

### 8. Variable Naming
Check all variable names against the naming table in rules.md:
- CICKLE → CYCLE
- CICKLE-FL → CYCLE-FL
- MASK-1מונה → MASK-1 (Hebrew stripped by messages agent)
- MASK-2מונה → MASK-2

**Case-exact matching (CRITICAL):** Variable names in LocalVars and step inputs/outputs MUST
match the TXT exactly, including uppercase/lowercase. `MEASURED` ≠ `measured`, `OFFSET2` ≠ `offset2`.
If OTM finds `OFFSET2` in a step but LocalVars only has `offset2` → it auto-creates a NEW
variable, breaking all cross-step references.

### 9. LocalVars Array
Every variable that's assigned by SetValue must exist in the test's `local_vars` array.
If `local_vars` is empty but there are SetValue steps → report as ERROR.

**LocalVars must be test-specific (CRITICAL):** Each TestId must have its OWN LocalVar
entries. NEVER reuse LocalVarIds from another test, even if the variable names look similar.
If TestId=963 needs a var named `MEASURED`, create a NEW LocalVar entry with TestId=963.
LVId from TestId=699 named `measured` is a different variable and belongs to a different test.

### 10. Register Variables (`rg-` prefix) — Do NOT link to LocalVars

Variables whose names start with `rg-` (e.g., `rg-TIME`, `RG-RESULT`) are **REGISTER
variables** in the RADA legacy format. They are ephemeral per-execution values and must NOT
be stored in the LocalVars table.

Rules for `rg-` variables:
- **LVId = 0** on ALL steps that use them (SetValue, Add, Sub, Div, etc.)
- Their name goes in the step's VarValue field (as a text reference)
- They do NOT appear in the test's `local_vars` array
- NEVER assign them a LocalVarId from another test's LocalVars

Examples from TXT:
```
set | rg-TIME | 0                          → SetValue(value=0), LVId=0, output value="rg-TIME"
calculate | plus | rg-TIME | 1 | rg-TIME   → Add(value1=rg-TIME, value2=1), output=rg-TIME
                                              Both LVId=0, name referenced as text
calculate | minus | MEASURED | OFFSET1 | RG-RESULT
                                           → Sub: value1=MEASURED (LocalVar), value2=OFFSET1 (LocalVar)
                                              output=RG-RESULT (register, LVId=0)
calculate | divide | RG-RESULT | -0.465 | RESULT-END
                                           → Div: value1=RG-RESULT (register, LVId=0)
                                              output=RESULT-END (special pipeline var, LVId=0)
```

`RESULT-END` is also a special pipeline variable — LVId=0.

### 11. tst Lines NEVER Create comp_param Steps

`tst | VARNAME | | | CRITERIA` in TXT means: check VARNAME against CRITERIA.
Per rule 3 above (Absorb into preceding step), put the criteria on the preceding step's output.

**CRITICAL: A `tst` line MUST NEVER create a separate `comp_param` step.**
- `tst` → absorb into preceding math step output (VarMins/VarMaxs)
- `comp_param` in TXT → comp_param step (but comp_param is only created when TXT explicitly has `comp_param`)

If you see a `comp_param` step in the DB that came from a `tst` line in TXT → that is a BUG.

## What NOT to Check
- Does not fix YAHAB output rows (→ yahab agent)
- Does not fix DMM DisplayName (→ dmm agent)
- comp_param/tst after TST_YAHAB → yahab agent handles those
