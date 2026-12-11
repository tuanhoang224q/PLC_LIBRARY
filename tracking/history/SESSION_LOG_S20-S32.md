## S20 – 2026-12-08 – GĐ 5.4 Siemens S7-1200, gói 1

- Codex trích 56 bản ghi vào 20_structured/instructions/siemens_s7_1200/ từ S7-1200 System Manual V4.6 (2858fe1bb0a9, PDF tr.193–224): bit logic 18, timer 12, counter 3, so sánh 10, toán học 13. Có README nhóm, bảng đối chiếu 20_structured/crossref/instruction_equivalents.json (56 dòng IEC ↔ FX5 ↔ S7-1200, mọi id đều tồn tại) và 56 dòng instructions_done.csv (S20, source_checked).
- Sửa validate_knowledge.py: mnemonic bắt đầu bằng ký hiệu (=, <>, >=…) không cần \b đứng trước, chỉ cần không dính toán tử khác. Đã thử: ">" không khớp ">=". Năm nhóm cũ vẫn PASS. Nhờ vậy thêm được 6 phép so sánh ở tr.214.
- Rà soát: validator chạy trên repo thật đạt 56/56 PASS. Tự đối chiếu 6/56 (11%) với văn bản PDF (TONR, CTD, LIMIT, IN_RANGE, MOD, TOF): khớp kiểu dữ liệu, chân và ngữ nghĩa. Còn bỏ qua tiếp điểm NO/NC và cuộn thường/đảo vì chỉ là ký hiệu đồ họa LAD.
- Alias tiếng Anh 428/474. Eval vẫn assisted 100%. Điểm yếu: "retentive on-delay timer" chưa ra TONR ở top 3 vì manual gọi là "time accumulator". mcp_server list_sources đã cập nhật phạm vi Siemens.
- Tiếp theo: GĐ 5.4 gói 2 – S7-1200 chương 8.6–8.10 (move, conversion, program control, word logic, shift/rotate) từ tr.227.


## S21 – 2026-12-08 – GĐ 5.4 Siemens S7-1200, gói 2

- Codex trích 46 bản ghi từ 2858fe1bb0a9 tr.227–302 (chương 8.6–8.10): data_transfer 6, conversion 7, program_control 11, câu lệnh SCL 9, word_logic 9, shift 4. Nhóm siemens_s7_1200 có 102 bản ghi. README thêm mục Gói 2 và danh sách chưa trích (Serialize, SCATTER/GATHER, PEEK/POKE, Variant, Array, legacy, bảng chuyển đổi SCL 8.7.2, ENDIS_PW). Có thêm 25 dòng đối chiếu (tổng 81) và 46 dòng checklist S21.
- Rà soát: validator chạy trên repo thật đạt 102/102 PASS. Mọi id đối chiếu tồn tại, checklist không trùng và đủ mọi bản ghi. Tự đối chiếu 6/46 (13%) với PDF: SCALE_X, NORM_X, ROUND (10.5→10), UMOVE_BLK, SHR (N: USInt, UDInt), DECO đều khớp.
- Alias 474/520. Eval vẫn assisted 100%. Điểm yếu tra cứu: "block move uninterruptible" chưa ra UMOVE_BLK ở top 3; "jump to label" ra GOTO trước JMP.
- Tiếp theo: GĐ 5.4 gói 3 – vùng nhớ S7-1200 (I/Q/M/DB, địa chỉ, retentive).


## S22 – 2026-12-08 – GĐ 5.4 Siemens S7-1200, gói 3 (vùng nhớ)

- Codex tạo bảng vùng nhớ 20_structured/memory_maps/siemens_s7_1200_memory.json từ 2858fe1bb0a9 tr.25–28, 62–64, 81–95 và 528. Bảng có 6 region: I và Q mỗi vùng 0–1023 byte; I:P chỉ đọc; Q:P chỉ ghi; M 0–4095 cho 1211C/1212C và 0–8191 cho 1214C/1215C/1217C. System/clock memory, ngân sách retentive (14336 B từ V4.5, 10240 B với V4.x) và HSC ID1000–ID1020 ghi trong constraints. Bản tóm tắt tiếng Việt kèm đối chiếu FX3U/FX5U ở S22_SIEMENS_S7_1200_MEMORY_AREAS.md.
- Schema memory_map thêm trường tùy chọn `addressing` (suffix|byte_bit). mcp_server.map_address hiểu I0.0, %Q1.7, IW64, MD20, I0.3:P và DB5.DBX2.1, có kiểm tra bit 0–7 và tràn biên W/D, trả thêm `parsed`. Claude thêm gợi ý khi gõ `M100` cho S7 (cần M100.0/MB100). Có công cụ mới tools/validate_memory_map.py.
- Rà soát: validate_memory_map PASS 5/5 map. Hai cảnh báo 4095/8191 là biên suy ra từ dung lượng 4096/8192 byte. Đã tự đối chiếu với văn bản PDF 8 nhóm số liệu (dung lượng I/Q/M, retentive, bit system memory, tần số clock, kích thước timer/counter tr.28, quyền :P tr.89–90, HSC tr.528) và tất cả đều khớp. Đã thử lại 14 ca map_address, gồm ca hồi quy X17/D200/M100 của Mitsubishi. Eval assisted 100%, validate_knowledge siemens PASS 102/102. Kết quả kiểm tra ở tracking/s22_memory_map_validation.json.
- Không tạo region DB (manual không nêu dải số DB) hoặc L (chỉ truy cập symbolic: 16 KB cho cycle, 6 KB cho mỗi luồng interrupt). Manual cũng không nêu địa chỉ onboard mặc định theo CPU và thứ tự byte Word/DWord. Chưa thử trong TIA Portal hoặc trên PLC. Registry không đổi trạng thái, tài liệu vẫn INDEXED.
- Tiếp theo: gói 3b, khác biệt vùng nhớ S7-1500/S7-200 SMART, hoặc gói 4 tùy chọn (PID_Compact/Motion), theo GOAL_MAP.


## S23 – 2026-12-08 – GĐ 5.4 Siemens, gói 3b (vùng nhớ S7-200 SMART, khác biệt S7-1500)

- Codex tạo 20_structured/memory_maps/siemens_s7_200_smart_memory.json gồm 37 region, nguồn e01b21f7169d tr.20–21, 67–76, 137–138, 248, 358–360, 757–791, 865–893, 904–907. Nội dung: I/Q 0–31, PROFINET 128–1151 và I-Device 1152–1279 cho SR/ST; V theo model (8191/12287/16383/20479); M, S 0–31; L 0–63; AIW/AQW 0–110 tại byte chẵn, chỉ có trên SR/ST; các dải SM chỉ đọc và đọc/ghi; T theo loại và độ phân giải; C0–255; HC0–3 (CR) hoặc HC0–5 (SR/ST); AC0–3. Schema có thêm `addressing: element` ở cấp region. map_address nhận V/SM/S/L/AIW/AQW và T/C/HC/AC, lọc theo model.
- S7-1500 chỉ có Programming Guideline (fed04eaddbee), nên không tạo JSON. S23_SIEMENS_S7_200_SMART_S7_1500_MEMORY.md ghi khác biệt định tính: BOOL theo byte, Little-Endian trong optimized block, global DB thay M, thứ tự tốc độ truy cập, retain (bảng 3-7). Claude bổ sung dung lượng retentive 1511/1513 88 kByte, 1515/1516 472 kByte, 1518 768 kByte (tr.64). File này có bảng đối chiếu SMART ↔ S7-1200 ↔ FX3U ↔ IEC.
- Rà soát: validate_memory_map PASS 6/6. Đã tự chạy 19 ca map_address, gồm ca hồi quy S7-1200/Mitsubishi. Đã đối chiếu với PDF: VB12281 ở bảng Retentive Ranges tr.138 lệch với VB12287 ở E.5 (chênh lệch trong chính manual, đã ghi lại); PROFINET I128.0–I1151.7 (tr.906); I ghi được vì chân OUT nhận IB/IW (tr.227); 3 ý S7-1500 (tr.14, 15, 64). Eval assisted 100%.
- Thử thêm hai luồng trích độc lập. OpenCode/AgentRouter khớp Codex ở mọi dải nhưng sai quyền truy cập I (ghi `read`). freellmapi lỗi 503/502/429, còn đầu ra gpt-oss-120b bị cắt và có khẳng định sai. Người dùng chốt chỉ dùng Codex.
- Tiếp theo: gói 4 tùy chọn (PID_Compact 8a53125452ab hoặc Motion S7-1500), hoặc chuyển sang GĐ 5.5 theo GOAL_MAP. S7-1500 cần bổ sung System Manual nếu muốn có bảng địa chỉ.


## S24 – 2026-12-08 – GĐ 5.4 Siemens, gói 4 (PID_Compact / PID_3Step / PID_Temp)

- Codex trích từ 8a53125452ab (PID Control Function Manual, tr.245–430) vào nhóm mới 20_structured/instructions/siemens_pid/: 3 bản ghi lệnh với 75 operand (PID_Compact V2/V3 21, PID_3Step V2 28, PID_Temp 26), gồm bảng State/Mode, ErrorAck/Reset/ActivateRecoverMode và ví dụ SCL + LD. Bỏ qua V1, static tag chi tiết, tuning qua TIA UI, PID basic functions và các hàm 11.5–11.12. Đã thêm 3 dòng S24 vào instructions_done.csv.
- Thư mục tri thức mới 20_structured/error_codes/siemens_pid/ gồm 57 mã ErrorBits: PID_Compact 16 (tr.277–279), PID_3Step 18 (tr.336–338), PID_Temp 23 (tr.422–424), tính cả mã 0000_0000 (info). validate_knowledge.py có thêm `--kind error_code`. MCP có thêm tool thứ 5 `get_error_code`, nhận 16#/0x/dạng có khoảng trắng và tách mã tổ hợp thành các bit thành phần.
- Rà soát: validate PASS cho 7 nhóm (5 nhóm lệnh cũ, siemens_pid lệnh và mã lỗi). So danh sách mã với bảng nguồn: 57/57, không thiếu, không thừa; các trang này không lẫn bảng Warning. Đối chiếu 6/54 mã khác 0 (11%) và 9 chân Input của PID_Compact với tr.261: khớp. Thử get_error_code: một mã, tổ hợp 0003, mã chung 0001 trả 3 khối, mã 2000 chỉ PID_3Step, mã không tồn tại có gợi ý. Alias 477/523; eval assisted 100%.
- Không thêm dòng đối chiếu chéo PID vì nhóm IEC/FX5 chưa có bản ghi PID. Ví dụ SCL/LD chưa biên dịch trong TIA Portal.
- Tiếp theo: GĐ 5.4 còn gói tùy chọn (PID basic functions, hàm 11.5–11.12, Motion S7-1500), hoặc chuyển sang GĐ 5.5 theo GOAL_MAP.


## S25 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 1

- Codex trích 60 lệnh từ 8d9225e42bea (VC Series Micro-PLC Programming Manual) tr.70–107 vào nhóm mới 20_structured/instructions/veichi_vc/. Theo mục: contact logic 26, main control 2, SFC 5, timer 4, counter 3, program flow 12, data transmission 8 (tới XCH, mục 6.2.8). Manual chỉ có IL và LD nên ví dụ ghi IL nguyên văn và LD. Thêm 60 dòng S25 vào instructions_done.csv. instruction_equivalents.json được cập nhật 23 dòng và thêm 24 dòng, tổng 105.
- Rà soát: validate PASS cho 7 nhóm. Codex không sửa tools/. Tự đối chiếu 6/60 bản ghi với PDF: TON (dừng ở 32.767, chỉ dùng trong main program), TONR (giữ giá trị khi OFF), CTU (C0–C199), FOR, CJ (nhãn 0–127), BMOV. Tất cả khớp. Cả 261 id đối chiếu chéo đều tồn tại. Alias 537/583. Eval assisted 100%.
- Giới hạn: bảng "Applicable soft element" có ô gộp nên danh sách soft element của một số operand có thể chưa đủ; bản ghi đã ghi chú việc này. Time base của T sẽ làm ở gói 2 (bảng soft element). Điểm yếu tra cứu: "retentive timer" lọc theo VC chưa ra TONR trong top 3. Claude cập nhật câu not_covered_yet trong mcp_server.
- Tiếp theo: GĐ 5.5 gói 2, bảng soft element VC (chương 3 tr.47–58), sau đó gói 3 với lệnh từ DXCH (tr.107) và 6.3 số học.


## S26 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 2 (bảng soft element)

- Codex tạo 20_structured/memory_maps/veichi_vc_devices.json (addressing suffix, 33 region) từ 8d9225e42bea tr.25, 31, 48–58, 341–342, 357–358. X/Y bát phân: VC1S X0–X47/Y0–Y27, VC1 X0–X177/Y0–Y177. M0–2047, LM0–63, SM0–511 (tách nhóm), S0–19/S20–1023, T0–209 100 ms/T210–251 10 ms/T252–255 1 ms, C0–199 16 bit/C200–235 32 bit/C236–255 (VC1S) hoặc C236–263 (VC1) high-speed, D0–7999, V0–63, Z0–15, SD0–511 (tách nhóm). Retention M/S/C/D là configurable (System block), T nonretentive trên VC1S/VC1. Không tạo R (VC1S ghi "/") và VC2/3/5 (Planning). Thêm S26_VEICHI_VC_SOFT_ELEMENTS.md, gồm bảng đối chiếu Veichi ↔ FX3U ↔ S7-200 SMART ↔ S7-1200. mcp_server: map_address lọc theo model VC1S/VC1 cho map suffix; cập nhật not_covered_yet. Kết quả thử nằm trong tracking/s26_memory_map_validation.json (39 ca).
- Rà soát: validate_memory_map PASS 7/7. Đã tự chạy 14 ca map_address: X47/X50 VC1S, X8 (lỗi radix), T209/T210/T252, C236/C263 VC1, C263 VC1S (rỗng), R0 (rỗng), và hồi quy X17/I0.0/VD100/T37. Đối chiếu PDF tr.48–49, 51–52: dải X/Y, các nhóm T/C, ghi chú "power outage for VC2/3/5 only" của T. Tất cả khớp.
- Chênh lệch trong manual, đã ghi lại: VC1S ghi 36 inputs nhưng dải X0–X47 có 40 địa chỉ. VC1 ghi C0–C255 ở tr.25 nhưng C0–C263 ở tr.49, map dùng C263. VC3 SD0–SD1024 trong cột Planning.
- Tiếp theo: GĐ 5.5 gói 3, lệnh từ DXCH (6.2.9, tr.107) và 6.3 số học (tr.111–120).


## S27 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 3 (DXCH → DEG)

- Codex trích 46 lệnh từ 8d9225e42bea tr.107–130 vào 20_structured/instructions/veichi_vc/, gồm 6.2.9–6.2.14 (DXCH, PUSH, FIFO, LIFO, WSFR, WSFL: 6 lệnh), 6.3 số nguyên ADD→DSUM (20) và 6.4 số thực RADD→DEG (20). Nhóm có 106 bản ghi. Thêm 46 dòng S27 vào instructions_done.csv. instruction_equivalents.json tăng lên 143 dòng. Kết quả nằm trong tracking/s27_review_sample.json.
- Rà soát: validate PASS cho 7 nhóm lệnh, mọi id crossref tồn tại. Tự đối chiếu 6/46 bản ghi với PDF: ADD (SM81/80/82, tr.111), DIV (D chứa thương và dư, tr.113), SQT, FIFO (SM80 khi D1=0, tr.108–109), SIN (radian, tr.124), DMUL (tr.116). Tất cả khớp. Alias 583/629, eval assisted 100%.
- Lỗi in trong manual, ghi trong constraints, không tự sửa: SQT ghi "S ≥ 0 báo lỗi" và gọi SM82 là Carry; DIV ghi "S2 ≠ 0 báo lỗi"; DMUL ví dụ 83000×2000=1660000000 (đúng ra là 166000000). Theo Codex, SUM, TAN, POWER và RMUL còn không nhất quán về cờ hoặc ví dụ; LN/LOG thiếu miền xác định. Phần dư DIV nằm ở D+1 là suy từ câu "D includes two units".
- Codex chạy validator không kèm --no-report nên ghi đè tracking/knowledge_validation_*.json. Đây là báo cáo validator tự sinh, Claude chạy lại cũng sinh ra; không ảnh hưởng dữ liệu.
- Tiếp theo: GĐ 5.5 gói 4, từ 6.5 Value conversion (tr.130), rồi 6.6 logic word và 6.7 dịch/xoay bit.


## S28 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 4 (DTI → EROMWR)

- Codex trích 47 lệnh từ 8d9225e42bea tr.130–158: 6.5.1–6.5.17 chuyển đổi kiểu (DTI → ITA, 17), 6.6 logic theo word (8), 6.7 dịch/xoay bit (14), 6.8.1–6.8.8 ngoại vi (FROM, DFROM, TO, DTO, VRRD, REFF, REF, EROMWR). Nhóm có 153 bản ghi. Thêm 47 dòng S28 vào instructions_done.csv. instruction_equivalents.json có 182 dòng. Kết quả nằm trong tracking/s28_review_sample.json. Manual còn ATI/LCNV/RLCNV (6.5.18–20) và PR/TKY nằm ngoài danh sách mục lục đã giao, để sang gói sau.
- Codex làm xong mọi file và kiểm tra, nhưng mất kết nối khi viết báo cáo cuối ("ChatGPT response DOM disappeared"), nên s28_codex_out.md rỗng. Claude kiểm tra lại đầu ra trên repo: đủ.
- Rà soát: validate PASS cho 7 nhóm (--no-report), mọi id crossref tồn tại. Tự đối chiếu 9/47 bản ghi với PDF: DTI (operand error ngoài ±32768), INT/DINT (làm tròn → borrow, tràn → SM81, lỗi in "long integer" và thiếu dấu âm đã ghi chú), BCD (>9999), DBCD (>99999999), SEG (>15), ASC (SM85), SHL, FROM (chỉ VC2/3/5, tr.154). Tất cả khớp. Eval assisted 100%.
- Thử chạy song song luồng Codex thứ 2 ở chế độ read-only để rà chéo 10 bản ghi S27. Chạy được, không sửa file. Kết quả: 0 sai, 5 bản ghi thiếu số hiệu cờ (WSFR, DSUM, RSQT, POWER, DEG); thêm mâu thuẫn của manual ở DSUM (0≤S2≤255 báo lỗi), POWER (Zero và Carry cùng SM81), WSFR (X0/M0). Việc bổ sung đã ghi vào GOAL_MAP.
- Tiếp theo: GĐ 5.5 gói 5 (ATI/LCNV/RLCNV, PR/TKY, 6.9 RTC trở đi) và sửa nhỏ 5 bản ghi S27.


## S29 – 2026-12-08 – GĐ 5.5 Veichi VC, gói 5 (3 luồng Codex song song)

- Theo yêu cầu người dùng, chạy 3 luồng Codex ghi song song, phạm vi không chồng nhau. Mỗi luồng chỉ tạo JSON của phần mình, còn checklist, crossref, README và review ghi vào tracking/_parallel/; Claude gộp sau rồi xóa thư mục tạm. A: ATI/LCNV/RLCNV, PR/TKY, 6.9 RTC, 6.10 high-speed I/O, 6.11 control calculation (34 lệnh, tr.137–197). B: 6.12–6.16, gồm communication, check, enhanced bit, word contact và comparison contact (35 lệnh, tr.197–223). C: 6.17–6.23, gồm bulk data, datasheet, string, file register, positioning, data processing, RND/DUTY (42 lệnh, tr.223–263). Tổng 111 lệnh, nhóm có 264 bản ghi, phủ hết chương 5–6.
- Gộp: thêm 111 dòng S29 vào instructions_done.csv. Crossref thêm 101 dòng (tổng 283); 7 dòng cũ (eq/ne/gt/lt/ge/le/limit) được thêm id Veichi, id phụ đặt ở trường veichi_vc_related. Ba file trùng tên LD/AND/OR của 6.16 được đổi thành veichi_vc_ld_cmp/and_cmp/or_cmp. Review gộp ở tracking/s29_review_sample.json.
- Rà soát: validate PASS 7 nhóm, mọi id crossref tồn tại. Tự đối chiếu 12/111 bản ghi với PDF: TRD (SD60–66), PID, ATI, CRC16 (16#FFFF), LD so sánh, RND (SM270), DUTY (SM/SD430–434), LIMIT (VC3/VC5), HOUR, BKADD, PLSY (VC1S VC1 VC2 VC3), STRLEN. Tất cả khớp. Alias 741/787, eval assisted 100%.
- Lỗi in manual được ghi trong constraints, ví dụ LIMIT "S1<=S3<=S2, D=S2" trái với ví dụ, RND cờ SM270 thay vì SM80, DRVA mâu thuẫn absolute/relative, IL thiếu toán hạng ở LD>. Có 13+5 lệnh không có ví dụ IL đọc được từ văn bản trích (PR, DHSPI, ABSD, DABSD, ALT…). Nhiều lệnh chỉ áp dụng cho VC2/VC3/VC5; đọc Applicable model trước khi dùng cho VC1S/VC1.
- Tiếp theo: sửa nhỏ 5 bản ghi S27 (số hiệu cờ). Sau đó chọn giữa mã lỗi VC (phụ lục) và chuyển sang hãng/giai đoạn kế tiếp theo GOAL_MAP.


## S30 – 2026-12-08 – GĐ 5.5 chốt + 5.7/5.8/5.9 gói 1 (5 luồng Codex song song)

- Theo yêu cầu người dùng, chạy 5 luồng Codex ghi song song. Mỗi luồng chỉ ghi thư mục riêng, phần chung để ở tracking/_parallel/. Claude rà soát, gộp, rồi xóa thư mục tạm. Prompt ở scratchpad (không lưu repo).
  - A Veichi: sửa 5 bản ghi S27 (WSFR, DSUM, RSQT, POWER, DEG) và tạo 65 mã lỗi VC ở error_codes/veichi_vc/. Chốt 5.5.
  - B Omron: bảng vùng nhớ CP1H/CP1L memory_maps/omron_cp1_memory.json (54e35e85ab3a, 14 region) và S30_OMRON_CP1_MEMORY_AREAS.md. Sửa mcp_server map_address cho địa chỉ Omron và validate_memory_map.py. 49 ca thử PASS.
  - C: 56 lệnh Omron CP1E (a06e9257be1d tr.41–68).
  - D: 58 lệnh Panasonic FP0R (cf83f16babc5 tr.38–185).
  - E: 50 IBox AutomationDirect DL405 (a2e86730511d tr.10–119), hình nguồn ở automationdirect_dl405/figures/.
- Inovance (5.6) không làm được: kho chỉ có 2 hướng dẫn phần cứng, 77 trang. Luồng 2 chuyển sang vùng nhớ Omron.
- Claude sửa sau khi gộp:
  - validate_knowledge.py nhận mnemonic kết thúc bằng ký hiệu (ST/, OR↑). Sau đó đưa 11 bản draft Panasonic vào nhóm (bảng thiết bị tr.45 khớp lớp chữ PDF).
  - get_instruction ưu tiên khớp nguyên văn ký hiệu (ST↑ ≠ ST, LD>= chỉ trả LD>=).
  - AD: thêm đơn vị 0.01 s cho ONDTMR/OFFDTMR, xóa footer trang lẫn vào mô tả 5 bản ghi.
  - Cập nhật not_covered_yet và crossref trong list_sources.
- Gộp: 164 dòng S30 vào instructions_done.csv (tổng 951). Crossref cập nhật 24 dòng (vẫn 283 dòng), thêm cột omron_cp1e/panasonic_fp0r/automationdirect_dl405, mọi id tồn tại. Review gộp ở tracking/s30_review_sample.json.
- Rà soát:
  - Validator PASS cho 10 nhóm lệnh và 2 nhóm mã lỗi; memory map 8/8 PASS (2 cảnh báo S7-1200 có từ trước).
  - Đối chiếu nguồn: Veichi mã lỗi đủ 37 + 19 mã, nội dung mã 64. CP1E !LD/@LD/%LD (tr.43), KEEP, DIFU. Omron DM theo model (tr.122). FP0R TML/TMR/TMX/TMY (tr.72) và ST↑ (tr.45). AD ONDTMR (tr.24). Thử MCP: map_address CIO 0.00/W5.03/D32767/A500.12/T0000 và hồi quy FX3U/S7/VC; get_error_code 69 VC.
  - Alias 905/951. Eval assisted 100%, literal 86% (baseline 82%).
- Mâu thuẫn manual được ghi trong constraints:
  - CP1E: DIFU ví dụ tr.62 ngược chiều cạnh; KEEP TR tr.56/57.
  - CP1L L: DM trực tiếp D32000 nhưng gián tiếp @D30000 (tr.122).
  - Veichi: POWER Zero/Carry cùng SM81.
  - AD: ECEMAIL/NETCFG/SQUAREB…
- Tiếp theo: Omron gói 2 (SETB/RSTB tr.69 trở đi + vùng nhớ CP1E), Panasonic gói 2 (9.3+, chương 5–8, 10), AD gói 2 (CTRIO tr.120), hoặc GĐ 6 mẫu code. Inovance cần tải thêm manual.


## S31 – 2026-12-08 – GĐ 5.7/5.8/5.9 gói 2 (5 luồng Codex song song)

- Phân luồng:
  - A: Omron CP1E tr.69–126, 51 lệnh (SETB/RSTB, sequence control, timer/counter, so sánh bằng). Dừng ở ranh giới họ toán tử.
  - B: Omron CP1E tr.144–188, 57 lệnh (data movement, data shift, ++/--).
  - C: Panasonic FP0R, 56 lệnh (chương 5–8, so sánh 9.3–9.9).
  - D: bảng vùng nhớ FP0R (37 region) và S31_PANASONIC_FP0R_MEMORY_AREAS.md. Sửa mcp_server map_address cho bit hex (R10F) và lọc theo model C10/C14/C16/C32/T32/F32.
  - E: AutomationDirect DL405, 50 IBox tr.120–240 (hết manual), 153 hình trong figures/.
  - Tổng +214 lệnh, checklist 1165 dòng. Nhóm hiện có: omron_cp1e 164, panasonic_fp0r 114, automationdirect_dl405 100.
- Claude sửa khi gộp:
  - validate_knowledge.py nhận tiếp điểm so sánh viết "LD =S" hoặc dạng gộp "LD/AND/OR =SL" (W483 không có chuỗi AND=SL nguyên văn).
  - Lỗi mã hóa của Codex thay dấu "–" bằng "?": sửa 74 file (CP1E và map FP0R). Ví dụ 0000?FFFF → 0000–FFFF, OFF?ON?OFF → OFF→ON→OFF, SV?0 → SV→0.
  - Crossref: gộp lại chỉ phần ghi chú thêm mới để tránh lặp; MOVER đưa vào automationdirect_dl405_related.
  - Gộp README addendum (đã sửa "?") và cập nhật not_covered_yet.
- Rà soát:
  - Validator PASS cho 10 nhóm lệnh và 2 nhóm mã lỗi. Memory map 9/9 PASS.
  - Đối chiếu nguồn:
    - CP1E: XFER N 0000–FFFF (tr.144+); TIM/TIMX SV #0000–#9999 / &0–&65535, đơn vị 100 ms, N 0–255.
    - FP0R: bảng thiết bị STD= khớp toạ độ dấu ● trong PDF tr.188; DT0–12314 / DT0–32764 / DT90000–90439 và hold mặc định 1008/WR248 (tr.890–891).
    - DL405: SCALEB (DS6 only, tr.190).
  - map_address: R10F, DT90000 C32, DT12314 và DT12315 (ngoài dải) C10; hồi quy FX3U/CP1H/VC1S/S7 vẫn đúng.
  - Alias 1102/1165. Eval assisted 100%, literal 86%.
- Mâu thuẫn manual được ghi trong constraints: CP1E timer khi mất điện (bảng vs tr.103) và jump/interlock; FP0R ICTL (INT0–13 vs 0–7), T32 hold khi hết pin, DT90439/90443; DL405 CTRIO/CTRVELO…
- Tiếp theo:
  - Omron gói 3: so sánh tr.127–143, tr.189–220, conversion. Panasonic gói 3: chương 10–11.
  - Bảng vùng nhớ CP1E. AD cần DL405 User Manual cho lệnh cơ bản/V-memory. Hoặc GĐ 6.


## S32 – 2026-12-09 – GĐ 5.7/5.8 gói 3 (5 luồng Codex song song)

- Phân luồng:
  - A: Omron CP1E, 60 biến thể tiếp điểm so sánh <>, <, <=, >, >= (tr.124–126, mã 305–328). Cùng 12 biến thể "=" của S31 là đủ 72 biến thể.
  - B: Omron CP1E, 58 lệnh: so sánh thời gian =DT…>=DT (18), CMP/CPS/TCMP/ZCP… (12) tr.127–143; ++B/++BL/--B/--BL (8) tr.189–193; cộng (16) và trừ nhị phân không carry (4) tr.194–205. Dừng ở -C/-CL tr.206.
  - C: Omron CP1E, 38 lệnh conversion/logic/special math tr.221–264 (19 lệnh cơ sở + 19 biến thể @).
  - D: Panasonic FP0R chương 10 Transfer, 18 lệnh (đủ chương) tr.201–244.
  - E: Panasonic FP0R chương 11–12, 34 lệnh tr.245–318, có 34 hình LD trong figures/.
  - Tổng +208 lệnh, checklist 1373 dòng. omron_cp1e 320, panasonic_fp0r 166.
- Không làm vùng nhớ CP1E vì kho không có W480 (CP1E Software User's Manual).
- Claude sửa khi gộp:
  - validate_knowledge.py nhận tiếp điểm so sánh ở dạng tiêu đề "LD, AND,<br>OR+=DT" và tên toán tử trần ("=DT, <>DT…") khi hậu tố có ít nhất 2 chữ cái (DT, SL). Hồi quy 10 nhóm vẫn PASS.
  - Sửa lỗi "?" còn sót từ S31 trong crossref (pp.89–90). Lần này Codex không sinh lỗi "?" mới.
  - Crossref: 286 dòng (+3 mới, 30 dòng bổ sung id/ghi chú), mọi id tồn tại, không xung đột. Gộp README addendum và cập nhật not_covered_yet. Review gộp ở tracking/s32_review_sample.json.
- Rà soát:
  - Validator PASS cho 10 nhóm lệnh và 2 nhóm mã lỗi.
  - Đối chiếu 21/208 bản ghi ngẫu nhiên với lớp chữ PDF: function code/số F có mặt ở trang nguồn và bảng phụ lục. Ví dụ <> 305–308, < 310–313, >= 325–328; =DT 341, >=DT 346; CPSL 115, TCMP 085, DMPX 077, BINL 058, NEG 160, ASC 086, APR 069, --B 596; FP0R F22/F25/F32. Bản ghi @ trỏ cả tr.38 và trang lệnh gốc.
  - Alias 1233/1373. Eval assisted 100%, literal 86%, paraphrase 57%.
- Mâu thuẫn manual được ghi trong constraints:
  - CP1E: A351/A352 trong ví dụ so sánh thời gian, !CPSL, ZCP signed/unsigned, MLPX/DMPX control word, APR. Không có TST/TSTN trong W483.
  - FP0R: F6 DGT H130, F7 MV2 đích, P13 PICWT tên khác hình, F16 steps, F32/F33 và F52/F53 lưu dư ở DT90015/90016.
- Tiếp theo: Omron tr.206–220 (trừ có carry/BCD, nhân, chia) và số thực tr.265+; Panasonic chương 13 tr.319+. Hoặc GĐ 6.


