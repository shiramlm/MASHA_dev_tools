"""
fix_yahab_varvisible.py

YAHAB agent fix for tests 78-100.

Rule: TST_YAHAB Row 3 (OutputPos=2) for READ steps ($00C4, $00C6) must have:
  VarVisible=1, Record=1, CompactReport=1

WRITE steps ($00C5, $00C7, $00D5) must have:
  VarVisible=0, Record=0, CompactReport=0

This script finds all READ/WRITE TST_YAHAB steps in StepVariablesIn.csv
and fixes the corresponding Row 3 entries in StepVariablesOut.csv.

Only processes tests 78-100.
"""

import csv
import io

OUT_CSV = r"C:\Users\User\Documents\GitHub\MASHA\automation_v4\stage3_csv\output\StepVariablesOut.csv"
IN_CSV  = r"C:\Users\User\Documents\GitHub\MASHA\automation_v4\stage3_csv\output\StepVariablesIn.csv"

READ_COMMANDS  = {"$00C4", "$00C6"}
WRITE_COMMANDS = {"$00C5", "$00C7", "$00D5"}
TEST_RANGE     = range(78, 101)  # 78 to 100 inclusive

def load_commands():
    """
    Returns a dict: {(test_number_str, step_pos_str): 'READ' | 'WRITE'}
    for all TST_YAHAB steps in tests 78-100.
    """
    commands = {}
    with open(IN_CSV, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                test_num = int(row['TestNumber'])
            except (ValueError, KeyError):
                continue
            if test_num not in TEST_RANGE:
                continue
            if row.get('Name') != 'command':
                continue
            val = row.get('VarValue', '').strip()
            step_pos = row['StepPos']
            if val in READ_COMMANDS:
                commands[(row['TestNumber'], step_pos)] = 'READ'
            elif val in WRITE_COMMANDS:
                commands[(row['TestNumber'], step_pos)] = 'WRITE'
    return commands

def fix_output_csv(commands):
    """
    Fix StepVariablesOut.csv:
    For Row 3 (OutputPos=2) of TST_YAHAB steps in tests 78-100:
    - READ:  Record=1, CompactReport=1, VarVisible=1
    - WRITE: Record=0, CompactReport=0, VarVisible=0 (usually already correct)

    If Row 3 already has VarMins/VarMaxs set (comp_param absorption) and
    VarComparisonTypes=1, keep those but still set VarVisible=1 for READ.
    """
    with open(OUT_CSV, newline='', encoding='utf-8') as f:
        content = f.read()

    reader = csv.reader(io.StringIO(content))
    rows = list(reader)
    header = rows[0]

    # Column indices
    col = {name: i for i, name in enumerate(header)}
    idx_test      = col['TestNumber']
    idx_steppos   = col['StepPos']
    idx_outputpos = col['OutputPos']
    idx_record    = col['Record']
    idx_cr        = col['CompactReport']
    idx_visible   = col['VarVisible']

    changes = []
    fixed_rows = [header]

    for i, row in enumerate(rows[1:], start=2):  # line numbers for reporting
        if len(row) < 20:
            fixed_rows.append(row)
            continue

        try:
            test_num = int(row[idx_test])
            output_pos = int(row[idx_outputpos])
        except (ValueError, IndexError):
            fixed_rows.append(row)
            continue

        if test_num not in TEST_RANGE or output_pos != 2:
            fixed_rows.append(row)
            continue

        # This is a Row 3 entry for a test in 78-100
        step_pos_str = row[idx_steppos]
        key = (row[idx_test], step_pos_str)

        mode = commands.get(key)
        if mode is None:
            # Not a TST_YAHAB step (might be DMM_READ etc.)
            fixed_rows.append(row)
            continue

        row = list(row)  # make mutable

        if mode == 'READ':
            old_record  = row[idx_record]
            old_cr      = row[idx_cr]
            old_visible = row[idx_visible]

            new_record  = '1'
            new_cr      = '1'
            new_visible = '1'

            if old_record != new_record or old_cr != new_cr or old_visible != new_visible:
                change_desc = (
                    f"Test {test_num} Step {step_pos_str} READ Row3: "
                    f"Record {old_record}->{new_record}, "
                    f"CompactReport {old_cr}->{new_cr}, "
                    f"VarVisible {old_visible}->{new_visible}"
                )
                changes.append(change_desc)
                row[idx_record]  = new_record
                row[idx_cr]      = new_cr
                row[idx_visible] = new_visible

        elif mode == 'WRITE':
            # Verify WRITE is correctly set (should already be 0,0,0 unless comp_param was absorbed)
            # WRITE with comp_param is unusual but possible - don't override if VarMins set
            has_var_mins = bool(row[col['VarMins']].strip())
            if not has_var_mins:
                old_record  = row[idx_record]
                old_cr      = row[idx_cr]
                old_visible = row[idx_visible]
                if old_record != '0' or old_cr != '0' or old_visible != '0':
                    change_desc = (
                        f"Test {test_num} Step {step_pos_str} WRITE Row3: "
                        f"Record {old_record}->0, "
                        f"CompactReport {old_cr}->0, "
                        f"VarVisible {old_visible}->0"
                    )
                    changes.append(change_desc)
                    row[idx_record]  = '0'
                    row[idx_cr]      = '0'
                    row[idx_visible] = '0'

        fixed_rows.append(row)

    # Write back
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\r\n')
    writer.writerows(fixed_rows)
    with open(OUT_CSV, 'w', newline='', encoding='utf-8') as f:
        f.write(output.getvalue())

    return changes

def main():
    print("Loading commands from StepVariablesIn.csv...")
    commands = load_commands()
    read_count  = sum(1 for v in commands.values() if v == 'READ')
    write_count = sum(1 for v in commands.values() if v == 'WRITE')
    print(f"  Found {read_count} READ steps, {write_count} WRITE steps in tests 78-100")

    print("\nFixing StepVariablesOut.csv...")
    changes = fix_output_csv(commands)

    if changes:
        print(f"\nFixed {len(changes)} rows:")
        for c in changes:
            print(f"  - {c}")
    else:
        print("No changes needed - all rows already correct.")

    print("\nDone.")

if __name__ == '__main__':
    main()
