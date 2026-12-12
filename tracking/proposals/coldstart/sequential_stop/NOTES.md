# Cold-start prevention proposal — sequential_stop

## Changes

- Copy the template from 30_templates/G02_timer_counter/sequential_stop into tracking/proposals/coldstart/sequential_stop.
- Add Initialized, a non-retentive BOOL bit defaulting to FALSE, mapped to M5 on FX3U.
- Rung r1 generates StartPulse only if StartPB AND NOT StartPrev AND Initialized. Rung r2 records StartPrev. Rung r2_init then sets Initialized = (StartPB OR NOT StartPB) to open the gate from the next scan onward. The OR of two complementary contacts is equivalent to TRUE in Ladder-IR 1.0.
- Start held TRUE during the first scan is sampled but does not generate StartPulse, so Run and the three Motor outputs remain off. Start must be released and pressed again to start.
- Regenerate program.st, program.fx3u.il, program.plcopen.xml, and siemens_lad.md from program.ladder.json using tools/ladder_ir.py. All four files were compared with the exporter output and returned MATCH.
- Add a cold-start case to testcases.json with Start TRUE on the first scan, Start held, Start released, and Start pressed again. Add an initial scan sampling Start FALSE before Start is pressed to each of the seven normal-run cases to preserve the timer reference point. The copied README.md was updated.

## Verification results

On 2026-12-11, only the validator was run directly on the copy. --self-test was not run.

- Command: python tools/plc_validate.py tracking/proposals/coldstart/sequential_stop/program.ladder.json --testcases tracking/proposals/coldstart/sequential_stop/testcases.json
  - valid=true, ok=true; 10/10 test cases passed, 0 failed. The cold-start test passed.
  - lint: error=0, warning=0, info=3. The three L011 notices for reading the previous scan state (Initialized, StartPrev, Motor3) are intentional.
  - The validator runs the ST-subset and FX3U IL-subset models.
- Command: python tools/plc_validate.py tracking/proposals/coldstart/sequential_stop/program.st --testcases tracking/proposals/coldstart/sequential_stop/testcases.json
  - valid=true, ok=true; 10/10 test cases passed, 0 failed, and the ST parser reported no errors.

## Risks to verify on the target PLC

- The mechanism relies on the cold_nonretentive state. Before deployment, verify that Initialized (M5), StartPrev (M1), Run (M4), Drain (M3), timers, and Motor commands are initialized when the PLC enters RUN. In particular, check STOP/RUN, warm restart, and memory-area configuration. If the CPU retains these bits across STOP/RUN, add a platform-specific first-scan reset mechanism (for example, M8002 on FX3U).
- Not yet imported/compiled in GX Works, CODESYS, or TIA Portal, and not tested on a physical PLC. Verify output configuration in STOP, actual scan/timer behavior, I/O, and state after power loss.
- Motor FALSE is a software command and does not establish that the machine is mechanically safe. E-stop, overload, contactors, and stored energy require independent measures based on the risk assessment and SAFETY.md (S-01, S-07, S-22).

Do not git commit or push. The original template and approvals.csv remain unchanged.
