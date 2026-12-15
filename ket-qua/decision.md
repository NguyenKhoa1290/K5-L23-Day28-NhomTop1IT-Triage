# Quyết định — Top1IT · Mã 168

Người tổng hợp: Bùi Văn Thắng — 2A202603150. Ngày 15/12/2026 (GMT+7). **Quyết định: HOLD**, theo xác nhận trực tiếp của Thắng trong hội thoại ngày 15/12/2026. Chưa xác nhận đã nộp bài. Căn cứ chuyên môn: [bàn giao Khoa](../work/2A202603168_decision_handoff.md).

| Đối tượng | Quyết định / hướng xử lý | Bằng chứng | Điều kiện / phép đo / đầu mối đề xuất |
| --- | --- | --- | --- |
| Phát hành mô hình v2 | **Hold** | Recall 5683/6816 → 5438/6816, class 5 mất ròng 210 TP; IDSW 49 → 94. Chưa tách hoàn toàn ảnh hưởng nhãn/đồng bộ. | Đội mô hình sửa phát hiện class 5 và liên kết ID/yaw; Hùng tái đo v1/v2 trên cùng tập đã xác minh; báo recall class 5, precision, IDSW/Frag. Ngưỡng tham chiếu đề xuất: class 5 không thấp hơn v1 441/522 và IDSW không vượt v1 49 khi đánh giá trên tập/giao thức ban đầu. Nếu đổi nhãn phải tính lại baseline v1 và ngưỡng tương ứng; nhóm xác nhận trước lần đo tiếp theo. |
| Bộ nhãn | Rework | 29 thao tác trong fixes.csv; nhãn trùng, đứt/tráo ID và class lẻ có căn cứ tại bàn giao Toàn; 3 ca thiếu nhãn ngoài schema, 1 ca class chưa đủ chứng cứ. | Toàn và Khoa đã kiểm tuần tự 29 thao tác hợp lệ, 0 lỗi (cde4e40); giữ bằng chứng kiểm; Lượng chốt bất đồng; nhờ nguồn dữ liệu bổ sung nhãn thiếu theo công cụ được phép, không sửa theo dự đoán. Giữ kết quả coach là chưa có. Hoàn tất trước khi đóng gói hồ sơ cuối. |
| Đồng bộ seq03 | Rework | Hùng kiểm cả 5 sequence/cả hai bản (de9c600): lệch frame ở seq03 f23–30; cùng frame v1/v2 đều 7/83 TP. Thắng kiểm độc lập lại 7/83 ở cả hai bản. Lỗi này ảnh hưởng recall tuyệt đối, không tạo chênh TP giữa hai bản trong đoạn đó; không quy phần suy giảm v2 cho PRC từ tỉ lệ episode. | Khoa phối hợp nguồn dữ liệu kiểm timestamp, export/index sau gap; sửa nguồn lệch thay vì dịch từng hộp để tăng điểm. Hùng đo lại giao thức cùng frame và kiểm v1/v2 trên cả 5 sequence trước khi cân nhắc Release. |
| Cảm biến / vùng thiếu điểm | Hold | Lát <8 điểm chỉ đạt 73/888 và 71/888; episode SNS phần Thắng có 6/21/0 điểm, cả hai bản cùng bỏ sót. | Lượng/Toàn kiểm vùng che khuất, point cloud đầy đủ và độ liên tục; chưa quy 0 điểm thành nhãn sai hoặc xác nhận hỏng phần cứng. Hoàn tất phép đo phân biệt trước khi chốt nguyên nhân chưa chắc chắn. |

## Phạm vi quyết định phát hành

Thắng đã xác nhận **Hold phát hành v2**. Theo [góp ý Khoa](../work/2A202603168_pdf_review.md), **Rework mô hình/nhãn/đồng bộ** là các công việc khắc phục để xét phát hành lại. Hold nguyên nhân vật lý vùng mất điểm vì chưa đủ log/raw scan để kết luận phần cứng. Phân biệt phạm vi này trong báo cáo và slide; không gọi mọi lỗi là thiếu chứng cứ, nguồn chốt quyết định là xác nhận của Thắng, không suy thêm rằng đã triển khai hoặc đã nộp.

## Điều kiện chốt hồ sơ

Lượng đã bàn giao triage.json; Thắng kiểm 40/40 ID duy nhất đúng mẫu, evidence có số 40/40; phân bố MDL 17, LBL 10, SNS 8, PRC 5 (mẫu số 40). Giữ mã LBL tạm và ghi chú SNS chồng lấn; Khoa đã xác nhận fixes 29/29 hợp lệ (cde4e40); dùng trọng số theo bàn giao Khoa, giữ mã class và giới hạn ánh xạ tạm; Thắng đã cập nhật báo cáo/PDF theo T4; quyết định Hold đã được Thắng xác nhận; nhóm rà hồ sơ trước khi nộp. Không cần chờ coach trả điểm để tạo bản đề xuất, nhưng không tự điền điểm khôi phục.

Nguồn: [metrics](metrics_repro.md), [slices](slices.md), [fixes](fixes.csv), [căn cứ sửa](../work/2A202603121_fixes_rationale.md), [kiểm episode của Thắng](../work/2A202603150_triage.md). Các đầu mối và ngưỡng trên là đề xuất bàn giao, chưa xác nhận họ đã thực hiện hoặc chấp nhận.
