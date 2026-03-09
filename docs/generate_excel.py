"""Generate project_tasks.xlsx from task data."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()

# --- Styles ---
header_font = Font(bold=True, color="FFFFFF", size=11)
header_fill = PatternFill("solid", fgColor="4472C4")
done_fill = PatternFill("solid", fgColor="C6EFCE")
progress_fill = PatternFill("solid", fgColor="FFF2CC")
blocked_fill = PatternFill("solid", fgColor="FFC7CE")
not_started_fill = PatternFill("solid", fgColor="F2F2F2")
group_fill = PatternFill("solid", fgColor="D9E2F3")
group_font = Font(bold=True, size=11)
thin_border = Border(
    left=Side(style="thin"), right=Side(style="thin"),
    top=Side(style="thin"), bottom=Side(style="thin")
)
wrap = Alignment(wrap_text=True, vertical="top")

STATUS_FILLS = {
    "DONE": done_fill,
    "IN PROGRESS": progress_fill,
    "BLOCKED": blocked_fill,
    "NOT STARTED": not_started_fill,
}

COLUMNS = ["#", "Group", "Task", "Priority", "Status", "Due Date", "Owner", "Dependencies", "Details", "Management Notes"]
COL_WIDTHS = [5, 28, 38, 10, 14, 12, 16, 28, 55, 45]

# ============================================================
# Sheet 1: YAHAB
# ============================================================
ws = wb.active
ws.title = "YAHAB"

# Header row
for col_idx, (name, width) in enumerate(zip(COLUMNS, COL_WIDTHS), 1):
    cell = ws.cell(row=1, column=col_idx, value=name)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = thin_border
    ws.column_dimensions[get_column_letter(col_idx)].width = width

ws.freeze_panes = "A2"
ws.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}1"

yahab_tasks = [
    # Specifications & Documents
    ("Specifications & Documents", None),
    (1, "Specifications & Documents", "YAHAB Self Test TPD", "CRITICAL", "BLOCKED", "?", "Alex/Yaniv", "Document writing", "ST TPD specification document", "Blocks Shiran's ST coding"),
    (2, "Specifications & Documents", "YAHAB ATP TPD", "HIGH", "IN PROGRESS", "30.3", "Shiran", "Document writing", "ATP TPD specification document", ""),

    # Drivers / Software
    ("Drivers / Software", None),
    (5, "Drivers / Software", "DMM + Power Supply Drivers", "-", "DONE", "-", "Alexei", "-", "BK5490C DMM + ITECH2700 PS - drivers + wrapper complete", "Ready for use in wrapper"),
    (6, "Drivers / Software", "Scope Driver (BK2565)", "HIGH", "IN PROGRESS", "10.3", "Alexei", "Station 2 + scope connection", "BK2565 scope driver - code complete, needs HW verification", "Depends on station 2 + scope hookup + new vs old scope"),
    (7, "Drivers / Software", "Scope Functionality Analysis", "HIGH", "IN PROGRESS", "10.3", "Yaniv", "", "Decode new scope functionality vs legacy scope", ""),
    (8, "Drivers / Software", "Resolver Card Driver", "HIGH", "NOT STARTED", "10.3", "Alexei", "Station + installation", "Resolver simulator card driver", ""),
    (9, "Drivers / Software", "Load Driver", "MEDIUM", "NOT STARTED", "?", "Alexei", "Station + installation", "Electronic load driver (if needed)", ""),
    (10, "Drivers / Software", "6TL Card Driver", "HIGH", "NOT STARTED", "10.3", "Alexei", "Station + installation", "6TL communication card driver", ""),
    (11, "Drivers / Software", "Communication Card + Managed Ethernet", "MEDIUM", "NOT STARTED", "?", "Alexei", "", "Ethernet switch / comm card driver", ""),
    ("11b", "Drivers / Software", "FPGA Card (YAHAB/GAL)", "CRITICAL", "BLOCKED", "?", "Alex/Yaniv", "HW arrival + standalone verification", "FPGA card for YAHAB and GAL communication", "Blocks GAL/YAHAB functions - cannot test until FPGA operational"),

    # Wrapper Functions
    ("YAHAB Wrapper Functions", None),
    (12, "YAHAB Wrapper Functions", "Pin-to-Card Mapping Table", "CRITICAL", "BLOCKED", "10.3", "Alex/Yaniv", "", "Map all YAHAB connector pins to relay card:channel pairs for Config.ini", "Blocks OTM sequence completion"),
    (13, "YAHAB Wrapper Functions", "Servo Mapping (Old HW -> New HW)", "CRITICAL", "BLOCKED", "10.3", "Alex/Yaniv", "", "Translate legacy servo functions to new hardware interfaces", "Blocks OTM sequence completion"),
    (14, "YAHAB Wrapper Functions", "Analog Card - Wrapper Test", "MEDIUM", "NOT STARTED", "", "Shiran", "", "Test DAQmx analog output wrapper on station 1", ""),
    (15, "YAHAB Wrapper Functions", "Wrapper Functions - ATP YAHAB", "HIGH", "IN PROGRESS", "30.3", "Shiran", "Drivers from Alexei", "Work on implemented functions - currently 22/72 done", "Working on what's available"),
    (16, "YAHAB Wrapper Functions", "calculate() Function", "CRITICAL", "NOT STARTED", "", "Shiran", "", "371 uses across all tests. Needs new CalculationFunctions.cs class", "Highest-use pending function"),
    (17, "YAHAB Wrapper Functions", "GAL/YAHAB Communication (10 functions)", "HIGH", "BLOCKED", "", "Shiran", "FPGA card (#11b)", "TST_YAHAB (1,404 uses), INIT_GAL, GALMASTR, GALSLAVE, GAL_MEAS, INIT_FIFO, START_FIFO, STOP_FIFO, BODE_GAL, COMSLFTEST", "~1,500 total uses - BLOCKED: FPGA card must arrive first"),
    (18, "YAHAB Wrapper Functions", "Relay Functions (3 functions)", "HIGH", "NOT STARTED", "", "Shiran", "Relay HW driver (Alexei)", "CON (217 uses), DISCON (132 uses), WR_DIGITAL (163 uses) - 512 total uses", "Needs relay card driver completion"),
    (19, "YAHAB Wrapper Functions", "Measurement Functions (3 functions)", "HIGH", "NOT STARTED", "", "Shiran", "", "comp_param, store_mes, tst - comparison and storage logic, used in 50+ tests", ""),
    (20, "YAHAB Wrapper Functions", "Communication Protocols (9 functions)", "MEDIUM", "NOT STARTED", "", "Shiran", "Comm card driver", "RS232_INIT, RS232_ST, RS422_TXD, RS422-DIS, INIT_SCU, SCU_in, SCU_out, INIT_SDLC, FLIR_TX_RX", "Depends on communication card driver (#11)"),
    (21, "YAHAB Wrapper Functions", "Resolver/Shaft Functions (10 functions)", "MEDIUM", "NOT STARTED", "", "Shiran", "Resolver driver (#8)", "RO_SET, CON_VREF, CON_DO_10, CON_RO, DISCON_RO, CON_RSL, DISCON_RSL, READ_SHAFT, SIM_SHAFT, SPEC_INIT", "Depends on resolver card driver"),
    (22, "YAHAB Wrapper Functions", "Digital I/O & Misc (7 functions)", "LOW", "NOT STARTED", "", "Shiran", "", "RD_DIGITAL, CON_READ, BUZ_MST_RD, BUZ_MST_WR, COMPARE_RD, RI_01_RD, DUMPTIME", "Low usage count"),

    # OTM Sequences
    ("YAHAB OTM Sequences", None),
    (23, "YAHAB OTM Sequences", "OTM Sequences ATP - HW Step Mapping", "HIGH", "NOT STARTED", "15.3", "Alex/Yaniv", "Pin mapping (#12)", "Map hardware steps in each test to physical connections", "Requires pin mapping completion"),
    (24, "YAHAB OTM Sequences", "OTM Sequences ATP - DB Creation", "HIGH", "IN PROGRESS", "30.3", "Shiran", "", "5/142 sequences in DB + 2 demo. 73 tests code-ready (DMM, PS, Scope, Matrix, AO, WR_DIGITAL). Script: create_otm_test.py --all --force", "137 remaining to insert"),
    (25, "YAHAB OTM Sequences", "OTM Sequences ST YAHAB", "HIGH", "NOT STARTED", "", "Shiran", "ST TPD (#1)", "Self Test sequences - separate from ATP", "Blocked by TPD document"),

    # Wrapper Testing Setups
    ("YAHAB Wrapper Testing Setups", None),
    (26, "YAHAB Wrapper Testing", "DMM Wrapper - HW Validation", "HIGH", "NOT STARTED", "", "Shiran", "Station 1", "Verify DMM_SETUP, DMM_READ on real hardware", "Pre-integration validation"),
    (27, "YAHAB Wrapper Testing", "Power Supply Wrapper - HW Validation", "HIGH", "NOT STARTED", "", "Shiran", "Station 1", "Verify CON_PS, PS_V_SET, PS_I_SET, PS_READ, DCON_PS on real hardware", "Pre-integration validation"),
    (28, "YAHAB Wrapper Testing", "Scope Wrapper - HW Validation", "HIGH", "NOT STARTED", "", "Shiran", "Scope driver (#6), Station", "Verify SCOP_SETUP, SCOP_READ, START_SCOP on real hardware", "Pre-integration validation"),
    (29, "YAHAB Wrapper Testing", "Analog Output Wrapper - HW Validation", "MEDIUM", "NOT STARTED", "", "Shiran", "Station 1", "Verify CON_AO_DC, AO_SET, DAQmx output on real hardware", "Pre-integration validation"),
    (30, "YAHAB Wrapper Testing", "Counter Wrapper - HW Validation", "MEDIUM", "NOT STARTED", "", "Shiran", "Station 1", "Verify TC_SETUP, TC_READ, SET_DG_PLS on real hardware", "Pre-integration validation"),
    (31, "YAHAB Wrapper Testing", "Matrix/Relay Wrapper - HW Validation", "HIGH", "NOT STARTED", "", "Shiran", "Relay driver (Alexei)", "Verify CON_MAT, DISCON_MAT, CON, DISCON on real hardware", "Pre-integration validation"),
    (32, "YAHAB Wrapper Testing", "Servo Wrapper - HW Validation", "MEDIUM", "NOT STARTED", "", "Shiran", "Servo mapping (#13)", "Verify SERVO_GAIN, SERVO_CAL, SERVO_MUX on real hardware", "Pre-integration validation"),
    (33, "YAHAB Wrapper Testing", "End-to-End Integration Test", "HIGH", "NOT STARTED", "", "Shiran", "All wrapper validations", "Run full test sequence on station with all hardware connected", "Final validation before delivery"),
]

row = 2
for task in yahab_tasks:
    if task[1] is None:
        # Group header row
        group_name = task[0]
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=len(COLUMNS))
        cell = ws.cell(row=row, column=1, value=group_name)
        cell.font = group_font
        cell.fill = group_fill
        cell.alignment = Alignment(vertical="center")
        for c in range(1, len(COLUMNS) + 1):
            ws.cell(row=row, column=c).border = thin_border
            ws.cell(row=row, column=c).fill = group_fill
        row += 1
    else:
        values = list(task)
        for col_idx, val in enumerate(values, 1):
            cell = ws.cell(row=row, column=col_idx, value=val)
            cell.border = thin_border
            cell.alignment = wrap
            # Color status column
            if col_idx == 5 and val in STATUS_FILLS:
                cell.fill = STATUS_FILLS[val]
        row += 1

# ============================================================
# Sheet 2: KACHBAZ
# ============================================================
ws2 = wb.create_sheet("KACHBAZ")

for col_idx, (name, width) in enumerate(zip(COLUMNS, COL_WIDTHS), 1):
    cell = ws2.cell(row=1, column=col_idx, value=name)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = thin_border
    ws2.column_dimensions[get_column_letter(col_idx)].width = width

ws2.freeze_panes = "A2"
ws2.auto_filter.ref = f"A1:{get_column_letter(len(COLUMNS))}1"

kachbaz_tasks = [
    ("Specifications & Documents - KACHBAZ", None),
    (3, "Specifications & Documents", "KACHBAZ Self Test TPD", "HIGH", "NOT STARTED", "?", "Alex/Yaniv", "", "ST TPD specification for KACHBAZ", ""),
    (4, "Specifications & Documents", "KACHBAZ ATP TPD", "HIGH", "NOT STARTED", "?", "Alex/Yaniv", "", "ATP TPD specification for KACHBAZ", ""),

    ("Software - KACHBAZ", None),
    (34, "Software - KACHBAZ", "KACHBAZ OTM UUT Setup", "MEDIUM", "NOT STARTED", "", "Shiran", "", "Create new KACHBAZ_TestsDefinitions.data DB, register UUT in OTM", ""),
    (35, "Software - KACHBAZ", "KACHBAZ Pin Mapping (Config.ini)", "HIGH", "NOT STARTED", "", "Alex/Yaniv", "", "Map KACHBAZ connector pins to relay card:channel pairs", ""),
    (36, "Software - KACHBAZ", "KACHBAZ Wrapper Functions", "MEDIUM", "NOT STARTED", "", "Shiran", "KACHBAZ TPD (#3, #4)", "Shared DLL - may need KACHBAZ-specific functions if HW differs", ""),
    (37, "Software - KACHBAZ", "KACHBAZ Test Sequences (TXT->JSON->OTM)", "MEDIUM", "NOT STARTED", "", "Shiran", "KACHBAZ test data, pin mapping (#35)", "Parse KACHBAZ test files, generate JSON recipes, insert into OTM DB", ""),
    (38, "Software - KACHBAZ", "KACHBAZ ATP/ST Implementation", "HIGH", "NOT STARTED", "", "Shiran", "TPD (#3, #4), Station 2 (#39)", "Full KACHBAZ test implementation and validation", "Needs final TPD specification"),

    ("Infrastructure - KACHBAZ", None),
    (39, "Infrastructure - KACHBAZ", "Dev Station 2 (KACHBAZ) - Setup", "CRITICAL", "NOT STARTED", "", "Alex", "PC + missing hardware?", "Setup priority: PC -> Scope -> 6TL card", "Critical for Shiran to work in parallel on KACHBAZ"),
    (40, "Infrastructure - KACHBAZ", "Dev Station 2 - VNC User", "LOW", "NOT STARTED", "", "Shiran", "Station 2 setup (#39)", "Configure VNC remote access user for Shiran", ""),
]

row = 2
for task in kachbaz_tasks:
    if task[1] is None:
        group_name = task[0]
        ws2.merge_cells(start_row=row, start_column=1, end_row=row, end_column=len(COLUMNS))
        cell = ws2.cell(row=row, column=1, value=group_name)
        cell.font = group_font
        cell.fill = group_fill
        cell.alignment = Alignment(vertical="center")
        for c in range(1, len(COLUMNS) + 1):
            ws2.cell(row=row, column=c).border = thin_border
            ws2.cell(row=row, column=c).fill = group_fill
        row += 1
    else:
        values = list(task)
        for col_idx, val in enumerate(values, 1):
            cell = ws2.cell(row=row, column=col_idx, value=val)
            cell.border = thin_border
            cell.alignment = wrap
            if col_idx == 5 and val in STATUS_FILLS:
                cell.fill = STATUS_FILLS[val]
        row += 1

# ============================================================
# Sheet 3: Infrastructure & OTM
# ============================================================
ws3 = wb.create_sheet("Infrastructure & OTM")

for col_idx, (name, width) in enumerate(zip(COLUMNS, COL_WIDTHS), 1):
    cell = ws3.cell(row=1, column=col_idx, value=name)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = thin_border
    ws3.column_dimensions[get_column_letter(col_idx)].width = width

ws3.freeze_panes = "A2"

infra_tasks = [
    (41, "Infrastructure", "Dev Station 1 (YAHAB) - Hardware Hookup", "HIGH", "IN PROGRESS", "", "Alex", "Missing hardware? Space?", "Connect all hardware to station table", "Currently used by Alexei for driver development"),
    (42, "OTM Configuration", "OTM Test Naming Convention", "HIGH", "NOT STARTED", "", "Shiran / Alex", "", "Decide final test naming format for OTM display (Excel view)", "Decision required before bulk sequence insertion"),
    (43, "OTM Configuration", "OTM Excel Configuration Files", "MEDIUM", "NOT STARTED", "", "Shiran", "Naming decision (#42)", "Prepare Excel files that OTM uses to display test structure", ""),
    (44, "OTM Configuration", "Sequence Creation Automation", "HIGH", "IN PROGRESS", "", "Shiran", "", "create_otm_test.py automation script - working, 5 sequences inserted so far", "Automates DB insertion from JSON recipes"),
]

for r_idx, task in enumerate(infra_tasks, 2):
    values = list(task)
    for col_idx, val in enumerate(values, 1):
        cell = ws3.cell(row=r_idx, column=col_idx, value=val)
        cell.border = thin_border
        cell.alignment = wrap
        if col_idx == 5 and val in STATUS_FILLS:
            cell.fill = STATUS_FILLS[val]

# ============================================================
# Sheet 4: Completed Work
# ============================================================
ws4 = wb.create_sheet("Completed Work")

completed_cols = ["Item", "Details"]
completed_widths = [35, 80]

for col_idx, (name, width) in enumerate(zip(completed_cols, completed_widths), 1):
    cell = ws4.cell(row=1, column=col_idx, value=name)
    cell.font = header_font
    cell.fill = PatternFill("solid", fgColor="548235")
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = thin_border
    ws4.column_dimensions[get_column_letter(col_idx)].width = width

completed_items = [
    ("DEMO test (#900)", "PS + DMM hardware validation - verified working on target"),
    ("OTM report execution", "Test reports running successfully with pass/fail criteria"),
    ("PS + DMM wrapper", "Full wrapper functions - CON_PS, PS_V_SET, PS_I_SET, PS_READ, DMM_SETUP, DMM_READ"),
    ("Automation pipeline", "TXT -> JSON -> OTM DB pipeline complete (parse_tests.py, create_otm_test.py)"),
    ("Test file conversion", "142 legacy .SEQ files decoded to TXT and parsed to JSON recipes"),
    ("function_mapping.json", "370 entries mapping all CHK functions to C# classes"),
    ("tolerance_mapping.json", "349 tolerance definitions (pass/fail criteria)"),
]

for r_idx, (item, details) in enumerate(completed_items, 2):
    for col_idx, val in enumerate([item, details], 1):
        cell = ws4.cell(row=r_idx, column=col_idx, value=val)
        cell.border = thin_border
        cell.alignment = wrap
        cell.fill = done_fill

# ============================================================
# Sheet 5: Summary
# ============================================================
ws5 = wb.create_sheet("Summary")
wb.move_sheet(ws5, offset=-4)  # Move to first position

summary_cols = ["Metric", "Done", "Total", "%"]
summary_widths = [60, 15, 15, 10]

for col_idx, (name, width) in enumerate(zip(summary_cols, summary_widths), 1):
    cell = ws5.cell(row=1, column=col_idx, value=name)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = Alignment(horizontal="center", vertical="center")
    cell.border = thin_border
    ws5.column_dimensions[get_column_letter(col_idx)].width = width

summary_data = [
    ("Wrapper Functions (C#)", "22", "72 (excl. 39 OTM flow)", "31%"),
    ("Sequences in OTM DB", "5 + 2 demo", "142", "4%"),
    ("Sequences ready to insert (DMM, PS, Scope, Matrix, AO, WR_DIGITAL)", "73", "142", "51%"),
    ("Step coverage of ready sequences", "2,903", "10,879", "~27%"),
    ("Hardware Drivers", "3", "6+", "50%"),
    ("Test Recipes (JSON)", "142", "142", "100%"),
]

for r_idx, row_data in enumerate(summary_data, 2):
    for col_idx, val in enumerate(row_data, 1):
        cell = ws5.cell(row=r_idx, column=col_idx, value=val)
        cell.border = thin_border
        cell.alignment = Alignment(vertical="center")

# Statistics section
stats_row = len(summary_data) + 4
ws5.cell(row=stats_row, column=1, value="Statistics").font = Font(bold=True, size=13)

stats = [
    ("Total Tasks", 44),
    ("DONE", 1),
    ("IN PROGRESS", 6),
    ("BLOCKED", 5),
    ("NOT STARTED", 32),
]
for i, (label, count) in enumerate(stats):
    r = stats_row + 1 + i
    ws5.cell(row=r, column=1, value=label).border = thin_border
    ws5.cell(row=r, column=2, value=count).border = thin_border
    if label in STATUS_FILLS:
        ws5.cell(row=r, column=1).fill = STATUS_FILLS[label]
        ws5.cell(row=r, column=2).fill = STATUS_FILLS[label]

# Owner breakdown
owner_row = stats_row + len(stats) + 3
ws5.cell(row=owner_row, column=1, value="By Owner").font = Font(bold=True, size=13)
owner_headers = ["Owner", "Total", "Done", "In Progress", "Blocked", "Not Started"]
for col_idx, h in enumerate(owner_headers, 1):
    cell = ws5.cell(row=owner_row + 1, column=col_idx, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.border = thin_border

owners = [
    ("Shiran", 25, 0, 3, 1, 21),
    ("Alex/Yaniv", 9, 0, 1, 4, 4),
    ("Alexei", 5, 1, 1, 0, 3),
    ("Alex", 3, 0, 1, 0, 2),
    ("Shiran/Alex", 2, 0, 0, 0, 2),
]
for i, owner_data in enumerate(owners):
    r = owner_row + 2 + i
    for col_idx, val in enumerate(owner_data, 1):
        cell = ws5.cell(row=r, column=col_idx, value=val)
        cell.border = thin_border

# Save
output_path = r"c:\Users\User\Documents\GitHub\MASHA\docs\project_tasks.xlsx"
wb.save(output_path)
print(f"Created: {output_path}")
