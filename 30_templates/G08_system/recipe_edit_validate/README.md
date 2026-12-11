# recipe_edit_validate – Read, edit, and validate recipes

## Function

Template for managing three recipes on a training rig. The HMI selects `RecipeNo` (1–3), reads the recipe on the rising edge of `ReadReq`, edits the three values `Edit_Temp`, `Edit_MixTime`, `Edit_Speed` and requests a save on the rising edge of `SaveReq`. The program writes all three parameters only when `EditEnable = TRUE`, `MachineRunning = FALSE`, the recipe number is valid, and all values are within limits. Errors are returned via `SaveReject` and `ErrorCode`; a successful save pulses `SaveDone` for one scan and updates `SavedNo`.

The three parameters use `INT` for temperature in **0,1 °C**, `DINT` for mixing time in **seconds**, and `INT` for speed in **0,01 Hz**. `EditEnable` is the permission verified by the HMI using a key/password; the template does not manage passwords itself.

## I/O table and Mitsubishi FX3U mapping

Example addresses are for a training model; connect the HMI and machine-level signals to the appropriate devices or tags before actual operation. The complete list is in `bindings.mitsubishi_fx3u` in `program.ladder.json`.

| Variable | Type, role | FX3U | Description |
|---|---|---|---|
| `RecipeNo` | INT input | D0 | HMI index, valid range 1–3 |
| `SaveReq` | BOOL input | X000 | Write request, rising-edge processing |
| `ReadReq` | BOOL input | X001 | Read request, rising-edge processing |
| `EditEnable` | BOOL input | X002 | Edit permission granted by HMI |
| `MachineRunning` | BOOL input | X003 | TRUE while running, inhibits writing |
| `Edit_Temp` | INT input | D2 | Value being edited on the HMI, 0–1500 |
| `Edit_MixTime` | DINT input | D4–D5 | Value being edited on the HMI, 1–36000 seconds |
| `Edit_Speed` | INT input | D6 | Value being edited on the HMI, 0–5000 |
| `SaveDone` | BOOL output | Y000 | One-scan pulse on successful save |
| `SaveReject` | BOOL output | Y001 | One-scan pulse when save is rejected |
| `ErrorCode` | INT output | D8 | Error code from the most recent save button press |
| `ReadDone` | BOOL output | Y002 | One-scan pulse on read completion |
| `Buffer_Temp` | INT output | D10 | Temperature read for HMI display |
| `Buffer_MixTime` | DINT output | D12–D13 | Time read for HMI display |
| `Buffer_Speed` | INT output | D14 | Speed read for HMI display |
| `SavedNo` | INT output | D16 | Recipe most recently saved successfully, 0 after cold start |
| `PrevSaveReq`, `PrevReadReq` | BOOL internal | M0, M1 | Previous-scan signal image |
| `SavePulse`, `ReadPulse` | BOOL internal | M2, M3 | Rising edges generated using memory bits |
| `RecipeValid` | BOOL internal | M4 | Index within 1–3 |
| `ReadAllowed`, `SaveAllowed` | BOOL internal | M5, M6 | Read and write permission conditions |

| Recipe | Temp (`INT`) | MixTime (`DINT`) | Speed (`INT`) | Internal variables and FX3U addresses |
|---|---:|---:|---:|---|
| R1 | 250 | 60 | 700 | `R1_Temp` D512, `R1_MixTime` D514–D515, `R1_Speed` D516 |
| R2 | 500 | 300 | 1800 | `R2_Temp` D518, `R2_MixTime` D520–D521, `R2_Speed` D522 |
| R3 | 1000 | 900 | 3500 | `R3_Temp` D524, `R3_MixTime` D526–D527, `R3_Speed` D528 |

Each recipe occupies a **six-word** block to facilitate testing `BMOV` at the integration layer. `DINT` occupies two consecutive words, with padding words in the remaining space. The corresponding default values are R1 25,0 °C / 60 s / 7,00 Hz, R2 50,0 °C / 300 s / 18,00 Hz, R3 100,0 °C / 900 s / 35,00 Hz.

## Sequence and error codes

`ReadReq` copies the selected recipe to the three `Buffer_*` outputs and then pulses `ReadDone`. The HMI displays or copies these three values to the `Edit_*` input area for the user to edit. Copying on the HMI side is an interface integration step, because `Edit_*` are HMI-owned inputs. Reading is permitted while the machine is running and does not change recipe values. A read request with an invalid `RecipeNo` is ignored, `ReadDone` remains FALSE and `Buffer_*` remains unchanged.

On an edge of `SaveReq`, the program sets `ErrorCode = 0`, checks each condition in the following priority order and permits the `MOVE` rungs to write the recipe only if the code remains 0.

| Code | Rejection condition | Priority |
|---:|---|---:|
| 5 | `MachineRunning = TRUE` | 1 – highest |
| 4 | `EditEnable = FALSE` | 2 |
| 6 | `RecipeNo` outside 1–3 | 3 |
| 7 | `ReadReq` and `SaveReq` both have rising edges | 4 – read still executes |
| 1 | `Edit_Temp` outside 0–1500 | 5 |
| 2 | `Edit_MixTime` outside 1–36000 | 6 |
| 3 | `Edit_Speed` outside 0–5000 | 7 |

Codes 6 and 7 are additional template conventions for handling invalid recipe numbers and simultaneous read/save requests. For a rejected save, `SaveReject = TRUE` for exactly one scan, and `ErrorCode` is retained until the next `SaveReq` edge. The rejected command consumes the edge, so the button must be released before retrying. `SaveDone`, `SaveReject` and `ReadDone` are always one-scan pulses. The `MOVE` instructions for each recipe execute sequentially in one simulated scan; the HMI layer must not modify the input set concurrently while a save request is being processed.

## Invariants, assumptions and limitations

- **Do not write while the machine is running**, when permission is missing, the recipe is invalid, data is out of range or simultaneous read/save requests occur. Unselected recipes retain their values. `SaveDone` and `SaveReject` are mutually exclusive.
- Out-of-range data is neither clamped to limits nor partially written. Error priority is determined within the same scan, with higher-priority errors masking lower-priority errors.
- Ideal scan model of 100 ms; internal read and write operations complete within one scan, **with no communication timer or timeout**. The thresholds of 0–150,0 °C, 1–36000 seconds and 0–50,00 Hz are only **simulation parameters**.
- `startup = cold_nonretentive`: all variables, including the three recipes, revert to their `initial` values on cold start. Data edited at runtime is not guaranteed to survive power loss. Actual deployment requires a configured latch/retentive area, a battery or an appropriate storage mechanism, and an initialization procedure that avoids overwriting stored recipes (see `vendor_system.md`).
- IR 1.1 `analog_v1` does not yet support arrays, indirect indexing or dedicated edge instructions. Each recipe has three `EQ` + `MOVE` branches; edges are constructed from `PrevSaveReq` and `PrevReadReq`.
- E-Stop, priority stop, load interlocks and safety circuits are handled independently by hardware and the machine control layer. The template only receives the `MachineRunning` status.

## Code generation and verification

`program.ladder.json` is the **single source of truth**. The files `program.st`, `program.fx3u.il`, `program.plcopen.xml` and `siemens_lad.md` are generated by the exporter. The **`software_checked`** level includes IR validation, exporter comparison and tests on ST/FX3U IL models. Verification on an IDE or actual PLC has not yet been performed.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
python tools/ladder_ir.py validate 30_templates/G08_system/recipe_edit_validate/program.ladder.json
python tools/ladder_ir.py export 30_templates/G08_system/recipe_edit_validate/program.ladder.json --out 30_templates/G08_system/recipe_edit_validate
python tools/evaluate_templates.py --group G08_system --only recipe_edit_validate --no-report
python tools/mutate_templates.py --group G08_system --only recipe_edit_validate --targets '^(SavePulse|ReadPulse|RecipeValid|ReadAllowed|SaveAllowed|SaveDone|SaveReject|ReadDone)$'
```

`testcases.json` tests cold start, reading three recipes, valid and boundary-value saves, button hold, edit permission, machine running, error code priority, invalid indices, simultaneous read/save and recipe independence. System mutation testing: `python tools/mutate_templates.py --group G08_system --only recipe_edit_validate --all --targets ".*"` detects 17/18; the surviving mutation has an equivalence rationale in `tracking/s41_review_sample.json`.
