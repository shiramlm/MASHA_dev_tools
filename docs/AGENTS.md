# MASHA Agents & Tools Reference

## Slash Commands (Claude Code)

Commands available via `/command-name` in Claude Code conversations.

### `/build`
Build the MASHA_Wrapper.dll in Release configuration.

```
/build
```

- Runs `dotnet build MASHA_Wrapper/MASHA_Wrapper.csproj -c Release`
- Reports success/failure, lists output DLLs
- CS1591 warnings (missing XML comments) are expected and ignored

---

### `/create-otm-test`
Parse a test sequence file and show step-by-step OTM configuration instructions.

```
/create-otm-test 69
```

- Reads `TXT_OUTPUT/{number}.txt` + `function_mapping.json`
- Shows each step with DLL path, class, method, inputs, outputs
- Classifies steps: wrapper / OTM flow / pending
- Gives summary: purpose, devices, pins, measurement checkpoints

---

### `/otmush`
Insert tests into the OTM Access database from parsed JSON recipes.

```
/otmush 19 20 21           # Create specific tests
/otmush 31 --force         # Delete + recreate
/otmush --all              # All 142 tests
/otmush --list             # Show existing tests in DB
/otmush 31 --dry-run       # Preview without inserting
```

- Reads JSON recipes from `automation/tests/*.json`
- Inserts into `YAHAB_TestsDefinitions.data` via 32-bit PowerShell
- **Protected tests**: DEMO (#900) and test 20 - never modify without explicit request

---

### `/analyze-report`
Analyze OTM test report PDFs and MASHA log files to identify issues in test sequences.

```
/analyze-report OTM_REPORTS/8_3_26/                    # Folder with PDFs + logs
/analyze-report OTM_REPORTS/8_3_26/report.pdf          # Single PDF
/analyze-report OTM_REPORTS/8_3_26/MASHA_2026-03-08.log  # Single log
```

- Runs `automation/analyze_otm_report.py` on PDFs and/or logs
- **PDF analysis**: Config.ini errors, overflow values, value anomalies, pin format issues, tolerances
- **Log analysis**: Function call counts, unique errors, matrix failures, timing gaps, DMM reading stats, AO resource conflicts
- Cross-references with JSON recipes and tolerance_mapping.json
- Classifies issues: hardware / config / recipe / wrapper code / timing / resource conflicts

---

## Python Scripts (CLI)

Standalone scripts in `automation/` that can be run directly from terminal.

### `analyze_otm_report.py`
OTM report PDF + MASHA log analyzer.

```bash
python automation/analyze_otm_report.py <report.pdf>                      # PDF analysis
python automation/analyze_otm_report.py <report.pdf> -v                   # Verbose (all measurements)
python automation/analyze_otm_report.py <report.pdf> -c                   # Compare with JSON recipes
python automation/analyze_otm_report.py <report.pdf> -t 69                # Filter to specific test
python automation/analyze_otm_report.py <report.pdf> --json               # JSON output
python automation/analyze_otm_report.py <report.pdf> --log <file.log>     # PDF + log combined
python automation/analyze_otm_report.py --log <file.log>                  # Log-only analysis

# Batch all PDFs in a folder:
for f in OTM_REPORTS/folder/*.pdf; do python automation/analyze_otm_report.py "$f" -v; done
```

**Detects:**
- `9.9E+37` overflow (measurement failed / no connection)
- Config.ini missing devices
- Pin names in old `A-Jx/xx` format
- Values far outside expected range
- Inverted/zero-width tolerance ranges
- Borderline passes (within 5% of boundary)
- Recipe vs report mismatch (step count comparison)

**Output:** Text report with severity levels (ERROR / WARNING / INFO) and fix suggestions.

---

### `create_otm_test.py`
Insert tests into OTM Access database from JSON recipes.

```bash
python automation/create_otm_test.py 31              # Single test
python automation/create_otm_test.py 20 50 58 82     # Multiple tests
python automation/create_otm_test.py --all --force    # Recreate ALL 142 tests
python automation/create_otm_test.py --list           # List existing tests in DB
python automation/create_otm_test.py 31 --delete      # Delete a test
python automation/create_otm_test.py 31 --force       # Delete + recreate
python automation/create_otm_test.py 31 --dry-run     # Preview without inserting
```

---

### `dump_otm_test.py`
Read and display test data from OTM Access database.

```bash
python automation/dump_otm_test.py 900 --db Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data --full
```

---

### `parse_tests.py`
Parse TXT test files into structured JSON recipes.

```bash
python automation/parse_tests.py                      # Parse all TXT files
python automation/parse_tests.py 69                   # Parse single test
```

- Input: `TXT_OUTPUT/*.txt`
- Output: `automation/tests/*.json`
- Uses `function_mapping.json` to classify functions

---

### `export_test_excel.py`
Export test TXT files to color-coded Excel for TPD / mirror review.

```bash
python automation/export_test_excel.py 108 109                    # Export specific tests
python automation/export_test_excel.py 108 109 -o my_export.xlsx  # Custom output path
python automation/export_test_excel.py 20 21 22 23                # Export a batch
```

- One sheet per test, color-coded by step type (remark/criteria/flow/wrapper)
- Columns: Line, Function, P1-P4, Result, OTM Equivalent, Global Variables, Notes
- Notes column includes computed ranges, variable assignments, branch targets
- Global Variables column highlighted in green when referenced

---

### `build_mapping.py`
Regenerate function and tolerance mapping files from source data.

```bash
python automation/build_mapping.py
```

- Output: `automation/function_mapping.json` (370 entries)
- Output: `automation/tolerance_mapping.json` (349 entries)
- Sources: CHK.TXT, TOL.TXT, PIN.TXT from `TXT_OUTPUT/parms & funcs/`

---

## Data Flow

```
TXT_OUTPUT/*.txt ──► parse_tests.py ──► automation/tests/*.json
                                              │
function_mapping.json ◄── build_mapping.py    │
tolerance_mapping.json ◄──────────────────────┘
                                              │
                                              ▼
                                    create_otm_test.py ──► OTM Access DB
                                              ▲
                                              │
                              OTM runs tests ──► PDF reports
                                              │
                                              ▼
                                    analyze_otm_report.py ──► Findings report
```

## Analysis Reports

Generated findings reports are saved in `docs/`:
- `docs/REPORT_ANALYSIS_2026-03-09.md` - First analysis session (OTM report + log)
- `docs/FLOW_CONTROL_ANALYSIS.md` - Complete flow control pattern catalog (case/label/comp_param/calculate across all 142 tests)

## Key Files

| File | Purpose |
|------|---------|
| `automation/function_mapping.json` | Function name → class/method mapping (370 entries) |
| `automation/tolerance_mapping.json` | Tolerance name → min/max/units (349 entries) |
| `automation/all_sequence_names_en.json` | Test number → English name |
| `MASHA_Wrapper/Config.ini` | Pin → relay physical mapping |
| `Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data` | OTM test database |
