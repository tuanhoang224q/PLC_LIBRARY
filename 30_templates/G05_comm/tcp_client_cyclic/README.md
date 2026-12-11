# tcp_client_cyclic - phase 6.5 - S38 flow B - analog_v1 - software_checked

## Use cases
Simulate a client that reads one Modbus TCP holding-register block every 500 ms. `DrvData` is one representative word from the read block, and `AppData` accepts the value only on the rising edge of `DrvDone`. The actual word count and address are configured in the driver. There is no TCP instruction in Ladder-IR.

## Variables and FX3U mapping
`Enable`/`Connected`/`DrvBusy`/`DrvDone`/`DrvError` are BOOL X inputs. `ConnReq`, `DisconnectReq`, `DrvReq`, `LinkFault` are BOOL Y outputs. `DrvData`, `DrvErrCode` are INT D inputs. `AppData`, `LastError` are INT D outputs. `ErrorStreak` is an internal INT in D. `CycleTimer` maps to T0. Edge and reset bits map to M. Detailed addresses are taken from `bindings.mitsubishi_fx3u` in the JSON. Use only D0–D6999 and M0–M6999. X/Y/D pins represent the driver data image and are not physical wiring.

## Driver contract
`ConnReq=TRUE` requests a connection, and `DisconnectReq=TRUE` requests disconnection. Disconnection takes priority when `Enable=FALSE`. The driver reports `Connected` according to the actual state. `DrvReq` is a **one-scan pulse**. The driver captures the command only when not Busy and executes one transaction at a time. `DrvBusy` is TRUE during processing. `DrvDone` or `DrvError` is TRUE for exactly **one scan** on completion, and they are mutually exclusive. `DrvErrCode` is reliable only during the `DrvError` scan. `DrvData` is valid during the `DrvDone` scan. The driver must preserve the snapshot intact during that scan. The external system outside IR must ensure the response is not lost between task cycles. The communication-layer timeout is converted by the driver to `DrvError`.

## Logic theo rung
R1–R2 hold the connection or disconnection request according to Enable. R3–R5 create a TON 500 ms cycle, release the timer for one scan, and pulse the read request when Connected and not Busy. R6–R9 detect Done/Error edges using previous-scan memory. R10 copies data only when Done. R11–R14 count consecutive errors up to 3, record the error code, and clear the counter when Done or Enable is off. R15 asserts `LinkFault` when 3 errors are reached.

## Safety, assumptions and limitations
`ErrorStreak` always stays between 0 and 3. Do not issue `DrvReq` together with `DisconnectReq`. `LinkFault` is a monitoring signal only. The driver is responsible for connection timeout, retry, multi-word block data, error codes, and duplicate-request protection. The application holds one illustrative word only. If `DrvBusy` coincides with the TON pulse, that cycle is skipped and retried in the next cycle. Do not control a real machine. INT variables receive 16-bit words using signed interpretation in this exercise. Model scan is 100 ms. Cold-start values are not retained.

## Vendor-specific mapping
See [vendor_comm.md](vendor_comm.md). S7-1200 provides `MB_CLIENT` with REQ, DISCONNECT, DONE, BUSY, ERROR, STATUS, and a buffer. FX5 provides FB `M+FX5UCPU-EN_ModbusTcp_ClientRead`. An adapter must recreate the pulse contract. FX3U ADPRW is an RTU approach via a serial adapter, not equivalent to a TCP client. No CODESYS Modbus source in the repository.

## Files and regeneration
Source of truth is `program.ladder.json` and `testcases.json`. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated using `python tools/ladder_ir.py export 30_templates/G05_comm/tcp_client_cyclic/program.ladder.json --out 30_templates/G05_comm/tcp_client_cyclic`.

## Testing
`python tools/ladder_ir.py validate ...`; `python tools/evaluate_templates.py --group G05_comm --only tcp_client_cyclic --no-report`; XSD via `tools/evaluate_ladder_xml.ps1`. Tests cover connection, data on Done, consecutive/saturated errors, recovery, Busy, Enable off, level-held error pulse, and invariants. Verification level is software_checked. Build in the IDE and verify the driver on the target device before integration.
