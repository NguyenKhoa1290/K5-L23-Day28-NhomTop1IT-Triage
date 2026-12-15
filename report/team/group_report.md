# Báo cáo gửi đội mô hình — Top1IT · Mã 168

**Ngày:** 15/12/2026 (GMT+7). **Trạng thái:** bản dự thảo có số liệu kiểm chứng; chờ Lượng hợp nhất T4 và nhóm chốt quyết định. Phân công: [TEAM.md](../../TEAM.md); tiến độ: [work/](../../work/README.md).

| Thành viên | MSSV | Phần phụ trách |
| --- | --- | --- |
| Phạm Văn Hùng | 2A202603161 | Đánh giá, cắt lát, trọng số |
| Nguyễn Đăng Khoa | 2A202603168 | Nhóm trưởng, điều phối |
| Lê Đức Lượng | 2A202603137 | Phân loại, hợp nhất |
| Trịnh Xuân Toàn | 2A202603121 | Sửa nhãn |
| Bùi Văn Thắng | 2A202603150 | Báo cáo, quyết định, slide |

## Kết luận (2 câu)

Recall v2 giảm 3,59 điểm phần trăm, trong đó class 5 mất ròng 210/245 TP; IDSW tăng 49 lên 94. Theo bàn giao Khoa, đề xuất **Rework** để kiểm đồng bộ frame, xác minh nhãn và tái đánh giá trước khi nhóm chốt quyết định; chưa đủ chứng cứ quy toàn bộ mức giảm recall cho từng nguyên nhân.

## Chỉ số và phân loại nguyên nhân

Giao thức: BEV IoU ≥ 0,3, khớp tham lam không xét class; cộng tử số/mẫu số 5 sequence, IDSW theo lần khớp gần nhất. Nguồn: [metrics](../../ket-qua/metrics_repro.md), [slices](../../ket-qua/slices.md); kiểm độc lập bằng evalkit.

| Chỉ số | v1 | v2 | v2 − v1 |
| --- | --- | --- | --- |
| Recall | 5683/6816 = 83,38% | 5438/6816 = 79,78% | −3,59 điểm % |
| Precision | 5683/5869 = 96,83% | 5438/5673 = 95,86% | −0,97 điểm % |
| IDSW / Frag | 49 / 207 | 94 / 225 | +45 / +18 |

**Mẫu 40 v2:** Lượng đã tiếp nhận 32/40 JSON, còn chờ 01–08 của Hùng; chưa có triage.json hợp nhất, nên chưa báo tỉ lệ MDL/LBL/SNS/PRC của cả nhóm. Riêng 8 episode Thắng đã bàn giao: MDL 3/8, LBL 2/8, SNS 1/8, PRC 2/8; SNS còn yếu tố chưa chắc chắn. Không ngoại suy tỉ lệ mẫu ưu tiên loại lỗi này thành phần giảm recall; cần đối chiếu cùng hộp/frame hai bản. [Nguồn bàn giao](../../work/2A202603150_triage.md).

## Ba phát hiện và khuyến nghị

| Nguyên nhân / bằng chứng | Khuyến nghị | Ưu tiên / đầu mối đề xuất |
| --- | --- | --- |
| MDL: class 5 recall 441/522 → 231/522; 156/210 hộp mất có ≥30 điểm, toàn bộ 210 ở 10–50m | Rà bỏ sót v2 và kiểm lại trên tập nhãn/đồng bộ đã xác minh | P0 · Hùng đo, đội mô hình sửa |
| PRC: seq03 f23–27 khớp nhãn frame trước 30/30, 20/20, 16/16, 10/10, 6/6 dự đoán; cùng frame chỉ 1 hộp/frame | Kiểm timestamp, thứ tự xuất nhãn, sửa căn nguyên rồi đo lại cả v1/v2 | P0 · Khoa phối hợp nguồn dữ liệu |
| LBL/SNS: 29 thao tác sửa nhãn đã lập; lát <8 điểm recall 73/888 → 71/888 | Rà nhãn độc lập, tách vùng thiếu điểm khỏi lỗi mô hình; không xóa nhãn chỉ vì ít điểm | P1 · Toàn, Lượng |

## Sửa nhãn và recall có trọng số

[fixes.csv](../../ket-qua/fixes.csv): 29 thao tác (10 delete_label, 10 merge, 4 split, 5 set_class). Theo [bàn giao Toàn](../../work/2A202603121_fixes_rationale.md): dòng 1–3 xử lý track đứt/nhãn trùng IoU 0,908–0,960; dòng 4–11 sửa hai cặp tráo ID; dòng 12–29 xử lý nhãn rỗng, đứt track và class lẻ. Toàn báo 29/29 hợp lệ; đã bỏ một thao tác xóa vùng nghi SNS theo góp ý Khoa; chờ Khoa kiểm lại bản 29 dòng, coach chưa chấm chất lượng khôi phục. Ba ca thiếu nhãn không sửa được bằng schema hiện tại; một ca class giữ ngoài vì thiếu chứng cứ.

Trọng số theo Hùng và [bàn giao Khoa](../../work/2A202603168_decision_handoff.md): class 1–3 = 1, class 4–5 = 2; ưu tiên nhóm tham gia giao thông dễ bị tổn thương, chưa hiệu chỉnh theo rủi ro thực nghiệm. Dùng cùng trọng số dương hai bản: v1 **7231/8658 = 83,52%**, v2 **6762/8658 = 78,10%** (giảm **5,42** điểm, so recall thường giảm 3,59); IDSW báo riêng. Tên class 4/5 chỉ là quy ước tạm và đang có nghi vấn đảo tên theo kích thước; giữ mã số, chờ nguồn chính thức; lý do trọng số đã được Khoa bàn giao để tiếp tục T6.

## Quyết định đề xuất và điều kiện

**Rework (theo bàn giao Khoa, chưa tuyên bố đồng thuận tập thể):** Lượng hợp nhất 40/40 và chốt bất đồng; Khoa kiểm T5; xác minh class và đồng bộ; Hùng đo lại, báo riêng class 5/IDSW và sai số sau sửa. Điều kiện chi tiết tại [decision.md](../../ket-qua/decision.md); PDF 5 trang [present.pdf](../../ket-qua/present.pdf) là bản nháp đến khi đủ các đầu vào trên. Không xác nhận đã nộp/tag hoặc trình bày.
