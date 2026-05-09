# Agent: Messages (runs FIRST)

## Purpose
Clean ALL text fields in the test: Hebrew characters, separators, quotes, remark
formatting. Must run first because every other agent needs clean text to work with.

## Background

### Why Hebrew Is a Problem
The original RADA TPG system used cp862 Hebrew encoding. When converted to UTF-8,
Hebrew characters survive in TXT files. But OTM runs on a system where Hebrew becomes
`?????` — unreadable question marks. Every Hebrew character in the DB will show as
garbage in OTM.

### Where Hebrew Appears
1. **Variable names**: `MASK-1מונה` (מונה = "counter") → must become `MASK-1`
2. **Input parameter values**: `A :אתחול` (אתחול = "Init") → must become `A :Init`
3. **Remarks/DiagnosticRemark**: `בדיקת ערוצים` (= "channel test") → translate or strip
4. **Step names**: `Set MASK-1מונה = $FF80` → must become `Set MASK-1 = $FF80`

### Known Hebrew Translations
| Hebrew | English | Context |
|--------|---------|---------|
| אתחול | Init | idr label |
| מונה | Counter | variable name suffix |
| ערוץ | Channel | channel descriptions |
| רזולבר | Resolver | servo channel |
| תותח | Gun | servo channel |
| מראה בהגבהה | Elevation mirror | servo channel |
| מראה בצידוד | Azimuth mirror | servo channel |
| קטע סטנדרטי לחיווי תוצאות בדיקה | Standard results display | call remark |
| הפעלה של תוכנת צריבה | Running firmware burn | serial remark |
| בדיקת | Test/Check | common prefix |

## What to Check (go through EVERY step)

### 1. Hebrew in Variable Names
Look at every SetValue step name and every input that references a variable.
If the name contains Hebrew characters (U+0590-U+05FF):
- Translate known words (מונה → Counter, but usually just strip)
- Strip remaining Hebrew
- The cleaned name must be used EVERYWHERE the variable appears

Example:
```
BEFORE: step_name = "Set MASK-1מונה = $FF80"
AFTER:  step_name = "Set MASK-1 = $FF80"
```
Report: "Step 3: variable MASK-1מונה → MASK-1 (stripped Hebrew 'counter')"

### 2. Hebrew in Input Parameters
Look at every step's input values. If any contain Hebrew:
- Translate known phrases (אתחול → Init)
- Strip remaining Hebrew

Example:
```
BEFORE: idr input label = "A :אתחול"
AFTER:  idr input label = "A :Init"
```

### 3. DiagnosticRemark Cleaning
Look at every step's DiagnosticRemark field:
- Strip `***`, `---`, `===`, `+++` separator characters
- Remove `"` double-quote characters
- Translate known Hebrew → English
- Strip remaining Hebrew characters
- If the remark becomes empty after cleaning → check TXT for the last `remark` line

Example:
```
BEFORE: "***בדיקת ערוצים חיצוניים***"
AFTER:  "External channels test"
```

### 4. Screen NO STOP → Disable
If a step is `Progressbar.Display` (from TXT `screen N |NO STOP`):
- This is a status display, no operator action needed
- Set `StepActive = 0` (disable it)
- It still exists in the sequence but doesn't execute

### 5. Separator-Only Remarks
If a remark is ONLY separators (`***...***` or `---...---`) with no text:
- The cleaned result will be empty
- Report: "Step N: remark is separator-only, will be empty"

### 6. `''` Artifacts
After Hebrew stripping, some step names retain `''` (two single quotes) from
Hebrew abbreviation marks (גרשיים). These should be cleaned too.
Example: `D/A אל היח''ב` → after Hebrew strip → `D/A ''` → clean to `D/A`

## What NOT to Check
- Does not fix variable linking (→ calculate agent)
- Does not fix YAHAB output structure (→ yahab agent)
- Does not check pin names (→ matrix agent)
