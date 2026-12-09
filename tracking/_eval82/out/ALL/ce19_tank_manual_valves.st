(* CODESYS Standard; FX3U là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
Giả định van đóng khi lệnh FALSE; yêu cầu giữ nút theo đề, cần xác nhận an toàn cơ cấu và bảo vệ độc lập.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 63b123cc9026 tr.27-27, 42ccf0ec3a21 tr.96-101, 16bc81d5945a tr.187-187, 9a2f5b0ba897 tr.217-217, 22256a8f4e25 tr.770-771
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce19_tank_manual_valves
VAR
    FillPB : BOOL := FALSE;
    DrainPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    SupplyOK : BOOL := FALSE;
    NotEmpty : BOOL := FALSE;
    FillValve : BOOL := FALSE;
    DrainValve : BOOL := FALSE;
END_VAR
FillValve := (FillPB AND NOT DrainPB AND StopOK AND SupplyOK);
DrainValve := (DrainPB AND NOT FillPB AND StopOK AND NotEmpty);
END_PROGRAM
