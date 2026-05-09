# Agent: Analog (runs 7th)

## What It Does
Fixes analog output, servo, counter, and power supply steps.

## Input
JSON from digital agent.

## What It Fixes

### Fix 1: Servo Signature Mismatches
SERVO_MUX and SERVO_CAL have known parameter count mismatches.
Check the number of inputs matches what the C# wrapper expects.
Flag as WARNING if mismatch found.

### Fix 2: MUXS-x INP Not Implemented
If a step uses SERVO_MUX with relay name like "MUXS-2 INP":
Flag as BLOCKING — ConnectMux() is not implemented yet.

### Fix 3: TC_READ / PS_READ Output
These functions return measurements (like DMM_READ).
Verify they have output rows with correct tolerance criteria.

### Fix 4: AO Channel Parameters
Verify CON_AO_DC/AO_SET have correct channel and voltage parameters.

### Fix 5: BODE_GAL — StepVariablesOut for EVERY instance (CRITICAL)

Every BODE_GAL step whose TXT criteria column says `PASS` MUST have a StepVariablesOut row:
- VarMins = 1
- VarMaxs = 1
- VarComparisonTypes = 1

This applies to ALL BODE_GAL steps in the test — not just the first one.
If a test has 3 BODE_GAL calls (e.g., SPEC16.DAT, SPEC17.DAT, SPEC19.DAT), each one
must have its own StepVariablesOut row with VarMins=VarMaxs=1.

Missing StepVariablesOut on any BODE_GAL = silent failure (test runs but never checks PASS).

## Output
Modified JSON + tag.
