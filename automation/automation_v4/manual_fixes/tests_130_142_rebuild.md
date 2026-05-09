# Tests 130-142 — Complete Rebuild Plans

## Status: PENDING
## Date: 2026-03-31

---

## Test 130 — Initialization (Memory Test)

Existing plan is correct. 68 TST_YAHAB steps (read/write memory, I/O ports).
No changes needed — just re-run pipeline with corrected agents.

---

## Test 131 — Firmware Programming: han_eo_1 (DUAL burn — ELOP + ELBIT)

**MISSING from all_step_plans.md — NEW PLAN**

This file has TWO burn sequences separated by `dummy`:
- Part 1 (lines 1-27): ELOP burn — pins J7-21, J7-33, J7-47, screen 82 (~110s)
- Part 2 (lines 29-55): ELBIT burn — pins J7-22, J1-27, J1-28, screen 83 (~270s)

Both burn firmware `han_eo_1`.

| Pos | Function | Params | Notes |
|-----|----------|--------|-------|
| | **--- Part 1: ELOP burn (~110s) ---** | | |
| 0 | RESET | RESET NO.4 | |
| 1 | CON | +5V(PS-02) | |
| 2 | screen 44 IN KEY | UUT switch OFF | Move switch to OFF |
| 3 | screen 82 IN KEY | Burn ~110s | Operator warning |
| 4 | CON | J7-21 | Serial pin (ELOP) |
| 5 | CON | J7-33 | Serial pin (ELOP) |
| 6 | CON | J7-47 | Serial pin (ELOP) |
| 7 | CON_PS_HP | 24V, V-4Hi/4Lo, V/GND, 4A | Power supply |
| 8 | run | han_eo_1, 0, 0, 0 | Firmware download via RS232 |
| 9 | screen 49 IN KEY | UUT switch ON | Move switch to ON |
| 10 | DCON_PS_HP | | Disconnect PS |
| 11 | RESET | RESET NO.4 | |
| 12 | DISCON | +5V(PS-02) | |
| 13 | IdrClrFlg | Exit from Voltage | |
| 14 | IdrClrFlg | A: Init | |
| 15 | IdrClrFlg | B: Init | |
| | **--- Part 2: ELBIT burn (~270s) ---** | | |
| 16 | RESET | RESET NO.4 | |
| 17 | CON | +5V(PS-02) | |
| 18 | screen 44 IN KEY | UUT switch OFF | |
| 19 | screen 83 IN KEY | Burn ~270s | |
| 20 | CON | J7-22 | Serial pin (ELBIT) |
| 21 | CON | J1-27 | Serial pin (ELBIT) |
| 22 | CON | J1-28 | Serial pin (ELBIT) |
| 23 | CON_PS_HP | 24V, V-4Hi/4Lo, V/GND, 4A | |
| 24 | run | han_eo_1, 0, 0, 0 | Firmware download |
| 25 | screen 49 IN KEY | UUT switch ON | |
| 26 | DCON_PS_HP | | |
| 27 | RESET | RESET NO.4 | |
| 28 | DISCON | +5V(PS-02) | |
| 29 | IdrClrFlg | Exit from Voltage | |
| 30 | IdrClrFlg | A: Init | |
| 31 | IdrClrFlg | B: Init | |

**Note:** No test/idr/test_end — this is a utility sequence. No call at end.

---

## Test 132 — Firmware Programming: han_el_2 (single ELBIT burn)

| Pos | Function | Params | Notes |
|-----|----------|--------|-------|
| 0 | RESET | RESET NO.4 | |
| 1 | CON | +5V(PS-02) | |
| 2 | screen 44 IN KEY | UUT switch OFF | |
| 3 | screen 83 IN KEY | Burn ~270s | |
| 4 | CON | J7-22 | Serial pin (ELBIT) |
| 5 | CON | J1-27 | Serial pin (ELBIT) |
| 6 | CON | J1-28 | Serial pin (ELBIT) |
| 7 | CON_PS_HP | 24V, V-4Hi/4Lo, V/GND, 4A | |
| 8 | run | han_el_2, 0, 0, 0 | Firmware download |
| 9 | screen 49 IN KEY | UUT switch ON | |
| 10 | DCON_PS_HP | | |
| 11 | RESET | RESET NO.4 | |
| 12 | DISCON | +5V(PS-02) | |
| 13 | IdrClrFlg | Exit from Voltage | |
| 14 | IdrClrFlg | A: Init | |
| 15 | IdrClrFlg | B: Init | |

---

## Test 133 — Firmware Programming: han_eo_2 + han_eo_1 (DUAL burn)

**MISSING from all_step_plans.md — NEW PLAN**

Two burn sequences:
- Part 1 (lines 1-27): ELOP burn of `han_eo_2` — pins J7-21, J7-33, J7-47, screen 82
- Part 2 (lines 29-55): ELBIT burn of `han_eo_1` — pins J7-22, J1-27, J1-28, screen 83

| Pos | Function | Params | Notes |
|-----|----------|--------|-------|
| | **--- Part 1: ELOP burn of han_eo_2 (~110s) ---** | | |
| 0 | RESET | RESET NO.4 | |
| 1 | CON | +5V(PS-02) | |
| 2 | screen 44 IN KEY | UUT switch OFF | |
| 3 | screen 82 IN KEY | Burn ~110s | |
| 4 | CON | J7-21 | Serial pin (ELOP) |
| 5 | CON | J7-33 | Serial pin (ELOP) |
| 6 | CON | J7-47 | Serial pin (ELOP) |
| 7 | CON_PS_HP | 24V, V-4Hi/4Lo, V/GND, 4A | |
| 8 | run | han_eo_2, 0, 0, 0 | Firmware download |
| 9 | screen 49 IN KEY | UUT switch ON | |
| 10 | DCON_PS_HP | | |
| 11 | RESET | RESET NO.4 | |
| 12 | DISCON | +5V(PS-02) | |
| 13 | IdrClrFlg | Exit from Voltage | |
| 14 | IdrClrFlg | A: Init | |
| 15 | IdrClrFlg | B: Init | |
| | **--- Part 2: ELBIT burn of han_eo_1 (~270s) ---** | | |
| 16 | RESET | RESET NO.4 | |
| 17 | CON | +5V(PS-02) | |
| 18 | screen 44 IN KEY | UUT switch OFF | |
| 19 | screen 83 IN KEY | Burn ~270s | |
| 20 | CON | J7-22 | Serial pin (ELBIT) |
| 21 | CON | J1-27 | Serial pin (ELBIT) |
| 22 | CON | J1-28 | Serial pin (ELBIT) |
| 23 | CON_PS_HP | 24V, V-4Hi/4Lo, V/GND, 4A | |
| 24 | run | han_eo_1, 0, 0, 0 | Firmware download |
| 25 | screen 49 IN KEY | UUT switch ON | |
| 26 | DCON_PS_HP | | |
| 27 | RESET | RESET NO.4 | |
| 28 | DISCON | +5V(PS-02) | |
| 29 | IdrClrFlg | Exit from Voltage | |
| 30 | IdrClrFlg | A: Init | |
| 31 | IdrClrFlg | B: Init | |

---

## Tests 134-142 — Firmware Programming (single burns)

All follow identical structure to Test 132. Only differences: firmware name, pins, and burn time.

| Test | Firmware | CPU | Pins | Screen | Burn Time |
|------|----------|-----|------|--------|-----------|
| 134 | elbmanak | ELBIT | J7-22, J1-27, J1-28 | 83 | ~270s |
| 135 | elomanak | ELOP | J7-21, J7-33, J7-47 | 82 | ~110s |
| 136 | ver4elbi | ELBIT | J7-22, J1-27, J1-28 | 83 | ~270s |
| 137 | ver4elop | ELOP | J7-21, J7-33, J7-47 | 82 | ~110s |
| 138 | ver5elbi | ELBIT | J7-22, J1-27, J1-28 | 83 | ~270s |
| 139 | ver5elop | ELOP | J7-21, J7-33, J7-47 | 82 | ~110s |
| 140 | ver6elbi | ELBIT | J7-22, J1-27, J1-28 | 83 | ~270s |
| 141 | ver6elop | ELOP | J7-21, J7-33, J7-47 | 82 | ~110s |
| 142 | ver_1579 | ELOP | J7-21, J7-33, J7-47 | 82 | ~110s |

### Template for single-burn tests (134-142):

```
Pos 0:  RESET (RESET NO.4)
Pos 1:  CON (+5V PS-02)
Pos 2:  screen 44 IN KEY (UUT switch OFF)
Pos 3:  screen {82 or 83} IN KEY (Burn warning)
Pos 4:  CON {pin1}  (serial pin)
Pos 5:  CON {pin2}  (serial pin)
Pos 6:  CON {pin3}  (serial pin)
Pos 7:  CON_PS_HP (24V, V-4Hi/4Lo, V/GND, 4A)
Pos 8:  run ({firmware}, 0, 0, 0)
Pos 9:  screen 49 IN KEY (UUT switch ON)
Pos 10: DCON_PS_HP
Pos 11: RESET (RESET NO.4)
Pos 12: DISCON (+5V PS-02)
Pos 13: IdrClrFlg (Exit from Voltage)
Pos 14: IdrClrFlg (A: Init)
Pos 15: IdrClrFlg (B: Init)
```

---

## Common Rules for All Firmware Tests (131-142)

1. **CMD_* steps are SKIPPED** — legacy binary artifacts, no OTM equivalent
2. **No test/idr/test_end** — these are utility sequences (no test header)
3. **Pin cleaning**: `A-J7/21(SR` → `J7-21`, `A-J1/27(SR` → `J1-27`
4. **screen messages**: use decoded screen table (44=switch OFF, 49=switch ON, 82=~110s, 83=~270s)
5. **run** maps to `SerialFunctions.run()` — firmware download via RS232
6. **CON_PS_HP / DCON_PS_HP** — power supply connect/disconnect
7. **IdrClrFlg** — clear fault flags, 3 calls: exit voltage, A init, B init
8. **Tests 131, 133 have TWO burn sequences** — Part 1 (ELOP) + Part 2 (ELBIT) in one file

## Errors in Existing Plans

1. **Tests 131, 133 completely missing** — must create from scratch
2. **Existing plans have CMD_* as DLL steps** — should be skipped entirely
3. **Pin names not cleaned** — `A-J7/22(SR` should be `J7-22`
4. **Some plans list wrong step count** — CMD_* inflate the count
5. **Test 135, 137, 139, 141, 142**: screen should be 82 (110s), not 83 (270s) — verify in existing plans
