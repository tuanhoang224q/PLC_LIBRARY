# English retrieval benchmark baseline

- Generated: `2026-12-09T23:29:00+07:00`
- Dataset: `50_eval\retrieval_en.json` (154 cases)
- Command: `python tools/benchmark_retrieval.py --out C:\Users\ADMIN\Downloads\PLC_LIBRARY\tracking\optimization\retrieval_baseline_db.json`
- Manual FTS: **AVAILABLE**

## Overall

| Cases | Evaluated | SKIP | Hit@1 | Hit@5 | MRR |
|---:|---:|---:|---:|---:|---:|
| 154 | 142 | 12 | 78.9% | 87.3% | 81.9% |

## By query type

| Type | Cases | Evaluated | SKIP | Hit@1 | Hit@5 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| address | 10 | 10 | 0 | 100.0% | 100.0% | 100.0% |
| english_alias | 20 | 20 | 0 | 35.0% | 60.0% | 43.1% |
| error_code | 8 | 8 | 0 | 100.0% | 100.0% | 100.0% |
| exact_mnemonic | 64 | 64 | 0 | 100.0% | 100.0% | 100.0% |
| family_filter | 12 | 12 | 0 | 100.0% | 100.0% | 100.0% |
| manual_page | 8 | 8 | 0 | 25.0% | 37.5% | 29.2% |
| related | 12 | 0 | 12 | — | — | — |
| signature | 12 | 12 | 0 | 16.7% | 58.3% | 32.6% |
| template | 8 | 8 | 0 | 87.5% | 100.0% | 93.8% |

## By group

| Group | Cases | Evaluated | SKIP | Hit@1 | Hit@5 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| G02_timer_counter | 2 | 2 | 0 | 100.0% | 100.0% | 100.0% |
| G03_sequence | 1 | 1 | 0 | 0.0% | 100.0% | 50.0% |
| G04_analog | 1 | 1 | 0 | 100.0% | 100.0% | 100.0% |
| G05_comm | 1 | 1 | 0 | 100.0% | 100.0% | 100.0% |
| G07_motion | 1 | 1 | 0 | 100.0% | 100.0% | 100.0% |
| G08_system | 1 | 1 | 0 | 100.0% | 100.0% | 100.0% |
| G10_textbook_projects | 1 | 1 | 0 | 100.0% | 100.0% | 100.0% |
| automationdirect_dl405 | 10 | 10 | 0 | 80.0% | 100.0% | 88.3% |
| iec_61131_3_1996 | 14 | 14 | 0 | 78.6% | 85.7% | 81.0% |
| mitsubishi_fx1n_devices | 3 | 3 | 0 | 100.0% | 100.0% | 100.0% |
| mitsubishi_fx5 | 21 | 18 | 3 | 66.7% | 72.2% | 67.8% |
| omron_cp1_memory | 2 | 2 | 0 | 100.0% | 100.0% | 100.0% |
| omron_cp1e | 21 | 16 | 5 | 68.8% | 81.2% | 75.0% |
| panasonic_fp0r | 14 | 14 | 0 | 85.7% | 100.0% | 89.9% |
| panasonic_fp0r_devices | 2 | 2 | 0 | 100.0% | 100.0% | 100.0% |
| plcopen_motion_part1_v2 | 14 | 14 | 0 | 71.4% | 78.6% | 73.2% |
| siemens_pid | 8 | 8 | 0 | 100.0% | 100.0% | 100.0% |
| siemens_s7_1200 | 19 | 16 | 3 | 68.8% | 75.0% | 70.8% |
| siemens_s7_1200_memory | 1 | 1 | 0 | 100.0% | 100.0% | 100.0% |
| siemens_s7_200_smart_memory | 1 | 1 | 0 | 100.0% | 100.0% | 100.0% |
| veichi_vc | 15 | 14 | 1 | 85.7% | 92.9% | 88.1% |
| veichi_vc_devices | 1 | 1 | 0 | 100.0% | 100.0% | 100.0% |

## By vendor

| Vendor | Cases | Evaluated | SKIP | Hit@1 | Hit@5 | MRR |
|---|---:|---:|---:|---:|---:|---:|
| automationdirect | 10 | 10 | 0 | 80.0% | 100.0% | 88.3% |
| iec | 14 | 14 | 0 | 78.6% | 85.7% | 81.0% |
| mitsubishi | 32 | 29 | 3 | 75.9% | 82.8% | 78.3% |
| omron | 23 | 18 | 5 | 72.2% | 83.3% | 77.8% |
| panasonic | 16 | 16 | 0 | 87.5% | 100.0% | 91.1% |
| plcopen | 14 | 14 | 0 | 71.4% | 78.6% | 73.2% |
| siemens | 29 | 26 | 3 | 80.8% | 84.6% | 82.1% |
| veichi | 16 | 15 | 1 | 86.7% | 93.3% | 88.9% |

## Queries requiring attention

| Query | Type | Group | Rank | Returned top 5 | Diagnosis |
|---|---|---|---:|---|---|
| alias_02 | english_alias | mitsubishi_fx5 | MISS | fx5_dtest, fx5_dtestp, fx5_dor, fx5_dor_2op, fx5_dadd | Câu paraphrase có độ phủ token thấp so với alias/description nên gold không vào top 5. |
| alias_03 | english_alias | mitsubishi_fx5 | MISS | fx5_test, fx5_dtest, fx5_rst, fx5_testp, fx5_dtestp | Câu paraphrase có độ phủ token thấp so với alias/description nên gold không vào top 5. |
| alias_05 | english_alias | mitsubishi_fx5 | MISS | fx5_max, fx5_min, fx5_limit, fx5_ff, fx5_rs | Câu paraphrase có độ phủ token thấp so với alias/description nên gold không vào top 5. |
| alias_06 | english_alias | siemens_s7_1200 | MISS | s71200_n_coil, s71200_n_contact, s71200_p_coil, s71200_p_contact, s71200_r | Câu paraphrase có độ phủ token thấp so với alias/description nên gold không vào top 5. |
| alias_07 | english_alias | siemens_s7_1200 | MISS | s71200_move_blk, s71200_umove_blk, s71200_tp, s71200_tp_coil, s71200_ctd | Câu paraphrase có độ phủ token thấp so với alias/description nên gold không vào top 5. |
| alias_08 | english_alias | siemens_s7_1200 | MISS | s71200_calculate, s71200_cmp_eq, s71200_cmp_gt, s71200_cmp_lt, s71200_n_coil | Câu paraphrase có độ phủ token thấp so với alias/description nên gold không vào top 5. |
| alias_10 | english_alias | iec_61131_3_1996 | MISS | iec1996_repeat, iec1996_if, iec1996_for | Câu paraphrase có độ phủ token thấp so với alias/description nên gold không vào top 5. |
| alias_11 | english_alias | omron_cp1e | MISS | omron_cp1e_asc, omron_cp1e_hex, omron_cp1e_asc_up, omron_cp1e_hex_up, omron_cp1e_dmpx | Câu paraphrase có độ phủ token thấp so với alias/description nên gold không vào top 5. |
| signature_01 | signature | plcopen_motion_part1_v2 | MISS | plcopen_mc1v2_mc_movecontinuousabsolute, plcopen_mc1v2_mc_gearout, plcopen_mc1v2_mc_writedigitaloutput, plcopen_mc1v2_mc_halt, plcopen_mc1v2_mc_gearin | Bộ xếp hạng get_instruction chưa tìm trong operands, data_types hoặc hướng IN/OUT. |
| signature_02 | signature | plcopen_motion_part1_v2 | MISS | plcopen_mc1v2_mc_gearout, plcopen_mc1v2_mc_writedigitaloutput, plcopen_mc1v2_mc_moveabsolute, plcopen_mc1v2_mc_moverelative, plcopen_mc1v2_mc_readactualposition | Bộ xếp hạng get_instruction chưa tìm trong operands, data_types hoặc hướng IN/OUT. |
| signature_05 | signature | siemens_s7_1200 | MISS | s71200_tof, s71200_tof_coil, s71200_ton, s71200_ton_coil, s71200_tonr | Bộ xếp hạng get_instruction chưa tìm trong operands, data_types hoặc hướng IN/OUT. |
| signature_06 | signature | mitsubishi_fx5 | MISS | fx5_rs, fx5_sr, fx5_alt, fx5_max, fx5_min | Bộ xếp hạng get_instruction chưa tìm trong operands, data_types hoặc hướng IN/OUT. |
| signature_12 | signature | omron_cp1e | MISS | omron_cp1e_dist, omron_cp1e_movb, omron_cp1e_movd, omron_cp1e_xfer, omron_cp1e_dist_up | Bộ xếp hạng get_instruction chưa tìm trong operands, data_types hoặc hướng IN/OUT. |
| manual_02 | manual_page | mitsubishi_fx5 | MISS | — | FTS không trả tài liệu/trang gold dù database đang mở được. |
| manual_04 | manual_page | iec_61131_3_1996 | MISS | — | FTS không trả tài liệu/trang gold dù database đang mở được. |
| manual_05 | manual_page | plcopen_motion_part1_v2 | MISS | — | FTS không trả tài liệu/trang gold dù database đang mở được. |
| manual_06 | manual_page | veichi_vc | MISS | — | FTS không trả tài liệu/trang gold dù database đang mở được. |
| manual_07 | manual_page | omron_cp1e | MISS | — | FTS không trả tài liệu/trang gold dù database đang mở được. |
| alias_01 | english_alias | mitsubishi_fx5 | 5 | fx5_bmov, fx5_bmovp, fx5_cml, fx5_dec, fx5_mov | Đúng gold ở hạng 5, cần cải thiện thứ tự xếp hạng. |
| alias_09 | english_alias | iec_61131_3_1996 | 3 | iec1996_return, iec1996_tof, iec1996_ton, iec1996_sel, iec1996_xor | Đúng gold ở hạng 3, cần cải thiện thứ tự xếp hạng. |
| alias_12 | english_alias | omron_cp1e | 2 | omron_cp1e_tim, omron_cp1e_timx, omron_cp1e_and_eq_dt, omron_cp1e_and_ge_dt, omron_cp1e_and_gt_dt | Đúng gold ở hạng 2, cần cải thiện thứ tự xếp hạng. |
| alias_14 | english_alias | panasonic_fp0r | 4 | panasonic_fp0r_f11_copy, panasonic_fp0r_f7_mv2, panasonic_fp0r_f190_mv3, panasonic_fp0r_f0_mv, panasonic_fp0r_f2_mv_not | Đúng gold ở hạng 4, cần cải thiện thứ tự xếp hạng. |
| alias_20 | english_alias | automationdirect_dl405 | 3 | ad_dl405_scaleb, ad_dl405_binstor, ad_dl405_absbin, ad_dl405_mathbin, ad_dl405_ansclb | Đúng gold ở hạng 3, cần cải thiện thứ tự xếp hạng. |
| signature_03 | signature | automationdirect_dl405 | 2 | ad_dl405_scaleb, ad_dl405_absbin, ad_dl405_bcdtor, ad_dl405_ponoff, ad_dl405_square | Đúng gold ở hạng 2, cần cải thiện thứ tự xếp hạng. |
| signature_07 | signature | omron_cp1e | 2 | omron_cp1e_cps_immediate, omron_cp1e_cps, omron_cp1e_cpsl, omron_cp1e_cmp_immediate, omron_cp1e_addc | Đúng gold ở hạng 2, cần cải thiện thứ tự xếp hạng. |
| signature_09 | signature | veichi_vc | 3 | veichi_vc_ccw, veichi_vc_cw, veichi_vc_drva, veichi_vc_lin, veichi_vc_plsv | Đúng gold ở hạng 3, cần cải thiện thứ tự xếp hạng. |
| signature_10 | signature | siemens_s7_1200 | 3 | s71200_tof, s71200_tof_coil, s71200_ton, s71200_ton_coil, s71200_tonr | Đúng gold ở hạng 3, cần cải thiện thứ tự xếp hạng. |
| signature_11 | signature | plcopen_motion_part1_v2 | 4 | plcopen_mc1v2_mc_gearout, plcopen_mc1v2_mc_writedigitaloutput, plcopen_mc1v2_mc_moverelative, plcopen_mc1v2_mc_stop, plcopen_mc1v2_mc_readdigitaloutput | Đúng gold ở hạng 4, cần cải thiện thứ tự xếp hạng. |
| manual_08 | manual_page | panasonic_fp0r | 3 | cf83f16babc5:204-204, cf83f16babc5:240-240, cf83f16babc5:202-202, cf83f16babc5:221-221, cf83f16babc5:215-215 | Đúng gold ở hạng 3, cần cải thiện thứ tự xếp hạng. |
| template_06 | template | G03_sequence | 2 | washing_machine, step_sequence, pneumatic_sequence, selective_branch, car_wash | Đúng gold ở hạng 2, cần cải thiện thứ tự xếp hạng. |

## Skipped queries

- `related_01` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 'fx5_and'}]`.
- `related_02` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 'fx5_or'}]`.
- `related_03` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 's71200_xor'}]`.
- `related_04` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 'fx5_inv'}]`.
- `related_05` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 's71200_s'}]`.
- `related_06` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 'omron_cp1e_rset'}]`.
- `related_07` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 'omron_cp1e_seta'}]`.
- `related_08` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 'omron_cp1e_rsta'}]`.
- `related_09` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 'omron_cp1e_keep'}]`.
- `related_10` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 's71200_p_contact'}]`.
- `related_11` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 'omron_cp1e_ld_down'}]`.
- `related_12` — SKIP vì MCP chưa đăng ký tool `crossref_lookup`. Cross-reference data có gold source_id/target_id, nhưng hiện chưa có API tra cứu từ ID nguồn sang vendor đích. Gold `[{'id': 'veichi_vc_eu'}]`.

## Concrete improvement proposals

- Bổ sung alias tiếng Anh theo từng instruction ID chỉ khi đối chiếu được manual. Thêm kiểm tra token paraphrase để phát hiện alias trùng hoặc nhiễu OCR.
- Đưa operand name, direction, data_types và constraints vào chỉ mục signature gọn. Chấm điểm kiểu dữ liệu/hướng chân trước phần mô tả tự do.
- Công bố MCP tool tra crossref nhận source instruction ID và target vendor/family, trả target ID cùng ghi chú tương đương và nguồn.
- Xếp hạng template theo cụm từ kỹ thuật, ưu tiên match ID/title/purpose và đưa đúng mẫu chuyên biệt lên trước các mẫu có token chung.
- Claude cần kiểm tra quyền truy cập hoặc rebuild `60_index/library.db`, sau đó chạy lại riêng nhóm manual_page. Khi DB chưa dùng được, đối chiếu `10_processed/text/<group>/<doc_id>.md` theo `<!-- page: N -->`.
