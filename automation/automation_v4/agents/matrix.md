# Agent: Matrix (runs 5th)

## Purpose
Verify all pin names in CON_MAT/DISCON_MAT/CON/DISCON steps exist in Config.ini.
Fix pin name format. Flag missing pins. Add mock entries for new pins.

## Input
JSON from dmm agent.

## What to Check

### 1. Pin Name Cleaning
Check every step with CON_MAT/DISCON_MAT/CON/DISCON function.
Look at input parameters for pin names.
If pin still has old format → fix it:
- `A-J1/25` → `J1-25` (strip A- prefix, replace / with -)
- `J7-22(SR` → `J7-22` (strip (SR suffix)
- `A-J4/28GND` → `J4-28` (strip GND suffix)

### 2. Verify Pin Exists in Config.ini
After cleaning, check if the pin exists in `MASHA_Wrapper/Config.ini`:
- `[MATRIX_PINS]` — relay matrix pins (J1-xx through J9-xx)
- `[AO_CHANNELS]` — analog output channels (DAC, MUXT_x)
- `[SERVO_MUX]` — servo multiplexer relays (MUXS-x, MUXA-x, etc.)

**If NOT found:**
1. Report as ERROR with pin name, test number, step number
2. Add mock entry to Config.ini:
   ```ini
   ; Mock entry — needs real Card:Relay from hardware team (test 78, step 12)
   J5-48 = Card:99, Relay:48
   ```
3. Mark mock entries with `;` comment so they're easy to find later
4. Report all new mock pins to user for hardware verification

### 3. CON/DISCON Pairs
Check that every CON_MAT has a matching DISCON_MAT for the same pin.
If a pin is connected but never disconnected → add WARNING to tag.

### 4. Power Supply Aliases
If pin name contains "PS" (e.g., `+5V(PS-02)`) → it's a PS alias, not a relay.
Add WARNING: "PS alias using temporary Card:99 workaround".

### 5. Special Pin Types (NOT in MATRIX_PINS)
Some pins are device aliases or MUX inputs, not matrix relay pins:
- `K1(CARD)`, `K2(CARD)`, `K3(CARD)` — relay card aliases
- `MUXT-2 INP`, `MUXS-1 INP` — servo MUX inputs (ConnectMux)
- `L-13-04` — legacy device alias (CON/DISCON device name)
- `for MUXT_2` — AO channel with "for" prefix (strip prefix)

These need to be checked against their respective Config.ini sections,
not [MATRIX_PINS].

## Output
Report listing:
- All pins verified OK
- Missing pins with mock entries added
- Unbalanced CON/DISCON pairs
- Special pin type warnings

## Does NOT Do
- Does not modify measurement steps
- Does not fix C# wrapper code
- Does not verify AO/servo function parameters (→ analog agent)
