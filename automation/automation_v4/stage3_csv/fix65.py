"""
Fix script for test 65 (I/O-2 Outputs) — applies all pipeline agent fixes to CSV files.

Fixes applied (by agent):
  [MESSAGES]  Clean StepName/DiagnosticRemark (none found in test 65 — all clean)
  [DIGITAL]   Fix 8 RD_DIGITAL steps: VarMins/VarMaxs/DisplayName HIGH->LOW where TXT says LOW
  [MATRIX]    Clean CON_MAT StepName/DiagnosticRemark (remove 'was CON_READ')
  [YAHAB]     Fix VariableBase=16 for 4 read steps with hex criteria ($15, $2A, $0000, $80)
"""

import csv
import copy
from collections import defaultdict

def read_csv(path):
    with open(path, 'r', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def write_csv(path, rows):
    if not rows:
        return
    # Write with BOM to match original
    with open(path, 'w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

base = 'C:/Users/User/Documents/GitHub/MASHA/automation_v4/stage3_csv/output/'

# ---- Load all CSVs ----
all_steps = read_csv(base + 'TestSteps.csv')
all_vouts = read_csv(base + 'StepVariablesOut.csv')
all_vins  = read_csv(base + 'StepVariablesIn.csv')

changes = []

# =====================================================================
# AGENT: DIGITAL
# Fix RD_DIGITAL VarMins/VarMaxs/DisplayName from HIGH to LOW where TXT says LOW
# =====================================================================
# From TXT source (6th column = expected result):
# Block 1 (after $1504 write):
#   Step 4  J6-48  expected=LOW  (TXT: LOW)
#   Step 5  J6-53  expected=HIGH (TXT: HIGH) -- already correct
#   Step 6  J6-19  expected=LOW  (TXT: LOW)
#   Step 7  J6-47  expected=HIGH (TXT: HIGH) -- already correct
#   Step 8  J6-45  expected=LOW  (TXT: LOW)
#   Step 9  J6-50  expected=HIGH (TXT: HIGH) -- already correct
#   Step 10 J9-24  expected=HIGH (TXT: HIGH) -- already correct
#   Step 12 J2-43  expected=LOW  (TXT: LOW)
# Block 2 (after $2A08 write, complementary):
#   Step 14 J6-48  expected=HIGH (TXT: HIGH) -- already correct
#   Step 15 J6-53  expected=LOW  (TXT: LOW)
#   Step 16 J6-19  expected=HIGH (TXT: HIGH) -- already correct
#   Step 17 J6-47  expected=LOW  (TXT: LOW)
#   Step 18 J6-45  expected=HIGH (TXT: HIGH) -- already correct
#   Step 19 J6-50  expected=LOW  (TXT: LOW)
#   Step 20 J9-24  expected=LOW  (TXT: LOW)
#   Step 21 J2-43  expected=HIGH (TXT: HIGH) -- already correct

digital_fixes = {
    # step_pos: expected_value
    4:  'LOW',
    6:  'LOW',
    8:  'LOW',
    12: 'LOW',
    15: 'LOW',
    17: 'LOW',
    19: 'LOW',
    20: 'LOW',
}

for row in all_vouts:
    if row.get('TestNumber') != '65':
        continue
    pos = int(row['StepPos'])
    if pos in digital_fixes:
        expected = digital_fixes[pos]
        old_mins = row['VarMins']
        old_maxs = row['VarMaxs']
        old_display = row['DisplayName']
        if row['VarMins'] != expected or row['VarMaxs'] != expected or row['DisplayName'] != expected:
            row['VarMins'] = expected
            row['VarMaxs'] = expected
            row['DisplayName'] = expected
            changes.append(f"[DIGITAL] Step {pos} RD_DIGITAL: VarMins/VarMaxs/DisplayName {old_mins!r} -> {expected!r}")

# =====================================================================
# AGENT: MATRIX
# Clean CON_MAT StepName and DiagnosticRemark — remove 'was CON_READ' annotation
# Replace with meaningful remarks: steps 27 and 31 are BAZ_MG_E voltage checks
# =====================================================================
# Step 27: CON_MAT for DMM measure of BAZ_MG_E at 0V
# Step 31: CON_MAT for DMM measure of BAZ_MG_E at +5V
conmat_cleanups = {
    '27': ('CON_MAT: BAZ_MG_E 0V', 'BAZ_MG_E 0V'),   # StepName, DiagnosticRemark
    '31': ('CON_MAT: BAZ_MG_E +5V', 'BAZ_MG_E +5V'),
}

for row in all_steps:
    if row.get('TestNumber') != '65':
        continue
    pos = row['Pos']
    if pos in conmat_cleanups:
        new_sname, new_dremark = conmat_cleanups[pos]
        old_sname = row['StepName']
        old_dremark = row['DiagnosticRemark']
        if row['StepName'] != new_sname:
            row['StepName'] = new_sname
            changes.append(f"[MATRIX] Step {pos} CON_MAT StepName: {old_sname!r} -> {new_sname!r}")
        if row['DiagnosticRemark'] != new_dremark:
            row['DiagnosticRemark'] = new_dremark
            changes.append(f"[MATRIX] Step {pos} CON_MAT DiagnosticRemark: {old_dremark!r} -> {new_dremark!r}")
        if old_dremark and row['DiagnosticRemarkActive'] != 'True':
            row['DiagnosticRemarkActive'] = 'True'

# =====================================================================
# AGENT: YAHAB
# Fix VariableBase for READ steps with hex criteria
# Steps 35 ($15), 37 ($2A), 40 ($0000), 45 ($80) — these have $ hex values
# VariableBase must be 16 (hex display) when VarMins/VarMaxs start with $
# =====================================================================
for row in all_vouts:
    if row.get('TestNumber') != '65':
        continue
    pos = int(row['StepPos'])
    op = int(row['OutputPos'])
    vmins = row['VarMins']
    vmaxs = row['VarMaxs']
    # Only fix Row 2 (OutputPos=2) with hex values
    if op == 2 and (vmins.startswith('$') or vmaxs.startswith('$')):
        if row['VariableBase'] != '16':
            old_base = row['VariableBase']
            row['VariableBase'] = '16'
            changes.append(f"[YAHAB] Step {pos} Row2: VariableBase {old_base!r} -> '16' (hex values {vmins}/{vmaxs})")

# =====================================================================
# Write fixed CSVs
# =====================================================================
write_csv(base + 'TestSteps.csv', all_steps)
write_csv(base + 'StepVariablesOut.csv', all_vouts)

print(f"Test 65 — {len(changes)} fixes applied:\n")
for c in changes:
    print(f"  {c}")

print("\n=== Agent Summary ===")
digital_count = sum(1 for c in changes if c.startswith('[DIGITAL]'))
matrix_count  = sum(1 for c in changes if c.startswith('[MATRIX]'))
yahab_count   = sum(1 for c in changes if c.startswith('[YAHAB]'))
print(f"  digital:  {digital_count} fixes")
print(f"  matrix:   {matrix_count} fixes")
print(f"  yahab:    {yahab_count} fixes")
print(f"  messages: 0 fixes (no Hebrew, no bad chars found)")
print(f"  dmm:      0 fixes (VarUnit=0 noted — needs DB lookup at insert time)")
print(f"  Total:    {len(changes)} fixes")
