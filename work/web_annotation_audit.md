# Rà soát web gán nhãn trong dự án

Ngày kiểm tra: 15/12/2026. Phạm vi: mã và tài liệu trong repo, không tải dữ liệu VF lên dịch vụ ngoài. Dùng Graphify để trích cấu trúc Python và liên hệ tài liệu, đối chiếu lại trực tiếp mã HTML.

## Kết quả

| Tệp / công cụ | Chức năng có bằng chứng | Có tạo nhãn cuboid từ Data-VF thô không? |
| --- | --- | --- |
| error_triage.html | 4 tab: báo cáo, heatmap, mẫu 40 và phân loại nguyên nhân, bảng thao tác sửa nhãn | Không thấy chức năng đó trong mã đã rà |
| docs/lab-day28.html | Trang hướng dẫn bài lab | Không; là tài liệu |
| CVAT | Tài liệu nhắc CVAT là công cụ nhóm dùng ở buổi trước | Chưa có địa chỉ instance hoặc mã ứng dụng CVAT trong repo |
| fusion_viewer.html | Được tài liệu nhắc khi nối với Ngày 27 | Không có tệp này trong dự án đã rà |

## Bằng chứng mã nguồn

- error_triage.html:64–67 khai báo bốn tab.
- error_triage.html:120–126 nạp student_pack/triage_data.js và bev_points.js đã chuẩn bị; không nạp trực tiếp Data-VF .bin.
- error_triage.html:152–155 dừng khởi tạo nếu thiếu window.D28.
- error_triage.html:141 chỉ cho sáu loại thao tác: delete_label, set_size, set_yaw, set_class, merge, split; không có thao tác tạo hộp mới.
- error_triage.html:495 và 531–532 vẽ BEV từ nhãn/dự đoán có sẵn.
- error_triage.html:751–760: nút thêm dòng tạo một lệnh sửa, không tạo cuboid mới.
- docs/lab-day28.html:347 nói các buổi trước nhóm gán nhãn trong CVAT; không cung cấp URL công cụ trong đoạn đó.
- docs/lab-day28.html:117 dẫn bảng class 1–5 về Ngày 24; repo chưa có bảng ánh xạ tên. Nhóm trưởng xác nhận chưa có bảng.

## Hướng tiếp tục

Web hiện có dùng để kiểm lỗi và lập thao tác sửa sau khi đã có nhãn/đầu vào đánh giá. Để tự gán nhãn từ dữ liệu VF, cần lấy công cụ của các buổi trước hoặc chuẩn bị một công cụ riêng. Chưa triển khai/cài thêm công cụ trong lần rà này. Chưa tạo nhãn và chưa tự quy định tên class 1–5.

Đồ thị Graphify được lưu riêng tại graphify-out/. Đồ thị chỉ hỗ trợ tìm liên hệ, kết luận chức năng được đối chiếu với mã nguồn ở trên; không coi ảnh minh họa CVAT là bằng chứng có ứng dụng CVAT trong repo.

## Kết quả Graphify

Đã trích cấu trúc 7 tệp Python và ngữ nghĩa 8 tệp mã HTML/tài liệu chính; không trích nội dung dữ liệu VF, ảnh minh họa hoặc các mẫu báo cáo đã tạo. Đồ thị có 114 node, 249 cạnh, 10 cộng đồng. Đã truy vấn liên hệ error_triage, fixes, CVAT và student_pack; kết quả phù hợp với kiểm tra mã trực tiếp.

Các điểm trung tâm gồm load_seq(), main(), build_episodes(). Luồng web phụ thuộc dữ liệu triage đã chuẩn bị; tài liệu liên hệ CVAT với các buổi trước và bảng class với Ngày 24. Câu hỏi đồ thị hỗ trợ: đầu vào nào đang ngăn web triage chạy trên dữ liệu thô?

Giới hạn: chẩn đoán extraction báo 59 cạnh có endpoint chưa được khai báo và 4 cạnh có nguy cơ gộp cùng cặp endpoint. Do đó không dùng đồ thị để chứng minh sự vắng mặt của chức năng; kết luận được kiểm lại trực tiếp trong toàn bộ HTML. Số token thực tế không được công cụ cung cấp, không coi giá trị 0 trong fragment là chi phí thực tế.

Đầu ra: graphify-out/graph.html, graphify-out/graph.json, graphify-out/GRAPH_REPORT.md và graphify-out/GRAPH_HEALTH.txt. Thư mục graphify-out/ nằm trong working tree; chưa commit các đầu ra này.
