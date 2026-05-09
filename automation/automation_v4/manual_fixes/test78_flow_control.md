# Test 78 — Gyro Elevation BIT — Flow Control Fix

## Status: PENDING
## Date: 2026-03-31

## Background
Test 78 has an If/Else branch based on YAHAB register $1190 (BITO).
The pipeline didn't handle the flow control correctly.
This fix should be applied manually in OTM GUI.

## The Logic
```
Pos 6:  TST_YAHAB READ $1190 with mask $000A -> result
IF (result == $0002) -> Alternate Path
ELSE -> Normal Path
Both paths merge at the end
```

## Fix Steps in OTM

### Step 1: Make Pos 6 output available as a variable

On Pos 6 (TST_YAHAB READ $1190), Row 3 output (Value, Double):
- VarName = `BITO_RESULT`
- VarVisible = 1
- Record = 1

### Step 2: Add If block after Pos 7 (delay 0.2s)

Insert OTM flow step:
- Type: **If**
- Condition: `BITO_RESULT == 2`

### Step 3: Alternate Path (inside If) — 15 steps

These are the L200-1 steps (TXT lines 46-71):

| # | Function | Params | Notes |
|---|----------|--------|-------|
| 1 | TST_YAHAB WRITE | $00C5, $1190, $0001, - | trigger |
| 2 | delay | 0.2s | |
| 3 | TST_YAHAB READ | $00C4, $1190, $000A, - | expect $2 |
| 4 | delay | 0.2s | |
| 5 | TST_YAHAB WRITE | $00C5, $1190, $0000, - | clear |
| 6 | TST_YAHAB READ | $00C4, $1190, $000A, - | expect $2 |
| 7 | delay | 11s | |
| 8 | WR_DIGITAL | K2(CARD), 1 | |
| 9 | CON | J3-90;80 | |
| 10 | TST_YAHAB READ | $00C4, $1190, $000A, - | expect $0000 |
| 11 | DISCON | J3-90;80 | |
| 12 | WR_DIGITAL | K1(CARD), 1 | |
| 13 | WR_DIGITAL | K2(CARD), 0 | |
| 14 | WR_DIGITAL | K3(CARD), 0 | |
| 15 | delay | 0.2s | |
| 16 | TST_YAHAB READ | $00C4, $1190, $000A, - | expect $2 |

### Step 4: Add Else

Insert OTM flow step:
- Type: **Else**

### Step 5: Normal Path (inside Else) — 15 steps

These are the regular path steps (TXT lines 17-42):

| # | Function | Params | Notes |
|---|----------|--------|-------|
| 1 | WR_DIGITAL | K2(CARD), 1 | short pins |
| 2 | CON | J3-90;80 | |
| 3 | TST_YAHAB WRITE | $00C5, $1190, $0001, - | trigger |
| 4 | delay | 0.2s | |
| 5 | TST_YAHAB READ | $00C4, $1190, $000A, - | expect $2 |
| 6 | delay | 0.2s | |
| 7 | DISCON | J3-90;80 | voltage > 0.75V RMS at J3-90 |
| 8 | WR_DIGITAL | K1(CARD), 1 | |
| 9 | WR_DIGITAL | K2(CARD), 0 | |
| 10 | WR_DIGITAL | K3(CARD), 0 | |
| 11 | delay | 0.2s | |
| 12 | TST_YAHAB WRITE | $00C5, $1190, $0000, - | clear |
| 13 | TST_YAHAB READ | $00C4, $1190, $000A, - | expect $0000 |
| 14 | delay | 10s | |
| 15 | TST_YAHAB READ | $00C4, $1190, $000A, - | expect $2 |

### Step 6: Add End If

Insert OTM flow step:
- Type: **End If**

### Step 7: Continue with merge

After End If:
- call (standard results display)

## Final Structure in OTM
```
0   idr
1   TST_YAHAB WRITE $1190 $0001   (BIT trigger)
2   delay 0.2s
3   TST_YAHAB WRITE $1190 $0000   (clear)
4   delay 2s
5   TST_YAHAB READ $1190 mask=$000A -> BITO_RESULT
6   delay 0.2s
7   -- If (BITO_RESULT == 2) --
8-23    [Alternate Path - 16 steps]
24  -- Else --
25-39   [Normal Path - 15 steps]
40  -- End If --
41  call (results display)
```

## Source Reference
- TXT: TXT_OUTPUT/78.txt
- Plan: automation_v4/all_step_plans.md (Test 78, line 4474)
- case at TXT line 16: MEAS=PAR 4, LABEL, L200-1, $0002
- case at TXT line 43: UNCOND, LABEL, L200-2
- label L200-1 at TXT line 45
- label L200-2 at TXT line 72
