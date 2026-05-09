"""
Fix DMM_READ output rows in StepVariablesOut.csv for tests 78-100.

Changes applied to DMM_READ Double outputs (OutputPos=0, Name="<-- RetVal", VarTypeName="Double"):
1. VarVisible (col 18): set to 1
2. VarUnit (col 26): set to 1 if currently 0 or empty

Additional tolerance fixes on specific (test, steppos) pairs:
  VarMins=-0.1, VarMaxs=0.1, VarComparisonTypes=1
"""

INPUT = r"C:\Users\User\Documents\GitHub\MASHA\automation_v4\stage3_csv\output\StepVariablesOut.csv"
OUTPUT = INPUT  # overwrite in place

# (TestNumber, StepPos) pairs that need tolerance -0.1 / 0.1 / VarComparisonTypes=1
TOLERANCE_0_1 = {
    # test 84
    (84, 14),
    # test 85
    (85, 14),
    # test 86 - ALL DMM_READ steps
    (86, 7), (86, 13), (86, 22), (86, 31), (86, 40), (86, 49), (86, 58),
    # test 87
    (87, 11),  # 0V J9/25 baseline
    (87, 89), (87, 96), (87, 103), (87, 110),  # J5/48 steps with 0V+-100mV tolerance
    (87, 123),  # J5/48 B -2.5V with tolerance
    # test 88
    (88, 14),  # COM_VEL_IN baseline
    (88, 54),  # final step - has wrong VarMins=1,VarMaxs=0
}

# Column indices (0-based)
COL_TESTNUMBER = 0
COL_STEPPOS = 1
COL_OUTPUTPOS = 2
COL_NAME = 3
COL_DISPLAYNAME = 4
COL_VARTYPENAME = 5
COL_VARMINS = 6
COL_VARMAXS = 7
COL_VARCOMPARISONTYPES = 8
COL_RECORD = 15
COL_COMPACTREPORT = 16
COL_VARVISIBLE = 18
COL_ISRETURNVALUE = 21
COL_VARUNIT = 26

changes = []

with open(INPUT, "r", newline="", encoding="utf-8") as f:
    content = f.read()

lines = content.splitlines()
header = lines[0]
data_lines = lines[1:]

output_lines = [header]

for line in data_lines:
    if not line.strip():
        output_lines.append(line)
        continue

    cols = line.split(",")
    if len(cols) < 27:
        output_lines.append(line)
        continue

    test_num_str = cols[COL_TESTNUMBER].strip()
    step_pos_str = cols[COL_STEPPOS].strip()
    output_pos = cols[COL_OUTPUTPOS].strip()
    name = cols[COL_NAME].strip()
    vartype = cols[COL_VARTYPENAME].strip()

    # Only target DMM_READ outputs: OutputPos=0, Name="<-- RetVal", VarTypeName="Double" (not "Double&")
    is_dmm_output = (
        output_pos == "0"
        and name == "<-- RetVal"
        and vartype == "Double"
    )

    if is_dmm_output:
        try:
            test_num = int(test_num_str)
            step_pos = int(step_pos_str)
        except ValueError:
            output_lines.append(line)
            continue

        # Only apply fixes for tests 78-100
        if 78 <= test_num <= 100:
            modified = False

            # Fix VarVisible (col 18) -> 1
            if cols[COL_VARVISIBLE].strip() != "1":
                changes.append(f"T{test_num} Pos{step_pos}: VarVisible {cols[COL_VARVISIBLE]!r} -> 1")
                cols[COL_VARVISIBLE] = "1"
                modified = True

            # Fix VarUnit (col 26) -> 1 (only if currently 0 or empty)
            if cols[COL_VARUNIT].strip() in ("0", ""):
                changes.append(f"T{test_num} Pos{step_pos}: VarUnit {cols[COL_VARUNIT]!r} -> 1")
                cols[COL_VARUNIT] = "1"
                modified = True

            # Apply tolerance fix for specific steps
            if (test_num, step_pos) in TOLERANCE_0_1:
                current_mins = cols[COL_VARMINS].strip()
                current_maxs = cols[COL_VARMAXS].strip()
                current_cmp = cols[COL_VARCOMPARISONTYPES].strip()

                if current_mins != "-0.1" or current_maxs != "0.1" or current_cmp != "1":
                    changes.append(
                        f"T{test_num} Pos{step_pos}: tolerance [{current_mins},{current_maxs},cmp={current_cmp}] -> [-0.1,0.1,1]"
                    )
                    cols[COL_VARMINS] = "-0.1"
                    cols[COL_VARMAXS] = "0.1"
                    cols[COL_VARCOMPARISONTYPES] = "1"
                    modified = True

            if modified:
                line = ",".join(cols)

    output_lines.append(line)

# Write corrected file
with open(OUTPUT, "w", newline="", encoding="utf-8") as f:
    f.write("\n".join(output_lines))
    # Ensure trailing newline matches original if needed
    if content.endswith("\n"):
        f.write("\n")

print(f"Done. {len(changes)} changes applied:")
for c in changes:
    print(f"  {c}")
