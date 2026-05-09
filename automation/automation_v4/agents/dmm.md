# Agent: DMM (runs 4th)

## Purpose
Verify and fix all DMM measurement steps: DMM_SETUP, DMM_READ.
DMM_READ is the primary voltage/resistance measurement function (151 calls across tests).

## Background

### How DMM Measurement Works
1. **DMM_SETUP** configures the multimeter mode (VDC, R-2-WIRES, etc.)
2. **CON_MAT** connects the measurement relay path (pin1 to pin2 through DMM-1)
3. **DMM_READ** takes the measurement and returns the value
4. **DISCON_MAT** disconnects the relay path

The result of DMM_READ is checked against a tolerance from the TXT result column.
If the measurement falls outside the tolerance range → test FAILS.

### Tolerance Resolution
The TXT result column contains the tolerance NAME:
```
DMM_READ |          |          |          |          |SHORT
DMM_READ |          |          |          |          |OPEN
DMM_READ |          |          |          |          |"1"
```
Look up the name in `tolerance_mapping.json`:
```
SHORT → { lower: -5, upper: 30, units: "OHM" }
OPEN  → { lower: 1000000, upper: 10E99, units: "OHM" }
"1"   → { lower: 2.5, upper: 5.5, units: "VOLT" }     ← note: "1" WITH quotes is different from 1
```

**IMPORTANT:** Some tolerance names have quotes as part of the name!
`"1"` (with quotes) is index 169 = 2.5..5.5 VOLT.
`1` (without quotes) is index 46 = 1..1 BULEAN.
These are DIFFERENT tolerances. Always match the exact string from TXT.

### DisplayName — What the Operator Sees
When a DMM_READ step appears in the OTM test report, the DisplayName is shown.
This should be the signal being measured, not a generic "READ" or "dmm_read".

The signal name comes from the preceding `remark` line in TXT, or from the
CON_MAT pin connection (e.g., "J4-04 to J4-28").

## What to Check (go through EVERY DMM_READ step)

### 1. Output Row Fields
Every DMM_READ must have exactly one output row with:

| Field | Value | Why |
|-------|-------|-----|
| Name | `<-- RetVal` | DMM_READ is a return-value function |
| VarTypeName | `Double` | Returns measured value as double |
| VarComparisonTypes | 1 | Enables pass/fail checking |
| VarMins | from tolerance lower | e.g., -5 for SHORT |
| VarMaxs | from tolerance upper | e.g., 30 for SHORT |
| VarUnit | unit ID from tolerance | OHM, VOLT, etc. |
| Record | 1 | Store the measurement |
| CompactReport | 1 | Show in test report |
| VarVisible | 1 | Visible in OTM editor |
| StatusReport | 0 | Standard for measurements |
| VarPrecision | 2 | 2 decimal places |
| AddCaption2Report | 1 | Show signal name in report |
| MinPhrase | "NA" | NOT NULL |
| MaxPhrase | "NA" | NOT NULL |
| MinPhraseCompilationFileName | "NA" | NOT NULL |
| MaxPhraseCompilationFileName | "NA" | NOT NULL |
| VarMinsCriteriaVars | 0 | NOT NULL |
| VarMaxsCriteriaVars | 0 | NOT NULL |

If any field is wrong or NULL → report as ERROR.

### 2. DisplayName from Signal Remark
The DisplayName on the output row should describe WHAT is being measured:
- Best source: DiagnosticRemark on the step (from preceding remark line in TXT)
- Second source: pin connection string from preceding CON_MAT (e.g., "J4-04 to J4-28")
- Fallback: "dmm_read" (if no remark or pins available)

If DisplayName is "READ" or empty → report as ERROR with correct value.

### 3. Tolerance Exists in Mapping
The tolerance name from TXT must exist in `tolerance_mapping.json`.
If not found → report as ERROR: "tolerance 'XYZ' not in mapping".

### 4. comp_param After DMM_READ
If `comp_param` follows a DMM_READ in TXT:
```
DMM_READ   |          |          |          |          |OK
comp_param |0.5       |TOL ±     |0.05      |MEASURED  |PASS
```
The comp_param criteria (0.45..0.55) should be on the DMM_READ output row.
The comp_param should NOT exist as a separate step.

### 5. DMM_SETUP Parameters
Verify DMM_SETUP has 3 inputs: mode, range, resolution.
Common modes: VDC, VAC, R-2-WIRES, R-4-WIRES, IDC, IAC, FREQ.

### 6. store_mes Absorption (CRITICAL — store_mes is NOT an OTM step)

`store_mes` = "store measurement". It stores the result of the PRECEDING measurement into a variable.
The preceding measurement can be DMM_READ, TST_YAHAB READ, SCOP_READ, or any measurement function.
In OTM, `store_mes` does NOT exist as a separate step. It is ABSORBED into the preceding measurement's output.

**How it works:**
- TXT has: `DMM_READ` then `store_mes |dmm-1 |1 |0 |VARNAME`
- OTM has: ONE step = `DMM_READ`, output linked to LocalVar `VARNAME`

**If the step plan has `store_mes` as a SEPARATE row → convert it:**

```
BEFORE (plan has 2 rows):
  Step N:   DMM_READ                          ← measurement
  Step N+1: store_mes, variableName=OFFSET1   ← store result

AFTER (OTM has 1 step):
  Step N:   DMM_READ
            Output: <-- RetVal, Type=Double, LocalVarPos=0 (OFFSET1)
  (Step N+1 DELETED — store_mes is not an OTM step)
```

**If the step plan already has `DMM_READ: store_mes absorbed` in one row:**
- Output already has `RetVal -> VARNAME (LocalVar)` — just ensure LocalVarPos is set

**Rules:**
- `store_mes` MUST NEVER appear as FunctionName in TestSteps.csv
- The variableName from store_mes (e.g., OFFSET1, MEASURED, RG-RESULT) tells you WHICH LocalVar to link
- Look up the LocalVar position in LocalVars.csv: if OFFSET1 is Pos=0, set LocalVarPos=0
- DMM_READ output must have: Record=1, CompactReport=1, VarVisible=1, AddCaption2Report=1
- The TOLERANCE from store_mes's TXT result column becomes DMM_READ output criteria:
  - If tolerance exists (e.g., "0V+/-100mV") → VarMins=-0.1, VarMaxs=0.1, VarComparisonTypes=1, VarUnit=1
  - If no tolerance → VarComparisonTypes=0 (just record value, no pass/fail check)
- This tolerance "belongs" to the DMM_READ output — it was originally on the store_mes line in TXT but in OTM it must be on the measurement output

**This applies to ALL tests.** Verified across 142 tests: store_mes always follows DMM_READ.

### 7. CON_READ → CON_MAT + DMM_READ Replacement
`CON_READ` is a legacy function that connects pins AND reads in one step.
It's a stub in the wrapper (not implemented). Replace with two separate OTM steps:

```
BEFORE (TXT — 1 line):
  CON_READ |A-J4/04 |A-J4/28GND |          |          |"1"

AFTER (OTM — 2 steps):
  Step N:   CON_MAT(DMM-1, J4-04, J4-28GND)     ← connect
  Step N+1: DMM_READ                              ← measure, tolerance "1" (2.5-5.5V)
  (DISCON_MAT follows later in the sequence)
```

**Rules:**
- CON_READ param1 = pin1 (clean: A-J4/04 → J4-04)
- CON_READ param2 = pin2/GND (clean: A-J4/28GND → J4-28GND)
- CON_READ result column = tolerance name (look up in tolerance_mapping.json)
- DMM device is always "DMM-1"
- DMM_READ output gets the tolerance criteria from the result column
- A DMM_SETUP must exist before this pair (check preceding steps)

**Only 3 occurrences across all tests:** test 65 (×2), test 110 (×1).

## What NOT to Check
- Does not clean text (→ messages agent)
- Does not fix TST_YAHAB outputs (→ yahab agent)
- Does not verify downstream variable use (→ dataflow agent)
