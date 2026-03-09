# MASHA Test Roadmap

## Current State (2026-03-08)

### Tests in OTM DB (17 total)
| Test | # | Steps | Category | Batch |
|------|---|-------|----------|-------|
| 19_Power Switch | 19 | 15 | Power Supply | Batch 1 |
| 20_Conductivity | 20 | 93 | Power Supply | Batch 1 |
| 21_+5V Power Supply | 21 | 8 | Power Supply | Batch 1 |
| 22_+8.6V Power Supply | 22 | 10 | Power Supply | Batch 1 |
| 23_D/A Reference Voltages | 23 | 16 | Power Supply + Math | Batch 1 |
| 25_+15V Power Supply | 25 | 11 | Power Supply | Batch 2 |
| 26_-15V Power Supply | 26 | 11 | Power Supply | Batch 2 |
| 27_Central Power Supply | 27 | 11 | Power Supply | Batch 2 |
| 29_26VAC 400HZ Power Supply | 29 | 11 | Power Supply (AC) | Batch 2 |
| 66_Mirror Tacho Channel | 66 | 25 | AO + store_mes + Math | Batch 2 |
| 69_Gyro Supply Voltages | 69 | 40 | Scope + tst | Batch 2 |
| 109_Absolute | 109 | 5 | Math (calculate) | Batch 2 |
| 129_Program CPU ELBIT | 129 | 12 | Power + Reset | Batch 2 |
| 131_Exit from Voltage | 131 | 24 | Power + CON/DISCON | Batch 2 |
| 133_Exit from Voltage | 133 | 24 | Power + CON/DISCON | Batch 2 |
| 900_DEMO | 900 | 10 | PS + DMM validation | Batch 1 |
| 901_AO_DEMO | 901 | 13 | AO validation | Batch 1 |
| ITECH2700 | - | 4 | Manual driver test | - |
| DMM | - | 4 | Manual driver test | - |
| SCOPE | - | 3 | Manual driver test | - |

---

## Remaining Tests by Category

### Priority 1: Flow-Only (20 tests) - READY NOW
Simple tests: init, reset, CON/DISCON, screen messages. No pending functions.
**Goal**: Complete coverage of setup/teardown sequences.

| Test | Name | Wrapper | Pending |
|------|------|---------|---------|
| 1 | Initialization | 4 | 0 |
| 2 | Fault Code | 0 | 0 |
| 3 | Initialization | 1 | 0 |
| 4 | Initialization | 1 | 0 |
| 5 | ATP Start | 2 | 0 |
| 7 | PTA Test Passed | 1 | 0 |
| 9 | Test Passed | 0 | 0 |
| 10 | Power Off | 2 | 0 |
| 11 | Connect Cables | 0 | 0 |
| 13 | Exit from Voltage | 6 | 0 |
| 14 | Retry on Failure | 1 | 0 |
| 15 | Test Passed! | 1 | 0 |
| 17 | Partial Test | 0 | 0 |
| 18 | Reset | 1 | 0 |
| 28 | ELBIT Sequential Programming | 11 | 1 |
| 33 | Program CPU ELOP | 11 | 1 |
| 36 | LED Test | 7 | 1 |
| 61 | Program CPU ELBIT | 11 | 1 |
| 62 | Program CPU ELOP | 11 | 1 |
| 63 | Exit from Voltage | 8 | 1 |

### Priority 2: Digital I/O (3 tests) - Need RD_DIGITAL
Require `RD_DIGITAL` C# implementation (81 uses total).

| Test | Name | Wrapper | Pending |
|------|------|---------|---------|
| 12 | Initialization (MREQ) | 12 | 3 |
| 16 | SERVO-LOOP Init | 10 | 3 |
| 128 | FIFO | 22 | 10 |

### Priority 3: Power Supply (1 test)
| Test | Name | Wrapper | Pending |
|------|------|---------|---------|
| 8 | (unnamed) | 4 | 0 |

### Priority 4: Counter/Pulse (1 test) - Need TC_SETUP/TC_READ/SET_DG_PLS
| Test | Name | Wrapper | Pending |
|------|------|---------|---------|
| 6 | (unnamed) | 2 | 13 |

### Priority 5: GAL/YAHAB Tests (87 tests) - LARGEST GROUP
All use `TST_YAHAB` (already implemented). Many also use AO, Servo, Scope.
**Goal**: This is the core of the ATE - 87 tests covering all YAHAB hardware.

**Simple GAL tests (0 pending)** - 35 tests, READY NOW:
24, 30, 32, 35, 40, 41, 42, 43, 44, 52, 53, 55, 59, 67, 68, 72, 74, 75, 76, 77, 79, 91, 99, 100, 101, 103, 107, 111-124, 127, 130

**GAL + pending functions** - 52 tests, need C# implementations:
- With AO/Servo pending: 39, 45, 47, 48, 49, 50, 54, 56, 58, 60, 64, 65, 73, 80-90, 92-98, 105, 106, 108, 110
- With SCOP pending: 39, 58, 60, 69, 70, 98, 102, 105
- With comm pending (GAL_INIT, SCU, RS422): 31, 37, 38, 71, 125, 126

### Priority 6: CMD_* Legacy (15 tests) - Need Investigation
Tests with unresolvable `CMD_*` functions (raw GAL/YAHAB register commands from 1980s code).
Need to understand what these commands do before creating them.

| Test | Name | Unresolvable |
|------|------|-------------|
| 34 | I/O-2 Discrete Inputs | 5 CMD |
| 46 | DC Inputs to A/D | 3 CMD |
| 57 | Azimuth Gyro Transducer | 85 CMD |
| 78 | Gyro Elevation BIT | 13 CMD |
| 102 | Battery Test | 29 CMD |
| 132-142 | Exit from Voltage (x11) | 11 CMD each |

---

## Recommended Next Batches

### Batch 3: Flow-Only (easy wins)
```
python automation/create_otm_test.py 1 2 3 4 5 7 9 10 11 13 14 15 17 18 28 33 36 61 62 63 8
```
21 tests, all ready, no pending functions.

### Batch 4: Simple GAL (no pending)
```
python automation/create_otm_test.py 24 30 32 35 40 41 42 43 44 52 53 55 59 67 68 72 74 75 76 77 79 91 99 100 101 103 107 127 130
```
29 tests with TST_YAHAB only (no pending functions).

### Batch 5: GAL + simple pending
After implementing RD_DIGITAL, CON_RO, DISCON_RO:
```
python automation/create_otm_test.py 12 16 128 51 70 71 108 110
```

### Batch 6: GAL + heavy AO/Servo/Scope
After verifying AO/Servo/Scope on target:
Tests 39, 48, 50, 54, 58, 60, 80, 82-90, etc.

### Batch 7: CMD_* Legacy
After CMD_* investigation:
Tests 34, 46, 57, 78, 102, 132-142

---

## Function Implementation Status

### Implemented in C# (wrapper category)
DMM_READ, DMM_SETUP, CON_MAT, DISCON_MAT, CON, DISCON,
CON_PS_HP, DCON_PS_HP, CON_PS, DCON_PS, PS_V_SET, PS_I_SET, PS_READ,
CON_AO_DC, DCON_AO_DC, CON_AO_AC, DCON_AO_AC, AO_SET,
WR_DIGITAL, TST_YAHAB, comp_param, tst, store_mes,
SCOP_SETUP, SCOP_READ, START_SCOP,
SERVO_MUX, SERVO_GAIN, SERVO_CAL,
TC_SETUP, TC_READ, SET_DG_PLS,
RO_SET, CON_VREF, IdrClrFlg, idr, RESET, RESET_COMM, INIT_SLOOP

### Mapped to SystemSteps (built-in OTM)
delay -> Wait, calculate -> Add/Sub/Mul/Div, screen -> InfoMessage

### Need C# Implementation
| Function | Uses | Blocks |
|----------|------|--------|
| RD_DIGITAL | 81 | 3 tests fully, ~15 partially |
| CON_RO | 34 | resolver tests |
| DISCON_RO | 13 | resolver tests |
| SPEC_INIT | 24 | spectrum tests |
| INIT_GAL | 22 | GAL comm init |
| BODE_GAL | 19 | GAL frequency response |
| INIT_SCU | 7 | SCU comm |
| SCU_in/out | 6 | SCU comm |
| GALSLAVE | 4 | GAL slave mode |
| RS422-DIS | 4 | RS422 disconnect |
| CON_READ | 3 | ? |
| Others | <3 each | various |

### Unresolvable (need investigation)
CMD_* (289 total uses) - raw register commands, likely TST_YAHAB equivalents
