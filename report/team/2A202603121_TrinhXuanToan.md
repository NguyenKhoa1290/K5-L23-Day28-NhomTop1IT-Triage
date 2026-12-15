# Báo cáo cá nhân — Trịnh Xuân Toàn

- **Họ và tên:** Trịnh Xuân Toàn
- **Mã sinh viên:** 2A202603121
- **Vai trò:** Trưởng sửa nhãn
- **Nhóm:** Top1IT · **Mã nhóm:** 168.
- **Ngày thực hiện / cập nhật:** 15/12/2026 (GMT+7).
- **Sản phẩm phụ trách:** ket-qua/fixes.csv; căn cứ sửa nhãn.
- [Phân công chung](../../TEAM.md) · [File công việc và tiến độ](../../work/2A202603121_TrinhXuanToan.md) · [Báo cáo nhóm](group_report.md).

Mẫu ghi nhận kết quả thực tế, sử dụng số liệu tổng hợp và dẫn nguồn kiểm chứng. Theo dõi công việc và đánh dấu tiến độ trong file riêng tại `work/`.

## 1. Công việc thực tế đã thực hiện

Chỉ điền sau khi làm; không chuyển nguyên kế hoạch thành thành tích. Có thể thêm dòng.

| Chặng | Việc thực tế / phạm vi đóng góp | Kết quả tổng hợp | File / commit kiểm chứng | Người nhận / thời điểm |
| --- | --- | --- | --- | --- |
| T1 / Chuẩn bị | Kiểm thiết lập `student_pack/` bằng `check_setup.py` theo mã nhóm `168` | `Sẵn sàng.` (exit code 0) | `check_setup.py`, `work/2A202603121_TrinhXuanToan.md` | Nhóm trưởng / 15/12/2026 |
| T4 | Phân loại 8 episode (vị trí 25–32 trong `ket-qua/sample40.json` mã `168`) | 8/8 episode (`3 PRC`, `1 LBL`, `4 MDL`); đã thống nhất 5/5 phản biện `25–29` với Lượng | `local/toan_triage_25_32.json`, `work/2A202603121_TrinhXuanToan.md` | Lượng / 15/12/2026 |
| T4 (phản biện) | Kiểm độc lập và chốt 5 episode (`33–37`) của Bùi Văn Thắng | Đã chốt **5/5 đồng ý** (`2 LBL`, `3 MDL`) với bản `work/2A202603150_triage.md` | `work/2A202603121_triage.md`, `work/2A202603121_TrinhXuanToan.md` | Thắng & Lượng / 15/12/2026 |
| T5 | Tổng hợp ứng viên `LBL` từ nhóm (`#03, #04, #14/#22, #23, #24`), kiểm tự nhất quán 5 sequence và tiếp thu phản biện kiểm độc lập của Khoa; xuất `ket-qua/fixes.csv` | **29/30** thao tác hợp lệ (`10 delete_label`, `10 merge`, `4 split`, `5 set_class`), `0` lỗi kiểm tra (đã bỏ `seq05 L1488` nghi `SNS`, giữ `#13`, `#26`, `#33`, `#34` ngoài bảng sửa); mức cải thiện nhãn từ coach: [chưa có] | `ket-qua/fixes.csv`, `work/2A202603121_fixes_rationale.md` | Khoa & Thắng / 15/12/2026 |
| T6 | Chuẩn bị ghi chú trình bày Slide 4 & 3 câu chất vấn phần sửa nhãn; hoàn thiện báo cáo cá nhân | Đủ căn cứ số liệu, có hỗ trợ AI kiểm số liệu/định dạng và tự rà lại kết quả | `work/2A202603121_fixes_rationale.md`, `report/team/2A202603121_TrinhXuanToan.md` | Thắng & Khoa / 15/12/2026 |

**Vướng mắc / hỗ trợ cần thiết:** Không còn vướng mắc chặn tiến độ cá nhân; chờ Khoa hoàn tất kiểm `ket-qua/fixes.csv` (trước mốc tag `fixes-d28`) và tự thực hiện gửi exit ticket + nộp link LMS theo giờ lớp.

## 2. Kiểm chứng và điều đã học

- Kết quả đã kiểm bằng số liệu tổng hợp: `check_setup.py` đạt `Sẵn sàng.`; 8/8 episode (`25–32`) đã bàn giao (`work/2A202603121_triage.md`) và thống nhất `25–29` với Lượng; 5/5 episode phản biện (`33–37`) đã chốt đồng ý với Thắng; `ket-qua/fixes.csv` đạt `29/29` dòng hợp lệ (`0` lỗi theo `checkFixRows`, đã bỏ `seq05 L1488` theo kiểm độc lập của Khoa); mức khôi phục nhãn từ coach: [chưa có].
- Lệnh / cách kiểm, giao thức, nguồn file: `python check_setup.py`; `evalkit` giao thức mặc định (`BEV IoU >= 0,3`, khớp tham lam, không xét class); `student_pack/`.
- Kết luận và giới hạn phép kiểm: Đã kiểm số đo từ `support.csv` và đối chiếu `v1`/`v2`; chưa kiểm trực quan BEV trên `error_triage.html` và chưa có kết quả chấm `fixes.csv` từ coach.
- Điều bản thân đã học: Cần kiểm tra chồng lấn frame trước khi đề xuất `merge` track nhãn (4/5 cặp `id` phía `P` bị loại do 2 track nhãn tồn tại đồng thời trên cùng frame).

## 3. Exit ticket cá nhân

Theo [mẫu của đề](../../templates/exit_ticket.md); mỗi người tự trả lời và gửi theo quy định lớp.

1. Phép đo nào phân biệt lỗi nhãn với lỗi mô hình khi đều xuất hiện miss, và vì sao? Kiểm tra số điểm LiDAR trong hộp (`n_points`), khoảng cách tới xe thu, độ ổn định kích thước/hướng nhãn qua các frame liên tiếp và đối chiếu xem bản `v1` có khớp tại cùng frame không; vì nếu vật gần, đủ điểm, nhãn ổn định và `v1` bắt được mà `v2` bỏ sót (như `02-miss-L1189-9` có `28–111` điểm, `v1` khớp `5/5` frame) thì là lỗi mô hình (`MDL`), còn nếu nhãn rỗng điểm hoặc nhảy kích thước/hướng bất thường thì là lỗi nhãn (`LBL`).
2. Vì sao dùng episode thay cho frame lỗi? Nêu ví dụ thực tế của nhóm khi hai cách đếm cho kết luận khác. Vì một lỗi kéo dài nhiều frame trên cùng vật thể bản chất chỉ là một sự cố; đếm theo frame làm phồng nặng các track dài hoặc cụm lỗi quanh khoảng đứt. Ví dụ: `02-miss-L1189-9` là `5` frame `miss` nhưng chỉ là `1` episode, hay tại `f=22–24` của `sequence_03` có tới `67/52/34` episode/frame dồn quanh ego gap `f=21` nên nếu đếm theo frame sẽ đánh giá sai tỉ trọng lỗi thực tế của mô hình.
3. Kết luận nào còn chưa chắc chắn, và phép đo nào giúp kiểm chứng? Trường hợp `03-miss-L1250-21` (vị trí 25) tổng thể là `PRC` do `f=22–24` lệch `+1` frame sau ego gap `f=21` (`IoU 0.716/0.787/0.430` ở `df=+1`), nhưng riêng tại `f=21` hộp vẫn có `92` điểm ở `18.93 m`, `v1` khớp `IoU=0.803` còn `v2` bỏ sót nên có yếu tố chồng lấn `MDL`; cần kiểm riêng xác suất/điểm tin cậy thô của `v2` trước ngưỡng lọc ở `f=21` để tách phần thoái lui mô hình khỏi ảnh hưởng sát khoảng đứt.
