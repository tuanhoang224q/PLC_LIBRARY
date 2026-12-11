# vfd_status_word_decode - phase 6.6 - S39 flow B - analog_v1 - software_checked

## Use cases

Bench setup for decoding all 16 bits of the status word received from the driver. Status labels on bits 0–4 are **configurable simulation conventions**. A VFD manual is required to map labels to actual bits in `STATUS1`/`Status`.

## Variables and FX3U mapping

`program.ladder.json` → `bindings.mitsubishi_fx3u` contains the complete mapping. `Always` and `CommOK` are BOOL inputs X. `StatusWord` is an INT input D (16-bit raw bit pattern sample). `UnsignedStatus` is a DINT output D occupying two words. `Ready`, `Running`, `Fault`, `Warning`, `AtSetpoint`, `Bit5`…`Bit15` are BOOL outputs Y. `Quotient`, `Half`, `Twice`, and `Remainder` are internal DINT values, each occupying two D registers. `Always` is supplied as TRUE by the adapter while the task is running.

## Abstract inverter interface

The adapter updates `StatusWord` and `CommOK` at the start of each 100 ms scan. `StatusWord` reflects the **most recent successful read** and retains its value when communication is lost. `CommOK=FALSE` causes all status bit outputs to be FALSE so stale data is not used. `UnsignedStatus` still represents the raw bit pattern for diagnostics and is meaningful only when `CommOK=TRUE`. `DrvRunning`, `DrvFault`, `FreqOut`, and other states used by applications are derived by the adapter from bits verified against the manual and updated on each poll. This sample has no Req/Done/Error. The driver fully handles the polling cycle and timeout. For drivers with Done/Error pulses, copy the new word only when Done is valid and maintain `CommOK` based on data age.

| Convention bit | Output | Source confirming logical status | Native bit |
|---|---|---|---|
| 0 | Ready | S7-1200 outputs `INHIBIT`, `RUN_EN`; `2858fe1bb0a9` p.924 | VFD manual required |
| 1 | Running | S7-1200 `RUN_EN`, S7-200 SMART `Run_EN`; `2858fe1bb0a9` p.924, `e01b21f7169d` p.581 | VFD manual required |
| 2 | Fault | S7-1200 `FAULT`, S7-200 SMART `Fault`; `2858fe1bb0a9` p.924, `e01b21f7169d` p.582 | VFD manual required |
| 3 | Warning | Simulation label only | VFD manual required |
| 4 | AtSetpoint | Simulation label only | VFD manual required |
| 5–15 | Bit5…Bit15 | Raw bits for comparison | VFD manual required |

S7-200 SMART describes `Status` as a raw status word with a status diagram in manual `e01b21f7169d` p.581. The repository text extract does not contain the bit-mapping diagram. Therefore, bit positions cannot be inferred from library pin names.

## Logic theo rung

First rung `INT_TO_DINT(StatusWord)`. If negative, add 65536 to obtain a non-negative value from 0 to 65535. For bit `i` (0–15), rung `Quotient := UnsignedStatus DIV 2^i`; `Half := Quotient DIV 2`; `Twice := Half × 2`; `Remainder := Quotient - Twice`. BOOL bit `i` is TRUE when `CommOK` and `Remainder=1`. All divisions use a constant denominator other than 0. Calculations use non-negative DINT values, with no bit-in-word instruction or REAL arithmetic.

## Safety, assumptions and limitations

All BOOL values become invalid when `CommOK=FALSE`. Do not infer `Ready` from `Running`. All flags are independent raw bits. Data retains its previous value on communication loss for diagnostics only and does not generate run commands. Stop logic, FaultReset, direction interlock, frequency clamping, and restart prevention belong to the application control layer. This sample only decodes feedback on a bench setup. E-stop/STO is implemented independently in hardware.

## Vendor-specific mapping

`vendor_drive.md` describes Mitsubishi FR IVCK/IVDR and monitor codes, S7-1200 `STATUS1` and S7-200 SMART `Status`, Veichi VC MODRW, and Inovance. Register addresses, status bits, and scaling must come from the manual for the exact VFD model.

## Files and regeneration

Source `program.ladder.json`, tests `testcases.json`. The four files `program.st`, `program.fx3u.il`, `program.plcopen.xml`, and `siemens_lad.md` are generated only by the following command:

```powershell
python tools/ladder_ir.py export 30_templates/G06_drive/vfd_status_word_decode/program.ladder.json --out 30_templates/G06_drive/vfd_status_word_decode
```

## Testing

Check each bit 0–15, the words 0, 1, -32768 (0x8000), -1 (0xFFFF), 0x5555, 0xAAAA, and `CommOK` fault/recovery. Invariants check the unsigned range and flags during communication loss. Verification level `software_checked`.
