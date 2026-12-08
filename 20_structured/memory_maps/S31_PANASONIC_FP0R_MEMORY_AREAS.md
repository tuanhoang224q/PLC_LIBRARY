# Panasonic FP0R — vùng nhớ (S31, Lane D)

Nguồn chính: Command Manual WUME-FP0RPGR-01, `cf83f16babc5`, §31.1–31.4, trang PDF vật lý 890–893, 899–923. Đối chiếu User's Manual `ca75ee5fff0d`, trang 246–252, 266, và bản `06eadfae76d4`, trang 246. Mọi trang trong tài liệu này là số PDF 1-based.

## Bảng vùng nhớ

| Thiết bị | Dải địa chỉ | Đơn vị và chức năng |
|---|---|---|
| X / WX | X0–X109F / WX0–WX109 | Bit ngõ vào / word 16 bit, đọc |
| Y / WY | Y0–Y109F / WY0–WY109 | Bit ngõ ra / word 16 bit |
| R / WR | R0–R255F / WR0–WR255 | Relay nội / word |
| L / WL | L0–L127F / WL0–WL127 | Relay PLC link / word |
| T / C | T0–T1007 / C1008–C1023 | Cờ timer/counter, tổng 1024 điểm; phân chia mặc định của SR5 |
| SV / EV | SV0–SV1023 / EV0–EV1023 | Word giá trị đặt / giá trị đếm còn lại (elapsed value); dùng số hiệu T/C tương ứng |
| DT (C10/C14/C16) | DT0–DT12314 | 12315 word |
| DT (C32/T32/F32) | DT0–DT32764 | 32765 word |
| LD | LD0–LD255 | 256 word PLC link |
| R đặc biệt / WR đặc biệt | R9000–R913F / WR900–WR913 | 224 bit, 14 word; chức năng và quyền tùy địa chỉ |
| DT đặc biệt | DT90000–DT90439 | 440 word; đọc/ghi theo bảng từng thanh ghi |
| I | I0–ID | 14 index register, hậu tố hex, 16 bit |
| FL | Chưa có dải xác nhận | Không lập region; bảng §31.1 và §13.3 không liệt kê FL |

Nguồn cho bảng: `cf83f16babc5` trang 890–891, 899–923; `ca75ee5fff0d` trang 252. FL: User's Manual trang 328 và `06eadfae76d4` trang 320 có các lệnh đổi bank file register nhưng không xác nhận vùng FL của FP0R.

## Cú pháp địa chỉ và dung lượng

- X/Y/R/L dùng phần word thập phân, chữ số cuối là bit hexadecimal 0–F. Ví dụ R10F = word 10, bit 15 (chỉ số tuyến tính 175); WR10 chứa 16 bit R100–R10F. X109F = word 109, bit 15, điểm 1759. Nguồn `cf83f16babc5` trang 103, 890; `ca75ee5fff0d` trang 252.
- WX/WY/WR/WL, DT/LD, SV/EV và T/C có hậu tố thập phân. I0–ID có hậu tố hex. Word có 16 bit. Nguồn `cf83f16babc5` trang 890; `ca75ee5fff0d` trang 252.
- Dung lượng operation memory không đồng nghĩa số chân vật lý. CPU C10 có X0–X5, Y0–Y3; C14 X0–X7, Y0–Y5; C16 X0–X7, Y0–Y7; C32/T32/F32 X0–XF, Y0–YF. Mở rộng có phân bổ riêng. Nguồn `ca75ee5fff0d` trang 250–251.
- PLC link 0/1 có phạm vi và vùng truyền/nhận do system register 40–55 quy định; kiểm tra quyền ghi theo cấu hình. Nguồn `cf83f16babc5` trang 893.
- T/C là bit trạng thái. SV và EV là word riêng. Ví dụ LD mô tả theo manual: X0 ON thực hiện F0 MV đặt SV5 = K30; X1 ON kích hoạt timer, giá trị từ SV5 chuyển sang EV5, EV5 đếm giảm đến 0 thì T5 ON. Nếu SV thay đổi trong khi đếm, giá trị mới được dùng ở lần kích hoạt tiếp theo. Nguồn `cf83f16babc5` trang 75–76. Không có ví dụ ST tại đoạn này.

## Hold / non-hold

Hold giữ trạng thái khi tắt điện hoặc chuyển RUN → PROG; non-hold reset. C10/C14/C16/C32 có phân chia cố định; T32/F32 có phân chia bằng system register. Nguồn `cf83f16babc5` trang 891–892; `ca75ee5fff0d` trang 247, 252.

| Model | Phần hold/backup và giới hạn |
|---|---|
| C10/C14/C16 | C1008–C1023 (contact và EV), R2480–R255F (WR248–WR255), DT12000–DT12314; bảng auto backup khi mất điện |
| C32 | C1008–C1023 (contact và EV), R2480–R255F, DT32450–DT32764; bảng auto backup khi mất điện |
| T32 | Bảng auto backup nêu cùng dải C32; RAM có pin và hold tùy SR |
| F32 | RAM backup cho các vùng T/C, R, L, LD, DT; hold tùy SR; bảng auto flash backup đánh dấu “-” |

Nguồn `ca75ee5fff0d` trang 247. Với các model cố định, JSON lấy phần backup tự động được liệt kê làm biên hold; SV thường non-hold theo Command Manual trang 75–76, nhưng bảng backup không xác nhận phân chia riêng cho mọi SV nên JSON dùng unknown cho SV của các model cố định. Cơ chế F12/P13 backup được nêu ở trang 247, cần phân biệt với auto backup.

| SR (T32/F32, trừ SR5 dùng chung) | Mặc định | Phạm vi |
|---|---:|---|
| 5 — Counter starting address | 1008 | 0–1024 |
| 6 — Hold T/C | 1008 | 0–1024 |
| 7 — Hold R/WR (word) | 248 | 0–256 |
| 8 — Hold DT | 0 | 0–32765 |
| 10/11 — Hold L/WL (word) link 0/1 | 0 / 64 | 0–64 / 64–128 |
| 12/13 — Hold LD link 0/1 | 0 / 128 | 0–128 / 128–256 |
| 14 — Step ladder | Non-hold | Hold/Non-hold |

Nguồn `cf83f16babc5` trang 892; `ca75ee5fff0d` trang 266. Parser sử dụng phân chia T/C mặc định, không đọc cấu hình từ PLC.

## Thanh ghi đặc biệt và hằng số

R9010 luôn ON, R9011 luôn OFF, R9012 đảo mỗi scan; DT90000 chứa mã lỗi tự chẩn đoán (read), DT90022–DT90024 là thời gian scan hiện tại/min/max, đơn vị 0.1 ms (read). Các dải đặc biệt có cả địa chỉ dành riêng và địa chỉ phụ thuộc lệnh. JSON sử dụng access=reserved cho dải chung chưa phân loại, ưu tiên các vùng con read có nguồn rõ. Tra bảng đầy đủ trước khi sử dụng từng bit/word. Nguồn `cf83f16babc5` trang 899–923.

| Hằng | Miền in trong manual |
|---|---|
| K 16 bit | K-32768 đến K32767 |
| K 32 bit | K-2147483648 đến K2147483647 |
| H 16 bit | H0 đến HFFFF |
| H 32 bit | H0 đến HFFFFFFFF |
| f/F | Nguồn in âm F-1.175494 × 10^-38 đến F-3.402823 × 10^38; dương có mâu thuẫn số mũ giữa các manual (xem dưới) |

Nguồn `cf83f16babc5` trang 890, `ca75ee5fff0d` trang 252, `06eadfae76d4` trang 246. K/H/f là literal; schema memory_map 1.0 không biểu diễn cận âm hoặc thực và không coi hằng là vùng địa chỉ, nên lưu bảng tại đây.

## Chênh lệch nguồn cần rà PDF

1. T32 hết pin: Command Manual trang 891 và User's Manual `ca75ee5fff0d` trang 247 ghi xóa 0 lúc bật điện tiếp theo nếu hold area trở nên indeterminate; User's Manual trang 252 và bản `06eadfae76d4` trang 246 ghi “may be indefinite (Not cleared to 0)”. Không đảm bảo trạng thái sau hết pin.
2. `ca75ee5fff0d` trang 246 in 440 word DT90000–DT90443; trang 252 và Command Manual trang 890 in DT90000–DT90439, bảng §31.4 kết thúc tại DT90439 trang 923. JSON dùng biên §31.1.
3. Command Manual trang 890 in cận dương F3.402823 × 10^-38, hai User's Manual trang 252/246 in 10^38. Giữ nguyên khác biệt; không tự sửa giá trị.
4. Command Manual trang 907 có heading WR910 rồi liệt kê R911x–R913x; kiểm tra layout PDF. Dải R9000–R913F xác nhận bằng bảng 224 điểm trang 890 và địa chỉ cuối trang 907.
5. Bản trích bảng DT đặc biệt có các ô R/W gộp hoặc trống, ví dụ trang 908 DT90014–DT90016 phần mô tả cho phép đọc/ghi qua lệnh cụ thể nhưng cột W trống. Chưa lập quyền chung cho các mục này.

## Đối chiếu theo chức năng

| Vai trò | Panasonic FP0R | Mitsubishi FX3U | Omron CP1H/CP1L | Siemens S7-1200 | Veichi VC1/VC1S |
|---|---|---|---|---|---|
| Input/output bit | X/Y, decimal word + hex bit | X/Y bát phân | CIO word.bit | I/Q byte.bit | X/Y bát phân |
| Relay nội | R/WR | M | W/H/CIO theo phân bổ | M | M |
| Dữ liệu 16 bit | DT | D | D | MW/DBW với địa chỉ tuyệt đối thích hợp | D |
| Timer/counter | T/C flag; SV/EV word chung số hiệu | T/C theo element | T/C PV và completion flag | IEC timer/counter instance | T/C element |
| Hold | R/DT/EV cố định hoặc SR tùy model | M/D theo vùng latch | H/DM và thiết lập hold | M/DB theo cấu hình | M/D theo Saving Range |
| Hệ thống | R9000+, DT90000+ | M/D đặc biệt | A, P_ flags | System/clock memory cấu hình | SM/SD |
| Index | I0–ID | V/Z | IR/DR | Địa chỉ gián tiếp tùy ngôn ngữ/block | Z |
| PLC link | L/WL/LD | Tùy mạng | CIO/data area tùy mạng | Tùy cấu hình kết nối | Tùy mạng |

Chỉ so sánh vai trò chức năng, không suy ra chuyển địa chỉ 1:1. Nguồn Panasonic nêu trên. Các map hiện có: FX3U `42ccf0ec3a21` trang 44–46, 90–105, 133–134, 151; Omron CP1 `54e35e85ab3a` trang 25, 40–43, 93–95, 120–125, 146–151, 304–306; S7-1200 `2858fe1bb0a9` trang 25–28, 81–95; Veichi VC `8d9225e42bea` trang 28–31, 47–58.

## Biểu diễn trong JSON / MCP

Schema 1.0 giữ addressing=suffix. X/Y/R/L dùng start/end là chỉ số bit tuyến tính, radix=10 mô tả số nguyên lưu trữ; parser riêng tính word ×16 + bit. I dùng radix=16, còn word và T/C dùng radix=10. Model được ghi trong tên region. Family FP0R trả các vùng áp dụng theo model, family C10/C14/C16/C32/T32/F32 lọc đúng nhóm. Các dải hệ thống có vùng con read ưu tiên hơn region chung reserved. Các tên cùng prefix khác hãng do family phân biệt. Kết quả source_checked, chưa chạy trên PLC.
