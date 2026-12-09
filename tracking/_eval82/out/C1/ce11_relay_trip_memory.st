(* CODESYS Standard; CODESYS là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
Clear theo mức như đề bài, chỉ xóa khi TripInput FALSE; đèn nhớ không lưu qua mất nguồn.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 63b123cc9026 tr.27-27, 42ccf0ec3a21 tr.216-217
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce11_relay_trip_memory
VAR
    TripInput : BOOL := FALSE;
    Clear : BOOL := FALSE;
    TripLamp : BOOL := FALSE;
END_VAR
TripLamp := (TripInput OR (TripLamp AND NOT Clear));
END_PROGRAM
