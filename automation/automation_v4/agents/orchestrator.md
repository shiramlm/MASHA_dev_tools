# Agent: Orchestrator

## What It Does
Manages the pipeline. Takes a test JSON, passes it through all agents in order,
collects the final result.

## Step 1: Receive Input
- User provides: test number(s) to process
- Orchestrator loads the extracted JSON from `db_input/`
- Checks if the test is locked → if yes, skip (or analyze-only)

## Step 2: Run Pipeline
Pass the JSON through agents in order:
```
JSON → messages → calculate → yahab → dmm → matrix → digital →
       analog → scope → serial → flowcontrol → dataflow → validator → DONE
```

Each agent receives the JSON from the previous agent.
Each agent modifies it and adds its tag.

## Step 3: Collect Results
After all agents finish:
- Save the final JSON to `workfiles/{test_number}/final.json`
- Save each intermediate version: `workfiles/{test_number}/after_messages.json`, etc.
- Update `dashboard_data.json` with status
- Print summary: how many changes, how many issues

## Step 4: Deployment Decision
Read the agent_tags in the final JSON:
- All DONE → ready to write back to DB
- Any NEEDS_MANUAL → flag for user review
- Any ERROR → stop, do not deploy

## Does NOT Do
- Does not fix anything itself
- Does not write to DB (that's a separate step after user approval)
- Does not decide field values
