# Omron CP1H / CP1L – I/O memory (S30)

Nguồn chính W451, doc_id `54e35e85ab3a`. Số trang dưới đây là trang PDF vật lý (1-based). Các dải là phạm vi operand trong manual; bố trí I/O thực tế và quyền ghi từng bit phụ thuộc CPU, cấu hình và lệnh.

| Vùng | Dải địa chỉ | Truy cập / lưu giữ | Trang W451 |
|---|---|---|---|
| CIO | 0–6143, bit .00–.15 | Đọc/ghi theo chức năng; IOM Hold có thể giữ trạng thái I/O | 40–41, 120–122, 146, 151, 980 |
| W | W0–W511, .00–.15 | Đọc/ghi; chưa xác nhận retention khi mất điện | 41, 120–122, 146, 980 |
| H | H0–H511, .00–.15 | Đọc/ghi, giữ bằng pin | 25, 40, 120–122, 151 |
| A | A0–A447, .00–.15 | Chỉ đọc theo bảng operand | 120, 122, 146, 148, 304 |
| A | A448–A959, .00–.15 | Cho phép làm operand đích; kiểm tra chức năng từng bit | 120, 122, 146, 148, 205–206 |
| T | T0000–T4095 | PV word và cờ hoàn thành; giữ khi IOM Hold và PLC Setup phù hợp | 41, 94, 122, 205–206, 304–305 |
| C | C0000–C4095 | PV word và cờ hoàn thành; giữ bằng pin | 25, 41, 122, 229, 304–305 |
| D (CP1H X/XA/Y, CP1L M 30/40 I/O) | D0–D32767 | Word; giữ bằng pin | 25, 41, 121–123 |
| D (CP1L L 14/20 I/O) | D0–D9999; D32000–D32767 | Word; giữ bằng pin | 25, 121–123 |
| TR | TR0–TR15 | Bit tạm cho LD/OUT trong mnemonic | 122, 140, 146 |
| IR | IR0–IR15 | Thanh ghi địa chỉ; operand 32 bit | 42–43, 93–94, 277–278, 283–284, 304–306 |
| DR | DR0–DR15 | Thanh ghi offset; operand 16 bit | 42–43, 93–94, 275, 300–302 |
| TK | TK00–TK31 | Đọc cờ task READY; INI/WAIT OFF | 95, 122 |

## Cú pháp và giới hạn

- CIO có thể bỏ tiền tố (`0.00`, `10`), word.bit dùng bit 00–15; W/H/A cùng quy tắc. D là word, không dùng D.bit làm operand trực tiếp của LD/OUT (W451 trang 40–43, 122–123, 146). Một số lệnh kiểm tra bit có operand số bit riêng.
- T/C dùng chung số hiệu cho PV và Completion Flag. MOVR(560) lấy địa chỉ cờ, MOVRW(561) lấy địa chỉ PV (trang 41, 304–305).
- `@D` dùng nội dung binary 0–32767, `*D` dùng BCD 0–9999. IR có thể dùng offset hằng −2048..2047 hoặc offset signed-binary trong DR. CP1L không auto increment/decrement nếu P_ER/P_AER trong lệnh (trang 41–43). Parser hiện chỉ tra địa chỉ trực tiếp.
- IR/DR có thể độc lập từng task hoặc dùng chung theo cấu hình CX-Programmer. Trong interrupt task phải khởi tạo trước khi dùng; giá trị trước interrupt được phục hồi (trang 93–94). Độ rộng IR/DR trong JSON dựa trên operand MOVL/ZCPL và DIST/ZCP (trang 275–284, 300–302).
- Condition Flags là global symbols: P_ER, P_AER, P_CY, P_GT, P_EQ, P_LT, P_N, P_OF, P_UF, P_GE, P_NE, P_LE, P_On, P_Off (trang 121). Manual trang 122 dùng A1/A0 trong bảng operand, trang 125 dùng ON/OFF; giữ nguyên khác biệt ký hiệu. Các cờ bị xóa trước mỗi task; CCS(282)/CCL(283) dùng để chuyển trạng thái giữa các phần chương trình (trang 94).
- Không có khác biệt phạm vi vùng chung giữa CP1H X/XA/Y được xác nhận trong các bảng đã dùng. Dải CIO 0–999 và 2000–2959 được gọi là I/O Bit Area và Special I/O Unit Bit Area trong lệnh cụ thể (trang 802–804); chưa đủ để lập bảng chân I/O từng CPU.

## Retention và flash

W451 trang 25 xác nhận chương trình và tham số được ghi tự động vào flash khi ghi xuống CPU. DM, HR, counter PV và Completion Flag không được ghi flash bởi thao tác này; pin giữ dữ liệu, A402.04 cảnh báo pin. Trang 151 mô tả giữ bit CIO khi IOM Hold và PLC Setup hold phù hợp. Trang 980 nêu khi lỗi hệ thống nghiêm trọng, IOM Hold OFF sẽ xóa CIO/W/T/IR/DR; output vật lý OFF dù IOM Hold ON.

Timer T0000–0015 tiếp tục cập nhật PV khi task standby, T0016–4095 giữ PV khi standby (trang 94). A500.12 và bảo vệ bit trong PLC Setup cho phép giữ timer qua mất điện (trang 205–206). Bảng trang 205 ghi PV 0000 sau mất điện, đoạn mô tả trang 206 ghi PV=SV; cần đối chiếu PDF, giữ nguyên hai thông tin. Counter có thể reset bằng First Cycle Flag A200.11 nếu cần (trang 229).

CP1L L có dải DM trực tiếp cao bắt đầu D32000, trong khi bảng operand gián tiếp cùng trang 122 ghi @D30000 và *D30000. Không dùng dải gián tiếp để mở rộng dải trực tiếp.

## Đối chiếu chức năng với các memory map hiện có

Các vùng dưới đây tương đương về vai trò ở mức khái quát; không có quy tắc chuyển đổi địa chỉ 1:1. Tra JSON tương ứng và manual trước khi chuyển chương trình.

| Vai trò | Omron CP1H/CP1L (W451) | Mitsubishi FX3U | Siemens S7-1200 | Veichi VC |
|---|---|---|---|---|
| I/O | CIO word.bit | X/Y hệ 8, X0–X367/Y0–Y367 | I/Q byte.bit, byte 0–1023 | VC1S X0–47/Y0–27; VC1 X/Y0–177 (hệ 8) |
| Bit nội | W/H, CIO tùy phân bổ | M; retention theo vùng | M byte.bit, retention cấu hình | M0–2047, retention cấu hình |
| Holding | H0–511 | M1024–7679, D512–7999 giữ; một số vùng M/D cấu hình | M/DB theo cấu hình retention | M/D theo cấu hình retention |
| Dữ liệu | D theo model | D0–7999 theo vùng | DB, MW/MD theo cấu hình và CPU | D0–7999 |
| Timer/counter | T/C0–4095, PV và flag | T/C element, 16/32 bit tùy counter | IEC timer/counter, dữ liệu instance | T0–255; C theo vùng 16/32 bit và CPU |
| Hệ thống | A, P_ flags | M/D đặc biệt | System/clock memory theo cấu hình | SM/SD |
| Index/offset | IR/DR | V/Z | Indirect addressing theo ngôn ngữ và block | Z0–15 |

Nguồn đối chiếu từ các JSON hiện có: FX3U doc_id `42ccf0ec3a21` trang 44–46, 90–105, 133–134, 151; S7-1200 doc_id `2858fe1bb0a9` trang 25–28, 81–95 (M byte 0–4095 CPU1211/1212, 0–8191 ở các CPU khác được lập map; DB không có dải số hiệu trực tiếp trong map); Veichi VC doc_id `8d9225e42bea` trang 28–31, 47–58. Omron xem bảng nguồn phía trên.

## Biểu diễn schema và phạm vi chưa lập

Schema 1.0 chỉ có `suffix` và `byte_bit`. JSON dùng `suffix` với start/end là chỉ số word thập phân (16 bit), không phải byte offset. T/C/TR/TK/IR/DR dùng `element`. Với T/C, unit_bits=16 biểu diễn PV; cờ hoàn thành 1 bit dùng cùng số hiệu. Condition Flags không có khoảng số nên lưu danh sách ký hiệu ở đây. Quyền access biểu diễn phạm vi operand, không xác nhận quyền ghi mọi bit phần cứng. Retention chưa xác nhận đánh dấu unknown. `map_address` phân biệt CP1H, CP1L L và CP1L M; CP1L chung trả các dải theo model.

CP1E W483 doc_id `a06e9257be1d` trang 38–39 liệt kê loại operand nhưng chưa xác nhận đủ dải số vùng nhớ, nên chưa tạo map CP1E. Trang 21 mô tả backup DM vào flash của CP1E; không áp dụng quy tắc đó cho CP1H/CP1L.
