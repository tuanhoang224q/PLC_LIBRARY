# Kiểm kê chỉ dẫn agent – Luồng A

> Token là ước lượng chars/4, không phải số token thực của model. `static_reference_count` là số tham chiếu đường dẫn trong văn bản/mã nguồn, không phải telemetry.

## File agent có thể đọc

| File | Bytes | Dòng | Token ước lượng | Heading | Tham chiếu tĩnh |
|---|---:|---:|---:|---:|---:|
| `.claude/skills/plc-programming/SKILL.md` | 7049 | 46 | 1473.2 | 6 | 3 |
| `.mcp.json` | 197 | 10 | 46.8 | 0 | 3 |
| `20_structured/instructions/automationdirect_dl405/README.md` | 1461 | 20 | 360.2 | 3 | 0 |
| `20_structured/instructions/iec_61131_3_1996/README.md` | 2779 | 28 | 568.8 | 1 | 0 |
| `20_structured/instructions/omron_cp1e/README.md` | 6000 | 59 | 1472.8 | 7 | 0 |
| `20_structured/instructions/panasonic_fp0r/README.md` | 2781 | 29 | 635.2 | 4 | 0 |
| `20_structured/instructions/S08_IEC_CODESYS_PLCOPEN.md` | 3651 | 27 | 796.0 | 2 | 1 |
| `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md` | 5617 | 32 | 1248.0 | 2 | 1 |
| `20_structured/instructions/S10_MITSUBISHI_FX5_SEQUENCE.md` | 2414 | 21 | 499.0 | 1 | 1 |
| `20_structured/instructions/S11_MITSUBISHI_FX5_SHIFT_COMPARE_DATA.md` | 2446 | 23 | 498.5 | 2 | 1 |
| `20_structured/instructions/S12_MITSUBISHI_FX5_COMPARE_ARITHMETIC.md` | 2269 | 30 | 464.5 | 1 | 1 |
| `20_structured/instructions/S13_MITSUBISHI_FX5_WORD_LOGIC_CONVERSION.md` | 1951 | 18 | 404.5 | 1 | 1 |
| `20_structured/instructions/S14_MITSUBISHI_FX5_BIT_STANDARD_BLOCKS.md` | 2021 | 21 | 416.5 | 2 | 1 |
| `20_structured/instructions/siemens_pid/README.md` | 1484 | 18 | 318.0 | 1 | 0 |
| `20_structured/instructions/siemens_s7_1200/README.md` | 5978 | 60 | 1211.2 | 6 | 0 |
| `20_structured/instructions/veichi_vc/README.md` | 23051 | 204 | 4953.5 | 14 | 0 |
| `20_structured/memory_maps/S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md` | 3080 | 28 | 636.0 | 3 | 1 |
| `20_structured/memory_maps/S16_MITSUBISHI_FX1_FX2_DEVICE_COMPARISON.md` | 5093 | 24 | 1080.0 | 2 | 1 |
| `20_structured/memory_maps/S22_SIEMENS_S7_1200_MEMORY_AREAS.md` | 12063 | 102 | 2617.5 | 7 | 0 |
| `20_structured/memory_maps/S23_SIEMENS_S7_200_SMART_S7_1500_MEMORY.md` | 16406 | 106 | 3594.8 | 6 | 0 |
| `20_structured/memory_maps/S26_VEICHI_VC_SOFT_ELEMENTS.md` | 12244 | 79 | 2677.5 | 5 | 0 |
| `20_structured/memory_maps/S30_OMRON_CP1_MEMORY_AREAS.md` | 7263 | 58 | 1548.0 | 5 | 0 |
| `20_structured/memory_maps/S31_PANASONIC_FP0R_MEMORY_AREAS.md` | 9319 | 97 | 1997.5 | 8 | 0 |
| `20_structured/schemas/ANALOG_V1_NOTES.md` | 6996 | 77 | 1511.8 | 5 | 1 |
| `20_structured/schemas/CONVERSION_RULES.md` | 13071 | 102 | 2773.5 | 10 | 0 |
| `20_structured/schemas/LADDER_IR_SPEC.md` | 9335 | 70 | 1927.0 | 6 | 2 |
| `20_structured/schemas/README.md` | 1879 | 17 | 384.5 | 1 | 0 |
| `30_templates/00_conformance/README.md` | 1303 | 22 | 289.0 | 1 | 0 |
| `30_templates/G01_basic/README.md` | 2420 | 26 | 522.0 | 3 | 0 |
| `30_templates/G02_timer_counter/README.md` | 4172 | 31 | 895.2 | 3 | 0 |
| `30_templates/G03_sequence/README.md` | 5006 | 30 | 1047.2 | 3 | 0 |
| `30_templates/G04_analog/README.md` | 4667 | 31 | 997.2 | 3 | 0 |
| `30_templates/G05_comm/README.md` | 5868 | 31 | 1275.8 | 3 | 0 |
| `30_templates/G06_drive/README.md` | 4683 | 51 | 1025.2 | 5 | 0 |
| `30_templates/G07_motion/README.md` | 5418 | 61 | 1160.0 | 5 | 0 |
| `30_templates/G08_system/README.md` | 5068 | 35 | 1093.2 | 4 | 0 |
| `30_templates/G09_projects/README.md` | 3989 | 40 | 870.0 | 4 | 0 |
| `30_templates/G10_textbook_projects/README.md` | 4520 | 39 | 984.5 | 4 | 0 |
| `40_rules/CODE_OUTPUT_CHECKLIST.md` | 4431 | 67 | 937.2 | 9 | 1 |
| `40_rules/NAMING.md` | 6423 | 95 | 1408.2 | 11 | 0 |
| `40_rules/PROGRAM_STRUCTURE.md` | 9183 | 160 | 1959.0 | 20 | 0 |
| `40_rules/README.md` | 2612 | 19 | 551.5 | 1 | 0 |
| `40_rules/rules.json` | 35993 | 899 | 8108.0 | 0 | 3 |
| `40_rules/SAFETY.md` | 13507 | 211 | 2767.5 | 27 | 1 |
| `CLAUDE.md` | 36871 | 276 | 8005.0 | 49 | 17 |
| `GOAL_MAP.md` | 32193 | 278 | 6829.5 | 31 | 10 |
| `tracking/knowledge_issues_README.md` | 2776 | 21 | 597.8 | 1 | 0 |
| `tracking/proposals/README.md` | 4336 | 64 | 917.0 | 5 | 1 |
| `tracking/SESSION_LOG.md` | 98069 | 745 | 21096.8 | 56 | 3 |

## Phân loại nội dung

| Class | Số block | Ý nghĩa |
|---|---:|---|
| `redundant` | 38 | Đã có trong code, schema, registry hoặc cấu trúc dữ liệu. |
| `enforceable` | 14 | Có thể kiểm bằng script, schema, validator hoặc trạng thái máy đọc. |
| `domain` | 37 | Tri thức PLC, ràng buộc hãng/model, mnemonic, địa chỉ và ngữ nghĩa. |
| `judgment` | 44 | Quyết định kỹ thuật hoặc hướng dẫn cần phán đoán/người duyệt. |
| `historical` | 319 | Mốc phiên, tiến độ, kết quả cũ và ghi chú phát triển. |

Chi tiết từng block nằm trong `inventory.json`, gồm file, section, loại block, class, evidence, bytes và số dòng.

## Đoạn trùng lặp từ 60 ký tự

| Số file | Đoạn chuẩn hóa |
|---:|---|
| 5 | Từ file này sinh ra ST (CODESYS), mnemonic FX3U, PLCopen XML và mô tả LAD cho Siemens. |
  - File: `30_templates/G01_basic/README.md`, `30_templates/G02_timer_counter/README.md`, `30_templates/G03_sequence/README.md`, `30_templates/G04_analog/README.md`, `30_templates/G05_comm/README.md`
| 4 | Mức kiểm chứng của bộ quy tắc: tối đa **software_checked**. Xem [README](README.md) để biết mức ưu tiên và phạm vi. |
  - File: `40_rules/CODE_OUTPUT_CHECKLIST.md`, `40_rules/NAMING.md`, `40_rules/PROGRAM_STRUCTURE.md`, `40_rules/SAFETY.md`
| 4 | Chưa nhập/biên dịch trong IDE hãng và chưa chạy trên PLC thật. |
  - File: `30_templates/G01_basic/README.md`, `30_templates/G02_timer_counter/README.md`, `30_templates/G03_sequence/README.md`, `30_templates/G04_analog/README.md`
| 4 | Ví dụ chưa được biên dịch trong GX Works3 hoặc chạy trên PLC. |
  - File: `20_structured/instructions/S12_MITSUBISHI_FX5_COMPARE_ARITHMETIC.md`, `20_structured/instructions/S13_MITSUBISHI_FX5_WORD_LOGIC_CONVERSION.md`, `20_structured/instructions/S14_MITSUBISHI_FX5_BIT_STANDARD_BLOCKS.md`, `tracking/SESSION_LOG.md`
| 3 | - **Nguồn:** repo_convention — [G10_textbook_projects/motor_starter_permissive_reversing](../30_templates/G10_textbook_projects/motor_starter_permissive_reversing/README.md) |
  - File: `40_rules/CODE_OUTPUT_CHECKLIST.md`, `40_rules/NAMING.md`, `40_rules/SAFETY.md`
| 3 | - **Nguồn:** repo_convention — [G01_basic/motor_start_stop](../30_templates/G01_basic/motor_start_stop/README.md) |
  - File: `40_rules/NAMING.md`, `40_rules/PROGRAM_STRUCTURE.md`, `40_rules/SAFETY.md`
| 3 | - **Nguồn:** repo_convention — [G03_sequence/step_sequence](../30_templates/G03_sequence/step_sequence/README.md) |
  - File: `40_rules/CODE_OUTPUT_CHECKLIST.md`, `40_rules/PROGRAM_STRUCTURE.md`, `40_rules/SAFETY.md`
| 3 | - Chỉ sửa `program.ladder.json`, rồi chạy `python tools/ladder_ir.py export <json> --out <thư mục>`. |
  - File: `30_templates/G07_motion/README.md`, `30_templates/G09_projects/README.md`, `30_templates/G10_textbook_projects/README.md`
| 2 | - Project ở trực tiếp `00_raw/15_CoDeSys/<repository>/`; tra packages.csv.extracted_to. Ba ZIP ngoài đã xoá, ZIP lồng APPN0061 vẫn giữ. Bộ 5 file lồng đã giải nén vào thư mục cùng tên cạnh ZIP; đường dẫn registry và c... |
  - File: `CLAUDE.md`, `GOAL_MAP.md`
| 2 | - **Nguồn:** repo_convention — [G10_textbook_projects/ultrasonic_hopper_level_station](../30_templates/G10_textbook_projects/ultrasonic_hopper_level_station/README.md) |
  - File: `40_rules/PROGRAM_STRUCTURE.md`, `40_rules/SAFETY.md`
| 2 | - **Nguồn:** repo_convention — [G09_projects/pneumatic_pick_place_station](../30_templates/G09_projects/pneumatic_pick_place_station/README.md) |
  - File: `40_rules/CODE_OUTPUT_CHECKLIST.md`, `40_rules/SAFETY.md`
| 2 | - **Nguồn:** repo_convention — [G02_timer_counter/one_shot_toggle](../30_templates/G02_timer_counter/one_shot_toggle/README.md) |
  - File: `40_rules/NAMING.md`, `40_rules/PROGRAM_STRUCTURE.md`
| 2 | - **Nguồn:** repo_convention — [00_conformance/analog_real_math](../30_templates/00_conformance/analog_real_math/README.md) |
  - File: `40_rules/PROGRAM_STRUCTURE.md`, `40_rules/SAFETY.md`
| 2 | - **Nguồn:** repo_convention — [00_conformance/start_stop](../30_templates/00_conformance/start_stop/program.ladder.json) |
  - File: `40_rules/CODE_OUTPUT_CHECKLIST.md`, `40_rules/SAFETY.md`
| 2 | Mức kiểm chứng là **software_checked**: mô hình ST + FX3U IL, XSD PLCopen TC6 2.01 và đột biến hệ thống. |
  - File: `30_templates/G09_projects/README.md`, `30_templates/G10_textbook_projects/README.md`
| 2 | Bộ 5 file lồng đã giải nén vào thư mục cùng tên cạnh ZIP; đường dẫn registry và chỉ mục đã đồng bộ. |
  - File: `CLAUDE.md`, `GOAL_MAP.md`
| 2 | Mỗi mẫu là một chương trình Ladder-IR (`program.ladder.json`, schema 1.1, profile `analog_v1`). |
  - File: `30_templates/G04_analog/README.md`, `30_templates/G05_comm/README.md`
| 2 | - Project ở trực tiếp `00_raw/15_CoDeSys/<repository>/`; tra packages.csv.extracted_to. |
  - File: `CLAUDE.md`, `GOAL_MAP.md`
| 2 | Mỗi mẫu là một chương trình Ladder-IR (`program.ladder.json`, profile `core_scan_v1`). |
  - File: `30_templates/G02_timer_counter/README.md`, `30_templates/G03_sequence/README.md`
| 2 | Chưa import hay build trong GX Works/TIA/CODESYS, chưa chạy PLC thật. |
  - File: `30_templates/G09_projects/README.md`, `30_templates/G10_textbook_projects/README.md`

## So sánh draft với nguồn

| Draft | Nguồn | Bytes draft / nguồn | Token ước lượng draft / nguồn | Tỷ lệ bytes | Tỷ lệ token |
|---|---|---:|---:|---:|---:|
| `CLAUDE_minimal.md` | `CLAUDE.md` | 2488 / 36871 | 510.8 / 8005.0 | 6.7% | 6.4% |
| `CLAUDE_domain.md` | `CLAUDE.md` | 5141 / 36871 | 1087.0 / 8005.0 | 13.9% | 13.6% |
| `DEVELOPMENT.md` | `CLAUDE.md` + `GOAL_MAP.md` + `.claude/skills/plc-programming/SKILL.md` | 15909 / 76113 | 3977.2 / 16308.2 | 20.9% | 24.4% |
| `SKILL_compact.md` | `.claude/skills/plc-programming/SKILL.md` | 5690 / 7049 | 1221.2 / 1473.2 | 80.7% | 82.9% |

## Coverage CLAUDE.md gốc

So khớp doc_id, tên file có phần mở rộng, mnemonic trong code span (loại đường dẫn/tên file và mã phiên/eval), cùng địa chỉ PLC theo mẫu thiết bị phổ biến từ CLAUDE.md với DEVELOPMENT.md ∪ CLAUDE_domain.md. Đây là kiểm tra bao phủ identifier, không chứng minh ngữ nghĩa.

| Nhóm | Nguồn | Có trong draft | Thiếu |
|---|---:|---:|---:|
| `doc_ids` | 4 | 2 | 2 |
| `filenames` | 104 | 45 | 59 |
| `mnemonics` | 7 | 2 | 5 |
| `addresses` | 21 | 5 | 16 |

Thiếu `doc_ids`: `22256a8f4e25`, `6a68d631c972`

Thiếu `filenames`: `.mcp.json`, `analog_v1_notes.md`, `approvals.csv`, `classification_overrides.csv`, `classification_review.csv`, `conversion_rules.md`, `eval_baseline.json`, `eval_baseline_v0.json`, `eval_s19.json`, `eval_v0.json`, `evidence.schema.json`, `file.json`, `instruction_equivalents.json`, `knowledge_changes.csv`, `knowledge_issues.csv`, `knowledge_proposal.schema.json`, `ladder_ir_spec.md`, `omron_cp1_memory.json`, `panasonic_fp0r_devices.json`, `plc_convert.py`, `plc_io.py`, `plc_property.py`, `plc_templates.py`, `plc_validate.py`, `plclib.py`, `reference.ladder.json`, `rules.json`, `s08_iec_codesys_plcopen.md`, `s10_mitsubishi_fx5_sequence.md`, `s11_mitsubishi_fx5_shift_compare_data.md`, `s12_mitsubishi_fx5_compare_arithmetic.md`, `s13_mitsubishi_fx5_word_logic_conversion.md`, `s14_mitsubishi_fx5_bit_standard_blocks.md`, `s15_mitsubishi_fx3u_fx5u_device_comparison.md`, `s22_siemens_s7_1200_memory_areas.md`, `s23_siemens_s7_200_smart_s7_1500_memory.md`, `s26_veichi_vc_soft_elements.md`, `s42_review_sample.json`, `s45_review_sample.json`, `search_eval.json`, `siemens_s7_1200_memory.json`, `siemens_s7_200_smart_memory.json`, `skill.md`, `st_interp.py`, `st_parser.py`, `task.json`, `template_xml_validation.json`, `template_xml_validation_g02.json`, `template_xml_validation_g03.json`, `template_xml_validation_g04.json`, `template_xml_validation_g05.json`, `template_xml_validation_g06.json`, `template_xml_validation_g07.json`, `template_xml_validation_g08.json`, `template_xml_validation_g09.json`, `template_xml_validation_g10.json`, `testcases.json`, `veichi_vc_devices.json`, `vendor_project.md`

Thiếu `mnemonics`: `ax*exec`, `fx5`, `mc_*`, `or↑`, `st=`

Thiếu `addresses`: `cio0.00`, `d200`, `d7000`, `d7999`, `db5.dbx2.1`, `i0.0`, `i0.3:p`, `iw64`, `m7000`, `m7679`, `md20`, `r10f`, `t0000`, `vb12281`, `vb12287`, `w5.03`

## Đề xuất

- Dùng `CLAUDE_minimal.md` làm cấu hình gốc khi cần giảm context. Dùng `CLAUDE_domain.md` khi agent cần sẵn các khác biệt PLC phổ biến.
- Đưa quy trình ingest, validator, Codex và lịch sử sang `DEVELOPMENT.md`. Khi phát triển thư viện, chỉ nạp tài liệu này theo nhu cầu.
- Giữ `SKILL_compact.md` làm bản thay thế ứng viên sau khi đối chiếu với skill gốc. Kiểm thử bằng các câu hỏi/eval hiện có trước khi thay file thật.
- Duy trì trích dẫn `doc_id` + trang và tách biệt vendor/family/model/firmware. Chỉ thêm tri thức sau validator và phê duyệt.
- FTS qua `60_index/library.db` cần Claude chạy trong môi trường có DB. Sandbox Codex không mở được DB, nên khi cần đọc nguồn hãy dùng `10_processed/text/<nhóm>/<doc_id>.md` với marker `<!-- page: N -->`.
