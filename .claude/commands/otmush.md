Create OTM tests in the Access database from parsed JSON recipes.

## Instructions

The user provides test numbers as $ARGUMENTS (e.g., "19 20 21" or "31" or "--all").

### Quick reference
```
python automation/create_otm_test.py $ARGUMENTS           # Create tests
python automation/create_otm_test.py $ARGUMENTS --force   # Delete + recreate
python automation/create_otm_test.py $ARGUMENTS --dry-run # Preview only
python automation/create_otm_test.py --list               # Show existing tests
```

### Steps

1. Parse $ARGUMENTS to determine which tests to create
   - Numbers (e.g., "19 20 21") = specific tests
   - "--all" = all 142 tests
   - If no arguments, ask the user which tests to create

2. Check what already exists in the DB:
   ```
   python automation/create_otm_test.py --list
   ```

3. If tests already exist, ask the user:
   - Use `--force` to delete and recreate?
   - Or skip existing tests?

4. Run the script:
   ```
   python automation/create_otm_test.py $ARGUMENTS
   ```

5. Report results: how many tests created, step counts, any errors.

### Important Rules
- **NEVER touch DEMO (#900)** unless the user explicitly says to recreate it
- **NEVER touch test 20** with --force unless explicitly asked (user-verified on target)
- Tests ITECH2700, DMM have no JSON recipe - they are manual OTM tests, cannot be created by this script
- The DB file is: `Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data`
- Uses 32-bit PowerShell (Jet 4.0 driver) - must run on a machine with it available
- Each test is named `{number}_{EnglishName}` from `automation/all_sequence_names_en.json`

### Data Pipeline (for context)
```
TXT_OUTPUT/*.txt  -->  automation/tests/*.json  -->  OTM Access DB
   (static)              (static)                  (create_otm_test.py)
```
The script reads existing JSON recipes. It does NOT re-parse TXT files.
