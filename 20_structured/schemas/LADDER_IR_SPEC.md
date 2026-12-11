# Ladder-IR 1.0 — Execution Contract

Phase 4 scope is the representation standard and three comparison examples. This is not the full Ladder language, the Phase 6 production template set, or the Phase 7 test suite.

## Structure

`program.ladder.json` conforms to `ladder_ir.schema.json`. A program comprises variable declarations, ordered rungs, device mappings, sources, and assumptions. Each rung has one action; multiple actions must be split into multiple rungs to make write order explicit.

| Component | Meaning |
|---|---|
| contact, negated=false | NO logic: conducts when the bit is TRUE |
| contact, negated=true | NC logic: conducts when the bit is FALSE |
| series.children | Series branches, AND result |
| parallel.children | Parallel branches, OR result |
| coil normal | Writes the condition result for both TRUE and FALSE |
| coil set/reset | When the condition is TRUE, writes TRUE/FALSE; when FALSE, retains the value |
| ton | TON box with an instance, input, and preset_ms |
| ctu | Rising-edge counter box with an instance, count, reset, and preset |

NO/NC are logical value checks and do not assert the physical contact type outside the control cabinet. `StopOK` in the example is defined as TRUE when the permissive signal is healthy.

## Scan and state

- One cyclic task reads the input image at the start of the scan and processes rungs from top to bottom. A value written in an earlier rung is visible to later rungs in the same scan; the output image is applied when the runtime updates I/O.
- Each FB instance is called once per scan and is always called, even when the input is FALSE. Do not wrap a TON call in an IF on the input: doing so may skip the timer reset operation.
- Non-retentive cold start: BOOL FALSE; TON ET=0/Q=FALSE; CTU CV=0/Q=FALSE/edge memory FALSE. Warm start, retained areas, and multiple tasks are outside the profile.
- A seal-in coil reads the current Run value before writing it back. A variable cannot have multiple normal coils or mix normal with set/reset. The set/reset pair is processed in rung order: the last executed action wins.
- Read `instance.Q` only after the rung that calls the instance. TON ET and CTU CV are states described by the profile; schema 1.0 does not allow them as contact operands.
- Non-retentive TON: input FALSE sets ET=0/Q=FALSE; a continuously TRUE input for the preset duration sets Q=TRUE. Exact timing depends on the runtime tick and scan. The test model uses the first observed TRUE as t=0.
- CTU profile: increments by one only on a FALSE→TRUE edge; saturates at the fixed preset; reset has priority and sets CV/Q to 0/FALSE. Edge memory samples the count value each scan. Other profiles must declare separate behavior if saturation or reset differs.

## Required validation

The schema checks structure, types, and required fields. `ladder_ir.py` additionally checks duplicate names/addresses, valid references, input/output roles, one FB call, Q read order, duplicate coils, expression depth, timer values divisible by 100 ms, and preset limits. Aliases `X0`/`X000` are treated as the same address.

Source doc_id existence and page bounds are checked by `evaluate_ladder.py` for examples. Phase 5 knowledge extraction must perform the same checks against the registry; JSON Schema alone cannot verify PDF contents.

Unsupported in version 1.0: standalone edge contacts, arithmetic/comparison, arbitrary FBs, multiple tasks, interrupts, jumps, loops, retained memory areas, multiple writers to a variable, arrays, or structures. Tools must reject unsupported constructs and must not silently substitute approximate logic.

## Version and sources

A change that alters semantics must increment the major version and provide a migration. Do not change the meaning of a stored field by editing the documentation.

Internal source: Mitsubishi FX3 programming `doc_id=42ccf0ec3a21`, physical pages 96–109 (timers/counters), 185–193 (contacts/coils), 201–204 (ORB/ANB). IR is an internal design based on these semantics, not a format published by Mitsubishi or PLCopen.

## Addendum 1.1 — analog_v1 profile (S36)

This is an **additive** extension and does not change core semantics: IR core_scan_v1 version 1.0 remains valid and the exporter preserves its bytes. Analog files use schema_version 1.1; the schema branches by profile and still applies all 1.0 constraints to core. Because no existing field meaning changes, no major-version increment or migration is required for the 27 existing programs. Compare or numeric actions must not be used in core files.

`analog_v1` inherits contact, series/parallel, normal/set/reset coils, TON/CTU, and the core scan contract. It adds INT/DINT/REAL, input/output/internal roles, initial default 0, and retentive=false. BOOL still defaults to initial FALSE; instances initialize as in core. Each numeric operand is a variable name or `{type,value}` object; no implicit conversion. Numeric input is the analog module image, with the module range declared by each sample. Non-finite literals/initials, non-integer values, and values outside the type range are rejected.

| Structure | New fields | Contract |
|---|---|---|
| compare | op="compare", operator, in1, in2 | GT/GE/LT/LE/EQ/NE, same type; BOOL result, used in series/parallel |
| move | kind="move", condition, src, dst | src and dst have the same numeric type |
| math | kind="math", condition, operator, in1, in2, out | ADD/SUB/MUL/DIV; all three operands have the same type |
| convert | kind="convert", condition, operator, src, dst | INT_TO_REAL, DINT_TO_REAL, REAL_TO_INT, REAL_TO_DINT, INT_TO_DINT |
| limit | kind="limit", condition, mn, in, mx, out | INT/DINT of the same type; MN ≤ MX; min(MX,max(MN,IN)) |

REAL EQ/NE are rejected because exact equality is unstable after float32 quantization and does not express engineering tolerance. Use two range comparisons. REAL LIMIT has no corresponding FX instruction in this scope; construct it using compare+move. TON.ET and CTU.CV cannot be used as operands.

`condition` is EN: FALSE does not calculate or write the destination; TRUE executes once per scan, with no pulse variant. Multiple numeric actions may write the same variable in rung order; the last wins. The destination may alias a source. Input writes are prohibited. Duplicate/mixed BOOL coil rules are unchanged.

INT/DINT are 16/32-bit two's-complement: arithmetic results retain the low bits, including MUL and DIV; the quotient truncates toward zero. Native FX DIV reports overflow for MIN/-1, so the exporter handles this separately with a branch returning MIN to satisfy the wrap contract. Division by zero is a model runtime error (both ST and IL); the validator does not infer or prove that the divisor is nonzero. Samples must guard with EN and state this in the README.

REAL is IEEE754 binary32, quantized at input, literal, initial, and every operation. The selected FX scope includes only 0 and finite normal numbers; NaN/Inf, overflow, and subnormal/underflow are rejected or reported as model runtime errors (manual pp. 158–160). REAL→integer truncates the fractional part toward zero; do not use CODESYS REAL_TO_INT, which rounds. Conversion outside the destination range is not covered by wrap: samples must guard it, and the model reports an error, using the conservative ranges in ANALOG_V1_NOTES.

INT occupies one D; DINT/REAL occupy Dn and Dn+1, low word first. An even starting address is recommended but not required. The validator checks every occupied word, not just the starting address. Analog reserves D7000–D7999/M7000–M7679 for the exporter; user variables must not overlap them. Each REAL comparison reserves 3 temporary M bits in a rung (M7000–M7677), so a rung can contain at most 226 REAL comparisons; the validator rejects any excess (S36). M8000 and M8002 are system bits used in generated code. Order, roles, Q-read-before-call, and depth limits are still checked.

Execution models run the **exported text**; they do not use IR to calculate answers on behalf of the exporter. IL uses actual word memory to expose writes overflowing into the next D; ST reads declarations/expressions. `evaluate_templates.py` runs analog scans via `--group 00_conformance --only analog_scale_int analog_compare_alarm analog_real_math`; G01–G03 defaults remain unchanged. Integer expected values are exact; REAL uses absolute tolerance, default 1e-4, or `{value,tol}`; ST/IL comparison uses relative tolerance 1e-6 with abs_tol=0. Invariants are interpreted using an AST whitelist, with no Python eval. Examples and limits for template authors are in [ANALOG_V1_NOTES.md](ANALOG_V1_NOTES.md).
