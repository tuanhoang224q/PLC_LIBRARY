# analog_v1 — S36 handoff for four sample flows

Select `"schema_version":"1.1", "profile":"analog_v1"`. Keep the scan, sources, assumptions structure and one action per rung as in core. Verification level is **software_checked**, not yet imported/built in an IDE or run on a PLC. The three `00_conformance/analog_*` folders are infrastructure checks only and do not count as Phase 6.4 samples.

## Variables and operands

```json
{"name":"Raw","type":"INT","role":"input","initial":0,"retentive":false}
```

Numeric types: signed 16-bit INT, signed 32-bit DINT, REAL float32; `initial` defaults to 0. Roles are input/output/internal. BOOL/TON/CTU retain the core rules. `bindings.mitsubishi_fx3u`: INT uses one D, DINT/REAL use two consecutive Ds, so choose an even starting address. The validator detects overlap across both words, including reverse-order declarations. Use only D0–D6999 and M0–M6999; D7000–D7999 and M7000–M7679 are reserved for the exporter. Do not use these temporary areas in external programs.

Do not allocate D7000–D7999 as file registers. M7680–M7999 are not valid ordinary M devices on FX3U.

Operands are variable names or `{"type":"REAL","value":100.0}`. No implicit type conversion; both compare operands and all math, move, and limit operands/destinations must have the same type. Do not read TON.ET/CTU.CV. Numeric inputs must specify the actual module and raw range in the README. **Do not assume** 0–4000, 0–32000, or 0–27648.

## Conditions and actions

`compare` uses the `operator` field (`op` identifies the expression type). Place it in series/parallel like a contact:

```json
{"op":"compare","operator":"GT","in1":"Level","in2":{"type":"REAL","value":100.0}}
```

GT/GE/LT/LE/EQ/NE are available; REAL supports only GT/GE/LT/LE. Check approximate REAL equality using a tolerance range, not EQ/NE. The action examples below use the declared BOOL `Enable`:

```json
{"kind":"move","src":"Raw","dst":"SavedRaw","condition":{"op":"contact","ref":"Enable","negated":false}}
```

```json
{"kind":"math","operator":"MUL","in1":"Level","in2":{"type":"REAL","value":0.5},"out":"HalfLevel","condition":{"op":"contact","ref":"Enable","negated":false}}
```

```json
{"kind":"convert","operator":"INT_TO_REAL","src":"Raw","dst":"RawReal","condition":{"op":"contact","ref":"Enable","negated":false}}
```

```json
{"kind":"limit","mn":{"type":"INT","value":0},"in":"Raw","mx":{"type":"INT","value":4000},"out":"ClampedRaw","condition":{"op":"contact","ref":"Enable","negated":false}}
```

Math: ADD/SUB/MUL/DIV. Convert: INT_TO_REAL, DINT_TO_REAL, REAL_TO_INT, REAL_TO_DINT, INT_TO_DINT. LIMIT supports only INT/DINT; clamp REAL using an initial move followed by compare+move for the two bounds. Values are written immediately within the scan; multiple rungs may write the same numeric variable, with the last executed rung winning. EN FALSE leaves the destination unchanged, including when the destination aliases a source. Do not write inputs.

## Semantics to preserve in samples

- Each REAL comparison uses 3 temporary M bits (DECMP), released after each rung: **a maximum of 226 REAL comparisons per rung**. The validator rejects rungs exceeding the limit; split conditions into intermediate bits in an earlier rung if needed. INT/DINT comparisons use no temporary bits (S36).
- Do not name variables with the `__literal_` prefix: the test harness uses this prefix for constants. Since S36, the harness avoids collisions automatically, but keep the convention for readability.
- INT/DINT ADD/SUB/MUL and DIV results retain the low 16/32 bits (wrap). Integer division truncates toward zero. The exporter reserves temporary areas for the full product/quotient+remainder and copies the result to the destination. MIN/-1 has a separate wrap branch because native FX DIV reports an error for this case.
- REAL is rounded to float32 at input, literal, and each operation. NaN/Inf, REAL overflow, and subnormal/underflow are unsupported and cause model errors. Do not treat float32 differences as physical hysteresis.
- REAL→integer conversion truncates toward zero: FX INT/DINT, ST `DINT_TO_INT(TRUNC(x))` or `TRUNC(x)`. CODESYS `REAL_TO_INT` rounds and must not be used as a substitute. Conservative input limits: INT −32768..32767; DINT −2147483583..2147483583 per p. 520. Clamp values outside the range before conversion; out-of-range values are outside the integer operation's wrap contract.
- Every DIV must be guarded when the denominator may be zero. INT/DINT use NE 0; REAL uses the branch `(den > eps) OR (den < -eps)`. Do not use REAL NE. The validator does not prove the condition; both ST and IL models report an explicit error if division by zero executes.
- LIMIT requires MN ≤ MX; the model reports an error if the bounds are reversed. EN FALSE does not execute the calculation. Do not use pulse P instructions: analog operations execute continuously on each scan while EN is true.
- Writable numeric initial values are loaded by IL on the first scan using M8002; inputs are supplied by the module image. Even when using D addresses in the default latch range, the program must perform a cold start according to the profile; warm restart/multi-task are out of scope.

## Numeric tests and validation commands

```json
{
  "template":"my_analog_template",
  "scan_ms":100,
  "tolerance":0.0001,
  "invariants":["Level >= 0.0", "Level <= 100.0"],
  "cases":[{"name":"midpoint","steps":[
    {"in":{"Enable":true,"Raw":2000},"scans":2,
     "expect_each":{"ClampedRaw":2000,"Level":{"value":50.0,"tol":0.001}}}
  ]}]
}
```

INT/DINT comparisons are exact; REAL expected values use the file-level **absolute tolerance** (default 1e-4) or `{value,tol}`. ST/IL compare every variable on every scan using a separate relative tolerance of 1e-6, not the test tolerance to mask exporter errors. An input omitted in the next step retains its previous image. Invariants accept only Boolean values, variables, numbers, and safe comparisons; no Python functions/eval.

Run `python tools/evaluate_templates.py --group <group> --only <folder> --no-report`. For the three examples: `--group 00_conformance --only analog_scale_int analog_compare_alarm analog_real_math`. `evaluate_ladder.py --no-report` checks schema/determinism and retains the core checks; analog scans are run by **evaluate_templates**. Set `PYTHONIOENCODING=utf-8`, `PYTHONDONTWRITEBYTECODE=1`.

XSD: `powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder <folder> -Expected <count> -ReportPath <report>`. XSD validity does not prove EN semantics, overloads, library availability, or IDE import; build and test on the target before raising the verification level.

Sources and the detailed mapping table are in [CONVERSION_RULES.md](CONVERSION_RULES.md). Pay particular attention to PDF pp. 519–520 (INT/DINT), p. 489 (DECMP), pp. 277–282 (MUL/DIV), and pp. 663–665 (LIMIT) in `42ccf0ec3a21`. Siemens NORM_X/SCALE_X: `2858fe1bb0a9`, pp. 92, 268–269.
