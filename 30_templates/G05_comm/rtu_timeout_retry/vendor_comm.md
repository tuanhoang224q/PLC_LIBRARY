# Connect a Modbus RTU driver to vendor instructions

Simulated unicast transaction over RS-485. The driver is responsible for port configuration, framing, CRC checking, device monitoring, normalizing the `DrvBusy`, `DrvDone`, and `DrvError` signals, and copying read data to `ReadWord` or `ReadWord1/2`. Addresses in the example are training-rig assumptions. Verify the port configuration, slave address, firmware, and correct module before testing in the IDE.

## Pin and source table

| Vendor | Instruction/pins | Function | PDF source |
|---|---|---|---|
| FX3U | `ADPRW(EN,s,s1,s2,s3,s4)` | `s` slave, `s1` function, `s2` address, `s3` count, `s4` first data/destination; EN/ENO | `2276624772d5` pp.726–727 |
| FX3U | `ADPRW` functions 03/04/06 | Read holding/input registers, write one register | `2276624772d5` p.727 |
| FX5 | `ADPRW(EN,s1,s2,s3,s4,s5,d1,d2)` 6-operand form | slave, function, parameters, buffer, and three status bits at `d2` | `31932c6bc71b` pp.1113–1114 |
| FX5 | `ADPRW_8` | Multi-channel form, `n` selects the channel | `31932c6bc71b` p.1115 |
| S7-1200 | `MB_COMM_LOAD` `REQ`, `PORT`, `BAUD`, `PARITY`, `MB_DB`, `DONE`, `ERROR`, `STATUS` | Configure RS-485 once before MB_MASTER. Verify the port parameters against the version | `2858fe1bb0a9` pp.1068-1071, pin details still need verification |
| S7-1200 | `MB_MASTER` `REQ`, `MB_ADDR`, `MODE`, `DATA_ADDR`, `DATA_LEN`, `DATA_PTR` | Send an RTU transaction | `2858fe1bb0a9` pp.1071-1074 |
| S7-1200 | `MB_MASTER` `DONE`, `BUSY`, `ERROR`, `STATUS` | DONE/ERROR are valid for one scan only. STATUS is valid when ERROR is active | `2858fe1bb0a9` p.1072 |

## FX3U - Ladder/ST example

According to `2276624772d5` pp.726-727, ADPRW is supported on FX3U/FX3UC from firmware 2.40, and ADPRW must not be mixed with RS/RS2/IVRD on the same port. Module `FX3U-485ADP-MB` is the intended configuration for this example. **Verify CPU/module compatibility** in the project because the manual page reviewed does not confirm the module model. Pseudocode for one transaction (0-based address):

```text
WHEN DrvReq AND NOT transaction_started:
    ADPRW(EN, slave, function_code, start_address, count, buffer_D)
    transaction_started := TRUE
WHILE transaction_started:
    read communication status / completion flags (verify mapping for the module)
ON terminal_status:
    DrvDone := success for one scan
    DrvError := failure for one scan
    transaction_started := FALSE
```

Do not equate `ENO` with `DrvDone` before verifying the actual completion status. The driver must block re-triggering while `DrvReq` remains TRUE.

## FX5 - example

`31932c6bc71b` pp.1113-1115 confirms that the six-operand ADPRW form has a three-bit status at `d2`, and the eight-operand form uses `ADPRW_8` to select the channel. The driver reads the transmitting, normal-completion, or error status, generates one-scan Done/Error pulses, then waits for Req to return to FALSE before accepting the next transaction. MODBUS RTU/CRC and functions 03/04/06 are confirmed at `59d55abddfe3` p.540. The specific `d2` bit order **must be verified** on the CPU configuration. Do not guess the bit position.

```text
IF launch_edge THEN
    (* example of the parameter signature from the manual *)
    ENO := ADPRW(EN, Slave, Function, Address, Count, Buffer, StatusBits);
END_IF;
(* Normalize StatusBits to DrvBusy/Done/Error after checking the CPU documentation. *)
```

## S7-1200 - SCL example

`2858fe1bb0a9` pp.1070-1073 requires MB_COMM_LOAD to initialize the port before MB_MASTER, and MB_MASTER to be called continuously in the program-cycle OB until DONE/ERROR. `MB_MASTER.REQ` remaining TRUE after completion can issue the next request, so the adapter must generate a one-scan pulse even if `DrvReq` remains high. Only one shared instance DB per port. With `DATA_ADDR=40001`, `MODE=0` reads FC03; `MODE=1` and one word writes FC06 (`2858fe1bb0a9` pp.1073-1074).

```scl
"MB_MASTER_DB"(
    REQ := DriverStartPulse,
    MB_ADDR := Slave,
    MODE := Mode,
    DATA_ADDR := DataAddress,
    DATA_LEN := 1,
    DATA_PTR := DataBuffer,
    DONE => NativeDone,
    BUSY => NativeBusy,
    ERROR => NativeError,
    STATUS => NativeStatus);
DrvDone := NativeDone;
DrvError := NativeError;
DrvBusy := NativeBusy;
```

Native STATUS is WORD, while `DrvErrCode` is INT in IR. To preserve the original hex code above 32767, a separate mapping/interpretation must be designed, **needs verification**. MB_COMM_LOAD has internal `RETRIES` (`2858fe1bb0a9` p.1071). The application retry example assumes the driver has disabled internal retry or documents the actual total number of attempts. The application timeout must exceed the driver's maximum transaction time in the deployed configuration.

## CODESYS

**No source in the repository** for the CODESYS Modbus manual. Connect only the abstract interface after verifying the FB/pin names in the selected library version. Do not guess the FB name.

## Timing differences

`85a91e278b26` p.13 specifies the RTU silent interval t3.5, and p.10 explains turnaround after broadcast. TON 200 ms in the program is an application-layer polling interval of 100 ms/scan. It does not replace microsecond timing and turnaround handling in the driver. Broadcast address 0 is not used because there is no response (`85a91e278b26` pp.7-8). Read Modbus exception errors according to `f80d0d7132fd` pp.47-48.
