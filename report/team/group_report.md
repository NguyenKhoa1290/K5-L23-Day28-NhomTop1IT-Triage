# Báo cáo gửi đội mô hình — Top1IT · Mã 168

**Ngày:** 15/12/2026 (GMT+7). **Dự thảo:** chờ triage 40/40; chưa xác nhận đồng thuận tập thể/nộp bài. [Phân công](../../TEAM.md) · [Tiến độ](../../work/README.md).

| Thành viên | MSSV | Phụ trách |
| --- | --- | --- |
| Phạm Văn Hùng | 2A202603161 | Đánh giá, cắt lát, trọng số |
| Nguyễn Đăng Khoa | 2A202603168 | Nhóm trưởng, điều phối |
| Lê Đức Lượng | 2A202603137 | Phân loại, hợp nhất |
| Trịnh Xuân Toàn | 2A202603121 | Sửa nhãn |
| Bùi Văn Thắng | 2A202603150 | Báo cáo, quyết định, slide |

## Kết luận (2 câu)

Recall v2 giảm 3,59 điểm phần trăm, class 5 mất ròng 210/245 TP; IDSW tăng 49 lên 94. Theo [bàn giao Khoa](../../work/2A202603168_pdf_review.md), đề xuất **Hold phát hành**, **Rework mô hình/nhãn/đồng bộ**, rồi đo lại trước khi xét Release; chưa quy toàn bộ giảm recall cho từng nguyên nhân.

## Chỉ số và nguyên nhân

Giao thức: BEV IoU ≥0,3, khớp tham lam không xét class; cộng tử số/mẫu số 5 sequence. IDSW dùng lần khớp gần nhất. [Nguồn metrics](../../ket-qua/metrics_repro.md), [slices](../../ket-qua/slices.md).

| Chỉ số | v1 | v2 | Chênh lệch |
| --- | --- | --- | --- |
| Recall | 5683/6816 = 83,38% | 5438/6816 = 79,78% | −3,59 điểm % |
| Precision | 5683/5869 = 96,83% | 5438/5673 = 95,86% | −0,97 điểm % |
| IDSW / Frag | 49 / 207 | 94 / 225 | +45 / +18 |

Đã có các phần bàn giao và [JSON 01–08 do Khoa chuẩn hóa](../../work/2A202603168_support_01_08.md); chờ Lượng xuất triage.json cuối, chưa báo phân bố nguyên nhân cả nhóm. Riêng 8 episode Thắng: **MDL 3/8, LBL 2/8, SNS 1/8, PRC 2/8**; Lượng giữ yếu tố chồng lấn ở SNS. Mẫu ưu tiên loại lỗi v2 nên tỉ lệ episode không trực tiếp phân rã giảm recall; cần so cùng hộp/frame hai bản. [Bàn giao](../../work/2A202603150_triage.md).

## Ba phát hiện và khuyến nghị

| Nguyên nhân / bằng chứng | Khuyến nghị / ưu tiên / đầu mối |
| --- | --- |
| MDL: class 5 từ 441/522 xuống 231/522; 156/210 hộp mất có ≥30 điểm | Rà phát hiện class 5, liên kết ID/yaw; đo lại trên cùng nhãn đã QC. P0 · đội mô hình/Hùng. |
| PRC: seq03 f23–30 cả hai bản cùng khớp 7/83 nhãn; lệch frame kéo recall tuyệt đối xuống, không tạo chênh TP v1–v2 trong đoạn này | Kiểm timestamp/index sau gap, sửa nguồn đồng bộ. P0 · Khoa/đầu mối dữ liệu. |
| LBL/SNS: nhãn trùng IoU 0,908–0,960; lát <8 điểm chỉ đạt 73/888→71/888 | Rà nhãn độc lập và vùng thiếu điểm; không xóa chỉ vì 0 điểm. P1 · Toàn/Lượng. |

## Sửa nhãn và trọng số

[fixes.csv](../../ket-qua/fixes.csv): **29 thao tác** (10 xóa, 10 gộp, 4 tách, 5 sửa class); Toàn và [Khoa kiểm 29/29 hợp lệ, 0 lỗi](../../work/2A202603168_fixes_review.md). Dòng 1–3 sửa track đứt/nhãn trùng; 4–11 sửa hai cặp tráo ID; 12–29 xử lý nhãn rỗng có đối chứng, đứt track và class lẻ. Đã bỏ một thao tác xóa vùng nghi SNS; giữ ngoài 3 ca thiếu nhãn vì schema không có thêm hộp và 1 ca class thiếu chứng cứ. [Căn cứ Toàn](../../work/2A202603121_fixes_rationale.md); chất lượng khôi phục theo coach: **chưa có**.

Trọng số theo [Hùng/Khoa](../../work/2A202603168_decision_handoff.md): class 1–3=1, 4–5=2, ưu tiên nhóm dễ bị tổn thương theo ánh xạ tạm; chưa hiệu chỉnh theo rủi ro thực nghiệm. Cùng bộ trọng số dương: **v1 7231/8658=83,52%; v2 6762/8658=78,10%**, giảm **5,42 điểm** (recall thường giảm 3,59); IDSW báo riêng. Giữ mã class vì tên 4/5 còn nghi đảo, không đổi số liệu theo suy đoán tên.

## Quyết định có điều kiện

**Hold phát hành; Rework mô hình/nhãn/đồng bộ.** Lượng chốt 40/40; đội mô hình/đầu mối dữ liệu sửa; Hùng đo lại trên cùng phiên bản GT và giao thức, v2 không thấp hơn v1 về recall tổng/class 5, không cao hơn về IDSW. Baseline phải tính lại nếu GT đổi; đây là điều kiện đề xuất, chưa là ngưỡng coach. Chi tiết [decision.md](../../ket-qua/decision.md); [PDF 5 trang](../../ket-qua/present.pdf) còn nháp.
