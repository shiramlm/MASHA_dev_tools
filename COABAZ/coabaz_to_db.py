"""
COABAZ → OTM DB Insert Script
Reads step_plans/*.md and inserts into COAH_BAZ_TestsDefinitions.data

Usage:
    python COABAZ/coabaz_to_db.py 80          # insert seq 80
    python COABAZ/coabaz_to_db.py 80 81 82    # insert multiple
    python COABAZ/coabaz_to_db.py --all       # insert all step plans
    python COABAZ/coabaz_to_db.py 80 --force  # delete + re-insert
    python COABAZ/coabaz_to_db.py 80 --dry-run

Sequence number IS the OTM TestNumber.
"""
import sys
import re
import os
import csv
import json
import subprocess
import tempfile
from pathlib import Path

BASE     = Path(r"C:\Users\User\Documents\GitHub\MASHA")
DB_PATH  = Path(r"C:\Users\User\Documents\GitHub\nanoclaw\groups\masha\resources\COABAZ_DB\COAH_BAZ_TestsDefinitions.data")
DB_PASS  = "Y8&j3*Eq7!OsN#"
PLANS    = BASE / "COABAZ" / "step_plans"
TOL_F    = BASE / "COABAZ" / "coabaz_tolerance_mapping.json"
FN_F     = BASE / "COABAZ" / "coabaz_function_map.json"
PS32     = r"C:\Windows\SysWOW64\WindowsPowerShell\v1.0\powershell.exe"
SEQ_ID   = 3   # Atp_v0 sequence in COABAZ DB

TOL = json.load(open(TOL_F, encoding="utf-8"))
FN  = json.load(open(FN_F,  encoding="utf-8"))

# ── Load sequence names from CSV "Proposed English Name" column ──
def _load_seq_names():
    csv_file = BASE / "COABAZ" / "coabaz_sequences.csv"
    if not csv_file.exists():
        return {}
    names = {}
    with open(csv_file, encoding="utf-8-sig") as f:
        for row in csv.DictReader(f):
            try:
                seq  = int(row["Seq"].strip())
                name = row.get("Proposed English Name", "").strip().strip('"')
                if name:
                    names[seq] = name
            except (ValueError, KeyError):
                pass
    return names

SEQ_NAMES = _load_seq_names()

# Build reverse lookup: OTM fn name → entry (step plans use OTM names, map keys are TXT names)
_FN_BY_OTM = {}
for _entry in FN.values():
    _otm = _entry.get("fn", "")
    if _otm:
        _FN_BY_OTM[_otm] = _entry
        _FN_BY_OTM[_otm.upper()] = _entry
        _FN_BY_OTM[_otm.lower()] = _entry

# ── DMM mode normalization (COABAZ TXT → MASHA_Wrapper expected) ──
MODE_MAP  = {"R-2-WIRE": "R-2-WIRES", "R-4-WIRE": "R-4-WIRES"}
RANGE_MAP = {}   # COABAZ uses "AUTO" as-is; YAHAB used "AUTO-DMM"

# ── OTM class/dll lookup ──
def get_class_dll(fn_name):
    entry = (FN.get(fn_name)
             or FN.get(fn_name.lower())
             or _FN_BY_OTM.get(fn_name)
             or _FN_BY_OTM.get(fn_name.upper())
             or {})
    otm_fn  = entry.get("fn", fn_name)
    cls     = entry.get("class", "MASHA_Wrapper.SystemFunctions")
    dll     = entry.get("dll", "/MASHA/MASHA_Wrapper.dll").replace("/", "\\")
    return otm_fn, cls, dll

# ── PowerShell helper ──
def ps_str(v):
    # Strip non-printable and non-ASCII characters before embedding in PS single-quoted string
    s = re.sub(r'[^\x20-\x7E]', '', str(v))
    return "'" + s.replace("'", "''") + "'"

def ps_null():
    return "[DBNull]::Value"

def ps_val(v, typ):
    if v is None or v == "" or v == "NULL":
        if typ in ("Double", "Int32", "Int16", "Byte"):
            return ps_null()
        if typ == "NULL":
            return ps_null()
        return ps_str("")
    if typ == "Double":
        return f"[double]{v}"
    if typ == "Int32":
        return f"[int]{v}"
    if typ == "Int16":
        return f"[int16]{v}"
    if typ == "Byte":
        return f"[byte]{v}"
    return ps_str(str(v))

def add_param(name, val, typ="String"):
    return f"$cmd.Parameters.AddWithValue('@{name}', {ps_val(val, typ)}) | Out-Null"

# ── Parse step plan .md ──
def parse_plan(seq_num):
    path = PLANS / f"{seq_num:02d}.md"
    if not path.exists():
        print(f"  ERROR: {path} not found")
        return None, None, []

    text = path.read_text(encoding="utf-8")
    # Name: prefer TXT source name, fall back to step plan header
    name = SEQ_NAMES.get(seq_num, "")
    if not name:
        m = re.search(r'## COABAZ Sequence \d+ — (.*)', text)
        name = m.group(1).strip() if m else f"SEQ_{seq_num}"
    m2 = re.search(r'OTM TestNumber: (\d+)', text)
    otm_id = int(m2.group(1)) if m2 else seq_num

    steps = []
    for block in re.split(r'(?=### Step \d+:)', text):
        m = re.match(r'### Step (\d+): (\S+)', block)
        if not m:
            continue
        pos = int(m.group(1))
        fn  = m.group(2)

        remark = ""
        rm = re.search(r'DiagnosticRemark: (.+)', block)
        if rm:
            remark = rm.group(1).strip()

        inputs = []
        im = re.search(r'Inputs: (.+)', block)
        if im:
            for part in im.group(1).split(', '):
                if '=' in part:
                    k, v = part.split('=', 1)
                    inputs.append((k.strip(), v.strip()))

        outputs = []
        # TcResult outputs (paired TC_READ: Status + Value)
        tcr_exact = re.search(r'Output: <-- TcResult, \[X = (-?[\d.]+)\] unit_id=(\d+), precision=(\d+), display=(.+)', block)
        tcr_range = re.search(r'Output: <-- TcResult, \[(-?[\d.]+) <= X <= (-?[\d.]+)\] unit_id=(\d+), precision=(\d+), display=(.+)', block)
        tcr_nc    = re.search(r'Output: <-- TcResult, no criteria', block)
        # Parse String output (RD_DIGITAL: "HIGH"/"LOW"/hex criteria)
        sm = re.search(r'Output: <-- RetVal, String, \[([^\]]+)\]\s*display=(.+)', block)
        # Parse String output with no criteria
        sm_nc = re.search(r'Output: <-- RetVal, String, no criteria display=(.+)', block)
        # Parse Double exact [X = value]
        om_exact = re.search(r'Output: <-- RetVal, Double, \[X = (-?[\d.]+)\] unit_id=(\d+), precision=(\d+), display=(.+)', block)
        # Parse output line — upper-bound only format  [X <= max]
        om_upper = re.search(r'Output: <-- RetVal, Double, \[X <= (-?[\d.]+)\] unit_id=(\d+), precision=(\d+), display=(.+)', block)
        # Parse output line — range format
        om = re.search(r'Output: <-- RetVal, Double, \[(-?[\d.]+) <= X <= (-?[\d.]+)\] unit_id=(\d+), precision=(\d+), display=(.+)', block)
        if tcr_exact or tcr_range or tcr_nc:
            if tcr_exact:
                v = float(tcr_exact.group(1))
                val_out = {"mins": v, "maxs": v,
                           "unit_id": int(tcr_exact.group(2)),
                           "precision": int(tcr_exact.group(3)),
                           "display": tcr_exact.group(4).strip(),
                           "comp": 1, "record": 1}
            elif tcr_range:
                val_out = {"mins": float(tcr_range.group(1)),
                           "maxs": float(tcr_range.group(2)),
                           "unit_id": int(tcr_range.group(3)),
                           "precision": int(tcr_range.group(4)),
                           "display": tcr_range.group(5).strip(),
                           "comp": 1, "record": 1}
            else:
                val_out = {"mins": None, "maxs": None, "comp": 0,
                           "unit_id": 3, "precision": 0,
                           "display": remark or fn, "record": 1}
            outputs.append({
                "name": "<-- RetVal", "type": "TcResult", "is_ret": 1,
                "display": "Result",
                "record": 1, "compact": 1, "visible": 0, "comp": 0,
                "mins": None, "maxs": None, "unit_id": 0, "precision": 2,
                "tc_subrows": [val_out],
            })
        elif sm:
            outputs.append({
                "name": "<-- RetVal", "type": "String", "is_ret": 1,
                "record": 1, "compact": 1, "visible": 1,
                "comp": 1, "unit_id": 0, "precision": 2,
                "display": sm.group(2).strip(),
                "string_criteria": sm.group(1).strip(),
                "mins": None, "maxs": None,
            })
        elif sm_nc:
            outputs.append({
                "name": "<-- RetVal", "type": "String", "is_ret": 1,
                "record": 1, "compact": 1, "visible": 1,
                "comp": 0, "unit_id": 0, "precision": 2,
                "display": sm_nc.group(1).strip(),
                "mins": None, "maxs": None,
            })
        elif om_exact:
            v = float(om_exact.group(1))
            outputs.append({
                "name": "<-- RetVal", "type": "Double",
                "mins": v, "maxs": v,
                "unit_id": int(om_exact.group(2)),
                "precision": int(om_exact.group(3)),
                "display": om_exact.group(4).strip(),
                "comp": 1, "record": 1, "compact": 1, "visible": 1, "is_ret": 1,
            })
        elif om_upper:
            outputs.append({
                "name": "<-- RetVal",
                "type": "Double",
                "mins": None,                       # upper-bound only — no minimum
                "maxs": float(om_upper.group(1)),
                "unit_id": int(om_upper.group(2)),
                "precision": int(om_upper.group(3)),
                "display": om_upper.group(4).strip(),
                "comp": 1, "record": 1, "compact": 1, "visible": 1, "is_ret": 1,
            })
        elif om:
            outputs.append({
                "name": "<-- RetVal",
                "type": "Double",
                "mins": float(om.group(1)),
                "maxs": float(om.group(2)),
                "unit_id": int(om.group(3)),
                "precision": int(om.group(4)),
                "display": om.group(5).strip(),
                "comp": 1, "record": 1, "compact": 1, "visible": 1, "is_ret": 1,
            })
        elif re.search(r'Output: <-- CeuResult', block):
            # TSTCEU_COM — 3-row CeuResult pattern (same as YahabResult)
            cm = re.search(r'Output: <-- CeuResult,\s*(.*)', block)
            spec = cm.group(1).strip() if cm else ""
            # Static bounds form:  [-0.178 <= X <= -0.148]
            sb = re.match(r'\[(-?[\d.]+)\s*<=\s*X\s*<=\s*(-?[\d.]+)\]', spec)
            if sb:
                lo, hi = float(sb.group(1)), float(sb.group(2))
                from decimal import Decimal
                def _prec(v):
                    s = f"{abs(v):.10f}".rstrip('0')
                    return len(s.split('.')[1]) if '.' in s else 0
                prec = max(_prec(lo), _prec(hi), 2)
                val_out = {
                    "mins": lo, "maxs": hi,
                    "comp": 1, "unit_id": 1, "precision": prec,
                    "display": remark or fn,
                    "record": 1, "compact": 1, "visible": 1,
                }
            elif spec.startswith("tol="):
                tol_name = spec[4:].strip()
                tol = TOL.get(tol_name, {})
                if tol.get("type") == "range":
                    prec = max(tol.get("precision", 2), 2)
                    val_out = {
                        "mins": tol["lower"], "maxs": tol["upper"],
                        "comp": 1, "unit_id": tol.get("unit_id", 0),
                        "precision": prec, "display": tol_name or remark or fn,
                        "record": 1, "compact": 1, "visible": 1,
                    }
                else:
                    val_out = {
                        "mins": None, "maxs": None, "comp": 0,
                        "unit_id": 0, "precision": 2, "display": tol_name or remark or fn,
                        "record": 0, "compact": 0, "visible": 0,
                    }
            else:
                val_out = {
                    "mins": None, "maxs": None, "comp": 0,
                    "unit_id": 0, "precision": 2, "display": remark or fn,
                    "record": 0, "compact": 0, "visible": 0,
                }
            outputs.append({
                "name": "<-- RetVal", "type": "CeuResult", "is_ret": 1,
                "display": "Result",
                "record": 0, "compact": 0, "visible": 0, "comp": 0,
                "mins": None, "maxs": None, "unit_id": 0, "precision": 2,
                "ceu_subrows": [val_out],
            })
        elif "no criteria" in block and "Output:" in block:
            outputs.append({
                "name": "<-- RetVal", "type": "Double",
                "mins": None, "maxs": None, "comp": 0,
                "unit_id": 0, "precision": 2,
                "display": remark or fn,
                "record": 1, "compact": 1, "visible": 1, "is_ret": 1,
            })

        steps.append({"pos": pos, "fn": fn, "remark": remark, "inputs": inputs, "outputs": outputs})

    return name, otm_id, steps

_OUT_INSERT = (
    "INSERT INTO StepVariablesOut "
    "(StepId, Name, DisplayName, VarTypeName, IsReturnValue, "
    "VarMins, VarMaxs, VarComparisonTypes, VarPrecision, VarUnit, "
    "Record, CompactReport, VarVisible, StatusReport, "
    "MinPhrase, MaxPhrase, MinPhraseCompilationFileName, MaxPhraseCompilationFileName, "
    "VarMinsCriteriaVars, VarMaxsCriteriaVars, RecordOnFailure, ArgOutVarId, "
    "LoopCondition, VarDescription, VariableBase, UpdateDate) "
    "VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,0,0,0,0,0,?,10,Now())"
)

def _insert_out_row(lines, pos, out, *, mins_str=None, maxs_str=None):
    """Append PS lines to insert one StepVariablesOut row."""
    prec = out.get("precision", 2)
    if mins_str is not None:
        mins_ps = ps_str(mins_str)
        maxs_ps = ps_str(maxs_str or "")
    else:
        mins_num = f"{out['mins']:.{prec}f}" if out.get("mins") is not None and out.get("comp") else ""
        maxs_num = f"{out['maxs']:.{prec}f}" if out.get("maxs") is not None and out.get("comp") else ""
        mins_ps = f"[double]{mins_num}" if mins_num else "[DBNull]::Value"
        maxs_ps = f"[double]{maxs_num}" if maxs_num else "[DBNull]::Value"
    lines += [
        f"  $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
        f"  $cmd.CommandText = '{_OUT_INSERT}'",
        f"  $cmd.Parameters.AddWithValue('@sid',  [int]$stepId_{pos}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@n',    {ps_str(out['name'])}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@dn',   {ps_str(out.get('display', out['name']))}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@typ',  {ps_str(out['type'])}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@iret', [int]{out.get('is_ret', 1)}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@mins', {mins_ps}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@maxs', {maxs_ps}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@comp', [int]{out.get('comp', 0)}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@prec', [int]{prec}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@unit', [int]{out.get('unit_id', 0)}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@rec',  [int]{out.get('record', 1)}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@cmp',  [int]{out.get('compact', 1)}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@vis',  [int]{out.get('visible', 1)}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@sr',   [int]0) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@mnp',  'NA') | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@mxp',  'NA') | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@mnpc', 'NA') | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@mxpc', 'NA') | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@vd',   ' ') | Out-Null",
        f"  $cmd.ExecuteNonQuery() | Out-Null",
    ]

def _insert_ceu_result_rows(lines, pos, out):
    """Insert 3 StepVariablesOut rows for CeuResult — same pattern as YahabResult."""
    val_out = out["ceu_subrows"][0]
    # Row 0: CeuResult class object (hidden, IsReturnValue=1, record=1 compact=1)
    _insert_out_row(lines, pos, {
        "name": "<-- RetVal", "display": "Result", "type": "CeuResult",
        "is_ret": 1, "comp": 0, "record": 1, "compact": 1, "visible": 0,
        "mins": None, "maxs": None, "unit_id": 0, "precision": 2,
    })
    # Row 1: Status string — always "OK" == "OK"
    _insert_out_row(lines, pos, {
        "name": "<-- RetVal/Status", "display": "Status", "type": "String",
        "is_ret": 0, "comp": 1, "record": 1, "compact": 1, "visible": 1,
        "mins": None, "maxs": None, "unit_id": 0, "precision": 2,
    }, mins_str="OK", maxs_str="OK")
    # Row 2: Value double — caption always "Value", compact/visible always on
    _insert_out_row(lines, pos, {
        "name": "<-- RetVal/Value", "display": "Value",
        "type": "Double", "is_ret": 0,
        "comp":    val_out.get("comp", 0),
        "record":  1,
        "compact": 1,
        "visible": 1,
        "mins":    val_out.get("mins"),
        "maxs":    val_out.get("maxs"),
        "unit_id": val_out.get("unit_id", 0),
        "precision": val_out.get("precision", 2),
    })


def _insert_tc_result_rows(lines, pos, out):
    """Insert 3 StepVariablesOut rows for TC_READ — reuses CeuResult type (OTM already knows it)."""
    val_out = out["tc_subrows"][0]
    # Row 0: CeuResult class object (hidden) — same type as TSTCEU_COM so OTM recognises it
    _insert_out_row(lines, pos, {
        "name": "<-- RetVal", "display": "Result", "type": "CeuResult",
        "is_ret": 1, "comp": 0, "record": 1, "compact": 1, "visible": 0,
        "mins": None, "maxs": None, "unit_id": 0, "precision": 2,
    })
    # Row 1: Status — always "OK"
    _insert_out_row(lines, pos, {
        "name": "<-- RetVal/Status", "display": "Status", "type": "String",
        "is_ret": 0, "comp": 1, "record": 1, "compact": 1, "visible": 1,
        "mins": None, "maxs": None, "unit_id": 0, "precision": 2,
    }, mins_str="OK", maxs_str="OK")
    # Row 2: Value — the actual measurement
    _insert_out_row(lines, pos, {
        "name": "<-- RetVal/Value", "display": "Value",
        "type": "Double", "is_ret": 0,
        "comp":    val_out.get("comp", 0),
        "record":  1,
        "compact": 1,
        "visible": 1,
        "mins":    val_out.get("mins"),
        "maxs":    val_out.get("maxs"),
        "unit_id": val_out.get("unit_id", 3),
        "precision": val_out.get("precision", 0),
    })


# ── Generate PowerShell script ──
def generate_ps(seq_num, name, otm_id, steps, force=False):
    lines = []
    lines += [
        f"$ErrorActionPreference = 'Stop'",
        f"$conn = New-Object System.Data.OleDb.OleDbConnection",
        f"$conn.ConnectionString = 'Provider=Microsoft.Jet.OLEDB.4.0;Data Source={DB_PATH};Jet OLEDB:Database Password={DB_PASS}'",
        f"$conn.Open()",
        f"$trans = $conn.BeginTransaction()",
        f"try {{",
        f"",
    ]

    display = f"{seq_num:02d}_{name}" if name else f"{seq_num:02d}"

    if force:
        lines += [
            f"  # --- Delete existing test {seq_num} ---",
            f"  $cmd = $conn.CreateCommand()",
            f"  $cmd.Transaction = $trans",
            f"  $cmd.CommandText = 'SELECT TestListId FROM TestList WHERE TestNumber = ?'",
            f"  $cmd.Parameters.AddWithValue('@p1', [int]{seq_num}) | Out-Null",
            f"  $rdr = $cmd.ExecuteReader()",
            f"  $delId = -1",
            f"  if ($rdr.Read()) {{ $delId = [int]$rdr['TestListId'] }}",
            f"  $rdr.Close()",
            f"  if ($delId -gt 0) {{",
            f"    $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
            f"    $cmd.CommandText = 'SELECT TestStepsId FROM TestSteps WHERE TestId = ?'",
            f"    $cmd.Parameters.AddWithValue('@p1', [int]$delId) | Out-Null",
            f"    $rdr = $cmd.ExecuteReader()",
            f"    $stepIds = @()",
            f"    while($rdr.Read()) {{ $stepIds += [int]$rdr['TestStepsId'] }}",
            f"    $rdr.Close()",
            f"    foreach ($sid in $stepIds) {{",
            f"      $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
            f"      $cmd.CommandText = 'DELETE FROM StepVariablesIn WHERE StepId = ?'",
            f"      $cmd.Parameters.AddWithValue('@p1',$sid) | Out-Null; $cmd.ExecuteNonQuery() | Out-Null",
            f"      $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
            f"      $cmd.CommandText = 'DELETE FROM StepVariablesOut WHERE StepId = ?'",
            f"      $cmd.Parameters.AddWithValue('@p1',$sid) | Out-Null; $cmd.ExecuteNonQuery() | Out-Null",
            f"    }}",
            f"    $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
            f"    $cmd.CommandText = 'DELETE FROM TestSteps WHERE TestId = ?'",
            f"    $cmd.Parameters.AddWithValue('@p1',$delId) | Out-Null; $cmd.ExecuteNonQuery() | Out-Null",
            f"    $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
            f"    $cmd.CommandText = 'DELETE FROM SequenceTestsLink WHERE TestId = ?'",
            f"    $cmd.Parameters.AddWithValue('@p1',$delId) | Out-Null; $cmd.ExecuteNonQuery() | Out-Null",
            f"    $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
            f"    $cmd.CommandText = 'DELETE FROM LocalVars WHERE TestId = ?'",
            f"    $cmd.Parameters.AddWithValue('@p1',$delId) | Out-Null; $cmd.ExecuteNonQuery() | Out-Null",
            f"    $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
            f"    $cmd.CommandText = 'DELETE FROM TestList WHERE TestListId = ?'",
            f"    $cmd.Parameters.AddWithValue('@p1',$delId) | Out-Null; $cmd.ExecuteNonQuery() | Out-Null",
            f"    Write-Host 'Deleted existing test {seq_num}'",
            f"  }}",
            f"",
        ]

    # Insert TestList
    lines += [
        f"  # --- Insert TestList ---",
        f"  $cmd = $conn.CreateCommand()",
        f"  $cmd.Transaction = $trans",
        f"  $cmd.CommandText = 'INSERT INTO TestList (DisplayName, TestType, AbortOnFailure, UpdateDate, AssociateWithUUT, SubTest, ExcludeMechanismDisable, DisplayInToolbar, TestNumber, Remark) VALUES (?, 2, 0, Now(), 0, 0, 0, 0, ?, ?)'",
        f"  $cmd.Parameters.AddWithValue('@dn', {ps_str(display)}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@tn', [int]{seq_num}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@rm', '') | Out-Null",
        f"  $cmd.ExecuteNonQuery() | Out-Null",
        f"  $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
        f"  $cmd.CommandText = 'SELECT @@IDENTITY'",
        f"  $testId = [int]$cmd.ExecuteScalar()",
        f"  Write-Host 'Inserted TestList, TestId=' $testId",
        f"",
    ]

    # Insert SequenceTestsLink
    lines += [
        f"  # --- SequenceTestsLink ---",
        f"  $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
        f"  $cmd.CommandText = 'SELECT MAX(Pos) FROM SequenceTestsLink WHERE SequenceId={SEQ_ID}'",
        f"  $maxPos = $cmd.ExecuteScalar()",
        f"  if ($maxPos -eq [DBNull]::Value) {{ $maxPos = 0 }} else {{ $maxPos = [int]$maxPos + 1 }}",
        f"  $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
        f"  $cmd.CommandText = 'INSERT INTO SequenceTestsLink (SequenceId, TestId, Pos, TestDisplayName, UpdateDate) VALUES (?, ?, ?, ?, Now())'",
        f"  $cmd.Parameters.AddWithValue('@si', [int]{SEQ_ID}) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@ti', [int]$testId) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@pos', [int]$maxPos) | Out-Null",
        f"  $cmd.Parameters.AddWithValue('@dn', {ps_str(display)}) | Out-Null",
        f"  $cmd.ExecuteNonQuery() | Out-Null",
        f"",
    ]

    # Insert steps
    for step in steps:
        pos  = step["pos"]
        fn   = step["fn"]
        otm_fn, cls, dll = get_class_dll(fn)
        remark = step.get("remark", "")
        full_fn = _full_fn(otm_fn, step.get("inputs", []))

        lines += [
            f"  # --- Step {pos}: {otm_fn} ---",
            f"  $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
            f"  $cmd.CommandText = 'INSERT INTO TestSteps ("
            f"TestId, Pos, FunctionName, ClassName, DllPath, FullFunctionName, "
            f"StepName, DiagnosticRemark, ManualFailureAction, EnableExclude, "
            f"ConstructorInstantSavedInVariableType, ConstructorInstantSavedInVariableId, "
            f"ClassVariableType, ClassVariableId, StepPhase, Condition, "
            f"AddCaption2Report, StepType, StepActive, "
            f"SaveThreadIdInVarType, SaveThreadIdInVarId, "
            f"StepArchiveType, SubTestId, LogMode, ConsiderErrorAsDone, "
            f"RepeatStepUntilValueInCriteria, RepeatStepUntilValueInCriteriaTimeout, "
            f"RepeatStepUntilValueInCriteriaNumOfRepeatitions, RepeatStepUntilValueInCriteriaDelay, "
            f"StepNumber, FlowControlSteps, FailureMessage, HelpFileLink, "
            f"UpdateDate) VALUES ("
            f"?,?,?,?,?,?,?,?,63,1,6,0,6,0,Null,Null,?,0,1,0,0,"
            f"1,0,0,0,0,0,1,0.1,'''','''','''','''',Now())'",
            f"  $cmd.Parameters.AddWithValue('@tid', [int]$testId) | Out-Null",
            f"  $cmd.Parameters.AddWithValue('@pos', [int]{pos}) | Out-Null",
            f"  $cmd.Parameters.AddWithValue('@fn',  {ps_str(otm_fn)}) | Out-Null",
            f"  $cmd.Parameters.AddWithValue('@cls', {ps_str(cls)}) | Out-Null",
            f"  $cmd.Parameters.AddWithValue('@dll', {ps_str(dll)}) | Out-Null",
            f"  $cmd.Parameters.AddWithValue('@ffn', {ps_str(full_fn)}) | Out-Null",
            f"  $cmd.Parameters.AddWithValue('@sn',  {ps_str(_step_name(otm_fn, step))}) | Out-Null",
            f"  $cmd.Parameters.AddWithValue('@dr',  {ps_str(remark)}) | Out-Null",
            f"  $cmd.Parameters.AddWithValue('@cap', [int]{1 if otm_fn in ('DMM_READ', 'TSTCEU_COM', 'TC_READ') else 0}) | Out-Null",
            f"  $cmd.ExecuteNonQuery() | Out-Null",
            f"  $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
            f"  $cmd.CommandText = 'SELECT @@IDENTITY'",
            f"  $stepId_{pos} = [int]$cmd.ExecuteScalar()",
        ]

        # Insert inputs
        for name, val in step.get("inputs", []):
            val = _normalize_input(otm_fn, name, val)
            typ = _input_type(otm_fn, name)
            lines += [
                f"  $cmd = $conn.CreateCommand(); $cmd.Transaction = $trans",
                f"  $cmd.CommandText = 'INSERT INTO StepVariablesIn (StepId, Name, DisplayName, VarValue, VarTypeName, VarUnit, VarPrecision, UpdateDate) VALUES (?,?,?,?,?,0,0,Now())'",
                f"  $cmd.Parameters.AddWithValue('@sid', [int]$stepId_{pos}) | Out-Null",
                f"  $cmd.Parameters.AddWithValue('@n',   {ps_str(name)}) | Out-Null",
                f"  $cmd.Parameters.AddWithValue('@dn',  {ps_str(name)}) | Out-Null",
                f"  $cmd.Parameters.AddWithValue('@v',   {ps_str(val)}) | Out-Null",
                f"  $cmd.Parameters.AddWithValue('@t',   {ps_str(typ)}) | Out-Null",
                f"  $cmd.ExecuteNonQuery() | Out-Null",
            ]

        # Insert outputs
        for out in step.get("outputs", []):
            if out.get("type") == "TcResult":
                _insert_tc_result_rows(lines, pos, out)
            elif out.get("type") == "CeuResult":
                _insert_ceu_result_rows(lines, pos, out)
            elif out.get("type") == "String" and out.get("string_criteria"):
                crit = out["string_criteria"]
                _insert_out_row(lines, pos, out, mins_str=crit, maxs_str=crit)
            else:
                _insert_out_row(lines, pos, out)

        lines.append("")

    lines += [
        f"  $trans.Commit()",
        f"  Write-Host 'SUCCESS: Seq {seq_num} inserted ({len(steps)} steps)'",
        f"}} catch {{",
        f"  $trans.Rollback()",
        f"  Write-Host 'ERROR:' $_.Exception.Message",
        f"  exit 1",
        f"}} finally {{",
        f"  $conn.Close()",
        f"}}",
    ]
    return "\n".join(lines)


def _full_fn(fn, inputs=None):
    """Map OTM function name to FullFunctionName signature."""
    SIGS = {
        "CON_MAT":    "CON_MAT(System.String, System.String, System.String)",
        "DISCON_MAT": "DISCON_MAT(System.String, System.String, System.String)",
        "CON":        "CON(System.String)",
        "DISCON":     "DISCON(System.String)",
        "DMM_SETUP":  "DMM_SETUP(System.String, System.String, System.String)",
        "DMM_READ":   "DMM_READ()",
        "idr":        "idr(System.String, System.String, System.String, System.String)",
        "IdrClrFlg":  "IdrClrFlg(System.String, System.String, System.String, System.String)",
        "RESET":      "RESET(Int32)",
        "RESET_COMM": "RESET_COMM()",
        "PS_V_SET":    "PS_V_SET(System.String)",
        "TSTCEU_COM":  "TSTCEU_COM(System.String, System.String, System.String, System.String)",
        "AO_VDC_SET":  "AO_VDC_SET(System.String, System.String)",
        "WR_DIGITAL":  "WR_DIGITAL(System.String, System.String, System.String)",
        "RD_DIGITAL":  "RD_DIGITAL(System.String, System.String)",
        "TC_READ":     "TC_READ()",
        "TC_SETUP":    "TC_SETUP(System.String, System.String, System.String, System.String)",
        "CON_RO":      "CON_RO(System.String, System.String)",
        "DISCON_RO":   "DISCON_RO(System.String, System.String)",
    }
    # Overloaded functions: select signature by actual input count
    n = len(inputs) if inputs else 0
    if fn == "BODE_GAL":
        params = ", ".join(["System.String"] * max(n, 2))
        return f"BODE_GAL({params})"
    if fn == "SERVO_CAL":
        params = ", ".join(["System.String"] * max(n, 3))
        return f"SERVO_CAL({params})"
    return SIGS.get(fn, f"{fn}()")


def _step_name(fn, step):
    inputs = dict(step.get("inputs", []))
    remark = step.get("remark", "")

    def _r(fallback=""):
        return remark if remark else fallback

    if fn == "idr":
        return f"Init: {_r(inputs.get('label', 'IDR'))}"
    if fn == "IdrClrFlg":
        return f"IDR Clear: {_r(inputs.get('label', 'Flags'))}"
    if fn == "CON_MAT":
        return f"Matrix ON: {inputs.get('pin1','')} to {inputs.get('pin2','')}"
    if fn == "DISCON_MAT":
        return f"Matrix OFF: {inputs.get('pin1','')} to {inputs.get('pin2','')}"
    if fn == "DMM_SETUP":
        return f"DMM Setup: {inputs.get('mode', 'VDC')}"
    if fn == "DMM_READ":
        return f"DMM Read: {_r()}"
    if fn == "WR_DIGITAL":
        pin = inputs.get("pin", "")
        val = inputs.get("value", "")
        state = "ON" if val == "1" else ("OFF" if val == "0" else val)
        return f"Digital Write: {pin} {state}"
    if fn == "RD_DIGITAL":
        return f"Digital Read: {_r(inputs.get('pin', ''))}"
    if fn == "CON":
        return f"Connect: {inputs.get('device', '')}"
    if fn == "DISCON":
        return f"Disconnect: {inputs.get('device', '')}"
    if fn == "RESET":
        return "Reset"
    if fn == "RESET_COMM":
        return "Reset Comm"
    if fn == "Wait":
        return f"Wait: {inputs.get('duration','')} {inputs.get('unit','SEC')}"
    if fn == "PS_V_SET":
        return f"PS Set: {inputs.get('voltage','')}V"
    if fn == "PS_I_SET":
        return f"PS Set I: {inputs.get('current','')}A"
    if fn == "PS_READ":
        return f"PS Read: {_r()}"
    if fn == "CON_PS_HP":
        return f"Connect PS HP: {inputs.get('voltage','')}V"
    if fn == "CON_AO_DC":
        return f"Connect AO DC: {inputs.get('channel','')}"
    if fn == "DCON_AO_DC":
        return f"Disconnect AO DC: {inputs.get('channel','')}"
    if fn == "AO_VDC_SET":
        pin = inputs.get("pin", "")
        v   = inputs.get("voltage", "")
        return f"AO Set: {pin} = {v}V" if v else f"AO Set: {pin}"
    if fn == "AO_CAL_DC":
        return f"AO Cal DC: {inputs.get('pin','')}"
    if fn == "TC_SETUP":
        return f"TC Setup: {inputs.get('mode','')}"
    if fn == "TC_READ":
        return f"TC Read: {_r()}"
    if fn == "BODE_GAL":
        return f"Bode Gal: {_r(inputs.get('channel',''))}"
    if fn == "INIT_GAL":
        return f"Init Gal: {_r()}"
    if fn == "SPEC_INIT":
        return f"Spec Init: {inputs.get('param1','')}"
    if fn == "INIT_SLOOP":
        return "Init S-Loop"
    if fn == "SERVO_MUX":
        return f"Servo Mux: {inputs.get('mux1','')}"
    if fn == "SERVO_GAIN":
        return f"Servo Gain: {inputs.get('channel','')}"
    if fn == "SERVO_CAL":
        return f"Servo Cal: {inputs.get('channel','')}"
    if fn == "CMP_RD_MSK":
        return f"Read Mask: {_r()}"
    if fn == "CON_VREF":
        return f"Connect Vref: {inputs.get('resolver','')}"
    if fn == "DISCON_RSL":
        return "Disconnect Resolver"
    if fn == "CON_RO":
        return f"Connect RO: {inputs.get('sim_channel','')}"
    if fn == "MEAS_UNTIL":
        return f"Meas Until: {inputs.get('condition','')}"
    if fn == "TSTCEU_COM":
        op   = inputs.get("op", "")
        addr = inputs.get("addr", "")
        base = f"CEU {op} ${addr}" if addr else f"CEU {op}"
        return f"{base}: {remark}" if remark else base
    if fn == "RS422_TXD":
        return f"RS422 TX: {inputs.get('command','')}"
    if fn == "ATP_SCR":
        return f"ATP Screen: {inputs.get('screen','')}"
    if fn == "CON_DO_10":
        return f"Connect DO10: {inputs.get('param1','')}"
    desc = _r()
    return f"{fn}: {desc}" if desc else fn


def _normalize_input(fn, param, val):
    """Normalize parameter values to match MASHA_Wrapper expectations."""
    if fn == "DMM_SETUP":
        if param == "mode":
            return MODE_MAP.get(val, val)
        if param == "range":
            return RANGE_MAP.get(val, val)
    return val


def _input_type(fn, param):
    """Return OTM VarTypeName for input parameter."""
    if fn == "RESET" and param == "param1":
        return "Int32"
    return "String"


# ── Main ──
def main():
    args = sys.argv[1:]
    force   = "--force"   in args
    dry_run = "--dry-run" in args
    all_    = "--all"     in args
    args = [a for a in args if not a.startswith("--")]

    if all_:
        seqs = sorted(int(p.stem) for p in PLANS.glob("*.md") if p.stem.isdigit())
    elif args:
        seqs = [int(a) for a in args]
    else:
        print("Usage: python coabaz_to_db.py <seq> [seq...] [--force] [--dry-run] [--all]")
        sys.exit(1)

    for seq in seqs:
        print(f"\n=== Seq {seq} ===")
        name, otm_id, steps = parse_plan(seq)
        if steps is None:
            continue
        print(f"  Name: {name or '(unnamed)'}  Steps: {len(steps)}")

        ps = generate_ps(seq, name, otm_id, steps, force=force)

        if dry_run:
            print(ps[:2000])
            print(f"  (dry-run: {len(ps)} chars of PS generated)")
            continue

        # Write PS to temp file and run
        with tempfile.NamedTemporaryFile("w", suffix=".ps1", delete=False, encoding="utf-8") as f:
            f.write(ps)
            tmp = f.name

        try:
            result = subprocess.run(
                [PS32, "-ExecutionPolicy", "Bypass", "-File", tmp],
                capture_output=True, text=True, encoding="cp1252", errors="replace"
            )
            for line in result.stdout.splitlines():
                print(" ", line)
            if result.returncode != 0:
                stderr = result.stderr or ""
                print("  STDERR:", stderr[:500])
        finally:
            os.unlink(tmp)


if __name__ == "__main__":
    main()
