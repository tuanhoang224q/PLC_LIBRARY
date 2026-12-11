# slave_setpoint_status - phase 6.5 - S38 flow C - analog_v1 - software_checked

## Use cases
Validate the setpoint range and encode status for SCADA. Training/simulation rig and Modbus slave/server lesson, with SCADA/HMI as the master. SP updates only when Enable and Remote are TRUE and 0 <= SpRequest <= 1000. Any rejected request sets SpReject and retains the previous SpApplied value.

## Variables and FX3U mapping
| Variable | Type | Role | FX3U example |
|---|---|---|---|
| Enable | BOOL | input | X000 |
| Remote | BOOL | input | X001 |
| Running | BOOL | input | X002 |
| Fault | BOOL | input | X003 |
| SpRequest | INT | input | D0 |
| SpApplied | INT | output | D1 |
| StatusWord | INT | output | D2 |
| SpReject | BOOL | output | Y000 |
| InRange | BOOL | internal | M0 |
| Accept | BOOL | internal | M1 |
| RejectRange | BOOL | internal | M2 |
| RejectLocal | BOOL | internal | M3 |

FX3U addresses in the table are for the exporter and application-logic testing. They are not an actual slave configuration. INT occupies one D. Use only D0..D6999 and M0..M6999.

## Driver contract
Setpoint range 0..1000 is an illustrative engineering-unit range, not the module default range. StatusWord = Running*1 + Fault*2 + Remote*4 + SpReject*8 when Enable is TRUE, otherwise 0. SpReject indicates why the value was rejected in the current scan. It clears automatically when the value is valid or Enable is off. No duplicate-command handshake is used because applying an SP is an idempotent assignment.

The server driver copies HR words to the input image before each scan, and writes outputs back to HR after the scan. Each master transaction executes sequentially, keeping the data image consistent. There is no `DrvReq` from the PLC because the PLC is the slave. In terms of timing, the written word is held until the next write, and the application does not use Done/Error. When the communication layer provides Done/Error, the driver must hold or capture the result for one scan and update the image accordingly. A lost connection does not automatically increment CmdSeq or Heartbeat. Use an atomic write transaction or the convention of writing CmdCode followed by CmdSeq. Outside this contract, an invalid command pair may be generated.

## Logic theo rung
- r1: InRange
- r2: Accept
- r3: RejectRange
- r4: RejectLocal
- r5: SpReject
- r6: SpApplied
- r7: StatusWord
- r8: Running status, weight 1
- r9: Fault status, weight 2
- r10: Remote status, weight 4
- r11: SpReject status, weight 8

## Safety, assumptions and limitations
Enable FALSE blocks changes received from the master. Cold-start values are not retained. Model scan is 100 ms, and the application watchdog is 3000 ms from the last activity, with a maximum deviation of approximately one scan. The actual safe state must be handled in an independent control layer. Do not use the example directly on a real machine. Application result codes are separate from Modbus exceptions 01/02/03 (`f80d0d7132fd`, pp.47-48). Vendor limits must be verified for the specific CPU.

## Vendor-specific mapping
See [vendor_comm.md](vendor_comm.md). S7-1200 MB_SERVER for TCP or MB_COMM_LOAD/MB_SLAVE for RTU (`2858fe1bb0a9`, p.997, pp.1061-1063, pp.1070-1083); S7-200 SMART MBUS_INIT/MBUS_SLAVE (`e01b21f7169d`, p.494, p.500, p.503); FX5 MODBUS RTU/TCP devices (`59d55abddfe3`, p.540, p.550, pp.920-921). FX3U ADPRW is used as a master. Slave configuration needs verification. No CODESYS source in the repository.

## Files and regeneration
`program.ladder.json` is the source of truth. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated only by the exporter. `testcases.json` checks the scan model.

`python tools/ladder_ir.py export 30_templates/G05_comm/slave_setpoint_status/program.ladder.json --out 30_templates/G05_comm/slave_setpoint_status`

## Testing
Verify normal operation, faults, recovery, boundaries, Enable off, and invariants through ST/IL. Verification level is `software_checked`. Not yet imported/built in an IDE or run on a real PLC.
