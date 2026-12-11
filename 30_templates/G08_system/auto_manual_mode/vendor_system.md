# Vendor integration notes – auto_manual_mode

The three pulse buttons correspond to X003/X004/X005; the `Prev*` edge memory bits update at the end of the scan. Motor outputs must be connected through electrical interlocks, safety circuits, contactors or the actual drive according to the training rig design. The address table in the README is the exporter example configuration.

## Mitsubishi FX3U

- X/Y are input/output relays, M is an internal auxiliary relay. FX3U has general and latched M areas, the allocation can be changed through CPU parameters. The example uses M0–M20 for non-retentive scan state and T0 for timing (`42ccf0ec3a21`, pp.90, 95, 100). When downloading to the CPU, verify the corresponding retentive parameters to avoid unexpectedly restoring the previous mode.
- LAD/IL implements NO/NC with `LD`/`LDI`, series/branch connections with `AND`/`ANI`, `OR`/`ORI` and corresponding group instructions (`42ccf0ec3a21`, pp.185–193). Cycle and state latches use `SET`/`RST` (`42ccf0ec3a21`, pp.216–218). Preserve the IR top-to-bottom network order for Off/Reset priority and same-scan timeout handling.
- FX3U supports step ladder programming with S relays and `STL`/`RET` instructions (`42ccf0ec3a21`, pp.75, 764). For this three-mode template, retain the three one-hot bits and destination bits as in the IR to preserve tested behavior. When converting to STL, redesign the transition logic and verify equivalence before publication.
- Timer `T` instructions have different time bases depending on the number, so adjust the 5000 ms preset for the selected timer (`42ccf0ec3a21`, p.100). Do not use M8000/M8002 bits for init because the template sets the Off state through combinational logic at the end of each scan; monitor and initial pulse information is in `42ccf0ec3a21`, p.867.

## Mitsubishi FX5

FX5 supports `SET`/`RST` instructions; when the same destination appears multiple times in one scan, verify the actual execution order to preserve the template's safety priority (`31932c6bc71b`, p.45). The FX5 manual also has an SFC/step ladder instruction chapter (`31932c6bc71b`, pp.95, 961–962). When porting, remap I/O tags, M and timers for the specific FX5 CPU and project: **no source in the library** confirms a direct mapping of all FX3U X/Y/M/T devices to this FX5 configuration template.

## Siemens S7-1200

Declare mode, stop-wait and button-edge bits as non-retentive BOOL tags in a DB. S7-1200 supports retentive configuration for M and DB, disable retain for the template bits to meet cold start requirements (`2858fe1bb0a9`, pp.81–82). LAD has `S`/`R`, `RS`/`SR` instructions with different set/reset dominance rules (`2858fe1bb0a9`, pp.196–197); use networks in IR order or equivalent SCL expressions and verify Off priority. Mapping FX3U X/Y/T to actual S7-1200 addresses/tags depends on hardware configuration, **no source in the library** covers the training rig assignment.

## CODESYS / IEC 61131-3

IEC 61131-3 describes bistable blocks `SR`/`RS` and TON (`63b123cc9026`, pp.38, 40). For CODESYS projects, retain nonretentive BOOL tags and separate timers, then map inputs/outputs for the device. This is an IEC-based implementation suggestion; information on I/O addresses, runtime order and retain configuration for **a specific CODESYS version**: **no source in the library**. The `program.plcopen.xml` file is an exporter product, import, build and check online on the target runtime.

## Veichi VC

The Veichi VC manual describes auxiliary M relays and S states usable with STL (`8d9225e42bea`, pp.51, 85). The one-hot network can be implemented with internal relays and interlocks, then scan measurements checked on the actual PLC. Actual addresses, timers and retention of the VC project in use: **no source in the library** confirms them, check the model before downloading.

## Integration boundaries

`CycleDone`, `AllHome`, `Motor1AutoReq`, `Motor2AutoReq` define the interface contract with the sequential control layer and actual sensors. The 5000 ms timeout, button debounce, drive stopping time and actuator feedback must be verified for the specific hardware. E-Stop and safety functions must be implemented independently of the training rig logic.
