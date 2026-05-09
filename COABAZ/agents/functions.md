# COABAZ Function Reference

> Source: `GPATS/SRC/TSTCEUCO.C` and `masha tpg/CEU_COAH/TXT_OUTPUT/*.txt`
> C# implementations: `ElISRA_MASHA_YAHAB/MASHA_Wrapper/*.cs`
> Last updated: 2026-04-20

---

## Status legend

| Symbol | Meaning |
|--------|---------|
| ✅ | Full implementation — real hardware calls, tested path |
| 🟡 | Logic complete — structure/protocol done, hardware driver call is `// TODO` inside |
| 🔧 | Stub — `throw new NotImplementedException(...)` |
| ❌ | Not in any CS file at all |
| ⏭️ | Skip — TPG flow control, no OTM step created |

---

## 1. Matrix / Relay

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `ConMat` | `CON_MAT` | `MatrixFunctions.cs` | 🟡 | Logic + PinMapping done; `MatrixDriver.cs:42` = `// TODO: Call actual relay hardware driver` |
| `DisConMat` | `DISCON_MAT` | `MatrixFunctions.cs` | 🟡 | Same — `MatrixDriver.cs:71` |
| `Con` | `CON` | `MatrixFunctions.cs` | 🟡 | Same MatrixDriver TODO |
| `DisCon` | `DISCON` | `MatrixFunctions.cs` | 🟡 | Same MatrixDriver TODO |

**MatrixDriver TODO:** `MatrixDriver.cs:42,71` — needs YAV card relay API call to actually open/close relays.

---

## 2. DMM

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `DmmSetUp` | `DMM_SETUP` | `DmmFunctions.cs` | ✅ | Real TCP to BK5490C; mode normalization: `R-2-WIRE`→`R-2-WIRES`, `AUTO`→`AUTO-DMM` |
| `DmmRead` | `DMM_READ` | `DmmFunctions.cs` | ✅ | Real TCP measurement; output must have `AddCaption2Report=1` — **missing from current DB inserts** |

**Tolerance "ע"** (Hebrew Ayin = "עבר" = PASS): same as `OK` — record value, no min/max. Added to `coabaz_tolerance_mapping.json`.

---

## 3. CEU Board (RS422 serial)

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `TSTCEU_COM` | `TSTCEU_COM` | `CeuFunctions.cs` | 🟡 | Protocol complete (all 13 ops from TSTCEUCO.C); frame format needs hardware verification |

### TSTCEU_COM op dispatch

| op (OTM) | Command | TX bytes | RX bytes | Returns |
|----------|---------|----------|----------|---------|
| `WRITE_BYTE` | 0x87 | [0x87][addr×4][data] — 6B | [0xFE] | 0 |
| `READ_BYTE` | 0x86 | [0x86][addr×4] — 5B | [0x86][addr×4][byte] — 6B | byte & mask |
| `WRITE_BLOCK` | 0x8E | [0x8E][addr×4][len][data×len] per 24B chunk | [0xFE] per chunk | 0 |
| `READ_BLOCK` | 0x8D | [0x8D][addr×4][len] per chunk | [0x8D][addr×4][len][data×len] — verified | 0 or throws |
| `READ_AD` | 0x91 | [0x91][ch] — 2B | [0x91][ch][LSB][MSB] — 4B | volts |
| `WRITE_DA_C0..CA` | 0xB0–0xBA | [0xBx][dac_L][dac_H] — 3B | [0xFE] | 0 |
| `INIT_COUNTER_0..3` | 0xA0–0xA3 | [code] — 1B | [0xFE] | 0 |
| `READ_COUNTERS_0` | 0xAA | [0xAA] — 1B | [0xAA][c0L][c0H][c1L][c1H] — 5B | packed 32-bit |
| `READ_COUNTERS_1` | 0xAB | [0xAB] — 1B | [0xAB][c2L][c2H][c3L][c3H] — 5B | packed 32-bit |
| `RESET_OUTPUTS` | 0xC2 | [0xC2] — 1B | [0xFE] | 0 |
| `STOP_WDT` | 0xC3 | [0xC3] — 1B | [0xFE] | 0 |
| `RESET_FAULTS` | 0xD0 | [0xD0] — 1B | [0xFE] | 0 |
| `SEND_FAULTS` | 0xD1 | [0xD1] repeated | multi-packet until done | 0.0=clean, 1.0=error |
| `SEND_DISAPPEARED` | 0xD4 | [0xD4] repeated | multi-packet until done | 0.0=clean, 1.0=error |

A/D formula: `voltage = ((atd − 0x0800) × 20.0) / 4096` where `atd = word_bits[14:4]`
D/A formula: `dac = round((V × 4096/20) + 2048) << 4`, clamped to ±10 V
Source: `GPATS/SRC/TSTCEUCO.C` driver 177.
Config: `Config.ini [CEU]` — ComPort, Baudrate, MaxRetries, TimeoutMs.

---

## 4. Analog Output

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `AoVdcSet` | `AO_SET` | `AnalogOutputFunctions.cs` | ✅ | NI DAQmx PCIe-6738 via HardwareManager |
| `ConAoDc` | `CON_AO_DC` | `AnalogOutputFunctions.cs` | ✅ | Enable AO channel |
| `DconAoDc` | `DCON_AO_DC` | `AnalogOutputFunctions.cs` | ✅ | Disable AO channel |
| `AoCalDc` | `AO_CAL_DC` | `AnalogOutputFunctions.cs` | 🔧 | `throw new NotImplementedException("AO_CAL_DC stub")` — seq 88 only |

`AoCalDc` call: `AoCalDc|-|J7/63GND|MPS_TACH|10` — calibrates AO channel against reference pin.

---

## 5. Digital I/O

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `RdDigital` | `RD_DIGITAL` | `DigitalFunctions.cs` | 🟡 | Returns expected value (stub logic: `DigitalFunctions.cs:45`) |
| `WrDigital` | `WR_DIGITAL` | `DigitalFunctions.cs` | 🟡 | Writes via PinMapping; actual hardware call TODO |
| `CON_READ` | `CON_READ` | `MeasurementFunctions.cs` | 🔧 | `throw new NotImplementedException("CON_READ 3-param stub")` — seqs 40, 89 |
| `CmpRdMsk` | `CMP_RD_MSK` | `DigitalFunctions.cs` | 🔧 | `throw new NotImplementedException("CMP_RD_MSK stub")` — seq 39 |

`CON_READ` call: `CON_READ|S_MOV_PL|BOREG_GND||TTL_HIGH` — connect pin + read + check TTL level.
`CmpRdMsk` call: `CmpRdMsk|DI-GROUP-1|$003F|||$15` — read DI group, AND mask 0x3F, expect 0x15.

---

## 6. Power Supply

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `PsVoltSet` | `PS_V_SET` | `PowerSupplyFunctions.cs` | ✅ | Real TCP to ITECH2700 |
| `PsCrntSet` | `PS_I_SET` | `PowerSupplyFunctions.cs` | ✅ | Real TCP to ITECH2700 |
| `PsRead` | `PS_READ` | `PowerSupplyFunctions.cs` | ✅ | Real TCP read |
| `ConPsHp` | `CON_PS_HP` | `PowerSupplyFunctions.cs` | 🟡 | Structure done; `PowerSupplyFunctions.cs:287` = `// TODO: Connect voltage at interface connector` |
| `ConDo_10` | `CON_DO_10` | `MatrixFunctions.cs` | 🔧 | `throw new NotImplementedException("CON_DO_10 stub")` |
| `ConVref` | `CON_VREF` | ❌ | ❌ | Not in any CS file; seq 6 only |

---

## 7. Resolver

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `DisConRo` | `DISCON_RO` | `ResolverFunctions.cs` | 🟡 | Structure done; `ResolverFunctions.cs:80` = `// TODO: call YAV relay driver` |
| `SimShaft` | `SIM_SHAFT` | `ResolverFunctions.cs` | 🟡 | `ResolverFunctions.cs:136,147` = `// TODO: Elbit resolver API` |
| `DisConRsl` | `DISCON_RSL` | ❌ | ❌ | Not in any CS file; seq 6 only |

---

## 8. Serial

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `RS422_TXD` | `RS422_TXD` | `SerialFunctions.cs` | 🔧 | `throw new NotImplementedException("RS422_TXD COABAZ overload stub")` |

---

## 9. Counter / Timer

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `TcRead` | `TC_READ` | `CounterFunctions.cs` | ✅ | NI DAQmx counter read via HardwareManager |
| `TcSetUp` | `TC_SETUP` | `CounterFunctions.cs` | ✅ | NI DAQmx counter config |

---

## 10. GAL / Spectrum

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `BodeGal` | `BODE_GAL` | `GalFunctions.cs` | 🟡 | Protocol logic present; hardware API TODO |
| `InitGal` | `INIT_GAL` | `GalFunctions.cs` | 🟡 | Same |
| `SpecInit` | `SPEC_INIT` | `GalFunctions.cs` | 🟡 | Same |

---

## 11. Servo

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `ServoMux` | `SERVO_MUX` | `ServoFunctions.cs` | ✅ | Config.ini [SERVO_MUX] mapping |
| `ServoGain` | `SERVO_GAIN` | `ServoFunctions.cs` | ✅ | DAQmx AO channel write |
| `Servo_cal` | `SERVO_CAL` | `ServoFunctions.cs` | ✅ | Calibration sweep via DAQmx |

---

## 12. System

| TXT fn | OTM fn | CS file | Status | Notes |
|--------|--------|---------|--------|-------|
| `idr` | `idr` | `SystemFunctions.cs` | ✅ | IDR step marker |
| `idrClrFlg` | `IdrClrFlg` | `SystemFunctions.cs` | ✅ | Clear IDR flag |
| `Reset` | `RESET` | `SystemFunctions.cs` | ✅ | Hardware reset via FPGA I/O |
| `Reset_comm` | `RESET_COMM` | `SystemFunctions.cs` | ✅ | Reset communications |
| `Init_sl` | `INIT_SLOOP` | `SystemFunctions.cs` | ✅ | Initialize servo loop |
| `delayDrv` | `Wait` | `TestExecutive.SystemSteps` | ✅ | OTM built-in delay |
| `MeasUntil` | `MEAS_UNTIL` | `MeasurementFunctions.cs` | 🔧 | `throw new NotImplementedException("MEAS_UNTIL stub")` — seqs 85, 88 |

---

## 13. Skip list (TPG flow control — no OTM step)

| TXT fn | Reason |
|--------|--------|
| `remark` | Comment only |
| `test` / `test_end` | TPG test header/footer |
| `tst_loop` | TPG retry-if-fail loop |
| `case` | TPG branch condition |
| `tst` | TPG pass/fail decision |
| `screen` / `ATP_SCR` | Operator display (`TE.H:207`) |
| `label` / `select` / `select_rd` | TPG branching |
| `set_attr` / `chng_tps` / `ai_start` | TPG configuration |
| `show_param` / `calculine` | Display/arithmetic on TPG variables |
| `StoreMes` / `CompParam` | Absorbed into preceding step output |
| `dummy` / `DUMY` / `DUMMY` / `ATP` | No-op placeholders |
| `set` / `get` / `get_read` | TPG variable assignment/read — no OTM equivalent |
| `beep` | Operator alert sound |
| `change_mod` / `return_mod` | TPG mode switching — no OTM equivalent |
| `dec_failur` | Explicit TPG failure — OTM handles via step criteria |

---

## 14. AddCaption2Report

All `DMM_READ` outputs and all `TSTCEU_COM` read-op outputs must have `AddCaption2Report=1`.
**Current status:** missing from all existing DB inserts — fix in `coabaz_to_db.py` before next batch.

---

## 15. Gap summary by priority

| Priority | Function | Seqs | CS status | What's needed |
|----------|----------|------|-----------|---------------|
| 🔴 | `MatrixDriver` hardware call | all | `// TODO` in MatrixDriver.cs | YAV card relay API |
| 🔴 | `MeasUntil` / `MEAS_UNTIL` | 85, 88 | `NotImplemented` | Retry loop with timeout |
| 🔴 | `CON_READ` | 40, 89 | `NotImplemented` | CON_MAT + RD_DIGITAL in one step |
| 🟡 | `CmpRdMsk` / `CMP_RD_MSK` | 39 | `NotImplemented` | RD_DIGITAL + AND mask + compare |
| 🟡 | `AoCalDc` / `AO_CAL_DC` | 88 | `NotImplemented` | AO calibration logic |
| 🟡 | `RS422_TXD` | several | `NotImplemented` | RS422 transmit protocol |
| 🟢 | `ConVref` / `CON_VREF` | 6 | not in any file | Enable Vref — probably MatrixFunctions |
| 🟢 | `DisConRsl` / `DISCON_RSL` | 6 | not in any file | Like DISCON_RO |
| 🟢 | `CON_DO_10` | several | `NotImplemented` | Digital output 10 connect |
| 🟢 | `ConPsHp` TODO | several | `// TODO` inside | YAV relay connector hookup |
| 🟢 | Resolver `DISCON_RO` / `SIM_SHAFT` | several | `// TODO` inside | Elbit resolver API |
