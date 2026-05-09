"""
Apply DMM_READ output fixes to StepVariablesOut.csv.
Run with: python apply_dmm_fix.py
"""

INPUT = r"C:\Users\User\Documents\GitHub\MASHA\automation_v4\stage3_csv\output\StepVariablesOut.csv"

TOLERANCE_0_1 = {
    (84, 14), (85, 14),
    (86, 7), (86, 13), (86, 22), (86, 31), (86, 40), (86, 49), (86, 58),
    (87, 11), (87, 89), (87, 96), (87, 103), (87, 110), (87, 123),
    (88, 14), (88, 54),
}

COL_TESTNUMBER = 0
COL_STEPPOS = 1
COL_OUTPUTPOS = 2
COL_NAME = 3
COL_VARTYPENAME = 5
COL_VARMINS = 6
COL_VARMAXS = 7
COL_VARCOMPARISONTYPES = 8
COL_VARVISIBLE = 18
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

    output_pos = cols[COL_OUTPUTPOS].strip()
    name = cols[COL_NAME].strip()
    vartype = cols[COL_VARTYPENAME].strip()

    is_dmm_output = (
        output_pos == "0"
        and name == "<-- RetVal"
        and vartype == "Double"
    )

    if is_dmm_output:
        try:
            test_num = int(cols[COL_TESTNUMBER].strip())
            step_pos = int(cols[COL_STEPPOS].strip())
        except ValueError:
            output_lines.append(line)
            continue

        if 78 <= test_num <= 100:
            modified = False

            if cols[COL_VARVISIBLE].strip() != "1":
                changes.append(f"T{test_num} Pos{step_pos}: VarVisible -> 1")
                cols[COL_VARVISIBLE] = "1"
                modified = True

            if cols[COL_VARUNIT].strip() in ("0", ""):
                changes.append(f"T{test_num} Pos{step_pos}: VarUnit -> 1")
                cols[COL_VARUNIT] = "1"
                modified = True

            if (test_num, step_pos) in TOLERANCE_0_1:
                cur_mins = cols[COL_VARMINS].strip()
                cur_maxs = cols[COL_VARMAXS].strip()
                cur_cmp = cols[COL_VARCOMPARISONTYPES].strip()
                if cur_mins != "-0.1" or cur_maxs != "0.1" or cur_cmp != "1":
                    changes.append(f"T{test_num} Pos{step_pos}: tolerance [{cur_mins},{cur_maxs},cmp={cur_cmp}] -> [-0.1,0.1,1]")
                    cols[COL_VARMINS] = "-0.1"
                    cols[COL_VARMAXS] = "0.1"
                    cols[COL_VARCOMPARISONTYPES] = "1"
                    modified = True

            if modified:
                line = ",".join(cols)

    output_lines.append(line)

with open(INPUT, "w", newline="", encoding="utf-8") as f:
    f.write("\n".join(output_lines))
    if content.endswith("\n"):
        f.write("\n")

print(f"Done. {len(changes)} changes applied:")
for c in changes:
    print(f"  {c}")
