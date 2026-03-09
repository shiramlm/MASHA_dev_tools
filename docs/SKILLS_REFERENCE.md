# MASHA Claude Code Skills Reference

All skills are slash commands invoked in Claude Code conversation.
Skill definitions are in `.claude/commands/`.

---

## /build
**Purpose:** Build the MASHA_Wrapper.dll in Release configuration.

**Usage:**
```
/build
```

**What it does:**
1. Runs `dotnet build MASHA_Wrapper/MASHA_Wrapper.csproj -c Release`
2. Reports success/failure (ignores CS1591 XML comment warnings)
3. Lists output DLLs in `MASHA_Wrapper/bin/Release/net48/`
4. Verifies driver DLLs and VISA DLLs are present

**Files:** `.claude/commands/build.md`

---

## /create-otm-test {number}
**Purpose:** Parse a TXT test file and show step-by-step OTM configuration instructions.

**Usage:**
```
/create-otm-test 31
/create-otm-test 69
```

**What it does:**
1. Reads `TXT_OUTPUT/{number}.txt` and `automation/function_mapping.json`
2. Parses each pipe-delimited line into structured steps
3. Shows DLL path, class, function, inputs, outputs for each step
4. Classifies steps as: wrapper, OTM flow, or pending
5. Provides summary: test purpose, devices used, pins tested, measurement count

**Files:** `.claude/commands/create-otm-test.md`

---

## /otmush {test_numbers}
**Purpose:** Insert tests into the OTM Access database from pre-generated JSON recipes.

**Usage:**
```
/otmush 31              # Create single test
/otmush 20 50 58 82     # Create multiple tests
/otmush --all            # All 142 tests
/otmush --all --force    # Delete + recreate all
/otmush 31 --dry-run     # Preview without inserting
```

**What it does:**
1. Checks existing tests in DB via `--list`
2. Asks about `--force` if tests already exist
3. Runs `python automation/create_otm_test.py {args}`
4. Reports: tests created, step counts, errors

**Safety rules:**
- Never touches DEMO (#900) unless explicitly asked
- Never touches test 20 with --force unless explicitly asked
- DB: `Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data`

**Files:** `.claude/commands/otmush.md`

---

## /analyze-report {path_to_pdf}
**Purpose:** Analyze an OTM test report PDF and identify issues.

**Usage:**
```
/analyze-report reports/2026-03-09-00-01-46_error_ID-24_full.pdf
```

**What it does:**
1. Runs `python automation/analyze_otm_report.py` on the PDF
2. Summarizes: passed/failed/errored tests, total measurements
3. Identifies critical issues (config, code, hardware)
4. Cross-references with JSON recipes, tolerance_mapping, Config.ini
5. Classifies issues as: hardware, config, recipe, or wrapper code

**Output:** Human-readable analysis with actionable recommendations.

**Files:** `.claude/commands/analyze-report.md`

---

## /fix-report {path_to_analysis_md}
**Purpose:** Apply pipeline fixes based on a report analysis document.

**Usage:**
```
/fix-report docs/REPORT_ANALYSIS_2026-03-09.md
```

**What it does:**
1. Reads the analysis markdown (output of /analyze-report or manual analysis)
2. Classifies each issue:
   - **AUTO-FIX** — code-only changes (clean_pin logic, function_mapping)
   - **SEMI-AUTO** — needs one user input then applies (Config.ini relay mappings)
   - **MANUAL** — hardware/investigation (timing, GPIB)
3. Asks user which fixes to apply
4. Applies approved fixes to: `create_otm_test.py`, `Config.ini`, `function_mapping.json`, C# files
5. Regenerates affected JSON recipes (`parse_tests.py`)
6. Offers to recreate affected OTM DB tests (`create_otm_test.py --force`)
7. Runs build verification
8. Outputs summary of changes + remaining manual items

**Safety rules:**
- Never guesses hardware relay mappings — always asks
- Never modifies DEMO (#900) or test 20
- Uses `--dry-run` before actual DB insertion

**Files:** `.claude/commands/fix-report.md`

---

## Typical Workflow

```
   PDF report from OTM
         │
         ▼
   /analyze-report reports/xxx.pdf
         │
         ▼
   docs/REPORT_ANALYSIS_yyyy-mm-dd.md  (manual review + save)
         │
         ▼
   /fix-report docs/REPORT_ANALYSIS_yyyy-mm-dd.md
         │
         ▼
   /build                              (verify compilation)
         │
         ▼
   /otmush {affected_tests} --force    (recreate in DB)
         │
         ▼
   Deploy to target → Run tests → New PDF report → repeat
```

---

## File Locations

| File | Path |
|------|------|
| Skill definitions | `.claude/commands/*.md` |
| Python automation | `automation/` |
| JSON test recipes | `automation/tests/*.json` |
| Function mapping | `automation/function_mapping.json` |
| Tolerance mapping | `automation/tolerance_mapping.json` |
| Config.ini | `MASHA_Wrapper/Config.ini` |
| C# wrapper | `MASHA_Wrapper/*.cs` |
| OTM database | `Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data` |
| Report analyses | `docs/REPORT_ANALYSIS_*.md` |
