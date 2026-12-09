(* CODESYS Standard; FX3U là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
Hiểu dải 0..1000 là dải đầu vào BaseFlow như khai báo trong đề; Dose tối đa 2000, vẫn trong INT. Hai nhánh ghi Dose loại trừ nhau.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 42ccf0ec3a21 tr.277-277, 42ccf0ec3a21 tr.656-657, 63b123cc9026 tr.27-27, 63b123cc9026 tr.26-26, 63b123cc9026 tr.28-28, 22256a8f4e25 tr.2541-2549, 22256a8f4e25 tr.2549-2551, 22256a8f4e25 tr.2551-2570, 42ccf0ec3a21 tr.90-105, 42ccf0ec3a21 tr.133-134, 42ccf0ec3a21 tr.185-204, 42ccf0ec3a21 tr.489-492, 42ccf0ec3a21 tr.507-510, 42ccf0ec3a21 tr.827-827, 42ccf0ec3a21 tr.867-867, 2858fe1bb0a9 tr.81-95, 2858fe1bb0a9 tr.201-220, 31932c6bc71b tr.55-56, 31932c6bc71b tr.138-140, 63b123cc9026 tr.40-41, 2858fe1bb0a9 tr.196-200, 2858fe1bb0a9 tr.227-229
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce13_ratio_dose_limit
VAR
    Enable : BOOL := FALSE;
    Valid : BOOL := FALSE;
    BaseFlow : INT := INT#0;
    Dose : INT := INT#0;
    BadSignal : BOOL := FALSE;
    RangeOK : BOOL := FALSE;
END_VAR
RangeOK := (Valid AND (BaseFlow >= INT#0) AND (BaseFlow <= INT#1000));
BadSignal := (Enable AND NOT RangeOK);
IF (Enable AND RangeOK) THEN Dose := LINT_TO_INT((INT_TO_LINT(BaseFlow) * INT_TO_LINT(INT#2))); END_IF;
IF (NOT Enable OR NOT RangeOK) THEN Dose := INT#0; END_IF;
END_PROGRAM
