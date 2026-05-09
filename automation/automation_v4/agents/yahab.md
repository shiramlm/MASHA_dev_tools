# Agent: YAHAB (runs 3rd)

## Purpose
Verify and fix all TST_YAHAB steps. TST_YAHAB is the most-used hardware function
(1,404 calls across 142 tests). It communicates with the YAHAB card — reading and
writing registers that control the UUT's digital I/O, A/D converters, and status.

## Background

### What TST_YAHAB Does
The C# function `TST_YAHAB(command, address, value, direction)` sends a command
to the YAHAB card and returns a composite `YahabResult` object with two parts:
- **Status** (String): "OK" if the command succeeded, or an error message
- **Value** (Double): the numeric register value read back

### Read vs Write
The **command** byte determines read or write:
- **Even commands** ($00C4, $00C6) = **READ** — reads a register, returns the value
- **Odd commands** ($00C5, $00C7, $00D5) = **WRITE** — writes a value to a register

**IMPORTANT:** The direction field ("-" or a variable name) does NOT determine read/write!
A read command with direction="-" is still a READ (a "masked read" — reads and compares
against a mask value). Only the command byte matters.

### Expected Results — NOT Always "OK"
The TXT result column shows what OTM should check on the Status row:
- **Write commands**: usually expect `"OK"` (write succeeded)
- **Read commands**: expect the **hex value** that should be in the register

Examples from TXT:
```
TST_YAHAB |$00C5 |$108A |$0A05 |- |OK       ← Write, expect OK
TST_YAHAB |$00C4 |$108E |MASK  |- |$80      ← Read, expect $80
TST_YAHAB |$00C4 |$1086 |MASK  |- |$8000    ← Read, expect $8000
TST_YAHAB |$00C4 |$108A |MASK  |- |$0000    ← Read, expect $0000
TST_YAHAB |$00C6 |$0010 |$2000 |MEASURED |   ← Read into variable
```

The expected value goes into Row 2 (Status) as VarMins AND VarMaxs (string equality).
If VarMins="$80" and VarMaxs="$80", OTM checks: Status == "$80" → PASS.

### Param 3 (value field) Can Be a Variable Name
In many tests, param3 is NOT a literal hex value — it's a VARIABLE NAME:
```
set        |MASK-1   |$FF80                    ← create variable MASK-1 = $FF80
TST_YAHAB  |$00C4 |$108A |MASK-1 |- |$FF80    ← param3 = variable MASK-1 (resolved at runtime)
```
The variable name may contain Hebrew (e.g., `MASK-1מונה` = "MASK-1 counter").
Hebrew must be stripped by the messages agent first → `MASK-1`.
The variable must exist as a LocalVar and be linked in the step's inputs.

## What to Check (go through every TST_YAHAB step)

### 1. Verify 3-Row Output Pattern
Every TST_YAHAB step MUST have exactly 3 output rows:

**Row 1 — Parent container (YahabResult, ALWAYS hidden):**
```
Name = "<-- RetVal"
VarTypeName = "YahabResult"
IsReturnValue = 1
Record = 0, CompactReport = 0, VarVisible = 0, StatusReport = 0
MinPhrase = "NA", MaxPhrase = "NA"                           ← NOT NULL!
MinPhraseCompilationFileName = "NA"                          ← NOT NULL!
MaxPhraseCompilationFileName = "NA"                          ← NOT NULL!
VarMinsCriteriaVars = 0, VarMaxsCriteriaVars = 0             ← NOT NULL!
```

**Row 2 — Status check (String, criteria HERE):**
```
Name = "<-- RetVal/Status"
VarTypeName = "String"
VarMins = expected value (e.g., "OK", "$80", "$0000")
VarMaxs = SAME AS VarMins                    ← CRITICAL: must equal VarMins for string check
VarComparisonTypes = 1                       ← CRITICAL: without this, criteria never fires!
Record = 1, CompactReport = 1, VarVisible = 1, StatusReport = 0
MinPhrase = "NA", MaxPhrase = "NA"           ← NOT NULL!
+ all CompilationFileName and CriteriaVars fields
```

**Row 3 — Numeric value (Double):**
Depends on read/write mode:

| Field | Write Mode ($00C5/C7/D5) | Read Mode ($00C4/C6) |
|-------|--------------------------|----------------------|
| VarVisible | 0 (hidden) | 1 (visible) |
| Record | 0 | 1 |
| CompactReport | 0 | 1 |
| VarPrecision | 2 | 2 |
| LocalVar | (none) | linked if direction is a variable name |

All phrase fields on Row 3 must be "NA" (not NULL, not empty "").

**CRITICAL: Row 3 is type Double — hex values like $80, $F3, $0000 MUST NEVER go in VarMins/VarMaxs on Row 3.**
OTM tries to parse them as numbers → "Input string was not in a correct format" → entire test fails to load.
Hex criteria ONLY go on Row 2 (String type). Row 3 VarMins/VarMaxs must be EMPTY or numeric.

```
WRONG (crashes OTM):
  Row 2: VarMins="OK"    ← generic
  Row 3: VarMins="$80"   ← CRASH: "$80" is not a valid Double

CORRECT:
  Row 2: VarMins="$80"   ← hex check as String comparison
  Row 3: VarMins=""       ← empty, just records the numeric value
```

### 2. Read vs Write Detection
Look at the TXT command byte:
- $00C4, $00C6 = READ → step name should say "Read"
- $00C5, $00C7, $00D5 = WRITE → step name should say "Write"

Do NOT use direction ("-" vs variable name) to determine this!
Direction="-" with command=$00C4 is a masked read, NOT a write.

### 3. comp_param Absorption
If the NEXT line in TXT after TST_YAHAB is `comp_param`:
```
comp_param |0.5 |TOL ± |0.05 |MEASURED |PASS
```
1. Calculate: VarMins = 0.5 - 0.05 = 0.45, VarMaxs = 0.5 + 0.05 = 0.55
2. Put these on Row 3 (Value) of the TST_YAHAB output
3. Set VarComparisonTypes = 1 on Row 3
4. Make Row 3 visible (Record=1, CompactReport=1)
5. The comp_param must NOT exist as a separate step

**CRITICAL — comp_param steps only come from explicit `comp_param` lines in TXT.**
A `tst` line after TST_YAHAB must use rule 4 below (absorb into Row 3 via tolerance_mapping).
A `tst` line after a MATH step (Sub/Div) → handled by calculate agent (absorb into math output).
NEVER create a standalone `comp_param` step from a `tst` line.

### 4. tst Absorption
Same as comp_param but for `tst VAR |TOLERANCE`:
1. Look up tolerance name in tolerance_mapping.json
2. Put VarMins/VarMaxs on Row 3
3. Remove the separate tst step if it exists

**Note:** `tst` after TST_YAHAB absorbs into Row 3 here.
`tst` after a math step (Sub/Div/etc.) → absorbed by calculate agent, not here.

### 5. Variable Linking for Read Mode
If direction (TXT param 4) is a variable name (e.g., "MEASURED", not "-"):
1. Row 3 output must link to a LocalVar with that name
2. If the LocalVar doesn't exist → report as ERROR
3. DisplayName on Row 3 should be the variable name

### 6. DiagnosticRemark
The last `remark` line from TXT before the TST_YAHAB should be the DiagnosticRemark.
This is what the operator sees when a step fails.
If empty or contains inherited pin names from CON_MAT → report as ERROR.

## What NOT to Check
- Does not fix DMM outputs (→ dmm agent)
- Does not verify downstream variable usage (→ dataflow agent)
- Does not clean Hebrew text (→ messages agent)
