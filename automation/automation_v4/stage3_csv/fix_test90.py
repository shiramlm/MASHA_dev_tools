#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Apply all agent rules to test 90 CSVs and write corrected output."""

import csv, json, re
from pathlib import Path

OUT_DIR = Path("automation_v4/stage3_csv/output")
TARGET_DIR = OUT_DIR / "90"
TARGET_DIR.mkdir(parents=True, exist_ok=True)

def read_csv(fname):
    with open(OUT_DIR / fname, newline='', encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def write_csv(fname, rows, fieldnames):
    with open(TARGET_DIR / fname, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

steps = read_csv("TestSteps.csv")
vars_in = read_csv("StepVariablesIn.csv")
vars_out = read_csv("StepVariablesOut.csv")
localvars = read_csv("LocalVars.csv")
testlist = read_csv("TestList.csv")
seqlink = read_csv("SequenceTestsLink.csv")

changes = []

# ==================== MESSAGES AGENT ====================

# Fix idr input: Hebrew "A :אתחול" -> "A :Init"
for v in vars_in:
    if v['StepPos'] == '1' and v['InputPos'] == '0':
        old = v['VarValue']
        if any(ord(c) >= 0x0590 and ord(c) <= 0x05FF for c in old):
            v['VarValue'] = 'A :Init'
            changes.append(f"MESSAGES: Step 1 idr input '{old}' -> 'A :Init'")

# Fix DiagnosticRemark: strip separators, Hebrew, quotes
for s in steps:
    remark = s.get('DiagnosticRemark', '')
    if remark:
        cleaned = re.sub(r'[*\-=+]{3,}', '', remark).strip()
        cleaned = re.sub(r'[\u0590-\u05FF]+', '', cleaned).strip()
        cleaned = cleaned.replace('"', '').strip()
        cleaned = cleaned.replace("''", '').strip()
        if cleaned != remark:
            changes.append(f"MESSAGES: Step {s['Pos']} DiagnosticRemark '{remark}' -> '{cleaned}'")
            s['DiagnosticRemark'] = cleaned

# Fix idr step name
for s in steps:
    if s['Pos'] == '1' and s['FunctionName'] == 'idr' and s['StepName'] == 'idr':
        s['StepName'] = 'idr: Init'
        changes.append("MESSAGES: Step 1 StepName 'idr' -> 'idr: Init'")

# Fix LocalVar names: strip corrupted flow-control annotation
lv_fixed = []
for lv in localvars:
    nm = lv['Name']
    if 'Flow Control' in nm or 'sign-aware' in nm or 'Pattern G' in nm:
        if 'RESLT2-END' in nm or '| Flow Control' in nm:
            changes.append(f"MESSAGES: LocalVar Pos={lv['Pos']} '{nm}' -> 'RESLT2-END'")
            lv['Name'] = 'RESLT2-END'
            lv_fixed.append(lv)
        else:
            # Spurious split entry - drop
            changes.append(f"MESSAGES: LocalVar Pos={lv['Pos']} '{nm}' DELETED (spurious)")
    else:
        lv_fixed.append(lv)
localvars = lv_fixed

# Reindex LocalVars after deletion
for i, lv in enumerate(localvars):
    lv['Pos'] = str(i)

# Rename duplicate OFFSET entries
for lv in localvars:
    if lv['Pos'] == '6' and lv['Name'] == 'OFFSET':
        lv['Name'] = 'OFFSET(S2)'
        changes.append("MESSAGES: LocalVar Pos=6 'OFFSET' -> 'OFFSET(S2)'")
    elif lv['Pos'] == '7' and lv['Name'] == 'OFFSET':
        lv['Name'] = 'OFFSET(S6)'
        changes.append("MESSAGES: LocalVar Pos=7 'OFFSET' -> 'OFFSET(S6)'")

# Rebuild lookups
lv_by_name = {lv['Name']: lv for lv in localvars}
lv_by_pos  = {lv['Pos']:  lv for lv in localvars}

# ==================== CALCULATE AGENT ====================

# SetValue inputs: clean "0, output->LocalVar " noise
setvalue_info = {
    '5':   ('RG',       '0'),
    '6':   ('COUNT',    '0'),
    '31':  ('RG',       '0'),
    '32':  ('RG-RESULT','0'),
    '33':  ('COUNT',    '0'),
    '128': ('OFFSET1',  '0'),
    '178': ('ADJUST-1', '0'),
    '179': ('COUNT',    '0'),
    '224': ('RG1-end',  'OFFSET(S6)'),
}

for v in vars_in:
    pos = v['StepPos']
    if pos in setvalue_info and v['Name'] == 'value':
        var_name, val = setvalue_info[pos]
        old_val = v['VarValue']
        if 'output->LocalVar' in old_val or old_val != val:
            v['VarValue'] = val
            if var_name in lv_by_name:
                v['LocalVarPos'] = lv_by_name[var_name]['Pos']
            changes.append(f"CALCULATE: Step {pos} SetValue input '{old_val}' -> '{val}'")

# SetValue outputs: link to LocalVar
for v in vars_out:
    pos = v['StepPos']
    if pos in setvalue_info and v['Name'] == 'result':
        var_name, _ = setvalue_info[pos]
        if var_name in lv_by_name:
            lv_pos = lv_by_name[var_name]['Pos']
            if v.get('LocalVarPos', '') != lv_pos:
                old = v.get('LocalVarPos', '')
                v['LocalVarPos'] = lv_pos
                changes.append(f"CALCULATE: Step {pos} SetValue output LocalVarPos '{old}' -> '{lv_pos}' ({var_name})")

# Math operation input LocalVarPos links
# format: pos -> [(input_pos, var_name_or_None, literal_val_or_None)]
math_inputs = {
    '38': [('0', 'RG-RESULT', None), ('1', None, '-15')],
    '39': [('0', 'RG-RESULT', None), ('1', 'RG', None)],
    '107': [('0', 'MEASURED', None), ('1', 'OFFSET1', None)],
    '115': [('0', 'MEASURED', None), ('1', 'OFFSET1', None)],
    '165': [('0', 'OFFSET(S2)', None), ('1', None, '-0.465')],
    '166': [('0', 'AGND-OUT', None), ('1', None, '-14')],
    '167': [('0', 'OFFSET1', None), ('1', 'AGND-IN', None)],
    '228': [('0', 'MEASURED-1', None), ('1', 'RG1-end', None)],
    '229': [('0', 'MEASURED-2', None), ('1', None, '-0.465')],
    '234': [('0', 'MEASURED-3', None), ('1', 'RG1-end', None)],
    '235': [('0', 'MEASURED-4', None), ('1', None, '-0.465')],
}

for v in vars_in:
    pos = v['StepPos']
    if pos in math_inputs:
        for inp_pos, var_name, literal in math_inputs[pos]:
            if v['InputPos'] == inp_pos:
                if var_name and var_name in lv_by_name:
                    lv_pos = lv_by_name[var_name]['Pos']
                    if v.get('LocalVarPos', '') != lv_pos:
                        old_lp = v.get('LocalVarPos', '')
                        v['LocalVarPos'] = lv_pos
                        changes.append(f"CALCULATE: Step {pos} input[{inp_pos}] LocalVarPos '{old_lp}' -> '{lv_pos}' ({var_name})")
                if literal and v['VarValue'] in ('0', ''):
                    v['VarValue'] = literal
                    changes.append(f"CALCULATE: Step {pos} input[{inp_pos}] literal value -> '{literal}'")

# Math output LocalVarPos
math_out = {
    '38':  'RG-RESULT',
    '39':  'RG',
    '165': 'AGND-OUT',
    '166': 'AGND-IN',
    '167': 'OFFSET1-1',
    '228': 'MEASURED-2',
    '229': 'RESLT1-END',
    '234': 'MEASURED-4',
    '235': 'RESLT2-END',
}

for v in vars_out:
    pos = v['StepPos']
    if pos in math_out:
        var_name = math_out[pos]
        if var_name in lv_by_name:
            lv_pos = lv_by_name[var_name]['Pos']
            if v.get('LocalVarPos', '') != lv_pos:
                old = v.get('LocalVarPos', '')
                v['LocalVarPos'] = lv_pos
                changes.append(f"CALCULATE: Step {pos} output LocalVarPos '{old}' -> '{lv_pos}' ({var_name})")

# Sub DisplayName
sub_display = {'107': 'RESULT-END', '115': 'RESULT-END', '228': 'MEASURED-2', '234': 'MEASURED-4'}
for v in vars_out:
    if v['StepPos'] in sub_display:
        expected = sub_display[v['StepPos']]
        if v.get('DisplayName', '') != expected:
            old = v.get('DisplayName', '')
            v['DisplayName'] = expected
            changes.append(f"CALCULATE: Step {v['StepPos']} Sub output DisplayName '{old}' -> '{expected}'")

# comp_param absorbed into Sub steps
# TXT: comp_param |-2.27 |TOL +/- |0.05 -> range = -2.32 .. -2.22
# TXT: comp_param |2.27  |TOL +/- |0.05 -> range = 2.22  ..  2.32
comp_absorbed = {
    '107': ('-2.32', '-2.22'),
    '115': ('2.22',  '2.32'),
}
for v in vars_out:
    pos = v['StepPos']
    if pos in comp_absorbed and v.get('Name') == 'result':
        mins, maxs = comp_absorbed[pos]
        old_mins, old_maxs = v.get('VarMins',''), v.get('VarMaxs','')
        if old_mins != mins or old_maxs != maxs:
            v['VarMins'] = mins
            v['VarMaxs'] = maxs
            v['VarComparisonTypes'] = '1'
            v['Record'] = '1'
            v['CompactReport'] = '1'
            v['VarVisible'] = '1'
            changes.append(f"CALCULATE: Step {pos} Sub comp_param absorbed: VarMins='{old_mins}'->'{mins}', VarMaxs='{old_maxs}'->'{maxs}'")

# GetValue tolerance criteria
getvalue_tol = {
    '230': ('-8.5', '-5.5', 'RESLT1-END'),
    '236': ('5.5',  '8.5',  'RESLT2-END'),
}
for v in vars_out:
    pos = v['StepPos']
    if pos in getvalue_tol:
        mins, maxs, lv_name = getvalue_tol[pos]
        old_mins, old_maxs = v.get('VarMins',''), v.get('VarMaxs','')
        if old_mins != mins or old_maxs != maxs:
            v['VarMins'] = mins
            v['VarMaxs'] = maxs
            v['VarComparisonTypes'] = '1'
            v['Record'] = '1'
            v['CompactReport'] = '1'
            v['VarVisible'] = '1'
            if lv_name in lv_by_name:
                v['LocalVarPos'] = lv_by_name[lv_name]['Pos']
            changes.append(f"CALCULATE: Step {pos} GetValue tol VarMins='{old_mins}'->'{mins}', VarMaxs='{old_maxs}'->'{maxs}'")

# ==================== YAHAB AGENT ====================

# TST_YAHAB READ: Row 3 needs LocalVarPos + VarVisible=1, DisplayName=varname
yahab_read_lv = {
    '41':  'MEASURED',
    '43':  'MEASURED',
    '72':  'MEASURED',
    '103': 'OFFSET1',
    '106': 'MEASURED',
    '114': 'MEASURED',
    '162': 'OFFSET(S2)',
    '164': 'OFFSET(S2)',
    '173': 'OFFSET(S6)',
    '175': 'OFFSET(S6)',
    '180': 'OFFSET(S6)',
    '182': 'OFFSET(S6)',
    '227': 'MEASURED-1',
    '233': 'MEASURED-3',
}

for v in vars_out:
    pos = v['StepPos']
    if pos in yahab_read_lv and v['Name'] == '<-- RetVal/Value':
        var_name = yahab_read_lv[pos]
        if var_name in lv_by_name:
            lv_pos = lv_by_name[var_name]['Pos']
            if v.get('LocalVarPos', '') != lv_pos:
                old = v.get('LocalVarPos', '')
                v['LocalVarPos'] = lv_pos
                changes.append(f"YAHAB: Step {pos} Row3 LocalVarPos '{old}' -> '{lv_pos}' ({var_name})")
        if v.get('DisplayName', '') != var_name:
            old = v.get('DisplayName', '')
            v['DisplayName'] = var_name
            changes.append(f"YAHAB: Step {pos} Row3 DisplayName '{old}' -> '{var_name}'")
        if v.get('VarVisible', '0') != '1':
            v['VarVisible'] = '1'
            changes.append(f"YAHAB: Step {pos} Row3 VarVisible '0' -> '1'")
        if v.get('Record', '0') != '1':
            v['Record'] = '1'
            changes.append(f"YAHAB: Step {pos} Row3 Record '0' -> '1'")
        if v.get('CompactReport', '0') != '1':
            v['CompactReport'] = '1'
            changes.append(f"YAHAB: Step {pos} Row3 CompactReport '0' -> '1'")

# Fix direction input for YAHAB READ steps
for v in vars_in:
    pos = v['StepPos']
    if pos in yahab_read_lv and v['InputPos'] == '3':
        var_name = yahab_read_lv[pos]
        if v['VarValue'] != var_name:
            old = v['VarValue']
            v['VarValue'] = var_name
            changes.append(f"YAHAB: Step {pos} direction input '{old}' -> '{var_name}'")

# ==================== DMM AGENT ====================

dmm_fixes = {
    '19':  {'display': 'baseline',          'mins': '',     'maxs': '',    'comp': '0', 'lv_pos': '4',  'vis': '0', 'unit': ''},
    '36':  {'display': 'D/A loop init',     'mins': '',     'maxs': '',    'comp': '0', 'lv_pos': '1',  'vis': '0', 'unit': ''},
    '93':  {'display': 're-baseline',       'mins': '-0.1', 'maxs': '0.1', 'comp': '1', 'lv_pos': '4',  'vis': '0', 'unit': '1'},
    '110': {'display': 'D/A +5V check',     'mins': '4.8',  'maxs': '5.1', 'comp': '1', 'lv_pos': '',   'vis': '1', 'unit': '1'},
    '118': {'display': 'D/A -5V check',     'mins': '-5.1', 'maxs': '-4.8','comp': '1', 'lv_pos': '',   'vis': '1', 'unit': '1'},
    '131': {'display': 'OFFSET2 baseline',  'mins': '',     'maxs': '',    'comp': '0', 'lv_pos': '5',  'vis': '0', 'unit': ''},
}

for v in vars_out:
    pos = v['StepPos']
    if pos in dmm_fixes and v['Name'] == '<-- RetVal':
        fix = dmm_fixes[pos]
        changed_parts = []
        if v.get('DisplayName','') != fix['display']:
            old = v.get('DisplayName','')
            v['DisplayName'] = fix['display']
            changed_parts.append(f"display '{old}'->'{fix['display']}'")
        if v.get('VarMins','') != fix['mins']:
            v['VarMins'] = fix['mins']
            changed_parts.append(f"mins->'{fix['mins']}'")
        if v.get('VarMaxs','') != fix['maxs']:
            v['VarMaxs'] = fix['maxs']
            changed_parts.append(f"maxs->'{fix['maxs']}'")
        if v.get('VarComparisonTypes','') != fix['comp']:
            v['VarComparisonTypes'] = fix['comp']
            changed_parts.append(f"comp->'{fix['comp']}'")
        if v.get('VarVisible','') != fix['vis']:
            v['VarVisible'] = fix['vis']
            changed_parts.append(f"vis->'{fix['vis']}'")
        if fix['lv_pos'] and v.get('LocalVarPos','') != fix['lv_pos']:
            v['LocalVarPos'] = fix['lv_pos']
            changed_parts.append(f"LVPos->'{fix['lv_pos']}'")
        if fix['unit'] and v.get('VarUnit','') != fix['unit']:
            v['VarUnit'] = fix['unit']
            changed_parts.append(f"unit->'{fix['unit']}'")
        if changed_parts:
            changes.append(f"DMM: Step {pos} DMM_READ output: {', '.join(changed_parts)}")

# ==================== FLOW CONTROL AGENT ====================

# Known LocalVar IDs (pos in localvars array, used in Condition string Locals.{pos})
# MEASURED=3, OFFSET2=5, OFFSET(S6)=7
flow_ctrl = {
    '44':  ('14', 'Locals.3>=-3 AND Locals.3<=3'),       # If MEASURED in [-3..3]
    '45':  ('6',  None),
    '46':  ('14', 'Locals.3>=0 AND Locals.3<=10'),        # If MEASURED in [0..10]
    '47':  ('6',  None),
    '133': ('14', 'Locals.5>=-2 AND Locals.5<=0'),        # If OFFSET2 in [-2..0]
    '134': ('6',  None),
    '176': ('14', 'Abs(Locals.7)<=0.2'),                  # If OFFSET(S6) in [-0.2..0.2]
    '177': ('6',  None),
    '183': ('14', 'Locals.7>=0 AND Locals.7<=10'),        # If OFFSET(S6) in [0..10]
    '184': ('6',  None),
}

for s in steps:
    pos = s['Pos']
    if pos in flow_ctrl:
        stype, condition = flow_ctrl[pos]
        if s['StepType'] != stype:
            old_type = s['StepType']
            old_fn = s['FunctionName']
            s['StepType'] = stype
            s['DllPath'] = ''
            s['ClassName'] = ''
            s['FunctionName'] = 'If' if stype == '14' else 'EndIf'
            s['FullFunctionName'] = ''
            if condition:
                s['Condition'] = condition
            else:
                s['Condition'] = 'NULL'
            changes.append(f"FLOWCONTROL: Step {pos} StepType '{old_type}'->'{stype}', Fn '{old_fn}'->'{s['FunctionName']}'")

# Remove spurious YahabResult output rows from flow control steps
fc_poss = set(flow_ctrl.keys())
vars_out_clean = []
for v in vars_out:
    if v['StepPos'] in fc_poss:
        changes.append(f"FLOWCONTROL: Step {v['StepPos']} spurious output row '{v['Name']}' REMOVED")
    else:
        vars_out_clean.append(v)
vars_out = vars_out_clean

# Add missing DMM_READ output rows for steps 110, 118 (no store_mes, direct tolerance only)
existing_out_poss = set(v['StepPos'] for v in vars_out)
missing_dmm_out = {
    '110': {'display': 'D/A +5V check',  'mins': '4.8',  'maxs': '5.1',  'comp': '1', 'unit': '1', 'vis': '1'},
    '118': {'display': 'D/A -5V check',  'mins': '-5.1', 'maxs': '-4.8', 'comp': '1', 'unit': '1', 'vis': '1'},
}
# Get fieldnames from existing row
sample_out = vars_out[0] if vars_out else {}
out_fields = list(sample_out.keys()) if sample_out else [
    'TestNumber','StepPos','OutputPos','Name','DisplayName','VarTypeName','VarMins','VarMaxs',
    'VarComparisonTypes','MinPhrase','MaxPhrase','MinPhraseCompilationFileName',
    'MaxPhraseCompilationFileName','VarMinsCriteriaVars','VarMaxsCriteriaVars','Record',
    'CompactReport','StatusReport','VarVisible','VarPrecision','VariableBase','IsReturnValue',
    'RecordOnFailure','ArgOutVarId','LoopCondition','VarDescription','VarUnit',
    'GlobalVarId','LocalVarId','LocalVarPos','UpdateDate'
]
UPDATE_DATE = '2026-03-29 12:17:07'
for pos, fix in missing_dmm_out.items():
    if pos not in existing_out_poss:
        new_row = {f: '' for f in out_fields}
        new_row.update({
            'TestNumber': '90', 'StepPos': pos, 'OutputPos': '0',
            'Name': '<-- RetVal', 'DisplayName': fix['display'],
            'VarTypeName': 'Double', 'VarMins': fix['mins'], 'VarMaxs': fix['maxs'],
            'VarComparisonTypes': fix['comp'], 'MinPhrase': 'NA', 'MaxPhrase': 'NA',
            'MinPhraseCompilationFileName': 'NA', 'MaxPhraseCompilationFileName': 'NA',
            'VarMinsCriteriaVars': '0', 'VarMaxsCriteriaVars': '0',
            'Record': '1', 'CompactReport': '1', 'StatusReport': '0',
            'VarVisible': fix['vis'], 'VarPrecision': '2', 'VariableBase': '10',
            'IsReturnValue': '1', 'RecordOnFailure': '0', 'ArgOutVarId': '0',
            'LoopCondition': '0', 'VarDescription': '', 'VarUnit': fix['unit'],
            'GlobalVarId': '', 'LocalVarId': '', 'LocalVarPos': '', 'UpdateDate': UPDATE_DATE,
        })
        vars_out.append(new_row)
        changes.append(f"DMM: Step {pos} ADDED missing output row: display='{fix['display']}', mins={fix['mins']}, maxs={fix['maxs']}")

# Sort vars_out by StepPos then OutputPos
vars_out.sort(key=lambda v: (int(v['StepPos']), int(v['OutputPos'] or '0')))

# ==================== VALIDATOR: NULL field audit ====================

# Ensure MinPhrase/MaxPhrase/CompilationFileNames = 'NA'
null_phrase_fixes = 0
for v in vars_out:
    for field in ['MinPhrase', 'MaxPhrase', 'MinPhraseCompilationFileName', 'MaxPhraseCompilationFileName']:
        if v.get(field, '') != 'NA':
            v[field] = 'NA'
            null_phrase_fixes += 1
if null_phrase_fixes:
    changes.append(f"VALIDATOR: Fixed {null_phrase_fixes} phrase fields to 'NA'")

# Ensure VarMinsCriteriaVars, VarMaxsCriteriaVars = 0
for v in vars_out:
    for field in ['VarMinsCriteriaVars', 'VarMaxsCriteriaVars']:
        if v.get(field, '') != '0':
            v[field] = '0'

# Ensure VariableBase = 10
for v in vars_out:
    if v.get('VariableBase', '') != '10':
        v['VariableBase'] = '10'

# Ensure VarDescription is empty string
for v in vars_out:
    if v.get('VarDescription') is None:
        v['VarDescription'] = ''

# Ensure RecordOnFailure = 0
for v in vars_out:
    if v.get('RecordOnFailure', '') == '':
        v['RecordOnFailure'] = '0'

# Ensure ArgOutVarId = 0
for v in vars_out:
    if v.get('ArgOutVarId', '') == '':
        v['ArgOutVarId'] = '0'

# Ensure LoopCondition = 0
for v in vars_out:
    if v.get('LoopCondition', '') == '':
        v['LoopCondition'] = '0'

# ==================== WRITE OUTPUT ====================

tl_fields = list(testlist[0].keys())
write_csv("TestList.csv", testlist, tl_fields)

sl_fields = list(seqlink[0].keys())
write_csv("SequenceTestsLink.csv", seqlink, sl_fields)

lv_fields = list(localvars[0].keys())
write_csv("LocalVars.csv", localvars, lv_fields)

ts_fields = list(steps[0].keys())
write_csv("TestSteps.csv", steps, ts_fields)

vi_fields = list(vars_in[0].keys())
write_csv("StepVariablesIn.csv", vars_in, vi_fields)

vo_fields = list(vars_out[0].keys())
write_csv("StepVariablesOut.csv", vars_out, vo_fields)

print(f"=== CHANGES APPLIED: {len(changes)} ===")
for c in changes:
    print(f"  {c}")

print()
print("=== OUTPUT FILES ===")
for f in sorted(TARGET_DIR.iterdir()):
    size = f.stat().st_size
    print(f"  {f.name}: {size} bytes")
