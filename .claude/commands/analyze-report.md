Read and interpret an OTM test report PDF and identify issues in the test sequences.

Usage: /analyze-report <path_to_pdf>

Argument: $ARGUMENTS (path to PDF report file in OTM_REPORTS/ directory)

## Instructions

1. Run the analyzer script on the provided PDF:
```
python automation/analyze_otm_report.py "$ARGUMENTS" --compare --verbose
```

2. Review the output and provide the user with:
   - **Summary**: How many tests passed/failed/errored, total measurements
   - **Critical Issues** (ERROR severity): Config.ini problems, value anomalies that suggest code bugs
   - **Warnings**: Overflow values, potential wiring issues
   - **Code Recommendations**: For each issue, explain whether it's a hardware issue (no UUT connected) or a code/config issue that needs fixing

3. For code issues, cross-reference with:
   - The JSON test recipe in `automation/tests/{number}.json`
   - The tolerance mapping in `automation/tolerance_mapping.json`
   - The Config.ini pin definitions in `MASHA_Wrapper/Config.ini`

4. Distinguish between:
   - **Hardware issues** (overflow because no UUT connected - expected in lab without hardware)
   - **Config issues** (missing pins in Config.ini - needs fix)
   - **Recipe issues** (wrong tolerance, wrong pin name in JSON - needs parse_tests.py or manual fix)
   - **Wrapper code issues** (wrong measurement setup, wrong function mapping)

5. Always respond in English.
