Read and interpret a MASHA test sequence file and provide step-by-step OTM configuration instructions.

## Instructions

The user provides a test number (1-142) as $ARGUMENTS.

1. Read the test file from `TXT_OUTPUT/$ARGUMENTS.txt`
   - If the file does not exist, report an error and list available files

2. Read the function mapping from `automation/function_mapping.json`

3. Parse each line of the test file. Format: `FunctionName |Param1 |Param2 |Param3 |Param4 |Result |`

4. For each step, look up the function in function_mapping.json and present:

### For wrapper functions:
```
Step {n}: {function_name}
  DLL:      MASHA_Wrapper.dll
  Class:    MASHA_Wrapper.{ClassName}
  Function: {MethodName}
  Inputs:
    - {param_name}: {value}
  Outputs:
    - {output_name}: {expected}
```

### For OTM flow functions:
```
Step {n}: {function_name} [OTM Built-in]
  {description of what to configure in OTM}
```

### For pending functions:
```
Step {n}: {function_name} [PENDING - needs wrapper implementation]
  Params: {raw params}
  Note: This function needs to be implemented in C# before OTM configuration
```

5. After all steps, provide a summary:
   - Test purpose (from remark lines)
   - Devices used (DMM-1, SCOPE, etc.)
   - Pins tested (A-J format)
   - Number of measurement checkpoints (comp_param/tst calls)
   - Variables flow (which variables are set and compared)

## Key Reference

DLL: `MASHA_Wrapper.dll`
Namespace: `MASHA_Wrapper`

### Wrapper Classes:
- **SystemFunctions**: RESET_COMM, RESET, DCON_PS_HP, IdrClrFlg, idr, INIT_SLOOP
- **MatrixFunctions**: CON_MAT, DISCON_MAT, CON, DISCON
- **DmmFunctions**: DMM_SETUP, DMM_READ
- **PowerSupplyFunctions**: CON_AO_DC, DCON_AO_AC, CON_PS, DCON_PS
- **ServoFunctions**: SERVO_GAIN, SERVO_MUX, SERVO_CAL
- **YahabFunctions**: TST_YAHAB
- **DigitalFunctions**: WR_DIGITAL
- **MeasurementFunctions**: comp_param, tst, store_mes

### OTM Flow (no DLL):
test, test_end, remark, label, call, return, case, set, screen, delay, select, select_rd, run, ai_start, beep, dummy, chng_tps, set_attr, open_test, show_param, delay_sec

### Parameter Rules:
- `EMPTY` = skip (null parameter)
- `$xxxx` = hex value (pass as-is)
- `A-Jx/yy` = pin reference
- Variable names (MEASURED, RESULT-END, OFFSET1, etc.) = OTM variable references
- `TOL ±` in comp_param = tolerance type marker
- `-` in TST_YAHAB = write direction

Output the results in a clear, structured format that can be followed step-by-step when configuring the test in the OTM GUI.
