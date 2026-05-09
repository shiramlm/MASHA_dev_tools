# OTM Step Plans - Master Document

> Single source of truth for all OTM test step plans.
> Search by test number: ## Test NNN

**Tests with plans: 102** | Missing: 40 | Total: 142

## Index

### Plans included:
| Test | Name |
|------|------|
| 2 | Fault Code |
| 3 | Initialization |
| 4 | Initialization |
| 5 | ATP Start |
| 6 | Power Off (Resolver/Matrix Setup) |
| 10 | Power Off |
| 11 | Connect Cables |
| 12 | Initialization (Full Hardware Init) |
| 13 | Exit from Voltage |
| 16 | Initialization (Channel B) |
| 17 | Partial Test |
| 18 | Reset |
| 24 | CPU2 Interrupts (ELBIT Interrupt) |
| 28 | ELBIT Sequential Programming |
| 30 | CPU2 Control (CPU ELOP) |
| 31 | SCU Communication Channel |
| 32 | CPU1 Control (CPU ELBIT) |
| 35 | I/O-1 Discrete Inputs |
| 37 | Commander Aiming Communication |
| 38 | FIFO Communication to PLA |
| 39 | I/O-INT Outputs |
| 40 | D/A Card Outputs |
| 41 | DAC Measure Subroutine |
| 42 | D/A Card BIT |
| 43 | Write for DAC (Subroutine) |
| 44 | CPU1 Interrupts |
| 46 | DC Inputs to A/D |
| 50 | Gyro Elevation Transducer |
| 51 | Gyro Stabilization Speed Response |
| 52 | Reset Input Voltages (Subroutine) |
| 53 | Elevation Force Mode Error |
| 54 | Gyro Mirror Loop 1 |
| 55 | Azimuth Stabilization Speed Response |
| 56 | Azimuth Force Mode Error 1 |
| 57 | Azimuth Gyro Transducer |
| 59 | Reset Voltages (AZ Subroutine) |
| 66 | Mirror Tacho Channel |
| 67 | D/A 10V Test |
| 70 | Gyro Supply Voltage Resistance |
| 71 | GAL-B Communication |
| 72 | CPU2 Date |
| 79 | Gyro Azimuth BIT |
| 80 | Gyro Azimuth Transducer |
| 83 | Gyro Azimuth Input |
| 84 | Elevation Outputs |
| 85 | Elevation Drift Reset |
| 86 | Elevation Counter Offset |
| 87 | Elevation Force Response Speed |
| 89 | Gyro Mirror Loop 2 |
| 91 | Elevation Card Discrete |
| 93 | Azimuth Outputs |
| 94 | Azimuth Stabilization Response Speed |
| 95 | Azimuth Force Response Speed |
| 96 | Azimuth Counter Offset |
| 97 | Azimuth Force Mode Error 2 |
| 98 | Azimuth Resolver |
| 99 | Azimuth Card Discrete |
| 100 | Current Amplifier Discrete |
| 102 | Battery Test |
| 103 | DAC7 Line Test |
| 104 | Azimuth Force Mode Error 3 |
| 105 | Initialization (AZ Servo Loop Setup) |
| 125 | SDLC Communication Channel |
| 126 | CPU1:DSP Initialization |
| 127 | Initialization (DAC2 Reset Verification) |
| 128 | FIFO |
| 130 | Initialization (Memory Test) |
| 132 | Exit from Voltage (Firmware Programming: han_el_2) |
| 134 | Exit from Voltage (Firmware Programming: elbmanak) |
| 135 | Exit from Voltage (Firmware Programming: elomanak) |
| 136 | Exit from Voltage (Firmware Programming: ver4elbi) |
| 137 | Exit from Voltage (Firmware Programming: ver4elop) |
| 138 | Exit from Voltage (Firmware Programming: ver5elbi) |
| 139 | Exit from Voltage (Firmware Programming: ver5elop) |
| 140 | Exit from Voltage (Firmware Programming: ver6elbi) |
| 141 | Exit from Voltage (Firmware Programming: ver6elop) |
| 142 | Exit from Voltage (Firmware Programming: ver_1579) |

| 1 | Initialization |
| 7 | PTA Test Result Display |
| 8 | Identity Resistor Check |
| 9 | Test Result Display (Generic) |
| 14 | Retry on Measurement Failure |
| 15 | Test Loop with Result Display |
| 34 | I/O-2 Discrete Inputs |
| 47 | AO Subroutine (Analog Output D/A Test) |
| 48 | Resolvers Test (6-Channel) |
| 49 | Resolver Subroutine (Generic Single-Channel) |
| 58 | Elevation Current Amplifier |
| 60 | Azimuth Current Amplifier |
| 73 | Resolver Subroutine (Inverted Angles) |
| 78 | Gyro Elevation BIT |
| 82 | Gyro Initialization Input |
| 88 | COM_VEL_IN Input (Servo Stabilization) |
| 90 | Gyro Mirror Loop 3 (Servo D/A Calibration) |
| 92 | AZ Drift Reset (Azimuth Offset) |
| 106 | Servo D/A Auto-Zero Subroutine |
| 110 | I/O-1 Inputs (Port $108A/$1088/$108C/$108E/$1086) |
| 23 | D/A Reference Voltages |
| 64 | I/O-1 Outputs (Port $108A/$108C) |
| 65 | I/O-2 Outputs (Port $1090/$1092, RESET Circuit) |
| 69 | Gyro Supply Voltages |
| 75 | Gyro Discrete (Port $1190) |
### Missing plans (65):
**Locked - no plan needed (45):** 19 20 21 22 23 25 26 27 29 33 36 45 61 62 63 64 65 68 69 74 75 76 77 81 101 107 108 109 111 112 113 114 115 116 117 118 119 120 121 122 123 124 129 131 133
**Need plans (20):** 1 7 8 9 14 15 34 47 48 49 58 60 73 78 82 88 90 92 106 110

---

## Test 1 — Initialization

### Purpose
System initialization sequence. Resets communication, disconnects power supply, performs hardware reset,
clears IDR flags. Then runs ai_start (CLOSE CASE); if it fails, skips attribute/TPS change and exits.

### Steps: 8 | LocalVars: (none)

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 0 | RESET_COMM | MASHA_Wrapper.SystemFunctions | — | — | |
| 1 | DCON_PS_HP | MASHA_Wrapper.PowerSupplyFunctions | — | — | |
| 2 | RESET | MASHA_Wrapper.SystemFunctions | mode="4" | — | |
| 3 | IdrClrFlg | MASHA_Wrapper.SystemFunctions | label="CH A:Init", param2="EMPTY", param3="EMPTY", param4="EMPTY" | — | |
| 4 | ai_start | TestExecutive.SystemSteps (InfoMessage) | caption="CLOSE CASE", param="0" | RetVal: criteria OK (-99999999<=X<=999999999 INT) | |
| 5 | If | TestExecutive.SystemSteps | condition=Step 4 failed | — | case fail last -> L1-1 |
| 6 | ↳ InfoMessage (disabled) | TestExecutive.SystemSteps | caption="set_attr: main menu, usual run" | — | Legacy attribute setting |
| 7 | ↳ InfoMessage (disabled) | TestExecutive.SystemSteps | caption="chng_tps: .., 325" | — | Legacy TPS change |
| 8 | EndIf | TestExecutive.SystemSteps | — | — | L1-1 target |

### Notes
- Line 5 (remark): separator, skipped (DiagnosticRemark only).
- `ai_start` is an OTM-internal function (CLOSE CASE check). Implemented as InfoMessage with OK criteria to capture pass/fail.
- `set_attr` and `chng_tps` are legacy OTM flow functions with no direct equivalent; rendered as disabled InfoMessage steps. They only execute if ai_start passes (inside If block).
- The If/EndIf block implements the forward `case fail last LABEL L1-1` pattern: if ai_start failed, skip to EndIf (label L1-1).

---

---

## Test 2 -- Fault Code
### Purpose: Error code display/selection (OTM flow control utility)
### Steps: 0 | LocalVars: none

All lines are `screen NO STOP` (skipped), `select` (otm_flow), and `select_rd` (otm_flow).
These are OTM built-in flow control functions with no DLL calls.

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|

(No OTM DLL steps -- entire test is OTM flow control: select/select_rd for error code routing.)

### Notes
- `screen |NO STOP` on line 1 is skipped.
- `select` (12 lines) and `select_rd` (1 line) are OTM built-in flow control, not wrapper DLL calls.
- This test has zero wrapper steps.

---

---

## Test 3 -- Initialization
### Purpose: Initialize IDR flags and start automatic diagnostics
### Steps: 2 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | idr | MASHA_Wrapper.SystemFunctions.idr | channel="CH A", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 2 | ai_start | (OTM flow) | mode="AUTOMATIC", param="Exit Diagnostics" | -- | |

### Notes
- Line 2 `set |ATP/PART |ATP` -- string SetValue absorbed: ATP/PART only used as internal variable, not consumed by any subsequent wrapper function in this test. Skipped per rule 4.
- Line 3 `screen 51 |NO STOP` -- skipped (NO STOP).
- Line 4 `ai_start` is OTM built-in flow control.
- Hebrew: "אתחול" = Init, "סיום אבחון" = "Exit Diagnostics".

---

---

## Test 4 -- Initialization
### Purpose: Initialize IDR flags and start manual diagnostics
### Steps: 2 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | idr | MASHA_Wrapper.SystemFunctions.idr | channel="CH A", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 2 | ai_start | (OTM flow) | mode="MANUAL", param="0" | -- | |

### Notes
- Line 2 `set |ATP/PART |ATP` -- absorbed (rule 4).
- Line 3 `screen 51 |NO STOP` -- skipped.
- Line 5 `dummy` -- skipped.

---

---

## Test 5 -- ATP Start
### Purpose: Reset communication and start result display
### Steps: 3 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | RESET_COMM | MASHA_Wrapper.SystemFunctions.RESET_COMM | -- | -- | |
| 2 | RESET | MASHA_Wrapper.SystemFunctions.RESET | mode="RESET NO.4" | -- | |
| 3 | ai_start | (OTM flow) | mode="RESULT", param="0" | -- | |

### Notes
- Line 1 `screen |ATP START |NO STOP` -- skipped.
- Line 4 `set |ATP/PART |ATP` -- absorbed (rule 4).

---

---

## Test 6 -- Power Off (Resolver/Matrix Setup)
### Purpose: Disconnect resolver, set digital outputs, configure resolver connections and cases
### Steps: 16 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | DISCON_RO | MASHA_Wrapper.ResolverFunctions.DISCON_RO | -- | -- | |
| 2 | beep | (OTM flow) | -- | -- | |
| 3 | WR_DIGITAL | MASHA_Wrapper.DigitalFunctions.WR_DIGITAL | pin="L-11", value="", direction="" | -- | |
| 4 | SET_DG_PLS | MASHA_Wrapper.CounterFunctions.SET_DG_PLS | target="LD-01-06" | -- | |
| 5 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | param1="L-01-02" | -- | |
| 6 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | -- | -- | |
| 7 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | param1="L-01-02" | -- | |
| 8 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | -- | -- | |
| 9 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | -- | -- | |
| 10 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | param1="L-01-02" | -- | |
| 11 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | -- | -- | |
| 12 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | param1="L-01-02" | -- | |
| 13 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | param1="L-01-02" | -- | |
| 14 | CON_VREF | MASHA_Wrapper.PowerSupplyFunctions.CON_VREF | -- | -- | |
| 15 | DISCON | MASHA_Wrapper.MatrixFunctions.DISCON | -- | -- | |
| 16 | CON_RO | MASHA_Wrapper.ResolverFunctions.CON_RO | param1="L-02-01" | -- | |

### Notes
- `case` lines (13-21) are OTM flow control, handled by OTM case/branching mechanism, not DLL steps.
- `beep` is OTM built-in.
- This test is all hardware setup (relay routing, resolver connections) with no measurement steps.
- 9 `case` entries omitted from DLL step table (OTM flow).

---

---

## Test 7 — PTA Test Result Display

### Purpose
Displays PTA test result to the operator. If the previous test passed, shows "ATP OK" prompt;
if it failed, shows "ATP FAIL" prompt. Then runs idr (exit from voltage) and sets ATP/PART variable.

### Steps: 8 | LocalVars: ATP/PART

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 0 | If | TestExecutive.SystemSteps | condition=previous test failed | — | case fail last -> L7-1 |
| 1 | ↳ GoTo | TestExecutive.SystemSteps | target=L7-1 (Pos 5) | — | Jump to fail branch |
| 2 | EndIf | TestExecutive.SystemSteps | — | — | |
| 3 | InfoMessage (IN KEY) | TestExecutive.SystemSteps | caption="ATP OK", body="PTA test passed successfully", type=IN KEY | — | Operator press key |
| 4 | GoTo | TestExecutive.SystemSteps | target=L7-2 (Pos 7) | — | case uncond -> skip fail branch |
| 5 | InfoMessage (IN KEY) | TestExecutive.SystemSteps | caption="ATP FAIL", body="PTA test failed", type=IN KEY | — | L7-1 target: fail branch |
| 6 | idr | MASHA_Wrapper.SystemFunctions | label="Exit from Voltage", param2="EMPTY", param3="EMPTY", param4="EMPTY" | — | L7-2 target: merge point |
| 7 | SetValue | TestExecutive.SystemSteps | variable="ATP/PART", value="PART. TEST" | — | Set test mode indicator |

### Notes
- Lines 1, 3, 7, 11 (remarks): separators, skipped.
- Lines 4, 8 (remarks): Hebrew text ("PTA test passed"/"PTA test failed") — skipped as standalone remarks; context folded into InfoMessage body.
- `set ATP/PART = PART. TEST` (line 14): per Rule 2 (String SetValue), this is a standalone variable assignment. Since `tst` does not follow it in this test, it becomes a SetValue step. Per validation rules, `set` with a STRING value that is NOT immediately consumed by a function input becomes a SetValue step.
- `idr` label "Exit from Voltage" is the English translation of Hebrew "yetzia mi-metah".
- Flow control: classic pass/fail If-GoTo-EndIf with unconditional GoTo to skip the fail branch.

---

---

## Test 8 — Identity Resistor Check

### Purpose
Reads the UUT identity resistor via 2-wire resistance measurement. If the resistance is outside
79,000-81,000 Ohm (R-IDENT tolerance), shows "WRONG ITA" error and sets attribute to return to main screen.

### Steps: 8 | LocalVars: (none)

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 0 | DMM_SETUP | MASHA_Wrapper.DmmFunctions | mode="R-2-WIRES", range="AUTO-DMM", resolution="MID" | — | |
| 1 | Wait | TestExecutive.SystemSteps | duration=100ms | — | |
| 2 | CON_MAT | MASHA_Wrapper.MatrixFunctions | device="DMM-1", pin1="IDENT_1", pin2="IDENT_2" | — | |
| 3 | DMM_READ | MASHA_Wrapper.DmmFunctions | — | RetVal: 79000<=X<=81000 OHM, DisplayName="R-IDENT", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | R-IDENT |
| 4 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions | device="DMM-1", pin1="IDENT_1", pin2="IDENT_2" | — | |
| 5 | If | TestExecutive.SystemSteps | condition=Step 3 failed | — | case fail SCR WRONG ITA |
| 6 | ↳ InfoMessage | TestExecutive.SystemSteps | caption="WRONG ITA", body="Wrong ITA type detected", type=IN KEY | — | Error screen on fail |
| 7 | EndIf | TestExecutive.SystemSteps | — | — | |
| 8 | InfoMessage (disabled) | TestExecutive.SystemSteps | caption="set_attr: ch main SC, MAIN SCR" | — | Legacy attribute setting |

### Notes
- No remarks in this test file to propagate as DiagnosticRemark.
- DMM_READ tolerance "R-IDENT" resolved from tolerance_mapping.json: lower=79000, upper=81000, units=OHM.
- `case fail SCR WRONG ITA` (line 6): the SCR type means "show screen on fail". Translated to If(failed) with InfoMessage inside.
- `set_attr` (line 7): legacy attribute, rendered as disabled InfoMessage after the If block.
- DisplayName for DMM_READ: "R-IDENT" (no remark precedes it, so use the tolerance name as fallback).
- Pins IDENT_1 and IDENT_2 are logical names in Config.ini (identity resistor on adapter).

---

---

## Test 9 — Test Result Display (Generic)

### Purpose
Generic measurement result display utility. Identical pattern to Test 7 but with "MEAS OK" / "MEAS FAIL"
messages. No idr call or variable assignment at the end.

### Steps: 6 | LocalVars: (none)

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 0 | If | TestExecutive.SystemSteps | condition=previous test failed | — | case fail last -> L9-1 |
| 1 | ↳ GoTo | TestExecutive.SystemSteps | target=L9-1 (Pos 4) | — | Jump to fail branch |
| 2 | EndIf | TestExecutive.SystemSteps | — | — | |
| 3 | InfoMessage (IN KEY) | TestExecutive.SystemSteps | caption="MEAS OK", body="Measurement passed successfully", type=IN KEY | — | Operator press key |
| 4 | GoTo | TestExecutive.SystemSteps | target=L9-2 (Pos 6) | — | case uncond -> skip fail branch |
| 5 | InfoMessage (IN KEY) | TestExecutive.SystemSteps | caption="MEAS FAIL", body="Measurement failed", type=IN KEY | — | L9-1 target: fail branch |
| 6 | (End) | — | — | — | L9-2 target: merge point |

### Notes
- Lines 1, 3, 7, 11 (remarks): separators, skipped.
- Lines 4, 8 (remarks): Hebrew text ("test passed"/"test failed") — skipped; context folded into InfoMessage body text.
- This test is purely flow control with InfoMessage prompts. No DLL calls, no measurements.
- Flow pattern is identical to Test 7's pass/fail branch: If(failed)->GoTo fail, EndIf, show OK, GoTo merge, [fail label] show FAIL, [merge label] end.
- Unlike Test 7, there is no idr call or set variable at the end — the test simply merges and exits.

---

---

## Test 10 -- Power Off
### Purpose: Reset, disconnect power supply, clear IDR flags for power-off sequence
### Steps: 7 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | RESET_COMM | MASHA_Wrapper.SystemFunctions.RESET_COMM | -- | -- | |
| 2 | DCON_PS_HP | MASHA_Wrapper.PowerSupplyFunctions.DCON_PS_HP | -- | -- | |
| 3 | RESET | MASHA_Wrapper.SystemFunctions.RESET | mode="4" | -- | |
| 4 | DISCON | MASHA_Wrapper.MatrixFunctions.DISCON | device="+5V(PS-02)" | -- | |
| 5 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | channel="A", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 6 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | channel="B", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 7 | (dummy) | -- | -- | -- | skipped |

### Notes
- Line 1 `screen |NO STOP` -- skipped.
- Line 7 `dummy` -- skipped. Actual step count = 6.
- Hebrew in IdrClrFlg: "אתחול" = "Init", "יציה ממתח" = "Exit from Voltage".
- IdrClrFlg line 6: channel text "A :אתחול" cleaned to channel="A", flag1="Init".
- IdrClrFlg line 7: channel text "B :אתחול" cleaned to channel="B", flag1="Init".

---

---

## Test 11 -- Connect Cables
### Purpose: Operator prompt to connect cables
### Steps: 1 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | InfoMessage | (SystemSteps) | Caption="CON CABLES", Body="Connect test cables" | -- | screen IN KEY |

### Notes
- `screen |CON CABLES |IN KEY` maps to InfoMessage (operator prompt, waits for key press).

---

---

## Test 12 -- Initialization (Full Hardware Init)
### Purpose: Full system initialization -- reset, digital config, servo loop init, power supply, GAL communication, YAHAB built-in test delay
### Steps: 23 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | RESET | MASHA_Wrapper.SystemFunctions.RESET | mode="RESET NO.4" | -- | |
| 2 | WR_DIGITAL | MASHA_Wrapper.DigitalFunctions.WR_DIGITAL | pin="SET A", value="1", direction="0" | -- | |
| 3 | RESET_COMM | MASHA_Wrapper.SystemFunctions.RESET_COMM | -- | -- | |
| 4 | RS422-DIS | MASHA_Wrapper.SerialFunctions.RS422_DIS | -- | -- | |
| 5 | DISCON | MASHA_Wrapper.MatrixFunctions.DISCON | device="J5-12" | -- | FIFO: MREQ_IN <-> SREQ_IN |
| 6 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="L-01-01" | -- | |
| 7 | INIT_SLOOP | MASHA_Wrapper.SystemFunctions.INIT_SLOOP | -- | -- | Init for SERVO-LOOP card |
| 8 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="J2-25-40" | -- | System ON/OFF SWITCH - ON |
| 9 | CON_PS_HP | MASHA_Wrapper.PowerSupplyFunctions.CON_PS_HP | voltage="24V", sense="V-4Hi/4Lo", ground="V/GND", current="4A" | -- | Power supply |
| 10 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="+5V(PS-02)" | -- | |
| 11 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | Connect communication GAL |
| 12 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="A+:CON/DIS" | -- | |
| 13 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="A-:CON/DIS" | -- | |
| 14 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 15 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="B+:CON/DIS" | -- | |
| 16 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 17 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="B-:CON/DIS" | -- | |
| 18 | Wait | (SystemSteps) | duration=3, unit=SEC | -- | |
| 19 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | Delay for BUILT-IN test of YAHAB |
| 20 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |
| 21 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |
| 22 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |
| 23 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |
| 24 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |

### Notes
- Line 1 `screen |NO STOP` -- skipped.
- Line 41 `screen 50 |NO STOP` -- skipped.
- All `remark` lines accumulated into DiagnosticRemark on next non-remark step.
- Pin cleaning: `A-J5/12` -> `J5-12`, `A-J2/25-40` -> `J2-25-40`.
- 6 consecutive `delay SEC 5` (lines 34-39) = 30 seconds total for YAHAB built-in test.
- Actual step count = 24 (including 8 Wait steps).

---

---

## Test 13 -- Exit from Voltage
### Purpose: Reset communication, disconnect power supply, clear IDR flags
### Steps: 6 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | RESET_COMM | MASHA_Wrapper.SystemFunctions.RESET_COMM | -- | -- | |
| 2 | DCON_PS_HP | MASHA_Wrapper.PowerSupplyFunctions.DCON_PS_HP | -- | -- | |
| 3 | RESET | MASHA_Wrapper.SystemFunctions.RESET | mode="4" | -- | |
| 4 | DISCON | MASHA_Wrapper.MatrixFunctions.DISCON | device="+5V(PS-02)" | -- | |
| 5 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | channel="A", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 6 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | channel="B", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |

### Notes
- Line 1 `screen |NO STOP` -- skipped ("Exit from Voltage" display).
- Line 8 `dummy` -- skipped.
- Nearly identical to Test 10.

---

---

## Test 14 — Retry on Measurement Failure

### Purpose
Operator retry utility subroutine. When a measurement fails (due to ambiguity or operator error),
asks the operator if they want to retry. If YES, decrements the failure counter (forgiving the failure)
and sets a "retry" flag. The caller checks this flag to decide whether to re-run.

### Steps: 7 | LocalVars: again

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 0 | SetValue | TestExecutive.SystemSteps | variable="again", value="no retry" | — | Initialize flag (Hebrew "lo lachzor" = no retry) |
| 1 | InfoMessage (Y/N) | TestExecutive.SystemSteps | caption="Retry?", body="Retry measurement?", type=Y/N | — | Operator yes/no prompt |
| 2 | If | TestExecutive.SystemSteps | condition=answer==0 (NO) | — | case MEAS=PAR 4 -> L14-1 |
| 3 | ↳ GoTo | TestExecutive.SystemSteps | target=L14-1 (Pos 6) | — | Skip retry setup if NO |
| 4 | EndIf | TestExecutive.SystemSteps | — | — | |
| 5 | SetValue | TestExecutive.SystemSteps | variable="again", value="retry" | — | Set retry flag (Hebrew "lachzor" = retry). dec_failur absorbed. |
| 6 | GetValue | TestExecutive.SystemSteps | variable="again" | RetVal: criteria OK (-99999999<=X<=999999999 INT) | L14-1 target: read flag |

### Notes
- Lines 1-4 (remarks): description of retry logic in Hebrew, skipped.
- Lines 8-10 (remarks): Hebrew explanation, skipped.
- `set again = "no retry"` (line 5): Hebrew "la lachzor" translated to "no retry". Per Rule 2, this is a standalone SetValue because the value is not immediately consumed by a function input.
- `screen "Retry?" Y/N` (line 6): Y/N type InfoMessage. The Hebrew "?lachzor" translates to "Retry?".
- `case MEAS=PAR 4 LABEL L14-1 0` (line 7): checks if the Y/N answer equals 0 (NO). If NO, jumps to L14-1 skipping the retry setup.
- `dec_failur 1` (line 11): absorbed into the flow — it forgives the previous failure counter increment. No separate OTM step; the dec_failur effect is noted on the SetValue step that follows it.
- `set again = "retry"` (line 12): Hebrew "lachzor" = "retry". Sets the flag so the caller knows to re-run.
- `tst again` (line 14): per validation rules, `tst` maps to GetValue. Reads the "again" variable with OK criteria (always passes — the caller interprets the value).
- `return 2` (line 15): end of subroutine, not rendered as an OTM step (OTM handles test boundaries).
- The `set` on line 5 initializes "again" to "no retry", and if the operator says YES, line 12 overwrites it to "retry". The `tst` at line 14 reads whichever value was set.

---

## Summary

| Test | Name | Steps | DLL Calls | Flow Steps | Measurements |
|------|------|-------|-----------|------------|--------------|
| 1 | Initialization | 8 | 4 (RESET_COMM, DCON_PS_HP, RESET, IdrClrFlg) | 4 (ai_start, If/EndIf, 2x InfoMessage) | 0 |
| 7 | PTA Test Result Display | 8 | 1 (idr) | 7 (If/GoTo/EndIf, 2x InfoMessage, GoTo, SetValue) | 0 |
| 8 | Identity Resistor Check | 8 | 4 (DMM_SETUP, CON_MAT, DMM_READ, DISCON_MAT) | 4 (Wait, If/EndIf, 2x InfoMessage) | 1 (R-IDENT: 79000-81000 OHM) |
| 9 | Test Result Display (Generic) | 6 | 0 | 6 (If/GoTo/EndIf, 2x InfoMessage, GoTo) | 0 |
| 14 | Retry on Measurement Failure | 7 | 0 | 7 (2x SetValue, InfoMessage Y/N, If/GoTo/EndIf, GetValue) | 0 |

### Tolerances Used
| Name | Lower | Upper | Units | Used In |
|------|-------|-------|-------|---------|
| OK | -99999999 | 999999999 | INT | Test 1 (ai_start), Test 14 (tst again) |
| R-IDENT | 79000 | 81000 | OHM | Test 8 (DMM_READ) |

### Devices & Pins
| Test | Devices | Pins |
|------|---------|------|
| 8 | DMM-1 | IDENT_1, IDENT_2 |

---

## Test 15 -- Test Loop with Result Display

**Purpose:** Test loop controller with pass/fail display. Checks if currently in a loop, checks test mode (ATP vs PART), and displays appropriate result message. Multi-branch dispatcher with nested If/Else.

**LocalVars:** none (tst_loop and ATP/PART are OTM system/global variables)

**Flow Control:** multi-branch dispatcher (nested If/Else, 3 labels: L15-1, L15-2, L15-3)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | OTM flow | -- | GetValue | tst_loop | | | | OK: -99999999<=X<=999999999 INT | | Read loop state; tst_loop is OTM built-in |
| 2 | Flow | If | -- | step 1 result == "not in loop" | | | | -- | | case MEAS=PAR 4 LABEL L15-1 |
| 3 | Flow | ↳ GoTo L15-1 | -- | | | | | -- | | Jump to mode check |
| 4 | Flow | EndIf | -- | | | | | -- | | |
| 5 | Flow | If | -- | step 1 result < "end of loop" | | | | -- | | case MEAS/PAR 4 LABEL L15-3 |
| 6 | Flow | ↳ GoTo L15-3 | -- | | | | | -- | | Jump to exit |
| 7 | Flow | EndIf | -- | | | | | -- | | |
| 8 | Flow | **[L15-1]** | -- | | | | | -- | | label L15-1: mode check entry |
| 9 | OTM flow | -- | GetValue | ATP/PART | | | | OK: -99999999<=X<=999999999 INT | | tst ATP/PART: read test mode |
| 10 | Flow | If | -- | step 9 result == "ATP" | | | | -- | | case MEAS=PAR 4 LABEL L15-3 |
| 11 | Flow | ↳ GoTo L15-3 | -- | | | | | -- | | Skip display in ATP mode |
| 12 | Flow | EndIf | -- | | | | | -- | | |
| 13 | Flow | If | -- | step 9 failed | | | | -- | | case fail last LABEL L15-2 |
| 14 | Flow | ↳ GoTo L15-2 | -- | | | | | -- | | Jump to fail branch |
| 15 | Flow | EndIf | -- | | | | | -- | | |
| 16 | InfoMessage | SystemSteps | InfoMessage | Caption="MEAS OK" | Body="Measurement passed" | IN KEY | | -- | Test passed | screen MEAS OK, IN KEY |
| 17 | Flow | GoTo L15-3 | -- | | | | | -- | | case uncond LABEL L15-3 |
| 18 | Flow | **[L15-2]** | -- | | | | | -- | | label L15-2: fail branch |
| 19 | InfoMessage | SystemSteps | InfoMessage | Caption="MEAS FAIL" | Body="Measurement failed" | IN KEY | | -- | Test failed | screen MEAS FAIL, IN KEY |
| 20 | Flow | **[L15-3]** | -- | | | | | -- | | label L15-3: exit/merge |
| 21 | -- | -- | (return) | | | | | -- | | return 2 |

**Notes:**
- Line 1 `tst_loop` is OTM built-in flow control (category=otm_flow). Maps to GetValue reading loop state.
- Lines 8-9, 12-13 are remarks (skipped) -- "Test passed" / "Test failed" in Hebrew.
- `tst ATP/PART` (line 5) reads the test mode variable set by earlier init tests.
- `case MEAS=PAR 4` = If (result == value), `case MEAS/PAR 4` = If (result < value), `case fail last` = If (previous failed), `case uncond` = unconditional GoTo.
- `return 2` ends the subroutine. This test is called as a subroutine from other tests.
- Hebrew: "לא בלולאה" = "not in loop", "סוף הלולאה" = "end of loop".
- Actual DLL step count: 0 (all flow control / InfoMessage).

---

---

## Test 16 -- Initialization (Channel B)
### Purpose: Full hardware init with CHAN-B GAL configuration
### Steps: 21 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | RESET | MASHA_Wrapper.SystemFunctions.RESET | mode="RESET NO.4" | -- | |
| 2 | WR_DIGITAL | MASHA_Wrapper.DigitalFunctions.WR_DIGITAL | pin="SET A", value="1", direction="0" | -- | |
| 3 | RESET_COMM | MASHA_Wrapper.SystemFunctions.RESET_COMM | -- | -- | |
| 4 | RS422-DIS | MASHA_Wrapper.SerialFunctions.RS422_DIS | -- | -- | |
| 5 | INIT_SLOOP | MASHA_Wrapper.SystemFunctions.INIT_SLOOP | -- | Init for SERVO-LOOP card |
| 6 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="J2-25-40" | -- | System ON/OFF SWITCH - ON |
| 7 | CON_PS_HP | MASHA_Wrapper.PowerSupplyFunctions.CON_PS_HP | voltage="24V", sense="V-4Hi/4Lo", ground="V/GND", current="4A" | -- | Power supply |
| 8 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="+5V(PS-02)" | -- | |
| 9 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 10 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |
| 11 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="A+:CON/DIS" | -- | Connect communication GAL |
| 12 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 13 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="A-:CON/DIS" | -- | |
| 14 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 15 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="B+:CON/DIS" | -- | |
| 16 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 17 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="B-:CON/DIS" | -- | |
| 18 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 19 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-B", target="YAHAB", mode="SLAVE" | -- | |
| 20 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 21 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | Delay for BUILT-IN test of YAHAB |
| 22 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |
| 23 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |
| 24 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |
| 25 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |
| 26 | Wait | (SystemSteps) | duration=5, unit=SEC | -- | |

### Notes
- Line 1 `screen |NO STOP` -- skipped.
- Line 38 `dummy` -- skipped.
- Differs from Test 12: CHAN-B instead of CHAN-A, no DISCON/CON for FIFO, INIT_GAL later in sequence.
- Actual step count = 26.

---

---

## Test 17 -- Partial Test
### Purpose: Set ATP mode to partial test
### Steps: 0 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|

(No OTM DLL steps.)

### Notes
- Line 1 `set |ATP/PART |PART. TEST` -- absorbed per rule 4 (ATP/PART is only used as internal variable).
- This test has zero wrapper steps. It is a system-level mode switch handled by OTM flow.

---

---

## Test 18 -- Reset
### Purpose: Execute hardware reset
### Steps: 1 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | RESET | MASHA_Wrapper.SystemFunctions.RESET | mode="RESET NO.4" | -- | |

### Notes
- Single-step test.

---

---

## Test 23 -- D/A Reference Voltages
### Purpose
Measures +10V and -10V D/A reference supplies on two pin groups, computes sum of each pair, and verifies symmetry within +/-20 mV. Two measurement blocks: Block 1 reads J6-05 (+10V) and J4-27 (-10V), sums them, checks +/-20mV. Block 2 reads J4-26 (+10V), re-uses the stored -10V value, sums them, checks +/-20mV again.

### Steps: 20 | LocalVars: measured H, measured L, MEASURED

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init (line 2) |
| 2 | DLL | MASHA_Wrapper | DMM_SETUP | VDC | AUTO-DMM | MID | | -- | | line 4 |
| 3 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 4 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | J6-05 | J6-17GND | | -- | +10V, METEO | line 9 |
| 5 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 6 | DLL (store_mes absorbed) | MASHA_Wrapper | DMM_READ | | | | | +10V: [9.98, 10.02] VOLT | +10V METEO | RetVal -> measured H (LocalVar); DisplayName="+10V METEO", Record=1, CompactReport=1, MinPhrase="NA" |
| 7 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | J6-05 | J6-17GND | | -- | | line 13 |
| 8 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | J4-27 | J6-17GND | | -- | -10V | line 15 |
| 9 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 10 | DLL (store_mes absorbed) | MASHA_Wrapper | DMM_READ | | | | | -10V: [-10.02, -9.98] VOLT | -10V | RetVal -> measured L (LocalVar); DisplayName="-10V" |
| 11 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | J4-27 | J6-17GND | | -- | | line 19 |
| 12 | SystemSteps | Math.Add | -- | measured H | measured L | MEASURED | | -- | +/-10V | calculate plus -> MEASURED |
| 13 | SystemSteps | GetValue | -- | MEASURED | | | | +/-20 mV: [-0.02, 0.02] VOLT | +/-10V | tst MEASURED; DisplayName="+/-10V" |
| 14 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | J4-26 | J6-17GND | | -- | +10V | line 25 |
| 15 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 16 | DLL (store_mes absorbed) | MASHA_Wrapper | DMM_READ | | | | | +10V: [9.98, 10.02] VOLT | +10V | RetVal -> measured H (LocalVar); DisplayName="+10V" |
| 17 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | J4-26 | J6-17GND | | -- | | line 29 |
| 18 | SystemSteps | Math.Add | -- | measured H | measured L | MEASURED | | -- | +/-10V | calculate plus -> MEASURED |
| 19 | SystemSteps | GetValue | -- | MEASURED | | | | +/-20 mV: [-0.02, 0.02] VOLT | +/-10V | tst MEASURED; DisplayName="+/-10V" |
| 20 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND (line 35) |

### Notes
- `screen 50 |NO STOP` (line 3) -- skipped (status display, no operator action).
- `store_mes` on lines 12, 18, 28 absorbed into DMM_READ output: RetVal linked to LocalVar (measured H or measured L).
- `tst MEASURED` (lines 22, 32) -> GetValue step with tolerance +/-20 mV: VarMins=-0.02, VarMaxs=0.02, Unit=VOLT.
- `calculate plus measured H measured L MEASURED` -> OTM Math.Add. Both blocks sum +10V and -10V readings to check symmetry.
- Block 2 (steps 14-19) re-uses `measured L` from Block 1 (the -10V reading persists as a LocalVar).
- Remark lines with separators (`---`, `***`) are skipped. Hebrew "standard results section" remark -> call UNCOND -> SubTest.

---

---

## Test 24 -- CPU2 Interrupts (ELBIT Interrupt)
### Purpose: Test ELBIT interrupt handling by writing/reading YAHAB memory and toggling digital lines
### Steps: 12 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | idr | MASHA_Wrapper.SystemFunctions.idr | channel="A", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 2 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D3", address="$2FF00", value="$0000", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Clean memory (WRITE) |
| 3 | WR_DIGITAL | MASHA_Wrapper.DigitalFunctions.WR_DIGITAL | pin="J2-56", value="1", direction="1" | -- | FIRETR~ |
| 4 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D9", address="0", value="0", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | WRITE |
| 5 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D2", address="$2FF00", value="$FFFF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | Check memory (READ) |
| 6 | WR_DIGITAL | MASHA_Wrapper.DigitalFunctions.WR_DIGITAL | pin="J2-56", value="1", direction="0" | -- | |
| 7 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D2", address="$2FF00", value="$FFFF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($2: $2<=$2 HEX) | Check memory (READ) |
| 8 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D3", address="$2FF00", value="$0000", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Clean memory (WRITE) |
| 9 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D2", address="$2FF00", value="$FFFF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | Check memory (READ) |
| 10 | WR_DIGITAL | MASHA_Wrapper.DigitalFunctions.WR_DIGITAL | pin="J2-56", value="1", direction="1" | -- | |
| 11 | InfoMessage | (SystemSteps) | Caption="Standard Section", Body="Start of section" | -- | call UNCOND |
| 12 | (end) | -- | -- | -- | |

### Notes
- Line 1 `test 19` -- skipped (test boundary).
- Line 3 `screen 50 |NO STOP` -- skipped.
- Remarks accumulated: "ELBIT INTERRUPT", "FIRETR~", "Clean memory", "Check memory" propagated as DiagnosticRemark.
- Pin cleaning: `A-J2/56` -> `J2-56`.
- TST_YAHAB $00D3 = WRITE (odd), $00D2 = READ (even), $00D9 = WRITE (odd).
- `call |UNCOND |Standard Section |Start of section |0` -> InfoMessage (param4=0, rule 2).
- Hebrew in call: "קטע סטנדרט" = "Standard Section", "התחלת הקטע" = "Start of section".
- Actual step count = 11 (excluding end marker).

---

---

## Test 28 -- ELBIT Sequential Programming
### Purpose: Firmware burn for ELBIT CPU via RS232 serial download
### Steps: 14 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | RESET | MASHA_Wrapper.SystemFunctions.RESET | mode="RESET NO.4" | -- | |
| 2 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="+5V(PS-02)" | -- | |
| 3 | InfoMessage | (SystemSteps) | Caption="UUT switch OFF", Body="Move UUT power switch to OFF (upper position)" | -- | screen 44 IN KEY |
| 4 | InfoMessage | (SystemSteps) | Caption="Burn ~270s", Body="After pressing key, firmware burn will take ~270 seconds" | -- | screen 81 IN KEY |
| 5 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="J7-22" | -- | LOAD_RUN_2 |
| 6 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="J1-27" | -- | TXDB_2 (RS232) |
| 7 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="J1-28" | -- | RXDA_2 (RS232) |
| 8 | CON_PS_HP | MASHA_Wrapper.PowerSupplyFunctions.CON_PS_HP | voltage="24V", sense="V-4Hi/4Lo", ground="V/GND", current="4A" | -- | UUT power supply |
| 9 | run | MASHA_Wrapper.SerialFunctions.run | program="dnldelbm", param1="0", param2="0", param3="0" | -- | Firmware burn |
| 10 | InfoMessage | (SystemSteps) | Caption="UUT switch ON", Body="Move UUT power switch to ON (lower position)" | -- | screen 49 IN KEY |
| 11 | DCON_PS_HP | MASHA_Wrapper.PowerSupplyFunctions.DCON_PS_HP | -- | -- | Disconnect PS |
| 12 | RESET | MASHA_Wrapper.SystemFunctions.RESET | mode="RESET NO.4" | -- | |
| 13 | DISCON | MASHA_Wrapper.MatrixFunctions.DISCON | device="+5V(PS-02)" | -- | |
| 14 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | channel="Exit Voltage", flag1="EMPTY", flag2="EMPTY", flag3="EMPTY" | -- | |
| 15 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | channel="A", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 16 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | channel="B", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |

### Notes
- Pin cleaning: `A-J7/22(SR` -> `J7-22`, `A-J1/27(SR` -> `J1-27`, `A-J1/28(SR` -> `J1-28`.
- Screen 44 = "UUT switch OFF", Screen 49 = "UUT switch ON", Screen 81 = "Burn ~270s" (from screen message table).
- `run |dnldelbm |0 |0 |0` -> SerialFunctions.run() for firmware download (rule 11).
- Hebrew remarks: "ספק מתח ל UUT" = "UUT power supply", "הפעלה של תוכנת צריבה" = "Start of burning software", "נתק מתח מה UUT" = "Disconnect voltage from UUT".
- IdrClrFlg line 24: "יציה ממתח" = "Exit Voltage".
- Actual step count = 16.

---

---

## Test 30 -- CPU2 Control (CPU ELOP)
### Purpose: Test ELOP CPU communication via YAHAB
### Steps: 4 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | idr | MASHA_Wrapper.SystemFunctions.idr | channel="A", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 2 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00C1", address="$0000", value="$00D0", direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (PASS-COM: 0<=X<=0 BULEAN) | CPU TEST |
| 3 | InfoMessage | (SystemSteps) | Caption="Standard Section", Body="Start of section" | -- | call UNCOND |
| 4 | (end) | -- | -- | -- | |

### Notes
- Line 1 `test 13` -- skipped.
- Line 3 `screen 50 |NO STOP` -- skipped.
- TST_YAHAB $00C1: direction=`-` indicates READ mode. Result=PASS-COM (tolerance: 0<=X<=0 BULEAN).
- Remarks: "CPU ELOP", "CPU TEST" propagated as DiagnosticRemark.
- `call |UNCOND |Standard Section |Start of section |0` -> InfoMessage.
- Actual step count = 3.

---

---

## Test 31 -- SCU Communication Channel
### Purpose: Test SCU (Serial Communication Unit) ports -- PORT_SARG and PORT_LASR -- via INIT_SCU, SCU_in/out, and YAHAB register reads
### Steps: 48 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | idr | MASHA_Wrapper.SystemFunctions.idr | channel="A", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 2 | push_param | (OTM flow) | p1="SCU-MASTER", p2="TX-to UUT", p3="CLOCK_2", p4="DATA_OUT 2" | -- | PORT_SARG (OUT_MINI) |
| 3 | push_param | (OTM flow) | p1="DATA_IN 6", p2="31.25 KHZ", p3="BIT9_OFF", p4="8 bits" | -- | |
| 4 | push_param | (OTM flow) | p1="INVERT", p2="EMPTY", p3="EMPTY", p4="EMPTY" | -- | |
| 5 | INIT_SCU | MASHA_Wrapper.ScuFunctions.INIT_SCU | -- | -- | |
| 6 | SCU_in/out | MASHA_Wrapper.ScuFunctions.SCU_in | direction="command", data="$8001", p3="EMPTY", p4="EMPTY" | Row1: result (OK: -99999999<=X<=999999999 INT) | |
| 7 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 8 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 9 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 10 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 11 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1040", value="$0003", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | WRITE |
| 12 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1060", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | WRITE |
| 13 | INIT_SCU | MASHA_Wrapper.ScuFunctions.INIT_SCU | -- | -- | |
| 14 | SCU_in/out | MASHA_Wrapper.ScuFunctions.SCU_in | direction="command", data="$8001", p3="EMPTY", p4="EMPTY" | Row1: result (OK: -99999999<=X<=999999999 INT) | |
| 15 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 16 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 17 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 18 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 19 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1040", value="$0003", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | READ |
| 20 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1060", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($80: $80<=$80 HEX) | READ |
| 21 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1060", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($1: $1<=$1 HEX) | READ |
| 22 | INIT_SCU | MASHA_Wrapper.ScuFunctions.INIT_SCU | -- | -- | |
| 23 | SCU_in/out | MASHA_Wrapper.ScuFunctions.SCU_in | direction="command", data="$AABB", p3="EMPTY", p4="EMPTY" | Row1: result (OK: -99999999<=X<=999999999 INT) | |
| 24 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 25 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 26 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 27 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 28 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1040", value="$0003", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | READ |
| 29 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1060", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($AA: $AA<=$AA HEX) | READ |
| 30 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1060", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($BB: $BB<=$BB HEX) | READ |
| 31 | push_param | (OTM flow) | p1="SCU-MASTER", p2="TX-to UUT", p3="CLOCK_1", p4="DATA_OUT 1" | -- | PORT_LASR (ML) |
| 32 | push_param | (OTM flow) | p1="DATA_IN 6", p2="31.25 KHZ", p3="BIT9_OFF", p4="8 bits" | -- | |
| 33 | push_param | (OTM flow) | p1="INVERT", p2="EMPTY", p3="EMPTY", p4="EMPTY" | -- | |
| 34 | INIT_SCU | MASHA_Wrapper.ScuFunctions.INIT_SCU | -- | -- | |
| 35 | SCU_in/out | MASHA_Wrapper.ScuFunctions.SCU_in | direction="command", data="$8001", p3="EMPTY", p4="EMPTY" | Row1: result (OK: -99999999<=X<=999999999 INT) | |
| 36 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 37 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 38 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 39 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 40 | Wait | (SystemSteps) | duration=2, unit=SEC | -- | |
| 41 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1040", value="$0003", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | WRITE |
| 42 | Wait | (SystemSteps) | duration=2, unit=SEC | -- | |
| 43 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1020", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | WRITE |
| 44 | INIT_SCU | MASHA_Wrapper.ScuFunctions.INIT_SCU | -- | -- | |
| 45 | SCU_in/out | MASHA_Wrapper.ScuFunctions.SCU_in | direction="command", data="$8001", p3="EMPTY", p4="EMPTY" | Row1: result (OK: -99999999<=X<=999999999 INT) | |
| 46 | Wait | (SystemSteps) | duration=2, unit=SEC | -- | |
| 47 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 48 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 49 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 50 | Wait | (SystemSteps) | duration=2, unit=SEC | -- | |
| 51 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1040", value="$000C", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | READ |
| 52 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1020", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($80: $80<=$80 HEX) | READ |
| 53 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1020", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($1: $1<=$1 HEX) | READ |
| 54 | INIT_SCU | MASHA_Wrapper.ScuFunctions.INIT_SCU | -- | -- | |
| 55 | SCU_in/out | MASHA_Wrapper.ScuFunctions.SCU_in | direction="command", data="$ABBA", p3="EMPTY", p4="EMPTY" | Row1: result (OK: -99999999<=X<=999999999 INT) | |
| 56 | Wait | (SystemSteps) | duration=2, unit=SEC | -- | |
| 57 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 58 | Wait | (SystemSteps) | duration=1, unit=SEC | -- | |
| 59 | INIT_GAL | MASHA_Wrapper.GalFunctions.INIT_GAL | channel="CHAN-A", target="YAHAB", mode="SLAVE" | -- | |
| 60 | Wait | (SystemSteps) | duration=2, unit=SEC | -- | |
| 61 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1040", value="$000C", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | READ |
| 62 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1020", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($AB: $AB<=$AB HEX) | READ |
| 63 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D4", address="$1020", value="$00FF", direction="0" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($BA: $BA<=$BA HEX) | READ |
| 64 | InfoMessage | (SystemSteps) | Caption="Standard Section", Body="Start of section" | -- | call UNCOND |

### Notes
- Line 1 `test 17` -- skipped.
- Line 3 `screen 50 |NO STOP` -- skipped.
- `push_param` is OTM flow control (configures SCU parameters for next INIT_SCU call).
- SCU_in/out param1 "מט''ל" = "command" (Hebrew for commander/master).
- TST_YAHAB with result=OK -> WRITE (no specific measurement criteria). TST_YAHAB with result=$XXXX -> READ (hex criteria).
- Two SCU port tests: PORT_SARG (CLOCK_2/DATA_OUT 2) and PORT_LASR (CLOCK_1/DATA_OUT 1).
- Each port tested with 3 data patterns: $8001, then $8001 again (verify), then $AABB/$ABBA (verify byte order).
- Actual step count = 64.

---

---

## Test 32 -- CPU1 Control (CPU ELBIT)
### Purpose: Test ELBIT CPU communication via YAHAB
### Steps: 4 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | idr | MASHA_Wrapper.SystemFunctions.idr | channel="A", flag1="Init", flag2="EMPTY", flag3="EMPTY", flag4="EMPTY" | -- | |
| 2 | TST_YAHAB | MASHA_Wrapper.YahabFunctions.TST_YAHAB | command="$00D1", address="$0000", value="$00D0", direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (PASS-COM: 0<=X<=0 BULEAN) | CPU TEST |
| 3 | InfoMessage | (SystemSteps) | Caption="Standard Section", Body="Start of section" | -- | call UNCOND |
| 4 | (end) | -- | -- | -- | |

### Notes
- Line 1 `test 14` -- skipped.
- Line 3 `screen 50 |NO STOP` -- skipped.
- TST_YAHAB $00D1: direction=`-` indicates READ mode. Result=PASS-COM (tolerance: 0<=X<=0 BULEAN).
- Remarks: "CPU ELBIT", "CPU TEST" propagated as DiagnosticRemark.
- Nearly identical to Test 30 but uses $00D1 (ELBIT CPU) instead of $00C1 (ELOP CPU).
- Actual step count = 3.

---

## Summary

| Test | Name | Steps | Key Functions |
|------|------|-------|---------------|
| 2 | Fault Code | 0 | OTM flow only (select/select_rd) |
| 3 | Initialization | 2 | idr, ai_start |
| 4 | Initialization | 2 | idr, ai_start |
| 5 | ATP Start | 3 | RESET_COMM, RESET, ai_start |
| 6 | Power Off | 16 | DISCON_RO, WR_DIGITAL, SET_DG_PLS, CON_RO, CON_VREF, DISCON |
| 10 | Power Off | 6 | RESET_COMM, DCON_PS_HP, RESET, DISCON, IdrClrFlg |
| 11 | Connect Cables | 1 | InfoMessage (operator prompt) |
| 12 | Initialization | 24 | RESET, WR_DIGITAL, RS422-DIS, CON, INIT_SLOOP, CON_PS_HP, INIT_GAL, Wait |
| 13 | Exit from Voltage | 6 | RESET_COMM, DCON_PS_HP, RESET, DISCON, IdrClrFlg |
| 16 | Initialization (Ch-B) | 26 | RESET, WR_DIGITAL, RS422-DIS, INIT_SLOOP, CON, CON_PS_HP, INIT_GAL(CHAN-B), Wait |
| 17 | Partial Test | 0 | set absorbed (no DLL steps) |
| 18 | Reset | 1 | RESET |
| 24 | CPU2 Interrupts | 11 | idr, TST_YAHAB, WR_DIGITAL, InfoMessage |
| 28 | ELBIT Programming | 16 | RESET, CON, InfoMessage, CON_PS_HP, run, DCON_PS_HP, DISCON, IdrClrFlg |
| 30 | CPU2 Control | 3 | idr, TST_YAHAB($00C1), InfoMessage |
| 31 | SCU Communication | 64 | idr, push_param, INIT_SCU, SCU_in/out, INIT_GAL, TST_YAHAB, Wait, InfoMessage |
| 32 | CPU1 Control | 3 | idr, TST_YAHAB($00D1), InfoMessage |

---

## Test 34 -- I/O-2 Discrete Inputs

**Purpose:** Tests digital I/O port 1090 (speed counter, discrete inputs) and port 1092 (counter U4, port bits) on the YAHAB card. Contains two pulse-counting While loops (L34-1: 42 pulses, L34-2: 43 pulses) that toggle WR_DIGITAL and count via SHIFT variable.

**LocalVars:** SHIFT (pulse counter, init=0), MASK (bit mask, varies per read)

**Flow Control:** 2 counter While loops (backward jumps); L34-1 loops 42 times, L34-2 loops 43 times

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper.SystemFunctions | idr | channel="A" | flag1="Init" | flag2="EMPTY" | flag3="EMPTY" | -- | | Hebrew: "A :אתחול" |
| 2 | DLL | MASHA_Wrapper.DmmFunctions | DMM_SETUP | mode="VDC" | range="AUTO-DMM" | resolution="MID" | | -- | | |
| 3 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/12" | | | | -- | | |
| 4 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J4/34" | bitCount="1" | level="0" | | -- | PORT 1090 | |
| 5 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J6/51(SR" | | | | -- | | |
| 6 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J6/54" | | | | -- | | |
| 7 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J6/52" | | | | -- | | |
| 8 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J9/23" | bitCount="1" | level="0" | | -- | | |
| 9 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1090" | value="$0040" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE ($00C5, direction=-) |
| 10 | SystemSteps | Wait | -- | 200 ms | | | | -- | | delay MIL 200 |
| 11 | SystemSteps | SetValue | -- | MASK="$FF80" | | | | -- | | set MASK $FF80 |
| 12 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$1090" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($6580: $6580<=$6580 HEX) | | READ ($00C4, MASK=$FF80) |
| 13 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J4/34" | bitCount="1" | level="1" | | -- | Invert inputs | |
| 14 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J6/51(SR" | | | | -- | | |
| 15 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J6/54" | | | | -- | | |
| 16 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J6/52" | | | | -- | | |
| 17 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J9/23" | bitCount="1" | level="1" | | -- | | |
| 18 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1090" | value="$0080" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 19 | SystemSteps | Wait | -- | 200 ms | | | | -- | | delay MIL 200 |
| 20 | SystemSteps | SetValue | -- | MASK="$FF80" | | | | -- | | set MASK $FF80 |
| 21 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$1090" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($FA00: $FA00<=$FA00 HEX) | | READ |
| 22 | SystemSteps | Wait | -- | 200 ms | | | | -- | | delay MIL 200 |
| 23 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1090" | value="$8000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | SPEED ENABLE: write D4=1 | WRITE |
| 24 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 25 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1090" | value="$0010" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Send pulses | WRITE |
| -- | **--- While Loop 1 (L34-1): 42 pulses ---** | | | | | | | | | |
| 26 | SystemSteps | SetValue | -- | SHIFT="0" | | | | -- | | set SHIFT 0 |
| 27 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 28 | Flow | **[L34-1]** While | -- | | | | | -- | | label L34-1: loop top |
| 29 | SystemSteps | ↳ Wait | -- | 100 ms | | | | -- | | delay MIL 100 |
| 30 | DLL | ↳ MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J6/55" | bitCount="1" | level="0" | | -- | | Pulse LOW |
| 31 | DLL | ↳ MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J6/55" | bitCount="1" | level="1" | | -- | | Pulse HIGH |
| 32 | SystemSteps | ↳ Math.Add | -- | SHIFT + 1 -> SHIFT | | | | -- | | calculate plus SHIFT 1 SHIFT |
| 33 | OTM flow | ↳ GetValue | -- | SHIFT | | | | OK: -99999999<=X<=999999999 INT | | tst SHIFT |
| 34 | Flow | ↳ If (SHIFT < 42) GoTo L34-1 | -- | | | | | -- | | case MEAS/PAR 4 LABEL L34-1 42 |
| 35 | Flow | **End While** | -- | | | | | -- | | |
| 36 | SystemSteps | SetValue | -- | MASK="$007F" | | | | -- | | set MASK $007F |
| 37 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$1090" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($2A: $2A<=$2A HEX) | READ | Read after 42 pulses |
| -- | **--- While Loop 2 (L34-2): 43 pulses ---** | | | | | | | | | |
| 38 | SystemSteps | SetValue | -- | SHIFT="0" | | | | -- | | set SHIFT 0 |
| 39 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 40 | Flow | **[L34-2]** While | -- | | | | | -- | | label L34-2: loop top |
| 41 | SystemSteps | ↳ Wait | -- | 100 ms | | | | -- | | delay MIL 100 |
| 42 | DLL | ↳ MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J6/55" | bitCount="1" | level="0" | | -- | | Pulse LOW |
| 43 | DLL | ↳ MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J6/55" | bitCount="1" | level="1" | | -- | | Pulse HIGH |
| 44 | SystemSteps | ↳ Math.Add | -- | SHIFT + 1 -> SHIFT | | | | -- | | calculate plus SHIFT 1 SHIFT |
| 45 | OTM flow | ↳ GetValue | -- | SHIFT | | | | OK: -99999999<=X<=999999999 INT | | tst SHIFT |
| 46 | Flow | ↳ If (SHIFT < 43) GoTo L34-2 | -- | | | | | -- | | case MEAS/PAR 4 LABEL L34-2 43 |
| 47 | Flow | **End While** | -- | | | | | -- | | |
| 48 | SystemSteps | SetValue | -- | MASK="$007F" | | | | -- | | set MASK $007F |
| 49 | SystemSteps | Wait | -- | 500 ms | | | | -- | | delay MIL 500 |
| 50 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$1090" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($55: $55<=$55 HEX) | READ | Read after 43 pulses |
| -- | **--- SPEED DISABLE + PORT 1092 ---** | | | | | | | | | |
| 51 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1090" | value="$0000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | SPEED DISABLE: write D4=0 | WRITE |
| 52 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| -- | **--- PORT 1092 Section ---** | | | | | | | | | |
| 53 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J5/64(SR" | | | | -- | PORT 1092 | |
| 54 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/91(SR" | | | | -- | PORT | |
| 55 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J5/54(SR" | | | | -- | | |
| 56 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/86(SR" | | | | -- | | |
| 57 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J5/50(SR" | | | | -- | | |
| 58 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/49(SR" | | | | -- | | |
| 59 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 60 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1090" | value="$0000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 61 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 62 | SystemSteps | SetValue | -- | MASK="$00FF" | | | | -- | | |
| 63 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$1092" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($75: $75<=$75 HEX) | PORT | READ |
| 64 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J5/91(SR" | | | | -- | PORT | |
| 65 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/54(SR" | | | | -- | | |
| 66 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J5/86(SR" | | | | -- | | |
| 67 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/50(SR" | | | | -- | | |
| 68 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J5/49(SR" | | | | -- | | |
| 69 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 70 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1090" | value="$8000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 71 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 72 | SystemSteps | SetValue | -- | MASK="$00FF" | | | | -- | | |
| 73 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$1092" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($EA: $EA<=$EA HEX) | | READ |
| 74 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/64(SR" | | | | -- | | |
| 75 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 76 | SystemSteps | SetValue | -- | MASK="$00FF" | | | | -- | | |
| 77 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$1092" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($FF: $FF<=$FF HEX) | | READ |
| -- | **--- PORT 109A Section ---** | | | | | | | | | |
| 78 | SystemSteps | SetValue | -- | MASK="$8080" | | | | -- | | |
| 79 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 80 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 81 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109A" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($8000: $8000<=$8000 HEX) | | READ |
| 82 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0002" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 83 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 84 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109A" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($80: $80<=$80 HEX) | | READ |
| -- | **--- Reset U4 + Count "+" ---** | | | | | | | | | |
| 85 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0001" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Reset U4 | WRITE |
| 86 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$8000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Preparation for count + | WRITE |
| 87 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="SET Q" | bitCount="1" | level="0" | | -- | | |
| 88 | SystemSteps | SetValue | -- | MASK="$1FFF" | | | | -- | | |
| 89 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | | READ |
| 90 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 91 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 92 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 93 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 94 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 95 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 96 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 97 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 98 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 99 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 100 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="461" | -- | | |
| 101 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 102 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($1555: $1555<=$1555 HEX) | | READ |
| -- | **--- Reset U4 + Count "+" (shorter burst) ---** | | | | | | | | | |
| 103 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0001" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Reset U4 | WRITE |
| 104 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$8000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Preparation for count + | WRITE |
| 105 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="SET Q" | bitCount="1" | level="0" | | -- | | |
| 106 | SystemSteps | SetValue | -- | MASK="$1FFF" | | | | -- | | |
| 107 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | | READ |
| 108 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 109 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 110 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 111 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 112 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="730" | -- | | |
| 113 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 114 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($AAA: $AAA<=$AAA HEX) | | READ |
| -- | **--- Reset U4 + Count "-" ---** | | | | | | | | | |
| 115 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0001" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Reset U4 | WRITE |
| 116 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$8000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Preparation for count - | WRITE |
| 117 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="SET Q" | bitCount="1" | level="1" | | -- | | Direction=1 for count "-" |
| 118 | SystemSteps | SetValue | -- | MASK="$1FFF" | | | | -- | | |
| 119 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | | READ |
| 120 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="SET A" | bitCount="1" | level="1" | | -- | Set counter to FFFF | Manual pulse HIGH |
| 121 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 122 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="SET A" | bitCount="1" | level="0" | | -- | | Manual pulse LOW |
| 123 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 124 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | Count | |
| 125 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 126 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 127 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 128 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="730" | -- | | |
| 129 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 130 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($1555: $1555<=$1555 HEX) | | READ |
| -- | **--- Reset U4 + Count "-" (with CMD artifacts) ---** | | | | | | | | | |
| 131 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0001" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | Reset U4 | WRITE |
| 132 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$8000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 133 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="SET Q" | bitCount="1" | level="1" | | -- | | Direction=1 |
| 134 | SystemSteps | SetValue | -- | MASK="$1FFF" | | | | -- | | |
| 135 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | | READ |
| 136 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="SET A" | bitCount="1" | level="1" | | -- | | Manual pulse HIGH |
| 137 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 138 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="SET A" | bitCount="1" | level="0" | | -- | | Manual pulse LOW |
| 139 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 140 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 141 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 142 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 143 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 144 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 145 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 146 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 147 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 148 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="1000" | -- | | |
| 149 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 150 | DLL | MASHA_Wrapper.CounterFunctions | SET_DG_PLS | target="SET A" | bitCount="1" | level="1" | duration="461" | -- | | |
| 151 | SystemSteps | Wait | -- | 100 ms | | | | -- | | |
| 152 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($AAA: $AAA<=$AAA HEX) | | READ |
| -- | **--- Carry/Overflow Bits ---** | | | | | | | | | |
| 153 | SystemSteps | SetValue | -- | MASK="$C000" | | | | -- | | |
| 154 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$8000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 155 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 156 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | | READ |
| 157 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0001" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 158 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 159 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($C000: $C000<=$C000 HEX) | | READ |
| 160 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0100" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | U2: disable | WRITE |
| 161 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 162 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109C" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($0000: $0000<=$0000 HEX) | | READ |
| -- | **--- PORT 109A External Inputs ---** | | | | | | | | | |
| 163 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J9/18" | bitCount="1" | level="0" | | -- | | |
| 164 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J9/19" | bitCount="1" | level="1" | | -- | | |
| 165 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J5/33" | bitCount="1" | level="1" | | -- | | |
| 166 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 167 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 168 | SystemSteps | SetValue | -- | MASK="$F380" | | | | -- | | |
| 169 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109A" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($F100: $F100<=$F100 HEX) | | READ |
| 170 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J9/18" | bitCount="1" | level="1" | | -- | | |
| 171 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J9/19" | bitCount="1" | level="0" | | -- | | |
| 172 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J5/33" | bitCount="1" | level="0" | | -- | | |
| 173 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0002" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 174 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 175 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C4" | address="$109A" | value=MASK | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value ($6280: $6280<=$6280 HEX) | | READ |
| -- | **--- Cleanup ---** | | | | | | | | | |
| 176 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J5/64(SR" | | | | -- | | |
| 177 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J6/52" | | | | -- | | |
| 178 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J6/54" | | | | -- | | |
| 179 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/49(SR" | | | | -- | | |
| 180 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/91(SR" | | | | -- | | |
| 181 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/54(SR" | | | | -- | | |
| 182 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/86(SR" | | | | -- | | |
| 183 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON | pin="A-J5/50(SR" | | | | -- | | |
| 184 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1090" | value="$0000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 185 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C5" | address="$1092" | value="$0000" | direction="-" | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | WRITE |
| 186 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J9/18" | bitCount="1" | level="0" | | -- | | |
| 187 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J9/19" | bitCount="1" | level="0" | | -- | | |
| 188 | DLL | MASHA_Wrapper.DigitalFunctions | WR_DIGITAL | pin="A-J5/33" | bitCount="1" | level="0" | | -- | | |
| 189 | InfoMessage | SubTest | -- | Caption="Standard Section" | Body="Start of section" | | | -- | Standard result display | call UNCOND |

**Notes:**
- Line 1 `test 22` -- skipped.
- Line 3 `screen 50 |NO STOP` -- skipped.
- CMD_3210000 through CMD_3210004 (lines 169, 174, 175, 180, 194) are `unresolvable` artifacts from binary conversion -- skipped.
- TST_YAHAB $00C5: WRITE mode (direction="-"). $00C4: READ mode (direction="-" but with MASK as value).
- $00C5 writes to port register, $00C4 reads with bit mask applied.
- Both While loops use backward jumps (case MEAS/PAR 4) -- requires manual OTM While construct.
- SHIFT counter incremented via Math.Add, tested via GetValue, loop condition checked via case.
- WR_DIGITAL pin values with `"0"` and `"1"` in quotes (from TXT) -- quotes stripped, use level=0 or level=1.
- Hebrew: "אתחול" = "Init", "שלח פולסים" = "Send pulses", "כתוב" = "write", "לאפוס מונה" = "reset counter".
- Actual DLL step count: ~120+ (many TST_YAHAB + WR_DIGITAL + SET_DG_PLS steps).

---

---

## Test 35 -- I/O-1 Discrete Inputs

**Purpose:** Verify discrete I/O port inputs on YAHAB card (ports $3A80, $3880, $3980) by reading pin states, inverting, and re-reading.

**TXT:** `TXT_OUTPUT/35.txt` (test 23 in legacy numbering)

### Step Table

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | | Init |
| 2 | DLL | DmmFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- | | |
| 3 | DLL | MatrixFunctions.CON | "J2-21" | -- | INPUTS, PORT 3A80 | Pin cleaned from A-J2/21(SR |
| 4 | DLL | MatrixFunctions.CON | "J2-60" | -- | | |
| 5 | DLL | MatrixFunctions.CON | "J5-64" | -- | | |
| 6 | DLL | MatrixFunctions.CON | "J2-55" | -- | PORT 3A80 inputs | |
| 7 | DLL | MatrixFunctions.DISCON | "J5-52" | -- | | |
| 8 | DLL | MatrixFunctions.CON | "J5-24" | -- | | |
| 9 | DLL | MatrixFunctions.DISCON | "J5-12" | -- | | |
| 10 | DLL | MatrixFunctions.CON | "J5-54" | -- | | |
| 11 | DLL | MatrixFunctions.CON | "J2-54" | -- | | |
| 12 | DLL | MatrixFunctions.DISCON | "J5-15" | -- | | |
| 13 | DLL | MatrixFunctions.CON | "J2-59" | -- | | |
| 14 | DLL | MatrixFunctions.DISCON | "J2-51" | -- | | |
| 15 | DLL | MatrixFunctions.DISCON | "J4-04" | -- | | |
| 16 | Wait | -- | 1 SEC | -- | | |
| 17 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3A80", "$FFFF", "-" | Row1: Status (hidden, Comp=0), Row2: MEASURED (hidden, Comp=0), Row3: YahabResult (Comp=1, expect=OK, tol=OK) | | WRITE cmd ($00D4), set MASK=$FFFF absorbed |
| 18 | Wait | -- | 0.2 SEC | -- | | 200ms |
| 19 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3A80", "$FFFF", "-" | Row1: Status, Row2: MEASURED, Row3: YahabResult (Comp=1, expect=$F2AA, tol=$F2AA: HEX=$F2AA) | | |
| 20-45 | ... | (Invert inputs pattern) | DISCON J2-55, CON J5-52, DISCON J5-24, CON J5-12, DISCON J5-54, DISCON J2-54, CON J5-15, DISCON J2-59, CON J2-51, CON J4-04 | -- | Invert inputs | |
| 46 | Wait | -- | 1 SEC | -- | | |
| 47 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3A80", "$FFFF", "-" | YahabResult: OK | | |
| 48 | Wait | -- | 0.2 SEC | -- | | |
| 49 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3A80", "$FFFF", "-" | YahabResult: $F975 (HEX) | | |
| 50-52 | DLL | MatrixFunctions.DISCON | J2-21, J2-60, J5-64 | -- | | Disconnect inputs |
| 53 | Wait | -- | 1 SEC | -- | | |
| 54 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3A80", "$FFFF", "-" | YahabResult: OK | | |
| 55 | Wait | -- | 0.2 SEC | -- | | |
| 56 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3A80", "$FFFF", "-" | YahabResult: $FF7F (HEX) | | |
| -- | **PORT $3880 section** | | | | | |
| 57-68 | DLL | DigitalFunctions.WR_DIGITAL | pin, "1", value | -- | PORT 3880 | 10 WR_DIGITAL calls: J2-18=1, J5-63=0, J5-76=1, J2-36=1, J2-20=0, J2-49=0, J2-13=1, J2-34=0, J1-52DIO=1, J2-23=0, J2-16=1 |
| 69 | Wait | -- | 1 SEC | -- | | |
| 70 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3880", "$FFFF", "-" | YahabResult: OK | | |
| 71 | Wait | -- | 0.2 SEC | -- | | |
| 72 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3880", "$FFFF", "-" | YahabResult: $ABDD (HEX) | | |
| 73-83 | DLL | DigitalFunctions.WR_DIGITAL | (inverted values) | -- | Invert inputs | |
| 84 | Wait | -- | 1 SEC | -- | | |
| 85 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3880", "$FFFF", "-" | YahabResult: OK | | |
| 86 | Wait | -- | 0.2 SEC | -- | | |
| 87 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3880", "$FFFF", "-" | YahabResult: $57EA (HEX) | | |
| -- | **PORT $3980 section** | | | | | |
| 88-100 | DLL | WR_DIGITAL + CON/DISCON | (13 pins set) | -- | PORT 3980 | J5-13=1,J5-20=0,J5-74=1,J5-85=0,J5-83=1,CON J5-92,J2-56=0,J5-73=1,J5-99=0,DISCON J5-82,J2-09=0,J2-30=1,J2-44=0 |
| 101 | Wait | -- | 1 SEC | -- | | |
| 102 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3980", "$FFFF", "-" | YahabResult: OK | | |
| 103 | Wait | -- | 0.2 SEC | -- | | |
| 104 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3980", "$FFFF", "-" | YahabResult: $55D5 (HEX) | | |
| 105 | Wait | -- | 0.2 SEC | -- | | |
| 106-118 | DLL | WR_DIGITAL + CON/DISCON | (inverted values) | -- | Invert inputs | |
| 119 | Wait | -- | 1 SEC | -- | | |
| 120 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3980", "$FFFF", "-" | YahabResult: OK | | |
| 121 | Wait | -- | 0.2 SEC | -- | | |
| 122 | DLL | YahabFunctions.TST_YAHAB | "$00D4", "$3980", "$FFFF", "-" | YahabResult: $ABEA (HEX) | | |
| 123-136 | DLL | MatrixFunctions.CON/DISCON | (cleanup: CON J5-64, DISCON J2-55, J5-52, J5-24, J5-12, J5-54, J2-54, J5-15, J2-60, J2-21, J2-59, J2-51, J4-04) | -- | | Cleanup disconnects |
| 137 | InfoMessage | SubTest | "Standard results display section" | -- | | call UNCOND |

### LocalVars

| Name | Type | Usage |
|------|------|-------|
| MASK | String | Absorbed into TST_YAHAB P3 as "$FFFF" -- `set MASK $FFFF` absorbed per Rule 4 |

### Notes
- `set MASK $FFFF` (line 27): MASK only used as TST_YAHAB param3, so value "$FFFF" is placed directly. No SetValue/LocalVar needed.
- TST_YAHAB cmd $00D4 is a WRITE command. Direction="-" means write mode, but has result column (HEX comparison). Each TST_YAHAB produces 3 output rows.
- All pin names cleaned: `A-J2/21(SR` -> `J2-21`, `A-J1/52DIO` -> `J1-52DIO`.
- Tolerances: $F2AA/$F2AA HEX, $F975/$F975 HEX, $FF7F/$FF7F HEX, $ABDD/$ABDD HEX, $57EA/$57EA HEX, $55D5/$55D5 HEX, $ABEA/$ABEA HEX.

---

---

## Test 37 -- Commander Aiming Communication

**Purpose:** Test RS232 communication with commander aiming subsystem, including YAHAB register writes/reads and digital I/O verification.

**TXT:** `TXT_OUTPUT/37.txt` (test 24 in legacy numbering)

### Step Table

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| 2 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1090", "$0000", "-" | YahabResult: OK | Commander aiming comm test | WRITE ($00C5) |
| 3 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1092", "$0000", "-" | YahabResult: OK | | WRITE |
| 4 | DLL | SerialFunctions.RS232_INIT | "3", "$0002", "$0000", "1" | -- | | |
| 5 | DLL | DigitalFunctions.WR_DIGITAL | "COMS:TX EN", "1", "0" | -- | | |
| 6 | DLL | DigitalFunctions.WR_DIGITAL | "COMS:RX EN", "1", "0" | -- | | |
| 7 | DLL | MatrixFunctions.CON | "COMS_D:TX" | -- | | |
| 8 | DLL | MatrixFunctions.CON | "COMS_D:RX" | -- | | |
| 9 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1090", "$0008", "0" | YahabResult: OK | | WRITE |
| 10 | DLL | DigitalFunctions.RD_DIGITAL | "J9-24", "1" | result: 0 (boolean, tol="0": lower=0,upper=0, BULEAN) | | Expect LOW=0 |
| 11 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1090", "$0002", "0" | YahabResult: OK | | WRITE |
| 12 | DLL | DigitalFunctions.RD_DIGITAL | "J9-24", "1" | result: 1 (boolean, tol="1": lower=1,upper=1, BULEAN) | | Expect HIGH=1 |
| 13 | DLL | DigitalFunctions.RD_DIGITAL | "J9-21", "1" | result: 1 | | |
| 14 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$109A", "$0CFF", "0" | YahabResult: $6D (HEX) | | READ ($00C4) |
| 15 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1094", "$0000", "0" | YahabResult: OK | | WRITE |
| 16 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$109A", "$0CFF", "0" | YahabResult: $6F (HEX) | | READ |
| 17 | DLL | DigitalFunctions.RD_DIGITAL | "J9-21", "1" | result: 0 | | |
| 18 | DLL | DigitalFunctions.WR_DIGITAL | "J9-22", "1", "0" | -- | | result=OK ignored |
| 19 | DLL | DigitalFunctions.RD_DIGITAL | "J9-22", "1" | result: OK (tol=OK: -99999999 to 999999999, INT) | | |
| 20 | DLL | YahabFunctions.TST_YAHAB | "$00A2", "RESULT", "0", "0" | YahabResult: $180 (HEX) | | |
| 21 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1094", "$01FE", "0" | YahabResult: OK | | WRITE |
| 22 | DLL | DigitalFunctions.WR_DIGITAL | "J9-22", "1", "0" | -- | | |
| 23 | DLL | DigitalFunctions.RD_DIGITAL | "J9-22", "1" | result: OK | | |
| 24 | DLL | YahabFunctions.TST_YAHAB | "$00A2", "RESULT", "0", "0" | YahabResult: $1FE (HEX) | | |
| 25 | DLL | DigitalFunctions.WR_DIGITAL | "COMS:TX EN", "1", "1" | -- | | |
| 26 | DLL | DigitalFunctions.WR_DIGITAL | "COMS:RX EN", "1", "1" | -- | | |
| 27 | DLL | SerialFunctions.RS232_ST | (none) | result: OK | | |
| 28 | Wait | -- | 0.01 SEC | -- | | 10ms |
| 29 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$109A", "$0CFF", "0" | YahabResult: $7D (HEX) | | READ |
| 30 | Wait | -- | 0.01 SEC | -- | | |
| 31 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1094", "$01FF", "0" | YahabResult: $1AD (HEX) | | READ |
| 32 | Wait | -- | 0.01 SEC | -- | | |
| 33 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1094", "$01FF", "0" | YahabResult: $67 (HEX) | | |
| 34 | Wait | -- | 0.01 SEC | -- | | |
| 35 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1094", "$01FF", "0" | YahabResult: $1F (HEX) | | |
| 36 | Wait | -- | 0.01 SEC | -- | | |
| 37 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1094", "$01FF", "0" | YahabResult: $0000 (HEX) | | |
| 38 | Wait | -- | 0.01 SEC | -- | | |
| 39 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1094", "$01FF", "0" | YahabResult: $15X (HEX range $152-$15E) | | |
| 40 | Wait | -- | 0.01 SEC | -- | | |
| 41 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1094", "$01FF", "0" | YahabResult: $19C (HEX) | | |
| 42 | Wait | -- | 0.01 SEC | -- | | |
| 43 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1094", "$01FF", "0" | YahabResult: $1E0 (HEX) | | |
| 44 | Wait | -- | 0.01 SEC | -- | | |
| 45 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1094", "$01FF", "0" | YahabResult: $1FF (HEX, $1FF-$1ff) | | |
| 46 | Wait | -- | 0.01 SEC | -- | | |
| 47 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$109A", "$0CFF", "0" | YahabResult: $6D (HEX) | | READ |
| 48 | Wait | -- | 0.01 SEC | -- | | |
| 49 | DLL | SerialFunctions.RS232_INIT | "3", "$000C", "$0003", "0" | -- | | |
| 50 | InfoMessage | SubTest | "Standard results display section" | -- | | call UNCOND |

### LocalVars

None -- no `set` commands.

### Notes
- RD_DIGITAL: pin `A-J9/24` -> `J9-24`. Expected values 0/1 are boolean criteria.
- WR_DIGITAL: pin names like `COMS:TX EN` are symbolic, passed as-is (not A-Jx format).
- TST_YAHAB $00C4/$00C6 = READ, $00C5 = WRITE. Mixed in this test.
- $15X tolerance is a HEX range: lower=$152, upper=$15E.
- RS232_INIT and RS232_ST are SerialFunctions wrapper calls.

---

---

## Test 38 -- FIFO Communication to PLA

**Purpose:** Test FIFO communication interface to the PLA (Programmable Logic Array).

**TXT:** `TXT_OUTPUT/38.txt` (test 18 in legacy numbering)

### Step Table

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| 2 | DLL | FifoFunctions.INIT_FIFO | "11" | -- | FIFO | |
| 3 | DLL | FifoFunctions.START_FIFO | (none) | -- | | |
| 4 | DLL | YahabFunctions.TST_YAHAB | "$00A3", "$0000", "0", "0" | YahabResult: PASS (BULEAN 1-1) | | |
| 5 | DLL | YahabFunctions.TST_YAHAB | "$00A3", "$112233", "0", "0" | YahabResult: PASS (BULEAN 1-1) | | |
| 6 | DLL | YahabFunctions.TST_YAHAB | "$00A3", "$1234567", "0", "0" | YahabResult: PASS (BULEAN 1-1) | | |
| 7 | DLL | FifoFunctions.STOP_FIFO | "0" | -- | | |
| 8 | DLL | GalFunctions.INIT_GAL | "CHAN-A", "YAHAB", "SLAVE" | -- | | |
| 9 | InfoMessage | SubTest | "Standard results display section" | -- | | call UNCOND |

### LocalVars

None.

### Notes
- Very short test. FIFO init, start, 3 YAHAB commands ($00A3), stop, then GAL init.
- TST_YAHAB $00A3: not $00C4/$00C6/$00C5/$00C7/$00D5 -- unique command for FIFO test. Result=PASS -> BULEAN tolerance (1,1).
- INIT_FIFO/START_FIFO/STOP_FIFO/INIT_GAL are all wrapper DLL calls (FifoFunctions/GalFunctions).

---

---

## Test 39 -- I/O-INT Outputs

**Purpose:** Test digital output port $1980 of the I/O-INT card, verify RD_DIGITAL reads, and test MSTRGAL pulse via oscilloscope.

**TXT:** `TXT_OUTPUT/39.txt` (test 28 in legacy numbering)

### Step Table

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| 2 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1980", "$0AAA", "-" | YahabResult: OK | OUTPUTS, PORT 1980, Write to PORT $1980 | WRITE ($00D5) |
| 3 | DLL | MatrixFunctions.CON | "J6-14" | -- | | |
| 4 | Wait | -- | 0.2 SEC | -- | | |
| 5 | DLL | DigitalFunctions.RD_DIGITAL | "J2-05", "1" | result: 1 (BULEAN) | Read OUTs of PORT $1980 | |
| 6 | DLL | DigitalFunctions.RD_DIGITAL | "J2-02", "1" | result: 0 (BULEAN) | | |
| 7 | DLL | DigitalFunctions.RD_DIGITAL | "J2-03", "1" | result: 1 (BULEAN) | | |
| 8 | DLL | DigitalFunctions.RD_DIGITAL | "J2-08", "1" | result: 0 (BULEAN) | | |
| 9 | DLL | DigitalFunctions.RD_DIGITAL | "J2-19", "1" | result: 0 (BULEAN) | | |
| 10 | DLL | DigitalFunctions.RD_DIGITAL | "J2-52", "1" | result: 1 (BULEAN) | | |
| 11 | DLL | DigitalFunctions.RD_DIGITAL | "J1-01", "1" | result: 0 (BULEAN) | | |
| 12 | DLL | DigitalFunctions.RD_DIGITAL | "J5-70", "1" | result: 0 (BULEAN) | | |
| 13 | DLL | DigitalFunctions.RD_DIGITAL | "J6-15", "1" | result: 0 (BULEAN) | | |
| 14 | DLL | DigitalFunctions.RD_DIGITAL | "J2-11DIO", "1" | result: 1 (BULEAN) | | |
| 15 | DLL | DigitalFunctions.RD_DIGITAL | "J5-09", "1" | result: 0 (BULEAN) | | |
| 16 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$108A", "$0101", "-" | YahabResult: OK | D8=1, D0=1 write to addr $A801 | WRITE |
| 17 | Wait | -- | 0.2 SEC | -- | | |
| 18 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1980", "$0555", "-" | YahabResult: OK | Write inverted bits to $0891 | WRITE |
| 19 | Wait | -- | 0.2 SEC | -- | | |
| 20 | DLL | DigitalFunctions.RD_DIGITAL | "J2-05", "1" | result: 0 (BULEAN) | | |
| 21 | DLL | DigitalFunctions.RD_DIGITAL | "J2-02", "1" | result: 1 (BULEAN) | | |
| 22 | DLL | DigitalFunctions.RD_DIGITAL | "J2-03", "1" | result: 0 (BULEAN) | | |
| 23 | DLL | DigitalFunctions.RD_DIGITAL | "J2-08", "1" | result: 1 (BULEAN) | | |
| 24 | DLL | DigitalFunctions.RD_DIGITAL | "J2-19", "1" | result: 1 (BULEAN) | | |
| 25 | DLL | DigitalFunctions.RD_DIGITAL | "J2-52", "1" | result: 0 (BULEAN) | | |
| 26 | DLL | DigitalFunctions.RD_DIGITAL | "J1-01", "1" | result: 1 (BULEAN) | | |
| 27 | DLL | DigitalFunctions.RD_DIGITAL | "J5-70", "1" | result: 1 (BULEAN) | | |
| 28 | DLL | DigitalFunctions.RD_DIGITAL | "J6-15", "1" | result: 1 (BULEAN) | | |
| 29 | DLL | DigitalFunctions.RD_DIGITAL | "J2-11DIO", "1" | result: 0 (BULEAN) | | |
| 30 | DLL | DigitalFunctions.RD_DIGITAL | "J5-09", "1" | result: 1 (BULEAN) | | |
| 31 | Wait | -- | 0.2 SEC | -- | | |
| 32 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1980", "$0100", "-" | YahabResult: OK | Apply RESET via PORT 1980, D8=0 write | WRITE |
| 33 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1980", "$0000", "-" | YahabResult: OK | | WRITE |
| 34 | Wait | -- | 30 SEC | -- | | |
| 35 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "$0101", "-" | YahabResult: $0000 (HEX) | D8=0, D0=0 read addr $A801 | READ ($00C4), set MASK=$0101 absorbed |
| 36 | DLL | MatrixFunctions.DISCON | "J6-14" | -- | | |
| 37 | Wait | -- | 0.2 SEC | -- | | |
| 38 | DLL | DigitalFunctions.RD_DIGITAL | "J6-15", "1" | result: 1 (BULEAN) | | |
| 39 | DLL | DigitalFunctions.RD_DIGITAL | "J2-11DIO", "1" | result: 1 (BULEAN) | | |
| 40 | DLL | DigitalFunctions.RD_DIGITAL | "J5-09", "1" | result: 1 (BULEAN) | | |
| 41 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1980", "$0080", "-" | YahabResult: OK | MSTRGAL pulse test (PORT 1880) | WRITE |
| 42 | DLL | ScopeFunctions.SCOP_SETUP | "SCOP-CH1", "8V", "1 SEC", "DC" | -- | | |
| 43 | DLL | MatrixFunctions.CON_MAT | "SCOP-CH1", "J5-70", "J4-16GND" | -- | | Pin cleaned: A-J5/70->J5-70, A-J4/16GND->J4-16GND |
| 44 | Wait | -- | 0.4 SEC | -- | | |
| 45 | DLL | ScopeFunctions.START_SCOP | "SCOP-CH1", "2V", "POSITIVE" | -- | | |
| 46 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1880", "$0000", "-" | YahabResult: OK | | WRITE |
| 47 | DLL | ScopeFunctions.SCOP_READ | "SCOP-CH1", "PWID", "2V", "POSITIVE" | result: 650 msec (lower=0.55, upper=0.75, SEC) | | DisplayName="650 msec", Record=1, CompactReport=1 |
| 48 | DLL | MatrixFunctions.DISCON_MAT | "SCOP-CH1", "J5-70", "J4-16GND" | -- | | |
| 49 | DLL | SystemFunctions.IdrClrFlg | "Exit voltage", "EMPTY", "EMPTY", "EMPTY" | -- | | Hebrew translated |
| 50 | DLL | SystemFunctions.IdrClrFlg | "Exit voltage", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| 51 | DLL | SystemFunctions.idr | "Exit voltage", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| 52 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| 53 | InfoMessage | SubTest | "Standard results display section" | -- | | call UNCOND |

### LocalVars

| Name | Type | Usage |
|------|------|-------|
| MASK | String | Absorbed into TST_YAHAB P3 as "$0101" (line 54-55). No SetValue needed. |

### Notes
- `set MASK $0101` (line 54): only used as TST_YAHAB P3 input -> absorbed directly.
- RD_DIGITAL results: 0/1 are boolean criteria (BULEAN tolerance).
- Oscilloscope section: SCOP_SETUP -> CON_MAT -> START-SCOP -> TST_YAHAB write -> SCOP-READ. SCOP_READ output measured against "650 msec" tolerance (0.55-0.75 SEC).
- Hebrew remarks translated: "Exit voltage" from "יציה ממתח".
- IdrClrFlg calls use translated Hebrew parameter names.

---

---

## Test 40 -- D/A Card Outputs

**Purpose:** Verify all 16 DAC channels on the D/A card by writing voltage values via TST_YAHAB ($00C7 WRITE) and measuring output with DMM. Also includes DAC BIT test and reset verification.

**TXT:** `TXT_OUTPUT/40.txt` (test 29 in legacy numbering)

### Step Table

This test has a highly repetitive structure. Each DAC channel follows the same 7-voltage sweep pattern:

**Per-DAC pattern (7 steps x 16 DACs = 112 measurement cycles):**
1. TST_YAHAB $00C7 WRITE (set DAC to voltage: -9V, -6V, -3V, 0V, 3V, 6V, 9V)
2. Wait 200ms
3. CON_MAT DMM-1 to DAC pin + GND
4. (optional Wait 200ms)
5. DMM_READ with tolerance
6. DISCON_MAT

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| 2 | DLL | DmmFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- | | |
| -- | **DAC2 (addr $1FCFE, pin J7-25)** | | | | MEASURE DAC2 | |
| 3 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "$1FCFE", "-9V", "-" | YahabResult: OK | | WRITE |
| 4 | Wait | -- | 0.2 SEC | -- | | |
| 5 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J7-25", "J4-28GND" | -- | | |
| 6 | Wait | -- | 0.2 SEC | -- | | |
| 7 | DLL | DmmFunctions.DMM_READ | (none) | DisplayName="-9V(DAC)", VarMins=-9.02, VarMaxs=-8.98, Unit=VOLT, Record=1, CompactReport=1, MinPhrase="NA" | | |
| 8 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J7-25", "J4-28GND" | -- | | |
| ... | (repeat -6V, -3V, 0V, 3V, 6V, 9V for DAC2) | | | | | |
| -- | **DAC3 (addr $2FCFE, pin J7-54)** -- same pattern | | | | MEASURE DAC3 | |
| -- | **DAC5 (addr $F3FB, pin J4-36)** -- same pattern | | | | MEASURE DAC5 | |
| -- | **DAC10 (addr $1CFEF, pin J7-32)** | | | | MEASURE DAC10 | |
| -- | **DAC11 (addr $2CFEF, pin J7-53)** | | | | MEASURE DAC11 | |
| -- | **DAC13 (addr $3FBF, pin J7-37)** | | | | MEASURE DAC13 | |
| -- | **DAC15 (addr $23FBF, pin J7-36)** | | | | MEASURE DAC15 | |

**DAC channel-to-pin-to-address mapping:**

| DAC | Address | DMM Pin | GND Pin |
|-----|---------|---------|---------|
| DAC2 | $1FCFE | J7-25 | J4-28GND |
| DAC3 | $2FCFE | J7-54 | J4-28GND |
| DAC5 | $F3FB | J4-36 | J4-28GND |
| DAC10 | $1CFEF | J7-32 | J4-28GND |
| DAC11 | $2CFEF | J7-53 | J4-28GND |
| DAC13 | $3FBF | J7-37 | J4-28GND |
| DAC15 | $23FBF | J7-36 | J4-28GND |

**After DAC sweep section -- DAC BIT test:**

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| N+1 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "$2F3FB", "9V", "-" | YahabResult: OK | DAC BIT, MEASURE DAC7 | WRITE |
| N+2 | Wait | -- | 0.2 SEC | -- | | |
| N+3 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4079", "-", "MEASURED" | Row3: YahabResult: OK, Row2: MEASURED stored | READ FROM S24 (A/D) | READ ($00C6) |
| N+4 | DLL | MeasurementFunctions.tst | "MEASURED" | DisplayName="-4.5+/-0.13V", VarMins=-4.63, VarMaxs=-4.37, Unit=VOLT | | GetValue of MEASURED |
| N+5 | (absorbed) | | comp_param 0.76/0.05 absorbed | | | comp_param absorbed into TST_YAHAB READ |
| N+6 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "$2F3FB", "-9V", "-" | YahabResult: OK | | WRITE |
| N+7 | Wait | -- | 0.2 SEC | -- | | |
| N+8 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4079", "-", "MEASURED" | YahabResult: OK | READ FROM S24 (A/D) | READ |
| N+9 | DLL | MeasurementFunctions.tst | "MEASURED" | DisplayName="4.5+/-0.13v", VarMins=4.37, VarMaxs=4.63, Unit=VOLT | | GetValue |
| N+10 | (absorbed) | | comp_param 4.5/0.13 absorbed | | | |

**After DAC BIT -- Write & Reset section:**

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | Notes |
|---|----------|-----------------|--------|---------|-------|
| R+1 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "$1FCFE", "3V", "-" | OK | DAC2 (check U2) |
| R+2 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "$F3FB", "3V", "-" | OK | DAC5 (check U5) |
| R+3 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "$1CFEF", "3V", "-" | OK | DAC10 (check U1) |
| R+4 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "$3FBF", "3V", "-" | OK | DAC13 (check U4) |
| R+5 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1980", "$0100", "-" | OK | Reset via Port 1980 |
| R+6 | Wait | -- | 1 SEC | -- | |
| R+7 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1980", "0", "-" | OK | |
| R+8 | Wait | -- | 25 SEC | -- | |

**After reset -- Read back DACs (expect 0V):**

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | Notes |
|---|----------|-----------------|--------|---------|-------|
| V+1 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J7-25", "J4-28GND" | -- | DAC2 |
| V+2 | Wait | -- | 0.2 SEC | -- | |
| V+3 | DLL | DmmFunctions.DMM_READ | (none) | DisplayName="0V", VarMins=-0.5, VarMaxs=0.5, Unit=VOLT | |
| V+4 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J7-25", "J4-28GND" | -- | |
| V+5-V+12 | (repeat for DAC5=J4-36, DAC10=J7-32, DAC13=J7-37) | | | | |
| V+13 | DLL | SystemFunctions.IdrClrFlg | "Exit voltage", "EMPTY", "EMPTY", "EMPTY" | -- | |
| V+14 | DLL | SystemFunctions.idr | "Exit voltage", "EMPTY", "EMPTY", "EMPTY" | -- | |
| V+15 | DLL | SystemFunctions.IdrClrFlg | "Exit voltage", "EMPTY", "EMPTY", "EMPTY" | -- | |
| V+16 | DLL | SystemFunctions.IdrClrFlg | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | |
| V+17 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | |
| LAST | InfoMessage | SubTest | "Standard results display section" | -- | call UNCOND |

### LocalVars

| Name | Type | Usage |
|------|------|-------|
| DAC | String | `set DAC A-J7/36` (line 313) -- only used as reference, NOT as function input. Absorbed/skipped. |
| ADRESS | String | `set ADRESS $23FBF` (line 314) -- NOT used as function input (addresses are hardcoded in subsequent TST_YAHAB). Absorbed/skipped. |
| MEASURED | GlobalVar | Output from TST_YAHAB READ ($00C6), used in tst and comp_param |

### Notes
- DMM_READ tolerances: -9V(DAC) [-9.02,-8.98], -6V(DAC) [-6.02,-5.98], -3V(DAC) [-3.02,-2.98], 0V(DAC) [-0.02,0.02], 3V(DAC) [2.98,3.02], 6V(DAC) [5.98,6.02], 9V(DAC) [8.98,9.02], all VOLT.
- 0V tolerance (post-reset): [-0.5, 0.5] VOLT.
- `set DAC` and `set ADRESS` at line 313-314 are NOT used as function inputs in subsequent lines (TST_YAHAB uses literal addresses). Skip these SetValue steps.
- DAC BIT section: TST_YAHAB $00C6 READ -> tst (GetValue) -> comp_param (absorbed). The tst step reads MEASURED and applies tolerance -4.5+/-0.13V or 4.5+/-0.13v.
- comp_param in DAC BIT section is redundant with tst tolerance and should be absorbed.
- Total estimated OTM steps: ~200+

---

---

## Test 41 -- DAC Measure Subroutine

**Purpose:** Subroutine (not standalone test) to measure a single DAC channel at 7 voltage points via DMM. Called by parent tests with ADRESS and DAC variables set.

**TXT:** `TXT_OUTPUT/41.txt` (47 lines, no test/test_end wrapper -- starts with DMM_SETUP)

### Step Table

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | DmmFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- | | |
| 2 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "ADRESS", "-9V", "-" | YahabResult: OK | | WRITE -- ADRESS is a variable |
| 3 | Wait | -- | 0.2 SEC | -- | | |
| 4 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "DAC", "J4-28GND" | -- | | DAC is a variable |
| 5 | DLL | DmmFunctions.DMM_READ | (none) | DisplayName="-9V(DAC)", VarMins=-9.02, VarMaxs=-8.98, Unit=VOLT | | |
| 6 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "DAC", "J4-28GND" | -- | | |
| 7-8 | (repeat for -6V) | | | DMM_READ: -6V(DAC) [-6.02,-5.98] | | |
| 9-10 | (repeat for -3V) | | | DMM_READ: -3V(DAC) [-3.02,-2.98] | | |
| 11-12 | (repeat for 0V) | | | DMM_READ: 0V(DAC) [-0.02,0.02] | | |
| 13-14 | (repeat for 3V) | | | DMM_READ: 3V(DAC) [2.98,3.02] | | |
| 15-16 | (repeat for 6V) | | | DMM_READ: 6V(DAC) [5.98,6.02] | | |
| 17-18 | (repeat for 9V) | | | DMM_READ: 9V(DAC) [8.98,9.02] | | |

### LocalVars

| Name | Type | Usage |
|------|------|-------|
| ADRESS | GlobalVar/Input | Used as TST_YAHAB param2 -- must be set by caller |
| DAC | GlobalVar/Input | Used as CON_MAT/DISCON_MAT param2 -- must be set by caller |

### Notes
- This is a **subroutine** (no `test`/`test_end` lines, has `return 2`). It cannot run standalone.
- ADRESS and DAC are **NOT absorbed** -- they are variables passed from the calling test. Must remain as LocalVars/GlobalVars in OTM.
- 7 measurement cycles: -9V, -6V, -3V, 0V, 3V, 6V, 9V.
- Pin "DAC" in CON_MAT is a variable name, not a literal pin.

---

---

## Test 42 -- D/A Card BIT

**Purpose:** D/A Card Built-In Test -- zero all 16 DAC channels, then sweep each through +/-10V reading A/D values via comp_param.

**TXT:** `TXT_OUTPUT/42.txt` (test 30 in legacy numbering)

### Step Table

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| -- | **Zero all 16 DACs** | | | | D_A BIT | |
| 2-17 | DLL | YahabFunctions.TST_YAHAB | "$00C7", addr, "0V", "-" | YahabResult: OK each | | WRITE -- 16 addresses: $FCFE,$1FCFE,$2FCFE,$3FCFE, $F3FB,$1F3FB,$2F3FB,$3F3FB, $CFEF,$1CFEF,$2CFEF,$3CFEF, $3FBF,$13FBF,$23FBF,$33FBF |
| 18 | Wait | -- | 0.2 SEC | -- | | |

**Per-DAC sweep pattern (repeated 16x):**

Each DAC gets: Write +10V -> delay 200ms -> READ A/D ($4069) -> comp_param (0.76 +/- 0.05) -> Write -10V -> delay -> READ -> comp_param (0.25 +/- 0.05) -> Write 0V

| Step | OTM Type | DLL/Class/Method | Inputs | Outputs | Notes |
|------|----------|-----------------|--------|---------|-------|
| a | DLL | YahabFunctions.TST_YAHAB | "$00C7", DACaddr, "10V", "-" | YahabResult: OK | WRITE |
| b | Wait | -- | 0.2 SEC | -- | |
| c | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4069", "-", "MEASURED" | Row2: MEASURED (GlobalVar), Row3: YahabResult: OK | READ FROM S23 (A/D) |
| d | (absorbed) | | comp_param 0.76/0.05 absorbed into prev TST_YAHAB output | PASS (BULEAN 1-1) | comp_param: center=0.76, tol=0.05, range [0.71, 0.81] |
| e | DLL | YahabFunctions.TST_YAHAB | "$00C7", DACaddr, "-10V", "-" | YahabResult: OK | WRITE |
| f | Wait | -- | 0.2 SEC | -- | |
| g | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4069", "-", "MEASURED" | MEASURED, YahabResult: OK | READ |
| h | (absorbed) | | comp_param 0.25/0.05 absorbed | PASS | comp_param: [0.20, 0.30] |
| i | DLL | YahabFunctions.TST_YAHAB | "$00C7", DACaddr, "0V", "-" | YahabResult: OK | WRITE -- reset to 0V |

**DAC addresses in sweep order:**

| DAC | WRITE addr | READ addr |
|-----|-----------|-----------|
| DAC1 | $FCFE | $4069 |
| DAC2 | $1FCFE | $4069 |
| DAC3 | $2FCFE | $4069 |
| DAC4 | $3FCFE | $4069 |
| DAC5 | $F3FB | $4069 |
| DAC6 | $1F3FB | $4069 |
| DAC7 | $2F3FB | $4069 |
| DAC8 | $3F3FB | $4069 |
| DAC9 | $CFEF | $4069 |
| DAC10 | $1CFEF | $4069 |
| DAC11 | $2CFEF | $4069 |
| DAC12 | $3CFEF | $4069 |
| DAC13 | $3FBF | $4069 |
| DAC14 | $13FBF | $4069 |
| DAC15 | $23FBF | $4069 |
| DAC16 | $33FBF | $4069 |

**Exception: DAC7 uses different comp_param values:**
- +10V: comp_param 0.64 +/- 0.05 -> [0.59, 0.69]
- -10V: comp_param 0.38 +/- 0.05 -> [0.33, 0.43]

| LAST | InfoMessage | SubTest | "Standard results display section" | -- | call UNCOND |

### LocalVars

| Name | Type | Usage |
|------|------|-------|
| MEASURED | GlobalVar | TST_YAHAB READ output -> comp_param input |

### Notes
- comp_param is absorbed: the comparison (center +/- tolerance) is done inside the C# wrapper. OTM only checks PASS (BULEAN 1,1).
- All 16 DACs read from same A/D address $4069 (S23) via TST_YAHAB $00C6 READ, except DAC7 which has different expected A/D values.
- Total steps: 16 zero + (16 DACs x ~9 steps) + 1 call = ~160+ steps.
- READ ($00C6) outputs MEASURED as GlobalVar.

---

---

## Test 43 -- Write for DAC (Subroutine)

**Purpose:** Subroutine to write a DAC channel to +10V/-10V/0V and read back via A/D with comp_param. Called from test 42 or others with CHAN CODE variable set.

**TXT:** `TXT_OUTPUT/43.txt` (20 lines, no test/test_end -- subroutine with `return 2`)

### Step Table

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "CHAN CODE", "10V", "-" | YahabResult: OK | WRITE FOR DAC | WRITE |
| 2 | Wait | -- | 0.2 SEC | -- | | |
| 3 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4069", "-", "MEASURED" | MEASURED (GlobalVar), YahabResult: OK | READ FROM S23 (A/D) | READ |
| 4 | (absorbed) | | comp_param 0.76/0.05 absorbed | PASS (BULEAN) | [0.71, 0.81] |
| 5 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "CHAN CODE", "-10V", "-" | YahabResult: OK | WRITE FOR DAC | WRITE |
| 6 | Wait | -- | 0.2 SEC | -- | | |
| 7 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4069", "-", "MEASURED" | MEASURED, YahabResult: OK | READ FROM S23 (A/D) | READ |
| 8 | (absorbed) | | comp_param 0.25/0.05 absorbed | PASS | [0.20, 0.30] |
| 9 | DLL | YahabFunctions.TST_YAHAB | "$00C7", "CHAN CODE", "0V", "-" | YahabResult: OK | | WRITE -- reset to 0V |

### LocalVars

| Name | Type | Usage |
|------|------|-------|
| CHAN CODE | GlobalVar/Input | Used as TST_YAHAB param2 -- must be set by caller |
| MEASURED | GlobalVar | TST_YAHAB READ output -> comp_param input |

### Notes
- This is a **subroutine** (no test/test_end, has `return 2`). Cannot run standalone.
- `CHAN CODE` is a variable passed from the calling test (contains DAC address like $FCFE, $1FCFE, etc.).
- comp_param values: +10V check expects A/D ~0.76 +/- 0.05, -10V check expects ~0.25 +/- 0.05.
- Same structure as the inline DAC sweep in test 42 but factored out.

---

---

## Test 44 -- CPU1 Interrupts

**Purpose:** Test CPU1 interrupt handling: COMMINT, ANGLE0 (ZIZ_ENABLE). Verifies memory is cleared/set correctly through interrupt enable/disable cycles.

**TXT:** `TXT_OUTPUT/44.txt` (test 20 in legacy numbering, same content as file)

### Step Table

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| -- | **COMMINT section** | | | | ELOP INTERRUPT, COMMINT | |
| 2 | DLL | YahabFunctions.TST_YAHAB | "$00C3", "$2FF00", "$0000", "0" | YahabResult: OK | Clean memory | |
| 3 | DLL | DigitalFunctions.WR_DIGITAL | "J1-04", "1", "0" | -- | Close interrupt | |
| 4 | DLL | YahabFunctions.TST_YAHAB | "$00C9", "0", "0", "0" | YahabResult: OK | | |
| 5 | DLL | YahabFunctions.TST_YAHAB | "$00C2", "$2FF00", "$FFFF", "0" | YahabResult: $0000 (HEX) | Check memory | |
| 6 | DLL | DigitalFunctions.WR_DIGITAL | "J1-04", "1", "1" | -- | Open interrupt | |
| 7 | DLL | YahabFunctions.TST_YAHAB | "$00C2", "$2FF00", "$FFFF", "0" | YahabResult: $4 (HEX, lower=$4, upper=$4) | Check memory | |
| 8 | DLL | YahabFunctions.TST_YAHAB | "$00C3", "$2FF00", "$0000", "0" | YahabResult: OK | Clean memory | |
| 9 | DLL | YahabFunctions.TST_YAHAB | "$00C2", "$2FF00", "$FFFF", "0" | YahabResult: $0000 (HEX) | Check memory | |
| 10 | DLL | DigitalFunctions.WR_DIGITAL | "J1-04", "1", "0" | -- | Close interrupt | |
| -- | **ANGLE0 section** | | | | ANGLE0 | |
| 11 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108C", "$8010", "0" | YahabResult: OK | Close interrupt, write 0 to ZIZ_ENABLE | WRITE |
| 12 | DLL | MatrixFunctions.CON | "J5-22" | -- | | Pin cleaned: A-J5/22(SR -> J5-22 |
| 13 | DLL | MatrixFunctions.DISCON | "J5-22" | -- | | |
| 14 | DLL | YahabFunctions.TST_YAHAB | "$00C0", "0", "0", "0" | YahabResult: OK | | |
| 15 | DLL | YahabFunctions.TST_YAHAB | "$00C2", "$2FF00", "$FFFF", "0" | YahabResult: $0000 (HEX) | Check memory | |
| 16 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108C", "$8000", "0" | YahabResult: OK | Open interrupt, write 1 to ZIZ_ENABLE | WRITE |
| 17 | DLL | MatrixFunctions.CON | "J5-22" | -- | | |
| 18 | DLL | MatrixFunctions.DISCON | "J5-22" | -- | | |
| 19 | DLL | YahabFunctions.TST_YAHAB | "$00C2", "$2FF00", "$FFFF", "0" | YahabResult: $3 (HEX, lower=$3, upper=$3) | Check memory | |
| 20 | DLL | YahabFunctions.TST_YAHAB | "$00C3", "$2FF00", "$0000", "0" | YahabResult: OK | Clean memory | |
| 21 | DLL | YahabFunctions.TST_YAHAB | "$00C2", "$2FF00", "$FFFF", "0" | YahabResult: $0000 (HEX) | Check memory | |
| 22 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108C", "$8010", "0" | YahabResult: OK | Close interrupt, write 0 to ZIZ_ENABLE | WRITE |
| 23 | DLL | MatrixFunctions.CON | "J5-22" | -- | | |
| 24 | DLL | MatrixFunctions.DISCON | "J5-22" | -- | | |
| 25 | InfoMessage | SubTest | "Standard results display section" | -- | | call UNCOND |

### LocalVars

None.

### Notes
- TST_YAHAB commands: $00C2 (read/check memory), $00C3 (clean memory), $00C5 (write register), $00C9, $00C0.
- All TST_YAHAB have 3 output rows. Result column has HEX tolerances: $0000, $4, $3.
- $00C2/$00C3/$00C0/$00C9 are unique commands (not standard read/write). They still use 3-row output pattern.
- CON/DISCON J5-22 used as pulse trigger (connect then immediately disconnect).
- pin A-J1/04 -> J1-04.

---

---

## Test 46 -- DC Inputs to A/D

**Purpose:** Comprehensive A/D converter test -- drive analog voltages via CON_AO_DC/AO_SET to each channel, read back via TST_YAHAB A/D ($00C6), offset-correct with calculate, verify with comp_param. Tests channels S1, S3, S17, D4, D6, D7, D10, D11, D12, D13, D17, V_BACK, D20.

**TXT:** `TXT_OUTPUT/46.txt` (test 31 in legacy numbering)

### Step Table

This test follows a repeating pattern per A/D channel:

**Per-channel pattern (single-input channels like S1, S3, S17):**
1. CON_AO_DC pin, 0V (connect analog output at 0V)
2. Wait 200ms
3. TST_YAHAB $00C6 READ addr -> OFFSET (GlobalVar)
4. AO_SET pin, voltage (-9V to +9V sweep)
5. Wait 200ms
6. TST_YAHAB $00C6 READ addr -> MEASURED (GlobalVar)
7. calculate minus MEASURED OFFSET MEASURED
8. comp_param expected +/- tolerance -> PASS
9. (repeat steps 4-8 for each voltage: -9V, -6V, -3V, 0V, 3V, 6V, 9V)
10. AO_SET pin, 0V (reset)
11. Wait 500ms

**Per-channel pattern (dual-input channels like D4, D6, D7, D10-D13, D17, D20):**
- Same but with two CON_AO_DC calls (ref + signal)

| # | OTM Type | DLL/Class/Method | Inputs | Outputs | DiagnosticRemark | Notes |
|---|----------|-----------------|--------|---------|------------------|-------|
| 1 | DLL | SystemFunctions.idr | "A: Init", "EMPTY", "EMPTY", "EMPTY" | -- | | |
| 2 | DLL | DmmFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- | | |

**Channel mapping:**

| Channel | AO Pin | A/D Address | Ref Pin | Notes |
|---------|--------|-------------|---------|-------|
| S1 | J3-28 | $4008 | -- | Single input |
| S3 | J4-30 | $4028 | -- | Single input |
| S17 | J3-29 | $4009 | -- | Single input |
| D4 | J5-40 | $430A | J5-41 | Dual input |
| D6 | J9-25 | $450A | J9-26 | Dual input |
| D7 | J9-27 | $460A | J9-28 | Dual input |
| D10 | J6-42 | $410B | J6-01 | Dual input |
| D11 | J6-43 | $420B | J6-01 | Dual input |
| D12 | J4-20 | $430B | J4-21 | Dual input |
| D13 | J4-23 | $440B | J4-22 | Dual input |
| D17 | J5-90 | $400C | J5-97 | Dual input |
| V_BACK | -- | $500C | -- | Special test |
| D20 | J5-39 | $580C | J5-38 | Dual input |

**comp_param values (per voltage):**

| Input V | Expected | Tolerance |
|---------|----------|-----------|
| -9V | 4.47 | +/- 0.1 |
| -6V | 2.98 | +/- 0.1 |
| -3V | 1.49 | +/- 0.1 |
| 0V | 0V | +/- 0.05 |
| 3V | -1.49 | +/- 0.1 |
| 6V | -2.98 | +/- 0.1 |
| 9V | -4.47 | +/- 0.1 |

All comp_param are absorbed (comparison done in C# wrapper, OTM checks PASS boolean only).

**Per-channel OTM step sequence (example for S1):**

| Step | OTM Type | DLL/Class/Method | Inputs | Outputs | Notes |
|------|----------|-----------------|--------|---------|-------|
| a | DLL | AnalogOutputFunctions.CON_AO_DC | "J3-28", "0V" | -- | |
| b | Wait | -- | 0.2 SEC | -- | |
| c | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4008", "-", "OFFSET" | Row2: OFFSET (GlobalVar), Row3: OK | READ |
| d | DLL | AnalogOutputFunctions.AO_SET | "J3-28", "-9V" | -- | |
| e | Wait | -- | 0.2 SEC | -- | |
| f | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4008", "-", "MEASURED" | Row2: MEASURED (GlobalVar), Row3: OK | READ |
| g | Math.Sub | -- | MEASURED, OFFSET -> MEASURED | -- | calculate minus |
| h | (absorbed) | | comp_param 4.47/0.1 | PASS | |
| i-n | (repeat for -6V, -3V, 0V, 3V, 6V, 9V) | | | | |
| o | DLL | AnalogOutputFunctions.AO_SET | "J3-28", "0V" | -- | Reset |
| p | Wait | -- | 0.5 SEC | -- | |

**Special V_BACK section (lines 584-594):**

| Step | OTM Type | DLL/Class/Method | Inputs | Outputs | Notes |
|------|----------|-----------------|--------|---------|-------|
| V1 | (skipped) | CMD_3210005 | -- | -- | Unresolvable CMD_ artifact |
| V2 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1090", "$4000", "-" | OK | WRITE |
| V3 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$500C", "-", "MEASURED" | MEASURED, OK | READ D19 A/D |
| V4 | (absorbed) | | comp_param -1.8/0.2 | PASS | [-2.0, -1.6] |
| V5 | (skipped) | CMD_3210008 | -- | -- | Unresolvable |
| V6 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1090", "$0000", "-" | OK | WRITE |
| V7 | (skipped) | CMD_3210007 | -- | -- | Unresolvable |
| V8 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$500C", "-", "MEASURED" | MEASURED, OK | READ |
| V9 | (absorbed) | | comp_param 0/0.5 | PASS | [-0.5, 0.5] |

**End section (lines 647-663):**

| Step | OTM Type | Notes |
|------|----------|-------|
| E1 | DLL | TST_YAHAB $00C4 READ $1184 -> MEASURED (OK) |
| E2 | DLL | AO_SET J5-39, 0V (reset) |
| E3 | Wait | 0.5 SEC |
| E4 | DLL | TST_YAHAB $00D5 WRITE $1980 $0100 -> OK (reset via Port 1980) |
| E5 | Wait | 1 SEC |
| E6 | DLL | TST_YAHAB $00D5 WRITE $1980 0 -> OK |
| E7 | Wait | 25 SEC |
| E8 | DLL | TST_YAHAB $00C4 READ $1184 -> MEASURED (OK) |
| LAST | InfoMessage | SubTest - call UNCOND |

### LocalVars

| Name | Type | Usage |
|------|------|-------|
| SEQ NO. | String | `set SEQ NO. 47` -- reference only, not used as function input. Skip. |
| STRING NO. | String | `set STRING NO. 1` -- reference only. Skip. |
| DAC | String | `set DAC A-J9/27` and `set DAC A-J5/39` -- only used as documentation for D7/D20 sections. The actual function calls use literal pins. Skip. |
| ADRESS | String | `set ADRESS $460A` and `set ADRESS $580C` -- documentation only. Skip. |
| OFFSET | GlobalVar | TST_YAHAB READ output (offset measurement at 0V) |
| MEASURED | GlobalVar | TST_YAHAB READ output (signal measurement) -> calculate -> comp_param |

### Notes
- All `set` commands produce values only used as documentation/comments, not as actual function inputs. All calls use literal pin names and addresses. All SetValue steps are skipped per Rule 4.
- `calculate minus MEASURED OFFSET MEASURED` -> OTM Math.Sub: MEASURED = MEASURED - OFFSET.
- comp_param is absorbed in every case. OTM checks PASS (BULEAN 1,1).
- 3 CMD_ lines (CMD_3210005, CMD_3210008, CMD_3210007) are unresolvable artifacts -- skip them.
- CON_AO_DC/AO_SET are AnalogOutputFunctions wrapper calls.
- TST_YAHAB $00C6 READ outputs MEASURED or OFFSET as GlobalVar (direction column = var name).
- Total estimated OTM steps: ~300+ (13 channels x ~20 steps + overhead).
- Pin cleaning: A-J3/28 -> J3-28, A-J5/41 -> J5-41, etc.

---

## Test 47 -- AO Subroutine (Analog Output D/A Test)

**Purpose:** Subroutine that tests an analog output (D/A converter) channel. Sets DAC to 7 voltage levels (-9V, -6V, -3V, 0V, +3V, +6V, +9V), reads back via YAHAB A/D ($00C6), subtracts offset, and verifies with comp_param. No flow control. Called as subroutine from parent tests that set up the DAC/ADRESS LocalVars.

**LocalVars:** OFFSET (baseline reading at 0V), MEASURED (A/D reading), ADRESS (YAHAB A/D address, set by caller), DAC (DAC channel name, set by caller)

**Flow Control:** None -- purely linear with 7 comp_param instances absorbed.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper.AnalogOutputFunctions | CON_AO_DC | channel=DAC | voltage="0V" | | | -- | | Baseline: connect DAC at 0V |
| 2 | SystemSteps | Wait | -- | 200 ms | | | | -- | | delay MIL 200 |
| 3 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C6" | address=ADRESS | value="-" | direction=OFFSET | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | READ: baseline -> OFFSET |
| 4 | DLL | MASHA_Wrapper.AnalogOutputFunctions | AO_SET | channel=DAC | voltage="-9V" | | | -- | | Set DAC to -9V |
| 5 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C6" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | READ -> MEASURED |
| 6 | SystemSteps | Math.Sub | -- | MEASURED - OFFSET -> MEASURED | | | | -- | | calculate minus MEASURED OFFSET MEASURED |
| 7 | -- | -- | comp_param | 4.47 | TOL +/- 0.1 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: check MEASURED in [4.37, 4.57]. Actual range inside wrapper. |
| 8 | DLL | MASHA_Wrapper.AnalogOutputFunctions | AO_SET | channel=DAC | voltage="-6V" | | | -- | | Set DAC to -6V |
| 9 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 10 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C6" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | READ -> MEASURED |
| 11 | SystemSteps | Math.Sub | -- | MEASURED - OFFSET -> MEASURED | | | | -- | | |
| 12 | -- | -- | comp_param | 2.98 | TOL +/- 0.1 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [2.88, 3.08] |
| 13 | DLL | MASHA_Wrapper.AnalogOutputFunctions | AO_SET | channel=DAC | voltage="-3V" | | | -- | | Set DAC to -3V |
| 14 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 15 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C6" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | READ -> MEASURED |
| 16 | SystemSteps | Math.Sub | -- | MEASURED - OFFSET -> MEASURED | | | | -- | | |
| 17 | -- | -- | comp_param | 1.49 | TOL +/- 0.1 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [1.39, 1.59] |
| 18 | DLL | MASHA_Wrapper.AnalogOutputFunctions | AO_SET | channel=DAC | voltage="0V" | | | -- | | Set DAC to 0V |
| 19 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 20 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C6" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | READ -> MEASURED |
| 21 | SystemSteps | Math.Sub | -- | MEASURED - OFFSET -> MEASURED | | | | -- | | |
| 22 | -- | -- | comp_param | 0 | TOL +/- 0.05 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [-0.05, 0.05] (tighter tolerance at 0V) |
| 23 | DLL | MASHA_Wrapper.AnalogOutputFunctions | AO_SET | channel=DAC | voltage="3V" | | | -- | | Set DAC to +3V |
| 24 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 25 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C6" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | READ -> MEASURED |
| 26 | SystemSteps | Math.Sub | -- | MEASURED - OFFSET -> MEASURED | | | | -- | | |
| 27 | -- | -- | comp_param | -1.49 | TOL +/- 0.1 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [-1.59, -1.39] |
| 28 | DLL | MASHA_Wrapper.AnalogOutputFunctions | AO_SET | channel=DAC | voltage="6V" | | | -- | | Set DAC to +6V |
| 29 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 30 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C6" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | READ -> MEASURED |
| 31 | SystemSteps | Math.Sub | -- | MEASURED - OFFSET -> MEASURED | | | | -- | | |
| 32 | -- | -- | comp_param | -2.98 | TOL +/- 0.1 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [-3.08, -2.88] |
| 33 | DLL | MASHA_Wrapper.AnalogOutputFunctions | AO_SET | channel=DAC | voltage="9V" | | | -- | | Set DAC to +9V |
| 34 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 35 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C6" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK: -99999999<=X<=999999999 INT) | | READ -> MEASURED |
| 36 | SystemSteps | Math.Sub | -- | MEASURED - OFFSET -> MEASURED | | | | -- | | |
| 37 | -- | -- | comp_param | -4.47 | TOL +/- 0.1 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [-4.57, -4.37] |
| 38 | DLL | MASHA_Wrapper.AnalogOutputFunctions | AO_SET | channel=DAC | voltage="0V" | | | -- | | Return DAC to 0V |
| 39 | SystemSteps | Wait | -- | 500 ms | | | | -- | | delay MIL 500 |
| 40 | -- | -- | (return) | | | | | -- | | return 2 |

**comp_param Absorption (7 instances):**
- Steps 7, 12, 17, 22, 27, 32, 37 are all absorbed into their preceding TST_YAHAB READ step.
- In OTM DB: the TST_YAHAB output Row3 (Value) gets VarMins=1, VarMaxs=1, units=BULEAN (PASS).
- The actual numeric range is computed inside the C# wrapper's comp_param logic, not stored in OTM DB.

**Notes:**
- This is a subroutine (starts with no `test` line, ends with `return 2`).
- DAC and ADRESS are LocalVars set by the calling test before invoking this subroutine.
- $00C6 = read from A/D (CPU1 side). The OFFSET subtraction compensates for DAC zero-point drift.
- Voltage steps are symmetric: -9V, -6V, -3V, 0V, +3V, +6V, +9V.
- A/D reads ~half the DAC voltage (voltage divider on YAHAB card).
- Actual DLL step count: 16 (8x AO_SET/CON_AO_DC + 8x TST_YAHAB).

---

---

## Test 48 -- Resolvers Test (6-Channel)

**Purpose:** Tests all 6 resolver channels (channels 1-5 and 0) by setting resolver angles via RO_SET and reading back via TST_YAHAB $00C8. Channel 2 also includes VAC measurements of SIN/COS components at 30 and 45 degrees. Contains 6 repeated "zero-or-360" If/Else patterns (all forward jumps) at the 0-degree calibration point of each channel.

**LocalVars:** MEASURED (resolver angle reading, re-initialized to 0 for each channel), RESULT-END (DMM measurement for VAC checks)

**Flow Control:** 6x If/Else pairs (L48-1/2, L48-3/4, L48-5/6, L48-7/8, L48-9/10, L48-11/12) -- all forward jumps handling 0/360 degree ambiguity.

### Channel 1 (Resolver "Cannon", RO-02, A-J3/10;12)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper.SystemFunctions | idr | channel="A" | flag1="Init" | flag2="EMPTY" | flag3="EMPTY" | -- | | |
| 2 | DLL | MASHA_Wrapper.DmmFunctions | DMM_SETUP | mode="VDC" | range="AUTO-DMM" | resolution="MID" | | -- | | |
| 3 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J9/01(SR" | | | | -- | Connect Vref to RESOLVER | |
| 4 | DLL | MASHA_Wrapper.MatrixFunctions | CON | pin="A-J9/02(SR" | | | | -- | | |
| 5 | SystemSteps | SetValue | -- | MEASURED="0" | | | | -- | | Channel 1: Cannon |
| 6 | DLL | MASHA_Wrapper.PowerSupplyFunctions | CON_VREF | channel="RO-02" | refType="REF EXTERN" | ratio="1" | | -- | | |
| 7 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 8 | DLL | MASHA_Wrapper.ResolverFunctions | CON_RO | channel="RO-02" | pins="A-J3/10;12" | | | -- | | |
| 9 | SystemSteps | Wait | -- | 3000 ms | | | | -- | | delay SEC 3 |
| 10 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel="RO-02" | voltage="11.8V" | angle="0" | | -- | | 0 degrees |
| 11 | SystemSteps | Wait | -- | 2000 ms | | | | -- | | delay SEC 2 |
| 12 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address="channel1" | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (1st read, settle) |
| 13 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 14 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address="channel1" | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (2nd read, stable) |
| -- | **--- Zero-or-360 Check (L48-1/L48-2) ---** | | | | | | | | | |
| 15 | -- | -- | comp_param | 0 | TOL +/- 0.05 | MEASURED | | OK (absorbed) | | Near 0? Uses OK not PASS (no criteria stored) |
| 16 | Flow | If | -- | step 15 result == 1 (PASS) | | | | -- | | case MEAS=PAR 4 LABEL L48-1 1 |
| 17 | Flow | ↳ GoTo L48-1 | -- | | | | | -- | | Jump to 0-degree branch |
| 18 | Flow | EndIf | -- | | | | | -- | | |
| 19 | -- | -- | comp_param | 360 | TOL +/- 0.05 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Near 360? Criteria: PASS |
| 20 | Flow | GoTo L48-2 | -- | | | | | -- | | case uncond LABEL L48-2 |
| 21 | Flow | **[L48-1]** | -- | | | | | -- | | label L48-1: 0-degree branch |
| 22 | -- | -- | comp_param | 0 | TOL +/- 0.05 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Formal 0-degree check |
| 23 | Flow | **[L48-2]** | -- | | | | | -- | | label L48-2: merge |
| 24 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel="RO-02" | voltage="11.8V" | angle="6" | | -- | | 6 degrees |
| 25 | SystemSteps | Wait | -- | 2000 ms | | | | -- | | |
| 26 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address="channel1" | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (1st) |
| 27 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 28 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address="channel1" | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (2nd) |
| 29 | -- | -- | comp_param | 6 | TOL +/- 0.05 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [5.95, 6.05] |
| 30-36 | *(same pattern)* | RO_SET 12 -> TST_YAHAB x2 -> comp_param 12+/-0.05 | | | | | | PASS | | 12 degrees |
| 37-43 | *(same pattern)* | RO_SET 18 -> TST_YAHAB x2 -> comp_param 18+/-0.05 | | | | | | PASS | | 18 degrees |
| 44-50 | *(same pattern)* | RO_SET 342 -> TST_YAHAB x2 -> comp_param 342+/-0.05 | | | | | | PASS | | 342 degrees |
| 51-57 | *(same pattern)* | RO_SET 348 -> TST_YAHAB x2 -> comp_param 348+/-0.05 | | | | | | PASS | | 348 degrees |
| 58-64 | *(same pattern)* | RO_SET 354 -> TST_YAHAB x2 -> comp_param 354+/-0.05 | | | | | | PASS | | 354 degrees |
| 65 | DLL | MASHA_Wrapper.ResolverFunctions | DISCON_RO | channel="RO-02" | pins="A-J3/10;12" | | | -- | | Disconnect channel 1 |

### Channel 2 (Resolver "Mirror Elevation", RO-01, A-J3/08;27) -- includes VAC measurements

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 66 | SystemSteps | SetValue | -- | MEASURED="0" | | | | -- | | Channel 2: Mirror Elevation |
| 67 | DLL | MASHA_Wrapper.PowerSupplyFunctions | CON_VREF | channel="RO-01" | refType="REF EXTERN" | ratio="1" | | -- | | |
| 68 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 69 | DLL | MASHA_Wrapper.ResolverFunctions | CON_RO | channel="RO-01" | pins="A-J3/08;27" | | | -- | | |
| 70 | SystemSteps | Wait | -- | 1000 ms | | | | -- | | delay SEC 1 |
| 71 | DLL | MASHA_Wrapper.DmmFunctions | DMM_SETUP | mode="VAC" | range="AUTO-DMM" | resolution="MID" | | -- | | Switch to VAC for SIN/COS |
| 72 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel="RO-01" | voltage="11.8V" | angle="30" | | -- | | 30 degrees |
| 73 | SystemSteps | Wait | -- | 1000 ms | | | | -- | | |
| 74 | DLL | MASHA_Wrapper.MatrixFunctions | CON_MAT | dmm="DMM-1" | pinHi="A-J9/36" | pinLo="A-J9/35" | | -- | SIN | Connect DMM to SIN |
| 75 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 76 | DLL | MASHA_Wrapper.MeasurementFunctions | store_mes | dmm="dmm-1" | count="1" | delay="0" | result=RESULT-END | -- | | Absorbed into DMM_READ: measure SIN voltage |
| 77 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON_MAT | dmm="DMM-1" | pinHi="A-J9/35" | pinLo="A-J9/35" | | -- | | Disconnect DMM |
| 78 | -- | -- | comp_param | 5.8 | TOL +/- 0.4 | RESULT-END | | PASS (1<=X<=1 BULEAN) | SIN 30deg | Absorbed: [5.4, 6.2] |
| 79 | DLL | MASHA_Wrapper.MatrixFunctions | CON_MAT | dmm="DMM-1" | pinHi="A-J9/34" | pinLo="A-J9/33" | | -- | COS | Connect DMM to COS |
| 80 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 81 | DLL | MASHA_Wrapper.MeasurementFunctions | store_mes | dmm="dmm-1" | count="1" | delay="0" | result=RESULT-END | -- | | Absorbed: measure COS voltage |
| 82 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON_MAT | dmm="DMM-1" | pinHi="A-J9/34" | pinLo="A-J9/33" | | -- | | |
| 83 | -- | -- | comp_param | 10.1 | TOL +/- 0.4 | RESULT-END | | PASS (1<=X<=1 BULEAN) | COS 30deg | Absorbed: [9.7, 10.5] |
| 84 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel="RO-01" | voltage="11.8V" | angle="45" | | -- | | 45 degrees |
| 85 | SystemSteps | Wait | -- | 1000 ms | | | | -- | | |
| 86 | DLL | MASHA_Wrapper.MatrixFunctions | CON_MAT | dmm="DMM-1" | pinHi="A-J9/36" | pinLo="A-J9/35" | | -- | SIN | Connect DMM to SIN |
| 87 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 88 | DLL | MASHA_Wrapper.MeasurementFunctions | store_mes | dmm="dmm-1" | count="1" | delay="0" | result=RESULT-END | -- | | Measure SIN 45deg |
| 89 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON_MAT | dmm="DMM-1" | pinHi="A-J9/36" | pinLo="A-J9/35" | | -- | | |
| 90 | -- | -- | comp_param | 8.2 | TOL +/- 0.4 | RESULT-END | | PASS (1<=X<=1 BULEAN) | SIN 45deg | Absorbed: [7.8, 8.6] |
| 91 | DLL | MASHA_Wrapper.MatrixFunctions | CON_MAT | dmm="DMM-1" | pinHi="A-J9/34" | pinLo="A-J9/33" | | -- | COS | Connect DMM to COS |
| 92 | SystemSteps | Wait | -- | 500 ms | | | | -- | | |
| 93 | DLL | MASHA_Wrapper.MeasurementFunctions | store_mes | dmm="dmm-1" | count="1" | delay="0" | result=RESULT-END | -- | | Measure COS 45deg |
| 94 | DLL | MASHA_Wrapper.MatrixFunctions | DISCON_MAT | dmm="DMM-1" | pinHi="A-J9/34" | pinLo="A-J9/33" | | -- | | |
| 95 | -- | -- | comp_param | 8.2 | TOL +/- 0.4 | RESULT-END | | PASS (1<=X<=1 BULEAN) | COS 45deg | Absorbed: [7.8, 8.6] |
| -- | **--- Channel 2: Switch back to VDC for angle readings ---** | | | | | | | | | |
| 96 | DLL | MASHA_Wrapper.DmmFunctions | DMM_SETUP | mode="VDC" | range="AUTO-DMM" | resolution="MID" | | -- | | Switch back to VDC |
| 97 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel="RO-01" | voltage="11.8V" | angle="0" | | -- | | 0 degrees |
| 98 | SystemSteps | Wait | -- | 1000 ms | | | | -- | | |
| 99 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address="channel2" | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK), Row3: Value (OK) | | READ |
| -- | **--- Zero-or-360 Check (L48-3/L48-4) ---** | | | | | | | | | |
| 100 | -- | -- | comp_param | 0 | TOL +/- 0.05 | MEASURED | | OK (absorbed) | | Near 0? |
| 101 | Flow | If | -- | step 100 result == 1 (PASS) | | | | -- | | |
| 102 | Flow | ↳ GoTo L48-3 | -- | | | | | -- | | |
| 103 | Flow | EndIf | -- | | | | | -- | | |
| 104 | -- | -- | comp_param | 360 | TOL +/- 0.05 | MEASURED | | PASS | | Near 360? |
| 105 | Flow | GoTo L48-4 | -- | | | | | -- | | |
| 106 | Flow | **[L48-3]** | -- | | | | | -- | | |
| 107 | -- | -- | comp_param | 0 | TOL +/- 0.05 | MEASURED | | PASS | | Formal 0-degree |
| 108 | Flow | **[L48-4]** | -- | | | | | -- | | Merge |
| 109-162 | *(Channel 2 angle tests at 6, 12, 18, 342, 348, 354 degrees -- inverted readings)* | TST_YAHAB $00C8 -> comp_param | | | | | | PASS | | Ch2 reads 360-angle (e.g., RO_SET 6 -> comp_param 354) |
| 163 | DLL | MASHA_Wrapper.ResolverFunctions | DISCON_RO | channel="RO-01" | pins="A-J3/08;27" | | | -- | | Disconnect channel 2 |

### Channel 3 (Resolver "Mirror Traverse", RO-01, A-J3/19;21)

Same pattern as Channel 1 but with labels L48-5/L48-6. Angles: 0(+360 check), 6, 12, 18, 342, 348, 354.

| Step | OTM Type | Notes |
|------|----------|-------|
| 164-168 | SetValue(MEASURED=0), CON_VREF(RO-01), Wait, CON_RO(RO-01, A-J3/19;21), Wait(3s) | Channel setup |
| 169-177 | RO_SET 0 -> TST_YAHAB x2 -> **If/Else L48-5/L48-6** (0/360 check) | Zero-or-360 pattern |
| 178-219 | RO_SET {6,12,18,342,348,354} -> TST_YAHAB x2 -> comp_param for each | Linear angle tests |
| 220 | DISCON_RO(RO-01, A-J3/19;21) | Disconnect |

### Channel 4 (Resolver "Roll Inclinometer", RO-02, A-J6/12;13)

Same pattern with labels L48-7/L48-8. Angles: 0(+360 check), 6, 12, 18, 342, 348, 354.

| Step | OTM Type | Notes |
|------|----------|-------|
| 221-225 | SetValue, CON_VREF(RO-02), Wait, CON_RO(RO-02, A-J6/12;13), Wait(3s) | Channel setup |
| 226-234 | RO_SET 0 -> TST_YAHAB x2 -> **If/Else L48-7/L48-8** | Zero-or-360 pattern |
| 235-276 | RO_SET {6,12,18,342,348,354} -> TST_YAHAB x2 -> comp_param | Linear |
| 277 | DISCON_RO(RO-02, A-J6/12;13) | Disconnect |

### Channel 5 (Resolver "Yaw Inclinometer", RO-02, A-J6/08;03)

Same pattern with labels L48-9/L48-10.

| Step | OTM Type | Notes |
|------|----------|-------|
| 278-282 | SetValue, CON_VREF(RO-02), Wait, CON_RO(RO-02, A-J6/08;03), Wait(3s) | Channel setup |
| 283-291 | RO_SET 0 -> TST_YAHAB x2 -> **If/Else L48-9/L48-10** | Zero-or-360 pattern |
| 292-333 | RO_SET {6,12,18,342,348,354} -> TST_YAHAB x2 -> comp_param | Linear |
| 334 | DISCON_RO(RO-02, A-J6/08;03) | Disconnect |

### Channel 0 (Resolver "Commander Aim", RO-02, A-J9/12;10)

Same pattern with labels L48-11/L48-12. Note: 0-degree 360 fallback uses tighter tolerance (+/-0.03).

| Step | OTM Type | Notes |
|------|----------|-------|
| 335-339 | SetValue, CON_VREF(RO-02), Wait, CON_RO(RO-02, A-J9/12;10), Wait(3s) | Channel setup |
| 340-348 | RO_SET 0 -> TST_YAHAB x2 -> **If/Else L48-11/L48-12** (comp_param 360 uses +/-0.03) | Zero-or-360 pattern |
| 349-390 | RO_SET {6,12,18,342,348,354} -> TST_YAHAB x2 -> comp_param | Linear |
| 391 | DISCON_RO(RO-02, A-J9/12;10) | Disconnect |
| 392 | InfoMessage | SubTest | Caption="Standard Section" | Body="Start of section" | call UNCOND |

**Zero-or-360 Pattern (repeated 6 times):**
```
comp_param(0, +/-tol, MEASURED)     -- is it near 0?
If (PASS, near 0) GoTo L48-N       -- yes: use 0-degree criteria
  comp_param(360, +/-tol, MEASURED) -- no: check near 360
  GoTo L48-N+1                      -- skip to merge
[L48-N] comp_param(0, +/-tol)       -- formal 0-degree pass
[L48-N+1] merge
```

**comp_param Absorption:** All comp_param instances are absorbed. In OTM DB, TST_YAHAB output Row3 gets VarMins=1, VarMaxs=1 (PASS/BULEAN). The numeric tolerance (+/-0.05 or +/-0.03) is computed inside the C# wrapper.

**Notes:**
- Line 1 `test 35` -- skipped.
- Line 3 `screen 50 |NO STOP` -- skipped.
- $00C8 = resolver read command. Address is the Hebrew channel identifier (e.g., "1 ערוץ" = "channel 1").
- Hebrew channel names: "תותח" = Cannon, "מראה בהגבהה" = Mirror Elevation, "מראה בצידוד" = Mirror Traverse, "מד נטיה גלגול" = Roll Inclinometer, "מד נטיה סבסוב" = Yaw Inclinometer, "כוונת מפקד" = Commander Aim.
- Channel 2 has unique VAC measurements (SIN/COS) using store_mes -> DMM_READ pattern before switching to angle readings.
- Channel 2 angle readings are inverted: RO_SET 6 -> comp_param 354, RO_SET 12 -> comp_param 348, etc.
- Actual DLL step count: ~200+ (extensive test across 6 channels).

---

---

## Test 49 -- Resolver Subroutine (Generic Single-Channel)

**Purpose:** Generic resolver test subroutine for a single channel. Tests 7 angles (0, 30, 90, 135, 180, 240, 315 degrees) via RO_SET and TST_YAHAB $00C8 read. Contains single zero-or-360 If/Else at 0 degrees, then 6 linear angle checks. Called as subroutine from parent tests that set RO-CHAN and ADRESS and YAHAB-INP LocalVars.

**LocalVars:** MEASURED (resolver reading, init=0), RO-CHAN (resolver channel ID, set by caller), ADRESS (YAHAB address, set by caller), YAHAB-INP (pin pair, set by caller)

**Flow Control:** Single If/Else pair (L49-1) -- forward jump for 0/360 ambiguity + dec_failur absorbed.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | SystemSteps | SetValue | -- | MEASURED="0" | | | | -- | | set MEASURED 0 |
| 2 | DLL | MASHA_Wrapper.PowerSupplyFunctions | CON_VREF | channel=RO-CHAN | refType="REF EXTERN" | ratio="1" | | -- | | |
| 3 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 4 | DLL | MASHA_Wrapper.ResolverFunctions | CON_RO | channel=RO-CHAN | pins=YAHAB-INP | | | -- | | |
| 5 | SystemSteps | Wait | -- | 3000 ms | | | | -- | | delay SEC 3 |
| 6 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel=RO-CHAN | voltage="11.8V" | angle="0" | | -- | | 0 degrees |
| 7 | SystemSteps | Wait | -- | 2000 ms | | | | -- | | delay SEC 2 |
| 8 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (1st, settle) |
| 9 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 10 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (2nd, stable) |
| -- | **--- Zero-or-360 Check (L49-1) ---** | | | | | | | | | |
| 11 | -- | -- | comp_param | 0 | TOL +/- 0.022 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Near 0? Tolerance: +/-0.022 |
| 12 | Flow | If | -- | step 11 passed | | | | -- | | case pass LABEL L49-1 |
| 13 | Flow | ↳ GoTo L49-1 | -- | | | | | -- | | Skip 360 check |
| 14 | Flow | EndIf | -- | | | | | -- | | |
| 15 | -- | -- | (dec_failur) | | | | | -- | | Absorbed: forgive comp_param failure |
| 16 | -- | -- | comp_param | 360 | TOL +/- 0.022 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Near 360? Fallback check |
| 17 | Flow | **[L49-1]** | -- | | | | | -- | | label L49-1: merge point |
| -- | **--- 30 degrees ---** | | | | | | | | | |
| 18 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel=RO-CHAN | voltage="11.8V" | angle="30" | | -- | | |
| 19 | SystemSteps | Wait | -- | 2000 ms | | | | -- | | |
| 20 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (1st) |
| 21 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 22 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (2nd) |
| 23 | -- | -- | comp_param | 30 | TOL +/- 0.022 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [29.978, 30.022] |
| -- | **--- 90 degrees ---** | | | | | | | | | |
| 24 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel=RO-CHAN | voltage="11.8V" | angle="90" | | -- | | |
| 25 | SystemSteps | Wait | -- | 2000 ms | | | | -- | | |
| 26 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (1st) |
| 27 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 28 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (2nd) |
| 29 | -- | -- | comp_param | 90 | TOL +/- 0.022 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [89.978, 90.022] |
| -- | **--- 135 degrees ---** | | | | | | | | | |
| 30 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel=RO-CHAN | voltage="11.8V" | angle="135" | | -- | | |
| 31 | SystemSteps | Wait | -- | 2000 ms | | | | -- | | |
| 32 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (1st) |
| 33 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 34 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (2nd) |
| 35 | -- | -- | comp_param | 135 | TOL +/- 0.022 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [134.978, 135.022] |
| -- | **--- 180 degrees ---** | | | | | | | | | |
| 36 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel=RO-CHAN | voltage="11.8V" | angle="180" | | -- | | |
| 37 | SystemSteps | Wait | -- | 2000 ms | | | | -- | | |
| 38 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (1st) |
| 39 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 40 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (2nd) |
| 41 | -- | -- | comp_param | 180 | TOL +/- 0.022 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [179.978, 180.022] |
| -- | **--- 240 degrees ---** | | | | | | | | | |
| 42 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel=RO-CHAN | voltage="11.8V" | angle="240" | | -- | | |
| 43 | SystemSteps | Wait | -- | 2000 ms | | | | -- | | |
| 44 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (1st) |
| 45 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 46 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (2nd) |
| 47 | -- | -- | comp_param | 240 | TOL +/- 0.022 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [239.978, 240.022] |
| -- | **--- 315 degrees ---** | | | | | | | | | |
| 48 | DLL | MASHA_Wrapper.PowerSupplyFunctions | RO_SET | channel=RO-CHAN | voltage="11.8V" | angle="315" | | -- | | |
| 49 | SystemSteps | Wait | -- | 2000 ms | | | | -- | | |
| 50 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (1st) |
| 51 | SystemSteps | Wait | -- | 200 ms | | | | -- | | |
| 52 | DLL | MASHA_Wrapper.YahabFunctions | TST_YAHAB | command="$00C8" | address=ADRESS | value="-" | direction=MEASURED | Row1: YahabResult (hidden), Row2: Status (visible, OK: 1<=X<=1 BULEAN), Row3: Value (OK) | | READ (2nd) |
| 53 | -- | -- | comp_param | 315 | TOL +/- 0.022 | MEASURED | | PASS (1<=X<=1 BULEAN) | | Absorbed: [314.978, 315.022] |
| -- | **--- Disconnect ---** | | | | | | | | | |
| 54 | DLL | MASHA_Wrapper.ResolverFunctions | DISCON_RO | channel=RO-CHAN | pins=YAHAB-INP | | | -- | | Disconnect resolver |
| 55 | -- | -- | (return) | | | | | -- | | return 2 |

**Zero-or-360 Pattern (single instance):**
```
comp_param(0, +/-0.022, MEASURED)   -- is it near 0?
If (passed) GoTo L49-1              -- yes: skip 360 check (0 is already valid)
  (dec_failur -- absorbed)           -- forgive the comp_param failure
  comp_param(360, +/-0.022, MEASURED) -- no: check near 360
[L49-1] merge
```

**comp_param Absorption (7 instances + 2 flow control):**
- Steps 11, 16 are flow-control comp_params (0/360 check). Both absorbed.
- Steps 23, 29, 35, 41, 47, 53 are linear angle checks. All absorbed.
- In OTM DB: TST_YAHAB output Row3 gets VarMins=1, VarMaxs=1, units=BULEAN (PASS).
- dec_failur at step 15 is absorbed (forgives the comp_param 0 failure before trying 360).

**Notes:**
- This is a subroutine (no `test` line, ends with `return 2`). Called by parent tests that set RO-CHAN, ADRESS, YAHAB-INP.
- $00C8 = resolver read command. ADRESS set by caller (e.g., Hebrew channel identifier).
- Double-read pattern (TST_YAHAB x2 at each angle) ensures stable measurement.
- Tolerance +/-0.022 degrees is very tight (0.022 = ~1.3 arc-minutes).
- 7 angles tested: 0, 30, 90, 135, 180, 240, 315 -- covering all quadrants.
- Actual DLL step count: 17 (1x CON_VREF + 1x CON_RO + 7x RO_SET + 14x TST_YAHAB + 1x DISCON_RO... but 14 TST_YAHAB reads + 7 RO_SET = 24 DLL calls).

---

## Test 50 -- Gyro Elevation Transducer

**TXT file:** 50.txt (legacy test 36)
**Purpose:** Gyro elevation loop check -- servo calibration, BODE/spectrum analysis, then analog voltage measurements with offset compensation and A/D readback via YAHAB.

### OTM Step Table

| # | Type | Function | DLL/Class.Method | Params / Details | Output / Criteria |
|---|------|----------|-----------------|------------------|-------------------|
| 1 | DLL | idr | SystemFunctions.IdrClrFlg | "A", "EMPTY", "EMPTY", "EMPTY" | -- |
| 2 | Skip | screen 50 NO STOP | -- | Status display | -- |
| 3 | DLL | INIT_SLOOP | SystemFunctions.INIT_SLOOP | (no params) | -- |
| 4 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- |
| 5 | DLL | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | "K2(CARD)", "1", "1" | -- |
| 6 | DLL | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | "K3(CARD)", "1", "0" | -- |
| 7 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 8 | DLL | CON | SwitchingFunctions.CON | "A-J3/90;80" | -- |
| 9 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A2", "0" | -- |
| 10 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A1", "0" | -- |
| 11 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "0" | -- |
| 12 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J3/79", "A-J4/28GND" | DiagRemark: "D2A-2 precise reset" |
| 13 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 14 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXC-7 INP", "MUXB-3 INP", "MUXA-4 OUT", "MUXV-1 INP" | -- |
| 15 | DLL | SERVO_CAL | ServoFunctions.SERVO_CAL | "D2A-2", "0", "10" | -- |
| 16 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J3/79", "A-J4/28GND" | -- |
| 17 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXZ-2 INP", "MUXN-3 OUT", "MUXN-4 OUT", "EMPTY" | DiagRemark: "Close control loop between pins A-J3/98 & A-J3/79" |
| 18 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXC-4 INP", "MUXD-1 INP", "MUXB-4 INP", "EMPTY" | -- |
| 19 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "-1" | -- |
| 20 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "SPEC-CH1", "A-J3/79", "A-J4/28GND" | -- |
| 21 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "SPEC-CH2", "A-J3/98", "A-J4/28GND" | -- |
| 22 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 23 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC1.INI", "30" | -- |
| 24 | Wait | delay | SystemSteps.Wait | 50 s | -- |
| 25 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC1.DAT", "30" | PASS (1<=X<=1) |
| 26 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| 27 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC2.INI", "30" | -- |
| 28 | Wait | delay | SystemSteps.Wait | 15 s | -- |
| 29 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC2.DAT", "30" | PASS (1<=X<=1) |
| 30 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| 31 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC6.INI", "30" | -- |
| 32 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "SPEC-CH1", "A-J3/79", "A-J4/28GND" | -- |
| 33 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "SPEC-CH2", "A-J3/98", "A-J4/28GND" | -- |
| 34 | DLL | DISCON | SwitchingFunctions.DISCON | "A-J3/90;80" | -- |
| 35 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXD-2 INP", "EMPTY", "EMPTY", "EMPTY" | -- |
| 36 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "SPI1/SERVO", "0" | -- |
| 37 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 38 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | DiagRemark: "INIT" |
| 39 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "for MUXT_2", "0V" | DiagRemark: "J7/13" |
| 40 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXT-2 INP", "EMPTY", "EMPTY", "EMPTY" | -- |
| 41 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$8000", "-" | WRITE, 3 rows, Status=OK |
| 42 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/25", "0V" | DiagRemark: "J3/96, J9/25,J9/26" |
| 43 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/26", "0V" | -- |
| 44 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$13FBF", "0V", "-" | WRITE, 3 rows, Status=OK |
| 45 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$2CFEF", "0", "-" | WRITE, 3 rows, Status=OK |
| 46 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 47 | Wait | delay | SystemSteps.Wait | 2 s | -- |
| 48 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 49 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 50 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1 |
| 51 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 52 | Absorbed | set OFFSET5=OFFSET1 | -- | Absorbed: OFFSET5 only used as function input | -- |
| 53 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J3/98", "A-J4/28GND" | -- |
| 54 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 55 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1 |
| 56 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J3/98", "A-J4/28GND" | -- |
| 57 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/45", "A-J4/28GND" | -- |
| 58 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 59 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET3" | -> OFFSET3 |
| 60 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/45", "A-J4/28GND" | -- |
| 61 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J9/31", "A-J4/28GND" | -- |
| 62 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 63 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET4" | -> OFFSET4 |
| 64 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J9/31", "A-J4/28GND" | -- |
| 65 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "SPI1/SERVO", "0.1" | -- |
| 66 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 67 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J3/98", "A-J4/28GND" | -- |
| 68 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 69 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "RG-RESULT" | -> RG-RESULT |
| 70 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J3/98", "A-J4/28GND" | -- |
| 71 | Math | calculate | Math.Sub | RG-RESULT - OFFSET1 -> RESULT-END | -- |
| 72 | Absorbed | comp_param | -- | 1.7 +/-0.2 on RESULT-END | PASS (1<=X<=1) |
| 73 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 74 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J9/31", "A-J4/28GND" | -- |
| 75 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 76 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "RG-RESULT" | -> RG-RESULT |
| 77 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J9/31", "A-J4/28GND" | -- |
| 78 | Math | calculate | Math.Sub | RG-RESULT - OFFSET4 -> RESULT-END | -- |
| 79 | Absorbed | comp_param | -- | 0.87 +/-0.1 on RESULT-END | PASS (1<=X<=1) |
| 80 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4038", "-", "RG-RESULT" | READ, 3 rows, -> RG-RESULT, DiagRemark: "Read A/D S4" |
| 81 | Math | calculate | Math.Mul | OFFSET4 * 0.465 -> OFFSET4-1 | -- |
| 82 | Math | calculate | Math.Sub | RG-RESULT - OFFSET4-1 -> RESULT-END | -- |
| 83 | Absorbed | comp_param | -- | 0.44 +/-0.2 on RESULT-END | PASS (1<=X<=1) |
| 84 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 85 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 86 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "RG-RESULT" | -> RG-RESULT |
| 87 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 88 | Math | calculate | Math.Sub | RG-RESULT - OFFSET5 -> RESULT-END | -- |
| 89 | Absorbed | comp_param | -- | 0.44 +/-0.3 on RESULT-END | PASS (1<=X<=1) |
| 90 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 91 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/45", "A-J4/28GND" | -- |
| 92 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 93 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "RG-RESULT" | -> RG-RESULT |
| 94 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/45", "A-J4/28GND" | -- |
| 95 | Math | calculate | Math.Sub | RG-RESULT - OFFSET3 -> RESULT-END | -- |
| 96 | Absorbed | comp_param | -- | 0.87 +/-0.2 on RESULT-END | PASS (1<=X<=1) |
| 97 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "SPI1/SERVO", "-0.1" | -- |
| 98 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 99 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J3/98", "A-J4/28GND" | -- |
| 100 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 101 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "RG-RESULT" | -> RG-RESULT |
| 102 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J3/98", "A-J4/28GND" | -- |
| 103 | Math | calculate | Math.Sub | RG-RESULT - OFFSET1 -> RESULT-END | -- |
| 104 | Absorbed | comp_param | -- | -1.7 +/-0.2 on RESULT-END | PASS (1<=X<=1) |
| 105 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 106 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J9/31", "A-J4/28GND" | -- |
| 107 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 108 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "RG-RESULT" | -> RG-RESULT |
| 109 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J9/31", "A-J4/28GND" | -- |
| 110 | Math | calculate | Math.Sub | RG-RESULT - OFFSET4 -> RESULT-END | -- |
| 111 | Absorbed | comp_param | -- | -0.87 +/-0.2 on RESULT-END | PASS (1<=X<=1) |
| 112 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4038", "-", "RG-RESULT" | READ, 3 rows, -> RG-RESULT, DiagRemark: "Read A/D S4" |
| 113 | Math | calculate | Math.Mul | OFFSET4 * 0.465 -> OFFSET4-1 | -- |
| 114 | Math | calculate | Math.Sub | RG-RESULT - OFFSET4-1 -> RESULT-END | -- |
| 115 | Absorbed | comp_param | -- | -0.44 +/-0.2 on RESULT-END | PASS (1<=X<=1) |
| 116 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 117 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 118 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "RG-RESULT" | -> RG-RESULT |
| 119 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 120 | Math | calculate | Math.Sub | RG-RESULT - OFFSET4 -> RESULT-END | -- |
| 121 | Absorbed | comp_param | -- | -0.44 +/-0.3 on RESULT-END | PASS (1<=X<=1) |
| 122 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 123 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/45", "A-J4/28GND" | -- |
| 124 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 125 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "RG-RESULT" | -> RG-RESULT |
| 126 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/45", "A-J4/28GND" | -- |
| 127 | Math | calculate | Math.Sub | RG-RESULT - OFFSET3 -> RESULT-END | -- |
| 128 | Absorbed | comp_param | -- | -0.87 +/-0.2 on RESULT-END | PASS (1<=X<=1) |
| 129 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXD-1 INP", "EMPTY", "EMPTY", "EMPTY" | -- |
| 130 | DLL | INIT_SLOOP | SystemFunctions.INIT_SLOOP | (no params) | DiagRemark: "Additional tests" |
| 131 | DLL | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | "K2(CARD)", "1", "1" | -- |
| 132 | DLL | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | "K3(CARD)", "1", "0" | -- |
| 133 | DLL | DCON_AO_AC | AnalogOutputFunctions.DCON_AO_AC | (no params in TXT) | -- |
| 134 | DLL | DISCON | SwitchingFunctions.DISCON | "A-J3/97(SR" | -- |
| 135 | DLL | CON | SwitchingFunctions.CON | "A-J3/97;80" | -- |
| 136 | DLL | CON | SwitchingFunctions.CON | "A-J3/90;80" | -- |
| 137 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A2", "0" | -- |
| 138 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A1", "0" | -- |
| 139 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "1" | DiagRemark: "ELEVATION" |
| 140 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXD-2 INP", "MUXB-4 INP", "MUXA-4 OUT", "EMPTY" | -- |
| 141 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "SPI1/SERVO", "1" | -- |
| 142 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 143 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0010", "-" | WRITE, 3 rows, Status=OK |
| 144 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4068", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D S7" |
| 145 | Absorbed | comp_param | -- | 3.5 +/-0.5V on MEASURED | PASS (1<=X<=1) |
| 146 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0030", "-" | WRITE, 3 rows, Status=OK |
| 147 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4068", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D S7" |
| 148 | Absorbed | comp_param | -- | -1 +/-0.2V on MEASURED | PASS (1<=X<=1) |
| 149 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0050", "-" | WRITE, 3 rows, Status=OK |
| 150 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4068", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D S7" |
| 151 | Absorbed | comp_param | -- | 0 +/-0.5V on MEASURED | PASS (1<=X<=1) |
| 152 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0070", "-" | WRITE, 3 rows, Status=OK |
| 153 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4068", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D S7" |
| 154 | Absorbed | comp_param | -- | 0 +/-0.5V on MEASURED | PASS (1<=X<=1) |
| 155 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0090", "-" | WRITE, 3 rows, Status=OK |
| 156 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 157 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4068", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D S7" |
| 158 | Absorbed | comp_param | -- | 4.5V +/-0.5V on MEASURED | PASS (1<=X<=1) |
| 159 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "SPI1/SERVO", "-1" | -- |
| 160 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 161 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0090", "-" | WRITE, 3 rows, Status=OK |
| 162 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 163 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4068", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D S7" |
| 164 | Absorbed | comp_param | -- | -4.5V +/-0.5V on MEASURED | PASS (1<=X<=1) |
| 165 | DLL | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | "K1(CARD)", "1", "0" | -- |
| 166 | DLL | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | "K2(CARD)", "1", "0" | -- |
| 167 | DLL | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | "K3(CARD)", "1", "0" | -- |
| 168 | DLL | DISCON | SwitchingFunctions.DISCON | "A-J3/90;80" | -- |
| 169 | DLL | DISCON | SwitchingFunctions.DISCON | "A-J3/97;80" | -- |
| 170 | InfoMsg | call | SubTest/InfoMessage | "Standard results display section" | -- |

### LocalVars
`OFFSET1`, `OFFSET3`, `OFFSET4`, `OFFSET5`, `OFFSET4-1`, `RG-RESULT`, `RESULT-END`, `MEASURED`

### Notes
- **OFFSET5 = OFFSET1** via `set` at line 78. Since OFFSET5 is used later in `calculate minus RG-RESULT OFFSET5`, this is NOT absorbable -- it needs a SetValue step or inline substitution. The set captures OFFSET1 at that point, while OFFSET1 is later overwritten. **Must use SetValue: OFFSET5 = OFFSET1.**
- SERVO_CAL has 4 params in TXT but C# takes 3 (signature mismatch -- 4th param "1" dropped).
- SERVO_MUX has 4 params in TXT but C# takes 2 (signature mismatch -- all 4 sent as concatenated or first 2 only).
- Heavy test: ~170 OTM steps. Servo calibration + BODE spectrum analysis + analog measurements + A/D readback.
- DCON_AO_AC at line 176: no params in TXT, C# expects 1 (channel). May need empty string.

---

---

## Test 51 -- Gyro Stabilization Speed Response

**TXT file:** 51.txt (legacy test 47)
**Purpose:** Test mirror velocity input for elevation -- zero voltages, measure offsets, then set AO voltages (+10V/-10V) and verify A/D readback via YAHAB S6 channel, plus DMM readings.

### OTM Step Table

| # | Type | Function | DLL/Class.Method | Params / Details | Output / Criteria |
|---|------|----------|-----------------|------------------|-------------------|
| 1 | DLL | idr | SystemFunctions.IdrClrFlg | "A", "EMPTY", "EMPTY", "EMPTY" | -- |
| 2 | Skip | screen 50 NO STOP | -- | Status display | -- |
| 3 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | -- |
| 4 | Absorbed | set SEQ NO.=52 | -- | Not used as function input | -- |
| 5 | Absorbed | set STRING NO.=1 | -- | Not used as function input | -- |
| 6 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | DiagRemark: "TEST_MIR_VEL_EL input check" |
| 7 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "for MUXT_2", "0V" | DiagRemark: "J7/13" |
| 8 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXT-2 INP", "EMPTY", "EMPTY", "EMPTY" | -- |
| 9 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$8000", "-" | WRITE, 3 rows, Status=OK |
| 10 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/25", "0V" | DiagRemark: "J3/96, J9/25,J9/26" |
| 11 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/26", "0V" | -- |
| 12 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$13FBF", "0V", "-" | WRITE, 3 rows, Status=OK |
| 13 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$2CFEF", "0", "-" | WRITE, 3 rows, Status=OK |
| 14 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 15 | Wait | delay | SystemSteps.Wait | 2 s | -- |
| 16 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 17 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 18 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1 |
| 19 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | (absorbed store_mes) | DisplayName: "OFFSET1", Tol: 0+/-0.1V [-0.1, 0.1] VOLT, Record=1, CompactReport=1 |
| 20 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 21 | DLL | AO_SET | AnalogOutputFunctions.AO_SET | "for MUXT_2", "10V" | DiagRemark: "+10V at A-J7/13" |
| 22 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 23 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 24 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 25 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | -- | DisplayName: "+10V", Tol: -5.1V [-5.37, -4.88] VOLT, Record=1, CompactReport=1 |
| 26 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 27 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0100", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 28 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 29 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D (S6)" |
| 30 | Absorbed | comp_param | -- | 2.44 +/-0.15 on MEASURED | PASS (1<=X<=1) |
| 31 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 32 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0300", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 33 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 34 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D (S6)" |
| 35 | Absorbed | comp_param | -- | 4.22 +/-0.15 on MEASURED | PASS (1<=X<=1) |
| 36 | DLL | AO_SET | AnalogOutputFunctions.AO_SET | "for MUXT_2", "-10V" | DiagRemark: "-10V" |
| 37 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 38 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 39 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 40 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | -- | DisplayName: "-10V", Tol: 5.1V [4.88, 5.37] VOLT, Record=1, CompactReport=1 |
| 41 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 42 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0100", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 43 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 44 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D (S6)" |
| 45 | Absorbed | comp_param | -- | -2.44 +/-0.15 on MEASURED | PASS (1<=X<=1) |
| 46 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 47 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0300", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 48 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 49 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D (S6)" |
| 50 | Absorbed | comp_param | -- | -4.22 +/-0.15 on MEASURED | PASS (1<=X<=1) |
| 51 | InfoMsg | call | SubTest/InfoMessage | "Standard results display section" | -- |

### LocalVars
`OFFSET1`, `MEASURED`

### Notes
- `set SEQ NO.=52` and `set STRING NO.=1` are legacy variables -- absorbed (not needed in OTM).
- DMM_READ at line 32 has tolerance `-5.1V` -> [-5.37, -4.88] VOLT.
- DMM_READ at line 62 has tolerance `5.1V` -> [4.88, 5.37] VOLT.
- AO_SET changes the analog output voltage on-the-fly (channel "for MUXT_2" = virtual MUX channel).

---

---

## Test 52 -- Reset Input Voltages (Subroutine)

**TXT file:** 52.txt (no test header -- subroutine fragment)
**Purpose:** Zero all input voltages at pins J9/26, J9/25, J3/96, J7/13 and measure offset. Called as subroutine from other tests.

### OTM Step Table

| # | Type | Function | DLL/Class.Method | Params / Details | Output / Criteria |
|---|------|----------|-----------------|------------------|-------------------|
| 1 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | -- |
| 2 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "for MUXT_2", "0V" | DiagRemark: "J7/13" |
| 3 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXT-2 INP", "EMPTY", "EMPTY", "EMPTY" | -- |
| 4 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$8000", "-" | WRITE, 3 rows, Status=OK |
| 5 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/25", "0V" | DiagRemark: "J3/96, J9/25,J9/26" |
| 6 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/26", "0V" | -- |
| 7 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$13FBF", "0V", "-" | WRITE, 3 rows, Status=OK |
| 8 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$2CFEF", "0", "-" | WRITE, 3 rows, Status=OK |
| 9 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 10 | Wait | delay | SystemSteps.Wait | 2 s | -- |
| 11 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 12 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 13 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1 |
| 14 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | (absorbed store_mes) | DisplayName: "OFFSET1", Tol: 0+/-0.1V [-0.1, 0.1] VOLT, Record=1, CompactReport=1 |
| 15 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 16 | Skip | return 2 | -- | Subroutine return | -- |

### LocalVars
`OFFSET1`

### Notes
- This is a **subroutine fragment** (no `test` header, ends with `return 2`).
- In OTM, this would be inlined into the calling test or implemented as a shared sequence.
- Identical to the "reset voltages" section that appears in tests 50, 51, 54, 55, 57.

---

---

## Test 53 -- Elevation Force Mode Error

**TXT file:** 53.txt (legacy test 51)
**Purpose:** Test EL_STB_POS_ERR input -- zero voltages, then apply +/-9V, +/-6V, +/-3V via YAHAB A/D code 9 and verify both DMM readings and A/D readback (S6 channel).

### OTM Step Table

| # | Type | Function | DLL/Class.Method | Params / Details | Output / Criteria |
|---|------|----------|-----------------|------------------|-------------------|
| 1 | DLL | idr | SystemFunctions.IdrClrFlg | "A", "EMPTY", "EMPTY", "EMPTY" | -- |
| 2 | Skip | screen 50 NO STOP | -- | Status display | -- |
| 3 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | -- |
| 4 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/25", "0V" | DiagRemark: "J9/25,J9/26" |
| 5 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/26", "0V" | -- |
| 6 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$CFEF", "0", "-" | WRITE, 3 rows, Status=OK |
| 7 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$1F3FB", "0", "-" | WRITE, 3 rows, Status=OK |
| 8 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0020", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 9 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 10 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 11 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 12 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1 |
| 13 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | (absorbed store_mes) | DisplayName: "OFFSET1", Tol: 0V+/-100mV [-0.1, 0.1] VOLT, Record=1, CompactReport=1 |
| 14 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 15 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0F20", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL (For checking by S6 of A/D)" |
| -- | -- | **-9V cycle** | -- | -- | -- |
| 16 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$CFEF", "-9V", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "-9V" |
| 17 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 18 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 19 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | -- | DisplayName: "-9V", Tol: -8.8V [-9.06, -8.54] VOLT, Record=1, CompactReport=1 |
| 20 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 21 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 22 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 23 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 24 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED |
| 25 | Absorbed | comp_param | -- | 4.1 +/-0.175 on MEASURED | PASS (1<=X<=1) |
| -- | -- | **+9V cycle** | -- | -- | -- |
| 26 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$CFEF", "9V", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "9V" |
| 27 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 28 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 29 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | -- | DisplayName: "9V", Tol: 8.8V [8.54, 9.06] VOLT, Record=1, CompactReport=1 |
| 30 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 31 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 32 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 33 | Absorbed | comp_param | -- | -4.1 +/-0.175 on MEASURED | PASS (1<=X<=1) |
| -- | -- | **-6V cycle** | -- | -- | -- |
| 34 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$CFEF", "-6V", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "-6V" |
| 35 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 36 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 37 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | -- | DisplayName: "-6V", Tol: -5.87V [-6.03, -5.71] VOLT, Record=1, CompactReport=1 |
| 38 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 39 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 40 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 41 | Absorbed | comp_param | -- | 2.73 +/-0.11 on MEASURED | PASS (1<=X<=1) |
| -- | -- | **+6V cycle** | -- | -- | -- |
| 42 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$CFEF", "6V", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "6V" |
| 43 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 44 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 45 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | -- | DisplayName: "6V", Tol: 5.87V [5.71, 6.03] VOLT, Record=1, CompactReport=1 |
| 46 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 47 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 48 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 49 | Absorbed | comp_param | -- | -2.73 +/-0.11 on MEASURED | PASS (1<=X<=1) |
| -- | -- | **-3V cycle** | -- | -- | -- |
| 50 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$CFEF", "-3V", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "-3V" |
| 51 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 52 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 53 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | -- | DisplayName: "-3V", Tol: -2.93V [-3.03, -2.83] VOLT, Record=1, CompactReport=1 |
| 54 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 55 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 56 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 57 | Absorbed | comp_param | -- | 1.36 +/-0.05 on MEASURED | PASS (1<=X<=1) |
| -- | -- | **+3V cycle** | -- | -- | -- |
| 58 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$CFEF", "3V", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "3V" |
| 59 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 60 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 61 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | -- | DisplayName: "3V", Tol: 2.93V [2.83, 3.03] VOLT, Record=1, CompactReport=1 |
| 62 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/58", "A-J5/48" | -- |
| 63 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 64 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 65 | Absorbed | comp_param | -- | -1.36 +/-0.05 on MEASURED | PASS (1<=X<=1) |
| 66 | InfoMsg | call | SubTest/InfoMessage | "Standard results display section" | -- |

### LocalVars
`OFFSET1`, `MEASURED`

### Notes
- 6 voltage cycles: +/-9V, +/-6V, +/-3V. Each cycle: YAHAB write -> DMM_READ -> A/D read -> comp_param.
- DMM tolerances are named (from tolerance_mapping.json). A/D comp_param are inline.
- Duplicate A/D read at -9V (lines 38-40): two TST_YAHAB reads in succession, comp_param applies to last.

---

---

## Test 54 -- Gyro Mirror Loop 1

**TXT file:** 54.txt (legacy test 57)
**Purpose:** Gyro mirror velocity loop check for elevation -- servo calibration + BODE/spectrum analysis (6 frequency response tests), then velocity loop and control output measurements with A/D readback.

### OTM Step Table

| # | Type | Function | DLL/Class.Method | Params / Details | Output / Criteria |
|---|------|----------|-----------------|------------------|-------------------|
| 1 | DLL | idr | SystemFunctions.IdrClrFlg | "A", "EMPTY", "EMPTY", "EMPTY" | -- |
| 2 | Skip | screen 50 NO STOP | -- | Status display | -- |
| 3 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | -- |
| 4 | DLL | INIT_SLOOP | SystemFunctions.INIT_SLOOP | (no params) | DiagRemark: "Gyro mirror velocity loop EL check 5.3.18" |
| 5 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXS-2 INP", "EMPTY", "EMPTY", "EMPTY" | DiagRemark: "A-J3/44" |
| 6 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J7/12", "0V" | DiagRemark: "A-J7/12, A-J9/25, A-J9/26" |
| 7 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/25", "0V" | -- |
| 8 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/26", "0V" | -- |
| 9 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$13FBF", "0", "-" | WRITE, 3 rows, Status=OK |
| 10 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$2CFEF", "0", "-" | WRITE, 3 rows, Status=OK |
| 11 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A2", "0" | -- |
| 12 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A1", "0" | -- |
| 13 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "0" | -- |
| 14 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1196", "$0047", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to C_AMP" |
| 15 | DLL | CON | SwitchingFunctions.CON | "A-J3/02-03" | DiagRemark: "Connect LOAD to C_AMP" |
| 16 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/13", "A-J4/28GND" | DiagRemark: "INPUT: A-J7/13" |
| 17 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXC-7 INP", "MUXB-3 INP", "MUXA-2 OUT", "MUXT-1 INP" | -- |
| 18 | DLL | SERVO_CAL | ServoFunctions.SERVO_CAL | "D2A-2", "0", "10" | -- |
| 19 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/13", "A-J4/28GND" | -- |
| 20 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXC-8 INP", "MUXD-1 INP", "MUXB-4 INP", "EMPTY" | -- |
| 21 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXA-2 OUT", "MUXT-1 INP", "EMPTY", "EMPTY" | -- |
| 22 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "-0.25" | -- |
| 23 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "SPEC-CH1", "A-J7/13", "A-J4/28GND" | -- |
| 24 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "SPEC-CH2", "A-J7/38", "A-J4/28GND" | -- |
| -- | -- | **Int1 & Int2 mode** | -- | -- | -- |
| 25 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$00E0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL, Int1 & Int2" |
| 26 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 27 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC1.INI", "30" | -- |
| 28 | Wait | delay | SystemSteps.Wait | 45 s | -- |
| 29 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC5.DAT", "30" | PASS (1<=X<=1) |
| 30 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| 31 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC2.INI", "30" | -- |
| 32 | Wait | delay | SystemSteps.Wait | 15 s | -- |
| 33 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC6.DAT", "30" | PASS (1<=X<=1) |
| 34 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| -- | -- | **Int1 mode** | -- | -- | -- |
| 35 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$00A0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL, Int1" |
| 36 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 37 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC1.INI", "30" | -- |
| 38 | Wait | delay | SystemSteps.Wait | 45 s | -- |
| 39 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC8.DAT", "30" | PASS (1<=X<=1) |
| 40 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| -- | -- | **Int2 mode** | -- | -- | -- |
| 41 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0060", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL, Int2" |
| 42 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 43 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC1.INI", "30" | -- |
| 44 | Wait | delay | SystemSteps.Wait | 45 s | -- |
| 45 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC9.DAT", "30" | PASS (1<=X<=1) |
| 46 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| -- | -- | **Invertor mode** | -- | -- | -- |
| 47 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0020", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL, Int1 & Int2 invertor" |
| 48 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 49 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC1.INI", "30" | -- |
| 50 | Wait | delay | SystemSteps.Wait | 45 s | -- |
| 51 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC11.DAT", "30" | PASS (1<=X<=1) |
| 52 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| -- | -- | **Loop opened** | -- | -- | -- |
| 53 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "0" | DiagRemark: "LOOP is opened!" |
| 54 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 55 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC1.INI", "30" | -- |
| 56 | Wait | delay | SystemSteps.Wait | 45 s | -- |
| 57 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC10.DAT", "30" | PASS (1<=X<=1) |
| 58 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| 59 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "SPEC-CH1", "A-J7/13", "A-J4/28GND" | -- |
| 60 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "SPEC-CH2", "A-J7/38", "A-J4/28GND" | -- |
| 61 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1196", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to C_AMP" |
| 62 | DLL | DISCON | SwitchingFunctions.DISCON | "A-J3/02-03" | DiagRemark: "Disconnect LOAD from C_AMP" |
| -- | -- | **Additional tests (voltage reset + VEL/CONTROL)** | -- | -- | -- |
| 63 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | -- |
| 64 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "for MUXT_2", "0V" | DiagRemark: "J7/13" |
| 65 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXT-2 INP", "EMPTY", "EMPTY", "EMPTY" | -- |
| 66 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$8000", "-" | WRITE, 3 rows, Status=OK |
| 67 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/25", "0V" | DiagRemark: "J3/96, J9/25,J9/26" |
| 68 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/26", "0V" | -- |
| 69 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$13FBF", "0V", "-" | WRITE, 3 rows, Status=OK |
| 70 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$2CFEF", "0", "-" | WRITE, 3 rows, Status=OK |
| 71 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 72 | Wait | delay | SystemSteps.Wait | 2 s | -- |
| 73 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| 74 | Wait | delay | SystemSteps.Wait | 500 ms | -- |
| 75 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1 |
| 76 | DLL | DMM_READ | MeasurementFunctions.DMM_READ | (absorbed store_mes) | DisplayName: "OFFSET1", Tol: 0+/-0.1V [-0.1, 0.1] VOLT, Record=1, CompactReport=1 |
| 77 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/11", "A-J4/28GND" | -- |
| -- | -- | **VEL_LOOP_OUT** | -- | -- | -- |
| 78 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J7/12", "0V" | DiagRemark: "VEL_LOOP_OUT" |
| 79 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0520", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 80 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 81 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "OFFSET1" | READ, 3 rows, -> OFFSET1, DiagRemark: "Read from S6 (A/D)" |
| 82 | DLL | AO_SET | AnalogOutputFunctions.AO_SET | "A-J7/12", "0.5V" | -- |
| 83 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 84 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 85 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 86 | GetValue | tst | GetValue | RESULT-END | Tol: 1.65+/-0.1V [1.55, 1.75] VOLT |
| 87 | DLL | AO_SET | AnalogOutputFunctions.AO_SET | "A-J7/12", "-0.5V" | -- |
| 88 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 89 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 90 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 91 | GetValue | tst | GetValue | RESULT-END | Tol: -1.65+/-0.1V [-1.75, -1.55] VOLT |
| -- | -- | **CONTROL_OUT** | -- | -- | -- |
| 92 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J7/12", "0V" | DiagRemark: "CONTROL_OUT" |
| 93 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0920", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to EL" |
| 94 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 95 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "OFFSET1" | READ, 3 rows, -> OFFSET1, DiagRemark: "Read from S6 (A/D)" |
| 96 | DLL | AO_SET | AnalogOutputFunctions.AO_SET | "A-J7/12", "0.5V" | -- |
| 97 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 98 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 99 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 100 | GetValue | tst | GetValue | RESULT-END | Tol: -1.37V [-1.42, -1.32] VOLT |
| 101 | DLL | AO_SET | AnalogOutputFunctions.AO_SET | "A-J7/12", "-0.5V" | -- |
| 102 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 103 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read from S6 (A/D)" |
| 104 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 105 | GetValue | tst | GetValue | RESULT-END | Tol: 1.37V [1.32, 1.42] VOLT |
| 106 | InfoMsg | call | SubTest/InfoMessage | "Standard results display section" | -- |

### LocalVars
`OFFSET1`, `MEASURED`, `RESULT-END`

### Notes
- 54.txt and 55.txt are identical (same file content). Both map to the same test logic.
- 6 BODE_GAL spectrum tests: SPEC5.DAT, SPEC6.DAT, SPEC8.DAT, SPEC9.DAT, SPEC11.DAT, SPEC10.DAT.
- SERVO_CAL uses 3 params (4th "1" dropped due to signature mismatch).
- `tst` -> GetValue: reads variable and applies tolerance from tolerance_mapping.json.
- OFFSET1 is reused: first from DMM store_mes, then overwritten from TST_YAHAB A/D read.

---

---

## Test 55 -- Azimuth Stabilization Speed Response

**TXT file:** 55.txt (legacy test 62)
**Purpose:** Test mirror velocity input for azimuth (TEST MIR VEL AZ) -- zero voltages, measure offset, then apply +/-10V via AO and verify DMM + A/D readback.

### OTM Step Table

| # | Type | Function | DLL/Class.Method | Params / Details | Output / Criteria |
|---|------|----------|-----------------|------------------|-------------------|
| 1 | DLL | idr | SystemFunctions.IdrClrFlg | "A", "EMPTY", "EMPTY", "EMPTY" | -- |
| 2 | Skip | screen 50 NO STOP | -- | Status display | -- |
| 3 | DLL | INIT_SLOOP | SystemFunctions.INIT_SLOOP | (no params) | -- |
| 4 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | -- |
| 5 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | DiagRemark: "TEST MIR VEL AZ input check" |
| 6 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/27", "0V" | -- |
| 7 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/28", "0V" | -- |
| 8 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$33FBF", "0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "AZ OFFSET channel" |
| 9 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$2FCFE", "0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "AZ DIG HND channel" |
| 10 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to card AZ" |
| 11 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 12 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | DiagRemark: "AZ POS ERR OUT channel" |
| 13 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 14 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1, Tol: 0V+/-100mV [-0.1, 0.1] VOLT |
| 15 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | -- |
| 16 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXU-2 INP", "EMPTY", "EMPTY", "EMPTY" | -- |
| -- | -- | **-10V cycle** | -- | -- | -- |
| 17 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "for MUXU_2", "-10V" | DiagRemark: "A-J7/19 supply -10V" |
| 18 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 19 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | -- |
| 20 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "MEASURED" | -> MEASURED, Tol: 0V+/-100mV |
| 21 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | -- |
| 22 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 23 | GetValue | tst | GetValue | RESULT-END | Tol: 6.1+/-0.2V [5.9, 6.3] VOLT |
| 24 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0100", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to card AZ" |
| 25 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 26 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D (S21)" |
| 27 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED |
| 28 | GetValue | tst | GetValue | MEASURED | Tol: -2.87V [-2.97, -2.77] VOLT |
| 29 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0300", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to card AZ" |
| 30 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 31 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D (S21)" |
| 32 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED |
| 33 | GetValue | tst | GetValue | MEASURED | Tol: -4.23V [-4.33, -4.13] VOLT |
| -- | -- | **+10V cycle** | -- | -- | -- |
| 34 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "for MUXU_2", "10V" | DiagRemark: "A-J7/19 supply +10V" |
| 35 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 36 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | -- |
| 37 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "MEASURED" | -> MEASURED, Tol: 0V+/-100mV |
| 38 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | -- |
| 39 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 40 | GetValue | tst | GetValue | RESULT-END | Tol: -6.1+/-0.2V [-6.3, -5.9] VOLT |
| 41 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0100", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to card AZ" |
| 42 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 43 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D (S21)" |
| 44 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED |
| 45 | GetValue | tst | GetValue | MEASURED | Tol: 2.87V [2.77, 2.97] VOLT |
| 46 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0300", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to card AZ" |
| 47 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 48 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "READ A/D (S21)" |
| 49 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED |
| 50 | GetValue | tst | GetValue | MEASURED | Tol: 4.2+/-0.2V [4.0, 4.4] VOLT |
| 51 | InfoMsg | call | SubTest/InfoMessage | "Standard results display section" | -- |

### LocalVars
`OFFSET1`, `MEASURED`, `RESULT-END`

### Notes
- Uses AZ card ($1192) instead of EL ($1194).
- A/D channel S21 ($4049) instead of S6 ($4058).
- Duplicate A/D reads (two TST_YAHAB reads in succession) -- second read is the one used.
- store_mes with tolerance `0V+/-100mV` on offset measurements: these are informational (not pass/fail criteria on DMM_READ here -- store_mes absorbs the measurement).
- CON_AO_DC "for MUXU_2" is the azimuth virtual MUX channel.

---

---

## Test 56 -- Azimuth Force Mode Error 1

**TXT file:** 56.txt (legacy test 67)
**Purpose:** Test AZ_STB_POS_ERR input -- zero voltages, then apply +/-9V, +/-6V, +/-3V via YAHAB A/D code 1, measure DMM with offset compensation, and verify via comp_param.

### OTM Step Table

| # | Type | Function | DLL/Class.Method | Params / Details | Output / Criteria |
|---|------|----------|-----------------|------------------|-------------------|
| 1 | DLL | idr | SystemFunctions.IdrClrFlg | "A", "EMPTY", "EMPTY", "EMPTY" | -- |
| 2 | Skip | screen 50 NO STOP | -- | Status display | -- |
| 3 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | -- |
| 4 | DLL | INIT_SLOOP | SystemFunctions.INIT_SLOOP | (no params) | -- |
| 5 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/27", "0V" | DiagRemark: "A-J9/27, A-J9/28" |
| 6 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/28", "0V" | -- |
| 7 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$FCFE", "0", "-" | WRITE, 3 rows, Status=OK |
| 8 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$3FCFE", "0", "-" | WRITE, 3 rows, Status=OK |
| 9 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0020", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to card AZ" |
| 10 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 11 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | DiagRemark: "INPUT VEL. AZ" |
| 12 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 13 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1, Tol: 0V+/-100mV [-0.1, 0.1] VOLT |
| 14 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| -- | -- | **-9V cycle** | -- | -- | -- |
| 15 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$FCFE", "-9V", "-" | WRITE, 3 rows, Status=OK |
| 16 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 17 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 18 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "MEASURED" | -> MEASURED, Tol: 0V+/-100mV |
| 19 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 20 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 21 | Absorbed | comp_param | -- | -8.8 +/-0.1 on RESULT-END | PASS (1<=X<=1) |
| -- | -- | **+9V cycle** | -- | -- | -- |
| 22 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$FCFE", "9V", "-" | WRITE, 3 rows, Status=OK |
| 23 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 24 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 25 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "MEASURED" | -> MEASURED, Tol: 0V+/-100mV |
| 26 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 27 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 28 | Absorbed | comp_param | -- | 8.8 +/-0.1 on RESULT-END | PASS (1<=X<=1) |
| -- | -- | **-6V cycle** | -- | -- | -- |
| 29 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$FCFE", "-6V", "-" | WRITE, 3 rows, Status=OK |
| 30 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 31 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 32 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "MEASURED" | -> MEASURED, Tol: 0V+/-100mV |
| 33 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 34 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 35 | Absorbed | comp_param | -- | -5.87 +/-0.1 on RESULT-END | PASS (1<=X<=1) |
| -- | -- | **+6V cycle** | -- | -- | -- |
| 36 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$FCFE", "6V", "-" | WRITE, 3 rows, Status=OK |
| 37 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 38 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 39 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "MEASURED" | -> MEASURED, Tol: 0V+/-100mV |
| 40 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 41 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 42 | Absorbed | comp_param | -- | 5.87 +/-0.1 on RESULT-END | PASS (1<=X<=1) |
| -- | -- | **-3V cycle** | -- | -- | -- |
| 43 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$FCFE", "-3V", "-" | WRITE, 3 rows, Status=OK |
| 44 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 45 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 46 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "MEASURED" | -> MEASURED, Tol: 0V+/-100mV |
| 47 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 48 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 49 | Absorbed | comp_param | -- | -2.93 +/-0.1 on RESULT-END | PASS (1<=X<=1) |
| -- | -- | **+3V cycle** | -- | -- | -- |
| 50 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$FCFE", "3V", "-" | WRITE, 3 rows, Status=OK |
| 51 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 52 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 53 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "MEASURED" | -> MEASURED, Tol: 0V+/-100mV |
| 54 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J5/61", "A-J5/60" | -- |
| 55 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RESULT-END | -- |
| 56 | Absorbed | comp_param | -- | 2.93 +/-0.1 on RESULT-END | PASS (1<=X<=1) |
| 57 | InfoMsg | call | SubTest/InfoMessage | "Standard results display section" | -- |

### LocalVars
`OFFSET1`, `MEASURED`, `RESULT-END`

### Notes
- Azimuth version of test 53 (same structure, different YAHAB addresses and pins).
- Uses AZ card ($1192), A/D code 1 ($FCFE) and code 4 ($3FCFE).
- DMM pins: A-J5/61 vs A-J5/60 (differential measurement).
- All comp_param have +/-0.1 tolerance (tight).
- No A/D readback in this test (pure DMM-based with offset compensation).

---

---

## Test 57 -- Azimuth Gyro Transducer

**TXT file:** 57.txt (legacy test 97)
**Purpose:** Azimuth gyro transducer -- multi-part test: (1) servo cal + BODE spectrum analysis for AZ, (2) voltage reset + VEL_LOOP_OUT / CONTROL_OUT measurements via AO and A/D.

### OTM Step Table

| # | Type | Function | DLL/Class.Method | Params / Details | Output / Criteria |
|---|------|----------|-----------------|------------------|-------------------|
| 1 | DLL | idr | SystemFunctions.IdrClrFlg | "A", "EMPTY", "EMPTY", "EMPTY" | -- |
| 2 | Skip | screen 50 NO STOP | -- | Status display | -- |
| 3 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | -- |
| 4 | DLL | INIT_SLOOP | SystemFunctions.INIT_SLOOP | (no params) | DiagRemark: "Gyro mirror velocity loop AZ check 5.3.23" |
| -- | -- | **Voltage reset section** | -- | -- | -- |
| 5 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- |
| 6 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/27", "0V" | -- |
| 7 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/28", "0V" | -- |
| 8 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$33FBF", "0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "AZ OFFSET channel" |
| 9 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$2FCFE", "0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "AZ DIG HND channel" |
| 10 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to card AZ" |
| 11 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 12 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | DiagRemark: "AZ POS ERR OUT channel" |
| 13 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 14 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1, Tol: 0V+/-100mV [-0.1, 0.1] VOLT |
| 15 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | -- |
| -- | -- | **Resolver + servo cal** | -- | -- | -- |
| 16 | DLL | CON | SwitchingFunctions.CON | "A-J9/01(SR" | DiagRemark: "Connect Vref to RESOLVER" |
| 17 | DLL | CON | SwitchingFunctions.CON | "A-J9/02(SR" | -- |
| 18 | DLL | CON_VREF | MeasurementFunctions.CON_VREF | "RO-01", "REF EXTERN", "1" | -- |
| 19 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 20 | DLL | CON_RO | MeasurementFunctions.CON_RO | "RO-01", "A-J3/19;21" | -- |
| 21 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| 22 | DLL | RO_SET | MeasurementFunctions.RO_SET | "RO-01", "11.8V", "0" | -- |
| 23 | Wait | delay | SystemSteps.Wait | 3 s | -- |
| 24 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A2", "0" | -- |
| 25 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A1", "0" | -- |
| 26 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "0" | -- |
| 27 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$00A0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to AZ, U6=Int" |
| 28 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1196", "$0047", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to C_AMP" |
| 29 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/19", "A-J4/28GND" | -- |
| 30 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXC-7 INP", "MUXB-3 INP", "MUXA-3 OUT", "MUXU-1 INP" | -- |
| 31 | DLL | SERVO_CAL | ServoFunctions.SERVO_CAL | "D2A-2", "0", "10" | -- |
| 32 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/19", "A-J4/28GND" | -- |
| 33 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXC-6 INP", "MUXD-1 INP", "MUXB-4 INP", "EMPTY" | -- |
| 34 | DLL | SERVO_MUX | ServoFunctions.SERVO_MUX | "MUXA-3 OUT", "MUXU-1 INP", "EMPTY", "EMPTY" | -- |
| 35 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "0.15" | DiagRemark: "LOOP is closed" |
| 36 | DLL | CON | SwitchingFunctions.CON | "A-J3/24-45" | -- |
| 37 | Wait | delay | SystemSteps.Wait | 5 s | -- |
| 38 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "SPEC-CH1", "A-J7/19", "A-J4/28GND" | -- |
| 39 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "SPEC-CH2", "A-J2/48", "A-J4/28GND" | -- |
| 40 | Wait | delay | SystemSteps.Wait | 10 s | -- |
| 41 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC11.INI", "30" | -- |
| 42 | Wait | delay | SystemSteps.Wait | 40 s | -- |
| 43 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC16.DAT", "30" | PASS (1<=X<=1) |
| 44 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| 45 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC12.INI", "50" | -- |
| 46 | Wait | delay | SystemSteps.Wait | 20 s | -- |
| 47 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC17.DAT", "30" | PASS (1<=X<=1) |
| 48 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0020", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to AZ, U6=Invertor (LOOP opened)" |
| 49 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "0" | -- |
| 50 | Wait | delay | SystemSteps.Wait | 10 s | -- |
| 51 | DLL | SPEC_INIT | GalFunctions.SPEC_INIT | "SPEC11.INI", "30" | -- |
| 52 | Wait | delay | SystemSteps.Wait | 40 s | -- |
| 53 | DLL | BODE_GAL | GalFunctions.BODE_GAL | "SPEC19.DAT", "30" | PASS (1<=X<=1) |
| 54 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| 55 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "SPEC-CH1", "A-J7/19", "A-J4/28GND" | -- |
| 56 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "SPEC-CH2", "A-J2/48", "A-J4/28GND" | -- |
| 57 | DLL | INIT_SLOOP | SystemFunctions.INIT_SLOOP | (no params) | -- |
| 58 | DLL | SERVO_GAIN | ServoFunctions.SERVO_GAIN | "D2A0", "0" | -- |
| 59 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1196", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to C_AMP" |
| 60 | DLL | DISCON | SwitchingFunctions.DISCON | "A-J3/24-45" | DiagRemark: "Disconnect LOAD from C_AMP" |
| -- | -- | **Additional tests (voltage reset + VEL/CONTROL)** | -- | -- | -- |
| 61 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- |
| 62 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/27", "0V" | -- |
| 63 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/28", "0V" | -- |
| 64 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$33FBF", "0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "AZ OFFSET channel" |
| 65 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$2FCFE", "0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "AZ DIG HND channel" |
| 66 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to card AZ" |
| 67 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 68 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | DiagRemark: "AZ POS ERR OUT channel" |
| 69 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 70 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1, Tol: 0V+/-100mV [-0.1, 0.1] VOLT |
| 71 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | -- |
| 72 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J7/10", "0V" | -- |
| -- | -- | **VEL_LOOP_OUT (AZ)** | -- | -- | -- |
| 73 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0500", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to AZ" |
| 74 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| 75 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "OFFSET1" | READ, 3 rows, -> OFFSET1, DiagRemark: "Read A/D (S21)" |
| 76 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "OFFSET1" | READ, 3 rows, -> OFFSET1 |
| 77 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0920", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to AZ" |
| 78 | Wait | delay | SystemSteps.Wait | 1 s | -- |
| 79 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "OFFSET2" | READ, 3 rows, -> OFFSET2, DiagRemark: "Read A/D (S21)" |
| 80 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "OFFSET2" | READ, 3 rows, -> OFFSET2 |
| 81 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J7/10", "-0.3V" | -- |
| 82 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 83 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0500", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to AZ" |
| 84 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 85 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read A/D (S21)" |
| 86 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RG-RESULT | -- |
| 87 | Math | calculate | Math.Div | RG-RESULT / -0.465 -> RESULT-END | -- |
| 88 | GetValue | tst | GetValue | RESULT-END | Tol: -5.7+/-0.2V [-5.9, -5.5] VOLT |
| 89 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0920", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to AZ" |
| 90 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 91 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read A/D (S21)" |
| 92 | Math | calculate | Math.Sub | MEASURED - OFFSET2 -> RG-RESULT | -- |
| 93 | Math | calculate | Math.Div | RG-RESULT / -0.465 -> RESULT-END | -- |
| 94 | GetValue | tst | GetValue | RESULT-END | Tol: 3.37+/-0.1V [3.27, 3.47] VOLT |
| 95 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J7/10", "0.3V" | -- |
| 96 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0500", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to AZ" |
| 97 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 98 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read A/D (S21)" |
| 99 | Math | calculate | Math.Sub | MEASURED - OFFSET1 -> RG-RESULT | -- |
| 100 | Math | calculate | Math.Div | RG-RESULT / -0.465 -> RESULT-END | -- |
| 101 | GetValue | tst | GetValue | RESULT-END | Tol: 5.7+/-0.2V [5.5, 5.9] VOLT |
| 102 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0920", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to AZ" |
| 103 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 104 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C6", "$4049", "-", "MEASURED" | READ, 3 rows, -> MEASURED, DiagRemark: "Read A/D (S21)" |
| 105 | Math | calculate | Math.Sub | MEASURED - OFFSET2 -> RG-RESULT | -- |
| 106 | Math | calculate | Math.Div | RG-RESULT / -0.465 -> RESULT-END | -- |
| 107 | GetValue | tst | GetValue | RESULT-END | Tol: -3.37+/-0.1V [-3.47, -3.27] VOLT |
| 108 | InfoMsg | call | SubTest/InfoMessage | "Standard results display section" | -- |

### LocalVars
`OFFSET1`, `OFFSET2`, `MEASURED`, `RG-RESULT`, `RESULT-END`

### Notes
- Azimuth version of test 50/54 structure: servo cal + BODE + voltage measurements.
- Uses CON_VREF, CON_RO, RO_SET for resolver reference voltage (11.8V external ref).
- A/D channel S21 ($4049), AZ card ($1192).
- VEL_LOOP_OUT and CONTROL_OUT sections use divide by -0.465 for gain normalization.
- Duplicate A/D reads (two TST_YAHAB reads): second read overwrites first (settling behavior).
- SPEC files: SPEC11.INI, SPEC12.INI for setup; SPEC16.DAT, SPEC17.DAT, SPEC19.DAT for BODE.

---

---

## Test 58 -- Elevation Current Amplifier

**Purpose:** Tests elevation current amplifier gain and offset. Initializes servo loop (INIT_SLOOP, SPEC_INIT, CON_AO_DC, SERVO_MUX, SERVO_CAL, SERVO_GAIN), then runs two scope retry loops to verify 50 KHz switching frequency on pins A-J3/02 and A-J3/03. After the loops, performs offset calibration (store_mes to OFFSET1/2/3) and gain measurements at +/-2V and +/-4V inputs, using comp_param and tst for criteria.

**Flow Control:** 2 scope retry While loops (Pattern D).

### LocalVars

| Variable | Type | Init | Purpose |
|----------|------|------|---------|
| rg-TIME | int | 0 | Retry counter (scope loops) |
| MASK | string | $00FF | Bit mask for TST_YAHAB reads -- absorbed into P3 |
| OFFSET1 | double | -- | DMM offset reading (store_mes) |
| OFFSET2 | double | -- | A/D offset reading (C_AMP $0029) |
| OFFSET3 | double | -- | A/D offset reading (C_AMP $0019) |
| MEASURED | double | -- | Measurement working variable |
| RESULT-END | double | -- | Final computed result after division |

### Step Table

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init (line 2) |
| 2 | DLL | MASHA_Wrapper | DMM_SETUP | VDC | AUTO-DMM | AUTO-DMM | | -- | | line 4 |
| 3 | DLL | MASHA_Wrapper | INIT_SLOOP | | | | | -- | | line 5 |
| 4 | DLL | MASHA_Wrapper | TST_YAHAB | $00C4 | $1196 | $00FF | - | OK | Read from C_AMP | WRITE (cmd=$00C4, MASK absorbed as "$00FF") |
| 5 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 6 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0047 | - | OK | Write to C_AMP | WRITE |
| 7 | DLL | MASHA_Wrapper | TST_YAHAB | $00C4 | $1196 | $00FF | - | OK | Read from C_AMP | WRITE (second read, MASK absorbed) |
| 8 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 9 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0000 | - | OK | Write to C_AMP | WRITE |
| 10 | DLL | MASHA_Wrapper | INIT_SLOOP | | | | | -- | Reset voltages | line 26 |
| 11 | DLL | MASHA_Wrapper | SPEC_INIT | SPEC6.INI | 30 | | | -- | | GalFunctions |
| 12 | DLL | MASHA_Wrapper | CON_AO_DC | for MUXS_2 | 0V | | | -- | | AnalogOutputFunctions |
| 13 | DLL | MASHA_Wrapper | CON_AO_DC | for MUXT_2 | 0V | | | -- | | |
| 14 | DLL | MASHA_Wrapper | CON_AO_DC | for MUXU_2 | 0V | | | -- | | |
| 15 | DLL | MASHA_Wrapper | SERVO_MUX | MUXS-2 INP | MUXT-2 INP | MUXU-2 INP | EMPTY | -- | | ServoFunctions |
| 16 | DLL | MASHA_Wrapper | CON_AO_DC | A-J7/12 | 0V | | | -- | | |
| 17 | DLL | MASHA_Wrapper | CON_AO_DC | A-J9/25 | 0V | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CON_AO_DC | A-J9/26 | 0V | | | -- | | |
| 19 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $CFEF | 0 | - | OK | A/D ID code 9 | WRITE |
| 20 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $2CFEF | 0 | - | OK | A/D ID code 11 | WRITE |
| 21 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $3CFEF | 0 | - | OK | A/D ID code 21 | WRITE |
| 22 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $13FBF | 0 | - | OK | A/D ID code 41 | WRITE |
| 23 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/13 | A-J4/16GND | | -- | INPUT: A-J7/13 | MatrixFunctions |
| 24 | DLL | MASHA_Wrapper | SERVO_MUX | MUXC-7 INP | MUXB-3 INP | MUXA-2 OUT | MUXT-1 INP | -- | | |
| 25 | DLL | MASHA_Wrapper | SERVO_CAL | D2A-2 | 0 | 10 | | -- | | ServoFunctions (3 input params, CHK has 4) |
| 26 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/13 | A-J4/16GND | | -- | | |
| 27 | DLL | MASHA_Wrapper | SERVO_MUX | MUXC-8 INP | MUXD-1 INP | MUXB-4 INP | EMPTY | -- | | |
| 28 | DLL | MASHA_Wrapper | SERVO_MUX | MUXA-2 OUT | MUXT-1 INP | EMPTY | EMPTY | -- | Close the LOOP | |
| 29 | DLL | MASHA_Wrapper | SERVO_GAIN | D2A0 | -0.25 | | | -- | | |
| 30 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1194 | $0020 | - | OK | Write to EL | WRITE |
| 31 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | Check before connecting LOAD | |
| 32 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | delay MIL 500 |
| 33 | DLL | MASHA_Wrapper | DMM_READ | | | | | 0.3V | Check before connecting LOAD | Tol: [-0.3, 0.3] VOLT |
| 34 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 35 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0028 | - | OK | Write to C_AMP | WRITE |
| 36 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 37 | -- | -- | tst | MEASURED | | | | 0V+/-100mV | | GetValue: [-0.1, 0.1] VOLT |
| 38 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0018 | - | OK | Write to C_AMP | WRITE |
| 39 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 40 | -- | -- | tst | MEASURED | | | | 0V+/-100mV | | GetValue: [-0.1, 0.1] VOLT |
| 41 | DLL | MASHA_Wrapper | CON | A-J3/02-03 | | | | -- | Connect LOAD to C_AMP | MatrixFunctions |
| 42 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0001 | - | OK | Write to C_AMP | WRITE |
| 43 | DLL | MASHA_Wrapper | SCOP_SETUP | SCOP-CH1 | 40V | 50usec | 0 | -- | | ScopeFunctions |
| 44 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | delay MIL 400 |

#### FLOW CONTROL: Scope Retry Loop 1 (pin A-J3/02, labels L58-1/L58-5/L58-2)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 45 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter |
| 46 | DLL | MASHA_Wrapper | CON_MAT | SCOP-CH1 | A-J3/02 | A-J4/16GND | | -- | | Connect scope to pin |
| 47 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | delay MIL 400 |
| 48 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** (unconditional loop) |
| 49 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME: check counter |
| 50 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | If counter exhausted |
| 51 | SystemSteps | Break | -- | | | | | -- | | **BREAK** out of While |
| 52 | SystemSteps | EndIf | -- | | | | | -- | | |
| 53 | -- | (absorbed) | dec_failur | | | | | -- | | Forgive previous failure |
| 54 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | delay MIL 400 (loop body) |
| 55 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | FREQ | 1V | POSITIVE | 50 KHZ | | ScopeFunctions; Tol: [40000, 60000] HZ |
| 56 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 57 | SystemSteps | If | -- | Step 55 passed | | | | -- | | If SCOP_READ passed |
| 58 | SystemSteps | Break | -- | | | | | -- | | **BREAK** out of While |
| 59 | SystemSteps | EndIf | -- | | | | | -- | | |
| 60 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** (loops back to step 48) |
| 61 | DLL | MASHA_Wrapper | DISCON_MAT | SCOP-CH1 | A-J3/02 | A-J4/16GND | | -- | | Disconnect scope |

#### FLOW CONTROL: Scope Retry Loop 2 (pin A-J3/03, labels L58-3/L58-6/L58-4)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 62 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter |
| 63 | DLL | MASHA_Wrapper | CON_MAT | SCOP-CH1 | A-J3/03 | A-J4/16GND | | -- | | Connect scope to pin |
| 64 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | delay MIL 400 |
| 65 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** |
| 66 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME |
| 67 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | If counter exhausted |
| 68 | SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 69 | SystemSteps | EndIf | -- | | | | | -- | | |
| 70 | -- | (absorbed) | dec_failur | | | | | -- | | Forgive previous failure |
| 71 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | delay MIL 400 |
| 72 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | FREQ | 1V | POSITIVE | 50 KHZ | | Tol: [40000, 60000] HZ |
| 73 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 74 | SystemSteps | If | -- | Step 72 passed | | | | -- | | If SCOP_READ passed |
| 75 | SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 76 | SystemSteps | EndIf | -- | | | | | -- | | |
| 77 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** |
| 78 | DLL | MASHA_Wrapper | DISCON_MAT | SCOP-CH1 | A-J3/03 | A-J4/16GND | | -- | | Disconnect scope |

#### Linear section: Offset + Gain measurements

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 79 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0041 | - | OK | Write to C_AMP | WRITE |
| 80 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1194 | $0020 | - | OK | Write to EL | WRITE |
| 81 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $2CFEF | 0 | - | OK | A/D ID code 11 | WRITE |
| 82 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 83 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | delay MIL 500 |
| 84 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | OFFSET1 | -- | | Read DMM -> OFFSET1 |
| 85 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 86 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0029 | - | OK | Write to C_AMP | WRITE |
| 87 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | OFFSET2 | OK | Read from A/D (S8) | READ -> OFFSET2 |
| 88 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0019 | - | OK | Write to C_AMP | WRITE |
| 89 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | OFFSET3 | OK | Read from A/D (S8) | READ -> OFFSET3 |

**--- Block 1: AO_SET +2V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 90 | DLL | MASHA_Wrapper | CON_AO_DC | A-J7/12 | 2V | | | -- | | AnalogOutputFunctions (line 143: CON_AO_DC) |
| 91 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 92 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 93 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | MEASURED | -- | | Read DMM -> MEASURED |
| 94 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 95 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET1 | MEASURED | | -- | | MEASURED = MEASURED - OFFSET1 |
| 96 | -- | (absorbed) | comp_param | -2 | TOL +/- | 0.1 | MEASURED | PASS | | Range [-2.1, -1.9]; absorbed into step 93 output: VarMins=1, VarMaxs=1 BULEAN |
| 97 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0029 | - | OK | Write to C_AMP | WRITE |
| 98 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 99 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET2 | MEASURED | | -- | | |
| 100 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 101 | -- | (absorbed) | comp_param | -2 | TOL +/- | 0.1 | RESULT-END | PASS | | Range [-2.1, -1.9]; absorbed into step 98 YahabResult |
| 102 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0019 | - | OK | Write to C_AMP | WRITE |
| 103 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 104 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET3 | MEASURED | | -- | | |
| 105 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 106 | -- | (absorbed) | comp_param | -0.07 | TOL +/- | 0.02 | RESULT-END | PASS | | Range [-0.09, -0.05]; absorbed into step 103 YahabResult |

**--- Block 2: AO_SET -2V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 107 | DLL | MASHA_Wrapper | AO_SET | A-J7/12 | -2V | | | -- | | AnalogOutputFunctions |
| 108 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 109 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 110 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | MEASURED | -- | | Read DMM -> MEASURED |
| 111 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 112 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET1 | MEASURED | | -- | | |
| 113 | -- | (absorbed) | comp_param | 2 | TOL +/- | 0.1 | MEASURED | PASS | | Range [1.9, 2.1]; absorbed into step 110 output |
| 114 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0029 | - | OK | Write to C_AMP | WRITE |
| 115 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 116 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET2 | MEASURED | | -- | | |
| 117 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 118 | -- | (absorbed) | comp_param | 2 | TOL +/- | 0.1 | RESULT-END | PASS | | Range [1.9, 2.1]; absorbed into step 115 YahabResult |
| 119 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0019 | - | OK | Write to C_AMP | WRITE |
| 120 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 121 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET3 | MEASURED | | -- | | |
| 122 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 123 | -- | (absorbed) | comp_param | 0.07 | TOL +/- | 0.02 | RESULT-END | PASS | | Range [0.05, 0.09]; absorbed into step 120 YahabResult |

**--- Block 3: AO_SET +4V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 124 | DLL | MASHA_Wrapper | AO_SET | A-J7/12 | 4V | | | -- | | |
| 125 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 126 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 127 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | MEASURED | -- | | Read DMM -> MEASURED |
| 128 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 129 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET1 | MEASURED | | -- | | |
| 130 | -- | (absorbed) | comp_param | -4 | TOL +/- | 0.2 | MEASURED | PASS | | Range [-4.2, -3.8]; absorbed into step 127 output |
| 131 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0029 | - | OK | Write to C_AMP | WRITE |
| 132 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 133 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET2 | MEASURED | | -- | | |
| 134 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 135 | -- | (absorbed) | comp_param | -4 | TOL +/- | 0.2 | RESULT-END | PASS | | Range [-4.2, -3.8]; absorbed into step 132 YahabResult |
| 136 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0019 | - | OK | Write to C_AMP | WRITE |
| 137 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 138 | SystemSteps | Wait | -- | 100 | -- | -- | -- | -- | | delay MIL 100 |
| 139 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED (second read) |
| 140 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET3 | MEASURED | | -- | | |
| 141 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 142 | SystemSteps | GetValue | -- | RESULT-END | | | | -0.16V | | tst: [-0.2, -0.12] VOLT |

**--- Block 4: AO_SET -4V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 143 | DLL | MASHA_Wrapper | AO_SET | A-J7/12 | -4V | | | -- | | |
| 144 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 145 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 146 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | MEASURED | -- | | Read DMM -> MEASURED |
| 147 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/38 | A-J4/16GND | | -- | | |
| 148 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET1 | MEASURED | | -- | | |
| 149 | -- | (absorbed) | comp_param | 4 | TOL +/- | 0.2 | MEASURED | PASS | | Range [3.8, 4.2]; absorbed into step 146 output |
| 150 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0029 | - | OK | Write to C_AMP | WRITE |
| 151 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 152 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET2 | MEASURED | | -- | | |
| 153 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 154 | -- | (absorbed) | comp_param | 4 | TOL +/- | 0.2 | RESULT-END | PASS | | Range [3.8, 4.2]; absorbed into step 151 YahabResult |
| 155 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0019 | - | OK | Write to C_AMP | WRITE |
| 156 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 157 | SystemSteps | Wait | -- | 100 | -- | -- | -- | -- | | delay MIL 100 |
| 158 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED (second read) |
| 159 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET3 | MEASURED | | -- | | |
| 160 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 161 | SystemSteps | GetValue | -- | RESULT-END | | | | 0.16V | | tst: [0.12, 0.2] VOLT |

**--- Cleanup ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 162 | DLL | MASHA_Wrapper | DISCON | A-J3/02-03 | | | | -- | Disconnect LOAD | MatrixFunctions |
| 163 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**TST_YAHAB Output Rows:** All TST_YAHAB steps produce 3 output rows (Status, CompareResult, YahabResult). WRITE steps: YahabResult hidden, Status OK. READ steps (36, 39, 87, 89, 98, 103, 115, 120, 132, 137, 139, 151, 156, 158): YahabResult visible with variable assignment. comp_param absorption on READ steps sets VarMins=1, VarMaxs=1, BULEAN.

**comp_param Absorption Summary:**
- Step 96 -> absorbed into step 93 (store_mes output): comp_param(-2, +/-0.1) = [-2.1, -1.9]
- Step 101 -> absorbed into step 98 (TST_YAHAB READ YahabResult): comp_param(-2, +/-0.1) = [-2.1, -1.9]
- Step 106 -> absorbed into step 103 (TST_YAHAB READ YahabResult): comp_param(-0.07, +/-0.02) = [-0.09, -0.05]
- Step 113 -> absorbed into step 110 (store_mes output): comp_param(2, +/-0.1) = [1.9, 2.1]
- Step 118 -> absorbed into step 115 (TST_YAHAB READ YahabResult): comp_param(2, +/-0.1) = [1.9, 2.1]
- Step 123 -> absorbed into step 120 (TST_YAHAB READ YahabResult): comp_param(0.07, +/-0.02) = [0.05, 0.09]
- Step 130 -> absorbed into step 127 (store_mes output): comp_param(-4, +/-0.2) = [-4.2, -3.8]
- Step 135 -> absorbed into step 132 (TST_YAHAB READ YahabResult): comp_param(-4, +/-0.2) = [-4.2, -3.8]
- Step 149 -> absorbed into step 146 (store_mes output): comp_param(4, +/-0.2) = [3.8, 4.2]
- Step 154 -> absorbed into step 151 (TST_YAHAB READ YahabResult): comp_param(4, +/-0.2) = [3.8, 4.2]

**Scope Retry While Loop Pattern (used in steps 48-60, 65-77):**
```
Legacy:  set rg-TIME=0 -> case uncond L-5 -> label L-1 -> tst rg-TIME -> case MEAS=PAR4 L-2 10 -> dec_failur -> label L-5 -> [body] -> case fail L-1 -> label L-2
OTM:     SetValue(rg-TIME=0) -> While(true) -> GetValue(rg-TIME) -> If(==10) Break EndIf -> [body] -> If(passed) Break EndIf -> EndWhile
```

**Skipped lines:** test (1), screen 50 NO STOP (3), all remark lines, set MASK (12, 19 -- absorbed into TST_YAHAB P3), test_end (257), call UNCOND -> SubTest.

**Notes:**
- Line 143 is `CON_AO_DC` (not `AO_SET`) -- first voltage setting uses CON_AO_DC, subsequent changes use AO_SET
- store_mes reads DMM and stores into variable; it IS a DLL call to MeasurementFunctions.store_mes
- `set MASK $00FF` at lines 12/19: MASK only used as TST_YAHAB P3, value "$00FF" placed directly

---

---

## Test 59 -- Reset Voltages (AZ Subroutine)

**TXT file:** 59.txt (no test header -- subroutine fragment)
**Purpose:** Zero all azimuth input voltages (AZ OFFSET, AZ DIG HND channels) and measure offset at AZ POS ERR OUT.

### OTM Step Table

| # | Type | Function | DLL/Class.Method | Params / Details | Output / Criteria |
|---|------|----------|-----------------|------------------|-------------------|
| 1 | DLL | DMM_SETUP | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- |
| 2 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/27", "0V" | -- |
| 3 | DLL | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | "A-J9/28", "0V" | -- |
| 4 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$33FBF", "0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "AZ OFFSET channel" |
| 5 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C7", "$2FCFE", "0", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "AZ DIG HND channel" |
| 6 | DLL | TST_YAHAB | YahabFunctions.TST_YAHAB | "$00C5", "$1192", "$0000", "-" | WRITE, 3 rows, Status=OK, DiagRemark: "Write to card AZ" |
| 7 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 8 | DLL | CON_MAT | SwitchingFunctions.CON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | DiagRemark: "AZ POS ERR OUT channel" |
| 9 | Wait | delay | SystemSteps.Wait | 200 ms | -- |
| 10 | DLL | store_mes | MeasurementFunctions.store_mes | "dmm-1", "1", "0", "OFFSET1" | -> OFFSET1, Tol: 0V+/-100mV [-0.1, 0.1] VOLT |
| 11 | DLL | DISCON_MAT | SwitchingFunctions.DISCON_MAT | "DMM-1", "A-J7/40", "A-J4/28GND" | -- |
| 12 | Skip | return 2 | -- | Subroutine return | -- |

### LocalVars
`OFFSET1`

### Notes
- This is a **subroutine fragment** (no `test` header, ends with `return 2`).
- Azimuth version of test 52 (EL voltage reset subroutine).
- In OTM, this would be inlined into calling tests (55, 57) or implemented as shared sequence.
- Identical to the "reset voltages AZ" section that appears in tests 55 and 57.

---

## Summary Table

| Test | Name | Steps (approx) | Key Functions | Category |
|------|------|----------------|---------------|----------|
| 50 | Gyro Elevation Transducer | ~170 | SERVO_CAL, BODE_GAL, SPEC_INIT, CON_AO_DC, store_mes, comp_param, TST_YAHAB R/W, DCON_AO_AC | Servo/AO + Spectrum |
| 51 | Gyro Stabilization Speed Response | ~51 | AO_SET, DMM_READ, TST_YAHAB R/W, comp_param | Servo/AO |
| 52 | Reset Input Voltages (Subroutine) | ~16 | CON_AO_DC, SERVO_MUX, TST_YAHAB W, store_mes, DMM_READ | Utility |
| 53 | Elevation Force Mode Error | ~66 | TST_YAHAB R/W, DMM_READ, comp_param | Servo/AO |
| 54 | Gyro Mirror Loop 1 | ~106 | SERVO_CAL, BODE_GAL, SPEC_INIT, AO_SET, TST_YAHAB R/W, tst | Servo/AO + Spectrum |
| 55 | Azimuth Stabilization Speed Response | ~51 | CON_AO_DC, store_mes, TST_YAHAB R/W, tst | Servo/AO |
| 56 | Azimuth Force Mode Error 1 | ~57 | TST_YAHAB W, store_mes, comp_param | Servo/AO |
| 57 | Azimuth Gyro Transducer | ~108 | SERVO_CAL, BODE_GAL, SPEC_INIT, CON_VREF, CON_RO, RO_SET, AO_SET, TST_YAHAB R/W, tst | Servo/AO + Spectrum |
| 59 | Reset Voltages AZ (Subroutine) | ~12 | CON_AO_DC, TST_YAHAB W, store_mes | Utility |

### Cross-Cutting Notes
- **Tests 52 and 59** are subroutines (no test header). They should be inlined or configured as shared OTM sequences.
- **Tests 50/54** (EL) and **57** (AZ) share the same structure: servo calibration + BODE spectrum + voltage measurements.
- **Tests 51/55** (EL/AZ mirror velocity) and **53/56** (EL/AZ force mode error) are paired EL/AZ variants.
- **SERVO_MUX signature mismatch**: TXT has 4 params, C# has 2. All 4 values should be passed (wrapper handles internally).
- **SERVO_CAL signature mismatch**: TXT has 4 params, C# has 3. 4th param ("1") is dropped.
- **Duplicate A/D reads** appear frequently (two consecutive TST_YAHAB reads to same address). Second read is authoritative.
- **CON_AO_DC "for MUXT_2"** and **"for MUXU_2"** are virtual channel names for the servo MUX.
- **DCON_AO_AC** (test 50 only): no params in TXT but C# expects 1 channel param.

---

## Test 60 -- Azimuth Current Amplifier

**Purpose:** Tests azimuth current amplifier. Very similar structure to test 58 but for the azimuth axis (A-J7/10 instead of A-J7/12, A-J7/23 instead of A-J7/38). Contains 2 scope retry While loops (50 KHz on A-J3/34 and A-J3/55), plus a third short-circuit recovery While loop (L60-7/L60-8/L60-9). Also includes zener protection tests with scope DUTY/VTOP/VBASE measurements.

**Flow Control:** 2 scope retry While loops + 1 short-circuit recovery While loop (3 total).

### LocalVars

| Variable | Type | Init | Purpose |
|----------|------|------|---------|
| rg-TIME | int | 0 | Retry counter (scope loops) |
| TIME | int | 0 | Counter for recovery loop |
| MASK | string | varies | Bit mask -- absorbed into TST_YAHAB P3 |
| OFFSET1 | double | -- | DMM offset |
| OFFSET2 | double | -- | A/D offset (current MUX) |
| OFFSET3 | double | -- | A/D offset (voltage MUX) |
| MEASURED | double | -- | Working measurement |
| MEASUR(A/D | double | -- | A/D measurement (variable name contains parenthesis) |
| RESULT-END | double | -- | Final computed result |
| RG-RESULT | double | -- | Intermediate calculation |

### Step Table

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init (line 2) |
| 2 | DLL | MASHA_Wrapper | DMM_SETUP | VDC | AUTO-DMM | MID | | -- | | line 4 |
| 3 | DLL | MASHA_Wrapper | TST_YAHAB | $00C4 | $1196 | $00FF | - | OK | Read from C_AMP | WRITE (MASK absorbed) |
| 4 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | |
| 5 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0047 | - | OK | Write to C_AMP | WRITE |
| 6 | DLL | MASHA_Wrapper | TST_YAHAB | $00C4 | $1196 | $00FF | - | OK | Read from C_AMP | WRITE (MASK absorbed) |
| 7 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | |
| 8 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0000 | - | OK | Write to C_AMP | WRITE |
| 9 | DLL | MASHA_Wrapper | DMM_SETUP | VDC | AUTO-DMM | MID | | -- | | line 24 (second setup) |
| 10 | DLL | MASHA_Wrapper | INIT_SLOOP | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | SPEC_INIT | SPEC6.INI | 30 | | | -- | | GalFunctions |
| 12 | DLL | MASHA_Wrapper | CON_AO_DC | for MUXS_2 | 0V | | | -- | | AnalogOutputFunctions |
| 13 | DLL | MASHA_Wrapper | CON_AO_DC | for MUXT_2 | 0V | | | -- | | |
| 14 | DLL | MASHA_Wrapper | CON_AO_DC | for MUXU_2 | 0V | | | -- | | |
| 15 | DLL | MASHA_Wrapper | SERVO_MUX | MUXS-2 INP | MUXT-2 INP | MUXU-2 INP | EMPTY | -- | | ServoFunctions |
| 16 | DLL | MASHA_Wrapper | CON_AO_DC | A-J7/10 | 0V | | | -- | | |
| 17 | DLL | MASHA_Wrapper | CON_AO_DC | A-J9/27 | 0V | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CON_AO_DC | A-J9/28 | 0V | | | -- | | |
| 19 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $FCFE | 0 | - | OK | A/D ID code 1 | WRITE |
| 20 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $2FCFE | 0 | - | OK | A/D ID code 3 | WRITE |
| 21 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $3FCFE | 0 | - | OK | A/D ID code 4 | WRITE |
| 22 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $33FBF | 0 | - | OK | A/D ID code 61 | WRITE |
| 23 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/19 | A-J4/16GND | | -- | INPUT: A-J7/19 | |
| 24 | DLL | MASHA_Wrapper | SERVO_MUX | MUXC-7 INP | MUXB-3 INP | MUXA-3 OUT | MUXU-1 INP | -- | | |
| 25 | DLL | MASHA_Wrapper | SERVO_CAL | D2A-2 | 0 | 10 | | -- | | ServoFunctions |
| 26 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/19 | A-J4/16GND | | -- | | |
| 27 | DLL | MASHA_Wrapper | SERVO_MUX | MUXC-6 INP | MUXD-1 INP | MUXB-4 INP | EMPTY | -- | | |
| 28 | DLL | MASHA_Wrapper | SERVO_MUX | MUXA-3 OUT | MUXU-1 INP | EMPTY | EMPTY | -- | Close the LOOP | |
| 29 | DLL | MASHA_Wrapper | SERVO_GAIN | D2A0 | 0.15 | | | -- | | |
| 30 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1192 | $0020 | - | OK | Write to AZ | WRITE |
| 31 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1192 | $0020 | - | OK | Write to AZ | WRITE (line 61, duplicate) |
| 32 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | Check before connecting LOAD | |
| 33 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 34 | DLL | MASHA_Wrapper | DMM_READ | | | | | 0.3V | Check before connecting LOAD | Tol: [-0.3, 0.3] VOLT |
| 35 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | MEASURED | -- | | DMM -> MEASURED (line 66) |
| 36 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |
| 37 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0008 | - | OK | Write to C_AMP | WRITE |
| 38 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASUR(A/D | OK | Read from A/D (S8) | READ -> MEASUR(A/D |
| 39 | SystemSteps | Math.Div | -- | MEASUR(A/D | -0.492 | RESULT-END | | -- | | |
| 40 | -- | (absorbed) | comp_param | MEASURED | TOL +/- | 0.1 | RESULT-END | PASS | | comp_param uses LocalVar MEASURED as ref value; absorbed into step 38 |
| 41 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0038 | - | OK | Write to C_AMP | WRITE |
| 42 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASUR(A/D | OK | Read from A/D (S8) | READ -> MEASUR(A/D |
| 43 | SystemSteps | Math.Div | -- | MEASUR(A/D | -0.492 | RESULT-END | | -- | | |
| 44 | SystemSteps | GetValue | -- | RESULT-END | | | | 0.3V | | tst: [-0.3, 0.3] VOLT |
| 45 | DLL | MASHA_Wrapper | CON | A-J3/24-45 | | | | -- | Connect LOAD to C_AMP | MatrixFunctions |
| 46 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0004 | - | OK | Write to C_AMP, NOT AZ S.D. | WRITE |
| 47 | DLL | MASHA_Wrapper | SCOP_SETUP | SCOP-CH1 | 40V | 50usec | 0 | -- | | ScopeFunctions |
| 48 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | |

#### FLOW CONTROL: Scope Retry Loop 1 (pin A-J3/34, labels L60-1/L60-5/L60-2)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 49 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter |
| 50 | DLL | MASHA_Wrapper | CON_MAT | SCOP-CH1 | A-J3/34 | A-J4/16GND | | -- | | |
| 51 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | |
| 52 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** |
| 53 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME |
| 54 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | Max retries check |
| 55 | SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 56 | SystemSteps | EndIf | -- | | | | | -- | | |
| 57 | -- | (absorbed) | dec_failur | | | | | -- | | Forgive previous failure |
| 58 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | |
| 59 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | FREQ | 1V | POSITIVE | 50 KHZ | | Tol: [40000, 60000] HZ |
| 60 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 61 | SystemSteps | If | -- | Step 59 passed | | | | -- | | |
| 62 | SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 63 | SystemSteps | EndIf | -- | | | | | -- | | |
| 64 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** |
| 65 | DLL | MASHA_Wrapper | DISCON_MAT | SCOP-CH1 | A-J3/34 | A-J4/16GND | | -- | | |

#### FLOW CONTROL: Scope Retry Loop 2 (pin A-J3/55, labels L60-3/L60-6/L60-4)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 66 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter |
| 67 | DLL | MASHA_Wrapper | CON_MAT | SCOP-CH1 | A-J3/55 | A-J4/16GND | | -- | | |
| 68 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | |
| 69 | DLL | MASHA_Wrapper | START_SCOP | SCOP-CH1 | 1 | 0 | | -- | | ScopeFunctions (line 113) |
| 70 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** |
| 71 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME |
| 72 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | Max retries check |
| 73 | SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 74 | SystemSteps | EndIf | -- | | | | | -- | | |
| 75 | -- | (absorbed) | dec_failur | | | | | -- | | |
| 76 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | |
| 77 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | FREQ | 1V | POSITIVE | 50 KHZ | | Tol: [40000, 60000] HZ |
| 78 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 79 | SystemSteps | If | -- | Step 77 passed | | | | -- | | |
| 80 | SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 81 | SystemSteps | EndIf | -- | | | | | -- | | |
| 82 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** |
| 83 | DLL | MASHA_Wrapper | DISCON_MAT | SCOP-CH1 | A-J3/55 | A-J4/16GND | | -- | | |

#### Linear section: Offset measurements

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 84 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0004 | - | OK | Write to C_AMP | WRITE |
| 85 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | Measure OFFSETs | |
| 86 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 87 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | OFFSET1 | -- | | DMM -> OFFSET1 |
| 88 | DLL | MASHA_Wrapper | DMM_READ | | | | | OK | | DMM_READ at line 134; tol OK = always pass |
| 89 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |
| 90 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $000C | - | OK | Write to C_AMP, AZ_CURRENT_IND_MUX | WRITE |
| 91 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | OFFSET2 | OK | Read from A/D (S8) | READ -> OFFSET2 |
| 92 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $003C | - | OK | Write to C_AMP, AZ_VOLTAGE_IND_MUX | WRITE |
| 93 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | OFFSET3 | OK | Read from A/D (S8) | READ -> OFFSET3 |

**--- Block 1: AO_SET +0.2V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 94 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | 0.2V | | | -- | | AnalogOutputFunctions |
| 95 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0004 | - | OK | Write to C_AMP, AZ_CURRENT_IND | WRITE |
| 96 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |
| 97 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 98 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | MEASURED | -- | | DMM -> MEASURED |
| 99 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |
| 100 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET1 | RESULT-END | | -- | | |
| 101 | SystemSteps | GetValue | -- | RESULT-END | | | | 0.33V | | tst: [0.2, 0.46] VOLT |
| 102 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $000C | - | OK | Write to C_AMP, AZ_CURRENT_IND_MUX | WRITE |
| 103 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 104 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET2 | MEASURED | | -- | | |
| 105 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 106 | SystemSteps | GetValue | -- | RESULT-END | | | | 0.33V | | tst: [0.2, 0.46] VOLT |
| 107 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $003C | - | OK | Write to C_AMP, AZ_VOLTAGE_IND_MUX | WRITE |
| 108 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 109 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | Read from A/D (S8) | READ -> MEASURED |
| 110 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4078 | - | MEASURED | OK | | READ -> MEASURED (second read, line 178) |
| 111 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET3 | MEASURED | | -- | | |
| 112 | SystemSteps | Math.Div | -- | MEASURED | -0.492 | RESULT-END | | -- | | |
| 113 | SystemSteps | GetValue | -- | RESULT-END | | | | 0.1V | | tst: [0.05, 0.15] VOLT |

**--- Block 2: AO_SET +0.3V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 114 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | 0.3V | | | -- | | |
| 115-133 | | | | | | | | | | Same pattern as Block 1 with tolerances: 0.525V [0.4, 0.65], 0.525V [0.4, 0.65], 0.12V [0.08, 0.2] VOLT. Divisor -0.468 at step for A/D current MUX |

**--- Block 3: AO_SET +0.4V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 134 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | 0.4V | | | -- | | |
| 135-153 | | | | | | | | | | Same pattern: 0.675V [0.55, 0.75], 0.675V [0.55, 0.75], 0.3V [-0.3, 0.3] VOLT |

**--- Block 4: AO_SET -0.2V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 154 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | -0.2V | | | -- | | |
| 155-173 | | | | | | | | | | Same pattern: -0.33V [-0.4, -0.26], -0.33V [-0.4, -0.26], -0.1V [-0.15, -0.04] VOLT |

**--- Block 5: AO_SET -0.3V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 174 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | -0.3V | | | -- | | |
| 175-193 | | | | | | | | | | Same pattern: -0.525V [-0.6, -0.4], -0.525V [-0.6, -0.4], -0.12V [-0.16, -0.08] VOLT |

**--- Block 6: AO_SET -0.4V ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 194 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | -0.4V | | | -- | | |
| 195-213 | | | | | | | | | | Same pattern: -0.675V [-0.75, -0.55], -0.675V [-0.75, -0.55], -0.16V [-0.2, -0.12] VOLT |

**--- Short-circuit recovery and zener protection section ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 214 | DLL | MASHA_Wrapper | DMM_READ | | | | | 0.3V | AZ, NOT AZ S.D. | Tol: [-0.3, 0.3] VOLT; after disconnect LOAD, re-verify |
| 215 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0000 | - | OK | Write to C_AMP | WRITE |
| 216 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |
| 217 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 218 | DLL | MASHA_Wrapper | DMM_READ | | | | | 0.3V | | Tol: [-0.3, 0.3] VOLT |
| 219 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |
| 220 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0004 | - | OK | Zener diode protection test | WRITE |
| 221 | DLL | MASHA_Wrapper | CON_MAT | SCOP-CH1 | A-J7/23 | A-J4/16GND | | -- | | |
| 222 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | 3V | | | -- | | |
| 223 | DLL | MASHA_Wrapper | SCOP_SETUP | SCOP-CH1 | 16V | 40 SEC | DC | -- | | |
| 224 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | |
| 225 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | DUTY | 2V | NEGATIVE | 40% (DUTY) | | Tol: [30, 48] % |
| 226 | DLL | MASHA_Wrapper | SCOP_SETUP | SCOP-CH1 | 16V | 20 SEC | DC | -- | | |
| 227 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | |
| 228 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | VTOP | 2V | NEGATIVE | 4V(TOP) | | Tol: [3, 5] VOLT |
| 229 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | VBASE | 2V | NEGATIVE | 2V(BASE) | | Tol: [1.6, 2.4] VOLT |
| 230 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | -3V | | | -- | | |
| 231 | DLL | MASHA_Wrapper | SCOP_SETUP | SCOP-CH1 | 16V | 40 SEC | DC | -- | | |
| 232 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | |
| 233 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | DUTY | -2V | NEGATIVE | 65% (DUTY) | | Tol: [60, 75] % |
| 234 | DLL | MASHA_Wrapper | SCOP_SETUP | SCOP-CH1 | 16V | 20 SEC | DC | -- | | |
| 235 | SystemSteps | Wait | -- | 400 | -- | -- | -- | -- | | |
| 236 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | VTOP | -2V | POSITIVE | -2V(TOP) | | Tol: [-2.4, -1.6] VOLT |
| 237 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | VBASE | -2V | POSITIVE | -4(BASE) | | Tol: [-5, -3] VOLT |
| 238 | DLL | MASHA_Wrapper | DISCON_MAT | SCOP-CH1 | A-J7/23 | A-J4/16GND | | -- | | |
| 239 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | 0V | | | -- | | |
| 240 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 241 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0002 | - | OK | Write to C_AMP | WRITE |
| 242 | DLL | MASHA_Wrapper | TST_YAHAB | $00C4 | $1196 | $0002 | - | $2 | Read from C_AMP | READ; MASK=$0002 absorbed; Tol: $2=$2, HEX |
| 243 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0000 | - | OK | Write to C_AMP | WRITE |
| 244 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0044 | - | OK | | WRITE |
| 245 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | 3V | | | -- | | |
| 246 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 247 | DLL | MASHA_Wrapper | TST_YAHAB | $00C4 | $1196 | $0002 | - | $2 | Read from C_AMP | Tol: $2=$2, HEX |
| 248 | SystemSteps | Wait | -- | 10000 | -- | -- | -- | -- | | delay SEC 10 |
| 249 | DLL | MASHA_Wrapper | TST_YAHAB | $00C4 | $1196 | $0002 | - | $0000 | Read from C_AMP | Tol: $0000=$0000, HEX |

**--- AGND short-circuit test ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 250 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | 0V | | | -- | AGND short test | |
| 251 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 252 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0000 | - | OK | Write to C_AMP | WRITE |
| 253 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0044 | - | OK | | WRITE |
| 254 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 255 | DLL | MASHA_Wrapper | AO_SET | A-J7/10 | 1.6 | | | -- | | Note: "1.6" without V suffix |
| 256 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | AZ_CURR_IND | |
| 257 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 258 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | MEASURED | -- | | DMM -> MEASURED |
| 259 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |
| 260 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET1 | RG-RESULT | | -- | | |
| 261 | SystemSteps | GetValue | -- | RG-RESULT | | | | 2.5V | | tst: [2.3, 2.85] VOLT |

#### FLOW CONTROL: Short-Circuit Recovery Loop (labels L60-7/L60-9/L60-8)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 262 | DLL | MASHA_Wrapper | DISCON | A-J3/24-45 | | | | -- | | Disconnect LOAD |
| 263 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 264 | SystemSteps | SetValue | -- | TIME | 0 | | | -- | | Init recovery counter |
| 265 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | AZ_CURR_IND | |
| 266 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** |
| 267 | SystemSteps | GetValue | -- | TIME | | | | OK | | tst TIME |
| 268 | SystemSteps | If | -- | TIME == 3 | | | | -- | | If max attempts |
| 269 | SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 270 | SystemSteps | EndIf | -- | | | | | -- | | |
| 271 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 272 | DLL | MASHA_Wrapper | CON | 0.1E / 5ms | | | | -- | | Apply short pulse |
| 273 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 274 | DLL | MASHA_Wrapper | DISCON | 0.1E / 5ms | | | | -- | | Remove short |
| 275 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 276 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | MEASURED | -- | Measurement | DMM -> MEASURED |
| 277 | -- | (absorbed) | comp_param | 0 | TOL +/- | 0.1 | MEASURED | OK | | Range [-0.1, 0.1]; absorbed into step 276 output; NOTE: result=OK not PASS |
| 278 | SystemSteps | Math.Add | -- | TIME | 1 | TIME | | -- | | TIME++ |
| 279 | SystemSteps | If | -- | Step 276 failed | | | | -- | | If NOT recovered (comp_param fail) |
| 280 | SystemSteps | Continue | -- | | | | | -- | | Loop back (retry) |
| 281 | SystemSteps | EndIf | -- | | | | | -- | | |
| 282 | SystemSteps | Break | -- | | | | | -- | | Measurement OK, exit loop |
| 283 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** |
| 284 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |

**--- Final measurements ---**

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 285 | DLL | MASHA_Wrapper | CON | A-J3/24-45 | | | | -- | | Reconnect LOAD |
| 286 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 287 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0006 | - | OK | | WRITE |
| 288 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 289 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0046 | - | OK | | WRITE |
| 290 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | |
| 291 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |
| 292 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 293 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | MEASURED | -- | | DMM -> MEASURED |
| 294 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | A-J7/23 | A-J4/16GND | | -- | | |
| 295 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET1 | RESULT-END | | -- | | |
| 296 | SystemSteps | GetValue | -- | RESULT-END | | | | 2.5V | | tst: [2.3, 2.85] VOLT |
| 297 | DLL | MASHA_Wrapper | DISCON | A-J3/24-45 | | | | -- | | Disconnect LOAD |
| 298 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0000 | - | OK | | WRITE |
| 299 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**Recovery Loop Pattern (steps 266-283):**
```
Legacy:  set TIME=0 -> case uncond L60-9 -> label L60-7 -> tst TIME -> case MEAS=PAR4 L60-8 3 -> label L60-9 -> [body] -> comp_param -> TIME++ -> case MEAS=PAR4 L60-7 0 (if fail) -> label L60-8
OTM:     SetValue(TIME=0) -> While(true) -> GetValue(TIME) -> If(==3) Break EndIf -> [body] -> comp_param(absorbed) -> TIME++ -> If(fail) Continue EndIf -> Break -> EndWhile
```
Note: Recovery loop uses `case MEAS=PAR 4 L60-7 0` meaning "if result==0 (fail), go back to retry". This differs from scope loops which use `case fail`.

**Tolerance Summary:**
- 0.3V: [-0.3, 0.3] VOLT
- 50 KHZ: [40000, 60000] HZ
- 0.33V: [0.2, 0.46] VOLT; -0.33V: [-0.4, -0.26] VOLT
- 0.525V: [0.4, 0.65] VOLT; -0.525V: [-0.6, -0.4] VOLT
- 0.675V: [0.55, 0.75] VOLT; -0.675V: [-0.75, -0.55] VOLT
- 0.1V: [0.05, 0.15] VOLT; -0.1V: [-0.15, -0.04] VOLT
- 0.12V: [0.08, 0.2] VOLT; -0.12V: [-0.16, -0.08] VOLT
- -0.16V: [-0.2, -0.12] VOLT
- 2.5V: [2.3, 2.85] VOLT
- 40% (DUTY): [30, 48] %
- 65% (DUTY): [60, 75] %
- 4V(TOP): [3, 5] VOLT; -2V(TOP): [-2.4, -1.6] VOLT
- 2V(BASE): [1.6, 2.4] VOLT; -4(BASE): [-5, -3] VOLT
- $2: [$2, $2] HEX; $0000: [$0000, $0000] HEX

**Notes:**
- Blocks 2-6 follow identical structure to Block 1 (3 measurement channels: DMM, A/D current MUX, A/D voltage MUX)
- Block 2 uses divisor -0.468 instead of -0.492 (line 201)
- MEASUR(A/D is a variable name with parenthesis -- may need escaping in OTM
- store_mes and DMM_READ both appear -- store_mes stores to variable, DMM_READ checks tolerance
- Recovery loop (L60-7/8/9) has different pattern than scope retry: loops on fail (MEAS=PAR4 == 0) rather than on pass

---

---

## Test 64 — I/O-1 Outputs
## Purpose
Tests YAHAB I/O-1 output ports ($108A, $108C, $108E, $1086) by writing patterns and verifying via digital pin reads, masked register reads, and DMM measurements.

## Steps: 61 | LocalVars: none | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 1 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| | | **— Port $108A: Write $0A05 —** | | | |
| 2 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$108A", value="$0A05", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1, StatusReport=0 | | |
| | | ↳ Row 3: Value (Double) | hidden: Record=0, CompactReport=0 (write — no value) | | |
| 3 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J5-66", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 4 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J3-31", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 5 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-46", expected="0" | LOW [0≤X≤0] BULEAN | |
| 6 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$108E", value="$0080", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1, StatusReport=0 | | |
| | | ↳ Row 3: Value (Double) | VarComparisonTypes=1, VarMins=$80, VarMaxs=$80, unit=HEX, Record=1, CompactReport=1 | | |
| 7 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J5-75", expected="0" | LOW [0≤X≤0] BULEAN | |
| 8 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J3-30", expected="0" | LOW [0≤X≤0] BULEAN | |
| | | **— Port $108A: Write $058A (complementary) —** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$108A", value="$058A", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1, StatusReport=0 | | |
| | | ↳ Row 3: Value (Double) | hidden: Record=0, CompactReport=0 (write — no value) | | |
| 10 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J5-66", expected="0" | LOW [0≤X≤0] BULEAN | |
| 11 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J3-31", expected="0" | LOW [0≤X≤0] BULEAN | |
| 12 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-46", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 13 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$108E", value="$0080", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$0000, VarMaxs=$0000, unit=HEX, Record=1, CompactReport=1 | | |
| 14 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J5-75", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 15 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J3-30", expected="1" | HIGH [1≤X≤1] BULEAN | |
| | | **— Port $108C: Write $22B5 —** | | | |
| 16 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$108C", value="$22B5", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 17 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1086", value="$8000", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$8000, VarMaxs=$8000, unit=HEX, Record=1, CompactReport=1 | | |
| 18 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$108A", value="$0001", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$1, VarMaxs=$1, unit=HEX, Record=1, CompactReport=1 | | |
| 19 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$108C", value="$8080", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$8000, VarMaxs=$8000, unit=HEX, Record=1, CompactReport=1 | | |
| 20 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$108E", value="$8000", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$0000, VarMaxs=$0000, unit=HEX, Record=1, CompactReport=1 | | |
| 21 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J4-24", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 22 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J4-05", expected="0" | LOW [0≤X≤0] BULEAN | |
| 23 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J4-06", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 24 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J5-77", expected="0" | LOW [0≤X≤0] BULEAN | |
| 25 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="AUTO-DMM" | — | |
| 26 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-04", pin2="J4-28GND" | — | |
| 27 | Wait | SystemSteps.Wait | 500ms | — | |
| 28 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal: [2.5≤X≤5.5] VOLT, DisplayName="OUTPUTS", Record=1, CompactReport=1, MinPhrase="NA" | tolerance "1" |
| 29 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-04", pin2="J4-28GND" | — | |
| 30 | Wait | SystemSteps.Wait | 500ms | — | |
| 31 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-100", pin2="J4-28GND" | — | |
| 32 | Wait | SystemSteps.Wait | 500ms | — | |
| 33 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal: [2.5≤X≤5.5] VOLT, DisplayName="OUTPUTS", Record=1, CompactReport=1, MinPhrase="NA" | tolerance "1" |
| 34 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-100", pin2="J4-28GND" | — | |
| 35 | Wait | SystemSteps.Wait | 500ms | — | |
| 36 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="R-2-WIRES", range="AUTO-DMM", resolution="AUTO-DMM" | — | |
| 37 | Wait | SystemSteps.Wait | 500ms | — | |
| 38 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-04", pin2="J5-100" | — | |
| 39 | Wait | SystemSteps.Wait | 500ms | — | |
| 40 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal: [-5≤X≤30] OHM, DisplayName="SHORT", Record=1, CompactReport=1, MinPhrase="NA" | tolerance SHORT |
| 41 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-04", pin2="J5-100" | — | |
| | | **— Port $108C: Write $014A (complementary) —** | | | |
| 42 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$108C", value="$014A", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 43 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1086", value="$8000", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$0000, VarMaxs=$0000, unit=HEX, Record=1, CompactReport=1 | | |
| 44 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$108A", value="$0001", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$0000, VarMaxs=$0000, unit=HEX, Record=1, CompactReport=1 | | |
| 45 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$108C", value="$8080", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$80, VarMaxs=$80, unit=HEX, Record=1, CompactReport=1 | | |
| 46 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$108E", value="$8000", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$8000, VarMaxs=$8000, unit=HEX, Record=1, CompactReport=1 | | |
| 47 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J4-24", expected="0" | LOW [0≤X≤0] BULEAN | |
| 48 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J4-05", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 49 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J4-06", expected="0" | LOW [0≤X≤0] BULEAN | |
| 50 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J5-77", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 51 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="AUTO-DMM" | — | |
| 52 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-04", pin2="J4-28GND" | — | |
| 53 | Wait | SystemSteps.Wait | 500ms | — | |
| 54 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal: [2.5≤X≤5.5] VOLT, DisplayName="Invert", Record=1, CompactReport=1, MinPhrase="NA" | tolerance "1" |
| 55 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-04", pin2="J4-28GND" | — | |
| 56 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="R-2-WIRES", range="AUTO-DMM", resolution="AUTO-DMM" | — | |
| 57 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-04", pin2="J5-100" | — | |
| 58 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal: [1000000≤X≤10E99] OHM, DisplayName="Invert", Record=1, CompactReport=1, MinPhrase="NA" | tolerance OPEN |
| 59 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-04", pin2="J5-100" | — | |
| 60 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **10 MASK absorptions**: hex placed directly in TST_YAHAB value param. No SetValue step.
- **Tolerance "1"** (with quotes) = [2.5, 5.5] VOLT (index 169). NOT [1,1] BULEAN.
- **All TST_YAHAB**: 3 output rows shown explicitly per step.
- **DLL**: `\MASHA\MASHA_Wrapper.dll`, namespace `MASHA_Wrapper`.
- **Pin mapping**: A-J5/66→J5-66, A-J4/28GND→J4-28GND, etc.

---

## Test 65 — I/O-2 Outputs
## Purpose
Tests YAHAB I/O-2 output ports ($1090, $1092), COMP_FIRE_PULSE signal, BAZ_MG_E relay, and RESET circuit via I/O_INT port $1980.

## Steps: 51 | LocalVars: none | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 1 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| 2 | DISCON | MatrixFunctions.DISCON | pin="J5-12" | — | disconnect BAZ_MG_E |
| | | **— Port $1090: Write $1504 —** | | | |
| 3 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1090", value="$1504", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 4 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-48", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 5 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-53", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 6 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-19", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 7 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-47", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 8 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-45", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 9 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-50", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 10 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J9-24", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 11 | CON | MatrixFunctions.CON | pin="J2-58" | — | COMP_FIRE_PULSE |
| 12 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J2-43", expected="1" | HIGH [1≤X≤1] BULEAN | check COMP_FIRE |
| | | **— Port $1090: Write $2A08 (complementary) —** | | | |
| 13 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1090", value="$2A08", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 14 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-48", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 15 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-53", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 16 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-19", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 17 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-47", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 18 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-45", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 19 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J6-50", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 20 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J9-24", expected="1" | HIGH [1≤X≤1] BULEAN | |
| 21 | RD_DIGITAL | DigitalFunctions.RD_DIGITAL | pin="J2-43", expected="1" | HIGH [1≤X≤1] BULEAN | COMP_FIRE |
| | | **— BAZ_MG_E Check (CON_READ → CON_MAT + DMM_READ) —** | | | |
| 22 | DISCON | MatrixFunctions.DISCON | pin="J5-64" | — | |
| 23 | DISCON | MatrixFunctions.DISCON | pin="J5-12" | — | |
| 24 | Wait | SystemSteps.Wait | 500ms | — | |
| 25 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1090", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 26 | CON | MatrixFunctions.CON | pin="J5-12" | — | connect BAZ_MG_E |
| 27 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-12MAT", pin2="GND" | — | was CON_READ |
| 28 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal: [-0.5≤X≤0.5] VOLT, DisplayName="BAZ_MG_E 0V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V |
| 29 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-12MAT", pin2="GND" | — | |
| 30 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1090", value="$0004", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 31 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-12MAT", pin2="GND" | — | was CON_READ |
| 32 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal: [4.75≤X≤5.25] VOLT, DisplayName="BAZ_MG_E +5V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance +5V |
| 33 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-12MAT", pin2="GND" | — | |
| | | **— Port $1092 Loopback —** | | | |
| 34 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1092", value="$0015", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 35 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1092", value="$8080", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$15, VarMaxs=$15, unit=HEX, Record=1, CompactReport=1 | | |
| 36 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1092", value="$002A", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 37 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1092", value="$8080", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$2A, VarMaxs=$2A, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— RESET Circuit —** | | | |
| 38 | DISCON | MatrixFunctions.DISCON | pin="J2-58" | — | |
| 39 | CON | MatrixFunctions.CON | pin="J5-64" | — | |
| 40 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$109A", value="$8080", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$0000, VarMaxs=$0000, unit=HEX, Record=1, CompactReport=1 | | |
| 41 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="$0100", direction="-" | | WRITE RESET pulse |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 42 | Wait | SystemSteps.Wait | 1000ms | — | |
| 43 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="0", direction="-" | | WRITE RESET release |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 44 | Wait | SystemSteps.Wait | 25000ms | — | 25s wait for reset |
| 45 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$109A", value="$8080", direction="-" | | READ post-reset (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$80, VarMaxs=$80, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— Cleanup —** | | | |
| 46 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="Exit", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 47 | idr | SystemFunctions.idr | arg1="Exit", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 48 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 49 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 50 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **2 CON_READ → CON_MAT + DMM_READ**: lines 46, 51 in TXT.
- **3 MASK absorptions**: all $8080, placed directly in TST_YAHAB value param.
- **RESET**: write $0100 to $1980, wait 1s, release with 0, wait 25s, verify.
- **Pin cleaning**: A-J2/58(SR→J2-58, A-J5/64(SR→J5-64, A-J5/12→J5-12.

---

## Test 66 -- Mirror Tacho Channel

**TXT file:** 66.txt (internal test 27)
**Purpose:** Servo MUX + AO_DC loop test: apply voltages via MUXS-2, measure DMM output, subtract offset, compare via tst

### Step Table

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 1 | DLL | InitFunctions.idr | "A :Init", "EMPTY", "EMPTY", "EMPTY" | -- | -- | |
| 2 | DLL | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- | -- | |
| 3 | DLL | ServoFunctions.INIT_SLOOP | | -- | -- | |
| 4 | DLL | ServoFunctions.SERVO_MUX | "MUXS-2 INP", "EMPTY", "EMPTY", "EMPTY" | -- | -- | Connect V via J3-44 to card EL |
| 5 | DLL | AnalogOutputFunctions.CON_AO_DC | "for MUXS_2", "0" | -- | -- | |
| 6 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J9-15", "J4-16GND" | -- | -- | |
| 7 | DLL (store_mes absorbed) | MeasurementFunctions.DMM_READ | | OFFSET (GlobalVar) | -- | dmm_read |
| 8 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J9-15", "J4-28GND" | -- | -- | |
| 9 | DLL | AnalogOutputFunctions.CON_AO_DC | "for MUXS_2", "0.4" | -- | -- | |
| 10 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J9-15", "J4-16GND" | -- | -- | |
| 11 | DLL (store_mes absorbed) | MeasurementFunctions.DMM_READ | | RG-RESULT (GlobalVar) | -- | dmm_read |
| 12 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J9-15", "J4-16GND" | -- | -- | |
| 13 | Math.Sub | SystemSteps | RG-RESULT, OFFSET -> RESULT-END | -- | -- | |
| 14 | GetValue | SystemSteps | RESULT-END | RESULT-END | -6.05+/-0.2V: [-6.25, -5.85] VOLT | |
| 15 | DLL | AnalogOutputFunctions.CON_AO_DC | "for MUXS_2", "0.6" | -- | -- | |
| 16 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J9-15", "J4-16GND" | -- | -- | |
| 17 | DLL (store_mes absorbed) | MeasurementFunctions.DMM_READ | | RG-RESULT (GlobalVar) | -- | dmm_read |
| 18 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J9-15", "J4-16GND" | -- | -- | |
| 19 | Math.Sub | SystemSteps | RG-RESULT, OFFSET -> RESULT-END | -- | -- | |
| 20 | GetValue | SystemSteps | RESULT-END | RESULT-END | -9.05+/-0.25: [-9.3, -8.8] VOLT | |
| 21 | DLL | AnalogOutputFunctions.CON_AO_DC | "for MUXS_2", "-0.4" | -- | -- | |
| 22 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J9-15", "J4-16GND" | -- | -- | |
| 23 | DLL (store_mes absorbed) | MeasurementFunctions.DMM_READ | | RG-RESULT (GlobalVar) | -- | dmm_read |
| 24 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J9-15", "J4-16GND" | -- | -- | |
| 25 | Math.Sub | SystemSteps | RG-RESULT, OFFSET -> RESULT-END | -- | -- | |
| 26 | GetValue | SystemSteps | RESULT-END | RESULT-END | 6.05+/-0.2V: [5.85, 6.25] VOLT | |
| 27 | DLL | AnalogOutputFunctions.CON_AO_DC | "for MUXS_2", "-0.6" | -- | -- | |
| 28 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J9-15", "J4-16GND" | -- | -- | |
| 29 | DLL (store_mes absorbed) | MeasurementFunctions.DMM_READ | | RG-RESULT (GlobalVar) | -- | dmm_read |
| 30 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J9-15", "J4-16GND" | -- | -- | |
| 31 | Math.Sub | SystemSteps | RG-RESULT, OFFSET -> RESULT-END | -- | -- | |
| 32 | GetValue | SystemSteps | RESULT-END | RESULT-END | 9.05+/-0.25V: [8.8, 9.3] VOLT | |
| 33 | DLL | AnalogOutputFunctions.CON_AO_DC | "for MUXS_2", "0" | -- | -- | |
| 34 | DLL | AnalogOutputFunctions.DCON_AO_DC | "for MUXS_2" | -- | -- | |
| 35 | DLL | ServoFunctions.INIT_SLOOP | | -- | -- | |
| 36 | InfoMessage | SystemSteps | "Standard results section" | -- | -- | |

### LocalVars
OFFSET, RG-RESULT, RESULT-END

### Notes
- `store_mes` absorbed into DMM_READ output variable
- `tst` with named tolerance -> GetValue with VarMins/VarMaxs from tolerance_mapping
- Tolerance `-6.05+/-0.2V`: lower=-6.25, upper=-5.85
- Tolerance `-9.05+/-0.25`: lower=-9.3, upper=-8.8
- Tolerance `6.05+/-0.2V` and `9.05+/-0.25V` are symmetric positives
- Pin cleaning: A-J9/15 -> J9-15, A-J4/16GND -> J4-16GND, A-J4/28GND -> J4-28GND

---

---

## Test 67 -- D/A 10V Test

**TXT file:** 67.txt (internal test 33)
**Purpose:** TST_YAHAB read from S9, comp_param check on measured value

### Step Table

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 1 | DLL | InitFunctions.idr | "A :Init", "EMPTY", "EMPTY", "EMPTY" | -- | -- | |
| 2 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4088", "-", "MEASURED" | YahabResult (3 rows) | OK | READ FROM S9 |
| 3 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4088", "-", "MEASURED" | YahabResult (3 rows) | OK | READ FROM S9 |
| 4 | comp_param absorbed | -- | -- | -- | PASS: comp_param(-4.92, +/-0.075, MEASURED) -> boolean 1=1 | |
| 5 | InfoMessage | SystemSteps | "Standard results section" | -- | -- | |

### LocalVars
MEASURED

### Notes
- $00C6 = READ command. Direction="-" means read into MEASURED
- comp_param: center=-4.92, tolerance=0.075 -> range [-4.995, -4.845], absorbed into prior TST_YAHAB step as boolean PASS check (VarMins=1, VarMaxs=1)
- Two consecutive TST_YAHAB reads: first is dummy read (warm-up), second is the actual measurement

---

---

## Test 69 -- Gyro Supply Voltages
### Purpose
Tests gyro supply voltages by measuring frequency and amplitude on multiple scope channels. Contains 6 scope retry While loops (Pattern D): each loop attempts up to 10 SCOP_READ measurements, retrying on failure. Two scope setups: first is AC-coupled 8V/100us for 27.36 KHz frequency, then DC-coupled 40V/5ms for 570 Hz frequency and 14.5 VAC amplitude measurements across 4 pins.

**Flow Control:** 6 scope retry While loops (Pattern D).

### LocalVars

| Variable | Type | Init | Purpose |
|----------|------|------|---------|
| rg-TIME | int | 0 | Retry counter (reused for each of the 6 loops) |

### Step Table

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init (line 2) |
| 2 | DLL | MASHA_Wrapper | DMM_SETUP | VDC | AUTO-DMM | MID | | -- | | line 4 |
| 3 | DLL | MASHA_Wrapper | SCOP_SETUP | SCP-CH1 | 8V | 100usec | AC | -- | GYRO supply voltages | line 8; ScopeFunctions |

#### FLOW CONTROL: Scope Retry Loop 1 -- FREQ on A-J3/65 (labels L69-1/L69-2/L69-3)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 4 | DLL | MASHA_Wrapper | CON_MAT | SCP-CH1 | J3-65 | J4-28GND | | -- | MEASURE: J3-65 & J3-75 | line 11 |
| 5 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 6 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter (line 14) |
| 7 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 8 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** (L69-2 entry) |
| 9 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME: check counter |
| 10 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | If counter exhausted (L69-3) |
| 11 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** out of While |
| 12 | SystemSteps | EndIf | -- | | | | | -- | | |
| 13 | -- | (absorbed) | dec_failur | | | | | -- | | Forgive previous failure |
| 14 | DLL | MASHA_Wrapper | SCOP_READ | SCP-CH1 | FREQ | 1V | POSITIVE | 27.36KHZ: [26650, 27720] HZ | | ScopeFunctions; line 22 |
| 15 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 16 | SystemSteps | If | -- | Step 14 passed | | | | -- | | If SCOP_READ passed |
| 17 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** out of While |
| 18 | SystemSteps | EndIf | -- | | | | | -- | | |
| 19 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** (loops back to step 8) |
| 20 | DLL | MASHA_Wrapper | SCOP_READ | SCP-CH1 | VRMS | 1V | POSITIVE | 2.0VRMS: [1.9, 2.1] VOLT | | line 27; after loop exits |
| 21 | DLL | MASHA_Wrapper | DISCON_MAT | SCP-CH1 | J3-65 | J4-28GND | | -- | | line 28 |

#### FLOW CONTROL: Scope Retry Loop 2 -- FREQ on A-J3/66 (labels L69-4/L69-5/L69-6)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 22 | DLL | MASHA_Wrapper | SCOP_SETUP | SCP-CH1 | 40 | 5msec | 1005 | -- | | line 30; new scope config |
| 23 | DLL | MASHA_Wrapper | CON_MAT | SCP-CH1 | J3-66 | J4-28GND | | -- | | line 32 |
| 24 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 25 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter (line 35) |
| 26 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 27 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** (L69-5 entry) |
| 28 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME |
| 29 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | If counter exhausted (L69-6) |
| 30 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 31 | SystemSteps | EndIf | -- | | | | | -- | | |
| 32 | -- | (absorbed) | dec_failur | | | | | -- | | Forgive previous failure |
| 33 | DLL | MASHA_Wrapper | SCOP_READ | SCP-CH1 | FREQ | 1V | POSITIVE | 570HZ: [565, 575] HZ | | line 43 |
| 34 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 35 | SystemSteps | If | -- | Step 33 passed | | | | -- | | If SCOP_READ passed |
| 36 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 37 | SystemSteps | EndIf | -- | | | | | -- | | |
| 38 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** |

#### FLOW CONTROL: Scope Retry Loop 3 -- VTOP on A-J3/66 (labels L69-10/L69-11/L69-12)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 39 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter (line 48) |
| 40 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 41 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** (L69-11 entry) |
| 42 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME |
| 43 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | If counter exhausted (L69-12) |
| 44 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 45 | SystemSteps | EndIf | -- | | | | | -- | | |
| 46 | -- | (absorbed) | dec_failur | | | | | -- | | Forgive previous failure |
| 47 | DLL | MASHA_Wrapper | SCOP_READ | SCP-CH1 | VTOP | 1V | POSITIVE | 14.5 VAC: [14, 15] VOLT | | line 56 |
| 48 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 49 | SystemSteps | If | -- | Step 47 passed | | | | -- | | If SCOP_READ passed |
| 50 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 51 | SystemSteps | EndIf | -- | | | | | -- | | |
| 52 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** |
| 53 | DLL | MASHA_Wrapper | DISCON_MAT | SCP-CH1 | J3-66 | J4-28GND | | -- | | line 61 |

#### FLOW CONTROL: Scope Retry Loop 4 -- VTOP on A-J3/76 (labels L69-13/L69-14/L69-15)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 54 | DLL | MASHA_Wrapper | CON_MAT | SCP-CH1 | J3-76 | J4-28GND | | -- | | line 63 |
| 55 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 56 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter (line 65) |
| 57 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 58 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** (L69-14 entry) |
| 59 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME |
| 60 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | If counter exhausted (L69-15) |
| 61 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 62 | SystemSteps | EndIf | -- | | | | | -- | | |
| 63 | -- | (absorbed) | dec_failur | | | | | -- | | Forgive previous failure |
| 64 | DLL | MASHA_Wrapper | SCOP_READ | SCP-CH1 | VTOP | 1V | POSITIVE | 14.5 VAC: [14, 15] VOLT | | line 73 |
| 65 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 66 | SystemSteps | If | -- | Step 64 passed | | | | -- | | If SCOP_READ passed |
| 67 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 68 | SystemSteps | EndIf | -- | | | | | -- | | |
| 69 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** |
| 70 | DLL | MASHA_Wrapper | DISCON_MAT | SCP-CH1 | J3-76 | J4-28GND | | -- | | line 78 |

#### FLOW CONTROL: Scope Retry Loop 5 -- FREQ on A-J3/85 (labels L69-7/L69-8/L69-9)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 71 | DLL | MASHA_Wrapper | CON_MAT | SCP-CH1 | J3-85 | J4-28GND | | -- | | line 80 |
| 72 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 73 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter (line 83) |
| 74 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 75 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** (L69-8 entry) |
| 76 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME |
| 77 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | If counter exhausted (L69-9) |
| 78 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 79 | SystemSteps | EndIf | -- | | | | | -- | | |
| 80 | -- | (absorbed) | dec_failur | | | | | -- | | Forgive previous failure |
| 81 | DLL | MASHA_Wrapper | SCOP_READ | SCP-CH1 | FREQ | 1V | POSITIVE | 570HZ: [565, 575] HZ | | line 91 |
| 82 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 83 | SystemSteps | If | -- | Step 81 passed | | | | -- | | If SCOP_READ passed |
| 84 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 85 | SystemSteps | EndIf | -- | | | | | -- | | |
| 86 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** |

#### FLOW CONTROL: Scope Retry Loop 6 -- VTOP on A-J3/85 (labels L69-16/L69-17/L69-18)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 87 | SystemSteps | SetValue | -- | rg-TIME | 0 | | | -- | | Init retry counter (line 96) |
| 88 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 89 | SystemSteps | While(true) | -- | | | | | -- | | **BEGIN WHILE** (L69-17 entry) |
| 90 | SystemSteps | GetValue | -- | rg-TIME | | | | OK | | tst rg-TIME |
| 91 | SystemSteps | If | -- | rg-TIME == 10 | | | | -- | | If counter exhausted (L69-18) |
| 92 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 93 | SystemSteps | EndIf | -- | | | | | -- | | |
| 94 | -- | (absorbed) | dec_failur | | | | | -- | | Forgive previous failure |
| 95 | DLL | MASHA_Wrapper | SCOP_READ | SCP-CH1 | VTOP | 1V | POSITIVE | 14.5 VAC: [14, 15] VOLT | | line 104 |
| 96 | SystemSteps | Math.Add | -- | rg-TIME | 1 | rg-TIME | | -- | | rg-TIME++ |
| 97 | SystemSteps | If | -- | Step 95 passed | | | | -- | | If SCOP_READ passed |
| 98 | ↳ SystemSteps | Break | -- | | | | | -- | | **BREAK** |
| 99 | SystemSteps | EndIf | -- | | | | | -- | | |
| 100 | SystemSteps | EndWhile | -- | | | | | -- | | **END WHILE** |
| 101 | DLL | MASHA_Wrapper | DISCON_MAT | SCP-CH1 | J3-85 | J4-28GND | | -- | | line 108 |
| 102 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND (line 111) |

### Notes
- **6 scope retry While loops** all follow identical Pattern D: `set rg-TIME=0 -> delay 200ms -> While(true) -> GetValue rg-TIME -> If ==10 Break -> dec_failur -> SCOP_READ -> rg-TIME++ -> If passed Break -> EndWhile`.
- Loop 1 (steps 8-19): FREQ on A-J3/65, tolerance 27.36KHZ [26650, 27720] HZ. After loop, also reads VRMS [1.9, 2.1] VOLT.
- Loop 2 (steps 27-38): FREQ on A-J3/66, tolerance 570HZ [565, 575] HZ. Same CON_MAT remains connected for Loop 3.
- Loop 3 (steps 41-52): VTOP on A-J3/66 (still connected), tolerance 14.5 VAC [14, 15] VOLT. DISCON after loop.
- Loop 4 (steps 58-69): VTOP on A-J3/76, tolerance 14.5 VAC [14, 15] VOLT.
- Loop 5 (steps 75-86): FREQ on A-J3/85, tolerance 570HZ [565, 575] HZ. Same CON_MAT remains for Loop 6.
- Loop 6 (steps 89-100): VTOP on A-J3/85 (still connected), tolerance 14.5 VAC [14, 15] VOLT. DISCON after loop.
- `screen 50 |NO STOP` (line 3) -- skipped.
- `set rg-TIME 0` -> SetValue (legitimate LocalVar, used as loop counter). NOT absorbed.
- Two SCOP_SETUP calls: step 3 (AC 8V/100usec for 27 KHz) and step 22 (40V/5msec/1005 for 570 Hz/14.5 VAC).
- Pin cleaning: A-J3/65 -> J3-65, A-J4/28GND -> J4-28GND, etc.
- `dec_failur` is absorbed into the flow control pattern (OTM handles failure counting internally).

---

---

## Test 70 -- Gyro Supply Voltage Resistance

**TXT file:** 70.txt (internal test 42)
**Purpose:** Scope/DMM tests on D/A outputs via TST_YAHAB writes, scope reads, and comp_param checks

### Step Table

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 1 | DLL | InitFunctions.idr | "A :Init", "EMPTY", "EMPTY", "EMPTY" | -- | -- | |
| 2 | DLL | MeasurementFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- | -- | |
| 3 | Wait | SystemSteps | 200 ms | -- | -- | |
| 4 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0001", "-" | YahabResult (3 rows) | OK | WRITE |
| 5 | Wait | SystemSteps | 200 ms | -- | -- | |
| 6 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J3-66", "J3-76" | -- | -- | |
| 7 | Wait | SystemSteps | 200 ms | -- | -- | |
| 8 | DLL | MeasurementFunctions.DMM_READ | | dmm_value | 0V: [-0.5, 0.5] VOLT | dmm_read |
| 9 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J3-66", "J3-76" | -- | -- | |
| 10 | DLL | ScopeFunctions.SCOP_SETUP | "SCOP-CH1", "40", "0.005", "DC" | -- | -- | |
| 11 | DLL | ScopeFunctions.SCOP_SETUP | "SCOP-CH2", "40", "0.005", "DC" | -- | -- | |
| 12 | Wait | SystemSteps | 200 ms | -- | -- | |
| 13 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0002", "-" | YahabResult (3 rows) | OK | WRITE |
| 14 | Wait | SystemSteps | 200 ms | -- | -- | |
| 15 | DLL | MatrixFunctions.CON_MAT | "SCP-CH1", "J3-66", "J4-28GND" | -- | -- | |
| 16 | Wait | SystemSteps | 200 ms | -- | -- | |
| 17 | DLL | ScopeFunctions.SCOP_READ | "SCP-CH1", "VTOP", "1V", "POSITIVE" | scop_value | 14.5 VAC: [14, 15] VOLT | |
| 18 | DLL | MatrixFunctions.DISCON_MAT | "SCP-CH1", "J3-66", "J4-28GND" | -- | -- | |
| 19 | Wait | SystemSteps | 200 ms | -- | -- | |
| 20 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0003", "-" | YahabResult (3 rows) | OK | WRITE |
| 21 | Wait | SystemSteps | 200 ms | -- | -- | |
| 22 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J3-66", "J3-76" | -- | -- | |
| 23 | Wait | SystemSteps | 200 ms | -- | -- | |
| 24 | DLL | MeasurementFunctions.DMM_READ | | dmm_value | +15V: [14, 16] VOLT | dmm_read |
| 25 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J3-66", "J3-76" | -- | -- | |
| 26 | Wait | SystemSteps | 200 ms | -- | -- | |
| 27 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0030", "-" | YahabResult (3 rows) | OK | WRITE |
| 28 | Wait | SystemSteps | 200 ms | -- | -- | |
| 29 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4068", "-", "MEASURED" | YahabResult (3 rows) | OK | READ A/D S7 |
| 30 | Wait | SystemSteps | 2000 ms | -- | -- | |
| 31 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4068", "-", "MEASURED" | YahabResult (3 rows) | OK | READ A/D S7 |
| 32 | comp_param absorbed | -- | -- | -- | PASS: comp_param(-1V, +/-0.2V, MEASURED) -> boolean 1=1 | |
| 33 | Wait | SystemSteps | 200 ms | -- | -- | |
| 34 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1190", "$0010", "-" | YahabResult (3 rows) | OK | WRITE |
| 35 | Wait | SystemSteps | 200 ms | -- | -- | |
| 36 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4068", "-", "MEASURED" | YahabResult (3 rows) | OK | READ A/D S7 |
| 37 | comp_param absorbed | -- | -- | -- | PASS: comp_param(3.3V, +/-0.5V, MEASURED) -> boolean 1=1 | |
| 38 | InfoMessage | SystemSteps | "Standard results section" | -- | -- | |

### LocalVars
MEASURED

### Notes
- SCOP-READ (line 21 in TXT) uses SCOP_READ (ScopeFunctions)
- $00C5 = WRITE, $00C6 = READ
- comp_param absorbed into preceding TST_YAHAB READ step as PASS boolean check
- Tolerance `0V`: [-0.5, 0.5] VOLT; `+15V`: [14, 16] VOLT; `14.5 VAC`: [14, 15] VOLT

---

---

## Test 71 -- GAL-B Communication

**TXT file:** 71.txt (internal test 16)
**Purpose:** INIT_GAL + TST_YAHAB self-test commands ($00D1) for CPU2 ELBIT diagnostics

### Step Table

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 1 | DLL | InitFunctions.idr | "A :Init", "EMPTY", "EMPTY", "EMPTY" | -- | -- | |
| 2 | DLL | GalFunctions.INIT_GAL | "CHAN-B", "YAHAB", "SLAVE" | -- | -- | |
| 3 | Wait | SystemSteps | 1000 ms | -- | -- | |
| 4 | DLL | YahabFunctions.TST_YAHAB | "$00D1", "$0000", "$00D0", "-" | YahabResult (3 rows) | PASS-COM: [0, 0] BOOL | CPU TEST |
| 5 | DLL | YahabFunctions.TST_YAHAB | "$00D1", "$0000", "$00D1", "-" | YahabResult (3 rows) | PASS-COM: [0, 0] BOOL | RAM TEST |
| 6 | DLL | YahabFunctions.TST_YAHAB | "$00D1", "$0000", "$00D2", "-" | YahabResult (3 rows) | PASS-COM: [0, 0] BOOL | PROM TEST |
| 7 | DLL | YahabFunctions.TST_YAHAB | "$00D1", "$0000", "$00D3", "-" | YahabResult (3 rows) | PASS-COM: [0, 0] BOOL | RTC TEST |
| 8 | DLL | YahabFunctions.TST_YAHAB | "$00D1", "$0000", "$00D4", "-" | YahabResult (3 rows) | PASS-COM: [0, 0] BOOL | WATCHDOG TEST |
| 9 | DLL | YahabFunctions.TST_YAHAB | "$00D1", "$0000", "$00D5", "-" | YahabResult (3 rows) | PASS-COM: [0, 0] BOOL | GENERAL CLOCK TEST |
| 10 | DLL | YahabFunctions.TST_YAHAB | "$00D1", "$0000", "$00D6", "-" | YahabResult (3 rows) | PASS-COM: [0, 0] BOOL | PIC TEST |
| 11 | DLL | YahabFunctions.TST_YAHAB | "$00D1", "$0000", "$00D7", "-" | YahabResult (3 rows) | PASS-COM: [0, 0] BOOL | EEPROM TEST |
| 12 | DLL | GalFunctions.INIT_GAL | "CHAN-A", "YAHAB", "SLAVE" | -- | -- | |
| 13 | InfoMessage | SystemSteps | "Standard results section" | -- | -- | |

### LocalVars
(none)

### Notes
- $00D1 = self-test command. Direction="-" = no variable return (result is pass/fail)
- PASS-COM tolerance: lower=0, upper=0, BULEAN
- INIT_GAL switches back to CHAN-A at end

---

---

## Test 72 -- CPU2 Date

**TXT file:** 72.txt (internal test 15)
**Purpose:** Write/read RTC registers via TST_YAHAB ($00D5 write, $00D4 read), verify date/time values

### Step Table

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 1 | DLL | InitFunctions.idr | "A :Init", "EMPTY", "EMPTY", "EMPTY" | -- | -- | |
| 2 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$0022", "$0004", "0" | YahabResult (3 rows) | OK | WRITE |
| 3-9 | DLL | YahabFunctions.TST_YAHAB (x7) | "$00D5", addr, value, "0" | YahabResult (3 rows) | OK | WRITE: 1/100sec, HOUR, MIN, SEC, MONTH, DATE, YEAR, DAY |
| 10-17 | DLL | YahabFunctions.TST_YAHAB (x8) | "$00D4", addr, "$00FF", "0" | YahabResult (3 rows) | various HEX | READ: 1/100sec=OK, HOUR=$10, MIN=$20, SEC=$1, MONTH=$8, DATE=$2, YEAR=$40, DAY=$4 |
| 18 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$0022", "$000C", "0" | YahabResult (3 rows) | OK | WRITE enable |
| 19 | Wait | SystemSteps | 10000 ms | -- | -- | |
| 20-21 | DLL | YahabFunctions.TST_YAHAB (x2) | "$00D4", read | YahabResult (3 rows) | OK, 10+3 sec | READ: 1/100sec=OK, SEC=10+3sec |
| 22 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$0022", "$0004", "0" | YahabResult (3 rows) | OK | WRITE |
| 23-30 | DLL | YahabFunctions.TST_YAHAB (x8) | "$00D5", addr, value2, "0" | YahabResult (3 rows) | OK | WRITE second set: HOUR=$17, MIN=$3B, SEC=$37, etc. |
| 31-38 | DLL | YahabFunctions.TST_YAHAB (x8) | "$00D4", addr, "$00FF", "0" | YahabResult (3 rows) | various HEX | READ verify: HOUR=$17, MIN=$3B, SEC=$37, MONTH=$C, DATE=$1F, YEAR=$4D, DAY=$6 |
| 39 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$0022", "$000C", "0" | YahabResult (3 rows) | OK | WRITE enable |
| 40 | Wait | SystemSteps | 15000 ms | -- | -- | |
| 41-49 | DLL | YahabFunctions.TST_YAHAB (x9) | "$00D4", read various | YahabResult (3 rows) | various | READ final: 1/100=OK, SEC=10+3sec, HOUR=$0000, MIN=$0000, MONTH=$1, DATE=$1, YEAR=$4E, DAY=$0000 |
| 50 | InfoMessage | SystemSteps | "Standard results section" | -- | -- | |

### LocalVars
(none)

### Notes
- $00D5 = WRITE (RTC registers), $00D4 = READ (RTC registers)
- Direction="0" means literal 0 parameter, NOT a variable name
- Tolerance `10+3 sec`: lower=$A, upper=$D (HEX)
- Many HEX equality tolerances ($10, $20, $1, $8, $2, $40, $4, $17, $3B, $37, $C, $1F, $4D, $6, $4E, $0000)
- This is a very long test with ~49 YAHAB steps

---

---

## Test 73 -- Resolver Subroutine (Inverted Angles)

**Purpose:** Resolver test subroutine that tests inverted angle readings. Sets resolver simulator to specific angles and reads back via TST_YAHAB $00C8, expecting the complementary angle (input 30 -> expect 330, etc.). Contains a single forward-only If/Else for the 0/360 degree ambiguity at the zero-crossing point.

**Flow Control:** 1 forward-only If/Else (0/360 degree check).

**Note:** This is a subroutine (ends with `return 2`), not a standalone test. It is called from parent tests. Line numbering starts from the subroutine body (no `test` header in TXT).

### LocalVars

| Variable | Type | Init | Purpose |
|----------|------|------|---------|
| MEASURED | double | 0 | Resolver reading from TST_YAHAB |

### Step Table

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | SystemSteps | SetValue | -- | MEASURED | 0 | | | -- | | set MEASURED 0 (line 3) |
| 2 | DLL | MASHA_Wrapper | CON_VREF | RO-CHAN | REF EXTERN | 1 | | -- | | PowerSupplyFunctions |
| 3 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 4 | DLL | MASHA_Wrapper | CON_RO | RO-CHAN | YAHAB-INP | | | -- | | ResolverFunctions |
| 5 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 6 | DLL | MASHA_Wrapper | RO_SET | RO-CHAN | 11.8V | 0 | | -- | | Set resolver to 0 degrees |
| 7 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 8 | DLL | MASHA_Wrapper | TST_YAHAB | $00C8 | ADRESS | - | MEASURED | OK | | READ -> MEASURED |

#### FLOW CONTROL: Zero-or-360 Check (forward-only If/Else)

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 9 | -- | (absorbed) | comp_param | 0 | TOL +/- | 0.022 | MEASURED | OK | | Range [-0.022, 0.022]; check if near 0 |
| 10 | SystemSteps | If | -- | Step 9 passed (==1) | | | | -- | | case MEAS=PAR 4 L73-1 1: if PASS, skip 360 check |
| 11 | SystemSteps | GoTo | -- | L73-1 | | | | -- | | Jump to merge point |
| 12 | SystemSteps | EndIf | -- | | | | | -- | | |
| 13 | -- | (absorbed) | comp_param | 360 | TOL +/- | 0.022 | MEASURED | PASS | | Range [359.978, 360.022]; fallback if not near 0 |
| 14 | -- | -- | -- | | | | | -- | | [L73-1 merge] |

**Note on comp_param absorption:** Step 9 comp_param (near 0?) is used for flow control -- its PASS/FAIL drives the If condition. The actual measurement criteria are:
- If near 0 (step 9 PASS): accepted, skip 360 check
- If NOT near 0: step 13 comp_param checks if near 360 (PASS criteria)
- Both comp_param steps are absorbed into the TST_YAHAB READ at step 8. The OTM DB should have step 8's YahabResult row with VarMins=1, VarMaxs=1, BULEAN (PASS) for the first comp_param, and a second check for the 360 case.

#### Linear section: Inverted angle measurements

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 15 | DLL | MASHA_Wrapper | RO_SET | RO-CHAN | 11.8V | 30 | | -- | | Set 30 degrees |
| 16 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | |
| 17 | DLL | MASHA_Wrapper | TST_YAHAB | $00C8 | ADRESS | - | MEASURED | OK | | READ -> MEASURED |
| 18 | -- | (absorbed) | comp_param | 330 | TOL +/- | 0.022 | MEASURED | PASS | | Range [329.978, 330.022]; absorbed into step 17 YahabResult |
| 19 | DLL | MASHA_Wrapper | RO_SET | RO-CHAN | 11.8V | 90 | | -- | | Set 90 degrees |
| 20 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | |
| 21 | DLL | MASHA_Wrapper | TST_YAHAB | $00C8 | ADRESS | - | MEASURED | OK | | READ -> MEASURED |
| 22 | -- | (absorbed) | comp_param | 270 | TOL +/- | 0.022 | MEASURED | PASS | | Range [269.978, 270.022] |
| 23 | DLL | MASHA_Wrapper | RO_SET | RO-CHAN | 11.8V | 135 | | -- | | Set 135 degrees |
| 24 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | |
| 25 | DLL | MASHA_Wrapper | TST_YAHAB | $00C8 | ADRESS | - | MEASURED | OK | | READ -> MEASURED |
| 26 | -- | (absorbed) | comp_param | 225 | TOL +/- | 0.022 | MEASURED | PASS | | Range [224.978, 225.022] |
| 27 | DLL | MASHA_Wrapper | RO_SET | RO-CHAN | 11.8V | 180 | | -- | | Set 180 degrees |
| 28 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | |
| 29 | DLL | MASHA_Wrapper | TST_YAHAB | $00C8 | ADRESS | - | MEASURED | OK | | READ -> MEASURED |
| 30 | -- | (absorbed) | comp_param | 180 | TOL +/- | 0.022 | MEASURED | PASS | | Range [179.978, 180.022] |
| 31 | DLL | MASHA_Wrapper | RO_SET | RO-CHAN | 11.8V | 240 | | -- | | Set 240 degrees |
| 32 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | |
| 33 | DLL | MASHA_Wrapper | TST_YAHAB | $00C8 | ADRESS | - | MEASURED | OK | | READ -> MEASURED |
| 34 | -- | (absorbed) | comp_param | 120 | TOL +/- | 0.022 | MEASURED | PASS | | Range [119.978, 120.022] |
| 35 | DLL | MASHA_Wrapper | RO_SET | RO-CHAN | 11.8V | 315 | | -- | | Set 315 degrees |
| 36 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | |
| 37 | DLL | MASHA_Wrapper | TST_YAHAB | $00C8 | ADRESS | - | MEASURED | OK | | READ -> MEASURED |
| 38 | -- | (absorbed) | comp_param | 45 | TOL +/- | 0.022 | MEASURED | PASS | | Range [44.978, 45.022] |
| 39 | DLL | MASHA_Wrapper | DISCON_RO | RO-CHAN | YAHAB-INP | | | -- | | ResolverFunctions |

**TST_YAHAB Output Rows:** All TST_YAHAB steps produce 3 rows. Step 8 and 17, 21, 25, 29, 33, 37 are READ mode ($00C8 = read resolver). comp_param absorbed into YahabResult: VarMins=1, VarMaxs=1, BULEAN (PASS).

**comp_param Absorption Summary:**
- Step 9: comp_param(0, +/-0.022) = [-0.022, 0.022] -- absorbed into step 8 (flow control check)
- Step 13: comp_param(360, +/-0.022) = [359.978, 360.022] -- absorbed into step 8 (fallback)
- Step 18: comp_param(330, +/-0.022) = [329.978, 330.022] -- absorbed into step 17
- Step 22: comp_param(270, +/-0.022) = [269.978, 270.022] -- absorbed into step 21
- Step 26: comp_param(225, +/-0.022) = [224.978, 225.022] -- absorbed into step 25
- Step 30: comp_param(180, +/-0.022) = [179.978, 180.022] -- absorbed into step 29
- Step 34: comp_param(120, +/-0.022) = [119.978, 120.022] -- absorbed into step 33
- Step 38: comp_param(45, +/-0.022) = [44.978, 45.022] -- absorbed into step 37

**Angle Mapping (Input -> Expected):**
| Input | Expected | Range |
|-------|----------|-------|
| 0 | 0 or 360 | [-0.022, 0.022] or [359.978, 360.022] |
| 30 | 330 | [329.978, 330.022] |
| 90 | 270 | [269.978, 270.022] |
| 135 | 225 | [224.978, 225.022] |
| 180 | 180 | [179.978, 180.022] |
| 240 | 120 | [119.978, 120.022] |
| 315 | 45 | [44.978, 45.022] |

**Notes:**
- This is a SUBROUTINE called from parent tests -- ends with `return 2`, not `test_end`
- $00C8 = read resolver via YAHAB CPU2 card
- ADRESS is a literal string parameter (the actual address is context-dependent, set by parent test)
- Tolerance +/-0.022 degrees = 0.022 * (1/360) of full rotation, very tight
- 7 angle points tested (0, 30, 90, 135, 180, 240, 315)

---

---

## Test 75 — Gyro Discrete
## Purpose
Tests YAHAB gyro register $1190 — writes patterns, reads back with mask $0009 (bits 0+3), verifies watchdog timer (11s timeout), and tests RESET circuit.

## Steps: 23 | LocalVars: none | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 1 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| | | **— Phase 1: Write $000D, verify bits 0+3 —** | | | |
| 2 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$000D", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 3 | Wait | SystemSteps.Wait | 200ms | — | |
| 4 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$0009", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$9, VarMaxs=$9, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— Phase 2: Write $0000, expect bits stay 0 —** | | | |
| 5 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 6 | Wait | SystemSteps.Wait | 200ms | — | |
| 7 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$0009", direction="-" | | READ (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$0000, VarMaxs=$0000, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— Phase 3: Watchdog timer (11s timeout) —** | | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0000", direction="-" | | WRITE zero |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 9 | Wait | SystemSteps.Wait | 11000ms | — | 11s watchdog timeout |
| 10 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$0009", direction="-" | | READ — bit 0 auto-set |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$1, VarMaxs=$1, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— RESET Circuit —** | | | |
| 11 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="$0100", direction="-" | | WRITE RESET pulse |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 12 | Wait | SystemSteps.Wait | 1000ms | — | |
| 13 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="0", direction="-" | | WRITE RESET release |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 14 | Wait | SystemSteps.Wait | 25000ms | — | 25s wait for reset |
| 15 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$000D", direction="-" | | WRITE post-reset |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 16 | Wait | SystemSteps.Wait | 200ms | — | |
| 17 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$0009", direction="-" | | READ — verify restored |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarMins=$9, VarMaxs=$9, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— Cleanup —** | | | |
| 18 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="Exit", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 19 | idr | SystemFunctions.idr | arg1="Exit", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 20 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 21 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 22 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **6 MASK absorptions**: all $0009, placed directly in TST_YAHAB value param.
- **Watchdog test** (step 9): after writing $0000, wait 11s — bit 0 should auto-set to $1.
- **RESET circuit**: same pattern as test 65.
- **3 phases**: set bits → clear bits → wait for watchdog → RESET → verify restored.

---

## Test 78 — Gyro Elevation BIT
## Purpose
Tests the gyro elevation BIT (Built-In Test) logic via YAHAB register reads/writes on port $1190. Contains a conditional branch: if BITO register reads $0002, takes alternate path. Both paths test digital relay switching and BITO verification, then merge.

## Steps: 48 | LocalVars: MASK | Flow Control: If/Else (case MEAS=PAR 4 / UNCOND)

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **--- Init ---** | | | |
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | --- | Init |
| 1 | screen 50 | *(skip — NO STOP)* | | | |
| | | **--- BIT Test ---** | | | |
| 2 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0001", direction="-" | | WRITE: BIT trigger |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 3 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 4 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0000", direction="-" | | WRITE: clear BIT |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 5 | delay | SystemSteps.Wait | seconds=2 | --- | 2s |
| 6 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 7 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| | | **--- Flow Control: If BITO == $0002 GoTo L200-1 ---** | | | |
| 8 | *(case MEAS=PAR 4)* | If (Pos 6 Row 3 == $0002) | GoTo L200-1 (Pos 34) | | Branch on BITO |
| | | **--- Normal BIT Path (BITO != $0002) ---** | | | |
| 9 | *(CMD_3210031 — skip)* | | | | |
| 10 | *(CMD_3210035 — skip)* | | | | |
| 11 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="1", bitCount="1" | --- | Short pins J3-90, J3-80 |
| 12 | CON | MatrixFunctions.CON | pins="J3-90;80" | --- | |
| 13 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0001", direction="-" | | WRITE: trigger |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 14 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 15 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$2", VarMaxs="$2", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 16 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 17 | DISCON | MatrixFunctions.DISCON | pins="J3-90;80" | --- | Voltage > 0.75V RMS at pin J3-90 |
| 18 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K1(CARD)", value="1", bitCount="1" | --- | |
| 19 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="0", bitCount="1" | --- | |
| 20 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K3(CARD)", value="0", bitCount="1" | --- | |
| 21 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 22 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0000", direction="-" | | WRITE: clear |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 23 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$0000", VarMaxs="$0000", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 24 | delay | SystemSteps.Wait | seconds=10 | --- | 10s |
| 25 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$2", VarMaxs="$2", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 26 | *(case UNCOND)* | GoTo L200-2 (Pos 47) | | | Skip alternate path |
| | | **--- Alternate BIT Path (L200-1) ---** | | | |
| 27 | *(label L200-1)* | | | | |
| 28 | *(CMD_3210036 — skip)* | | | | |
| 29 | *(CMD_3210037 — skip)* | | | | |
| 30 | *(CMD_3210038 — skip)* | | | | |
| 31 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0001", direction="-" | | WRITE: trigger |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 32 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 33 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$2", VarMaxs="$2", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 34 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 35 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0000", direction="-" | | WRITE: clear |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 36 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$2", VarMaxs="$2", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 37 | delay | SystemSteps.Wait | seconds=11 | --- | 11s |
| 38 | *(CMD_3210321 — skip)* | | | | |
| 39 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="1", bitCount="1" | --- | |
| 40 | CON | MatrixFunctions.CON | pins="J3-90;80" | --- | |
| 41 | *(CMD_3210322 — skip)* | | | | |
| 42 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$0000", VarMaxs="$0000", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 43 | *(CMD_3210039 — skip)* | | | | |
| 44 | *(CMD_3210040 — skip)* | | | | |
| 45 | DISCON | MatrixFunctions.DISCON | pins="J3-90;80" | --- | |
| 46 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K1(CARD)", value="1", bitCount="1" | --- | |
| 47 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="0", bitCount="1" | --- | |
| 48 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K3(CARD)", value="0", bitCount="1" | --- | |
| 49 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 50 | *(CMD_3210041 — skip)* | | | | |
| 51 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$2", VarMaxs="$2", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 52 | *(CMD_3210034 — skip)* | | | | |
| | | **--- Merge (L200-2) ---** | | | |
| 53 | *(label L200-2)* | | | | |
| 54 | *(CMD_3210042 — skip)* | | | | |
| 55 | call | InfoMessage | text="Standard results display" | --- | Results |

## Notes
- **MASK absorption**: `set MASK $000A` appears at lines 13, 25, 36, 40, 51. In test 78, MASK is set to the SAME value ($000A) every time and each set is followed by one TST_YAHAB read. Per calculate.md rule 5, since the value never changes, **absorb all** -- place "$000A" directly in TST_YAHAB value field. No LocalVar needed.
- **Flow control**: case MEAS=PAR 4 at line 16 checks if the BITO read (Pos 6 Row 3 value) equals $0002. If yes, jumps to L200-1 (alternate path). Normal path ends with case UNCOND to L200-2 (merge). This is an If/Else pattern.
- **CMD_* steps**: All CMD_321xxxx are unresolvable artifacts from binary conversion -- skip entirely.
- All TST_YAHAB reads on port $1190 use mask $000A. Expected results: $2 (BIT active), $0000 (BIT cleared).

---

## Test 79 — Gyro Azimuth BIT
## Purpose
Tests the gyro azimuth BIT (Built-In Test) via YAHAB register reads/writes on port $1190, with servo MUX and GAIN configuration. Identical structure to test 78 but for the azimuth axis: servo setup, BIT trigger, BITO register verification with positive and negative gain values.

## Steps: 30 | LocalVars: none | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **--- Init ---** | | | |
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | --- | Init |
| 1 | screen 50 | *(skip — NO STOP)* | | | |
| | | **--- BIT Test (AZ) ---** | | | |
| 2 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="1", bitCount="1" | --- | Short pins J3-97, J3-80, J3-90 |
| 3 | CON | MatrixFunctions.CON | pins="J3-90;80" | --- | |
| 4 | DISCON | MatrixFunctions.DISCON | pins="J3-97" | --- | (SR stripped) |
| 5 | CON | MatrixFunctions.CON | pins="J3-97;80" | --- | |
| 6 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXB-3 INP", mux2="MUXA-5 OUT", mux3="EMPTY", mux4="EMPTY" | --- | |
| 7 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="0" | --- | |
| 8 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A2", value="0.1V" | --- | |
| | | **--- BIT Trigger +0.1V ---** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0001", direction="-" | | WRITE: BIT trigger |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 10 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 11 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$2", VarMaxs="$2", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 12 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 13 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0004", direction="-" | | WRITE: BIT mode 4 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 14 | delay | SystemSteps.Wait | seconds=10 | --- | 10s |
| 15 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$2", VarMaxs="$2", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| | | **--- BIT Trigger -0.1V ---** | | | |
| 16 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A2", value="-0.1V" | --- | |
| 17 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0001", direction="-" | | WRITE: BIT trigger |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 18 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 19 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$2", VarMaxs="$2", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| 20 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 21 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0004", direction="-" | | WRITE: BIT mode 4 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 22 | delay | SystemSteps.Wait | seconds=10 | --- | 10s |
| 23 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1190", value="$000A", direction="-" | | READ BITO |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$2", VarMaxs="$2", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | Record=1, CompactReport=1, VarVisible=1 | | |
| | | **--- Cleanup ---** | | | |
| 24 | call | InfoMessage | text="Standard results display" | --- | Results |

## Notes
- **MASK absorption**: All `set MASK $000A` (lines 22, 27, 29, 36, 41, 43) absorbed directly into TST_YAHAB value="$000A". Same value throughout, no LocalVar needed.
- No flow control in this test (no case/label).
- DISCON at line 12 strips `(SR` suffix from pin name: `A-J3/97(SR` becomes `J3-97`.
- Servo config: MUXB-3 INP / MUXA-5 OUT, D2A0=0, D2A2 alternates +0.1V / -0.1V.

---

## Test 80 — Gyro Azimuth Transducer
## Purpose
Comprehensive servo loop test for the azimuth gyro transducer. Initializes servo MUX/GAIN, calibrates D2A-2, closes control loop, runs spectrum analysis (BODE_GAL), then performs a series of servo gain/voltage measurements with analog output sweeps and YAHAB A/D readback, comparing measured vs offset values.

## Steps: 93 | LocalVars: OFFSET1, OFFSET1-1, OFFSET3, OFFSET4, OFFSET5, RG-RESULT, RESULT-END, MEASURED | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **--- Init ---** | | | |
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | --- | Init |
| 1 | screen 50 | *(skip — NO STOP)* | | | |
| 2 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="AUTO-DMM" | --- | |
| 3 | INIT_SLOOP | SystemFunctions.INIT_SLOOP | | --- | |
| | | **--- Servo Setup & Calibration ---** | | | |
| 4 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="1", bitCount="1" | --- | Short pins J3-80, J3-97 |
| 5 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K3(CARD)", value="0", bitCount="1" | --- | |
| 6 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 7 | CON | MatrixFunctions.CON | pins="J3-97;80" | --- | |
| 8 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A2", value="0" | --- | |
| 9 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A1", value="0" | --- | |
| 10 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="0" | --- | |
| | | **--- D2A-2 Precise Zero ---** | | | |
| 11 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-68", pin2="J4-28" | --- | D2A-2 precise zero |
| 12 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 13 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXC-7 INP", mux2="MUXB-3 INP", mux3="MUXA-5 OUT", mux4="EMPTY" | --- | |
| 14 | SERVO_CAL | ServoFunctions.SERVO_CAL | channel="D2A-2", target="0", timeout="10", tolerance="1" | --- | |
| 15 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-68", pin2="J4-28" | --- | |
| | | **--- Close Control Loop ---** | | | |
| 16 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXZ-2 INP", mux2="MUXW-2 INP", mux3="EMPTY", mux4="EMPTY" | --- | Close loop J3-56 & J3-68 |
| 17 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXC-2 INP", mux2="MUXD-1 INP", mux3="MUXB-4 INP", mux4="EMPTY" | --- | |
| 18 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="1" | --- | |
| | | **--- Spectrum Analysis ---** | | | |
| 19 | CON_MAT | MatrixFunctions.CON_MAT | device="SPEC-CH1", pin1="J3-68", pin2="J4-28" | --- | |
| 20 | CON_MAT | MatrixFunctions.CON_MAT | device="SPEC-CH2", pin1="J3-56", pin2="J4-28" | --- | |
| 21 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 22 | SPEC_INIT | GalFunctions.SPEC_INIT | param1="SPEC1.INI", param2="30" | --- | |
| 23 | delay | SystemSteps.Wait | seconds=50 | --- | 50s |
| 24 | BODE_GAL | GalFunctions.BODE_GAL | param1="SPEC3.DAT", param2="30" | VarMins=1, VarMaxs=1, unit=BULEAN | PASS |
| 25 | delay | SystemSteps.Wait | seconds=1 | --- | 1s |
| 26 | SPEC_INIT | GalFunctions.SPEC_INIT | param1="SPEC2.INI", param2="30" | --- | |
| 27 | delay | SystemSteps.Wait | seconds=15 | --- | 15s |
| 28 | BODE_GAL | GalFunctions.BODE_GAL | param1="SPEC4.DAT", param2="30" | VarMins=1, VarMaxs=1, unit=BULEAN | PASS |
| 29 | delay | SystemSteps.Wait | seconds=1 | --- | 1s |
| 30 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="SPEC-CH1", pin1="J3-68", pin2="J4-28" | --- | |
| 31 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="SPEC-CH2", pin1="J3-56", pin2="J4-28" | --- | |
| 32 | SPEC_INIT | GalFunctions.SPEC_INIT | param1="SPEC6.INI", param2="30" | --- | Reset spec |
| 33 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="SPEC-CH1", pin1="J3-68", pin2="J4-28" | --- | |
| 34 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="SPEC-CH2", pin1="J9-29", pin2="J4-28" | --- | |
| | | **--- Analog Output Init ---** | | | |
| 35 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXD-2 INP", mux2="EMPTY", mux3="EMPTY", mux4="EMPTY" | --- | |
| 36 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0" | --- | |
| 37 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXU-2 INP", mux2="EMPTY", mux3="EMPTY", mux4="EMPTY" | --- | |
| 38 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXU_2", voltage="0" | --- | |
| | | **--- Zero Voltages & YAHAB Init ---** | | | |
| 39 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | --- | Zero voltages |
| 40 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="0V" | --- | |
| 41 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-28", voltage="0V" | --- | |
| 42 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="0", direction="-" | | WRITE: AZ OFFSET channel |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 43 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="0", direction="-" | | WRITE: AZ DIG HND channel |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 44 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE: Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 45 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| | | **--- Offset Measurement: AZ POS ERR OUT ---** | | | |
| 46 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | AZ POS ERR OUT |
| 47 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 48 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="OFFSET1" | DisplayName="AZ POS ERR OUT", VarMins=-0.1, VarMaxs=0.1, unit=VOLT, VarComparisonTypes=1, Record=1, CompactReport=1, RetVal -> OFFSET1 (LocalVar); DisplayName="AZ POS ERR OUT", Record=1, CompactReport=1, MinPhrase="NA"| 0V+/-100mV |
| 49 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| | | **--- set OFFSET1-1 = OFFSET1 ---** | | | |
| 50 | Math.SetValue | TestExecutive.Math.SetValue | value=LocalVar(OFFSET1) | result -> LocalVar(OFFSET1-1) | Copy offset |
| | | **--- Offset Measurement: J3-56 ---** | | | |
| 51 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 52 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-56", pin2="J4-28" | --- | |
| 53 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 54 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="OFFSET1" | RetVal -> OFFSET1 (LocalVar)| |
| 55 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-56", pin2="J4-28" | --- | |
| | | **--- Offset Measurement: J7-55 ---** | | | |
| 56 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 57 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-55", pin2="J4-28" | --- | |
| 58 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 59 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="OFFSET3" | RetVal -> OFFSET3 (LocalVar)| |
| 60 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-55", pin2="J4-28" | --- | |
| | | **--- Offset Measurement: J9-29 ---** | | | |
| 61 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 62 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J9-29", pin2="J4-28" | --- | |
| 63 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 64 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="OFFSET4" | RetVal -> OFFSET4 (LocalVar)| |
| 65 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J9-29", pin2="J4-28" | --- | |
| | | **--- A/D Offset Read ---** | | | |
| 66 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4039", value="-", direction="OFFSET5" | | READ A/D S20 -> OFFSET5 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET5, Record=1, CompactReport=1 | | |
| | | **--- Servo +0.1V Sweep ---** | | | |
| 67 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0.1" | --- | |
| 68 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 69 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-56", pin2="J4-28" | --- | |
| 70 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 71 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="RG-RESULT" | RetVal -> RG-RESULT (LocalVar)| |
| 72 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-56", pin2="J4-28" | --- | |
| 73 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET1 |
| 74 | *(comp_param absorbed)* | | | On Pos 73 output: VarMins=-1.9, VarMaxs=-1.5, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: -1.7 +/- 0.2 |
| 75 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 76 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J9-29", pin2="J4-28" | --- | |
| 77 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 78 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="RG-RESULT" | RetVal -> RG-RESULT (LocalVar)| |
| 79 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J9-29", pin2="J4-28" | --- | |
| 80 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET4) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET4 |
| 81 | *(comp_param absorbed)* | | | On Pos 80 output: VarMins=-1.12, VarMaxs=-0.62, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: -0.87 +/- 0.25 |
| 82 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4039", value="-", direction="RG-RESULT" | | READ A/D S20 -> RG-RESULT |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=RG-RESULT, Record=1, CompactReport=1 | | |
| 83 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET5) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET5 |
| 84 | *(comp_param absorbed)* | | | On Pos 83 output: VarMins=-0.6, VarMaxs=-0.3, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: -0.45 +/- 0.15 |
| | | **--- Servo +0.1V: J7-40 & J7-55 ---** | | | |
| 85 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 86 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 87 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="RG-RESULT" | RetVal -> RG-RESULT (LocalVar)| |
| 88 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 89 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET1-1) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET1-1 |
| 90 | *(comp_param absorbed)* | | | On Pos 89 output: VarMins=-0.6, VarMaxs=-0.3, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: -0.45 +/- 0.15 |
| 91 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 92 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-55", pin2="J4-28" | --- | |
| 93 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 94 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="RG-RESULT" | RetVal -> RG-RESULT (LocalVar)| |
| 95 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-55", pin2="J4-28" | --- | |
| 96 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET3) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET3 |
| 97 | *(comp_param absorbed)* | | | On Pos 96 output: VarMins=-1.12, VarMaxs=-0.62, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: -0.87 +/- 0.25 |
| | | **--- Servo -0.1V Sweep ---** | | | |
| 98 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="-0.1" | --- | |
| 99 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 100 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-56", pin2="J4-28" | --- | |
| 101 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 102 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="RG-RESULT" | RetVal -> RG-RESULT (LocalVar)| |
| 103 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-56", pin2="J4-28" | --- | |
| 104 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET1 |
| 105 | *(comp_param absorbed)* | | | On Pos 104 output: VarMins=1.5, VarMaxs=1.9, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: 1.7 +/- 0.2 |
| 106 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 107 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J9-29", pin2="J4-28" | --- | |
| 108 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 109 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="RG-RESULT" | RetVal -> RG-RESULT (LocalVar)| |
| 110 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J9-29", pin2="J4-28" | --- | |
| 111 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET4) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET4 |
| 112 | *(comp_param absorbed)* | | | On Pos 111 output: VarMins=0.62, VarMaxs=1.12, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: 0.87 +/- 0.25 |
| 113 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4039", value="-", direction="RG-RESULT" | | READ A/D S20 -> RG-RESULT |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=RG-RESULT, Record=1, CompactReport=1 | | |
| 114 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET5) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET5 |
| 115 | *(comp_param absorbed)* | | | On Pos 114 output: VarMins=0.3, VarMaxs=0.6, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: 0.45 +/- 0.15 |
| | | **--- Servo -0.1V: J7-40 & J7-55 ---** | | | |
| 116 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 117 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 118 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="RG-RESULT" | RetVal -> RG-RESULT (LocalVar)| |
| 119 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 120 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET1-1) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET1-1 |
| 121 | *(comp_param absorbed)* | | | On Pos 120 output: VarMins=0.3, VarMaxs=0.6, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: 0.45 +/- 0.15 |
| 122 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 123 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-55", pin2="J4-28" | --- | |
| 124 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 125 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="RG-RESULT" | RetVal -> RG-RESULT (LocalVar)| |
| 126 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-55", pin2="J4-28" | --- | |
| 127 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(RG-RESULT), value2=LocalVar(OFFSET3) | result -> LocalVar(RESULT-END) | RESULT-END = RG-RESULT - OFFSET3 |
| 128 | *(comp_param absorbed)* | | | On Pos 127 output: VarMins=0.62, VarMaxs=1.12, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: 0.87 +/- 0.25 |
| | | **--- Additional Tests ---** | | | |
| 129 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXD-1 INP", mux2="EMPTY", mux3="EMPTY", mux4="EMPTY" | --- | |
| 130 | INIT_SLOOP | SystemFunctions.INIT_SLOOP | | --- | Additional tests |
| 131 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="1", bitCount="1" | --- | |
| 132 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K3(CARD)", value="0", bitCount="1" | --- | |
| 133 | DCON_AO_AC | AnalogOutputFunctions.DCON_AO_AC | | --- | |
| 134 | DISCON | MatrixFunctions.DISCON | pins="J3-97" | --- | (SR stripped) |
| 135 | CON | MatrixFunctions.CON | pins="J3-97;80" | --- | |
| 136 | CON | MatrixFunctions.CON | pins="J3-90;80" | --- | |
| 137 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A2", value="0" | --- | |
| 138 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A1", value="0" | --- | |
| 139 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="1" | --- | |
| | | **--- Azimuth Servo Loop Test ---** | | | |
| 140 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXD-2 INP", mux2="MUXB-4 INP", mux3="MUXA-5 OUT", mux4="EMPTY" | --- | AZIMUT |
| 141 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="1" | --- | |
| 142 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 143 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0010", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 144 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4068", value="-", direction="MEASURED" | | READ A/D S7 -> MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarMins=3.0, VarMaxs=4.0, VarComparisonTypes=1, Record=1, CompactReport=1 | | |
| 145 | *(comp_param absorbed into Pos 144 Row 3)* | | | comp_param: 3.5 +/- 0.5V | |
| 146 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0030", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 147 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4068", value="-", direction="MEASURED" | | READ A/D S7 -> MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarMins=-1.5, VarMaxs=-0.5, VarComparisonTypes=1, Record=1, CompactReport=1 | | |
| 148 | *(comp_param absorbed into Pos 147 Row 3)* | | | comp_param: -1 +/- 0.5V | |
| 149 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0050", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 150 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4068", value="-", direction="MEASURED" | | READ A/D S7 -> MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarMins=-0.5, VarMaxs=0.5, VarComparisonTypes=1, Record=1, CompactReport=1 | | |
| 151 | *(comp_param absorbed into Pos 150 Row 3)* | | | comp_param: 0 +/- 0.5V | |
| 152 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$0070", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 153 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4068", value="-", direction="MEASURED" | | READ A/D S7 -> MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarMins=-0.5, VarMaxs=0.5, VarComparisonTypes=1, Record=1, CompactReport=1 | | |
| 154 | *(comp_param absorbed into Pos 153 Row 3)* | | | comp_param: 0 +/- 0.5V | |
| 155 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 156 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$00B0", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 157 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 158 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4068", value="-", direction="MEASURED" | | READ A/D S7 -> MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarMins=4.0, VarMaxs=5.0, VarComparisonTypes=1, Record=1, CompactReport=1 | | |
| 159 | *(comp_param absorbed into Pos 158 Row 3)* | | | comp_param: 4.5V +/- 0.5V | |
| | | **--- Reverse Servo -1V ---** | | | |
| 160 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="-1" | --- | |
| 161 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 162 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1190", value="$00B0", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 163 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 164 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4068", value="-", direction="MEASURED" | | READ A/D S7 -> MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarMins=-5.0, VarMaxs=-4.0, VarComparisonTypes=1, Record=1, CompactReport=1 | | |
| 165 | *(comp_param absorbed into Pos 164 Row 3)* | | | comp_param: -4.5V +/- 0.5V | |
| | | **--- Cleanup ---** | | | |
| 166 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K1(CARD)", value="0", bitCount="1" | --- | |
| 167 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="0", bitCount="1" | --- | |
| 168 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K3(CARD)", value="0", bitCount="1" | --- | |
| 169 | DISCON | MatrixFunctions.DISCON | pins="J3-90;80" | --- | |
| 170 | DISCON | MatrixFunctions.DISCON | pins="J3-97;80" | --- | |
| 171 | call | InfoMessage | text="Standard results display" | --- | Results |

## Notes
- **BODE_GAL** returns boolean PASS/FAIL. Criteria: VarMins=1, VarMaxs=1, unit=BULEAN.
- **store_mes** is DMM_READ absorbed into a variable store. Output linked to LocalVar. First store_mes (OFFSET1 at Pos 48) has tolerance 0V+/-100mV from TXT; subsequent store_mes steps store without criteria.
- **set OFFSET1-1 = OFFSET1** (line 76): This copies OFFSET1 into OFFSET1-1. Requires Math.SetValue with input=LocalVar(OFFSET1) and output->LocalVar(OFFSET1-1).
- **comp_param absorption**: Each comp_param is absorbed into the preceding Math.Sub output row. The Math.Sub result (RESULT-END) gets VarMins/VarMaxs criteria.
- **SPEC_INIT/BODE_GAL**: Class is GalFunctions (not SpecFunctions).
- **DCON_AO_AC**: Class is AnalogOutputFunctions. Takes no parameters.
- Pin cleaning: A-J3/97(SR -> J3-97, A-J4/28GND -> J4-28.

---

## Test 82 — Gyro Elevation Speed
## Purpose
Tests the gyro elevation servo loop response. Initializes servo MUX/GAIN, calibrates D2A-2, closes control loop, initializes YAHAB EL channels, measures baseline offset, then sweeps servo input at +0.1/+0.2/+0.3/-0.1/-0.2/-0.3V and compares DMM readings (minus offset) against tolerances using `tst` checks.

## Steps: 52 | LocalVars: OFFSET1, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **--- Init ---** | | | |
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | --- | Init |
| 1 | screen 50 | *(skip — NO STOP)* | | | |
| 2 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | --- | |
| 3 | INIT_SLOOP | SystemFunctions.INIT_SLOOP | | --- | Gyro EL init |
| | | **--- Servo Setup & Calibration ---** | | | |
| 4 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="1", bitCount="1" | --- | Short pins J3-80, J3-90 |
| 5 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K3(CARD)", value="0", bitCount="1" | --- | |
| 6 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 7 | CON | MatrixFunctions.CON | pins="J3-90;80" | --- | |
| 8 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A2", value="0" | --- | |
| 9 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A1", value="0" | --- | |
| 10 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="0" | --- | |
| | | **--- D2A-2 Precise Zero ---** | | | |
| 11 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-79", pin2="J4-28" | --- | D2A-2 precise zero |
| 12 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 13 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXC-7 INP", mux2="MUXB-3 INP", mux3="MUXA-4 OUT", mux4="MUXV-1 INP" | --- | |
| 14 | SERVO_CAL | ServoFunctions.SERVO_CAL | channel="D2A-2", target="0", timeout="10", tolerance="1" | --- | |
| 15 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-79", pin2="J4-28" | --- | |
| | | **--- Close Control Loop ---** | | | |
| 16 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXZ-2 INP", mux2="MUXN-3 OUT", mux3="MUXN-4 OUT", mux4="EMPTY" | --- | Close loop J3-98 & J3-79 |
| 17 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXC-4 INP", mux2="MUXD-1 INP", mux3="MUXB-4 INP", mux4="EMPTY" | --- | |
| 18 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="-1" | --- | |
| 19 | DISCON | MatrixFunctions.DISCON | pins="J3-90;80" | --- | |
| 20 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXD-2 INP", mux2="EMPTY", mux3="EMPTY", mux4="EMPTY" | --- | |
| 21 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0" | --- | |
| | | **--- EL Init (YAHAB) ---** | | | |
| 22 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$8000", direction="-" | | WRITE: EL init |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 23 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="0V" | --- | |
| 24 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-26", voltage="0V" | --- | |
| 25 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$13FBF", value="0V", direction="-" | | WRITE: EL code 41 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 26 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="0", direction="-" | | WRITE: EL code 11 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 27 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE: Write to EL |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **--- Baseline Offset Measurement ---** | | | |
| 28 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 29 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 30 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="OFFSET1" | RetVal -> OFFSET1 (LocalVar)| |
| 31 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| | | **--- Servo +0.1V ---** | | | |
| 32 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0.1" | --- | |
| 33 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 34 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 35 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 36 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 37 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 38 | Math.GetValue | TestExecutive.Math.GetValue | value=LocalVar(RESULT-END) | VarMins=0.4, VarMaxs=0.6, unit=VOLT, VarComparisonTypes=1, Record=1, CompactReport=1 | tst: 0.5+/-0.1V |
| | | **--- Servo +0.2V ---** | | | |
| 39 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0.2" | --- | |
| 40 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 41 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 42 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 43 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 44 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 45 | Math.GetValue | TestExecutive.Math.GetValue | value=LocalVar(RESULT-END) | VarMins=0.8, VarMaxs=1.2, unit=VOLT, VarComparisonTypes=1, Record=1, CompactReport=1 | tst: 1+/-0.2V |
| | | **--- Servo +0.3V ---** | | | |
| 46 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0.3" | --- | |
| 47 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 48 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 49 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 50 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 51 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 52 | Math.GetValue | TestExecutive.Math.GetValue | value=LocalVar(RESULT-END) | VarMins=1.2, VarMaxs=1.8, unit=VOLT, VarComparisonTypes=1, Record=1, CompactReport=1 | tst: 1.5+/-0.3V |
| | | **--- Servo -0.1V ---** | | | |
| 53 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="-0.1" | --- | |
| 54 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 55 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 56 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 57 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 58 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 59 | Math.GetValue | TestExecutive.Math.GetValue | value=LocalVar(RESULT-END) | VarMins=-0.6, VarMaxs=-0.4, unit=VOLT, VarComparisonTypes=1, Record=1, CompactReport=1 | tst: -0.5+/-0.1V |
| | | **--- Servo -0.2V ---** | | | |
| 60 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="-0.2" | --- | |
| 61 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 62 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 63 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 64 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 65 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 66 | Math.GetValue | TestExecutive.Math.GetValue | value=LocalVar(RESULT-END) | VarMins=-1.2, VarMaxs=-0.8, unit=VOLT, VarComparisonTypes=1, Record=1, CompactReport=1 | tst: -1+/-0.2V |
| | | **--- Servo -0.3V ---** | | | |
| 67 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="-0.3" | --- | |
| 68 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 69 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 70 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 71 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28" | --- | |
| 72 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 73 | Math.GetValue | TestExecutive.Math.GetValue | value=LocalVar(RESULT-END) | VarMins=-1.8, VarMaxs=-1.2, unit=VOLT, VarComparisonTypes=1, Record=1, CompactReport=1 | tst: -1.5+/-0.3V |
| | | **--- Cleanup ---** | | | |
| 74 | INIT_SLOOP | SystemFunctions.INIT_SLOOP | | --- | |
| 75 | call | InfoMessage | text="Standard results display" | --- | Results |

## Notes
- **tst absorption**: Each `tst RESULT-END TOLERANCE` becomes Math.GetValue reading the LocalVar and applying VarMins/VarMaxs from tolerance_mapping.json. The `tst` line does NOT create a separate step -- it is the GetValue step itself.
- **Tolerance lookups**: 0.5+/-0.1V -> [0.4, 0.6], 1+/-0.2V -> [0.8, 1.2], 1.5+/-0.3V -> [1.2, 1.8], -0.5+/-0.1V -> [-0.6, -0.4], -1+/-0.2V -> [-1.2, -0.8], -1.5+/-0.3V -> [-1.8, -1.2]. All units VOLT.
- **Repeating pattern**: 6 identical measurement blocks (CON_AO_DC -> CON_MAT -> delay -> store_mes -> DISCON_MAT -> Math.Sub -> Math.GetValue) at different servo voltages.
- SERVO_MUX at Pos 13 has 4 parameters (MUXV-1 INP is the 4th).
- Pin J3-79 (not J3-68 as in test 80) used for D2A-2 calibration.

---

## Test 83 — Gyro Azimuth Input
## Purpose
Tests the azimuth gyro servo loop response. Same structure as test 82 but for the AZ axis. Initializes servo, calibrates D2A-2, closes control loop, initializes YAHAB AZ channels, measures baseline offset at J7-40, then sweeps servo input at +0.1/+0.2/+0.3/-0.1/-0.2/-0.3V and compares DMM readings (minus offset) against tolerances.

## Steps: 48 | LocalVars: OFFSET1, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **--- Init ---** | | | |
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | --- | Init |
| 1 | screen 50 | *(skip — NO STOP)* | | | |
| 2 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | --- | |
| 3 | INIT_SLOOP | SystemFunctions.INIT_SLOOP | | --- | |
| | | **--- Servo Setup & Calibration ---** | | | |
| 4 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K2(CARD)", value="1", bitCount="1" | --- | Short pins J3-80, J3-97 |
| 5 | WR_DIGITAL | DigitalFunctions.WR_DIGITAL | pin="K3(CARD)", value="0", bitCount="1" | --- | |
| 6 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 7 | CON | MatrixFunctions.CON | pins="J3-97;80" | --- | |
| 8 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A2", value="0" | --- | |
| 9 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A1", value="0" | --- | |
| 10 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="0" | --- | |
| | | **--- D2A-2 Precise Zero ---** | | | |
| 11 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-68", pin2="J4-28" | --- | D2A-2 precise zero |
| 12 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| 13 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXC-7 INP", mux2="MUXB-3 INP", mux3="MUXA-5 OUT", mux4="EMPTY" | --- | |
| 14 | SERVO_CAL | ServoFunctions.SERVO_CAL | channel="D2A-2", target="0", timeout="10", tolerance="1" | --- | |
| 15 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-68", pin2="J4-28" | --- | |
| | | **--- Close Control Loop ---** | | | |
| 16 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXZ-2 INP", mux2="MUXW-2 INP", mux3="EMPTY", mux4="EMPTY" | --- | Close loop J3-56 & J3-68 |
| 17 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXC-2 INP", mux2="MUXD-1 INP", mux3="MUXB-4 INP", mux4="EMPTY" | --- | |
| 18 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="1" | --- | |
| | | **--- AZ Init ---** | | | |
| 19 | DISCON | MatrixFunctions.DISCON | pins="J3-97;80" | --- | |
| 20 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXD-2 INP", mux2="EMPTY", mux3="EMPTY", mux4="EMPTY" | --- | |
| 21 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0" | --- | |
| 22 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="0V" | --- | AZ init |
| 23 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-28", voltage="0V" | --- | |
| 24 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="0", direction="-" | | WRITE: AZ OFFSET channel |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 25 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="0", direction="-" | | WRITE: AZ DIG HND channel |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 26 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE: Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 27 | delay | SystemSteps.Wait | seconds=0.2 | --- | 200ms |
| | | **--- Baseline Offset Measurement: AZ POS ERR OUT ---** | | | |
| 28 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | AZ POS ERR OUT |
| 29 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 30 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="OFFSET1" | DisplayName="AZ POS ERR OUT", VarMins=-0.1, VarMaxs=0.1, unit=VOLT, VarComparisonTypes=1, Record=1, CompactReport=1, RetVal -> OFFSET1 (LocalVar); DisplayName="AZ POS ERR OUT", Record=1, CompactReport=1, MinPhrase="NA"| 0V+/-100mV |
| 31 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| | | **--- Servo +0.1V ---** | | | |
| 32 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0.1" | --- | |
| 33 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 34 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 35 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 36 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 37 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 38 | *(comp_param absorbed)* | | | On Pos 37 output: VarMins=-0.6, VarMaxs=-0.4, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: -0.5 +/- 0.1 |
| | | **--- Servo +0.2V ---** | | | |
| 39 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0.2" | --- | |
| 40 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 41 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 42 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 43 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 44 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 45 | *(comp_param absorbed)* | | | On Pos 44 output: VarMins=-1.2, VarMaxs=-0.8, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: -1 +/- 0.2 |
| | | **--- Servo +0.3V ---** | | | |
| 46 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="0.3" | --- | |
| 47 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 48 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 49 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 50 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 51 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 52 | *(comp_param absorbed)* | | | On Pos 51 output: VarMins=-1.7, VarMaxs=-1.3, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: -1.5 +/- 0.2 |
| | | **--- Servo -0.1V ---** | | | |
| 53 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="-0.1" | --- | |
| 54 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 55 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 56 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 57 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 58 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 59 | *(comp_param absorbed)* | | | On Pos 58 output: VarMins=0.4, VarMaxs=0.6, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: 0.5 +/- 0.1 |
| | | **--- Servo -0.2V ---** | | | |
| 60 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="-0.2" | --- | |
| 61 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 62 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 63 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 64 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 65 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 66 | *(comp_param absorbed)* | | | On Pos 65 output: VarMins=0.8, VarMaxs=1.2, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: 1 +/- 0.2 |
| | | **--- Servo -0.3V ---** | | | |
| 67 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="SPI1/SERVO", voltage="-0.3" | --- | |
| 68 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 69 | delay | SystemSteps.Wait | seconds=0.5 | --- | 500ms |
| 70 | store_mes | MeasurementFunctions.store_mes | device="dmm-1", channel="1", index="0", variableName="MEASURED" | RetVal -> MEASURED (LocalVar)| |
| 71 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28" | --- | |
| 72 | Math.Sub | TestExecutive.Math.Sub | value1=LocalVar(MEASURED), value2=LocalVar(OFFSET1) | result -> LocalVar(RESULT-END) | RESULT-END = MEASURED - OFFSET1 |
| 73 | *(comp_param absorbed)* | | | On Pos 72 output: VarMins=1.3, VarMaxs=1.7, VarComparisonTypes=1, unit=VOLT, Record=1, CompactReport=1 | comp_param: 1.5 +/- 0.2 |
| | | **--- Cleanup ---** | | | |
| 74 | INIT_SLOOP | SystemFunctions.INIT_SLOOP | | --- | |
| 75 | call | InfoMessage | text="Standard results display" | --- | Results |

## Notes
- **Test 83 vs 82**: Nearly identical structure. Test 82 (EL) measures at J7-11, test 83 (AZ) measures at J7-40. Test 82 uses `tst` (Math.GetValue), test 83 uses `comp_param` (absorbed into Math.Sub output). Both check 6 servo voltage sweep points.
- **comp_param absorption**: Each comp_param is absorbed into the preceding Math.Sub output. The center value and tolerance from TXT determine VarMins/VarMaxs on the Sub result.
- **comp_param criteria calculations** (center +/- tolerance):
  - -0.5 +/- 0.1 -> [-0.6, -0.4]
  - -1 +/- 0.2 -> [-1.2, -0.8]
  - -1.5 +/- 0.2 -> [-1.7, -1.3]
  - 0.5 +/- 0.1 -> [0.4, 0.6]
  - 1 +/- 0.2 -> [0.8, 1.2]
  - 1.5 +/- 0.2 -> [1.3, 1.7]
- **First store_mes** (Pos 30) has tolerance 0V+/-100mV from TXT result column: VarMins=-0.1, VarMaxs=0.1, unit=VOLT.
- AZ axis uses port $1192 (vs $1194 for EL in test 82), YAHAB addresses $33FBF/$2FCFE (same as test 80).

---

## Test 84 — Elevation Outputs (EL_DIG_HND)
## Purpose
Tests the EL (Elevation) digital hand input by zeroing input voltages on J9/26, J9/25, J3/96, J7/13, configuring SERVO_MUX and YAHAB D/A, then measuring response at J7/11 across voltage sweeps (+9V, +6V, +3V, -3V, -6V, -9V) with offset compensation via calculate minus + comp_param.

## Steps: 63 | LocalVars: OFFSET1, RG-RESULT, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 1 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| 2 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="AUTO-DMM" | — | |
| | | **— Zero input voltages —** | | | |
| 3 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXT_2", voltage="0V" | — | J7/13 |
| 4 | SERVO_MUX | ServoFunctions.SERVO_MUX | channel="MUXT-2 INP", value="EMPTY" | — | |
| 5 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$8000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1, StatusReport=0 | | |
| | | ↳ Row 3: Value (Double) | hidden: Record=0, CompactReport=0 (write) | | |
| 6 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="0V" | — | |
| 7 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-26", voltage="0V" | — | |
| | | **— Write to A/D (code 41) —** | | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$13FBF", value="0V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write to A/D (code 11) —** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="0", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write to EL —** | | | |
| 10 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 11 | Wait | SystemSteps.Wait | 2000ms | — | 2 sec |
| | | **— Measure OFFSET1 —** | | | |
| 12 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 13 | Wait | SystemSteps.Wait | 500ms | — | |
| 14 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> OFFSET1 (LocalVar); DisplayName="EL_DIG_HND", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0+-0.1V |
| 15 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| | | **— +9V cycle —** | | | |
| 16 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE (Write to EL) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 17 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="9V", direction="-" | | WRITE (D/A code 11) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 18 | Wait | SystemSteps.Wait | 200ms | — | |
| 19 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 20 | Wait | SystemSteps.Wait | 200ms | — | |
| 21 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+9V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 22 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 23 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 24 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-5.1, VarMaxs=-4.8, unit=VOLT, Record=1, CompactReport=1 | comp_param -4.95 +/-0.15 |
| | | **— +9V verify: Write to EL $4000 —** | | | |
| 25 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$4000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 26 | Wait | SystemSteps.Wait | 200ms | — | |
| 27 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 28 | Wait | SystemSteps.Wait | 200ms | — | |
| 29 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+9V verify", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 30 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 31 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 32 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-0.55, VarMaxs=-0.45, unit=VOLT, Record=1, CompactReport=1 | comp_param -0.5 +/-0.05 |
| | | **— +6V cycle: Write to EL $0000 —** | | | |
| 33 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 34 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="6V", direction="-" | | WRITE (D/A code 11, +6V) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 35 | Wait | SystemSteps.Wait | 200ms | — | |
| 36 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 37 | Wait | SystemSteps.Wait | 200ms | — | |
| 38 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+6V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 39 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 40 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 41 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-3.45, VarMaxs=-3.15, unit=VOLT, Record=1, CompactReport=1 | comp_param -3.3 +/-0.15 |
| | | **— +6V verify: Write to EL $4000 —** | | | |
| 42 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$4000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 43 | Wait | SystemSteps.Wait | 200ms | — | |
| 44 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 45 | Wait | SystemSteps.Wait | 200ms | — | |
| 46 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+6V verify", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 47 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 48 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 49 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-0.39, VarMaxs=-0.29, unit=VOLT, Record=1, CompactReport=1 | comp_param -0.34 +/-0.05 |
| | | **— +3V cycle: Write to EL $0000 —** | | | |
| 50 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 51 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="3V", direction="-" | | WRITE (D/A code 11, +3V) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 52 | Wait | SystemSteps.Wait | 200ms | — | |
| 53 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 54 | Wait | SystemSteps.Wait | 200ms | — | |
| 55 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+3V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 56 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 57 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 58 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-1.8, VarMaxs=-1.5, unit=VOLT, Record=1, CompactReport=1 | comp_param -1.65 +/-0.15 |
| | | **— +3V verify: Write to EL $4000 —** | | | |
| 59 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$4000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 60 | Wait | SystemSteps.Wait | 200ms | — | |
| 61 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 62 | Wait | SystemSteps.Wait | 200ms | — | |
| 63 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+3V verify", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 64 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 65 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 66 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-0.22, VarMaxs=-0.12, unit=VOLT, Record=1, CompactReport=1 | comp_param -0.17 +/-0.05 |
| | | **— -3V cycle: Write to EL $0000 —** | | | |
| 67 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 68 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="-3V", direction="-" | | WRITE (D/A code 11, -3V) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 69 | Wait | SystemSteps.Wait | 200ms | — | |
| 70 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 71 | Wait | SystemSteps.Wait | 200ms | — | |
| 72 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-3V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 73 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 74 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 75 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=1.5, VarMaxs=1.8, unit=VOLT, Record=1, CompactReport=1 | comp_param 1.65 +/-0.15 |
| | | **— -3V verify: Write to EL $4000 —** | | | |
| 76 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$4000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 77 | Wait | SystemSteps.Wait | 200ms | — | |
| 78 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 79 | Wait | SystemSteps.Wait | 200ms | — | |
| 80 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-3V verify", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 81 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 82 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 83 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=0.12, VarMaxs=0.22, unit=VOLT, Record=1, CompactReport=1 | comp_param 0.17 +/-0.05 |
| | | **— -6V cycle: Write to EL $0000 —** | | | |
| 84 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 85 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="-6V", direction="-" | | WRITE (D/A code 11, -6V) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 86 | Wait | SystemSteps.Wait | 200ms | — | |
| 87 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 88 | Wait | SystemSteps.Wait | 200ms | — | |
| 89 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-6V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 90 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 91 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 92 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=3.15, VarMaxs=3.45, unit=VOLT, Record=1, CompactReport=1 | comp_param 3.3 +/-0.15 |
| | | **— -6V verify: Write to EL $4000 —** | | | |
| 93 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$4000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 94 | Wait | SystemSteps.Wait | 200ms | — | |
| 95 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 96 | Wait | SystemSteps.Wait | 200ms | — | |
| 97 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-6V verify", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 98 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 99 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 100 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=0.29, VarMaxs=0.39, unit=VOLT, Record=1, CompactReport=1 | comp_param 0.34 +/-0.05 |
| | | **— -9V cycle: Write to EL $0000 —** | | | |
| 101 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 102 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="-9V", direction="-" | | WRITE (D/A code 11, -9V) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 103 | Wait | SystemSteps.Wait | 200ms | — | |
| 104 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 105 | Wait | SystemSteps.Wait | 200ms | — | |
| 106 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-9V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 107 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 108 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 109 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=4.8, VarMaxs=5.1, unit=VOLT, Record=1, CompactReport=1 | comp_param 4.95 +/-0.15 |
| | | **— -9V verify: Write to EL $4000 —** | | | |
| 110 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$4000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 111 | Wait | SystemSteps.Wait | 200ms | — | |
| 112 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 113 | Wait | SystemSteps.Wait | 200ms | — | |
| 114 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-9V verify", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 115 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 116 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 117 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=0.45, VarMaxs=0.55, unit=VOLT, Record=1, CompactReport=1 | comp_param 0.5 +/-0.05 |
| | | **— Final: Write to EL $0000 —** | | | |
| 118 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 119 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **6 voltage sweep pairs**: +9V, +6V, +3V, -3V, -6V, -9V. Each pair has a main measurement then a verify with EL=$4000.
- **store_mes absorbed**: DMM_READ stores to RG-RESULT via LocalVar. OFFSET1 measured once at start.
- **comp_param absorbed**: criteria on Math.GetValue output, NOT separate step.
- **Math.Sub operand order**: value1=RG-RESULT (measurement), value2=OFFSET1 (offset). Result = RG-RESULT - OFFSET1.
- **screen 50 NO STOP**: skipped (status display).
- **Pin cleaning**: A-J7/11->J7-11, A-J4/28GND->J4-28GND, A-J9/25 stays as-is (CON_AO_DC channel param).
- **SERVO_MUX**: 4 TXT params but C# takes 2. channel="MUXT-2 INP", value="EMPTY" (params 2-4 all EMPTY).

---

## Test 85 — Elevation Drift Reset (EL_OFFSET)
## Purpose
Tests the EL (Elevation) offset by zeroing inputs, configuring SERVO_MUX and YAHAB D/A, then measuring drift at 0V, +10V, -10V with offset compensation. Verifies offset stays within +/-0.002V tolerance.

## Steps: 26 | LocalVars: OFFSET1, RG-RESULT, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 1 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| 2 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="AUTO-DMM" | — | |
| | | **— Zero input voltages —** | | | |
| 3 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXT_2", voltage="0V" | — | J7/13 |
| 4 | SERVO_MUX | ServoFunctions.SERVO_MUX | channel="MUXT-2 INP", value="EMPTY" | — | |
| 5 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$8000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1, StatusReport=0 | | |
| | | ↳ Row 3: Value (Double) | hidden: Record=0, CompactReport=0 (write) | | |
| 6 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="0V" | — | |
| 7 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-26", voltage="0V" | — | |
| | | **— Write to A/D (code 41) —** | | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$13FBF", value="0V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write to A/D (code 11) —** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="0", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write to EL —** | | | |
| 10 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 11 | Wait | SystemSteps.Wait | 2000ms | — | 2 sec |
| | | **— Measure OFFSET1 —** | | | |
| 12 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 13 | Wait | SystemSteps.Wait | 500ms | — | |
| 14 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> OFFSET1 (LocalVar); DisplayName="EL_OFFSET", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0+-0.1V |
| 15 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| | | **— 0V drift check (A/D code 41) —** | | | |
| 16 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$13FBF", value="0V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 17 | Wait | SystemSteps.Wait | 200ms | — | |
| 18 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 19 | Wait | SystemSteps.Wait | 200ms | — | |
| 20 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="0V drift", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 21 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 22 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 23 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-0.002, VarMaxs=0.002, unit=VOLT, Record=1, CompactReport=1 | comp_param 0 +/-0.002 |
| | | **— +10V drift check —** | | | |
| 24 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$13FBF", value="10V", direction="-" | | WRITE (A/D code 41, +10V) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 25 | Wait | SystemSteps.Wait | 200ms | — | |
| 26 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 27 | Wait | SystemSteps.Wait | 200ms | — | |
| 28 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+10V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 29 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 30 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 31 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-0.024, VarMaxs=-0.02, unit=VOLT, Record=1, CompactReport=1 | comp_param -0.022 +/-0.002 |
| | | **— -10V drift check —** | | | |
| 32 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$13FBF", value="-10V", direction="-" | | WRITE (A/D code 41, -10V) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 33 | Wait | SystemSteps.Wait | 200ms | — | |
| 34 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 35 | Wait | SystemSteps.Wait | 200ms | — | |
| 36 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-10V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 37 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 38 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 39 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=0.02, VarMaxs=0.024, unit=VOLT, Record=1, CompactReport=1 | comp_param 0.022 +/-0.002 |
| 40 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **3 drift checks**: 0V, +10V, -10V. All use A/D code 41 ($13FBF), not code 11.
- **Very tight tolerances**: +/-0.002V (2mV).
- **Same init sequence as test 84**: Zero inputs, SERVO_MUX, YAHAB writes.
 RetVal -> RG-RESULT (LocalVar); DisplayName="", Record=1, CompactReport=1, MinPhrase="NA" 
- **screen 50 NO STOP**: skipped.

---

## Test 86 — Elevation Counter Offset (COUNT_ROT_EL)
## Purpose
Tests the elevation rotation counter by writing to A/D codes 6 ($3FCFE, $1F3FB), measuring offset at J5/58, then sweeping voltages (-9V, +9V, -6V, +6V, -3V, +3V) with offset compensation.

## Steps: 37 | LocalVars: OFFSET1, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 1 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| | | **— Write to EL (S6 check) —** | | | |
| 2 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1, StatusReport=0 | | |
| | | ↳ Row 3: Value (Double) | hidden: Record=0, CompactReport=0 (write) | | |
| | | **— Write to A/D (code 6) —** | | | |
| 3 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="0V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 4 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="0V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Measure OFFSET1 —** | | | |
| 5 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 6 | Wait | SystemSteps.Wait | 200ms | — | |
| 7 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> OFFSET1 (LocalVar); DisplayName="COUNT_ROT_EL", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV |
| 8 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| | | **— -9V cycle —** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="-9V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 10 | Wait | SystemSteps.Wait | 200ms | — | |
| 11 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 12 | Wait | SystemSteps.Wait | 200ms | — | |
| 13 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="-9V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 14 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 15 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 16 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=8.75, VarMaxs=9.25, unit=VOLT, Record=1, CompactReport=1 | comp_param 9V +/-0.25 |
| 17 | Wait | SystemSteps.Wait | 200ms | — | |
| | | **— +9V cycle —** | | | |
| 18 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="9V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 19 | Wait | SystemSteps.Wait | 200ms | — | |
| 20 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 21 | Wait | SystemSteps.Wait | 200ms | — | |
| 22 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="+9V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 23 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 24 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 25 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-9.25, VarMaxs=-8.75, unit=VOLT, Record=1, CompactReport=1 | comp_param -9V +/-0.25 |
| 26 | Wait | SystemSteps.Wait | 200ms | — | |
| | | **— -6V cycle —** | | | |
| 27 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="-6V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 28 | Wait | SystemSteps.Wait | 200ms | — | |
| 29 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 30 | Wait | SystemSteps.Wait | 200ms | — | |
| 31 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="-6V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 32 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 33 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 34 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=5.8, VarMaxs=6.2, unit=VOLT, Record=1, CompactReport=1 | comp_param 6V +/-0.2 |
| 35 | Wait | SystemSteps.Wait | 200ms | — | |
| | | **— +6V cycle —** | | | |
| 36 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="6V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 37 | Wait | SystemSteps.Wait | 200ms | — | |
| 38 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 39 | Wait | SystemSteps.Wait | 200ms | — | |
| 40 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="+6V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 41 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 42 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 43 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-6.2, VarMaxs=-5.8, unit=VOLT, Record=1, CompactReport=1 | comp_param -6V +/-0.2 |
| 44 | Wait | SystemSteps.Wait | 200ms | — | |
| | | **— -3V cycle —** | | | |
| 45 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="-3V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 46 | Wait | SystemSteps.Wait | 200ms | — | |
| 47 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 48 | Wait | SystemSteps.Wait | 200ms | — | |
| 49 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="-3V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 50 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 51 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 52 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=2.9, VarMaxs=3.1, unit=VOLT, Record=1, CompactReport=1 | comp_param 3V +/-0.1 |
| 53 | Wait | SystemSteps.Wait | 200ms | — | |
| | | **— +3V cycle —** | | | |
| 54 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="3V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 55 | Wait | SystemSteps.Wait | 200ms | — | |
| 56 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 57 | Wait | SystemSteps.Wait | 200ms | — | |
| 58 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="+3V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 59 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 60 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 61 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-3.1, VarMaxs=-2.9, unit=VOLT, Record=1, CompactReport=1 | comp_param -3V +/-0.1 |
| | | **— Reset to 0V —** | | | |
| 62 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="0V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 63 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **6 voltage sweeps**: -9V, +9V, -6V, +6V, -3V, +3V. No verify steps (unlike test 84).
- **Uses A/D code 6**: addresses $3FCFE and $1F3FB (different from test 84's code 11/$2CFEF).
- **DMM_READ tolerances on store_mes steps**: TXT shows `0V+-100mV` on store_mes lines. These go on the DMM_READ output as tolerance criteria: [-0.1, 0.1] VOLT.
- **Variable MEASURED** (not RG-RESULT): TXT param4 of store_mes = "MEASURED" for the sweep steps; "OFFSET1" for the baseline.
- **Pin cleaning**: A-J5/58->J5-58, A-J4/28GND->J4-28GND.
- **comp_param "9V"**: the "V" suffix is part of the literal numeric value: center=9, tol=0.25 -> [8.75, 9.25].

---

## Test 87 — Elevation Force Response Speed (COM_VEL_IN)
## Purpose
Tests COM_VEL_IN using two analog output channels (J9/25 and J9/26). First section: drive J9/25 with +9V/-9V/-5V/+5V, measure at J5/58 with offset compensation. Second section: drive J9/26 with +9V/-9V/-5V/+5V similarly. Then tests J5/48 path with various voltages via AO_SET and CON_AO_DC with a second offset measurement.

## Steps: 70 | LocalVars: OFFSET1, RG-RESULT, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 1 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| | | **— Zero J9/25, J9/26, disconnect J5/48 —** | | | |
| 2 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="0V" | — | |
| 3 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-26", voltage="0V" | — | |
| 4 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J5-48" | — | |
| | | **— Write to A/D (code 9) —** | | | |
| 5 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value="0", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1, StatusReport=0 | | |
| | | ↳ Row 3: Value (Double) | hidden: Record=0, CompactReport=0 (write) | | |
| | | **— Write to A/D (code 6) —** | | | |
| 6 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="0", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write to EL $1000 —** | | | |
| 7 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$1000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Section 1: J9/25 — Measure OFFSET1 at 0V —** | | | |
| 8 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="0V" | — | |
| 9 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 10 | Wait | SystemSteps.Wait | 500ms | — | |
| 11 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> OFFSET1 (LocalVar); DisplayName="0V J9/25", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0+-0.1V |
| 12 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| | | **— J9/25: +9V —** | | | |
| 13 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="9V" | — | |
| 14 | Wait | SystemSteps.Wait | 200ms | — | |
| 15 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 16 | Wait | SystemSteps.Wait | 200ms | — | |
| 17 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+9V J9/25", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 18 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 19 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 20 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=8.75, VarMaxs=9.25, unit=VOLT, Record=1, CompactReport=1 | comp_param 9 +/-0.25 |
| | | **— J9/25: -9V —** | | | |
| 21 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-25", voltage="-9V" | — | |
| 22 | Wait | SystemSteps.Wait | 200ms | — | |
| 23 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 24 | Wait | SystemSteps.Wait | 200ms | — | |
| 25 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-9V J9/25", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 26 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 27 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 28 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-9.25, VarMaxs=-8.75, unit=VOLT, Record=1, CompactReport=1 | comp_param -9 +/-0.25 |
| | | **— J9/25: -5V —** | | | |
| 29 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-25", voltage="-5V" | — | |
| 30 | Wait | SystemSteps.Wait | 200ms | — | |
| 31 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 32 | Wait | SystemSteps.Wait | 200ms | — | |
| 33 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-5V J9/25", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 34 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 35 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 36 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-5.14, VarMaxs=-4.86, unit=VOLT, Record=1, CompactReport=1 | comp_param -5 +/-0.14 |
| | | **— J9/25: +5V —** | | | |
| 37 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-25", voltage="5V" | — | |
| 38 | Wait | SystemSteps.Wait | 200ms | — | |
| 39 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 40 | Wait | SystemSteps.Wait | 200ms | — | |
| 41 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+5V J9/25", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 42 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 43 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 44 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=4.86, VarMaxs=5.14, unit=VOLT, Record=1, CompactReport=1 | comp_param 5 +/-0.14 |
| | | **— Section 2: J9/26 — reset J9/25 to 0V —** | | | |
| 45 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="0V" | — | |
| | | **— J9/26: +9V —** | | | |
| 46 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-26", voltage="9V" | — | |
| 47 | Wait | SystemSteps.Wait | 200ms | — | |
| 48 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 49 | Wait | SystemSteps.Wait | 200ms | — | |
| 50 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+9V J9/26", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 51 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 52 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 53 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-9.25, VarMaxs=-8.75, unit=VOLT, Record=1, CompactReport=1 | comp_param -9 +/-0.25 |
| | | **— J9/26: -9V —** | | | |
| 54 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-26", voltage="-9V" | — | |
| 55 | Wait | SystemSteps.Wait | 200ms | — | |
| 56 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 57 | Wait | SystemSteps.Wait | 200ms | — | |
| 58 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-9V J9/26", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 59 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 60 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 61 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=8.75, VarMaxs=9.25, unit=VOLT, Record=1, CompactReport=1 | comp_param 9 +/-0.25 |
| | | **— J9/26: -5V —** | | | |
| 62 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-26", voltage="-5V" | — | |
| 63 | Wait | SystemSteps.Wait | 200ms | — | |
| 64 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 65 | Wait | SystemSteps.Wait | 200ms | — | |
| 66 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-5V J9/26", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 67 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 68 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 69 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=4.86, VarMaxs=5.14, unit=VOLT, Record=1, CompactReport=1 | comp_param 5 +/-0.14 |
| | | **— J9/26: +5V —** | | | |
| 70 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-26", voltage="5V" | — | |
| 71 | Wait | SystemSteps.Wait | 200ms | — | |
| 72 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 73 | Wait | SystemSteps.Wait | 200ms | — | |
| 74 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+5V J9/26", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 75 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 76 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 77 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-5.14, VarMaxs=-4.86, unit=VOLT, Record=1, CompactReport=1 | comp_param -5 +/-0.14 |
| | | **— Disconnect J9/25, J9/26. Write to EL $0000. —** | | | |
| 78 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J9-25" | — | |
| 79 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J9-26" | — | |
| 80 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Section 3: J5/48 — new OFFSET1 —** | | | |
| 81 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J5-48", voltage="0V" | — | |
| 82 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 83 | Wait | SystemSteps.Wait | 500ms | — | |
| 84 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> OFFSET1 (LocalVar); DisplayName="J5/48 0V offset", Record=1, CompactReport=1, MinPhrase="NA" | tolerance OK (always pass) |
| 85 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| | | **— J5/48: -5V —** | | | |
| 86 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J5-48", voltage="-5V" | — | |
| 87 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 88 | Wait | SystemSteps.Wait | 400ms | — | |
| 89 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="J5/48 -5V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 90 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 91 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 92 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-9.19, VarMaxs=-8.99, unit=VOLT, Record=1, CompactReport=1 | comp_param -9.09 +/-0.1 |
| | | **— J5/48: +5V —** | | | |
| 93 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J5-48", voltage="5V" | — | |
| 94 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 95 | Wait | SystemSteps.Wait | 400ms | — | |
| 96 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="J5/48 +5V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 97 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 98 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 99 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=8.99, VarMaxs=9.19, unit=VOLT, Record=1, CompactReport=1 | comp_param 9.09 +/-0.1 |
| | | **— J5/48: +2.5 —** | | | |
| 100 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J5-48", voltage="2.5" | — | |
| 101 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 102 | Wait | SystemSteps.Wait | 400ms | — | |
| 103 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="J5/48 +2.5V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 104 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 105 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 106 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=4.49, VarMaxs=4.59, unit=VOLT, Record=1, CompactReport=1 | comp_param 4.54 +/-0.05 |
| | | **— J5/48: -2.5 —** | | | |
| 107 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J5-48", voltage="-2.5" | — | |
| 108 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 109 | Wait | SystemSteps.Wait | 400ms | — | |
| 110 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="J5/48 -2.5V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 111 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 112 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 113 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-4.59, VarMaxs=-4.49, unit=VOLT, Record=1, CompactReport=1 | comp_param -4.54 +/-0.05 |
| | | **— Write to EL $1000, Section 4: J5/48 path B —** | | | |
| 114 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$1000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— J5/48 path B: new OFFSET1 —** | | | |
| 115 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J5-48", voltage="0V" | — | |
| 116 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 117 | Wait | SystemSteps.Wait | 500ms | — | |
| 118 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> OFFSET1 (LocalVar); DisplayName="J5/48 path B 0V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 119 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| | | **— J5/48 path B: -2.5V —** | | | |
| 120 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J5-48", voltage="-2.5" | — | |
| 121 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 122 | Wait | SystemSteps.Wait | 400ms | — | |
| 123 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> MEASURED (LocalVar); DisplayName="J5/48 B -2.5V", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV, store_mes absorbed |
| 124 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J4-28GND" | — | |
| 125 | Math.Sub | SystemSteps.Math.Sub | value1=MEASURED, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 126 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-6.9, VarMaxs=-6.7, unit=VOLT, Record=1, CompactReport=1 | comp_param -6.8 +/-0.1 |
| | | **— Disconnect all AO channels —** | | | |
| 127 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J9-25" | — | |
| 128 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J9-26" | — | |
| 129 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J5-48" | — | |
| 130 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **3 sections**: J9/25 sweep (4 voltages), J9/26 sweep (4 voltages), J5/48 path (4+1 voltages in two sub-paths).
- **AO_SET vs CON_AO_DC**: Initial connect uses CON_AO_DC; subsequent voltage changes on same channel use AO_SET. Last J5/48 -2.5V step (line 150) uses CON_AO_DC (re-connect at new voltage), while line 168 path B uses CON_AO_DC again.
- **DMM_READ line 119 (TXT line 119)**: tolerance "OK" = always pass [-99999999, 999999999] INT. No store_mes before it but store_mes after (line 120). The DMM_READ at line 119 gets OK tolerance; the store_mes at line 120 stores to OFFSET1.
- **DMM_READ line 154 (TXT)**: also "OK" tolerance, followed by store_mes to MEASURED.
- **store_mes absorbed**: store_mes target variable becomes DMM_READ LocalVar link.
- **OFFSET1 measured twice**: once for sections 1+2 (J9/25, J9/26), once for section 3 (J5/48 paths).
- **Pin cleaning**: A-J5/58->J5-58, A-J5/48 stays as-is (AO channel param).
- **comp_param "9V"**: numeric value 9, tolerance 0.25 -> [8.75, 9.25].

---

## Test 88 — Elevation Stabilization Response Speed (COM_VEL_IN)
## Purpose
Tests COM_VEL_IN stabilization path. Same init sequence as test 84 (zero inputs, SERVO_MUX, D/A setup). Drives J9/25 at various voltages (+/-9V, +/-5V), measures at J7/11, then verifies zero return via Write to EL $0000.

## Steps: 34 | LocalVars: OFFSET1, RG-RESULT, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| 0 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 1 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| 2 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="AUTO-DMM" | — | |
| | | **— Zero input voltages —** | | | |
| 3 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXT_2", voltage="0V" | — | J7/13 |
| 4 | SERVO_MUX | ServoFunctions.SERVO_MUX | channel="MUXT-2 INP", value="EMPTY" | — | |
| 5 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$8000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1, StatusReport=0 | | |
| | | ↳ Row 3: Value (Double) | hidden: Record=0, CompactReport=0 (write) | | |
| 6 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="0V" | — | |
| 7 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-26", voltage="0V" | — | |
| | | **— Write to A/D (code 41) —** | | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$13FBF", value="0V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write to A/D (code 11) —** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="0", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write to EL $0000 —** | | | |
| 10 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 11 | Wait | SystemSteps.Wait | 2000ms | — | 2 sec |
| | | **— Measure OFFSET1 —** | | | |
| 12 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 13 | Wait | SystemSteps.Wait | 500ms | — | |
| 14 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> OFFSET1 (LocalVar); DisplayName="COM_VEL_IN", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0+-0.1V |
| 15 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| | | **— Write to EL $8000, drive J9/25 -9V —** | | | |
| 16 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$8000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 17 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-26", voltage="0V" | — | |
| 18 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="-9V" | — | |
| 19 | Wait | SystemSteps.Wait | 200ms | — | |
| 20 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 21 | Wait | SystemSteps.Wait | 200ms | — | |
| 22 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-9V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 23 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 24 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 25 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-5.2, VarMaxs=-4.7, unit=VOLT, Record=1, CompactReport=1 | comp_param -4.95 +/-0.25 |
| | | **— J9/25: +9V —** | | | |
| 26 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-25", voltage="9V" | — | |
| 27 | Wait | SystemSteps.Wait | 200ms | — | |
| 28 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 29 | Wait | SystemSteps.Wait | 200ms | — | |
| 30 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+9V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 31 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 32 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 33 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=4.7, VarMaxs=5.2, unit=VOLT, Record=1, CompactReport=1 | comp_param 4.95 +/-0.25 |
| | | **— J9/25: +5V —** | | | |
| 34 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-25", voltage="5V" | — | |
| 35 | Wait | SystemSteps.Wait | 200ms | — | |
| 36 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 37 | Wait | SystemSteps.Wait | 200ms | — | |
| 38 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="+5V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 39 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 40 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 41 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=2.6, VarMaxs=2.9, unit=VOLT, Record=1, CompactReport=1 | comp_param 2.75 +/-0.15 |
| | | **— J9/25: -5V —** | | | |
| 42 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-25", voltage="-5V" | — | |
| 43 | Wait | SystemSteps.Wait | 200ms | — | |
| 44 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 45 | Wait | SystemSteps.Wait | 200ms | — | |
| 46 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal -> RG-RESULT (LocalVar); DisplayName="-5V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 47 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 48 | Math.Sub | SystemSteps.Math.Sub | value1=RG-RESULT, value2=OFFSET1 | result->RESULT-END | calculate minus |
| 49 | Math.GetValue | SystemSteps.Math.GetValue | value=RESULT-END | VarMins=-2.9, VarMaxs=-2.6, unit=VOLT, Record=1, CompactReport=1 | comp_param -2.75 +/-0.15 |
| | | **— Write to EL $0000, verify zero return —** | | | |
| 50 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 51 | Wait | SystemSteps.Wait | 200ms | — | |
| 52 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 53 | Wait | SystemSteps.Wait | 200ms | — | |
| 54 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal: [-0.1<=X<=0.1] VOLT, DisplayName="zero return", Record=1, CompactReport=1, MinPhrase="NA" | tolerance 0V+-100mV |
| 55 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | — | |
| 56 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **Same init as test 84**: zero inputs, SERVO_MUX, D/A codes 41+11, Write to EL.
- **4 voltage sweeps**: -9V, +9V, +5V, -5V (J9/25 via CON_AO_DC then AO_SET).
- **Verify zero return**: after sweeps, Write to EL $0000, measure at J7/11, expect 0V+-100mV.
- **Final DMM_READ (line 81)**: has tolerance "0V+-100mV" directly, not via comp_param.
- **AO_SET vs CON_AO_DC**: first drive uses CON_AO_DC (connects channel), subsequent uses AO_SET (changes voltage on already-connected channel).
 RetVal -> RG-RESULT (LocalVar); DisplayName="", Record=1, CompactReport=1, MinPhrase="NA" 
- **screen 50 NO STOP**: skipped.

---

## Test 89 -- Gyro Mirror Loop 2 (Speed Loop Bode + TACHO)
## Purpose
Tests servo speed loop for mirror elevation (section 5.3.19). Configures SERVO_GAIN, SERVO_MUX, SERVO_CAL for loop calibration. Runs BODE_GAL frequency response via spectrum analyzer. Then checks TACHO_OUT D/A path at +/-0.5V with A/D readback, offset subtraction, and comp_param verification.

## Steps: 56 | LocalVars: OFFSET1, OFFSET2, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **-- Init --** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | -- | |
| 2 | screen 50 | (skipped) | NO STOP | -- | Status display |
| 3 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | -- | |
| 4 | INIT_SLOOP | SystemFunctions.INIT_SLOOP | | -- | |
| | | **-- Servo Gain Zero --** | | | |
| 5 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A2", value="0" | -- | |
| 6 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A1", value="0" | -- | |
| 7 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="0" | -- | |
| | | **-- C_AMP Setup --** | | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1196", value="$0047", direction="-" | | WRITE to C_AMP |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden: Record=0, CompactReport=0 (write) | | |
| 9 | CON | MatrixFunctions.CON | pin="J3-02-03" | -- | Connect LOAD to C_AMP |
| | | **-- Servo Calibration --** | | | |
| 10 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-28GND" | -- | |
| 11 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXC-7 INP", mux2="MUXB-3 INP", mux3="MUXA-1 OUT", mux4="MUXS-1 INP" | -- | |
| 12 | SERVO_CAL | ServoFunctions.SERVO_CAL | channel="D2A-2", param1="0", param2="10" | -- | 3-param (CHK has 4, C# has 3; 4th "1" dropped) |
| 13 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-28GND" | -- | |
| | | **-- Open Loop MUX --** | | | |
| 14 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXC-8 INP", mux2="MUXD-1 INP", mux3="MUXB-4 INP", mux4="EMPTY" | -- | |
| 15 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXA-1 OUT", mux2="MUXS-1 INP", mux3="EMPTY", mux4="EMPTY" | -- | Loop opened |
| 16 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="0" | -- | |
| | | **-- Spectrum Analyzer: BODE Test --** | | | |
| 17 | CON_MAT | MatrixFunctions.CON_MAT | device="SPEC-CH1", pin1="J3-44", pin2="J4-28GND" | -- | |
| 18 | CON_MAT | MatrixFunctions.CON_MAT | device="SPEC-CH2", pin1="J2-47", pin2="J4-28GND" | -- | |
| 19 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0020", direction="-" | | WRITE to EL (U15 only) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 20 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 21 | SPEC_INIT | GalFunctions.SPEC_INIT | file="SPEC11.INI", timeout="30" | -- | |
| 22 | Wait | SystemSteps.Wait | 45 s | -- | |
| 23 | BODE_GAL | GalFunctions.BODE_GAL | file="SPEC13.DAT", timeout="30" | [1<=X<=1] BULEAN | PASS |
| 24 | Wait | SystemSteps.Wait | 1 s | -- | |
| 25 | SPEC_INIT | GalFunctions.SPEC_INIT | file="SPEC12.INI", timeout="30" | -- | |
| 26 | Wait | SystemSteps.Wait | 15 s | -- | |
| 27 | BODE_GAL | GalFunctions.BODE_GAL | file="SPEC14.DAT", timeout="30" | [1<=X<=1] BULEAN | PASS |
| 28 | Wait | SystemSteps.Wait | 1 s | -- | |
| | | **-- Disconnect Spectrum --** | | | |
| 29 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="SPEC-CH1", pin1="J3-44", pin2="J4-28GND" | -- | |
| 30 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="SPEC-CH2", pin1="J2-47", pin2="J4-28GND" | -- | |
| | | **-- Cleanup C_AMP --** | | | |
| 31 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1196", value="$0000", direction="-" | | WRITE C_AMP off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 32 | DISCON | MatrixFunctions.DISCON | pin="J3-02-03" | -- | Disconnect LOAD |
| | | **-- TACHO_OUT Tests --** | | | |
| 33 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXS-2 INP", mux2="EMPTY", mux3="EMPTY", mux4="EMPTY" | -- | |
| 34 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXS_2", voltage="0V" | -- | |
| 35 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0720", direction="-" | | WRITE to EL |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 36 | Wait | SystemSteps.Wait | 200 ms | -- | |
| | | **-- Read S6 and S2 Offsets --** | | | |
| 37 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="OFFSET1" | | READ A/D S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET1, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 38 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4018", value="-", direction="OFFSET2" | | READ A/D S2 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET2, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| | | **-- MUXS_2 at +0.5V --** | | | |
| 39 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXS_2", voltage="0.5V" | -- | |
| 40 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 41 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED" | | READ A/D S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 42 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | MEASURED - OFFSET1 |
| 43 | comp_param absorbed | -- | -0.23 +/- 0.05 on RESULT-END | [1<=X<=1] BULEAN | -0.23 +/-50mV |
| 44 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4018", value="-", direction="MEASURED" | | READ A/D S2 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 45 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET2, result=RESULT-END | -- | MEASURED - OFFSET2 |
| 46 | comp_param absorbed | -- | -3.57 +/- 0.2 on RESULT-END | [1<=X<=1] BULEAN | -3.57 +/-0.2 |
| | | **-- MUXS_2 at -0.5V --** | | | |
| 47 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXS_2", voltage="-0.5V" | -- | |
| 48 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 49 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED" | | READ A/D S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 50 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | MEASURED - OFFSET1 |
| 51 | comp_param absorbed | -- | 0.23 +/- 0.05 on RESULT-END | [1<=X<=1] BULEAN | 0.23 +/-50mV |
| 52 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4018", value="-", direction="MEASURED" | | READ A/D S2 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 53 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET2, result=RESULT-END | -- | MEASURED - OFFSET2 |
| 54 | comp_param absorbed | -- | 3.57 +/- 0.2 on RESULT-END | [1<=X<=1] BULEAN | 3.57 +/-0.2 |
| | | **-- Cleanup --** | | | |
| 55 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXS_2", voltage="0V" | -- | |
| 56 | InfoMessage | SystemSteps.InfoMessage | Standard results display | -- | call 0 |

## Notes
- SERVO_CAL has 4 params in CHK.TBL but C# takes 3; 4th param "1" dropped
- BODE_GAL tolerance "PASS" = [1<=X<=1] BULEAN
- comp_param `50mV` = 0.05 (numeric)
- SPEC_INIT and BODE_GAL -> GalFunctions (SpecFunctions class)

---

## Test 90 -- Gyro Mirror Loop 3 (Servo D/A Calibration)
## Purpose
Complex servo calibration with 3 sign-aware auto-zero loops (Pattern G). Block 1 zeros D/A output via iterative 0.1V steps. Block 2 zeros AO_SET output via 0.001V DMM-based steps. Block 3 fine-adjusts D/A offset using 5-sample averaging in 0.005V steps. After calibration, tests D/A gain at +/-0.05V and verifies DMM output at +/-5V.

## Steps: 216 | LocalVars: RG, RG-RESULT, COUNT, MEASURED, OFFSET1, OFFSET2, OFFSET(S2), OFFSET(S6), OFFSET1-1, ADJUST-1, AGND-OUT, AGND-IN, RG1-1, RG1-2, RG1-3, RG1-4, RG1-5, RG1, RG1-end, MEASURED-1, MEASURED-2, MEASURED-3, MEASURED-4, RESLT1-END, RESLT2-END | Flow Control: 3 While loops (Pattern G, sign-aware calibration)

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **-- Init --** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | -- | |
| 2 | screen 50 | (skipped) | NO STOP | -- | Status display |
| 3 | INIT_SLOOP | SystemFunctions.INIT_SLOOP | | -- | |
| 4 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | -- | |
| 5 | SetValue | SystemSteps.SetValue | value=0, output->LocalVar "RG" | -- | |
| 6 | SetValue | SystemSteps.SetValue | value=0, output->LocalVar "COUNT" | -- | |
| | | **-- Servo Gain Zero --** | | | |
| 7 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A2", value="0" | -- | |
| 8 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A1", value="0" | -- | |
| 9 | SERVO_GAIN | ServoFunctions.SERVO_GAIN | channel="D2A0", value="0" | -- | |
| | | **-- YAHAB Setup --** | | | |
| 10 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$8000", direction="-" | | WRITE to EL |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 11 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="0V" | -- | |
| 12 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-26", voltage="0V" | -- | |
| 13 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$13FBF", value="0V", direction="-" | | WRITE D/A ID 41 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 14 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="0", direction="-" | | WRITE D/A ID 11 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 15 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE EL off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 16 | Wait | SystemSteps.Wait | 2 s | -- | |
| | | **-- DMM Offset Read --** | | | |
| 17 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | -- | |
| 18 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 19 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> OFFSET1 (LocalVar); DisplayName="baseline", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 20 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | -- | |
| | | **-- D/A Zero Setup --** | | | |
| 21 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value="0", direction="-" | | WRITE D/A ID 9 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 22 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3CFEF", value="0", direction="-" | | WRITE D/A ID 21 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 23 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXT_2", voltage="0V" | -- | |
| 24 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXT-2 INP", mux2="EMPTY", mux3="EMPTY", mux4="EMPTY" | -- | |
| 25 | SPEC_INIT | GalFunctions.SPEC_INIT | file="SPEC6.INI", timeout="30" | -- | |
| | | **-- C_AMP + Loop Setup --** | | | |
| 26 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1196", value="$0047", direction="-" | | WRITE to C_AMP |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 27 | CON | MatrixFunctions.CON | pin="J3-02-03" | -- | Connect LOAD |
| 28 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXC-8 INP", mux2="MUXD-1 INP", mux3="MUXB-4 INP", mux4="EMPTY" | -- | |
| 29 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXA-1 OUT", mux2="MUXS-1 INP", mux3="EMPTY", mux4="EMPTY" | -- | |
| 30 | Wait | SystemSteps.Wait | 2 s | -- | |
| | | **======= BLOCK 1: D/A Auto-Zero (L90-4 / L90-5 / L90-6) =======** | | | |
| 31 | SetValue | SystemSteps.SetValue | value=0, output->LocalVar "RG" | -- | Re-init |
| 32 | SetValue | SystemSteps.SetValue | value=0, output->LocalVar "RG-RESULT" | -- | |
| 33 | SetValue | SystemSteps.SetValue | value=0, output->LocalVar "COUNT" | -- | |
| 34 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-16GND" | -- | |
| 35 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 36 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> RG-RESULT (LocalVar); DisplayName="D/A loop init", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 37 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-16GND" | -- | |
| 38 | Math.Mul | SystemSteps.Math | value1=RG-RESULT, value2=-15, result=RG-RESULT | -- | Scale to engineering units |
| 39 | Math.Add | SystemSteps.Math | value1=RG-RESULT, value2=RG, result=RG | -- | Accumulate |
| 40 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0D00", direction="-" | | WRITE to EL |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 41 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED" | | READ A/D S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 42 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 43 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED" | | Re-read A/D S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| | | **-- Range check: is MEASURED near zero? --** | | | |
| 44 | **If** (MEASURED in [-3..3]) | | comp_param: 0 +/-3 | [1<=X<=1] BULEAN | Near zero? |
| | ↳ GoTo L90-6 | | | | Already zeroed -- skip loops |
| 45 | **EndIf** | | | | |
| 46 | **If** (MEASURED in [0..10]) | | comp_param: 5 +/-5 | [1<=X<=1] BULEAN | Sign check: positive? |
| | ↳ GoTo L90-4 | | | | Positive -> subtract loop |
| 47 | **EndIf** | | | | |
| 48 | GoTo L90-5 | | | | Negative -> add loop |
| | | **-- [L90-4] Subtract Loop --** | | | |
| 49 | ↳ Math.Add | SystemSteps.Math | value1=COUNT, value2=1, result=COUNT | -- | COUNT++ |
| 50 | ↳ GetValue | SystemSteps.Math.GetValue | input=COUNT | DisplayName="COUNT", Record=1 | tst absorbed |
| 51 | ↳ **If** (COUNT >= 200) | | | | Timeout guard |
| | ↳↳ GoTo L90-6 | | | | Break: timeout |
| 52 | ↳ **EndIf** | | | | |
| 53 | ↳ Math.Sub | SystemSteps.Math | value1=RG, value2=0.1, result=RG | -- | Decrease RG |
| 54 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3CFEF", value=RG, direction="-" | | WRITE D/A ID 21 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | hidden (write) | | |
| 55 | ↳ Wait | SystemSteps.Wait | 500 ms | -- | |
| 56 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED" | | READ A/D S6 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 57 | ↳ **If** (MEASURED in [0..3]) | | comp_param: 1.5 +/-1.5 | [1<=X<=1] BULEAN | Near zero? |
| | ↳↳ GoTo L90-6 | | | | Break: success |
| 58 | ↳ **EndIf** | | | | |
| 59 | ↳ GoTo L90-4 | | | | While back |
| | | **-- [L90-5] Add Loop --** | | | |
| 60 | ↳ Math.Add | SystemSteps.Math | value1=COUNT, value2=1, result=COUNT | -- | COUNT++ |
| 61 | ↳ GetValue | SystemSteps.Math.GetValue | input=COUNT | DisplayName="COUNT", Record=1 | tst absorbed |
| 62 | ↳ **If** (COUNT >= 200) | | | | Timeout guard |
| | ↳↳ GoTo L90-6 | | | | Break: timeout |
| 63 | ↳ **EndIf** | | | | |
| 64 | ↳ Math.Add | SystemSteps.Math | value1=RG, value2=0.1, result=RG | -- | Increase RG |
| 65 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3CFEF", value=RG, direction="-" | | WRITE D/A ID 21 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | hidden (write) | | |
| 66 | ↳ Wait | SystemSteps.Wait | 500 ms | -- | |
| 67 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED" | | READ A/D S6 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 68 | ↳ **If** (MEASURED in [0..3]) | | comp_param: 1.5 +/-1.5 | [1<=X<=1] BULEAN | Near zero? |
| | ↳↳ GoTo L90-6 | | | | Break: success |
| 69 | ↳ **EndIf** | | | | |
| 70 | ↳ GoTo L90-5 | | | | While back |
| | | **-- [L90-6] Block 1 Exit --** | | | |
| 71 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0F00", direction="-" | | WRITE to EL |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 72 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4098", value="-", direction="MEASURED" | | READ A/D S6 (new address) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| | | **-- BODE Test --** | | | |
| 73 | CON_MAT | MatrixFunctions.CON_MAT | device="SPEC-CH1", pin1="J3-44", pin2="J4-28GND" | -- | |
| 74 | CON_MAT | MatrixFunctions.CON_MAT | device="SPEC-CH2", pin1="J2-47", pin2="J4-28GND" | -- | |
| 75 | Wait | SystemSteps.Wait | 2 s | -- | |
| 76 | SPEC_INIT | GalFunctions.SPEC_INIT | file="SPEC13.INI", timeout="30" | -- | |
| 77 | Wait | SystemSteps.Wait | 15 s | -- | |
| 78 | BODE_GAL | GalFunctions.BODE_GAL | file="SPEC15.DAT", timeout="30" | [1<=X<=1] BULEAN | PASS |
| 79 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="SPEC-CH1", pin1="J3-44", pin2="J4-28GND" | -- | |
| 80 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="SPEC-CH2", pin1="J2-47", pin2="J4-28GND" | -- | |
| | | **-- Cleanup C_AMP --** | | | |
| 81 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1196", value="$0000", direction="-" | | WRITE C_AMP off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 82 | DISCON | MatrixFunctions.DISCON | pin="J3-02-03" | -- | Disconnect LOAD |
| | | **-- Additional Tests Setup --** | | | |
| 83 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="AUTO-DMM" | -- | High resolution |
| 84 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$8000", direction="-" | | WRITE EL |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 85 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-25", voltage="0V" | -- | |
| 86 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-26", voltage="0V" | -- | |
| 87 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$13FBF", value="0V", direction="-" | | WRITE D/A ID 41 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 88 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2CFEF", value="0", direction="-" | | WRITE D/A ID 11 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 89 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE EL off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 90 | Wait | SystemSteps.Wait | 2 s | -- | |
| | | **-- Re-read Baseline --** | | | |
| 91 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | -- | |
| 92 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 93 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal: [-0.1≤X≤0.1] VOLT -> OFFSET1 (LocalVar); DisplayName="re-baseline", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; tolerance 0+/-0.1V |
| 94 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-11", pin2="J4-28GND" | -- | |
| | | **-- D/A Zeroing Setup --** | | | |
| 95 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="0", direction="-" | | WRITE D/A ID 6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 96 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value="0", direction="-" | | WRITE D/A ID 9 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 97 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3CFEF", value="0", direction="-" | | WRITE D/A ID 21 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **-- CHECK D/A NO.9 --** | | | |
| 98 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXS_2", voltage="0V" | -- | |
| 99 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXS-2 INP", mux2="EMPTY", mux3="EMPTY", mux4="EMPTY" | -- | |
| 100 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 101 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0F20", direction="-" | | WRITE EL |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 102 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 103 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="OFFSET1" | | READ S6 offset |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET1, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| | | **-- D/A ID 9 at +5V --** | | | |
| 104 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value="5V", direction="-" | | WRITE D/A +5V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 105 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 106 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED" | | READ S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 107 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 108 | comp_param absorbed | -- | -2.27 +/- 0.05 on RESULT-END | [1<=X<=1] BULEAN | |
| 109 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J5-48" | -- | |
| 110 | DMM_READ | DmmFunctions.DMM_READ | -- | DisplayName="D/A9 +5V DMM", VarMins=4.8, VarMaxs=5.1, unit=VOLT, Record=1, CompactReport=1 | tolerance 4.9V |
| 111 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J5-48" | -- | |
| | | **-- D/A ID 9 at -5V --** | | | |
| 112 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value="-5V", direction="-" | | WRITE D/A -5V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 113 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 114 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED" | | READ S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 115 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 116 | comp_param absorbed | -- | 2.27 +/- 0.05 on RESULT-END | [1<=X<=1] BULEAN | |
| 117 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-58", pin2="J5-48" | -- | |
| 118 | DMM_READ | DmmFunctions.DMM_READ | -- | DisplayName="D/A9 -5V DMM", VarMins=-5.1, VarMaxs=-4.8, unit=VOLT, Record=1, CompactReport=1 | tolerance -4.9V |
| 119 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-58", pin2="J5-48" | -- | |
| 120 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value="0V", direction="-" | | Reset D/A ID 9 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **======= BLOCK 2: AO_SET Auto-Zero (L90-1 / L90-2 / L90-3) =======** | | | |
| | | **-- D/A Reset --** | | | |
| 121 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$1F3FB", value="0", direction="-" | | WRITE D/A ID 6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 122 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value="0", direction="-" | | WRITE D/A ID 9 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 123 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3CFEF", value="0", direction="-" | | WRITE D/A ID 21 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 124 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="AUTO-DMM" | -- | |
| 125 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0000", direction="-" | | WRITE EL off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 126 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="for MUXS_2", voltage="0V" | -- | |
| 127 | SERVO_MUX | ServoFunctions.SERVO_MUX | mux1="MUXS-2 INP", mux2="EMPTY", mux3="EMPTY", mux4="EMPTY" | -- | |
| 128 | SetValue | SystemSteps.SetValue | value=0, output->LocalVar "OFFSET1" | -- | |
| | | **-- Read DMM on J3-44 --** | | | |
| 129 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-16GND" | -- | |
| 130 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 131 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> OFFSET2 (LocalVar); DisplayName="J3-44", Record=1, CompactReport=1, MinPhrase="NA" | store_mes x2 absorbed (double read) |
| 132 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-16GND" | -- | |
| | | **-- Sign check for AO loop direction --** | | | |
| 133 | **If** (OFFSET2 in [-2..0]) | | comp_param: -1 +/-1 | [1<=X<=1] BULEAN | Negative -> subtract loop |
| | ↳ GoTo L90-2 | | | | FAIL branch -> L90-2 (subtract) |
| 134 | **EndIf** | | | | |
| | | **-- [L90-1] Add Loop --** | | | |
| 135 | ↳ Math.Add | SystemSteps.Math | value1=COUNT, value2=1, result=COUNT | -- | COUNT++ |
| 136 | ↳ GetValue | SystemSteps.Math.GetValue | input=COUNT | DisplayName="COUNT", Record=1 | tst absorbed |
| 137 | ↳ **If** (COUNT >= 300) | | | | Timeout guard |
| | ↳↳ GoTo L90-3 | | | | Break: timeout |
| 138 | ↳ **EndIf** | | | | |
| 139 | ↳ Math.Add | SystemSteps.Math | value1=OFFSET1, value2=0.001, result=OFFSET1 | -- | Increase |
| 140 | ↳ AO_SET | AnalogOutputFunctions.AO_SET | channel="for MUXS_2", value=OFFSET1 | -- | |
| 141 | ↳ CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-16GND" | -- | |
| 142 | ↳ Wait | SystemSteps.Wait | 400 ms | -- | |
| 143 | ↳ DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> OFFSET2 (LocalVar); DisplayName="AO zero loop", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 144 | ↳ DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-16GND" | -- | |
| 145 | ↳ **If** (OFFSET2 in [-0.001..0.001]) | | comp_param: 0 +/-0.001 | [1<=X<=1] BULEAN | Near zero? |
| | ↳↳ GoTo L90-3 | | | | Break: zeroed (PASS->exit) |
| 146 | ↳ **EndIf** | | | | |
| 147 | ↳ GoTo L90-1 | | | | While back (FAIL->continue) |
| | | **-- [L90-2] Subtract Loop --** | | | |
| 148 | ↳ Math.Add | SystemSteps.Math | value1=COUNT, value2=1, result=COUNT | -- | COUNT++ |
| 149 | ↳ GetValue | SystemSteps.Math.GetValue | input=COUNT | DisplayName="COUNT", Record=1 | tst absorbed |
| 150 | ↳ **If** (COUNT >= 300) | | | | Timeout guard |
| | ↳↳ GoTo L90-3 | | | | Break: timeout |
| 151 | ↳ **EndIf** | | | | |
| 152 | ↳ Math.Add | SystemSteps.Math | value1=OFFSET1, value2=-0.001, result=OFFSET1 | -- | Decrease (add negative) |
| 153 | ↳ AO_SET | AnalogOutputFunctions.AO_SET | channel="for MUXS_2", value=OFFSET1 | -- | |
| 154 | ↳ CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-16GND" | -- | |
| 155 | ↳ Wait | SystemSteps.Wait | 400 ms | -- | |
| 156 | ↳ DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> OFFSET2 (LocalVar); DisplayName="AO zero loop", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 157 | ↳ DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-44", pin2="J4-16GND" | -- | |
| 158 | ↳ **If** (OFFSET2 in [-0.001..0.001]) | | comp_param: 0 +/-0.001 | [1<=X<=1] BULEAN | Near zero? |
| | ↳↳ GoTo L90-3 | | | | Break: zeroed |
| 159 | ↳ **EndIf** | | | | |
| 160 | ↳ GoTo L90-2 | | | | While back (FAIL->continue) |
| | | **-- [L90-3] Block 2 Exit: AGND Correction --** | | | |
| 161 | Wait | SystemSteps.Wait | 400 ms | -- | |
| 162 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4018", value="-", direction="OFFSET(S2)" | | READ S2 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET(S2), VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 163 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 164 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4018", value="-", direction="OFFSET(S2)" | | Re-read S2 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET(S2), VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 165 | Math.Div | SystemSteps.Math | value1=OFFSET(S2), value2=-0.465, result=AGND-OUT | -- | |
| 166 | Math.Div | SystemSteps.Math | value1=AGND-OUT, value2=-14, result=AGND-IN | -- | |
| 167 | Math.Add | SystemSteps.Math | value1=OFFSET1, value2=AGND-IN, result=OFFSET1-1 | -- | |
| 168 | AO_SET | AnalogOutputFunctions.AO_SET | channel="for MUXS_2", value=OFFSET1-1 | -- | Apply corrected offset |
| | | **======= BLOCK 3: D/A Fine Offset (L90-7 / L90-8 / L90-9 / L90-10) =======** | | | |
| 169 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value="0", direction="-" | | WRITE D/A ID 9 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 170 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3CFEF", value="0", direction="-" | | WRITE D/A ID 21 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 171 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$0D00", direction="-" | | WRITE EL |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 172 | Wait | SystemSteps.Wait | 2 s | -- | |
| 173 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="OFFSET(S6)" | | READ S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET(S6), VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 174 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 175 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="OFFSET(S6)" | | Re-read S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET(S6), VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| | | **-- Already near zero? --** | | | |
| 176 | **If** (OFFSET(S6) in [-0.2..0.2]) | | comp_param: 0 +/-0.2 | [1<=X<=1] BULEAN | |
| | ↳ GoTo L90-9 | | | | Skip fine adjust |
| 177 | **EndIf** | | | | |
| 178 | SetValue | SystemSteps.SetValue | value=0, output->LocalVar "ADJUST-1" | -- | |
| 179 | SetValue | SystemSteps.SetValue | value=0, output->LocalVar "COUNT" | -- | |
| 180 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="OFFSET(S6)" | | READ S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET(S6), VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 181 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 182 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="OFFSET(S6)" | | Re-read S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=OFFSET(S6), VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| | | **-- Sign check for fine adjust --** | | | |
| 183 | **If** (OFFSET(S6) in [0..10]) | | comp_param: 5 +/-5 | [1<=X<=1] BULEAN | Positive? |
| | ↳ GoTo L90-8 | | | | Positive -> subtract loop |
| 184 | **EndIf** | | | | |
| 185 | GoTo L90-7 | | | | Negative -> add loop |
| | | **-- [L90-7] Add Loop (5-sample averaging) --** | | | |
| 186 | ↳ Math.Add | SystemSteps.Math | value1=COUNT, value2=1, result=COUNT | -- | COUNT++ |
| 187 | ↳ GetValue | SystemSteps.Math.GetValue | input=COUNT | DisplayName="COUNT", Record=1 | tst absorbed |
| 188 | ↳ **If** (COUNT >= 200) | | | | Timeout guard |
| | ↳↳ GoTo L90-10 | | | | Break: timeout |
| 189 | ↳ **EndIf** | | | | |
| 190 | ↳ Math.Add | SystemSteps.Math | value1=ADJUST-1, value2=0.005, result=ADJUST-1 | -- | Increase |
| 191 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value=ADJUST-1, direction="-" | | WRITE D/A ID 9 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | hidden (write) | | |
| 192 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-1" | | READ S6 sample 1 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-1, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 193 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-2" | | READ S6 sample 2 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-2, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 194 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-3" | | READ S6 sample 3 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-3, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 195 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-4" | | READ S6 sample 4 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-4, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 196 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-5" | | READ S6 sample 5 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-5, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 197 | ↳ Math.Add | SystemSteps.Math | value1=RG1-1, value2=RG1-2, result=RG1 | -- | Sum |
| 198 | ↳ Math.Add | SystemSteps.Math | value1=RG1, value2=RG1-3, result=RG1 | -- | |
| 199 | ↳ Math.Add | SystemSteps.Math | value1=RG1, value2=RG1-4, result=RG1 | -- | |
| 200 | ↳ Math.Add | SystemSteps.Math | value1=RG1, value2=RG1-5, result=RG1 | -- | |
| 201 | ↳ Math.Div | SystemSteps.Math | value1=RG1, value2=5, result=RG1-end | -- | Average |
| 202 | ↳ **If** (RG1-end in [-0.2..0.2]) | | comp_param: 0 +/-0.2 | [1<=X<=1] BULEAN | Near zero? |
| | ↳↳ GoTo L90-10 | | | | Break: success |
| 203 | ↳ **EndIf** | | | | |
| 204 | ↳ GoTo L90-7 | | | | While back (FAIL->continue) |
| | | **-- [L90-8] Subtract Loop (5-sample averaging) --** | | | |
| 205 | ↳ Math.Add | SystemSteps.Math | value1=COUNT, value2=1, result=COUNT | -- | COUNT++ |
| 206 | ↳ GetValue | SystemSteps.Math.GetValue | input=COUNT | DisplayName="COUNT", Record=1 | tst absorbed |
| 207 | ↳ **If** (COUNT >= 200) | | | | Timeout guard |
| | ↳↳ GoTo L90-9 | | | | Break: timeout (to L90-9, not L90-10) |
| 208 | ↳ **EndIf** | | | | |
| 209 | ↳ Math.Sub | SystemSteps.Math | value1=ADJUST-1, value2=0.005, result=ADJUST-1 | -- | Decrease |
| 210 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value=ADJUST-1, direction="-" | | WRITE D/A ID 9 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | hidden (write) | | |
| 211 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-1" | | READ S6 sample 1 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-1, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 212 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-2" | | READ S6 sample 2 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-2, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 213 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-3" | | READ S6 sample 3 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-3, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 214 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-4" | | READ S6 sample 4 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-4, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 215 | ↳ TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="RG1-5" | | READ S6 sample 5 |
| | | ↳↳ Row 1: YahabResult | hidden | | |
| | | ↳↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳↳ Row 3: Value (Double) | linked to LocalVar=RG1-5, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 216 | ↳ Math.Add | SystemSteps.Math | value1=RG1-1, value2=RG1-2, result=RG1 | -- | Sum |
| 217 | ↳ Math.Add | SystemSteps.Math | value1=RG1, value2=RG1-3, result=RG1 | -- | |
| 218 | ↳ Math.Add | SystemSteps.Math | value1=RG1, value2=RG1-4, result=RG1 | -- | |
| 219 | ↳ Math.Add | SystemSteps.Math | value1=RG1, value2=RG1-5, result=RG1 | -- | |
| 220 | ↳ Math.Div | SystemSteps.Math | value1=RG1, value2=5, result=RG1-end | -- | Average |
| 221 | ↳ **If** (RG1-end in [-0.2..0.2]) | | comp_param: 0 +/-0.2 | [1<=X<=1] BULEAN | Near zero? |
| | ↳↳ GoTo L90-10 | | | | Break: success |
| 222 | ↳ **EndIf** | | | | |
| 223 | ↳ GoTo L90-8 | | | | While back (FAIL->continue) |
| | | **-- [L90-9] Skip Point --** | | | |
| 224 | SetValue | SystemSteps.SetValue | value=OFFSET(S6), output->LocalVar "RG1-end" | -- | Copy offset as result |
| | | **-- [L90-10] Block 3 Exit: Final Measurements --** | | | |
| 225 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3CFEF", value="0.05", direction="-" | | WRITE D/A ID 21 +0.05V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 226 | Wait | SystemSteps.Wait | 2 s | -- | |
| 227 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED-1" | | READ S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED-1, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 228 | Math.Sub | SystemSteps.Math | value1=MEASURED-1, value2=RG1-end, result=MEASURED-2 | -- | |
| 229 | Math.Div | SystemSteps.Math | value1=MEASURED-2, value2=-0.465, result=RESLT1-END | -- | |
| 230 | GetValue | SystemSteps.Math.GetValue | input=RESLT1-END | VarMins=-8.5, VarMaxs=-5.5, unit=VOLT; DisplayName="RESLT1-END", Record=1, CompactReport=1 | tst: -7+/-1.5V |
| | | **-- D/A ID 21 at -0.05V --** | | | |
| 231 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3CFEF", value="-0.05", direction="-" | | WRITE D/A ID 21 -0.05V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 232 | Wait | SystemSteps.Wait | 2 s | -- | |
| 233 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4058", value="-", direction="MEASURED-3" | | READ S6 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | linked to LocalVar=MEASURED-3, VarVisible=1, Record=1, CompactReport=1, VarPrecision=2 | | |
| 234 | Math.Sub | SystemSteps.Math | value1=MEASURED-3, value2=RG1-end, result=MEASURED-4 | -- | |
| 235 | Math.Div | SystemSteps.Math | value1=MEASURED-4, value2=-0.465, result=RESLT2-END | -- | |
| 236 | GetValue | SystemSteps.Math.GetValue | input=RESLT2-END | VarMins=5.5, VarMaxs=8.5, unit=VOLT; DisplayName="RESLT2-END", Record=1, CompactReport=1 | tst: 7+/-1.5V |
| | | **-- Cleanup --** | | | |
| 237 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$CFEF", value="0V", direction="-" | | Reset D/A ID 9 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 238 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3CFEF", value="0V", direction="-" | | Reset D/A ID 21 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 239 | AO_SET | AnalogOutputFunctions.AO_SET | channel="for MUXS_2", value="0V" | -- | |
| 240 | AO_SET | AnalogOutputFunctions.AO_SET | channel="for MUXT_2", value="0V" | -- | |
| 241 | InfoMessage | SystemSteps.InfoMessage | Standard results display | -- | call 0 |

## Notes
- Most complex test in batch: 3 nested calibration loops + BODE test + D/A verification
- Block 1 (L90-4/5/6): coarse D/A zero in 0.1V steps, max 200 iterations
- Block 2 (L90-1/2/3): AO_SET fine zero in 0.001V steps, max 300 iterations; AGND correction math after loop
- Block 3 (L90-7/8/9/10): D/A fine offset in 0.005V steps with 5-sample averaging, max 200 iterations
- L90-9 is a skip point: if Block 3 not needed, RG1-end set to OFFSET(S6) directly
- L90-8 timeout goes to L90-9 (not L90-10) per TXT line 337
- Final measurements use `tst` (GetValue) with named tolerances: -7+/-1.5V and 7+/-1.5V
- DMM_READ at line 166/197 uses tolerance `0+/-0.1V` / `4.9V` / `-4.9V` from tolerance_mapping
- `calculate |plus |OFFSET1 |-0.001` -> Math.Add with value2=-0.001 (not Math.Sub)

---

## Test 91 -- Elevation Card Discrete
## Purpose
Digital verification of the elevation card. Writes to EL register ($1194) and reads back with mask ($00FF), verifying expected hex values. Performs RESET via I/O_INT port ($1980) and confirms register clears to $0000 after 25-second delay.

## Steps: 18 | LocalVars: none | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **-- Init --** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | -- | |
| 2 | screen 50 | (skipped) | NO STOP | -- | Status display |
| | | **-- Write/Read EL Register --** | | | |
| 3 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$5028", direction="-" | | WRITE to EL |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 4 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 5 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1194", value="$00FF", direction="-" | | READ EL, mask $00FF |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$39", VarMaxs="$39", Record=1, CompactReport=1, StatusReport=0 | expect $39 | |
| | | ↳ Row 3: Value (Double) | hidden: Record=0, CompactReport=0 (masked read, direction="-") | | |
| 6 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1194", value="$A042", direction="-" | | WRITE to EL |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 7 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1194", value="$00FF", direction="-" | | READ EL, mask $00FF |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$C6", VarMaxs="$C6", Record=1, CompactReport=1 | expect $C6 | |
| | | ↳ Row 3: Value (Double) | hidden (masked read) | | |
| | | **-- RESET via I/O_INT --** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="$0100", direction="-" | | WRITE RESET pulse |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 10 | Wait | SystemSteps.Wait | 1 s | -- | |
| 11 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="0", direction="-" | | WRITE clear RESET |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 12 | Wait | SystemSteps.Wait | 25 s | -- | Firmware re-init |
| | | **-- Verify Reset --** | | | |
| 13 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1194", value="$00FF", direction="-" | | READ EL after reset |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="$0000", VarMaxs="$0000", Record=1, CompactReport=1 | expect $0000 | |
| | | ↳ Row 3: Value (Double) | hidden (masked read) | | |
| | | **-- Re-init --** | | | |
| 14 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="Exit voltage", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | -- | Hebrew cleaned |
| 15 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | -- | |
| 16 | idr | SystemFunctions.idr | arg1="Exit voltage", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | -- | |
| 17 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | -- | |
| 18 | InfoMessage | SystemSteps.InfoMessage | Standard results display | -- | call 0 |

## Notes
- TST_YAHAB READ ($00C4): masked reads with $00FF; expected hex on Row 2 Status
- Row 3 hidden for masked reads (direction="-" means no variable output)
- RESET uses $00D5 command to I/O_INT port $1980
- 25-second wait after RESET for firmware re-initialization
- IdrClrFlg "Exit voltage" = Hebrew "yetzi'ah mi-metach" cleaned

---

## Test 92 -- Azimuth Drift Reset (AZ_OFFSET Input)
## Purpose
Tests azimuth stabilizer AZ_OFFSET input. Zeroes AO voltages on J9/27 and J9/28, writes D/A channels (ID 61 and ID 3) via YAHAB, measures AZ POS ERR OUT at J7/40 with DMM. Applies 0V, +/-9V, +/-10V to AZ OFFSET D/A and verifies output drift within +/-0.002V after offset subtraction.

## Steps: 50 | LocalVars: OFFSET1, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **-- Init --** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | -- | |
| 2 | screen 50 | (skipped) | NO STOP | -- | Status display |
| 3 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | -- | |
| 4 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | -- | Duplicate in TXT |
| | | **-- Zero AO Inputs --** | | | |
| 5 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="0V" | -- | |
| 6 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-28", voltage="0V" | -- | |
| | | **-- YAHAB D/A Setup --** | | | |
| 7 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="0", direction="-" | | WRITE AZ OFFSET D/A (ID 61) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="0", direction="-" | | WRITE AZ DIG HND D/A (ID 3) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 10 | Wait | SystemSteps.Wait | 200 ms | -- | |
| | | **-- Read Baseline Offset --** | | | |
| 11 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | AZ POS ERR OUT |
| 12 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 13 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal: [-0.1≤X≤0.1] VOLT -> OFFSET1 (LocalVar); DisplayName="AZ offset baseline", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; tolerance 0V+/-100mV |
| 14 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| | | **-- AZ OFFSET at 0V --** | | | |
| 15 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="0V", direction="-" | | WRITE AZ OFFSET 0V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 16 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 17 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 18 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="AZ 0V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 19 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 20 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 21 | comp_param absorbed | -- | 0 +/- 0.002 on RESULT-END | [1<=X<=1] BULEAN | Very tight: +/-2mV |
| | | **-- AZ OFFSET at -9V --** | | | |
| 22 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="-9V", direction="-" | | WRITE AZ OFFSET -9V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 23 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 24 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 25 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="AZ -9V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 26 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 27 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 28 | comp_param absorbed | -- | 0.024 +/- 0.002 on RESULT-END | [1<=X<=1] BULEAN | |
| | | **-- AZ OFFSET at +9V --** | | | |
| 29 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="9V", direction="-" | | WRITE AZ OFFSET +9V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 30 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 31 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 32 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="AZ +9V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 33 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 34 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 35 | comp_param absorbed | -- | -0.024 +/- 0.002 on RESULT-END | [1<=X<=1] BULEAN | |
| | | **-- AZ OFFSET at -10V --** | | | |
| 36 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="-10V", direction="-" | | WRITE AZ OFFSET -10V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 37 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 38 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 39 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="AZ -10V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 40 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 41 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 42 | comp_param absorbed | -- | 0.026 +/- 0.002 on RESULT-END | [1<=X<=1] BULEAN | |
| | | **-- AZ OFFSET at +10V --** | | | |
| 43 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="10V", direction="-" | | WRITE AZ OFFSET +10V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 44 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 45 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 46 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="AZ +10V", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 47 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 48 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 49 | comp_param absorbed | -- | -0.026 +/- 0.002 on RESULT-END | [1<=X<=1] BULEAN | |
| 50 | InfoMessage | SystemSteps.InfoMessage | Standard results display | -- | call 0 |

## Notes
- Very tight tolerances: +/-0.002V on all measurements (high-precision drift test)
- AZ card address is $1192 (different from EL card $1194)
- D/A ID 61 = $33FBF (AZ OFFSET channel)
- Measurement point A-J7/40 = AZ POS ERR OUT
- Tests 92 and 93 share identical init (AZ card setup with J9/27, J9/28, same 3 YAHAB writes)

---

## Test 93 -- Azimuth Outputs (AZ_DIG_HND Input)
## Purpose
Tests AZ_DIG_HND (digital handwheel) input on the azimuth stabilizer card. Writes to D/A ID 3 ($2FCFE) at various voltages (+/-9V, +/-6V, +/-3V), measures AZ POS ERR OUT at J7/40 with and without AZ card output enable ($4000). Verifies both full-scale and attenuated output levels with offset subtraction.

## Steps: 112 | LocalVars: OFFSET1, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **-- Init --** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | -- | |
| 2 | screen 50 | (skipped) | NO STOP | -- | Status display |
| 3 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | -- | |
| 4 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | -- | Duplicate in TXT |
| | | **-- Zero AO Inputs --** | | | |
| 5 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="0V" | -- | |
| 6 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-28", voltage="0V" | -- | |
| | | **-- YAHAB D/A Setup --** | | | |
| 7 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="0", direction="-" | | WRITE AZ OFFSET (ID 61) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="0", direction="-" | | WRITE AZ DIG HND (ID 3) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 10 | Wait | SystemSteps.Wait | 200 ms | -- | |
| | | **-- Read Baseline Offset --** | | | |
| 11 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | AZ POS ERR OUT |
| 12 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 13 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal: [-0.1≤X≤0.1] VOLT -> OFFSET1 (LocalVar); DisplayName="AZ baseline", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; tolerance 0V+/-100mV |
| 14 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| | | **-- D/A ID 3 at -9V, AZ=$0000 --** | | | |
| 15 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="-9V", direction="-" | | WRITE D/A -9V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 16 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 17 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 18 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="-9V AZ off", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 19 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 20 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 21 | comp_param absorbed | -- | 6 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | 6V +/-0.1 |
| | | **-- AZ=$4000 (output enable) --** | | | |
| 22 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 23 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$4000", direction="-" | | WRITE card AZ enable |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 24 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 25 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 26 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="-9V AZ on", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 27 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 28 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 29 | comp_param absorbed | -- | 0.6 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | 0.6V +/-0.1 |
| | | **-- D/A ID 3 at +9V, AZ=$0000 --** | | | |
| 30 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="9V", direction="-" | | WRITE D/A +9V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 31 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE card AZ off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 32 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 33 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 34 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="+9V AZ off", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 35 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 36 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 37 | comp_param absorbed | -- | -6 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | -6V +/-0.1 |
| | | **-- AZ=$4000 --** | | | |
| 38 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 39 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$4000", direction="-" | | WRITE card AZ enable |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 40 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 41 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 42 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="+9V AZ on", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 43 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 44 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 45 | comp_param absorbed | -- | -0.6 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | -0.6V +/-0.1 |
| | | **-- D/A ID 3 at -6V, AZ=$0000 --** | | | |
| 46 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="-6V", direction="-" | | WRITE D/A -6V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 47 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE card AZ off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 48 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 49 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 50 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 51 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="-6V AZ off", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 52 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 53 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 54 | comp_param absorbed | -- | 4 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | 4V +/-0.1 |
| | | **-- AZ=$4000 --** | | | |
| 55 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 56 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$4000", direction="-" | | WRITE card AZ enable |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 57 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 58 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 59 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="-6V AZ on", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 60 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 61 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 62 | comp_param absorbed | -- | 0.4 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | 0.4V +/-0.1 |
| | | **-- D/A ID 3 at +6V, AZ=$0000 --** | | | |
| 63 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="6V", direction="-" | | WRITE D/A +6V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 64 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE card AZ off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 65 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 66 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 67 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="+6V AZ off", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 68 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 69 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 70 | comp_param absorbed | -- | -4 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | -4V +/-0.1 |
| | | **-- AZ=$4000 --** | | | |
| 71 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 72 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$4000", direction="-" | | WRITE card AZ enable |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 73 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 74 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 75 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="+6V AZ on", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 76 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 77 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 78 | comp_param absorbed | -- | -0.4 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | -0.4V +/-0.1 |
| | | **-- D/A ID 3 at -3V, AZ=$0000 --** | | | |
| 79 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="-3V", direction="-" | | WRITE D/A -3V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 80 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE card AZ off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 81 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 82 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 83 | Wait | SystemSteps.Wait | 500 ms | -- | |
| 84 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="-3V AZ off", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 85 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 86 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 87 | comp_param absorbed | -- | 2 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | 2V +/-0.1 |
| | | **-- AZ=$4000 --** | | | |
| 88 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 89 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$4000", direction="-" | | WRITE card AZ enable |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 90 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 91 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 92 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="-3V AZ on", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 93 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 94 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 95 | comp_param absorbed | -- | 0.2 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | 0.2V +/-0.1 |
| | | **-- D/A ID 3 at +3V, AZ=$0000 --** | | | |
| 96 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="3V", direction="-" | | WRITE D/A +3V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 97 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE card AZ off |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 98 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 99 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 100 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="+3V AZ off", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 101 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 102 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 103 | comp_param absorbed | -- | -2 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | -2V +/-0.1 |
| | | **-- AZ=$4000 --** | | | |
| 104 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 105 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$4000", direction="-" | | WRITE card AZ enable |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins="OK", VarMaxs="OK", Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 106 | Wait | SystemSteps.Wait | 200 ms | -- | |
| 107 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 108 | DMM_READ | DmmFunctions.DMM_READ | -- | RetVal -> MEASURED (LocalVar); DisplayName="+3V AZ on", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed |
| 109 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | -- | |
| 110 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | -- | |
| 111 | comp_param absorbed | -- | -0.2 +/- 0.1 on RESULT-END | [1<=X<=1] BULEAN | -0.2V +/-0.1 |
| 112 | InfoMessage | SystemSteps.InfoMessage | Standard results display | -- | call 0 |

## Notes
- Tests 3 voltage levels (+/-9V, +/-6V, +/-3V) each with AZ output disabled ($0000) and enabled ($4000)
- D/A ID 3 = $2FCFE (AZ DIG HND channel)
- AZ card address $1192; $4000 = output enable bit
- Pattern: at each voltage, full-scale output measured with AZ off, attenuated output with AZ on
- Expected gain ratio: AZ off gives ~2/3 of input, AZ on gives ~1/15 of input
- All comp_param use +/-0.1V tolerance (less tight than test 92's +/-0.002V drift measurements)
- Tests 92 and 93 share identical init (steps 1-14)

---

## Test 94 — Azimuth Stabilization Response Speed
## Purpose
Tests COM_VEL_IN input on azimuth stabilization path. Sets D/A channels via YAHAB $00C7 writes, applies voltage steps through AO on J9/27, measures output at J7/40 via DMM, subtracts offset via Math.Sub, and verifies gain via comp_param. Also tests direct DMM_READ with 0V±100mV tolerance.

## Steps: 40 | LocalVars: OFFSET1, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **— Init —** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 2 | screen 50 | (skipped) | NO STOP | | Status display |
| 3 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| | | **— Zero AO + D/A Setup —** | | | |
| 4 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| 5 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="0V" | — | Zero J9/27 |
| 6 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-28", voltage="0V" | — | Zero J9/28 |
| | | **— YAHAB D/A Config —** | | | |
| 7 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="0", direction="-" | | WRITE — AZ OFFSET channel |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="0", direction="-" | | WRITE — AZ DIG HND channel |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write AZ $0000, Measure Offset —** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE — Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 10 | Wait | SystemSteps.Wait | 200 ms | — | |
| 11 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | AZ POS ERR OUT |
| 12 | Wait | SystemSteps.Wait | 200 ms | — | |
| 13 | DMM_READ | DmmFunctions.DMM_READ | — | OFFSET1 → LocalVar; DisplayName="AZ POS ERR OUT", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 14 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| | | **— COM_MIR: Write AZ $8000, Apply -9V —** | | | |
| 15 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$8000", direction="-" | | WRITE — COM_MIR |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 16 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="-9V" | — | |
| 17 | Wait | SystemSteps.Wait | 200 ms | — | |
| 18 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 19 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="-9V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 20 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 21 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 22 | comp_param | MeasurementFunctions.comp_param | nominal=-6.12, tolerance=0.2, variable=RESULT-END | [1≤X≤1] BULEAN | -6.12 ±0.2 |
| | | **— +9V —** | | | |
| 23 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-27", voltage="9V" | — | |
| 24 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 25 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="9V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 26 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 27 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 28 | comp_param | MeasurementFunctions.comp_param | nominal=6.12, tolerance=0.2, variable=RESULT-END | [1≤X≤1] BULEAN | 6.12 ±0.2 |
| | | **— -5V —** | | | |
| 29 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="-5V" | — | |
| 30 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 31 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="-5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 32 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 33 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 34 | comp_param | MeasurementFunctions.comp_param | nominal=-3.4, tolerance=0.1, variable=RESULT-END | [1≤X≤1] BULEAN | -3.4 ±0.1 |
| | | **— +5V —** | | | |
| 35 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="5V" | — | |
| 36 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 37 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 38 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 39 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 40 | comp_param | MeasurementFunctions.comp_param | nominal=3.4, tolerance=0.1, variable=RESULT-END | [1≤X≤1] BULEAN | 3.4 ±0.1 |
| | | **— Reset AZ, Direct DMM_READ —** | | | |
| 41 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE — Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 42 | Wait | SystemSteps.Wait | 200 ms | — | |
| 43 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 44 | DMM_READ | DmmFunctions.DMM_READ | — | RetVal: [-0.1≤X≤0.1] VOLT, DisplayName="AZ POS ERR OUT", Record=1, CompactReport=1, AddCaption2Report=1, MinPhrase="NA" | 0V±100mV |
| 45 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| 46 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **store_mes absorbed**: DMM_READ stores into LocalVar (OFFSET1 or MEASURED) instead of separate store_mes step.
- **comp_param absorbed**: Each comp_param is a separate MeasurementFunctions.comp_param step (NOT absorbed into DMM_READ — it checks RESULT-END from Math.Sub, not the DMM_READ output directly).
- **Operand order**: Math.Sub always: value1=MEASURED, value2=OFFSET1, result=RESULT-END.
- **screen 50 NO STOP**: skipped (status display, no operator action).

---

## Test 95 — Azimuth Force Response Speed
## Purpose
Tests COM_VEL_IN input on azimuth force path (J9/27 and J9/28). Disconnects J5/60, sets D/A channels, applies voltage steps through AO, measures at J5/61, subtracts offset, and verifies gain. Second half tests J5/60 amplifier channel with additional voltage points. Very similar to test 87 (elevation variant).

## Steps: 92 | LocalVars: OFFSET1, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **— Init —** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 2 | screen 50 | (skipped) | NO STOP | | Status display |
| 3 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| | | **— Zero AO + Disconnect —** | | | |
| 4 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="0V" | — | Zero J9/27 |
| 5 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-28", voltage="0V" | — | Zero J9/28 |
| 6 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J5-60" | — | Disconnect J5/60 |
| | | **— YAHAB D/A Config —** | | | |
| 7 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$FCFE", value="0", direction="-" | | WRITE — D/A ID 1 |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="0", direction="-" | | WRITE — D/A ID 4 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write AZ $1000, Measure Offset at J5/61 —** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$1000", direction="-" | | WRITE — Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 10 | Wait | SystemSteps.Wait | 200 ms | — | |
| 11 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | INPUT VEL. AZ |
| 12 | Wait | SystemSteps.Wait | 200 ms | — | |
| 13 | DMM_READ | DmmFunctions.DMM_READ | — | OFFSET1 → LocalVar; DisplayName="INPUT VEL. AZ", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 14 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| | | **— J9/27 at -9V —** | | | |
| 15 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-27", voltage="-9V" | — | |
| 16 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 17 | Wait | SystemSteps.Wait | 400 ms | — | |
| 18 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="-9V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 19 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 20 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 21 | comp_param | MeasurementFunctions.comp_param | nominal=-9, tolerance=0.25, variable=RESULT-END | [1≤X≤1] BULEAN | -9V ±0.25 |
| | | **— J9/27 at +9V —** | | | |
| 22 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-27", voltage="9V" | — | |
| 23 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 24 | Wait | SystemSteps.Wait | 400 ms | — | |
| 25 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="9V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 26 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 27 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 28 | comp_param | MeasurementFunctions.comp_param | nominal=9, tolerance=0.25, variable=RESULT-END | [1≤X≤1] BULEAN | 9V ±0.25 |
| | | **— J9/27 at -5V —** | | | |
| 29 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-27", voltage="-5V" | — | |
| 30 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 31 | Wait | SystemSteps.Wait | 400 ms | — | |
| 32 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="-5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 33 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 34 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 35 | comp_param | MeasurementFunctions.comp_param | nominal=-5, tolerance=0.14, variable=RESULT-END | [1≤X≤1] BULEAN | -5V ±0.14 |
| | | **— J9/27 at +5V —** | | | |
| 36 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-27", voltage="5V" | — | |
| 37 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 38 | Wait | SystemSteps.Wait | 400 ms | — | |
| 39 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 40 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 41 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 42 | comp_param | MeasurementFunctions.comp_param | nominal=5, tolerance=0.14, variable=RESULT-END | [1≤X≤1] BULEAN | 5V ±0.14 |
| | | **— Reset J9/27, Test J9/28 at -9V —** | | | |
| 43 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-27", voltage="0V" | — | Reset J9/27 |
| 44 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-28", voltage="-9V" | — | |
| 45 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 46 | Wait | SystemSteps.Wait | 400 ms | — | |
| 47 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="J28 -9V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 48 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 49 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 50 | comp_param | MeasurementFunctions.comp_param | nominal=9, tolerance=0.25, variable=RESULT-END | [1≤X≤1] BULEAN | 9V ±0.25 |
| | | **— J9/28 at +9V —** | | | |
| 51 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-28", voltage="9V" | — | |
| 52 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 53 | Wait | SystemSteps.Wait | 400 ms | — | |
| 54 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="J28 +9V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 55 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 56 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 57 | comp_param | MeasurementFunctions.comp_param | nominal=-9, tolerance=0.25, variable=RESULT-END | [1≤X≤1] BULEAN | -9V ±0.25 |
| | | **— J9/28 at -5V —** | | | |
| 58 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-28", voltage="-5V" | — | |
| 59 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 60 | Wait | SystemSteps.Wait | 400 ms | — | |
| 61 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="J28 -5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 62 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 63 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 64 | comp_param | MeasurementFunctions.comp_param | nominal=5, tolerance=0.14, variable=RESULT-END | [1≤X≤1] BULEAN | 5V ±0.14 |
| | | **— J9/28 at +5V —** | | | |
| 65 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J9-28", voltage="5V" | — | |
| 66 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 67 | Wait | SystemSteps.Wait | 400 ms | — | |
| 68 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="J28 +5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 69 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 70 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 71 | comp_param | MeasurementFunctions.comp_param | nominal=-5, tolerance=0.14, variable=RESULT-END | [1≤X≤1] BULEAN | -5V ±0.14 |
| | | **— Disconnect AO, Reconnect J5/60 —** | | | |
| 72 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J9-27" | — | |
| 73 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J9-28" | — | |
| 74 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J5-60", voltage="0V" | — | |
| | | **— J5/60 Amplifier: Read Offset (no tolerance) —** | | | |
| 75 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J5-60", voltage="0V" | — | |
| 76 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 77 | Wait | SystemSteps.Wait | 500 ms | — | |
| 78 | DMM_READ | DmmFunctions.DMM_READ | — | OFFSET1 → LocalVar; DisplayName="J60 offset", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; no tolerance |
| 79 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| | | **— J5/60 at -5V —** | | | |
| 80 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J5-60", voltage="-5V" | — | |
| 81 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 82 | Wait | SystemSteps.Wait | 400 ms | — | |
| 83 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="J60 -5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 84 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 85 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 86 | comp_param | MeasurementFunctions.comp_param | nominal=-7.5, tolerance=0.15, variable=RESULT-END | [1≤X≤1] BULEAN | -7.5 ±0.15 |
| | | **— J5/60 at +5V —** | | | |
| 87 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J5-60", voltage="5V" | — | |
| 88 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 89 | Wait | SystemSteps.Wait | 400 ms | — | |
| 90 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="J60 +5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 91 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 92 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 93 | comp_param | MeasurementFunctions.comp_param | nominal=7.5, tolerance=0.15, variable=RESULT-END | [1≤X≤1] BULEAN | 7.5 ±0.15 |
| | | **— J5/60 at +2.5V —** | | | |
| 94 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J5-60", voltage="2.5" | — | |
| 95 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 96 | Wait | SystemSteps.Wait | 400 ms | — | |
| 97 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="J60 +2.5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 98 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 99 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 100 | comp_param | MeasurementFunctions.comp_param | nominal=3.75, tolerance=0.1, variable=RESULT-END | [1≤X≤1] BULEAN | 3.75 ±0.1 |
| | | **— J5/60 at -2.5V —** | | | |
| 101 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J5-60", voltage="-2.5" | — | |
| 102 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 103 | Wait | SystemSteps.Wait | 400 ms | — | |
| 104 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="J60 -2.5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 105 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 106 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 107 | comp_param | MeasurementFunctions.comp_param | nominal=-3.75, tolerance=0.1, variable=RESULT-END | [1≤X≤1] BULEAN | -3.75 ±0.1 |
| | | **— Reset + Final Check —** | | | |
| 108 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE — Reset AZ card |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 109 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J5-60", voltage="0V" | — | |
| 110 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 111 | Wait | SystemSteps.Wait | 200 ms | — | |
| 112 | DMM_READ | DmmFunctions.DMM_READ | — | OFFSET1 → LocalVar; DisplayName="J60 final", Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; no tolerance |
| 113 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| | | **— J5/60 at +5V (final gain check) —** | | | |
| 114 | AO_SET | AnalogOutputFunctions.AO_SET | channel="J5-60", voltage="5V" | — | |
| 115 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 116 | Wait | SystemSteps.Wait | 400 ms | — | |
| 117 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="J60 final +5V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 118 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 119 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 120 | comp_param | MeasurementFunctions.comp_param | nominal=5, tolerance=0.1, variable=RESULT-END | [1≤X≤1] BULEAN | 5V ±0.1 |
| | | **— Cleanup —** | | | |
| 121 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J9-27" | — | |
| 122 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J9-28" | — | |
| 123 | DCON_AO_DC | AnalogOutputFunctions.DCON_AO_DC | channel="J5-60" | — | |
| 124 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **store_mes absorbed**: DMM_READ stores into LocalVar (OFFSET1 or MEASURED) instead of separate store_mes step.
- **comp_param**: Separate MeasurementFunctions.comp_param step checking RESULT-END.
- **Operand order**: Math.Sub always: value1=MEASURED, value2=OFFSET1, result=RESULT-END.
- **screen 50 NO STOP**: skipped.
- **store_mes line 108 (TXT)**: no tolerance specified — DMM_READ output has no criteria (record only).

---

## Test 96 — Azimuth Counter Offset
## Purpose
Tests COUNT_ROT_AZ input by writing D/A values via YAHAB $00C7, measuring output at J5/61, subtracting offset, and verifying gain with comp_param. Tests 6 voltage points: +/-9V, +/-6V, +/-3V.

## Steps: 40 | LocalVars: OFFSET1, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **— Init —** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 2 | screen 50 | (skipped) | NO STOP | | Status display |
| 3 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| | | **— Write AZ $0000, Setup D/A ID 4 —** | | | |
| 4 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE — Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— D/A ID 4: write 0V, measure offset —** | | | |
| 5 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="0V", direction="-" | | WRITE — D/A ID 4 at 0V |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 6 | Wait | SystemSteps.Wait | 200 ms | — | |
| 7 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 8 | DMM_READ | DmmFunctions.DMM_READ | — | OFFSET1 → LocalVar; DisplayName="COUNT_ROT_AZ offset", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 9 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| | | **— D/A at -9V —** | | | |
| 10 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="-9V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 11 | Wait | SystemSteps.Wait | 200 ms | — | |
| 12 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 13 | Wait | SystemSteps.Wait | 500 ms | — | |
| 14 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="-9V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 15 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 16 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 17 | comp_param | MeasurementFunctions.comp_param | nominal=9, tolerance=0.3, variable=RESULT-END | [1≤X≤1] BULEAN | 9V ±0.3 |
| | | **— D/A at +9V —** | | | |
| 18 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="9V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 19 | Wait | SystemSteps.Wait | 200 ms | — | |
| 20 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 21 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="9V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 22 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 23 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 24 | comp_param | MeasurementFunctions.comp_param | nominal=-9, tolerance=0.3, variable=RESULT-END | [1≤X≤1] BULEAN | -9V ±0.3 |
| | | **— D/A at -6V —** | | | |
| 25 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="-6V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 26 | Wait | SystemSteps.Wait | 200 ms | — | |
| 27 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 28 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="-6V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 29 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 30 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 31 | comp_param | MeasurementFunctions.comp_param | nominal=6, tolerance=0.2, variable=RESULT-END | [1≤X≤1] BULEAN | 6V ±0.2 |
| | | **— D/A at +6V —** | | | |
| 32 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="6V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 33 | Wait | SystemSteps.Wait | 200 ms | — | |
| 34 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 35 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="6V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 36 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 37 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 38 | comp_param | MeasurementFunctions.comp_param | nominal=-6, tolerance=0.2, variable=RESULT-END | [1≤X≤1] BULEAN | -6V ±0.2 |
| | | **— D/A at -3V —** | | | |
| 39 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="-3V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 40 | Wait | SystemSteps.Wait | 200 ms | — | |
| 41 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 42 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="-3V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 43 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 44 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 45 | comp_param | MeasurementFunctions.comp_param | nominal=3, tolerance=0.1, variable=RESULT-END | [1≤X≤1] BULEAN | 3V ±0.1 |
| | | **— D/A at +3V —** | | | |
| 46 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="3V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 47 | Wait | SystemSteps.Wait | 200 ms | — | |
| 48 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 49 | DMM_READ | DmmFunctions.DMM_READ | — | MEASURED → LocalVar; DisplayName="3V", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 50 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-61", pin2="J4-28GND" | — | |
| 51 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET1, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET1 |
| 52 | comp_param | MeasurementFunctions.comp_param | nominal=-3, tolerance=0.1, variable=RESULT-END | [1≤X≤1] BULEAN | -3V ±0.1 |
| 53 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **store_mes absorbed**: DMM_READ stores into LocalVar (OFFSET1 or MEASURED).
- **comp_param**: Separate step checking RESULT-END from Math.Sub.
- **Operand order**: Math.Sub always: value1=MEASURED, value2=OFFSET1, result=RESULT-END.
- **screen 50 NO STOP**: skipped.

---

## Test 97 — Azimuth Force Mode Error 2
## Purpose
Tests AZ_STB_POS_ERR input path. Writes D/A values via $00C7 and $00C5, reads A/D via $00C6 into OFFSET2/MEASURED, subtracts offset via Math.Sub, then checks result with tst (GetValue) against voltage tolerances. Uses A/D read (not DMM) for measurement. 6 voltage points: +/-9V, +/-6V, +/-3V.

## Steps: 42 | LocalVars: OFFSET2, MEASURED, RESULT-END | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **— Init —** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 2 | screen 50 | (skipped) | NO STOP | | Status display |
| 3 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| | | **— Zero AO + D/A Setup —** | | | |
| 4 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="0V" | — | Zero J9/27 |
| 5 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-28", voltage="0V" | — | Zero J9/28 |
| | | **— YAHAB D/A Config —** | | | |
| 6 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$FCFE", value="0", direction="-" | | WRITE — D/A ID 1 |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 7 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$3FCFE", value="0", direction="-" | | WRITE — D/A ID 4 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Write AZ $0020, Read A/D Offset —** | | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0020", direction="-" | | WRITE — Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 9 | Wait | SystemSteps.Wait | 200 ms | — | |
| 10 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0F20", direction="-" | | WRITE — Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 11 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4049", value="-", direction="OFFSET2" | | READ A/D (S21) → OFFSET2 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | LocalVar→OFFSET2, Record=1, CompactReport=1 | | |
| | | **— D/A ID 1 at -9V —** | | | |
| 12 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$FCFE", value="-9V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 13 | Wait | SystemSteps.Wait | 200 ms | — | |
| 14 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0F20", direction="-" | | WRITE — Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 15 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4049", value="-", direction="MEASURED" | | READ A/D (S21) → MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | LocalVar→MEASURED, Record=1, CompactReport=1 | | |
| 16 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET2, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET2 |
| 17 | GetValue | SystemSteps.Math.GetValue | variable=RESULT-END | [4≤X≤4.2] VOLT | tst absorbed; tolerance 4.095V |
| | | **— D/A ID 1 at +9V —** | | | |
| 18 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$FCFE", value="9V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 19 | Wait | SystemSteps.Wait | 200 ms | — | |
| 20 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0F20", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 21 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4049", value="-", direction="MEASURED" | | READ A/D → MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | LocalVar→MEASURED, Record=1, CompactReport=1 | | |
| 22 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET2, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET2 |
| 23 | GetValue | SystemSteps.Math.GetValue | variable=RESULT-END | [-4.2≤X≤-4] VOLT | tst absorbed; tolerance -4.095V |
| | | **— D/A ID 1 at -6V —** | | | |
| 24 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$FCFE", value="-6V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 25 | Wait | SystemSteps.Wait | 200 ms | — | |
| 26 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0F20", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 27 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4049", value="-", direction="MEASURED" | | READ A/D → MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | LocalVar→MEASURED, Record=1, CompactReport=1 | | |
| 28 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET2, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET2 |
| 29 | GetValue | SystemSteps.Math.GetValue | variable=RESULT-END | [2.68≤X≤2.78] VOLT | tst absorbed; tolerance 2.73V |
| | | **— D/A ID 1 at +6V —** | | | |
| 30 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$FCFE", value="6V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 31 | Wait | SystemSteps.Wait | 200 ms | — | |
| 32 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0F20", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 33 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4049", value="-", direction="MEASURED" | | READ A/D → MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | LocalVar→MEASURED, Record=1, CompactReport=1 | | |
| 34 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET2, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET2 |
| 35 | GetValue | SystemSteps.Math.GetValue | variable=RESULT-END | [-2.78≤X≤-2.68] VOLT | tst absorbed; tolerance -2.73V |
| | | **— D/A ID 1 at -3V —** | | | |
| 36 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$FCFE", value="-3V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 37 | Wait | SystemSteps.Wait | 200 ms | — | |
| 38 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0F20", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 39 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4049", value="-", direction="MEASURED" | | READ A/D → MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | LocalVar→MEASURED, Record=1, CompactReport=1 | | |
| 40 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET2, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET2 |
| 41 | GetValue | SystemSteps.Math.GetValue | variable=RESULT-END | [1.32≤X≤1.42] VOLT | tst absorbed; tolerance 1.37V |
| | | **— D/A ID 1 at +3V —** | | | |
| 42 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$FCFE", value="3V", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 43 | Wait | SystemSteps.Wait | 200 ms | — | |
| 44 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0F20", direction="-" | | WRITE |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 45 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C6", address="$4049", value="-", direction="MEASURED" | | READ A/D → MEASURED |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | LocalVar→MEASURED, Record=1, CompactReport=1 | | |
| 46 | Math.Sub | SystemSteps.Math | value1=MEASURED, value2=OFFSET2, result=RESULT-END | RESULT-END → LocalVar | MEASURED - OFFSET2 |
| 47 | GetValue | SystemSteps.Math.GetValue | variable=RESULT-END | [-1.42≤X≤-1.32] VOLT | tst absorbed; tolerance -1.37V |
| 48 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **tst absorbed**: Each `tst |RESULT-END| |tolerance` becomes GetValue with VarMins/VarMaxs from tolerance_mapping.json.
- **$00C6 = READ A/D**: direction="OFFSET2" or "MEASURED" links Row 3 output to LocalVar.
- **$00C7 = WRITE D/A**: Even though $00C7 looks like an odd number, it IS a write command (writes to D/A converter). direction="-" confirms write mode.
- **Operand order**: Math.Sub always: value1=MEASURED, value2=OFFSET2, result=RESULT-END.

---

## Test 98 — Azimuth Resolver
## Purpose
Tests azimuth position loop with resolver. Connects resolver simulator (RO-01) to J3/19;21, sets up scope on J2/48, applies resolver angle changes, and reads peak voltages with SCOP-READ. Uses both DMM (for initial offset) and oscilloscope (for transient response) measurements.

## Steps: 43 | LocalVars: OFFSET1 | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **— Init —** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 2 | screen 50 | (skipped) | NO STOP | | Status display |
| 3 | DMM_SETUP | DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | — | |
| | | **— Zero AO + D/A Setup —** | | | |
| 4 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-27", voltage="0V" | — | Zero J9/27 |
| 5 | CON_AO_DC | AnalogOutputFunctions.CON_AO_DC | channel="J9-28", voltage="0V" | — | Zero J9/28 |
| | | **— YAHAB D/A + Card Setup —** | | | |
| 6 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$33FBF", value="0", direction="-" | | WRITE — AZ OFFSET channel |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 7 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$2FCFE", value="0", direction="-" | | WRITE — AZ DIG HND channel |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE — Write to card AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 9 | Wait | SystemSteps.Wait | 200 ms | — | |
| | | **— DMM Offset Measurement —** | | | |
| 10 | CON_MAT | MatrixFunctions.CON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | AZ POS ERR OUT |
| 11 | Wait | SystemSteps.Wait | 200 ms | — | |
| 12 | DMM_READ | DmmFunctions.DMM_READ | — | OFFSET1 → LocalVar; DisplayName="AZ POS ERR OUT", [-0.1≤X≤0.1] VOLT, Record=1, CompactReport=1, MinPhrase="NA" | store_mes absorbed; 0V±100mV |
| 13 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J7-40", pin2="J4-28GND" | — | |
| | | **— Connect Resolver —** | | | |
| 14 | CON | MatrixFunctions.CON | pin="J9-01(SR" | — | Connect Vref to RESOLVER |
| 15 | CON | MatrixFunctions.CON | pin="J9-02(SR" | — | |
| 16 | CON_VREF | PowerSupplyFunctions.CON_VREF | param1="RO-01", param2="REF EXTERN", param3="1" | — | Resolver channel 3 |
| 17 | Wait | SystemSteps.Wait | 200 ms | — | |
| 18 | CON_RO | ResolverFunctions.CON_RO | param1="RO-01", param2="J3-19;21" | — | |
| 19 | Wait | SystemSteps.Wait | 1 s | — | |
| 20 | RO_SET | PowerSupplyFunctions.RO_SET | param1="RO-01", param2="11.8V", param3="0" | — | |
| | | **— YAHAB Write D/A + Card Config —** | | | |
| 21 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C7", address="$FCFE", value="$0000", direction="-" | | WRITE — D/A ID 1 |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 22 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0D00", direction="-" | | WRITE — Write to AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 23 | Wait | SystemSteps.Wait | 1 s | — | |
| 24 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$0000", direction="-" | | WRITE — Write to AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 25 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1196", value="$0047", direction="-" | | WRITE — Write to C_AMP |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 26 | CON | MatrixFunctions.CON | pin="J3-24-45" | — | |
| 27 | Wait | SystemSteps.Wait | 1 s | — | |
| | | **— Scope Setup + Positive Measurement —** | | | |
| 28 | CON_MAT | MatrixFunctions.CON_MAT | device="SCOP-CH1", pin1="J2-48", pin2="J4-16GND" | — | |
| 29 | RO_SET | PowerSupplyFunctions.RO_SET | param1="RO-01", param2="11.8V", param3="0" | — | |
| 30 | SCOP_SETUP | ScopeFunctions.SCOP_SETUP | channel="SCOP-CH1", vdiv="16V", timebase="0.06", coupling="DC" | — | |
| 31 | Wait | SystemSteps.Wait | 3 s | — | |
| 32 | START_SCOP | ScopeFunctions.START_SCOP | channel="SCOP-CH1", level="-4", slope="POSITIVE" | — | |
| 33 | START_SCOP | ScopeFunctions.START_SCOP | channel="SCOP-CH1", level="4", slope="POSITIVE" | — | |
| 34 | Wait | SystemSteps.Wait | 1 s | — | |
| 35 | RO_SET | PowerSupplyFunctions.RO_SET | param1="RO-01", param2="11.8V", param3="30" | — | Rotate 30 deg |
| 36 | Wait | SystemSteps.Wait | 1 s | — | |
| 37 | SCOP_READ | ScopeFunctions.SCOP_READ | channel="SCOP-CH1", param="VTOP", count="5", edge="POSITIVE" | RetVal: [5≤X≤7] VOLT, DisplayName="Resolver positive", Record=1, CompactReport=1, MinPhrase="NA" | 6V(RESOLV) |
| | | **— Negative Measurement —** | | | |
| 38 | Wait | SystemSteps.Wait | 2 s | — | |
| 39 | START_SCOP | ScopeFunctions.START_SCOP | channel="SCOP-CH1", level="4", slope="NEGATIVE" | — | |
| 40 | START_SCOP | ScopeFunctions.START_SCOP | channel="SCOP-CH1", level="-4", slope="NEGATIVE" | — | |
| 41 | Wait | SystemSteps.Wait | 1 s | — | |
| 42 | RO_SET | PowerSupplyFunctions.RO_SET | param1="RO-01", param2="11.8V", param3="0" | — | Return to 0 deg |
| 43 | Wait | SystemSteps.Wait | 1 s | — | |
| 44 | SCOP_READ | ScopeFunctions.SCOP_READ | channel="SCOP-CH1", param="VBASE", count="-5", edge="NEGATIVE" | RetVal: [-7≤X≤-5] VOLT, DisplayName="Resolver negative", Record=1, CompactReport=1, MinPhrase="NA" | -6V(RESOLV |
| | | **— Cleanup —** | | | |
| 45 | DISCON_MAT | MatrixFunctions.DISCON_MAT | device="SCOP-CH1", pin1="J2-48", pin2="J4-16GND" | — | |
| 46 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1196", value="$0000", direction="-" | | WRITE — Reset C_AMP |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 47 | DISCON | MatrixFunctions.DISCON | pin="J3-24-45" | — | |
| 48 | RO_SET | PowerSupplyFunctions.RO_SET | param1="RO-01", param2="11.8V", param3="0" | — | |
| 49 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **SCOP-READ** mapped to ScopeFunctions.SCOP_READ; **START-SCOP** mapped to ScopeFunctions.START_SCOP.
- **6V(RESOLV)** tolerance: [5, 7] VOLT (index 323).
- **-6V(RESOLV** tolerance: [-7, -5] VOLT (index 324) — note truncated name in TXT.
- **CON_VREF** → PowerSupplyFunctions (not AnalogOutputFunctions).
- **CON_RO** → ResolverFunctions.
- **store_mes absorbed**: DMM_READ stores OFFSET1 into LocalVar.
- **screen 50 NO STOP**: skipped.

---

## Test 99 — Azimuth Card Discrete
## Purpose
Tests azimuth card ($1192) discrete register operations. Writes patterns via $00C5, reads back via $00C4 with HEX criteria, sends RESET via $00D5 on I/O_INT port $1980, waits 25s, then verifies cleared state. Includes IdrClrFlg/idr reinit after reset.

## Steps: 18 | LocalVars: none | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **— Init —** | | | |
| 1 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | Init |
| 2 | screen 50 | (skipped) | NO STOP | | Status display |
| | | **— Write AZ $5028 + Read Back —** | | | |
| 3 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$5028", direction="-" | | WRITE — Write to AZ |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 4 | Wait | SystemSteps.Wait | 400 ms | — | |
| 5 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1192", value="$00FF", direction="-" | | READ — Read from AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins=$39, VarMaxs=$39, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarComparisonTypes=1, VarMins=$39, VarMaxs=$39, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— Write AZ $A042 + Read Back —** | | | |
| 6 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1192", value="$A042", direction="-" | | WRITE — Write to AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 7 | Wait | SystemSteps.Wait | 400 ms | — | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1192", value="$00FF", direction="-" | | READ — Read from AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins=$C6, VarMaxs=$C6, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarComparisonTypes=1, VarMins=$C6, VarMaxs=$C6, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— RESET via I/O_INT —** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="$0100", direction="-" | | WRITE — Sent RESET |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 10 | Wait | SystemSteps.Wait | 1 s | — | |
| 11 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="0", direction="-" | | WRITE — Clear RESET |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 12 | Wait | SystemSteps.Wait | 25 s | — | Wait for reset |
| | | **— Read AZ After Reset —** | | | |
| 13 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1192", value="$00FF", direction="-" | | READ — Read from AZ |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins=$0000, VarMaxs=$0000, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarComparisonTypes=1, VarMins=$0000, VarMaxs=$0000, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— Reinit After Reset —** | | | |
| 14 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="Exit voltage", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 15 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 16 | idr | SystemFunctions.idr | arg1="Exit voltage", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 17 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 18 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **$00C4 READ with mask $00FF**: reads register and masks with $00FF. Expected hex values ($39, $C6, $0000) go on BOTH Row 2 (Status string match) and Row 3 (Value with HEX unit).
- **$00D5 WRITE**: I/O_INT port write for hardware RESET.
- **25 second wait**: required for hardware reset cycle.
- **IdrClrFlg + idr**: re-initialization after hardware reset. Hebrew "Exit voltage" translated from TXT.
- **screen 50 NO STOP**: skipped.

---

## Test 100 — Current Amplifier Discrete
## Purpose
Tests current amplifier card ($1196) discrete register operations. Reads via $00C4 with MASK absorption, writes via $00C5, sends RESET via $00D5 on I/O_INT port $1980, waits 25s, verifies cleared state. Includes IdrClrFlg/idr reinit.

## Steps: 20 | LocalVars: none | Flow Control: none

| Pos | Function | Class.Method | Inputs | Output / Criteria | Remark |
|-----|----------|-------------|--------|-------------------|--------|
| | | **— Init —** | | | |
| 1 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="Exit voltage", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 2 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 3 | idr | SystemFunctions.idr | arg1="Exit voltage", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 4 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 5 | screen 50 | (skipped) | NO STOP | | Status display |
| | | **— Digital Test: Read C_AMP, Write $0047 —** | | | |
| 6 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1196", value="$00FF", direction="-" | | READ — Read from C_AMP (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden: Record=0, CompactReport=0, VarVisible=0 | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins=$E, VarMaxs=$E, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarComparisonTypes=1, VarMins=$E, VarMaxs=$E, unit=HEX, Record=1, CompactReport=1 | | |
| 7 | Wait | SystemSteps.Wait | 200 ms | — | |
| 8 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1196", value="$0047", direction="-" | | WRITE — Write to C_AMP |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— Read C_AMP Again, Write $0000 —** | | | |
| 9 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1196", value="$00FF", direction="-" | | READ — Read from C_AMP (MASK absorbed) |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins=$F3, VarMaxs=$F3, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarComparisonTypes=1, VarMins=$F3, VarMaxs=$F3, unit=HEX, Record=1, CompactReport=1 | | |
| 10 | Wait | SystemSteps.Wait | 200 ms | — | |
| 11 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C5", address="$1196", value="$0000", direction="-" | | WRITE — Write to C_AMP |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| | | **— RESET via I/O_INT —** | | | |
| 12 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="$0100", direction="-" | | WRITE — Sent RESET |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 13 | Wait | SystemSteps.Wait | 1 s | — | |
| 14 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00D5", address="$1980", value="0", direction="-" | | WRITE — Clear RESET |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, OK, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | hidden (write) | | |
| 15 | Wait | SystemSteps.Wait | 25 s | — | Wait for reset |
| | | **— Read C_AMP After Reset —** | | | |
| 16 | TST_YAHAB | YahabFunctions.TST_YAHAB | command="$00C4", address="$1196", value="$00F0", direction="-" | | READ — Read from C_AMP |
| | | ↳ Row 1: YahabResult | hidden | | |
| | | ↳ Row 2: Status (String) | VarComparisonTypes=1, VarMins=$0000, VarMaxs=$0000, Record=1, CompactReport=1 | | |
| | | ↳ Row 3: Value (Double) | VarComparisonTypes=1, VarMins=$0000, VarMaxs=$0000, unit=HEX, Record=1, CompactReport=1 | | |
| | | **— Reinit After Reset —** | | | |
| 17 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="Exit voltage", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 18 | IdrClrFlg | SystemFunctions.IdrClrFlg | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 19 | idr | SystemFunctions.idr | arg1="Exit voltage", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 20 | idr | SystemFunctions.idr | arg1="A :Init", arg2="EMPTY", arg3="EMPTY", arg4="EMPTY" | — | |
| 21 | InfoMessage | MessagesBoxes.InfoMessage | caption="Standard results", body="Standard results display" | — | call UNCOND 0 |

## Notes
- **MASK absorbed**: `set |MASK |$00FF` absorbed directly into TST_YAHAB value param. Two occurrences, same value → absorb both.
- **$00C4 READ**: Expected hex values ($E, $F3, $0000) on Row 2 (Status) AND Row 3 (Value/HEX).
- **$00D5 WRITE**: I/O_INT port write for hardware RESET.
- **Note on mask value change**: Final read uses $00F0 (not $00FF) — different mask for post-reset check.
- **IdrClrFlg + idr at start AND end**: This test starts with reinit (not just `idr`). Hebrew "Exit voltage" translated.
- **screen 50 NO STOP**: skipped.

---

## Test 102 -- Battery Test

**Purpose:** Test RTC (Real-Time Clock) battery on YAHAB card -- writes time values, waits 180 seconds with power off, then reads back to verify RTC retained data.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init |
| 2 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $0022 | $0004 | 0 | OK | Write to RTC | WRITE (direction=0) |
| 3 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $0000 | $0060 | 0 | OK | 1/100 sec | WRITE |
| 4 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $0002 | $0001 | 0 | OK | HOUR | WRITE |
| 5 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $0004 | $0020 | 0 | OK | MIN. | WRITE |
| 6 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $0006 | $0037 | 0 | OK | SEC. | WRITE |
| 7 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $0022 | $000C | 0 | OK | Write | WRITE |
| 8 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | delay MIL 500 |
| 9 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 10 | DLL | MASHA_Wrapper | idr | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 11 | SystemSteps | Wait | -- | 180000 | -- | -- | -- | -- | | delay SEC 180 |
| 12 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 13 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 14 | DLL | MASHA_Wrapper | TST_YAHAB | $00D4 | $0000 | $00FF | 0 | OK | Read from RTC, 1/100 sec | READ (cmd=$00D4, direction=0) |
| 15 | DLL | MASHA_Wrapper | TST_YAHAB | $00D4 | $0004 | $00FF | 0 | $24 | MIN. | READ, tol: $24 (lower=$24, upper=$25, HEX) |
| 16 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**TST_YAHAB Output Rows:** Steps 2-7, 14-15 each produce 3 output rows (Status, CompareResult, YahabResult).
- Steps 2-7: WRITE mode -- YahabResult hidden, Status OK
- Step 14: READ mode -- result OK (always pass)
- Step 15: READ mode -- YahabResult has VarMins=$24, VarMaxs=$25, units=HEX

**LocalVars:** None

**Notes:**
- $00D5 = write to CPU2 card, $00D4 = read from CPU2 card
- 180-second delay simulates power loss to test battery backup of RTC
- Tolerance $24: lower=$24, upper=$25, units=HEX

---

---

## Test 103 -- DAC7 Line Test

**Purpose:** Test DAC7 (Digital-to-Analog Converter channel 7) bit accuracy -- writes +9V and -9V via DAC, reads back via A/D, verifies with comp_param. Also verifies +10V reference.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init |
| 2 | DLL | MASHA_Wrapper | DMM_SETUP | VDC | AUTO-DMM | MID | | -- | | |
| 3 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $2F3FB | 9V | - | OK | DAC BIT, MEASURE DAC7 | WRITE ($00C7, direction=-) |
| 4 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 5 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4079 | - | MEASURED | OK | READ FROM S24 (A/D) | READ ($00C6, direction=MEASURED -> GlobalVar) |
| 6 | -- | -- | comp_param | -4.5 | TOL +/- | 0.13 | MEASURED | PASS | | Absorbed: check MEASURED in [-4.63, -4.37] on step 5 |
| 7 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $2F3FB | -9V | - | OK | | WRITE |
| 8 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 9 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4079 | - | MEASURED | OK | READ FROM S24 (A/D) | READ |
| 10 | -- | -- | comp_param | 4.5 | TOL +/- | 0.13 | MEASURED | PASS | | Absorbed: check MEASURED in [4.37, 4.63] on step 9 |
| 11 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4088 | - | MEASURED | OK | +10V REF, READ FROM S9(A/D) | READ |
| 12 | -- | -- | comp_param | -5 | TOL +/- | 0.15 | MEASURED | PASS | | Absorbed: check MEASURED in [-5.15, -4.85] on step 11 |
| 13 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**comp_param Absorption:**
- Step 6 absorbed into step 5: YahabResult row gets VarMins=1, VarMaxs=1, units=BULEAN (PASS). Actual range [-4.63, -4.37] computed inside wrapper.
- Step 10 absorbed into step 9: VarMins=1, VarMaxs=1 (PASS). Range [4.37, 4.63].
- Step 12 absorbed into step 11: VarMins=1, VarMaxs=1 (PASS). Range [-5.15, -4.85].

**TST_YAHAB Output Rows:** Steps 3, 5, 7, 9, 11 each produce 3 rows. READ steps (5, 9, 11) have comp_param absorbed.

**LocalVars:** MEASURED

**Notes:**
- $00C7 = write to D/A (CPU1 side), $00C6 = read from A/D (CPU1 side)
- DAC7 outputs 9V, A/D reads ~4.5V (voltage divider)

---

---

## Test 104 -- Azimuth Force Mode Error 3

**Purpose:** Azimuth servo loop test with resolver feedback -- measures position error output voltage for different resolver excitation inputs, calculates gain via offset subtraction and division.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init |
| 2 | DLL | MASHA_Wrapper | DMM_SETUP | VDC | AUTO-DMM | MID | | -- | | |
| 3 | DLL | MASHA_Wrapper | DMM_SETUP | VDC | AUTO-DMM | MID | | -- | Reset voltages | |
| 4 | DLL | MASHA_Wrapper | CON_AO_DC | J9-27 | 0V | | | -- | | Pin cleaned: A-J9/27 -> J9-27 |
| 5 | DLL | MASHA_Wrapper | CON_AO_DC | J9-28 | 0V | | | -- | | Pin cleaned: A-J9/28 -> J9-28 |
| 6 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $33FBF | 0 | - | OK | AZ OFFSET channel | WRITE |
| 7 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $2FCFE | 0 | - | OK | AZ DIG HND channel | WRITE |
| 8 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1192 | $0000 | - | OK | Write to card AZ | WRITE |
| 9 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 10 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | J7-40 | J4-28GND | | -- | AZ POS ERR OUT | |
| 11 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 12 | DLL | MASHA_Wrapper | store_mes | dmm-1 | 1 | 0 | OFFSET1 | 0V+/-100mV | | Absorbed: DMM_READ -> OFFSET1, tol: -0.1 to 0.1 VOLT |
| 13 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | J7-40 | J4-28GND | | -- | | |
| 14 | DLL | MASHA_Wrapper | CON | J9-01 | | | | -- | Connect Vref to RESOLVER | Pin cleaned: A-J9/01(SR -> J9-01 |
| 15 | DLL | MASHA_Wrapper | CON | J9-02 | | | | -- | | Pin cleaned: A-J9/02(SR -> J9-02 |
| 16 | DLL | MASHA_Wrapper | CON_VREF | RO-01 | REF EXTERN | 1 | | -- | Resolver channel 3 | |
| 17 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 18 | DLL | MASHA_Wrapper | CON_RO | RO-01 | J3-19;21 | | | -- | | Pin cleaned: A-J3/19;21 -> J3-19;21 |
| 19 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 20 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 0 | | -- | | |
| 21 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $FCFE | 0 | - | OK | AZ STB POS ERR channel | WRITE |
| 22 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1192 | $0D00 | - | OK | Write to AZ | WRITE |
| 23 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 24 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4049 | - | OFFSET1 | OK | Read A/D (S21) | READ -> OFFSET1 |
| 25 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4049 | - | OFFSET1 | OK | | READ -> OFFSET1 (second read) |
| 26 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $FCFE | 1.5V | - | OK | AZ STB POS ERR channel | WRITE |
| 27 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 28 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4049 | - | MEASURED | OK | Read A/D (S21) | READ -> MEASURED |
| 29 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET1 | MEASURED | | -- | | calculate minus |
| 30 | SystemSteps | Math.Div | -- | MEASURED | -0.465 | RESULT-END | | -- | | calculate divide |
| 31 | SystemSteps | GetValue | -- | RESULT-END | | | | 8.1+/-0.2V | | tst: lower=7.9, upper=8.3, VOLT |
| 32 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $FCFE | -1.5V | - | OK | AZ STB POS ERR channel | WRITE |
| 33 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 34 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $4049 | - | MEASURED | OK | Read A/D (S21) | READ -> MEASURED |
| 35 | SystemSteps | Math.Sub | -- | MEASURED | OFFSET1 | MEASURED | | -- | | calculate minus |
| 36 | SystemSteps | Math.Div | -- | MEASURED | -0.465 | RESULT-END | | -- | | calculate divide |
| 37 | SystemSteps | GetValue | -- | RESULT-END | | | | -8.1+/-0.2V | | tst: lower=-8.3, upper=-7.9, VOLT |
| 38 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**store_mes (step 12):** Absorbed into DMM_READ. Reads DMM-1 and stores result in OFFSET1. Output row: DisplayName="AZ POS ERR OUT", VarMins=-0.1, VarMaxs=0.1, units=VOLT, Record=1, CompactReport=1, MinPhrase="NA".

**LocalVars:** OFFSET1, MEASURED, RESULT-END

**Notes:**
- store_mes reads DMM (mode=1, count=0) and stores value into OFFSET1 variable
- Gain calculation: (MEASURED - OFFSET1) / -0.465 should be ~8.1V for +1.5V input, ~-8.1V for -1.5V input
- Tolerance 8.1+/-0.2V: lower=7.9, upper=8.3, VOLT
- Tolerance -8.1+/-0.2V: lower=-8.3, upper=-7.9, VOLT
- Tolerance 0V+/-100mV: lower=-0.1, upper=0.1, VOLT

---

---

## Test 105 -- Initialization (AZ Servo Loop Setup)

**Purpose:** Azimuth servo test setup with scope and counter measurements for angular velocity response -- resolver-driven, includes scope waveform capture and timer/counter period measurements.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init |
| 2 | InfoMessage | SubTest | -- | 59 | 1 | 0 | | -- | AZ position loop test | call UNCOND sub 59 |
| 3 | DLL | MASHA_Wrapper | CON | J9-01 | | | | -- | Connect Vref to RESOLVER | Pin: A-J9/01(SR -> J9-01 |
| 4 | DLL | MASHA_Wrapper | CON | J9-02 | | | | -- | | Pin: A-J9/02(SR -> J9-02 |
| 5 | DLL | MASHA_Wrapper | CON_VREF | RO-01 | REF EXTERN | 1 | | -- | Resolver channel 3 | |
| 6 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 7 | DLL | MASHA_Wrapper | CON_RO | RO-01 | J3-19;21 | | | -- | | Pin: A-J3/19;21 -> J3-19;21 |
| 8 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 9 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 0 | | -- | | |
| 10 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $FCFE | $0000 | - | OK | AZ STB POS ERR channel | WRITE |
| 11 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1192 | $0D00 | - | OK | Write to AZ | WRITE |
| 12 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 13 | DLL | MASHA_Wrapper | CON | J9-01 | | | | -- | Connect Vref to RESOLVER | Pin: A-J9/01(SR -> J9-01 |
| 14 | DLL | MASHA_Wrapper | CON | J9-02 | | | | -- | | Pin: A-J9/02(SR -> J9-02 |
| 15 | DLL | MASHA_Wrapper | CON_VREF | RO-01 | REF EXTERN | 1 | | -- | Resolver channel 3 | |
| 16 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 17 | DLL | MASHA_Wrapper | CON_RO | RO-01 | J3-19;21 | | | -- | | |
| 18 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 19 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 0 | | -- | | |
| 20 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1192 | $0000 | - | OK | Write to AZ | WRITE |
| 21 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0047 | - | OK | Write to C_AMP | WRITE |
| 22 | DLL | MASHA_Wrapper | CON | J3-24-45 | | | | -- | | Pin: A-J3/24-45 -> J3-24-45 |
| 23 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 24 | DLL | MASHA_Wrapper | CON_MAT | SCOP-CH1 | J2-48 | J4-16GND | | -- | | |
| 25 | DLL | MASHA_Wrapper | SCOP_SETUP | SCOP-CH1 | 16V | 0.06 | DC | -- | | |
| 26 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 27 | DLL | MASHA_Wrapper | START_SCOP | SCOP-CH1 | 3 | POSITIVE | | -- | | |
| 28 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 30 | | -- | | |
| 29 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 0 | | -- | | |
| 30 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | TIME | 2 | POSITIVE | 40ms | | tol: 0.03 to 0.05 SEC |
| 31 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | TIME | 2 | NEGATIVE | 40ms | | tol: 0.03 to 0.05 SEC |
| 32 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | PWID | 2 | POSITIVE | 40ms | | tol: 0.03 to 0.05 SEC |
| 33 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | PWID | 0 | POSITIVE | 40ms | | tol: 0.03 to 0.05 SEC |
| 34 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | PWID | 0 | NEGATIVE | 40ms | | tol: 0.03 to 0.05 SEC |
| 35 | DLL | MASHA_Wrapper | SCOP_SETUP | SCOP-CH1 | 16V | 0.06 | DC | -- | | |
| 36 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 37 | DLL | MASHA_Wrapper | START_SCOP | SCOP-CH1 | -3 | NEGATIVE | | -- | | |
| 38 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 0 | | -- | | |
| 39 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 30 | | -- | | |
| 40 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | TIME | -2 | POSITIVE | 40ms | | tol: 0.03 to 0.05 SEC |
| 41 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | TIME | -2 | NEGATIVE | 40ms | | tol: 0.03 to 0.05 SEC |
| 42 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | NWID | -3 | POSITIVE | OK | | tol: OK (always pass) |
| 43 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | NWID | 0 | POSITIVE | OK | | tol: OK |
| 44 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | NWID | 0 | NEGATIVE | OK | | tol: OK |
| 45 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | NWID | 2 | POSITIVE | OK | | tol: OK |
| 46 | DLL | MASHA_Wrapper | SCOP_READ | SCOP-CH1 | NWID | 2 | NEGATIVE | OK | | tol: OK |
| 47 | DLL | MASHA_Wrapper | DISCON_MAT | SCOP-CH1 | J2-48 | J4-16GND | | -- | | |
| 48 | DLL | MASHA_Wrapper | CON_MAT | CNTR-CH1 | J2-48 | J4-16GND | | -- | | Counter section |
| 49 | DLL | MASHA_Wrapper | CON_MAT | CNTR-CH2 | J2-48 | J4-16GND | | -- | | |
| 50 | DLL | MASHA_Wrapper | TC_SETUP | TIME A-B | 3 | 3 | PROG-CODE1 | -- | | |
| 51 | DLL | MASHA_Wrapper | TC_SETUP | P WIDTH A | 3 | 3 | PROG-CODE1 | -- | | |
| 52 | DLL | MASHA_Wrapper | TC_SETUP | TIME A-B | -3 | -3 | PROG-CODE1 | -- | | |
| 53 | DLL | MASHA_Wrapper | TC_SETUP | P WIDTH A | -3 | -3 | PROG-CODE1 | -- | | |
| 54 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 30 | | -- | | |
| 55 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 0 | | -- | | |
| 56 | DLL | MASHA_Wrapper | TC_READ | | | | | OK | | tol: OK (always pass) |
| 57 | DLL | MASHA_Wrapper | DISCON_MAT | CNTR-CH1 | J2-48 | J4-16GND | | -- | | |
| 58 | DLL | MASHA_Wrapper | DISCON_MAT | CNTR-CH2 | J2-48 | J4-16GND | | -- | | |
| 59 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $1196 | $0000 | - | OK | | WRITE: reset C_AMP |
| 60 | DLL | MASHA_Wrapper | DISCON | J3-24-45 | | | | -- | | |
| 61 | DLL | MASHA_Wrapper | RO_SET | RO-01 | 11.8V | 0 | | -- | | |
| 62 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**LocalVars:** None

**Notes:**
- Scope measurements: TIME (crossing time), PWID (pulse width), NWID (negative width)
- Counter (TC) measurements: TIME A-B, P WIDTH A with programmed thresholds
- Tolerance 40ms: lower=0.03, upper=0.05, units=SEC
- Pin A-J2/48 -> J2-48, A-J4/16GND -> J4-16GND
- test_end not present in TXT (test 105 = sequence 80 in legacy)

---

---

## Test 106 -- Servo D/A Auto-Zero Subroutine

**TXT file:** 106.txt (internal subroutine, called from test 90 context)
**Purpose:** Calibration subroutine that auto-zeros the servo D/A converter by iterative linear search. Reads DMM to compute initial correction (DMM * -15), then iteratively adjusts D/A output in 0.1V steps until A/D readback is near zero. Contains one dual sign-aware search loop (Pattern G): If positive -> subtract loop (L106-1, max 100 iterations); else -> add loop (L106-2, max 100 iterations). Both converge at L106-3.

### Steps: ~47 | LocalVars: RG, RG-RESULT, COUNT, MEASURED

### Flow Control Overview
Single instance of Pattern G:
- Initial check: `tst MEASURED` criteria (-3 to +3)V -- if in range, exit immediately to L106-3
- Sign check: `comp_param 5+/-5 MEASURED` -- if positive (0-10), subtract; else add
- **L106-1 (Subtract loop):** COUNT++, if COUNT==100 exit, RG -= 0.1, write D/A, read A/D, if (0-3)V exit, else loop
- **L106-2 (Add loop):** COUNT++, if COUNT==100 exit, RG += 0.1, write D/A, read A/D, if (0-3)V exit, else loop
- **L106-3 (Exit):** Write final config, read final A/D

### Step Table

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 1 | SetValue | SystemSteps | variable="RG", value=0 | -- | -- | |
| 2 | SetValue | SystemSteps | variable="RG-RESULT", value=0 | -- | -- | |
| 3 | SetValue | SystemSteps | variable="COUNT", value=0 | -- | -- | |
| 4 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J3-44", "J4-16GND" | -- | -- | |
| 5 | DLL (store_mes absorbed) | MeasurementFunctions.DMM_READ | device="DMM-1", channel="1", index="0" | RG-RESULT (GlobalVar) | +/-50mV: [-0.05, 0.05] VOLT, DisplayName="D/A zero" | Baseline DMM |
| 6 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J3-44", "J4-16GND" | -- | -- | |
| 7 | Math.Mul | SystemSteps | RG-RESULT * -15 -> RG-RESULT | -- | -- | Scale DMM to D/A |
| 8 | Math.Add | SystemSteps | RG-RESULT + RG -> RG | -- | -- | Accumulate |
| 9 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0D00", "-" | Row1-3: OK | -- | Write to EL |
| 10 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | Row1-3: MEASURED | -- | Read A/D S6 |
| 11 | Wait | SystemSteps | 200 ms | -- | -- | |
| 12 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | Row1-3: MEASURED | -- | Re-read A/D S6 |
| 13 | GetValue | SystemSteps | MEASURED | MEASURED | (-3 to +3)V: [-3, 3] VOLT | Range check |
| 14 | If | SystemSteps | condition=MEASURED in range (pass) | -- | -- | Already zeroed? |
| 15 | ↳ GoTo | SystemSteps | target=L106-3 (Step 45) | -- | -- | Exit |
| 16 | EndIf | SystemSteps | -- | -- | -- | dec_failur absorbed |
| 17 | comp_param (absorbed) | -- | center=5, tol=5, variable=MEASURED | -- | PASS check | Sign check |
| 18 | If | SystemSteps | condition=comp_param PASS (positive: 0<=X<=10) | -- | -- | |
| 19 | ↳ GoTo | SystemSteps | target=L106-1 (Step 21) | -- | -- | Subtract branch |
| 20 | EndIf | SystemSteps | -- | -- | -- | dec_failur absorbed |
| 20a | GoTo | SystemSteps | target=L106-2 (Step 33) | -- | -- | Add branch (else) |
| 21 | **[L106-1]** Math.Add | SystemSteps | COUNT + 1 -> COUNT | -- | -- | SUBTRACT LOOP top |
| 22 | ↳ GetValue | SystemSteps | COUNT | COUNT | OK | |
| 23 | ↳ If | SystemSteps | condition=COUNT==100 | -- | -- | Timeout guard |
| 24 | ↳↳ GoTo | SystemSteps | target=L106-3 (Step 45) | -- | -- | Exit on timeout |
| 25 | ↳ EndIf | SystemSteps | -- | -- | -- | |
| 26 | ↳ Math.Sub | SystemSteps | RG - 0.1 -> RG | -- | -- | Decrease D/A |
| 27 | ↳ DLL | YahabFunctions.TST_YAHAB | "$00C7", "$3CFEF", "RG", "-" | Row1-3: OK | -- | Write D/A |
| 28 | ↳ Wait | SystemSteps | 500 ms | -- | -- | Settle |
| 29 | ↳ DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | Row1-3: MEASURED | -- | Read A/D S6 |
| 30 | ↳ GetValue | SystemSteps | MEASURED | MEASURED | (0-3)V: [0, 3] VOLT | In range? |
| 31 | ↳ If | SystemSteps | condition=MEASURED in range (pass) | -- | -- | |
| 31a | ↳↳ GoTo | SystemSteps | target=L106-3 (Step 45) | -- | -- | Exit on success |
| 31b | ↳ EndIf | SystemSteps | -- | -- | -- | dec_failur absorbed |
| 32 | ↳ GoTo | SystemSteps | target=L106-1 (Step 21) | -- | -- | Loop back |
| 33 | **[L106-2]** Math.Add | SystemSteps | COUNT + 1 -> COUNT | -- | -- | ADD LOOP top |
| 34 | ↳ GetValue | SystemSteps | COUNT | COUNT | OK | |
| 35 | ↳ If | SystemSteps | condition=COUNT==100 | -- | -- | Timeout guard |
| 36 | ↳↳ GoTo | SystemSteps | target=L106-3 (Step 45) | -- | -- | Exit on timeout |
| 37 | ↳ EndIf | SystemSteps | -- | -- | -- | |
| 38 | ↳ Math.Add | SystemSteps | RG + 0.1 -> RG | -- | -- | Increase D/A |
| 39 | ↳ DLL | YahabFunctions.TST_YAHAB | "$00C7", "$3CFEF", "RG", "-" | Row1-3: OK | -- | Write D/A |
| 40 | ↳ Wait | SystemSteps | 500 ms | -- | -- | Settle |
| 41 | ↳ DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4058", "-", "MEASURED" | Row1-3: MEASURED | -- | Read A/D S6 |
| 42 | ↳ GetValue | SystemSteps | MEASURED | MEASURED | (0-3)V: [0, 3] VOLT | In range? |
| 43 | ↳ If | SystemSteps | condition=MEASURED in range (pass) | -- | -- | |
| 43a | ↳↳ GoTo | SystemSteps | target=L106-3 (Step 45) | -- | -- | Exit on success |
| 43b | ↳ EndIf | SystemSteps | -- | -- | -- | dec_failur absorbed |
| 44 | ↳ GoTo | SystemSteps | target=L106-2 (Step 33) | -- | -- | Loop back |
| 45 | **[L106-3]** DLL | YahabFunctions.TST_YAHAB | "$00C5", "$1194", "$0F00", "-" | Row1-3: OK | -- | Final config write |
| 46 | DLL | YahabFunctions.TST_YAHAB | "$00C6", "$4098", "-", "MEASURED" | Row1-3: MEASURED | -- | Final A/D read |
| 47 | (return) | -- | -- | -- | -- | End of subroutine |

### Notes
- This is a subroutine (starts with `remark`, ends with `return 2`), not a standalone test. No `test` or `idr` lines.
- `tst MEASURED` (line 20) mapped to GetValue with criteria `(-3 to +3)V`.
- `case pass LABEL L106-3` (line 21): If the tst passes (MEASURED in range), jump to exit. This is a forward-only jump.
- `dec_failur 1` (lines 22, 27, 43, 59): absorbed into flow -- these forgive the failure counter from the tst/comp_param. Not separate OTM steps.
- `case MEAS=PAR 4 LABEL L106-3 100` (lines 34, 50): If COUNT equals 100, jump to exit. This is the timeout guard.
- comp_param `5+/-5` for sign check: 0<=X<=10, so positive values pass, negative fail.
- Pin cleaning: `A-J3/44` -> `J3-44`, `A-J4/16GND` -> `J4-16GND`.
- TST_YAHAB $00C6 = READ (even command), $00C5/$00C7 = WRITE (odd commands).
- DMM_READ tolerance `+/-50 mV` resolved from tolerance_mapping: lower=-0.05, upper=0.05, units=VOLT.

### Tolerances Used
| Name | Lower | Upper | Units | Step |
|------|-------|-------|-------|------|
| OK | -99999999 | 999999999 | INT | TST_YAHAB writes, GetValue COUNT |
| +/-50 mV | -0.05 | 0.05 | VOLT | Step 5 (DMM_READ baseline) |
| (-3 to +3)V | -3 | 3 | VOLT | Step 13 (initial range check) |
| (0-3)V | 0 | 3 | VOLT | Steps 30, 42 (loop convergence check) |
| PASS | 1 | 1 | BULEAN | comp_param sign check |

---

---

## Test 110 -- I/O-1 Inputs (Port $108A/$1088/$108C/$108E/$1086)

**TXT file:** 110.txt (internal test 21)
**Purpose:** Comprehensive I/O-1 input port test. Section 1 (SET Q=ON): tests counter 1 up-count via SET_DG_PLS(SET A) with 8 forward skip-on-match patterns. Section 2 (SET Q=OFF): tests counter 1 count patterns with Q=OFF configuration. Contains one backward While loop (L110-10) for counter 2 that repeats until count threshold is met. Also tests discrete input pins (CON/DISCON), digital read (RD_DIGITAL), DMM/CON_READ, and port $108C/$108E/$1086 register verification.

### Steps: ~210 | LocalVars: MASK-1(counter)=$FF80, MASK-2(counter)=$FFFF, MASK (varies)

### Flow Control Overview
- **8x forward skip-on-match (If/EndIf):** L110-1 through L110-4 (Section 1 up-count), L110-6 through L110-9 (Section 2 count). Pattern: send pulses, read port, if value==expected skip extra pulse, else send extra pulse. These are NOT retry loops -- they handle timing variance.
- **1x backward While loop (L110-10):** Counter 2 test. Reset counter, wait 25s, read, if count < $0F, loop back to L110-10 and retry.
- **L110-5:** Merge point for the two conditional checks within the counter 2 section.

### Step Table

#### --- Preamble ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 1 | (skip) | -- | -- | -- | -- | test 21, idr, screen 50 NO STOP -- skipped |
| 2 | DLL | DmmFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "MID" | -- | -- | PORT 108AH/1088H test |
| 3 | SetValue | SystemSteps | variable="MASK-1(counter)", value="$FF80" | -- | -- | |
| 4 | SetValue | SystemSteps | variable="MASK-2(counter)", value="$FFFF" | -- | -- | |

#### --- Section 1: Counter 1 Up-Count (SET Q=ON) ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 5 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$0000", "-" | Row1-3: OK | -- | Init counter |
| 6 | Wait | SystemSteps | 1000 ms (1 SEC) | -- | -- | |
| 7 | DLL | DigitalFunctions.WR_DIGITAL | "SET A", "1", "0" | -- | -- | |
| 8 | DLL | DigitalFunctions.WR_DIGITAL | "SET Q", "1", "1" | -- | -- | SET Q=ON |
| 9 | Wait | SystemSteps | 200 ms | -- | -- | |
| 10 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$1800", "-" | Row1-3: OK | -- | Enable counter |
| 11 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1: YahabResult (hidden), Row2: Status (visible, OK), Row3: Value ($0000: $0000<=$0000 HEX) | -- | Verify zero |
| 12 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1088", "MASK-2(counter)", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | Verify zero |
| 13 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "1" | -- | -- | 1 pulse |
| 14 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | Read counter |
| 15 | If | SystemSteps | condition=Value==$FF80 | -- | -- | L110-1: skip if matched |
| 16 | ↳ GoTo | SystemSteps | target=L110-1 (Step 18) | -- | -- | Skip extra pulse |
| 17 | EndIf | SystemSteps | -- | -- | -- | |
| 17a | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "1" | -- | -- | Extra pulse (timing) |
| 18 | **[L110-1]** DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($FF80: $FF80<=$FF80 HEX) | -- | Expect $FF80 |
| 19 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1088", "MASK-2(counter)", "-" | Row1-3: Value ($FFFF: $FFFF<=$FFFF HEX) | -- | Expect $FFFF (overflow) |
| 20 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "170" | -- | -- | 170 pulses |
| 21 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | Read counter |
| 22 | If | SystemSteps | condition=Value==$AA80 | -- | -- | L110-2: skip if matched |
| 23 | ↳ GoTo | SystemSteps | target=L110-2 (Step 25) | -- | -- | |
| 24 | EndIf | SystemSteps | -- | -- | -- | |
| 24a | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "170" | -- | -- | Extra 170 pulses |
| 25 | **[L110-2]** DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($AA80: $AA80<=$AA80 HEX) | -- | Expect $AA80 |
| 26 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "171" | -- | -- | 171 pulses |
| 27 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | Read counter |
| 28 | If | SystemSteps | condition=Value==$5500 | -- | -- | L110-3: skip if matched |
| 29 | ↳ GoTo | SystemSteps | target=L110-3 (Step 31) | -- | -- | |
| 30 | EndIf | SystemSteps | -- | -- | -- | |
| 30a | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "171" | -- | -- | Extra 171 pulses |
| 31 | **[L110-3]** DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($5500: $5500<=$5500 HEX) | -- | Expect $5500 |
| 32 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "170" | -- | -- | 170 pulses |
| 33 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | Read counter |
| 34 | If | SystemSteps | condition=Value==$0000 | -- | -- | L110-4: skip if matched |
| 35 | ↳ GoTo | SystemSteps | target=L110-4 (Step 37) | -- | -- | |
| 36 | EndIf | SystemSteps | -- | -- | -- | |
| 36a | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "170" | -- | -- | Extra 170 pulses |
| 37 | **[L110-4]** DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | Expect $0000 |

#### --- Section 2: Counter 1 with SET Q=OFF ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 38 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$0800", "-" | Row1-3: OK | -- | Config change |
| 39 | DLL | DigitalFunctions.WR_DIGITAL | "SET Q", "1", "0" | -- | -- | SET Q=OFF |
| 40 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$1800", "-" | Row1-3: OK | -- | Re-enable |
| 41 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "1" | -- | -- | 1 pulse |
| 42 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "1" | -- | -- | 1 pulse |
| 43 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "170" | -- | -- | 170 pulses |
| 44 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | |
| 45 | If | SystemSteps | condition=Value==$0000 | -- | -- | L110-6 |
| 46 | ↳ GoTo | SystemSteps | target=L110-6 (Step 48) | -- | -- | |
| 47 | EndIf | SystemSteps | -- | -- | -- | |
| 47a | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "170" | -- | -- | Extra |
| 48 | **[L110-6]** DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($5500: $5500<=$5500 HEX) | -- | Expect $5500 |
| 49 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "171" | -- | -- | 171 pulses |
| 50 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | |
| 51 | If | SystemSteps | condition=Value==$0000 | -- | -- | L110-7 |
| 52 | ↳ GoTo | SystemSteps | target=L110-7 (Step 54) | -- | -- | |
| 53 | EndIf | SystemSteps | -- | -- | -- | |
| 53a | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "171" | -- | -- | Extra |
| 54 | **[L110-7]** DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($AA80: $AA80<=$AA80 HEX) | -- | Expect $AA80 |
| 55 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "170" | -- | -- | 170 pulses |
| 56 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | |
| 57 | If | SystemSteps | condition=Value==$0000 | -- | -- | L110-8 |
| 58 | ↳ GoTo | SystemSteps | target=L110-8 (Step 60) | -- | -- | |
| 59 | EndIf | SystemSteps | -- | -- | -- | |
| 59a | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "170" | -- | -- | Extra |
| 60 | **[L110-8]** DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($FF80: $FF80<=$FF80 HEX) | -- | Expect $FF80 |
| 61 | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "2" | -- | -- | 2 pulses |
| 62 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | |
| 63 | If | SystemSteps | condition=Value==$0000 | -- | -- | L110-9 |
| 64 | ↳ GoTo | SystemSteps | target=L110-9 (Step 66) | -- | -- | |
| 65 | EndIf | SystemSteps | -- | -- | -- | |
| 65a | DLL | CounterFunctions.SET_DG_PLS | "SET A", "1", "1", "2" | -- | -- | Extra |
| 66 | **[L110-9]** DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | Expect $0000 |

#### --- Counter 2 While Loop (L110-10) ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 67 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$0000", "-" | Row1-3: OK | -- | Init |
| 68 | Wait | SystemSteps | 1000 ms | -- | -- | |
| 69 | DLL | DigitalFunctions.WR_DIGITAL | "SET A", "1", "0" | -- | -- | |
| 70 | DLL | DigitalFunctions.WR_DIGITAL | "SET Q", "1", "0" | -- | -- | |
| 71 | **[L110-10]** DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1980", "$0100", "-" | Row1-3: OK | -- | RESET counter 1 via I/O_INT |
| 72 | Wait | SystemSteps | 1000 ms | -- | -- | |
| 73 | DLL | YahabFunctions.TST_YAHAB | "$00D5", "$1980", "0", "-" | Row1-3: OK | -- | Clear reset |
| 74 | Wait | SystemSteps | 25000 ms (25 SEC) | -- | -- | Wait for count accumulation |
| 75 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$1800", "-" | Row1-3: OK | -- | Enable read |
| 76 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | Read counter |
| 77 | If | SystemSteps | condition=Value==$0000 | -- | -- | Extra pulse if zero |
| 78 | ↳ DLL | CounterFunctions.SET_DG_PLS | "SET Q", "1", "1", "1" | -- | -- | Extra pulse |
| 79 | ↳ DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value (read) | -- | Re-read |
| 80 | ↳ If | SystemSteps | condition=Value==$0000 | -- | -- | Still zero? |
| 81 | ↳↳ DLL | CounterFunctions.SET_DG_PLS | "SET Q", "1", "1", "1" | -- | -- | Another extra pulse |
| 82 | ↳ EndIf | SystemSteps | -- | -- | -- | |
| 83 | EndIf | SystemSteps | -- | -- | -- | |
| 84 | **[L110-5]** DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | Expect $0000 |
| 85 | DLL | MatrixFunctions.CON | "J5-22(SR" | -- | -- | ZERO_SW_IN |
| 86 | Wait | SystemSteps | 200 ms | -- | -- | |
| 87 | DLL | MatrixFunctions.DISCON | "J5-22(SR" | -- | -- | |
| 88 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1088", "MASK-2(counter)", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | Expect $0000 |
| 89 | Wait | SystemSteps | 5000 ms (5 SEC) | -- | -- | |
| 90 | DLL | CounterFunctions.SET_DG_PLS | "SET Q", "1", "1", "1000" | -- | -- | 1000 pulses |
| 91 | Wait | SystemSteps | 50 ms | -- | -- | |
| 92 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1088", "MASK-2(counter)", "-" | Row1-3: Value (read) | -- | Read counter 2 |
| 93 | If | SystemSteps | condition=Value < $000F | -- | -- | Not enough counts? |
| 94 | ↳ GoTo | SystemSteps | target=L110-10 (Step 71) | -- | -- | Loop back (While) |
| 95 | EndIf | SystemSteps | -- | -- | -- | End While |

#### --- Pulse Counting Continuation (Linear, no more loops) ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 96-106 | DLL | CounterFunctions.SET_DG_PLS (x10) + Wait (x10) | "SET Q", "1", "1", "1000" / 50ms (x9), then "880" | -- | -- | Accumulate counts |
| 107 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1088", "MASK-2(counter)", "-" | Row1-3: Value ($AA: $AA<=$AA HEX) | -- | Expect $AA |
| 108-118 | DLL | CounterFunctions.SET_DG_PLS (x11) + Wait (x11) | "SET Q", "1", "1", "1000" (x10) then "994" / 50ms each | -- | -- | More counts |
| 119 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1088", "MASK-2(counter)", "-" | Row1-3: Value ($155: $154<=$156 HEX) | -- | Expect $155 (+/-1) |

#### --- Counter Reset + D13/D14 Bit Tests ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 120-121 | DLL | YahabFunctions.TST_YAHAB (x2) | "$00D5", "$1980", "$0100" / "0" | Row1-3: OK | -- | RESET counter 1 |
| 122 | Wait | SystemSteps | 25000 ms | -- | -- | |
| 123 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$0000", "-" | Row1-3: OK | -- | |
| 124 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$2000", "-" | Row1-3: OK | -- | D13 WRITE toggle (x4) |
| 125-130 | DLL | YahabFunctions.TST_YAHAB (x6) | $108A alternating $0000/$2000 | Row1-3: OK | -- | |
| 131 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($100: $100<=$100 HEX) | -- | D13 read: expect $100 |
| 132-138 | DLL | YahabFunctions.TST_YAHAB (x8) | $108A alternating $0000/$4000 | Row1-3: OK | -- | D14 WRITE toggle (x4) |
| 139 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK-1(counter)", "-" | Row1-3: Value ($200: $200<=$200 HEX) | -- | D14 read: expect $200 |

#### --- Discrete Input Tests (CON/DISCON/WR_DIGITAL) ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 140 | DLL | MatrixFunctions.CON | "J9-05(SR" | -- | -- | Connect SET A |
| 141 | DLL | MatrixFunctions.CON | "J9-06(SR" | -- | -- | |
| 142 | DLL | MatrixFunctions.CON | "J5-71(SR" | -- | -- | Connect SET Q |
| 143 | DLL | MatrixFunctions.CON | "J5-72(SR" | -- | -- | |
| 144 | DLL | DigitalFunctions.WR_DIGITAL | "SET A", "1", "0" | -- | -- | |
| 145 | DLL | DigitalFunctions.WR_DIGITAL | "SET Q", "1", "0" | -- | -- | |
| 146 | DLL | MatrixFunctions.DISCON | "J7-17(SR" | -- | -- | TEST INTERLOCK (D0=1) |
| 147 | DLL | MatrixFunctions.DISCON | "J5-22(SR" | -- | -- | ZERO_SW_IN (D6=1) |
| 148 | SetValue | SystemSteps | variable="MASK", value="$0042" | -- | -- | |
| 149 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK", "-" | Row1-3: Value ($42: $42<=$42 HEX) | -- | Read: expect $42 |
| 150 | Wait | SystemSteps | 200 ms | -- | -- | |
| 151 | DLL | MatrixFunctions.CON | "J7-17(SR" | -- | -- | Invert: TEST INTERLOCK (D0=0) |
| 152 | Wait | SystemSteps | 500 ms | -- | -- | |
| 153 | DLL | MatrixFunctions.CON | "J5-22(SR" | -- | -- | ZERO_SW_IN (D6=0) |
| 154 | Wait | SystemSteps | 500 ms | -- | -- | |
| 155 | SetValue | SystemSteps | variable="MASK", value="$0042" | -- | -- | (reuse same mask) |
| 156 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | Read: expect $0000 |
| 157 | Wait | SystemSteps | 500 ms | -- | -- | |

#### --- Port $108C Tests ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 158 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$1800", "-" | Row1-3: OK | -- | D10=0, D11=1, D12=1 (EN) |
| 159 | SetValue | SystemSteps | variable="MASK", value="$002F" | -- | -- | |
| 160 | Wait | SystemSteps | 500 ms | -- | -- | |
| 161 | DLL | DigitalFunctions.WR_DIGITAL | "SET Q", "1", "1" | -- | -- | |
| 162 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK", "-" | Row1-3: Value ($20: $20<=$20 HEX) | -- | Expect $20 |
| 163 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$0800", "-" | Row1-3: OK | -- | D10=1, D11=0, D12=0 (DISABLE) |
| 164 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | Disabled: $0000 |
| 165 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$1800", "-" | Row1-3: OK | -- | Re-enable |
| 166 | Wait | SystemSteps | 500 ms | -- | -- | |
| 167 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK", "-" | Row1-3: Value ($20: $20<=$20 HEX) | -- | Expect $20 |
| 168 | DLL | DigitalFunctions.WR_DIGITAL | "SET Q", "1", "0" | -- | -- | |
| 169 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | |
| 170 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108A", "$1400", "-" | Row1-3: OK | -- | D10=1, D11=0 |
| 171 | Wait | SystemSteps | 200 ms | -- | -- | |
| 172 | SetValue | SystemSteps | variable="MASK", value="$003E" | -- | -- | |
| 173 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK", "-" | Row1-3: Value ($1C: $1C<=$1C HEX) | -- | Expect $1C |
| 174 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108C", "$0020", "-" | Row1-3: OK | -- | D0 bit test |
| 175 | SetValue | SystemSteps | variable="MASK", value="$0001" | -- | -- | |
| 176 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK", "-" | Row1-3: Value ($1: $1<=$1 HEX) | -- | Expect $1 |
| 177 | Wait | SystemSteps | 200 ms | -- | -- | |
| 178 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108C", "$0000", "-" | Row1-3: OK | -- | Clear |
| 179 | Wait | SystemSteps | 200 ms | -- | -- | |
| 180 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108A", "MASK", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | Verify cleared |

#### --- Port $108C Inputs (KOAH GND section) ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 181 | DLL | MatrixFunctions.CON | "J5-64(SR" | -- | -- | KOAH GND |
| 182 | DLL | MatrixFunctions.DISCON | "J5-32(SR" | -- | -- | |
| 183 | DLL | MatrixFunctions.CON | "J5-45(SR" | -- | -- | |
| 184 | DLL | MatrixFunctions.DISCON | "J5-42(SR" | -- | -- | |
| 185 | DLL | MatrixFunctions.CON | "J5-55(SR" | -- | -- | |
| 186 | DLL | DigitalFunctions.WR_DIGITAL | "A-J3/43", "1", "1" | -- | -- | |
| 187 | DLL | DigitalFunctions.WR_DIGITAL | "A-J1/10", "1", "0" | -- | -- | |
| 188 | DLL | DigitalFunctions.WR_DIGITAL | "A-J6/39", "1", "1" | -- | -- | |
| 189 | DLL | DigitalFunctions.WR_DIGITAL | "A-J6/31", "1", "0" | -- | -- | |
| 190 | DLL | DigitalFunctions.WR_DIGITAL | "A-J5/23", "1", "1" | -- | -- | |
| 191 | Wait | SystemSteps | 200 ms | -- | -- | |
| 192 | SetValue | SystemSteps | variable="MASK", value="$FFFF" | -- | -- | |
| 193 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108C", "MASK", "-" | Row1-3: Value ($7D55: $7D55<=$7D55 HEX) | -- | Expect $7D55 |
| 194-200 | (Invert settings: CON/DISCON/WR_DIGITAL reversed) | -- | -- | -- | -- | |
| 201 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108C", "MASK", "-" | Row1-3: Value ($5E6A: $5E6A<=$5E6A HEX) | -- | Expect $5E6A |

#### --- KOAH GND pin test, RD_DIGITAL, CON_READ, DMM sections ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 202-206 | (CON J5-32, J5-45, J5-42, J5-55 + set MASK=$000F) | -- | -- | -- | -- | KOAH GND J5-64 test |
| 207 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108C", "MASK", "-" | Row1-3: Value ($0000: $0000<=$0000 HEX) | -- | Expect $0000 |
| 208 | DLL | MatrixFunctions.DISCON | "J5-64(SR" | -- | -- | |
| 209 | Wait | SystemSteps | 200 ms | -- | -- | |
| 210 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108C", "MASK", "-" | Row1-3: Value ($F: $F<=$F HEX) | -- | Expect $F |
| 211 | DLL | YahabFunctions.TST_YAHAB | "$00C5", "$108C", "$014A", "-" | Row1-3: OK | -- | Invert settings |
| 212-213 | SetValue MASK=$8000, TST_YAHAB READ $1086 | -- | -- | Value ($0000) | -- | |
| 214-215 | SetValue MASK=$0001, TST_YAHAB READ $108A | -- | -- | Value ($0000) | -- | |
| 216-217 | SetValue MASK=$8080, TST_YAHAB READ $108C | -- | -- | Value ($80: $80<=$80 HEX) | -- | |
| 218-219 | SetValue MASK=$8000, TST_YAHAB READ $108E | -- | -- | Value ($8000: $8000<=$8000 HEX) | -- | |
| 220 | DLL | DigitalFunctions.RD_DIGITAL | "A-J4/24", "0" | RetVal | LOW: 0<=X<=0 BULEAN | |
| 221 | DLL | DigitalFunctions.RD_DIGITAL | "A-J4/05", "1" | RetVal | HIGH: 1<=X<=1 BULEAN | |
| 222 | DLL | DigitalFunctions.RD_DIGITAL | "A-J4/06", "0" | RetVal | LOW: 0<=X<=0 BULEAN | |
| 223 | DLL | DigitalFunctions.RD_DIGITAL | "A-J5/77", "1" | RetVal | HIGH: 1<=X<=1 BULEAN | |
| 224 | DLL | DmmFunctions.DMM_SETUP | "VDC", "AUTO-DMM", "AUTO-DMM" | -- | -- | |
| 225 | DLL | MeasurementFunctions.CON_READ | "A-J4/04", "A-J4/28GND" | RetVal | "1": 1<=X<=1 BULEAN | |
| 226 | DLL | DmmFunctions.DMM_SETUP | "R-2-WIRES", "AUTO-DMM", "AUTO-DMM" | -- | -- | |
| 227 | DLL | MatrixFunctions.CON_MAT | "DMM-1", "J4-04", "J5-100" | -- | -- | |
| 228 | DLL | MeasurementFunctions.DMM_READ | -- | RetVal | OPEN: 1000000<=X<=10E99 OHM | |
| 229 | DLL | MatrixFunctions.DISCON_MAT | "DMM-1", "J4-04", "J5-100" | -- | -- | |

#### --- Port $108E Tests ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 230-245 | (WR_DIGITAL, CON/DISCON for EL.SWITCH, C/G CLOCK, UP(SPARE), AZ_SWITCH, VER SENSE INTERLOCK, EXISTING + TST_YAHAB $108A/$108C config + read $108E) | | | | | |
| 246 | SetValue | SystemSteps | variable="MASK", value="$FFFF" | -- | -- | |
| 247 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108E", "MASK", "-" | Row1-3: Value ($3EFA: $3EFA<=$3EFA HEX) | -- | Expect $3EFA |
| 248-260 | (Invert all settings) | | | | | |
| 261 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$108E", "MASK", "-" | Row1-3: Value ($DF75: $DF75<=$DF75 HEX) | -- | Expect $DF75 |

#### --- Port $1086 Tests ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 262-266 | (WR_DIGITAL + TST_YAHAB $108C config) | | | | | |
| 267 | SetValue | SystemSteps | variable="MASK", value="$FF00" | -- | -- | |
| 268 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1086", "MASK", "-" | Row1-3: Value ($5D00: $5D00<=$5D00 HEX) | -- | Expect $5D00 |
| 269 | Wait | SystemSteps | 200 ms | -- | -- | |
| 270-274 | (Invert settings) | | | | | |
| 275 | DLL | YahabFunctions.TST_YAHAB | "$00C4", "$1086", "MASK", "-" | Row1-3: Value ($BA00: $BA00<=$BA00 HEX) | -- | Expect $BA00 |

#### --- Cleanup ---

| # | OTM Type | DLL / Class.Method | Inputs | Outputs | Criteria | DiagnosticRemark |
|---|----------|-------------------|--------|---------|----------|-----------------|
| 276 | DLL | SystemFunctions.IdrClrFlg | "Exit Voltage", "EMPTY", "EMPTY", "EMPTY" | -- | -- | |
| 277 | DLL | SystemFunctions.idr | "Exit Voltage", "EMPTY", "EMPTY", "EMPTY" | -- | -- | |
| 278 | DLL | SystemFunctions.IdrClrFlg | "Exit Voltage", "EMPTY", "EMPTY", "EMPTY" | -- | -- | |
| 279 | DLL | SystemFunctions.IdrClrFlg | "A", "Init", "EMPTY", "EMPTY" | -- | -- | |
| 280 | DLL | SystemFunctions.idr | "A", "Init", "EMPTY", "EMPTY" | -- | -- | |
| 281 | InfoMessage | SystemSteps | Caption="Standard Section", Body="Start of section" | -- | -- | call UNCOND |

### Notes
- This is the largest test by step count (~210 OTM steps, 429 TXT lines).
- **Section 1 (SET Q=ON):** Lines 10-55. WR_DIGITAL SET Q=1 (ON), then 4x skip-on-match for up-counting (L110-1 through L110-4). Expected values: $FF80, $AA80, $5500, $0000.
- **Section 2 (SET Q=OFF):** Lines 56-89. WR_DIGITAL SET Q=0 (OFF), config change noted. 4x skip-on-match for counting patterns (L110-6 through L110-9). Expected values differ: $5500, $AA80, $FF80, $0000 (reversed sequence due to Q=OFF).
- **While loop (L110-10):** Lines 97-128. Resets counter via port $1980, waits 25s for count accumulation, reads port $1088. `case MEAS/PAR 4 LABEL L110-10 $000F` means "if value < $000F, go back to L110-10" (the `/` in MEAS/PAR indicates less-than comparison, not equality).
- L110-5 is not a loop -- it is a merge point for the two conditional extra-pulse checks within the counter 2 section.
- `SET_DG_PLS` uses CounterFunctions class. Params: target, bitCount, level, duration (pulse count).
- TST_YAHAB $00C4 = masked READ, $00C5 = WRITE, $00D5 = I/O_INT WRITE.
- `RD_DIGITAL` returns HIGH/LOW as string. Criteria: HIGH=1 (BULEAN), LOW=0 (BULEAN).
- `CON_READ` is MeasurementFunctions.CON_READ (stub). Criteria "1" = 1<=X<=1 BULEAN.
- `DMM_READ` with `OPEN` tolerance: 1000000<=X<=10E99 OHM (verify open circuit).
- `$155` tolerance has range: $154<=$155<=$156 (not exact match -- has +/-1 tolerance).
- Pin cleaning: `A-J5/22(SR` -> `J5-22(SR`, `A-J9/05(SR` -> `J9-05(SR`, etc. SR suffix kept (relay type indicator).
- Hebrew: "PORT 108AH test" = "port 108AH test", "counter 1 test" = "test counter 1", "RESET counter" = "reset of counter", "set inverse values" = "set opposite values".
- `set MASK $FF80` etc. mapped to SetValue steps. MASK is a LocalVar that changes value multiple times throughout the test.

### Tolerances Used (Key)
| Name | Lower | Upper | Units | Steps |
|------|-------|-------|-------|-------|
| OK | -99999999 | 999999999 | INT | TST_YAHAB writes |
| $0000 | $0000 | $0000 | HEX | Multiple counter reads |
| $FF80 | $FF80 | $FF80 | HEX | Step 18 |
| $FFFF | $FFFF | $FFFF | HEX | Step 19 |
| $AA80 | $AA80 | $AA80 | HEX | Steps 25, 54 |
| $5500 | $5500 | $5500 | HEX | Steps 31, 48 |
| $AA | $AA | $AA | HEX | Step 107 |
| $155 | $154 | $156 | HEX | Step 119 |
| $100 | $100 | $100 | HEX | Step 131 (D13) |
| $200 | $200 | $200 | HEX | Step 139 (D14) |
| $42 | $42 | $42 | HEX | Step 149 |
| $7D55 | $7D55 | $7D55 | HEX | Step 193 |
| $5E6A | $5E6A | $5E6A | HEX | Step 201 |
| $3EFA | $3EFA | $3EFA | HEX | Step 247 |
| $DF75 | $DF75 | $DF75 | HEX | Step 261 |
| $5D00 | $5D00 | $5D00 | HEX | Step 268 |
| $BA00 | $BA00 | $BA00 | HEX | Step 275 |
| $1C | $1C | $1C | BULEAN | Step 173 |
| $20 | $20 | $20 | HEX | Steps 162, 167 |
| $80 | $80 | $80 | HEX | Step 216 |
| $8000 | $8000 | $8000 | HEX | Step 219 |
| $F | $F | $F | HEX | Step 210 |
| $1 | $1 | $1 | HEX | Step 176 |
| HIGH | 1 | 1 | BULEAN | RD_DIGITAL (Steps 221, 223) |
| LOW | 0 | 0 | BULEAN | RD_DIGITAL (Steps 220, 222) |
| "1" | 1 | 1 | BULEAN | CON_READ (Step 225) |
| OPEN | 1000000 | 10E99 | OHM | DMM_READ (Step 228) |

---

## Summary

| Test | Name | Steps | DLL Calls | Flow Steps | Measurements | Key Hardware |
|------|------|-------|-----------|------------|--------------|-------------|
| 82 | Gyro Initialization Input | ~65 | ~55 (SERVO, CON_AO_DC, TST_YAHAB, DMM) | 0 | 6 (tst: +/-0.1V to +/-0.3V) | SPI1/SERVO, DMM-1 |
| 88 | COM_VEL_IN Input | ~48 | ~38 (CON_AO_DC, AO_SET, TST_YAHAB, DMM) | 0 | 5 (comp_param: +/-9V, +/-5V + zero) | AO J9/25-26, DMM-1 |
| 90 | Gyro Mirror Loop 3 | ~140 | ~80 (TST_YAHAB, AO_SET, SERVO, SPEC, DMM) | ~60 (3 Pattern G loops) | 8+ (D/A gain, DMM, A/D readback) | SPI1/SERVO, SPEC, DMM-1 |
| 92 | AZ Drift Reset | ~40 | ~32 (CON_AO_DC, TST_YAHAB, DMM) | 0 | 5 (comp_param: 0/+/-9V/+/-10V drift) | AO J9/27-28, DMM-1 |
| 106 | Servo D/A Auto-Zero | ~47 | ~15 (TST_YAHAB, DMM) | ~30 (1 Pattern G loop) | 1 (DMM baseline) | DMM-1, YAHAB A/D |
| 110 | I/O-1 Inputs | ~210 | ~160 (TST_YAHAB, SET_DG_PLS, WR_DIGITAL, CON/DISCON) | ~25 (8x If/EndIf + 1 While) | 6 (RD_DIGITAL, CON_READ, DMM_READ) | SET A/Q, Ports $108A-$108E |

### Devices & Pins Used
| Device | Pins | Tests |
|--------|------|-------|
| DMM-1 | J7-11, J3-44, J7-40, J3-79, J5-58, J4-04, J5-100 | 82, 88, 90, 92, 106, 110 |
| SPI1/SERVO | (internal AO channel) | 82 |
| AO J9/25-26 | (analog output) | 82, 88, 90 |
| AO J9/27-28 | (analog output) | 92 |
| SPEC-CH1/CH2 | J3-44, J2-47 | 90 |
| SET A / SET Q | (counter/digital) | 110 |
| MUXS-2, MUXT-2 | (servo MUX) | 88, 90 |
| Ports | $108A, $1088, $108C, $108E, $1086 | 110 |

---

## Test 125 -- SDLC Communication Channel

**Purpose:** Test SDLC communication interface -- sends/receives SDLC frames via FLIR_TX_RX, verifies data integrity through YAHAB card port reads with mask.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init |
| 2 | -- | SetValue | -- | MASK | $00FF | | | -- | | set MASK $00FF -> absorbed into TST_YAHAB P3 |
| 3 | DLL | MASHA_Wrapper | CON | SR:J1-40 | | | | -- | | Pin: SR:A-J1/40 -> SR:J1-40 |
| 4 | DLL | MASHA_Wrapper | CON | SR:J1-47 | | | | -- | | Pin: SR:A-J1/47 -> SR:J1-47 |
| 5 | DLL | MASHA_Wrapper | INIT_SDLC | thermal | SDLC SLAVE | | | -- | | Hebrew P1 "thermi" -> thermal |
| 6 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | delay MIL 500 |
| 7 | DLL | MASHA_Wrapper | FLIR_TX_RX | $3290 | CONTROL | 0 | | 50 | | tol: 50 (lower=50, upper=50) |
| 8 | DLL | MASHA_Wrapper | INIT_GAL | CHAN-A | YAHAB | SLAVE | | -- | | |
| 9 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $3057E | MASK | - | $90 | | WRITE: uses MASK var ($00FF) as P3; tol on result: $90 (lower=$90, upper=$90, HEX) |
| 10 | DLL | MASHA_Wrapper | INIT_SDLC | thermal | SDLC SLAVE | | | -- | | |
| 11 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | delay MIL 500 |
| 12 | DLL | MASHA_Wrapper | FLIR_TX_RX | $32FF | CONTROL | 0 | | 50 | | tol: 50 |
| 13 | DLL | MASHA_Wrapper | INIT_GAL | CHAN-A | YAHAB | SLAVE | | -- | | |
| 14 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $3057E | MASK | - | $FF | | WRITE with MASK; tol: $FF (lower=$FF, upper=$FF, HEX) |
| 15 | DLL | MASHA_Wrapper | DISCON | SR:J1-40 | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | DISCON | SR:J1-47 | | | | -- | | |
| 17 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**String SetValue Absorption:** `set MASK $00FF` -- MASK is used as P3 in TST_YAHAB steps 9 and 14. The variable MASK should be set to "$00FF" and passed as the value parameter.

**TST_YAHAB Output Rows:** Steps 9, 14 produce 3 rows each. $00D2 is a dual-port read; result checked against $90 / $FF.

**LocalVars:** MASK

**Notes:**
- $00D2 = read from dual-port memory (CPU2 side)
- FLIR_TX_RX communicates via SDLC protocol
- INIT_SDLC initializes the SDLC link; Hebrew param "thermi" = thermal mode
- Tolerance $90: lower=$90, upper=$90, HEX
- Tolerance $FF: lower=$FF, upper=$FF, HEX
- Tolerance 50: lower=50, upper=50 (frame count)

---

---

## Test 126 -- CPU1:DSP Initialization

**Purpose:** Test the CPU1 DSP (Digital Signal Processor) initialization -- verifies RESET line toggling and watchdog behavior by reading digital output state.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init (implied from seq context) |
| 2 | DLL | MASHA_Wrapper | RD_DIGITAL | J1-41 | 1 | | | LOW | | Pin: A-J1/41 -> J1-41; tol: LOW (0, 0, BULEAN) |
| 3 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $007E | $0001 | - | OK | | WRITE |
| 4 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | delay MIL 500 |
| 5 | DLL | MASHA_Wrapper | RD_DIGITAL | J1-41 | 1 | | | HIGH | | tol: HIGH (1, 1, BULEAN) |
| 6 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $007E | $0000 | - | OK | | WRITE |
| 7 | SystemSteps | Wait | -- | 500 | -- | -- | -- | -- | | delay MIL 500 |
| 8 | DLL | MASHA_Wrapper | RD_DIGITAL | J1-41 | 1 | | | LOW | | tol: LOW |
| 9 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $007E | $0001 | - | OK | RESET test | WRITE |
| 10 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $1980 | $0100 | - | OK | Sent RESET via Port 1980 of the card I/O_INT | WRITE |
| 11 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 12 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $1980 | 0 | - | OK | | WRITE |
| 13 | SystemSteps | Wait | -- | 25000 | -- | -- | -- | -- | | delay SEC 25 |
| 14 | DLL | MASHA_Wrapper | RD_DIGITAL | J1-41 | 1 | | | LOW | | tol: LOW |
| 15 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**LocalVars:** None

**Notes:**
- RD_DIGITAL reads a single digital line (pin J1-41, 1 bit)
- $00C5 = write to I/O port (CPU1 side)
- $00D5 = write to I/O port (CPU2 side)
- Port $1980 = I/O_INT card, used to send RESET signal
- 25-second delay after RESET allows watchdog cycle to complete
- Tolerance LOW: lower=0, upper=0, BULEAN
- Tolerance HIGH: lower=1, upper=1, BULEAN

---

---

## Test 127 -- Initialization (DAC2 Reset Verification)

**Purpose:** Verify DAC2 output before and after RESET -- measures DAC2 at -9V, sends RESET via I/O_INT port, then verifies DAC2 returns to 0V.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init |
| 2 | DLL | MASHA_Wrapper | DMM_SETUP | VDC | AUTO-DMM | MID | | -- | | |
| 3 | DLL | MASHA_Wrapper | TST_YAHAB | $00C7 | $1FCFE | -9V | - | OK | MEASURE DAC2 | WRITE ($00C7) |
| 4 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 5 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | J7-25 | J4-28GND | | -- | | Pin: A-J7/25 -> J7-25 |
| 6 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 7 | DLL | MASHA_Wrapper | DMM_READ | | | | | -9V(DAC) | MEASURE DAC2 | tol: -9.02 to -8.98, VOLT; DisplayName="MEASURE DAC2", Record=1, CompactReport=1, MinPhrase="NA" |
| 8 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | J7-25 | J4-28GND | | -- | | |
| 9 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $1980 | $0100 | - | OK | Sent RESET via Port 1980 of the card I/O_INT | WRITE |
| 10 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 11 | DLL | MASHA_Wrapper | TST_YAHAB | $00D5 | $1980 | 0 | - | OK | | WRITE |
| 12 | SystemSteps | Wait | -- | 25000 | -- | -- | -- | -- | | delay SEC 25 |
| 13 | DLL | MASHA_Wrapper | CON_MAT | DMM-1 | J7-25 | J4-28GND | | -- | | |
| 14 | SystemSteps | Wait | -- | 200 | -- | -- | -- | -- | | delay MIL 200 |
| 15 | DLL | MASHA_Wrapper | DMM_READ | | | | | 0V | | tol: -0.5 to 0.5, VOLT; DisplayName="MEASURE DAC2 after RESET", Record=1, CompactReport=1, MinPhrase="NA" |
| 16 | DLL | MASHA_Wrapper | DISCON_MAT | DMM-1 | J7-25 | J4-28GND | | -- | | |
| 17 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**LocalVars:** None

**Notes:**
- DAC2 is written to -9V via $00C7 command, measured via DMM
- After RESET (port $1980), DAC2 should return to 0V
- Tolerance -9V(DAC): lower=-9.02, upper=-8.98, VOLT
- Tolerance 0V: lower=-0.5, upper=0.5, VOLT

---

---

## Test 128 -- FIFO

**Purpose:** Full initialization sequence for FIFO communication test -- includes hardware setup (GAL, RS232 connections, power supply), GALSLAVE communication verification, and CPU ELBIT programming.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | WR_DIGITAL | SET A | 1 | 0 | | -- | | |
| 3 | DLL | MASHA_Wrapper | RESET_COMM | | | | | -- | | |
| 4 | DLL | MASHA_Wrapper | RS422_DIS | | | | | -- | | RS422-DIS -> RS422_DIS (method name) |
| 5 | DLL | MASHA_Wrapper | INIT_GAL | CHAN-A | YAHAB | SLAVE | | -- | | |
| 6 | DLL | MASHA_Wrapper | CON | L-01-01 | | | | -- | FIFO: MREQ_IN (B-J1/57) <-> SREQ_IN (A-J1/55) | |
| 7 | DLL | MASHA_Wrapper | CON | J2-25-40 | | | | -- | System ON/OFF SWITCH - ON | Pin: A-J2/25-40 -> J2-25-40 |
| 8 | DLL | MASHA_Wrapper | CON | A+:CON-DIS | | | | -- | Connect communication GAL | Pin: A+:CON/DIS -> A+:CON-DIS |
| 9 | DLL | MASHA_Wrapper | CON | A-:CON-DIS | | | | -- | | Pin: A-:CON/DIS -> A-:CON-DIS |
| 10 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 11 | DLL | MASHA_Wrapper | CON | B+:CON-DIS | | | | -- | | Pin: B+:CON/DIS -> B+:CON-DIS |
| 12 | SystemSteps | Wait | -- | 1000 | -- | -- | -- | -- | | delay SEC 1 |
| 13 | DLL | MASHA_Wrapper | CON | B-:CON-DIS | | | | -- | | Pin: B-:CON/DIS -> B-:CON-DIS |
| 14 | SystemSteps | Wait | -- | 3000 | -- | -- | -- | -- | | delay SEC 3 |
| 15 | DLL | MASHA_Wrapper | WR_DIGITAL | J5-20 | 1 | 0 | | -- | | Pin: A-J5/20 -> J5-20 |
| 16 | DLL | MASHA_Wrapper | CON | J7-17 | | | | -- | | Pin: A-J7/17(SR -> J7-17 |
| 17 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | Power supply | |
| 18 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 19 | SystemSteps | Wait | -- | 5000 | -- | -- | -- | -- | | delay SEC 5 |
| 20 | SystemSteps | Wait | -- | 5000 | -- | -- | -- | -- | | delay SEC 5 |
| 21 | SystemSteps | Wait | -- | 5000 | -- | -- | -- | -- | | delay SEC 5 |
| 22 | SystemSteps | Wait | -- | 5000 | -- | -- | -- | -- | | delay SEC 5 (total 20s for BUILT-IN test) |
| 23 | DLL | MASHA_Wrapper | GALSLAVE | 4 | 27 | 0 | | OK | | tol: OK (always pass) |
| 24 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 25 | DLL | MASHA_Wrapper | GALSLAVE | 4 | 29 | 0 | | OK | | tol: OK |
| 26 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 27 | DLL | MASHA_Wrapper | GALSLAVE | 4 | 28 | 0 | | OK | | tol: OK |
| 28 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 29 | DLL | MASHA_Wrapper | RESET_COMM | | | | | -- | Exit from voltage | |
| 30 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 31 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 32 | DLL | MASHA_Wrapper | INIT_GAL | CHAN-A | MAARAH INT | SLAVE | | -- | | |
| 33 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 34 | SystemSteps | Wait | -- | 20000 | -- | -- | -- | -- | | delay SEC 20 |
| 35 | DLL | MASHA_Wrapper | GALSLAVE | 4 | 1 | 1 | | OK | | tol: OK |
| 36 | SystemSteps | Wait | -- | 2000 | -- | -- | -- | -- | | delay SEC 2 |
| 37 | DLL | MASHA_Wrapper | RESET_COMM | | | | | -- | Exit from voltage | |
| 38 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 39 | DLL | MASHA_Wrapper | CON | J7-22 | | | | -- | LOAD_RUN_2, program cpu elbit | Pin: A-J7/22(SR -> J7-22 |
| 40 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | UUT power supply | |
| 41 | SystemSteps | Wait | -- | 20000 | -- | -- | -- | -- | | delay SEC 20 |
| 42 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | UUT power disconnect | |
| 43 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 44 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 45 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 46 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |

**LocalVars:** None

**Notes:**
- Complex initialization: RESET, GAL init, power supply, communication links
- RS422-DIS mapped as RS422_DIS in wrapper (dash to underscore)
- 4 x 5-second delays = 20 seconds for YAHAB BUILT-IN test
- GALSLAVE communicates with the GAL slave device (params: channel, command, data)
- INIT_GAL with "MAARAH INT" = system internal mode
- Programming section loads firmware ("LOAD_RUN_2") via RS232
- No test_end line -- utility sequence

---

---

## Test 130 -- Initialization (Memory Test)

**Purpose:** Comprehensive YAHAB card memory test -- reads memory pages, writes test patterns (AA/55/A0 flash unlock sequences), verifies I/O ports with read-back, then cleans memory.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | idr | A: Init | EMPTY | EMPTY | EMPTY | -- | | Init |
| 2 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10560 | $FFFF | 0 | OK | INIT, Read MEMORY | READ ($00C2) |
| 3 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10200 | $FFFF | 0 | OK | | READ |
| 4 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10201 | $FFFF | 0 | OK | | READ |
| 5 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10501 | $FFFF | 0 | OK | page NO 21 | READ |
| 6 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10502 | $FFFF | 0 | OK | | READ |
| 7 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $12A81 | $FFFF | 0 | OK | page NO 171 | READ |
| 8 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $12A82 | $FFFF | 0 | OK | | READ |
| 9 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $10560 | $FFFF | 0 | OK | | READ ($00D2 = CPU2 side) |
| 10 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $10200 | $FFFF | 0 | OK | | READ |
| 11 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $10201 | $FFFF | 0 | OK | | READ |
| 12 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $10203 | $FFFF | 0 | OK | | READ |
| 13 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $10205 | $FFFF | 0 | OK | | READ |
| 14 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $10481 | $FFFF | 0 | OK | | READ |
| 15 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $10485 | $FFFF | 0 | OK | | READ |
| 16 | DLL | MASHA_Wrapper | TST_YAHAB | $00D2 | $10501 | $FFFF | 0 | OK | | READ |
| 17 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $1054F | $FFFF | 0 | OK | | READ |
| 18 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10551 | $FFFF | 0 | OK | | READ |
| 19 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10552 | $FFFF | 0 | OK | | READ |
| 20 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10553 | $FFFF | 0 | OK | | READ |
| 21 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10554 | $FFFF | 0 | OK | | READ |
| 22 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10555 | $FFFF | 0 | OK | | READ |
| 23 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10556 | $FFFF | 0 | OK | | READ |
| 24 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10557 | $FFFF | 0 | OK | | READ |
| 25 | DLL | MASHA_Wrapper | TST_YAHAB | $00C2 | $10557 | $FFFF | 0 | OK | | READ (duplicate) |
| 26 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $1AAAA | $00AA | 0 | OK | Write MEMORY (flash unlock seq) | WRITE ($00C3) |
| 27 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $15554 | $0055 | 0 | OK | | WRITE |
| 28 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $1AAAA | $00A0 | 0 | OK | | WRITE |
| 29 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $1AAAB | $00AA | 0 | OK | | WRITE |
| 30 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $15555 | $0055 | 0 | OK | | WRITE |
| 31 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $1AAAB | $00A0 | 0 | OK | | WRITE |
| 32 | DLL | MASHA_Wrapper | TST_YAHAB | $00D3 | $1AAAA | $00AA | 0 | OK | Write MEMORY (CPU2 flash) | WRITE ($00D3) |
| 33 | DLL | MASHA_Wrapper | TST_YAHAB | $00D3 | $15554 | $0055 | 0 | OK | | WRITE |
| 34 | DLL | MASHA_Wrapper | TST_YAHAB | $00D3 | $1AAAA | $00A0 | 0 | OK | | WRITE |
| 35 | DLL | MASHA_Wrapper | TST_YAHAB | $00D3 | $1AAAB | $00AA | 0 | OK | | WRITE |
| 36 | DLL | MASHA_Wrapper | TST_YAHAB | $00D3 | $15555 | $0055 | 0 | OK | | WRITE |
| 37 | DLL | MASHA_Wrapper | TST_YAHAB | $00D3 | $1AAAB | $00A0 | 0 | OK | | WRITE |
| 38 | DLL | MASHA_Wrapper | TST_YAHAB | $00D3 | $10200 | $0044 | 0 | OK | | WRITE |
| 39 | DLL | MASHA_Wrapper | TST_YAHAB | $00D3 | $10201 | $0055 | 0 | OK | | WRITE |
| 40 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10560 | $0022 | 0 | OK | | WRITE |
| 41 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10200 | $0044 | 0 | OK | | WRITE |
| 42 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10201 | $0055 | 0 | OK | | WRITE |
| 43 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10501 | $0033 | 0 | OK | page NO 21 | WRITE |
| 44 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10502 | $0055 | 0 | OK | | WRITE |
| 45 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $12A81 | $0022 | 0 | OK | page NO 171 | WRITE |
| 46 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $12A82 | $0044 | 0 | OK | | WRITE |
| 47 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $1054F | $0011 | 0 | OK | | WRITE |
| 48 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10551 | $0022 | 0 | OK | | WRITE |
| 49 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10552 | $0033 | 0 | OK | | WRITE |
| 50 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10553 | $0044 | 0 | OK | | WRITE |
| 51 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10554 | $0055 | 0 | OK | | WRITE |
| 52 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10555 | $0066 | 0 | OK | | WRITE |
| 53 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10556 | $0077 | 0 | OK | | WRITE |
| 54 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10557 | $0088 | 0 | OK | | WRITE |
| 55 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10557 | $0088 | 0 | OK | | WRITE (duplicate) |
| 56 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $10540 | $0011 | 0 | OK | Write to I/O | WRITE ($00C5) |
| 57 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $10580 | $0011 | 0 | OK | | WRITE |
| 58 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $12AC0 | $0011 | 0 | OK | | WRITE |
| 59 | DLL | MASHA_Wrapper | TST_YAHAB | $00C5 | $12B00 | $0011 | 0 | OK | | WRITE |
| 60 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $10540 | $FFFF | 0 | OK | Read from I/O | READ ($00C6) |
| 61 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $10580 | $FFFF | 0 | OK | | READ |
| 62 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $12AC0 | $FFFF | 0 | OK | | READ |
| 63 | DLL | MASHA_Wrapper | TST_YAHAB | $00C6 | $12B00 | $FFFF | 0 | OK | | READ |
| 64 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10540 | $0000 | 0 | OK | Clean MEMORY | WRITE |
| 65 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $10580 | $0000 | 0 | OK | | WRITE |
| 66 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $12AC0 | $0000 | 0 | OK | | WRITE |
| 67 | DLL | MASHA_Wrapper | TST_YAHAB | $00C3 | $12B00 | $0000 | 0 | OK | | WRITE |
| 68 | InfoMessage | SubTest | -- | -- | -- | -- | -- | -- | Standard result display | call UNCOND |

**TST_YAHAB Output Rows:** All 67 TST_YAHAB steps produce 3 rows each. All use direction=0 and tolerance OK.
- $00C2 = read memory (CPU1), $00D2 = read memory (CPU2)
- $00C3 = write memory (CPU1), $00D3 = write memory (CPU2)
- $00C5 = write I/O (CPU1), $00C6 = read I/O (CPU1)

**LocalVars:** None

**Notes:**
- Flash unlock sequence: Write $AA to $AAAA, $55 to $5554, $A0 to $AAAA (standard AMD flash pattern)
- Tests memory pages: 0, 21, 171 on CPU1; various addresses on CPU2
- I/O port test: write $0011, read back, then clean with $0000
- All tolerances are OK (always pass) -- the test verifies the YAHAB card responds without error

---

---

## Test 132 -- Exit from Voltage (Firmware Programming: han_el_2)

**Purpose:** Firmware programming sequence for "han_el_2" binary -- connects serial/power, runs firmware download, disconnects.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~270s | After pressing key, firmware burn will take ~270 seconds | | | OK | | screen 83 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210347 | | | | | -- | | Legacy command sequence |
| 6 | DLL | MASHA_Wrapper | CMD_3210348 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-22 | | | | -- | | Pin: A-J7/22(SR -> J7-22 |
| 8 | DLL | MASHA_Wrapper | CMD_3210349 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J1-27 | | | | -- | | Pin: A-J1/27(SR -> J1-27 |
| 10 | DLL | MASHA_Wrapper | CMD_3210350 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J1-28 | | | | -- | | Pin: A-J1/28(SR -> J1-28 |
| 12 | DLL | MASHA_Wrapper | CMD_3210351 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210352 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210353 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | han_el_2 | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210354 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210355 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210356 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210357 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- All CMD_ functions are DLL calls to MASHA_Wrapper -- legacy relay/command sequences
- `run han_el_2` downloads firmware binary via RS232 serial (SerialFunctions.run)
- Screen 44 = "UUT switch OFF", Screen 83 = "Burn ~270s", Screen 49 = "UUT switch ON"
- 3 serial pins connected: J7-22, J1-27, J1-28 (SR = serial connections)

---

---

## Test 134 -- Exit from Voltage (Firmware Programming: elbmanak)

**Purpose:** Firmware programming sequence for "elbmanak" binary -- identical structure to test 132 with different firmware file and CMD numbers.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~270s | After pressing key, firmware burn will take ~270 seconds | | | OK | | screen 83 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210370 | | | | | -- | | |
| 6 | DLL | MASHA_Wrapper | CMD_3210371 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-22 | | | | -- | | Pin: A-J7/22(SR -> J7-22 |
| 8 | DLL | MASHA_Wrapper | CMD_3210372 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J1-27 | | | | -- | | Pin: A-J1/27(SR -> J1-27 |
| 10 | DLL | MASHA_Wrapper | CMD_3210373 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J1-28 | | | | -- | | Pin: A-J1/28(SR -> J1-28 |
| 12 | DLL | MASHA_Wrapper | CMD_3210374 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210375 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210376 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | elbmanak | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210377 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210378 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210379 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210380 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- Same structure as test 132; firmware file = "elbmanak"
- Serial pins: J7-22, J1-27, J1-28

---

---

## Test 135 -- Exit from Voltage (Firmware Programming: elomanak)

**Purpose:** Firmware programming sequence for "elomanak" binary -- uses different serial pins (J7-21, J7-33, J7-47) and screen 82 (~110s burn).

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~110s | After pressing key, firmware burn will take ~110 seconds | | | OK | | screen 82 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210381 | | | | | -- | | |
| 6 | DLL | MASHA_Wrapper | CMD_3210382 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-21 | | | | -- | | Pin: A-J7/21(SR -> J7-21 |
| 8 | DLL | MASHA_Wrapper | CMD_3210383 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J7-33 | | | | -- | | Pin: A-J7/33(SR -> J7-33 |
| 10 | DLL | MASHA_Wrapper | CMD_3210384 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J7-47 | | | | -- | | Pin: A-J7/47(SR -> J7-47 |
| 12 | DLL | MASHA_Wrapper | CMD_3210385 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210386 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210387 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | elomanak | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210388 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210389 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210390 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210391 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- Different serial pins: J7-21, J7-33, J7-47 (ELOP CPU programming interface)
- Screen 82 = "Burn ~110s" (shorter than 83's ~270s)
- Firmware file = "elomanak"
- dummy at end skipped

---

---

## Test 136 -- Exit from Voltage (Firmware Programming: ver4elbi)

**Purpose:** Firmware programming sequence for "ver4elbi" (version 4 ELBIT) binary.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~270s | After pressing key, firmware burn will take ~270 seconds | | | OK | | screen 83 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210403 | | | | | -- | | |
| 6 | DLL | MASHA_Wrapper | CMD_3210404 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-22 | | | | -- | | Pin: A-J7/22(SR -> J7-22 |
| 8 | DLL | MASHA_Wrapper | CMD_3210405 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J1-27 | | | | -- | | Pin: A-J1/27(SR -> J1-27 |
| 10 | DLL | MASHA_Wrapper | CMD_3210406 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J1-28 | | | | -- | | Pin: A-J1/28(SR -> J1-28 |
| 12 | DLL | MASHA_Wrapper | CMD_3210407 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210408 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210409 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | ver4elbi | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210410 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210411 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210412 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210413 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- Same structure as test 132; firmware = "ver4elbi" (ELBIT version 4)
- Serial pins: J7-22, J1-27, J1-28 (ELBIT CPU interface)

---

---

## Test 137 -- Exit from Voltage (Firmware Programming: ver4elop)

**Purpose:** Firmware programming sequence for "ver4elop" (version 4 ELOP) binary -- uses ELOP serial pins.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~110s | After pressing key, firmware burn will take ~110 seconds | | | OK | | screen 82 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210414 | | | | | -- | | |
| 6 | DLL | MASHA_Wrapper | CMD_3210415 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-21 | | | | -- | | Pin: A-J7/21(SR -> J7-21 |
| 8 | DLL | MASHA_Wrapper | CMD_3210416 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J7-33 | | | | -- | | Pin: A-J7/33(SR -> J7-33 |
| 10 | DLL | MASHA_Wrapper | CMD_3210417 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J7-47 | | | | -- | | Pin: A-J7/47(SR -> J7-47 |
| 12 | DLL | MASHA_Wrapper | CMD_3210418 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210419 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210420 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | ver4elop | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210421 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210422 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210423 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210424 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- Same structure as test 135; firmware = "ver4elop" (ELOP version 4)
- ELOP serial pins: J7-21, J7-33, J7-47
- Screen 82 = ~110s burn time
- dummy at end skipped

---

---

## Test 138 -- Exit from Voltage (Firmware Programming: ver5elbi)

**Purpose:** Firmware programming sequence for "ver5elbi" (version 5 ELBIT) binary.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~270s | After pressing key, firmware burn will take ~270 seconds | | | OK | | screen 83 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210426 | | | | | -- | | |
| 6 | DLL | MASHA_Wrapper | CMD_3210427 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-22 | | | | -- | | Pin: A-J7/22(SR -> J7-22 |
| 8 | DLL | MASHA_Wrapper | CMD_3210428 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J1-27 | | | | -- | | Pin: A-J1/27(SR -> J1-27 |
| 10 | DLL | MASHA_Wrapper | CMD_3210429 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J1-28 | | | | -- | | Pin: A-J1/28(SR -> J1-28 |
| 12 | DLL | MASHA_Wrapper | CMD_3210430 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210431 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210432 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | ver5elbi | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210433 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210434 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210435 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210436 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- ELBIT serial pins: J7-22, J1-27, J1-28
- Screen 83 = ~270s burn time
- Firmware = "ver5elbi" (ELBIT version 5)

---

---

## Test 139 -- Exit from Voltage (Firmware Programming: ver5elop)

**Purpose:** Firmware programming sequence for "ver5elop" (version 5 ELOP) binary.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~110s | After pressing key, firmware burn will take ~110 seconds | | | OK | | screen 82 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210437 | | | | | -- | | |
| 6 | DLL | MASHA_Wrapper | CMD_3210438 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-21 | | | | -- | | Pin: A-J7/21(SR -> J7-21 |
| 8 | DLL | MASHA_Wrapper | CMD_3210439 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J7-33 | | | | -- | | Pin: A-J7/33(SR -> J7-33 |
| 10 | DLL | MASHA_Wrapper | CMD_3210440 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J7-47 | | | | -- | | Pin: A-J7/47(SR -> J7-47 |
| 12 | DLL | MASHA_Wrapper | CMD_3210441 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210442 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210443 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | ver5elop | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210444 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210445 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210446 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210447 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- ELOP serial pins: J7-21, J7-33, J7-47
- Screen 82 = ~110s burn time
- Firmware = "ver5elop" (ELOP version 5)
- dummy at end skipped

---

---

## Test 140 -- Exit from Voltage (Firmware Programming: ver6elbi)

**Purpose:** Firmware programming sequence for "ver6elbi" (version 6 ELBIT) binary.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~270s | After pressing key, firmware burn will take ~270 seconds | | | OK | | screen 83 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210448 | | | | | -- | | |
| 6 | DLL | MASHA_Wrapper | CMD_3210449 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-22 | | | | -- | | Pin: A-J7/22(SR -> J7-22 |
| 8 | DLL | MASHA_Wrapper | CMD_3210450 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J1-27 | | | | -- | | Pin: A-J1/27(SR -> J1-27 |
| 10 | DLL | MASHA_Wrapper | CMD_3210451 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J1-28 | | | | -- | | Pin: A-J1/28(SR -> J1-28 |
| 12 | DLL | MASHA_Wrapper | CMD_3210452 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210453 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210454 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | ver6elbi | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210455 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210456 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210457 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210458 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- ELBIT serial pins: J7-22, J1-27, J1-28
- Screen 83 = ~270s burn time
- Firmware = "ver6elbi" (ELBIT version 6)

---

---

## Test 141 -- Exit from Voltage (Firmware Programming: ver6elop)

**Purpose:** Firmware programming sequence for "ver6elop" (version 6 ELOP) binary.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~110s | After pressing key, firmware burn will take ~110 seconds | | | OK | | screen 82 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210459 | | | | | -- | | |
| 6 | DLL | MASHA_Wrapper | CMD_3210460 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-21 | | | | -- | | Pin: A-J7/21(SR -> J7-21 |
| 8 | DLL | MASHA_Wrapper | CMD_3210461 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J7-33 | | | | -- | | Pin: A-J7/33(SR -> J7-33 |
| 10 | DLL | MASHA_Wrapper | CMD_3210462 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J7-47 | | | | -- | | Pin: A-J7/47(SR -> J7-47 |
| 12 | DLL | MASHA_Wrapper | CMD_3210463 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210464 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210465 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | ver6elop | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210466 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210467 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210468 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210469 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- ELOP serial pins: J7-21, J7-33, J7-47
- Screen 82 = ~110s burn time
- Firmware = "ver6elop" (ELOP version 6)
- dummy at end skipped

---

---

## Test 142 -- Exit from Voltage (Firmware Programming: ver_1579)

**Purpose:** Firmware programming sequence for "ver_1579" binary -- uses ELOP serial pins.

| Step | OTM Type | DLL / System | Method | P1 | P2 | P3 | P4 | Result/Tol | DiagnosticRemark | Notes |
|------|----------|-------------|--------|----|----|----|----|------------|------------------|-------|
| 1 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 2 | DLL | MASHA_Wrapper | CON | +5V(PS-02) | | | | -- | | |
| 3 | InfoMessage | Prompt | -- | UUT switch OFF | Move UUT power switch to OFF (upper position) | | | OK | | screen 44 IN KEY |
| 4 | InfoMessage | Prompt | -- | Burn ~110s | After pressing key, firmware burn will take ~110 seconds | | | OK | | screen 82 IN KEY |
| 5 | DLL | MASHA_Wrapper | CMD_3210555 | | | | | -- | | |
| 6 | DLL | MASHA_Wrapper | CMD_3210556 | | | | | -- | | |
| 7 | DLL | MASHA_Wrapper | CON | J7-21 | | | | -- | | Pin: A-J7/21(SR -> J7-21 |
| 8 | DLL | MASHA_Wrapper | CMD_3210557 | | | | | -- | | |
| 9 | DLL | MASHA_Wrapper | CON | J7-33 | | | | -- | | Pin: A-J7/33(SR -> J7-33 |
| 10 | DLL | MASHA_Wrapper | CMD_3210558 | | | | | -- | | |
| 11 | DLL | MASHA_Wrapper | CON | J7-47 | | | | -- | | Pin: A-J7/47(SR -> J7-47 |
| 12 | DLL | MASHA_Wrapper | CMD_3210559 | | | | | -- | | |
| 13 | DLL | MASHA_Wrapper | CON_PS_HP | 24V | V-4Hi/4Lo | V/GND | 4A | -- | | |
| 14 | DLL | MASHA_Wrapper | CMD_3210560 | | | | | -- | | |
| 15 | DLL | MASHA_Wrapper | CMD_3210561 | | | | | -- | | |
| 16 | DLL | MASHA_Wrapper | run | ver_1579 | 0 | 0 | 0 | -- | | Firmware download via RS232 |
| 17 | DLL | MASHA_Wrapper | CMD_3210562 | | | | | -- | | |
| 18 | DLL | MASHA_Wrapper | CMD_3210563 | | | | | -- | | |
| 19 | InfoMessage | Prompt | -- | UUT switch ON | Move UUT power switch to ON (lower position) | | | OK | | screen 49 IN KEY |
| 20 | DLL | MASHA_Wrapper | DCON_PS_HP | | | | | -- | | |
| 21 | DLL | MASHA_Wrapper | RESET | RESET NO.4 | | | | -- | | |
| 22 | DLL | MASHA_Wrapper | CMD_3210564 | | | | | -- | | |
| 23 | DLL | MASHA_Wrapper | DISCON | +5V(PS-02) | | | | -- | | |
| 24 | DLL | MASHA_Wrapper | IdrClrFlg | Exit from Voltage | EMPTY | EMPTY | EMPTY | -- | | |
| 25 | DLL | MASHA_Wrapper | IdrClrFlg | A: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 26 | DLL | MASHA_Wrapper | IdrClrFlg | B: Init | EMPTY | EMPTY | EMPTY | -- | | |
| 27 | DLL | MASHA_Wrapper | CMD_3210565 | | | | | -- | | |

**LocalVars:** None

**Notes:**
- ELOP serial pins: J7-21, J7-33, J7-47
- Screen 82 = ~110s burn time
- Firmware = "ver_1579" (version 1579 -- likely a specific build number)
- dummy at end skipped

---

## Summary -- Firmware Programming Tests Pattern (132, 134-142)

Tests 132, 134-142 all follow an identical structure -- firmware programming via RS232:

| Test | Firmware | Screen | Serial Pins | CPU |
|------|----------|--------|-------------|-----|
| 132 | han_el_2 | 83 (~270s) | J7-22, J1-27, J1-28 | ELBIT |
| 134 | elbmanak | 83 (~270s) | J7-22, J1-27, J1-28 | ELBIT |
| 135 | elomanak | 82 (~110s) | J7-21, J7-33, J7-47 | ELOP |
| 136 | ver4elbi | 83 (~270s) | J7-22, J1-27, J1-28 | ELBIT |
| 137 | ver4elop | 82 (~110s) | J7-21, J7-33, J7-47 | ELOP |
| 138 | ver5elbi | 83 (~270s) | J7-22, J1-27, J1-28 | ELBIT |
| 139 | ver5elop | 82 (~110s) | J7-21, J7-33, J7-47 | ELOP |
| 140 | ver6elbi | 83 (~270s) | J7-22, J1-27, J1-28 | ELBIT |
| 141 | ver6elop | 82 (~110s) | J7-21, J7-33, J7-47 | ELOP |
| 142 | ver_1579 | 82 (~110s) | J7-21, J7-33, J7-47 | ELOP |

Pattern: ELBIT CPU uses pins J7-22, J1-27, J1-28 with ~270s burn. ELOP CPU uses pins J7-21, J7-33, J7-47 with ~110s burn.

All share the same flow:
1. RESET NO.4
2. CON +5V(PS-02)
3. Screen 44 (UUT switch OFF) -- IN KEY
4. Screen 82/83 (burn time warning) -- IN KEY
5. CMD pair (pre-setup)
6. CON serial pins (interleaved with CMD)
7. CON_PS_HP 24V/4A
8. CMD pair (post-setup)
9. `run` firmware_file 0 0 0
10. CMD pair (post-run)
11. Screen 49 (UUT switch ON) -- IN KEY
12. DCON_PS_HP
13. RESET NO.4
14. CMD (post-reset)
15. DISCON +5V(PS-02)
16. IdrClrFlg x3 (Exit/A/B)
17. CMD (final)

---

## Tolerance Reference (used in this batch)

| Name | Lower | Upper | Units |
|------|-------|-------|-------|
| OK | -99999999 | 999999999 | INT |
| PASS | 1 | 1 | BULEAN |
| HIGH | 1 | 1 | BULEAN |
| LOW | 0 | 0 | BULEAN |
| $24 | $24 | $25 | HEX |
| $90 | $90 | $90 | HEX |
| $FF | $FF | $FF | HEX |
| 50 | 50 | 50 | (none) |
| -9V(DAC) | -9.02 | -8.98 | VOLT |
| 0V | -0.5 | 0.5 | VOLT |
| 0V+/-100mV | -0.1 | 0.1 | VOLT |
| 8.1+/-0.2V | 7.9 | 8.3 | VOLT |
| -8.1+/-0.2V | -8.3 | -7.9 | VOLT |
| 40ms | 0.03 | 0.05 | SEC |

---

---

## Test 19 -- Power Supply Voltage Check

### Purpose
Verifies that the 24V power supply output reads correctly in ON and OFF states.
With the front-panel switch OFF, measures voltage against the 24V≤2V tolerance (22-24V).
With the switch ON, measures voltage against the 0±5V tolerance (-5 to +5V, i.e., near zero).
Uses IdrClrFlg/idr for exit-from-voltage housekeeping at start and end.

### Steps: 22 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | label="Exit from Voltage", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 2 | idr | MASHA_Wrapper.SystemFunctions.idr | label="Exit from Voltage", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 3 | DMM_SETUP | MASHA_Wrapper.DmmFunctions.DMM_SETUP | mode="VDC", range="AUTO-DMM", resolution="MID" | -- | |
| 4 | InfoMessage (IN KEY) | TestExecutive.SystemSteps | caption="Switch to OFF", body="Move front panel switch to OFF position", type=IN KEY | -- | screen 40 IN KEY |
| 5 | CON_PS_HP | MASHA_Wrapper.PowerSupplyFunctions.CON_PS_HP | voltage="24V", sense="V-4Hi/4Lo", ground="V/GND", current="4A" | -- | Power supply |
| 6 | CON | MASHA_Wrapper.MatrixFunctions.CON | device="+5V(PS-02)" | -- | |
| 7 | Wait | TestExecutive.SystemSteps | duration=2, unit=SEC | -- | |
| 8 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J2-53", pin2="J2-04" | -- | DiagnosticRemark: "24VPS" |
| 9 | Wait | TestExecutive.SystemSteps | duration=200, unit=MIL | -- | |
| 10 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: 22<=X<=24 VOLT, DisplayName="24VPS", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | 24V≤2V |
| 11 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J2-53", pin2="J2-04" | -- | |
| 12 | InfoMessage (IN KEY) | TestExecutive.SystemSteps | caption="Switch to ON", body="Move front panel switch to ON position", type=IN KEY | -- | screen 41 IN KEY |
| 13 | Wait | TestExecutive.SystemSteps | duration=2, unit=SEC | -- | |
| 14 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J2-53", pin2="J2-04" | -- | DiagnosticRemark: "24VPS" |
| 15 | Wait | TestExecutive.SystemSteps | duration=200, unit=MIL | -- | |
| 16 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=5 VOLT, DisplayName="24VPS", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | 0±5V |
| 17 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J2-53", pin2="J2-04" | -- | |
| 18 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | label="Exit from Voltage", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 19 | idr | MASHA_Wrapper.SystemFunctions.idr | label="Exit from Voltage", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 20 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | label="A: Init", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 21 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | label="B: Init", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 22 | InfoMessage | TestExecutive.SystemSteps (SubTest) | caption="Standard Section", body="Start of section" | -- | call UNCOND (standard results display) |

### Notes
- `screen 50 |NO STOP` (lines 8, 12) -- skipped (status display, no operator action).
- `screen 40 |IN KEY` (line 6) -- InfoMessage: caption="Switch to OFF", body="Move front panel switch to OFF position". Operator presses key to continue.
- `screen 41 |IN KEY` (line 21) -- InfoMessage: caption="Switch to ON", body="Move front panel switch to ON position".
- Remark separator `---` lines skipped. Remark "Power supply" (line 9) is a separator context remark, not a signal name, so it becomes DiagnosticRemark on CON_PS_HP context only. Remark "24VPS" (lines 15, 25) sets DiagnosticRemark on CON_MAT and carries forward as DisplayName for DMM_READ.
- Pin cleaning: `A-J2/53` -> `J2-53`, `A-J2/04GND` -> `J2-04` (GND suffix stripped).
- Tolerance `24V≤2V` resolved from tolerance_mapping.json: lower=22, upper=24, units=VOLT.
- Tolerance `0±5V` resolved from tolerance_mapping.json: lower=-5, upper=5, units=VOLT.
- Both DMM_READ cycles measure the same pins (J2-53 / J2-04): first with switch OFF (expecting ~24V supply active), second with switch ON (expecting near 0V because switch connects load that pulls voltage to ~0V).
- `IdrClrFlg |יציה ממתח` (lines 2-3): Hebrew "Exit from Voltage" housekeeping at test start.
- `IdrClrFlg |A :אתחול` / `|B :אתחול` (lines 33-34): label="A: Init" / "B: Init" cleanup at test end.
- `call |UNCOND |קטע סטנדרט |התחלת הקטע |0` -> SubTest InfoMessage (standard results display subroutine).
- `test_end` skipped (OTM handles test boundaries).

---

---

## Test 20 -- Cable Continuity (SHORT Test)

### Purpose
Verifies cable wiring continuity for 24 signal lines using 2-wire resistance measurement.
Each cycle: CON_MAT (route signal to DMM) -> DMM_READ (SHORT tolerance: -5 to 30 OHM) -> DISCON_MAT.
Signals tested: GND (4 pins), GND 5V, MIRR.TACHO.LO, TXDA_2, RXDA_2, GAL A+ (3 pins),
GAL A- (3 pins), GAL B+ (3 pins), GAL B- (3 pins), SPU_ON, TV_V SYNC, MRS,
KOAH -10V, KOAH +10V, POT CEN/-TACHO, POT CEN/+TACHO, SPARE-RELAY KOACH,
CONNECT GAGASH+R, COMS_RET.
IdrClrFlg/idr for exit-from-voltage at start, DISCON +5V(PS-02) + IdrClrFlg A/B init at end.

### Steps: 98 | LocalVars: none

| Pos | Function | DLL/Class | Inputs | Outputs/Criteria | Remark |
|-----|----------|-----------|--------|------------------|--------|
| 1 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | label="Exit from Voltage", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 2 | idr | MASHA_Wrapper.SystemFunctions.idr | label="Exit from Voltage", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 3 | Wait | TestExecutive.SystemSteps | duration=1, unit=SEC | -- | |
| 4 | DMM_SETUP | MASHA_Wrapper.DmmFunctions.DMM_SETUP | mode="R-2-WIRES", range="AUTO-DMM", resolution="MID" | -- | |
| 5 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-25", pin2="J8-CD" | -- | DiagnosticRemark: "GND" |
| 6 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GND", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 7 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-25", pin2="J8-CD" | -- | |
| 8 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-32", pin2="J8-CD" | -- | DiagnosticRemark: "GND" |
| 9 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GND", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 10 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-32", pin2="J8-CD" | -- | |
| 11 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-07", pin2="J8-CD" | -- | DiagnosticRemark: "GND" |
| 12 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GND", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 13 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-07", pin2="J8-CD" | -- | |
| 14 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J5-93", pin2="J8-CD" | -- | DiagnosticRemark: "GND" |
| 15 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GND", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 16 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J5-93", pin2="J8-CD" | -- | |
| 17 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J8-CD", pin2="J2-57" | -- | DiagnosticRemark: "GND 5V" |
| 18 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GND 5V", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 19 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J2-57", pin2="J8-CD" | -- | Note: DISCON swaps pin order vs CON -- follows TXT exactly |
| 20 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J3-54", pin2="J8-CD" | -- | DiagnosticRemark: "MIRR.TACHO.LO" |
| 21 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="MIRR.TACHO.LO", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 22 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J3-54", pin2="J8-CD" | -- | |
| 23 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-27", pin2="J7-04" | -- | DiagnosticRemark: "TXDA_2" |
| 24 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="TXDA_2", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 25 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-27", pin2="J7-04" | -- | |
| 26 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-28", pin2="J7-18" | -- | DiagnosticRemark: "RXDA_2" |
| 27 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="RXDA_2", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 28 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-28", pin2="J7-18" | -- | |
| 29 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-15", pin2="J2-12" | -- | DiagnosticRemark: "GAL A+" |
| 30 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL A+", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 31 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-15", pin2="J2-12" | -- | |
| 32 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-15", pin2="J5-62" | -- | DiagnosticRemark: "GAL A+" (continued) |
| 33 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL A+", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 34 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-15", pin2="J5-62" | -- | |
| 35 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-15", pin2="J7-27" | -- | DiagnosticRemark: "GAL A+" (continued) |
| 36 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL A+", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 37 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-15", pin2="J7-27" | -- | |
| 38 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-14", pin2="J2-06" | -- | DiagnosticRemark: "GAL A-" |
| 39 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL A-", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 40 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-14", pin2="J2-08" | -- | Note: DISCON uses J2-08 but CON used J2-06 -- TXT anomaly, reproduced faithfully |
| 41 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-14", pin2="J5-51" | -- | DiagnosticRemark: "GAL A-" (continued) |
| 42 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL A-", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 43 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-14", pin2="J5-51" | -- | |
| 44 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-14", pin2="J7-28" | -- | DiagnosticRemark: "GAL A-" (continued) |
| 45 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL A-", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 46 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-14", pin2="J7-28" | -- | |
| 47 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-12", pin2="J2-14" | -- | DiagnosticRemark: "GAL B+" |
| 48 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL B+", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 49 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-12", pin2="J2-14" | -- | |
| 50 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-12", pin2="J5-04" | -- | DiagnosticRemark: "GAL B+" (continued) |
| 51 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL B+", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 52 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-12", pin2="J5-04" | -- | |
| 53 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-12", pin2="J7-30" | -- | DiagnosticRemark: "GAL B+" (continued) |
| 54 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL B+", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 55 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-12", pin2="J7-30" | -- | |
| 56 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-28", pin2="J7-18" | -- | DiagnosticRemark: "GAL B-" |
| 57 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL B-", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 58 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-28", pin2="J7-18" | -- | |
| 59 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-28", pin2="J7-18" | -- | DiagnosticRemark: "GAL B-" (continued) |
| 60 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL B-", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 61 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-28", pin2="J7-18" | -- | |
| 62 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-28", pin2="J7-18" | -- | DiagnosticRemark: "GAL B-" (continued) |
| 63 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="GAL B-", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 64 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-28", pin2="J7-18" | -- | |
| 65 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-39", pin2="J2-64" | -- | DiagnosticRemark: "SPU_ON" |
| 66 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="SPU_ON", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 67 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-39", pin2="J2-64" | -- | |
| 68 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J1-46", pin2="J2-65" | -- | DiagnosticRemark: "TV_V SYNC" |
| 69 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="TV_V SYNC", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 70 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J1-46", pin2="J2-65" | -- | |
| 71 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J2-15", pin2="J5-81" | -- | DiagnosticRemark: "MRS" |
| 72 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="MRS", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 73 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J2-15", pin2="J5-81" | -- | |
| 74 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-11", pin2="J5-35" | -- | DiagnosticRemark: "KOAH -10V" |
| 75 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="KOAH -10V", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 76 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-11", pin2="J5-35" | -- | |
| 77 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-12", pin2="J5-36" | -- | DiagnosticRemark: "KOAH +10V" |
| 78 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="KOAH +10V", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 79 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-12", pin2="J5-36" | -- | |
| 80 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-13", pin2="J5-25" | -- | DiagnosticRemark: "POT CEN/-TACHO" |
| 81 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="POT CEN/-TACHO", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 82 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-13", pin2="J5-25" | -- | |
| 83 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-14", pin2="J5-26" | -- | DiagnosticRemark: "POT CEN/+TACHO" |
| 84 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="POT CEN/+TACHO", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 85 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-14", pin2="J5-26" | -- | |
| 86 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-15", pin2="J5-16" | -- | DiagnosticRemark: "SPARE-RELAY KOACH" |
| 87 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="SPARE-RELAY KOACH", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 88 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-15", pin2="J5-16" | -- | |
| 89 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J4-29", pin2="J5-08" | -- | DiagnosticRemark: "CONNECT GAGASH+R" |
| 90 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="CONNECT GAGASH+R", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 91 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J4-29", pin2="J5-08" | -- | |
| 92 | CON_MAT | MASHA_Wrapper.MatrixFunctions.CON_MAT | device="DMM-1", pin1="J9-20", pin2="J4-16" | -- | DiagnosticRemark: "COMS_RET" |
| 93 | DMM_READ | MASHA_Wrapper.DmmFunctions.DMM_READ | -- | RetVal: -5<=X<=30 OHM, DisplayName="COMS_RET", VarComparisonTypes=1, Record=1, CompactReport=1, MinPhrase="NA", MaxPhrase="NA", VarMinsCriteriaVars=0, VarMaxsCriteriaVars=0, AddCaption2Report=1, StatusReport=0 | SHORT |
| 94 | DISCON_MAT | MASHA_Wrapper.MatrixFunctions.DISCON_MAT | device="DMM-1", pin1="J9-20", pin2="J4-16" | -- | |
| 95 | DISCON | MASHA_Wrapper.MatrixFunctions.DISCON | device="+5V(PS-02)" | -- | |
| 96 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | label="A: Init", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 97 | IdrClrFlg | MASHA_Wrapper.SystemFunctions.IdrClrFlg | label="B: Init", param2="EMPTY", param3="EMPTY", param4="EMPTY" | -- | |
| 98 | InfoMessage | TestExecutive.SystemSteps (SubTest) | caption="Standard Section", body="Start of section" | -- | call UNCOND (standard results display) |

### Notes
- `screen 50 |NO STOP` (line 2) -- skipped (status display, no operator action).
- `IdrClrFlg |יציה ממתח` / `idr |יציה ממתח` (lines 3-4) -- Hebrew "Exit from Voltage" housekeeping at test start.
- DMM_SETUP uses mode="R-2-WIRES" (resistance measurement, 2-wire method).
- Tolerance SHORT resolved from tolerance_mapping.json: lower=-5, upper=30, units=OHM.
- Pin cleaning rules applied: `A-J1/25` -> `J1-25`, `A-J8/C;D` -> `J8-CD` (C;D means C and D pins joined, rendered as "CD"), `A-J2/04GND` -> `J2-04` (GND suffix stripped), `A-J4/16GND` -> `J4-16`.
- Remark carries forward as DiagnosticRemark to CON_MAT and as DisplayName to DMM_READ. Empty remark lines between GAL sub-cycles (e.g., between A+/A-/B+/B- pin 2 and pin 3) inherit the last named remark.
- GAL A- first cycle (Pos 38-40): DISCON_MAT uses J2-08 but CON_MAT used J2-06. TXT anomaly (line 64 vs line 62) reproduced faithfully.
- GAL B- three cycles (Pos 56-64): all three TXT cycles use identical pins J1-28/J7-18 (same as RXDA_2). Appears to be a TXT copy error for the GAL B- sub-pins. Reproduced faithfully from TXT.
- GND 5V cycle (Pos 17-19): CON_MAT has pin1="J8-CD", pin2="J2-57" but DISCON_MAT swaps to pin1="J2-57", pin2="J8-CD". Follows TXT line 29 vs line 31 exactly.
- `DISCON |+5V(PS-02)` (TXT line 150) -- after all 24 measurement cycles, before IdrClrFlg A/B. No "Exit from Voltage" IdrClrFlg at test end (only A/B Init cleanup).
- `IdrClrFlg |A :אתחול` / `|B :אתחול` (TXT lines 151-152) -- label="A: Init" / "B: Init".
- `call |UNCOND |קטע סטנדרט |התחלת הקטע |0` -> SubTest InfoMessage (standard results display subroutine).
- `test_end` skipped (OTM handles test boundaries).
- Step count: 4 setup (IdrClrFlg, idr, Wait, DMM_SETUP) + 24 x 3 measurement triplets (72) + 1 DISCON + 2 IdrClrFlg + 1 SubTest call = 80 OTM steps. Positions shown are sequential 1-98 including the 4 setup steps.

---

