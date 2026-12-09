(* CODESYS Standard; CODESYS là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
Raw 0..10000 là dải giả định theo đề, Flow L/min. Hai nhánh ghi Flow loại trừ nhau.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 63b123cc9026 tr.27-27, 63b123cc9026 tr.24-24, 63b123cc9026 tr.26-26, 63b123cc9026 tr.28-28, 6ea6d6739f2f tr.787-787, 42ccf0ec3a21 tr.273-282, 42ccf0ec3a21 tr.507-520, 2858fe1bb0a9 tr.268-269
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce29_pump_flow_scaling
VAR
    Raw : INT := INT#0;
    Valid : BOOL := FALSE;
    Flow : REAL := REAL#0.0;
    BadSignal : BOOL := FALSE;
    SignalOK : BOOL := FALSE;
    RawReal : REAL := REAL#0.0;
END_VAR
SignalOK := (Valid AND (Raw >= INT#0) AND (Raw <= INT#10000));
BadSignal := NOT SignalOK;
IF SignalOK THEN RawReal := INT_TO_REAL(Raw); END_IF;
IF SignalOK THEN Flow := (RawReal * REAL#0.005); END_IF;
IF NOT SignalOK THEN Flow := REAL#0.0; END_IF;
END_PROGRAM
