# MASHA Test Roadmap

## Current State (2026-03-14)

### Tests in OTM DB (15 + 4 manual)
| Test | # | Steps | Category | Batch |
|------|---|-------|----------|-------|
| 17_Partial Test | 17 | 1 | No-op (disabled set) | Batch 3 |
| 18_Reset | 18 | 1 | Single RESET | Batch 3 |
| 28_ELBIT Sequential Programming | 28 | 16 | Firmware burn (screens, run) | Batch 3 |
| 33_Program CPU ELOP | 33 | 16 | Firmware burn (ELOP) | Batch 3 |
| 36_LED Test | 36 | 15 | Power, delays, LED checks | Batch 3 |
| 45_Initialization | 45 | 28 | A/D stability + flow control | TRAIL |
| 61_Program CPU ELBIT | 61 | 16 | Firmware burn (ELBIT) | Batch 3 |
| 62_Program CPU ELOP | 62 | 16 | Firmware burn (ELOP) | Batch 3 |
| 63_Exit from Voltage | 63 | 13 | ON/OFF switch, LED checks | Batch 3 |
| 69_Gyro Supply Voltages | 69 | 54 | Scope (awaiting hardware) | TRAIL |
| 109_Absolute | 109 | 8 | Math (verified working) | TRAIL |
| 900_DEMO | 900 | 13 | PS + DMM validation | Batch 1 |
| ITECH2700 | - | - | PS driver test (manual) | - |
| DMM | - | - | DMM driver test (manual) | - |
| SCOPE | - | - | Scope driver test (manual) | - |
| RELAY | - | - | Relay driver test (manual) | - |

---

## Remaining Tests by Category

### Priority 1: Flow-Only (20 tests) - 8 DONE, 12 remaining
Simple tests: init, reset, CON/DISCON, screen messages. No pending functions.
**Goal**: Complete coverage of setup/teardown sequences.

| Test | Name | Wrapper | Pending | Status |
|------|------|---------|---------|--------|
| 1 | Initialization | 4 | 0 | |
| 2 | Fault Code | 0 | 0 | |
| 3 | Initialization | 1 | 0 | |
| 4 | Initialization | 1 | 0 | |
| 5 | ATP Start | 2 | 0 | |
| 7 | PTA Test Passed | 1 | 0 | |
| 9 | Test Passed | 0 | 0 | |
| 10 | Power Off | 2 | 0 | |
| 11 | Connect Cables | 0 | 0 | |
| 13 | Exit from Voltage | 6 | 0 | |
| 14 | Retry on Failure | 1 | 0 | |
| 15 | Test Passed! | 1 | 0 | |
| 17 | Partial Test | 0 | 0 | **DONE** (no-op) |
| 18 | Reset | 1 | 0 | **DONE** |
| 28 | ELBIT Sequential Programming | 11 | 1 | **DONE** (16 steps) |
| 33 | Program CPU ELOP | 11 | 1 | **DONE** (16 steps) |
| 36 | LED Test | 7 | 1 | **DONE** (15 steps) |
| 61 | Program CPU ELBIT | 11 | 1 | **DONE** (16 steps) |
| 62 | Program CPU ELOP | 11 | 1 | **DONE** (16 steps) |
| 63 | Exit from Voltage | 8 | 1 | **DONE** (13 steps) |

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

## TRAIL — Flow Control Incubation (BEFORE Batch 3)

Manual OTM builds to learn how complex flow patterns translate to OTM.
Results feed back into `create_otm_test.py` automation.

DB: `YAHAB_TestsDefinitions_109_trail.data`

### 14 Patterns to Cover

| ID | Pattern | Description |
|----|---------|-------------|
| A | `case \|pass` | Branch if previous step passed |
| B | `case \|MEAS=PAR 4` | Branch if result equals value |
| C | `case \|MEAS/PAR 4` | Branch if result ÷ value (unclear) |
| D | `case \|fail` | Branch if previous step failed |
| E | `case \|fail last` | Branch on last iteration failure |
| F | `case \|uncond` | Unconditional jump (goto) |
| G | `dec_failur` | Decrement failure counter (TPG built-in) |
| H | `tst` inline tolerance | e.g., "0.65±0.45", "3 ERRORS" |
| I | `calculate` | Math operations (plus/minus/multiply/divide) |
| J | `comp_param` | Inline tolerance comparison |
| K | `set` | Variable assignment |
| L | `call` / `return` | Subroutine call |
| M | `label` | Jump target |
| N | ABS pattern | comp_param(5,±5) + case + negate → Math.ABS |

### TRAIL Plan — 4 Representative Tests

| Order | Test | Name | New Patterns | Status |
|-------|------|------|--------------|--------|
| 1 | **109** | Absolute | J, L, M, N → Math.ABS, If/Else/End if, GlobalVar/LocalVar wiring | **DONE** ✅ (verified) |
| 2 | **45** | A/D Stability Loop | A, B, C, G, H, I, K → Loop (CICKLE), dec_failur, case\|pass, MEAS/PAR 4, tst inline | **DONE** (28 steps, needs target verification) |
| 3 | **69** | Gyro Supply Voltages | D, F → Timeout loop (rg-TIME), case\|fail, case\|uncond, SCOP_READ in loop | **DONE** (54 steps, awaiting scope hardware) |
| 4 | **7** | PTA Test Passed | E → case\|fail last (only place this appears) | Pending |

### Learned from Test 109

**OTM building blocks discovered:**
- `TestExecutive.Math.Sub` = calculate minus
- `TestExecutive.Math.ABS` = replaces entire 5-line ABS block
- `TestExecutive.Math.Add` = calculate plus
- `TestExecutive.Math.GetValue` = set (variable assignment)
- `If(Locals.{id} = 1)` / `Else` / `End if` = replaces case/label branching
- Flow steps (If/Else/End if) have no ClassName/FunctionName

**Variable linking mechanism:**
- `GlobalVarId` on StepVariablesIn → input reads from GlobalVar
- `LocalVarId` on StepVariablesIn → input reads from LocalVar (previous step output)
- `GlobalVarId` on StepVariablesOut → output writes TO GlobalVar
- `LocalVarId` on StepVariablesOut → output writes TO LocalVar
- `VarValue` = literal value (when both IDs = 0)
- `Locals.{id}` in If condition = references LocalVar by LocalVarsId

**GlobalVars for test 109:**
| Id | Name | Type | Initial |
|----|------|------|---------|
| 3 | RG1 | Double | 2 |
| 4 | RG2 | Double | 2 |
| 5 | Fails Counter | Double | 0 |

**LocalVars for test 109:**
| Id | Name |
|----|------|
| 80 | result |
| 81 | result_abs |

### Open Questions (to resolve during TRAIL)

| # | Question | Resolve in |
|---|----------|-----------|
| 1 | `case \|MEAS/PAR 4` — what does this do? | Test 45 |
| 2 | `dec_failur` — OTM equivalent? | Test 45 |
| 3 | `tst \|VAR\| \| \| \|tolerance_name` — inline tolerance in OTM? | Test 45 |
| 4 | Loop construct (CICKLE counting to N) — OTM For/While? | Test 45 |
| 5 | `case \|fail` — If(!Locals.result)? | Test 69 |
| 6 | `case \|uncond` — OTM GoTo? | Test 69 |
| 7 | Timeout loop with retry — OTM built-in retry? | Test 69 |
| 8 | `case \|fail last` — what mechanism? | Test 7 |
| 9 | How to populate GlobalVars table programmatically | All |

---

## Recommended Next Batches

### Batch 3: Flow-Only — PARTIAL (8 of 21 done)
Tests 17, 18, 28, 33, 36, 61, 62, 63 created (2026-03-14).
Remaining 12 flow-only tests:
```
python automation/create_otm_test.py 1 2 3 4 5 7 8 9 10 11 13 14 15
```
Note: Tests 1, 7, 14 have flow control (case/label) — patterns must be learned in TRAIL first.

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
