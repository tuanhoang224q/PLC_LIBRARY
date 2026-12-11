# Vendor integration notes – runtime_hour_meter

All configurations below belong to the implementation adapter, separate from Ladder-IR `cold_nonretentive`. A snapshot must include `Hours`, `HoursSinceService`, `Seconds` and a validity marker. At startup, the adapter reads the verified snapshot, sets `RestoreHours`, `RestoreSinceService`, `RestoreSeconds`, holds `RestoreReq` TRUE for exactly the first scan, then clears it. If no reliable saved copy exists, start from 0 and indicate the need for maintenance inspection at the HMI layer.

## Mitsubishi FX3U

- According to `42ccf0ec3a21` PDF pp. **90–91**, D0–D199 is a general area with configurable latch, D200–D511 is latched by default and configurable, D512–D7999 is the fixed FX3U latch area. According to pp. **45–46**, battery-backed retention depends on the battery and may be cleared by initialization logic. When allocating a separate storage area, reserve at least 5 consecutive words without overlapping D0–D15 and the exporter scratch area D7000–D7999. Select an appropriate latched area, verify the battery and parameters on the actual CPU.
- Timer T0 is a standard 100 ms timer, the K setting is in the range 1–32767, so `TON 1000 ms` maps to `OUT T0 K10` (`42ccf0ec3a21` PDF pp. **100–101**). DINT combines two D words, DINT arithmetic uses `DADD` and value transfer uses `DMOV` (`42ccf0ec3a21` PDF pp. **91**, **251–253**, **273–276**). Saturation before ADD is handled by the template logic.
- Generated IL initializes output data at cold start. If values must survive power loss, the adapter must retain a **separate** copy, then supply the value to `Restore*` at the valid time. The `M8002` mechanism for the initialization scan is described in `42ccf0ec3a21` PDF p. **867**. Keep retained memory separate from exporter variables.

## Mitsubishi FX5 / FX5U

- FX5U supports latch configuration for `M500–M7679`, `D200–D7999` according to the Latch Range and CPU Parameter sections. Set the latch range and type for the project, without assuming FX3U addresses retain their behavior when changing CPUs (`6ea6d6739f2f`, PDF pp. **129–131**).
- The `OUT T` timer instruction and Q/timer contacts in the instruction table must be implemented and verified for the FX5 CPU, task and time settings (`31932c6bc71b`, PDF pp. **138–139**). Convert timing parameters using the correct units before substituting actual timers.

## Siemens S7-1200

- Place the snapshot in a global DB with **optimized block access**, set `Retain` for each DINT/INT tag to be retained. For a DB with standard access, Retain applies to the entire block; for an optimized FB instance DB, the options are `Retain`, `Non-retain`, `Set in IDB` (`2858fe1bb0a9`, PDF p. **82**).
- Warm restart preserves retentive data and reinitializes non-retentive areas. Memory reset may clear retentive data as well (`2858fe1bb0a9`, PDF pp. **62–64**). Call the restore layer exactly once at startup, and implement a TON timer with a separate instance according to the generated network.

## CODESYS / IEC 61131-3

- IEC 61131-3 provides `VAR RETAIN` syntax and examples of variables retained across startup, subject to runtime support (`63b123cc9026`, PDF pp. **15–17**, **20**). Place the snapshot in the `VAR RETAIN` area, read the snapshot into the restore interface when the application starts.
- Specific names, lifecycle and semantics of CODESYS `VAR PERSISTENT`: **no source in the library**. Consult the runtime/target documentation before use. `program.st` is generated under a profile that declares no retentive variables.

## Veichi VC1S / VC1

- `Saving Range` in the System Block selects M/S/C/D groups for retention. On power loss, the selected area is saved to EEPROM, and on power-up the PLC checks the copy for restoration (`8d9225e42bea`, PDF pp. **28–31**). Select a separate D range for the snapshot and verify the range for the model in use. For 32-bit data, D/R word order in the VC manual differs from FX3U declarations, so verify it when implementing the adapter (`8d9225e42bea`, PDF p. **53** and `42ccf0ec3a21` PDF p. **91**).

## Save cycle and verification

The references above do not quantify EEPROM/flash write cycles for this design, so there is **no source in the library** for specific write endurance. The adapter should save integrity-checked snapshots according to the checkpoint policy and power-loss conditions of the target PLC, avoiding intentional flash writes every scan. Do not use this runtime logic in place of mechanical/electrical protection circuits or a certified time recorder.
