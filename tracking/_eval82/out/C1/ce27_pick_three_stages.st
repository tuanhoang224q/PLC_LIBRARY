(* CODESYS Standard; S7-1200 là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
Snapshot OldStage bảo đảm mỗi scan tối đa một chuyển bước. StartArmed chỉ được thiết lập khi StopOK và nút đã nhả. Không tự homing; HomeOK phải phản ánh trạng thái thật. Timeout từng bước, fault/reset và trạng thái an toàn cơ khí cần thông số cơ cấu; đề không cung cấp nên mô hình chỉ thực hiện trình tự yêu cầu.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 2858fe1bb0a9 tr.194-195, 63b123cc9026 tr.27-27, 63b123cc9026 tr.28-28, 6c11a7ce365e tr.1-1, 6c11a7ce365e tr.3-3, 6c11a7ce365e tr.5-5, 6c11a7ce365e tr.7-7, 42ccf0ec3a21 tr.90-109, 42ccf0ec3a21 tr.185-204, 42ccf0ec3a21 tr.216-217, 42ccf0ec3a21 tr.251-253, 42ccf0ec3a21 tr.273-276, 42ccf0ec3a21 tr.656-657, 31932c6bc71b tr.55-56, 31932c6bc71b tr.230-231, 2858fe1bb0a9 tr.82-82, 2858fe1bb0a9 tr.201-206, 2858fe1bb0a9 tr.214-214, 2858fe1bb0a9 tr.219-220, 63b123cc9026 tr.26-26, 63b123cc9026 tr.40-41
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce27_pick_three_stages
VAR
    StartPB : BOOL := FALSE;
    StopOK : BOOL := FALSE;
    HomeOK : BOOL := FALSE;
    DownReached : BOOL := FALSE;
    GripReached : BOOL := FALSE;
    UpReached : BOOL := FALSE;
    DownCmd : BOOL := FALSE;
    GripCmd : BOOL := FALSE;
    UpCmd : BOOL := FALSE;
    Stage : INT := INT#0;
    OldStage : INT := INT#0;
    StartArmed : BOOL := FALSE;
END_VAR
IF (StopOK OR NOT StopOK) THEN OldStage := Stage; END_IF;
IF NOT StopOK THEN Stage := INT#0; END_IF;
IF (StopOK AND HomeOK AND StartPB AND StartArmed AND (OldStage = INT#0)) THEN Stage := INT#1; END_IF;
IF (StopOK AND DownReached AND (OldStage = INT#1)) THEN Stage := INT#2; END_IF;
IF (StopOK AND GripReached AND (OldStage = INT#2)) THEN Stage := INT#3; END_IF;
IF (StopOK AND UpReached AND (OldStage = INT#3)) THEN Stage := INT#0; END_IF;
DownCmd := (StopOK AND (Stage = INT#1));
GripCmd := (StopOK AND (Stage = INT#2));
UpCmd := (StopOK AND (Stage = INT#3));
StartArmed := (StopOK AND NOT StartPB);
END_PROGRAM
