#!/usr/bin/env python3
"""
Analyze OTM test report PDFs and MASHA log files to identify issues in test sequences.

Usage:
    python analyze_otm_report.py <report.pdf> [--json] [--verbose] [--compare]
    python analyze_otm_report.py <report.pdf> --test 20  # analyze specific test only
    python analyze_otm_report.py <report.pdf> --log <logfile.log>  # include log analysis
    python analyze_otm_report.py --log <logfile.log>  # log-only analysis (no PDF)
"""

import argparse
import json
import os
import re
import sys
from pathlib import Path
from dataclasses import dataclass, field
from typing import Optional

try:
    import fitz  # PyMuPDF
except ImportError:
    print("ERROR: PyMuPDF not installed. Run: pip install PyMuPDF")
    sys.exit(1)

SCRIPT_DIR = Path(__file__).parent
TESTS_DIR = SCRIPT_DIR / "tests"
TOLERANCE_FILE = SCRIPT_DIR / "tolerance_mapping.json"
FUNCTION_MAPPING_FILE = SCRIPT_DIR / "function_mapping.json"

# OTM overflow sentinel - means measurement failed / no connection
OVERFLOW_VALUE = 9.9e37
OVERFLOW_THRESHOLD = 9e37  # anything above this is overflow


@dataclass
class MeasurementResult:
    """A single measurement from an OTM report."""
    test_name: str
    step_name: str          # DisplayName / signal name
    status: str             # Passed, Failed, Error
    result: Optional[float] = None
    result_raw: str = ""
    min_val: Optional[float] = None
    max_val: Optional[float] = None
    min_raw: str = ""
    max_raw: str = ""
    unit: str = ""
    pin_info: str = ""      # e.g. "A-J1/25  to  A-J8/C;D"
    page: int = 0


@dataclass
class TestSummary:
    """Summary of a single test from page 2."""
    name: str
    status: str             # Passed, Failed, Error
    time: str = ""


@dataclass
class TestError:
    """An error message from the report."""
    test_name: str
    message: str
    page: int = 0


@dataclass
class Issue:
    """An identified issue with severity and context."""
    severity: str           # ERROR, WARNING, INFO
    category: str           # overflow, config, pin_format, value_mismatch, tolerance, etc.
    test_name: str
    step_name: str
    message: str
    suggestion: str = ""


def parse_float(s: str) -> Optional[float]:
    """Parse a float from report text, handling OTM format quirks."""
    s = s.strip()
    if not s or s == "-":
        return None
    # Remove comparison operators
    s = s.replace("≤", "").replace("<=", "").replace(">=", "").strip()
    try:
        return float(s)
    except ValueError:
        return None


def extract_test_number(test_name: str) -> Optional[int]:
    """Extract test number from name like '20_Conductivity' or 'DEMO'."""
    if test_name.upper() == "DEMO":
        return 900
    m = re.match(r"(\d+)", test_name)
    if m:
        return int(m.group(1))
    return None


class OtmReportParser:
    """Parses OTM report PDFs into structured data."""

    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path
        self.doc = fitz.open(pdf_path)
        self.test_summaries: list[TestSummary] = []
        self.measurements: list[MeasurementResult] = []
        self.errors: list[TestError] = []
        self.report_date = ""
        self.otm_version = ""

    def parse(self):
        """Parse entire report."""
        self._parse_header()
        self._parse_summary()
        self._parse_details()

    def _parse_header(self):
        """Extract header info from page 1."""
        if len(self.doc) < 1:
            return
        text = self.doc[0].get_text()
        # Extract date
        m = re.search(r"(\d{2}/\d{2}/\d{4}\s+\d+:\d+)", text)
        if m:
            self.report_date = m.group(1)
        # Extract OTM version
        m = re.search(r"OTM Version\s*\n\s*([\d.]+)", text)
        if m:
            self.otm_version = m.group(1)

    def _parse_summary(self):
        """Extract test summary from page 2."""
        if len(self.doc) < 2:
            return
        text = self.doc[1].get_text()
        # Pattern: TestName\nStatus\nDate\nDetails
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        # Find "Tests Summary" marker
        start = None
        for i, line in enumerate(lines):
            if "Tests Summary" in line:
                start = i + 1
                break
        if start is None:
            return

        # Skip table header row (Test, Status, Time, Details)
        i = start
        while i < len(lines) and lines[i] in ("Test", "Status", "Time", "Details"):
            i += 1

        # Parse test entries
        while i < len(lines):
            name = lines[i]
            if name in ("Details",) or "Issue Date" in name or "Page" in name:
                i += 1
                continue
            # Look for status
            if i + 1 < len(lines) and lines[i + 1] in ("Passed", "Failed", "Error"):
                status = lines[i + 1]
                time_str = lines[i + 2] if i + 2 < len(lines) else ""
                self.test_summaries.append(TestSummary(name=name, status=status, time=time_str))
                i += 4  # skip Details link
            else:
                i += 1

    def _parse_details(self):
        """Extract detailed measurement results and errors from pages 3+."""
        current_test = "Unknown"
        for page_idx in range(2, len(self.doc)):
            text = self.doc[page_idx].get_text()
            lines = [l for l in text.split("\n")]

            # Detect test headers like "DEMO - Failed" or "20_Conductivity - Error"
            for line in lines:
                m = re.match(r"^(.+?)\s*-\s*(Failed|Passed|Error)\s*$", line.strip())
                if m:
                    current_test = m.group(1).strip()

            # Extract error messages
            for line in lines:
                m = re.match(r"^Error:\s*(.+)$", line.strip())
                if m:
                    self.errors.append(TestError(
                        test_name=current_test,
                        message=m.group(1),
                        page=page_idx + 1
                    ))

            # Extract measurement table rows
            self._parse_measurement_table(lines, current_test, page_idx + 1)

    def _parse_measurement_table(self, lines: list[str], test_name: str, page: int):
        """Parse measurement table rows from page text lines."""
        # Strategy: find table header "Name Status Result Min Max Unit"
        # then parse subsequent rows
        i = 0
        stripped = [l.strip() for l in lines]

        while i < len(stripped):
            # Detect table header
            if stripped[i] == "Name" and i + 5 < len(stripped):
                if (stripped[i+1] == "Status" and stripped[i+2] == "Result"
                        and stripped[i+3] == "Min" and stripped[i+4] == "Max"
                        and stripped[i+5] == "Unit"):
                    i += 6
                    # Now parse measurement rows
                    while i < len(stripped):
                        # Check for next table header, page footer, or test header
                        if stripped[i] == "Name" or "Issue Date" in stripped[i]:
                            break
                        m_test = re.match(r"^(.+?)\s*-\s*(Failed|Passed|Error)\s*$", stripped[i])
                        if m_test:
                            test_name = m_test.group(1).strip()
                            i += 1
                            continue

                        # Try to parse a measurement row
                        row = self._try_parse_row(stripped, i, test_name, page)
                        if row:
                            self.measurements.append(row[0])
                            i = row[1]
                        else:
                            i += 1
                    continue
            i += 1

    def _try_parse_row(self, lines: list[str], start: int, test_name: str, page: int):
        """Try to parse a measurement row starting at given index.
        Returns (MeasurementResult, next_index) or None."""
        if start >= len(lines):
            return None

        # A row can be:
        # 1) Name, Status, Result, Min, Max, Unit  (6 items)
        # 2) pin_info line before the name
        # 3) Extra remark line after unit

        # Skip empty lines
        idx = start
        while idx < len(lines) and not lines[idx]:
            idx += 1
        if idx >= len(lines):
            return None

        # Check for pin info line (contains " to ")
        pin_info = ""
        if "  to  " in lines[idx] or " to " in lines[idx]:
            pin_info = lines[idx]
            idx += 1

        if idx >= len(lines):
            return None

        step_name = lines[idx]

        # Check if next line is a status
        if idx + 1 >= len(lines):
            return None
        if lines[idx + 1] not in ("Passed", "Failed", "Error"):
            # step_name might be missing, status could be the first field
            if step_name in ("Passed", "Failed", "Error"):
                # No step name, status is first
                status = step_name
                step_name = ""
                idx_result = idx + 1
            else:
                return None
        else:
            status = lines[idx + 1]
            idx_result = idx + 2

        if idx_result >= len(lines):
            return None

        result_raw = lines[idx_result]
        result = parse_float(result_raw)

        min_raw = lines[idx_result + 1] if idx_result + 1 < len(lines) else ""
        max_raw = lines[idx_result + 2] if idx_result + 2 < len(lines) else ""
        unit = lines[idx_result + 3] if idx_result + 3 < len(lines) else ""

        # Validate: min should contain ≤ or be numeric
        min_val = parse_float(min_raw)
        max_val = parse_float(max_raw)

        # Unit should be a known unit
        known_units = {"Volt", "Ohm", "Amp", "Hz", "Sec", "mSec", "VDC", "VAC", ""}
        if unit not in known_units and not any(u in unit for u in known_units):
            # Probably not a valid row
            return None

        meas = MeasurementResult(
            test_name=test_name,
            step_name=step_name,
            status=status,
            result=result,
            result_raw=result_raw,
            min_val=min_val,
            max_val=max_val,
            min_raw=min_raw,
            max_raw=max_raw,
            unit=unit,
            pin_info=pin_info,
            page=page,
        )

        # Next index: skip past the unit, possibly a trailing remark
        next_idx = idx_result + 4
        # Check if next line is a remark (not a status, not a "Name" header)
        if next_idx < len(lines) and lines[next_idx]:
            if lines[next_idx] not in ("Passed", "Failed", "Error", "Name", ""):
                if "Issue Date" not in lines[next_idx] and "  to  " not in lines[next_idx]:
                    # Likely a remark, skip it
                    next_idx += 1

        return (meas, next_idx)


class ReportAnalyzer:
    """Analyzes parsed OTM report data and identifies issues."""

    def __init__(self, parser: OtmReportParser, compare_recipes: bool = False):
        self.parser = parser
        self.compare_recipes = compare_recipes
        self.issues: list[Issue] = []
        self.tolerances = {}
        self.function_mapping = {}

        # Load reference data
        if TOLERANCE_FILE.exists():
            with open(TOLERANCE_FILE, "r", encoding="utf-8") as f:
                self.tolerances = json.load(f)
        if FUNCTION_MAPPING_FILE.exists():
            with open(FUNCTION_MAPPING_FILE, "r", encoding="utf-8") as f:
                self.function_mapping = json.load(f)

    def analyze(self, test_filter: Optional[str] = None):
        """Run all analysis checks."""
        measurements = self.parser.measurements
        if test_filter:
            measurements = [m for m in measurements if test_filter.lower() in m.test_name.lower()]

        self._check_errors()
        self._check_overflow_values(measurements)
        self._check_pin_format(measurements)
        self._check_value_anomalies(measurements)
        self._check_tolerance_issues(measurements)

        if self.compare_recipes:
            self._compare_with_recipes(measurements)

        # Sort by severity
        severity_order = {"ERROR": 0, "WARNING": 1, "INFO": 2}
        self.issues.sort(key=lambda x: (severity_order.get(x.severity, 3), x.test_name, x.step_name))

    def _check_errors(self):
        """Check for explicit error messages in the report."""
        for err in self.parser.errors:
            suggestion = ""
            if "Config.ini" in err.message:
                # Extract device name
                m = re.search(r"Device '(.+?)'", err.message)
                device = m.group(1) if m else "?"
                if "MATRIX_PINS" in err.message:
                    suggestion = f"Add '{device}' to Config.ini [MATRIX_PINS] section, or fix pin name in the JSON recipe."
                else:
                    suggestion = f"Check Config.ini for missing device '{device}'."

                # Check for old pin format
                if re.search(r"A-J\d+/\d+", device):
                    suggestion += f" Pin '{device}' uses old format - should be cleaned (e.g., J2-04 instead of A-J2/04)."

            self.issues.append(Issue(
                severity="ERROR",
                category="config",
                test_name=err.test_name,
                step_name="",
                message=err.message,
                suggestion=suggestion,
            ))

    def _check_overflow_values(self, measurements: list[MeasurementResult]):
        """Check for 9.9E+37 overflow values (measurement failed)."""
        overflow_by_test: dict[str, list[MeasurementResult]] = {}
        for m in measurements:
            if m.result is not None and m.result > OVERFLOW_THRESHOLD:
                overflow_by_test.setdefault(m.test_name, []).append(m)

        for test_name, overflows in overflow_by_test.items():
            total = len([m for m in measurements if m.test_name == test_name])
            overflow_count = len(overflows)
            if overflow_count == total and total > 1:
                # ALL measurements overflow - likely hardware not connected
                self.issues.append(Issue(
                    severity="WARNING",
                    category="overflow",
                    test_name=test_name,
                    step_name="(all steps)",
                    message=f"All {overflow_count} measurements returned 9.9E+37 (overflow).",
                    suggestion="Hardware likely not connected. This is expected if no UUT is present. Not a code issue.",
                ))
            else:
                # Some overflow, some not - more interesting
                for m in overflows:
                    self.issues.append(Issue(
                        severity="WARNING",
                        category="overflow",
                        test_name=test_name,
                        step_name=m.step_name,
                        message=f"Measurement returned 9.9E+37 (overflow). Pin: {m.pin_info or 'N/A'}",
                        suggestion="Check relay matrix connection for this pin. May be a wiring or Config.ini mapping issue.",
                    ))

    def _check_pin_format(self, measurements: list[MeasurementResult]):
        """Check for old-format pin names that should have been cleaned."""
        old_format = re.compile(r"A-J\d+/\d+")
        seen = set()
        for m in measurements:
            for text in (m.pin_info, m.step_name):
                matches = old_format.findall(text)
                for pin in matches:
                    key = (m.test_name, pin)
                    if key not in seen:
                        seen.add(key)
                        self.issues.append(Issue(
                            severity="INFO",
                            category="pin_format",
                            test_name=m.test_name,
                            step_name=m.step_name,
                            message=f"Pin '{pin}' uses old A-Jx/xx format in report.",
                            suggestion=f"Update JSON recipe and Config.ini to use clean format (e.g., J2-04 instead of A-J2/04).",
                        ))

    def _check_value_anomalies(self, measurements: list[MeasurementResult]):
        """Check for suspicious measurement values."""
        for m in measurements:
            if m.result is None or m.result > OVERFLOW_THRESHOLD:
                continue  # skip overflow, handled separately
            if m.min_val is None or m.max_val is None:
                continue

            # Check: result is way outside range (not borderline, but completely wrong)
            range_size = abs(m.max_val - m.min_val) if m.max_val != m.min_val else 1
            if m.result < m.min_val:
                deviation = abs(m.min_val - m.result) / range_size
                if deviation > 5:
                    self.issues.append(Issue(
                        severity="ERROR",
                        category="value_anomaly",
                        test_name=m.test_name,
                        step_name=m.step_name,
                        message=f"Result {m.result} is far below range [{m.min_val}, {m.max_val}] ({deviation:.0f}x range deviation).",
                        suggestion="Possible wrong measurement setup, wrong pin, or tolerance from wrong source.",
                    ))
            elif m.result > m.max_val:
                deviation = abs(m.result - m.max_val) / range_size
                if deviation > 5:
                    self.issues.append(Issue(
                        severity="ERROR",
                        category="value_anomaly",
                        test_name=m.test_name,
                        step_name=m.step_name,
                        message=f"Result {m.result} is far above range [{m.min_val}, {m.max_val}] ({deviation:.0f}x range deviation).",
                        suggestion="Possible wrong measurement setup, wrong pin, or tolerance from wrong source.",
                    ))

            # Check: result is borderline (within 5% of boundary)
            elif m.status == "Passed":
                margin_low = abs(m.result - m.min_val) / range_size if range_size > 0 else 1
                margin_high = abs(m.max_val - m.result) / range_size if range_size > 0 else 1
                if min(margin_low, margin_high) < 0.05 and range_size > 0:
                    self.issues.append(Issue(
                        severity="INFO",
                        category="borderline",
                        test_name=m.test_name,
                        step_name=m.step_name,
                        message=f"Result {m.result} passed but is borderline (range [{m.min_val}, {m.max_val}]).",
                        suggestion="Consider if tolerance is too tight for reliable testing.",
                    ))

    def _check_tolerance_issues(self, measurements: list[MeasurementResult]):
        """Check for potential tolerance mapping issues."""
        for m in measurements:
            if m.min_val is None or m.max_val is None:
                continue
            # Check: min > max (inverted range)
            if m.min_val > m.max_val:
                self.issues.append(Issue(
                    severity="ERROR",
                    category="tolerance",
                    test_name=m.test_name,
                    step_name=m.step_name,
                    message=f"Inverted range: min={m.min_val} > max={m.max_val}.",
                    suggestion="Check tolerance_mapping.json - lower/upper values may be swapped.",
                ))
            # Check: zero-width range that's not boolean
            if m.min_val == m.max_val and m.unit not in ("", "BULEAN"):
                if m.min_val not in (0, 1):
                    self.issues.append(Issue(
                        severity="WARNING",
                        category="tolerance",
                        test_name=m.test_name,
                        step_name=m.step_name,
                        message=f"Zero-width range: min=max={m.min_val} {m.unit}.",
                        suggestion="Exact match required - is this intentional? Usually tolerances have a range.",
                    ))

    def _compare_with_recipes(self, measurements: list[MeasurementResult]):
        """Compare report results with JSON test recipes."""
        tests_in_report = set()
        for m in measurements:
            num = extract_test_number(m.test_name)
            if num is not None:
                tests_in_report.add(num)

        for test_num in tests_in_report:
            recipe_file = TESTS_DIR / f"{test_num}.json"
            if not recipe_file.exists():
                self.issues.append(Issue(
                    severity="INFO",
                    category="recipe",
                    test_name=f"Test {test_num}",
                    step_name="",
                    message=f"No JSON recipe found at {recipe_file}.",
                    suggestion="Run parse_tests.py to generate the recipe.",
                ))
                continue

            with open(recipe_file, "r", encoding="utf-8") as f:
                recipe = json.load(f)

            # Count expected DMM_READ steps with tolerances
            expected_reads = 0
            for step in recipe.get("steps", []):
                if step.get("function") == "DMM_READ" and step.get("expected_result"):
                    expected_reads += 1

            # Count actual measurement results for this test
            test_name_prefix = str(test_num) + "_"
            actual_results = [m for m in measurements
                              if m.test_name.startswith(test_name_prefix) or
                              (test_num == 900 and m.test_name == "DEMO")]

            if expected_reads > 0 and len(actual_results) > 0:
                if abs(len(actual_results) - expected_reads) > expected_reads * 0.3:
                    self.issues.append(Issue(
                        severity="WARNING",
                        category="recipe_mismatch",
                        test_name=f"Test {test_num}",
                        step_name="",
                        message=f"Recipe has {expected_reads} DMM_READ steps with tolerances, but report shows {len(actual_results)} measurements.",
                        suggestion="Check if steps are being skipped, or if non-DMM_READ steps also produce output.",
                    ))


@dataclass
class LogEntry:
    """A single log line from MASHA log."""
    timestamp: str
    class_method: str       # e.g. "DmmFunctions.DMM_READ"
    level: str              # CALLED, ERROR, WARNING
    message: str
    line_num: int = 0


@dataclass
class LogSession:
    """A group of log entries between test runs."""
    start_time: str
    end_time: str
    entries: list = field(default_factory=list)


class MashaLogParser:
    """Parses MASHA_*.log files into structured data."""

    # Log line pattern: timestamp | Class.Method | LEVEL | message
    LINE_RE = re.compile(
        r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\.\d+)\s*\|\s*"
        r"(\S+)\s*\|\s*(\w+)\s*\|\s*(.*)"
    )

    def __init__(self, log_path: str):
        self.log_path = log_path
        self.entries: list[LogEntry] = []
        self.errors: list[LogEntry] = []
        self.warnings: list[LogEntry] = []
        self.functions_called: dict[str, int] = {}   # function -> call count
        self.unique_errors: dict[str, int] = {}       # error msg -> count
        self.unique_warnings: dict[str, int] = {}     # warning msg -> count
        self.timeline: list[LogEntry] = []            # all entries in order
        self.ao_issues: list[LogEntry] = []           # AO-specific errors
        self.dmm_values: list[tuple[str, str, float]] = []  # (timestamp, mode, value)
        self.timing_gaps: list[tuple[str, str, float]] = []  # (from_ts, to_ts, gap_seconds)

    def parse(self):
        """Parse the log file."""
        with open(self.log_path, "r", encoding="utf-8", errors="replace") as f:
            lines = f.readlines()

        prev_timestamp = None
        for i, line in enumerate(lines):
            m = self.LINE_RE.match(line.strip())
            if not m:
                continue

            entry = LogEntry(
                timestamp=m.group(1),
                class_method=m.group(2),
                level=m.group(3),
                message=m.group(4).strip(),
                line_num=i + 1,
            )
            self.entries.append(entry)
            self.timeline.append(entry)

            # Count function calls
            self.functions_called[entry.class_method] = \
                self.functions_called.get(entry.class_method, 0) + 1

            # Classify
            if "ERROR" in entry.message:
                self.errors.append(entry)
                # Normalize error message (strip timestamp-specific parts)
                err_key = re.sub(r"result=[\d.E+]+", "result=...", entry.message)
                self.unique_errors[err_key] = self.unique_errors.get(err_key, 0) + 1

            if "WARNING" in entry.message:
                self.warnings.append(entry)
                warn_key = re.sub(r"pin\d?=[A-Z]-J\d+/\d+\w*", "pin=...", entry.message)
                self.unique_warnings[warn_key] = self.unique_warnings.get(warn_key, 0) + 1

            # Track AO errors
            if "AnalogOutput" in entry.class_method and "ERROR" in entry.message:
                self.ao_issues.append(entry)

            # Track DMM readings
            dmm_match = re.search(r"mode=(\S+), result=([\d.E+\-]+)", entry.message)
            if dmm_match:
                try:
                    val = float(dmm_match.group(2))
                    self.dmm_values.append((entry.timestamp, dmm_match.group(1), val))
                except ValueError:
                    pass

            # Track timing gaps (> 60 seconds between calls)
            if prev_timestamp:
                try:
                    from datetime import datetime
                    fmt = "%Y-%m-%d %H:%M:%S.%f"
                    t1 = datetime.strptime(prev_timestamp[:26], fmt)
                    t2 = datetime.strptime(entry.timestamp[:26], fmt)
                    gap = (t2 - t1).total_seconds()
                    if gap > 60:
                        self.timing_gaps.append((prev_timestamp, entry.timestamp, gap))
                except (ValueError, IndexError):
                    pass

            prev_timestamp = entry.timestamp

    def get_issues(self) -> list[Issue]:
        """Convert log findings into Issue objects."""
        issues = []

        # Unique errors
        for err_msg, count in sorted(self.unique_errors.items(), key=lambda x: -x[1]):
            # Extract function name from error entries
            func = ""
            for e in self.errors:
                normalized = re.sub(r"result=[\d.E+]+", "result=...", e.message)
                if normalized == err_msg:
                    func = e.class_method
                    break

            severity = "ERROR"
            suggestion = ""

            if "Config.ini" in err_msg:
                m_dev = re.search(r"Device '(.+?)'", err_msg)
                dev = m_dev.group(1) if m_dev else "?"
                suggestion = f"Add '{dev}' to Config.ini. Occurred {count}x in log."
            elif "GPIB Not Found" in err_msg:
                suggestion = f"DMM GPIB communication failure ({count}x). Check cable/address/driver."
            elif "resource is reserved" in err_msg:
                suggestion = f"DAQmx channel conflict ({count}x). Previous task not properly disposed. Check DCON_AO_DC cleanup."
            elif "Unknown AO channel" in err_msg:
                m_ch = re.search(r"channel '(.+?)'", err_msg)
                ch = m_ch.group(1) if m_ch else "?"
                suggestion = f"Add '{ch}' to Config.ini [AO_CHANNELS]. ({count}x)"
            elif "Cannot parse DMM" in err_msg:
                suggestion = f"DMM returned non-numeric response ({count}x). Hardware communication issue."

            issues.append(Issue(
                severity=severity,
                category="log_error",
                test_name="LOG",
                step_name=func,
                message=f"[{count}x] {err_msg[:200]}",
                suggestion=suggestion,
            ))

        # AO resource conflicts
        if self.ao_issues:
            ao_resource = [e for e in self.ao_issues if "resource is reserved" in e.message]
            if ao_resource:
                issues.append(Issue(
                    severity="ERROR",
                    category="log_ao",
                    test_name="LOG",
                    step_name="AnalogOutputFunctions",
                    message=f"DAQmx 'resource is reserved' error occurred {len(ao_resource)}x. Stale AO tasks not cleaned up.",
                    suggestion="Check HardwareManager.StopAoChannel / DCON_AO_DC is called before re-opening the same channel. May need task disposal on error.",
                ))

        # Matrix warnings summary
        if self.warnings:
            mat_warns = [w for w in self.warnings if "Matrix failed" in w.message]
            if mat_warns:
                # Extract unique pin pairs
                pin_pairs = set()
                for w in mat_warns:
                    m_pins = re.search(r"pin1=(\S+), pin2=(\S+)", w.message)
                    if m_pins:
                        pin_pairs.add((m_pins.group(1), m_pins.group(2)))

                issues.append(Issue(
                    severity="WARNING",
                    category="log_matrix",
                    test_name="LOG",
                    step_name="MatrixFunctions",
                    message=f"Matrix connect/disconnect failed {len(mat_warns)}x across {len(pin_pairs)} unique pin pairs.",
                    suggestion="These pins may be missing from Config.ini [MATRIX_PINS] or the relay card is not responding.",
                ))

        # Timing gaps
        for from_ts, to_ts, gap in self.timing_gaps:
            if gap > 300:  # > 5 minutes
                issues.append(Issue(
                    severity="INFO",
                    category="log_timing",
                    test_name="LOG",
                    step_name="",
                    message=f"Gap of {gap/60:.1f} minutes between {from_ts[:19]} and {to_ts[:19]}.",
                    suggestion="Long pause between operations - may indicate manual intervention or OTM timeout.",
                ))

        return issues


def format_log_report(log_parser: MashaLogParser) -> str:
    """Format log analysis results."""
    out = []
    out.append("")
    out.append("=" * 70)
    out.append("MASHA Log Analysis")
    out.append("=" * 70)
    out.append(f"Log:    {os.path.basename(log_parser.log_path)}")
    out.append(f"Lines:  {len(log_parser.entries)}")
    if log_parser.entries:
        out.append(f"Period: {log_parser.entries[0].timestamp[:19]} -> {log_parser.entries[-1].timestamp[:19]}")
    out.append(f"Errors: {len(log_parser.errors)} | Warnings: {len(log_parser.warnings)}")
    out.append("")

    # Function call summary
    out.append("--- Functions Called ---")
    for func, count in sorted(log_parser.functions_called.items(), key=lambda x: -x[1])[:20]:
        out.append(f"  {count:4d}x  {func}")
    out.append("")

    # Unique errors
    if log_parser.unique_errors:
        out.append(f"--- Unique Errors ({len(log_parser.unique_errors)}) ---")
        for err, count in sorted(log_parser.unique_errors.items(), key=lambda x: -x[1]):
            out.append(f"  [{count:3d}x] {err[:150]}")
        out.append("")

    # Matrix warning summary
    mat_warns = [w for w in log_parser.warnings if "Matrix failed" in w.message]
    if mat_warns:
        pin_pairs = set()
        for w in mat_warns:
            m_pins = re.search(r"pin1=(\S+), pin2=(\S+)", w.message)
            if m_pins:
                pin_pairs.add(f"{m_pins.group(1)} <-> {m_pins.group(2)}")
        out.append(f"--- Matrix Failures ({len(mat_warns)} total, {len(pin_pairs)} unique pairs) ---")
        for pp in sorted(pin_pairs):
            out.append(f"  {pp}")
        out.append("")

    # Timing gaps
    if log_parser.timing_gaps:
        out.append(f"--- Timing Gaps (>{1}min) ---")
        for from_ts, to_ts, gap in log_parser.timing_gaps:
            out.append(f"  {from_ts[:19]} -> {to_ts[:19]}  ({gap/60:.1f} min)")
        out.append("")

    # DMM readings summary
    if log_parser.dmm_values:
        overflow_count = sum(1 for _, _, v in log_parser.dmm_values if v > OVERFLOW_THRESHOLD)
        zero_count = sum(1 for _, _, v in log_parser.dmm_values if abs(v) < 0.001)
        valid_count = len(log_parser.dmm_values) - overflow_count
        out.append(f"--- DMM Readings: {len(log_parser.dmm_values)} total | {valid_count} valid | {overflow_count} overflow | {zero_count} near-zero ---")
        out.append("")

    return "\n".join(out)


def format_report(parser: OtmReportParser, analyzer: ReportAnalyzer, verbose: bool = False) -> str:
    """Format analysis results for display."""
    out = []
    out.append("=" * 70)
    out.append("OTM Report Analysis")
    out.append("=" * 70)
    out.append(f"Report: {os.path.basename(parser.pdf_path)}")
    out.append(f"Date:   {parser.report_date}")
    out.append(f"OTM:    {parser.otm_version}")
    out.append("")

    # Test Summary
    out.append("--- Tests Summary ---")
    for ts in parser.test_summaries:
        icon = {"Passed": "[OK]", "Failed": "[FAIL]", "Error": "[ERR]"}.get(ts.status, "[??]")
        out.append(f"  {icon} {ts.name}")
    out.append("")

    passed = sum(1 for t in parser.test_summaries if t.status == "Passed")
    failed = sum(1 for t in parser.test_summaries if t.status == "Failed")
    errors = sum(1 for t in parser.test_summaries if t.status == "Error")
    out.append(f"  Total: {len(parser.test_summaries)} | Passed: {passed} | Failed: {failed} | Errors: {errors}")
    out.append("")

    # Measurement stats
    total_meas = len(parser.measurements)
    passed_meas = sum(1 for m in parser.measurements if m.status == "Passed")
    failed_meas = sum(1 for m in parser.measurements if m.status == "Failed")
    overflow_meas = sum(1 for m in parser.measurements if m.result and m.result > OVERFLOW_THRESHOLD)
    out.append(f"--- Measurements: {total_meas} total | {passed_meas} passed | {failed_meas} failed | {overflow_meas} overflow ---")
    out.append("")

    # Issues
    if not analyzer.issues:
        out.append("No issues found.")
    else:
        error_count = sum(1 for i in analyzer.issues if i.severity == "ERROR")
        warn_count = sum(1 for i in analyzer.issues if i.severity == "WARNING")
        info_count = sum(1 for i in analyzer.issues if i.severity == "INFO")
        out.append(f"--- Issues Found: {len(analyzer.issues)} ({error_count} errors, {warn_count} warnings, {info_count} info) ---")
        out.append("")

        current_test = ""
        for issue in analyzer.issues:
            if issue.test_name != current_test:
                current_test = issue.test_name
                out.append(f"  [{current_test}]")

            prefix = {"ERROR": "  !! ", "WARNING": "  !  ", "INFO": "     "}.get(issue.severity, "     ")
            out.append(f"{prefix}[{issue.category}] {issue.message}")
            if issue.suggestion:
                out.append(f"       -> {issue.suggestion}")

        out.append("")

    # Verbose: show all measurements
    if verbose:
        out.append("--- All Measurements ---")
        current_test = ""
        for m in parser.measurements:
            if m.test_name != current_test:
                current_test = m.test_name
                out.append(f"\n  [{current_test}]")
            status_mark = {"Passed": "OK", "Failed": "FAIL", "Error": "ERR"}.get(m.status, "??")
            result_str = f"{m.result}" if m.result is not None else "N/A"
            if m.result and m.result > OVERFLOW_THRESHOLD:
                result_str = "OVERFLOW"
            range_str = f"[{m.min_raw} .. {m.max_raw}]"
            out.append(f"    [{status_mark:4s}] {m.step_name:30s} = {result_str:>12s}  {range_str}  {m.unit}")

    return "\n".join(out)


def format_json(parser: OtmReportParser, analyzer: ReportAnalyzer) -> str:
    """Format results as JSON."""
    data = {
        "report": os.path.basename(parser.pdf_path),
        "date": parser.report_date,
        "otm_version": parser.otm_version,
        "summary": {
            "tests": [{"name": t.name, "status": t.status, "time": t.time} for t in parser.test_summaries],
            "total_tests": len(parser.test_summaries),
            "passed": sum(1 for t in parser.test_summaries if t.status == "Passed"),
            "failed": sum(1 for t in parser.test_summaries if t.status == "Failed"),
            "errors": sum(1 for t in parser.test_summaries if t.status == "Error"),
        },
        "measurements": {
            "total": len(parser.measurements),
            "passed": sum(1 for m in parser.measurements if m.status == "Passed"),
            "failed": sum(1 for m in parser.measurements if m.status == "Failed"),
            "overflow": sum(1 for m in parser.measurements if m.result and m.result > OVERFLOW_THRESHOLD),
        },
        "issues": [
            {
                "severity": i.severity,
                "category": i.category,
                "test": i.test_name,
                "step": i.step_name,
                "message": i.message,
                "suggestion": i.suggestion,
            }
            for i in analyzer.issues
        ],
        "errors": [
            {"test": e.test_name, "message": e.message, "page": e.page}
            for e in parser.errors
        ],
    }
    return json.dumps(data, indent=2, ensure_ascii=False)


def main():
    # Force UTF-8 output on Windows
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8", errors="replace")

    ap = argparse.ArgumentParser(description="Analyze OTM test report PDFs and MASHA logs")
    ap.add_argument("report", nargs="?", help="Path to OTM report PDF (optional if --log used)")
    ap.add_argument("--log", "-l", help="Path to MASHA log file (.log)")
    ap.add_argument("--json", action="store_true", help="Output as JSON")
    ap.add_argument("--verbose", "-v", action="store_true", help="Show all measurements")
    ap.add_argument("--compare", "-c", action="store_true", help="Compare with JSON test recipes")
    ap.add_argument("--test", "-t", help="Filter to specific test (name or number)")
    args = ap.parse_args()

    if not args.report and not args.log:
        print("ERROR: Provide a report PDF and/or --log <logfile>")
        sys.exit(1)

    # Parse PDF if provided
    parser = None
    analyzer = None
    if args.report:
        if not os.path.exists(args.report):
            print(f"ERROR: File not found: {args.report}")
            sys.exit(1)
        parser = OtmReportParser(args.report)
        parser.parse()
        analyzer = ReportAnalyzer(parser, compare_recipes=args.compare)
        analyzer.analyze(test_filter=args.test)

    # Parse log if provided
    log_parser = None
    if args.log:
        if not os.path.exists(args.log):
            print(f"ERROR: Log file not found: {args.log}")
            sys.exit(1)
        log_parser = MashaLogParser(args.log)
        log_parser.parse()
        # Merge log issues into analyzer
        if analyzer:
            analyzer.issues.extend(log_parser.get_issues())
        else:
            # Log-only mode: create a minimal analyzer for issues
            analyzer = type('Obj', (object,), {'issues': log_parser.get_issues()})()

    # Output
    if args.json:
        if parser:
            print(format_json(parser, analyzer))
    else:
        if parser:
            print(format_report(parser, analyzer, verbose=args.verbose))
        if log_parser:
            print(format_log_report(log_parser))


if __name__ == "__main__":
    main()
