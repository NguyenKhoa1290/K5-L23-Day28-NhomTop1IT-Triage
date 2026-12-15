# Ghi chú trình bày và bàn giao — Bùi Văn Thắng, 2A202603150

Bản chuẩn bị có hỗ trợ AI, chưa xác nhận đã tập nói, được phân người nói hoặc đã trình bày. PDF: [present.pdf](../ket-qua/present.pdf); tạo lại bằng `python work/export_present.py` (cần reportlab 4.x và font Arial hỗ trợ tiếng Việt).

## Kịch bản 6 phút đề xuất

| Slide | Thời gian | Người nói đề xuất | Ý chính |
| --- | --- | --- | --- |
| 1 | 0:00–1:00 | Khoa | Câu hỏi độc lập, dữ liệu, giao thức, giới hạn lấy mẫu. |
| 2 | 1:00–2:00 | Hùng | Recall giảm 3,59 điểm, precision giảm 0,97 điểm; IDSW tăng 45, Frag tăng 18. |
| 3 | 2:00–3:15 | Hùng / Thắng | Class 5 mất 210/245 TP (156/210 hộp có ≥ 30 điểm); trọng số 1–3=1, 4–5=2 làm mức giảm thành 5,42 điểm (`83,52% → 78,10%`), giữ mã số gốc do class 4/5 nghi đảo tên tạm. |
| 4 | 3:15–4:45 | Lượng / Toàn | T4 đủ `40/40` (`MDL 17/40 = 42,5%`, `LBL 10/40 = 25%` gồm 1 mã tạm `#13`, `SNS 8/40 = 20%`, `PRC 5/40 = 12,5%`); `29/29` thao tác sửa hợp lệ 0 lỗi (`10 xóa, 10 gộp, 4 tách, 5 sửa class`), 3 ca thiếu nhãn ngoài schema và 1 ca class chưa đủ chứng cứ. |
| 5 | 4:45–6:00 | Thắng | Quyết định **Hold phát hành v2** (đã xác nhận), kèm Rework mô hình/nhãn/đồng bộ `seq03` và Hold nguyên nhân vật lý cảm biến; nêu điều kiện đo lại, đầu mối và kết quả coach `[chưa có]`. |

## Chất vấn 2 phút: căn cứ cần nắm

- Vì sao chọn **Hold phát hành** kèm các việc **Rework**? Recall v2 giảm `3,59` điểm (`5.683 → 5.438/6.816`), class 5 mất `210/245` TP và IDSW tăng `49 → 94`, đồng thời có lỗi nhãn và lệch frame `seq03`; cần khắc phục và đo lại trên cùng GT/giao thức trước khi xét Release.
- Vì sao không quy `17/40 MDL (42,5%)` thành `42,5%` phần giảm recall? Mẫu 40 chỉ lấy trên v2 và ưu tiên episode cấu trúc (`24/40`), đơn vị episode khác hộp/frame và có cơ chế chồng lấn; muốn quy chênh lệch phải so cùng hộp/frame giữa hai bản (như lát class 5 mất `210/245` TP).
- Tại sao `PRC` ở `seq03` không giải thích phần giảm recall v1→v2? Hùng kiểm cả 5 sequence (`de9c600`) và Thắng kiểm độc lập xác nhận chỉ `seq03 f23–30` lệch `+1` frame (`f23–27` khớp nhãn frame trước `30/30 → 6/6`, cùng frame cả v1/v2 đều `7/83` TP) → kéo recall tuyệt đối cả hai bản xuống như nhau, chênh TP giữa v1 và v2 bằng `0` trên đoạn này.
- Vì sao 0 điểm không luôn là `LBL`? Có thể mất điểm theo cung góc LiDAR (`seq03 f38–50`, `seq04 f18–24`) hoặc che khuất; phải kiểm lịch sử, cung góc xung quanh và cả v1/v2 trước khi sửa (nhóm đã bỏ thao tác xóa `seq05 L1488` nghi SNS khỏi `fixes.csv`).
- Trọng số 2:1 có phải chuẩn? Không. Đây là lựa chọn ưu tiên nhóm dễ bị tổn thương (class 4–5 = 2, class 1–3 = 1), dùng cùng bộ trọng số cho cả v1/v2; chưa hiệu chỉnh theo rủi ro tai nạn, giữ mã số gốc vì tên class 4/5 còn tạm.

## Câu trả lời exit ticket gợi ý để Thắng tự rà và gửi

1. Với miss, kiểm số điểm, hình học và tính liên tục nhãn rồi so v1/v2 cùng frame: phần Thắng có 3 frame đủ 40–603 điểm, v1 khớp nhưng v2 không có hộp chồng lấn, hỗ trợ MDL. Không dùng đồng thuận mô hình như nhãn chuẩn.
2. Frame đếm lặp lỗi kéo dài; episode gộp cùng track/cùng loại và khoảng trống tối đa 2 frame. Phần Thắng có 2 episode LBL dài 5 và 4 frame lỗi, 3 MDL dài 3,4,3 frame, 2 PRC dài 3 và 4 frame, 1 SNS dài 3 frame. Theo episode: MDL nhiều nhất 3/8; theo frame lỗi: MDL 10, LBL 9, PRC 7, SNS 3. Ví dụ LBL và PRC bằng nhau 2 episode nhưng khác 9 và 7 frame; đây không phải cùng thước đo mức độ ảnh hưởng.
3. Chưa chắc SNS có giải thích trọn trường hợp có 21 điểm nhưng cả hai bản vẫn miss: cần kiểm vùng che khuất, chiều cao/phân bố điểm và nhãn độc lập; giữ ghi chú khả năng lỗi chung mô hình.

## Điều kiện bàn giao cuối

T4 đã đủ `40/40` (`959a436`), T5 chốt `29/29` hợp lệ (`7498139`/`cde4e40`), quyết định **Hold** đã xác nhận (`e297640`), báo cáo nhóm 1 trang A4 và PDF 5 trang đã cập nhật đồng bộ. Còn lại trước khi đóng buổi: Hùng và Lượng chốt đồng bộ câu evidence `#01` (nếu cập nhật bản chung), Lượng hoàn thiện phần cá nhân còn trống, Thắng tự điền *Điều bản thân đã học*, cả nhóm xác nhận người nói/trình bày, tự gửi exit ticket + nộp URL LMS và Khoa tự tạo/push tag `fixes-d28`, `nop-d28`.

## Bổ sung từ Hùng de9c600

Trong seq03 f23–30, cùng frame v1/v2 đều 7/83 TP; Thắng đã kiểm độc lập bằng load_seq/match_all. Không nói lỗi lệch frame này giải thích phần suy giảm recall v2: nó làm thấp recall tuyệt đối của cả hai bản, còn chênh TP ở đoạn kiểm là 0. Kiểm dịch frame là chẩn đoán, không thay chỉ số chính thức.

## Quyết định đã xác nhận

Thắng chốt Hold ngày 15/12/2026. Khi trình bày kết luận, nói “Quyết định là Hold phát hành v2; cần khắc phục mô hình, nhãn và đồng bộ, rồi đánh giá lại theo điều kiện đã nêu”. Không còn gọi Hold là phương án chờ chốt; chưa xác nhận đã trình bày/nộp.
