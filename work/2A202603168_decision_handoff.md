# Đầu vào chốt báo cáo/quyết định — Nguyễn Đăng Khoa, 2A202603168

Bản điều phối có hỗ trợ AI dựa trên số đã kiểm độc lập, gửi Thắng hoàn thiện T6 qua Git; không tuyên bố đã có đồng thuận tập thể hoặc đã triển khai mô hình. Người dùng tự rà và nộp hồ sơ. Không cần xin lại ánh xạ class tạm đã được nhóm trưởng cho phép.

## Class và trọng số để tiếp tục T6

- Giữ nguyên mã số nguồn; trong kết luận chính dùng **class 5** thay vì khẳng định tên loại vật thể. Nếu ghi tên, nêu rõ `tạm quy ước` và dẫn docs/class_reference.md.
- Lưu ý hình học class 4/5 có dấu hiệu đảo tên là đúng và cần giữ trong giới hạn; không tự đổi class số hoặc sửa nhãn chỉ vì nghi tên tạm khác.
- Dùng bộ trọng số đã kiểm **class 4–5 = 2, class 1–3 = 1**, như ví dụ của guide và phương án Hùng đề xuất. Đây là lựa chọn ưu tiên đánh giá, chưa hiệu chỉnh theo tai nạn; dưới quy ước tạm nhóm 4–5 là hai nhóm người tham gia giao thông dễ bị tổn thương. Nếu chỉ đảo tên 4/5 thì cả tử số/mẫu số không đổi vì hai hệ số bằng nhau. Nếu class map chính thức khác nhóm ưu tiên thì rà lại lý do và phép tính.
- Bảng số đã kiểm: v1 **7.231/8.658 = 83,5%**, v2 **6.762/8.658 = 78,1%**, IDSW báo riêng **49 → 94**. Không coi việc chưa có tên chính thức là lý do bỏ phần trọng số.

## Phương án quyết định có điều kiện đề nghị đưa vào hồ sơ

| Đối tượng | Phương án | Bằng chứng | Việc và người phụ trách kiểm lại |
| --- | --- | --- | --- |
| Mô hình v2 | **Rework** | Recall giảm 245 TP; 210/245 hộp mất thuộc class 5; 156/210 có ít nhất 30 điểm LiDAR. IDSW tăng 49→94. Đã có episode lỗi riêng v2 được đối chiếu v1, không thể chỉ quy hết cho nhãn. | Đội mô hình sửa nhánh phát hiện class 5 và liên kết ID/yaw/size; Hùng đo lại bằng cùng giao thức và phiên bản GT, Lượng kiểm lại episode, Khoa kiểm báo cáo trước lần xét phát hành kế tiếp. |
| Bộ nhãn | **Rework** | Có lỗi ID, trùng lặp và thiếu nhãn được bàn giao; schema sửa không thêm được các hộp còn thiếu. Ca class chưa chắc chắn phải giữ ngoài sửa tự động. | Toàn xử lý góp ý fixes (đặc biệt dòng xóa vùng mất điểm), chốt bản có căn cứ; đề nghị đầu mối nhãn bổ sung các hộp thiếu ngoài 6 thao tác. Lượng/Toàn kiểm lại, không tự ghi điểm coach khi chưa có. |
| Đồng bộ frame | **Rework** | Bàn giao Lượng/Toàn có kiểm lệch +1 frame sau khoảng đứt trong sequence_03, đã đối chiếu với df=0. | Đầu mối dữ liệu kiểm timestamp và ghép khung sau gap; Hùng đo lại cùng frame/GT trước khi diễn giải phần suy giảm do quy trình. |
| Nguyên nhân vật lý vùng LiDAR mất điểm | **Hold** | BEV và support chỉ ra mất điểm theo vùng/nhiều frame nhưng chưa xác định lỗi phần cứng, che khuất hay tuyến nạp. | Kiểm raw scan/log nạp và vùng lân cận trước khi quyết định sửa thiết bị hoặc xóa nhãn; không coi 0 điểm trong hộp là đủ để kết luận nhãn ma. |

**Điều kiện kiểm lại mô hình đề nghị:** trên cùng phiên bản nhãn đã QC và cùng giao thức, v2 không thấp hơn v1 về recall tổng/class 5 và không cao hơn v1 về IDSW. Các mốc hiện tại v1 (83,4% tổng, 84,5% class 5, 49 IDSW) chỉ là baseline hiện hành; tính lại cả hai bản nếu GT đổi sau QC. Đây là điều kiện nhóm đề xuất, không phải ngưỡng do coach đã công bố.

Phân bố MDL/LBL/SNS/PRC trên mẫu 40 chỉ điền từ triage.json cuối, không lấy số 24/40 hoặc các bản tạm làm số nộp. Giữ rõ giới hạn không phân rã trực tiếp 3,6 điểm giảm recall bằng tỉ lệ episode. Nếu bộ fixes đổi số thao tác, cập nhật đồng thời báo cáo, quyết định và slide trước khi xuất PDF.

## Phân phần nói dự kiến để Thắng sắp xếp

Khoa mở đầu phương pháp và giới hạn khoảng 45–60 giây; Hùng trình bày số liệu/cắt lát; Lượng trình bày nguyên nhân; Toàn trình bày căn cứ sửa; Thắng kết luận và điều kiện. Tổng giữ 6 phút theo dàn ý. Đây là kế hoạch, chưa xác nhận đã tập/trình bày; ghi chú của Khoa tại work/2A202603168_present_notes.md.

## Làm rõ phạm vi với bản đề xuất của Thắng

Bản Thắng dùng Hold cho phát hành hiện thời. Có thể giữ **Hold phát hành v2**, đồng thời yêu cầu **Rework các phần có lỗi mô hình/nhãn/đồng bộ** theo bảng trên và đo lại với điều kiện đã nêu. Đây là cách thống nhất phạm vi, không phải kết luận đã phát hành hoặc xác nhận đồng thuận tập thể. Báo cáo và slide phải dùng cùng cách diễn đạt sau khi đủ đầu vào.
