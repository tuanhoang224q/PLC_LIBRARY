(* CODESYS Standard; CODESYS là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 63b123cc9026 tr.27-27, 63b123cc9026 tr.40-41, 42ccf0ec3a21 tr.100-100, 42ccf0ec3a21 tr.102-102, 42ccf0ec3a21 tr.202-203, 42ccf0ec3a21 tr.216-217, 42ccf0ec3a21 tr.201-201, 31932c6bc71b tr.1378-1380, 2858fe1bb0a9 tr.200-200, 31932c6bc71b tr.1393-1394, 2858fe1bb0a9 tr.201-204
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce23_motor_feedback_timeout
VAR
    Feedback : BOOL := FALSE;
    CmdOn : BOOL := FALSE;
    NoFeedback : BOOL := FALSE;
    Delay : TON;
END_VAR
Delay(IN := (CmdOn AND NOT Feedback), PT := T#600ms);
NoFeedback := Delay.Q;
END_PROGRAM
