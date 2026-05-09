# Global Rules — All Agents Must Follow

## How the Pipeline Works
1. A test is extracted from the OTM DB into a JSON file (e.g., `110.json`)
2. The JSON contains ALL the test's DB data: steps, inputs, outputs, local vars
3. Each agent receives the JSON from the previous agent
4. Each agent:
   - Reads the JSON (current DB state)
   - Compares against the TXT source file (ground truth)
   - FIXES issues directly in the JSON
   - Adds a TAG with what it checked and changed
   - Passes the modified JSON to the next agent
5. After all agents finish, the final JSON is the corrected version
6. The corrected JSON is written back to the DB

## Agent Tags
Every agent adds a tag to the JSON before passing it on:
```json
{
  "agent_tags": {
    "messages": {
      "status": "DONE",
      "changes": 5,
      "details": ["Fixed Hebrew in MASK-1 name", "Cleaned 3 remarks"]
    },
    "calculate": {
      "status": "DONE",
      "changes": 2,
      "details": ["Linked SetValue output to LocalVar MASK-1", "Fixed operand order in Sub"]
    }
  }
}
```

## Source of Truth
- **TXT files** (`TXT_OUTPUT/*.txt`) are the ground truth for test CONTENT (what steps should exist, what parameters they have)
- **DEMO #900** in the DB is the ground truth for DB FIELD VALUES (what fields should look like)
- When TXT says one thing and DB says another → TXT wins (fix the DB)

## Full Pipeline (14 steps)
```
STEP 0:  extractor   — DB file → one JSON per test (raw extraction, no changes)

STEP 1:  messages     — clean Hebrew, fix remarks (other agents need clean text)
STEP 2:  calculate    — fix set/tst/calculate, link LocalVars, fix operand order
STEP 3:  yahab        — fix 3-row output, read/write, comp_param absorption
STEP 4:  dmm          — fix DMM_READ output, DisplayName, tolerance
STEP 5:  matrix       — verify pins in Config.ini, fix pin names
STEP 6:  digital      — fix WR_DIGITAL parameter order
STEP 7:  analog       — fix AO/servo/counter params
STEP 8:  scope        — fix scope measurement outputs
STEP 9:  serial       — fix firmware burn mapping
STEP 10: flowcontrol  — identify case/label patterns, auto-fix simple ones
STEP 11: dataflow     — verify variable chains (cross-agent check)
STEP 12: validator    — final gate check (read-only, no fixes)

STEP 13: builder      — corrected JSONs → new DB file (only approved tests)
```

### File Flow
```
db_input/.data → [extractor] → workfiles/110/input.json
  → [messages]    → workfiles/110/after_messages.json
  → [calculate]   → workfiles/110/after_calculate.json
  → [yahab]       → workfiles/110/after_yahab.json
  → ...
  → [validator]   → workfiles/110/final.json
  → [builder]     → db_output/YAHAB_TestsDefinitions_fixed.data
```

## Locked Tests — NEVER Modify
These tests have manual modifications in OTM. Agents may ANALYZE them but must NOT change them.
If an agent finds an issue in a locked test → add to tag as WARNING only.

### Locked (verified working):
19, 20, 21, 22, 23, 25, 26, 27, 29, 36, 63, 64, 65, 75, 101, 107, 108, 109, 45, 69

### Locked (firmware burn):
33, 61, 62, 129, 131, 133

### Locked (manual flow control):
- **Test 45** — While+Break loop
- **Test 69** — DoWhile loop
- **Test 108** — SubTest calls to 109
- **Test 109** — If/Else/EndIf subroutine

### Reference (NEVER touch):
- **DEMO #900**, **AO_DEMO #901**

## DB Field Rules (from DEMO reference)
### StepVariablesOut — NEVER NULL:
| Field | Required Value |
|-------|---------------|
| MinPhrase | `"NA"` |
| MaxPhrase | `"NA"` |
| MinPhraseCompilationFileName | `"NA"` |
| MaxPhraseCompilationFileName | `"NA"` |
| VarMinsCriteriaVars | `0` |
| VarMaxsCriteriaVars | `0` |
| VariableBase | `10` |
| IsReturnValue | `0` or `1` |
| RecordOnFailure | `0` |
| ArgOutVarId | `0` |
| LoopCondition | `0` |
| VarDescription | `""` (empty string, NOT NULL) |

### TestSteps — Must be NULL (not zero/empty):
| Field | Required Value |
|-------|---------------|
| StepPhase | `NULL` |
| Condition | `NULL` |

### Report Visibility
- **CompactReport=1** is what puts a row in the OTM report
- **Record=1** means the value is stored
- **StatusReport=0** for all measurement outputs

### TST_YAHAB 3-Row Output Pattern (CRITICAL — bugs found and fixed 2026-03-20)
Every TST_YAHAB step MUST have exactly 3 output rows:

**Row 1 — Parent (YahabResult):**
```
Name="<-- RetVal", VarTypeName="YahabResult", IsReturnValue=1
Record=0, CompactReport=0, VarVisible=0, StatusReport=0
MinPhrase="NA", MaxPhrase="NA"                           ← NOT NULL!
MinPhraseCompilationFileName="NA", MaxPhraseCompilationFileName="NA"  ← NOT NULL!
VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0              ← NOT NULL!
```

**Row 2 — Status (String, criteria HERE):**
```
Name="<-- RetVal/Status", VarTypeName="String"
VarMins=expected (e.g., "OK", "$80")
VarMaxs=SAME AS VarMins                                   ← BUG FIX: was NULL
VarComparisonTypes=1                                      ← BUG FIX: was NULL (criteria never checked!)
Record=1, CompactReport=1, VarVisible=1, StatusReport=0
MinPhrase="NA", MaxPhrase="NA"                           ← NOT NULL!
MinPhraseCompilationFileName="NA", MaxPhraseCompilationFileName="NA"
VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0
```

**Row 3 — Value (Double):**
```
Name="<-- RetVal/Value", VarTypeName="Double", VarPrecision=2
MinPhrase="NA", MaxPhrase="NA"                           ← BUG FIX: was "" (empty)
MinPhraseCompilationFileName="NA", MaxPhraseCompilationFileName="NA"  ← BUG FIX: was missing
VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0              ← BUG FIX: was missing
```
Row 3 visibility depends on read/write:
- **Write mode** ($00C5/$00C7/$00D5): VarVisible=0, Record=0, CompactReport=0
- **Read mode** ($00C4/$00C6): VarVisible=1, Record=1, CompactReport=1  ← BUG FIX: was 0 when direction="-"
  (Read commands with direction="-" are masked reads — still a read!)

## Remark → DiagnosticRemark (CRITICAL for failure reports)
When a step FAILS, the operator sees DiagnosticRemark in the report.
Without it, they just see "step 12 failed" with no context.

**Rule: Every step MUST have a DiagnosticRemark.**
The remark comes from the last `remark` line in the TXT source BEFORE this step.
Remarks accumulate — multiple remark lines are joined with `, `.
This applies to ALL sequences, ALL functions, ALL agents.

Example from TXT:
```
remark     |WRITE
TST_YAHAB  |$00C5  |$108A  |$0A05  |-  |OK
RD_DIGITAL |A-J5/66 |1     |       |   |HIGH
```
→ TST_YAHAB DiagnosticRemark = "WRITE"
→ RD_DIGITAL DiagnosticRemark = "WRITE" (inherits, no new remark between them)

## Step Name — Must Include Context (CRITICAL for operator)
Every step name MUST describe what it does so the operator can identify it.
Generic names like "RD_DIGITAL" or "TST_YAHAB" are NOT acceptable.

**Rules per function type:**
- **RD_DIGITAL** (measurement function): Include pin name + expected tolerance.
  `RD_DIGITAL |A-J5/66 |1 | | |HIGH` → Name: `"RD: J5-66 HIGH"`
  `RD_DIGITAL |A-J4/24 |0 | | |LOW` → Name: `"RD: J4-24 LOW"`
  param2 is the expected value (NOT bitCount). Result column is tolerance name.
  This is a measurement: C# returns `out double result`, OTM checks against tolerance.
  HIGH = 1..1 BULEAN, LOW = 0..0 BULEAN.

- **WR_DIGITAL**: Include pin name + value written.
  `WR_DIGITAL |A-J5/96 |1 |1` → Name: `"WR: J5-96 ON"`
  `WR_DIGITAL |A-J5/96 |1 |0` → Name: `"WR: J5-96 OFF"`
  param2=bitCount (always "1"), param3=level (0=OFF, 1=ON).

- **TST_YAHAB**: Include address + read/write + remark context.
  Already handled: `"YAHAB Write $108A: WRITE"` or `"YAHAB Read $108E: READ"`

- **CON_MAT/DISCON_MAT**: Include pin names.
  Already handled: `"Matrix ON: J4-04 to J4-28"`

- **DMM_READ**: Include signal name from remark.
  Already handled: `"READ: J4-04 to J4-28"`

## Hebrew Cleaning — Applies to ALL Fields
Hebrew characters become `?????` in OTM. Clean them from:
- Variable names (e.g., `MASK-1מונה` → `MASK-1`)
- Parameter values (e.g., `A :אתחול` → `A :Init`)
- Remarks (strip separators `***`, `---`, `===`, quotes, Hebrew)
- Step names

## Output Versioning (CRITICAL)
Every .data file produced by the pipeline MUST be tagged with:
1. **Filename**: `YAHAB_TestsDefinitions_BATCH{N}.data` (e.g., `_BATCH4.data`)
2. **Manifest file**: `automation_v3/db_output/BATCH{N}_manifest.md` with:
   - Date and time of build
   - Which tests were rebuilt (list of test numbers)
   - Summary of what was fixed per test (from agent reports)
   - Which agent reports were used
   - Which pipeline bugs were fixed in this batch
3. **Cumulative table**: `automation_v3/db_output/BUILD_HISTORY.md` — one row per batch

The manifest is the record of what changed. Without it, nobody knows what's in the .data file.

## Variable Naming
| TXT Name | DB Name | Notes |
|----------|---------|-------|
| CICKLE | CYCLE | Loop counter |
| CICKLE-FL | CYCLE-FL | Loop flag |
| MASK-1מונה | MASK-1 | Strip Hebrew "מונה" (=counter) |
| MASK-2מונה | MASK-2 | Strip Hebrew "מונה" (=counter) |
| RG-1 | RG-1 | GlobalVar id=3 |
| RG-2 | RG-2 | GlobalVar id=4 |

**Hebrew in variable names:** The messages agent must strip Hebrew from ALL variable
names. Common patterns:
- `MASK-1מונה` → `MASK-1` (מונה = counter)
- `MASK-2מונה` → `MASK-2`
- Any `???` in variable names = failed Hebrew encoding, strip it

The cleaned name must be used EVERYWHERE: step names, LocalVar names, input references.
BUG FIX (2026-03-21): Hebrew in variable names was stripped by _sanitize_for_ps to "????"
instead of properly cleaned. Fixed: SetValue handler now calls _clean_input_value on var_name.

BUG FIX (2026-03-22): comp_param tolerance with unit suffix (e.g., "0.1V") broke float() parsing.
Fixed: strip [A-Za-z] suffix before conversion. Affected test 76 and others with voltage tolerances.

BUG FIX (2026-03-22): tst after TST_YAHAB was NOT absorbed into Row 3.
Only comp_param was absorbed. Fixed: TST_YAHAB look-ahead now checks for both comp_param AND tst.

BUG FIX (2026-03-22): SetValue for hex variables ($xxxx) must use String type, not Double.
Double converts $0080 → 128.0, losing the hex format that TST_YAHAB needs.
Affects: set MASK $xxxx in tests 64, 65, 110, 100, 75, etc.

BUG FIX (2026-03-22): calculate (Add/Sub/Mul/Div) output not linked to result LocalVar.
TXT param4 is the result variable (e.g., RG-RESULT). Output must be linked to that LocalVar.
Without this, Mul result is lost and subsequent steps use the old value.

## VarUnit — Measurement Units (REQUIRED on all StepVariablesOut rows)
Every output row in StepVariablesOut MUST have a correct VarUnit ID matching the measurement type.
The unit IDs reference the UnitList table in the OTM database.

**Unit ID Mapping:**

| ID | Name | Use For |
|----|------|---------|
| 0 | (none) | BULEAN, INT, HEX, pass/fail, digital, no-unit values |
| 1 | Volt | VDC, VAC, VOLT, V — voltage measurements |
| 2 | Amper | Current measurements |
| 3 | Hez | HZ — frequency measurements |
| 4 | Sec | SEC — time in seconds (e.g., scope timing, 40ms tolerance) |
| 5 | mSec | MSEC — time in milliseconds |
| 6 | uSec | USEC — time in microseconds |
| 7 | % | Percentage measurements |
| 8 | Rad | RAD — angle in radians |
| 9 | mRad | MRAD — angle in milliradians |
| 10 | deg C | Temperature (not currently used) |
| 11 | Ohm | OHM — resistance (SHORT tolerance, identity resistor) |
| 12 | mVolt | MVOLT — millivolt measurements |

**How to determine the unit:**
1. Look at the tolerance name in tolerance_mapping.json — it has a units field (e.g., SHORT -> units: "OHM")
2. Map the unit name to the ID using the table above
3. If the tolerance has no unit or is BULEAN/INT/HEX -> use VarUnit=0
4. If it's a comp_param absorbed into a Sub output -> use the unit from the comp_param context (usually VOLT=1)
5. DMM_READ with store_mes tolerance 0V+/-100mV -> VOLT (ID=1)
6. SCOP_READ with time tolerance (e.g., 40ms) -> SEC (ID=4)
7. TST_YAHAB outputs: Row 1 (YahabResult)=0, Row 2 (Status/String)=0, Row 3 (Value/Double)=0
8. RD_DIGITAL outputs: VarUnit=0 (String HIGH/LOW, no physical unit)
9. Math.Sub result with comp_param in Volts -> VOLT (ID=1)

**Common mistakes:**
- Setting VarUnit=1 (Volt) on a time measurement -> should be 4 (Sec)
- Setting VarUnit=1 (Volt) on an OK/PASS tolerance -> should be 0
- Leaving VarUnit=0 on a voltage measurement -> should be 1
- Using string unit name instead of numeric ID -> must be numeric

## Config.ini Pin Verification (CRITICAL — missing pins crash at runtime)
Every pin used in CON_MAT/DISCON_MAT/CON/DISCON/WR_DIGITAL/RD_DIGITAL must exist
in `MASHA_Wrapper/Config.ini` under the appropriate section:
- `[MATRIX_PINS]` — relay matrix pins (J1-xx through J9-xx)
- `[AO_CHANNELS]` — analog output channels (DAC, MUXT_x, etc.)
- `[SERVO_MUX]` — servo multiplexer relays (MUXS-x, MUXA-x, MUXB-x, MUXC-x)

**After every batch build:**
1. Run the matrix agent to check all pins against Config.ini
2. If a pin is NOT found → add it to Config.ini with mock data:
   ```ini
   ; Mock entry — needs real Card:Relay mapping from hardware team
   J5-48 = Card:99, Relay:48
   ```
3. Mark mock entries with comment `;` so they're easy to find and replace later
4. Report all new mock pins to the user for hardware verification

**Common missing pin patterns:**
- `K1(CARD)`, `K2(CARD)`, `K3(CARD)` — relay card aliases (not matrix pins)
- `MUXT-2 INP`, `MUXS-1 INP` — servo MUX inputs (ConnectMux not implemented)
- `L-13-04` — legacy device alias (CON/DISCON device, not matrix pin)
- `for MUXT_2` — AO channel with "for" prefix (strip "for " prefix)

## RTL Hebrew Parser Bug (CRITICAL — affects TXT parsing)
Hebrew is RTL (right-to-left). When Hebrew text appears in pipe-delimited TXT columns,
the RTL rendering can cause columns to appear swapped or concatenated.

**Example from test 110:**
```
Correct TXT:   TST_YAHAB |$00C4 |$108A |MASK-1מונה |- |$5500
What parser sees: TST_YAHAB |$00C4 |$108A |MASK-1$5500 |- |מונה
```
The Hebrew word `מונה` (counter) and the hex value `$5500` swap positions because
RTL rendering reverses the visual order within the mixed-direction field.

**Impact:** Variable name becomes `MASK-1$5500` instead of `MASK-1`. The value `$5500`
gets lost or assigned to the wrong parameter.

**Where to check:** Any TXT line that has Hebrew text mixed with hex values in the
same pipe-delimited field. Most common in `set` and `TST_YAHAB` lines with
variable names like `MASK-1מונה`, `MASK-2מונה`.

**Mitigation:** The messages agent strips Hebrew from variable names. After stripping,
`MASK-1מונה` becomes `MASK-1` and `MASK-1$5500` also becomes `MASK-1` (the `$5500`
is extracted from the result column, not the variable name). But the parser
(`parse_tests.py`) should be aware of this when splitting pipe-delimited fields.
