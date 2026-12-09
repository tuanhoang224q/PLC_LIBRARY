(* CODESYS Standard; FX3U là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 63b123cc9026 tr.27-27
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce25_pick_home_ready
VAR
    XHome : BOOL := FALSE;
    ZUp : BOOL := FALSE;
    GripOpen : BOOL := FALSE;
    TrayFull : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    Ready : BOOL := FALSE;
END_VAR
Ready := (XHome AND ZUp AND GripOpen AND NOT TrayFull AND StopOK);
END_PROGRAM
