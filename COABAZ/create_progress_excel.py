"""
Create COABAZ progress tracking Excel file.
Columns: מספר רצף, שם, כתיבת הרצף בOTM, אינטגרציה, פונקציות WRAPPER
"""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

SEQUENCES = [
    (1,  "אתחול מערכת ראשי"),
    (2,  "תפריט בחירה"),
    (3,  "אתחול אוטומטי 1 (ai_start 1)"),
    (4,  "אתחול אוטומטי 2 (ai_start 2)"),
    (5,  "אתחול אוטומטי 3 (ai_start 5)"),
    (6,  "ATP"),
    (7,  "ATP_SCR / תנאי BIT"),
    (8,  "בדיקת התנגדות COAH"),
    (9,  "ניווט / case"),
    (10, "ניתוק מתחים ללקוח"),
    (11, "מסך מידע"),
    (12, "אתחול אוטומטי 4 (ai_start 7)"),
    (13, "תנאי התחלה / אתחול"),
    (16, "ניתוק עומסים"),
    (17, "חיבור עומסים"),
    (18, "ניתוק עומסים"),
    (19, "תנאי התחלה לבדיקת BIT פנימי"),
    (20, "תנאי התחלה / התנעת יחידה"),
    (21, "בדיקת חיוט אדמות בבית היחידה"),
    (22, "בדיקת צריכת זרם של היחידה ללא עומסים"),
    (23, "בדיקת מתחי ספק V5 של היחידה בעומס"),
    (24, "בדיקת מתחי ספק +51 ביחידה בעומס"),
    (25, "בדיקת מתחי ספק CD של היחידה בעומס"),
    (26, "בדיקת מעגל גיבוי MAR ביחידה"),
    (27, "בדיקת מתחי כרטיס SPG ביחידה בעומס"),
    (28, "בדיקת ערוצי A/D"),
    (29, "בדיקת טבלאות תקלה ריקות לאחר BIT פנימי"),
    (30, "בדיקת פסיקות"),
    (31, "בדיקת דיסקריטים"),
    (32, "בדיקת דיסקריטים"),
    (33, "בדיקת דיסקריטים"),
    (34, "בדיקת דיסקריטים"),
    (35, "בדיקת דיסקריטים"),
    (36, "בדיקת דיסקריטים"),
    (37, "בדיקת דיסקריטים"),
    (38, "בדיקת דיסקריטים"),
    (39, "בדיקת דיסקריטי יציאה"),
    (40, "בדיקת אות FAULT J1/7 (WATCH DOG)"),
    (41, "בדיקת דיסקריטי יציאה"),
    (42, "בדיקת דיסקריטי יציאה"),
    (43, "בדיקת ערוצי A/D (דרך קריאה ב-A/D)"),
    (44, "בדיקת ערוצי A/D"),
    (45, "בדיקת ערוצי התמרת טמפ'"),
    (46, "בדיקת ערוצי A/D"),
    (47, "בדיקת ערוצי A/D"),
    (48, "בדיקת ערוצי A/D"),
    (49, "בדיקת ערוצי A/D"),
    (50, "בדיקת ערוצי A/D"),
    (51, "בדיקת ערוצי A/D"),
    (52, "בדיקת ערוצי A/D"),
    (53, "בדיקת ערוצי A/D"),
    (54, "בדיקת ערוצי A/D"),
    (55, "בדיקת ערוצי A/D"),
    (56, "בדיקת ערוצי A/D"),
    (57, "בדיקת ערוצי A/D"),
    (58, "בדיקת ערוצי A/D"),
    (59, "בדיקת ערוצי A/D"),
    (60, "בדיקת ערוצי A/D"),
    (61, "בדיקת ערוץ כניסה מקודד אופטי (SHAFT ENCODER)"),
    (62, "בדיקת מעגלי הגנת זרם"),
    (63, "בדיקת הקפצת קנה"),
    (64, "בדיקת יציאות בק\"ש"),
    (65, "בדיקת מסכם צדוד במצב כח"),
    (66, "בדיקת מסכם צדוד במצב יצוב"),
    (67, "בדיקת מסכם הגבהה במצב כח"),
    (68, "בדיקת מסכם הגבהה במצב יצוב"),
    (69, "בדיקת פונקצית תמסורת חוג הגבהה במצב כוח"),
    (70, "בדיקת פונקצית תמסורת חוג הגבהה במצב יצוב"),
    (71, "בדיקת פונקצית תמסורת חוג צדוד במצב כוח"),
    (72, "בדיקת פונקצית תמסורת חוג צדוד במצב יצוב"),
    (73, "בדיקת פונקצית תמסורת חוג ג'ירו הגבהה"),
    (74, "בדיקת פונקצית תמסורת חוג ג'ירו צדוד"),
    (75, "בדיקת ערוצי A/D"),
    (76, "בדיקת ערוצי A/D"),
    (77, "בדיקת ערוצי A/D"),
    (78, "בדיקת פעולת שעון זמן פעולה"),
    (80, "בדיקת מתח כניסה ליחידה ודיודה CR2"),
    (81, "בדיקת מתח סוללת גיבוי"),
    (82, "בדיקת מתח יחוס 5V1"),
    (83, "בדיקת הפעלת ממסרי המצמדים"),
    (84, "בדיקת ערוצי A/D"),
    (85, "איתחול MVD למדידת מתח חילופין"),
    (86, "כיול A/D (דגימה)"),
    (87, "כיול A/D לולאה"),
    (88, "כיול סרבו / PEL_ERR"),
    (89, "בדיקת גרסה פנימית (INTERN_VER)"),
]

# Phase 1 seqs (DMM only, no TSTCEU_COM) - already targeted
PHASE1 = {8, 21, 23, 24, 25, 80, 81, 82, 84}

STATUS_OPTIONS = '"לא התחיל,בתהליך,הושלם,לא רלוונטי"'

wb = openpyxl.Workbook()
ws = wb.active
ws.title = "כחב\"ז - מעקב התקדמות"

# RTL
ws.sheet_view.rightToLeft = True

# Colors
HEADER_FILL   = PatternFill("solid", fgColor="1F4E79")
PHASE1_FILL   = PatternFill("solid", fgColor="E2EFDA")  # light green
ALT_FILL      = PatternFill("solid", fgColor="F2F2F2")
BORDER_COLOR  = "BFBFBF"

thin = Side(style="thin", color=BORDER_COLOR)
border = Border(left=thin, right=thin, top=thin, bottom=thin)

# Headers
headers = ["מספר רצף", "שם הרצף", "כתיבת הרצף ב-OTM", "אינטגרציה", "פונקציות WRAPPER", "הערות"]
col_widths = [14, 52, 20, 20, 22, 30]

for col, (h, w) in enumerate(zip(headers, col_widths), 1):
    cell = ws.cell(row=1, column=col, value=h)
    cell.font = Font(bold=True, color="FFFFFF", name="Calibri", size=12)
    cell.fill = HEADER_FILL
    cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    cell.border = border
    ws.column_dimensions[get_column_letter(col)].width = w

ws.row_dimensions[1].height = 28

# Data validation dropdown for status columns (C, D, E)
dv = DataValidation(type="list", formula1=STATUS_OPTIONS, allow_blank=True, showDropDown=False)
dv.sqref = f"C2:E{len(SEQUENCES)+1}"
ws.add_data_validation(dv)

# Data rows
for i, (seq_num, name) in enumerate(SEQUENCES):
    row = i + 2
    is_phase1 = seq_num in PHASE1
    fill = PHASE1_FILL if is_phase1 else (ALT_FILL if i % 2 == 0 else PatternFill())

    values = [seq_num, name, "", "", "", "Phase 1" if is_phase1 else ""]
    for col, val in enumerate(values, 1):
        cell = ws.cell(row=row, column=col, value=val)
        cell.font = Font(name="Calibri", size=11)
        cell.alignment = Alignment(horizontal="right" if col <= 2 else "center",
                                   vertical="center")
        cell.border = border
        if fill.patternType:
            cell.fill = fill

    ws.row_dimensions[row].height = 20

# Freeze header row
ws.freeze_panes = "A2"

# Auto-filter
ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{len(SEQUENCES)+1}"

out = r"C:\Users\User\Documents\GitHub\MASHA\COABAZ\coabaz_progress.xlsx"
wb.save(out)
print(f"Saved: {out}")
print(f"Total sequences: {len(SEQUENCES)}")
print(f"Phase 1 sequences: {len(PHASE1)}")
