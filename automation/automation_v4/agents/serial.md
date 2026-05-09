# Agent: Serial (runs 9th)

## What It Does
Fixes `run` (firmware burn) steps.
Only 17 tests have run steps — agent skips all others.

## Input
JSON from scope agent.

## What It Fixes

### Fix 1: run Category
`run` must be categorized as wrapper (SerialFunctions), NOT otm_flow.
Check: class should be `MASHA_Wrapper.SerialFunctions`, function should be `run`.
If mapped to InfoMessage or other → fix it.

### Fix 2: Parameters
Verify run step has correct inputs: filename, baud rate, COM port.

## Output
Modified JSON + tag.
Skips test if no run functions found.
Note: Most burn tests are LOCKED — can only flag issues, not fix.
