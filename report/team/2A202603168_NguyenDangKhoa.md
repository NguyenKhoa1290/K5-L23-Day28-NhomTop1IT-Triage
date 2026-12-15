# Báo cáo cá nhân — Nguyễn Đăng Khoa

- **Họ và tên:** Nguyễn Đăng Khoa
- **Mã sinh viên:** 2A202603168
- **Vai trò:** Nhóm trưởng — Điều phối
- **Nhóm:** Top1IT (tạm theo tên thư mục) · **Mã nhóm:** 168.
- **Ngày thực hiện / cập nhật:** 15/12/2026 (GMT+7).
- **Sản phẩm phụ trách:** TEAM.md; kiểm hồ sơ và mốc nộp/tag.
- [Phân công chung](../../TEAM.md) · [File công việc và tiến độ](../../work/2A202603168_NguyenDangKhoa.md) · [Báo cáo nhóm](group_report.md).

Mẫu ghi nhận kết quả thực tế, sử dụng số liệu tổng hợp và dẫn nguồn kiểm chứng. Theo dõi công việc và đánh dấu tiến độ trong file riêng tại `work/`.

## 1. Công việc thực tế đã thực hiện

Chỉ điền sau khi làm; không chuyển nguyên kế hoạch thành thành tích. Có thể thêm dòng.

| Chặng | Việc thực tế / phạm vi đóng góp | Kết quả tổng hợp | File / commit kiểm chứng | Người nhận / thời điểm |
| --- | --- | --- | --- | --- |
| Chuẩn bị T1 | Xác nhận mã nhóm 168; với hỗ trợ AI, kiểm môi trường và tình trạng hồ sơ | Python 3.11.9, NumPy 2.4.6; CLI chạy được; thiếu student_pack nên thiết lập chưa đạt | [Nhật ký kiểm tra](../../work/168_setup_status.md), TEAM.md | Ghi nhận nội bộ ngày 15/12/2026; chưa bàn giao bên ngoài |
| Chuẩn bị dữ liệu | Với hỗ trợ AI, kiểm kê cấu trúc Data-VF và đối chiếu đầu vào công cụ | 5 sequence, 300 tệp LiDAR, 2100 tệp ảnh; chưa tính chỉ số mô hình | [Kiểm kê VF](../../work/vf_inventory.md) | Ghi nhận nội bộ ngày 15/12/2026 |

**Vướng mắc / hỗ trợ cần thiết:** dùng Data-VF theo chỉ dẫn thầy được nhóm trưởng truyền đạt; cần xác định nguồn nhãn/dự đoán và quy trình chuẩn bị đầu vào đánh giá; chưa lấy mẫu, chưa phân loại và chưa có số liệu đánh giá.

## 2. Kiểm chứng và điều đã học

- Kết quả đã kiểm: Python và NumPy nhập được, CLI evalkit hoạt động; kiểm dữ liệu chưa đạt. Chưa có kết quả recall/IDSW.
- Lệnh / cách kiểm: `python --version`, `python -m evalkit --help`, `python check_setup.py`; nguồn yêu cầu: README.md, check_setup.py, evalkit/core.py.
- Kết luận và giới hạn: môi trường có thể gọi công cụ nhưng chưa đủ đầu vào để đánh giá; kiểm local không xác minh được quyền đọc repo của coach.
- Điều bản thân đã học: [tự điền sau khi làm].

## 3. Exit ticket cá nhân

Theo [mẫu của đề](../../templates/exit_ticket.md); mỗi người tự trả lời và gửi theo quy định lớp.

1. Phép đo nào phân biệt lỗi nhãn với lỗi mô hình khi đều xuất hiện miss, và vì sao? [điền]
2. Vì sao dùng episode thay cho frame lỗi? Nêu ví dụ thực tế của nhóm khi hai cách đếm cho kết luận khác. [điền]
3. Kết luận nào còn chưa chắc chắn, và phép đo nào giúp kiểm chứng? [điền]
