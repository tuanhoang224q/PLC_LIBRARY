## 1\. Thông tin lệnh

| Thuộc tính | Giá trị |
| --- | --- |
| Instruction ID | fx5\_dmov |
| Mnemonic | DMOV |
| Vendor | Mitsubishi |
| PLC Family | MELSEC iQ-F / FX5 |
| Category | data\_transfer |
| Chức năng | Sao chép dữ liệu nhị phân 32-bit từ nguồn s đến đích d |
| Ngôn ngữ | LD, ST, FBD |
| Manual | JY997D55801-AC |

Nguồn 31932c6bc71b, tr. 405–406.

## 2\. Block signature

Lệnh có hai dạng DMOV và DMOVP.

**FBD/LD**

```
       EN
        |
    +-------+
s --|       |-- ENO
    | DMOV  |
d --|       |
    +-------+
```

**Structured Text**

```
ENO := DMOV(EN, s, d);
ENO := DMOVP(EN, s, d);
```

## 3\. Chi tiết operands

| Operand | Direction | Data type | Ý nghĩa |
| --- | --- | --- | --- |
| EN | IN | BOOL | Điều kiện thực thi |
| s | IN | ANY32 | Dữ liệu hoặc địa chỉ nguồn |
| d | OUT | ANY32 | Địa chỉ đích |
| ENO | OUT | BOOL | Kết quả thực thi |

Chi tiết kiểu dữ liệu theo manual.

- s: 32-bit signed binary.
- Phạm vi giá trị nguồn từ -2147483648 đến +2147483647.
- d: 32-bit signed binary, dùng xác định thiết bị đích.
- EN, ENO: Bit / BOOL.

Nguồn 31932c6bc71b, tr. 405.

## 4\. CPU được hỗ trợ

Manual liệt kê bốn dòng CPU.

| CPU |
| --- |
| FX5S |
| FX5UJ |
| FX5U |
| FX5UC |

Nguồn 31932c6bc71b, tr. 405.

## 5\. Applicable device classes

Các ví dụ xác nhận những vùng thiết bị sau.

| Device | Phân loại | Vai trò |
| --- | --- | --- |
| X | Bit device | Điều kiện thực thi |
| D | Word device | Nguồn và đích dữ liệu |
| LC | Long counter / 32-bit device | Nguồn dữ liệu |

Manual có bảng phân loại thiết bị gồm Bit, Word, Double word, Indirect specification, Constant và Others.

Lưu ý rằng các ký hiệu đánh dấu trong bảng DMOV tại trang 405 bị lỗi khi trích xuất văn bản. Vì vậy, chưa thể xác nhận đầy đủ danh sách thiết bị hợp lệ riêng cho từng operand. Các vùng D và LC được xác nhận trực tiếp qua ví dụ trong manual.

Nguồn 31932c6bc71b, tr. 21, 405–406.

## 6\. Ràng buộc lưu trữ 32-bit

Đây là điểm quan trọng khi sử dụng DMOV.

Một giá trị 32-bit chiếm hai word liên tiếp.

```
Source:
    (s)       16 bit
    (s) + 1   16 bit

Destination:
    (d)       16 bit
    (d) + 1   16 bit
```

Các yêu cầu:

- Dành hai word cho mỗi operand nguồn và đích.
- Dữ liệu được chuyển là 32-bit binary.
- Có thể dùng để chuyển kết quả của instruction tạo ra dữ liệu 32-bit.
- Có thể chuyển giá trị số 32-bit hoặc dữ liệu từ thiết bị 32-bit.

Nguồn 31932c6bc71b, tr. 405–406.

## 7\. Ví dụ địa chỉ

### Ví dụ 1 — Data Register

Repository ghi nhận ví dụ LD:

```
X0 ───────── DMOV D10 D30
```

| Địa chỉ | Device area | Chức năng |
| --- | --- | --- |
| X0 | Input relay | Điều kiện thực thi |
| D10 | Data register | Nguồn |
| D30 | Data register | Đích |

Vì DMOV truyền 32-bit, vùng dữ liệu sử dụng hai word liên tiếp ở mỗi đầu.

- Source: D10, D11.
- Destination: D30, D31.

### Ví dụ 2 — Long Counter

Manual đưa ra ví dụ chuyển giá trị hiện tại của LC0 sang vùng D.

```
(Current value of LC0) → (D21, D20)
```

| Địa chỉ | Device area |
| --- | --- |
| LC0 | Long counter |
| D20 | Data register |
| D21 | Data register |

Nguồn 31932c6bc71b, tr. 406.

* * *

## 8\. Nguồn tài liệu

| Document ID | PDF pages | Nội dung |
| --- | --: | --- |
| 31932c6bc71b | 21 | Device classification legend |
| 31932c6bc71b | 405 | DMOV instruction, operands, CPU, device table |
| 31932c6bc71b | 406 | Program example và 32-bit transfer |

**Trạng thái xác minh**

- MCP get\_instruction trả về một bản ghi fx5\_dmov.
- Đã đối chiếu manual Mitsubishi JY997D55801-AC.
- Chưa biên dịch trong GX Works3.
- Chưa chạy thử trên PLC thực tế.
- MCP list\_sources gặp lỗi KeyError: 'groups' trong phần tổng hợp templates. Lệnh tra cứu DMOV vẫn thực hiện thành công.