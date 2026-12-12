# Cold-start proposal — selective_branch

## Changes

- Copy the original template into this proposal folder and keep the original unchanged pending approval.
- Add the non-retentive internal bit Initialized (FX3U M19), defaulting to FALSE. The final program rung r48 SETs this bit during the initialization scan.
- Rung r1 generates StartPulse only when Initialized AND StartPB AND NOT StartPrev. StartPrev is still updated on every scan, so holding StartPB TRUE when the CPU enters RUN does not generate a run command, including on subsequent scans. Only releasing and pressing it again generates a rising edge.
- Regenerate ST, Ladder-IR JSON, FX3U IL, PLCopen LD XML, and the Siemens LAD description from the modified Ladder-IR.
- Add a test case with StartPB=TRUE on the first scan, held continuously, then released and pressed again. Insert an initial scan with StartPB=FALSE into the 17 cases that previously assumed Start was pressed on the first scan. Total 20 cases.

## Verification results

Command run from the repository root:

```text
python tools/plc_validate.py tracking/proposals/coldstart/selective_branch/program.ladder.json --testcases tracking/proposals/coldstart/selective_branch/testcases.json
```

- Exit code 0. valid=true; ok=true; errors=0.
- Testcases: 20 passed, 0 failed, including a 6-scan cold-start case.
- Lint: 0 errors, 1 warning L003 at r48, and 8 info L011.
- Additional checks: all six files differ from the original template; ST/FX3U IL/XML/Siemens include Initialized, and the XML can be read with ElementTree.

## Risks and limitations

- L003 warns that Initialized uses a one-way SET without RESET. This is intentional for a one-time initialization bit during the RUN cycle. Verify that M19/Initialized and the step bits are non-retentive across STOP→RUN or power loss on the target device.
- L011 results from reading the previous scan's final state, including Initialized, StartPrev, ResetPrev, and the step bits. This ordering is intentional under core_scan_v1.
- The validator checks only the ST-subset and FX3U IL-subset software models. They have not been imported/compiled in GX Works, CODESYS, or TIA Portal, tested on a physical PLC, or verified for STOP→RUN/warm-restart behavior, output state while the CPU is in STOP, or actual hardware.
- Requirement S-07 must verify startup and I/O/retentive policies on the target CPU; S-01, S-04, and S-22 require assessment of the independent safety circuit, hardwired interlocking, and mechanism safe state before deployment.
