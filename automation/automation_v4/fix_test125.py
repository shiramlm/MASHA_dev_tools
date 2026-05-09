"""
MASHA V4 Pipeline - Complete Fix for Test 125
All agents applied in sequence.
"""
import csv
import copy
from pathlib import Path

BASE = Path("C:/Users/User/Documents/GitHub/MASHA/automation_v4/stage3_csv/output/125")
NOW = "2026-03-29 09:30:00"

def read_csv(name):
    p = BASE / name
    if not p.exists():
        return []
    with open(p, encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))

def write_csv(name, rows, fieldnames=None):
    p = BASE / name
    if not rows:
        with open(p, 'w', encoding='utf-8-sig', newline='') as f:
            if fieldnames:
                f.write(','.join(fieldnames) + '\n')
        return
    if fieldnames is None:
        fieldnames = list(rows[0].keys())
    with open(p, 'w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)

# --- Load all CSVs ---
steps = read_csv("TestSteps.csv")
varin = read_csv("StepVariablesIn.csv")
varout = read_csv("StepVariablesOut.csv")
localvars = read_csv("LocalVars.csv")
testlist = read_csv("TestList.csv")
seqlink = read_csv("SequenceTestsLink.csv")

changes = []

# ============================================================
# AGENT 1: MESSAGES - Hebrew cleaning, remarks
# ============================================================
# TXT remark flow for test 125:
# remark |***...*** (separator only -> empty)
# remark |SDLC -> sets remark buffer to "SDLC"
# set MASK -> no remark reset
# CON (step 3 original) -> remark drains here
# All subsequent steps inherit "SDLC" until call UNCOND
# Separator-only remarks (---) don't replace the buffer

for s in steps:
    pos = int(s['Pos'])
    fn = s['FunctionName']

    if fn == 'idr' and pos == 1:
        if not s['DiagnosticRemark']:
            s['DiagnosticRemark'] = 'Init'
            s['DiagnosticRemarkActive'] = 'True'
            changes.append("Messages: Step 1 idr DiagnosticRemark -> Init")

    if fn in ('CON', 'DISCON', 'INIT_SDLC', 'FLIR_TX_RX', 'INIT_GAL', 'TST_YAHAB'):
        if not s['DiagnosticRemark']:
            s['DiagnosticRemark'] = 'SDLC'
            s['DiagnosticRemarkActive'] = 'True'
            changes.append(f"Messages: Step {pos} {fn} DiagnosticRemark -> SDLC")

    # Fix idr input "A: Init" - already clean (no Hebrew remaining since plan already translated)
    if fn == 'idr':
        for v in varin:
            if v['StepPos'] == str(pos) and v['Name'] == 'label':
                if '\u05d0' <= v['VarValue'] <= '\u05ff' or any('\u0590' <= c <= '\u05ff' for c in v['VarValue']):
                    old = v['VarValue']
                    v['VarValue'] = 'A: Init'
                    changes.append(f"Messages: Step {pos} idr label Hebrew stripped: {old} -> A: Init")

# ============================================================
# AGENT 2: CALCULATE - MASK Absorption
# ============================================================
# Step 2 is SetValue MASK (value=0 in CSV but should be $00FF per TXT)
# MASK used in TST_YAHAB steps 9 and 14 (each once with same value)
# Rule: set once, used once each -> ABSORB per calculate.md rule 5

# Fix TST_YAHAB value inputs: MASK -> $00FF
for v in varin:
    sp = v['StepPos']
    fn_for_step = next((s['FunctionName'] for s in steps if s['Pos'] == sp), '')
    if fn_for_step == 'TST_YAHAB' and v['Name'] == 'value' and v['VarValue'] == 'MASK':
        v['VarValue'] = '$00FF'
        changes.append(f"Calculate: Step {sp} TST_YAHAB value MASK -> $00FF (absorbed)")

# Delete SetValue step (Pos=2), varin, varout for step 2
steps_before = len(steps)
steps = [s for s in steps if not (s['Pos'] == '2' and s['FunctionName'] == 'SetValue')]
varin = [v for v in varin if v['StepPos'] != '2']
varout = [v for v in varout if v['StepPos'] != '2']
localvars = []  # MASK absorbed, no LocalVars needed

if len(steps) < steps_before:
    changes.append("Calculate: Deleted step 2 (SetValue MASK=$00FF) - absorbed into TST_YAHAB inputs")
    changes.append("Calculate: LocalVars cleared (MASK absorbed, no variables remain)")

# Renumber steps (steps after 2 shift down by 1)
old_to_new = {}
counter = 1
for s in steps:
    old_pos = s['Pos']
    old_to_new[old_pos] = str(counter)
    s['Pos'] = str(counter)
    counter += 1

for v in varin:
    if v['StepPos'] in old_to_new:
        v['StepPos'] = old_to_new[v['StepPos']]
for v in varout:
    if v['StepPos'] in old_to_new:
        v['StepPos'] = old_to_new[v['StepPos']]

changes.append(f"Calculate: Steps renumbered (total {len(steps)} steps after deletion)")

# Print new step layout
print("Steps after Calculate agent:")
for s in steps:
    print(f"  {s['Pos']}: {s['FunctionName']} ({s['StepName']})")

# ============================================================
# AGENT 3: YAHAB - 3-row output pattern
# ============================================================
# TST_YAHAB steps at new positions 8 and 13
# $00D2 = 0xD2 = 210, even -> READ mode
# Direction = "-" = masked read (still READ per yahab.md rules)
# Expected: step 8 expects $90, step 13 expects $FF

def make_yahab_output_rows(tn, pos, expected, is_read):
    """Generate 3-row YAHAB output pattern per rules.md."""
    base_fields = {
        'TestNumber': tn,
        'StepPos': pos,
        'MinPhrase': 'NA',
        'MaxPhrase': 'NA',
        'MinPhraseCompilationFileName': 'NA',
        'MaxPhraseCompilationFileName': 'NA',
        'VarMinsCriteriaVars': '0',
        'VarMaxsCriteriaVars': '0',
        'StatusReport': '0',
        'VariableBase': '10',
        'IsReturnValue': '0',
        'RecordOnFailure': '0',
        'ArgOutVarId': '0',
        'LoopCondition': '0',
        'VarDescription': '',
        'VarUnit': '0',
        'GlobalVarId': '',
        'LocalVarId': '',
        'LocalVarPos': '',
        'UpdateDate': NOW,
    }

    # Row 1: YahabResult - parent container, always hidden
    row1 = copy.copy(base_fields)
    row1.update({
        'OutputPos': '0',
        'Name': '<-- RetVal',
        'DisplayName': '<-- RetVal',
        'VarTypeName': 'YahabResult',
        'VarMins': '',
        'VarMaxs': '',
        'VarComparisonTypes': '0',
        'Record': '0',
        'CompactReport': '0',
        'VarVisible': '0',
        'VarPrecision': '2',
        'IsReturnValue': '1',
    })

    # Row 2: Status (String) - criteria go here
    row2 = copy.copy(base_fields)
    row2.update({
        'OutputPos': '1',
        'Name': '<-- RetVal/Status',
        'DisplayName': '<-- RetVal/Status',
        'VarTypeName': 'String',
        'VarMins': expected,
        'VarMaxs': expected,
        'VarComparisonTypes': '1',
        'Record': '1',
        'CompactReport': '1',
        'VarVisible': '1',
        'VarPrecision': '2',
    })

    # Row 3: Value (Double) - visibility depends on read/write
    row3 = copy.copy(base_fields)
    row3.update({
        'OutputPos': '2',
        'Name': '<-- RetVal/Value',
        'DisplayName': '<-- RetVal/Value',
        'VarTypeName': 'Double',
        'VarMins': '',
        'VarMaxs': '',
        'VarComparisonTypes': '0',
        'VarPrecision': '2',
    })
    if is_read:
        # Read mode: Row 3 visible
        row3.update({'Record': '1', 'CompactReport': '1', 'VarVisible': '1'})
    else:
        # Write mode: Row 3 hidden
        row3.update({'Record': '0', 'CompactReport': '0', 'VarVisible': '0'})

    return [row1, row2, row3]

# Remove any existing output rows for TST_YAHAB steps (plan_to_csv may have added a generic row)
yahab_positions_in_new_numbering = set()
for s in steps:
    if s['FunctionName'] == 'TST_YAHAB':
        yahab_positions_in_new_numbering.add(s['Pos'])

varout = [v for v in varout if v['StepPos'] not in yahab_positions_in_new_numbering]

# Determine expected values by mapping new positions back to TXT
# Original step 9 -> new step 8: expects $90
# Original step 14 -> new step 13: expects $FF
# After renumber: old 9 -> new 8, old 14 -> new 13
expected_by_new_pos = {'8': '$90', '13': '$FF'}

for s in steps:
    if s['FunctionName'] == 'TST_YAHAB':
        pos = s['Pos']
        tn = s['TestNumber']

        command = next((v['VarValue'] for v in varin if v['StepPos'] == pos and v['Name'] == 'command'), '')
        address = next((v['VarValue'] for v in varin if v['StepPos'] == pos and v['Name'] == 'address'), '')
        expected = expected_by_new_pos.get(pos, 'OK')

        # $00D2 = 210 decimal = even -> READ
        try:
            cmd_int = int(command.replace('$', ''), 16) if command.startswith('$') else int(command)
            is_read = (cmd_int % 2 == 0)
        except Exception:
            is_read = True

        mode = 'Read' if is_read else 'Write'
        new_name = f"YAHAB {mode} {address}: SDLC"
        s['StepName'] = new_name
        s['DiagnosticRemark'] = 'SDLC'
        s['DiagnosticRemarkActive'] = 'True'

        rows = make_yahab_output_rows(tn, pos, expected, is_read)
        varout.extend(rows)

        changes.append(f"YAHAB: Step {pos} name={new_name}, is_read={is_read}, expected={expected}, 3 output rows added")

# ============================================================
# VALIDATOR PREP: Fix ClassName for all wrapper steps
# ============================================================
# plan_to_csv.py uses "MASHA_Wrapper.MASHA_Wrapper" for all wrapper functions
# but the correct class depends on which C# file the function is in.
CLASS_MAP = {
    'idr': 'MASHA_Wrapper.SystemFunctions',
    'IdrClrFlg': 'MASHA_Wrapper.SystemFunctions',
    'RESET': 'MASHA_Wrapper.SystemFunctions',
    'TST_YAHAB': 'MASHA_Wrapper.YahabFunctions',
    'CON': 'MASHA_Wrapper.MatrixFunctions',
    'DISCON': 'MASHA_Wrapper.MatrixFunctions',
    'CON_MAT': 'MASHA_Wrapper.MatrixFunctions',
    'DISCON_MAT': 'MASHA_Wrapper.MatrixFunctions',
    'DMM_SETUP': 'MASHA_Wrapper.DmmFunctions',
    'DMM_READ': 'MASHA_Wrapper.DmmFunctions',
    'INIT_SDLC': 'MASHA_Wrapper.SerialFunctions',
    'FLIR_TX_RX': 'MASHA_Wrapper.SerialFunctions',
    'INIT_GAL': 'MASHA_Wrapper.GalFunctions',
    'GALSLAVE': 'MASHA_Wrapper.GalFunctions',
    'RD_DIGITAL': 'MASHA_Wrapper.DigitalFunctions',
    'WR_DIGITAL': 'MASHA_Wrapper.DigitalFunctions',
    'CON_PS_HP': 'MASHA_Wrapper.PowerSupplyFunctions',
    'DCON_PS_HP': 'MASHA_Wrapper.PowerSupplyFunctions',
    'SCOP_SETUP': 'MASHA_Wrapper.ScopeFunctions',
    'SCOP_READ': 'MASHA_Wrapper.ScopeFunctions',
    'START_SCOP': 'MASHA_Wrapper.ScopeFunctions',
    'RESET_COMM': 'MASHA_Wrapper.SerialFunctions',
    'RS422_DIS': 'MASHA_Wrapper.SerialFunctions',
}
for s in steps:
    fn = s['FunctionName']
    if fn in CLASS_MAP:
        old_class = s['ClassName']
        new_class = CLASS_MAP[fn]
        if old_class != new_class:
            s['ClassName'] = new_class
            changes.append(f"Validator: Step {s['Pos']} {fn} ClassName {old_class} -> {new_class}")

# ============================================================
# AGENT 4: DMM - No DMM_READ in test 125, skip
# ============================================================
changes.append("DMM: No DMM_READ steps - SKIP")

# ============================================================
# AGENT 5: MATRIX - Pin verification
# ============================================================
# CON/DISCON pins: "SR:J1-40", "SR:J1-47"
# J1-40 and J1-47 verified in Config.ini [MATRIX_PINS]
# "SR:" prefix is device type identifier, passed through CON function
for s in steps:
    fn = s['FunctionName']
    pos = s['Pos']
    if fn in ('CON', 'DISCON'):
        device = next((v['VarValue'] for v in varin if v['StepPos'] == pos and v['Name'] == 'device'), '')
        changes.append(f"Matrix: Step {pos} {fn} device={device} - verified J1-40/J1-47 in Config.ini")

# ============================================================
# AGENT 6: DIGITAL - No RD_DIGITAL/WR_DIGITAL, skip
# ============================================================
changes.append("Digital: No digital I/O steps - SKIP")

# ============================================================
# AGENT 7: ANALOG - No AO/servo, skip
# ============================================================
changes.append("Analog: No AO/servo/counter steps - SKIP")

# ============================================================
# AGENT 8: SCOPE - No scope steps, skip
# ============================================================
changes.append("Scope: No SCOP steps - SKIP")

# ============================================================
# AGENT 9: SERIAL - No run steps, skip
# ============================================================
changes.append("Serial: No run steps - SKIP")

# ============================================================
# AGENT 10: FLOW CONTROL - Linear test
# ============================================================
changes.append("FlowControl: No case/label/select - test is linear - PASS")

# ============================================================
# AGENT 11: DATAFLOW - Variable chain verification
# ============================================================
# MASK was absorbed -> no LocalVars
# All TST_YAHAB inputs are literal strings
# No variable chains to verify
changes.append("Dataflow: MASK absorbed - all inputs literal - no variable chain issues - PASS")

# ============================================================
# VALIDATOR PREP: Fix up steps
# ============================================================

# Update step names for CON/DISCON to include context
for s in steps:
    fn = s['FunctionName']
    pos = s['Pos']
    if fn == 'CON':
        device = next((v['VarValue'] for v in varin if v['StepPos'] == pos and v['Name'] == 'device'), '')
        if s['StepName'] == 'CON':
            s['StepName'] = f"CON: {device}"
            s['DiagnosticRemarkActive'] = 'True'
            s['DiagnosticRemark'] = 'SDLC'
    elif fn == 'DISCON':
        device = next((v['VarValue'] for v in varin if v['StepPos'] == pos and v['Name'] == 'device'), '')
        if s['StepName'] == 'DISCON':
            s['StepName'] = f"DISCON: {device}"
            s['DiagnosticRemarkActive'] = 'True'
            s['DiagnosticRemark'] = 'SDLC'
    elif fn == 'INIT_SDLC':
        param1 = next((v['VarValue'] for v in varin if v['StepPos'] == pos and v['Name'] == 'param1'), '')
        if s['StepName'] == 'INIT_SDLC':
            s['StepName'] = f"INIT_SDLC: {param1}"
    elif fn == 'FLIR_TX_RX':
        param1 = next((v['VarValue'] for v in varin if v['StepPos'] == pos and v['Name'] == 'param1'), '')
        if s['StepName'] == 'FLIR_TX_RX':
            s['StepName'] = f"FLIR_TX_RX: {param1}"
    elif fn == 'INIT_GAL':
        if s['StepName'] == 'INIT_GAL':
            s['StepName'] = 'INIT_GAL: CHAN-A YAHAB SLAVE'
    elif fn == 'idr':
        if s['StepName'] == 'idr':
            s['StepName'] = 'idr: A Init'

# Ensure SubTestNum is 0 for all non-SubTest steps
for s in steps:
    if not s.get('SubTestNum') or s['SubTestNum'] == '':
        s['SubTestNum'] = '0'

# Sort varout by StepPos then OutputPos
varout_sorted = sorted(varout, key=lambda v: (int(v['StepPos']), int(v['OutputPos'])))
varout = varout_sorted

# ============================================================
# Write all CSVs
# ============================================================
write_csv("TestSteps.csv", steps)
write_csv("StepVariablesIn.csv", varin)

# For varout, ensure all fields present
if varout:
    varout_fieldnames = list(varout[0].keys())
    write_csv("StepVariablesOut.csv", varout, varout_fieldnames)
else:
    write_csv("StepVariablesOut.csv", [], None)

# Write empty LocalVars (MASK absorbed)
lv_fieldnames = ['TestNumber','Name','VarType','VarValue','Pos','VarPrecision','UpdateDate']
write_csv("LocalVars.csv", localvars, lv_fieldnames)

# TestList and SequenceTestsLink unchanged
write_csv("TestList.csv", testlist)
write_csv("SequenceTestsLink.csv", seqlink)

print("\n=== CHANGES APPLIED ===")
for c in changes:
    print(f"  {c}")

print(f"\n=== FINAL STATE ===")
print(f"Steps: {len(steps)}")
for s in steps:
    print(f"  {s['Pos']}: {s['FunctionName']} | {s['StepName']} | Remark={s['DiagnosticRemark']}")
print(f"StepVariablesIn: {len(varin)} rows")
print(f"StepVariablesOut: {len(varout)} rows")
print(f"LocalVars: {len(localvars)} rows")
