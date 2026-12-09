# PLC_LIBRARY — cấu hình B (domain)

## Giao tiếp và truy xuất
- Giao tiếp với người dùng bằng tiếng Việt. Chuyển yêu cầu thành thuật ngữ tiếng Anh hoặc mnemonic đúng nền tảng để tra cứu.
- Gọi MCP `list_sources` trước mọi tra cứu PLC. Xác định vendor, family, CPU/model, firmware và manual rồi mới gọi tool tra lệnh, vùng nhớ, manual hoặc mã lỗi.
- Mọi kết luận kỹ thuật phải dẫn `doc_id` và trang PDF 1-based. Giữ riêng khác biệt hãng, model, CPU, firmware, IDE và version thư viện. Không lấp chỗ trống bằng suy đoán.
- Khi viết chương trình, xuất cả ST và Ladder. Nếu nền tảng/manual không cung cấp ST native, đánh dấu ST là diễn giải IEC tham khảo. Không tuyên bố compile hoặc chạy được khi chưa kiểm chứng.

## Quy tắc miền PLC
- Cơ số địa chỉ phụ thuộc hãng. Mitsubishi FX và Veichi VC dùng hậu tố X/Y hệ bát phân. Siemens dùng địa chỉ byte.bit và byte offset cho vùng I/Q/M/DB. Không áp dụng cách tăng địa chỉ của hãng này cho hãng khác.
- Timer/counter phụ thuộc CPU và dải địa chỉ. Xác minh time base, loại tích lũy, bit trạng thái, current value, preset, latch và hành vi power-cycle trước khi chuyển đổi.
- Giữ nguyên kiểu dữ liệu, độ rộng word/dword, signedness, thứ tự word, đơn vị thời gian và scale analog. Kiểm tra giới hạn operand và quyền đọc/ghi.
- IEC, PLCopen và thư viện IDE có thể khác chữ ký chân, kiểu dữ liệu, ưu tiên tín hiệu và trạng thái Done/Busy/Error. Dùng đúng version tài liệu và declaration đã cài.

## IEC 61131-3, PLCopen và CODESYS
- Tra chữ ký IEC của TON/TOF/TP và CTU/CTD/CTUD theo nguồn IEC, không suy ra chữ ký CODESYS từ tên khối. Nguồn `63b123cc9026`, tr. 39–41.
- PLCopen Motion Part 1/4 và CODESYS SoftMotion không mặc định tương đương. Đối chiếu chân mở rộng, kiểu `AXIS_REF`, kiểu số, BufferMode, trạng thái và task gọi khối theo version thư viện. Nguồn PLCopen `adac5d8d5f77`, tr. 29–105; `a0b1e688e7c6`, tr. 48–49. Hồ sơ đối chiếu CODESYS nằm trong `20_structured/instructions/S09_PLCOPEN_SOFTMOTION.md`.

## Mitsubishi MELSEC-F
- FX3U: X/Y là bát phân. Timer T0–T191 dùng 100 ms; T192–T199 là routine timer; T200–T245 dùng 10 ms; T246–T249 là timer tích lũy 1 ms; T250–T255 là timer tích lũy 100 ms. Xác minh model và cấu hình trước khi dùng dải đặc biệt. Nguồn `42ccf0ec3a21`, tr. 90–105.
- Khi chuyển FX3U sang FX5U, đối chiếu từng dải T với `OUT`, `OUTH`, `OUTHS` và ST tương ứng. C200–C234 cần ánh xạ sang LC0–LC34; C235–C255 phụ thuộc chế độ FX3-compatible. Không thay trực tiếp chỉ dựa vào số hiệu. Nguồn `6ea6d6739f2f`, tr. 62–68, 129–131, 298–299.
- FX1S, FX1N và FX2N/FX2NC có dải timer, counter, latch và retention khác nhau. Đặc biệt FX1S dùng M8028 để đổi time base T32–T62; FX1N/FX2N có timer tích lũy T246–T255. Chọn đúng bảng CPU trong `20_structured/memory_maps/S16_MITSUBISHI_FX1_FX2_DEVICE_COMPARISON.md`. Nguồn `34144d82e28b`, tr. 87–92; `f55bcfbcd70a`, tr. 34, 85–87; `64c59126006b`, tr. 50, 119–121; `1931a0067a94`, tr. 135–136; `687ea605ae02`, tr. 144.

## Siemens SIMATIC
- S7-1200: địa chỉ tuyệt đối dùng byte.bit cho bit và byte offset cho IB/IW/ID, QB/QW/QD, MB/MW/MD. DBX có dạng `DBn.DBXbyte.bit`. Trong SCL, địa chỉ tuyệt đối cần `%`. `:P` truy cập I/O vật lý trực tiếp khi được hỗ trợ. Retain phụ thuộc cấu hình CPU/project. Nguồn `2858fe1bb0a9`, tr. 82–95.
- S7-200 SMART: AIW/AQW là word 16 bit tại byte chẵn; AIW chỉ đọc, AQW chỉ ghi. Vùng retentive phải cấu hình; chỉ current value của TONR và counter được giữ, timer/counter bit bị xóa khi khởi động. Dung lượng retention và vùng V phụ thuộc nhóm CR/SR/ST và model. Nguồn `e01b21f7169d`, tr. 20–21, 73–74, 137–138, 757–791, 904–908.

## Veichi VC
- X/Y dùng hệ bát phân. Không gộp VC1S với VC1: dải X/Y, counter và một số vùng tài nguyên khác nhau. VC2/VC3/VC5 được manual đánh dấu Planning ở bảng tài nguyên, cần xác nhận model thực tế trước khi dùng. Nguồn `8d9225e42bea`, tr. 25, 48–53.
- Với VC1S/VC1, T0–T209 là 100 ms, T210–T251 là 10 ms, T252–T255 là 1 ms. C0–C199 là counter 16 bit, C200–C235 là counter tăng/giảm 32 bit, vùng high-speed phụ thuộc model. Saving Range cấu hình retention cho các vùng được manual hỗ trợ; không mặc định mọi vùng đều giữ qua mất điện. Nguồn `8d9225e42bea`, tr. 28–31, 49–58, 86–87.
- `KnX`/`KnY`/`KnM` ghép n nhóm 4 bit; INT dùng n=1–4, DINT dùng n=5–8. LM/V là local theo POU. Kiểm tra quyền indexing và model trước khi dùng Z addressing. Nguồn `8d9225e42bea`, tr. 54–58.