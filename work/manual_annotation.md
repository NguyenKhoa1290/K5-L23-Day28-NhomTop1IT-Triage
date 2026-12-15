# Kế hoạch tự gán nhãn Data-VF — Nhóm 168

> **Cập nhật 15/12/2026:** student_pack đã được kiểm hợp lệ. Bỏ bước tự gán nhãn VF khỏi quy trình Day28; nội dung dưới đây là lịch sử. Xem [kết luận nguồn dữ liệu](student_pack_review.md).


## Phạm vi đã xác nhận

Nguyễn Đăng Khoa xác nhận nhóm tự gán nhãn trên Data-VF. Chuẩn bị nhãn thủ công trước; các nhiệm vụ triage 40 episode trong TEAM.md chỉ thực hiện khi đã có đầu vào đánh giá. Không coi nhãn thủ công là dự đoán v1/v2.

Nguồn: thông tin nhóm trưởng trong phiên làm việc; docs/lab-day28.html mục 2.1 quy định cuboid 3D, class 1–5 theo Ngày 24 và schema labels.csv; evalkit/core.py quy định trường đầu vào. Bảng tên class Ngày 24 chưa nằm trong repo.

## Đã chuẩn bị

- [x] Kiểm kê Data-VF: 5 sequence, 300 tệp LiDAR và 2.100 ảnh camera; xem vf_inventory.md.
- [x] Tạo local/annotation/frame_manifest.csv gồm 300 dòng công việc, chưa có nhãn và chưa đánh dấu frame nào hoàn thành.
- [x] Kiểm công cụ local: có Docker CLI; docker ps không liệt kê container đang chạy tại thời điểm kiểm. Chưa xác nhận có ứng dụng gán nhãn sẵn dùng.
- [ ] Xác định công cụ của lớp và bảng ánh xạ class 1–5.
- [ ] Xác nhận cách đọc .bin, thứ tự kênh, đơn vị và quy ước tọa độ của chính Data-VF; không chỉ dựa vào tên tệp hoặc suy từ metadata 4 kênh.

Manifest chỉ liệt kê đường dẫn tệp và chỉ số 0–59 theo thứ tự tên trong từng sequence; không khẳng định đây đã là ánh xạ frame/timestamp chính thức của công cụ. Đối chiếu thứ tự sau import trước khi xuất nhãn. Tệp này nằm trong local/ đã được Git bỏ qua.

## Phân công gán nhãn đề xuất

Đây là phần bổ sung trước T2, chưa thay thế vai trò chuyên môn đã chia. Giữ nguyên một sequence cho một người để thuận tiện theo dõi ID; nhóm cần xác nhận phân công trước khi giao việc thực tế.

| Thành viên | MSSV | Sequence dự kiến | Số frame | Người QC dự kiến |
| --- | --- | --- | --- | --- |
| Phạm Văn Hùng | 2A202603161 | sequence_01 | 60 | Bùi Văn Thắng |
| Nguyễn Đăng Khoa | 2A202603168 | sequence_02 | 60 | Phạm Văn Hùng |
| Lê Đức Lượng | 2A202603137 | sequence_03 | 60 | Nguyễn Đăng Khoa |
| Trịnh Xuân Toàn | 2A202603121 | sequence_04 | 60 | Lê Đức Lượng |
| Bùi Văn Thắng | 2A202603150 | sequence_05 | 60 | Trịnh Xuân Toàn |

## Bắt đầu phần của Khoa

- [ ] Mở sequence_02 trong công cụ được xác nhận, kiểm thứ tự frame và hiển thị LiDAR/camera.
- [ ] Làm thử 3 frame đầu sau khi chốt class và quy ước; chưa gán hàng loạt trước khi kiểm được import/export.
- [ ] Tạo cuboid từ dữ liệu thực: tâm, kích thước, hướng và class đúng hướng dẫn; không suy hộp từ kích thước mặc định.
- [ ] Giữ cùng track ID cho cùng vật thể xuyên frame khi đủ bằng chứng; không tái sử dụng ID cho vật thể khác. Nếu không chắc qua khoảng đứt, ghi vấn đề cần QC.
- [ ] Xuất thử, kiểm cuboid khi nạp lại và quy đổi tọa độ/đơn vị; lưu bản xuất gốc trong local/annotation/.
- [ ] Khi thử nghiệm đạt, làm tiếp 60 frame, kiểm từng frame; ghi frame trống đã kiểm riêng với frame chưa gán.
- [ ] QC chéo và xử lý các điểm chưa thống nhất; giữ lịch sử chỉnh sửa thay vì tự công nhận nhãn là chuẩn.

## Tiêu chí kiểm nhãn

- Cuboid bám vật thể và điểm LiDAR; kiểm nhiều góc nhìn và ảnh camera đã xác nhận căn chỉnh nếu có.
- Kích thước phải dương, không có NaN; hướng, class và kích thước nhất quán theo track khi phù hợp cảnh thực tế.
- Track ID duy nhất trong một frame; frame thuộc phạm vi sequence; không tự nội suy qua khoảng đứt khi thiếu bằng chứng.
- Các trường cần cho bước chuyển đổi về labels.csv: frame,timestamp,track_id,x,y,z,l,w,h,yaw,cls. Phải kiểm quy ước tâm/hướng/đơn vị của bản xuất trước khi chuyển; không điền giá trị giả cho trường thiếu.
- Tên class 1–5 lấy từ hướng dẫn Ngày 24/thầy cung cấp, không tự đặt ánh xạ.

## Sau gán nhãn

Nhãn đã QC mới đáp ứng phần labels. Cần xác định nguồn detector/tracker v1/v2 để sinh dự đoán, cách tính support và ego trước khi dùng evalkit. Không sao chép labels thành predictions hoặc tạo lỗi giả để tái lập các số công bố.

Nếu yêu cầu cuối cùng của thầy chỉ là gán nhãn/QC, điều chỉnh phạm vi báo cáo theo yêu cầu đó; không tuyên bố đã hoàn thành phần so sánh mô hình của repo khi chưa có đầu vào.

Không đưa nhãn, manifest chi tiết, ảnh hay point cloud vào Git hoặc dịch vụ bên ngoài chưa được phép. Báo cáo chỉ ghi số tổng hợp. Hiện số frame đã gán: **0/300**; chưa có cuboid được tạo.

## Rà soát công cụ trong repo

Xem [kết quả rà web](web_annotation_audit.md): error_triage.html là công cụ triage/sửa nhãn có sẵn, chưa phải công cụ tạo cuboid từ dữ liệu VF thô. Chưa có bảng class; không tự đặt tên class.
