import csv, json
from collections import defaultdict

def read_csv(path):
    with open(path, 'r', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

base = 'C:/Users/User/Documents/GitHub/MASHA/automation_v4/stage3_csv/output/'
steps = [r for r in read_csv(base + 'TestSteps.csv') if r.get('TestNumber','') == '65']
vouts = [r for r in read_csv(base + 'StepVariablesOut.csv') if r.get('TestNumber','') == '65']
vins = [r for r in read_csv(base + 'StepVariablesIn.csv') if r.get('TestNumber','') == '65']

# Group
vouts_by_step = defaultdict(list)
for r in vouts:
    vouts_by_step[int(r['StepPos'])].append(r)

vins_by_step = defaultdict(list)
for r in vins:
    vins_by_step[int(r['StepPos'])].append(r)

print("=== ANALYSIS: TEST 65 ===\n")
issues = []

# TXT says RD_DIGITAL results should be HIGH or LOW based on 6th column in TXT
# First block (after $1504 write): J6-48=LOW, J6-53=HIGH, J6-19=LOW, J6-47=HIGH, J6-45=LOW, J6-50=HIGH, J9-24=HIGH
# COMP_FIRE J2-43=LOW
txt_rd1 = {4:'LOW', 5:'HIGH', 6:'LOW', 7:'HIGH', 8:'LOW', 9:'HIGH', 10:'HIGH', 12:'LOW'}
# Second block (after $2A08 write): complementary
txt_rd2 = {14:'HIGH', 15:'LOW', 16:'HIGH', 17:'LOW', 18:'HIGH', 19:'LOW', 20:'LOW', 21:'HIGH'}

all_txt_expected = {}
all_txt_expected.update(txt_rd1)
all_txt_expected.update(txt_rd2)

for step_pos, expected in all_txt_expected.items():
    step_vouts = vouts_by_step.get(step_pos, [])
    if step_vouts:
        row = step_vouts[0]
        current_mins = row['VarMins']
        current_maxs = row['VarMaxs']
        current_display = row['DisplayName']
        if current_mins != expected or current_maxs != expected:
            issues.append(f"[DIGITAL] Step {step_pos} RD_DIGITAL: VarMins/VarMaxs={current_mins}/{current_maxs}, TXT expects={expected}")
        # Check DisplayName should match expected HIGH/LOW
        if current_display != expected:
            issues.append(f"[DIGITAL] Step {step_pos} RD_DIGITAL: DisplayName={current_display!r}, expected {expected!r}")
    else:
        issues.append(f"[DIGITAL] Step {step_pos} RD_DIGITAL: NO output row found")

# Check VarTypeName for RD_DIGITAL - should be String
for step_pos in list(txt_rd1.keys()) + list(txt_rd2.keys()):
    step_vouts = vouts_by_step.get(step_pos, [])
    if step_vouts:
        row = step_vouts[0]
        if row['VarTypeName'] != 'String':
            issues.append(f"[DIGITAL] Step {step_pos} RD_DIGITAL: VarTypeName={row['VarTypeName']!r}, expected String")

# Check StepName / DiagnosticRemark for bad chars
for step in steps:
    pos = step['Pos']
    sname = step['StepName']
    dremark = step['DiagnosticRemark']
    bad_chars = ['(', ')', '\u2014', '\u2013', '"', '***', '---', '===']
    for bc in bad_chars:
        if bc in sname:
            issues.append(f"[MESSAGES] Step {pos} StepName contains {bc!r}: {sname!r}")
        if bc in dremark:
            issues.append(f"[MESSAGES] Step {pos} DiagnosticRemark contains {bc!r}: {dremark!r}")

# Check TST_YAHAB 3-row pattern
yahab_steps = [s for s in steps if s['FunctionName'] == 'TST_YAHAB']
for step in yahab_steps:
    pos = int(step['Pos'])
    rows = sorted(vouts_by_step.get(pos, []), key=lambda x: int(x['OutputPos']))
    if len(rows) != 3:
        issues.append(f"[YAHAB] Step {pos} TST_YAHAB: has {len(rows)} output rows (expected 3)")
        continue
    r0, r1, r2 = rows
    if r0['VarTypeName'] != 'YahabResult':
        issues.append(f"[YAHAB] Step {pos} Row0: VarTypeName={r0['VarTypeName']!r} (expected YahabResult)")
    if r0['Record'] != '0' or r0['CompactReport'] != '0' or r0['VarVisible'] != '0':
        issues.append(f"[YAHAB] Step {pos} Row0: Record={r0['Record']},CR={r0['CompactReport']},Visible={r0['VarVisible']} (expected 0,0,0)")
    if r1['VarTypeName'] != 'String':
        issues.append(f"[YAHAB] Step {pos} Row1: VarTypeName={r1['VarTypeName']!r} (expected String)")
    if r1['VarComparisonTypes'] != '1':
        issues.append(f"[YAHAB] Step {pos} Row1: VarComparisonTypes={r1['VarComparisonTypes']!r} (expected 1)")
    if r1['Record'] != '1' or r1['CompactReport'] != '1':
        issues.append(f"[YAHAB] Step {pos} Row1: Record={r1['Record']},CR={r1['CompactReport']} (expected 1,1)")
    if r2['VarTypeName'] != 'Double':
        issues.append(f"[YAHAB] Step {pos} Row2: VarTypeName={r2['VarTypeName']!r} (expected Double)")
    # Read vs write
    step_vins = vins_by_step.get(pos, [])
    command = next((v['VarValue'] for v in step_vins if v['Name'] == 'command'), '')
    try:
        cmd_num = int(command.replace('$',''), 16) if command.startswith('$') else 0
    except Exception:
        cmd_num = 0
    is_read = (cmd_num % 2 == 0)
    if is_read:
        if r2['Record'] != '1' or r2['CompactReport'] != '1' or r2['VarVisible'] != '1':
            issues.append(f"[YAHAB] Step {pos} Row2 (READ cmd={command}): Record={r2['Record']},CR={r2['CompactReport']},Visible={r2['VarVisible']} (expected 1,1,1)")
    else:
        if r2['Record'] != '0' or r2['CompactReport'] != '0' or r2['VarVisible'] != '0':
            issues.append(f"[YAHAB] Step {pos} Row2 (WRITE cmd={command}): Record={r2['Record']},CR={r2['CompactReport']},Visible={r2['VarVisible']} (expected 0,0,0)")

# Check VariableBase for hex values
for step in yahab_steps:
    pos = int(step['Pos'])
    rows = sorted(vouts_by_step.get(pos, []), key=lambda x: int(x['OutputPos']))
    if len(rows) < 3: continue
    r2 = rows[2]
    vmins = r2['VarMins']
    vmaxs = r2['VarMaxs']
    varbase = r2['VariableBase']
    if (vmins.startswith('$') or vmaxs.startswith('$')) and varbase != '16':
        issues.append(f"[YAHAB] Step {pos} Row2: HEX values ({vmins}/{vmaxs}) but VariableBase={varbase!r} (expected 16)")

# Check CON_MAT StepName/DiagnosticRemark
for step in steps:
    pos = step['Pos']
    fn = step['FunctionName']
    dremark = step['DiagnosticRemark']
    sname = step['StepName']
    if fn == 'CON_MAT':
        if 'was CON_READ' in dremark:
            issues.append(f"[MATRIX] Step {pos} CON_MAT DiagnosticRemark: 'was CON_READ' should be cleaned")
        if 'was CON_READ' in sname:
            issues.append(f"[MATRIX] Step {pos} CON_MAT StepName: 'was CON_READ' should be cleaned")

# Check DMM_READ output
dmm_steps = [s for s in steps if s['FunctionName'] == 'DMM_READ']
for step in dmm_steps:
    pos = int(step['Pos'])
    rows = vouts_by_step.get(pos, [])
    if not rows:
        issues.append(f"[DMM] Step {pos} DMM_READ: no output rows")
        continue
    row = rows[0]
    vunit = row['VarUnit']
    if vunit == '0' or vunit == '':
        issues.append(f"[DMM] Step {pos} DMM_READ: VarUnit={vunit!r} (needs VOLT unit ID lookup)")
    for field in ['MinPhrase','MaxPhrase','MinPhraseCompilationFileName','MaxPhraseCompilationFileName']:
        if row.get(field,'') != 'NA':
            issues.append(f"[DMM] Step {pos} DMM_READ: {field}={row.get(field)!r} (expected NA)")
    # AddCaption2Report
    if step.get('AddCaption2Report','') != '1':
        issues.append(f"[DMM] Step {pos} DMM_READ: AddCaption2Report={step.get('AddCaption2Report')!r} (expected 1)")

# Check all StepVariablesOut NULL safety
for step in steps:
    pos = int(step['Pos'])
    rows = vouts_by_step.get(pos, [])
    for row in rows:
        op = row['OutputPos']
        checks = [
            ('MinPhrase', 'NA'),
            ('MaxPhrase', 'NA'),
            ('MinPhraseCompilationFileName', 'NA'),
            ('MaxPhraseCompilationFileName', 'NA'),
            ('VarMinsCriteriaVars', '0'),
            ('VarMaxsCriteriaVars', '0'),
            ('RecordOnFailure', '0'),
            ('ArgOutVarId', '0'),
            ('LoopCondition', '0'),
            ('VarDescription', ''),
        ]
        for field, expected in checks:
            val = row.get(field, 'MISSING')
            if val == 'MISSING':
                issues.append(f"[VALIDATOR] Step {pos} Out{op}: field {field} is MISSING")
            elif val != expected:
                issues.append(f"[VALIDATOR] Step {pos} Out{op}: {field}={val!r} (expected {expected!r})")

print(f"Total issues found: {len(issues)}\n")
for iss in issues:
    print(iss)
