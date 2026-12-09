# analog_compare_alarm

S36 analog_v1 conformance; not a G06.4 production template. Status: software_checked.

Inputs are synthetic; Raw, where present, represents an explicitly chosen 0..4000 module range. Read the actual module manual before mapping I/O. Reserve D7000..7999 as ordinary registers, not file registers; reserve M7000..7679 for exporter scratch. Enable FALSE holds numeric destinations. Division is guarded by a nonzero comparison (REAL: positive or negative, never EQ/NE); testcases must not execute division by zero. REAL-to-integer truncates toward zero and requires a representable result. Integer arithmetic wraps. LIMIT is integer-only; REAL clamps use compare + move.

Run `python tools/evaluate_templates.py --group 00_conformance --only analog_compare_alarm --no-report`. See `20_structured/schemas/ANALOG_V1_NOTES.md` for profile constraints and sources.
