# Báo cáo cá nhân — Nguyễn Đăng Khoa

- **Họ và tên:** Nguyễn Đăng Khoa · **MSSV:** 2A202603168.
- **Vai trò:** Nhóm trưởng — Điều phối · **Nhóm:** Top1IT · **Mã nhóm:** 168.
- **Ngày thực hiện:** 15/12/2026 (GMT+7); nhóm bắt đầu 11:07:39 theo xác nhận của nhóm trưởng.
- **Cách thực hiện:** có hỗ trợ AI chạy kiểm dữ liệu, soạn hồ sơ và đồng bộ Git; chưa tuyên bố quan sát camera hay đã gửi bài.
- [Checklist công việc](../../work/2A202603168_NguyenDangKhoa.md) · [Phần bàn giao triage/phản biện](../../work/2A202603168_triage.md) · [Báo cáo nhóm](group_report.md).

## 1. Công việc thực tế đã thực hiện

| Chặng | Phần đóng góp | Kết quả tổng hợp và nguồn kiểm chứng |
| --- | --- | --- |
| T1 | Chốt tên Top1IT, mã 168, thành viên/MSSV, phân công và giờ bắt đầu; kiểm đầu vào | Thiết lập student_pack đạt; [TEAM.md](../../TEAM.md), [kiểm gói](../../work/student_pack_review.md) |
| Chuẩn bị đầu vào | Kiểm VF và chuẩn bị task CVAT trước khi có student_pack; sau khi nhận gói đủ đầu vào, dừng quy trình gán VF của Day28 | Task VF không có annotation được đánh dấu không dùng, không xóa dữ liệu; [lịch sử task](../../work/cvat_task_168.md) |
| Chuẩn bị T4 | Pull mẫu do Lượng tạo, kiểm lại CLI và nguyên hàm lấy mẫu của giao diện | Đủ 40 ID duy nhất, cùng thứ tự với sample40.json; v2, IoU 0.3; [mẫu nhóm](../../ket-qua/sample40.json) |
| T4 — phân loại | Kiểm 8 episode được giao bằng nhãn, đối sánh v1/v2, support, ego và BEV định lượng | 8/8 mã/bằng chứng số: 3 MDL, 2 LBL, 3 SNS, 0 PRC; trong đó 1 LBL liên quan class là mã tạm. Đã push phần bàn giao và nhận/chấp nhận 5 phản biện của Hùng (b6d8644); giữ 1 LBL tạm, chờ bản hợp nhất đủ 40/40 |
| T4 — phản biện | Đo độc lập 5 episode của Lượng rồi đối chiếu bản đã push | Đồng ý 5/5 mã: 2 MDL, 3 SNS; có bổ sung số đo BEV và giới hạn bản lấy mẫu. Lượng đã chốt trong commit 2554966; chờ bản hợp nhất đủ 40/40 |
| Điều phối | Phát hiện sai thứ tự 5 ID trong bảng phản biện của Hùng; sửa theo mẫu gốc và giữ nguyên tiến độ của Hùng | Năm vị trí được khôi phục đúng mẫu; không đánh dấu thay việc chưa làm. Cập nhật checklist và push commit tiến độ lên main |

Phần nộp LMS, gửi exit ticket và tag nộp do nhóm trưởng tự thực hiện theo xác nhận trong phiên làm việc. Commit tiến độ không được coi là đã nộp bài. Bản 40/40, fixes và hồ sơ cuối vẫn cần các thành viên bàn giao để kiểm.

Đã kiểm độc lập bản metrics/slices trên Git: đủ 10 dòng sequence v1/v2 và 40 ô recall của 20 lát; số có trọng số 7.231/8.658 và 6.762/8.658 khớp. Xem [kiểm hồ sơ điều phối](../../work/2A202603168_coordinator_audit.md).

## 2. Kết quả kiểm chứng và giới hạn

- Kiểm chuẩn bị: recall tái lập 83,4% → 79,8%, IDSW 49 → 94 và Frag 207 → 225, khớp công bố. Hùng phụ trách bản metrics/slices chính thức; không ghi lại đây là đóng góp riêng của Khoa cho toàn bộ T2/T3.
- Phương pháp: dùng evalkit.load_seq, match_all và build_episodes; đối chiếu support/ego; giải mã BEV theo scale của gói, đếm điểm trong hộp/cung góc và kiểm tính liên tục sau bù chuyển động xe. Chi tiết theo episode nằm trong work/, các payload đo chỉ lưu local/.
- BEV có 3.000 điểm lấy mẫu mỗi frame; không dùng số đếm BEV thay số support LiDAR gốc. Chưa quan sát camera để khẳng định ý nghĩa class hoặc quyết định sửa class.
- Cùng là ID switch có thể là lỗi mô hình, mất điểm theo vùng, hoặc tráo ID nhãn. So v1/v2 và tính liên tục nhãn là bằng chứng cần thiết để phân biệt.
- Tỉ lệ 3/8, 2/8, 3/8 chỉ mô tả phần mẫu Khoa nhận, không quy trực tiếp thành phần suy giảm recall toàn bộ dữ liệu.
- Ánh xạ tên class là quy ước tạm đã được nhóm trưởng cho phép; mã số nguồn được giữ nguyên. Nhận xét này là kết quả phân tích có hỗ trợ AI; phần tự đánh giá trải nghiệm học tập do Khoa rà lại khi dùng báo cáo.

## 3. Nội dung hỗ trợ trình bày và chất vấn

Đã chuẩn bị [ghi chú trình bày của Khoa](../../work/2A202603168_present_notes.md), tập trung vào nguồn dữ liệu, giao thức, lý do không gán nguyên nhân theo tên lỗi và cách xử lý trường hợp chưa chắc chắn. Chưa xác nhận đã trình bày hoặc hoàn thành chất vấn.

## 4. Dự thảo exit ticket có hỗ trợ AI

Khoa rà nội dung dưới đây và tự gửi theo kênh lớp; chưa ghi nhận đã gửi.

1. **Phép đo phân biệt nhãn với mô hình khi cùng xuất hiện miss:** kiểm độ khớp của hộp với điểm LiDAR/camera, tính liên tục tâm/kích thước/ID của nhãn qua frame sau bù ego và so v1/v2 trên cùng frame/giao thức. Hộp đúng, đủ điểm nhưng chỉ v2 miss là dấu hiệu nghiêng MDL; nhãn nhảy hình học/ID trong khi dự đoán bám liên tục là dấu hiệu nghiêng LBL. Số điểm bằng 0 chưa đủ kết luận nhãn ma vì còn khả năng SNS; phải kiểm vùng lân cận và đồng bộ frame trước khi đề xuất xóa nhãn.
2. **Vì sao dùng episode:** lỗi kéo dài không nên được đếm như nhiều nguyên nhân độc lập. Trong 8 episode đã kiểm của Khoa có 18 lượt frame lỗi: MDL 3 episode/5 lượt frame, LBL 2 episode/10 lượt frame, SNS 3 episode/3 lượt frame. Đếm episode cho MDL và SNS ngang nhau (3/8), còn đếm lượt frame làm LBL chiếm 10/18. Chênh lệch chủ yếu do một lỗi class kéo dài 9 frame; hai phép đếm trả lời hai câu hỏi khác nhau, không được đổi qua lại để suy tỉ lệ nguyên nhân toàn dữ liệu.
3. **Kết luận còn chưa chắc chắn:** có 1 episode được gán LBL tạm vì nhãn class khác cả v1/v2 trên 9 frame khớp. Hai bản mô hình cùng khác nhãn chưa chứng minh nhãn sai; cần bảng class chính thức và đối chiếu camera/đặc trưng vật thể. Nếu dữ liệu xác nhận nhãn đúng thì sửa kết luận sang lỗi chung mô hình; chưa đưa thao tác set_class vào bản sửa chỉ để khớp dự đoán.

Đã tiếp nhận phản biện 5/5 của Hùng: đồng ý các mã với điều kiện giữ một trường hợp LBL tạm và chưa sửa class chỉ dựa vào đồng thuận mô hình. Xác nhận bản hợp nhất nhóm và hồ sơ cuối sẽ cập nhật khi có sản phẩm bàn giao.

Đã kiểm bản fixes 30 thao tác của Toàn: checker giao diện báo 30/30 hợp lệ, 0 lỗi; tác động dự kiến xóa 60 hộp và sửa class ở 6 frame. Phát hiện một thao tác xóa 8 hộp còn có dấu hiệu mất điểm theo vùng, đã [bàn giao góp ý kiểm sửa nhãn](../../work/2A202603168_fixes_review.md); chưa coi bản này là đã chốt hoặc có cải thiện chất lượng được coach xác nhận.

Toàn đã tiếp nhận góp ý ở commit 7498139 và bỏ thao tác xóa còn nghi cảm biến. Kiểm bản mới đạt **29/29 thao tác hợp lệ, 0 lỗi**; tác động dự kiến còn xóa 52 hộp và sửa class ở 6 frame, giữ nguyên ID tách. Bản kiểm hiện hành đã bàn giao để người dùng chuẩn bị nộp; chưa có điểm chất lượng nhãn của coach.

Đã kiểm bản triage nhóm 959a436 đủ 40/40 ID duy nhất đúng thứ tự mẫu, mã hợp lệ và bằng chứng số 40/40. Bản nhóm giữ nguyên 8 ID/mã/evidence của Khoa và ghi chú LBL tạm; phân bố toàn mẫu là 17 MDL, 10 LBL, 8 SNS, 5 PRC. Các tỉ lệ chỉ mô tả mẫu ưu tiên lỗi v2, chưa phân rã suy giảm recall. Đã bàn giao thống kê cuối để Thắng cập nhật hồ sơ T6.

Đã nhận bản T6 8ca0fce và kiểm đủ 5 trang PDF, báo cáo nhóm dàn A4 một trang, số T4/T5/trọng số và phạm vi Hold/Rework thống nhất. Có đủ 5 báo cáo đúng tên/MSSV, các phần cá nhân còn trống được liệt kê trong [bàn giao cuối](../../work/2A202603168_final_handoff.md) để từng người tự hoàn thiện. Phần chuẩn bị/kiểm của Khoa hoàn thành; chưa xác nhận nộp/trình bày, quyền coach hoặc điểm khôi phục nhãn.
