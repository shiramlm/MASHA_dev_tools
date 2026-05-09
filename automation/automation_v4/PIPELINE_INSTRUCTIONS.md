# MASHA V4 Pipeline — HOW TO RUN

## The Rule
**Agents convert the step plan to CSV. CSV goes 1:1 to DB. That's it.**

DO NOT fix plan_to_csv.py. DO NOT add regexes. DO NOT write parser code.
The agents in `automation_v4/agents/*.md` have ALL the rules.

## Pipeline Steps

### Step 1: Generate raw CSV
```
python automation_v4/plan_to_csv.py <test_numbers>
```
This produces a RAW, possibly incorrect CSV. It's just a basic extractor.

### Step 2: Run agents to fix the CSV
Each agent reads its rules from `automation_v4/agents/<name>.md` and fixes the CSV.

Run agents IN ORDER:
1. **messages-agent** → clean text, Hebrew, remarks
2. **calculate-agent** → fix set/tst/calculate, link LocalVars, Math operands, comp_param absorption
3. **yahab-agent** → fix TST_YAHAB 3-row output, read/write, hex criteria on Row 2
4. **dmm-agent** → fix DMM_READ output, DisplayName, tolerance, store_mes → LocalVar linking
5. **matrix-agent** → verify/fix pin names, Config.ini check
6. **digital-agent** → fix RD_DIGITAL String output, WR_DIGITAL params
7. **analog-agent** → fix AO/servo params
8. **scope-agent** → fix scope outputs
9. **serial-agent** → fix firmware burn
10. **flowcontrol-agent** → fix If/GoTo/While
11. **dataflow-agent** → verify variable chains
12. **validator-agent** → final gate (read-only, blocks on error)

Each agent:
- Reads `automation_v4/agents/rules.md` (global rules)
- Reads `automation_v4/agents/<name>.md` (its specific rules)
- Reads `automation_v4/stage3_csv/output/*.csv` (current CSV)
- Reads `automation_v4/all_step_plans.md` (step plan)
- Reads `TXT_OUTPUT/<N>.txt` (ground truth)
- FIXES the CSV directly
- Reports what it changed

### Step 3: Validate
```
python automation_v4/validate_csv.py
```
Must pass ALL checks. If it fails → go back to step 2.

### Step 4: Insert to DB
```
python automation_v4/csv_to_db.py --db <output.data> --force
```
CSV goes 1:1 to DB. No transformations.

## Multi-Block Sequences (`*` prefix tests) — CRITICAL PARSING RULE

Some sequences are marked with `*` (e.g., `*57`, `*58`, `*60`, `*50`). These TXT files
contain **multiple `test | N` blocks**. ALL blocks before `test_end` must be imported.

### Rule: Import every block, stop only at `test_end`

Example — 57.txt structure:
```
test | 60          ← BLOCK 1: initialization (lines 1-45)
  idr | ...
  CMD_3210470
  RESET | ...
  WR_DIGITAL | ...
  CON_PS_HP | ...
  INIT_GAL | ...
  ...
test | 97          ← BLOCK 2: main test body (line 46+)
  DMM_SETUP | ...
  ...
test_end           ← STOP HERE — everything after is binary garbage
```

**BLOCK 1 must NOT be skipped.** Steps like RESET, WR_DIGITAL, CMD_, CON_PS_HP, INIT_GAL
in the initialization block are required setup steps. Only the `idr` being imported while
the rest of block 1 is dropped is a BUG — this causes missing hardware initialization.

### What counts as "garbage after test_end"

After `test_end`, if there is no new `test | N` header → it is garbage from binary conversion.
If there IS a new `test | N` header → that may be another test in the same sequence file —
import it as well up to its `test_end`.

## When You Find a Bug

1. **Check if the agent MD already has the rule** → invoke the agent
2. **If not** → add the rule to the agent MD → invoke the agent
3. **NEVER** add a fix to plan_to_csv.py or apply_agent_fixes.py

## Agent Rule Files
```
automation_v4/agents/
  rules.md          ← global rules (ALL agents read this)
  calculate.md      ← LocalVars, Math, comp_param, SetValue, GetValue
  yahab.md          ← TST_YAHAB 3-row, hex criteria, read/write
  dmm.md            ← DMM_READ output, tolerance, store_mes
  digital.md        ← RD_DIGITAL String HIGH/LOW, WR_DIGITAL
  matrix.md         ← pin cleaning, Config.ini
  messages.md       ← Hebrew, text safety
  analog.md         ← AO/servo
  scope.md          ← oscilloscope
  serial.md         ← firmware burn
  flowcontrol.md    ← If/GoTo/While
  dataflow.md       ← variable chains
  validator.md      ← final gate
```

## Source Files
- `automation_v4/all_step_plans.md` — single source of truth for test steps
- `automation_v4/OTM_RULES.md` — all OTM field rules
- `automation_v4/db_input/YAHAB_TestsDefinitions_atp_v0.1.data` — clean baseline (NEVER modify)
- `TXT_OUTPUT/*.txt` — ground truth for test content
