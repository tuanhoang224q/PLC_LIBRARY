# Connect the heartbeat driver to the vendor

| Platform | Pins/mechanism | Source |
|---|---|---|
| S7-1200 `MB_CLIENT` | `REQ`, `DISCONNECT`, `MB_MODE`, `MB_DATA_ADDR`, `MB_DATA_LEN`, `MB_DATA_PTR`, `DONE`, `BUSY`, `ERROR`, `STATUS` | `2858fe1bb0a9` tr.1053–1055 |
| S7-1200 | FC06 writes one holding register `MB_MODE=1`, FC03 reads a holding register `MB_MODE=0`, length 1, non-optimized DB or M buffer | `2858fe1bb0a9` pp.1055–1056 |
| FX5 read client | `i_bEN`, `i_bEnableRead`, `i_bBitOrWord=OFF`, `i_uModbusAddress`, `i_uAccessPoints`, `o_bReadComplete`, `o_uReadData`, `o_bErr` | `475b34cc120d` pp.71–73 |
| FX5 | `i_bEN` opens when enabled and closes when disabled. Completion/error flags are cleared when EN is off. Separate error-recovery logic is required | `475b34cc120d` pp.73–75 |
| FX3U | ADPRW/FX3U-485ADP-MB for RTU guidance, detailed pins **must be checked** | `2276624772d5` pp.726–729 (not fully cross-checked) |
| CODESYS | No source in the repository for Modbus FB/parameters | No source in the repository |

The S7-1200 adapter calls MB_CLIENT sequentially for the two steps, writing `TxHeartbeat` via FC06 and reading `PeerHb` via FC03. It asserts a one-scan `DrvDone` pulse only after the read succeeds. If either step fails or times out, it asserts a one-scan `DrvError` pulse. A shortened SCL example for the read step (IP parameters and instance must be declared in the project):

```scl
"MB_CLIENT_Read_DB"(REQ := ReadPulse, DISCONNECT := NOT Enable,
  CONNECT_ID := ReadConnId, IP_OCTET_1 := Ip1, IP_OCTET_2 := Ip2,
  IP_OCTET_3 := Ip3, IP_OCTET_4 := Ip4, IP_PORT := 502,
  MB_MODE := 0, MB_DATA_ADDR := 40002, MB_DATA_LEN := 1,
  MB_DATA_PTR := PeerBuffer, DONE => ReadDone,
  BUSY => ReadBusy, ERROR => ReadError, STATUS => ReadStatus);
```

The example template must add a write-first, read-second state machine, data latching, and edge handling. `DONE`/`ERROR` MB_CLIENT last one scan (`2858fe1bb0a9` p.1054). FX5 requires a corresponding write FB. Its name and pins **must be checked** in the vendor documentation before integration. `DrvReq` is the application cycle pulse, while actual requests on the communication line are serialized. `065d71170475` pp.10–12 recommends maintaining a TCP connection and using one connection per application when appropriate.
