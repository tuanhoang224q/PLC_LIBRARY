# PLC_LIBRARY integrity report

- Generated UTC: 2026-12-09T18:03:23.296193+00:00
- Checks: duplicates, instruction_schema, memory_maps, source_trace, sync, templates, verification
- Findings: 19 (errors 16, warnings 3)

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

- [warning] 20_structured/memory_maps/panasonic_fp0r_devices.json - Special internal relay [14400,14623] và Always ON/OFF and scan pulse [14416,14418] cùng area/model
- [warning] 20_structured/memory_maps/panasonic_fp0r_devices.json - Special data register [90000,90439] và Self-diagnostic error code [90000,90000] cùng area/model
- [warning] 20_structured/memory_maps/panasonic_fp0r_devices.json - Special data register [90000,90439] và Scan time [90022,90024] cùng area/model

### SOURCE_PAGE_MISSING (16)

- [error] 30_templates/G04_analog/README.md - line 18: 2858fe1bb0a9 chưa khai báo trang nguồn
- [error] 30_templates/G04_analog/README.md - line 22: 8a53125452ab chưa khai báo trang nguồn
- [error] 30_templates/G05_comm/meter_dint_word_order/vendor_comm.md - line 41: 59d55abddfe3 chưa khai báo trang nguồn
- [error] 30_templates/G05_comm/README.md - line 21: 85a91e278b26 chưa khai báo trang nguồn
- [error] 30_templates/G07_motion/two_axis_pick_place/vendor_motion.md - line 33: 31932c6bc71b chưa khai báo trang nguồn
- [error] 30_templates/G08_system/README.md - line 21: 42ccf0ec3a21 chưa khai báo trang nguồn
- [error] 30_templates/G08_system/README.md - line 21: 2858fe1bb0a9 chưa khai báo trang nguồn
- [error] 30_templates/G08_system/README.md - line 21: 63b123cc9026 chưa khai báo trang nguồn
- [error] 30_templates/G08_system/README.md - line 21: 8d9225e42bea chưa khai báo trang nguồn
- [error] 30_templates/G09_projects/README.md - line 11: 316d537c3afb chưa khai báo trang nguồn
- [error] 30_templates/G09_projects/README.md - line 12: f68fdb80e0e9 chưa khai báo trang nguồn
- [error] 30_templates/G09_projects/README.md - line 13: aa1f01fc1069 chưa khai báo trang nguồn
- [error] 30_templates/G09_projects/README.md - line 14: 6c11a7ce365e chưa khai báo trang nguồn
- [error] 30_templates/G09_projects/README.md - line 15: 9d6386c3bf57 chưa khai báo trang nguồn
- [error] 30_templates/G10_textbook_projects/README.md - line 3: 6a68d631c972 chưa khai báo trang nguồn
- [error] 30_templates/G10_textbook_projects/README.md - line 3: 22256a8f4e25 chưa khai báo trang nguồn
