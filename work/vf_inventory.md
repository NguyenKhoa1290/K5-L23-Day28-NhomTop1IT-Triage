# Kiểm kê dữ liệu VF — Nhóm 168

> **Cập nhật 15/12/2026:** student_pack đã được kiểm hợp lệ. Bỏ bước tự gán nhãn VF khỏi quy trình Day28; nội dung dưới đây là lịch sử. Xem [kết luận nguồn dữ liệu](student_pack_review.md).


Ngày kiểm tra: 15/12/2026 (GMT+7). Nguồn dữ liệu được dùng: **Data-VF**, theo thông tin Nguyễn Đăng Khoa truyền đạt từ thầy. Đường dẫn local: `Data-VF/Data-VF/`.

Chỉ kiểm kê số lượng tệp và metadata cấu trúc; không xuất ảnh, điểm LiDAR, ma trận hiệu chuẩn hoặc timestamp từng frame vào hồ sơ.

## Dữ liệu đang có

| Sequence | Tệp LiDAR .bin | Thư mục camera | Tệp ảnh | calib.json | point_feature_num trong metadata |
| --- | --- | --- | --- | --- | --- |
| sequence_01 | 60 | 7 | 420 | Có | 4 |
| sequence_02 | 60 | 7 | 420 | Có | 4 |
| sequence_03 | 60 | 7 | 420 | Có | 4 |
| sequence_04 | 60 | 7 | 420 | Có | 4 |
| sequence_05 | 60 | 7 | 420 | Có | 4 |

Tổng: **5 sequence, 300 tệp LiDAR, 2100 tệp ảnh**. Số tệp không khẳng định chất lượng, tính đồng bộ hoặc nội dung đã đọc được. Metadata point_feature_num không đủ để tự khẳng định kiểu số, đơn vị hoặc thứ tự kênh của tệp .bin.

## Đối chiếu với công cụ bài tập

`student_pack` là tên cấu trúc đầu vào hiện được code và tài liệu lab sử dụng, không phải yêu cầu phải đổi sang một nguồn dữ liệu khác. Nguồn dùng cho nhóm vẫn là Data-VF theo chỉ dẫn của thầy.

- `evalkit/core.py` cần nhãn 3D, dự đoán v1/v2, điểm hỗ trợ và chuyển động xe để tính chỉ số/episode.
- `check_setup.py` kiểm gói đầu vào đã chuẩn bị cho lab; việc lệnh này chưa đạt không có nghĩa Data-VF thầy giao sai.
- `error_triage.html` đang nạp dữ liệu triage và BEV đã chuẩn bị sẵn. Không thể dùng trực tiếp chỉ bằng đổi tên Data-VF thành student_pack.
- Chưa tìm thấy labels.csv, predictions.csv, predictions_v1.csv, support.csv, ego.json, model_report.json, triage_data.js trong dự án và danh mục Data-VF.zip đã kiểm tra.
- Chưa xác định nguồn nhãn, hai phiên bản mô hình hoặc quy trình chuẩn bị đầu vào từ Data-VF. Chưa đo recall/IDSW, chưa lấy mẫu 40 episode.

## Bước tiếp theo

- [x] Ghi nhận nguồn dữ liệu VF theo chỉ dẫn thầy được nhóm trưởng truyền đạt.
- [x] Kiểm kê 5 sequence, số tệp LiDAR, camera, ảnh và sự tồn tại hiệu chuẩn.
- [ ] Xác định thầy yêu cầu tự gán nhãn/chạy mô hình hay có nhãn, dự đoán và hướng dẫn chuẩn bị bổ sung.
- [ ] Khi rõ đầu vào, lập quy trình dùng chính Data-VF để tạo/đọc dữ liệu đánh giá; kiểm định dạng và tính đồng bộ trước khi đo.

Không tự tạo nhãn, dự đoán v1/v2 hay lỗi giả để đưa thành kết quả thật. Nguồn tham chiếu: README.md mục Chuẩn bị; docs/lab-day28.html mục gói dữ liệu; evalkit/core.py; check_setup.py; thông tin của nhóm trưởng trong phiên làm việc.

## Cập nhật yêu cầu

Nhóm trưởng xác nhận **tự gán nhãn Data-VF**. Đã chuẩn bị [kế hoạch gán nhãn](manual_annotation.md) và manifest local; cần xác định công cụ và bảng class để bắt đầu tạo cuboid. Nguồn dự đoán v1/v2 vẫn chưa được xác định.
