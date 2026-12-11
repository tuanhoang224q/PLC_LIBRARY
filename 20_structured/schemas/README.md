# PLC Data Schemas — Version 1.0

JSON Schema Draft 2020-12. Each schema is self-contained and does not load $ref from the network. Validate with `tools/ladder_ir.py validate <file> --schema <schema>`. The Python `jsonschema` package is required and is already installed on the machine.

| Schema | Purpose |
|---|---|
| ladder_ir | Rung programs with series/parallel expressions, NO/NC contacts, normal/set/reset coils, and TON/CTU blocks |
| instruction | Instructions, operands, types, scan/edge semantics, reset, and limits |
| memory_map | Memory areas, address radix, numeric limits, width, access permissions, and retention |
| error_code | Error codes stored as strings, causes, effects, and recovery sequences |
| module | Module code, compatible CPUs, signal channels, interfaces, parameters, and electrical limits |

Knowledge records must include `sources` (doc_id + 1-based physical page range), vendor/family, and verification. Do not guess values that are not confirmed by the documentation. Use `unknown`/null in supported fields and record the limitation. If required fields are incomplete, keep the record as a draft outside the verified knowledge set. `source_checked` does not mean `target_tested`.

Additional semantic checks: the last page must be >= the first page and must not exceed the registry. doc_id must exist. Area start <= end. range_min <= range_max. IDs must be unique within the set. FX X/Y addresses use radix 8. The start/end fields are integers after radix decoding, not the digit strings printed on the device. Retention must be recorded for the exact CPU and configuration.

This is the data contract for Phase 5, not an extracted knowledge base. Phase 4 does not convert INDEXED documents to STRUCTURED.
