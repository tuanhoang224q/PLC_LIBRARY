(* CODESYS Standard; S7-1200 là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
Clear hủy lượt hiện tại, đặt A; nếu nhả Clear khi Request vẫn TRUE thì bắt đầu lượt A.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 2858fe1bb0a9 tr.194-195, 63b123cc9026 tr.27-27, 42ccf0ec3a21 tr.213-214, 42ccf0ec3a21 tr.413-414, 63b123cc9026 tr.38-39, 2858fe1bb0a9 tr.199-200, 31932c6bc71b tr.158-159, 31932c6bc71b tr.163-164
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce15_alternating_indicators
VAR
    Request : BOOL := FALSE;
    Clear : BOOL := FALSE;
    LampA : BOOL := FALSE;
    LampB : BOOL := FALSE;
    PrevRequest : BOOL := FALSE;
    NextB : BOOL := FALSE;
    EndRound : BOOL := FALSE;
END_VAR
EndRound := (PrevRequest AND NOT Request AND NOT Clear);
NextB := (NOT Clear AND ((NextB AND NOT EndRound) OR (NOT NextB AND EndRound)));
LampA := (Request AND NOT Clear AND NOT NextB);
LampB := (Request AND NOT Clear AND NextB);
PrevRequest := (Request AND NOT Clear);
END_PROGRAM
