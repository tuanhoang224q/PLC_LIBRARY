(* CODESYS Standard; S7-1200 là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 2858fe1bb0a9 tr.194-195, 63b123cc9026 tr.27-27
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce21_tank_level_plausibility
VAR
    LowWet : BOOL := FALSE;
    HighWet : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    Impossible : BOOL := FALSE;
    DrainPermit : BOOL := FALSE;
END_VAR
Impossible := (HighWet AND NOT LowWet);
DrainPermit := (LowWet AND StopOK AND NOT Impossible);
END_PROGRAM
