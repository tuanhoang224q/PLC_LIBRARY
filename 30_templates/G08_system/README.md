# G08_system – System templates (phase 6.8, S41)

9 system function templates for training rigs and learning: alarm, operating modes, recipe, runtime/maintenance metering, pump alternation. Ladder-IR profile `analog_v1` (schema 1.1). Verification level: **software_checked**. This means verification using ST + FX3U IL models, PLCopen TC6 2.01 XSD, and system mutation testing. Import or build in GX Works/TIA/CODESYS and testing on a physical PLC have yet to be performed.

## Template list

| Template | Function | Main invariants |
|---|---|---|
| [alarm_latch_ack](alarm_latch_ack/README.md) | 4 alarms with a 300 ms delay filter, latched; common Ack, Reset, buzzer Silence; flashing/steady indicator; 2 trip sources clear TripOK | Reset clears only acknowledged alarms whose conditions have cleared; a new alarm reactivates the buzzer after Silence; a trip requires a new Start |
| [alarm_first_out](alarm_first_out/README.md) | First-out annunciator for 4 trip sources, FirstOutCode INT for HMI | Only one FirstOut is TRUE; the lowest number wins within the same scan; Reset when all sources have cleared |
| [auto_manual_mode](auto_manual_mode/README.md) | Off/Manual/Auto via 3 momentary pushbuttons, controlled cycle stop (CycleStop/CycleDone), stop watchdog | One-hot; entering Auto requires AllHome and no Alarm; Manual and Auto never issue commands simultaneously; loss of StopOK immediately returns to Off |
| [machine_state_lite](machine_state_lite/README.md) | Simplified PackML-style state machine: Stopped, Idle, Starting, Execute, Stopping, Held, Aborted; StateCode | Accepts only valid transitions; timeout Starting/Stopping → Aborted + Alarm; RunEnable only in Execute |
| [recipe_select_load](recipe_select_load/README.md) | 4 recipes × 3 parameters; load using EQ + MOVE based on RecipeNo | No loading while the machine is running; invalid RecipeNo → RecipeFault, retain Act* unchanged |
| [recipe_edit_validate](recipe_edit_validate/README.md) | Edit buffer, check limits, save to 3 recipes; ErrorCode | Save only with sufficient permission, machine stopped, and all values within limits; the first error is retained |
| [runtime_hour_meter](runtime_hour_meter/README.md) | Runtime metering (seconds → hours DINT), maintenance alarm, Ack | DINT saturation; restore values via Restore* ports |
| [start_count_maintenance](start_count_maintenance/README.md) | DINT start counter, inhibit excessive starts within a fixed 1-hour window, maintenance alarm | StartInhibit when MaxStartsPerHour is exceeded; fixed, non-sliding window |
| [pump_duty_standby](pump_duty_standby/README.md) | 2 duty/standby pumps, alternation, lockout on fault + missing feedback, HighDemand runs both with a 5 s delay | Locked-out pumps cannot run; both cannot run without HighDemand; Reset does not release lockout while the fault persists |

## General conventions

- The profile **has no retentive variables**. Values that must survive power loss (runtime hours, start count, recipe) are saved and restored by the adapter via `Restore*` ports, or by initial. Each `vendor_system.md` references actual latch/retentive areas with doc_id + page numbers: FX3U D latch (42ccf0ec3a21 pp.39–43), S7-1200 retentive memory (2858fe1bb0a9 pp.62–64, 82), IEC `VAR RETAIN` (63b123cc9026 p.15), Veichi Saving Range (8d9225e42bea pp.29–30). EEPROM/flash write endurance: **no source in the repository yet**.
- No arrays or indirect addressing are available, so recipes are implemented using EQ + MOVE. Vendor-specific methods (BMOV/V,Z indexes, arrays in DB, ARRAY OF STRUCT) are in `vendor_system.md`.
- Rising edges are implemented using previous-scan memory bits. StopOK is TRUE when healthy, stop takes priority, and automatic restart after a fault is inhibited. E-Stop and safety circuits are independent hardware.
- Times, thresholds, and limits are simulation parameters; see the README of each template.
- `vendor_system.md` is **written manually**. Edit only `program.ladder.json`, then run `python tools/ladder_ir.py export <json> --out <folder>`.

## Verification

```
python tools/evaluate_templates.py --group G08_system
powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder 30_templates\G08_system -Expected 9 -ReportPath tracking\template_xml_validation_g08.json
python tools/mutate_templates.py --group G08_system --all --targets ".*"
```

The `--all` flag (added in S41) mutates all conditional actions: coil normal/set/reset, move, math. Each mutation removes one contact or one compare. Final results: alarm_first_out 30/34, alarm_latch_ack 29/33, auto_manual_mode 41/73, machine_state_lite 46/50, pump_duty_standby 23/35, recipe_edit_validate 17/18, recipe_select_load 3/3, runtime_hour_meter 8/8, start_count_maintenance 33/33. All surviving mutations have equivalence explanations by rung number in `tracking/s41_review_sample.json`. Most are intentional redundant interlocks, e.g., SafeOK is checked in both the mode rung and the output rung.
