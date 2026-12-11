# meter_dint_word_order - phase 6.5 - S38 flow D - analog_v1 - software_checked

## Use cases

A test-bench example that reads two consecutive holding registers from an electricity meter using Modbus RTU FC03 through a simulated driver, combines them into a signed 32-bit DINT counter, selects the word order, and converts using `EnergyKWh = EnergyCount * 0.01`. The 0.01 kWh/count factor is an example assumption only. Check the manual for the exact meter model before applying it. The registers and station address must also be taken from the device manual.

## Variables and FX3U mapping

| Variable | Type/role | FX3U example | Meaning |
|---|---|---|---|
| Enable, WordSwap | BOOL input | X000, X001 | Enables processing and swaps word order |
| DrvDone, DrvError, DrvBusy | BOOL input | X002–X004 | Driver result and status |
| RegHi, RegLo, DrvErrCode | INT input | D0–D2 | First/second word and driver error |
| DrvReq | BOOL output | Y000 | Pulse requesting a read of 2 holding registers |
| Stale, CommFault, CounterRollback, Valid | BOOL output | Y001–Y004 | Flags for stale data, communication fault, counter decrease, and valid sample received |
| DonePulse, DonePrev, ReqPrev, Accept | BOOL internal | M1–M4 | Edge capture, prevent consecutive triggering, allow update |
| HiWord, LoWord | INT internal | D3, D4 | High-/low-weight word after WordSwap |
| Hi32, Lo32, UnsignedLo, HiShift, Candidate | DINT internal | D6, D8, D10, D12, D14 | Intermediate values for combining words |
| EnergyCount | DINT output | D16–D17 | Most recently accepted counter value |
| CountReal, EnergyKWh | REAL | D18–D19, D20–D21 | Counter converted to REAL, output kWh |
| StaleTimer | TON instance | T0 | 2000 ms timer since the most recent Done |

The `Y` addresses for flags and Req are test mappings and do not require hardware I/O. Each DINT/REAL pair occupies two registers and remains entirely within D0–D6999. Variables are initialized on cold start. Data retained across power loss is not simulated.

## Driver contract

`DrvReq` emits a **one-scan pulse** when `Enable` is TRUE and `DrvBusy/DrvDone/DrvError` are FALSE. The driver starts a transaction on the rising edge of Req and accepts a request for **FC03, quantity 2, at one externally configured start address**. Only one request may be active. The driver asserts `DrvBusy` during transmission and returns either a `DrvDone` or `DrvError` pulse for **exactly one scan**. The two flags are never asserted simultaneously. `RegHi` is the word at the lower address, and `RegLo` is the next word. The driver updates these two variables atomically and keeps them stable on the `DrvDone` scan. On error, retain the previous data. `DrvErrCode` is an abstract driver code read by the integration layer. The driver is responsible for timeout, retry, CRC, big-endian decoding within each register, addressing, and transaction completion. When `Enable` is lost, the application layer issues no new commands. The driver manages any transaction already in progress.

The driver must set `DrvDone` to FALSE for at least one scan between two completions. The same applies to `DrvError`. `DrvReq` is not emitted while `DrvBusy`/`DrvDone`/`DrvError` is TRUE. If the driver sets Busy FALSE before it starts processing Req, the application may issue the request again after one idle scan. The driver must accept the rising edge when ready or hold Busy as appropriate. To prevent request bursts, the integration layer must regulate the polling interval or keep Busy asserted until the next read is desired. The IR contains no polling-rate configuration.

## Logic theo rung

The first rung emits Req when the communication line is idle, then stores `ReqPrev`. It generates `DonePulse = Enable AND DrvDone AND NOT DonePrev AND NOT DrvError` before storing `DonePrev`. `CommFault` is set on `DrvError` and reset after successful completion. TON 2 s runs when `Enable AND NOT DonePulse`. `Stale` is TRUE when no valid sample has been received, Enable is disabled, or the timer reaches 2 s.

On each `DonePulse`, select `HiWord = RegHi`, `LoWord = RegLo` when `WordSwap=FALSE`. Swap them when TRUE. Convert using `INT_TO_DINT`, calculate `HiShift = Hi32 * 65536`, `UnsignedLo = Lo32 + 65536` when `LoWord < 0`, then `Candidate = HiShift + UnsignedLo`. DINT integers follow 32-bit two's-complement wraparound, so a negative high word and DINT extrema still produce the correct bit pattern. No bit-level processing of the word is performed.

The application accepts the first value, including a negative value for bit-pattern verification. Subsequent values are accepted only when `Candidate >= EnergyCount`. On a decrease, set and retain the `CounterRollback` flag and keep the previous `EnergyCount`/`EnergyKWh` values. Clear the flag when the next accepted read arrives. `Valid` is asserted after the first successfully accepted read. Only `Accept` updates kWh using `DINT_TO_REAL` and `MUL 0.01`.

## Safety, assumptions and limitations

The application assumes a **signed, monotonically increasing DINT counter that does not reset/wrap**. A negative input is valid at the bit level, but its meaning must be checked on the actual meter. A lower reading may indicate a reset, scale change, or counter rollover. The application deliberately retains the previous value and requires the operator or higher-level logic to handle the condition. It does not automatically adjust the offset. Changing `WordSwap` between reads may trigger rollback detection. Combining the 32-bit value from a single sample is the driver's responsibility. Do not read the two registers with two separate requests. Consistent snapshot capability inside the meter must be checked for the model. `Stale` reflects the time since `Done`, including when Done contains a rollback. Therefore, also check `CounterRollback` and `CommFault`. `Enable=FALSE` does not discard the last value. `Stale=TRUE`.

REAL float32 has finite precision near the DINT extremes, so large kWh values may have rounding errors. Do not issue commands to real equipment.

## Vendor-specific mapping

See details in [vendor_comm.md](vendor_comm.md). FX3U via FX3U-485ADP-MB/ADPRW requires cross-checking the CPU, module, and status pins. FX5 has ADPRW. S7-1200 uses `MB_COMM_LOAD` and `MB_MASTER`. No source for CODESYS Modbus FBs is available in the repository. Check the library name and API in the specific project.

## Files and regeneration

`program.ladder.json` is the authoritative source, and `testcases.json` is the scan test suite. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, `siemens_lad.md` are generated using:

```powershell
python tools/ladder_ir.py export 30_templates/G05_comm/meter_dint_word_order/program.ladder.json --out 30_templates/G05_comm/meter_dint_word_order
```

## Testing

100 ms scan simulation. Check negative words -1/0xFFFF and -32768/0x8000, negative high word, DINT MIN/MAX, WordSwap reversal, no update when Done is missing, rollback rejection, error/timeout reporting, recovery, Enable disabled, and Done edge detection. The invariants verify that Req is not emitted while Busy/Done/Error is active and the rollback flag is set only when valid data is available. The `software_checked` level confirms IR simulation and XML validation only. It has not been imported/built in an IDE or measured on a PLC.

## Sources reviewed (PDF pages, 1-based)

- `f80d0d7132fd`, pp.5–7, 11, 15–16: 16-bit register model, big-endian by byte, PDU addressing, FC03. The order of the two **words** in a DINT is not specified by the protocol.
- `33e7897fdc8f`, pp.28–29: FX5 ladder meter example using ADPRW, read buffer and completion flag, example word-combination operation. The scan image must be checked directly during integration.
- `31932c6bc71b`, pp.1113–1115: FX5 ADPRW with six/eight operands, d2 areas and limits.
- `2858fe1bb0a9`, pp.1070–1077: `MB_COMM_LOAD`, `MB_MASTER` configuration, one-scan `DONE/ERROR`, RTU parameters.
- `42ccf0ec3a21`, pp.251–253, 273–279, 338–339: MOV/DMOV, DINT arithmetic, type conversion.

