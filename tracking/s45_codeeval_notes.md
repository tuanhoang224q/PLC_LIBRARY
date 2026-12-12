
## Start C - Phase 7.2

- 30 task folders generated; validate_code on all 30: 30/30 OK, 0 lint errors. Sources verified in extracted page markers and registry.

## Phase 7.2 Final Results - software_checked

- Created 30 tasks (ce01-ce30) and 90 JSON files, including 15 textbook tasks and 15 variants based on 5 test benches. I/O, thresholds, and specific test cases were additional design work. Names and descriptions were cross-checked against the G09/G10 templates. Some basic principles may overlap, but the tasks are minor variants.
- Actual distribution: 23/30 in Vietnamese (76,67%), 7 in English; 9/30 paraphrases (30%); 10 tasks each for FX3U, CODESYS, and S7-1200; 24 using core_scan_v1 and 6 using analog_v1; difficulty levels 1/2/3 distributed as 10/15/5.
- Textbook sources: 6a68d631c972 pages 20, 27-29, 37-38, 40-45; 22256a8f4e25 pages 769, 795-796, 851-853, 856-857, 2541-2542. Project sources: 316d537c3afb page 1; f68fdb80e0e9 pages 1-2; aa1f01fc1069 page 1; 6c11a7ce365e pages 1, 3; 9d6386c3bf57 pages 1, 3. Page markers were rechecked in the extracted text for all 30 tasks.
- `python tracking/_parallel/C/generate_code_tasks.py`: generated the task set, added a STOP case during the lift sequence in ce27, and fixed PLC family assignment by ID.
- `python tools/evaluate_code_eval.py --self-test`: 8/8 passed, including valid ST and behaviorally incorrect ST.
- `python tools/evaluate_code_eval.py`: 30/30 tasks, 232/232 cases, average score 100, and 0 lint errors. Report `tracking/code_eval_reference.json`.
- `python tools/evaluate_code_eval.py --mutate-check`: 88/103 mutations detected (85,44%), 15 escaped detection, 0 invalid mutations; exit 0. Report `mutation_results.json`.
- `python tools/evaluate_code_eval.py --answers <temporary folder>`: used copies of the 30 references and ST ce01; 30/30 Ladder tasks, 232/232 cases, average 100; ST 1/1 scored 100. Exit 0. The temporary folder was removed. Report `answer_results.json`.
- Ran `python tools/plc_validate.py <reference> --testcases <testcases>` directly for all 30 tasks: 30/30 OK, 0 lint errors. Exit 0.
- Python check: 96 product files are UTF-8 without BOM and do not match the regex for question marks inserted between letters or Unicode replacement characters. `run.log` contains a valid question mark in a URL parameter from an extracted document, not an encoding error. Logs are excluded from product-file checks.

### Explanation of 15 Mutations That Escaped Detection

 - ce06 Stable/Permit, ce07 MissingFlow/Running, ce08 Warning/Enable, ce17 EntryReady/Enable, and ce23 NoFeedback/CmdOn (5): the condition had already blocked the TON input, and TON was updated before the coil in the same scan, so the repeated contact did not change simulated behavior.
 - ce09 BatchReady/Active and NOT Clear, ce10 Quota/Enabled and NOT Clear, and ce18 LotDone/DispatchEnabled and NOT ResetLot (6): CTU reset had already taken priority before the coil when the condition was false. The repeated contact did not change the output.
 - ce15 LampB/NOT Clear (1): NextB had already been cleared before the coil in the same scan.
 - ce27 DownCmd, GripCmd, UpCmd/StopOK (3): Stage had already returned to 0 before the three coils during STOP. The STOP cases still passed after the repeated contacts were removed.

These explanations are based on execution order in the simulation profile. Keep the contacts explicit so readers can see the safety conditions. Mutation testing only checks removal of contacts from BOOL output coils and does not represent every type of PLC defect.

### Decision and Limitations

- Ladder uses four equally weighted criteria worth 25 points each: schema/semantics, interface, test pass rate, and zero lint errors. ST is scored separately on three criteria—parser, interface, and tests—when an interpreter is available. IR lint does not apply. If a parser/interpreter is unavailable, explicitly report that ST has not been fully scored.
- Only software verification has been completed. The programs have not been imported/compiled in an IDE or tested on a physical PLC. A reviewer must confirm that each variant is appropriate and that its semantics match the vendor. The candidate scorer was tested with a copy of the reference and one ST solution. It has not been evaluated against an independent set of AI-generated solutions.
