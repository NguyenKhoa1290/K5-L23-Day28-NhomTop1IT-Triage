# Báo cáo cá nhân — Lê Đức Lượng

- **Họ và tên:** Lê Đức Lượng
- **Mã sinh viên:** 2A202603137
- **Vai trò:** Trưởng phân loại
- **Nhóm:** Top1IT · **Mã nhóm:** 168.
- **Ngày thực hiện / cập nhật:** 15/12/2026 (GMT+7).
- **Sản phẩm phụ trách:** ket-qua/triage.json; ket-qua/sample40.json.
- [Phân công chung](../../TEAM.md) · [File công việc và tiến độ](../../work/2A202603137_LeDucLuong.md) · [Báo cáo nhóm](group_report.md).

Mẫu ghi nhận kết quả thực tế, sử dụng số liệu tổng hợp và dẫn nguồn kiểm chứng. Theo dõi công việc và đánh dấu tiến độ trong file riêng tại `work/`.

## 1. Công việc thực tế đã thực hiện

Chỉ điền sau khi làm; không chuyển nguyên kế hoạch thành thành tích. Có thể thêm dòng.

| Chặng | Việc thực tế / phạm vi đóng góp | Kết quả tổng hợp | File / commit kiểm chứng | Người nhận / thời điểm |
| --- | --- | --- | --- | --- |
| T1 / Chuẩn bị T4 | Kiểm `student_pack/` bằng `check_setup.py`; tạo mẫu cố định theo mã `168` và đối chiếu khớp với `error_triage.html` | `Sẵn sàng.` (exit 0); 40 episode duy nhất trên tổng 1.009 (`cls 2, fp 8, id 18, miss 8, size 2, yaw 2`), khớp 40/40 với hàm `sampleEps('168')` | `ket-qua/sample40.json`, commit `32e495d` | Cả nhóm / 15/12/2026 |
| T4 (phân loại) | Phân loại độc lập 8 episode vị trí 17–24 (có hỗ trợ AI chạy kiểm tra số liệu `evalkit` và LiDAR BEV) và tiếp nhận phản biện chéo từ Nguyễn Đăng Khoa | 8/8 episode có mã và bằng chứng số (`2 MDL`, `3 LBL`, `3 SNS`, `0 PRC`); thống nhất 5/5 vị trí 17–21 với Khoa | `local/luong_triage_17_24.json`, `work/2A202603137_LeDucLuong.md`, `work/2A202603168_triage.md` (commit `2019d42`) | Đã đồng thuận 17–21; chờ hợp nhất 40/40 trước phút 90 |
| T4 (phản biện) | Kiểm độc lập 5 episode vị trí 25–29 của Trịnh Xuân Toàn, bổ sung kiểm tra lệch khung `df=±1` và phạm vi BEV | 5/5 episode thống nhất mã gốc (`3 PRC`, `1 LBL`, `1 MDL`) và đã cập nhật đủ bằng chứng số | `work/2A202603137_LeDucLuong.md`, `work/2A202603121_TrinhXuanToan.md` (commit `c3187a5`) | Đã chốt với Toàn / 15/12/2026 |
| T4 (hợp nhất) | Tiếp nhận phần triage của cả 5 thành viên (Hùng 01–08, Khoa 09–16, Lượng 17–24, Toàn 25–32, Thắng 33–40), rà soát phản biện chéo, hợp nhất 40/40 vào `ket-qua/triage.json`, kiểm chuẩn bằng Python + JS của `error_triage.html` và lập bàn giao thống kê cùng 10 ứng viên `LBL` | Đủ 40/40 episode duy nhất khớp `sample40.json`, 40/40 bằng chứng có số (`17 MDL [42,5%]`, `10 LBL [25,0%]` gồm 1 mã tạm, `8 SNS [20,0%]`, `5 PRC [12,5%]`); `skip=0, dup=0, noNum=0` | `ket-qua/triage.json` (commit `959a436`), `ket-qua/sample40.json`, `work/2A202603137_triage_handoff.md` | Đã bàn giao Khoa/Thắng/Toàn trên `main`; chờ người dùng gửi kênh coach |
| T6 / T7 (chuẩn bị) | Soạn ghi chú trình bày Slide 4 và 6 câu hỏi chất vấn có căn cứ số liệu (có hỗ trợ AI tổng hợp từ nguồn đã kiểm) | Đủ kịch bản 60–75 giây và 6 câu trả lời chất vấn kèm giới hạn chưa kiểm | `work/2A202603137_present_notes.md` | Lê Đức Lượng tự rà và trình bày |

**Vướng mắc / hỗ trợ cần thiết:** Toàn bộ sản phẩm chuyên môn của Trưởng phân loại (`ket-qua/sample40.json`, `ket-qua/triage.json` 40/40, bàn giao thống kê & 10/40 `LBL`) đã đẩy lên `main`; còn 4 thao tác cá nhân của sinh viên: gửi `triage.json` + `sample40.json` qua kênh coach (phút 90), tự điền `Điều bản thân đã học` và 3 câu `Exit ticket` (trước phút 135 / phút 175–180), và nộp URL repo lên LMS.

## 2. Kiểm chứng và điều đã học

- Kết quả đã kiểm bằng số liệu tổng hợp: `check_setup.py` đạt `Sẵn sàng.`; `ket-qua/sample40.json` khớp 40/40 với `error_triage.html` (mã `168`, `v2`, `BEV IoU >= 0,3`); đã hoàn thành 8/8 phân loại cá nhân (`2 MDL`, `3 LBL`, `3 SNS`, `0 PRC`), thống nhất 5/5 phản biện với Khoa (`17–21`) và 5/5 phản biện với Toàn (`25–29`); đã hợp nhất và kiểm đạt 40/40 vào `ket-qua/triage.json` (`17 MDL = 42,5%`, `10 LBL = 25,0%` gồm 1 mã tạm, `8 SNS = 20,0%`, `5 PRC = 12,5%`, `skip=0`, `dup=0`, `noNum=0`).
- Lệnh / cách kiểm, giao thức, nguồn file: `python check_setup.py`, `python -m evalkit --sample 168`, đối chiếu Node chạy nguyên hàm `fnv1a`/`sampleEps('168')` và logic `importTriage` của `error_triage.html` trên `student_pack/triage_data.js`, tính SHA-256 cho hai tệp nộp, và kiểm tra cục bộ bằng `evalkit.load_seq`, `match_all`, `build_episodes`, `support.csv`, `ego.json`, `bev_points.json` (giao thức mặc định `BEV IoU >= 0,3`, khớp tham lam, không xét class).
- Kết luận và giới hạn phép kiểm: Phân tích định lượng 40/40 tách rõ 4 nhóm nguyên nhân (riêng 18 episode `id` tách thành `6 MDL`, `5 LBL`, `7 SNS`; toàn bộ `5 PRC` tập trung sau khoảng đứt `f=21` của `sequence_03`). Mẫu 40 chỉ lấy trên `v2` và ưu tiên episode cấu trúc (`24/40`) nên không quy trực tiếp tỉ lệ nguyên nhân mẫu sang phần giảm recall `v1 → v2` mà không đối chiếu cùng hộp/frame hai bản; trường hợp mã tạm `cls` (vị trí 13) vẫn cần bảng class chính thức/camera; chưa có xác nhận đã gửi kênh coach hay nộp LMS.
- Điều bản thân đã học: [tự điền sau khi làm].

## 3. Exit ticket cá nhân

Theo [mẫu của đề](../../templates/exit_ticket.md); mỗi người tự trả lời và gửi theo quy định lớp.

1. Phép đo nào phân biệt lỗi nhãn với lỗi mô hình khi đều xuất hiện miss, và vì sao? [điền]
2. Vì sao dùng episode thay cho frame lỗi? Nêu ví dụ thực tế của nhóm khi hai cách đếm cho kết luận khác. [điền]
3. Kết luận nào còn chưa chắc chắn, và phép đo nào giúp kiểm chứng? [điền]
