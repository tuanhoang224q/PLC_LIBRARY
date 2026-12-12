# Cold-start correction proposal — motor_start_stop

## Changes

- Copy the `30_templates/G01_basic/motor_start_stop` template into this proposal folder.
- In Ladder-IR, add `StartReleasedPrev` (BOOL, internal, FX3U M100, nonretentive, initial FALSE). Rung r1 energizes KM only when `StopOK AND OverloadOK AND ((StartPB AND StartReleasedPrev) OR KM)`. Rung r2 writes `StartReleasedPrev := NOT StartPB` after r1 to store the released state for the next scan.
- Regenerate `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` from the modified Ladder-IR using `python tools/ladder_ir.py export`. Add a cold-start case to `testcases.json`; modify the existing overload case to begin with one scan of StartPB=FALSE. Update the copied README.
- Behavior: StartPB held TRUE from the first scan does not energize KM or RunLamp. Start must be released for at least one scan, then pressed again. Loss of StopOK or OverloadOK de-energizes KM, and it does not restart while Start remains held.

## Verification results

Command actually run from the project root:

`python tools/plc_validate.py tracking/proposals/coldstart/motor_start_stop/program.ladder.json --testcases tracking/proposals/coldstart/motor_start_stop/testcases.json`

- Exit code 0, `valid=true`, `ok=true`, `errors=[]`.
- 4/4 cases PASS, 0 FAIL, 29 simulated scans total. The 11-scan cold-start case passed, including Start TRUE on the first scan, held TRUE for multiple scans, released and pressed again, and Start held through Stop before Stop was restored.
- Lint: 0 errors, 0 warnings, 1 info `L011` at r1. Reading `StartReleasedPrev` before writing it in r2 is intentional so the previous scan's value is used.
- The test suite simulates ST-subset and FX3U IL-subset logic; it has not been imported or compiled in an IDE and has not been run on a physical PLC.

## Remaining risks

- Verify that `M100` belongs to a non-retentive area during power-up/RUN transitions on the FX3U and under the project settings; if the bit is not reset at startup, the anti-restart mechanism may be incorrect.
- Check CPU output behavior during STOP/RUN, the startup scan, and the non-retentive state of `KM` on actual hardware; the `cold_nonretentive` model does not prove warm-restart behavior or physical I/O behavior.
- The NC Stop button, overload protection contact, independent E-stop, and contactor interruption circuit must be checked on the actual system under S-01/S-02/S-07; this template has not been approved for machine operation.
