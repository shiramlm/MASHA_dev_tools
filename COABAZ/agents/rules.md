# COABAZ Rules — Delta from YAHAB

> **READ FIRST:** `automation_v4/OTM_RULES.md` — all OTM DB field rules apply to COABAZ unchanged.
> `automation_v4/agents/dmm.md`, `matrix.md`, `digital.md`, `calculate.md` — all apply unless overridden below.
>
> This file documents ONLY what is DIFFERENT or NEW in COABAZ.

---

## UUT and System

| Property | YAHAB | COABAZ |
|----------|-------|--------|
| Board | YAHAB card | CEU_COAH board |
| Communication | Parallel bus | RS422 serial |
| Main function | `TST_YAHAB` | `TSTCEU_COM` (Phase 2) |
| DB file | `YAHAB_TestsDefinitions.data` | `COAH_BAZ_TestsDefinitions.data` |
| Sequence target | Atp_v0 (id varies) | Atp_v0 (id=3) |
| Tolerance file | `automation/tolerance_mapping.json` | `COABAZ/coabaz_tolerance_mapping.json` |
| Function map | (implicit) | `COABAZ/coabaz_function_map.json` |

---

## Function Name Mapping (TXT → OTM)

COABAZ TXT files use **camelCase** function names. OTM uses **UPPERCASE_WITH_UNDERSCORES**.
The mapping is defined in `COABAZ/coabaz_function_map.json`.

Key mappings:

| TXT (camelCase) | OTM function | Class | Notes |
|-----------------|-------------|-------|-------|
| `ConMat` | `CON_MAT` | `MatrixFunctions` | Same as YAHAB |
| `DisConMat` | `DISCON_MAT` | `MatrixFunctions` | Same as YAHAB |
| `Con` | `CON` | `MatrixFunctions` | Same as YAHAB |
| `DisCon` | `DISCON` | `MatrixFunctions` | Same as YAHAB |
| `DmmRead` | `DMM_READ` | `DmmFunctions` | Same as YAHAB |
| `DmmSetUp` | `DMM_SETUP` | `DmmFunctions` | Same as YAHAB |
| `RdDigital` | `RD_DIGITAL` | `DigitalFunctions` | Same as YAHAB |
| `WrDigital` | `WR_DIGITAL` | `DigitalFunctions` | Same as YAHAB |
| `AoVdcSet` | `AO_SET` | `AnalogOutputFunctions` | |
| `ConAoDc` | `CON_AO_DC` | `AnalogOutputFunctions` | |
| `DconAoDc` | `DCON_AO_DC` | `AnalogOutputFunctions` | |
| `ServoMux` | `SERVO_MUX` | `ServoFunctions` | |
| `ServoGain` | `SERVO_GAIN` | `ServoFunctions` | |
| `Servo_cal` | `SERVO_CAL` | `ServoFunctions` | |
| `BodeGal` | `BODE_GAL` | `GalFunctions` | |
| `InitGal` | `INIT_GAL` | `GalFunctions` | |
| `SpecInit` | `SPEC_INIT` | `GalFunctions` | ⚠️ NOT SystemFunctions |
| `TcRead` | `TC_READ` | `CounterFunctions` | ⚠️ NOT MeasurementFunctions |
| `TcSetUp` | `TC_SETUP` | `CounterFunctions` | ⚠️ NOT MeasurementFunctions |
| `RS422_TXD` | `RS422_TXD` | `SerialFunctions` | |
| `PsVoltSet` | `PS_V_SET` | `PowerSupplyFunctions` | |
| `PsCrntSet` | `PS_I_SET` | `PowerSupplyFunctions` | |
| `PsRead` | `PS_READ` | `PowerSupplyFunctions` | |
| `ConPsHp` | `CON_PS_HP` | `PowerSupplyFunctions` | |
| `ConDo_10` | `CON_DO_10` | `PowerSupplyFunctions` | |
| `DisConRo` | `DISCON_RO` | `ResolverFunctions` | |
| `SimShaft` | `SIM_SHAFT` | `ResolverFunctions` | |
| `Init_sl` | `INIT_SLOOP` | `SystemFunctions` | |
| `Reset` | `RESET` | `SystemFunctions` | |
| `Reset_comm` | `RESET_COMM` | `SystemFunctions` | |
| `idr` | `idr` | `SystemFunctions` | Same as YAHAB |
| `idrClrFlg` | `IdrClrFlg` | `SystemFunctions` | Same as YAHAB |
| `delayDrv` | `Wait` | `TestExecutive.SystemSteps` | OTM system step, not wrapper |
| `StoreMes` | *(absorbed)* | — | Absorbed into preceding measurement output |
| `CompParam` | *(absorbed)* | — | Absorbed into preceding step output |
| `TSTCEU_COM` | `TSTCEU_COM` | `CeuFunctions` | op field translated to English (see table below) |

### Skip (do not create OTM step):
`remark`, `test`, `test_end`, `dummy`, `tst_loop`, `case`, `label`, `screen`,
`set_attr`, `chng_tps`, `ai_start`, `select`, `select_rd`, `show_param`, `calculine`,
`tst`, `DUMY`, `DUMMY`, `ATP`

#### Why these are skipped (TPG flow control / UI — verified from TE.H source):

- **`screen`** — `int screen(char *str_array[8], int scr_num)` (TE.H:207): displays 8 lines of operator text from SCREEN.CON. In seq 80/81: `screen|50` = pre-test prompt; `screen|6`/`screen|7` = conditional pass/fail message. OTM has its own result display → skip.
- **`tst_loop`** — TPG loop start: if measurement failed, retry. OTM handles pass/fail via step criteria → skip.
- **`case`** — TPG branch condition: numeric parameters define branch targets. Part of tst_loop/tst control flow → skip.
- **`tst`** — TPG final pass/fail decision (e.g. `tst|INDEC`). OTM criteria replace this → skip.

Pattern in seq 80/81 (and similar):
```
DmmRead              ← measurement + criteria
tst_loop             ← [TPG: retry if fail] → skip
case N|N|N|N         ← [TPG: branch] → skip
DisConMat            ← KEEP (functional step extracted linearly)
tst INDEC            ← [TPG: decide] → skip
case N|N|N|N         ← [TPG: branch] → skip
screen 6             ← [TPG: show PASS msg] → skip
case N|N|N|N         ← [TPG: branch] → skip
screen 7             ← [TPG: show FAIL msg] → skip
```
`DisConMat` inside the tst_loop block is still correctly extracted (linear processing).

---

## Pin Format — COABAZ vs YAHAB

COABAZ TXT does NOT use the `A-` prefix that YAHAB uses.

| YAHAB TXT | COABAZ TXT | OTM (both) |
|-----------|------------|------------|
| `A-J4/28GND` | `J4/28GND` | `J4-28` |
| `A-J1/25` | `J1/25` | `J1-25` |
| `A-J5/66` | `J5/66` | `J5-66` |

**Cleaning rule for COABAZ:**
1. No `A-` prefix to strip (already absent)
2. `Jx/yyGND` → `Jx-yy` (strip `/` and GND suffix)
3. `Jx/yy` → `Jx-yy` (replace `/` with `-`)
4. Node names (`BOREG_GND`, `RET_5V_GP`, `P24_H`, `+5V_GP1`) → keep as-is

---

## Device Name for DMM Measurements

| YAHAB | COABAZ |
|-------|--------|
| `DMM-1` | `Dmm2w` |

Every `CON_MAT` / `DISCON_MAT` for DMM measurements uses device=`Dmm2w` in COABAZ.
⚠️ Verify this against `MASHA_Wrapper/Config.ini` for COABAZ hardware configuration.

---

## VarPrecision Rule (COABAZ only)

YAHAB uses fixed `VarPrecision=2` for all DMM_READ outputs.
COABAZ derives precision from the tolerance bounds:

```
VarPrecision = max(decimal_places(lower), decimal_places(upper)), minimum 2
```

**Examples:**
| Tolerance | lower | upper | Precision |
|-----------|-------|-------|-----------|
| `24V` | 22.601 | 23.999 | 3 |
| `3.6V` | 3.45 | 3.75 | 2 |
| `5V` | 4.75 | 5.25 | 2 |
| `<10 OHM` | 0 | 9.999 | 3 |

Trailing zeros are stripped before counting: `4.750` → `4.75` → 2 decimal places.

---

## DMM_SETUP Normalization

COABAZ TXT mode values must be normalized to MASHA_Wrapper expected strings:

| TXT value | OTM value |
|-----------|-----------|
| `R-2-WIRE` | `R-2-WIRES` |
| `R-4-WIRE` | `R-4-WIRES` |
| `AUTO` (range) | `AUTO-DMM` |

---

## StoreMes / CompParam Absorption

Same rules as YAHAB (see `automation_v4/agents/dmm.md` section 6 and 4).
`StoreMes` → absorbed into preceding measurement output (LocalVar link).
`CompParam` → absorbed into preceding step output criteria.

---

## TSTCEU_COM

`TSTCEU_COM` communicates with the CEU_COAH board via RS422 serial.
Implemented in `MASHA_Wrapper/CeuFunctions.cs`. Protocol from `GPATS/SRC/TSTCEUCO.C` (driver 177).

C# signature: `TSTCEU_COM(string op, string addr, string data, string dest) → double`

### Field mapping (TXT → OTM)

| TXT field | OTM param | Notes |
|-----------|-----------|-------|
| field[1] (Hebrew description) | `op` | Translated to English — see table below |
| field[2] | `addr` | Hex address, or voltage for WRITE_DA, or channel for READ_AD |
| field[3] | `data` | Byte value or mask |
| field[4] | `dest` | End address for block ops; variable name or "0" for others |

### Op translation table (TXT Hebrew → OTM English)

| TXT description | `op` value | Protocol |
|---|---|---|
| `DM קרא בית` | `READ_BYTE` | 0x86 — read 1 byte DM, apply mask |
| `DM כתב בית` | `WRITE_BYTE` | 0x87 — write 1 byte DM |
| `DM קרא בלק` | `READ_BLOCK` | 0x8D — read/verify block DM (24B chunks) |
| `DM כתב בלק` | `WRITE_BLOCK` | 0x8E — write block DM (24B chunks) |
| `1 A/D דגום` | `READ_AD` | 0x91 — read A/D channel, return voltage |
| `C0..CA D/A כתב` | `WRITE_DA_C0..CA` | 0xB0-0xBA — write D/A channel, voltage→DAC |
| `0..3 אתחל מונה` | `INIT_COUNTER_0..3` | 0xA0-0xA3 — init counter |
| `0..1 קרא מונים` | `READ_COUNTERS_0..1` | 0xAA/0xAB — read counter pair |
| `RESET OUTP` | `RESET_OUTPUTS` | 0xC2 — reset output discretes |
| `WDT הפסק` | `STOP_WDT` | 0xC3 — stop watchdog |
| `אפס תקלות` | `RESET_FAULTS` | 0xD0 — clear fault table |
| `שלח תקלות` | `SEND_FAULTS` | 0xD1 — return 1.0 if error found |
| `שלח נעלמות` | `SEND_DISAPPEARED` | 0xD4 — return 1.0 if disappeared error found |

### Return values in OTM

| Op group | Return | OTM output |
|---|---|---|
| `READ_BYTE` | masked byte (double) | StepVariablesOut with tolerance |
| `READ_AD` | voltage in volts | StepVariablesOut with tolerance |
| `READ_COUNTERS_x` | packed 32-bit (double) | StepVariablesOut with threshold |
| `SEND_FAULTS/DISAPPEARED` | 0.0=clean 1.0=error | StepVariablesOut with threshold |
| all writes / init / reset | 0.0 (throws on nack) | no StepVariablesOut needed |

### Hardware note
⚠️ Frame format (raw bytes vs. length+checksum wrapper) must be verified with hardware
before production use. Config: `Config.ini [CEU]` — ComPort, Baudrate, MaxRetries, TimeoutMs.

---

## Text Cleaning

Same rules as YAHAB (`automation_v4/OTM_RULES.md` "Text Safety" section).
- Strip Hebrew, parentheses, em-dash, en-dash, double-quotes
- Strip separator artifacts: `***`, `---`, `===`
- idr params (label, param2-4) often contain Hebrew → strip to ASCII only

---

## Sequences Inserted (Phase 1)

| Seq | TestListId | Steps | Status |
|-----|-----------|-------|--------|
| 80 | 301 | 5 | ✓ inserted |
| 81 | 302 | 5 | ✓ inserted |
| 82 | 303 | 5 | ✓ inserted |
| 84 | 304 | 5 | ✓ inserted |
| 8 | 305 | 5 | ✓ inserted |
| 21 | 306 | 90 | ✓ inserted |
| 23 | 307 | 71 | ✓ inserted |
| 24 | 308 | 35 | ✓ inserted |
| 25 | 309 | 35 | ✓ inserted |

**Known gap:** `AddCaption2Report=1` missing from StepVariablesOut on all DMM_READ outputs.
Fix before next batch: update `coabaz_to_db.py` and re-insert with `--force`.

---

## Tools

| Tool | Purpose |
|------|---------|
| `COABAZ/build_step_plans.py` | TXT → step_plans/*.md (human-readable intermediate) |
| `COABAZ/coabaz_to_db.py` | step_plans/*.md → DB insert via 32-bit PowerShell |
| `COABAZ/coabaz_function_map.json` | TXT fn name → OTM fn + class + dll |
| `COABAZ/coabaz_tolerance_mapping.json` | tolerance name → lower/upper/unit/precision |
| `COABAZ/step_plans/*.md` | intermediate step plans (one file per sequence) |

**DB:** `nanoclaw/groups/masha/resources/COABAZ_DB/COAH_BAZ_TestsDefinitions.data`
**Insert:** `python COABAZ/coabaz_to_db.py <seq> [--force] [--dry-run]`
