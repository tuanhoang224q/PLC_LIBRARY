# analog_v1 — bàn giao S36 cho bốn luồng mẫu

Chọn `"schema_version":"1.1", "profile":"analog_v1"`. Giữ cấu trúc scan, sources, assumptions, một action mỗi rung như core. Mức xác nhận là **software_checked**, chưa import/build IDE hoặc chạy PLC. Ba thư mục `00_conformance/analog_*` chỉ là đối chiếu hạ tầng, không tính mẫu GĐ 6.4.

## Biến và toán hạng

```json
{"name":"Raw","type":"INT","role":"input","initial":0,"retentive":false}
```

Kiểu số: INT có dấu 16 bit, DINT có dấu 32 bit, REAL float32; `initial` mặc định 0. Role input/output/internal. BOOL/TON/CTU giữ quy tắc core. `bindings.mitsubishi_fx3u`: INT dùng một D, DINT/REAL hai D liên tiếp, nên chọn địa chỉ đầu chẵn. Validator bắt chồng lấn cả word cao, kể cả khai báo ngược thứ tự. Chỉ dùng D0–D6999 và M0–M6999; D7000–D7999, M7000–M7679 dành riêng exporter. Không dùng các vùng tạm này trong chương trình bên ngoài.

Không cấp D7000–D7999 làm file register. M7680–M7999 không phải M thường hợp lệ của FX3U.

Toán hạng là tên biến số hoặc `{"type":"REAL","value":100.0}`. Không có ép kiểu ngầm; hai vế compare và mọi toán hạng/đích math, move, limit phải cùng kiểu. Không đọc TON.ET/CTU.CV. Input số phải ghi rõ module và dải raw thực tế trong README; **không mặc định** 0–4000, 0–32000 hoặc 0–27648.

## Điều kiện và action

`compare` dùng trường `operator` (trường `op` nhận diện loại biểu thức). Đặt trong series/parallel như contact:

```json
{"op":"compare","operator":"GT","in1":"Level","in2":{"type":"REAL","value":100.0}}
```

Có GT/GE/LT/LE/EQ/NE; REAL chỉ GT/GE/LT/LE. Kiểm tra gần bằng REAL bằng dải dung sai, không EQ/NE. Ví dụ các action dưới dùng BOOL `Enable` đã khai báo:

```json
{"kind":"move","src":"Raw","dst":"SavedRaw","condition":{"op":"contact","ref":"Enable","negated":false}}
```

```json
{"kind":"math","operator":"MUL","in1":"Level","in2":{"type":"REAL","value":0.5},"out":"HalfLevel","condition":{"op":"contact","ref":"Enable","negated":false}}
```

```json
{"kind":"convert","operator":"INT_TO_REAL","src":"Raw","dst":"RawReal","condition":{"op":"contact","ref":"Enable","negated":false}}
```

```json
{"kind":"limit","mn":{"type":"INT","value":0},"in":"Raw","mx":{"type":"INT","value":4000},"out":"ClampedRaw","condition":{"op":"contact","ref":"Enable","negated":false}}
```

Math: ADD/SUB/MUL/DIV. Convert: INT_TO_REAL, DINT_TO_REAL, REAL_TO_INT, REAL_TO_DINT, INT_TO_DINT. LIMIT chỉ INT/DINT; REAL clamp bằng move đầu tiên rồi compare+move cho hai biên. Giá trị được ghi ngay trong scan; nhiều rung ghi cùng biến số được phép, rung thực thi sau cùng thắng. EN FALSE giữ nguyên đích, kể cả phép tính có đích trùng nguồn. Không ghi input.

## Ngữ nghĩa cần giữ trong mẫu

- Mỗi so sánh REAL dùng 3 bit M tạm (DECMP), giải phóng sau mỗi rung: **tối đa 226 so sánh REAL trong một rung**. Validator từ chối rung vượt giới hạn; tách điều kiện sang bit trung gian ở rung trước nếu cần. So sánh INT/DINT không tốn bit tạm (S36).
- Không đặt tên biến bắt đầu bằng `__literal_`: mô hình kiểm thử dùng tiền tố này cho hằng số. Từ S36 mô hình tự tránh trùng, nhưng giữ quy ước để dễ đọc.
- INT/DINT ADD/SUB/MUL và kết quả DIV giữ phần thấp 16/32 bit (wrap). Chia nguyên cắt về 0. Exporter dành vùng tạm cho toàn bộ tích/thương+dư và chép phần kết quả về đích. Riêng MIN/-1 có nhánh xử lý wrap, vì DIV nguyên bản FX báo lỗi trường hợp này.
- REAL làm tròn float32 ở input, literal và mỗi phép. Không hỗ trợ NaN/Inf, tràn REAL hoặc subnormal/underflow; mô hình báo lỗi. Không coi phần sai khác do float32 là hysteresis vật lý.
- REAL→nguyên cắt về 0: FX INT/DINT, ST `DINT_TO_INT(TRUNC(x))` hoặc `TRUNC(x)`. CODESYS `REAL_TO_INT` làm tròn, không dùng thay thế. Giới hạn đầu vào bảo thủ: INT −32768..32767; DINT −2147483583..2147483583 theo trang 520. Chặn ngoài dải trước convert; ngoài dải không thuộc hợp đồng wrap của phép toán nguyên.
- Mọi DIV phải được bảo vệ khi mẫu số có thể bằng 0. INT/DINT dùng NE 0; REAL dùng nhánh `(den > eps) OR (den < -eps)`. Không dùng REAL NE. Validator không chứng minh điều kiện; cả mô hình ST và IL báo lỗi rõ nếu thực thi chia 0.
- LIMIT yêu cầu MN ≤ MX; mô hình báo lỗi khi đảo biên. EN FALSE không thực thi phép tính. Không dùng lệnh pulse P: analog được thực thi liên tục mỗi scan có EN.
- Numeric writable initial được IL nạp ở scan đầu bằng M8002; input do ảnh module cung cấp. Dù dùng địa chỉ D thuộc vùng latch mặc định, chương trình phải thực hiện cold-start theo profile; warm restart/multi-task nằm ngoài phạm vi.

## Test số và lệnh kiểm tra

```json
{
  "template":"my_analog_template",
  "scan_ms":100,
  "tolerance":0.0001,
  "invariants":["Level >= 0.0", "Level <= 100.0"],
  "cases":[{"name":"midpoint","steps":[
    {"in":{"Enable":true,"Raw":2000},"scans":2,
     "expect_each":{"ClampedRaw":2000,"Level":{"value":50.0,"tol":0.001}}}
  ]}]
}
```

INT/DINT so chính xác; REAL expected dùng **dung sai tuyệt đối** cấp file (mặc định 1e-4) hoặc `{value,tol}`. ST/IL đối chiếu mọi biến mọi scan bằng dung sai tương đối 1e-6 riêng biệt, không lấy tolerance của test để che lỗi exporter. Input bị bỏ qua ở step sau giữ ảnh trước. Invariant chỉ nhận Boolean, biến, số và so sánh an toàn; không hàm Python/eval.

Chạy `python tools/evaluate_templates.py --group <group> --only <folder> --no-report`. Với ba ví dụ: `--group 00_conformance --only analog_scale_int analog_compare_alarm analog_real_math`. `evaluate_ladder.py --no-report` kiểm schema/determinism và giữ các kiểm tra core; scan analog được chạy bởi **evaluate_templates**. Đặt `PYTHONIOENCODING=utf-8`, `PYTHONDONTWRITEBYTECODE=1`.

XSD: `powershell -ExecutionPolicy Bypass -File tools/evaluate_ladder_xml.ps1 -Folder <folder> -Expected <count> -ReportPath <report>`. XSD-valid không chứng minh ngữ nghĩa EN, overload, thư viện hoặc import của IDE; phải build và test target trước khi nâng mức xác nhận.

Nguồn và bảng ánh xạ chi tiết ở [CONVERSION_RULES.md](CONVERSION_RULES.md). Đọc đặc biệt trang PDF 519–520 (INT/DINT), 489 (DECMP), 277–282 (MUL/DIV), 663–665 (LIMIT) của `42ccf0ec3a21`. Siemens NORM_X/SCALE_X: `2858fe1bb0a9`, trang 92, 268–269.
