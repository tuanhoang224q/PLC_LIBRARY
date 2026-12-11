# Connect the cyclic Modbus TCP driver to vendor PLCs

| Platform | Source-verified pins/mechanisms | Source |
|---|---|---|
| S7-1200 `MB_CLIENT` | `REQ`, `DISCONNECT`, `CONNECT_ID`, `IP_OCTET_1..4`, `IP_PORT`, `MB_MODE`, `MB_DATA_ADDR`, `MB_DATA_LEN`, `MB_DATA_PTR`, `DONE`, `BUSY`, `ERROR`, `STATUS`; DONE/ERROR for exactly 1 scan | `2858fe1bb0a9` pp.1053–1055 |
| S7-1200 | `MB_MODE=0`, `MB_DATA_ADDR=40001..49999`, 1..125 word cho FC03; `Connected` trong instance DB; `STATUS=16#80C8` timeout | `2858fe1bb0a9` tr.1055–1058 |
| FX5 `M+FX5UCPU-EN_ModbusTcp_ClientRead` | `i_bEN`, `i_bEnableRead`, `i_bBitOrWord=OFF` (word), `i_uModbusAddress`, `i_uAccessPoints` 1..125, `o_bOK`, `o_bReadComplete`, `o_bErr`, `o_uErrId`, `o_uReadData` | `475b34cc120d` tr.71–73 |
| FX5 | Setting `i_bEN` to ON opens and setting it to OFF closes. Turn it off after completion/error to clear flags. The FB does not recover from errors automatically. `100H` exceeds the point limit, `101H` indicates an incorrect connection mode | `475b34cc120d` pp.73–76 |
| FX3U | ADPRW via FX3U-485ADP-MB is an approach for switching to Modbus RTU. **Pins and parameters must be verified** before use | `2276624772d5` pp.726–729 (not fully cross-checked in this example) |
| CODESYS | No source in the repository for Modbus FB/parameters | No source in the repository |

SCL example for an S7-1200 adapter. Create an instance DB, use a non-optimized buffer, and configure IP/ID/port according to the project. The mapped signals are intermediate variables declared in the project.

```scl
"MB_CLIENT_DB"(REQ := DrvReq, DISCONNECT := DisconnectReq,
  CONNECT_ID := ConnectionId, IP_OCTET_1 := Ip1, IP_OCTET_2 := Ip2,
  IP_OCTET_3 := Ip3, IP_OCTET_4 := Ip4, IP_PORT := 502,
  MB_MODE := 0, MB_DATA_ADDR := 40001, MB_DATA_LEN := 1,
  MB_DATA_PTR := ReadBuffer, DONE => DrvDone, BUSY => DrvBusy,
  ERROR => DrvError, STATUS => StatusWord);
```

`ConnReq` at the IR layer represents the desire to maintain the connection. On MB_CLIENT, `DISCONNECT=FALSE` allows connection when requested, while `DISCONNECT=TRUE` prioritizes closing (`2858fe1bb0a9` pp.1053–1054). `Connected` can be read from static `Connected` (`2858fe1bb0a9` p.1057), but the instance access scope must be checked for the TIA version. The driver should capture `STATUS` on Error into `DrvErrCode` using a code convention compatible with IR's INT type. STATUS is WORD, so signed/unsigned mapping may be needed. For FX5, `o_bReadComplete` and `o_bErr` must be converted to one-scan pulses, and the `i_bEN` off cycle must be arranged so it does not cause an unintended disconnection. Verify the actual adapter.

`065d71170475` pp.10–12 recommends keeping the TCP connection open between transactions. The simulation intentionally allows only one transaction at a time.
