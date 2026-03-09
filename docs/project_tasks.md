# MASHA Project - Task Management Table

**Last Updated:** 2026-03-06

## Progress Summary

| Metric | Done | Total | % |
|--------|------|-------|---|
| Wrapper Functions (C#) | 22 | 72 (excl. 39 OTM flow) | 31% |
| Sequences in OTM DB | 5 + 2 demo | 142 | 4% |
| Sequences ready to insert (DMM, PS, Scope, Matrix, AO, WR_DIGITAL) | 73 | 142 | 51% |
| Step coverage of ready sequences | 2,903 | 10,879 | ~27% |
| Hardware Drivers | 3 | 6+ | 50% |
| Test Recipes (JSON) | 142 | 142 | 100% |

## Completed Work (Infrastructure)

| Item | Details |
|------|---------|
| DEMO test (#900) | PS + DMM hardware validation — verified working on target |
| OTM report execution | Test reports running successfully with pass/fail criteria |
| PS + DMM wrapper | Full wrapper functions — CON_PS, PS_V_SET, PS_I_SET, PS_READ, DMM_SETUP, DMM_READ |
| Automation pipeline | TXT → JSON → OTM DB pipeline complete (parse_tests.py, create_otm_test.py) |
| Test file conversion | 142 legacy .SEQ files decoded to TXT and parsed to JSON recipes |
| function_mapping.json | 370 entries mapping all CHK functions to C# classes |
| tolerance_mapping.json | 349 tolerance definitions (pass/fail criteria) |

---

## Task Table

### Specifications & Documents

| # | Task | Priority | Status | Due Date | Owner | Dependencies | Details | Management Notes |
|---|------|----------|--------|----------|-------|--------------|---------|------------------|
| 1 | YAHAB Self Test TPD | CRITICAL | BLOCKED | ? | Alex/Yaniv | Document writing | ST TPD specification document | Blocks Shiran's ST coding |
| 2 | YAHAB ATP TPD | HIGH | IN PROGRESS | 30.3 | Shiran | Document writing | ATP TPD specification document | |

### Drivers / Software

| # | Task | Priority | Status | Due Date | Owner | Dependencies | Details | Management Notes |
|---|------|----------|--------|----------|-------|--------------|---------|------------------|
| 5 | DMM + Power Supply Drivers | - | DONE | - | Alexei | - | BK5490C DMM + ITECH2700 PS — drivers + wrapper complete | Ready for use in wrapper |
| 6 | Scope Driver (BK2565) | HIGH | IN PROGRESS | 10.3 | Alexei | Station 2 + scope connection | BK2565 scope driver — code complete, needs HW verification | Depends on station 2 and scope hookup + new vs old scope clarification |
| 7 | Scope Functionality Analysis | HIGH | IN PROGRESS | 10.3 | Yaniv | | Decode new scope functionality vs legacy scope | |
| 8 | Resolver Card Driver | HIGH | NOT STARTED | 10.3 | Alexei | Station + installation | Resolver simulator card driver | |
| 9 | Load Driver | MEDIUM | NOT STARTED | ? | Alexei | Station + installation | Electronic load driver (if needed) | |
| 10 | 6TL Card Driver | HIGH | NOT STARTED | 10.3 | Alexei | Station + installation | 6TL communication card driver | |
| 11 | Communication Card + Managed Ethernet Driver | MEDIUM | NOT STARTED | ? | Alexei | | Ethernet switch / comm card driver | |
| 11b | FPGA Card (YAHAB/GAL) | CRITICAL | BLOCKED | ? | Alex/Yaniv | HW arrival + standalone verification | FPGA card for YAHAB and GAL communication — must arrive and work independently before software integration | Blocks GAL/YAHAB functions (#17) — cannot test until FPGA is operational |

### Software - YAHAB Wrapper Functions

| # | Task | Priority | Status | Due Date | Owner | Dependencies | Details | Management Notes |
|---|------|----------|--------|----------|-------|--------------|---------|------------------|
| 12 | Pin-to-Card Mapping Table | CRITICAL | BLOCKED | 10.3 | Alex/Yaniv | | Map all YAHAB connector pins to relay card:channel pairs for Config.ini | Blocks OTM sequence completion |
| 13 | Servo Mapping (Old HW → New HW) | CRITICAL | BLOCKED | 10.3 | Alex/Yaniv | | Translate legacy servo functions to new hardware interfaces | Blocks OTM sequence completion |
| 14 | Analog Card — Wrapper Test | MEDIUM | NOT STARTED | | Shiran | | Test DAQmx analog output wrapper on station 1 | |
| 15 | Wrapper Functions — ATP YAHAB | HIGH | IN PROGRESS | 30.3 | Shiran | Drivers from Alexei | Work on implemented functions — currently 22/72 done | Working on what's available, details below |
| 16 | `calculate()` Function | CRITICAL | NOT STARTED | | Shiran | | **371 uses** across all tests. Needs new `CalculationFunctions.cs` class. Arithmetic/logic on measurements | Highest-use pending function |
| 17 | GAL/YAHAB Communication (10 functions) | HIGH | BLOCKED | | Shiran | FPGA card (#11b) | `TST_YAHAB` (1,404 uses), `INIT_GAL`, `GALMASTR`, `GALSLAVE`, `GAL_MEAS`, `INIT_FIFO`, `START_FIFO`, `STOP_FIFO`, `BODE_GAL`, `COMSLFTEST` | ~1,500 total uses — **BLOCKED: FPGA card must arrive and work independently before coding/testing** |
| 18 | Relay Functions (3 functions) | HIGH | NOT STARTED | | Shiran | Relay HW driver (Alexei) | `CON` (217 uses), `DISCON` (132 uses), `WR_DIGITAL` (163 uses) — **512 total uses** | Needs relay card driver completion |
| 19 | Measurement Functions (3 functions) | HIGH | NOT STARTED | | Shiran | | `comp_param`, `store_mes`, `tst` — comparison and storage logic, used in 50+ tests | |
| 20 | Communication Protocols (9 functions) | MEDIUM | NOT STARTED | | Shiran | Comm card driver | `RS232_INIT`, `RS232_ST`, `RS422_TXD`, `RS422-DIS`, `INIT_SCU`, `SCU_in`, `SCU_out`, `INIT_SDLC`, `FLIR_TX_RX` | Depends on communication card driver (#11) |
| 21 | Resolver/Shaft Functions (10 functions) | MEDIUM | NOT STARTED | | Shiran | Resolver driver (#8) | `RO_SET`, `CON_VREF`, `CON_DO_10`, `CON_RO`, `DISCON_RO`, `CON_RSL`, `DISCON_RSL`, `READ_SHAFT`, `SIM_SHAFT`, `SPEC_INIT` | Depends on resolver card driver |
| 22 | Digital I/O & Misc (7 functions) | LOW | NOT STARTED | | Shiran | | `RD_DIGITAL`, `CON_READ`, `BUZ_MST_RD`, `BUZ_MST_WR`, `COMPARE_RD`, `RI_01_RD`, `DUMPTIME` | Low usage count |

### Software - YAHAB OTM Sequences

| # | Task | Priority | Status | Due Date | Owner | Dependencies | Details | Management Notes |
|---|------|----------|--------|----------|-------|--------------|---------|------------------|
| 23 | OTM Sequences ATP YAHAB — HW Step Mapping | HIGH | NOT STARTED | 15.3 | Alex/Yaniv | Pin mapping (#12) | Map hardware steps in each test to physical connections | Requires pin mapping completion |
| 24 | OTM Sequences ATP YAHAB — DB Creation | HIGH | IN PROGRESS | 30.3 | Shiran | | **5/142 sequences in DB** + 2 demo. 73 tests code-ready (DMM, PS, Scope, Matrix, AO, WR_DIGITAL). Script: `create_otm_test.py --all --force` | 137 remaining to insert |
| 25 | OTM Sequences ST YAHAB | HIGH | NOT STARTED | | Shiran | ST TPD (#1) | Self Test sequences — separate from ATP | Blocked by TPD document |

### Software - YAHAB Wrapper Testing Setups

| # | Task | Priority | Status | Due Date | Owner | Dependencies | Details | Management Notes |
|---|------|----------|--------|----------|-------|--------------|---------|------------------|
| 26 | DMM Wrapper — HW Validation | HIGH | NOT STARTED | | Shiran | Station 1 | Verify DMM_SETUP, DMM_READ on real hardware | Pre-integration validation |
| 27 | Power Supply Wrapper — HW Validation | HIGH | NOT STARTED | | Shiran | Station 1 | Verify CON_PS, PS_V_SET, PS_I_SET, PS_READ, DCON_PS on real hardware | Pre-integration validation |
| 28 | Scope Wrapper — HW Validation | HIGH | NOT STARTED | | Shiran | Scope driver (#6), Station | Verify SCOP_SETUP, SCOP_READ, START_SCOP on real hardware | Pre-integration validation |
| 29 | Analog Output Wrapper — HW Validation | MEDIUM | NOT STARTED | | Shiran | Station 1 | Verify CON_AO_DC, AO_SET, DAQmx output on real hardware | Pre-integration validation |
| 30 | Counter Wrapper — HW Validation | MEDIUM | NOT STARTED | | Shiran | Station 1 | Verify TC_SETUP, TC_READ, SET_DG_PLS on real hardware | Pre-integration validation |
| 31 | Matrix/Relay Wrapper — HW Validation | HIGH | NOT STARTED | | Shiran | Relay driver (Alexei) | Verify CON_MAT, DISCON_MAT, CON, DISCON on real hardware | Pre-integration validation |
| 32 | Servo Wrapper — HW Validation | MEDIUM | NOT STARTED | | Shiran | Servo mapping (#13) | Verify SERVO_GAIN, SERVO_CAL, SERVO_MUX on real hardware | Pre-integration validation |
| 33 | End-to-End Integration Test | HIGH | NOT STARTED | | Shiran | All wrapper validations | Run full test sequence on station with all hardware connected | Final validation before delivery |

---

## KACHBAZ

### Specifications & Documents - KACHBAZ

| # | Task | Priority | Status | Due Date | Owner | Dependencies | Details | Management Notes |
|---|------|----------|--------|----------|-------|--------------|---------|------------------|
| 3 | KACHBAZ Self Test TPD | HIGH | NOT STARTED | ? | Alex/Yaniv | | ST TPD specification for KACHBAZ | |
| 4 | KACHBAZ ATP TPD | HIGH | NOT STARTED | ? | Alex/Yaniv | | ATP TPD specification for KACHBAZ | |

### Software - KACHBAZ

| # | Task | Priority | Status | Due Date | Owner | Dependencies | Details | Management Notes |
|---|------|----------|--------|----------|-------|--------------|---------|------------------|
| 34 | KACHBAZ OTM UUT Setup | MEDIUM | NOT STARTED | | Shiran | | Create new `KACHBAZ_TestsDefinitions.data` DB, register UUT in OTM | |
| 35 | KACHBAZ Pin Mapping (Config.ini) | HIGH | NOT STARTED | | Alex/Yaniv | | Map KACHBAZ connector pins to relay card:channel pairs | |
| 36 | KACHBAZ Wrapper Functions | MEDIUM | NOT STARTED | | Shiran | KACHBAZ TPD (#3, #4) | Shared DLL — may need KACHBAZ-specific functions if HW differs | |
| 37 | KACHBAZ Test Sequences (TXT→JSON→OTM) | MEDIUM | NOT STARTED | | Shiran | KACHBAZ test data, pin mapping (#35) | Parse KACHBAZ test files, generate JSON recipes, insert into OTM DB | |
| 38 | KACHBAZ ATP/ST Implementation | HIGH | NOT STARTED | | Shiran | TPD (#3, #4), Station 2 (#41) | Full KACHBAZ test implementation and validation | Needs final TPD specification |

### Infrastructure & Stations - KACHBAZ

| # | Task | Priority | Status | Due Date | Owner | Dependencies | Details | Management Notes |
|---|------|----------|--------|----------|-------|--------------|---------|------------------|
| 39 | Dev Station 2 (KACHBAZ) — Setup | CRITICAL | NOT STARTED | | Alex | PC + missing hardware? | Setup priority: PC → Scope → 6TL card | Critical for Shiran to work in parallel on KACHBAZ |
| 40 | Dev Station 2 — VNC User | LOW | NOT STARTED | | Shiran | Station 2 setup (#39) | Configure VNC remote access user for Shiran | |

---

## Infrastructure & OTM Configuration

| # | Task | Priority | Status | Due Date | Owner | Dependencies | Details | Management Notes |
|---|------|----------|--------|----------|-------|--------------|---------|------------------|
| 41 | Dev Station 1 (YAHAB) — Hardware Hookup | HIGH | IN PROGRESS | | Alex | Missing hardware? Space? | Connect all hardware to station table | Currently used by Alexei for driver development |
| 42 | OTM Test Naming Convention | HIGH | NOT STARTED | | Shiran / Alex | | Decide final test naming format for OTM display (Excel view) | Decision required before bulk sequence insertion |
| 43 | OTM Excel Configuration Files | MEDIUM | NOT STARTED | | Shiran | Naming decision (#42) | Prepare Excel files that OTM uses to display test structure | |
| 44 | Sequence Creation Automation | HIGH | IN PROGRESS | | Shiran | | `create_otm_test.py` automation script — working, 5 sequences inserted so far | Automates DB insertion from JSON recipes |

---

## Dependency Chain (Critical Path)

### YAHAB
```
YAHAB ST TPD (#1) ──► ST Implementation (#25)
Pin Mapping (#12) ──► OTM HW Mapping (#23) ──► OTM DB Creation (#24)
Servo Mapping (#13) ──► OTM Sequences
Relay Driver (Alexei) ──► Relay Functions (#18) ──► ~80% of tests
FPGA Card (#11b) ──► GAL/YAHAB Functions (#17) ──► ~60% of tests (BLOCKED until FPGA arrives + works)
Resolver Driver (#8) ──► Resolver Functions (#21)
Wrapper HW Validations (#26-32) ──► End-to-End Integration (#33)
Naming Convention (#42) ──► OTM Excel Files (#43)
```

### KACHBAZ
```
KACHBAZ TPD (#3, #4) ──► KACHBAZ Implementation (#38)
KACHBAZ Pin Mapping (#35) ──► KACHBAZ Sequences (#37)
Station 2 (#39) ──► All KACHBAZ Work (#34-38)
```

## Statistics

- **Total Tasks:** 44
- **DONE:** 1 (2%)
- **IN PROGRESS:** 6 (14%)
- **BLOCKED:** 5 (11%)
- **NOT STARTED:** 32 (73%)

### By Owner
| Owner | Total | Done | In Progress | Blocked | Not Started |
|-------|-------|------|-------------|---------|-------------|
| Shiran | 25 | 0 | 3 | 1 | 21 |
| Alex/Yaniv | 9 | 0 | 1 | 4 | 4 |
| Alexei | 5 | 1 | 1 | 0 | 3 |
| Alex | 3 | 0 | 1 | 0 | 2 |
| Shiran/Alex | 2 | 0 | 0 | 0 | 2 |
