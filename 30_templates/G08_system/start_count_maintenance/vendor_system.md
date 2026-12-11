# Vendor integration notes – start_count_maintenance

The Adapter must read and write a snapshot of `TotalStarts`, `StartsSinceService`, `WindowStarts` together with a validity marker. After cold start, supply the verified snapshot to the three `Restore*` inputs and assert `RestoreReq` in the first scan. When `RestoreWindowStarts>0`, the program deliberately restarts a full window to preserve the limit on starts.

## Mitsubishi FX3U

- According to manual `42ccf0ec3a21`, PDF pp. **90–91**, D0–D199 is a general area with configurable latch settings, D200–D511 is a default latch area with configurable settings, and D512–D7999 is a fixed latch area. Select a separate snapshot storage area without overlapping D0–D14 and D7000–D7999 reserved for the exporter. Battery-backed retention depends on battery condition; note the data initialization path in the program (`42ccf0ec3a21`, PDF pp. **45–46**).
- Standard Timer T0/T1 has a time base of 100 ms, with preset K in 1–32767. Each half of 1800000 ms uses preset `K18000`; DINT addition uses double-word format (`42ccf0ec3a21`, PDF pp. **100–101**, **251–253**, **273–276**). The startup scan flag `M8002` is described on PDF p. **867**.
- Numeric inputs must be mapped to registers from the adapter/HMI, the DINT high and low words must be checked, and actual stop protection must take priority over `StartPermit` (`42ccf0ec3a21`, PDF pp. **90–91**). The snapshot must be stored outside the D output registers initialized by Ladder-IR during cold start.

## Mitsubishi FX5 / FX5U

- FX5U allows configuration of latch areas M500–M7679 and D200–D7999 through CPU Parameter/Latch Range (`6ea6d6739f2f`, PDF pp. **129–131**). Create a separate snapshot area, verify the CPU retention mode, and avoid reusing FX3U scratch addresses.
- The timer instruction group and `OUT T` invocation are described in `31932c6bc71b`, PDF pp. **138–139**. When migrating to FX5, recheck the time unit and the reset behavior of each TON according to the target scan, ensuring that the two phases add up to approximately one hour.

## Siemens S7-1200

- Use a DB containing the snapshot and set the `Retain` attribute for each tag in the optimized global DB; a standard DB applies a common Retain attribute at block level. Depending on the instance DB type, the options are `Retain`, `Non-retain`, and `Set in IDB` (`2858fe1bb0a9`, PDF p. **82**).
- Warm restart preserves the retentive area and reinitializes the non-retentive area. Memory reset may clear the retentive area (`2858fe1bb0a9`, PDF pp. **62–64**). Build two TON instances in a LAD network, then load the snapshot into the restore inputs during initialization.

## CODESYS / IEC 61131-3

- IEC 61131-3 provides the `VAR RETAIN` declaration for variables requiring retention and gives examples of variables retained at startup (`63b123cc9026`, PDF pp. **15–17**, **20**). The Adapter on a supported target can store the three counts and validity flag in `VAR RETAIN`, then load them into the restore inputs.
- CODESYS `VAR PERSISTENT`, detection of cold/warm restart for each runtime, and the specific data write cycle: **no source in the repository yet**. Check the runtime documentation before implementation.

## Veichi VC1/VC1S

- `Saving Range` in System Block defines the retained M/S/C/D areas. On power loss, a copy of the selected area can be saved to EEPROM and checked for restoration at power-up (`8d9225e42bea`, PDF pp. **28–31**). Allocate a D area for the snapshot, limit the range according to the model, and recheck DINT word pairing against the memory area description (`8d9225e42bea`, PDF p. **53**).

## Checkpoint and memory endurance

The sources above do not provide specific EEPROM/flash write cycle counts applicable to this design, so there is **no source in the repository yet** for write endurance ratings. The Adapter should have a validity marker, consistency checks, and a suitable checkpoint policy to avoid writing to flash every scan. The exact phase of the two TON timers cannot be restored in the `cold_nonretentive` profile; the conservative approach prioritizes a new full-hour window after restore.
