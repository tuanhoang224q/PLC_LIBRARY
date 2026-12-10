**T1 – Mitsubishi iQ-F/FX5: Chưa thể hoàn thành truy xuất.**

Plugin Codex Native2 gặp lỗi kết nối MCP.

- Lỗi thực tế: MCP SSE probe returned 429 from openai.org.
- Lỗi xảy ra trước khi lệnh truy xuất repository được thực thi.
- Chưa đọc được tài liệu nguồn và dữ liệu DMOV.

Do đó, chưa thể xác nhận chính xác:

1. Instruction ID và mnemonic.
2. Block signature và kiểu dữ liệu từng operand.
3. CPU models hỗ trợ.
4. Device classes áp dụng.
5. Ràng buộc lưu trữ 32-bit.
6. Ví dụ địa chỉ và vùng nhớ.
7. doc\_id và số trang PDF.

**Trạng thái: BLOCKED – MCP connection (HTTP 429).**

Không đưa ra thông số kỹ thuật khi chưa có bằng chứng từ tài liệu FX5.