# Veichi VC — Giai đoạn 5.5, gói 1–5 (S25–S29)

153 bản ghi từ *VEICHI VC Series Micro-PLC (Basic) Programming Manual*, doc_id `8d9225e42bea`. Trang dưới đây là trang PDF vật lý, đếm từ 1 theo mốc `<!-- page: N -->`. Phần 4.5 tr.69 giải thích operand, flag bit và hạn chế sử dụng lệnh. Chương 3 tr.47–58 cung cấp ngữ cảnh về soft element, độ phân giải timer và Indexing. Phần 4.1 tr.60–61 ghi LAD, IL và SFC. Các bản ghi dùng mã ngôn ngữ LD của schema cho LAD và IL cho mã lệnh.

| Mục | Nội dung | Trang PDF | Số bản ghi |
| --- | --- | --- | ---: |
| 5.1 | Contact logic | 72–83 | 26 |
| 5.2 | Main control | 83–84 | 2 |
| 5.3 | SFC | 84–86 | 5 |
| 5.4 | Timer | 86–89 | 4 |
| 5.5 | Counter | 89–91 | 3 |
| 6.1 | Program flow control | 98–103 | 12 |
| 6.2.1–6.2.8 | Data transmission, MOV đến XCH | 104–107 | 8 |
| 6.2.9–6.2.14 | Data transmission, DXCH đến WSFL | 107–111 | 6 |
| 6.3.1–6.3.20 | Integer arithmetic, ADD đến DSUM | 111–121 | 20 |
| 6.4.1–6.4.20 | Floating-point arithmetic, RADD đến DEG | 121–130 | 20 |
| 6.5.1–6.5.17 | Value conversion, DTI đến ITA | 130–137 | 17 |
| 6.6.1–6.6.8 | Word logic, WAND đến DWINV | 140–145 | 8 |
| 6.7.1–6.7.14 | Rotate/shift, ROR đến SFTL | 145–153 | 14 |
| 6.8.1–6.8.8 | Peripheral, FROM đến EROMWR | 154–158 | 8 |
| **Tổng** | | | **153** |

## Phạm vi còn lại

- Tr.70–71 và 92–97 là mục lục chương. Tr.100 thuộc ví dụ sai của LBL, bản trích chỉ còn tiêu đề chương và số trang.
- Gói 4 (S28) hoàn thành 47 mục được giao. Manual còn ATI, LCNV, RLCNV (6.5.18–6.5.20, tr.137–140) và PR, TKY (sau EROMWR, tr.158–160) ngoài danh sách 47 mục; để lại cùng 6.9 Real-time clock instructions trở đi.
- MOV/DMOV và FMOV/DFMOV nằm ở các mục và bảng riêng. SET Sxx, OUT Sxx, RST Sxx là các mục có operand đích D và Step length riêng trong SFC. Chương 3 chỉ được tham chiếu để đọc ký hiệu và đơn vị của ví dụ, không trích thành bảng vùng nhớ.

## Đọc bảng operand

- Cột Applicable soft element trong bản Markdown có ô gộp và các ô trống. Bản ghi chỉ liệt kê ký hiệu đọc được trên dòng operand. Các bảng nhiều lựa chọn của 5.1, preset của 5.4–5.5, FOR và các bảng 6.2.1–6.2.8 có ghi chú về khả năng thiếu phần tử ngay tại operand liên quan. OUT, PLP và PLF giữ ký hiệu thấy trên dòng nguồn. Ví dụ xác nhận Y là coil đích, còn quyền ghi từng soft element khác cần đối chiếu lại bảng gốc.
- Cột Indexing có dấu √ xác nhận ở cấp dòng operand. Ô trống để ở trạng thái chưa xác nhận. Chương 3 tr.56 có hạn chế riêng cho SM và SD khi dùng Z addressing.
- CALL lấy kiểu, hướng và số lượng parameter từ local variable table. Dòng S của TONR và CTR bị tách qua trang, được đọc lần lượt ở tr.87 và 90. Các bảng Influence flag bit trong nhóm đã trích để trống phần giá trị. Với DCNT, SM ở Function description chọn hướng đếm.

## Ví dụ và giới hạn

- Các dòng IL giữ nguyên chữ và cách ngắt dòng của bản trích, kể cả nơi một lệnh bị xuống dòng hoặc ký hiệu ví dụ bị lệch. LD mô tả rung dựa trên ví dụ nguồn khi có. Nếu bản trích thiếu ví dụ hợp lệ, LD được đánh dấu là minh họa theo Function description.
- Bản trích thiếu IL đầy đủ cho LDP, ANDP, FOR và NEXT. INV, NOP, các lệnh SFC, WDT, EI, DI, CIRET, STOP, CALL và CSRET thiếu ví dụ IL hợp lệ trong phần đã đọc. CALL chỉ có các ví dụ không hợp lệ tại tr.103. LBL dùng ví dụ hợp lệ trong mục CJ tr.101.
- Tr.74 ghi NO trong tiêu đề ORI, trong khi Function description và ví dụ mô tả NC. Tr.77 có mũi tên ngược trong mô tả ED, Note tr.78 xác nhận ON → OFF. Bảng mẫu IL của nhóm edge contact và edge output tr.78–81 ghi LD (S), còn tên mục và mô tả xác định lệnh tương ứng. Note của DFMOV và bảng kiểu S2 không thống nhất khi dùng C cho S2 (tr.106).
- Các bản ghi ở mức `source_checked`. Chưa biên dịch hay chạy trên PLC.

## Giới hạn gói 3 (S27)

- Các dấu điều kiện DIV/DDIV/RDIV, SQT/DSQT/RSQT và SUM/DSUM/RSUM mâu thuẫn với ví dụ; không tự sửa. DINC/DDEC và VABS/NEG có cận hoặc dấu đáng ngờ. TAN, POWER, SQT/DSQT có mã/tên cờ không nhất quán. Ví dụ DMUL và RMUL có số liệu/dấu không nhất quán; WSFR có X0/M0 khác nhau và WSFL có mô tả hướng S3 khác Function description. LN/LOG không nêu miền đầu vào trong mục tương ứng. LOG/RAD/DEG chỉ hỗ trợ VC2/VC3/VC5. Các lưu ý ghi tại từng bản ghi.
- Gói 3 tiếp tục quy tắc đọc bảng ô gộp: chỉ liệt kê soft element chắc chắn, giữ dấu Indexing và chú thích thiếu dữ liệu tại operand. Các ví dụ IL giữ nguyên bản trích; LD mô tả rung. Chưa xác nhận bằng IDE hoặc PLC.

## Giới hạn gói 4 (S28)

- INT/DINT: cách xử lý phần thập phân và dấu cận dưới mâu thuẫn; SEG chỉ xác nhận 0x0F → 0x71, thiếu bảng mã đầy đủ; DROR thiếu dòng S2 trong Markdown, PDF tr.148 xác nhận INT và Indexing; SHR bổ sung IL từ PDF tr.150. RCL/DROL/DRCL và SFTL có mô tả hướng mâu thuẫn; DWAND lỗi ký hiệu operand; DFROM mâu thuẫn đơn vị.
- REFF: ví dụ không khớp rung và bảng lượng tử VC1; VRRD ghi Reserve; EROMWR mâu thuẫn cận số phần tử và ví dụ, không nêu tuổi thọ EEPROM. FROM/TO chỉ áp dụng VC2/VC3/VC5. Chưa biên dịch hoặc chạy PLC.

## Gói 5 (S29) – chạy song song 3 luồng Codex

### Luồng A

### S29-A – GĐ 5.5, gói 5 (Veichi VC)

Nguồn: doc_id `8d9225e42bea`, VC Series Micro-PLC Programming Manual; toàn bộ số trang dưới đây là trang PDF vật lý. Tổng cộng 34 bản ghi mới, không trùng tên.

| Mục | Nhóm | Số bản ghi | Trang PDF | Mnemonic |
|---|---|---:|---|---|
| 6.5.18–6.5.20 | Value conversion | 3 | 137–140 | ATI, LCNV, RLCNV |
| 6.8.9–6.8.10 | Peripheral | 2 | 158–160 | PR, TKY |
| 6.9 | Real-time clock | 9 | 161–168 | TRD, TWR, TADD, TSUB, HOUR, DCMP, TCMP, HTOS, STOH |
| 6.10 | High-speed I/O | 13 | 169–186 | HCNT, DHSCS, DHSCI, DHSPI, DHSCR, DHSZ, DHST, DHSP, SPD, PLSY, PLSR, PLS, PWM |
| 6.11 | Control calculation | 7 | 187–197 | PID, RAMP, HACKLE, TRIANGLE, ABSD, DABSD, ALT |

**Giới hạn và điểm cần đối chiếu:**

- Bảng Applicable soft element có ô gộp; danh sách chỉ gồm phần tử đọc được chắc chắn, có ghi chú tại operand khi cần.
- Ví dụ lấy từ nguồn; không viết ST. PR, DHSPI, ABSD, DABSD, ALT có ví dụ dạng hình LD, chưa có IL Application instance nguyên văn được xác nhận. PLS dùng mẫu PLS_SET trong Function description.
- source_checked là đối chiếu manual; chưa biên dịch hoặc chạy trên PLC. Không suy diễn hành vi từ hãng khác.
- Crossref: 34 concept mới có id Veichi thật; chưa có dòng sẵn có tương đương đủ căn cứ để bổ sung id. Các hãng khác để null.

**Lỗi in và mâu thuẫn trong manual:**

- **ATI** (tr.137-138): Manual ghi D lưu ASCII dù mô tả kết quả hex; ví dụ ghi ITA dù IL ATI. (tr.137–138).
- **LCNV** (tr.138-139): Công thức in không khớp kết quả ví dụ; giữ nguyên. (tr.138–139). IL có thêm D100 so với cú pháp 4 operand; mô tả gọi LGNV. (tr.138–139).
- **RLCNV** (tr.139-140): Công thức in không khớp kết quả ví dụ; giữ nguyên. (tr.139–140). Note ghi miền INT dù operand REAL. (tr.139–140).
- **PR** (tr.158-159): Văn bản ghi 'fixing the enabling signal to Y0', sơ đồ ghi D+8 Gating; chưa xác nhận cách ánh xạ. (tr.158–159).
- **TKY** (tr.159-160): Manual ghi thứ tự 1,2,3,4 cho 2130; ví dụ thực tế X2,X1,X3,X0. (tr.159–160).
- **TADD** (tr.163): IL ví dụ in TADD D0 D20 D30 trong khi dữ liệu nạp D10. (tr.163).
- **TSUB** (tr.164): Bảng IL in TADD; mô tả D ghi addition và SM81; Function description và ví dụ là TSUB, ví dụ SM82. (tr.164).
- **DCMP** (tr.166): Tiêu đề in dấu '-' thay cho '>' trong danh sách toán tử; bảng IL và ví dụ dùng >. (tr.166).
- **TCMP** (tr.167): Tiêu đề in dấu '-' thay cho '>' trong danh sách toán tử; bảng IL và ví dụ dùng >. (tr.167).
- **HTOS** (tr.168): Không nêu miền giá trị hoặc cách xử lý overflow. (tr.168).
- **STOH** (tr.168): Không nêu miền giá trị hoặc cách xử lý overflow. (tr.168).
- **DHSCS** (tr.169-170): Ví dụ mô tả M1 drive counter, M0 drive SM236 trong khi IL ngược lại; mốc reset tiếp điểm 1001→1000 khác HCNT tr.169. (tr.169–170).
- **DHSCI** (tr.170-171): Function description gọi DHSCS; S3 ghi 33–40 nhưng ví dụ 20, main IL thiếu HCNT và dùng M0 thay vì M2 trong mô tả. (tr.170–171).
- **DHSPI** (tr.172): Text thiếu dấu trừ cận dưới; PDF ghi −2147483648. Không nêu dải SD. (tr.172).
- **DHSCR** (tr.173): Ví dụ ghi Y1 'outputted immediately', không ghi rõ trạng thái reset; mốc reset contact 1001→1000 khác HCNT. (tr.173).
- **DHSZ** (tr.174-175): Ví dụ tr.175 lại one-hot D dưới ngưỡng, D+1 trong vùng, D+2 trên ngưỡng; mâu thuẫn Function description. S2 cận dưới in 2147483648 trong text, chưa xác nhận dấu. IL OUT Y12 từ SM249 trùng bit kết quả. (tr.174–175).
- **DHST** (tr.175-176): Bảng D113=300, IL DMOV 100 D112. (tr.175–176).
- **DHSP** (tr.177-178): Note 2 in 'SD86 and SD 181', các đoạn khác dùng SD86/87. (tr.177–178).
- **PLSY** (tr.180-181): Note ghi SD160–SD180 nhưng liệt kê cả SD181; ví dụ enable M1 nhưng mô tả flag dùng M0. (tr.180–181).
- **PLSR** (tr.181-183): Bảng operand ghi D1, cú pháp IL ghi D. Ví dụ S1=10, S3=1000 không thỏa S1*S3≥100000. Note ghi SD160–SD180 dù liệt kê SD181. (tr.181–183).
- **PLS** (tr.184-185): Công thức giảm tốc in FN−F(N−1) dù FN<F(N−1), không tự đổi dấu. Không có Application instance riêng; đoạn PLS_SET là mẫu tham số trong Function description. (tr.184–185).
- **PWM** (tr.185-186): Đơn vị S1/S2 không nhất quán: SM272 và SM84 cùng được mô tả là chọn đơn vị S1. (tr.185–186).
- **PID** (tr.187-190): Manual in 'on limit on the loop number' không rõ giới hạn vòng. Tr.188 mô tả alarm gọi upper/lower limit valid dù bit5 OFF. Công thức PID trong text bị vỡ bố cục; chưa xác nhận đầy đủ. PDF phục hồi cận dưới −32768 cho S3+18. (tr.187–190).
- **HACKLE** (tr.192-193): Function description ghi reset D1 về S1 khi đạt S2; ví dụ giữ S2 tới scan sau. (tr.192–193).
- **TRIANGLE** (tr.193-194): Ví dụ mô tả cạnh xuống khởi tạo D1=S1, mâu thuẫn Function description giữ D1; cycle (S3−1)*2 và ví dụ tăng 2 mỗi scan với S3=1000 chưa nhất quán. (tr.193–194).
- **ABSD** (tr.194-195): Manual dùng n=4 và n số dòng; bảng dòng cuối ghi S1+2n và S1+2n+1 cho D+n−1; không tự sửa. (tr.194–195).
- **DABSD** (tr.196): Operand description ghi C200–255 và C256–263; Note chỉ C200–255. Công thức vùng ghi lại [S1+1,S1]–[S1+(n×2)+3,S1+(n×2)+2] khác 4 word/record; bảng cuối +4n và +4n+2 cho D+n−1. (tr.196).

**Kiểm tra:** 34/34 bản ghi luồng A PASS schema/provenance; toàn nhóm PASS 264 bản ghi tại thời điểm chạy. MCP get_instruction query ATI, family VC trả `veichi_vc_ati`.

### Luồng B

### GĐ 5.5 – S29-B, gói 5 (35 bản ghi)

Nguồn: 8d9225e42bea, trang PDF vật lý 197–223. Mỗi mục con là một bản ghi.

| Mục | Phạm vi | Số | Trang PDF | Mnemonic |
|---|---|---:|---|---|
| 6.12 | Communication instructions | 4 | 197–203 | MODBUS, XMT, RCV, MODRW |
| 6.13 | Check instructions | 3 | 204–205 | CCITT, CRC16, LRC |
| 6.14 | Enhanced bit processing instructions | 7 | 206–208 | ZRST, ZSET, DECO, ENCO, BITS, DBITS, BON |
| 6.15 | Word contact instructions | 9 | 208–212 | BLD, BLDI, BAND, BANI, BOR, BORI, BOUT, BSET, BRST |
| 6.16 | Comparison contact instructions | 12 | 212–223 | LD, AND, OR, LDD, ANDD, ORD, LDR, ANDR, ORR, CMP, LCMP, RCMP |

- LD/AND/OR của mục 6.16 có tên veichi_vc_ld_cmp, veichi_vc_and_cmp, veichi_vc_or_cmp vì veichi_vc_ld/and/or đã là lệnh tiếp điểm cơ bản (Claude đổi tên khi gộp). Mỗi nhóm so sánh giữ sáu mnemonic (=, <, >, <>, >=, <=) trong cùng bản ghi, theo quy tắc một mục con một file.
- Bảng Influenced flag bit để trống; không xác định tác động cờ SM80/81/82. Applicable soft element có ô gộp; Indexing ô trống được ghi rõ, không suy diễn.
- MODRW chỉ có ví dụ LAD polling, không tự dựng IL. LRC dùng IL trong lớp text PDF. Các ví dụ IL giữ lỗi nội dung của manual, có thể chuẩn hóa khoảng trắng và ngắt dòng.
- Chưa biên dịch hoặc kiểm thử PLC thực.

#### Lỗi in và điểm chưa chắc chắn
- veichi_vc_rcv: Operand description: VC1S kênh 1, 2; Note: S1 0, 1, 2 (tr.200); chưa xác định kênh 0 áp dụng VC1S hay không.
- veichi_vc_modrw: tr.201: Operand description ghi D1 nhưng bảng IL ghi D; Note ghi “The number of elements cannot exceed 16” và “one byte stores 16 bits”, mâu thuẫn giới hạn bảng RTU và mô tả one word; giữ nguyên, chưa xác định giới hạn theo model. tr.202: mã 28 “Parameter S3 error, namely parameter error of the element address”, mã 29 “Parameter S4 error, namely parameter error of the function codes”, ngược với mô tả operand tr.201. tr.203: ví dụ T5=2.6 ms, T7=114. ms nhưng T3 dùng 6.2 và 11.4; kết quả T10=336. ms và công thức scan không nhất quán. Không dùng các kết quả này làm giới hạn.
- veichi_vc_ccitt: Note ghi vùng dữ liệu bắt đầu từ S2, mâu thuẫn Function description chỉ định S1 (tr.204).
- veichi_vc_crc16: Note ghi vùng dữ liệu bắt đầu từ S2, mâu thuẫn Function description chỉ định S1 (tr.205).
- veichi_vc_lrc: Note ghi vùng dữ liệu bắt đầu từ S2, mâu thuẫn Function description chỉ định S1 (tr.205). tr.205: IL trên PDF dùng LD M0, phần diễn giải ghi X0=ON.
- veichi_vc_zset: Tiêu đề manual ghi “Instruction for resetting bits in batch”, Function description ghi setting to 1 (tr.206).
- veichi_vc_enco: Trường hợp toàn bộ bit OFF không được mô tả (tr.207).
- veichi_vc_dbits: tr.208: phần diễn giải ví dụ ghi “BITS instruction” trong mục DBITS.
- veichi_vc_bon: Operand description ghi S, D nhưng IL/bảng ghi S1, D, S2; ví dụ dùng S2=5 dù bảng S2 chỉ D,V,R; diễn giải ghi “a constant D0” (tr.208). Manual không nêu miền giá trị S2.
- veichi_vc_bout: tr.211: Operand description ghi S1/S2 nhưng bảng và IL ghi D/S.
- veichi_vc_bset: tr.212: Operand description ghi D/S2 nhưng bảng và IL ghi D/S. tr.212: ví dụ ghi D0=33768 (2#1000001111101000) mặc dù bảng khai báo INT; giữ số nguyên văn.
- veichi_vc_brst: tr.212: Operand description ghi D/S2 nhưng bảng và IL ghi D/S.
- veichi_vc_ld_cmp: tr.213: IL ghi “LD> D0 D1” rồi “OUT 2” (thiếu Y); giữ nguyên.
- veichi_vc_and_cmp: tr.213: bảng operand lặp S1 hai lần, IL và Operand description dùng S1/S2.
- veichi_vc_or_cmp: tr.214: bảng operand lặp S1 hai lần, IL và Operand description dùng S1/S2. tr.215: IL thiếu OR>, lặp OR>=, tại X3 ghi OR>= D0 D2 trong khi mô tả D0 và D1.
- veichi_vc_ldd: tr.215: IL ví dụ dùng LD thay LDD, thiếu >, lặp >=; “OUTY0” viết liền.
- veichi_vc_andd: tr.216: IL ví dụ dùng LDD thay ANDD, thiếu > và lặp <>.
- veichi_vc_ord: tr.217: IL thiếu ORD>, lặp ORD>=.
- veichi_vc_ldr: tr.218: bảng ghi kiểu S2 “RAEL”; S1 REAL và mục floating-point, ghi nhận REAL với lỗi in.
- veichi_vc_andr: tr.219: IL thiếu ANDR>, dòng “ANDR<>   Y3” thiếu operand và OUT; giữ nguyên.
- veichi_vc_cmp: Manual không nêu trạng thái hai bit còn lại hoặc khi energy flow OFF (tr.222).
- veichi_vc_lcmp: Manual không nêu trạng thái hai bit còn lại hoặc khi energy flow OFF (tr.222).
- veichi_vc_rcmp: Manual không nêu trạng thái hai bit còn lại hoặc khi energy flow OFF (tr.223).

### Luồng C

### S29-C – Phạm vi 6.17–6.23

Nguồn: 8d9225e42bea, trang PDF vật lý 223–263. 42 bản ghi, trạng thái source_checked.

- 6.17 bulk_data_processing: 3 bản ghi, tr.223–225.
- 6.18 datasheet: 5 bản ghi, tr.225–229.
- 6.19 character_string: 8 bản ghi, tr.229–234.
- 6.20 extension_file_register: 5 bản ghi, tr.234–239.
- 6.21 positioning: 12 bản ghi, tr.240–256.
- 6.22 data_processing: 7 bản ghi, tr.257–262.
- 6.23 other: 2 bản ghi, tr.262–263.

**Giới hạn:** Chưa chạy PLC/biên dịch; bảng soft element gộp ô; Applicable model để trống ở 6.20, MOVELINK, GEARBOX. Một số hình LD, IL và công thức Fmin_acc không có trong text, không tái dựng. Cờ Zero/Carry/Borrow theo tr.69,344, riêng RND có mâu thuẫn.

**Mâu thuẫn và lỗi in:**
- BKSUB: Operand description S2 ghi "Constant for performing the addition operation", mâu thuẫn Function description phép trừ (tr.224).
- LIMIT: Nguồn ghi "when S1 <=S3<=S2, D=S2." nhưng ví dụ D1000=30; IL in "LIMITD0" và LD M1 đứng sau, giữ nguyên (tr.225–226).
- DBAND: Thứ tự IL trong văn bản nguồn là DBAND trước LD M1 (tr.226).
- SCL: Bảng IL ghi "SCL (S1) (S2) (S3) (D)" nhưng bảng operand và ví dụ chỉ có S1, S2, D; chưa xác nhận S3 (tr.227–228).
- SER: IL signature "SER (S1) (S2) (S3) (D)" khác thứ tự bảng operand; ví dụ có 5 operand "SER D0 D10 D100 D1000 8", chưa xác nhận cú pháp (tr.228–229).
- STRMIDR: Note ghi nguyên văn "n is greater than 2." mâu thuẫn trường hợp n=0 và n=-1; chưa xác nhận miền n (tr.232).
- STRMIDW: Note ghi nguyên văn "n is greater than 2." mâu thuẫn trường hợp n=0 và n=-1; chưa xác nhận miền n (tr.232–233).
- STRMIDW: Ví dụ STRMIDW ghi "after the D0 (D0=2) characters" nhưng bảng kết quả bắt đầu thay ở vị trí 2 (tr.232–233).
- STRMOV: Note gọi operand literal là "S1" nhưng signature và bảng operand ghi S (tr.234).
- SAVER: Function description ghi "if 20148 is not divisible by S2" mâu thuẫn 2048 word (tr.235–236).
- LOGR: Bảng nguồn đặt đầu management area "S3+1926×S4-1", chồng với word cuối data write area nếu tính đủ 1926×S4; chưa xác nhận ranh giới (tr.237–238).
- ZRN: Nguồn ghi hai lần "elements specified by the SM281 clearing signal are invalid" cho cả Y10 và Y(N) do SD175 chỉ định; chưa xác nhận điều kiện chọn cổng (tr.240).
- DRVI: Bảng current position Y7 chỉ có SD302 (MSB), thiếu LSB; không tự bổ sung (tr.242).
- DRVI: Công thức Fmin_acc không đọc được trong text (tr.242).
- DRVA: Function description ghi "as a relative position" mâu thuẫn Operand description "Target position (absolutelyspecified)"; hướng theo dấu S1 cũng cần xác nhận (tr.243).
- DRVA: Bảng current position Y7 chỉ có SD302 (MSB), thiếu LSB; không tự bổ sung (tr.243).
- DRVA: Công thức Fmin_acc không đọc được trong text (tr.243).
- DSZR: Operand description ghi "When an input soft element is designated, the position offset of the zero point increases" khác cách diễn đạt ZRN; giữ nguyên ý nguồn (tr.244–245).
- DSZR: Công thức Fmin_acc bị mất (tr.244–245).
- DVIT: Bảng operand in S1 hai lần, signature và Operand description dùng S1, S2 (tr.245–246).
- DVIT: Bảng chọn interrupt có chuỗi "8×1" chưa rõ (tr.245–246).
- DVIT: Công thức Fmin_acc bị mất (tr.245–246).
- STOPDV: Công thức Fmin_acc bị mất (tr.246–247).
- LIN: Nguồn ghi nguyên văn "The range of acceleration and deceleration time is 55000ms." không rõ dấu phân cách miền; chưa xác nhận (tr.247–249).
- CW: Nguồn ghi nguyên văn "The range of acceleration and deceleration time is 55000ms." không rõ dấu phân cách miền; chưa xác nhận (tr.250–251).
- CCW: Nguồn ghi nguyên văn "The range of acceleration and deceleration time is 55000ms." không rõ dấu phân cách miền; chưa xác nhận (tr.251–253).
- GEARBOX: Operand description ghi "1/10000–10000" nhưng Function description mô tả "When the electronic gear ratio is less than 0"; chưa xác nhận miền âm (tr.256).
- WTOB: Bảng Applicable soft element ghi Constant ở D, không ghi Constant ở S2, nhưng Operand description D là địa chỉ kết quả và ví dụ dùng S2 Constant; chưa xác nhận bảng (tr.257–258).
- WTOB: Note ví dụ n=5 ghi "the data of the low bytes of S - S+2 are stored in D - D+4." mâu thuẫn quy tắc high byte cuối (tr.257–258).
- BTOW: Bảng Applicable soft element ghi Constant ở D, không ghi Constant ở S2, nhưng Operand description D là địa chỉ kết quả và ví dụ dùng S2 Constant; chưa xác nhận bảng (tr.258–259).
- UNI: Bảng Applicable soft element ghi Constant ở D, không ghi Constant ở S2, nhưng Operand description D là địa chỉ kết quả và ví dụ dùng S2 Constant; chưa xác nhận bảng (tr.259–260).
- UNI: Function description ghi "Storing S2 16-bit data starting from S1 in S2 soft elements starting from D." mâu thuẫn ví dụ (tr.259–260).
- DIS: Bảng Applicable soft element ghi Constant ở D, không ghi Constant ở S2, nhưng Operand description D là địa chỉ kết quả và ví dụ dùng S2 Constant; chưa xác nhận bảng (tr.260–261).
- DIS: Function description ghi "Storing S2 16-bit data starting from S1 in S2 soft elements starting from D." mâu thuẫn ví dụ (tr.260–261).
- ANR: Nguồn ghi "when the energy flow is valid again", không xác nhận chính xác rising edge hay scan (tr.262).
- RND: Nguồn ghi "the zero flag bit (SM270) is set." mâu thuẫn Zero SM80 ở bảng chung; chưa xác nhận cờ (tr.262).
- DUTY: Ví dụ ghi "D430" nhưng bảng ghép SM430 với SD430; chưa xác nhận (tr.263).
