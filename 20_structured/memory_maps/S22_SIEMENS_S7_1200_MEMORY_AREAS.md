# S22 · Vùng nhớ Siemens S7-1200

Nguồn Siemens là SIMATIC S7-1200 System Manual V4.6, doc_id `2858fe1bb0a9`. Số trang dưới đây là số trang PDF.

## Vùng nhớ và phạm vi địa chỉ

| Vùng | Ý nghĩa và truy cập | Dải byte hoặc dung lượng | Force | Retentive | Nguồn |
| --- | --- | --- | --- | --- | --- |
| `I` | Process image input. Đọc/ghi được từ chương trình, thường dùng để đọc. | 0–1023 trên cả năm CPU | Không | Không | `2858fe1bb0a9` tr.26, 87–89 |
| `Q` | Process image output. Đọc/ghi được từ chương trình. | 0–1023 trên cả năm CPU | Không | Không | `2858fe1bb0a9` tr.26, 87–90 |
| `I_:P` | Immediate read, chỉ đọc input vật lý; giữ nguyên bản sao trong process image. | 0–1023 là phạm vi tra của công cụ. Điểm thực tế theo Device Configuration. | Có | Không | `2858fe1bb0a9` tr.26, 62, 87–89, 91 |
| `Q_:P` | Immediate write, chỉ ghi output vật lý. Đồng thời cập nhật Q process image nếu điểm được cấu hình vào process image. | 0–1023 là phạm vi tra của công cụ. Điểm thực tế theo Device Configuration. | Có | Không | `2858fe1bb0a9` tr.26, 62, 87–91 |
| `M` | Bit memory toàn cục, đọc/ghi relay điều khiển và dữ liệu trung gian. | 1211C và 1212C: 0–4095. 1214C, 1215C và 1217C: 0–8191. | Không | Tùy cấu hình | `2858fe1bb0a9` tr.26, 82, 87–90 |
| `L` | Temp memory chỉ truy cập bằng tên symbolic, cục bộ trong OB/FC/FB. CPU cấp phát khi chạy block và có thể tái sử dụng sau khi block kết thúc. | 16 Kbytes cho startup/program cycle, 6 Kbytes cho mỗi additional interrupt event thread. Manual không nêu dải địa chỉ tuyệt đối. | Không | Không | `2858fe1bb0a9` tr.87–88, 90 |
| `DB` | Global DB lưu dữ liệu chia sẻ. Instance DB lưu dữ liệu của FB. Quyền đọc/ghi tùy loại DB. | Manual không nêu dải số hiệu DB trong các trang đã đọc. Giới hạn 1024 tính chung OB + FB + FC + DB. | Không | Tùy cấu hình | `2858fe1bb0a9` tr.27–28, 82, 87–91 |

Biên cuối của `I/Q/M` được tính bằng dung lượng byte ở bảng 1-1 trừ một. Manual không nêu biên vật lý toàn cục riêng cho `I_:P/Q_:P` trong các trang 87–91. Khi tra theo `:P`, tất cả byte của operand phải nằm trong phạm vi được cấp cho cùng một thiết bị và làm tròn đến byte. `IW4:P` vượt phạm vi một SB chỉ có một byte input tại byte 4. `2858fe1bb0a9` tr.26, 88–91.

| CPU | I / Q (byte mỗi vùng) | M (byte) | Work memory | Load memory | DB trong load và work memory, tối đa mỗi block | Nguồn |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1211C | 1024 | 4096 | 75 Kbytes | 1 Mbyte | 50 KB | `2858fe1bb0a9` tr.26–28 |
| 1212C | 1024 | 4096 | 100 Kbytes | 2 Mbytes | 75 KB | `2858fe1bb0a9` tr.26–28 |
| 1214C | 1024 | 8192 | 150 Kbytes | 4 Mbytes | 100 KB | `2858fe1bb0a9` tr.26–28 |
| 1215C | 1024 | 8192 | 200 Kbytes | 4 Mbytes | 125 KB | `2858fe1bb0a9` tr.26–28 |
| 1217C | 1024 | 8192 | 250 Kbytes | 4 Mbytes | 150 KB | `2858fe1bb0a9` tr.26–28 |

DB chỉ lưu trong load memory có giới hạn 256 KB mỗi block. Kích thước thực tế còn phụ thuộc phần bộ nhớ trống. Load memory lưu dự án qua mất nguồn. CPU nạp các phần cần thiết vào work memory để chạy và khôi phục các giá trị được đánh dấu Retain khi có nguồn. `2858fe1bb0a9` tr.27–28, 81.

## Cú pháp địa chỉ

| Ví dụ | Cách đọc | Nguồn |
| --- | --- | --- |
| `I0.0`, `Q1.7`, `M10.3` | Bit trong byte chỉ định. Chỉ số bit từ 0 đến 7. | `2858fe1bb0a9` tr.88–90, 94 |
| `IB0`, `IW64`, `MD10` | B/W/D tương ứng Byte/Word/DWord, 8/16/32 bit. Số sau mnemonic là offset byte đầu, nên `IW64` dùng byte 64–65, `MD10` dùng byte 10–13. | `2858fe1bb0a9` tr.88–90, 94–95 |
| `DB1.DBX0.0`, `DB1.DBB0`, `DB1.DBW2`, `DB1.DBD4` | Số sau `DB` là số hiệu block; số sau DBX/DBB/DBW/DBD là offset byte. Khi dùng operand tuyệt đối trong dự án, kiểm tra Standard block access và offset khai báo. Với optimized DB, dùng tên symbolic. Các trang nguồn mô tả cú pháp tuyệt đối và cấu hình Retain nhưng không đối chiếu trực tiếp hai chế độ về absolute addressing. | `2858fe1bb0a9` tr.82, 88, 90–91 |
| `I0.0:P`, `IW64:P`, `Q0.1:P` | Thêm hậu tố `:P` để đọc hoặc ghi ngay thiết bị vật lý. | `2858fe1bb0a9` tr.62, 87–90 |
| `%I0.0` | Trong LAD/FBD, STEP 7 tự thêm `%` khi cần. Trong SCL, operand tuyệt đối bắt buộc có `%`. Tool tra cứu chấp nhận cả hai. | `2858fe1bb0a9` tr.88, 91 |

Manual không nêu thứ tự byte của Word/DWord trong văn bản các trang 88–95. Tool kiểm dải chứa toàn bộ operand theo biên byte đã lập và nhận diện cú pháp DB. Phạm vi số hiệu DB và offset cần được xác định từ dự án. `2858fe1bb0a9` tr.27–28, 88–95.

## System memory và clock memory

Trong CPU properties, người dùng bật và chọn một byte M cho mỗi chức năng. CPU khởi tạo các byte này khi chuyển STOP → STARTUP. Tránh ghi đè vì các byte vẫn thuộc vùng M. Clock memory chạy qua STARTUP và RUN, bất đồng bộ với chu kỳ quét. `2858fe1bb0a9` tr.83–84.

| Bit | System memory | Clock memory (tần số / chu kỳ) | Nguồn |
| ---: | --- | --- | --- |
| 0 | `FirstScan` bằng 1 trong scan đầu sau startup OB. | 10 Hz / 0,1 s | `2858fe1bb0a9` tr.83–84 |
| 1 | `DiagStatusUpdate` bằng 1 trong một scan sau diagnostic event. CPU chỉ bắt đầu cập nhật bit sau lần thực thi đầu tiên của các program cycle OB. | 5 Hz / 0,2 s | `2858fe1bb0a9` tr.83–84 |
| 2 | `AlwaysTRUE` bằng 1. | 2,5 Hz / 0,4 s | `2858fe1bb0a9` tr.83–84 |
| 3 | `AlwaysFALSE` bằng 0. | 2 Hz / 0,5 s | `2858fe1bb0a9` tr.83–84 |
| 4 | Reserved, giá trị 0. | 1,25 Hz / 0,8 s | `2858fe1bb0a9` tr.84 |
| 5 | Reserved, giá trị 0. | 1 Hz / 1,0 s | `2858fe1bb0a9` tr.84 |
| 6 | Reserved, giá trị 0. | 0,625 Hz / 1,6 s | `2858fe1bb0a9` tr.84 |
| 7 | Reserved, giá trị 0. | 0,5 Hz / 2,0 s | `2858fe1bb0a9` tr.84 |

## Retentive memory và khởi động

| Nội dung | Hành vi | Nguồn |
| --- | --- | --- |
| Ngân sách | 14 Kbytes cho cả năm model trong bảng CPU. M và DB dùng chung 14.336 byte khi project và firmware đều từ V4.5. Manual ghi 10.240 byte cho project V4.x trong trường hợp còn lại. Compile tất cả DB có tag Retain để phần dung lượng còn lại hiển thị chính xác. | `2858fe1bb0a9` tr.26, 82 |
| M | Chọn Retain trong PLC tag table hoặc Assignment list. Khai báo số byte liên tiếp kể từ `MB0`, trong phạm vi M của model và dung lượng Retain còn khả dụng. | `2858fe1bb0a9` tr.26, 82 |
| Global DB | Optimized block access cho phép đặt Retain từng tag. Với standard access, toàn bộ tag dùng chung trạng thái Retain. | `2858fe1bb0a9` tr.82 |
| FB và instance DB | Optimized FB cho phép `Retain`, `Non-retain` hoặc `Set in IDB` từng tag. Chỉ chỉnh riêng trong instance DB đối với tag có `Set in IDB`. Với standard FB, chọn Retain trong instance DB áp dụng đồng loạt. | `2858fe1bb0a9` tr.82 |
| Warm restart / cấp nguồn | CPU giữ giá trị retentive, xóa M non-retentive và khởi tạo DB non-retentive từ load memory. Trong startup OB, đọc I process image trả 0; có thể dùng immediate read để đọc input hiện tại. | `2858fe1bb0a9` tr.62–64 |
| Memory reset | Xóa work memory và cả dữ liệu retentive lẫn non-retentive, nạp lại từ load memory, đưa outputs về cấu hình `Reaction to CPU STOP`. Diagnostics buffer và IP đã lưu vĩnh viễn được giữ. | `2858fe1bb0a9` tr.62 |
| Download | Download chương trình giữ giá trị Retain hiện có. Manual nêu reset về factory settings trước download nếu cần xóa các giá trị Retain. | `2858fe1bb0a9` tr.82 |

## Địa chỉ I/O onboard, SB, SM và HSC

STEP 7 tự cấp địa chỉ I/Q khi thêm CPU hoặc module. Người dùng có thể đổi trong Device Configuration. Digital I/O được cấp theo nhóm 8 điểm (1 byte). Analog I/O được cấp theo nhóm 2 điểm, mỗi điểm 2 byte. Manual không nêu bảng địa chỉ onboard mặc định theo model trong văn bản được giao. Ký hiệu `Ia/Ib` và `Qa/Qb` ở bảng HSC/pulse output mô tả các nhóm điểm. `2858fe1bb0a9` tr.26–27, 91.

| CPU | Digital input / output onboard | Analog input / output onboard | Nguồn |
| --- | --- | --- | --- |
| 1211C | 6 / 4 | 2 / 0 | `2858fe1bb0a9` tr.26 |
| 1212C | 8 / 6 | 2 / 0 | `2858fe1bb0a9` tr.26 |
| 1214C | 14 / 10 | 2 / 0 | `2858fe1bb0a9` tr.26 |
| 1215C | 14 / 10 | 2 / 2 | `2858fe1bb0a9` tr.26 |
| 1217C | 14 / 10 | 2 / 2 | `2858fe1bb0a9` tr.26 |

| HSC | Địa chỉ input memory mặc định | Kiểu | Nguồn |
| --- | --- | --- | --- |
| HSC1 | `ID1000` | DInt | `2858fe1bb0a9` tr.528 |
| HSC2 | `ID1004` | DInt | `2858fe1bb0a9` tr.528 |
| HSC3 | `ID1008` | DInt | `2858fe1bb0a9` tr.528 |
| HSC4 | `ID1012` | DInt | `2858fe1bb0a9` tr.528 |
| HSC5 | `ID1016` | DInt | `2858fe1bb0a9` tr.528 |
| HSC6 | `ID1020` | DInt | `2858fe1bb0a9` tr.528 |

Mỗi HSC dùng một DWord trong I để lưu giá trị đếm hoặc tần số. Điểm bắt đầu tối đa là `I1020.0`; tránh trùng byte với thiết bị khác. `2858fe1bb0a9` tr.528.

## Đối chiếu Mitsubishi FX3U/FX5U

| Chức năng | Mitsubishi | Siemens S7-1200 | Nguồn |
| --- | --- | --- | --- |
| Input số | FX3U `X`, đánh số bát phân. | `I`, dùng byte.bit thập phân. | FX3U `42ccf0ec3a21` tr.90–93; Siemens `2858fe1bb0a9` tr.87–89 |
| Output số | FX3U `Y`, đánh số bát phân. | `Q`, dùng byte.bit thập phân. | FX3U `42ccf0ec3a21` tr.90–93; Siemens `2858fe1bb0a9` tr.87–90 |
| Relay nội | FX3U `M`; vùng đặc biệt `M8000–M8511` tra theo chức năng SM khi chuyển sang FX5U. | `M` cho relay/dữ liệu nội; system và clock memory gán theo byte. | FX3U `42ccf0ec3a21` tr.90–93, 95–105; FX5U `6ea6d6739f2f` tr.62–68; Siemens `2858fe1bb0a9` tr.83–84, 90 |
| Thanh ghi dữ liệu | FX3U `D` là word; khi ghép 32 bit, địa chỉ nhỏ hơn chứa word thấp. Tra chức năng SD của FX5U cho vùng `D8000–D8511`. | Dùng DB hoặc `MW` cho dữ liệu word. `MW` đánh số theo byte đầu. | FX3U `42ccf0ec3a21` tr.90–93, 133–134; FX5U `6ea6d6739f2f` tr.62–68; Siemens `2858fe1bb0a9` tr.90–91, 94–95 |
| Timer và counter | FX3U `T/C`. FX5U dùng `T/ST` và `C/LC` tùy kiểu. Đối chiếu time base, preset và loại lệnh trước khi chuyển. | Instance IEC_Timer/IEC_Counter lưu trạng thái trong DB. Manual nêu 16 byte mỗi timer; counter dùng 3/6/12 byte tương ứng kiểu đếm 8/16/32 bit. | FX3U `42ccf0ec3a21` tr.100–105, 119–121; FX5U `6ea6d6739f2f` tr.63–65, 298–299; Siemens `2858fe1bb0a9` tr.28, 87, 90–91, 95 |
| Giữ dữ liệu | FX3U có dải latch mặc định, có thể đổi và cố định. Khi chuyển sang FX5U, đối chiếu tham số latch theo thiết bị. | Retain theo dải byte `M` từ `MB0` hoặc theo cấu hình DB/instance DB. | FX3U `42ccf0ec3a21` tr.44–46, 90–93; FX5U `6ea6d6739f2f` tr.129–131; Siemens `2858fe1bb0a9` tr.62–64, 82 |

Nguồn Mitsubishi được dẫn lại từ `mitsubishi_fx3u_devices.json` và `S15_MITSUBISHI_FX3U_FX5U_DEVICE_COMPARISON.md`. Bảng đối chiếu dùng cho chuyển đổi theo chức năng. Các hồ sơ hiện có chưa cung cấp bảng dải X/Y/M/D theo model FX5U. Bảng Siemens đã đối chiếu bản trích V4.6 và chưa thử trong TIA Portal hoặc trên PLC.
