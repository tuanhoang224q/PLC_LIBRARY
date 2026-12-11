# Phase 6.5 – Modbus communication examples (G05_comm)

Each sample is a Ladder-IR program (`program.ladder.json`, schema 1.1, profile `analog_v1`). This file generates ST (CODESYS), FX3U mnemonics, PLCopen XML, and a LAD description for Siemens. Each sample includes scan test cases that run on ST and IL models.

**Ladder-IR has no communication instructions.** Each sample models only the **application layer** around an abstract "Modbus driver". This layer includes poll scheduling, watchdog, retry, handshake, data assembly and validation, and error diagnostics. Driver signals (`DrvDone`, `DrvError`, `DrvBusy`, error code, read data) are input variables. Signals sent to the driver (`DrvReq`, request index, write data) are outputs. The handwritten `vendor_comm.md` file in each sample explains how to connect this driver to actual instructions: FX3U/FX5 `ADPRW`, FX5 Modbus/TCP FB, S7-1200 `MB_COMM_LOAD`/`MB_MASTER`/`MB_CLIENT`/`MB_SERVER`/`MB_SLAVE`, and S7-200 SMART. The file includes doc_id + page references.

| Sample | Function | Driver/vendor | Main invariants |
|---|---|---|---|
| [rtu_master_poll_cycle](rtu_master_poll_cycle/README.md) | Poll 3 RTU slots in round-robin order, 200 ms TON gap, separate DataValid for each slot | One driver; FX3U/FX5 ADPRW, S7-1200 MB_MASTER | Only one request; Req off when Disable; errors do not set valid |
| [rtu_timeout_retry](rtu_timeout_retry/README.md) | 500 ms watchdog, up to 3 attempts, latched CommFault, Ack effective only after a successful Done | One driver; FX3U/FX5 ADPRW, S7-1200 MB_MASTER | Application timeout and driver errors are counted separately |
| [tcp_client_cyclic](tcp_client_cyclic/README.md) | TCP client reads holding registers every 500 ms, connects/disconnects according to Enable, LinkFault after 3 consecutive errors | S7-1200 MB_CLIENT; FX5 ModbusTcp_ClientRead | No reads while Busy or not Connected; data copied only on Done |
| [comm_heartbeat](comm_heartbeat/README.md) | Write an INT heartbeat (0..1000, wraps around), LinkLost when the partner heartbeat remains unchanged for 3 s | S7-1200 MB_CLIENT; FX5 read/write FB | LinkLost => SafeStateReq; the sample does not stop the machine itself |
| [slave_command_handshake](slave_command_handshake/README.md) | PLC as slave: CmdCode/CmdSeq prevent duplicate execution, AckSeq/CmdResult, monitor master loss | S7-1200 MB_SERVER/MB_SLAVE, FX5 slave, S7-200 SMART MBUS_SLAVE | Stop is always accepted; Start is blocked when Fault or NOT LocalStopOK |
| [slave_setpoint_status](slave_setpoint_status/README.md) | Validate setpoint range 0..1000 in Remote mode, retain previous SP if invalid, weighted StatusWord total of 1/2/4/8 | as above | SpApplied changes only when valid; SpReject on rejection |
| [meter_dint_word_order](meter_dint_word_order/README.md) | Combine 2 holding registers → DINT with WordSwap, update unsigned low word, scale kWh, Stale, block counter decrease | FX3U/FX5 ADPRW, S7-1200 MB_MASTER | Update only on Done; rollback retains the old value |
| [comm_error_diagnostics](comm_error_diagnostics/README.md) | Group normalized errors (exception 01–04, timeout, CRC, configuration), saturating counter, consecutive errors, CommAlarm by threshold | FX5, S7-1200, S7-200 SMART error-code mapping table | Counter ≤ 32767; one error edge counted once |

## Group-specific notes
- **Driver contracts differ between samples**, so read the "Driver contract" section in each sample's README. The two RTU samples (`rtu_*`) hold `DrvReq` TRUE throughout the transaction. `tcp_client_cyclic`, `comm_heartbeat`, and `meter_dint_word_order` emit `DrvReq` as a one-scan pulse. Done/Error are assumed to be one-scan pulses, as with DONE/ERROR of MB_CLIENT/MB_MASTER (2858fe1bb0a9 pp.1053–1058, 1070–1077). FX3U/FX5 ADPRW reports status through separate bits (FX5: 3 bits at d2, 31932c6bc71b pp.1113–1115). The adapter layer must generate Done/Error pulses according to each sample's contract.
- The slave sample does not issue requests. The driver reflects holding registers into inputs before the scan and publishes outputs after the scan. The CmdCode/CmdSeq pair must be written by the master in the same transaction.
- The application-layer watchdog/retry must be accounted for together with the timeout/RETRIES of the actual instruction to avoid multiplying the number of attempts. For example, MB_MASTER returns 16#80C8 after RETRIES (2858fe1bb0a9 p.1076). The TON gap between requests does not replace the RTU t3.5 interval (85a91e278b26 pp.13–14).
- A WORD STATUS value of 16#8xxx becomes negative when converted to INT. Normalize it in the driver layer (see `comm_error_diagnostics/vendor_comm.md`).
- FX3U ADPRW is available starting with FX3U/FX3UC Ver.2.40 and cannot share a port with RS/RS2/IVRD… (2276624772d5 pp.726–727). The connection method for the FX3U-485ADP-MB module is not covered by the sources reviewed, so mark it **to be checked**. **The CODESYS Modbus manual is not in the repository**, so do not specify an FB name.
- LinkLost/CommFault/SafeStateReq are software flags cleared on cold start. Safe stopping on communication loss must be handled in machine logic and hardware. The samples are for learning/training rigs.

## Verification
```
python tools/evaluate_templates.py --group G05_comm
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G05_comm -Expected 8 -ReportPath tracking\template_xml_validation_g05.json
```
The `software_checked` verification level includes schema validation, Ladder-IR semantics, stable export, PLCopen XSD, test cases on ST and IL models (168 checks), and mutation testing (35/35 detected; temporary copy deleted). The actual driver has not been tested, the project has not been imported or compiled in the vendor IDE, and it has not been run on a PLC or real network. Review: `tracking/s38_review_sample.json`.
