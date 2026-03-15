# MASHA Project - Claude Code Context

## Project Overview
MASHA is an automated test equipment (ATE) system replacement project.
It replaces legacy RADA TPG test programs with modern .NET-based test execution via OTM.
The system tests military electronics (servo control, GAL communication, YAHAB register I/O, etc.).

## Key Directories
- `MASHA_Wrapper/` - .NET 4.8 DLL with test function classes + driver layer (PinMapping, MatrixDriver, Enums)
- `TXT_OUTPUT/` - 142 test sequence files converted from legacy binary .SEQ format
- `TXT_OUTPUT/parms & funcs/` - CHK.TXT (functions), TOL.TXT (tolerances), PIN.TXT (pins)
- `automation/` - Python scripts and generated JSON mapping/recipe files
- `automation/tests/` - 142 structured JSON test recipes for OTM configuration
- `masha tpg/` - Source RADA TPG data, binary .SEQ files, and conversion scripts
- `GPATS/` - GPATS communication scripts, FPGA designs, analysis tools
- `docs/` - Methodology and workflow documentation

## Important Files
- `automation/function_mapping.json` - Complete function-to-class mapping (370 entries)
- `automation/tolerance_mapping.json` - Tolerance definitions (349 entries)
- `automation/build_mapping.py` - Regenerates function_mapping.json from source data
- `automation/parse_tests.py` - Parses TXT files into JSON test recipes
- `MASHA_Wrapper/Config.ini` - Pin-to-relay physical mapping
- `docs/METHODOLOGY.md` - Complete workflow documentation

## Slash Commands
- `/create-otm-test {number}` - Parse a test file and show OTM configuration steps
- `/build` - Build MASHA_Wrapper.dll (Release)

## Build
```
dotnet build MASHA_Wrapper/MASHA_Wrapper.csproj -c Release
```
- Output: `MASHA_Wrapper/bin/Release/net48/` (MASHA_Wrapper.dll + driver DLLs + VISA DLLs)
- Driver projects (OTM_Drivers/) are standalone - pre-built DLLs referenced via HintPath, NOT compiled here
- Requires NI-VISA on target machine only (not on dev machine)

## OTM Database Automation
- `automation/create_otm_test.py` - Inserts tests directly into OTM's Access database
- DB: `Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data` (Jet 4.0 / .mdb renamed .data)
- DB Password: `Y8&j3*Eq7!OsN#` (from SystemSteps.dll)
- Uses 32-bit PowerShell (`C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe`) since Jet is 32-bit
- Parameterized queries via AddWithValue to avoid escaping issues

### Commands
```
python automation/create_otm_test.py 31              # Create single test
python automation/create_otm_test.py 20 50 58 82     # Create multiple tests
python automation/create_otm_test.py --all --force    # Recreate ALL 142 tests
python automation/create_otm_test.py --list           # List existing tests in DB
python automation/create_otm_test.py 31 --delete      # Delete a test
python automation/create_otm_test.py 31 --force       # Delete + recreate
python automation/create_otm_test.py 31 --dry-run     # Preview without inserting
```

### Current DB State (2026-03-15) — 18 automated + 4 manual
Working DB: `YAHAB_TestsDefinitions.data` (base=batch3V_1 + batch 3.5)
Git branch: `batch-3.5`

| Test | # | Steps | Batch |
|------|---|-------|-------|
| 17_Partial Test | 17 | 1 | 3.0 |
| 18_Reset | 18 | 1 | 3.0 |
| 28_ELBIT Sequential Programming | 28 | 16 | 3.0 |
| 33_Program CPU ELOP | 33 | 16 | 3.0 |
| 36_LED Test | 36 | 15 | 3.0 |
| 45_Initialization | 45 | 49 | 2.5 |
| 61_Program CPU ELBIT | 61 | 16 | 3.0 |
| 62_Program CPU ELOP | 62 | 16 | 3.0 |
| 63_Exit from Voltage | 63 | 13 | 3.0 |
| 69_Gyro Supply Voltages | 69 | 54 | 2.5 (needs testing) |
| **99_Azimuth Card Discrete** | **99** | **18** | **3.5** |
| **100_Current Amplifier Discrete** | **100** | **20** | **3.5** |
| **101_CPU2 Card Discrete** | **101** | **10** | **3.5** |
| **102_Battery Test** | **102** | **18** | **3.5** |
| **103_DAC7 Line Test** | **103** | **14** | **3.5** |
| **104_Azimuth Force Mode Error 3** | **104** | **34** | **3.5** |
| **107_Reset Input Voltages** | **107** | **14** | **3.5** |
| 109_Absolute | 109 | 8 | 2.5 (verified) |
| ITECH2700 | - | - | manual |
| DMM | - | - | manual |
| SCOPE | - | - | manual |
| RELAY | - | - | manual |

### DEMO Test (#900) - Hardware Validation
A hand-crafted test for validating Power Supply and DMM wrapper functions.
Recipe: `automation/tests/900.json` (manually created, not parsed from TXT).

**Scenario:**
1. Init (IdrClrFlg, idr, Set Timer)
2. CON_PS_HP — turn on PS at 24V/4A
3. DMM_SETUP — VDC mode, AUTO-DMM, MID resolution
4. DMM_READ — measure voltage, expect 23.52-24.48V (+24V tolerance)
5. PS_V_SET — change PS to 5V
6. DMM_READ — measure voltage, expect 4.75-5.25V (+5V tolerance)
7. PS_I_SET — set current limit 2A
8. PS_READ — read voltage from PS, expect 4.75-5.25V
9. DCON_PS_HP — disconnect PS

**Functions covered (7):** CON_PS_HP, PS_V_SET, PS_I_SET, PS_READ, DCON_PS_HP, DMM_SETUP, DMM_READ

```
python automation/create_otm_test.py 900              # Create DEMO
python automation/create_otm_test.py 900 --force      # Recreate DEMO
python automation/create_otm_test.py 900 --dry-run    # Preview DEMO
```

### Test Naming Convention
Tests are named `{number}_{EnglishName}` from `all_sequence_names_en.json`.
Falls back to `test_purpose` from JSON recipe, then `TEST_{number}`.

### Remaining: ~131 tests (out of 142) + DEMO (#900) needs recreation
To insert all remaining:
```
python automation/create_otm_test.py --all --force
```

### Important Rules
- **NEVER modify DEMO (#900)** — reference test, ground truth for field values
- Use `--force` only when recreating (deletes + reinserts)
- Always verify against DEMO: `python automation/dump_otm_test.py 900 --db ..._.data --full`
- **Driver DLLs are pre-built binaries** — NEVER rebuild or modify them
- **Verify Config.ini pins** for each new test and notify user to update target machine

### StepVariablesOut Format (DMM_READ Output Variables)
OTM output variables for DMM_READ require specific field values for criteria (≤X≤) to work correctly.
Learned from reference test (TestId=22, manually created in OTM):

| Field | Value | Notes |
|-------|-------|-------|
| `DisplayName` | Signal name from remark | e.g., "GND 5V", "GAL A+", "COMS_RET" |
| `VarComparisonTypes` | `1` | Enables ≤X≤ range comparison (0 = record only, no pass/fail) |
| `StatusReport` | `0` | Required for criteria display in OTM |
| `MinPhrase` / `MaxPhrase` | `"NA"` | Must NOT be NULL (NULL breaks criteria) |
| `MinPhraseCompilationFileName` / `MaxPhraseCompilationFileName` | `"NA"` | Must NOT be NULL |
| `VarMinsCriteriaVars` / `VarMaxsCriteriaVars` | `0` | Must NOT be NULL (literal vars, not formula) |
| `VarMins` / `VarMaxs` | Tolerance range | e.g., -5.0 / 30.0 from tolerance_mapping |
| `VarUnit` | Unit ID from DB | e.g., OHM unit lookup via `SELECT Id FROM Units WHERE Name='OHM'` |
| `Record` | `1` | Record measurement value |
| `CompactReport` | `1` | Show in compact report |
| `AddCaption2Report` | `1` (on DMM_READ steps only) | Show caption/signal name in test report |

### Remark → Signal Name Propagation
In TXT files, `remark` lines carry signal names (e.g., "GND 5V", "TXDA_2").
The script propagates them to DMM_READ output DisplayName:

1. `remark` text stored in `remark_buffer` (via `_clean_remark()`)
2. Buffer drains at next CON_MAT → sets `DiagnosticRemark` on that step
3. `last_signal_remark` persists the remark across steps
4. DMM_READ inherits `last_signal_remark` as its `effective_remark`
5. `effective_remark` → `DisplayName` in StepVariablesOut (output caption visible in OTM)
6. If no remark exists (first few DMM_READs in some tests), falls back to "dmm_read"

### DiagnosticRemark Cleaning (`_clean_remark()`)
Raw TXT remarks are cleaned before use as DiagnosticRemark:
- Strips `***`, `---`, `===` separator characters
- Removes `"` double-quote characters
- Translates known Hebrew phrases to English (Hebrew → `???` in PowerShell)
- Strips any remaining Hebrew characters
- Multiple remarks joined with `, ` separator

### Step Type Handling (create_otm_test.py)
| TXT function | OTM mapping | Notes |
|---|---|---|
| `screen N \|IN KEY` | `InfoMessage` (SystemSteps) | Operator prompt, decoded from legacy .S files |
| `screen N \|Y/N` | `InfoMessage` | Yes/No operator question |
| `screen N \|NO STOP` | (skipped) | Status display, no operator action |
| `delay` | `SystemSteps.Wait()` | SEC→seconds, MIL→milliseconds |
| `calculate` | `Math.Add/Sub/Mul/Div` | SystemSteps built-in |
| `run` | `SerialFunctions.run()` | Firmware download via RS232 (wrapper DLL, NOT otm_flow) |
| `call` | `InfoMessage` | Legacy subroutine call notation |
| `set` | `InfoMessage` (disabled) | Legacy variable assignment |
| `test` | (skipped) | OTM handles test boundaries |
| `remark` | DiagnosticRemark | Accumulated in buffer, cleaned, attached to next step |
| `test_end` | (skipped) | Not needed in OTM |
| `dummy` | (skipped) | No-op |

### Screen Messages (decoded from legacy .S files)
| Screen | Caption | Body |
|--------|---------|------|
| 40 | Switch to OFF | Move front panel switch to OFF position |
| 41 | Switch to ON | Move front panel switch to ON position |
| 42 | LED check ON | Is the LED next to the switch lit? Y/N |
| 43 | LED check OFF | Is the LED next to the switch off? Y/N |
| 44 | UUT switch OFF | Move UUT power switch to OFF (upper position) |
| 49 | UUT switch ON | Move UUT power switch to ON (lower position) |
| 50 | status display | Test in progress... Please wait. |
| 81 | Burn ~270s | After pressing key, firmware burn will take ~270 seconds |
| 82 | Burn ~110s | After pressing key, firmware burn will take ~110 seconds |
| 83 | Burn ~270s | After pressing key, firmware burn will take ~270 seconds |
| 84 | Burn ~30s | After pressing key, firmware burn will take ~30 seconds |

## Data Pipeline & Criteria Flow

### Pipeline Overview (3 stages)
```
Stage 1 (one-time):     .SEQ binary → convert_seq.py → TXT_OUTPUT/*.txt (142 files, static)
Stage 2 (one-time):     TXT_OUTPUT/*.txt → parse_tests.py → automation/tests/*.json (142 recipes, static)
Stage 3 (on-demand):    automation/tests/*.json → create_otm_test.py → OTM Access DB
```

- **Stages 1-2 are already complete** - TXT and JSON files are pre-generated and static
- **Stage 3** reads existing JSONs (does NOT re-parse TXT files). Uses `--force` to delete+recreate, or inserts new if test doesn't exist
- JSON regeneration only needed if `function_mapping.json` changes or `parse_tests.py` logic changes

### Criteria Resolution Chain
Criteria (pass/fail thresholds) flow through 3 sources:

1. **tolerance_mapping.json** - Named tolerances from TOL.TXT (349 entries)
   - `SHORT` → `{ lower: -5, upper: 30, units: "OHM" }` → DB: `-5 <= X <= 30`
   - `PASS` → `{ lower: 1, upper: 1, units: "BULEAN" }` → DB: `result == true`
   - `+5V` → `{ lower: 4.75, upper: 5.25, units: "VDC" }` → DB: `4.75 <= X <= 5.25`

2. **comp_param (inline criteria)** - Numeric comparison done inside C# wrapper
   ```
   TXT:  comp_param |0.5 |TOL ± |0.05 |MEASURED |PASS
   ```
   - Parameters `0.5` and `0.05` sent as inputs to `MeasurementFunctions.comp_param()`
   - C# computes: `0.45 <= measured <= 0.55` and returns `true/false`
   - OTM DB only checks: `VarMins=1, VarMaxs=1` (boolean PASS)
   - **The actual numeric range is NOT stored in OTM DB** - it's inside the wrapper function

3. **Direct tolerance names** - Used in DMM_READ result column
   ```
   TXT:  DMM_READ |          |          |          |          |SHORT
   ```
   - `SHORT` resolved via tolerance_mapping.json → `VarMins=-5, VarMaxs=30, Unit=OHM`

### DB Insertion Behavior
- **Without `--force`**: fails if test already exists (no overwrite)
- **With `--force`**: deletes all related records (TestList + TestSteps + StepVariablesIn/Out + SequenceTestsLink) then inserts fresh
- **No incremental update**: OTM DB schema has positional indices (Pos) across linked tables - partial update would break referential integrity

## Architecture Notes
- Single project: `MASHA_Wrapper/` contains both OTM-facing functions and hardware driver layer
- OTM loads `MASHA_Wrapper.dll` from `C:\Program Files (x86)\OTM\Programs\MASHA\`
- Pin translation flow: OTM sends pin names (e.g., "A-J1/25") → Wrapper functions → PinMapping reads Config.ini → Card:Relay → hardware drivers
- Each OTM step needs: DLL path, fully-qualified class name, method name, input params, output params
- TXT_OUTPUT files use pipe-delimited format: `FuncName |P1 |P2 |P3 |P4 |Result |`
- Functions are: wrapper (22, call DLL), OTM flow (~39, built-in), or pending (~50, needs C# impl)
- 5 signature mismatches between CHK.TBL and C# code (SERVO_MUX, SERVO_CAL, WR_DIGITAL, DCON_AO_AC, tst)
- Most-used hardware function: TST_YAHAB (1,404 calls across 142 tests)

## Language
Project documentation and test descriptions are in Hebrew. TXT files may contain Hebrew parameter values (cp862 converted to UTF-8).
