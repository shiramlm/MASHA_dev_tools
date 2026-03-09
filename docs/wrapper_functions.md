# MASHA Wrapper Functions - Complete Inventory

## Status Legend
- ✅ **IMPL** = Fully implemented with hardware calls
- ⬜ **STUB** = Method exists with correct signature, body is `TODO`
- ❌ **PENDING** = No C# method exists yet (`wrapper_pending` in function_mapping.json)

## Hardware Drivers

| Driver | Class | Connection | DLL | Status |
|--------|-------|------------|-----|--------|
| DMM | `Bk5490cDmm` | TCP/IP (ip, port, timeout) | BK5490C_DMM_Driver.dll | Available |
| Power Supply | `ITECH2700TcpDriver` | TCP/IP (ip, port, timeout) | ITECH2700_Driver.dll | Available |
| Oscilloscope | `BK2565B_Driver` | TCP/IP (ip, port, timeout) | BK2565_SCOPE_Driver.dll | Available |
| NI AO/Counter | `NationalInstruments.DAQmx` | PCI (DAQmx API) | NationalInstruments.DAQmx.dll | Target only |
| Relay card (YAV) | — | — | — | **Removed** (not available) |

---

## 1. MatrixFunctions.cs
**Class:** `MASHA_Wrapper.MatrixFunctions`
**Hardware:** Relay card (currently unavailable — YAV removed)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | CON | `void CON(string device)` | ⬜ STUB | 217 | Single relay ON. SetRelay is TODO (no relay driver) |
| 2 | DISCON | `void DISCON(string device)` | ⬜ STUB | 132 | Single relay OFF. SetRelay is TODO |
| 3 | CON_MAT | `void CON_MAT(string device, string pin1, string pin2)` | ✅ IMPL | ~50 | Connect instrument (DMM-1, SCOPE) to pin pair through switching matrix |
| 4 | DISCON_MAT | `void DISCON_MAT(string device, string pin1, string pin2)` | ✅ IMPL | ~20 | Disconnect pin pair from matrix |

**Note:** CON/DISCON were implemented with YAV card, now reverted to stubs. CON_MAT/DISCON_MAT use MatrixDriver directly.

---

## 2. DmmFunctions.cs
**Class:** `MASHA_Wrapper.DmmFunctions`
**Hardware:** BK5490C DMM (TCP/IP)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | DMM_SETUP | `void DMM_SETUP(string mode, string range, string resolution)` | ✅ IMPL | ~50 | Configure DMM mode. Modes: VDC, VAC, R-2-WIRES, R-4-WIRES, IDC, IAC, FREQ, CONT. Range: AUTO-DMM or numeric (100K, 10M). Resolution: LOW/MID/HIGH → NPLC 1/10/100 |
| 2 | DMM_READ | `double DMM_READ()` | ✅ IMPL | ~60 | Read measurement. **Return-value function** (`<-- RetVal`). Uses mode set by DMM_SETUP. Includes SettleDelay from Config.ini |

---

## 3. PowerSupplyFunctions.cs
**Class:** `MASHA_Wrapper.PowerSupplyFunctions`
**Hardware:** ITECH2700 (TCP/IP)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | CON_PS_HP | `void CON_PS_HP(string voltage, string connection, string reference, string currentLimit)` | ✅ IMPL | 28 | Connect high-power PS. Parses "24V"→24, "4A"→4. Uses channel 1 |
| 2 | DCON_PS_HP | `void DCON_PS_HP()` | ✅ IMPL | ~30 | Disconnect HP PS (output OFF, channel 1) |
| 3 | CON_PS | `void CON_PS(string supply_name, double voltage)` | ✅ IMPL | varies | Connect PS channel at voltage |
| 4 | CON_PS | `void CON_PS(string supply_name)` | ✅ IMPL | varies | Overload: uses default voltage from Config.ini `[PS_VOLTAGE]` |
| 5 | DCON_PS | `void DCON_PS(string supply)` | ✅ IMPL | ~15 | Disconnect PS channel (output OFF) |
| 6 | PS_V_SET | `void PS_V_SET(string voltage)` | ✅ IMPL | DEMO | Set HP PS voltage |
| 7 | PS_I_SET | `void PS_I_SET(string current)` | ✅ IMPL | DEMO | Set HP PS current limit |
| 8 | PS_READ | `void PS_READ(string param, out double result)` | ✅ IMPL | DEMO | Read PS V/I. **Out-param** (Name=`result`, Type=`Double&`) |

### Resolver stubs (should move to separate class — uses NI PCIe-6738, not ITECH2700)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 9 | RO_SET | `void RO_SET(string resolver, string voltage, string angle)` | ⬜ STUB | 75 | Set resolver sim output |
| 10 | CON_VREF | `void CON_VREF(string resolver, string reference, string enable)` | ⬜ STUB | 17 | Connect ref voltage to resolver |
| 11 | CON_DO_10 | `void CON_DO_10(string param1, string param2)` | ⬜ STUB | 5 | Connect 10V interface to UUT |
| 12 | CON_10V | `void CON_10V(string connector)` | ⬜ STUB | 0 | **Unused** |
| 13 | DISCON_10V | `void DISCON_10V(string connector)` | ⬜ STUB | 0 | **Unused** |

---

## 4. ScopeFunctions.cs
**Class:** `MASHA_Wrapper.ScopeFunctions`
**Hardware:** BK2565B Oscilloscope (TCP/IP via `BK2565B_Driver`)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | SCOP_SETUP | `void SCOP_SETUP(string channel, string voltageRange, string timeBase, string coupling)` | ✅ IMPL | 14 | Configure scope channel |
| 2 | SCOP_READ | `double SCOP_READ(string channel, string measureType, string threshold, string edge)` | ✅ IMPL | 26 | Read measurement. **Return-value** (`<-- RetVal`). Types: FREQ, PWID, NWID, DUTY, VTOP, VBASE, VRMS, TIME |
| 3 | START_SCOP | `void START_SCOP(string channel, string triggerLevel, string triggerSlope)` | ✅ IMPL | 9 | Start acquisition + trigger |

---

## 5. DigitalFunctions.cs
**Class:** `MASHA_Wrapper.DigitalFunctions`
**Hardware:** Relay card (currently unavailable — YAV removed)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | WR_DIGITAL | `void WR_DIGITAL(string pin, string value, string bitCount="1")` | ⬜ STUB | 163 | Write digital 0/1 to pin. Was YAV-based, now stub |

---

## 6. ServoFunctions.cs
**Class:** `MASHA_Wrapper.ServoFunctions`
**Hardware:** NI PCIe-6738 (SERVO_GAIN, SERVO_CAL) + Relay card (SERVO_MUX — unavailable)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | SERVO_MUX | `void SERVO_MUX(string mux1, string mux2="", string mux3="", string mux4="")` | ⬜ STUB | 62 | Connect 1-4 MUX relays. Was YAV-based, now stub |
| 2 | SERVO_GAIN | `void SERVO_GAIN(string channel, string gain)` | ✅ IMPL | ~20 | Set servo gain via AO. Calls `HardwareManager.WriteAoVoltage()` |
| 3 | SERVO_CAL | `void SERVO_CAL(string channel, string param1, string param2)` | ✅ IMPL | ~20 | Servo calibration via AO. Calls `HardwareManager.WriteAoVoltage()` twice (start→end) |

---

## 7. AnalogOutputFunctions.cs
**Class:** `MASHA_Wrapper.AnalogOutputFunctions`
**Hardware:** NI PCIe-6738 (via HardwareManager DAQmx methods)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | CON_AO_DC | `void CON_AO_DC(string channel, string voltage)` | ✅ IMPL | 171 | Connect DC AO. Calls `HardwareManager.WriteAoVoltage()` |
| 2 | AO_SET | `void AO_SET(string pin, string voltage)` | ✅ IMPL | 159 | Set AO voltage on pin. Calls `HardwareManager.WriteAoVoltage()` |
| 3 | DCON_AO_DC | `void DCON_AO_DC(string channel)` | ✅ IMPL | 13 | Disconnect DC AO. Calls `HardwareManager.StopAoChannel()` |
| 4 | CON_AO_AC | `void CON_AO_AC(string amplitude, string frequency)` | ✅ IMPL | 2 | Generate AC sine waveform. Calls `HardwareManager.WriteAoWaveform()` |
| 5 | DCON_AO_AC | `void DCON_AO_AC(string channel)` | ✅ IMPL | 2 | Stop AC waveform. Calls `HardwareManager.StopAoChannel()` |

**Note:** Wrapper code is complete. Hardware calls go through HardwareManager DAQmx methods (available on target machine only).

---

## 8. CounterFunctions.cs
**Class:** `MASHA_Wrapper.CounterFunctions`
**Hardware:** NI PCIe-6738 (via HardwareManager DAQmx methods)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | TC_SETUP | `void TC_SETUP(string mode, string levelA, string levelB, string programCode)` | ✅ IMPL | 4 | Setup counter. Calls `HardwareManager.SetupCounter()` |
| 2 | TC_READ | `void TC_READ(out double result)` | ✅ IMPL | 1 | Read counter. **Out-param**. Calls `HardwareManager.ReadCounter()` |
| 3 | SET_DG_PLS | `void SET_DG_PLS(string target, string bitCount="", string level="", string duration="")` | ✅ IMPL | 61 | Digital pulse via Counter Output. Calls `HardwareManager.GeneratePulse()` |

---

## 9. MeasurementFunctions.cs
**Class:** `MASHA_Wrapper.MeasurementFunctions`
**Hardware:** None (pure software logic)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | comp_param | `void comp_param(string expected, string toleranceType, string tolerance, string measured, out bool pass)` | ⬜ STUB | 371 | Compare measured vs expected within tolerance. **HIGH PRIORITY** |
| 2 | tst | `void tst(string variable, string expectedWithTolerance, out bool pass)` | ⬜ STUB | ~60 | Test assertion with tolerance string |
| 3 | store_mes | `void store_mes(string device, string channel, string index, string variableName)` | ⬜ STUB | ~20 | Store measurement in named variable |

---

## 10. SystemFunctions.cs
**Class:** `MASHA_Wrapper.SystemFunctions`
**Hardware:** Mixed (comm interfaces, IDR reporting)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | RESET_COMM | `void RESET_COMM()` | ⬜ STUB | ~15 | Reset all communication interfaces |
| 2 | RESET | `void RESET(string mode)` | ⬜ STUB | ~15 | System reset |
| 3 | IdrClrFlg | `void IdrClrFlg(string label, string param2, string param3, string param4)` | ⬜ STUB | ~30 | Clear IDR flags |
| 4 | idr | `void idr(string label, string param2, string param3, string param4)` | ⬜ STUB | ~30 | Set IDR status |
| 5 | INIT_SLOOP | `void INIT_SLOOP()` | ⬜ STUB | ~10 | **NOT RELEVANT** — legacy, skip |

---

## 11. YahabFunctions.cs
**Class:** `MASHA_Wrapper.YahabFunctions`
**Hardware:** YAHAB card (GPATS/FPGA communication)

| # | Function | Signature | Status | Uses | Description |
|---|----------|-----------|--------|------|-------------|
| 1 | TST_YAHAB | `void TST_YAHAB(string command, string address, string value, string direction, out string result)` | ⬜ STUB | **1,404** | Register read/write. **Out-param** (result: string). **HIGHEST PRIORITY** |

---

## 12. Pending Functions (no .cs file yet)

### CalculationFunctions.cs (needed)

| # | Function | Uses | Description |
|---|----------|------|-------------|
| 1 | calculate | **371** | **HIGH PRIORITY** — mathematical calculation, 4 params |

### CommunicationFunctions.cs (needed)

| # | Function | Uses | Description |
|---|----------|------|-------------|
| 1 | RS232_INIT | ? | Init RS-232 |
| 2 | RS232_ST | ? | RS-232 status |
| 3 | RS422_TXD | ? | RS-422 transmit |
| 4 | RS422-DIS | ? | RS-422 disconnect |
| 5 | INIT_SDLC | ? | Init SDLC comm |
| 6 | COMSLFTEST | ? | COMS loopback test |
| 7 | FLIR_TX_RX | ? | FLIR thermal TX/RX |

### GalFunctions.cs (needed)

| # | Function | Uses | Description |
|---|----------|------|-------------|
| 1 | INIT_GAL | ? | Initialize GAL |
| 2 | GALMASTR | ? | GAL master control |
| 3 | GALSLAVE | ? | GAL slave control |
| 4 | GAL_MEAS | ? | GAL measurement |
| 5 | BODE_GAL | ? | Bode plot for GAL |

### FifoFunctions.cs / ScuFunctions.cs (needed)

| # | Function | Uses | Description |
|---|----------|------|-------------|
| 1 | INIT_FIFO | ? | Init FIFO buffer |
| 2 | START_FIFO | ? | Start FIFO |
| 3 | STOP_FIFO | ? | Stop FIFO |
| 4 | INIT_SCU | ? | Init Signal Control Unit |
| 5 | SCU_in/out | ? | SCU I/O |

### ResolverFunctions.cs (needed — move from PowerSupplyFunctions)

| # | Function | Uses | Description |
|---|----------|------|-------------|
| 1 | CON_RO | ? | Connect resolver output |
| 2 | DISCON_RO | ? | Disconnect resolver output |
| 3 | CON_RSL | ? | Connect resolver signal line |
| 4 | DISCON_RSL | ? | Disconnect resolver signal line |
| 5 | READ_SHAFT | ? | Read shaft encoder |
| 6 | SIM_SHAFT | 0 | Simulate shaft. **Unused** |

### Other pending

| # | Function | Uses | Description |
|---|----------|------|-------------|
| 1 | RD_DIGITAL | ? | Read digital input → DigitalFunctions.cs |
| 2 | SPEC_INIT | 24 | Spectrum analyzer init |
| 3 | CON_READ | ? | Connect and read |
| 4 | COMPARE_RD | ? | Comparison read |
| 5 | BUZ_MST_RD | ? | Buzzer master read |
| 6 | BUZ_MST_WR | ? | Buzzer master write |
| 7 | RI_01_RD | ? | Read interface 01 |
| 8 | DUMPTIME | ? | Dump timing data |

---

## Summary

| File | Total | ✅ IMPL | ⬜ STUB | Blocked By |
|------|-------|---------|---------|------------|
| MatrixFunctions.cs | 4 | 2 | 2 | Relay card driver (CON/DISCON) |
| DmmFunctions.cs | 2 | 2 | 0 | — |
| PowerSupplyFunctions.cs | 13 | 8 | 5 | NI PCIe-6738 (resolver stubs) |
| ScopeFunctions.cs | 3 | 3 | 0 | — |
| DigitalFunctions.cs | 1 | 0 | 1 | Relay card driver |
| ServoFunctions.cs | 3 | 2 | 1 | Relay card (SERVO_MUX only) |
| AnalogOutputFunctions.cs | 5 | 5 | 0 | — (HardwareManager DAQmx on target) |
| CounterFunctions.cs | 3 | 3 | 0 | — (HardwareManager DAQmx on target) |
| MeasurementFunctions.cs | 3 | 0 | 3 | Software only |
| SystemFunctions.cs | 5 | 0 | 5 | Mixed |
| YahabFunctions.cs | 1 | 0 | 1 | GPATS/FPGA driver |
| **Totals (in .cs files)** | **43** | **25** | **18** | |
| ❌ Pending (no .cs) | **32** | — | — | Need new classes |
| **Grand Total** | **75** | **23** | **20+32** | |

### Implementation Priority (by usage count)

| Priority | Function | Uses | Status | Blocked By |
|----------|----------|------|--------|------------|
| 1 | TST_YAHAB | 1,404 | ⬜ STUB | GPATS/FPGA comm driver |
| 2 | comp_param | 371 | ⬜ STUB | Software only (no HW) |
| 3 | calculate | 371 | ❌ PENDING | Needs CalculationFunctions.cs |
| 4 | CON | 217 | ⬜ STUB | Relay card driver |
| 5 | WR_DIGITAL | 163 | ⬜ STUB | Relay card driver |
| 6 | DISCON | 132 | ⬜ STUB | Relay card driver |
| 7 | RO_SET | 75 | ⬜ STUB | NI PCIe-6738 |
| 8 | SERVO_MUX | 62 | ⬜ STUB | Relay card driver |
| 9 | tst | ~60 | ⬜ STUB | Software only |
| 10 | SPEC_INIT | 24 | ❌ PENDING | Unknown |

### Pending Drivers / Blockers
1. **Relay card** — blocks CON, DISCON, WR_DIGITAL, SERVO_MUX (YAV removed, need alternative)
2. **NI PCIe-6738** — AO/Counter wrapper done, SERVO_GAIN/SERVO_CAL done, HardwareManager DAQmx done (target only). Blocks resolver stubs only
3. **GPATS/FPGA comm** — blocks TST_YAHAB (1,404 uses)
