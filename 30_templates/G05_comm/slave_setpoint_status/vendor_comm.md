# Connecting the application layer to a Modbus slave/server

## Data transfer contract

SCADA writes the holding registers to the PLC input image before the application scan. The PLC updates the response output/holding registers after the scan. The driver handles only one image update transaction at a time, keeping data stable during the scan. The two slave templates have no DrvReq/DrvDone because the server responds to master transactions. Each completed write message is assumed to be captured once, with written data retained until the next message arrives. Loss of connection or timeout does not automatically generate a new CmdSeq or Heartbeat. The actual communication layer must ensure that CmdCode is written before CmdSeq and maintain consistency when the two registers belong to different PDUs.

## S7-1200 Modbus TCP MB_SERVER

`MB_SERVER` is called every cycle, with a dedicated instance DB, connection ID and port for the connection. `HR_Start_Offset` specifies the offset of the HR range in the data area. The holding register table in the DB must have appropriate direct-access addressing. Conceptual example, verify syntax and parameter types for the target TIA version.

```st
// DB_HR: CmdCode, CmdSeq, Heartbeat, AckSeq, CmdResult or SpRequest, SpApplied, StatusWord.
// Each scan: capture DB_HR written from the network into logic inputs, then write outputs back to DB_HR.
MB_SERVER_instance(/* CONNECT, MB_HOLD_REG, ... configuration for the TIA version */);
```

Source `2858fe1bb0a9` p.997 (cyclic call and dedicated connection), pp.1061-1063 (instance DB, HR_Start_Offset, Connected, Success_Count). Verify the `MB_HOLD_REG` parameter and specific signature for the instruction version in use.

## S7-1200 Modbus RTU MB_SLAVE

`MB_COMM_LOAD` initializes the communication port, `MB_SLAVE` is called periodically according to the master timeout. The DATA_PTR buffer/access address must map to the application data. Descriptive LAD network example.

```text
Startup network: MB_COMM_LOAD (verify port parameters for the device)
Each-scan network: MB_SLAVE (DATA_PTR area / holding-register according to configuration)
Application network: process the CmdSeq or SpRequest image
```

Source `2858fe1bb0a9` p.1070 (port/timeout configuration), p.1075 (DATA_PTR), p.1080 (periodic MB_SLAVE call), p.1083 (status codes). Verify the actual parameter layout.

## S7-200 SMART MBUS_SLAVE

Initialize `MBUS_INIT` for the selected port then call one `MBUS_SLAVE` each scan. Create a V area for HR, for example the table on p.500 maps VW200 to 40001. Verify the buffer configuration and actual parameters before deployment.

```text
Startup: MBUS_INIT (port and V area)
Each scan: MBUS_SLAVE
Copy V words from the HR area to application inputs and write response outputs.
```

Source `e01b21f7169d` p.494 (MBUS_INIT, port resources), p.500 (HR and VW), p.503 (one MBUS_SLAVE call per scan).

## Mitsubishi FX5 slave RTU/TCP

Initialize the slave and map MODBUS devices in the FX5 communication configuration, map HR to D, copy D registers into/out of the application layer. See `59d55abddfe3` pp.540, 550 and pp.920-921 for the data area and multiple holding register write function. Verify D addresses, slave configuration parameters and transaction synchronization in GX Works3. `ADPRW` is a master-side query instruction, it is not the engine for processing incoming slave requests.

```text
FX5 HR mapped D: D[n] -> CmdCode or SpRequest
FX5 HR mapped D: D[n+1] -> CmdSeq for the handshake template
PLC scan -> response D area AckSeq / CmdResult or SpApplied / StatusWord
```

## FX3U and CODESYS

FX3U `ADPRW` via `FX3U-485ADP-MB` applies to the master context, not the slave/server implementation in these two templates. The library lacks sufficient sources to verify FX3U slave operation, so the target device's supported configuration **must be verified**. For CODESYS, **no source in the library** covers Modbus, verify the FB names, parameters and data retention mechanism in the relevant communication library. Generated ST represents the application layer, it does not implement the protocol itself.

## Exceptions and application status

`CmdResult=1/2` and `SpReject` are **application** results returned via HR, not Modbus exceptions. Exceptions 01/02/03 belong to the protocol and are handled by the driver/server. Source `f80d0d7132fd` pp.47-48. Master timeout must be converted to a heartbeat or monitoring signal in the application, without inferring it from an exception.
