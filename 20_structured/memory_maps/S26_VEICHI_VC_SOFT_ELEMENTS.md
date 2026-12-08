# S26 · Veichi VC soft elements

Nguồn Veichi là *VEICHI VC Series Micro-PLC Programming Manual*, doc_id `8d9225e42bea`. Số trang là trang PDF theo mốc trong bản trích. VC2, VC3 và VC5 mang nhãn “Pianning” trong Figure 3-1. Ô “trống” dưới đây là ô trống trong bản trích.

## Bảng tài nguyên theo model

| Prefix | VC1S | VC1 | VC2 — Planning theo manual | VC3 — Planning theo manual | VC5 — Planning theo manual | Nguồn |
|---|---|---|---|---|---|---|
| X / Y | 36 inputs, 24 outputs (X0–X47, Y0–Y27) | 128 inputs, 128 outputs (X0–X177, Y0–Y177) | 256 inputs, 256 outputs (X0–X377, Y0–Y377) | 512 inputs, 512 outputs (X0–X777, Y0–Y777) | 512 inputs, 512 outputs (X0–X777, Y0–Y777) | `8d9225e42bea` tr.48–50 |
| M | 2048 (M0–M2047) | 2048 (M0–M2047) | 2048 (M0–M2047) | 10240 (M0–M10239) | trống | `8d9225e42bea` tr.25, 49–51 |
| LM | 64 (LM0–LM63) | LM0–LM63, xác nhận ở tr.25 | trống | trống | trống | `8d9225e42bea` tr.25, 49, 54 |
| SM | 512 (SM0–SM511) | 512 (SM0–SM511) | 1024 (SM0–SM1023) | trống | trống | `8d9225e42bea` tr.49, 53 |
| S | 1024 (S0–S1023) | 1024 (S0–S1023) | trống | 4096 (S0–S4095) | trống | `8d9225e42bea` tr.49, 51 |
| T | 256 (T0–T255) | 256 (T0–T255) | 256 (T0–T255) | 512 (T0–T511) | 512 (T0–T511) | `8d9225e42bea` tr.49, 51–52 |
| C | 256 (C0–C255) | 264 (C0–C263) | 256 (C0–C255) | 307 (C0–C307) | trống | `8d9225e42bea` tr.25, 49, 52, 58 |
| D | 8000 (D0–D7999) | 8000 (D0–D7999) | trống | 8000 (D0–D7999) | trống | `8d9225e42bea` tr.49, 52–53 |
| R | / | trống, bảng riêng tr.25 cũng không liệt kê R | trống | 32768 (R0–R32767) | trống | `8d9225e42bea` tr.25, 49, 52–53 |
| V | 64 (V0–V63) | V0–V63, xác nhận ở tr.25 | trống | trống | trống | `8d9225e42bea` tr.25, 49, 54, 57 |
| Z | 16 (Z0–Z15) | Z0–Z15, xác nhận ở tr.25 | trống | trống | trống | `8d9225e42bea` tr.25, 49, 54–56 |
| SD | 512 (SD0–SD511) | 512 (SD0–SD511) | 1024 (SD0–SD1023) | 1024 (SD0–SD1024) | trống | `8d9225e42bea` tr.49, 53–54 |

## Nhóm chức năng và Saving Range

| Dải | Model | Chức năng | Power-down retention | Nguồn |
|---|---|---|---|---|
| T0–T209 | VC1S, VC1 | 100 ms | Không giữ qua mất điện | `8d9225e42bea` tr.31, 49, 51–52 |
| T210–T251 | VC1S, VC1 | 10 ms | Không giữ qua mất điện | `8d9225e42bea` tr.31, 49, 51–52 |
| T252–T255 | VC1S, VC1 | 1 ms, interrupt trigger | Không giữ qua mất điện | `8d9225e42bea` tr.31, 49, 51–52 |
| C0–C199 | VC1S, VC1 | Increment/cyclic counter 16 bit | Cấu hình được | `8d9225e42bea` tr.28–31, 49, 52, 58 |
| C200–C235 | VC1S, VC1 | Increment and decrement counter 32 bit | Cấu hình được | `8d9225e42bea` tr.28–31, 49, 52, 58 |
| C236–C255 | VC1S | High-speed counter 32 bit, theo biên tổng VC1S | Cấu hình được | `8d9225e42bea` tr.28–31, 49, 52 |
| C236–C263 | VC1 | High-speed counter 32 bit, theo biên tổng chương 3 | Cấu hình được | `8d9225e42bea` tr.28–31, 49, 52, 58 |
| S0–S19 / S20–S1023 | VC1S, VC1 | Initial / general step flag | Cấu hình được | `8d9225e42bea` tr.28–31, 49, 51 |
| M0–M2047 / D0–D7999 | VC1S, VC1 | Auxiliary relay / data register | Cấu hình được | `8d9225e42bea` tr.28–31, 49–53 |

- T và C có cả coil/counter bit và current value. Timer 10 ms/100 ms liên quan đến scan cycle. TONR giữ timing coil và timing value khi energy flow OFF. Manual mô tả tích lũy theo lệnh, chưa nêu dải T dành riêng cho TONR. Bảng lưu T qua mất điện chỉ áp dụng VC2/3/5. `8d9225e42bea` tr.31, 51–52, 86–87.
- Saving Range trong System Block cho phép một nhóm cấu hình trên VC1S/VC1. Dữ liệu trong dải được lưu vào EEPROM khi mất điện. Văn bản nêu có thiết lập mặc định nhưng chưa cho biên mặc định cụ thể. Trạng thái giữ của X/Y, LM, SM, V, Z và SD đặt `unknown` vì chưa có quy tắc power-down retention cho các vùng này trong chương 3. R được mô tả là không lưu khi mất điện. `8d9225e42bea` tr.28–31, 50–54.
- Note 1 quy định X/Y dùng bát phân. Dung lượng địa chỉ trong bảng phụ thuộc cấu hình khi triển khai phần cứng. Note 4 yêu cầu tránh phần tử nội bộ dành riêng. Appendix C ghi M1400–M1911 và D7700–D7763 dành cho N:N, D7500–D7755 dành cho N:N enhanced mode. Note 5 quy định LM/V là local trong thân chương trình, xóa hoặc lấy lại giá trị qua interface parameter transfer khi gọi/trả về. `8d9225e42bea` tr.49–50, 54, 373.
- `KnX`, `KnY`, `KnM`, `KnS`, `KnLM`, `KnSM` ghép n×4 bit từ địa chỉ gốc. `K1X0` ghép X0–X3. INT dùng n=1–4, DINT dùng n=5–8. `D0Z0` với Z0=3 trỏ D3. Z chứa offset có dấu. SM và SD không hỗ trợ Z addressing. Kiểm tra cả quyền Indexing của operand trong bản ghi lệnh S25. `8d9225e42bea` tr.54–58.
- Với hằng số, bảng 3-4 ghi decimal có dấu, hex `16#`, octal `8#`, binary `2#` và REAL dạng khoa học như `-3.1415E-16`. K xuất hiện trong cú pháp ghép bit `Kn`. Bảng hằng số chưa xác nhận bộ tiền tố K/H/E theo cách gọi Mitsubishi. Hai word D/R liên tiếp ghép 32 bit với word cao ở địa chỉ đầu theo tr.53. `8d9225e42bea` tr.53, 55, 57–58.

## SM và SD thường tra

Cột R/W áp dụng cho từng địa chỉ. Các ví dụ dưới đây giữ số hiệu và quyền từ Appendix A/B. Ô model trống trong bản trích vẫn cần đối chiếu khi dùng một địa chỉ đặc biệt trên PLC đích. Với phần chưa tách quyền theo địa chỉ, `read_write` trong JSON biểu thị vùng có quyền hỗn hợp. Appendix A/B ghi mặc định phần tử reserved là R/W với SM và R với SD.

| Địa chỉ | Quyền | Ý nghĩa | Nguồn |
|---|---|---|---|
| SM0 / SM1 / SM2 / SM3 | R | RUN / xung scan đầu sau STOP → RUN / xung power-on / system error | `8d9225e42bea` tr.53, 341 |
| SM10 / SM11 / SM12 | R | Clock chu kỳ 10 ms / 100 ms / 1 s. Đảo mỗi nửa chu kỳ. | `8d9225e42bea` tr.53, 341 |
| SM15 | R | Đảo mỗi scan | `8d9225e42bea` tr.341 |
| SM20–SM22 | R | Cờ lỗi thực thi, chỉ số phần tử, tham số | `8d9225e42bea` tr.342 |
| SM25 | R/W | Cho phép ngắt cạnh lên X0 | `8d9225e42bea` tr.342 |
| SD03 / SD20 | R | Mã lỗi hệ thống / mã lỗi thực thi mới nhất | `8d9225e42bea` tr.357 |
| SD30–SD32 | R | Scan time hiện tại, nhỏ nhất, lớn nhất, đơn vị 0,1 ms | `8d9225e42bea` tr.358 |
| SD35–SD39 | R/W | Input filtering constant, manual ghi cấu hình qua System Block | `8d9225e42bea` tr.358 |

## Chênh lệch và ô trống trong nguồn

- VC1S X in “36 inputs (X0–X47)”. Biên bát phân bao hàm 40 địa chỉ. Y in “24 outputs (Y0–Y27)”, tương ứng 24 địa chỉ. JSON dùng X47 và Y27, lần lượt lưu giá trị số 39 và 23. `8d9225e42bea` tr.48–50.
- VC1 counter in “264 (C0–C263)” trong Figure 3-1 và “256 (C0–C255)” trong bảng riêng VC1. JSON dùng biên C263 của chương 3, đồng nhất với nhóm high-speed tổng ở tr.52 và kiểu DINT ở tr.58. VC1S dừng ở C255 theo ô model. `8d9225e42bea` tr.25, 49, 52, 58.
- VC3 Planning in “307 (C0–C307)” và “1024 (SD0–SD1024)”. Các biên bao hàm lần lượt 308 và 1025 địa chỉ. Tr.49 nêu ba nhóm time base đến T255, trong khi ô VC3/VC5 Planning đến T511. Phần T256–T511 chưa có time base trong bảng phân loại chương 3. `8d9225e42bea` tr.49, 51.
- Figure 3-1 ghi M là Decimal, còn mục 3.1.4 ghi Octal. JSON dùng Decimal theo bảng tài nguyên. Bảng ghi Z0–Z15, trong khi ví dụ dùng Z20. JSON giữ Z15 theo bảng model. Phần V ghi Boolean ở Data type và word ở Available forms. JSON dùng word theo bảng operand INT/DINT. `8d9225e42bea` tr.25, 49–50, 54, 56–57.
- Tr.50 ghi digital filtering X0–X17, còn bảng VC1 và mục 2.1.8 nêu X0–X7 trên main module. Tr.52 ghi preset timer “-32768 to -32767”, trong khi ví dụ TONR dùng 5. Map chỉ lưu biên địa chỉ và time base, không gán biên filter hoặc preset từ các câu này. `8d9225e42bea` tr.26, 29, 50, 52, 87.
- LM/V/Z ở VC1 có số liệu riêng tr.25. R của VC1S in “/”, R của VC1 để trống ở tr.49 và vắng trong bảng tr.25. Chưa có region R. Trạng thái xác minh là `source_checked`, chưa thử trên Auto Studio hoặc PLC. `8d9225e42bea` tr.25, 49.

## Đối chiếu với các map hiện có

| Chức năng | Veichi VC1S / VC1 | Mitsubishi FX3U | Siemens S7-200 SMART | Siemens S7-1200 |
|---|---|---|---|---|
| Input | X bát phân, X0–X47 / X0–X177. `8d9225e42bea` tr.48–50 | X0–X367 bát phân. `42ccf0ec3a21` tr.90–93 | I0.0–I31.7 process image cơ sở, PROFINET theo model. `e01b21f7169d` tr.67–68, 904–908 | I0.0–I1023.7, có immediate input `:P`. `2858fe1bb0a9` tr.25–27, 62–64, 87–91 |
| Output | Y bát phân, Y0–Y27 / Y0–Y177. `8d9225e42bea` tr.48–50 | Y0–Y367 bát phân. `42ccf0ec3a21` tr.90–93 | Q0.0–Q31.7 process image cơ sở, PROFINET theo model. `e01b21f7169d` tr.67–68, 904–908 | Q0.0–Q1023.7, có immediate output `:P`. `2858fe1bb0a9` tr.25–27, 62–64, 87–91 |
| Relay nội | M và LM cục bộ. `8d9225e42bea` tr.49–51, 54 | M0–M7679. `42ccf0ec3a21` tr.90–93, 95–105 | M0.0–M31.7 flag memory. `e01b21f7169d` tr.69, 905 | M bit memory, dung lượng theo CPU. `2858fe1bb0a9` tr.25–26, 87–91 |
| Relay trạng thái | S0–S1023, step flag cho SFC. `8d9225e42bea` tr.49, 51 | S0–S4095, state relay. `42ccf0ec3a21` tr.90–93, 95–105 | S0.0–S31.7, sequence control relay cho SCR. `e01b21f7169d` tr.74, 905 | S22 không có vùng S riêng. `2858fe1bb0a9` tr.87–91 |
| Timer | T, 100/10/1 ms theo nhóm. TONR tích lũy theo lệnh. `8d9225e42bea` tr.49, 51–52, 86–87 | T theo nhóm 100/10/1 ms, có dải tích lũy. `42ccf0ec3a21` tr.90–93, 100–105 | T có time base theo số hiệu và theo nhóm TONR hoặc TON/TOF. `e01b21f7169d` tr.69, 358–360, 905 | IEC_Timer instance, 16 byte. `2858fe1bb0a9` tr.28, 87, 90–91, 95 |
| Counter | C 16/32 bit, C236 trở đi thuộc high-speed. `8d9225e42bea` tr.49, 52, 58 | C nội 16/32 bit, C235–C255 high-speed. `42ccf0ec3a21` tr.90–93, 100–105, 119–121 | C0–C255, current value INT 16 bit. HC đọc giá trị high-speed. `e01b21f7169d` tr.70, 248, 905 | IEC_Counter instance. HSC đọc qua DWord trong I. `2858fe1bb0a9` tr.28, 87, 90–91, 95, 528 |
| Thanh ghi dữ liệu | D word, V local word. `8d9225e42bea` tr.49, 52–54, 57 | D word, R mở rộng. `42ccf0ec3a21` tr.90–93, 133–134, 141 | V là variable memory theo model. `e01b21f7169d` tr.69, 905 | Global DB hoặc MW. `2858fe1bb0a9` tr.82, 87–91, 94–95 |
| Thanh ghi chỉ số | Z0–Z15, offset có dấu. `8d9225e42bea` tr.49, 54–56 | V0–V7, Z0–Z7. `42ccf0ec3a21` tr.90–93, 151 | Truy cập gián tiếp dùng con trỏ trong V, L hoặc AC1–AC3. `e01b21f7169d` tr.76–77 | S22 mô tả byte offset DB và symbolic access, chưa lập vùng thanh ghi chỉ số. `2858fe1bb0a9` tr.82, 88, 90–91 |
| SM / SD | SM0–SM511 và SD0–SD511, quyền theo địa chỉ. `8d9225e42bea` tr.49, 53–54, 341–342, 357–358 | Special relay M8000–M8511 và special register D8000–D8511. `42ccf0ec3a21` tr.90–93, 827 | Special memory SM, quyền theo nhóm byte. `e01b21f7169d` tr.865–868, 905 | System/clock memory cấp trong M. `2858fe1bb0a9` tr.83–84 |
| Vùng giữ | Saving Range cho M/S/C/D, EEPROM. `8d9225e42bea` tr.28–31, 51–53 | Latch mặc định, có thể đổi và cố định theo device. `42ccf0ec3a21` tr.44–46, 90–93 | Retentive Ranges cho V/M và current value của TONR/C. `e01b21f7169d` tr.137–138, 360 | Retain cho dải M từ MB0 và DB/instance DB theo cấu hình. `2858fe1bb0a9` tr.26, 62–64, 82 |
