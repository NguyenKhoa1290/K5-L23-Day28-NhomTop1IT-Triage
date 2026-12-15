# Báo cáo cá nhân — Nguyễn Đăng Khoa

- **Họ và tên:** Nguyễn Đăng Khoa
- **Mã sinh viên:** 2A202603168
- **Vai trò:** Nhóm trưởng — Điều phối
- **Nhóm:** Top1IT · **Mã nhóm:** 168.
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

**Cập nhật đầu vào:** student_pack đã kiểm hợp lệ; bỏ bước tự gán VF khỏi Day28. Chưa lấy mẫu và phân loại episode. Xem [kết quả kiểm tra](../../work/student_pack_review.md).

Đã chuẩn bị task CVAT local số **68** với hỗ trợ AI: **300 frame 3D, 5 job không overlap và 2.100 ảnh camera**. Đã kiểm thứ tự frame và metadata; chưa tạo cuboid. Xem [bàn giao task](../../work/cvat_task_168.md).

## 2. Kiểm chứng và điều đã học

- Kết quả kiểm mới nhất: thiết lập đạt; recall tái lập 83,4% → 79,8%, IDSW 49 → 94, Frag 207 → 225; khớp số công bố.
- Lệnh / cách kiểm: `python --version`, `python -m evalkit --help`, `python check_setup.py`; nguồn yêu cầu: README.md, check_setup.py, evalkit/core.py.
- Kết luận và giới hạn: đủ đầu vào cho đánh giá Day28; chưa phân loại nguyên nhân hay quy phần giảm recall. Chưa xác minh quyền đọc repo của coach.
- Điều bản thân đã học: [tự điền sau khi làm].

## 3. Exit ticket cá nhân

Theo [mẫu của đề](../../templates/exit_ticket.md); mỗi người tự trả lời và gửi theo quy định lớp.

1. Phép đo nào phân biệt lỗi nhãn với lỗi mô hình khi đều xuất hiện miss, và vì sao? [điền]
2. Vì sao dùng episode thay cho frame lỗi? Nêu ví dụ thực tế của nhóm khi hai cách đếm cho kết luận khác. [điền]
3. Kết luận nào còn chưa chắc chắn, và phép đo nào giúp kiểm chứng? [điền]

Cập nhật ngày 15/12/2026: với hỗ trợ AI, đã kiểm student_pack, tái lập số liệu và đổi tên task VF 68 thành không dùng cho Day28 sau khi kiểm task chưa có annotation; giữ dữ liệu và task dự phòng.

T1 đã hoàn thành: nhóm trưởng chốt tên Top1IT, mã 168, giữ phân công hiện tại và yêu cầu bắt đầu ngay lúc 11:07:39 ngày 15/12/2026 (GMT+7). Đã cập nhật TEAM.md và lịch bàn giao trong work/README.md; kiểm thiết lập trước đó đạt.
