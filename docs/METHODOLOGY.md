# MASHA OTM Test Automation - Methodology Document
# מסמך מתודולוגיה - אוטומציית בדיקות OTM של מש"א

## 1. System Architecture / ארכיטקטורת המערכת

### Data Flow / תרשים זרימת נתונים

```
.SEQ (binary)  ──── convert_seq.py ────>  .TXT (pipe-delimited)
                                               │
                                               v
                                    build_mapping.py + CHK.TXT + C# sources
                                               │
                                               v
                                    function_mapping.json (source of truth)
                                               │
                                               v
                                    parse_tests.py
                                               │
                                               v
                                    tests/*.json (structured recipes)
                                               │
                                               v
                              /create-otm-test skill (Claude Code)
                                               │
                                               v
                              OTM Step-by-Step Instructions
                                               │
                                               v
                              OTM GUI Configuration (manual via VNC)
```

### Components / רכיבים

| Component | Path | Purpose |
|-----------|------|---------|
| **MASHA_Wrapper.dll** | `MASHA_Wrapper/` | .NET 4.8 DLL with test functions callable from OTM |
| **TXT_OUTPUT** | `TXT_OUTPUT/*.txt` | 142 decoded test sequences from legacy RADA TPG |
| **function_mapping.json** | `automation/function_mapping.json` | Maps every function to class, params, OTM config |
| **tolerance_mapping.json** | `automation/tolerance_mapping.json` | 349 tolerance definitions with limits and units |
| **Test recipes** | `automation/tests/*.json` | Structured per-test OTM configuration recipes |
| **Config.ini** | `MASHA_Wrapper/Config.ini` | Pin mapping, VISA addresses, PS channels |
| **HardwareManager** | `MASHA_Wrapper/HardwareManager.cs` | Singleton manager for all hardware driver instances |
| **OTM_Drivers** | `OTM_Drivers/` | VISA instrument drivers (BK5490C, ITECH2700, BK2565) |

---

## 1.5 Runtime Architecture / ארכיטקטורת זמן ריצה

### Layered Architecture / ארכיטקטורה שכבתית

```
┌─────────────────────────────────────────────────────────────┐
│  OTM (Test Executive)                                       │
│  Creates new wrapper instances per step via reflection       │
│  Only knows: DLL path, class name, method name, params      │
└───────────────┬─────────────────────────────────────────────┘
                │  calls new DmmFunctions().DMM_READ(out result)
                v
┌─────────────────────────────────────────────────────────────┐
│  Wrapper Layer  (MASHA_Wrapper.dll)                         │
│  DmmFunctions, MatrixFunctions, PowerSupplyFunctions, ...   │
│  Translates legacy function signatures to driver calls       │
└───────────────┬─────────────────────────────────────────────┘
                │  calls HardwareManager.GetDmm()
                v
┌─────────────────────────────────────────────────────────────┐
│  HardwareManager  (static singleton)                        │
│  Manages shared driver instances + cross-step state          │
│  Reads Config.ini for VISA addresses, pin maps, PS channels │
└───────────────┬─────────────────────────────────────────────┘
                │  returns Bk5490cDmm / ITECH2700 / MatrixDriver
                v
┌─────────────────────────────────────────────────────────────┐
│  Driver Layer  (OTM_Drivers/)                               │
│  Bk5490cDmm (NI-VISA), ITECH2700 (COM VISA), Bk2565Scope  │
│  Sends SCPI commands over VISA to physical instruments       │
└───────────────┬─────────────────────────────────────────────┘
                │  VISA TCP/IP
                v
┌─────────────────────────────────────────────────────────────┐
│  Physical Instruments                                        │
│  BK5490C DMM  │  ITECH2700 PS (8ch)  │  BK2565 Scope       │
│  + Relay Matrix (Cards 1-9, addressed by Config.ini)        │
└─────────────────────────────────────────────────────────────┘
```

### Why HardwareManager? / למה צריך HardwareManager?

**Problem 1: OTM creates a new instance per step.**
OTM uses reflection to call wrapper methods. For each test step, it does:
```csharp
// Step 3:
var obj1 = new DmmFunctions();
obj1.DMM_SETUP("R-2-WIRES", "AUTO-DMM", "MID");  // sets mode

// Step 5 (different instance!):
var obj2 = new DmmFunctions();
obj2.DMM_READ(out result);  // needs to know mode set in step 3
```
Instance fields on `obj1` are lost when `obj2` is created.
The mode must be stored in a **static** field that survives across instances.

**Problem 2: One physical instrument, many callers.**
The lab has one DMM connected via VISA. If each wrapper instance opened its
own VISA session, the second call would fail (resource busy).
HardwareManager ensures a single shared connection (Singleton pattern):
```csharp
// First call: creates VISA connection
HardwareManager.GetDmm()  →  new Bk5490cDmm("TCPIP0::192.168.1.50::INSTR")

// All subsequent calls: returns same instance
HardwareManager.GetDmm()  →  (same object)
```

**Problem 3: Cross-class hardware sharing.**
The ITECH2700 power supply is used by both:
- `MatrixFunctions.DISCON("+5V(PS-02)")` → turns off PS channel 2
- `PowerSupplyFunctions.CON_PS_HP("24V", ...)` → configures PS channel 1

Both need the **same** VISA connection. HardwareManager provides it without
coupling the wrapper classes to each other.

### Config.ini Sections / סקשנים בקובץ קונפיגורציה

| Section | Purpose | Example |
|---------|---------|---------|
| `[MATRIX_PINS]` | UUT pin → Card:Relay physical mapping | `A-J1/25 = Card:1, Relay:25` |
| `[DEVICES]` | Device name → instrument type | `DMM-1 = BK5490C` |
| `[VISA_RESOURCES]` | Instrument type → VISA address | `BK5490C = TCPIP0::192.168.1.50::inst0::INSTR` |
| `[PS_CHANNELS]` | PS device name → ITECH2700 channel | `+5V(PS-02) = 2` |

### Example: Test 20 Runtime Flow / דוגמה: זרימת רצף 20

```
OTM Step 3:  DMM_SETUP("R-2-WIRES", "AUTO-DMM", "MID")
  → HardwareManager.SetDmmMode("R-2-WIRES", null)     // store mode (static)
  → HardwareManager.GetDmm()                           // lazy-init VISA connection
  → dmm.Write("SENS:RES:NPLC 10")                     // SCPI: set resolution

OTM Step 4:  CON_MAT("DMM-1", "A-J1/25", "A-J8/C;D")
  → HardwareManager.GetMatrix()                        // lazy-init, reads Config.ini
  → PinMapping: "A-J1/25" → Card:1, Relay:25
  → PinMapping: "A-J8/C;D" → Card:8, Relay:1
  → MatrixDriver.ConnectMatrix(DMM, pin1, pin2)        // activate relays

OTM Step 5:  DMM_READ(out result)
  → HardwareManager.GetDmmMode() → "R-2-WIRES"        // recall mode from step 3
  → HardwareManager.GetDmm()                           // same VISA connection
  → dmm.MeasureResistance(null)                        // SCPI: "MEAS:RES?"
  → result = 0.3 (ohms)                                // SHORT = ok

OTM Step 6:  DISCON_MAT("DMM-1", "A-J1/25", "A-J8/C;D")
  → MatrixDriver.DisconnectMatrix(pin1, pin2)          // deactivate relays

... (repeat 30 times for different pin pairs) ...

OTM Step 111: DISCON("+5V(PS-02)")
  → HardwareManager.GetPsChannel("+5V(PS-02)") → 2    // from [PS_CHANNELS]
  → HardwareManager.GetPs()                            // lazy-init ITECH2700
  → ps.OutputOff(2)                                    // SCPI: "OUTP OFF , (@2)"
```

---

## 2. Function Categories / קטגוריות פונקציות

### 2.1 Wrapper Functions (25) - פונקציות ב-Wrapper
Functions implemented in MASHA_Wrapper.dll. Configure in OTM with DLL/Class/Function.

| Function | Class | Params | Usage | Description |
|----------|-------|--------|-------|-------------|
| `RESET_COMM` | SystemFunctions | 0 | 68x | Reset communication channels |
| `RESET` | SystemFunctions | 1 (mode) | 77x | System reset |
| `DCON_PS_HP` | SystemFunctions | 0 | 69x | Disconnect high-power supply |
| `IdrClrFlg` | SystemFunctions | 4 | 84x | Clear IDR flags |
| `idr` | SystemFunctions | 4 | 122x | Set IDR status |
| `INIT_SLOOP` | SystemFunctions | 0 | 17x | Initialize servo loop |
| `CON_MAT` | MatrixFunctions | 3 (device, pin1, pin2) | 359x | Connect device to pins via matrix |
| `DISCON_MAT` | MatrixFunctions | 3 (device, pin1, pin2) | 365x | Disconnect device from pins |
| `CON` | MatrixFunctions | 1 (device) | 217x | Simple relay connect |
| `DISCON` | MatrixFunctions | 1 (device) | 132x | Simple relay disconnect |
| `DMM_SETUP` | DmmFunctions | 3 (mode, range, resolution) | 68x | Setup DMM measurement |
| `DMM_READ` | DmmFunctions | 0 (+out) | 151x | Read DMM measurement |
| `CON_AO_DC` | PowerSupplyFunctions | 2 (channel, voltage) | 171x | Connect DC analog output |
| `DCON_AO_AC` | PowerSupplyFunctions | 0* | 12x | Disconnect AC analog output |
| `SERVO_GAIN` | ServoFunctions | 2 (channel, gain) | 95x | Set servo gain |
| `SERVO_MUX` | ServoFunctions | 4* (mux channels) | 46x | Configure servo multiplexer |
| `SERVO_CAL` | ServoFunctions | 4* (channel, params) | 11x | Servo calibration |
| `TST_YAHAB` | YahabFunctions | 4 (cmd, addr, val, dir) | 1404x | YAHAB register read/write |
| `WR_DIGITAL` | DigitalFunctions | 3* (addr, bit, val) | 163x | Write digital signal |
| `comp_param` | MeasurementFunctions | 4 (expected, tol_type, tol, var) | 392x | Compare measurement |
| `tst` | MeasurementFunctions | 1* (variable) | 101x | Test/assert value |
| `store_mes` | MeasurementFunctions | 4 (device, ch, idx, var) | 188x | Store measurement |
| `SCOP_SETUP` | ScopeFunctions | 4 (channel, voltRange, timeBase, coupling) | 14x | Oscilloscope channel setup |
| `SCOP_READ` | ScopeFunctions | 4 (channel, measType, threshold, edge) → double | 26x | Read scope measurement |
| `START_SCOP` | ScopeFunctions | 3 (channel, trigLevel, trigSlope) | 9x | Arm trigger + start acquisition |

\* = Signature mismatch between CHK.TBL and C# code (see section 6)

### 2.2 OTM Flow Control (~39) - פקודות בקרת זרימה
Built-in OTM functions. No DLL call needed.

| Function | Params | Usage | Purpose |
|----------|--------|-------|---------|
| `remark` | 1 | 3189x | Comment/annotation |
| `delay` | 2 (unit, time) | 1193x | Wait SEC/MIL |
| `screen` | 2 | 194x | Display screen |
| `set` | 2 | 143x | Set variable |
| `case` | 4 | 134x | Conditional branch |
| `call` | 4 | 116x | Call subroutine |
| `test` | 2 | 82x | Begin test block |
| `test_end` | 0 | 79x | End test block |
| `label` | 1 | 57x | Jump target |
| `select` | 2 | 52x | Select error param |
| `ai_start` | 2 | 44x | Start AI module |
| `return` | 1 | 32x | Return from sub |
| `beep` | 0 | 21x | Audible alert |
| `chng_tps` | 2 | 10x | Change TPS |
| Others | varies | varies | Various control |

### 2.3 Pending Implementation (~50) - ממתינים למימוש
Hardware functions in CHK.TBL but NOT yet in MASHA_Wrapper.dll.

**Top priority by usage:**

| Function | CHK Params | Usage | Description | Suggested Class |
|----------|-----------|-------|-------------|-----------------|
| `calculate` | 4 | 371x | Arithmetic on parameters | CalculationFunctions (new) |
| `AO_SET` | 2 | 159x | Analog output set | PowerSupplyFunctions |
| `RO_SET` | 3 | 62x | Resolver simulator set | ResolverFunctions (new) |
| `SCOP_SETUP` | 4 | 32x | Oscilloscope setup | ScopeFunctions (**implemented**) |
| `SPEC_INIT` | 2 | 22x | Spectrum analyzer init | SpectrumFunctions (new) |
| `CON_PS_HP` | 4 | 20x | High-power supply | PowerSupplyFunctions |
| `BODE_GAL` | 2 | 19x | Bode/frequency | SpectrumFunctions (new) |
| `SET_DG_PLS` | 4 | 16x | Digital pulse | DigitalFunctions |
| `RD_DIGITAL` | 2 | 15x | Digital read | DigitalFunctions |

---

## 3. OTM Step Configuration Guide / מדריך הגדרת צעד ב-OTM

### For each Wrapper function step:

1. **DLL**: Browse to `C:\Program Files (x86)\OTM\Programs\MASHA\MASHA_Wrapper.dll`
2. **Class**: Select from dropdown: `MASHA_Wrapper.{ClassName}`
   - Example: `MASHA_Wrapper.MatrixFunctions`
3. **Function**: Select method name
   - Example: `CON_MAT`
4. **Inputs tab**: Map parameters by position:
   - Caption = parameter name (e.g., "device")
   - Value = value from TXT file (e.g., "DMM-1")
5. **Outputs tab**: Map output parameters:
   - For `DMM_READ`: result -> output variable
   - For `TST_YAHAB`: result -> output variable (when direction = read)
   - For `comp_param`: pass -> boolean output

### For each OTM Flow function:
These are configured through OTM's built-in step types, not DLL calls.
- `delay`: Use OTM's delay step type
- `remark`: Add as step comment
- `test`/`test_end`: Test block boundary
- `case`/`label`/`call`/`return`: Flow control logic

---

## 4. Common Test Patterns / דפוסי בדיקה נפוצים

### 4.1 Initialization Pattern / דפוס אתחול
Every test starts with:
```
test       |{number}   |
idr/IdrClrFlg |{label} |EMPTY |EMPTY |EMPTY |
screen     |{number}   |NO STOP |
```

### 4.2 DMM Measurement Pattern / דפוס מדידת DMM
```
remark     |{signal_name}|            (e.g., "GND 5V", "COMS_RET")
DMM_SETUP  |VDC       |AUTO-DMM  |MID       |          |
CON_MAT    |DMM-1     |{pin1}    |{pin2}    |          |
delay      |MIL       |200       |
DMM_READ   |          |          |          |          |{tolerance}
DISCON_MAT |DMM-1     |{pin1}    |{pin2}    |          |
```

#### OTM Database Mapping for DMM_READ Output / מיפוי שדות DB לפלט DMM_READ
The `remark` line above `CON_MAT` provides the signal name. In OTM DB, the DMM_READ output variable is stored in `StepVariablesOut` with:

| Field | Value | Source |
|-------|-------|--------|
| `DisplayName` | Signal name from `remark` | e.g., "GND 5V" → shows as output caption |
| `VarMins` / `VarMaxs` | From tolerance | e.g., SHORT → -5.0 / 30.0 |
| `VarUnit` | From tolerance | e.g., SHORT → OHM |
| `VarComparisonTypes` | `1` | Enables ≤X≤ range check (0 = record only) |
| `StatusReport` | `0` | Required for OTM criteria display |
| `CompactReport` | `1` | Shows in compact report |
| `Record` | `1` | Records measurement value |
| `MinPhrase` / `MaxPhrase` | `"NA"` | Must NOT be NULL |
| `VarMinsCriteriaVars` / `VarMaxsCriteriaVars` | `0` | Must NOT be NULL |

The step itself (`TestSteps`) has:
- `AddCaption2Report = 1` (shows signal name as caption in report)
- `DiagnosticRemark` = signal name from remark
- `DiagnosticRemarkActive` = True (if remark exists)

#### Signal Name Propagation Flow / זרימת שם אות
```
TXT: remark |GND 5V|
     CON_MAT |DMM-1 |A-J8/C;D |A-J2/57 |    ← DiagnosticRemark = "GND 5V"
     DMM_READ |      |         |        |SHORT  ← DisplayName = "GND 5V" (inherited)
```
The `last_signal_remark` variable in `create_otm_test.py` persists the remark from `CON_MAT` to `DMM_READ`, so even though the remark attaches to CON_MAT in the TXT flow, the DMM_READ output gets the signal name as its DisplayName.

### 4.3 DMM with Storage and Comparison / מדידה עם שמירה והשוואה
```
DMM_SETUP  |VDC       |AUTO-DMM  |MID       |
CON_MAT    |DMM-1     |{pin1}    |{pin2}    |
delay      |MIL       |200       |
store_mes  |dmm-1     |1         |0         |{variable}
DISCON_MAT |DMM-1     |{pin1}    |{pin2}    |
calculate  |minus     |{variable}|{offset}  |RESULT-END|
comp_param |{expected} |TOL ±    |{tolerance}|RESULT-END|PASS
```

### 4.4 YAHAB Communication Pattern / דפוס תקשורת יח"ב
```
# Write command
TST_YAHAB  |$00C5     |{addr}    |{value}   |-         |OK
# Read response
TST_YAHAB  |$00C6     |{addr}    |-         |{variable}|OK
# Validate
comp_param |{expected} |TOL ±    |{tolerance}|{variable}|PASS
```

**YAHAB Command registers:**
- `$00C5` = Write to EL (elevation control)
- `$00C6` = Read A/D converter
- `$00C7` = Write to A/D identification code
- `$00C4` = General write command
- `$00D5` = Extended write

### 4.5 Oscilloscope Measurement Pattern / דפוס מדידת סקופ

**Typical flow:**
```
SCOP_SETUP |{channel}  |{voltRange}|{timeBase} |{coupling} |
CON_MAT    |{channel}  |{pin1}     |{pin2GND}  |           |
START-SCOP |{channel}  |{trigLevel}|{trigSlope} |           |
SCOP-READ  |{channel}  |{measType} |{threshold}|{edge}     |{tolerance}
DISCON_MAT |{channel}  |{pin1}     |{pin2GND}  |           |
```

**Example (test 98 - resolver signal):**
```
SCOP_SETUP |SCOP-CH1  |16V       |0.06      |DC        |           ← range ±16V, 60ms/div, DC
CON_MAT    |SCOP-CH1  |A-J2/48   |A-J4/16GND|          |
START-SCOP |SCOP-CH1  |-4        |POSITIVE  |          |           ← trigger at -4V rising
START-SCOP |SCOP-CH1  |4         |POSITIVE  |          |           ← re-arm at +4V rising
SCOP-READ  |SCOP-CH1  |VTOP      |5         |POSITIVE  |6V(RESOLV) ← measure top → expect 5-7V
START-SCOP |SCOP-CH1  |4         |NEGATIVE  |          |           ← trigger at 4V falling
SCOP-READ  |SCOP-CH1  |VBASE     |-5        |NEGATIVE  |-6V(RESOLV ← measure base → expect -7 to -5V
DISCON_MAT |SCOP-CH1  |A-J2/48   |A-J4/16GND|          |
```

**Parameter meanings (inferred from 82 calls across 8 test files, no formal docs in CHK.TXT):**

| Function | P1 | P2 | P3 | P4 | Result |
|----------|----|----|----|----|--------|
| SCOP_SETUP | Channel (SCOP-CH1/CH2, SCP-CH1) | Voltage range (8V, 16V, 40) | Timebase (50usec, 5msec, 1 SEC, 0.06) | Coupling (DC, AC, 0, 1005) | - |
| SCOP-READ | Channel | Meas type (FREQ, PWID, NWID, TIME, DUTY, VTOP, VBASE, VRMS) | Threshold (legacy) | Edge (legacy) | Tolerance from TOL.TXT |
| START-SCOP | Channel | Trigger level (V) | Trigger slope (POSITIVE, NEGATIVE, 0) | - | - |

**Scope-related tolerances (from TOL.TXT):**

| Tolerance Name | Lower | Upper | Units | Used For |
|---------------|-------|-------|-------|----------|
| `27.36KHZ` | 26650 | 27720 | HZ | Frequency measurement |
| `50 KHZ` | 40000 | 60000 | HZ | Frequency measurement |
| `570HZ` | 565 | 575 | HZ | Frequency measurement |
| `650 msec` | 0.55 | 0.75 | SEC | Pulse width |
| `40ms` | 0.03 | 0.05 | SEC | Time/period |
| `2.0VRMS` | 1.9 | 2.1 | VOLT | RMS voltage |
| `14.5 VAC` | 14 | 15 | VOLT | AC voltage (scope) |
| `6V(RESOLV)` | 5 | 7 | VOLT | Resolver top voltage |
| `-6V(RESOLV` | -7 | -5 | VOLT | Resolver base voltage |
| `40% (DUTY)` | 30 | 48 | % | Duty cycle |
| `65% (DUTY)` | 60 | 75 | % | Duty cycle |

**Key notes:**
- threshold/edge params in SCOP-READ are legacy (trigger was set inline in old system), currently ignored by wrapper
- Some tests skip START-SCOP (e.g., test 58) → scope uses AUTO trigger mode after Reset
- Only test 70 uses SCOP-CH2; all others use CH1 only
- `1005` coupling (test 69) is unknown legacy code, mapped to DC

**Wrapper implementation:**
```
OTM → MASHA_Wrapper.ScopeFunctions.SCOP_SETUP()  → HardwareManager.GetScope() → Bk2565Scope
OTM → MASHA_Wrapper.ScopeFunctions.SCOP_READ()   → returns double (like DMM_READ)
OTM → MASHA_Wrapper.ScopeFunctions.START_SCOP()  → sets trigger + runs acquisition
```

**OTM step configuration for scope:**
```
DLL:       C:\Program Files (x86)\OTM\Programs\MASHA\MASHA_Wrapper.dll
Class:     MASHA_Wrapper.ScopeFunctions
Functions: SCOP_SETUP, SCOP_READ, START_SCOP
```
No need to call BK2565_SCOPE_Driver.dll directly — the wrapper handles init/connect/IDN lazily via HardwareManager.

### 4.6 Servo Control Pattern / דפוס בקרת סרבו
```
INIT_SLOOP |
SERVO_GAIN |{channel}  |{value}   |
SERVO_MUX  |{mux1}     |{mux2}    |{mux3}    |{mux4}
SERVO_CAL  |{channel}  |{p1}      |{p2}      |{p3}
CON_AO_DC  |SPI1/SERVO |{voltage} |
```

### 4.7 Cleanup Pattern / דפוס סיום
```
[disconnect all connections]
call       |UNCOND    |{subroutine}|{label}  |0
test_end   |
```

---

## 5. Parameter Mapping Rules / כללי מיפוי פרמטרים

| TXT Column | OTM Field | Notes |
|------------|-----------|-------|
| Column 1 (after function name) | Input parameter 1 | Maps to first C# method parameter |
| Column 2 | Input parameter 2 | Maps to second C# method parameter |
| Column 3 | Input parameter 3 | Maps to third C# method parameter |
| Column 4 | Input parameter 4 | Maps to fourth C# method parameter |
| Column 5 (Result) | Output / Tolerance | Maps to `out` param or OTM tolerance check |

### Special Values:
- `EMPTY` = null/unused parameter (skip in OTM)
- `$xxxx` = Hexadecimal value (pass as-is)
- `A-Jx/yy` = Physical pin reference (resolved via Config.ini)
- `A-Jx/yyGND` = Pin with ground reference suffix
- Variable names (`MEASURED`, `RESULT-END`, etc.) = OTM variable references
- `TOL ±` = Tolerance type indicator (used in comp_param column 2)
- `-` in TST_YAHAB = Direction indicator (write=-/read=variable name)

---

## 6. Signature Mismatches / חוסרי התאמה בחתימות

The following functions have parameter count mismatches between CHK.TBL (authoritative for TXT format) and the current C# implementation:

| Function | CHK.TBL | C# Code | Issue | Fix Required |
|----------|---------|---------|-------|--------------|
| `SERVO_MUX` | 4 params | 2 params | C# missing 2 mux channel params | Update to `SERVO_MUX(string mux1, string mux2, string mux3, string mux4)` |
| `SERVO_CAL` | 4 params | 3 params | C# missing 1 param | Update to `SERVO_CAL(string channel, string p1, string p2, string p3)` |
| `WR_DIGITAL` | 3 params | 2 params | C# missing bit/value param | Update to `WR_DIGITAL(string address, string bit, string value)` |
| `DCON_AO_AC` | 0 params | 1 param | C# has extra param | Verify: CHK says 0 but TXT may sometimes pass channel |
| `tst` | 1 param | 2 params | C# has extra expectedWithTolerance | Verify: result may come from OTM tolerance binding |

---

## 7. Tolerance System / מערכת סבילויות

### Tolerance Table (TOL.TXT) - 349 definitions

Each tolerance has: Name, Lower limit, Upper limit, Units

**Common types:**
- Boolean: `OK`, `PASS`, `FAIL`, `YES`, `NO`, `HIGH`, `LOW`
- Voltage: `+5V` (4.75-5.25V), `-10V` (-10.02 to -9.98V), etc.
- Resistance: `SHORT` (-5 to 30 Ohm), `OPEN` (1MΩ+), `R-IDENT` (79K-81K Ohm)
- Hex exact: `$42`, `$7D55`, `$FF7F` (exact match values)
- Percentage: `44±4%` (40-48%), `62±4%` (58-66%)
- Time: `16ms` (0.012-0.02 sec), `7 SEC` (6-8 sec)

### In comp_param:
```
comp_param |{expected} |TOL ±     |{tolerance}|{variable} |PASS
```
- Expected value (e.g., 1.7)
- "TOL ±" literal string
- Tolerance value (e.g., 0.2)
- Variable containing measured value
- PASS = pass criteria from TOL.TBL

---

## 8. Data Pipeline / צינור נתונים

### 8.1 Pipeline Stages / שלבי הצינור

```
┌────────────────────────────────────────────────────────────────────┐
│  Stage 1 - SEQ → TXT  (one-time, already complete)                │
│  convert_seq.py converts binary .SEQ to pipe-delimited .TXT       │
│  Input:  masha tpg/YAHB_BAZ/*.SEQ                                 │
│  Output: TXT_OUTPUT/*.txt  (142 files, static)                     │
└───────────────────────────┬────────────────────────────────────────┘
                            v
┌────────────────────────────────────────────────────────────────────┐
│  Stage 2 - TXT → JSON  (one-time, already complete)               │
│  parse_tests.py + function_mapping.json                            │
│  Input:  TXT_OUTPUT/*.txt                                          │
│  Output: automation/tests/*.json  (142 recipes, static)            │
│  Re-run only if: function_mapping.json changes or parse logic      │
└───────────────────────────┬────────────────────────────────────────┘
                            v
┌────────────────────────────────────────────────────────────────────┐
│  Stage 3 - JSON → OTM DB  (on-demand)                             │
│  create_otm_test.py reads existing JSONs + tolerance_mapping.json  │
│  Generates PowerShell → executes via 32-bit PS → inserts into DB   │
│  Input:  automation/tests/*.json + tolerance_mapping.json           │
│  Output: Orion/OTM/DB/UUTs/YAHAB/YAHAB_TestsDefinitions.data      │
└────────────────────────────────────────────────────────────────────┘
```

**Key point:** Stage 3 does NOT call parse_tests.py or re-read TXT files.
It only reads the pre-generated JSON recipes.

### 8.2 Criteria Resolution / שרשרת פענוח קריטריה

The OTM database stores pass/fail criteria as `VarMins` and `VarMaxs` in the `StepVariablesOut` table.
These values come from different sources depending on the function type:

#### Source 1: Named Tolerances (tolerance_mapping.json)
Used when the TXT result column contains a tolerance name (e.g., `SHORT`, `+5V`).

```
TXT file:       DMM_READ |          |          |          |          |SHORT     |
                                                                      ↓
tolerance_mapping.json:   "SHORT" → { lower: -5, upper: 30, units: "OHM" }
                                                                      ↓
OTM DB:                   VarMins = -5, VarMaxs = 30, VarUnit = OHM
                          Meaning: -5Ω ≤ measured ≤ 30Ω
```

Common named tolerances:

| Name | Lower | Upper | Units | Usage |
|------|-------|-------|-------|-------|
| `SHORT` | -5 | 30 | OHM | Short circuit test |
| `OPEN` | 1000000 | 999999999 | OHM | Open circuit test |
| `PASS` | 1 | 1 | BULEAN | Boolean pass |
| `OK` | -99999999 | 999999999 | INT | Always passes |
| `+5V` | 4.75 | 5.25 | VDC | 5V power rail |
| `+24V` | 23.52 | 24.48 | VDC | 24V power rail |
| `-10V` | -10.02 | -9.98 | VDC | -10V rail |
| `R-IDENT` | 79000 | 81000 | OHM | Identification resistor |

#### Source 2: comp_param (Inline Criteria)
Used when `comp_param` function compares a measured value against expected ± tolerance.

```
TXT file (2 steps):
  TST_YAHAB  |$00C6 |$4069 |- |MEASURED |OK        |   ← reads value from hardware
  comp_param |0.5   |TOL ± |0.05 |MEASURED |PASS    |   ← compares: 0.5 ± 0.05
                                                         ↓
JSON recipe:    { expected: "0.5", toleranceType: "TOL ±", tolerance: "0.05",
                  expected_result: "PASS" }
                                                         ↓
C# Wrapper:     MeasurementFunctions.comp_param(0.5, "TOL ±", 0.05, measured)
                → internally checks: 0.45 ≤ measured ≤ 0.55
                → returns: true or false
                                                         ↓
OTM DB:         VarMins = 1, VarMaxs = 1 (BULEAN)
                Meaning: wrapper returned true = PASS
```

**Important:** The numeric range `0.45 ≤ X ≤ 0.55` is computed inside the C# wrapper.
OTM only sees the boolean result. The actual criteria is stored as function **input parameters**,
not as OTM VarMins/VarMaxs.

#### Source 3: Hex Exact Match
Used for YAHAB register verification where exact values are expected.

```
TXT file:       TST_YAHAB  |$00C6 |$4069 |- |MEASURED |OK
```
When the tolerance name is a hex value like `$42`, `$7D55`:
- `tolerance_mapping.json`: `"$42" → { lower: 66, upper: 66 }` (decimal of 0x42)
- DB: `VarMins = 66, VarMaxs = 66` (exact match)

### 8.3 DB Insertion Behavior / התנהגות הכנסה ל-DB

| Flag | Behavior |
|------|----------|
| (none) | Insert new test. **Fails** if test already exists |
| `--force` | Delete existing test (all linked records) + insert fresh |
| `--delete` | Delete only, don't insert |
| `--dry-run` | Generate SQL + preview, don't execute |

**Why no incremental update?**
OTM DB uses positional indices (`Pos`) across linked tables:
- `TestSteps.Pos` = step order (1, 2, 3...)
- `StepVariablesIn` linked by `TestStepsId`
- `StepVariablesOut` linked by `TestStepsId`

Changing a step in the middle shifts all subsequent positions and invalidates linked records.
Delete + recreate is safer and simpler than surgical updates.

---

## 9. Workflow for Creating a New OTM Test / תהליך יצירת בדיקה חדשה
<!-- Previously Section 8. Renumbered after adding Section 8 (Data Pipeline) -->

### Automated (recommended) — via `create_otm_test.py`:

1. **Ensure JSON recipe exists** in `automation/tests/{number}.json` (pre-generated for tests 1-142)
2. **Run the script:**
   ```bash
   python automation/create_otm_test.py 19 21 22 23    # Create multiple tests
   python automation/create_otm_test.py 31 --force      # Delete + recreate
   python automation/create_otm_test.py 31 --dry-run    # Preview without inserting
   ```
3. **Verify:** `python automation/dump_otm_test.py {number} --full`
4. **Deploy to target:**
   - Close OTM on target machine
   - Copy `Orion\OTM\DB\UUTs\YAHAB\YAHAB_TestsDefinitions.data` → `C:\ProgramData\Orion\OTM\DB\UUTs\YAHAB\`
   - Open OTM and verify tests appear

**Naming convention:** Tests are named `{number}_{EnglishName}` from `all_sequence_names_en.json`.
Falls back to `test_purpose` from JSON recipe, then `TEST_{number}`.

**Important rules:**
- **NEVER modify DEMO (#900)** — reference test, ground truth for field values
- **NEVER modify test 20** — user-verified working on target
- Use `--force` only when recreating (deletes + reinserts)

### Manual (legacy) — via OTM GUI:

1. **Identify the test** - Pick a test number (1-142) from TXT_OUTPUT
2. **Run the skill** - Use `/create-otm-test {number}` in Claude Code
3. **Review the recipe** - Examine the structured output
4. **In OTM GUI:**
   a. Create new test (Test name, number)
   b. For each step:
      - **Wrapper function**: Add step → Browse DLL → Select Class → Select Function → Fill Inputs → Configure Outputs
      - **OTM flow**: Use OTM's built-in step types (delay, remark, etc.)
      - **Wrapper pending**: Skip or implement first in C#
5. **Configure variables** - Set up Local/Global variables as needed
6. **Set tolerances** - Configure output criteria per measurement steps
7. **Save and test** - Save the test and validate with dry run

### Quick reference for OTM step creation:

```
DLL Path:   C:\Program Files (x86)\OTM\Programs\MASHA\MASHA_Wrapper.dll
Namespace:  MASHA_Wrapper
Classes:    SystemFunctions, MatrixFunctions, DmmFunctions,
            PowerSupplyFunctions, ServoFunctions, YahabFunctions,
            DigitalFunctions, MeasurementFunctions, ScopeFunctions
```

### Version History
| Version | File | Changes |
|---------|------|---------|
| v1 | `create_otm_test_v1.py` | Before StepPhase/Condition NULL fix |
| v2 | `create_otm_test_v2.py` | StepPhase/Condition=NULL, RetVal=Name, caption in DisplayName |
| v3 | `create_otm_test_v3.py` | + English naming `{num}_{EnglishName}`, 6 SVO NULL fields fix |
| current | `create_otm_test.py` | Same as v3 |

---

## 9.5 Creating Custom DEMO Tests / יצירת בדיקות DEMO ידניות

### Purpose / מטרה
DEMO tests are hand-crafted JSON recipes (not parsed from TXT files) used to validate
that specific wrapper functions work correctly with the physical hardware before running
the full 142-test suite.

### DEMO #900: PS + DMM Validation / בדיקת ספק מתח ומולטימטר

**File:** `automation/tests/900.json`

This test validates all Power Supply and DMM wrapper functions in a single flow:

```
Step  Function      Class                    Parameters                          Criteria
────  ────────────  ───────────────────────  ──────────────────────────────────  ─────────────────
 0    IdrClrFlg     SystemFunctions          label="DEMO"                        -
 1    idr           SystemFunctions          label="DEMO"                        -
 2    Set Timer     (auto-injected)          timerId=1                           -
 3    CON_PS_HP     PowerSupplyFunctions     voltage=24V, conn=V-4Hi/4Lo,       -
                                             ref=V/GND, currentLimit=4A
 4    Delay 2 SEC   -                        -                                   -
 5    DMM_SETUP     DmmFunctions             mode=VDC, range=AUTO-DMM, res=MID  -
 6    DMM_READ      DmmFunctions             -                                   23.52 - 24.48 VOLT
 7    PS_V_SET      PowerSupplyFunctions     voltage=5V                          -
 8    Delay 1 SEC   -                        -                                   -
 9    DMM_READ      DmmFunctions             -                                   4.75 - 5.25 VOLT
10    PS_I_SET      PowerSupplyFunctions     current=2A                          -
11    PS_READ       PowerSupplyFunctions     param=VOLTAGE                       4.75 - 5.25 VOLT
12    DCON_PS_HP    SystemFunctions          -                                   -
```

**Tolerances used:**
- `+24V` → 23.52V - 24.48V (from tolerance_mapping.json, index 12)
- `+5V` → 4.75V - 5.25V (from tolerance_mapping.json, index 13)

**Commands:**
```bash
python automation/create_otm_test.py 900              # Insert into DB
python automation/create_otm_test.py 900 --force      # Delete + recreate
python automation/create_otm_test.py 900 --dry-run    # Preview without inserting
```

### How to Create Additional DEMO Tests / איך ליצור בדיקות DEMO נוספות

1. **Choose a test number** above 142 (e.g., 901, 902...) to avoid conflicting with real tests
2. **Create a JSON file** at `automation/tests/{number}.json` with this structure:
   ```json
   {
     "test_file": "DEMO_NAME",
     "test_number": "{number}",
     "test_purpose": "DEMO_NAME",    // Shown as test name in OTM
     "total_steps": N,
     "step_summary": { ... },
     "steps": [ ... ]
   }
   ```
3. **Step types for wrapper functions:**
   ```json
   {
     "line": 1,
     "function": "DMM_READ",
     "category": "wrapper",
     "class": "DmmFunctions",
     "method": "DMM_READ",
     "named_params": {},
     "otm_instruction": {
       "dll": "MASHA_Wrapper.dll",
       "class": "MASHA_Wrapper.DmmFunctions",
       "function": "DMM_READ",
       "inputs": [],
       "outputs": [{"name": "result", "type": "double"}],
       "expected_result": "+24V"
     },
     "result": "+24V"
   }
   ```
4. **Step types for delays:**
   ```json
   {
     "line": 5,
     "function": "delay",
     "category": "otm_flow",
     "params": {"param1": "SEC", "param2": "2"},
     "otm_note": "Wait 2 SEC"
   }
   ```
5. **Step types for remarks** (signal names for DMM_READ):
   ```json
   {
     "line": 8,
     "function": "remark",
     "category": "otm_flow",
     "params": {"param1": "Measure PS 24V output"},
     "otm_note": "Add as comment/remark in OTM step"
   }
   ```
6. **Run:** `python automation/create_otm_test.py {number}`

**Key points:**
- `test_purpose` must be > 3 characters and NOT start with `*` to be used as display name
- Use fully-qualified class names in `otm_instruction.class` (e.g., `MASHA_Wrapper.DmmFunctions`)
- `expected_result` must match a key in `tolerance_mapping.json` for criteria to be applied
- Remarks before `DMM_READ` are used as signal names in the OTM output display
- Set Timer step is automatically injected after the `idr` step

---

## 8.6 OTM Database Schema Reference / מבנה טבלאות DB

### Column Names (IMPORTANT - not intuitive!)
The actual column names in the Access DB differ from what you might expect:

| Expected | Actual | Table |
|----------|--------|-------|
| StepDLLPath | `DllPath` | TestSteps |
| StepFunction | `FunctionName` | TestSteps |
| StepClass | `ClassName` | TestSteps |
| StepOrder | `Pos` | TestSteps |

### TestSteps - Key Fields for DMM_READ
| Field | Type | Value | Notes |
|-------|------|-------|-------|
| `StepActive` | Byte | 1 | Active step |
| `DllPath` | String | `\MASHA\MASHA_Wrapper.dll` | Relative to OTM Programs dir |
| `ClassName` | String | `MASHA_Wrapper.DmmFunctions` | Fully-qualified |
| `FunctionName` | String | `DMM_READ` | Method name |
| `Pos` | Int16 | Sequential | Step order (0-based) |
| `DiagnosticRemarkActive` | Boolean | True/False | Show remark |
| `DiagnosticRemark` | String | Signal name | e.g., "GND 5V" |
| `AddCaption2Report` | Byte | 1 | Show caption in report |
| `SaveThreadIdInVarType` | Int | 0 | Required field |
| `SaveThreadIdInVarId` | Int | 0 | Required field |

### StepVariablesOut - Full Field List
| Field | Type | Value | Notes |
|-------|------|-------|-------|
| `StepId` | Int | (auto from @@IDENTITY) | FK to TestSteps |
| `Name` | String | `<-- RetVal` (return-value) or `result` (out-param) | Must match DLL reflection |
| `DisplayName` | String | Signal name from remark | Caption shown in OTM report |
| `VarTypeName` | String | `Double` (return-value) or `Double&` (out-param) | DMM_READ=Double, PS_READ=Double& |
| `VarMins` | Double | Lower bound | e.g., -5.0 |
| `VarMaxs` | Double | Upper bound | e.g., 30.0 |
| `VarComparisonTypes` | Int | `1` | 0=none, 1=≤X≤ (between) |
| `VarUnit` | Int | Unit ID | From `Units` table lookup |
| `Record` | Byte | `1` | Record measurement |
| `CompactReport` | Byte | `1` | Show in compact report |
| `StatusReport` | Byte | `0` | Must be 0 for criteria |
| `VarPrecision` | Byte | `2` | Decimal places |
| `VarVisible` | Byte | `1` | Visible in OTM |
| `MinPhrase` | String | `"NA"` | Must NOT be NULL |
| `MaxPhrase` | String | `"NA"` | Must NOT be NULL |
| `MinPhraseCompilationFileName` | String | `"NA"` | Must NOT be NULL |
| `MaxPhraseCompilationFileName` | String | `"NA"` | Must NOT be NULL |
| `VarMinsCriteriaVars` | Int | `0` | Must NOT be NULL |
| `VarMaxsCriteriaVars` | Int | `0` | Must NOT be NULL |

### Units Table Lookup
Units are stored in a separate `Units` table. The script looks up the unit ID:
```sql
SELECT Id FROM Units WHERE Name = 'OHM'
```
Common units: OHM, VDC, VAC, AMP, SEC, HZ, BULEAN

### Critical NULL vs Value Rules
Fields that **must NOT be NULL** for criteria (≤X≤) to work in OTM:
- `MinPhrase` / `MaxPhrase` → use `"NA"`
- `MinPhraseCompilationFileName` / `MaxPhraseCompilationFileName` → use `"NA"`
- `VarMinsCriteriaVars` / `VarMaxsCriteriaVars` → use `0`

If any of these are NULL, OTM silently ignores the criteria and shows only "record" mode.

### 6 Required StepVariablesOut Fields (cause NullReferenceException if NULL)
| Field | Value | Notes |
|-------|-------|-------|
| `VariableBase` | `10` | Decimal base |
| `IsReturnValue` | `1` (return-value) or `0` (out-param) | DMM_READ=1, PS_READ/others=0 |
| `RecordOnFailure` | `0` | |
| `ArgOutVarId` | `0` | |
| `LoopCondition` | `0` | |
| `VarDescription` | `""` (empty string) | Use parameterized query, NOT literal `''` |

### Return Value vs Out Parameter Convention
OTM auto-detects output variables from DLL reflection. The `Name` field **must match** what OTM expects:

| Function Type | Name | VarTypeName | IsReturnValue | Example |
|--------------|------|-------------|---------------|---------|
| Return-value (e.g. `public double DMM_READ()`) | `<-- RetVal` | `Double` | `1` | DMM_READ |
| Out-parameter (e.g. `public void PS_READ(string, out double result)`) | `result` | `Double&` | `0` | PS_READ, TC_READ |

**Important:** Setting `Name` to a caption (e.g., "GND") causes OTM to not find a matching record and criteria are silently ignored. The caption goes in `DisplayName` only.

### TestSteps Critical Fields
| Field | Value | Notes |
|-------|-------|-------|
| `StepPhase` | **NULL** | NOT 0! Causes NullReferenceException if set to 0 |
| `Condition` | **NULL** | NOT empty string! Causes NullReferenceException if set to "" |
| `ManualFailureAction` | `63` | |
| `EnableExclude` | `1` | |
| `ConstructorInstantSavedInVariableType` | `6` | |
| `ClassVariableType` | `6` | |

---

## 10. Statistics / סטטיסטיקות

- **Total test files:** 142
- **Total steps across all tests:** 10,841
- **Wrapper function calls:** 4,182 (39%)
- **OTM flow control calls:** ~5,500 (51%)
- **Measurement checkpoints:** 493
- **Unique functions used:** 61 (out of 111 defined in CHK.TBL)
- **Most used hardware function:** TST_YAHAB (1,404 calls)
- **Signature mismatches:** 5

---

## 11. File Reference / מפתח קבצים

| File | Description |
|------|-------------|
| `automation/build_mapping.py` | Generates function_mapping.json from source data |
| `automation/parse_tests.py` | Parses TXT files into JSON recipes |
| `automation/function_mapping.json` | Complete function catalog (370 entries) |
| `automation/tolerance_mapping.json` | Tolerance definitions (349 entries) |
| `automation/tests/*.json` | Per-test structured recipes (142 files) |
| `automation/tests/_summary.json` | Summary of all parsed tests |
| `TXT_OUTPUT/*.txt` | Source test sequence files (142 files) |
| `TXT_OUTPUT/parms & funcs/CHK.TXT` | Function definitions (111 entries) |
| `TXT_OUTPUT/parms & funcs/TOL.TXT` | Tolerance definitions |
| `TXT_OUTPUT/parms & funcs/PIN.TXT` | Pin/parameter string lookup |
| `MASHA_Wrapper/*.cs` | C# wrapper source (11 classes, 40+ methods) |
| `MASHA_Wrapper/HardwareManager.cs` | Static singleton - shared hardware drivers and state |
| `MASHA_Wrapper/Config.ini` | Pin mapping, VISA addresses, PS channel mapping |
| `OTM_Drivers/BK5490C_DMM_Driver/` | BK5490C DMM driver (NI-VISA .NET) |
| `OTM_Drivers/ITECH2700_Driver/` | ITECH2700 8-channel PS driver (IVI-VISA COM) |
| `OTM_Drivers/BK2565_SCOPE_Driver/` | BK2565 oscilloscope driver (NI-VISA .NET) |
| `.claude/commands/create-otm-test.md` | Claude Code skill definition |
| `CLAUDE.md` | Project context for Claude Code |
