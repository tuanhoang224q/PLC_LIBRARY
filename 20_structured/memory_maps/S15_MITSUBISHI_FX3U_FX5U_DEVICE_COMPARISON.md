# Mitsubishi FX3U | Device Map and FX5U Comparison

Package 1 of Phase 5.3 records 32 FX3U device areas in `mitsubishi_fx3u_devices.json`. Each area has a start address, end address, radix, width, access permissions, and power-loss retention behavior.

## Differences When Migrating to FX5U

| FX3U device | FX5U migration |
| --- | --- |
| `T0–T191` | `OUT T` uses a 100 ms time base. |
| `T192–T199` | 100 ms timers for subroutines/interrupts. Enable Routine Timer in the FX5U CPU Parameter and set the start address to 192 if retaining this range. |
| `T200–T245` | Use `OUTH T` to retain the 10 ms time base. |
| `T246–T249` | Use `OUTHS ST0–ST3` for 1 ms accumulating timers. Update the corresponding contact references, current values, and reset instructions as well. |
| `T250–T255` | Use `OUT ST4–ST9` for 100 ms accumulating timers. Check the ST area latch configuration if retention after power loss is required. |
| `T256–T511` | Use `OUTHS T` to retain the 1 ms time base. |
| `C200–C234` | Look up the reference mapping to `LC0–LC34`. Check count direction, negative presets, instruction type, and output behavior before selecting a replacement. |
| `C235–C255` | FX3-compatible mode uses `LC35–LC55`. Confirm parameters, input assignments, and instructions before finalizing the mapping. |
| `M8000–M8511`, `D8000–D8511` | Look up each function in the special SM/SD device table. |
| `M/S/C/D` latch areas | Compare the FX5U configuration with the FX3U default, configurable, and fixed latch areas. Separately check data that must be retained through power loss. |

Preset-time example. On FX3U, `OUT T200 K123` has a preset time of **1.23 seconds**. On FX5U, `OUTH T200 K123` preserves that value. If `OUT T200 K123` is programmed on FX5U, the preset time is **12.3 seconds**.

`X` and `Y` addresses use octal numbering. In JSON, `end: 247` with `radix: 8` represents the suffix `367`. For a 32-bit pair of `D` registers, the lower address contains the low word.

## Sources and Verification

- FX3U, JY997D16601-R, PDF pp.90–91 for address ranges, pp.100–102 for timers, and pp.105 and 119–121 for counters. [FX3 Programming Manual](https://dl.mitsubishielectric.com/dl/fa/document/manual/plc_fx/jy997d16601/jy997d16601r.pdf#page=90)
- FX5U, JY997D55401-AH, PDF pp.63–65 for timers/counters, p.130 for latch areas, and pp.298–299 for compatible counters. Migration mappings follow Mitsubishi's device table. [Mitsubishi Transition Handbook](https://dl.mitsubishielectric.com/dl/fa/document/manual/plcf/jy997d66201/jy997d66201p.pdf#page=108)
- Address boundaries have been cross-checked for all 32/32 areas. PDF images were cross-checked for 4/32 random samples. The report is in `tracking/s15_memory_map_validation.json`. The table has not been verified in GX Works2/GX Works3 or on a physical PLC.
