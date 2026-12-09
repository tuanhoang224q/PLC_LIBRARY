# Ghi chú tích hợp hãng – recipe_edit_validate

Tầng tích hợp HMI phải duy trì bộ dữ liệu sửa và tín hiệu xác nhận hai chiều. Khi `ReadDone` lên một scan, HMI có thể chép `Buffer_Temp`, `Buffer_MixTime`, `Buffer_Speed` vào ba tag `Edit_*` tương ứng. Sau khi người vận hành chỉnh sửa, HMI chỉ phát cạnh `SaveReq` khi dữ liệu đã ổn định. Điều kiện quyền `EditEnable` phải được xác thực tại HMI và trong chính sách truy cập của hệ thống.

## Mitsubishi FX3U

Ánh xạ minh họa dùng D0–D16 cho giao diện và D512–D529 cho các bộ recipe. Bảng vùng nhớ trong `doc_id=42ccf0ec3a21`, tr. 91, 133–135 nêu D0–D199 thông thường, D200–D511 latch cấu hình được và D512–D7999 latch cố định có yêu cầu pin để giữ giá trị. Các tham số latch và pin cần được kiểm theo CPU thực tế (`42ccf0ec3a21`, tr. 46–47, 135). Phần `initial` của mẫu IR là khởi tạo lạnh, vì vậy chương trình chạy thật phải bổ sung cờ khởi tạo lần đầu và tránh ghi đè vùng D đã giữ recipe sau restart.

Chỉ số `V/Z` dùng để điều chỉnh địa chỉ thiết bị qua giá trị index (`42ccf0ec3a21`, tr. 151). Lệnh `BMOV` chép khối word, với kiểu nguồn, đích và số lượng được tài liệu hóa tại `42ccf0ec3a21`, tr. 258–260. Thanh ghi file `R` và chế độ sử dụng file register được mô tả tại `42ccf0ec3a21`, tr. 91, 138–140. Có thể tổ chức mỗi record thành sáu word, dùng offset `(RecipeNo - 1) * 6` trong index sau khi kiểm tra 1–3, rồi dùng `BMOV` để đọc/ghi record. Khi ghi phải kiểm đủ quyền, trạng thái máy và cả ba giới hạn trước lệnh chuyển khối. Logic IR xuất hiện dưới dạng các nhánh `EQ` và `MOVE`, nên việc chuyển sang index/`BMOV` cần kiểm tra kích thước word và offset trên GX Works trước khi dùng.

Ba dữ liệu `Edit_*` gồm một `DINT` hai word. Không được ghi một phần record khi giá trị khác bị lỗi. Nếu dự án dùng file register `R` cho kho công thức, cần thiết kế riêng cơ chế chép từ R sang D và ngược lại theo cấu hình CPU (`42ccf0ec3a21`, tr. 138–140, 258–260).

## Mitsubishi FX5

Lệnh chuyển khối `BMOV(P)` với toán hạng nguồn `s`, đích `d`, số lượng `n` được mô tả tại `doc_id=31932c6bc71b`, tr. 413. Tài liệu cũng mô tả quản lý index register `Z` và `ZPUSH/ZPOP` tại `31932c6bc71b`, tr. 742–744. Có thể bố trí mảng record kiểu nhãn trong chương trình FX5 rồi tạo lớp chuyển dữ liệu khi lệnh đọc/lưu đã vượt kiểm tra. Cần xác minh cách biểu diễn `DINT` và cấu hình vùng dữ liệu được giữ trên CPU đích. **Chưa có nguồn trong kho** cho cấu hình latch của model FX5 được sử dụng ở sa bàn này, nên không áp dụng máy móc dải latch của FX3U.

## Siemens S7-1200

Định nghĩa `Recipe` là một PLC data type gồm `Temp : INT`, `MixTime : DINT`, `Speed : INT`, dùng mảng recipe trong DB và active recipe DB cho dữ liệu được chọn. Hướng dẫn recipe và chuyển record được ghi trong `doc_id=2858fe1bb0a9`, tr. 444–452. Để sửa, HMI nhận giá trị đọc vào bộ đệm, giữ quyền truy cập, ghi trả record khi `SaveDone` hợp lệ rồi đồng bộ với cơ chế lưu được chọn.

`READ_DBL` đọc dữ liệu DB từ load memory sang work memory và `WRIT_DBL` ghi dữ liệu DB, với tín hiệu trạng thái để giám sát hoàn tất, theo `2858fe1bb0a9`, tr. 482–483. `RecipeExport` có cơ chế xuất recipe ra CSV (`2858fe1bb0a9`, tr. 448). Tầng adapter phải chờ trạng thái thành công/thất bại của các thao tác có thời gian kéo dài trước khi xác nhận giao dịch với HMI. Xung `SaveDone` của mẫu IR chỉ báo lệnh `MOVE` nội bộ trong một scan.

DB và tag có thể đặt thuộc tính Retain theo loại khối và cấu hình, vùng nhớ retentive có giới hạn (`2858fe1bb0a9`, tr. 62, 82). `WRIT_DBL` dùng để lưu recipe ít thay đổi và cần chú ý giới hạn số lần ghi bộ nhớ flash (`2858fe1bb0a9`, tr. 484). Với recipe cần giữ qua mất điện, phải xác định rõ vị trí lưu, sự kiện xác nhận đã ghi bền vững và khôi phục sau restart.

## CODESYS / IEC 61131-3

IEC mô tả `STRUCT` và `ARRAY` trong khai báo kiểu (`doc_id=63b123cc9026`, tr. 11–12), đồng thời khai báo `RETAIN` tại tr. 15. Trên runtime CODESYS hỗ trợ các kiểu này, có thể lưu trực tiếp mảng `ARRAY[1..3] OF TRecipe`, kiểm tra giới hạn với bản ghi tạm rồi sao chép cả record khi hợp lệ. Ví dụ tầng tích hợp ngoài IR:

```iecst
TYPE TRecipe :
STRUCT
    Temp : INT;
    MixTime : DINT;
    Speed : INT;
END_STRUCT
END_TYPE

VAR_GLOBAL RETAIN
    Recipes : ARRAY[1..3] OF TRecipe;
END_VAR
```

Hiệu lực của thuộc tính `RETAIN`, thao tác khởi tạo và lưu xuyên nguồn phụ thuộc runtime/target đã chọn. IR nguồn vẫn theo `cold_nonretentive` và biểu diễn ba record bằng biến rời để bảo đảm xuất được sang các nền tảng.

## Veichi VC

Tài liệu VC có hướng dẫn `BMOV` truyền dữ liệu theo khối (`doc_id=8d9225e42bea`, tr. 105). Nếu áp dụng trên VC, bộ chuyển dữ liệu phải kiểm hợp lệ chỉ số và toàn bộ tham số trước khi chép record vào vùng giữ. **Chưa có nguồn trong kho** xác nhận chính xác vùng latch/retentive và chính sách pin/flash cho model VC đang dùng, cần kiểm chứng từ tài liệu của thiết bị đó.
