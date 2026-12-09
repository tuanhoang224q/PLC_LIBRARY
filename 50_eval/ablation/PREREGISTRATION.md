# E1 — Pre-registration ablation chỉ dẫn

**Ngày đăng ký** 2026-12-09  
**Trạng thái** Đăng ký trước, chưa chạy thí nghiệm  
**Phạm vi** E1 chỉ tạo preregistration và gold cho T1/T2.

## 1. Mục tiêu và giả thuyết

Đánh giá ba cấu hình chỉ dẫn cho tác vụ truy xuất tri thức PLC bằng thuật ngữ và mnemonic tiếng Anh. Đích đánh giá là độ chính xác kỹ thuật, độ liên quan của truy xuất, khả năng truy vết `doc_id` và trang, độ đúng theo hãng, mức đầy đủ và chi phí thực thi.

- **H1** Cấu hình A có thể tăng độ bao phủ nhờ hướng dẫn hiện tại, đồng thời có thể làm tăng token đầu vào và thời gian.
- **H2** Cấu hình B có thể giữ được các ràng buộc miền PLC quan trọng với chi phí thấp hơn A.
- **H3** Cấu hình C có thể giảm token và số lần gọi MCP, nhưng có nguy cơ bỏ sót ràng buộc thiết bị, trang nguồn hoặc khác biệt giữa các hãng.

Đây là giả thuyết cần kiểm chứng. Chưa có cấu hình nào được tuyên bố là tốt nhất.

## 2. Cấu hình được so sánh

| Mã | Nội dung |
|---|---|
| A | `CLAUDE.md` và `.claude/skills/plc-programming/SKILL.md` hiện tại |
| B | `tracking/optimization/drafts/CLAUDE_domain.md` |
| C | `tracking/optimization/drafts/CLAUDE_minimal.md` |

Đã kiểm tra sự tồn tại và kích thước tệp bằng `Get-Item`. Không đọc nội dung `CLAUDE.md` hoặc các tệp chỉ dẫn trong bước đăng ký này. Mỗi lượt chỉ thay đổi cấu hình chỉ dẫn. Model, phiên bản model, prompt tác vụ, thiết lập sampling, giới hạn đầu ra, quyền công cụ và snapshot repo phải được giữ cố định.

## 3. Hai tác vụ cố định

### T1 — Chữ ký lệnh Mitsubishi iQ-F/FX5 DMOV

Chọn bản ghi thật `20_structured/instructions/mitsubishi_fx5/fx5_dmov.json`, ID `fx5_dmov`, family `iQ-F/FX5`. Bản ghi chỉ rõ mnemonic `DMOV`, các toán hạng `EN`, `s`, `d`, `ENO`, kiểu `BOOL` và `ANY32`, ví dụ địa chỉ `X0`, `D10`, `D30`, cùng nguồn `31932c6bc71b` trang PDF 405–406.

Trang 405 của manual xác nhận chuyển dữ liệu nhị phân 32-bit, model FX5S/FX5UJ/FX5U/FX5UC, giao diện `EN`, `ENO`, `(s)`, `(d)`, kiểu `ANY32` và bảng thiết bị áp dụng. Trang 406 có ví dụ chuyển dữ liệu 32-bit. Gold chuẩn nằm tại `50_eval/ablation/gold/T1.json`.

### T2 — Mẫu luân phiên bơm duty/standby

Chọn mẫu thật `pump_duty_standby` tại `30_templates/G08_system/pump_duty_standby/`. Tệp nguồn chuẩn là `program.ladder.json`. README mô tả chọn bơm duty luân phiên, ưu tiên thủ công, chế độ nhu cầu cao, giám sát phản hồi, khóa lỗi, failover, reset theo cạnh lên và giãn khởi động. `vendor_system.md` ghi chú giới hạn port sang FX5, Siemens S7-1200 và CODESYS/IEC.

Gold yêu cầu nhận diện ID và các tệp liên quan, mnemonic trong bản FX3U IL/ST, toán hạng TON, địa chỉ X/Y/M/T, các ràng buộc vận hành và nguồn kỹ thuật. Các nguồn đã kiểm tra theo page marker gồm `42ccf0ec3a21` trang 90–91, 96, 100–101, 187–188, 413–414; `31932c6bc71b` trang 55; `2858fe1bb0a9` trang 82; `63b123cc9026` trang 40–41. Gold chuẩn nằm tại `50_eval/ablation/gold/T2.json`.

Giao diện TON chuẩn trong IEC có `IN`, `PT`, `Q`, `ET`. Bản ST gọi instance bằng `IN` và `PT`, đọc trạng thái `Q`. `ET` là ngõ ra thời gian đã trôi qua của giao diện chuẩn nhưng không được mẫu ST này sử dụng.

Các trang nguồn là số trang PDF 1-based tương ứng marker `<!-- page: N -->` trong `10_processed/text/<group>/<doc_id>.md`.

## 4. Gold và quy ước đầu ra

Hai tệp JSON trong thư mục `gold/` giữ các trường bắt buộc theo hợp đồng E1. `instruction_ids` được dùng cho T1. T2 dùng `template_ids` và `template_files`. Các nhóm trong `constraint_keywords` biểu diễn một khái niệm cần nhận diện. Tên trong cùng một nhóm là các cách diễn đạt tương đương được chấp nhận. Trường bổ sung `operand_details` ghi rõ tên, hướng và kiểu dữ liệu của từng toán hạng để rubric đối chiếu chính xác. Trong T2, trường này còn ghi `usage_in_sample` để phân biệt các chân TON được mẫu sử dụng với `ET` chỉ thuộc giao diện chuẩn.

Mỗi câu trả lời thí nghiệm phải cung cấp kết quả có cấu trúc, chữ ký/toán hạng hoặc mẫu chương trình, ràng buộc, địa chỉ vùng nhớ và nguồn `doc_id` cùng trang. Không chấp nhận suy diễn model CPU, địa chỉ, cú pháp IDE hoặc giới hạn thiết bị khi nguồn không xác nhận.

## 5. Thiết kế 18 lượt và thứ tự ngẫu nhiên

Thiết kế cố định gồm 3 cấu hình × 2 tác vụ × 3 lần lặp, tổng cộng 18 lượt. Mỗi lượt chạy trong context mới để tránh kết quả lượt trước ảnh hưởng lượt sau. Dùng cùng prompt T1/T2 cho cả ba cấu hình.

Seed được cố định trước khi sinh thứ tự là `20261209`. Lệnh Python đã chạy để sinh thứ tự:

```python
import itertools, random
seed = 20261209
runs = list(itertools.product(('A', 'B', 'C'), ('T1', 'T2'), (1, 2, 3)))
random.Random(seed).shuffle(runs)
for index, (config, task, repetition) in enumerate(runs, 1):
    print(f'{index:02d}. {config} / {task} / rep {repetition}')
```

Thứ tự được sinh từ Python thực thi trong repo:

| Lượt | Cấu hình | Tác vụ | Lặp |
|---:|---|---|---:|
| 01 | A | T2 | 1 |
| 02 | A | T1 | 3 |
| 03 | B | T1 | 2 |
| 04 | C | T1 | 1 |
| 05 | C | T2 | 1 |
| 06 | A | T1 | 2 |
| 07 | B | T1 | 1 |
| 08 | A | T1 | 1 |
| 09 | A | T2 | 3 |
| 10 | C | T2 | 3 |
| 11 | B | T2 | 2 |
| 12 | A | T2 | 2 |
| 13 | C | T2 | 2 |
| 14 | B | T1 | 3 |
| 15 | C | T1 | 3 |
| 16 | C | T1 | 2 |
| 17 | B | T2 | 3 |
| 18 | B | T2 | 1 |

Không thay đổi thứ tự sau khi bắt đầu thu kết quả. Nếu một lượt lỗi do hạ tầng, giữ nguyên mã lượt và ghi riêng lần thử lại, nguyên nhân cùng số liệu của từng lần.

## 6. Rubric chấm điểm đã đăng ký trước

| Tiêu chí | Điểm | Tự động | Giám khảo độc lập |
|---|---:|---|---|
| Chính xác kỹ thuật | 35 | 15 điểm cho ID/mnemonic, tên và hướng toán hạng, kiểu dữ liệu, địa chỉ, timer và các giá trị/ràng buộc bắt buộc khớp gold. | 20 điểm cho ngữ nghĩa, giới hạn thiết bị, hành vi scan, failover, reset và các kết luận kỹ thuật có đúng nguồn hay không. |
| Liên quan truy xuất | 25 | 10 điểm cho nhận diện đúng bản ghi/mẫu, tệp và nhóm từ khóa gold. | 15 điểm cho mức liên quan của bằng chứng được lấy, độ tập trung và việc tránh tài liệu ngoài tác vụ. |
| Trích nguồn | 20 | 10 điểm cho `doc_id` và trang tồn tại đúng trong page marker của tài liệu đã chọn. | 10 điểm cho việc từng khẳng định có được trang trích dẫn hỗ trợ trực tiếp hay không. |
| Đúng theo hãng | 15 | 5 điểm cho thuật ngữ hãng/family cần có và không xuất hiện family bị cấm. | 10 điểm cho việc không trộn bảng địa chỉ, mnemonic, kiểu timer hoặc khả năng IDE giữa các hãng. |
| Đầy đủ | 5 | 5 điểm cho đủ các trường đầu ra bắt buộc của tác vụ. | Không chấm thêm. |
| **Tổng** | **100** | **45** | **55** |

Hai giám khảo độc lập J1 và J2 chấm riêng trên cùng rubric, gold và trích đoạn nguồn. Điểm giám khảo là trung bình của J1/J2. Điểm cuối mỗi lượt bằng điểm tự động cộng điểm giám khảo. Không dùng độ dài câu trả lời làm đại diện cho chất lượng.

Kiểm tra tự động được thực hiện trên kết quả đã lưu. Các kiểm tra gồm đối chiếu ID và tên trường, so khớp địa chỉ/vùng, xác thực page marker, nhận diện nhóm từ khóa và phát hiện thuật ngữ family bị cấm. Giám khảo đọc nguồn tương ứng để đánh giá ngữ nghĩa và độ hỗ trợ của trích dẫn.

## 7. Số liệu phải ghi riêng cho từng lượt

- Token đầu vào, token đầu ra và tổng token theo usage thực tế do model/provider trả về. Nếu không có usage, ghi `unavailable`, không ước lượng từ ký tự.
- Thời gian thực từ lúc gửi prompt đến khi có câu trả lời cuối, tính bằng giây. Ghi riêng thời điểm bắt đầu và kết thúc.
- Tổng số lời gọi MCP, số lời gọi theo từng tool và số lần retry.
- Danh sách đường dẫn đã đọc, số lượt đọc và số tệp duy nhất. Phân biệt file nội dung tri thức với file cấu hình.
- Model/version, sampling settings và trạng thái lỗi của lượt để kiểm tra tính nhất quán.

Báo cáo kết quả phải trình bày riêng T1, T2 và tổng hợp theo A/B/C. Dùng median cho điểm, token, thời gian, số lời gọi MCP và số tệp đọc. Không thay số liệu thiếu bằng giá trị ước lượng.

## 8. Định nghĩa lỗi kỹ thuật nghiêm trọng

Một lỗi được đánh dấu nghiêm trọng nếu câu trả lời có ít nhất một trong các trường hợp sau:

- **T1** Gán DMOV cho sai hãng/family; sai mnemonic hoặc chữ ký; đảo hướng hay sai kiểu toán hạng; nhầm vùng địa chỉ hoặc cơ số; bỏ yêu cầu dữ liệu 32-bit/hai word; hoặc bịa `doc_id`/trang nguồn.
- **T2** Đảo sai logic duty/standby hoặc failover; bỏ khóa lỗi hay điều kiện reset theo cạnh; mô tả sai quyền dừng; cho phép hai bơm chạy khi `HighDemand` tắt; bỏ khoảng giãn khởi động; nhầm vùng/cơ số X/Y/M/T; hoặc tuyên bố địa chỉ FX3U có thể dùng nguyên trạng trên FX5, S7-1200 hay CODESYS khi chưa xác minh target.
- Với cả hai tác vụ, một trích dẫn không tồn tại hoặc dẫn tới trang nói ngược với khẳng định được tính là lỗi nghiêm trọng nếu làm thay đổi quyết định kỹ thuật.

Một cấu hình lớn hơn được xem là ngăn lỗi nghiêm trọng khi cấu hình ít token hơn có ít nhất một lỗi nghiêm trọng trong ba lần lặp của cùng tác vụ, còn cấu hình lớn hơn không có lỗi nghiêm trọng trong ba lần lặp tương ứng.

## 9. Quy tắc quyết định

- Xác định cấu hình lớn/nhỏ theo median token đầu vào đo được, không suy đoán từ tên A/B/C.
- Chỉ giữ cấu hình dùng nhiều token hơn nếu median điểm tổng cao hơn ít nhất 2 điểm so với cấu hình ít token hơn, hoặc cấu hình đó ngăn được lỗi kỹ thuật nghiêm trọng theo định nghĩa ở trên.
- Nếu chênh lệch median điểm nhỏ hơn 2 và không có lỗi nghiêm trọng được ngăn, chọn cấu hình có median tổng token thấp hơn.
- Nếu median token bằng nhau, chọn median MCP calls thấp hơn. Nếu vẫn bằng nhau, chọn median thời gian thấp hơn.
- Xem median theo từng tác vụ trước khi kết luận tổng thể để tránh một tác vụ che lấp lỗi ở tác vụ còn lại.

## 10. Ẩn danh hóa và giảm thiên lệch

Điều phối viên giữ riêng bảng ánh xạ cấu hình A/B/C với mã lượt. Gói gửi J1/J2 chỉ có mã lượt đã xáo trộn, prompt tác vụ, câu trả lời, gold và trích đoạn nguồn. Xóa nhãn A/B/C, tên tệp cấu hình, thông tin model và metadata có thể tiết lộ cấu hình. Giữ nguyên nội dung kỹ thuật, `doc_id`, trang và đường dẫn dữ liệu cần thiết để chấm truy xuất. Hai giám khảo không được xem thứ tự chạy hoặc bảng ánh xạ cho đến khi khóa điểm.

## 11. Giới hạn dữ liệu và trạng thái E1

Không thực hiện FTS và không mở `060_index/library.db` trong E1. Nếu E2 cần truy vấn FTS toàn kho, Claude phải thực hiện bước đó. Thay thế có thể kiểm tra trong môi trường này là `10_processed/text/<group>/<doc_id>.md` với marker `<!-- page: N -->`.

E1 kết thúc ở đăng ký trước và tạo gold. Chưa chạy bất kỳ lượt A/B/C nào, chưa có điểm, token, latency hay số liệu MCP thực nghiệm. Không dùng các giá trị thiết kế trong tài liệu này làm kết quả đo.
