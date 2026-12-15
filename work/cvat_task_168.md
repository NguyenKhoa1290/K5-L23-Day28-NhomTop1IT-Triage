# Bàn giao task CVAT — Day 28, nhóm 168

> **Cập nhật 15/12/2026:** student_pack đã được kiểm hợp lệ. Bỏ bước tự gán nhãn VF khỏi quy trình Day28; nội dung dưới đây là lịch sử. Xem [kết luận nguồn dữ liệu](student_pack_review.md).


Ngày tạo: 15/12/2026 (GMT+7). Thực hiện bằng API CVAT local theo yêu cầu của Nguyễn Đăng Khoa; không ghi mật khẩu/token vào file.

- Task: [68 — D28-168-VF-ManualAnnotation-5Sequences](http://localhost:8080/tasks/68).
- Server: http://localhost:8080, API báo CVAT 2.74.1; UI local có tùy chỉnh từ trước.
- Nguồn: Data-VF/Data-VF, giữ nguyên dữ liệu gốc. Chuyển LiDAR float32 XYZI sang PCD binary giữ đủ 4 kênh, đóng gói ảnh liên quan và sidecar nội/ngoại tham số.
- Kết quả đã đọc lại qua API: 300 frame, dimension 3d, 5 job × 60 frame, overlap 0; 7 ảnh camera/frame, tổng 2.100 ảnh; thứ tự mọi frame khớp manifest local.
- Tất cả job nhận tài khoản nguyenkhoa theo phương án dùng chung. Phân công thành viên dưới đây là lịch phối hợp, không tạo tài khoản hoặc cấp quyền mới.

## Chia job

| Thành viên phụ trách | MSSV | Sequence | Frame trong task (0-based) | Job |
| --- | --- | --- | --- | --- |
| Phạm Văn Hùng | 2A202603161 | sequence_01 | 0–59 | [90](http://localhost:8080/tasks/68/jobs/90) |
| Nguyễn Đăng Khoa | 2A202603168 | sequence_02 | 60–119 | [91](http://localhost:8080/tasks/68/jobs/91) |
| Lê Đức Lượng | 2A202603137 | sequence_03 | 120–179 | [92](http://localhost:8080/tasks/68/jobs/92) |
| Trịnh Xuân Toàn | 2A202603121 | sequence_04 | 180–239 | [93](http://localhost:8080/tasks/68/jobs/93) |
| Bùi Văn Thắng | 2A202603150 | sequence_05 | 240–299 | [94](http://localhost:8080/tasks/68/jobs/94) |

Frame nguồn = frame task − frame bắt đầu của job. Không kéo track qua ranh giới sequence. Mỗi người làm đúng job của mình; lưu thường xuyên, tránh hai người sửa cùng job đồng thời khi dùng chung tài khoản.

## Class và ảnh camera

Đã tạo năm nhãn cuboid class_1, class_2, class_3, class_4, class_5 theo mã 1–5 nêu trong tài liệu; tên này chưa mang ý nghĩa loại vật thể. Chưa có bảng Ngày 24 nên không tự đặt Car/Pedestrian... hoặc sao chép class Car của Day27 làm ánh xạ. Cần chốt ý nghĩa từng mã trước khi gán nhãn chính thức. Mỗi nhãn có thuộc tính sequence để ghi nguồn track.

Đã kiểm đủ 7 ảnh liên quan cho mỗi frame ở metadata; chưa xác nhận phép chiếu camera bằng quan sát. Bản server 2.74.1 có UI overlay tùy chỉnh từ trước, chưa kiểm khả năng tự đọc sidecar mới. Không mặc định calibration riêng của task Day27 áp dụng cho task 68. Nếu dùng Chiếu 3D/Cam 3D, kiểm đúng calib của sequence đang làm trước khi dùng kết quả chiếu để gán nhãn.

## Tunnel do nhóm trưởng chia sẻ

Dùng cùng server CVAT đang nghe cổng 8080. Khi Khoa có URL tunnel, thay phần http://localhost:8080 trong link task/job bằng URL đó; giữ nguyên /tasks/68/jobs/<ID>. Chưa tạo tunnel, chưa đổi quyền truy cập hoặc gửi thông tin đăng nhập cho thành viên.

## Minh chứng local và trạng thái

Archive nhập: local/annotation/D28-168-VF-300frames.zip; manifest: local/annotation/cvat_frame_map.csv; trạng thái và kiểm API: local/annotation/cvat_day28_state.json, local/annotation/cvat_day28_verification.json. Tất cả ở thư mục local/ bị Git bỏ qua. Không commit dữ liệu VF/nhãn/ma trận hiệu chuẩn.

Đã kiểm annotation của task trống: 0 track, 0 shape, 0 tag; chưa gán nhãn hoặc QC. Việc tạo task không hoàn thành phần 40 episode triage, đo v1/v2 hoặc nộp bài. Không sửa task 66/67 của Day27.

**Kiểm cuối:** request nhập task đã trả trạng thái `finished`; chunk đầu (0) và cuối (14) đều HTTP 200, mỗi chunk có 20 point cloud. Đã đọc lại đủ năm nhãn cuboid class_1–class_5. Chưa kiểm thị giác phép chiếu camera và chưa tạo nhãn.
