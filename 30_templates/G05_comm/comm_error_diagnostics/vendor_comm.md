# Connecting the diagnostic layer to vendor Modbus drivers

The driver's outputs are normalized to `DrvDone`, `DrvError`, and `ErrClass` in the input image of the diagnostic program. The request layer is responsible for allowing one transaction at a time. The template runs only after the driver updates these signals. The examples below are ST/LAD connection pseudocode and must be converted to actual instructions/FBs for the IDE version before building.

## Event and original-code normalization table

| Vendor and instruction | Read vendor event/code | Application ErrClass | PDF source |
|---|---|---|---|
| Modbus exception | exception 01 / 02 / 03 / 04 | 1 / 2 / 3 / 4 | `f80d0d7132fd` tr.47-48 |
| S7-1200 `MB_MASTER` RTU | STATUS `W#16#80C8`, slave timeout | 10 | `2858fe1bb0a9` tr.1076 |
| S7-1200 `MB_MASTER` RTU | `80E1` parity, `80E2` framing | 11 | `2858fe1bb0a9` tr.1076 |
| S7-1200 `MB_MASTER` RTU | `8180` invalid port/MB_COMM_LOAD, `8186` station address, `8189` data address, `818B` pointer size, `818C` pointer/blocked timeout | 20 | `2858fe1bb0a9` tr.1076 |
| S7-1200 `MB_MASTER` RTU | `8200` port busy | other, retry strategy must be checked | `2858fe1bb0a9` p.1076 |
| S7-1200 `MB_CLIENT` TCP | ERROR is one scan. STATUS is valid only in the same scan | Look up STATUS in the MB_CLIENT table before mapping | `2858fe1bb0a9` pp.1053-1054 |
| FX5 Modbus serial | `7309H` slave response timeout | 10 | `59d55abddfe3` tr.866 |
| FX5 Modbus serial | `7304H` CRC, `7010H` parity/overrun/framing | 11 | `59d55abddfe3` tr.865 |
| FX5 Modbus serial | `730AH` exception response. The low byte of the error detail is the exception code | 1..4 if the low byte is 01H..04H. Other values = unknown | `59d55abddfe3` p.866; `f80d0d7132fd` p.48 |
| FX5 Modbus serial | `730DH` invalid broadcast, `730EH` illegal request data, `7311H` duplicated port | 20 under the application configuration policy | `59d55abddfe3` p.866 |
| FX5 Modbus serial | `730BH` station mismatch, `730CH` function mismatch | unknown, verification required | `59d55abddfe3` p.866 |
| S7-200 SMART Modbus TCP | error #1..4 = exception 01..04 | 1..4 | `e01b21f7169d` tr.528 |
| S7-200 SMART Modbus TCP | 161 length, 162/163 buffer area/size, 164 table memory | 20 under the application configuration policy | `e01b21f7169d` p.528 |
| S7-200 SMART Modbus TCP | 173 partner refused/dropped connection | unknown (timeout policy must be checked) | `e01b21f7169d` p.528 |
| FX3U `ADPRW` | `ADPRW(EN,s,s1,s2,s3,s4)` instruction with slave address and command code | Specific error code has not been verified in the pages reviewed. Verification required | `2276624772d5` pp.726-729 |

Vendor codes in the `16#8xxx` form are unsigned 16-bit WORD values. Passing the raw bit pattern into a 16-bit `INT` may produce a negative number. The driver must compare values as WORD/UINT or normalize the bit pattern first, then pass only the agreed positive `ErrClass` values 0, 1..4, 10, 11, 20, or an agreed unknown code.

## Pins and call conditions reviewed

| Instruction | Pins/meaning to connect | PDF source |
|---|---|---|
| FX3U `ADPRW` | `EN`, `s` slave address, `s1` command, `s2/s3/s4` parameters, `ENO` execution status | `2276624772d5` p.726 |
| FX3U `ADPRW` | FX3U/FX3UC from version 2.40. Do not share the port with RS/RS2 or IVCK/IVRD/IVWR… | `2276624772d5` p.727 |
| S7-1200 `MB_CLIENT` | `REQ`, `DISCONNECT`, `CONNECT_ID`, `IP_OCTET_1..4`, `IP_PORT`, `MB_MODE`, `MB_DATA_ADDR`, `MB_DATA_LEN`, `MB_DATA_PTR`, `DONE`, `BUSY`, `ERROR`, `STATUS` | `2858fe1bb0a9` tr.1053-1054 |
| S7-1200 `MB_MASTER` | `REQ`, `MB_ADDR`, `MODE`, `DATA_ADDR`, `DATA_LEN`, `DATA_PTR`, `DONE`, `BUSY`, `ERROR`, `STATUS`. `MB_COMM_LOAD` is required to configure the port | `2858fe1bb0a9` pp.1070-1074 |
| FX5 Modbus serial | `SM8402` CH1 Modbus error, `SM8403` CH1 latched error, `SD8402` code, `SD8403` detail. Corresponding CH2 devices are SM8422/SM8423, SD8422/SD8423 | `59d55abddfe3` p.865 |

`MB_CLIENT` DONE/ERROR are valid for one scan only. STATUS is valid during the ERROR scan, and holding REQ TRUE may issue another transaction when the current one completes. Therefore, the driver layer must control REQ and prevent unintended re-triggering (`2858fe1bb0a9` p.1054). `MB_MASTER` must continue to be called with EN enabled until DONE or ERROR, and holding REQ TRUE may start a new transaction after completion (`2858fe1bb0a9` p.1073). Completion timing and signals for FX3U ADPRW, FX5 ADPRW, or Modbus/TCP FBs still **require verification** against the specific instruction manual and hardware configuration before use. Do not assume ENO means DONE or clear vendor error flags unless confirmed by the manual.

## Normalized connection examples

```st
(* Pseudocode for the S7-1200 wrapper. Call MB_MASTER/MB_CLIENT separately on each scan. *)
DrvDone := NativeDone;
DrvError := NativeError;
IF NativeError THEN
    CASE NativeStatusWord OF
        W#16#80C8: ErrClass := 10;
        W#16#80E1, W#16#80E2: ErrClass := 11;
        W#16#8180, W#16#8186, W#16#8189,
        W#16#818B, W#16#818C: ErrClass := 20;
        ELSE ErrClass := -1;
    END_CASE;
END_IF;
(* Continue decoding exceptions 01..04 through the STATUS path of the selected FB. *)
(* Block new requests when ErrClass = 20 until the configuration issue is resolved. *)
```

```text
FX3U LAD connection example
  Request condition + port control -> ADPRW EN,s,s1,s2,s3,s4
  Actual completion flag/code (verify for the configuration) -> wrapper Done/Error/ErrClass
  Wrapper -> diagnostics using the latest scan image

FX5 LAD connection example
  ADPRW or Modbus/TCP FB (FB pins must be checked) -> wrapper
  For serial, check SD8402/SD8403 after a relevant error event occurs
  730AH -> use the low byte of the detail as the exception code
```

No CODESYS Modbus manual is available in the repository. FB names, pins, STATUS type, Done/Error mechanism, and CODESYS error mapping are all **not yet sourced in the repository** and must be checked during integration. All illustrative snippets are for learning and cannot replace an actual build/test on the CPU.
