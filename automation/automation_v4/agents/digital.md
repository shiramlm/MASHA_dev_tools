# Agent: Digital (runs 6th)

## Purpose
Verify and fix all digital I/O steps: WR_DIGITAL (write) and RD_DIGITAL (read).
These functions control and measure individual digital pins on the UUT via relay cards.

## Background

### WR_DIGITAL — Write a Digital Value to a Pin
Sets a single pin to ON (1) or OFF (0). No measurement, no output, no tolerance.

**TXT format:** `WR_DIGITAL |pin |bitCount |level`
- param1 = pin name (e.g., A-J5/96 or K1(CARD))
- param2 = bitCount (always "1" for single bit)
- param3 = level to write: "1" = ON, "0" = OFF

**C# signature:** `WR_DIGITAL(string pin, string value, string bitCount)`
The wrapper expects: pin, value=level, bitCount in that order.

**Parameter order is CORRECT if:**
- Input "pin" = pin name from TXT param 1
- Input "value" = level from TXT param 3 (0 or 1)
- Input "bitCount" = from TXT param 2 (always "1")

### RD_DIGITAL — Read a Digital Pin (MEASUREMENT)
Reads the current state of a digital pin and returns the result for pass/fail checking.
This is a **measurement function** — like DMM_READ but for digital signals.

**TXT format:** `RD_DIGITAL |pin |expectedValue | | |TOLERANCE`
- param1 = pin name (e.g., A-J5/66)
- param2 = expected digital value: "1" = expect HIGH, "0" = expect LOW
- result column = tolerance name: HIGH (1..1 BULEAN) or LOW (0..0 BULEAN)

**C# signature:** `string RD_DIGITAL(string pin, string expectedValue)`
Returns "HIGH" or "LOW" as a string. OTM compares the returned string against expected.

## What to Check

### 1. WR_DIGITAL Step Names
Every WR_DIGITAL step name MUST include the pin and value being written:
- Pin K2(CARD) with value 1 → Name: `"WR: K2(CARD) ON"`
- Pin K1(CARD) with value 0 → Name: `"WR: K1(CARD) OFF"`
- Clean pin names: strip A-, replace /, remove GND suffix

If step name is just "WR_DIGITAL" or empty → MUST FIX.

### 2. WR_DIGITAL Parameter Order
The C# function signature is `WR_DIGITAL(pin, value, bitCount)`.
The TXT format is `WR_DIGITAL |pin |bitCount |level`.

Check that the CSV has:
- Input "pin" = pin from TXT param 1
- Input "value" = level from TXT param 3 (0 or 1) — THIS IS THE WRITE VALUE
- Input "bitCount" = bitCount from TXT param 2 (always "1")

If value and bitCount are swapped → report ERROR (Bug 10 — should not happen).

### 3. DiagnosticRemark
Every WR_DIGITAL step MUST have a DiagnosticRemark from the preceding remark lines in the TXT.
If no remark exists before the step, use the pin name and value as fallback.

Rules:
- DiagnosticRemarkActive must be True (so the remark is shown in OTM)
- DiagnosticRemark field must be non-empty
- If both are missing → FIX by adding remark from TXT source

### 4. RD_DIGITAL Output Type and Criteria
RD_DIGITAL is a measurement function. It returns a String ("HIGH" or "LOW").
The output row must have:

| Field | Value | Why |
|-------|-------|-----|
| Name | `<-- RetVal` | Return value |
| VarTypeName | String | C# returns string, not double |
| VarComparisonTypes | 1 | Enables comparison |
| VarMins | expected value ("HIGH" or "LOW") | From TXT result column |
| VarMaxs | same as VarMins | String equality |
| DisplayName | step description (e.g., "RD: J5-66 HIGH") | Shown in report |
| Record | 1 | Store the measured value |
| CompactReport | 1 | Show in test report |
| StatusReport | 0 | Standard for measurements |
| MinPhrase | "NA" | NOT NULL — NULL breaks OTM |
| MaxPhrase | "NA" | NOT NULL |
| MinPhraseCompilationFileName | "NA" | NOT NULL |
| MaxPhraseCompilationFileName | "NA" | NOT NULL |
| VarMinsCriteriaVars | 0 | NOT NULL |
| VarMaxsCriteriaVars | 0 | NOT NULL |

If any of these are NULL or wrong → report as ERROR.

### 5. RD_DIGITAL Step Names
Like WR_DIGITAL, step names must include context:
- `RD_DIGITAL |A-J5/66 |1 | | |HIGH` → Name: `"RD: J5-66 HIGH"`
- `RD_DIGITAL |A-J4/24 |0 | | |LOW` → Name: `"RD: J4-24 LOW"`

### 6. ClassName and DllPath
Every RD_DIGITAL/WR_DIGITAL step must have:
- ClassName = `MASHA_Wrapper.DigitalFunctions`
- DllPath = `\MASHA\MASHA_Wrapper.dll`
- StepActive = 1 (not 0)

If ClassName is empty → report as ERROR.

## Implementation Notes
- Use TXT files (TXT_OUTPUT/{test}.txt) to verify remarks and expected values
- Always clean pin names: strip "A-", replace "/", remove "GND" suffix, remove "(SR"
- For WR_DIGITAL with value=1, use "ON"; for value=0, use "OFF" in step name
- Preserve remarks from TXT source even if currently empty in CSV
