# Mitsubishi iQ-F / FX5 — DMOV

## 1\. Instruction identification

| Thuộc tính | Giá trị |
| --- | --- |
| Instruction ID | fx5\_dmov |
| Mnemonic | DMOV |
| Vendor | Mitsubishi |
| Family | iQ-F / FX5 |
| Category | data\_transfer |
| Chức năng | Sao chép dữ liệu nhị phân 32-bit từ nguồn (s) đến đích (d) |
| Programming languages | LD, ST, FBD |
| Verification | source\_checked |

Nguồn 31932c6bc71b, pp. 405–406.

## 2\. Complete block signature

Manual cung cấp chữ ký ST và sơ đồ chân FBD/LD.

**Structured Text**

```
ENO := DMOV(EN, s, d);
```

**FBD / LD**

```
       DMOV
 EN ---------- ENO
 s  ---------- 
 d  ----------
```

Có thêm biến thể DMOVP, thực hiện theo cơ chế xung cạnh.

Nguồn 31932c6bc71b, p. 405.

## 3\. Operand definitions

| Operand | Direction | Data type | Description |
| --- | --- | --- | --- |
| EN | Input | BOOL | Execution condition |
| s | Input | ANY32 | Transfer source data or source device |
| d | Output | ANY32 | Destination device |
| ENO | Output | BOOL | Execution result |

Phạm vi dữ liệu của s là -2147483648 đến +2147483647 theo bảng operand.

Nguồn 31932c6bc71b, p. 405.

## 4\. Supported CPU models

Manual liệt kê bốn model.

- FX5S
- FX5UJ
- FX5U
- FX5UC

Nguồn 31932c6bc71b, p. 405.

Firmware applicability cụ thể không được ghi trong phần DMOV đã truy xuất.

## 5\. Applicable device classes

Manual chia thiết bị thành các nhóm sau.

| Device class | Devices |
| --- | --- |
| Bit devices | X, Y, M, L, SM, F, B, SB, S |
| Word devices | T, ST, C, D, W, SD, SW, R |
| Module devices | U\\G |
| Index registers | Z |
| Long counter | LC |
| Long index register | LZ |
| Constants | K, H, E |

Lưu ý: bảng applicability trong bản trích xuất văn bản bị mất một phần ký hiệu đánh dấu hỗ trợ. Vì vậy, chưa thể xác nhận độc lập toàn bộ khả năng sử dụng từng thiết bị cho từng operand.

Nguồn 31932c6bc71b, pp. 405–406.

## 6\. 32-bit storage constraints

Quy tắc lưu trữ 32-bit của Mitsubishi FX5.

| Device type | Storage |
| --- | --- |
| Word device | 2 consecutive word points |
| Long counter LC | 1 point |
| Long index register LZ | 1 point |
| Double-word label | 1 label |

Ví dụ với word device:

```
D10 = Lower 16 bits
D11 = Upper 16 bits
```

Khi sử dụng DMOV, phải dành đủ hai word cho vùng nguồn và vùng đích nếu sử dụng word devices.

Nguồn 31932c6bc71b, pp. 35–36.

## 7\. Examples from Mitsubishi manual

### Example 1 — X0 to D0

```
X10 ─────── DMOV K1X0 D0
```

- X10 thuộc vùng input relay.
- K1X0 thuộc vùng bit device X, sử dụng digit specification.
- D0 thuộc vùng data register.
- Kết quả 32-bit chiếm D0 và D1.

Nguồn 31932c6bc71b, p. 35.

### Example 2 — D10 to D30

```
X0 ─────── DMOV D10 D30
```

| Address | Device area |
| --- | --- |
| X0 | Input relay |
| D10 | Data register |
| D11 | Data register |
| D30 | Data register |
| D31 | Data register |

Đây là ví dụ được lưu trong structured instruction record.

Nguồn 31932c6bc71b, p. 405.

### Example 3 — LC0 to D20

Manual đưa ví dụ chuyển giá trị hiện tại của LC0 sang D21:D20.

```
(Current value of LC0) → (D21, D20)
```

- LC0 thuộc vùng Long Counter.
- D20 và D21 thuộc vùng Data Register.

Nguồn 31932c6bc71b, p. 406.

* * *

## 8\. Source references

| Document ID | Manual | PDF pages |
| --- | --- | --- |
| 31932c6bc71b | MELSEC iQ-F FX5 Programming Manual (Instructions, Standard Functions/Function Blocks) | 35–36 |
| 31932c6bc71b | Same manual, DMOV instruction reference | 405–406 |

**Kết luận:** Instruction cần tra cứu là fx5\_dmov, mnemonic DMOV, thuộc Mitsubishi iQ-F/FX5. Lệnh chuyển dữ liệu nhị phân 32-bit, hỗ trợ FX5S, FX5UJ, FX5U và FX5UC. Cần đảm bảo đủ hai word khi sử dụng word devices.