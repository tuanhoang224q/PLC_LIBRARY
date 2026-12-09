# Ghi chú tích hợp hãng – recipe_select_load

Các khối dưới đây là **phương án ghép ứng dụng** với chương trình Ladder-IR. Chỉ tín hiệu và quy tắc một scan của mẫu được mô phỏng. Lệnh ghép hãng phải được biên dịch, thử trên CPU và kiểm tra nguồn dự phòng ở dự án thực.

## Mitsubishi FX3U

`bindings.mitsubishi_fx3u` dùng D0, D2, D4–D5, D6, D8 và vùng D512–D535 cho giá trị công thức. Theo `doc_id=42ccf0ec3a21`, tr. 91 và 133, D0–D199 là vùng thường, D200–D511 là latch có thể đổi bằng tham số, D512–D7999 là latch cố định dùng nguồn pin. Giữ công thức ngoài phạm vi chương trình ví dụ tại D512 trở lên là phương án tương thích địa chỉ, nhưng **giá trị thực sự giữ qua mất nguồn còn phụ thuộc pin, cấu hình và chính sách khởi tạo** (`42ccf0ec3a21`, tr. 46–47, 91, 135). `initial` trong code sinh thực hiện cold start và có thể ghi đè vùng D latch khi bắt đầu chạy; cần thay cơ chế nạp mặc định khi áp dụng lưu recipe dài hạn.

Thanh ghi chỉ số `V/Z` cho phép đổi số thiết bị trong toán hạng theo giá trị index (`42ccf0ec3a21`, tr. 151). `BMOV` chép một khối word, bản FX3U mô tả nguồn/đích, số điểm tối đa và hỗ trợ `R`/index trong bảng toán hạng (`42ccf0ec3a21`, tr. 258–260). Thanh ghi mở rộng `R0–R32767` có lưu bằng pin và file register dùng tham số trong D1000 trở lên (`42ccf0ec3a21`, tr. 91, 133, 138–140). Không coi `R` là một địa chỉ D trống, phải dự kiến cách đọc/ghi giữa RAM và vùng file register đúng cấu hình CPU/cassette (`42ccf0ec3a21`, tr. 138–140).

Ví dụ chuyển sang adapter FX3U có thể bố trí mỗi recipe thành khối sáu word như bảng trong README, tính offset `(RecipeNo - 1) * 6` trong `Z`, kiểm tra 1–4 và `MachineRunning` trước khi dùng `BMOV` vào vùng staging, rồi chuyển word riêng về `Act*`. Không thực thi chỉ số ngoài dải. Bốn nhánh `EQ` + `MOV/DMOV` mà exporter sinh đã thể hiện hành vi ứng dụng, không yêu cầu dùng index. Cơ chế offset và quyền của toán hạng cần xác nhận lại trên đúng FX3U và GX Works trước khi thay các nhánh bằng `BMOV` (`42ccf0ec3a21`, tr. 151, 258–260).

## Mitsubishi FX5

FX5 hỗ trợ truyền khối dữ liệu 16 bit `BMOV(P)` với toán hạng `s`, `d`, `n` (`doc_id=31932c6bc71b`, tr. 413). Tài liệu FX5 có vận hành index register `Z` và long index register với cơ chế lưu/khôi phục `ZPUSH/ZPOP` (`31932c6bc71b`, tr. 742–744). Khi dùng FX5, khai báo nhãn dữ liệu recipe trên CPU đích và kiểm tra kiểu, cách bố trí word, vùng nhớ giữ dữ liệu cùng quy trình khởi tạo trong dự án GX Works3. Dải D, cờ và thông số lưu không được sao chép nguyên từ FX3U. Trang tài liệu đã tra ở đây chưa đủ để khẳng định vùng latch cụ thể của cấu hình FX5: **chưa có nguồn trong kho cho cấu hình latch của CPU FX5 đang dùng**.

## Siemens S7-1200

Một recipe record có thể là PLC data type chứa ba trường, nhiều record nằm trong mảng của recipe DB và record đang hoạt động nằm trong active recipe DB. Cấu trúc cùng thao tác chuyển vào active recipe được mô tả tại `doc_id=2858fe1bb0a9`, tr. 444–446, 452. `READ_DBL` chuyển dữ liệu từ DB trong load memory sang active DB trong work memory; `WRIT_DBL` ghi lại qua interface block, và `RecipeExport` xuất các record thành CSV (`2858fe1bb0a9`, tr. 444, 448, 482–483).

Tầng tích hợp nên kiểm tra `MachineRunning`, `RecipeNo` và cạnh `LoadReq` trước khi yêu cầu đọc record từ DB. Nếu dùng `READ_DBL` bất đồng bộ, giữ trạng thái giao dịch đến khi có kết quả `busy/done/error` trước khi phát xác nhận tới HMI; `LoadDone` của mẫu IR chỉ là xung hoàn thành chép nội bộ trong một scan. Các chân trạng thái của lệnh DB được mô tả tại `2858fe1bb0a9`, tr. 482–483. Các tag trong DB có thể đặt `Retain` theo cấu hình, giá trị qua warm restart phụ thuộc thuộc tính retentive, dung lượng và loại khối (`2858fe1bb0a9`, tr. 62, 82). `WRIT_DBL` còn được mô tả như cách lưu recipe ít thay đổi, nhưng cần giới hạn số lần ghi để tránh hao mòn flash (`2858fe1bb0a9`, tr. 484).

## CODESYS / IEC 61131-3

IEC mô tả khai báo dữ liệu cấu trúc bằng `STRUCT` và mảng bằng `ARRAY` trong `TYPE ... END_TYPE` (`doc_id=63b123cc9026`, tr. 11–12). Có thể khai báo đối tượng `ARRAY[1..4] OF TRecipe` với `Temp : INT`, `MixTime : DINT`, `Speed : INT`, rồi chép bản ghi được chọn vào các biến hoạt động. `RETAIN` là thuộc tính lưu giá trị khi môi trường thực thi hỗ trợ (`63b123cc9026`, tr. 15). Ví dụ kiểu dữ liệu tại tầng tích hợp:

```iecst
TYPE TRecipe :
STRUCT
    Temp : INT;
    MixTime : DINT;
    Speed : INT;
END_STRUCT
END_TYPE

VAR_GLOBAL RETAIN
    Recipes : ARRAY[1..4] OF TRecipe;
END_VAR
```

Hành vi khởi tạo cold start và lưu xuyên nguồn phải đối chiếu với runtime/target đã chọn, vì hợp đồng IR là `cold_nonretentive`. Các cấu trúc trên là cách triển khai ngoài IR, không sửa vào mã sinh.

## Veichi VC

Tài liệu VC mô tả `BMOV` chuyển khối trong nhóm lệnh truyền dữ liệu (`doc_id=8d9225e42bea`, tr. 105). Có thể dùng để sao chép record đã kiểm tra chỉ số tại tầng triển khai. Chưa có nguồn trong kho xác nhận vùng nhớ latch cụ thể và tuổi thọ lưu recipe cho model VC được chọn, nên cần kiểm tra manual thiết bị trước khi triển khai lưu lâu dài.
