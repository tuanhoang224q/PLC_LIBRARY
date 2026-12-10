### T1 — Mitsubishi iQ-F / FX5 — DMOV

**Trạng thái: Chưa thể xác minh từ repository.**

Kết nối Codex Native2 gặp lỗi:

MCP SSE probe returned 429 from openai.org

Cả hai thao tác khởi tạo lệnh cục bộ và kiểm tra tool registry đều thất bại trước khi thực thi.

| Yêu cầu | Trạng thái |
| --- | --- |
| Gọi list\_sources | Chưa thực hiện được |
| Instruction ID và mnemonic | Chưa xác minh |
| Complete block signature | Chưa xác minh |
| Operand names, directions, data types | Chưa xác minh |
| Supported CPU models | Chưa xác minh |
| Applicable device classes | Chưa xác minh |
| 32-bit storage constraints | Chưa xác minh |
| Example addresses and device areas | Chưa xác minh |
| Source document ID và PDF pages | Chưa xác minh |

**Kết luận:** Chưa đủ bằng chứng để đưa ra câu trả lời kỹ thuật chính xác. Cần khôi phục kết nối Codex Native2 rồi thực hiện lại truy xuất qua repository MCP, bắt đầu bằng list\_sources.