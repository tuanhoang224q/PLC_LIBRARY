# Siemens PID on S7-1200/S7-1500

Source: SIMATIC S7-1200/S7-1500 PID Control Function Manual (`8a53125452ab`). Pages below are physical PDF page numbers, starting at 1.

| Block | Section scope | Extracted pages | Parameter table | Compatibility |
|---|---|---|---|---|
| PID_Compact V2/V3 | 11.1, pp. 245–304 | 245–289 | 261–263 | 249 |
| PID_3Step V2 | 11.2, pp. 305–368 | 305–340 | 319–322 | 307 |
| PID_Temp | 11.3, pp. 369–430 | 369–430 | 383–386 | 370 |

- Excluded PID_Compact V1 (11.1.5, pp. 290–304).
- Excluded PID_3Step V1 (11.2.5, pp. 341–368).
- Only static tags that affect configuration and behavior are summarized. PID_Temp V2 DisableHeating is in the static-tag table (p. 390).
- Commissioning and tuning procedures through the TIA Portal UI are excluded. The records still summarize the Pretuning and Fine tuning modes.
- PID basic functions and functions 11.5–11.12 belong to a later package.
- PID_Temp describes Gain = 0 differently in the static-tag table and the Warning table (pp. 410, 413, 427).
- PID_Compact separately describes handling of an invalid ManualValue on p. 278, while the ActivateRecoverMode section on p. 280 states that this tag has no effect in Manual mode.
- Examples have been cross-checked against the manual but have not been compiled in TIA Portal or run on a PLC. The PID_Compact SCL example restates Network 1 using connections confirmed in the text.
