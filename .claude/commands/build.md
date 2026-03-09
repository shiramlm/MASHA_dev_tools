Build the MASHA_Wrapper project in Release configuration.

Run:
```
dotnet build MASHA_Wrapper/MASHA_Wrapper.csproj -c Release
```

After the build:
1. Report success/failure and any errors (CS1591 XML comment warnings are expected - ignore them)
2. List the DLLs in the output directory: `MASHA_Wrapper/bin/Release/net48/`
3. Confirm that driver DLLs (BK5490C_DMM_Driver.dll, ITECH2700_Driver.dll, BK2565_SCOPE_Driver.dll) and VISA DLLs are present alongside MASHA_Wrapper.dll

IMPORTANT: Driver projects under OTM_Drivers/ are standalone and are NOT compiled here. MASHA_Wrapper references their pre-built DLLs via HintPath.
