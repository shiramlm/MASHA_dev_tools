"""Generate Excel file documenting all Friendly Name rules for OTM test steps."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "Friendly Name Rules"

# Styles
header_font = Font(bold=True, size=11, color="FFFFFF")
header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
category_font = Font(bold=True, size=12, color="1F4E79")
category_fill = PatternFill(start_color="D6E4F0", end_color="D6E4F0", fill_type="solid")
thin_border = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin"),
)
wrap = Alignment(wrap_text=True, vertical="center")

# Column widths
ws.column_dimensions["A"].width = 18
ws.column_dimensions["B"].width = 32
ws.column_dimensions["C"].width = 38
ws.column_dimensions["D"].width = 35
ws.column_dimensions["E"].width = 45

HEADERS = ["Function", "Current Step Name", "Friendly Name Pattern", "Example", "Notes"]

# All rules organized by category
categories = [
    ("Measurement Functions", [
        ["DMM_READ (with pins)", "{pin1} to {pin2}", "{signal}: {pin1} to {pin2}", "GND: A-J1/25 to A-J8/C;D", "signal = last remark before this step"],
        ["DMM_READ (no pins)", "last_signal or 'DMM Read'", "{signal}: Measure {dmm_mode}", "+5V: Measure DC Voltage", "dmm_mode from last DMM_SETUP (VDC/VAC/OHM/etc)"],
        ["TST_YAHAB", "YAHAB: {signal}", "YAHAB {R/W} {addr}: {signal}", "YAHAB Read $1196: C_AMP", "R/W from param, addr from param"],
        ["comp_param", "Compare: {signal}", "{signal}: {expected}+/-{tol}", "VOLTAGE: -2+/-0.1", "expected and tolerance from params"],
        ["tst", "Check: {signal}", "Check {signal} [{tolerance}]", "Check AMP_OUT [+5V]", "tolerance name from result column"],
        ["PS_READ", "Read Power Supply", "PS Read: {signal}", "PS Read: Output Voltage", "signal from remark"],
        ["TC_READ", "Read Thermocouple", "Counter Read: {signal}", "Counter Read: TIME A-B", "signal from remark"],
        ["SCOP_READ / SCOP-READ", "SCOP_READ(CH1, FREQ, ...)", "Scope {meas}: {signal} [CH{n}]", "Scope FREQ: ELEVATION [CH1]", "meas=param2, signal=remark, n from SCOP-CH1"],
        ["store_mes (with pins)", "{pin1} to {pin2}", "{signal}: {pin1} to {pin2} (store)", "GND: A-J1/25 to A-J8/C;D (store)", "Same as DMM_READ but marked (store)"],
    ]),
    ("Power Supply", [
        ["CON_PS_HP", "Power ON: 24V / 4A", "Power ON: {v} @ {curr}", "Power ON: 24V @ 4A", "v=param1, curr=param2"],
        ["DCON_PS_HP", "Power OFF", "Power OFF", "Power OFF", "No parameters needed"],
        ["PS_V_SET", "Set Voltage: 5V", "Set Voltage: {v}", "Set Voltage: 5V", "v=param1"],
        ["PS_I_SET", "Set Current: 2A", "Set Current: {curr}", "Set Current: 2A", "curr=param1"],
        ["CON_PS", "CON_PS(PS1, ...)", "PS ON: {supply} @ {v}", "PS ON: PS1 @ 5V", "supply=param1, v=param2"],
        ["DCON_PS", "DCON_PS(PS1)", "PS OFF: {supply}", "PS OFF: PS1", "supply=param1"],
    ]),
    ("Analog Output (NI DAQmx)", [
        ["CON_AO_DC", "CON_AO_DC(A-J9/27, 0V)", "AO DC ON: {ch} {v}", "AO DC ON: A-J9/27 5V", "ch=param1, v=param2"],
        ["AO_SET", "AO_SET(DAC, -9V)", "AO Set: {pin} {v}", "AO Set: DAC -9V", "pin=param1, v=param2"],
        ["DCON_AO_DC", "DCON_AO_DC(A-J9/27)", "AO DC OFF: {ch}", "AO DC OFF: A-J9/27", "ch=param1"],
        ["CON_AO_AC", "CON_AO_AC(2V, 1KHZ)", "AO AC ON: {amp} @ {freq}", "AO AC ON: 2V @ 1KHZ", "amp=param1, freq=param2"],
        ["DCON_AO_AC", "DCON_AO_AC(ch)", "AO AC OFF: {ch}", "AO AC OFF: CH1", "ch=param1"],
    ]),
    ("Scope (Oscilloscope)", [
        ["SCOP_SETUP / SCOP-SETUP", "SCOP_SETUP(SCOP-CH1, 16V, ...)", "Scope Setup: CH{n} {range} {coupling}", "Scope Setup: CH1 16V DC", "n from SCOP-CH1, range=param2, coupling=param4"],
        ["SCOP_READ / SCOP-READ", "SCOP_READ(SCOP-CH1, FREQ, ...)", "Scope {meas}: {signal} [CH{n}]", "Scope FREQ: ELEVATION [CH1]", "meas=param2, signal=remark"],
        ["START_SCOP / START-SCOP", "START_SCOP(SCOP-CH1, ...)", "Scope Trigger: CH{n} @ {level}", "Scope Trigger: CH1 @ 3V", "n from SCOP-CH1, level=param2"],
    ]),
    ("Digital I/O", [
        ["WR_DIGITAL", "WR_DIGITAL(A-J5/96, 1)", "Digital Write: {pin} ON", "Digital Write: A-J5/96 ON", "ON when val=1, OFF when val=0"],
        ["RD_DIGITAL", "RD_DIGITAL(pin)", "Digital Read: {pin}", "Digital Read: A-J5/96", "pin=param1"],
    ]),
    ("Servo", [
        ["SERVO_MUX", "SERVO_MUX(MUXT-2 INP)", "Servo MUX: {ch}", "Servo MUX: MUXT-2 INP", "ch=param1"],
        ["SERVO_GAIN", "SERVO_GAIN(ch, gain)", "Servo Gain: {ch} = {gain}", "Servo Gain: CH1 = 0.5", "ch=param1, gain=param2"],
        ["SERVO_CAL", "SERVO_CAL(ch, p1, p2)", "Servo Cal: {ch} [{p1} to {p2}]", "Servo Cal: CH1 [0 to 5V]", "ch=param1, uses 'to' not arrows"],
    ]),
    ("Counter / Pulse", [
        ["TC_SETUP", "TC_SETUP(TIME A-B, 3, 3, ...)", "Counter Setup: {mode}", "Counter Setup: TIME A-B", "mode=param1"],
        ["TC_READ", "Read Thermocouple", "Counter Read: {signal}", "Counter Read: pulse width", "signal from remark"],
        ["SET_DG_PLS", "SET_DG_PLS(target, ...)", "Pulse: {target} [{dur}]", "Pulse: A-J5/10 [100ms]", "target=param1, dur=param2 if available"],
    ]),
    ("Resolver", [
        ["RO_SET", "RO_SET(RO-01, 11.8V, 0)", "Resolver Set: {resolver} = {v} @ {angle}", "Resolver Set: RO-01 = 11.8V @ 0 deg", "resolver=param1, v=param2, angle=param3"],
        ["CON_RO", "CON_RO(RO-01, A-J3/19;21)", "Resolver ON: {resolver} to {pins}", "Resolver ON: RO-01 to A-J3/19;21", "resolver=param1, pins=param2"],
        ["DISCON_RO", "DISCON_RO(RO-01)", "Resolver OFF: {resolver}", "Resolver OFF: RO-01", "resolver=param1"],
        ["CON_VREF", "CON_VREF(RO-01, REF EXTERN, 1)", "Ref Voltage: {resolver} {ref}", "Ref Voltage: RO-01 REF EXTERN", "resolver=param1, ref=param2"],
        ["CON_DO_10", "CON_DO_10(p1, p2)", "10V Interface: {p1} {p2}", "10V Interface: ON A-J9/05", "p1=param1, p2=param2"],
    ]),
    ("Matrix / Switching", [
        ["CON", "CON(PS)", "Relay ON: {device}", "Relay ON: PS", "device=param1"],
        ["DISCON", "DISCON(PS)", "Relay OFF: {device}", "Relay OFF: PS", "device=param1"],
        ["CON_MAT", "CON_MAT(pin1, pin2)", "Matrix ON: {pin1} to {pin2}", "Matrix ON: A-J1/25 to A-J8/C;D", "pin1=param1, pin2=param2. Absorbed into DMM_READ in Excel report but separate step in OTM"],
        ["DISCON_MAT", "DISCON_MAT(pin1, pin2)", "Matrix OFF: {pin1} to {pin2}", "Matrix OFF: A-J1/25 to A-J8/C;D", "pin1=param1, pin2=param2. Skipped in Excel report but separate step in OTM"],
    ]),
    ("DMM Setup", [
        ["DMM_SETUP", "Configure DMM: DC Voltage", "DMM Setup: {mode} [{range}]", "DMM Setup: DC Voltage [AUTO]", "mode=param1 (human-readable), range=param2"],
    ]),
    ("System / Init", [
        ["IdrClrFlg", "Clear flags and initialize", "Init: Clear Flags", "Init: Clear Flags", "No parameters"],
        ["idr", "Clear flags and initialize", "Init: IDR Status", "Init: IDR Status", "No parameters"],
        ["RESET", "RESET(mode)", "System Reset: {mode}", "System Reset: FULL", "mode=param1"],
        ["RESET_COMM", "RESET_COMM()", "Reset Communications", "Reset Communications", "No parameters"],
        ["INIT_SLOOP", "INIT_SLOOP()", "Init Loop (legacy)", "Init Loop (legacy)", "Legacy function"],
        ["SPEC_INIT", "SPEC_INIT(file, n)", "Spectrum Init: {file}", "Spectrum Init: SPEC6.INI", "file=param1"],
    ]),
    ("Data / Calculation", [
        ["calculate", "rg-TIME + 1", "{dest} = {a} {op} {b}", "rg-TIME = rg-TIME + 1", "dest/a/b/op from params"],
    ]),
    ("Flow Control (unchanged)", [
        ["delay", "Delay: {duration}", "Delay: {duration}", "Delay: 500ms", "Same as current"],
        ["screen", "screen IN KEY / OUT / etc", "screen IN KEY / OUT / etc", "-", "Same as current"],
        ["case", "case / end_case", "case / end_case", "-", "Same as current"],
        ["label / call", "label / call", "label / call", "-", "Same as current"],
    ]),
]

row = 1

# Title
ws.merge_cells("A1:E1")
title_cell = ws["A1"]
title_cell.value = "MASHA - Friendly Name Rules for OTM Test Steps"
title_cell.font = Font(bold=True, size=14, color="1F4E79")
title_cell.alignment = Alignment(horizontal="center")
row = 3

# Legend
ws.merge_cells(f"A{row}:E{row}")
ws[f"A{row}"].value = "Convention: use 'to' (not arrows), ON/OFF for digital (not =1/=0), signal name from last remark"
ws[f"A{row}"].font = Font(italic=True, size=10, color="666666")
row += 2

for cat_name, rules in categories:
    # Category header
    ws.merge_cells(f"A{row}:E{row}")
    cell = ws[f"A{row}"]
    cell.value = cat_name
    cell.font = category_font
    cell.fill = category_fill
    cell.border = thin_border
    for col_letter in ["B", "C", "D", "E"]:
        ws[f"{col_letter}{row}"].fill = category_fill
        ws[f"{col_letter}{row}"].border = thin_border
    row += 1

    # Column headers
    for col_idx, header in enumerate(HEADERS, 1):
        cell = ws.cell(row=row, column=col_idx, value=header)
        cell.font = header_font
        cell.fill = header_fill
        cell.border = thin_border
        cell.alignment = Alignment(horizontal="center")
    row += 1

    # Data rows
    for rule in rules:
        for col_idx, val in enumerate(rule, 1):
            cell = ws.cell(row=row, column=col_idx, value=val)
            cell.border = thin_border
            cell.alignment = wrap
        row += 1

    row += 1  # blank row between categories

# =============================================
# Tab 2: Missing Functions (found in TXT files)
# =============================================
ws2 = wb.create_sheet("Missing Functions")

ws2.column_dimensions["A"].width = 18
ws2.column_dimensions["B"].width = 12
ws2.column_dimensions["C"].width = 12
ws2.column_dimensions["D"].width = 38
ws2.column_dimensions["E"].width = 38
ws2.column_dimensions["F"].width = 50
ws2.column_dimensions["G"].width = 55

HEADERS2 = ["Function", "TXT Uses", "Files", "Friendly Name Pattern", "Example", "TXT Sample", "Notes"]

missing_categories = [
    ("Digital I/O", [
        ["RD_DIGITAL", 81, 6,
         "Digital Read: {pin} [{expected}]",
         "Digital Read: A-J4/24 [LOW]",
         "RD_DIGITAL |A-J4/24 |0 | | |LOW",
         "pin=p1, expected value=p2 (0/1), result=LOW/HIGH. Highest priority missing function!"],
    ]),
    ("GAL Communication", [
        ["INIT_GAL", 22, 8,
         "GAL Init: {channel} {target} {role}",
         "GAL Init: CHAN-A YAHAB SLAVE",
         "INIT_GAL |CHAN-A |YAHAB |SLAVE | |",
         "channel=p1, target=p2, role=p3 (MASTER/SLAVE)"],
        ["BODE_GAL", 19, 6,
         "GAL Bode: {spec_file} [{count}]",
         "GAL Bode: SPEC1.DAT [30]",
         "BODE_GAL |SPEC1.DAT |30 | | |PASS",
         "spec_file=p1 (.DAT), count=p2, result=PASS"],
        ["GALSLAVE", 4, 1,
         "GAL Slave: reg {reg} = {val}",
         "GAL Slave: reg 27 = 0",
         "GALSLAVE |4 |27 |0 | |OK",
         "p1=?, p2=register, p3=value. Only in test 128"],
    ]),
    ("SCU (Signal Control Unit)", [
        ["INIT_SCU", 7, 2,
         "SCU Init",
         "SCU Init",
         "INIT_SCU | | | | |",
         "No parameters. Tests 31, 102"],
        ["SCU_in/out", 6, 1,
         "SCU I/O: {target} {addr}",
         "SCU I/O: target $8001",
         "SCU_in/out |target |$8001 |EMPTY |EMPTY |OK",
         "p1=target (Hebrew), p2=address, p3/p4=data or EMPTY. Only test 31"],
    ]),
    ("Communication", [
        ["RS422-DIS", 4, 4,
         "RS422 Disconnect",
         "RS422 Disconnect",
         "RS422-DIS | | | | |",
         "No parameters. Init step in tests 12, 16, 57, 128"],
        ["RS232_INIT", 2, 1,
         "RS232 Init: ch{ch} [{baud}]",
         "RS232 Init: ch3 [$0002]",
         "RS232_INIT |3 |$0002 |$0000 |1 |",
         "p1=channel, p2=config, p3=config2, p4=flag. Only test 37"],
        ["RS232_ST", 1, 1,
         "RS232 Status",
         "RS232 Status",
         "RS232_ST | | | | |OK",
         "No params, result=OK. Only test 37"],
        ["INIT_SDLC", 2, 1,
         "SDLC Init: {target} {mode}",
         "SDLC Init: FLIR SDLC SLAVE",
         "INIT_SDLC |target |SDLC SLAVE | | |",
         "p1=target (Hebrew), p2=mode. Only test 125"],
        ["FLIR_TX_RX", 2, 1,
         "FLIR TX/RX: {cmd} {type}",
         "FLIR TX/RX: $3290 CONTROL",
         "FLIR_TX_RX |$3290 |CONTROL |0 | |50",
         "p1=command, p2=type, p3=flag, result=timeout. Only test 125"],
    ]),
    ("FIFO", [
        ["INIT_FIFO", 1, 1,
         "FIFO Init: {size}",
         "FIFO Init: 11",
         "INIT_FIFO |11 | | | |",
         "p1=size/config. Only test 38"],
        ["START_FIFO", 1, 1,
         "FIFO Start",
         "FIFO Start",
         "START_FIFO | | | | |",
         "No parameters. Only test 38"],
        ["STOP_FIFO", 1, 1,
         "FIFO Stop: {flag}",
         "FIFO Stop: 0",
         "STOP_FIFO |0 | | | |",
         "p1=flag. Only test 38"],
    ]),
    ("Measurement (extra)", [
        ["CON_READ", 3, 2,
         "Connect+Read: {pin1} to {pin2} [{tol}]",
         "Connect+Read: A-J5/12MAT to GND [0V]",
         "CON_READ |A-J5/12MAT |GND | | |0V",
         "p1=pin1, p2=pin2, result=tolerance. Tests 65, 110"],
    ]),
]

row2 = 1

# Title
ws2.merge_cells("A1:G1")
title2 = ws2["A1"]
title2.value = "Missing Functions - Found in TXT but NOT in Friendly Name Rules"
title2.font = Font(bold=True, size=14, color="C00000")
title2.alignment = Alignment(horizontal="center")
row2 = 3

# Summary
ws2.merge_cells(f"A{row2}:G{row2}")
ws2[f"A{row2}"].value = "15 functions used in TXT files were missing from the rules. Total: 227 uses across 22 test files."
ws2[f"A{row2}"].font = Font(italic=True, size=10, color="666666")
row2 += 2

for cat_name, rules in missing_categories:
    # Category header
    ws2.merge_cells(f"A{row2}:G{row2}")
    cell = ws2[f"A{row2}"]
    cell.value = cat_name
    cell.font = category_font
    cell.fill = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")
    cell.border = thin_border
    for col_letter in ["B", "C", "D", "E", "F", "G"]:
        ws2[f"{col_letter}{row2}"].fill = PatternFill(start_color="FCE4D6", end_color="FCE4D6", fill_type="solid")
        ws2[f"{col_letter}{row2}"].border = thin_border
    row2 += 1

    # Column headers
    for col_idx, header in enumerate(HEADERS2, 1):
        cell = ws2.cell(row=row2, column=col_idx, value=header)
        cell.font = header_font
        cell.fill = PatternFill(start_color="C55A11", end_color="C55A11", fill_type="solid")
        cell.border = thin_border
        cell.alignment = Alignment(horizontal="center")
    row2 += 1

    # Data rows
    for rule in rules:
        for col_idx, val in enumerate(rule, 1):
            cell = ws2.cell(row=row2, column=col_idx, value=val)
            cell.border = thin_border
            cell.alignment = wrap
        row2 += 1

    row2 += 1

# Save
out_path = "reports/friendly_name_rules.xlsx"
wb.save(out_path)
print(f"Created: {out_path}")
