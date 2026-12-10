# Mitsubishi iQ-F/FX5 — DMOV

## 1\. Instruction identification

| Thuộc tính | Giá trị |
| --- | --- |
| Instruction ID | fx5\_dmov |
| Mnemonic | DMOV |
| Vendor | Mitsubishi |
| PLC family | iQ-F/FX5 |
| Category | data\_transfer |
| Languages | LD, ST, FBD |
| Source status | source\_checked |

Tài liệu gốc là *MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks)*, mã JY997D55801-AC.

**Nguồn** doc\_id=31932c6bc71b, pp. 405–406.

## 2\. Complete block signature

Cú pháp ST nguyên bản trong manual.

```
ENO:=DMOV(EN,s,d);
```

Các chân FBD/LD gồm EN, ENO, s, d.

| Operand | Direction | Data type | Ý nghĩa |
| --- | --- | --- | --- |
| EN | Input | BOOL | Execution condition |
| s | Input | ANY32 | Transfer source data or device number |
| d | Output | ANY32 | Transfer destination device number |
| ENO | Output | BOOL | Execution result |

Thông số toán hạng theo manual.

- s
  
  - Range \-2147483648 to +2147483647.
  - Data representation 32-bit signed binary.
  - Label type ANY32.
- d
  
  - Data representation 32-bit signed binary.
  - Label type ANY32.
  - Manual không ghi range riêng cho d.

**Nguồn** doc\_id=31932c6bc71b, p. 405.

## 3\. Supported CPU models

Manual liệt kê bốn CPU sau.

| CPU model | Supported |
| --- | --- |
| FX5S | Yes |
| FX5UJ | Yes |
| FX5U | Yes |
| FX5UC | Yes |

**Nguồn** doc\_id=31932c6bc71b, p. 405.

## 4\. Applicable device classes

Bảng Applicable devices trên trang 405 có các nhóm sau.

| Device class | Device |
| --- | --- |
| Bit | X, Y, M, L, SM, F, B, SB, S |
| Word | T, ST, C, D, W, SD, SW, R |
| Special | U□\\G□ |
| Index | Z |
| Double word | LC, LZ |
| Indirect specification | Indirect specification |
| Constants | K, H, E, $ |
| Other | Others |

**Giới hạn dữ liệu:** Bản trích xuất OCR không bảo toàn đầy đủ các dấu đánh dấu trong bảng cho s và d. Vì vậy chưa thể xác nhận chính xác toàn bộ ma trận tương thích.

Tuy nhiên, manual có các ví dụ trực tiếp xác nhận việc sử dụng:

- D — Data register.
- LC — Long counter.
- X — Input bit device.

Không nên diễn giải bảng OCR thành kết luận rằng DMOV chỉ hỗ trợ Bit devices.

**Nguồn** doc\_id=31932c6bc71b, pp. 35, 405–406.

## 5\. 32-bit storage constraints

Manual quy định cách lưu dữ liệu 32-bit như sau.

| Device type | Storage |
| --- | --- |
| Word device | 2 consecutive points |
| Long counter LC | 1 point |
| Long index register LZ | 1 point |
| Double word type label | 1 point |

Ví dụ:

- D0 sử dụng hai word D0 và D1.
- D10 sử dụng hai word liên tiếp.
- D30 sử dụng hai word liên tiếp.
- LC0 lưu dữ liệu 32-bit tại một điểm.

Sơ đồ xử lý trên trang 405 cũng thể hiện cặp (s) và (s)+1, tương ứng với (d) và (d)+1.

**Nguồn** doc\_id=31932c6bc71b, pp. 35, 405.

## 6\. Example addresses

### Example 1 — Bit device to word device

Manual minh họa lệnh DMOV với:

```
X10
 |
DMOV K1X0 D0
```

| Address | Device area | Vai trò |
| --- | --- | --- |
| X10 | Input | Execution condition |
| K1X0 | X bit device | Source |
| D0 | Data register | Destination |

D0 sử dụng hai word liên tiếp cho dữ liệu 32-bit.

Nguồn doc\_id=31932c6bc71b, p. 35.

### Example 2 — Long counter to data registers

Manual cung cấp ví dụ chương trình:

```
(Current value of LC0) → (D21, D20)
```

| Address | Device area | Vai trò |
| --- | --- | --- |
| LC0 | Long counter | Source |
| D21, D20 | Data register | Destination |

Đây là ví dụ trực tiếp trong phần Program example của DMOV.

Nguồn doc\_id=31932c6bc71b, p. 406.

### Example 3 — Structured record

Bản ghi MCP còn cung cấp minh họa LD:

```
X0 → DMOV D10 D30
```

| Address | Device area | Vai trò |
| --- | --- | --- |
| X0 | Input bit | Execution condition |
| D10 | Data register | Source |
| D30 | Data register | Destination |

Nguồn 20\_structured/instructions/mitsubishi\_fx5/fx5\_dmov.json.

## 7\. Verification status

| Verification level | Status |
| --- | --- |
| source\_checked | Confirmed |
| software\_checked | Not verified |
| IDE\_compiled | Not verified |
| simulated | Not verified |
| hardware\_tested | Not verified |

Bản ghi thư viện xác nhận đã đối chiếu chức năng, bảng toán hạng và ví dụ trong Mitsubishi manual. Chưa có bằng chứng biên dịch bằng GX Works3 hoặc thử nghiệm PLC thực tế.

## 8\. Source references

Tài liệu được sử dụng xuyên suốt là doc\_id=31932c6bc71b.

| PDF page | Nội dung |
| --- | --- |
| 35 | 32-bit storage constraints và ví dụ K1X0, D0 |
| 405 | DMOV signature, operands, CPU models, applicable devices |
| 406 | Program example LC0 → D21, D20 |

**Ghi chú truy xuất MCP:** list\_sources gặp lỗi KeyError: 'groups' tại tools/mcp\_server.py:187. Lệnh get\_instruction với mnemonic=DMOV, family=FX5 đã thực thi thành công và trả về đúng record fx5\_dmov.