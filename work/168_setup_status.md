# Kiểm tra ban đầu — Nguyễn Đăng Khoa

> **Cập nhật 15/12/2026:** student_pack đã được kiểm hợp lệ. Bỏ bước tự gán nhãn VF khỏi quy trình Day28; nội dung dưới đây là lịch sử. Xem [kết luận nguồn dữ liệu](student_pack_review.md).


Ngày kiểm tra: 15/12/2026 (GMT+7). Đây là ngày kiểm tra, không phải giờ bắt đầu buổi lab.

## Quyết định đã xác nhận

- Người thực hiện: Nguyễn Đăng Khoa — 2A202603168, nhóm trưởng/điều phối.
- Mã nhóm: **168**, do Nguyễn Đăng Khoa xác nhận trong phiên làm việc. Dùng nguyên mã này cho evalkit và error_triage.html.
- Tên Top1IT đang theo tên thư mục; chưa có xác nhận riêng về tên và sự đồng thuận phân công của cả nhóm.

## Kết quả kiểm tra

| Hạng mục | Kết quả thực tế | Cách kiểm / nguồn |
| --- | --- | --- |
| Python | 3.11.9; đáp ứng yêu cầu từ 3.10 | `python --version`, README.md |
| NumPy | 2.4.6; nhập thư viện được | `import numpy`; requirements.txt yêu cầu từ 1.24 |
| CLI evalkit | Hiển thị trợ giúp thành công | `python -m evalkit --help` |
| Thiết lập dữ liệu | Chưa đạt; thiếu student_pack/ | `python check_setup.py` trả lỗi và exit code 1 |
| Tệp đánh giá trong dự án | Không tìm thấy 7 tên tệp đầu vào nêu dưới đây | Tìm bằng Path.rglob, chỉ kiểm tên tệp |
| Data-VF.zip | 2.456 entry; không có 7 tên tệp đầu vào nêu dưới đây | Đọc danh mục ZIP bằng zipfile, không sửa/giải nén dữ liệu |
| Kết quả T2–T6 trong ket-qua/ | Chưa có metrics_repro.md, slices.md, triage.json, sample40.json, fixes.csv, decision.md, present.pdf | Kiểm tra tồn tại từng đường dẫn |
| Báo cáo | Có 1 mẫu nhóm, 5 mẫu cá nhân; chưa phải kết quả hoàn thiện | report/team/ |
| Remote Git | Có origin trên GitHub; chưa xác minh quyền coach | `git remote -v`; thông tin local không chứng minh quyền remote |

Bảy tên tệp đã tìm: model_report.json, triage_data.js, labels.csv, predictions.csv, predictions_v1.csv, support.csv, ego.json. Ngoài ra gói chuẩn còn yêu cầu bev_points.js cho từng sequence; xem PACK_REQUIRED_FILES trong evalkit/core.py và check_setup.py.

Data-VF/Data-VF/ có 5 sequence; sequence_01 có cameras/, lidar/, calib.json. Các dữ liệu này không thay thế nhãn và dự đoán v1/v2 cần cho evalkit. Chưa chạy đo chỉ số, lấy mẫu hoặc phân loại. Không tự sinh dữ liệu thiếu.

## Cập nhật nguồn dữ liệu theo chỉ dẫn thầy

Nguyễn Đăng Khoa cho biết thầy yêu cầu dùng **Data-VF**. Giữ Data-VF làm nguồn dữ liệu của nhóm; không coi student_pack là một bộ dữ liệu khác bắt buộc phải xin. Tên này chỉ cấu trúc đầu vào mà công cụ hiện tại yêu cầu. Xem [kiểm kê VF và đối chiếu đầu vào](vf_inventory.md). Cần xác định nguồn nhãn/dự đoán hoặc yêu cầu tự xây dựng trước khi tính chỉ số.

## Việc cần xử lý

- [x] Ghi nhận mã nhóm 168 từ nhóm trưởng và cập nhật hồ sơ.
- [x] Kiểm Python, NumPy, CLI, đầu vào và danh sách sản phẩm.
- [ ] Xác định quy trình dùng Data-VF theo thầy: nguồn nhãn, dự đoán v1/v2 và đầu vào đánh giá; nếu có gói đã chuẩn bị thì dùng đường dẫn được cung cấp.
- [ ] Chạy lại `python check_setup.py` khi student_pack/ nằm ở gốc repo; nếu ở nơi khác dùng `python check_setup.py --pack <duong_dan>`.
- [ ] Sau khi thiết lập đạt, phối hợp Lượng tạo mẫu cố định bằng `python -m evalkit --sample 168` (thêm `--pack <duong_dan>` nếu cần); giữ nguyên mẫu và điền ID thật cho phần 09–16, phản biện 17–21.
- [ ] Xác nhận giờ bắt đầu lab, tên nhóm và phân công với cả nhóm; xác minh coach có quyền đọc theo quy định lớp.

Chưa commit, tag, push hoặc gửi bài. Tài liệu này ghi việc kiểm tra với hỗ trợ AI, không xác nhận trải nghiệm học tập hay đóng góp của các thành viên khác.

## Cập nhật yêu cầu

Nhóm trưởng xác nhận **tự gán nhãn Data-VF**. Đã chuẩn bị [kế hoạch gán nhãn](manual_annotation.md) và manifest local; cần xác định công cụ và bảng class để bắt đầu tạo cuboid. Nguồn dự đoán v1/v2 vẫn chưa được xác định.
