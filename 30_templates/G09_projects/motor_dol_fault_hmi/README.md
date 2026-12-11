# Three-phase direct-on-line motor starting, faults and HMI

`motor_dol_fault_hmi` · phase 6.9 · `analog_v1` · `software_checked`

## Use cases

Single-contactor DOL training rig, local or HMI control, feedback and protection monitoring. Based on the `pump_duty_standby`, `step_sequence`, `start_count_maintenance` templates and the `Project_03_Motor_Control` project description (MIT).

## Variables and mapping

| Variable | FX3U | S7-1200 | Meaning |
|---|---|---|---|
| EStopOK | X000 | I0.0 | Emergency stop healthy |
| StopOK | X001 | I0.1 | Stop healthy |
| StartPB | X002 | I0.2 | Local Start |
| ResetPB | X003 | I0.3 | Fault reset |
| RemoteSelect | X004 | I0.4 | Select Remote |
| OverloadOK | X005 | I0.5 | Overload protection healthy |
| KM_Feedback | X006 | I0.6 | KM auxiliary contact |
| HighTemp | X007 | I1.1 | Overtemperature |
| HMI_Start | X010 | M1.2 | HMI Start pulse |
| HMI_Stop | X011 | M1.3 | HMI Stop pulse |
| KM_Cmd | Y000 | Q0.0 | Contactor command |
| RunLamp | Y003 | Q0.3 | Green lamp |
| StopLamp | Y004 | Q0.4 | Red lamp |
| AlarmLamp | Y005 | Q0.5 | Yellow lamp |
| MasterEnable | M0 | M0.0 | Logic enable |
| FaultOverload | M1 | M0.1 | Overload fault |
| FaultTemp | M2 | M0.2 | Temperature fault |
| FaultFeedback | M3 | M0.3 | Feedback fault |
| Fault | M4 | M0.4 | Combined fault |
| RunRequest | M5 | M0.5 | Run request |
| Remote | M6 | M0.6 | Remote authority |
| FaultEStop | M7 | M0.7 | Emergency stop fault |
| Ready | M8 | M2.0 | Ready |
| Running | M9 | M2.1 | Command and feedback both ON |
| StartArmed | M10 | M2.2 | Start release observed |
| LocalRise | M11 | M2.3 | Local Start edge |
| RemoteRise | M12 | M2.4 | HMI Start edge |
| ResetRise | M13 | M2.5 | Reset edge |
| ModeChanged | M14 | M2.6 | Mode change |
| StopRequest | M15 | M2.7 | Stop request |
| ResetAllowed | M16 | M3.0 | Valid Reset |
| NewStart | M17 | M3.1 | Command rising edge |
| PrevLocal | M18 | M3.2 | Local Start memory |
| PrevHMI | M19 | M3.3 | HMI Start memory |
| PrevReset | M20 | M3.4 | Reset memory |
| PrevMode | M21 | M3.5 | Mode memory |
| StartCount | D0 | MW12 | INT command activation count |
| PickupTimer | T0 | Separate TON instance | Pickup monitoring 1 s |
| DropoutTimer | T1 | Separate TON instance | Dropout monitoring 1 s |

X010/X011 are simulated inputs on the training rig. When connecting a real HMI, switch to separate command bits according to the vendor instructions; the additional S7 internal addresses are suggestions, check for conflicts in the target project.

## Operation and sequence

- After cold start, both Start signals must be OFF for at least one scan. When healthy, fault-free, with no stop request and KM released, Ready is ON.
- Local accepts the StartPB edge; Remote accepts the HMI_Start edge. HMI_Stop is authorized only in Remote. Loss of StopOK always stops operation. A mode change cancels operation and ignores a Start pulse in the same scan. Release Start and generate a new edge to restart.
- RunRequest is held by the previous KM command. Two independent TONs monitor mismatches between the run request and feedback. When the run request is ON but feedback is OFF or the request is OFF but feedback is ON continuously for 1 s, latch FaultFeedback and cut KM in the detection scan.
- Emergency stop, overload, temperature and feedback faults latch. A rising Reset edge is valid only when protections are healthy, both Start signals are OFF, the previous KM command is OFF and feedback is OFF. Holding Reset inhibits operation; a fault occurring after the Reset edge requires a new Reset edge.
- Running and the green lamp are ON only when both command and feedback are present. The red lamp is ON when both are OFF. The yellow lamp remains steadily ON during Fault. HMI reads Ready, Running, Fault, Remote; StartCount increments on the KM command edge, saturating at 99.

## Safety

MCR in this template is only a logic enable. Emergency stop, overload protection and energy isolation require independent hardwired circuits appropriate to the risk assessment; a standard PLC and KM feedback do not provide a certified safety function. Stop takes priority over Start. No automatic restart after power loss, stop or reset with Start held. Faults cannot be cleared while the contactor feedback indicates closure.

## Differences from the original

- Select single-contactor DOL as required, omit the star-delta sequence in the printed version.
- Replace 500 ms pickup monitoring with bidirectional 1 s monitoring; conditional reset instead of unconditional feedback fault clearing.
- Local/Remote authority, HMI pulses, stop priority, restart prevention and authority change handling are explicitly defined.
- Retain temperature protection and the main lamps; the yellow lamp remains steadily ON. Add HMI_Stop, Ready/Running and a command-edge counter; the source document describes counting but the printed version does not fully implement it.

## Assumptions

EStopOK, StopOK, OverloadOK signals are TRUE when healthy; HighTemp is TRUE on fault. HMI holds pulses long enough for the PLC to detect at least one scan and releases them before the next command. Do not write directly to the KM coil or status bits. All variables and counters are non-retentive across cold start. The counter counts command activations, including attempts when the contactor fails to close; it does not limit frequency. The model test scan is 100 ms, TON timing starts at the first scan with IN TRUE; dropout monitoring after cutoff due to pickup timeout may begin in the next scan. Actual timing depends on the PLC cycle and I/O delay.

## Tests

| Command | Result |
|---|---|
| `python tools/evaluate_templates.py --group G09_projects --only motor_dol_fault_hmi --no-report` | 45 checks passed (18 cases) |
| `python tools/plc_validate.py --template motor_dol_fault_hmi` | ok |
| `python tools/plc_lint.py 30_templates/G09_projects/motor_dol_fault_hmi/program.ladder.json` | 0 error, 0 warning |
| `python tools/mutate_templates.py --group G09_projects --only motor_dol_fault_hmi --all --targets ".*"` | 28/34 |

Case 18 (added during the S43 review) catches two previously surviving mutants: removing FaultTemp from Fault in r15 (AlarmLamp does not illuminate on overtemperature) and removing EStopOK from ResetAllowed in r07 (Reset clears FaultEStop for one scan before E-Stop recovers). The remaining six mutants are equivalent. The first four remove /FaultEStop, /FaultOverload, /FaultTemp, /FaultFeedback in r11: KM_Cmd is still blocked by MasterEnable in r18 in the same scan. The fifth removes MasterEnable in r17: RunRequest is already blocked by all fault bits. The sixth removes /KM_Cmd in r07: KM_Cmd TRUE means no latched fault, and ResetPB also clears RunRequest. These redundant interlocks are intentionally retained for rung readability.

## Sources

- `aa1f01fc1069`, PDF pp. 1-2, MIT source project.
- `42ccf0ec3a21`, pp. 90-103, 185-204, 273-276, 656-657, 867: FX3U.
- `31932c6bc71b`, pp. 55-56, 138-139, 200-201, 218-219: FX5.
- `2858fe1bb0a9`, pp. 81-91, 201-206, 214, 219-220: S7-1200.
- `63b123cc9026`, pp. 40-41: TON IEC.

## Limitations

Software-tested template, not yet compiled in a vendor IDE or run on a real PLC. Verify addresses, polarity, feedback times, non-retentive configuration and hardwired circuits before use on the training rig.
