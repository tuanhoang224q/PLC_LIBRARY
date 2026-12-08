# S23 · Vùng nhớ S7-200 SMART và khác biệt S7-1500

## S7-200 SMART theo model

Nguồn là SIMATIC S7-200 SMART System Manual V2.5, doc_id `e01b21f7169d`. Các số trang là trang PDF. “Tất cả model trong E.5” gồm CR20s, CR30s, CR40s, CR40, CR60s, CR60, SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60. `e01b21f7169d` tr.904–905.

| Dải | CPU | Cách dùng | Nguồn |
| --- | --- | --- | --- |
| `I0.0–I31.7` | Tất cả model trong E.5 | CPU lấy mẫu input vật lý đầu scan. | `e01b21f7169d` tr.68, 76, 757, 767, 778, 789, 905 |
| `I128.0–I1151.7` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Process image cho các PROFINET IO Device. | `e01b21f7169d` tr.758, 768–769, 779–780, 791, 906–907 |
| `I1152.0–I1279.7` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Process image dành cho I-Device. | `e01b21f7169d` tr.758, 769, 780, 791, 907 |
| `Q0.0–Q31.7` | Tất cả model trong E.5 | CPU chép process image ra output vật lý cuối scan. | `e01b21f7169d` tr.68, 76, 757, 767, 778, 789, 905 |
| `Q128.0–Q1151.7` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Process image cho các PROFINET IO Device. | `e01b21f7169d` tr.758, 768–769, 779–780, 791, 906–907 |
| `Q1152.0–Q1279.7` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Process image dành cho I-Device. | `e01b21f7169d` tr.758, 769, 780, 791, 907 |
| `AIW0–AIW110` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Word tại byte chẵn. Chỉ đọc. | `e01b21f7169d` tr.73–76, 757, 767, 778, 789, 905 |
| `AQW0–AQW110` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Word tại byte chẵn. Chỉ ghi. | `e01b21f7169d` tr.73–76, 757, 767, 778, 789, 905 |
| `VB0–VB8191` | CR20s, CR30s, CR40s, CR40, CR60s, CR60, SR20, ST20 | Dữ liệu toàn cục và kết quả trung gian. | `e01b21f7169d` tr.69, 137–138, 757, 767, 778, 789, 904–905 |
| `VB0–VB12287` | SR30, ST30 | Dữ liệu toàn cục và kết quả trung gian. | `e01b21f7169d` tr.69, 137–138, 767, 904–905 |
| `VB0–VB16383` | SR40, ST40 | Dữ liệu toàn cục và kết quả trung gian. | `e01b21f7169d` tr.69, 137–138, 778, 904–905 |
| `VB0–VB20479` | SR60, ST60 | Dữ liệu toàn cục và kết quả trung gian. | `e01b21f7169d` tr.69, 137–138, 789, 904–905 |
| `M0.0–M31.7` | Tất cả model trong E.5 | Relay nội và dữ liệu điều khiển. | `e01b21f7169d` tr.69, 137–138, 905 |
| `LB0–LB63` | Tất cả model trong E.5 | Bộ nhớ cục bộ của POU đang chạy. | `e01b21f7169d` tr.72–73, 905–906 |
| `S0.0–S31.7` | Tất cả model trong E.5 | Bit trạng thái điều khiển SCR. | `e01b21f7169d` tr.74, 905 |
| `SMB0–SMB29` | Tất cả model trong E.5 | System status và trạng thái I/O, chỉ đọc. | `e01b21f7169d` tr.72, 865, 867–868, 905 |
| `SMB30–SMB194` | Tất cả model trong E.5 | Cấu hình và điều khiển hệ thống, đọc/ghi. | `e01b21f7169d` tr.72, 866–867, 905 |
| `SMB480–SMB515` | Tất cả model trong E.5 | Data log status, chỉ đọc. | `e01b21f7169d` tr.72, 865, 887, 905 |
| `SMB566–SMB749` | Tất cả model trong E.5 | High-speed output và motion control, đọc/ghi. | `e01b21f7169d` tr.72, 866–867, 905 |
| `SMB1000–SMB1699` | Tất cả model trong E.5 | Nhận dạng phần cứng/firmware và dữ liệu module, chỉ đọc. | `e01b21f7169d` tr.72, 865–866, 905 |
| `SMB1800–SMB1999` | Tất cả model trong E.5 | PROFINET device status, chỉ đọc. | `e01b21f7169d` tr.72, 865–866, 893, 905–906 |
| `T0` | Tất cả model trong E.5 | TONR, độ phân giải 1 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T64` | Tất cả model trong E.5 | TONR, độ phân giải 1 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T1–T4` | Tất cả model trong E.5 | TONR, độ phân giải 10 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T65–T68` | Tất cả model trong E.5 | TONR, độ phân giải 10 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T5–T31` | Tất cả model trong E.5 | TONR, độ phân giải 100 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T69–T95` | Tất cả model trong E.5 | TONR, độ phân giải 100 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T32` | Tất cả model trong E.5 | TON/TOF, độ phân giải 1 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T96` | Tất cả model trong E.5 | TON/TOF, độ phân giải 1 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T33–T36` | Tất cả model trong E.5 | TON/TOF, độ phân giải 10 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T97–T100` | Tất cả model trong E.5 | TON/TOF, độ phân giải 10 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T37–T63` | Tất cả model trong E.5 | TON/TOF, độ phân giải 100 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `T101–T255` | Tất cả model trong E.5 | TON/TOF, độ phân giải 100 ms. Có timer bit và current value INT 16 bit. | `e01b21f7169d` tr.69, 137, 358–360, 905 |
| `C0–C255` | Tất cả model trong E.5 | Counter bit và current value INT 16 bit. | `e01b21f7169d` tr.70, 137–138, 905 |
| `HC0–HC3` | CR20s, CR30s, CR40s, CR40, CR60s, CR60 | Current value 32 bit có dấu, chỉ đọc. | `e01b21f7169d` tr.20–21, 70, 248, 905 |
| `HC0–HC5` | SR20, ST20, SR30, ST30, SR40, ST40, SR60, ST60 | Current value 32 bit có dấu, chỉ đọc. | `e01b21f7169d` tr.20–21, 70, 248, 905 |
| `AC0–AC3` | Tất cả model trong E.5 | Accumulator 32 bit đọc/ghi. | `e01b21f7169d` tr.71, 905 |

### Cách đọc địa chỉ

| Ví dụ | Cách dùng | Nguồn |
| --- | --- | --- |
| `V10.3`, `SM0.1`, `S0.1`, `L0.0` | Dạng `vùng.byte.bit` viết liền tên vùng và byte. Chỉ số bit là 0–7. | `e01b21f7169d` tr.67, 69, 72–74 |
| `VB100`, `VW100`, `VD100` | B/W/D chọn 8/16/32 bit, số sau ký hiệu là byte đầu. `%VW100` cũng được công cụ tra cứu chấp nhận. | `e01b21f7169d` tr.67–69 |
| `AIW16`, `AQW0` | Chỉ dùng W tại byte chẵn. `AIW16` là đầu dải của expansion module 0 trong ví dụ cấu hình. `AQW0` minh họa cú pháp. | `e01b21f7169d` tr.73–76 |
| `T37`, `C10` | Số hiệu phần tử. Operand bit lấy timer/counter bit, operand word truy cập current value. `T37` có time base 100 ms cho TON/TOF. | `e01b21f7169d` tr.69–70, 358 |
| `HC0`, `AC0` | HC chỉ đọc current value dưới dạng double word. AC cho phép truy cập byte thấp, word thấp hoặc double word tùy lệnh. | `e01b21f7169d` tr.70–71, 905 |
| `MOVD &VB100, AC1` rồi `MOVW *AC1, AC0` | Ví dụ áp dụng cú pháp manual. `&` lấy địa chỉ, `*` truy cập dữ liệu qua con trỏ. Con trỏ dùng V, L hoặc AC1–AC3. Vùng đích gồm I, Q, V, M, S, AI, AQ, SM và current value của T/C. Truy cập gián tiếp loại trừ bit riêng lẻ, HC, L và AC. | `e01b21f7169d` tr.76–77 |

### Retentive Ranges và SM

| Nội dung | Hành vi | Nguồn |
| --- | --- | --- |
| Retentive Ranges | Cấu hình V, M, T (chỉ TONR) và C trong System Block. Mặc định chưa có dải giữ lại. T/C chỉ giữ current value, timer bit và counter bit bị xóa khi cấp nguồn. Bản trích không nêu số dải tối đa. | `e01b21f7169d` tr.137–138, 360 |
| Ngân sách | CR tối đa 2 Kbytes, SR/ST tối đa 10 Kbytes. Tr.137 chỉ liệt kê CR hậu tố s. Thông số CPU xác nhận CR40 và CR60 cùng mức 2 Kbytes. | `e01b21f7169d` tr.20–21, 137, 778, 789 |
| Dải cấu hình | MB0–MB31, C0–C255, TONR T0–T31 và T64–T95. V theo model. Với SR30/ST30, bảng Retentive Ranges ghi VB12281, còn E.5 ghi VB12287 cho toàn vùng V. Cần xác nhận biên giữ lại trên phần mềm đích. | `e01b21f7169d` tr.138, 905 |
| Power cycle | CPU lưu dải giữ lại vào permanent memory khi mất nguồn. Khi cấp nguồn, CPU xóa V/M/C/T, nạp giá trị ban đầu vào V rồi khôi phục dải đã lưu. | `e01b21f7169d` tr.138 |
| `SM0.0` | `Always_On` luôn TRUE. | `e01b21f7169d` tr.867 |
| `SM0.1` | `First_Scan_On` TRUE trong scan đầu, dùng để gọi đoạn khởi tạo. | `e01b21f7169d` tr.867 |
| `SM0.5` | `Clock_1s` FALSE 0,5 s rồi TRUE 0,5 s. | `e01b21f7169d` tr.868 |
| `SMB30` | Đọc/ghi để cấu hình RS485 Port 0. | `e01b21f7169d` tr.866 |
| `SMB480` | Thuộc dải Data log status chỉ đọc. CPU từ chối tải chương trình ghi vào vùng SM chỉ đọc. | `e01b21f7169d` tr.865, 887 |

E.5 tr.905 ghi “--” cho AI/AQ trên CR. Tr.757, 767, 778 và 789 xác nhận Analog image không khả dụng cho CR và có 56 word mỗi chiều trên SR/ST. Dải tra cứu của SR/ST là địa chỉ Analog image. Điểm thực tế theo signal board hoặc expansion module được lắp. `e01b21f7169d` tr.76, 757, 767, 778, 789, 905.

Ô M của SR30/ST30 trong E.5 ghi “M0”, các ô khác có chỗ để trống. Biên MB0–MB31 có trong bảng Retentive Ranges. Dòng HC để trống các ô SR/ST từ nhóm 30, nhưng bảng tính năng và mục HSC xác nhận sáu HSC trên cả tám model SR/ST. Bảng tính năng xác nhận bốn HSC trên CR40 và CR60, hai model bị lược khỏi chú thích tr.248. Các ô timer lặp hoặc để trống được đối chiếu với bảng Timer resolution. `e01b21f7169d` tr.20–21, 69, 138, 248, 358, 905.

E.5 ghi tổng SM0.0–SM2047.7. Phụ lục D xác nhận thêm SMB1800–SMB1999 chỉ đọc cho PROFINET device status. Map chỉ lập các vùng có quyền đọc/ghi hoặc chỉ đọc đã được D.1 xác định. Tra cứu B/W/D yêu cầu toàn bộ operand nằm trong một region. Kết quả đã đối chiếu văn bản nguồn, chưa thử trong STEP 7-Micro/WIN SMART hoặc trên PLC. `e01b21f7169d` tr.865–867, 893, 905–906.

## S7-1500 theo Programming Guideline

Thư viện chưa có S7-1500 System Manual. Programming Guideline cung cấp các đặc điểm thiết kế dưới đây. Dải I/Q/M theo model vẫn chưa có nguồn trong thư viện.

- Cả hai dòng sắp xếp tag của optimized block theo kiểu dữ liệu và dùng địa chỉ symbolic. S7-1200 đặt tag lớn trước và hình minh họa cho thấy nhiều bit được gói trong một byte. S7-1500 dành một byte cho mỗi BOOL để tránh mask, tách structure và dữ liệu retain thành các vùng có thể sao chép theo khối, đồng thời bố trí tag để truy cập bằng một lệnh máy. `fed04eaddbee` tr.13–15.
- Ví dụ S7-1500 cho thấy standard block lưu kiểu nhiều byte theo Big Endian. Bộ xử lý truy cập 32 bit theo Little Endian, nên optimized block lưu Little Endian để tránh đảo byte khi đọc REAL. Standard block có offset, còn optimized DB dùng symbolic, hỗ trợ indexed/slice access và có reserve để tải thay đổi mà giữ current value. `fed04eaddbee` tr.14–18.
- Khi gán giữa hai tag cùng kiểu nhưng khác chế độ lưu trữ, hệ thống chuyển đổi biểu diễn, làm tăng thời gian xử lý structure. Khi truyền structure qua InOut giữa hai chế độ block access khác nhau, dữ liệu có thể được sao chép vào và chép trả, ghi đè thay đổi bất đồng bộ của HMI hoặc interrupt OB. `fed04eaddbee` tr.18–19.
- Dùng global DB tối ưu cho dữ liệu toàn cục để tránh phụ thuộc kích thước M, kể cả system/clock flags. Trao đổi qua In/Out/InOut và dùng instance DB cho trạng thái cục bộ của FB. Guideline khuyến nghị IEC timer/counter dạng multi-instance. `fed04eaddbee` tr.61–62, 99.
- Dùng static tag khi cần giá trị ở chu kỳ sau và temporary tag cho dữ liệu trung gian của chu kỳ hiện tại. Theo thứ tự truy cập giảm dần, guideline xếp TEMP, tham số FC/FB và static non-retain trong optimized block trước optimized global DB và retentive FB tag, tiếp đến standard block, chỉ số tính lúc chạy, truy cập cần kiểm tra lúc chạy và sao chép structure giữa hai chế độ block. `fed04eaddbee` tr.62–63.
- Với vùng phụ thuộc phần cứng, bảng 3-7 nêu S7-1200 cấu hình retain cho M, S7-1500 cho M, timer và counter. Optimized DB đặt Retain từng tag, standard DB đặt cho toàn block. Instance IEC timer/counter cũng cấu hình retain được. CPU lưu dữ liệu retentive vào non-volatile memory khi mất nguồn. Guideline khuyến nghị đặt Retain/Non-retain trong FB và nêu MRES có thể xóa giá trị retentive. `fed04eaddbee` tr.17–18, 64–66.
- Dung lượng retentive dùng được cho bit memory, timer, counter, DB và technology object theo guideline: CPU 1511-1 PN và 1513-1 PN 88 kByte; CPU 1515-2 PN và 1516-3 PN/DP 472 kByte; CPU 1518-4 PN/DP 768 kByte. Cùng bảng này ghi 10 kByte cho mọi CPU S7-1200. Con số đó ứng với project V4.x, còn System Manual V4.6 nêu 14336 byte cho project và firmware từ V4.5 (S22, `2858fe1bb0a9` tr.82). `fed04eaddbee` tr.64.

## Đối chiếu vùng nhớ

Cột S7-1200 lấy từ bản đồ và báo cáo S22. Cột FX3U lấy từ bản đồ FX3U hiện có. Các dòng đối chiếu chức năng để hỗ trợ đọc chương trình giữa các dòng PLC.

| S7-200 SMART | S7-1200 | FX3U | IEC/khái niệm |
| --- | --- | --- | --- |
| `I`, process image input. `e01b21f7169d` tr.68, 905 | `I`, `I_:P`. `2858fe1bb0a9` tr.26, 87–91 | `X`, hậu tố bát phân. `42ccf0ec3a21` tr.90–93 | Input số |
| `Q`, process image output. `e01b21f7169d` tr.68, 905 | `Q`, `Q_:P`. `2858fe1bb0a9` tr.26, 87–91 | `Y`, hậu tố bát phân. `42ccf0ec3a21` tr.90–93 | Output số |
| `AIW`/`AQW`. `e01b21f7169d` tr.73–74, 905 | Analog trong vùng I/Q theo cấu hình, mỗi điểm 2 byte. `2858fe1bb0a9` tr.26–27, 91 | Map FX3U chưa có vùng analog riêng. `42ccf0ec3a21` tr.90–93 | Analog I/O |
| `M`, flag memory. `e01b21f7169d` tr.69, 905 | `M`, bit memory. `2858fe1bb0a9` tr.26, 87–90 | `M`, auxiliary relay. `42ccf0ec3a21` tr.90–93, 95–99 | Relay nội, BOOL |
| `V`, variable memory. `e01b21f7169d` tr.69, 905 | Global DB hoặc `MW`. `2858fe1bb0a9` tr.82, 87–91 | `D`, data register. `42ccf0ec3a21` tr.90–93, 133–134 | Dữ liệu toàn cục |
| `T`, phần tử có time base cố định theo số hiệu. `e01b21f7169d` tr.69, 358 | `IEC_Timer` instance. `2858fe1bb0a9` tr.28, 87, 90–91, 95 | `T`, time base theo nhóm. `42ccf0ec3a21` tr.90–93, 100–105 | Timer, thời gian đặt và thời gian tích lũy |
| `C`, bit và current value. `e01b21f7169d` tr.70, 905 | `IEC_Counter` instance. `2858fe1bb0a9` tr.28, 87, 90–91, 95 | `C`, internal counter 16/32 bit. `42ccf0ec3a21` tr.90–93, 100–105 | Counter, preset và giá trị đếm |
| `HC`, current value chỉ đọc. `e01b21f7169d` tr.70, 248, 905 | HSC đọc qua DWord trong I. `2858fe1bb0a9` tr.528 | `C235–C255`. `42ccf0ec3a21` tr.90–93, 119–121 | High-speed counter |
| `SM`, special memory. `e01b21f7169d` tr.865–868 | System/clock memory cấp trong M. `2858fe1bb0a9` tr.83–84 | Special relay/register từ `M8000`/`D8000`. `42ccf0ec3a21` tr.90–93, 827 | Trạng thái và điều khiển hệ thống |
| `S`, relay trạng thái cho SCR. `e01b21f7169d` tr.74, 905 | Không có vùng S trong bảng S22. `2858fe1bb0a9` tr.87–91 | `S`, state relay. `42ccf0ec3a21` tr.90–93, 95–105 | Trạng thái bước |
| Retentive Ranges cho V/M, current value TONR/C. `e01b21f7169d` tr.137–138 | Retain ở M và DB. `2858fe1bb0a9` tr.26, 82 | Vùng latch theo device và tham số. `42ccf0ec3a21` tr.44–46, 90–93 | Giữ trạng thái qua mất nguồn |
