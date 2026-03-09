Read and interpret OTM test report PDFs and MASHA log files to identify issues in test sequences.

Usage: /analyze-report <path_to_folder_or_file>

Argument: $ARGUMENTS (path to a folder with PDFs + logs, or a single PDF/log file)

## Instructions

1. Determine what was provided in $ARGUMENTS:
   - If it's a **folder**: find all `.pdf` and `.log` files in it
   - If it's a **single file**: use it directly

2. Run the analyzer on each PDF, including any `.log` file found in the same folder:
```bash
# PDF + log together:
python automation/analyze_otm_report.py "<pdf>" --log "<logfile>" --compare --verbose

# Log only (no PDF):
python automation/analyze_otm_report.py --log "<logfile>"

# PDF only:
python automation/analyze_otm_report.py "<pdf>" --compare --verbose
```

3. Review the output and provide the user with:
   - **Summary**: How many tests passed/failed/errored, total measurements
   - **Critical Issues** (ERROR severity): Config.ini problems, value anomalies that suggest code bugs
   - **Log Insights**: Function call counts, unique errors, matrix failures, timing gaps, DMM reading stats
   - **Warnings**: Overflow values, potential wiring issues
   - **Code Recommendations**: For each issue, explain whether it's hardware or code/config

4. For code issues, cross-reference with:
   - The JSON test recipe in `automation/tests/{number}.json`
   - The tolerance mapping in `automation/tolerance_mapping.json`
   - The Config.ini pin definitions in `MASHA_Wrapper/Config.ini`

5. Distinguish between:
   - **Hardware issues** (overflow because no UUT connected - expected in lab without hardware)
   - **Config issues** (missing pins in Config.ini - needs fix)
   - **Recipe issues** (wrong tolerance, wrong pin name in JSON - needs parse_tests.py or manual fix)
   - **Wrapper code issues** (wrong measurement setup, wrong function mapping)
   - **Timing issues** (need more delay after power-on, DMM init, etc.)
   - **Resource conflicts** (DAQmx channel not released, stale tasks)

6. Always respond in English.
