# slave_command_handshake - phase 6.5 - S38 flow C - analog_v1 - software_checked

## Use cases
SCADA command handshake, duplicate CmdSeq protection, and heartbeat monitoring. Training/simulation rig and Modbus slave/server lesson, with SCADA/HMI as the master. A new CmdSeq issues one command. Stop is always accepted. Start is accepted only when there is no Fault and LocalStopOK is TRUE. Master loss after 3 s, depending on StopOnLoss.

## Variables and FX3U mapping
| Variable | Type | Role | FX3U example |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| LocalStopOK | BOOL | input | X001 |
| Fault | BOOL | input | X002 |
| StopOnLoss | BOOL | input | X003 |
| CmdCode | INT | input | D0 |
| CmdSeq | INT | input | D1 |
| Heartbeat | INT | input | D2 |
| Running | BOOL | output | Y000 |
| MasterLost | BOOL | output | Y001 |
| ResetFaultPulse | BOOL | output | Y002 |
| AckSeq | INT | output | D3 |
| CmdResult | INT | output | D4 |
| PrevSeq | INT | internal | D5 |
| PrevHeartbeat | INT | internal | D6 |
| NewCommand | BOOL | internal | M0 |
| NewHeartbeat | BOOL | internal | M1 |
| Activity | BOOL | internal | M2 |
| IsStart | BOOL | internal | M3 |
| IsStop | BOOL | internal | M4 |
| IsReset | BOOL | internal | M5 |
| ValidCode | BOOL | internal | M6 |
| StartAllowed | BOOL | internal | M7 |
| Blocked | BOOL | internal | M8 |
| Invalid | BOOL | internal | M9 |
| Watchdog | TON | instance | T0 |

FX3U addresses in the table are for the exporter and application-logic testing. They are not an actual slave configuration. INT occupies one D. Use only D0..D6999 and M0..M6999.

## Driver contract
CmdCode, CmdSeq, and Heartbeat are HR words written by the master. AckSeq and CmdResult are HR words read by the master. ResetFaultPulse is a one-scan pulse; Running retains its state. CmdCode=1 Start, 2 Stop, 3 ResetFault; other codes set CmdResult=1. Start is rejected with CmdResult=2. Initial Seq is 0, so the first command must use a seq different from 0. Seq may wrap as INT as long as it differs from the previous value. A Heartbeat change also refreshes the watchdog.

The server driver copies HR words to the input image before each scan, and writes outputs back to HR after the scan. Each master transaction executes sequentially, keeping the data image consistent. There is no `DrvReq` from the PLC because the PLC is the slave. In terms of timing, the written word is held until the next write, and the application does not use Done/Error. When the communication layer provides Done/Error, the driver must hold or capture the result for one scan and update the image accordingly. A lost connection does not automatically increment CmdSeq or Heartbeat. Use an atomic write transaction or the convention of writing CmdCode followed by CmdSeq. Outside this contract, an invalid command pair may be generated.

## Logic theo rung
- r1: NewCommand
- r2: NewHeartbeat
- r3: Activity
- r4: Watchdog
- r5: MasterLost
- r6: IsStart
- r7: IsStop
- r8: IsReset
- r9: ValidCode
- r10: StartAllowed
- r11: Blocked
- r12: Invalid
- r13: Running
- r14: Running
- r15: Running
- r16: ResetFaultPulse
- r17: AckSeq
- r18: CmdResult
- r19: CmdResult
- r20: CmdResult
- r21: PrevSeq
- r22: PrevHeartbeat

## Safety, assumptions and limitations
Enable FALSE blocks changes received from the master. Cold-start values are not retained. Model scan is 100 ms, and the application watchdog is 3000 ms from the last activity, with a maximum deviation of approximately one scan. The actual safe state must be handled in an independent control layer. Do not use the example directly on a real machine. Application result codes are separate from Modbus exceptions 01/02/03 (`f80d0d7132fd`, pp.47-48). Vendor limits must be verified for the specific CPU.

## Vendor-specific mapping
See [vendor_comm.md](vendor_comm.md). S7-1200 MB_SERVER for TCP or MB_COMM_LOAD/MB_SLAVE for RTU (`2858fe1bb0a9`, p.997, pp.1061-1063, pp.1070-1083); S7-200 SMART MBUS_INIT/MBUS_SLAVE (`e01b21f7169d`, p.494, p.500, p.503); FX5 MODBUS RTU/TCP devices (`59d55abddfe3`, p.540, p.550, pp.920-921). FX3U ADPRW is used as a master. Slave configuration needs verification. No CODESYS source in the repository.

## Files and regeneration
`program.ladder.json` is the source of truth. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated only by the exporter. `testcases.json` checks the scan model.

`python tools/ladder_ir.py export 30_templates/G05_comm/slave_command_handshake/program.ladder.json --out 30_templates/G05_comm/slave_command_handshake`

## Testing
Verify normal operation, faults, recovery, boundaries, Enable off, and invariants through ST/IL. Verification level is `software_checked`. Not yet imported/built in an IDE or run on a real PLC.
