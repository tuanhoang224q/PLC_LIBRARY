# PLC_LIBRARY integrity report

- Generated UTC: 2026-12-11T14:45:34.386341+00:00
- Checks: duplicates, instruction_schema, memory_maps, source_trace, sync, templates, verification
- Findings: 3 (errors 0, warnings 3)

## Measured repository counts

- error_code_records: 122
- instruction_json_files: 1373
- instruction_records: 1373
- instructions_done_rows: 1373
- memory_maps: 9
- registry_documents: 776
- template_folders: 76
- template_markdown_files: 133
- templates_done_rows: 79

## Findings by code


### MEMORY_OVERLAP_REVIEW (3)

- [warning] 20_structured/memory_maps/panasonic_fp0r_devices.json - Special internal relay [14400,14623] and Always ON/OFF and scan pulse [14416,14418] in the same area/model
- [warning] 20_structured/memory_maps/panasonic_fp0r_devices.json - Special data register [90000,90439] and Self-diagnostic error code [90000,90000] in the same area/model
- [warning] 20_structured/memory_maps/panasonic_fp0r_devices.json - Special data register [90000,90439] and Scan time [90022,90024] in the same area/model
