#!/usr/bin/env python3
"""
Digital Agent — Complete fix for WR_DIGITAL and RD_DIGITAL steps.
- Fix step names
- Add DiagnosticRemarks from TXT files
- Tests 78-100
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

def clean_remark_text(text):
    """Clean remark: strip separators, quotes, Hebrew."""
    if not text:
        return ""
    # Strip separator characters
    text = re.sub(r'^[-=*\s]+', '', text)
    text = re.sub(r'[-=*\s]+$', '', text)
    # Strip quotes
    text = text.replace('"', '')
    # Strip Hebrew (U+05D0 to U+05EA and context chars)
    text = re.sub(r'[\u05B0-\u05EA]+', '', text)
    text = text.strip()
    return text

def parse_txt_structure(test_num):
    """Parse TXT file and return {step_idx: (func, line_num, preceding_remarks)}."""
    """
    step_idx counts non-remark, non-test-header lines
    preceding_remarks = accumulated remarks since last non-remark line
    """
    txt_file = TXT_DIR / f"{test_num}.txt"
    structure = {}

    if not txt_file.exists():
        return structure

    step_idx = -1
    preceding_remarks = []

    with open(txt_file) as f:
        for line_num, line in enumerate(f, 1):
            parts = line.rstrip('\n').split('|')
            func_name = parts[0].strip().lower()

            if func_name in ['test', 'test_end', '']:
                continue

            if func_name == 'remark':
                remark_text = parts[1].strip() if len(parts) > 1 else ""
                cleaned = clean_remark_text(remark_text)
                if cleaned:
                    preceding_remarks.append(cleaned)
            else:
                # Non-remark line, assign step_idx
                step_idx += 1
                remark_str = ", ".join(preceding_remarks) if preceding_remarks else ""
                structure[step_idx] = (func_name, line_num, remark_str)
                preceding_remarks = []  # Reset after using

    return structure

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

def build_rd_digital_name(pin, tolerance):
    """Build step name for RD_DIGITAL."""
    clean_pin = clean_pin_name(pin)
    return f"RD: {clean_pin} {tolerance}"

def main():
    print("Digital Agent — Complete fix for digital I/O steps (tests 78-100)")

    # Load CSVs
    teststeps, teststeps_fields = load_csv(TESTSTEPS_CSV)
    stepvars_in, _ = load_csv(STEPVARS_IN_CSV)

    # Build inputs map
    inputs_map = defaultdict(dict)
    for row in stepvars_in:
        test_num = int(row['TestNumber'])
        step_pos = int(row['StepPos'])
        inputs_map[(test_num, step_pos)][row['Name']] = row['VarValue']

    # Build TXT structures
    txt_structures = {}
    for test_num in TESTS:
        txt_structures[test_num] = parse_txt_structure(test_num)

    changes = 0
    issues = []
    step_counts = defaultdict(int)  # Per test

    # Process TestSteps
    for row in teststeps:
        test_num = int(row['TestNumber'])
        if test_num not in TESTS:
            continue

        step_pos = int(row['Pos'])
        func_name = row['FunctionName']

        if func_name not in ['WR_DIGITAL', 'RD_DIGITAL']:
            continue

        step_counts[test_num] += 1
        inputs = inputs_map.get((test_num, step_pos), {})

        if not inputs:
            issues.append(f"Test {test_num}, Pos {step_pos}: No inputs found")
            continue

        # Get expected remark from TXT
        txt_structure = txt_structures.get(test_num, {})
        txt_idx = step_counts[test_num] - 1  # Rough estimate (0-indexed)
        txt_remark = ""

        # Try to find remark from TXT structure
        for txt_step_idx in sorted(txt_structure.keys()):
            func, line, remark = txt_structure[txt_step_idx]
            if func.strip().upper() == func_name:
                txt_remark = remark
                break

        if func_name == 'WR_DIGITAL':
            pin = inputs.get('pin', '')
            value = inputs.get('value', '')

            # Build proper name
            proper_name = build_wr_digital_name(pin, value)

            # Update name if needed
            current_name = row['StepName']
            if current_name in ['WR_DIGITAL', ''] or not current_name.startswith('WR:'):
                row['StepName'] = proper_name
                changes += 1

            # Update remark if needed
            current_remark = row['DiagnosticRemark']
            current_remark_active = row['DiagnosticRemarkActive']

            if (not current_remark or current_remark_active != 'True') and txt_remark:
                row['DiagnosticRemark'] = txt_remark
                row['DiagnosticRemarkActive'] = 'True'
                changes += 1
                print(f"Test {test_num}, Pos {step_pos}: WR_DIGITAL name='{proper_name}' remark='{txt_remark}'")

        elif func_name == 'RD_DIGITAL':
            pin = inputs.get('pin', '')
            # Tolerance is in the remark or result column
            # For now, we'll use whatever is there

            # Build proper name using tolerance from step name or remark
            tolerance = txt_remark if txt_remark else "MEASUREMENT"
            proper_name = build_rd_digital_name(pin, tolerance)

            # Update name if needed
            current_name = row['StepName']
            if current_name in ['RD_DIGITAL', ''] or not current_name.startswith('RD:'):
                row['StepName'] = proper_name
                changes += 1

            # Update remark if needed
            current_remark = row['DiagnosticRemark']
            current_remark_active = row['DiagnosticRemarkActive']

            if (not current_remark or current_remark_active != 'True') and txt_remark:
                row['DiagnosticRemark'] = txt_remark
                row['DiagnosticRemarkActive'] = 'True'
                changes += 1
                print(f"Test {test_num}, Pos {step_pos}: RD_DIGITAL name='{proper_name}' remark='{txt_remark}'")

    # Write back
    write_csv(TESTSTEPS_CSV, teststeps, teststeps_fields)

    print(f"\n=== Summary ===")
    print(f"Total changes: {changes}")
    print(f"Tests processed: {len(step_counts)}")
    print(f"Digital steps found: {sum(step_counts.values())}")

    if issues:
        print("\nIssues:")
        for issue in issues[:10]:
            print(f"  - {issue}")

if __name__ == '__main__':
    main()
