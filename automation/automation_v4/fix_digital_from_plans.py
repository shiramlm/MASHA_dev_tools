#!/usr/bin/env python3
"""
Digital Agent — Fix WR_DIGITAL and RD_DIGITAL steps using step plans as source of truth.
Tests 78-100.
"""

import csv
import re
from pathlib import Path
from collections import defaultdict

# Paths
CSV_DIR = Path("automation_v4/stage3_csv/output")
PLANS_FILE = Path("automation_v4/all_step_plans.md")

TESTSTEPS_CSV = CSV_DIR / "TestSteps.csv"
STEPVARS_IN_CSV = CSV_DIR / "StepVariablesIn.csv"
TESTS = list(range(78, 101))

def load_csv(path):
    """Load CSV, return list of dicts and headers."""
    with open(path) as f:
        reader = csv.DictReader(f)
        return list(reader), reader.fieldnames

def write_csv(path, rows, fieldnames):
    """Write CSV."""
    with open(path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def parse_step_plans():
    """Parse all_step_plans.md and extract WR_DIGITAL/RD_DIGITAL steps with remarks."""
    plans = defaultdict(dict)  # {test_num: {pos: {func, inputs, remark}}}

    with open(PLANS_FILE) as f:
        current_test = None
        in_table = False
        last_pos = None

        for line in f:
            # Check for test header
            if line.startswith('## Test'):
                match = re.search(r'## Test (\d+)', line)
                if match:
                    current_test = int(match.group(1))
                    if current_test not in TESTS:
                        current_test = None
                continue

            if current_test is None:
                continue

            # Table header detection
            if '| Pos |' in line:
                in_table = True
                continue

            # End of table (line with just hyphens/blanks)
            if in_table and line.strip() and '|' not in line:
                in_table = False
                continue

            if not in_table or '|' not in line:
                continue

            # Parse table row
            cells = [c.strip() for c in line.split('|')]
            if len(cells) < 6:
                continue

            pos_str = cells[1]
            func_str = cells[2]
            inputs_str = cells[4]
            remark_str = cells[6] if len(cells) > 6 else ""

            # Extract position
            if not pos_str or pos_str == 'Pos':
                continue

            try:
                pos = int(pos_str)
            except:
                # Could be like "| | |" spacing row
                continue

            # Extract function
            func_name = None
            if 'WR_DIGITAL' in func_str:
                func_name = 'WR_DIGITAL'
            elif 'RD_DIGITAL' in func_str:
                func_name = 'RD_DIGITAL'
            else:
                continue

            # Parse inputs: pin="K2(CARD)", value="1", bitCount="1"
            inputs = {}
            for match in re.finditer(r'(\w+)="([^"]*)"', inputs_str):
                inputs[match.group(1)] = match.group(2)

            plans[current_test][pos] = {
                'func': func_name,
                'inputs': inputs,
                'remark': remark_str.strip()
            }

    return plans

def clean_pin_name(pin):
    """Clean pin name: strip A-, replace /, remove GND, remove (SR."""
    pin = pin.strip()
    pin = pin.replace('A-', '')
    pin = pin.replace('/', '-')
    pin = pin.replace('GND', '')
    pin = pin.replace('(SR', '')
    return pin.strip()

def build_wr_digital_name(pin, value):
    """Build step name for WR_DIGITAL."""
    clean_pin = clean_pin_name(pin)
    value_str = "ON" if value == "1" else "OFF"
    return f"WR: {clean_pin} {value_str}"

def build_rd_digital_name(pin, expected, tolerance):
    """Build step name for RD_DIGITAL."""
    clean_pin = clean_pin_name(pin)
    return f"RD: {clean_pin} {tolerance}"

def main():
    print("Digital Agent — fixing WR_DIGITAL/RD_DIGITAL steps (78-100)")
    print(f"Using step plans from {PLANS_FILE}")

    # Parse step plans
    plans = parse_step_plans()
    print(f"Found {sum(len(steps) for steps in plans.values())} digital steps in plans")

    # Load TestSteps CSV
    teststeps, teststeps_fields = load_csv(TESTSTEPS_CSV)
    stepvars_in, _ = load_csv(STEPVARS_IN_CSV)

    # Build a map of (test, steppos) -> inputs
    inputs_map = defaultdict(dict)
    for row in stepvars_in:
        test_num = int(row['TestNumber'])
        step_pos = int(row['StepPos'])
        inputs_map[(test_num, step_pos)][row['Name']] = row['VarValue']

    changes = 0
    issues = []

    # Process each row in TestSteps
    for idx, row in enumerate(teststeps):
        test_num = int(row['TestNumber'])
        if test_num not in TESTS:
            continue

        step_pos = int(row['Pos'])
        func_name = row['FunctionName']

        if func_name not in ['WR_DIGITAL', 'RD_DIGITAL']:
            continue

        # Get plan data
        plan_data = plans.get(test_num, {}).get(step_pos)
        if not plan_data:
            issues.append(f"Test {test_num}, Pos {step_pos}: No plan data found for {func_name}")
            continue

        # Get actual inputs from CSV
        inputs = inputs_map.get((test_num, step_pos), {})
        if not inputs:
            issues.append(f"Test {test_num}, Pos {step_pos}: No inputs found")
            continue

        plan_remark = plan_data.get('remark', '')

        if func_name == 'WR_DIGITAL':
            pin = inputs.get('pin', '')
            value = inputs.get('value', '')
            bitCount = inputs.get('bitCount', '')

            # Build proper name
            proper_name = build_wr_digital_name(pin, value)

            # Check and update name
            current_name = row['StepName']
            if current_name in ['WR_DIGITAL', ''] or not current_name.startswith('WR:'):
                row['StepName'] = proper_name
                changes += 1
                print(f"Test {test_num}, Pos {step_pos}: Updated name to '{proper_name}'")

            # Add remark from plan if missing in CSV
            if plan_remark:
                current_remark = row['DiagnosticRemark']
                if not current_remark or not row['DiagnosticRemarkActive'] == 'True':
                    row['DiagnosticRemark'] = plan_remark
                    row['DiagnosticRemarkActive'] = 'True'
                    changes += 1
                    print(f"Test {test_num}, Pos {step_pos}: Added remark '{plan_remark}'")

        elif func_name == 'RD_DIGITAL':
            pin = inputs.get('pin', '')
            expected = inputs.get('expectedValue', '')
            tolerance = plan_data.get('remark', 'MEASUREMENT')

            # Build proper name
            proper_name = build_rd_digital_name(pin, expected, tolerance)

            # Check and update name
            current_name = row['StepName']
            if current_name in ['RD_DIGITAL', ''] or not current_name.startswith('RD:'):
                row['StepName'] = proper_name
                changes += 1
                print(f"Test {test_num}, Pos {step_pos}: Updated name to '{proper_name}'")

            # Add remark from plan if missing
            if plan_remark:
                current_remark = row['DiagnosticRemark']
                if not current_remark or not row['DiagnosticRemarkActive'] == 'True':
                    row['DiagnosticRemark'] = plan_remark
                    row['DiagnosticRemarkActive'] = 'True'
                    changes += 1
                    print(f"Test {test_num}, Pos {step_pos}: Added remark '{plan_remark}'")

    # Write back
    write_csv(TESTSTEPS_CSV, teststeps, teststeps_fields)

    print(f"\nSummary: {changes} changes made to TestSteps.csv")
    if issues:
        print("\nIssues found:")
        for issue in issues[:20]:  # Show first 20
            print(f"  - {issue}")
        if len(issues) > 20:
            print(f"  ... and {len(issues) - 20} more")

if __name__ == '__main__':
    main()
