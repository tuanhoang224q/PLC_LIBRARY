# comm_heartbeat - phase 6.5 - S38 flow B - analog_v1 - software_checked

## Use cases
Modbus application heartbeat model. The PLC increments `TxHeartbeat` every TON 1 s cycle, from 0 to 1000 and then wraps to 0. The driver reads `PeerHb` and asserts `DrvDone` only when a valid snapshot is available. If the peer does not change for 3 s, `LinkLost` and `SafeStateReq` are both asserted, requesting the application logic to stop.

## Variables and FX3U mapping
`Enable`, `DrvBusy`, `DrvDone`, `DrvError` are BOOL X inputs, and `PeerHb` is an INT D input. `DrvReq`, `LinkLost`, `SafeStateReq` are BOOL Y outputs, and `TxHeartbeat` is an INT D output. `LastPeer` is INT D, and the `TickReset`, `PeerChanged`, `PeerValid` flags are internal BOOL M. `TickTimer` is T0 and `WatchTimer` is T1. Detailed addresses are in the JSON. Only the standard FX3U ranges D0–D6999 and M0–M6999 are used.

## Driver contract
`DrvReq` is a **one-scan pulse** indicating that the driver should perform the `TxHeartbeat` write and peer heartbeat read sequence, with **one Modbus request on the communication line at a time**. The driver may perform two sequential transactions in one overall cycle. `DrvBusy` is TRUE while running, `DrvDone` is TRUE for one scan after a successful read, and `DrvError` is TRUE for one scan if any part fails. Done/Error are mutually exclusive. `PeerHb` is stable on the Done scan. Do not update `LastPeer` on an error. Assume the application and driver have been configured with the correct holding-register address. The driver is responsible for timeout and retry. A pulse received while Busy is ignored until the next cycle.

## Logic theo rung
R1–R3 generate a 1 s pulse and check Busy. R4–R5 increment and wrap the INT at the 1000 threshold. R6 compares the new heartbeat only on Done and accepts the first valid sample as the baseline. R7 stores `LastPeer`. R8–R9 manage `PeerValid` according to Enable. R10 runs TON 3 s when a valid sample exists and no change occurs. R11–R12 assert `LinkLost` and `SafeStateReq`.

## Safety, assumptions and limitations
`TxHeartbeat` is in 0..1000, avoiding INT overflow. `SafeStateReq` only requests that the application control layer transition to a safe state. It does not control actuators. When Enable is disabled, the timeout and stop flags are cleared, and the TX counter retains its value. The next valid read after re-enabling establishes the baseline. If the first Done never occurs, the watchdog is not activated. The driver must monitor initialization timeout, and the integrated application must account for the no-sample state (`PeerValid=FALSE`). Scan simulation at 100 ms is for learning only.

## Vendor-specific mapping
See [vendor_comm.md](vendor_comm.md). For S7-1200, configure `MB_CLIENT` for sequential write and read transactions, using `REQ`, `DONE`, `ERROR`, `BUSY`. FX5 uses the corresponding client read FB and write configuration in the project. The specific write instruction must be checked against the manual. FX3U ADPRW over RS-485 is applicable only to Modbus RTU. No CODESYS Modbus source is available in the repository.

## Files and regeneration
The authoritative sources are `program.ladder.json` and `testcases.json`. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated using `python tools/ladder_ir.py export 30_templates/G05_comm/comm_heartbeat/program.ladder.json --out 30_templates/G05_comm/comm_heartbeat`.

## Testing
Validate, export, evaluate_templates, and PLCopen XSD according to the G05 process. Tests cover cycle timing, Busy, unchanged values, read errors, recovery, Enable disabled, and safety invariants. Software_checked confirms only the logic model and does not validate a real PLC.
