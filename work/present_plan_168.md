# Kế hoạch và dàn ý 5 slide (`ket-qua/present.pdf`) — Nhóm Top1IT (mã 168)

- **Người giữ:** Bùi Văn Thắng (`2A202603150`, Trưởng báo cáo).
- **Liên kết hồ sơ:** [Báo cáo nhóm](../report/team/group_report.md) · [Quyết định](../ket-qua/decision.md) · [Công việc Thắng](2A202603150_BuiVanThang.md) · [Ghi chú nói của Khoa](2A202603168_present_notes.md).
- **Yêu cầu đề (`docs/lab-day28.html`, mục 10):** 5 slide xuất `ket-qua/present.pdf` trước phút 135 (`13:22:39 GMT+7`); trình bày 6 phút + chất vấn 2 phút; chỉ dùng số tổng hợp, **không đưa ảnh BEV, ảnh camera hay số liệu từng hộp VinFast**.

## Dàn ý 5 slide và trạng thái dữ liệu

| Slide | Chủ đề theo đề | Nội dung chính đã có (nguồn kiểm chứng) | Dữ liệu còn chờ | Thời lượng dự kiến |
| --- | --- | --- | --- | --- |
| **Slide 1** | Giả thuyết và phương pháp | Giả thuyết đội mô hình (quy giảm recall v2 cho nhãn); giao thức độc lập: BEV IoU ≥ 0,3, khớp tham lam, không xét class, gộp 5 sequence (`6.816` hộp nhãn), mẫu cố định 40/1.009 episode theo mã `168` (`sample40.json`), phản biện chéo 5 episode/người, sửa nhãn ≤ 30 thao tác theo LiDAR. | Không (chỉ rà lại sau T4/T5). | ~1′00″ |
| **Slide 2** | Số liệu tái lập v1 vs v2 | Bảng gộp + theo 5 sequence từ [metrics_repro.md](../ket-qua/metrics_repro.md) (đã được Khoa kiểm độc lập tại [2A202603168_coordinator_audit.md](2A202603168_coordinator_audit.md)): Recall `83,4% (5.683/6.816)` → `79,8% (5.438/6.816)` (`−3,6` điểm, `−245 TP`), Precision `96,8%` → `95,9%`, IDSW `49` → `94` (`+45`), Frag `207` → `225` (`+18`); khớp 100% số công bố với giao thức mặc định. | Đủ số liệu (chỉ chốt đồng nhất sau T6). | ~1′00″ |
| **Slide 3** | Cắt lát, thời gian và recall có trọng số | Từ [slices.md](../ket-qua/slices.md) (Khoa đã kiểm độc lập 40/40 ô): **Class 5** tụt `84,5% (441/522)` → `44,3% (231/522)` (`−210/245` hộp, `156/210` có ≥ 30 điểm LiDAR); bỏ class 5 recall chỉ đổi `83,3%` → `82,7%`. Lát `< 8` điểm thấp cả 2 bản (`8,2%` → `8,0%`). Recall có trọng số (4–5 = 2, 1–3 = 1): `83,5% (7.231/8.658)` → `78,1% (6.762/8.658)` (`−5,4` điểm); báo IDSW riêng (`49 → 94`); nêu lưu ý quy ước class tạm & kích thước 4/5. | Chờ nhóm xác nhận tên hiển thị class 4/5 và lý do trọng số 2:1. | ~1′15″ |
| **Slide 4** | Kết quả phân loại 40 episode & sửa nhãn | Khung bảng 4 nguyên nhân `MDL/LBL/SNS/PRC` (`a/40`), giới hạn suy luận mẫu v2 (không quy trực tiếp thành phần giảm recall v1→v2). Đã có số liệu T5 từ [fixes.csv](../ket-qua/fixes.csv) và [2A202603121_fixes_rationale.md](2A202603121_fixes_rationale.md): `30/30` thao tác (`11 delete_label`, `10 merge`, `4 split`, `5 set_class`), kiểm tuần tự 0 lỗi; giữ ngoài `fixes.csv` 1 ca class chưa rõ và 3 ca thiếu nhãn không có `add_label`. | **Chờ `ket-qua/triage.json` 40/40 (Lượng, phút 90)**, kiểm độc lập T5 của Khoa và điểm khôi phục từ coach (`[chưa có]`). | ~1′30″ |
| **Slide 5** | Quyết định, điều kiện và ưu tiên | Quyết định Release / Hold / Rework cho mô hình v2, bộ nhãn và quy trình/cảm biến từ [decision.md](../ket-qua/decision.md); 3 phát hiện gốc, điều kiện mở khóa, người phụ trách và phép đo kiểm chứng tiếp theo. | **Chờ chốt quyết định cuối cùng của cả nhóm sau T4/T5.** | ~1′15″ |

## Chuẩn bị xuất PDF (`ket-qua/present.pdf`)
- Ngay khi nhận `ket-qua/triage.json` và `ket-qua/fixes.csv`, điền số vào [group_report.md](../report/team/group_report.md), [decision.md](../ket-qua/decision.md), dựng 5 slide và xuất `ket-qua/present.pdf`, sau đó kiểm tra trực quan từng trang trước phút 135.
- Phân công trình bày 6′ và chất vấn 2′ (dự kiến): [chờ thống nhất với Khoa, Hùng, Lượng, Toàn trước phút 135].

## Bản PDF nháp đã xuất

Đã tạo [ket-qua/present.pdf](../ket-qua/present.pdf) gồm 5 trang từ [script xuất](export_present.py); render và kiểm trực quan cả 5 trang, không thấy tràn/chồng chữ hoặc lỗi font tiếng Việt. Đây là bản nháp có nhãn chờ T4 và nhóm chốt. Kịch bản 6 phút và chất vấn tại [ghi chú Thắng](2A202603150_present_notes.md). Chưa xác nhận đã nộp đúng mốc hoặc đã trình bày.
