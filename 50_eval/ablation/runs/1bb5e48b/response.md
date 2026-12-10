## 1\. Định danh lệnh

| Thuộc tính | Giá trị |
| --- | --- |
| Instruction ID | fx5\_dmov |
| Mnemonic | DMOV |
| Vendor | Mitsubishi |
| Family | iQ-F/FX5 |
| Category | data\_transfer |
| Chức năng | Sao chép dữ liệu nhị phân 32-bit từ nguồn (s) sang đích (d) |
| Ngôn ngữ | LD, ST, FBD |

Nguồn 31932c6bc71b, pp. 405–406.

## 2\. Block signature

Chữ ký ST chính xác theo manual.

```
ENO := DMOV(EN, s, d);
```

Trong đó

- EN là điều kiện thực thi.
- s là toán hạng nguồn.
- d là toán hạng đích.
- ENO là kết quả thực thi.

## 3\. Chi tiết operands

| Operand | Direction | Data type | Mô tả |
| --- | --- | --- | --- |
| EN | IN | BOOL | Execution condition |
| s | IN | ANY32 | Transfer source data or device number |
| d | OUT | ANY32 | Transfer destination device number |
| ENO | OUT | BOOL | Execution result |

### Kiểu dữ liệu và giới hạn

- s sử dụng 32-bit signed binary.
- Phạm vi giá trị nguồn từ \-2147483648 đến +2147483647.
- d cũng sử dụng 32-bit signed binary.
- Mỗi toán hạng nguồn và đích cần hai word liên tiếp.
- ANY32 hỗ trợ dữ liệu double-word signed, double-word unsigned/bit string 32-bit và dữ liệu thời gian theo định nghĩa kiểu dữ liệu của manual.

Nguồn 31932c6bc71b, pp. 27, 29, 405–406.

## 4\. Supported CPU models

Manual xác nhận bốn dòng CPU sau.

| CPU model | Supported |
| --- | --- |
| FX5S | Yes |
| FX5UJ | Yes |
| FX5U | Yes |
| FX5UC | Yes |

Nguồn 31932c6bc71b, p. 405.

## 5\. Applicable device classes

Bảng Applicable devices trên trang 405 liệt kê các nhóm thiết bị sau.

| Device class | Device |
| --- | --- |
| Bit devices | X, Y, M, L, SM, F, B, SB, S |
| Word devices | T, ST, C, D, W, SD, SW, R |
| Special module | U\\G |
| Index register | Z |
| Long counter | LC |
| Long index register | LZ |
| Indirect specification | Có nhóm riêng |
| Constants | K, H, E, $ |
| Others | Có nhóm riêng |

**Lưu ý về mức độ xác minh**

Bản trích xuất PDF hiện chuyển một số ký hiệu trong ma trận Applicable devices thành ký tự đặc biệt (, ). Vì vậy chưa thể xác nhận chính xác từng ô cho phép hoặc không cho phép đối với từng operand.

Bảng định nghĩa ANY32 trên trang 27 xác nhận các dạng biểu diễn double-word gồm

- Word device.
- Double-word device.
- Digit specification of bit devices từ K1 đến K8.
- Decimal constant.
- Hexadecimal constant.

Đối với d, manual xác định đây là địa chỉ thiết bị đích.

Nguồn 31932c6bc71b, pp. 27, 405.

## 6\. Example addresses

Ví dụ chính thức trong bản ghi MCP.

**Ladder**

```
X0 ───── DMOV D10 D30
```

**Structured Text**

```
eno_result := DMOV(X0, D10, D30);
```

Phân tích địa chỉ

| Address | Device area | Vai trò |
| --- | --- | --- |
| X0 | Bit device | Điều kiện EN |
| D10 | Word device | Nguồn s |
| D11 | Word device | Word thứ hai của nguồn |
| D30 | Word device | Đích d |
| D31 | Word device | Word thứ hai của đích |

Do đây là phép truyền dữ liệu 32-bit, mỗi vùng D cần hai word liên tiếp.

Manual còn có ví dụ chuyển giá trị hiện tại của LC0 vào cặp D21, D20.

Nguồn 31932c6bc71b, pp. 405–406.

## 7\. Trạng thái xác minh

MCP get\_instruction trả về

```
{
  "id": "fx5_dmov",
  "mnemonic": "DMOV",
  "family": "iQ-F/FX5",
  "verification": {
    "status": "source_checked"
  }
}
```

Các giới hạn môi trường trong lần tra cứu này

- map\_address chưa có bảng vùng nhớ Mitsubishi iQ-F/FX5. Phân loại X0 và D10/D30 được lấy từ manual.
- search\_manual chưa chạy được vì thiếu 60\_index/library.db.
- Claude cần chạy lại bước FTS bằng python tools/index\_library.py --session Sxx --rebuild nếu cần mở rộng tra cứu. Lần này đã sử dụng bản trích xuất nguồn làm phương án dự phòng.
- Chưa biên dịch trong GX Works3 hoặc thử nghiệm trên PLC thật.

## 8\. Sources

**Tài liệu chính**

- Document ID 31932c6bc71b
- MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks).
- Manual number JY997D55801-AC.
- PDF pages **405–406** — DMOV instruction, operands, CPU models, applicable devices và examples.
- PDF pages **27, 29** — định nghĩa double-word và ANY32.

**Kết luận:** Instruction ID chính xác là fx5\_dmov, mnemonic DMOV, thuộc Mitsubishi iQ-F/FX5. Các CPU được manual xác nhận là FX5S, FX5UJ, FX5U và FX5UC.