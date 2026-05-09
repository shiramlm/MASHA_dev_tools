# Agent: Scope (runs 8th)

## What It Does
Fixes SCOP_SETUP, SCOP_READ, START_SCOP steps.
Only 7 tests have scope steps — agent skips all others.

## Input
JSON from analog agent.

## What It Fixes

### Fix 1: SCOP_READ Output Row
SCOP_READ returns a measurement. Must have output row with:
- Tolerance criteria from TXT
- DisplayName from remark
- Record=1, CompactReport=1

If output row is missing or incomplete → add/fix it.

### Fix 2: SCOP_READ Frequency Criteria (`50 KHZ`, `100 KHZ`, etc.)

When TXT has: `SCOP-READ | CH | FREQ | threshold | edge | 50 KHZ`

The `50 KHZ` is the target frequency. If TXT gives NO explicit tolerance (no ±):
- Store as VarMins = VarMaxs = exact value in Hz (50000 for 50 KHZ)
- VarComparisonTypes = 1

Do NOT invent a tolerance range (e.g., 40000-60000) if TXT doesn't specify one.

### Fix 3: `rg-` Loop Counters in Scope Loops

The RADA loop pattern for scope retry:
```
set | rg-TIME | 0            ← reset counter
label | Lxx-5
SCOP-READ | ... | 50 KHZ
calculate | plus | rg-TIME | 1 | rg-TIME   ← increment counter
case | fail | LABEL | Lxx-1  ← retry on fail
label | Lxx-2                ← exit on pass
```

`rg-TIME` is a REGISTER variable (prefix `rg-`):
- LVId = 0 on ALL SetValue/Add steps referencing it
- NOT stored in LocalVars
- The scope loop is a retry-until-pass pattern — max retries specified in the `case | MEAS=PAR 4` line

### Fix 4: Scope Pins in Config.ini
Flag missing scope-related pins (coordinate with matrix agent tag).

## Output
Modified JSON + tag.
Skips test if no scope functions found.
