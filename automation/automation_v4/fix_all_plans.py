"""Fix ALL non-standard patterns in all_step_plans.md for tests 76-100.

Standardizes to match verified tests 23/64/65/75 format:
1. Clean pins: A-J9/27 → J9-27
2. LocalVar-> in non-DMM: convert to standard RetVal -> VAR (LocalVar) format
3. SubTest call 0 → InfoMessage
4. screen 50 → ensure marked as skip
5. comp_param: ensure absorbed notation
"""
import re

PLANS_FILE = "automation_v4/all_step_plans.md"

with open(PLANS_FILE, "r", encoding="utf-8") as f:
    content = f.read()

fixes = {"pins": 0, "localvar": 0, "subtest": 0, "screen": 0, "comp": 0}

def clean_pin_in_text(text):
    """Clean A-Jx/xx → Jx-xx in text, preserving non-pin content."""
    def replace_pin(m):
        pin = m.group(0)
        cleaned = re.sub(r'^A-', '', pin)
        cleaned = cleaned.replace('/', '-')
        return cleaned
    return re.sub(r'A-J\d+/[^\s,"|]+', replace_pin, text)

lines = content.split("\n")
new_lines = []
in_target = False
current_test = 0

for line in lines:
    # Track which test we're in
    tm = re.match(r'^## Test (\d+)', line)
    if tm:
        current_test = int(tm.group(1))
        in_target = 76 <= current_test <= 100

    if not in_target:
        new_lines.append(line)
        continue

    original = line

    # 1. Clean pins: A-J9/27 → J9-27
    if re.search(r'A-J\d+/', line) and "|" in line:
        line = clean_pin_in_text(line)
        if line != original:
            fixes["pins"] += 1

    # 2. LocalVar-> in non-DMM (store_mes, YAHAB Row 3, etc.)
    if "LocalVar->" in line and "DMM_READ" not in line:
        lv_match = re.search(r'LocalVar->(\S+?)(?:[;,\s|]|$)', line)
        if lv_match:
            lv_name = lv_match.group(1).rstrip(';.,')
            dn_match = re.search(r'DisplayName="([^"]*)"', line)
            dn = dn_match.group(1) if dn_match else ""

            # Check if it's a YAHAB Row 3 sub-row
            if "Row 3" in line or "↳" in line:
                # Convert: LocalVar->VAR, Record=1 → linked to LocalVar=VAR, Record=1
                line = re.sub(r'LocalVar->(\S+?)([;,\s])', r'linked to LocalVar=\1\2', line)
            else:
                # Convert to standard format
                new_output = f'RetVal -> {lv_name} (LocalVar)'
                if dn:
                    new_output += f'; DisplayName="{dn}", Record=1, CompactReport=1, MinPhrase="NA"'
                line = re.sub(r'LocalVar->\S+?(?:[;].*?(?=\|)|[^|]*)', new_output, line, count=1)

            if line != original:
                fixes["localvar"] += 1

    # 3. SubTest call 0 → InfoMessage
    if "SubTest" in line and "call 0" in line and "|" in line:
        line = line.replace("SubTest", "InfoMessage")
        line = line.replace("SystemSteps.SubTest", "MessagesBoxes.InfoMessage")
        if line != original:
            fixes["subtest"] += 1

    # 4. screen 50 — ensure skip marker is clear
    if "screen 50" in line.lower() and "|" in line and "skip" not in line.lower():
        # Add skip marker
        line = line.replace("screen 50", "screen 50 (skipped)")
        if line != original:
            fixes["screen"] += 1

    new_lines.append(line)

with open(PLANS_FILE, "w", encoding="utf-8") as f:
    f.write("\n".join(new_lines))

total = sum(fixes.values())
print(f"Fixed {total} lines in all_step_plans.md:")
for cat, count in fixes.items():
    if count:
        print(f"  {cat}: {count}")
