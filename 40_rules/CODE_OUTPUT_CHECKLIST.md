# Checklist before returning code

Verification level of the rule set: at most **software_checked**. See [README](README.md) for priority and scope.

## C-01 — Confirm requirements

- **Level:** MUST
- **Rule:** Ask for all details on CPU, IDE, I/O, voltage, NC/NO logic, sequence, cycle, units, fault states and safety; apply S-16 before finalizing code.
- **Reason:** Missing data leads to incorrect mapping and fault responses.
- **Source:** repo_convention — [G09_projects/pneumatic_pick_place_station](../30_templates/G09_projects/pneumatic_pick_place_station/README.md)
- **Check:** manual — Checklist of confirmed requirements and assumptions

## C-02 — Consult sources matching the profile

- **Level:** MUST
- **Rule:** Consult the manual and closest template; record doc_id + 1-based PDF page for knowledge obtained from sources; mark additional design as unsourced when unverified.
- **Reason:** Prevent use of the wrong instruction or page.
- **Source:** repo_convention — [G10_textbook_projects/motor_starter_permissive_reversing](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/README.md)
- **Check:** manual — Cross-check the cited page

## C-03 — ST and Ladder Outputs

- **Level:** MUST
- **Rule:** Provide ST and Ladder with equivalent semantics, an I/O table and target notes; if outside the IR scope, clearly identify unsupported parts and do not generate approximate logic.
- **Reason:** Ensure the two representations can be cross-checked.
- **Source:** repo_convention — [00_conformance/start_stop](../30_templates/00_conformance/start_stop/program.ladder.json)
- **Check:** manual — Cross-check ST, IR and Ladder

## C-04 — Validate before delivery

- **Level:** MUST
- **Rule:** Use validate_code for IR with lint and testcase, or ladder_ir.py validate and plc_lint.py; run ST/IL simulation via evaluate_templates when appropriate. Fix errors and review warning/info.
- **Reason:** Schema does not prove operational logic.
- **Source:** repo_convention — [00_conformance/start_stop](../30_templates/00_conformance/start_stop/program.ladder.json)
- **Check:** manual — Actual results of validation commands

## C-05 — Test fault scenarios

- **Level:** MUST
- **Rule:** Add testcase coverage for first scan, Stop, sensor/drive faults, timeout, reset, held Start, interlock and analog boundaries as applicable. Prove invariants for critical loads.
- **Reason:** Happy path is insufficient to verify protection.
- **Source:** repo_convention — [G03_sequence/step_sequence](../30_templates/G03_sequence/step_sequence/README.md)
- **Check:** testcase — Fault cases and machine-specific properties

## C-06 — Declare assumptions and cold start

- **Level:** MUST
- **Rule:** Document proposed addresses, polarity, units, retentive settings, time base, safe values, startup procedure and items requiring confirmation on the target.
- **Reason:** Reduce the risk of incorrect deployment.
- **Source:** repo_convention — [G08_system/runtime_hour_meter](../30_templates/G08_system/runtime_hour_meter/README.md)
- **Check:** manual — README or handover section

## C-07 — Accurate verification status

- **Level:** MUST
- **Rule:** Record software_checked only if software checks have run successfully; clearly state that IDE import/build and real PLC testing have not been performed; if checks have not been run, report them as unchecked.
- **Reason:** Do not equate the model with actual equipment.
- **Source:** repo_convention — [G10_textbook_projects/ratio_blending_control](../30_templates/G10_textbook_projects/ratio_blending_control/README.md)
- **Check:** manual — Execution log and verification scope

## C-08 — Sources and items requiring review

- **Level:** MUST
- **Rule:** Cite the source of each technical decision, list additional design elements, unresolved warning items and conditions requiring user confirmation.
- **Reason:** Help reviewers check sources and limitations.
- **Source:** repo_convention — [G10_textbook_projects/cascade_temp_flow_control](../30_templates/G10_textbook_projects/cascade_temp_flow_control/README.md)
- **Check:** manual — Source table and check results
