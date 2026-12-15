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
| T4 (hợp nhất) | Tiếp nhận và kiểm rà phần triage đã bàn giao của Khoa (09–16), Toàn (25–32) và Thắng (33–40); xác nhận `#40 (SNS)`; tổng hợp ứng viên `LBL` gửi Toàn | Đã nhận đủ mảng JSON 32/40 episode (`12 MDL`, `8 LBL` gồm 1 mã tạm, `7 SNS`, `5 PRC`); chờ mảng JSON `01–08` của Hùng để chốt 40/40 | `work/2A202603137_LeDucLuong.md`, `work/2A202603168_triage.md`, `work/2A202603121_triage.md`, `work/2A202603150_triage.md` | Chờ Hùng (01–08) trước phút 90 |

**Vướng mắc / hỗ trợ cần thiết:** Chỉ còn chờ Phạm Văn Hùng đẩy mảng JSON chính thức `01–08` để hợp nhất đủ `40/40` vào `ket-qua/triage.json` trước phút 90, sau đó bàn giao thống kê nguyên nhân cuối cho Thắng và danh sách `LBL` đầy đủ cho Toàn/Khoa.

## 2. Kiểm chứng và điều đã học

- Kết quả đã kiểm bằng số liệu tổng hợp: `check_setup.py` đạt `Sẵn sàng.`; `ket-qua/sample40.json` khớp 40/40 với `error_triage.html` (mã `168`, `v2`, `BEV IoU >= 0,3`); đã hoàn thành 8/8 phân loại cá nhân (`2 MDL`, `3 LBL`, `3 SNS`, `0 PRC`), thống nhất 5/5 phản biện với Khoa (`17–21`) và 5/5 phản biện với Toàn (`25–29`); đã tiếp nhận và rà soát 32/40 mảng JSON của 4 thành viên (`12 MDL`, `8 LBL` gồm 1 mã tạm, `7 SNS`, `5 PRC`); bản hợp nhất nhóm `ket-qua/triage.json` 40/40: [chưa chốt].
- Lệnh / cách kiểm, giao thức, nguồn file: `python check_setup.py`, `python -m evalkit --sample 168`, đối chiếu JS `fnv1a`/`sampleEps('168')` trên `student_pack/triage_data.js`, và script kiểm tra cục bộ dùng `evalkit.load_seq`, `match_all`, `build_episodes`, `support.csv`, `ego.json`, `bev_points.json` (giao thức mặc định `BEV IoU >= 0,3`, khớp tham lam, không xét class).
- Kết luận và giới hạn phép kiểm: Phân tích định lượng đã tách rõ 3 cơ chế khác nhau trong cùng nhóm lỗi `id` (mất điểm LiDAR theo cung góc `SNS`, tráo track ID nhãn `LBL`, và bỏ sót class 5 ở v2 `MDL`) cũng như chứng minh lệch `+1` frame sau khoảng đứt `f=21` ở `sequence_03`; vẫn còn thiếu 8/40 mảng JSON chính thức của Hùng (`01–08`) để xuất `ket-qua/triage.json` và chưa kiểm trực quan camera cho trường hợp mã tạm `cls` (vị trí 13).
- Điều bản thân đã học: [tự điền sau khi làm].

## 3. Exit ticket cá nhân

Theo [mẫu của đề](../../templates/exit_ticket.md); mỗi người tự trả lời và gửi theo quy định lớp.

1. Phép đo nào phân biệt lỗi nhãn với lỗi mô hình khi đều xuất hiện miss, và vì sao? [điền]
2. Vì sao dùng episode thay cho frame lỗi? Nêu ví dụ thực tế của nhóm khi hai cách đếm cho kết luận khác. [điền]
3. Kết luận nào còn chưa chắc chắn, và phép đo nào giúp kiểm chứng? [điền]
