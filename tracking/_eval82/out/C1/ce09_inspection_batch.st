(* CODESYS Standard; S7-1200 là dòng tham chiếu; kiểm thử mô hình, cần map I/O và build IDE.
I/O ký hiệu theo đề; địa chỉ FX3U chỉ phục vụ bộ xuất, chưa xác nhận module/địa chỉ thực tế.
Cold start không lưu; một task tuần hoàn, điều kiện OK TRUE khi tín hiệu khỏe. Stop vật lý NC nếu áp dụng; bảo vệ an toàn độc lập theo đánh giá rủi ro.
Đề không cho mã lỗi thiết bị nên get_error_code không áp dụng.
CTU nhận InspectPulse trực tiếp cả khi reset để giữ lịch sử cạnh; mất Active/Clear reset ưu tiên.
Nguồn PDF 1-based: 42ccf0ec3a21 tr.185-193, 2858fe1bb0a9 tr.194-195, 63b123cc9026 tr.27-27, 63b123cc9026 tr.39-39, 2858fe1bb0a9 tr.209-211, 42ccf0ec3a21 tr.105-108, 42ccf0ec3a21 tr.216-217, 31932c6bc71b tr.1378-1378, 31932c6bc71b tr.1382-1383, 2858fe1bb0a9 tr.210-211
*)
(* CODESYS Standard profile; symbolic I/O; cold nonretentive startup. *)
PROGRAM ce09_inspection_batch
VAR
    InspectPulse : BOOL := FALSE;
    Clear : BOOL := FALSE;
    Active : BOOL := FALSE;
    BatchReady : BOOL := FALSE;
    BatchCount : CTU;
END_VAR
BatchCount(CU := InspectPulse, RESET := (Clear OR NOT Active), PV := WORD#4);
BatchReady := BatchCount.Q;
END_PROGRAM
