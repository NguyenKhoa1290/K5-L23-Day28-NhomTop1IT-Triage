# Ghi chú trình bày — Nguyễn Đăng Khoa, 2A202603168

Mã nhóm 168. Bản chuẩn bị có hỗ trợ AI; Khoa rà lại, tập nói và tự trình bày. Đây không phải xác nhận đã hoàn thành trình bày. Số liệu nguồn: ket-qua/metrics_repro.md, ket-qua/slices.md và work/2A202603168_triage.md.

## Phần mở đầu dự kiến khoảng 45–60 giây

“Nhóm Top1IT dùng student_pack đã kiểm thiết lập, đối sánh BEV IoU từ 0,3 và gộp bằng cộng tử số/mẫu số. Recall tái lập giảm từ 83,4% xuống 79,8%, IDSW tăng 49 lên 94. Nhóm giữ cố định mẫu 40 episode theo mã 168 và phân công mỗi người 8 episode, ít nhất 5 lượt phản biện. Riêng phần tôi nhận có 3 MDL, 2 LBL, 3 SNS; một mã LBL liên quan class vẫn là tạm. Các con số theo nguyên nhân chỉ mô tả phần mẫu đã kiểm, chưa phải phân rã 3,6 điểm giảm recall của toàn bộ dữ liệu.”

Chỉ dùng số 40/40 đã hoàn tất và quyết định Release/Hold/Rework khi Lượng/Thắng đã bàn giao và Khoa kiểm bản nhóm; hiện chưa đủ căn cứ để nói các phần đó đã xong.

## Câu hỏi chất vấn cần chuẩn bị

| Câu hỏi | Căn cứ trả lời |
| --- | --- |
| Vì sao ID switch không mặc định là MDL? | Trong phần Khoa có tráo liên kết chỉ ở v2, mất điểm LiDAR theo vùng ở cả hai bản và tráo ID nhãn. Cần so v1/v2, điểm và tính liên tục nhãn. |
| Vì sao frame hiện tại nhiều điểm vẫn có thể nghi SNS? | Xem cả lịch sử mất/hồi điểm trước đó: ID có thể đổi khi bám lại sau vùng 0 điểm, không chỉ do chất lượng frame hiện tại. |
| Vì sao chưa sửa class khi cả v1/v2 đồng ý? | Đồng thuận mô hình không phải nhãn chuẩn; class map còn tạm và cần kiểm nguồn/ảnh độc lập. |
| Vì sao tỉ lệ nguyên nhân không trực tiếp giải thích giảm recall? | Mẫu v2 ưu tiên một số loại episode; phải đối chiếu cùng hộp/frame v1/v2 và xử lý lấy mẫu trước khi quy phần chênh lệch. |
| BEV 0 điểm có chứng minh support sai không? | Không. BEV là bản lấy mẫu 3.000 điểm/frame; dùng support làm số gốc, chỉ dùng sự mất điểm theo cả vùng và nhiều frame làm kiểm tra bổ sung. |

## Phần người dùng tự thực hiện

Tập nói cùng nhóm; xác nhận phần trình bày với Thắng; tự gửi bài/exit ticket và tạo tag nộp khi hồ sơ đã chốt. Bản chuẩn bị này không gửi tin nhắn cho ai.
