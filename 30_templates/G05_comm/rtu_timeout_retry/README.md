# rtu_timeout_retry - phase 6.5 - S38 flow A - analog_v1 - software_checked

**RTU master: watchdog timeout and three retries**

## Use cases

Read transaction with one slave over RS-485, 500 ms watchdog, maximum three total attempts (the initial attempt and two retries) before latching `CommFault`. Training/simulation rig only. Do not connect real equipment.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `Ack` | BOOL | input | `X001` |
| `DrvBusy` | BOOL | input | `X002` |
| `DrvDone` | BOOL | input | `X003` |
| `DrvError` | BOOL | input | `X004` |
| `DrvErrCode` | INT | input | `D0` |
| `ReadWord` | INT | input | `D1` |
| `DrvReq` | BOOL | output | `Y000` |
| `CommFault` | BOOL | output | `Y001` |
| `DataValid` | BOOL | output | `Y002` |
| `DriverFailure` | BOOL | output | `Y003` |
| `AppTimeout` | BOOL | output | `Y004` |
| `ReqIndex` | INT | output | `D2` |
| `FailureCount` | INT | output | `D3` |
| `DriverErrorCount` | INT | output | `D4` |
| `TimeoutCount` | INT | output | `D5` |
| `LastErrCode` | INT | output | `D6` |
| `LastFailure` | INT | output | `D7` |
| `Active` | BOOL | internal | `M0` |
| `Gap` | BOOL | internal | `M1` |
| `Good` | BOOL | internal | `M2` |
| `Bad` | BOOL | internal | `M3` |
| `TimedOut` | BOOL | internal | `M4` |
| `FailEvent` | BOOL | internal | `M5` |
| `Complete` | BOOL | internal | `M6` |
| `Recovered` | BOOL | internal | `M7` |
| `Trip` | BOOL | internal | `M8` |
| `Watchdog` | TON | instance | `T0` |
| `GapTimer` | TON | instance | `T1` |
| `Attempts` | CTU | instance | `C0` |

`INT` data registers are 16-bit words, one D/variable. Input variables are the result image from the driver, not hard-mapped to analog modules. `DrvErrCode` is an application-defined error code, not a direct cast from the vendor STATUS WORD.

## Driver contract

Single driver, **one request at a time**. `DrvReq` **remains TRUE** while Active and returns to FALSE in the scan that receives completion or when Enable is FALSE. The driver accepts a new request on the rising edge of Req, locks `ReqIndex` and the data when it is received, and keeps `DrvBusy` TRUE while processing. `DrvDone` or `DrvError` is a **one-scan pulse**, mutually exclusive, and appears only after the request has been accepted. Do not hold the completion pulse after lowering Req. The driver must support abort or release the transaction when Enable is FALSE and accept a request only after Busy is FALSE. The post-completion gap is 200 ms TON. Inputs are updated at the start of the scan and all outputs at the end. If the driver returns Done and Error simultaneously, the logic prioritizes Error, but this violates the contract and must be handled in the adapter.

## Logic theo rung

The `Watchdog` TON 500 ms runs only while Active and neither Done nor Error is set. `Bad` and `TimedOut` generate separate pulses, and `FailEvent` uses CTU preset 3. `Trip` latches CommFault on the third failure. Total and per-type errors are counted using saturating INT counters up to 32767. Success resets CTU and marks Recovered. Ack clears CommFault only after Good has occurred following Trip (Ack before Good is insufficient). After Trip, continue polling for recovery through Gap 200 ms. The user can Ack after a successful probe. Enable FALSE lowers Req and resets the timer while retaining CommFault and the error counters.

## Safety, assumptions and limitations

Ladder-IR contains no communication functionality. CRC, parity, t3.5, port response timeout, lower-layer retransmission, and write-command duplicate suppression belong to the driver. The 200 ms TON is an application interval, longer than t3.5 in the example, but does not prove actual RTU timing. The driver must ensure t3.5 silence according to baud rate and turnaround for broadcast (`85a91e278b26` pp.10,13). No broadcast is used here. Outputs are a logic model. Test with a 100 ms scan and non-retentive cold start. Select a timeout long enough for the driver and slave outside the training rig.

## Vendor-specific mapping

`vendor_comm.md` contains a vendor pin/source table and illustrative snippets for FX3U ADPRW (`2276624772d5` pp.726–729), FX5 ADPRW (`31932c6bc71b` pp.1113–1115), and S7-1200 MB_COMM_LOAD + MB_MASTER (`2858fe1bb0a9` pp.1070–1074). **No CODESYS source is available in the repository**, so check the Modbus library on the target.

## Files and regeneration

`program.ladder.json` is the source of truth, and `testcases.json` contains the tests. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are generated automatically and must not be edited manually.

```powershell
python tools/ladder_ir.py export 30_templates/G05_comm/rtu_timeout_retry/program.ladder.json --out 30_templates/G05_comm/rtu_timeout_retry
```

## Testing

4 sequences: 3 failures, timeout, recovery + Ack, disable during a transaction, Done priority, and counter boundary. `testcases.json` includes invariants that check Req/Enable safety, index ranges and validity, and counters. Rated `software_checked`. Not yet built in a PLC IDE or on hardware.

## Sources reviewed (PDF pages, 1-based)

`85a91e278b26` pp.7–8,10,13; `f80d0d7132fd` pp.47–48; `2276624772d5` pp.726–729; `31932c6bc71b` pp.1113–1115; `59d55abddfe3` p.540; `2858fe1bb0a9` pp.1070–1076. Polling, retry, and Ack policies are internal design choices.
