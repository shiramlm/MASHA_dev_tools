# OTM Automation — Automated Test Generation for YAHAB

Tools for automatically generating and managing OTM test definitions for the YAHAB UUT.

Converts legacy RADA TPG test sequences into OTM-compatible database entries via a 3-stage pipeline:
```
.SEQ (binary) → TXT (text) → JSON (recipe) → OTM Access DB
```

## Prerequisites

- **Python 3.8+** (64-bit)
- **Windows** with 32-bit PowerShell (Jet 4.0 OLEDB is 32-bit only)
- OTM database file: `Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data`
- Reference database (read-only): `YAHAB_TestsDefinitions_.data` (with `_` suffix)

## Scripts

### `create_otm_test.py` — Main DB Writer

Reads JSON recipes from `tests/` and inserts test definitions into the OTM Access database.
Generates PowerShell scripts internally and executes them via 32-bit PowerShell (`SysWOW64`).

```bash
python create_otm_test.py 31                # Create a single test
python create_otm_test.py 20 50 58 82       # Create multiple tests
python create_otm_test.py 31 --force        # Delete + recreate test
python create_otm_test.py --all             # Create all 142 tests
python create_otm_test.py --all --force     # Recreate ALL tests from scratch
python create_otm_test.py --list            # List existing tests in DB
python create_otm_test.py 31 --delete       # Delete a test
python create_otm_test.py 31 --dry-run      # Preview SQL without executing
```

**Key behaviors:**
- `--force` captures the old sequence position and reuses it (no gaps in SequenceTestsLink)
- Uses parameterized queries (`AddWithValue`) to avoid SQL injection / escaping issues
- Return-value functions (DMM_READ) use `<-- RetVal` / `Double`; out-parameter functions use `result` / `Double&`
- All StepVariablesOut INSERTs include 6 required fields: `VariableBase`, `IsReturnValue`, `RecordOnFailure`, `ArgOutVarId`, `LoopCondition`, `VarDescription`

### `dump_otm_test.py` — DB Reader / Diagnostic Tool

Reads and displays test data from the database for inspection and comparison.

```bash
python dump_otm_test.py                     # List all tests
python dump_otm_test.py 20                  # Dump test #20 details
python dump_otm_test.py 20 --full           # Include all fields (verbose)
python dump_otm_test.py --db path.data      # Use a specific database file
```

### `parse_tests.py` — TXT → JSON Parser

Converts TXT_OUTPUT test files into structured JSON recipes used by `create_otm_test.py`.

```bash
python parse_tests.py                       # Parse all TXT files
python parse_tests.py 50                    # Parse only test 50
python parse_tests.py 1 20 50              # Parse specific tests
```

Output: `tests/*.json` (142 files, one per test)

### `build_mapping.py` — Mapping Generator

Reads CHK.TXT (function catalog), C# wrapper source, and TXT_OUTPUT files to produce:
- `function_mapping.json` — function → DLL class/method mapping (370 entries)
- `tolerance_mapping.json` — named tolerances with min/max/unit (349 entries)

```bash
python build_mapping.py
```

### PowerShell Utilities

| Script | Purpose |
|--------|---------|
| `read_otm_db.ps1` | Direct DB query tool (32-bit PS) |
| `read_step_details.ps1` | Read step-level details from DB |
| `verify_tests.ps1` | Verify test integrity in DB |

## Data Files

| File | Description |
|------|-------------|
| `function_mapping.json` | Function → DLL/class/method mapping (370 entries) |
| `tolerance_mapping.json` | Named tolerances: name → {lower, upper, units} (349 entries) |
| `sequence_names.json` | Test sequence metadata |
| `all_sequence_names.json` | Full sequence name list |
| `all_sequence_names_en.json` | English translations of sequence names |
| `test_status_tracker.csv` | Tracking which tests have been inserted |
| `tests/` | 142 JSON test recipes (one per test, gitignored) |

## Pipeline Overview

### Stage 1: Binary → Text (one-time, already complete)
```
masha tpg/*.SEQ → convert_seq.py → TXT_OUTPUT/*.txt (142 files)
```

### Stage 2: Text → JSON (one-time, already complete)
```
TXT_OUTPUT/*.txt → parse_tests.py → automation/tests/*.json (142 recipes)
```

### Stage 3: JSON → OTM Database (on-demand)
```
automation/tests/*.json → create_otm_test.py → YAHAB_TestsDefinitions.data
```

Only Stage 3 needs to run repeatedly. Stages 1-2 are pre-generated and static.

## Database Details

- **Format**: MS Access / Jet 4.0 (`.mdb` renamed to `.data`)
- **Access**: 32-bit PowerShell required (Jet OLEDB 4.0 is 32-bit only)
- **Tables**: TestList, TestSteps, StepVariablesIn, StepVariablesOut, SequenceTestsLink, Units
- **No incremental update**: `--force` deletes all related records then re-inserts (positional indices require full rebuild)

## DEMO Test (#900)

A hand-crafted reference test for validating Power Supply and DMM wrapper functions.
Created via OTM UI — serves as the ground truth for field values. **Never modify it.**

Functions covered: CON_PS_HP, PS_V_SET, PS_I_SET, PS_READ, DCON_PS_HP, DMM_SETUP, DMM_READ

## Creating New Tests — Step by Step

### 1. Create tests from JSON recipes
```bash
python create_otm_test.py 19 21 22 23        # Create multiple tests
```

### 2. Test naming convention
Tests are named `{number}_{EnglishName}` automatically from `all_sequence_names_en.json`:
- `19_Power Switch`
- `20_Conductivity`
- `21_+5V Power Supply`
- `22_+8.6V Power Supply`
- `23_D/A Reference Voltages`

If no English name exists, falls back to `test_purpose` from the JSON recipe, then `TEST_{number}`.

### 3. Deploy to target machine
1. Close OTM on the target machine
2. Copy `YAHAB_TestsDefinitions.data` to target:
   ```
   Source: Orion\OTM\DB\UUTs\YAHAB\YAHAB_TestsDefinitions.data
   Target: C:\ProgramData\Orion\OTM\DB\UUTs\YAHAB\YAHAB_TestsDefinitions.data
   ```
3. Open OTM and verify tests appear

### 4. Important rules
- **NEVER modify DEMO (#900)** — it is the reference test
- **NEVER modify test 20** (user-verified working on target)
- Use `--force` only when recreating a test (deletes + reinserts)
- Always verify against DEMO after changes: `python dump_otm_test.py 900 --db ..._.data --full`

### 5. Adding new sequence names
Edit `all_sequence_names_en.json` to add/update English names:
```json
{
  "19": {"name_he": "...", "name_en": "Power Switch", "source": "test"},
  "20": {"name_he": "...", "name_en": "Conductivity", "source": "test"}
}
```

## Criteria Flow

Criteria (pass/fail thresholds) come from 3 sources:

1. **tolerance_mapping.json** — Named tolerances (e.g., `SHORT` → -5 ≤ X ≤ 30 OHM)
2. **comp_param (inline)** — Numeric comparison inside C# wrapper, DB only stores boolean PASS
3. **Direct tolerance names** — Used in DMM_READ result column, resolved at DB insertion time

## Critical OTM Field Requirements

Fields that cause `NullReferenceException` if set incorrectly:

### TestSteps
- `StepPhase` = **NULL** (not 0)
- `Condition` = **NULL** (not empty string)

### StepVariablesOut (6 required fields, must NOT be NULL)
| Field | Value |
|-------|-------|
| `VariableBase` | `10` |
| `IsReturnValue` | `0` or `1` |
| `RecordOnFailure` | `0` |
| `ArgOutVarId` | `0` |
| `LoopCondition` | `0` |
| `VarDescription` | `""` (empty, via parameterized query) |

### Output Variable Convention
- **DMM_READ** (return value): `Name = "<-- RetVal"`, `Type = "Double"`, `IsReturnValue = 1`
- **PS_READ** (out parameter): `Name = "result"`, `Type = "Double&"`, `IsReturnValue = 0`

## Version History

| Version | File | Changes |
|---------|------|---------|
| v1 | `create_otm_test_v1.py` | Before StepPhase/Condition NULL fix |
| v2 | `create_otm_test_v2.py` | StepPhase/Condition=NULL, RetVal=Name, caption in DisplayName |
| v3 | `create_otm_test_v3.py` | + English naming `{num}_{EnglishName}`, 6 SVO NULL fields fix, tests 19/21/22/23 |
| current | `create_otm_test.py` | Same as v3 |
