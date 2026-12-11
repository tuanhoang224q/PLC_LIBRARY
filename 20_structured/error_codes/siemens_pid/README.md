# Siemens PID ErrorBits

Source `8a53125452ab`. Each value row in the ErrorBits table has a separate record for each block. The `0000_0000` row means no error and has severity `info`.

| Block | Value count | Error code count | ErrorBits table pages |
|---|---:|---:|---|
| PID_Compact | 16 | 15 | 277–279 |
| PID_3Step | 18 | 17 | 336–338 |
| PID_Temp | 23 | 22 | 422–424 |

ErrorBits can combine multiple bits. Warning is a separate tag and is summarized in the instruction records.

For PID_Temp `0002_0000`, the ErrorBits table (p. 424) lists both `Config.Output.Heat.PidLowerLimit` and `Config.Output.Cool.PidUpperLimit`. The ActivateRecoverMode table (p. 426) lists only `Config.Output.Heat.PidLowerLimit`. The record retains both citations.
