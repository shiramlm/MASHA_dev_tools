# Test 106 — Servo D/A Auto-Zero Subroutine — Flow Control Fix

## Status: PENDING
## Date: 2026-03-31

## Background
Test 106 is a **calibration loop** (not a standalone test — it's a subroutine called from test 90).
It auto-zeroes the servo D/A by iteratively adjusting voltage in 0.1V steps until A/D reads near zero.

This is the most complex flow control pattern — TWO loops with a sign-based branch.

## The Logic
```
1. Measure DMM baseline → RG-RESULT
2. RG-RESULT = RG-RESULT * -15
3. RG = RG + RG-RESULT
4. Write D/A, Read A/D → MEASURED
5. IF MEASURED in (-3,+3)V → done (goto EXIT)
6. IF MEASURED positive (0-10) → SUBTRACT LOOP
7. ELSE → ADD LOOP

SUBTRACT LOOP (L106-1): max 100 iterations
   COUNT++, IF COUNT==100 → EXIT
   RG = RG - 0.1
   Write D/A, Read A/D → MEASURED
   IF MEASURED in (0-3)V → EXIT
   ELSE → loop back

ADD LOOP (L106-2): same but RG = RG + 0.1

EXIT (L106-3): Write final config, read final A/D
```

## OTM Implementation — Using While Loops

### LocalVars to create first
| Variable | Init Value | Type |
|----------|-----------|------|
| RG | 0 | Double |
| RG-RESULT | 0 | Double |
| COUNT | 0 | Double |
| MEASURED | 0 | Double |
| LOOP_DONE | 0 | Double |
| DIRECTION | 0 | Double |

### Step-by-step in OTM

```
--- Init ---
0.  SetValue: RG = 0
1.  SetValue: RG-RESULT = 0
2.  SetValue: COUNT = 0
3.  SetValue: LOOP_DONE = 0

--- Baseline measurement ---
4.  CON_MAT: DMM-1, J3-44, J4-16GND
5.  DMM_READ → RG-RESULT  (criteria: +/-50mV, DisplayName="D/A zero")
6.  DISCON_MAT: DMM-1, J3-44, J4-16GND

--- Calculate initial correction ---
7.  Math.Mul: RG-RESULT * -15 → RG-RESULT
8.  Math.Add: RG-RESULT + RG → RG

--- Initial D/A write and A/D read ---
9.  TST_YAHAB WRITE: $00C5, $1194, $0D00, -     (Write to EL)
10. TST_YAHAB READ:  $00C6, $4058, -, MEASURED   (Read A/D S6)
11. Wait: 200ms
12. TST_YAHAB READ:  $00C6, $4058, -, MEASURED   (Re-read A/D)

--- Check if already in range ---
13. GetValue: MEASURED, criteria (-3 to +3)V
14. If (MEASURED >= -3 AND MEASURED <= 3)
15.   SetValue: LOOP_DONE = 1
16. End If

--- Determine direction (only if not done) ---
17. If (LOOP_DONE == 0)
18.   If (MEASURED >= 0 AND MEASURED <= 10)
19.     SetValue: DIRECTION = -1      (subtract)
20.   Else
21.     SetValue: DIRECTION = 1       (add)
22.   End If
23. End If

--- Main calibration loop ---
24. While (LOOP_DONE == 0)
25.   Math.Add: COUNT + 1 → COUNT
26.   If (COUNT >= 100)
27.     SetValue: LOOP_DONE = 1       (timeout — exit)
28.   End If
29.   If (LOOP_DONE == 0)
30.     If (DIRECTION == -1)
31.       Math.Sub: RG - 0.1 → RG    (subtract step)
32.     Else
33.       Math.Add: RG + 0.1 → RG    (add step)
34.     End If
35.     TST_YAHAB WRITE: $00C7, $3CFEF, RG, -    (Write D/A)
36.     Wait: 500ms
37.     TST_YAHAB READ:  $00C6, $4058, -, MEASURED  (Read A/D)
38.     GetValue: MEASURED, criteria (0-3)V
39.     If (MEASURED >= 0 AND MEASURED <= 3)
40.       SetValue: LOOP_DONE = 1     (success — exit)
41.     End If
42.   End If
43. End While

--- Final steps (L106-3) ---
44. TST_YAHAB WRITE: $00C5, $1194, $0F00, -      (Final config)
45. TST_YAHAB READ:  $00C6, $4098, -, MEASURED    (Final A/D read)
```

## Key Differences from TXT Original
1. **Two separate loops merged into one While** with DIRECTION variable
   - Original had L106-1 (subtract) and L106-2 (add) as separate loops
   - OTM version uses one loop with If(DIRECTION) inside
2. **LOOP_DONE flag** replaces GoTo jumps
3. **No GoTo/Label** — pure structured If/While/EndWhile
4. **comp_param 5+/-5** replaced with If(MEASURED >= 0 AND MEASURED <= 10) for sign check

## Tolerances
| Name | Lower | Upper | Units | Used At |
|------|-------|-------|-------|---------|
| +/-50 mV | -0.05 | 0.05 | VOLT | Step 5 (DMM baseline) |
| (-3 to +3)V | -3 | 3 | VOLT | Step 13 (initial range) |
| (0-3)V | 0 | 3 | VOLT | Step 38 (loop convergence) |
| OK | -99999999 | 999999999 | INT | TST_YAHAB writes |

## Source Reference
- TXT: TXT_OUTPUT/106.txt (68 lines)
- Plan: automation_v4/all_step_plans.md line 7855
- Labels: L106-1 (line 30), L106-2 (line 46), L106-3 (line 62)
- This is a subroutine (no test/idr, ends with return 2)

## Notes
- This test is called FROM test 90 — it's not run standalone
- The original has two identical loops (subtract/add) with duplicated code
- The OTM While version is cleaner but functionally identical
- Maximum 100 iterations = worst case ~50 seconds (100 * 500ms)
