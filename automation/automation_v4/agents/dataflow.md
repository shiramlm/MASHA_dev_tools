# Agent: Dataflow (runs 11th)

## Purpose
Verify the variable chain across the entire test: every variable that is READ
must have been WRITTEN first. Every variable must have a LocalVar entry.
This is a cross-agent check — it runs AFTER all domain agents because it
verifies the combined result of their work.

## Background

### What Is a Variable Chain?
A typical pattern in MASHA tests:
```
set        |MASK    |$FF80           ← WRITE: create MASK = $FF80
TST_YAHAB  |$00C4   |$108A |MASK |- ← READ: use MASK as value parameter
```
The `set` creates the variable, the TST_YAHAB reads it.
If MASK doesn't exist as a LocalVar, or the SetValue output isn't linked to it,
TST_YAHAB gets nothing at runtime → wrong measurement.

### Variable Sources (WRITE)
Variables are created by:
- `set` → SetValue (creates and assigns a value)
- TST_YAHAB read mode (direction = variable name) → stores readback in variable
- `store_mes` → stores DMM measurement in a variable
- `calculate` → stores result in a variable

### Variable Consumers (READ)
Variables are used by:
- TST_YAHAB value parameter (param 3) → the mask or value to write
- `calculate` inputs → operands for math
- `tst` → checks variable against tolerance
- `case` → compares variable for branching

### GlobalVars vs LocalVars
- **LocalVars**: test-specific, created by SetValue, stored in the test's local_vars array
- **GlobalVars**: shared across tests (RG-1, RG-2, CYCLE, CYCLE-FL)
  - GlobalVars may come from other tests — not an error if they appear without a local write

## What to Check

### 1. Every Variable READ Has a WRITE
Build two lists from all steps:
- **WRITTEN**: variables created by SetValue, TST_YAHAB read, store_mes, calculate output
- **READ**: variables used by TST_YAHAB value input, calculate inputs, tst

For each READ variable:
- Is it in the WRITTEN list? → OK
- Is it a GlobalVar (RG-1, RG-2, CYCLE, CYCLE-FL)? → OK (comes from elsewhere)
- Neither? → ERROR: "variable X is read but never written"

### 2. Every Written Variable Has a LocalVar
Every variable that appears in a SetValue output must have a matching entry in
the test's `local_vars` array. If the array is empty or the variable is missing:
- ERROR: "MASK used in 10 steps but not in local_vars"

### 3. Variable Name Consistency
The same variable must use the same spelling everywhere.
Watch for typos: "MESURE-1" vs "MEASURE-1", "OFFEST" vs "OFFSET".
Hebrew remnants: "MASK-1מונה" should be "MASK-1" everywhere.

### 4. Tolerance Chain
For every DMM_READ and SCOP_READ that has a tolerance:
- Verify the tolerance name exists in `tolerance_mapping.json`
- Verify VarMins/VarMaxs in the output row match the tolerance values
- If tolerance resolves to different values than what's in the DB → ERROR

### 5. comp_param Not Orphaned
Every `comp_param` in TXT should be absorbed into the preceding measurement step.
If a comp_param still exists as a separate step in the DB → ERROR.
The criteria should be on the measurement step's output row.

### 6. Write-Before-Read Order
Even if a variable exists, it must be WRITTEN before it's READ.
Check the step positions: the SetValue for MASK must come before the
TST_YAHAB that uses MASK. If not → ERROR: "MASK read at step 5 but written at step 8"

### 7. Math Operations Must Update Their Target Variable
When a calculate step writes back to the SAME variable it reads:
```
calculate |multiply |RG-RESULT |-15 |RG-RESULT
```
The Mul output MUST be linked to LocalVar "RG-RESULT". If not, the next step
that reads RG-RESULT gets the old value (before multiplication), not the updated one.

This is a critical chain break:
```
DMM_READ → RG-RESULT = 0.2V                   ← measurement
Mul → RG-RESULT = 0.2 × -15 = -3.0            ← scale (BUT if output not linked, lost!)
Add → RG = RG + RG-RESULT                     ← accumulate (uses 0.2 instead of -3.0!)
```
Report as ERROR: "Mul output not linked to target variable RG-RESULT"

## What NOT to Check
- Does not fix individual step outputs (→ yahab, dmm, digital agents)
- Does not clean text (→ messages agent)
- Does not verify pin names (→ matrix agent)
