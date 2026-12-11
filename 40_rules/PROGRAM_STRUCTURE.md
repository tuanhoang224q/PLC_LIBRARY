# Program structure

Verification level of the rule set: at most **software_checked**. See [README](README.md) for priority and scope.

## P-01 — Scan order

- **Level:** MUST
- **Rule:** Determine the input image and execution order according to the runtime; organize networks for normalized inputs, states/faults, conditions, commands, and final outputs. Document differences due to tasks/interrupts.
- **Rationale:** The I/O image and update timing depend on the CPU.
- **Source:** 8d9225e42bea, PDF pages 27, 28
- **Check:** manual — Review rung and task order

## P-02 — Do not mix coil write types

- **Level:** MUST
- **Rule:** Do not mix normal with SET/RESET on the same BOOL; SET/RESET for internal states follows the specified reset-priority order.
- **Reason:** The result depends on the write order.
- **Source:** repo_convention — [G01_basic/latch_set_reset](../30_templates/G01_basic/latch_set_reset/README.md)
- **Check:** lint — L002

## P-03 — Clearly defined SET RESET pair

- **Level:** SHOULD
- **Rule:** Each latch bit must have a SET and RESET path, or an explanation of the one-time initialization exception.
- **Reason:** Prevent unintended latched states.
- **Source:** repo_convention — [G01_basic/latch_set_reset](../30_templates/G01_basic/latch_set_reset/README.md)
- **Check:** lint — L003

## P-04 — Explicit cold initialization

- **Level:** MUST
- **Rule:** Declare initial, cold-start and Idle step state; configure non-retentive areas and startup/STOP output behavior for the target.
- **Reason:** S7-1200 initializes non-retentive areas and the output image during STARTUP.
- **Source:** 2858fe1bb0a9, PDF p. 64
- **Check:** testcase — First scan and state reset

## P-05 — Intentional Retentive use

- **Level:** MUST
- **Rule:** Retain only recipe, counter or approved data; declare a separate restore/validation mechanism. IR currently uses retentive=false; do not retain run commands.
- **Reason:** IEC allows RETAIN if the runtime supports it.
- **Source:** 63b123cc9026, PDF p. 15
- **Check:** manual — List of retentive areas, cold/warm restart

## P-06 — Edge detection using a memory bit

- **Level:** MUST
- **Rule:** Generate a pulse from the input and previous scan state; update the memory bit after use; inhibit Start held from power-up according to S-07.
- **Reason:** The pulse lasts only one scan.
- **Source:** repo_convention — [G02_timer_counter/one_shot_toggle](../30_templates/G02_timer_counter/one_shot_toggle/README.md)
- **Check:** testcase — Hold the input for multiple scans; release and press again

## P-07 — Timer phi retentive

- **Level:** MUST
- **Rule:** Call TON every scan, including when IN is FALSE; FALSE resets ET/Q according to the profile; declare the time base and scan timing error.
- **Reason:** Prevent retention of the previous time after the condition is lost.
- **Source:** repo_convention — [00_conformance/on_delay](../30_templates/00_conformance/on_delay/program.ladder.json)
- **Check:** testcase — IN becomes FALSE midway; preset reached

## P-08 — Single FB call

- **Level:** MUST
- **Rule:** Call each TON/CTU instance once per scan; use a different instance for each different function.
- **Reason:** An FB has its own state; repeated calls change the result.
- **Source:** repo_convention — [00_conformance/count_three](../30_templates/00_conformance/count_three/program.ladder.json)
- **Check:** lint — L007

## P-09 — Read FB results after the call

- **Level:** MUST
- **Rule:** Read Q after the instance call rung in the scan, unless a contract for using the previous scan result has been proven and the profile supports it.
- **Reason:** Avoid unintended scan offsets.
- **Source:** repo_convention — [00_conformance/on_delay](../30_templates/00_conformance/on_delay/program.ladder.json)
- **Check:** lint — L008

## P-10 — One-hot state machine

- **Level:** MUST
- **Rule:** Use Idle and one-hot step bits at the end of the scan; interlock overlapping transitions, check timeout, and do not read the state between a SET/RST pair from another task.
- **Reason:** Two simultaneous steps may issue conflicting commands.
- **Source:** repo_convention — [G03_sequence/step_sequence](../30_templates/G03_sequence/step_sequence/README.md)
- **Check:** property — Exactly one step at the end of the scan

## P-11 — Pipeline analog

- **Level:** MUST
- **Rule:** Check raw/validity, scale, filter, compare, and apply hysteresis if needed; specify the effective sample time; do not delay an emergency trip beyond requirements.
- **Reason:** Avoid using invalid data and chattering rungs.
- **Source:** repo_convention — [G10_textbook_projects/ultrasonic_hopper_level_station](../30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/README.md)
- **Check:** testcase — Raw boundaries, noise, hysteresis, signal loss

## P-12 — Abstract driver

- **Level:** MUST
- **Rule:** Separate machine logic from communication/drive/motion drivers; define Req/Busy/Done/Error, units and timeout, then map vendor-specific instructions separately.
- **Reason:** IR does not implement actual protocols or motion FBs.
- **Source:** repo_convention — [G05_comm/rtu_master_poll_cycle](../30_templates/G05_comm/rtu_master_poll_cycle/README.md)
- **Check:** testcase — Handshake, Busy, Error, timeout

## P-13 — Separate fault block

- **Level:** SHOULD
- **Rule:** Centralize detection conditions, latching, fault codes, Ack and Reset; prioritize trip over load control.
- **Reason:** Simplify troubleshooting of stop causes and avoid premature fault clearing.
- **Source:** repo_convention — [G08_system/alarm_first_out](../30_templates/G08_system/alarm_first_out/README.md)
- **Check:** testcase — Multiple simultaneous faults; Ack; Reset

## P-14 — Numeric destination and type

- **Level:** MUST
- **Rule:** Check INT/DINT/REAL, conversion ranges, wrap, and overlapping word areas; allow multiple numeric writes only when their order is intentional and testable. EN FALSE retains the destination according to analog_v1.
- **Reason:** Arithmetic and addressing differences can cause errors.
- **Source:** repo_convention — [00_conformance/analog_real_math](../30_templates/00_conformance/analog_real_math/README.md)
- **Check:** manual — validate IR, numeric boundaries, word table

## P-15 — Declared Outputs must be controlled

- **Level:** SHOULD
- **Rule:** Every declared output must have a clearly identified write location; remove redundant outputs or document the reason for retaining them.
- **Reason:** Avoid commands that are not executed.
- **Source:** repo_convention — [G01_basic/motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md)
- **Check:** lint — L005

## P-16 — Remove redundant variables

- **Level:** SHOULD
- **Rule:** Remove unused variables or explain if they are reserved interfaces.
- **Rationale:** Reduce noise during program review.
- **Source:** repo_convention — [G01_basic/motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md)
- **Check:** lint — L006

## P-17 — Deterministic write/read order

- **Level:** MUST
- **Rule:** Variables read before their first write must have an explicit initial value or a contract to use the previous scan value.
- **Rationale:** Avoid unintentionally reading stale states.
- **Source:** repo_convention — [G02_timer_counter/one_shot_toggle](../30_templates/G02_timer_counter/one_shot_toggle/README.md)
- **Check:** lint — L011

## P-18 — Stop SFC using the correct method

- **Level:** SHOULD
- **Rule:** When the FX5 target uses SFC, distinguish the end step that ends the cycle from the block termination instruction for state-independent stopping; review the separate safety solution.
- **Rationale:** The manual distinguishes two SFC termination methods.
- **Source:** 51d7829ad405, PDF page 115
- **Check:** manual — Review block termination logic for the target

## Reference templates

| Template | Content |
|---|---|
| [motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md) | Coil and permissive |
| [one_shot_toggle](../30_templates/G02_timer_counter/one_shot_toggle/README.md) | Rising edge |
| [step_sequence](../30_templates/G03_sequence/step_sequence/README.md) | One-hot, watchdog |
| [threshold_alarm_hysteresis](../30_templates/G04_analog/threshold_alarm_hysteresis/README.md) | Hysteresis |
| [rtu_master_poll_cycle](../30_templates/G05_comm/rtu_master_poll_cycle/README.md) | Communication adapter |
| [axis_move_absolute_handshake](../30_templates/G07_motion/axis_move_absolute_handshake/README.md) | Adapter motion |
| [auto_manual_mode](../30_templates/G08_system/auto_manual_mode/README.md) | Mode |
| [runtime_hour_meter](../30_templates/G08_system/runtime_hour_meter/README.md) | Data recovery |
