"""
COABAZ Step Plan Builder
Outputs: MASHA/COABAZ/step_plans/<seq>.md
"""
import os, re, json

BASE    = r"C:\Users\User\Documents\GitHub\MASHA"
CEU_DIR = os.path.join(BASE, r"masha tpg\CEU_COAH\TXT_OUTPUT")
TOL_F   = os.path.join(BASE, r"COABAZ\coabaz_tolerance_mapping.json")
FN_F    = os.path.join(BASE, r"COABAZ\coabaz_function_map.json")
OUT_DIR = os.path.join(BASE, r"COABAZ\step_plans")
os.makedirs(OUT_DIR, exist_ok=True)

TOL    = json.load(open(TOL_F, encoding="utf-8"))
FN_MAP = json.load(open(FN_F,  encoding="utf-8"))

def _auto_precision(lower, upper):
    """Derive decimal places from the tolerance bounds themselves."""
    def _dp(v):
        if v is None: return 0
        s = f"{abs(float(v)):.10f}".rstrip('0')
        return len(s.split('.')[1]) if '.' in s else 0
    vals = [v for v in [lower, upper] if v is not None]
    return max((_dp(v) for v in vals), default=2)

def tol_precision(tol):
    """Return precision: explicit JSON value if set, otherwise auto-calculate."""
    if "precision" in tol:
        return tol["precision"]
    return _auto_precision(tol.get("lower"), tol.get("upper"))

# Hebrew description → English op name for TSTCEU_COM
CEU_OPS = FN_MAP.get("TSTCEU_COM", {}).get("ops", {})

# Ops that return a value (need StepVariablesOut).  All others are write/control → no output.
CEU_READ_OPS = {
    "READ_BYTE", "READ_AD",
    "READ_COUNTERS_0", "READ_COUNTERS_1",
    "SEND_FAULTS", "SEND_DISAPPEARED",
}

SKIP_FN = {
    "remark","test","test_end","dummy","tst_loop","case","label",
    "screen","set_attr","chng_tps","ai_start","select","select_rd",
    "show_param","calculine","tst","DUMY","DUMMY","ATP",
    "beep","set",   # beep = UI sound, set = variable assignment — no hardware
    "CompParam",    # consumed by lookahead; orphaned ones are silently ignored
}

def clean_pin(v):
    """Clean pin format for OTM.
    J1/14GND -> J1-14   (connector pin: strip /GND suffix)
    J2/25GND -> J2-25
    BOREG_GND -> BOREG_GND  (node name: keep as-is)
    RET_5V_GP -> RET_5V_GP  (node name: keep as-is)
    A-J1/25 -> J1-25   (strip A- prefix)
    """
    if not v: return v
    v = v.strip()
    # Strip A- prefix (YAHAB format)
    v = re.sub(r'^A-', '', v)
    # Only process Jx/yyGND pattern (connector pins)
    m = re.match(r'^(J\d+)/(\d+)GND?$', v)
    if m:
        return f"{m.group(1)}-{m.group(2)}"
    # Jx/yy without GND
    m = re.match(r'^(J\d+)/(\d+)(.*)$', v)
    if m:
        suffix = m.group(3)
        suffix = re.sub(r'GND$', '', suffix)
        suffix = re.sub(r'[(\s]+$', '', suffix)
        return f"{m.group(1)}-{m.group(2)}{suffix}".rstrip('-')
    # Device/node names — keep as-is, just strip trailing junk
    v = re.sub(r'[(\s]+$', '', v)
    return v

def clean_text(t):
    t = re.sub(r'[\u0590-\u05FF\uFB1D-\uFB4F\x80-\xFF]', '', str(t))
    t = re.sub(r'[()"\u2014\u2013]', '', t)
    t = re.sub(r'[*]{3,}|[-]{3,}|[=]{3,}', '', t)
    t = re.sub(r'^\*+\s*|\s*\*+$', '', t)   # strip border * decorations (e.g. "* CR2 *" \u2192 "CR2")
    return t.strip()

def lookup_tol(name):
    name = name.strip() if name else ""
    return TOL.get(name)

def map_fn(txt_fn):
    return FN_MAP.get(txt_fn, {}).get("fn", txt_fn)

def read_seq(seq_num):
    for ext in [".txt", ".TXT"]:
        fname = os.path.join(CEU_DIR, f"{seq_num}{ext}")
        if os.path.exists(fname):
            raw = open(fname, "rb").read()
            for enc in ("utf-8", "cp1255", "latin-1"):
                try: text = raw.decode(enc); break
                except: pass
            else: text = raw.decode("latin-1", errors="replace")
            lines = []
            for line in text.split("\n"):
                parts = [p.strip() for p in line.split("|")]
                if parts and parts[0]:
                    lines.append(parts)
            return lines
    return None

def _try_float(s):
    """Return float(s) or None if s is not a plain numeric literal."""
    try:
        return float(s.strip())
    except (ValueError, AttributeError):
        return None


def _parse_comp_param(cp_parts):
    """
    Parse a CompParam row: CompParam | nominal | type | tolerance | var | level
    Returns (lower, upper, precision) if both nominal and tolerance are static literals,
    otherwise returns (None, None, None).
    """
    def _c(n, d=""):
        return cp_parts[n].strip() if len(cp_parts) > n else d

    nominal = _try_float(_c(1))
    tol_type = _c(2)    # "+/-" or "%"
    tolerance = _try_float(_c(3))

    if nominal is None or tolerance is None:
        return None, None, None

    if tol_type == "+/-":
        lower, upper = nominal - tolerance, nominal + tolerance
    elif tol_type == "%":
        lower = nominal * (1 - tolerance / 100)
        upper = nominal * (1 + tolerance / 100)
    else:
        return None, None, None

    prec = _auto_precision(lower, upper)
    return lower, upper, prec


def build_plan(seq_num):
    lines = read_seq(seq_num)
    if lines is None:
        return None, None, None

    steps = []
    remarks = []
    dmm_setup_pending = False
    test_name = f"SEQ_{seq_num}"
    test_id   = seq_num

    def col(parts, n, default=""):
        return parts[n].strip() if len(parts) > n else default

    _LA_SKIP = frozenset({"remark", "test", "calculine"})

    def lookahead_comp_param(start):
        """Scan forward for CompParam, skipping remark/calculine. Returns (idx, parts) or (None, None)."""
        j = start
        while j < len(lines):
            fn_j = lines[j][0]
            if fn_j in _LA_SKIP:
                j += 1
                continue
            if fn_j == "CompParam":
                return j, lines[j]
            return None, None
        return None, None

    def lookahead_storemes(start):
        """Scan forward for StoreMes, skipping remark/calculine. Returns (idx, parts) or (None, None)."""
        j = start
        while j < len(lines):
            fn_j = lines[j][0]
            if fn_j in _LA_SKIP:
                j += 1
                continue
            if fn_j == "StoreMes":
                return j, lines[j]
            return None, None
        return None, None

    i = 0
    while i < len(lines):
        parts = lines[i]
        i += 1
        fn = parts[0]

        if fn == "remark":
            txt = clean_text(col(parts, 1))
            if txt and not re.match(r'^[-* =]+$', txt):
                remarks.append(txt)
            continue

        if fn == "test":
            try: test_id = int(col(parts, 1))
            except: pass
            test_name = clean_text(col(parts, 2)) if len(parts) > 2 else test_name
            continue

        if fn in SKIP_FN:
            continue

        remark_txt = "; ".join(remarks)
        remarks = []

        if fn in ("idr", "idrClrFlg"):
            steps.append({
                "fn": map_fn(fn), "remark": remark_txt,
                "inputs": [
                    ("label",  clean_text(col(parts, 1))),
                    ("param2", col(parts, 2)),
                    ("param3", col(parts, 3)),
                    ("param4", col(parts, 4)),
                ],
                "outputs": []
            })

        elif fn == "DmmSetUp":
            steps.append({
                "fn": "DMM_SETUP", "remark": remark_txt,
                "inputs": [
                    ("mode",       col(parts, 1, "VDC")),
                    ("range",      col(parts, 2, "AUTO")),
                    ("resolution", col(parts, 3, "MID")),
                ],
                "outputs": []
            })
            dmm_setup_pending = True

        elif fn in ("ConMat", "DisConMat"):
            otm = "CON_MAT" if fn == "ConMat" else "DISCON_MAT"
            steps.append({
                "fn": otm, "remark": remark_txt,
                "inputs": [
                    ("device", col(parts, 1, "Dmm2w")),
                    ("pin1",   clean_pin(col(parts, 2))),
                    ("pin2",   clean_pin(col(parts, 3))),
                ],
                "outputs": []
            })

        elif fn == "DmmRead":
            tol_name = col(parts, 5)
            tol = lookup_tol(tol_name)
            display = remark_txt or tol_name

            if not dmm_setup_pending:
                steps.append({
                    "fn": "DMM_SETUP", "remark": "implicit VDC setup",
                    "inputs": [("mode","VDC"),("range","AUTO"),("resolution","MID")],
                    "outputs": []
                })
                dmm_setup_pending = True

            out = {
                "name": "<-- RetVal", "type": "Double", "is_ret": 1,
                "record": 1, "compact": 1, "visible": 1,
                "display": display
            }
            if tol and tol.get("type") == "range":
                out["mins"]      = tol["lower"]
                out["maxs"]      = tol["upper"]
                out["comp"]      = 1
                out["unit_id"]   = tol.get("unit_id", 1)
                out["precision"] = tol_precision(tol)
            elif tol and tol.get("type") == "upper":
                out["mins"]      = None          # upper-bound only: no minimum
                out["maxs"]      = tol["upper"]
                out["comp"]      = 1
                out["unit_id"]   = tol.get("unit_id", 1)
                out["precision"] = tol_precision(tol)
            else:
                out["mins"] = ""; out["maxs"] = ""
                out["comp"] = 0;  out["unit_id"] = 0; out["precision"] = 2

            steps.append({
                "fn": "DMM_READ", "remark": display,
                "inputs": [], "outputs": [out]
            })

            # Absorb immediately following StoreMes (+ its CompParam) — avoids a duplicate DMM_READ
            sm_idx, _sm = lookahead_storemes(i)
            if _sm is not None:
                i = sm_idx + 1
                cp_idx2, cp_parts2 = lookahead_comp_param(i)
                if cp_parts2 is not None:
                    i = cp_idx2 + 1

        elif fn == "StoreMes":
            # StoreMes reads the connected DMM channel and stores with linear transform:
            #   dest_var = factor * DmmRead + offset_or_var
            # Map to a DMM_READ step.  Static tolerance bounds can't generally be applied
            # because offsets are dynamic (variable references). Consume any following
            # CompParam regardless (it operates on computed local vars, not raw DMM output).
            dest_var = col(parts, 4)
            display  = remark_txt or dest_var

            if not dmm_setup_pending:
                steps.append({
                    "fn": "DMM_SETUP", "remark": "implicit VDC setup",
                    "inputs": [("mode","VDC"),("range","AUTO"),("resolution","MID")],
                    "outputs": []
                })
                dmm_setup_pending = True

            out = {
                "name": "<-- RetVal", "type": "Double", "is_ret": 1,
                "record": 1, "compact": 1, "visible": 1,
                "mins": "", "maxs": "", "comp": 0, "unit_id": 0, "precision": 2,
                "display": display,
            }

            # Look ahead: if CompParam follows (skipping remarks/calculines), consume it.
            # If it has a fully static nominal + tolerance, derive bounds for the output.
            cp_idx, cp_parts = lookahead_comp_param(i)
            if cp_parts is not None:
                lower, upper, prec = _parse_comp_param(cp_parts)
                if lower is not None:
                    out.update({
                        "mins": lower, "maxs": upper,
                        "comp": 1, "unit_id": 1, "precision": prec,
                    })
                i = cp_idx + 1  # consume CompParam

            steps.append({"fn": "DMM_READ", "remark": display, "inputs": [], "outputs": [out]})

        elif fn == "PsVoltSet":
            steps.append({
                "fn": "PS_V_SET", "remark": remark_txt,
                "inputs": [("voltage", col(parts, 1))],
                "outputs": []
            })
            dmm_setup_pending = False   # PS change → need fresh DMM_SETUP

        elif fn in ("Con", "DisCon"):
            otm = "CON" if fn == "Con" else "DISCON"
            steps.append({
                "fn": otm, "remark": remark_txt,
                "inputs": [("device", clean_pin(col(parts, 1)))],
                "outputs": []
            })

        elif fn in ("Reset", "Reset_comm"):
            inp = [("param1", col(parts, 1))] if col(parts, 1) else []
            steps.append({"fn": map_fn(fn), "remark": remark_txt, "inputs": inp, "outputs": []})

        elif fn == "Init_sl":
            steps.append({"fn": "INIT_SLOOP", "remark": remark_txt, "inputs": [], "outputs": []})

        elif fn == "delayDrv":
            # delayDrv|SEC|3  or  delayDrv|MSEC|500
            unit = col(parts, 1, "SEC")
            dur  = col(parts, 2, "1")
            steps.append({
                "fn": "Wait", "remark": remark_txt,
                "inputs": [("unit", unit), ("duration", dur)],
                "outputs": []
            })

        elif fn in ("PsCrntSet",):
            steps.append({
                "fn": "PS_I_SET", "remark": remark_txt,
                "inputs": [("current", col(parts, 1))],
                "outputs": []
            })
            dmm_setup_pending = False

        elif fn == "PsRead":
            tol_name = col(parts, 5)
            tol = lookup_tol(tol_name)
            display = remark_txt or tol_name
            out = {"name": "<-- RetVal", "type": "Double", "is_ret": 1,
                   "record": 1, "compact": 1, "visible": 1, "display": display}
            if tol and tol.get("type") == "range":
                out.update({"mins": tol["lower"], "maxs": tol["upper"],
                            "comp": 1, "unit_id": tol.get("unit_id", 0),
                            "precision": tol_precision(tol)})
            else:
                out.update({"mins": "", "maxs": "", "comp": 0, "unit_id": 0, "precision": 2})
            steps.append({"fn": "PS_READ", "remark": display, "inputs": [], "outputs": [out]})

        elif fn == "ConPsHp":
            steps.append({
                "fn": "CON_PS_HP", "remark": remark_txt,
                "inputs": [("voltage",      col(parts, 1)),
                           ("connection",   col(parts, 2)),
                           ("reference",    col(parts, 3)),
                           ("currentLimit", col(parts, 4))],
                "outputs": []
            })

        elif fn == "ConAoDc":
            steps.append({
                "fn": "CON_AO_DC", "remark": remark_txt,
                "inputs": [("channel", col(parts, 1)), ("voltage", col(parts, 2))],
                "outputs": []
            })

        elif fn == "DconAoDc":
            steps.append({
                "fn": "DCON_AO_DC", "remark": remark_txt,
                "inputs": [("channel", col(parts, 1))],
                "outputs": []
            })

        elif fn == "AoVdcSet":
            steps.append({
                "fn": map_fn(fn), "remark": remark_txt,
                "inputs": [("pin", col(parts, 1)), ("voltage", col(parts, 2))],
                "outputs": []
            })

        elif fn == "TcSetUp":
            steps.append({
                "fn": "TC_SETUP", "remark": remark_txt,
                "inputs": [("mode", col(parts, 1)), ("levelA", col(parts, 2)),
                           ("levelB", col(parts, 3)), ("programCode", col(parts, 4))],
                "outputs": []
            })

        elif fn == "TcRead":
            tol_name_1 = col(parts, 5)
            display_1  = remark_txt or tol_name_1

            # Lookahead: is the very next non-skip line another TcRead?
            j = i
            while j < len(lines) and lines[j][0] in _LA_SKIP:
                j += 1

            if j < len(lines) and lines[j][0] == "TcRead":
                # Paired pattern: TcRead[OK] + TcRead[frequency] → one TC_READ step
                parts2    = lines[j]
                i         = j + 1           # consume the second TcRead
                tol_name_2 = col(parts2, 5)  # e.g. "730HZ"
                tol2      = lookup_tol(tol_name_2)
                display_2 = tol_name_2

                val_out = {"name": "<-- Value", "type": "Double",
                           "is_ret": 0, "record": 1, "compact": 1, "visible": 1,
                           "display": display_2}
                if tol2 and tol2.get("type") == "exact":
                    val_out.update({"mins": tol2["value"], "maxs": tol2["value"],
                                    "comp": 1, "unit_id": tol2.get("unit_id", 3), "precision": 0})
                elif tol2 and tol2.get("type") == "range":
                    val_out.update({"mins": tol2["lower"], "maxs": tol2["upper"],
                                    "comp": 1, "unit_id": tol2.get("unit_id", 3),
                                    "precision": tol_precision(tol2)})
                else:
                    val_out.update({"mins": None, "maxs": None, "comp": 0,
                                    "unit_id": 3, "precision": 0})

                steps.append({"fn": "TC_READ", "remark": display_2, "inputs": [],
                               "outputs": [{"type": "TcResult", "val": val_out}]})
            else:
                # Single TcRead — no pair
                tol    = lookup_tol(tol_name_1)
                display = display_1
                out = {"name": "<-- RetVal", "type": "Double", "is_ret": 1,
                       "record": 1, "compact": 1, "visible": 1, "display": display}
                if tol and tol.get("type") == "exact":
                    out.update({"mins": tol["value"], "maxs": tol["value"],
                                "comp": 1, "unit_id": tol.get("unit_id", 3), "precision": 0})
                elif tol and tol.get("type") == "range":
                    out.update({"mins": tol["lower"], "maxs": tol["upper"],
                                "comp": 1, "unit_id": tol.get("unit_id", 3),
                                "precision": tol_precision(tol)})
                else:
                    out.update({"mins": None, "maxs": None, "comp": 0,
                                "unit_id": 0, "precision": 0})
                steps.append({"fn": "TC_READ", "remark": display, "inputs": [], "outputs": [out]})

        elif fn == "ServoMux":
            steps.append({
                "fn": "SERVO_MUX", "remark": remark_txt,
                "inputs": [("mux1", col(parts, 1)), ("mux2", col(parts, 2)),
                           ("mux3", col(parts, 3)), ("mux4", col(parts, 4))],
                "outputs": []
            })

        elif fn == "ServoGain":
            steps.append({
                "fn": "SERVO_GAIN", "remark": remark_txt,
                "inputs": [("channel", col(parts, 1)), ("gain", col(parts, 2))],
                "outputs": []
            })

        elif fn == "Servo_cal":
            steps.append({
                "fn": "SERVO_CAL", "remark": remark_txt,
                "inputs": [("channel", col(parts, 1)), ("offset", col(parts, 2)),
                           ("range",   col(parts, 3)), ("enable", col(parts, 4))],
                "outputs": []
            })

        elif fn == "BodeGal":
            tol_name = col(parts, 5)
            tol = lookup_tol(tol_name)
            display = remark_txt or tol_name
            out = {"name": "<-- RetVal", "type": "Double", "is_ret": 1,
                   "record": 1, "compact": 1, "visible": 1, "display": display}
            if tol and tol.get("type") == "range":
                out.update({"mins": tol["lower"], "maxs": tol["upper"],
                            "comp": 1, "unit_id": tol.get("unit_id", 0),
                            "precision": tol_precision(tol)})
            else:
                out.update({"mins": "", "maxs": "", "comp": 0, "unit_id": 0, "precision": 2})
            steps.append({
                "fn": "BODE_GAL", "remark": display,
                "inputs": [("channel", col(parts, 1)),
                           ("param2",  col(parts, 2)),
                           ("param3",  col(parts, 3))],
                "outputs": [out]
            })

        elif fn == "InitGal":
            steps.append({
                "fn": "INIT_GAL", "remark": remark_txt,
                "inputs": [("channel", col(parts, 1)), ("uutName", col(parts, 2)),
                           ("mode", col(parts, 3))],
                "outputs": []
            })

        elif fn == "SpecInit":
            steps.append({
                "fn": "SPEC_INIT", "remark": remark_txt,
                "inputs": [("param1", col(parts, 1)), ("param2", col(parts, 2))],
                "outputs": []
            })

        elif fn == "WrDigital":
            steps.append({
                "fn": "WR_DIGITAL", "remark": remark_txt,
                "inputs": [("pin",      clean_pin(col(parts, 1))),
                           ("value",    col(parts, 2)),
                           ("bitCount", col(parts, 3))],
                "outputs": []
            })

        elif fn == "RdDigital":
            tol_name  = col(parts, 5)
            display   = remark_txt or tol_name
            criteria  = (remark_txt or tol_name).strip() or "HIGH"
            steps.append({
                "fn": "RD_DIGITAL", "remark": display,
                "inputs": [("pin",           clean_pin(col(parts, 1))),
                           ("expectedValue", col(parts, 2))],
                "outputs": [{
                    "name": "<-- RetVal", "type": "String", "is_ret": 1,
                    "record": 1, "compact": 1, "visible": 1,
                    "comp": 1, "unit_id": 0, "precision": 2,
                    "criteria": criteria, "display": display,
                }]
            })

        elif fn == "DisConRo":
            steps.append({
                "fn": "DISCON_RO", "remark": remark_txt,
                "inputs": [("sim_channel", col(parts, 1)),
                           ("pins",        col(parts, 2))],
                "outputs": []
            })

        elif fn == "SimShaft":
            steps.append({
                "fn": "SIM_SHAFT", "remark": remark_txt,
                "inputs": [("channel",   col(parts, 1)),
                           ("amplitude", col(parts, 2)),
                           ("frequency", col(parts, 3))],
                "outputs": []
            })

        elif fn == "ConVref":
            steps.append({
                "fn": "CON_VREF", "remark": remark_txt,
                "inputs": [("resolver",  col(parts, 1)),
                           ("reference", col(parts, 2)),
                           ("enable",    col(parts, 3))],
                "outputs": []
            })

        elif fn == "DisConRsl":
            steps.append({
                "fn": "DISCON_RSL", "remark": remark_txt,
                "inputs": [],
                "outputs": []
            })

        elif fn == "ConRo":
            steps.append({
                "fn": "CON_RO", "remark": remark_txt,
                "inputs": [("sim_channel", col(parts, 1)),
                           ("pins",        clean_pin(col(parts, 2)))],
                "outputs": []
            })

        elif fn == "CmpRdMsk":
            tol_name = col(parts, 5)
            display  = remark_txt or tol_name
            steps.append({
                "fn": "CMP_RD_MSK", "remark": display,
                "inputs": [("groupName",   col(parts, 1)),
                           ("maskHex",     col(parts, 2)),
                           ("expectedHex", col(parts, 5))],
                "outputs": [{
                    "name": "<-- RetVal", "type": "Double", "is_ret": 1,
                    "record": 1, "compact": 1, "visible": 1,
                    "mins": "", "maxs": "", "comp": 0, "unit_id": 0,
                    "precision": 2, "display": display,
                }]
            })

        elif fn == "CON_READ":
            # CON_READ = CON_MAT + DMM_SETUP + DMM_READ + DISCON_MAT
            pin1     = clean_pin(col(parts, 1))
            pin2     = clean_pin(col(parts, 2))
            tol_name = col(parts, 5)
            if not pin1:
                pass  # empty CON_READ (seq 89 init call) — skip
            else:
                tol     = lookup_tol(tol_name)
                display = remark_txt or tol_name
                steps.append({
                    "fn": "CON_MAT", "remark": remark_txt,
                    "inputs": [("device", "Dmm2w"), ("pin1", pin1), ("pin2", pin2)],
                    "outputs": []
                })
                if not dmm_setup_pending:
                    steps.append({
                        "fn": "DMM_SETUP", "remark": "implicit VDC",
                        "inputs": [("mode","VDC"),("range","AUTO"),("resolution","MID")],
                        "outputs": []
                    })
                    dmm_setup_pending = True
                out = {"name": "<-- RetVal", "type": "Double", "is_ret": 1,
                       "record": 1, "compact": 1, "visible": 1, "display": display}
                if tol and tol.get("type") == "range":
                    out.update({"mins": tol["lower"], "maxs": tol["upper"],
                                "comp": 1, "unit_id": tol.get("unit_id", 1),
                                "precision": tol_precision(tol)})
                else:
                    out.update({"mins": "", "maxs": "", "comp": 0, "unit_id": 0, "precision": 2})
                steps.append({"fn": "DMM_READ", "remark": display, "inputs": [], "outputs": [out]})
                steps.append({
                    "fn": "DISCON_MAT", "remark": "",
                    "inputs": [("device", "Dmm2w"), ("pin1", pin1), ("pin2", pin2)],
                    "outputs": []
                })

        elif fn == "AoCalDc":
            steps.append({
                "fn": "AO_CAL_DC", "remark": remark_txt,
                "inputs": [("pin",         col(parts, 1)),
                           ("gndPin",      clean_pin(col(parts, 2))),
                           ("channelName", col(parts, 3)),
                           ("calValue",    col(parts, 4))],
                "outputs": []
            })

        elif fn == "MeasUntil":
            steps.append({
                "fn": "MEAS_UNTIL", "remark": remark_txt,
                "inputs": [("device",    col(parts, 1)),
                           ("condition", col(parts, 2)),
                           ("timeout",   col(parts, 3)),
                           ("interval",  col(parts, 4))],
                "outputs": []
            })

        elif fn == "ConDo_10":
            steps.append({
                "fn": "CON_DO_10", "remark": remark_txt,
                "inputs": [("param1", col(parts, 1)),
                           ("param2", col(parts, 2))],
                "outputs": []
            })

        elif fn == "RS422_TXD":
            steps.append({
                "fn": "RS422_TXD", "remark": remark_txt,
                "inputs": [("command", col(parts, 1)),
                           ("value",   col(parts, 2))],
                "outputs": []
            })

        elif fn == "ATP_SCR":
            steps.append({
                "fn": "ATP_SCR", "remark": remark_txt,
                "inputs": [("screen", col(parts, 1))],
                "outputs": []
            })

        elif fn == "TSTCEU_COM":
            desc    = col(parts, 1).strip()
            op      = CEU_OPS.get(desc)
            if op is None:
                ascii_desc = clean_text(desc).strip()
                op = CEU_OPS.get(ascii_desc, f"UNKNOWN({ascii_desc})")

            tol_name = col(parts, 5)
            is_read  = op in CEU_READ_OPS

            # All TSTCEU_COM steps return CeuResult (Status + Value),
            # same 3-row OTM pattern as YahabResult.
            # Read ops carry a tolerance; write/ctrl ops have no criteria.
            ceu_out = {"type": "CeuResult", "tol_raw": tol_name if is_read else None}

            # For read ops: look ahead for a CompParam (skipping remarks/calculines).
            # If CompParam has a fully static nominal+tolerance, absorb it as explicit
            # VarMins/VarMaxs bounds and consume the CompParam row.
            if is_read:
                cp_idx, cp_parts = lookahead_comp_param(i)
                if cp_parts is not None:
                    lower, upper, prec = _parse_comp_param(cp_parts)
                    if lower is not None:
                        ceu_out["static_lower"]     = lower
                        ceu_out["static_upper"]     = upper
                        ceu_out["static_precision"] = prec
                    i = cp_idx + 1  # consume CompParam regardless

            steps.append({
                "fn": "TSTCEU_COM", "remark": remark_txt or desc,
                "inputs": [
                    ("op",   op),
                    ("addr", col(parts, 2)),
                    ("data", col(parts, 3)),
                    ("dest", col(parts, 4)),
                ],
                "outputs": [ceu_out],
            })

        # else: unknown — skip

    return test_id, test_name, steps


def render_md(seq_num, test_id, test_name, steps):
    lines = [
        f"## COABAZ Sequence {seq_num} — {test_name}",
        f"OTM TestNumber: {test_id}",
        "",
    ]
    for i, s in enumerate(steps, 1):
        fn = s["fn"]
        remark = s.get("remark", "")
        inputs = ", ".join(f"{n}={v}" for n, v in s.get("inputs", []))
        outs = s.get("outputs", [])

        lines.append(f"### Step {i}: {fn}")
        if remark:
            lines.append(f"  DiagnosticRemark: {remark}")
        if inputs:
            lines.append(f"  Inputs: {inputs}")
        for o in outs:
            if o.get("type") == "TcResult":
                val = o.get("val", {})
                if val.get("comp") == 1 and val.get("mins") is not None:
                    prec = val.get("precision", 0)
                    if val["mins"] == val["maxs"]:
                        lines.append(
                            f"  Output: <-- TcResult, [X = {val['mins']:.{prec}f}]"
                            f" unit_id={val.get('unit_id',3)}, precision={prec}, display={val.get('display','')}"
                        )
                    else:
                        lines.append(
                            f"  Output: <-- TcResult, [{val['mins']:.{prec}f} <= X <= {val['maxs']:.{prec}f}]"
                            f" unit_id={val.get('unit_id',3)}, precision={prec}, display={val.get('display','')}"
                        )
                else:
                    lines.append(f"  Output: <-- TcResult, no criteria")
            elif o.get("type") == "String":
                crit = o.get("criteria", "")
                if crit:
                    lines.append(f"  Output: <-- RetVal, String, [{crit}] display={o.get('display','')}")
                else:
                    lines.append(f"  Output: <-- RetVal, String, no criteria display={o.get('display','')}")
            elif o.get("type") == "CeuResult":
                if "static_lower" in o:
                    prec = o.get("static_precision", 3)
                    lines.append(
                        f"  Output: <-- CeuResult, [{o['static_lower']:.{prec}f} <= X <= {o['static_upper']:.{prec}f}]"
                    )
                else:
                    tol = o.get("tol_raw")
                    if tol:
                        lines.append(f"  Output: <-- CeuResult, tol={tol}")
                    else:
                        lines.append(f"  Output: <-- CeuResult, no criteria")
            elif o.get("comp") == 1:
                prec = o.get("precision", 2)
                if o.get("mins") is not None and o["mins"] == o.get("maxs"):
                    lines.append(
                        f"  Output: <-- RetVal, Double, [X = {o['mins']:.{prec}f}]"
                        f" unit_id={o.get('unit_id',0)}, precision={prec}, display={o.get('display','')}"
                    )
                elif o.get("mins") is None:
                    lines.append(
                        f"  Output: <-- RetVal, Double, [X <= {o['maxs']:.{prec}f}]"
                        f" unit_id={o.get('unit_id',1)}, precision={prec}, display={o.get('display','')}"
                    )
                else:
                    lines.append(
                        f"  Output: <-- RetVal, Double, [{o['mins']:.{prec}f} <= X <= {o['maxs']:.{prec}f}]"
                        f" unit_id={o.get('unit_id',1)}, precision={prec}, display={o.get('display','')}"
                    )
            elif o.get("tol_raw") is not None:
                lines.append(f"  Output: <-- RetVal, Double, tol={o['tol_raw']}")
            else:
                lines.append(f"  Output: <-- RetVal, Double, no criteria (record=1)")
        lines.append("")
    return "\n".join(lines)


# ── Build all handleable sequences ──
# Excluded: 2,9,11 (empty — only screen/case, no measurements), 14/15 (no TXT file)
# Phase-2 (TSTCEU_COM + stubs): 6,7,32,39,40,61,88,89 — added below
TARGET_SEQS = [
     1,  3,  4,  5,  6,  7,  8, 10, 12, 13,
    16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
    31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49,
    50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68,
    69, 70, 71, 72, 73, 74, 75, 76, 77, 78,
    80, 81, 82, 83, 84, 85, 86, 87, 88, 89,
]

for seq in TARGET_SEQS:
    test_id, test_name, steps = build_plan(seq)
    if steps is None:
        print(f"Seq {seq}: NOT FOUND")
        continue
    md = render_md(seq, test_id, test_name, steps)
    out_path = os.path.join(OUT_DIR, f"{seq:02d}.md")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(md)
    n_dmm = sum(1 for s in steps if s["fn"] == "DMM_READ")
    n_ceu = sum(1 for s in steps if s["fn"] == "TSTCEU_COM")
    print(f"Seq {seq:>2} [{test_name:20s}]: {len(steps)} steps, {n_dmm} DMM_READ, {n_ceu} TSTCEU_COM  -> {out_path}")
