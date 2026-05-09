# OTM Database Rules — Complete Reference

> Every rule here was discovered through failed deployments.
> validate_csv.py MUST check all of these before any DB insertion.

## TestSteps Fields

| Field | Required Value | Bug # | What breaks if wrong |
|-------|---------------|-------|---------------------|
| StepPhase | `NULL` (not 0) | Bug 2 | NullReferenceException |
| Condition | `NULL` (not "") | Bug 2 | NullReferenceException |
| ManualFailureAction | `63` | | |
| EnableExclude | `1` | | |
| ConstructorInstantSavedInVariableType | `6` | | |
| ConstructorInstantSavedInVariableId | `0` | | |
| ClassVariableType | `6` | | |
| ClassVariableId | `0` | | |
| FullFunctionName | Must have `()` with signature | | OTM can't call function |
| DiagnosticRemark | NO parentheses, NO em-dash, NO quotes, NO non-ASCII | Bug 6 | Load error / encoding corruption |
| StepName | Same cleaning as DiagnosticRemark | | Function signature mismatch |
| AddCaption2Report | `1` on DMM_READ with remark | | Caption not shown in report |

## StepVariablesOut Fields

| Field | Required Value | Bug # | What breaks if wrong |
|-------|---------------|-------|---------------------|
| Name | `<-- RetVal` for return-value functions | Bug 5 | OTM ignores criteria |
| MinPhrase | `"NA"` (not NULL) | Bug 1 | NullReferenceException |
| MaxPhrase | `"NA"` (not NULL) | Bug 1 | NullReferenceException |
| MinPhraseCompilationFileName | `"NA"` (not NULL) | Bug 1 | NullReferenceException |
| MaxPhraseCompilationFileName | `"NA"` (not NULL) | Bug 1 | NullReferenceException |
| VarMinsCriteriaVars | `0` (not NULL) | Bug 1 | NullReferenceException |
| VarMaxsCriteriaVars | `0` (not NULL) | Bug 1 | NullReferenceException |
| VariableBase | `10` (not NULL) | Bug 1 | NullReferenceException |
| IsReturnValue | `0` or `1` (not NULL) | Bug 1 | NullReferenceException |
| RecordOnFailure | `0` (not NULL) | Bug 1 | NullReferenceException |
| ArgOutVarId | `0` (not NULL) | Bug 1 | NullReferenceException |
| LoopCondition | `0` (not NULL) | Bug 1 | NullReferenceException |
| VarDescription | `""` empty string (not NULL) | Bug 1 | NullReferenceException |

## TST_YAHAB Output Pattern (3 rows ALWAYS)

| Row | Name | Type | Comp | Record | Compact | Visible | Notes |
|-----|------|------|------|--------|---------|---------|-------|
| 0 | `<-- RetVal` | YahabResult | 0 | 0 | 0 | 0 | Parent, always hidden |
| 1 | `<-- RetVal/Status` | String | 1 | 1 | 1 | 1 | Criteria here (OK, $hex) |
| 2 | `<-- RetVal/Value` | Double | 0/1 | 0/1 | 0/1 | 0/1 | Hidden for WRITE, visible for READ |

## Text Safety (StepName + DiagnosticRemark)

Characters that MUST NOT appear:
- `(` `)` — OTM parses as function signature → load error
- `"` — breaks CSV/DB escaping
- `—` (U+2014 em-dash) — corrupts in PowerShell/Jet → `‚?""`
- `–` (U+2013 en-dash) — same corruption
- Non-ASCII (Hebrew etc.) — renders as `???` in PowerShell
- `***`, `---`, `===` — legacy separator artifacts

## TST_YAHAB Hex Criteria Placement (CRITICAL — causes "Function not found")

Hex criteria like `$80`, `$0000`, `$8000` are STRINGS — they CANNOT go in Row 3 (Double type).
OTM tries to parse `"$80"` as a number → fails → "Input string was not in a correct format" → entire step fails to load.

**Correct placement:**
- **Row 2 (Status, String)**: VarMins=`"$80"`, VarMaxs=`"$80"` — hex criteria go HERE
- **Row 3 (Value, Double)**: visible for READ, Record=1 — but **NO criteria** (VarMins empty, VarMaxs empty, VarComparisonTypes=0)

**Wrong (causes crash):**
```
Row 2: VarMins="OK", VarMaxs="OK"     ← generic OK, no hex check
Row 3: VarMins="$80", VarMaxs="$80"   ← CRASH: "$80" is not a valid Double
```

**Correct:**
```
Row 2: VarMins="$80", VarMaxs="$80"   ← hex check as String comparison
Row 3: VarMins="", VarMaxs=""          ← just records the value, no comparison
```

**For WRITE steps:** Row 2 stays VarMins="OK" (status check only), Row 3 hidden (no value to check).

## ByRef vs RetVal Output Naming (CRITICAL)

OTM matches output rows by Name against DLL reflection. Wrong Name = OTM ignores your criteria.

| Function | Signature | Output Name | Output Type | IsReturnValue |
|----------|-----------|-------------|-------------|---------------|
| GetValue | `GetValue(Double ByRef)` | `result` | `Double&` | 0 |
| Add | `Add(Double, Double, Double ByRef)` | `result` | `Double&` | 0 |
| Sub | `Sub(Double, Double, Double ByRef)` | `result` | `Double&` | 0 |
| Mul | `Mul(Double, Double, Double ByRef)` | `result` | `Double&` | 0 |
| Div | `Div(Double, Double, Double ByRef)` | `result` | `Double&` | 0 |
| SetValue | `SetValue(Double)` | `result` | `Double&` | 0 |
| DMM_READ | `DMM_READ()` | `<-- RetVal` | `Double` | 1 |
| TST_YAHAB | `TST_YAHAB(...)` | `<-- RetVal` | `YahabResult` | 1 |
| RD_DIGITAL | `RD_DIGITAL(...)` | `<-- RetVal` | `String` | 1 |

**Rule:** If function signature has `ByRef` → Name=`"result"`, Type with `&`, IsReturnValue=0.
If function returns a value → Name=`"<-- RetVal"`, IsReturnValue=1.

## Wait intervalSec MUST Be In Seconds (CRITICAL)

OTM's Wait function expects `intervalSec` in **seconds** (Double).
The step plan's P1 column may contain milliseconds (e.g., 2000 for 2 seconds).

**Rule:** If intervalSec value > 100, it's milliseconds — divide by 1000.
- `delay SEC 2` → plan P1=2000 → intervalSec=**2.0** (not 2000)
- `delay MIL 200` → plan P1=200 → intervalSec=**0.2** (not 200)
- `delay SEC 25` → plan P1=25000 → intervalSec=**25.0**

## store_mes is NOT an OTM Step (CRITICAL)

`store_mes` = "store measurement". It stores the result of the PRECEDING measurement into a variable.
It MUST NEVER appear as a step in OTM. It is ALWAYS absorbed into the preceding measurement step.

**The preceding measurement can be ANY of:**
- `DMM_READ` — voltage/resistance measurement
- `TST_YAHAB READ` — YAHAB A/D read (Row 3 Value output)
- `SCOP_READ` — oscilloscope measurement
- Any other function that returns a measured value

**Absorption rules:**
- The store_mes row is DELETED from the step list
- The preceding measurement's output gets LocalVarPos linked to store_mes's variableName
- The TOLERANCE from store_mes's TXT result column becomes the measurement output criteria (VarMins/VarMaxs/VarComparisonTypes=1)
- If store_mes has no tolerance → measurement output has Record=1 but VarComparisonTypes=0 (just records, no pass/fail)

## store_mes and comp_param — Tolerance Transfer Rule (CRITICAL)

Both `store_mes` and `comp_param` carry a TOLERANCE on their TXT line.
This tolerance TRANSFERS to the preceding step's output — it does NOT stay on store_mes/comp_param.

**store_mes: stores measurement + transfers tolerance to measurement output**
```
TXT:
  DMM_READ |          |          |          |          |         ← measurement
  store_mes |dmm-1 |1 |0 |OFFSET1                    |0V±100mV ← tolerance HERE

OTM:
  DMM_READ output: LocalVarPos=OFFSET1, VarMins=-0.1, VarMaxs=0.1  ← tolerance MOVED here
  (store_mes step DELETED)
```

**comp_param: compares calculation result + transfers tolerance to calculation output**
```
TXT:
  calculate |minus |MEASURED |OFFSET1 |RESULT-END     ← calculation
  comp_param |0.5 |TOL ± |0.05 |MEASURED |PASS        ← tolerance HERE (center=0.5, range=±0.05)

OTM:
  Math.Sub output: VarMins=0.45, VarMaxs=0.55, VarComparisonTypes=1  ← tolerance MOVED here
  (comp_param step DELETED)
```

**The pattern is the same for both:**
1. The TXT line (store_mes or comp_param) has a tolerance/criteria
2. That tolerance belongs to the PRECEDING step's output (measurement or calculation)
3. The store_mes/comp_param line is DELETED — it is NOT an OTM step

**comp_param can follow ANY of:**
- `Math.Sub/Add` → tolerance on Sub/Add output
- `DMM_READ` → tolerance on DMM_READ output
- `TST_YAHAB READ` → tolerance on Row 3 Value (or PASS [1,1] if boolean)

**store_mes can follow ANY measurement:**
- `DMM_READ` → link output to LocalVar + transfer tolerance
- `TST_YAHAB READ` → link Row 3 to LocalVar + transfer tolerance
- `SCOP_READ` → link output to LocalVar + transfer tolerance

## TXT Steps That Are NOT OTM Steps (Summary)

These TXT functions NEVER become separate OTM steps — they modify adjacent steps:

| TXT function | What it does | Absorbed into |
|---|---|---|
| `store_mes` | Stores measurement result | Preceding measurement output → LocalVar link + tolerance |
| `comp_param` | Compares result against tolerance | Preceding Math.Sub/Add or measurement output → VarMins/VarMaxs |
| `screen N \|NO STOP` | Status display | DELETED entirely (no step) |
| `CON_READ` | Connect + read | SPLIT into CON_MAT + DMM_READ + DISCON_MAT |
| `remark` | Diagnostic text | Accumulated into DiagnosticRemark on next step |
| `tst` (after calculation) | Tolerance check on result | Absorb into preceding Sub/Add output — no GetValue step needed |
| `test` / `test_end` / `dummy` | Legacy markers | DELETED entirely |

## Pin Name Cleaning (CRITICAL — causes ConnectMatrix failed)

TXT files use format `A-J9/27`. OTM/Config.ini uses `J9-27`.
Pipeline MUST clean all pin values before DB insertion.

**Conversion rules:**
- Strip `A-` prefix: `A-J9/27` → `J9/27`
- Replace `/` with `-`: `J9/27` → `J9-27`
- Strip trailing special chars: `J9/01(` → `J9-01`
- Result: `A-J9/27` → `J9-27`

**Applies to inputs of:** CON, DISCON, CON_MAT, DISCON_MAT, RD_DIGITAL (pin), WR_DIGITAL (pin), CON_AO_DC (channel), DCON_AO_DC (channel)

## Input Parameter Names Must Match DLL (CRITICAL)

OTM matches inputs by Name against the C# parameter names from DLL reflection.
Wrong Name = OTM shows empty values even though data is in the DB.

| Function | Wrong name | Correct DLL name |
|----------|-----------|-------------------|
| idr / IdrClrFlg | `arg1, arg2, arg3, arg4` | `label, param2, param3, param4` |
| CON | `pin` | `device` |
| DISCON | `pin` | `device` |
| RD_DIGITAL | `expected` | `expectedValue` |
| WR_DIGITAL | `direction` | `bitCount` |
| SERVO_CAL | `param2, param3` | `param1, param2` |
| CON_PS_HP | `current, param3, param4` | `connection, reference, currentLimit` |
| store_mes | `param1-4` | `device, channel, index, variableName` |

**Rule:** Always use the C# parameter name, not the plan shorthand.

## comp_param Absorption (CRITICAL — must NOT be a separate step)

`comp_param` in TXT is a tolerance check on the PREVIOUS step's result. It is NOT a DLL function.
It MUST be absorbed into the previous step's output criteria.

**Pattern:**
```
Step N:   Sub/Add/DMM_READ → produces RESULT-END
Step N+1: comp_param |center |TOL ± |tolerance |MEASURED |PASS
```
→ comp_param criteria go on Step N's output: VarMins=center-tolerance, VarMaxs=center+tolerance, VarComparisonTypes=1

**Where comp_param appears after:**
- `Math.Sub/Add` → criteria on Sub/Add output (RESULT-END)
- `DMM_READ` → criteria on DMM_READ output (RetVal)
- `TST_YAHAB READ` → criteria on Row 3 (Value)

**If comp_param appears as a separate step in OTM → "Function not found" error.**

**Report visibility:** comp_param results MUST be visible:
- Record=1, CompactReport=1, VarVisible=1
- DisplayName from the comp_param remark (e.g., "Very tight: +/-2mV")

## screen NO STOP — MUST Skip (CRITICAL)

`screen 50 |NO STOP` is a status display with no operator action.
It MUST NOT create a step in OTM.

**Wrong:** InfoMessage step "screen 50: Status display" → "Function not found"
**Correct:** Skip entirely (no step created)

## call 0 — InfoMessage, NOT SubTest

`call |UNCOND |...|0` is standard results display.
- call with N > 0 → SubTest (StepType=13)
- call with N = 0 → InfoMessage (StepType=0)

## Step Type Rules

| TXT function | OTM mapping | Notes |
|---|---|---|
| `screen N \|IN KEY` | InfoMessage (26 params) | Operator prompt |
| `screen N \|Y/N` | InfoMessage | Yes/No question |
| `screen N \|NO STOP` | SKIP (no step) | Bug 8: Progressbar breaks |
| `delay` | SystemSteps.Wait | SEC→seconds, MIL→ms÷1000 |
| `set VAR = VALUE` | Math.SetValue | NOT InfoMessage (Rule 5) |
| `call N` (numeric) | SubTest StepType=13 | NOT InfoMessage (Rule 7) |
| `call Hebrew` | InfoMessage | Non-numeric = display only |
| `tst VAR \| TOL` | GetValue | NOT InfoMessage (Rule 11) |
| `run` | SerialFunctions.run | NOT otm_flow (Bug 7) |
| `remark` | DiagnosticRemark | Accumulated, cleaned |
| `test` / `test_end` / `dummy` | SKIP | |
