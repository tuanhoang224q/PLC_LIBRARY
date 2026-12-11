# Safety rules

Verification level of the rule set: at most **software_checked**. See [README](README.md) for priority and scope.

## S-01 — Independent emergency stop circuit

- **Level:** MUST
- **Rule:** Design E-stop, door guarding and energy isolation according to the risk assessment using an independent safety circuit; the standard PLC only monitors status.
- **Reason:** PLC faults must not disable safety functions.
- **Source:** 2858fe1bb0a9, PDF page 53
- **Verification:** manual — Safety diagram and acceptance by a competent person

## S-02 — Stop priority

- **Level:** MUST
- **Rule:** Use a physical NC Stop button, normalize StopOK to TRUE when the circuit is healthy; loss of StopOK must inhibit loads and run commands even when Start is held.
- **Reason:** A wire break or a Stop simultaneous with Start must result in stopping.
- **Source:** repo_convention — [G10_textbook_projects/motor_starter_permissive_reversing](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/README.md)
- **Verification:** testcase — Simultaneous Stop and Start; loss of StopOK

## S-03 — Hardware interlocking

- **Level:** MUST
- **Rule:** For reversing contactors, require appropriate electrical/mechanical interlocks and software interlocks; other mutually exclusive loads require corresponding measures based on risk.
- **Reason:** Simultaneous closing of both reversing contactors may cause a short circuit.
- **Source:** 22256a8f4e25, PDF page 771
- **Check:** manual — Interlock diagram and actual devices

## S-04 — Load-level interlocking

- **Level:** MUST
- **Rule:** Place interlock and permissive conditions in the load command rung; demonstrate that mutually exclusive loads cannot be energized simultaneously.
- **Rationale:** A step transition fault must not issue two conflicting commands.
- **Source:** repo_convention — [G01_basic/forward_reverse](../30_templates/G01_basic/forward_reverse/README.md)
- **Check:** lint — L012

## S-05 — Edge-triggered Reset

- **Level:** MUST
- **Rule:** Reset faults on a rising edge when the cause has cleared and recovery conditions are valid; Reset is not Start.
- **Rationale:** A held button must not automatically clear new faults.
- **Source:** repo_convention — [G08_system/alarm_latch_ack](../30_templates/G08_system/alarm_latch_ack/README.md)
- **Check:** testcase — Hold Reset; fault recurs; simultaneous Reset and Start

## S-06 — No automatic restart

- **Level:** MUST
- **Rule:** After Stop, a fault, communication loss, or a mode change that poses a motion hazard, require a new Start command after the button has been released and conditions restored.
- **Rationale:** Prevent unexpected motion.
- **Source:** repo_convention — [G06_drive/vfd_comm_loss_fallback](../30_templates/G06_drive/vfd_comm_loss_fallback/README.md)
- **Check:** testcase — Communication loss and recovery while Start is held

## S-07 — Safe power-up

- **Level:** MUST
- **Rule:** On power-up or when the CPU returns to RUN, establish a safe state without restoring run commands or hazardous steps from memory; also check the output response configuration in STOP.
- **Rationale:** The CPU may initialize or retain the output image depending on its configuration.
- **Source:** 2858fe1bb0a9, PDF p. 64
- **Check:** testcase — Cold start; Start held; warm restart requires target verification

## S-08 — Loss of analog signal

- **Level:** MUST
- **Rule:** Check the raw range and signal quality before scaling; an invalid signal must trigger a fault and bring the actuator to the defined safe state.
- **Rationale:** An invalid measured value may generate an incorrect command.
- **Source:** repo_convention — [G10_textbook_projects/ultrasonic_hopper_level_station](../30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/README.md)
- **Check:** testcase — Wire break; out of range; signal recovery

## S-09 — Step Timeout

- **Level:** MUST
- **Rule:** Each step waiting for feedback must have a time limit based on the device; on timeout, latch the fault, stop, or transition to an evaluated recovery state.
- **Rationale:** Avoid indefinite waiting when a sensor or actuator fails.
- **Source:** repo_convention — [G03_sequence/step_sequence](../30_templates/G03_sequence/step_sequence/README.md)
- **Check:** testcase — Feedback absent; feedback near the timeout limit

## S-10 — Watchdog CPU

- **Level:** MUST
- **Rule:** Verify the watchdog configuration and scan fault response of the target CPU; coordinate independent protection when the CPU stops.
- **Reason:** VC stops the program when execution time exceeds the watchdog limit.
- **Source:** 8d9225e42bea, PDF page 28
- **Check:** manual — Maximum scan time and STOP response

## S-11 — Single output write location

- **Level:** MUST
- **Rule:** Each physical BOOL output has one final normal coil; consolidate requests before writing; avoid multiple tasks writing to the same output.
- **Reason:** Write order can mask a stop command.
- **Source:** repo_convention — [G01_basic/motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md)
- **Check:** lint — L001

## S-12 — Mutually exclusive Auto and Manual

- **Level:** MUST
- **Rule:** Separate Auto/Manual requests and ensure commands are not issued simultaneously; both are subject to common limits and permissive conditions.
- **Reason:** Manual must not bypass protection.
- **Source:** repo_convention — [G08_system/auto_manual_mode](../30_templates/G08_system/auto_manual_mode/README.md)
- **Check:** testcase — Change mode during operation; two simultaneous requests

## S-13 — Analog limits

- **Level:** MUST
- **Rule:** Limit setpoint and output according to the device range, units, and fault status; limit values before type conversion.
- **Reason:** Prevent numeric overflow and commands exceeding physical limits.
- **Source:** repo_convention — [G04_analog/pi_controller](../30_templates/G04_analog/pi_controller/README.md)
- **Check:** property — Output always within the configured range

## S-14 — Prevent division by zero

- **Level:** MUST
- **Rule:** Every DIV with a potentially 0 denominator must have a type-appropriate guard; for REAL, use an epsilon range with units and explicitly handle the error branch.
- **Reason:** Division errors can stop the program or cause incorrect operation.
- **Source:** repo_convention — [00_conformance/analog_real_math](../30_templates/00_conformance/analog_real_math/README.md)
- **Check:** lint — L009

## S-15 — Range-based REAL comparison

- **Level:** MUST
- **Rule:** Do not use exact EQ/NE for REAL in analog_v1; select tolerance or hysteresis according to technical requirements.
- **Reason:** Representation errors and noise can make comparisons unstable.
- **Source:** repo_convention — [00_conformance/analog_compare_alarm](../30_templates/00_conformance/analog_compare_alarm/README.md)
- **Check:** lint — L010

## S-16 — Insufficient safety information

- **Level:** MUST
- **Rule:** Ask the user about mechanisms, power-loss states, stored energy, interlock, sensors, safe positions, and stop requirements if unclear; if information is insufficient, provide only a conditional design and do not provide operating parameters assumed to be safe.
- **Reason:** The safe state depends on the machine.
- **Source:** repo_convention — [G09_projects/pneumatic_pick_place_station](../30_templates/G09_projects/pneumatic_pick_place_station/README.md)
- **Check:** manual — Additional design, no source; user confirms the risk assessment

## S-17 — Life safety applications

- **Level:** MUST
- **Rule:** Do not provide a standard PLC as a complete life protection solution; warn that a safety-rated design, PL/SIL assessment according to applicable standards, expert review, and independent validation are required.
- **Reason:** Standard control requires independent protection where there is a risk of injury.
- **Source:** 2858fe1bb0a9, PDF page 53
- **Check:** manual — Risk assessment records; specific PL/SIL requires separate standards references

## S-18 — Overload and permissive

- **Level:** MUST
- **Rule:** For motors, identify overload feedback, circuit breaker status, and permissive conditions; do not run when the permissive is lost.
- **Reason:** Protect equipment during overload or when run conditions are absent.
- **Source:** 6a68d631c972, PDF pages 43, 44
- **Check:** testcase — Overload; circuit breaker off; opposite direction request

## S-19 — Load feedback monitoring

- **Level:** MUST
- **Rule:** Compare commands and contactor/drive feedback if available; report a fault and inhibit operation if the allowed time is exceeded.
- **Reason:** Detect unresponsive or jammed actuators.
- **Source:** repo_convention — [G10_textbook_projects/motor_starter_permissive_reversing](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/README.md)
- **Check:** testcase — Command present without feedback; feedback remains after switch-off

## S-20 — Communication loss

- **Level:** MUST
- **Rule:** Check data freshness, Busy/Done/Error, timeout; return commands to a safe state on communication loss; do not treat stale data as valid.
- **Reason:** The last value may no longer reflect the device state.
- **Source:** repo_convention — [G05_comm/rtu_timeout_retry](../30_templates/G05_comm/rtu_timeout_retry/README.md)
- **Check:** testcase — Timeout; stale data; recovery

## S-21 — Axis limits

- **Level:** MUST
- **Rule:** Inhibit motion toward an active limit; allow absolute motion only when homed and coordinate limits are valid; verify suitable physical stopping mechanisms.
- **Reason:** Prevent motion beyond the travel range.
- **Source:** repo_convention — [G07_motion/axis_soft_limits_guard](../30_templates/G07_motion/axis_soft_limits_guard/README.md)
- **Check:** testcase — Limit in each direction; not homed; coordinates out of range

## S-22 — Actuator-specific safe state

- **Level:** MUST
- **Rule:** Determine the state upon loss of electrical power or air supply, whether valves are spring-return or position-holding, suspended loads, and stored energy; do not assume all outputs set to FALSE are safe.
- **Reason:** Some actuators require energy retention or control to prevent falling.
- **Source:** repo_convention — [G09_projects/pneumatic_pick_place_station](../30_templates/G09_projects/pneumatic_pick_place_station/README.md)
- **Check:** manual — Additional design, no source; energy diagram and risk assessment

## S-23 — Do not write to input

- **Level:** MUST
- **Rule:** Do not write to the input image from machine logic; simulation signals and HMI must have separate interfaces.
- **Reason:** Prevent falsification of actual feedback and incorrect write permissions.
- **Source:** repo_convention — [00_conformance/start_stop](../30_templates/00_conformance/start_stop/program.ladder.json)
- **Check:** lint — L004

## S-24 — Independent trip

- **Level:** MUST
- **Rule:** Overtemperature, overflow and dry-run protection, when required as safety functions, must have independent measures based on the risk assessment; software trips are supplementary only.
- **Rationale:** Standard logic may lose its state on cold start.
- **Source:** repo_convention — [G04_analog/high_high_trip](../30_templates/G04_analog/high_high_trip/README.md)
- **Check:** manual — Review the protection schematic and test actual faults

## S-25 — Separate step stopping and recovery

- **Level:** MUST
- **Rule:** On Stop or trip, cancel step commands; bring the machine to a defined logical state. Perform homing or recovery only through a separate procedure with a permissive and a new command.
- **Rationale:** Idle logic does not prove that the mechanism has returned to Home.
- **Source:** repo_convention — [G03_sequence/pneumatic_sequence](../30_templates/G03_sequence/pneumatic_sequence/README.md)
- **Check:** testcase — Stop at each step; reconfirm Home before Start

## S-26 — No automatic drive reset by default

- **Level:** MUST
- **Rule:** Limit and monitor drive resets; reset only at standstill and under conditions permitted by the manufacturer. AutoRestart defaults to FALSE; exceptions require a reviewer to assess the risks separately.
- **Rationale:** Repeated resets may mask faults or cause motion.
- **Source:** repo_convention — [G06_drive/vfd_fault_auto_reset](../30_templates/G06_drive/vfd_fault_auto_reset/README.md)
- **Check:** testcase — Reset attempts exhausted; fault persists; AutoRestart FALSE
