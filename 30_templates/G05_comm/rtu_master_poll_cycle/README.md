# rtu_master_poll_cycle - phase 6.5 - S38 flow A - analog_v1 - software_checked

**RTU master: three-request round-robin polling**

## Use cases

Three sequential requests on one RS-485 line, e.g. poll slave 1 FC03, slave 2 FC04, and write a setpoint to slave 3 FC06. `ReqIndex` is the logical slot 1..3, and the driver maps the slot to the configured address/FC. Training-rig example, do not connect real devices.

## Variables and FX3U mapping

| Variable | Type | Role | FX3U example |
|---|---|---|---|
| `Enable` | BOOL | input | `X000` |
| `DrvBusy` | BOOL | input | `X001` |
| `DrvDone` | BOOL | input | `X002` |
| `DrvError` | BOOL | input | `X003` |
| `DrvErrCode` | INT | input | `D0` |
| `ReadWord1` | INT | input | `D1` |
| `ReadWord2` | INT | input | `D2` |
| `Setpoint` | INT | input | `D3` |
| `DrvReq` | BOOL | output | `Y000` |
| `DataValid_1` | BOOL | output | `Y001` |
| `DataValid_2` | BOOL | output | `Y002` |
| `DataValid_3` | BOOL | output | `Y003` |
| `ReqIndex` | INT | output | `D4` |
| `WriteWord` | INT | output | `D5` |
| `NextIndex` | INT | internal | `D6` |
| `Active` | BOOL | internal | `M0` |
| `Gap` | BOOL | internal | `M1` |
| `Complete` | BOOL | internal | `M2` |
| `Good` | BOOL | internal | `M3` |
| `Bad` | BOOL | internal | `M4` |
| `GapReady` | BOOL | internal | `M5` |
| `GapTimer` | TON | instance | `T0` |

`INT` data registers are 16-bit words, one D/variable. Input variables are the result image from the driver, not hard-mapped to analog modules. `DrvErrCode` is an application-defined error code, not a direct cast from the vendor STATUS WORD.

## Driver contract

Single driver, **one request at a time**. `DrvReq` **remains TRUE** while Active and returns to FALSE in the scan that receives completion or when Enable is FALSE. The driver accepts a new request on the rising edge of Req, locks `ReqIndex` and the data when it is received, and keeps `DrvBusy` TRUE while processing. `DrvDone` or `DrvError` is a **one-scan pulse**, mutually exclusive, and appears only after the request has been accepted. Do not hold the completion pulse after lowering Req. The driver must support abort or release the transaction when Enable is FALSE and accept a request only after Busy is FALSE. The post-completion gap is 200 ms TON. Inputs are updated at the start of the scan and all outputs at the end. If the driver returns Done and Error simultaneously, the logic prioritizes Error, but this violates the contract and must be handled in the adapter.

## Logic theo rung

`Good`/`Bad` are captured while Active, and Done prioritizes error when both are TRUE. Each slot's `DataValid_n` is set on Good and cleared on Bad. `NextIndex` is calculated before updating `ReqIndex` to prevent multiple advances in one scan. Complete lowers Active and starts Gap in the 200 ms TON. The next slot is issued only after Gap expires. Disable cancels Req, resets the index to 1, and clears valid and gap. `WriteWord` is captured from Setpoint when slot 3 is selected.

## Safety, assumptions and limitations

Ladder-IR contains no communication functionality. CRC, parity, t3.5, port response timeout, lower-layer retransmission, and write-command duplicate suppression belong to the driver. The 200 ms TON is an application interval, longer than t3.5 in the example, but does not prove actual RTU timing. The driver must ensure t3.5 silence according to baud rate and turnaround for broadcast (`85a91e278b26` pp.10,13). No broadcast is used here. Outputs are a logic model. Test with a 100 ms scan and non-retentive cold start. Select a timeout long enough for the driver and slave outside the training rig.

## Vendor-specific mapping

`vendor_comm.md` contains a vendor pin/source table and illustrative snippets for FX3U ADPRW (`2276624772d5` pp.726–729), FX5 ADPRW (`31932c6bc71b` pp.1113–1115), and S7-1200 MB_COMM_LOAD + MB_MASTER (`2858fe1bb0a9` pp.1070–1074). **No CODESYS source is available in the repository**, so check the Modbus library on the target.

## Files and regeneration

`program.ladder.json` is the source of truth, and `testcases.json` contains the tests. `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are generated automatically and must not be edited manually.

```powershell
python tools/ladder_ir.py export 30_templates/G05_comm/rtu_master_poll_cycle/program.ladder.json --out 30_templates/G05_comm/rtu_master_poll_cycle
```

## Testing

3 sequences: cycle through 3 slots, driver error and success, disable/busy, and negative INT boundary. `testcases.json` contains invariants that check Req/Enable safety, index range and validity, and counters. Assessment `software_checked`, not built in a PLC IDE or on hardware.

## Sources reviewed (PDF pages, 1-based)

`85a91e278b26` pp.7–8,10,13; `f80d0d7132fd` pp.47–48; `2276624772d5` pp.726–729; `31932c6bc71b` pp.1113–1115; `59d55abddfe3` p.540; `2858fe1bb0a9` pp.1070–1076. Polling, retry, and Ack policies are internal design choices.
