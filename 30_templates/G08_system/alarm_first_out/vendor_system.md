# Đặc thù hãng — Bốn nguồn trip với annunciator first-out

D8049 trên FX3U và SD401 trên Veichi VC là số relay đang tác động nhỏ nhất (doc_id 42ccf0ec3a21, trang 99; doc_id 8d9225e42bea, trang 261), không phải FirstOutCode theo thứ tự thời gian. Mã first-out phải được chốt bằng logic riêng.

## Mitsubishi FX3U
Annunciator có relay S900–S999, một số trạng thái có thể lưu theo cấu hình (doc_id 42ccf0ec3a21, trang PDF 97). Lệnh ANS lọc trễ theo timer trước khi đặt annunciator (doc_id 42ccf0ec3a21, trang 334–335). ANR gỡ annunciator có số thấp nhất đang bật, ANRP hoạt động theo xung (doc_id 42ccf0ec3a21, trang 336). M8048 báo có annunciator, M8049 cho phép giám sát và D8049 báo số relay thấp nhất đang tác động, cập nhật cuối scan (doc_id 42ccf0ec3a21, trang 99 và 830). D8049 không thể thay cho mã nguồn xuất hiện đầu tiên theo thời gian. Mẫu sử dụng logic chốt M/Y cùng TON và reset riêng nhằm theo hợp đồng cold_nonretentive.

## Mitsubishi FX5
Có SET F và hàng sự kiện SD62 (nguồn sớm nhất), SD63, SD64–SD79 (doc_id 31932c6bc71b, trang 151–152). Có ANS và ANR/ANRP cho annunciator F (doc_id 31932c6bc71b, trang 155 và 157). Khi chuyển sang FX5 phải ánh xạ địa chỉ, xác thực thứ tự scan, hành vi reset và lưu của dự án.

## Siemens S7-1200
Có khối RS/SR để tạo latch và lựa chọn ưu tiên set/reset (doc_id 2858fe1bb0a9, trang 197), R_TRIG dùng bit nhớ để bắt cạnh (doc_id 2858fe1bb0a9, trang 199–200), IEC TON (doc_id 2858fe1bb0a9, trang 201). Gen_UsrMsg hỗ trợ thông báo chẩn đoán có Mode/TextID/TextListID (doc_id 2858fe1bb0a9, trang 386–388). Với Program_Alarm, chưa có nguồn trong kho. Việc ACK và hiển thị trên HMI cần ghép phù hợp dự án.

## CODESYS / IEC 61131-3
Có thể dùng các instance R_TRIG thay các bit nhớ scan trước, mỗi instance phát một xung khi tín hiệu chuyển FALSE sang TRUE (doc_id 63b123cc9026, trang 38–39). Giữ nguyên thứ tự xử lý rung và ánh xạ I/O theo thiết bị đích.

## Veichi VC
Có ANS và S900–S999; SM400/SM401 và SD401 biểu thị trạng thái annunciator và relay có số thấp nhất (doc_id 8d9225e42bea, trang 261). ANR reset annunciator số thấp nhất (doc_id 8d9225e42bea, trang 262). Cần xác thực chế độ lưu và reset trên PLC đích.
