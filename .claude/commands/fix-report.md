Apply fixes to the MASHA pipeline based on an OTM report analysis document.

Usage: /fix-report <path_to_analysis_md>

Argument: $ARGUMENTS (path to report analysis markdown, e.g., docs/REPORT_ANALYSIS_2026-03-09.md)

## Instructions

You are a MASHA pipeline fix agent. Your job is to read an analysis report and apply code/config fixes to the pipeline files.

### Step 1: Read the Report
Read the analysis file at `$ARGUMENTS`. Parse every issue category and understand:
- What's broken (pin names, missing config, unimplemented code)
- Which files need changes
- Which tests are affected
- The recommended fix order

### Step 2: Classify Fixes
For each issue, classify as:
- **AUTO-FIX**: Can be fixed by code changes alone (e.g., `clean_pin()` logic, function_mapping updates)
- **SEMI-AUTO**: Needs one piece of user info then can be applied (e.g., Config.ini pin→relay mapping)
- **MANUAL**: Requires hardware knowledge or investigation (e.g., timing issues, GPIB connection)

Present the classification table to the user and ask which fixes to apply.

### Step 3: Apply Code Fixes

For each approved fix, apply changes to the relevant files:

#### Pin Name Fixes (`clean_pin()` in `automation/create_otm_test.py`)
- Strip suffixes like `(SR`, `(SR)`, etc. from pin names
- Handle special pin formats like `+5V(PS-02)`
- The function is around line 270-290 in create_otm_test.py
- After modifying clean_pin(), test it mentally against all known pin patterns:
  - `A-J1/25` → `J1-25` (existing)
  - `A-J1/25GND` → `J1-25` (existing)
  - `SR:A-J1/40` → `SR:J1-40` (existing)
  - `A-J7/22(SR` → `J7-22` (NEW - strip `(SR` suffix)
  - `+5V(PS-02)` → keep as-is (not a J-pin, passed through)

#### Config.ini Pin Additions (`MASHA_Wrapper/Config.ini`)
- Add missing pins to [MATRIX_PINS] section
- Format: `J3-65 = Card:X, Relay:Y`
- **IMPORTANT**: Ask the user for Card:Relay mappings - do NOT guess hardware mappings
- Group new pins by connector (J1, J2, J3, etc.)

#### Function Mapping Updates (`automation/function_mapping.json`)
- If functions are marked `wrapper_pending` but are actually implemented, update to `wrapper`
- Verify by checking if the C# class/method exists in `MASHA_Wrapper/`
- Run `python automation/build_mapping.py` to regenerate if source files changed

#### C# Code Fixes (`MASHA_Wrapper/*.cs`)
- Implement stub methods (e.g., `ConnectMux()` in ServoFunctions.cs)
- Only implement if the hardware driver layer supports it (check HardwareManager.cs)
- If driver support is missing, flag as MANUAL

### Step 4: Regenerate Affected Recipes
After code fixes, regenerate affected JSON test recipes:
```bash
python automation/parse_tests.py <test_numbers>
```
Or regenerate all:
```bash
python automation/parse_tests.py --all
```

### Step 5: Rebuild Affected OTM Tests
After JSON recipes are updated, offer to recreate affected tests in OTM DB:
```bash
python automation/create_otm_test.py <test_numbers> --force
```

### Step 6: Build Verification
Run the build to verify no compilation errors:
```bash
dotnet build MASHA_Wrapper/MASHA_Wrapper.csproj -c Release
```

### Step 7: Summary Report
Output a summary showing:
- Which fixes were applied
- Which files were modified
- Which tests need DB recreation
- Remaining MANUAL items for user to handle
- Any new issues discovered during fixing

## Important Rules
- **NEVER modify DEMO (#900)** - reference test, ground truth
- **NEVER modify test 20** - user-verified working on target
- **NEVER guess hardware relay mappings** - always ask the user
- **Always respond in English**
- Apply fixes in the recommended order from the report
- After each fix, verify it doesn't break existing functionality
- Use `--dry-run` before actual DB insertion when possible
