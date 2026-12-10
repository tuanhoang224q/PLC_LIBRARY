## 1\. Định danh lệnh

| Thuộc tính | Giá trị |
| --- | --- |
| Instruction ID | fx5\_dmov |
| Mnemonic | DMOV |
| Vendor | Mitsubishi |
| Family | iQ-F/FX5 |
| Category | data\_transfer |
| Chức năng | Sao chép dữ liệu nhị phân 32-bit từ nguồn s sang đích d |
| Ngôn ngữ | LD, ST, FBD |

**CPU được hỗ trợ**

- FX5S
- FX5UJ
- FX5U
- FX5UC

Nguồn 31932c6bc71b, trang 405.

## 2\. Block signature

Cú pháp Structured Text theo manual.

```
ENO := DMOV(EN, s, d);
```

Sơ đồ chân FBD/LD.

```
       ┌─────────────┐
EN ────┤ EN       ENO├──── ENO
s  ────┤ s           │
d  ────┤ d           │
       └─────────────┘
```

### Chi tiết operands

| Operand | Direction | Data type | Ý nghĩa |
| --- | --- | --- | --- |
| EN | IN | BOOL | Điều kiện thực thi |
| s | IN | ANY32 | Giá trị hoặc vùng dữ liệu nguồn |
| d | OUT | ANY32 | Vùng dữ liệu đích |
| ENO | OUT | BOOL | Kết quả thực thi |

Kiểu dữ liệu của s và d là **32-bit signed binary**.

Phạm vi giá trị nguồn được ghi trong manual.

```
-2147483648 to +2147483647
```

Nguồn 31932c6bc71b, trang 405.

## 3\. Applicable device classes

Manual phân nhóm thiết bị như sau.

| Device class | Các thiết bị |
| --- | --- |
| Bit | X, Y, M, L, SM, F, B, SB, S |
| Word | T, ST, C, D, W, SD, SW, R |
| Additional | U□\\G□, Z, LC, LZ |
| Constant | K, H |
| Others | E, $ |

Lưu ý khi đọc bảng áp dụng thiết bị.

- Hàng (s) có ký hiệu  tại nhóm Bit và  tại nhóm Constant.
- Hàng (d) có ký hiệu  tại nhóm Bit.
- Bản trích xuất văn bản không giải mã được chú giải của hai ký hiệu này. Vì vậy chưa thể kết luận chính xác ý nghĩa cho phép hoặc hạn chế của từng ô.

Các trường hợp được xác nhận trực tiếp bằng ví dụ trong manual.

- D — Data Register, dùng làm nguồn và đích.
- LC — Long Counter, dùng làm nguồn.

Nguồn 31932c6bc71b, trang 405–406.

## 4\. Ràng buộc lưu trữ 32-bit

Đây là điểm quan trọng khi sử dụng DMOV.

Mỗi toán hạng nguồn và đích cần **2 word liên tiếp**, mỗi word có 16 bit.

```
Source:
    (s)+1    16 bit
    (s)      16 bit

Destination:
    (d)+1    16 bit
    (d)      16 bit
```

Ví dụ DMOV D10 D30.

| Vùng | Địa chỉ | Chức năng |
| --- | --- | --- |
| Source | D10 | Word thứ nhất |
| Source | D11 | Word thứ hai |
| Destination | D30 | Word thứ nhất |
| Destination | D31 | Word thứ hai |

Không được chỉ dành một thanh ghi D cho mỗi toán hạng 32-bit.

Nguồn 31932c6bc71b, trang 405.

## 5\. Ví dụ trong manual

### Ví dụ 1 — Ladder

```
X0 ───────── DMOV D10 D30
```

| Địa chỉ | Device area | Chức năng |
| --- | --- | --- |
| X0 | Input Relay | Điều kiện thực thi EN |
| D10 | Data Register | Nguồn 32-bit |
| D11 | Data Register | Word tiếp theo của nguồn |
| D30 | Data Register | Đích 32-bit |
| D31 | Data Register | Word tiếp theo của đích |

### Ví dụ 2 — Long Counter

Manual trang 406 đưa ví dụ.

```
(Current value of LC0) → (D21, D20)
```

Trong đó:

- LC0 là Long Counter.
- D21, D20 là hai Data Register nhận dữ liệu 32-bit.

Manual cũng yêu cầu sử dụng DMOV khi chuyển kết quả của những phép toán có kết quả 32-bit, chẳng hạn MUL.

Nguồn 31932c6bc71b, trang 406.

* * *

## 6\. Nguồn tài liệu

**Document ID**

31932c6bc71b

**Tên tài liệu**

MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks)

**Manual number**

JY997D55801-AC

**Trang PDF**

- Trang 405 — Instruction signature, operands, data types, applicable devices.
- Trang 406 — Program example và chuyển dữ liệu từ LC0 sang D21, D20.

**Verification status** — source\_checked.

Thông tin đã được đối chiếu với manual. Chưa xác nhận bằng biên dịch GX Works3 hoặc chạy PLC thật.

**Ghi chú truy xuất:** MCP get\_instruction trả về thành công bản ghi fx5\_dmov. MCP list\_sources gặp lỗi KeyError: 'groups' trong phần truy xuất templates. Bản ghi DMOV vẫn được đối chiếu trực tiếp với tài liệu nguồn.