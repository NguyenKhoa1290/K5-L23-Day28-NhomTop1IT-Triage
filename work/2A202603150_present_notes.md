# Ghi chú trình bày và bàn giao — Bùi Văn Thắng, 2A202603150

Bản chuẩn bị có hỗ trợ AI, chưa xác nhận đã tập nói, được phân người nói hoặc đã trình bày. PDF: [present.pdf](../ket-qua/present.pdf); tạo lại bằng `python work/export_present.py` (cần reportlab 4.x và font Arial hỗ trợ tiếng Việt).

## Kịch bản 6 phút đề xuất

| Slide | Thời gian | Người nói đề xuất | Ý chính |
| --- | --- | --- | --- |
| 1 | 0:00–1:00 | Khoa | Câu hỏi độc lập, dữ liệu, giao thức, giới hạn lấy mẫu. |
| 2 | 1:00–2:00 | Hùng | Recall giảm 3,59 điểm, precision giảm 0,97 điểm; IDSW tăng 45, Frag tăng 18. |
| 3 | 2:00–3:15 | Hùng / Thắng | Class 5 mất 210/245 TP; trọng số 1–3=1, 4–5=2 làm mức giảm thành 5,42 điểm. Nêu lý do còn chờ nhóm xác nhận. |
| 4 | 3:15–4:45 | Lượng / Toàn | Chỉ báo phần triage đã có; 29 thao tác sửa, căn cứ và giới hạn schema. Không đọc số cả nhóm khi chưa có bản hợp nhất. |
| 5 | 4:45–6:00 | Thắng | Hold phát hành kèm Rework phần lỗi, căn cứ PRC theo đối chiếu lệch frame; điều kiện đo lại, ai tiếp nhận và điểm còn chờ. |

## Chất vấn 2 phút: căn cứ cần nắm

- Vì sao đề xuất Rework? Recall/IDSW xấu đi và có lệch frame; chưa đủ căn cứ tách lỗi trước khi triển khai. Đây là đề xuất, không giả định nhóm đã đồng ý.
- Vì sao không quy 3/8 MDL thành 37,5% phần giảm recall? Mẫu chỉ là phần v2, ưu tiên loại episode, đơn vị episode khác hộp/frame và có cơ chế chồng lấn.
- Tại sao PRC dù có gap? Không dựa gap đơn thuần: khớp nhãn frame trước ở f23–27 tăng lên 30/30 đến 6/6 dự đoán, cùng frame chỉ 1 hộp/frame. Cần kiểm timestamp để tìm nguồn lệch.
- Vì sao 0 điểm không luôn là LBL? Có thể mất điểm theo vùng hoặc che khuất; phải kiểm lịch sử, vùng xung quanh và cả v1/v2 trước khi sửa.
- Trọng số 2:1 có phải chuẩn? Không. Đây là đề xuất ưu tiên class 4–5, dùng cùng hai bản; chưa hiệu chỉnh theo rủi ro, tên class còn tạm.

## Câu trả lời exit ticket gợi ý để Thắng tự rà và gửi

1. Với miss, kiểm số điểm, hình học và tính liên tục nhãn rồi so v1/v2 cùng frame: phần Thắng có 3 frame đủ 40–603 điểm, v1 khớp nhưng v2 không có hộp chồng lấn, hỗ trợ MDL. Không dùng đồng thuận mô hình như nhãn chuẩn.
2. Frame đếm lặp lỗi kéo dài; episode gộp cùng track/cùng loại và khoảng trống tối đa 2 frame. Phần Thắng có 2 episode LBL dài 5 và 4 frame lỗi, 3 MDL dài 3,4,3 frame, 2 PRC dài 3 và 4 frame, 1 SNS dài 3 frame. Theo episode: MDL nhiều nhất 3/8; theo frame lỗi: MDL 10, LBL 9, PRC 7, SNS 3. Ví dụ LBL và PRC bằng nhau 2 episode nhưng khác 9 và 7 frame; đây không phải cùng thước đo mức độ ảnh hưởng.
3. Chưa chắc SNS có giải thích trọn trường hợp có 21 điểm nhưng cả hai bản vẫn miss: cần kiểm vùng che khuất, chiều cao/phân bố điểm và nhãn độc lập; giữ ghi chú khả năng lỗi chung mô hình.

## Điều kiện bàn giao cuối

Chờ Lượng hợp nhất triage.json, Hùng/Toàn xác nhận phản biện và Khoa kiểm fixes. Cập nhật tổng nguyên nhân, quyết định đồng thuận và bỏ nhãn nháp trên PDF chỉ sau khi có bằng chứng. Chưa gửi LMS/coach hoặc tự xác nhận trình bày. Không tạo tag nộp của nhóm thay Khoa.

## Bổ sung từ Hùng de9c600

Trong seq03 f23–30, cùng frame v1/v2 đều 7/83 TP; Thắng đã kiểm độc lập bằng load_seq/match_all. Không nói lỗi lệch frame này giải thích phần suy giảm recall v2: nó làm thấp recall tuyệt đối của cả hai bản, còn chênh TP ở đoạn kiểm là 0. Kiểm dịch frame là chẩn đoán, không thay chỉ số chính thức.

## Quyết định đã xác nhận

Thắng chốt Hold ngày 15/12/2026. Khi trình bày kết luận, nói “Quyết định là Hold phát hành v2; cần khắc phục mô hình, nhãn và đồng bộ, rồi đánh giá lại theo điều kiện đã nêu”. Không còn gọi Hold là phương án chờ chốt; chưa xác nhận đã trình bày/nộp.
