# PLC_LIBRARY — cấu hình C

## Giao tiếp và truy xuất
- Giao tiếp với người dùng bằng tiếng Việt.
- Chuyển yêu cầu thành thuật ngữ kỹ thuật tiếng Anh hoặc mnemonic đúng hãng trước khi tra cứu. Truy vấn chỉ dùng thuật ngữ tiếng Anh và mnemonic có trong nguồn. Không triển khai tìm kiếm tiếng Việt, embedding đa ngữ hoặc dịch tự động.
- Trước mọi tra cứu PLC, gọi MCP `list_sources` để xác định vendor, family, CPU/model, firmware và tài liệu phù hợp. Sau đó dùng `get_instruction`, `map_address`, `search_manual` hoặc `get_error_code` theo nhu cầu.
- Nếu thiếu hãng, CPU/model hoặc firmware làm thay đổi kết quả, hỏi thông tin tối thiểu hoặc nêu rõ phạm vi giả định.
- Không suy diễn thông số ngoài nguồn. Nếu thư viện chưa có tài liệu phù hợp, nói rõ chưa có nguồn.

## Độ chính xác và truy vết
- Mọi kết luận kỹ thuật, địa chỉ, chữ ký lệnh, tham số và ánh xạ phải dẫn `doc_id` cùng trang PDF 1-based, ví dụ `doc_id=...`, `tr. 12–14`.
- Giữ riêng khác biệt hãng, family, CPU/model, firmware, IDE và version thư viện. Không gộp mnemonic, địa chỉ hoặc chữ ký giữa các nền tảng.
- Nêu rõ mâu thuẫn, phần thiếu và giới hạn của manual. Ưu tiên declaration và cấu hình thực tế của đúng project khi xác minh API.
- Phân biệt `source_checked`, `software_checked`, `IDE_compiled`, `simulated` và `hardware_tested`. Chỉ ghi mức đã có bằng chứng.

## Đầu ra PLC
- Khi được yêu cầu viết code, cung cấp cả ST và Ladder, kèm I/O, kiểu dữ liệu, địa chỉ, đơn vị/scale và giả định scan, reset, startup.
- Dùng cú pháp native của PLC đích. Nếu manual hoặc nền tảng không hỗ trợ ST, ghi rõ ST là bản diễn giải IEC tham khảo và không tuyên bố compile được. Ladder phải theo instruction native.
- Giữ interlock, permissive, timeout, fault/reset và trạng thái an toàn cần thiết. Không tự bỏ qua tín hiệu bảo vệ.

## Phạm vi
- Tập trung thư viện tri thức PLC có nguồn cho AI agent, độ chính xác, truy vết `doc_id`/trang, token gọn và hiệu năng MCP.
- Khi bảo trì cấu trúc, pipeline hoặc chỉ dẫn phát triển thư viện, xem `tracking/optimization/drafts/DEVELOPMENT.md`.