#!/usr/bin/env python3
"""
Digital Agent — Fix WR_DIGITAL and RD_DIGITAL steps in CSV files.
Tests 78-100.
"""

import csv
import re
from pathlib import Path
from collections import defaultdict

# Paths
CSV_DIR = Path("automation_v4/stage3_csv/output")
TXT_DIR = Path("TXT_OUTPUT")

TESTSTEPS_CSV = CSV_DIR / "TestSteps.csv"
STEPVARS_IN_CSV = CSV_DIR / "StepVariablesIn.csv"
TESTS = range(78, 101)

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

def load_txt_remarks(test_num):
    """Load all remark lines from TXT file, return dict {line_num: remark}."""
    txt_file = TXT_DIR / f"{test_num}.txt"
    remarks = {}

    if not txt_file.exists():
        return remarks

    with open(txt_file) as f:
        for line_num, line in enumerate(f, 1):
            parts = line.rstrip('\n').split('|')
            if parts[0].strip() == 'remark':
                remark_text = parts[1].strip() if len(parts) > 1 else ""
                # Clean remark: strip separators
                remark_text = re.sub(r'^[-=*]+\s*', '', remark_text)
                remark_text = re.sub(r'\s*[-=*]+$', '', remark_text)
                # Strip quotes
                remark_text = remark_text.replace('"', '')
                # Strip Hebrew characters (basic)
                remark_text = re.sub(r'[\u05D0-\u05EA]+', '', remark_text)
                remark_text = remark_text.strip()

                if remark_text:
                    remarks[line_num] = remark_text

    return remarks

def find_preceding_remark(test_num, txt_line_num):
    """Find the remark that precedes a given line in the TXT file."""
    txt_file = TXT_DIR / f"{test_num}.txt"
    if not txt_file.exists():
        return ""

    remarks = []
    with open(txt_file) as f:
        for line_num, line in enumerate(f, 1):
            if line_num >= txt_line_num:
                break
            parts = line.rstrip('\n').split('|')
            if parts[0].strip() == 'remark':
                remark_text = parts[1].strip() if len(parts) > 1 else ""
                # Clean remark
                remark_text = re.sub(r'^[-=*]+\s*', '', remark_text)
                remark_text = re.sub(r'\s*[-=*]+$', '', remark_text)
                remark_text = remark_text.replace('"', '')
                remark_text = re.sub(r'[\u05D0-\u05EA]+', '', remark_text)
                remark_text = remark_text.strip()

                if remark_text:
                    remarks.append(remark_text)
            else:
                # Reset on non-remark line
                remarks = []

    return ", ".join(remarks) if remarks else ""

def clean_pin_name(pin):
    """Clean pin name: strip A-, replace /, remove GND, remove (SR."""
    pin = pin.strip()
    pin = pin.replace('A-', '')
    pin = pin.replace('/', '-')
    pin = pin.replace('GND', '')
    pin = pin.replace('(SR', '')
    return pin.strip()

def get_step_inputs(test_num, step_pos):
    """Get all inputs for a step from StepVariablesIn CSV."""
    inputs = {}
    stepvars_in, _ = load_csv(STEPVARS_IN_CSV)
    for row in stepvars_in:
        if int(row['TestNumber']) == test_num and int(row['StepPos']) == step_pos:
            inputs[row['Name']] = row['VarValue']
    return inputs

def build_wr_digital_name(pin, value):
    """Build step name for WR_DIGITAL."""
    clean_pin = clean_pin_name(pin)
    value_str = "ON" if value == "1" else "OFF"
    return f"WR: {clean_pin} {value_str}"

def main():
    print("Digital Agent — fixing WR_DIGITAL steps for tests 78-100")

    # Load TestSteps CSV
    teststeps, teststeps_fields = load_csv(TESTSTEPS_CSV)
    stepvars_in, _ = load_csv(STEPVARS_IN_CSV)

    changes = 0
    issues = []

    # Build a map of test, steppos -> inputs
    inputs_map = defaultdict(dict)
    for row in stepvars_in:
        test_num = int(row['TestNumber'])
        step_pos = int(row['StepPos'])
        inputs_map[(test_num, step_pos)][row['Name']] = row['VarValue']

    # Process WR_DIGITAL steps
    for idx, row in enumerate(teststeps):
        test_num = int(row['TestNumber'])
        if test_num not in TESTS:
            continue

        if row['FunctionName'] != 'WR_DIGITAL':
            continue

        step_pos = int(row['Pos'])
        inputs = inputs_map.get((test_num, step_pos), {})

        if not inputs:
            issues.append(f"Test {test_num}, Pos {step_pos}: No inputs found for WR_DIGITAL")
            continue

        pin = inputs.get('pin', '')
        value = inputs.get('value', '')
        bitCount = inputs.get('bitCount', '')

        # Check parameter order
        if bitCount not in ['1', '']:
            if value in ['1', '0']:
                issues.append(f"Test {test_num}, Pos {step_pos}: WR_DIGITAL param order might be wrong (bitCount={bitCount}, value={value})")

        # Build proper step name
        proper_name = build_wr_digital_name(pin, value)

        # Get remark from TXT (if empty in CSV)
        current_name = row['StepName']
        current_remark = row['DiagnosticRemark']
        current_remark_active = row['DiagnosticRemarkActive']

        # If name is just "WR_DIGITAL" or empty, update it
        if current_name in ['WR_DIGITAL', '']:
            row['StepName'] = proper_name
            changes += 1
            print(f"Test {test_num}, Pos {step_pos}: Updated name to '{proper_name}'")

        # If remark is empty, try to get from TXT
        if not current_remark or current_remark_active == 'False':
            txt_remark = find_preceding_remark(test_num, step_pos + 1)  # Rough estimate
            if txt_remark:
                row['DiagnosticRemark'] = txt_remark
                row['DiagnosticRemarkActive'] = 'True'
                changes += 1
                print(f"Test {test_num}, Pos {step_pos}: Added remark '{txt_remark}'")
            elif not current_remark:
                # Fallback: use pin + value as remark
                fallback_remark = f"{clean_pin_name(pin)} = {value}"
                row['DiagnosticRemark'] = fallback_remark
                row['DiagnosticRemarkActive'] = 'True'
                changes += 1
                print(f"Test {test_num}, Pos {step_pos}: Added fallback remark '{fallback_remark}'")

    # Write back TestSteps
    write_csv(TESTSTEPS_CSV, teststeps, teststeps_fields)

    print(f"\nSummary: {changes} changes made")
    if issues:
        print("Issues found:")
        for issue in issues:
            print(f"  - {issue}")

if __name__ == '__main__':
    main()
