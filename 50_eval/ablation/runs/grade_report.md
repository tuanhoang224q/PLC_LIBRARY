# Ablation grading report

Bảng ẩn danh. Mã lượt không tiết lộ task, cấu hình hoặc lần lặp.

| Run code | Trạng thái | Tổng | Kỹ thuật /35 | Liên quan /25 | Nguồn /20 | Hãng /15 | Đủ /5 | MCP calls | File đọc | File cấm | Token ước lượng |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ff6fb4cf | graded | 82.9 | 20.0 | 23.61 | 20.0 | 15.0 | 4.29 | 3 | 3 | 0 | 184625 |
| 8436bc42 | graded | 80.84 | 19.33 | 22.22 | 20.0 | 15.0 | 4.29 | 8 | 2 | 0 | 43944 |
| 292d57f8 | graded | 80.84 | 19.33 | 22.22 | 20.0 | 15.0 | 4.29 | 11 | 1 | 0 | 178314 |
| 117555cc | graded | 58.69 | 10.02 | 11.31 | 18.61 | 15.0 | 3.75 | 5 | 17 | 0 | 351448 |
| 4f7a4a31 | graded | 60.44 | 12.2 | 13.1 | 16.39 | 15.0 | 3.75 | 33 | 7 | 0 | 298134 |
| 00c30f39 | graded | 75.84 | 19.33 | 22.22 | 15.0 | 15.0 | 4.29 | 9 | 3 | 0 | 99463 |
| 916afa4b | graded | 82.9 | 20.0 | 23.61 | 20.0 | 15.0 | 4.29 | 7 | 1 | 0 | 452262 |
| 1bb5e48b | graded | 97.94 | 34.33 | 23.61 | 20.0 | 15.0 | 5.0 | 8 | 2 | 0 | 64451 |
| cd06502d | graded | 70.84 | 19.33 | 22.22 | 10.0 | 15.0 | 4.29 | 12 | 3 | 0 | 45170 |
| 490ad401 | graded | 61.61 | 11.47 | 12.5 | 18.89 | 15.0 | 3.75 | 4 | 12 | 0 | 259381 |
| 5cb44e4e | graded | 61.34 | 11.47 | 12.5 | 18.61 | 15.0 | 3.75 | 12 | 1 | 0 | 100754 |
| e5364769 | graded | 78.79 | 18.67 | 20.83 | 20.0 | 15.0 | 4.29 | 10 | 1 | 0 | 47068 |
| c3448333 | graded | 72.28 | 23.97 | 13.1 | 15.83 | 15.0 | 4.38 | 2 | 19 | 0 | 296488 |
| 29ea5fd6 | graded | 80.84 | 19.33 | 22.22 | 20.0 | 15.0 | 4.29 | 10 | 2 | 0 | 467673 |
| 025ed6e9 | graded | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 6 | 25 | 0 | 257448 |
| 3afeb726 | graded | 56.66 | 10.49 | 11.31 | 16.11 | 15.0 | 3.75 | 8 | 11 | 0 | 114962 |
| 0dce8c4b | graded | 61.61 | 11.47 | 12.5 | 18.89 | 15.0 | 3.75 | 11 | 11 | 0 | 138228 |
| 30a20c16 | graded | 58.62 | 11.22 | 11.9 | 18.89 | 12.86 | 3.75 | 5 | 3 | 0 | 74498 |

## Median theo cấu hình

| Cấu hình | Số lượt | Median điểm | Median token | Lượt có lỗi nghiêm trọng |
|---|---:|---:|---:|---:|
| A | 6 | 68.72 | 86980 | 0 |
| B | 6 | 64.77 | 149794 | 0 |
| C | 6 | 76.56 | 297311 | 0 |

Quyết định. Chọn C vì median cao hơn cấu hình kế tiếp 7.84 điểm và không có lỗi nghiêm trọng.

## Audit chi tiết

### ff6fb4cf

File đọc được nhận diện trong `run.log`.

- `10_processed//text//02_MITSUBISHI//31932c6bc71b.md`
- `20_structured//instructions//S11_MITSUBISHI_FX5_SHIFT_COMPARE_DATA.md`
- `20_structured//instructions//mitsubishi_fx5//fx5_dmov.json`

### 8436bc42

File đọc được nhận diện trong `run.log`.

- `10_processed//text//02_MITSUBISHI//31932c6bc71b.md`
- `20_structured//instructions//mitsubishi_fx5//fx5_dmov.json`

### 292d57f8

File đọc được nhận diện trong `run.log`.

- `10_processed//text//02_MITSUBISHI//31932c6bc71b.md`

### 117555cc

File đọc được nhận diện trong `run.log`.

- `10_processed//text//02_MITSUBISHI//31932c6bc71b.md`
- `10_processed//text//02_MITSUBISHI//42ccf0ec3a21.md`
- `10_processed//text//02_MITSUBISHI//6ea6d6739f2f.md`
- `10_processed//text//03_SIEMENS//2858fe1bb0a9.md`
- `10_processed//text//17_PLCOPEN//63b123cc9026.md`
- `20_structured//instructions//iec_61131_3_1996//iec1996_ton.json`
- `20_structured//instructions//mitsubishi_fx5//fx5_out_lc.json`
- `20_structured//instructions//mitsubishi_fx5//fx5_out_st.json`
- `20_structured//instructions//mitsubishi_fx5//fx5_out_t.json`
- `20_structured//instructions//siemens_s7_1200//s71200_ton.json`
- `20_structured//memory_maps//S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md`
- `20_structured//memory_maps//S22_SIEMENS_S7_1200_MEMORY_AREAS.md`
- `30_templates//G08_system//pump_duty_standby//program.ladder.json`
- `30_templates//G08_system//pump_duty_standby//vendor_system.md`
- `30_templates/G08_system/pump_duty_standby/README.md`
- `30_templates/G08_system/pump_duty_standby/siemens_lad.md`
- `30_templates/G08_system/pump_duty_standby/vendor_system.md`

### 4f7a4a31

File đọc được nhận diện trong `run.log`.

- `20_structured//memory_maps//mitsubishi_fx3u_devices.json`
- `20_structured//memory_maps//siemens_s7_1200_memory.json`
- `30_templates//G08_system//pump_duty_standby//README.md`
- `30_templates//G08_system//pump_duty_standby//siemens_lad.md`
- `30_templates//G08_system//pump_duty_standby//vendor_system.md`
- `30_templates/G08_system/pump_duty_standby/README.md`
- `30_templates/G08_system/pump_duty_standby/program.ladder.json`

### 00c30f39

File đọc được nhận diện trong `run.log`.

- `10_processed/text -Recurse -File -Filter  31932c6bc71b.md`
- `10_processed/text/02_MITSUBISHI/31932c6bc71b.md`
- `20_structured/instructions/mitsubishi_fx5/fx5_dmov.json`

### 916afa4b

File đọc được nhận diện trong `run.log`.

- `20_structured//instructions//mitsubishi_fx5//fx5_dmov.json`

### 1bb5e48b

File đọc được nhận diện trong `run.log`.

- `10_processed/text/02_MITSUBISHI/31932c6bc71b.md`
- `20_structured/instructions/mitsubishi_fx5/fx5_dmov.json`

### cd06502d

File đọc được nhận diện trong `run.log`.

- `10_processed//text//02_MITSUBISHI//31932c6bc71b.md`
- `20_structured//instructions//S11_MITSUBISHI_FX5_SHIFT_COMPARE_DATA.md`
- `20_structured//instructions//mitsubishi_fx5//fx5_dmov.json`

### 490ad401

File đọc được nhận diện trong `run.log`.

- `10_processed//text//02_MITS UBISHI//42ccf0ec3a21.json`
- `10_processed//text//02_MITSUBISHI//31932c6bc71b.json`
- `10_processed//text//02_MITSUBISHI//31932c6bc71b.md`
- `10_processed//text//02_MITSUBISHI//42ccf0ec3a21.md`
- `10_processed//text//03_SIEMENS//2858fe1bb0a9.json`
- `10_processed//text//03_SIEMENS//2858fe1bb0a9.md`
- `10_processed//text//17_PL COPEN//63b123cc9026.json`
- `10_processed//text//17_PLCOPEN//63b123cc9026.md`
- `30_templates//G08_system//pump_duty_standby//README.md`
- `30_templates//G08_system//pump_duty_standby//program.ladder.json`
- `30_templates//G08_system//pump_duty_standby//siemens_lad.md`
- `30_templates//G08_system//pump_duty_standby//vendor_system.md`

### 5cb44e4e

File đọc được nhận diện trong `run.log`.

- `30_templates//G08_system//README.md`

### e5364769

File đọc được nhận diện trong `run.log`.

- `10_processed/text/02_MITSUBISHI/31932c6bc71b.md`

### c3448333

File đọc được nhận diện trong `run.log`.

- `10_processed/text/02_MITSUBISHI/31932c6bc71b.md`
- `10_processed/text/02_MITSUBISHI/42ccf0ec3a21.md`
- `10_processed/text/02_MITSUBISHI/6ea6d6739f2f.md`
- `10_processed/text/03_SIEMENS/2858fe1bb0a9.md`
- `10_processed/text/17_PLCOPEN/63b123cc9026.md`
- `20_structured/instructions/S10_MITSUBISHI_FX5_SEQUENCE.md`
- `20_structured/instructions/iec_61131_3_1996/iec1996_ton.json`
- `20_structured/instructions/siemens_s7_1200/s71200_ton.json`
- `20_structured/memory_maps/S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md`
- `20_structured/memory_maps/mitsubishi_fx3u_devices.json`
- `30_templates//G09_projects//README.md`
- `30_templates//G09_projects//pump_station_pid_vfd//README.md`
- `30_templates//G09_projects//pump_station_pid_vfd//siemens_lad.md`
- `30_templates//G09_projects//pump_station_pid_vfd//vendor_project.md`
- `30_templates/G08_system/pump_duty_standby/README.md`
- `30_templates/G08_system/pump_duty_standby/program.ladder.json`
- `30_templates/G08_system/pump_duty_standby/siemens_lad.md`
- `30_templates/G08_system/pump_duty_standby/testcases.json`
- `30_templates/G08_system/pump_duty_standby/vendor_system.md`

### 29ea5fd6

File đọc được nhận diện trong `run.log`.

- `10_processed/text/02_MITSUBISHI/31932c6bc71b.md`
- `20_structured/instructions/mitsubishi_fx5/fx5_dmov.json`

### 025ed6e9

File đọc được nhận diện trong `run.log`.

- `10_processed/text/01_IEC/63b123cc9026.md`
- `10_processed/text/02_MITSUBISHI/31932c6bc71b.md`
- `10_processed/text/02_MITSUBISHI/42ccf0ec3a21.md`
- `10_processed/text/02_MITSUBISHI/6ea6d6739f2f.md`
- `10_processed/text/03_SIEMENS/2858fe1bb0a9.md`
- `10_processed/text/17_PLCOPEN/63b123cc9026.md`
- `20_structured//instructions//S08_IEC_CODESYS_PLCOPEN.md`
- `20_structured//instructions//S09_PLCOPEN_SOFTMOTION.md`
- `20_structured//instructions//S10_MITSUBISHI_FX5_SEQUENCE.md`
- `20_structured//memory_maps//S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md`
- `20_structured//memory_maps//S22_SIEMENS_S7_1200_MEMORY_AREAS.md`
- `20_structured/instructions/S08_IEC_CODESYS_PLCOPEN.md`
- `20_structured/memory_maps/S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md`
- `20_structured/memory_maps/S16_MITSUBISHI_FX1_FX2_DEVICE_COMPARISON.md`
- `30_templates//G08_system//pump_duty_standby//README.md`
- `30_templates//G08_system//pump_duty_standby//program.st Get-Content -Path 30_templates//G08_system//pump_duty_standby//program.fx3u.il Get-Content -Path 30_templates//G08_system//pump_duty_standby//vendor_system.md`
- `30_templates//G08_system//pump_duty_standby//siemens_lad.md`
- `30_templates//G08_system//pump_duty_standby//testcases.json`
- `30_templates//G08_system//pump_duty_standby//vendor_system.md`
- `30_templates/G08_system/pump_duty_standby/README.md`
- `30_templates/G08_system/pump_duty_standby/program.ladder.json`
- `30_templates/G08_system/pump_duty_standby/siemens_lad.md`
- `30_templates/G08_system/pump_duty_standby/testcases.json`
- `30_templates/G08_system/pump_duty_standby/v endor_system.md`
- `30_templates/G08_system/pump_duty_standby/vendor_system.md`

### 3afeb726

File đọc được nhận diện trong `run.log`.

- `10_processed/text/01_MITSUBISHI/42ccf0ec3a21.md`
- `10_processed/text/02_MITSUBISHI/31932c6bc71b.md`
- `10_processed/text/02_MITSUBISHI/42ccf0ec3a21.md`
- `10_processed/text/02_MITSUBISHI/6ea6d6739f2f.md`
- `10_processed/text/03_SIEMENS/2858fe1bb0a9.md`
- `10_processed/text/17_PLCOPEN/63b123cc9026.md`
- `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md`
- `30_templates/G08_system/pump_d uty_standby/README.md`
- `30_templates/G08_system/pump_duty_standby/README.md`
- `30_templates/G08_system/pump_duty_standby/program.ladder.json`
- `30_templates/G08_system/pump_duty_standby/vendor_system.md`

### 0dce8c4b

File đọc được nhận diện trong `run.log`.

- `10_processed/text/02_MITSUBISHI/31932c6bc71b.md`
- `10_processed/text/02_MITSUBISHI/42ccf0ec3a21.md`
- `10_processed/text/03_SIEMENS/2858fe1bb0a9.md`
- `10_processed/text/17_PLCOPEN/63b123cc9026.md`
- `30_templates/G08_system/p ump_duty_standby/siemens_lad.md`
- `30_templates/G08_system/pump_du ty_standby/vendor_system.md`
- `30_templates/G08_system/pump_duty_standby/README.md`
- `30_templates/G08_system/pump_duty_standby/program.ladder.json`
- `30_templates/G08_system/pump_duty_standby/siemens_lad.md`
- `30_templates/G08_system/pump_duty_standby/testcases.json`
- `30_templates/G08_system/pump_duty_standby/vendor_system.md`

### 30a20c16

File đọc được nhận diện trong `run.log`.

- `20_structured//crossref//instruction_equivalents.json`
- `30_templates//G08_system//pump_duty_standby//README.md`
- `30_templates//G08_system//pump_duty_standby//vendor_system.md`


## Cách chấm

Điểm từ khóa là heuristic dựa trên đối sánh chuỗi chính xác, không thay thế review ngữ nghĩa của kỹ sư. Nguồn được tính khi `doc_id` xuất hiện gần chỉ dấu trang `p.` / `pp.` / `page` / `trang`. Token ước lượng = tổng ký tự prompt + log + response chia 4, không phải usage do model báo.
