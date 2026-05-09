"""Fix all_step_plans.md output format for tests 76-100.

Converts non-standard format:
  LocalVar->MEASURED; DisplayName="AZ -10V", Record=1, CompactReport=1
To standard format (matching tests 23/64/65/75):
  RetVal -> MEASURED (LocalVar); DisplayName="AZ -10V", Record=1, CompactReport=1, MinPhrase="NA"

Also handles cases with VarMins/VarMaxs:
  LocalVar->OFFSET1; DisplayName="baseline", VarMins=-0.1, VarMaxs=0.1
To:
  RetVal: [-0.1≤X≤0.1] VOLT -> OFFSET1 (LocalVar); DisplayName="baseline", Record=1, CompactReport=1, MinPhrase="NA"
"""
import re

PLANS_FILE = "automation_v4/all_step_plans.md"

with open(PLANS_FILE, "r", encoding="utf-8") as f:
    content = f.read()

fixes = 0

def convert_output(match):
    global fixes
    line = match.group(0)

    # Extract parts
    lv_match = re.search(r'LocalVar->(\S+?)(?:[;,\s]|$)', line)
    dn_match = re.search(r'DisplayName="([^"]*)"', line)
    mins_match = re.search(r'VarMins=([^,\s]+)', line)
    maxs_match = re.search(r'VarMaxs=([^,\s]+)', line)

    if not lv_match:
        return line

    lv = lv_match.group(1).rstrip(';.,')
    dn = dn_match.group(1) if dn_match else ""
    mins = mins_match.group(1) if mins_match else ""
    maxs = maxs_match.group(1) if maxs_match else ""

    # Build standard format
    if mins and maxs:
        new_output = f'RetVal: [{mins}≤X≤{maxs}] VOLT -> {lv} (LocalVar); DisplayName="{dn}", Record=1, CompactReport=1, MinPhrase="NA"'
    else:
        new_output = f'RetVal -> {lv} (LocalVar); DisplayName="{dn}", Record=1, CompactReport=1, MinPhrase="NA"'

    # Replace in line: find the output column and replace
    # The output is between the 4th and 5th pipe in format AB
    parts = line.split("|")
    for i, part in enumerate(parts):
        if "LocalVar->" in part:
            parts[i] = f" {new_output} "
            fixes += 1
            break

    return "|".join(parts)

# Process only tests 76-100
lines = content.split("\n")
in_target_test = False
current_test = 0
new_lines = []

for line in lines:
    # Detect test headers
    tm = re.match(r'^## Test (\d+)', line)
    if tm:
        current_test = int(tm.group(1))
        in_target_test = 76 <= current_test <= 100

    if in_target_test and "LocalVar->" in line and "DMM_READ" in line:
        line = convert_output(re.match(r'.*', line))

    new_lines.append(line)

with open(PLANS_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(new_lines))

print(f"Converted {fixes} output lines in all_step_plans.md")
