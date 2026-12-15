# Kiểm hồ sơ bàn giao — Nguyễn Đăng Khoa, 2A202603168

Nguồn: main đã pull tới commit 043e211 và các kết quả kiểm độc lập trên student_pack, ngày 15/12/2026. Đây là kết quả kiểm của điều phối, không đánh dấu thay checklist cá nhân của thành viên.

| Phần | Bằng chứng đã kiểm | Kết luận hiện tại / người giữ |
| --- | --- | --- |
| T1 | TEAM.md đủ 5 người/MSSV/vai trò, mã 168, giờ bắt đầu; thiết lập đã đạt | Hoàn thành |
| T2 | Đọc lại và tính độc lập 10 dòng sequence (5 × v1/v2) trong metrics_repro.md: GT/Pred/TP/IDSW/Frag và recall/precision khớp | Đã nhận bản trên Git và kiểm số liệu đạt; Hùng giữ bản chính |
| T3 | Tính độc lập 20 lát × 2 phiên bản theo đúng mask, mỗi tử số/mẫu số và phần trăm khớp slices.md | Đã kiểm 40 ô recall; có ít nhất 4 lát và phần thời gian/gap; Hùng giữ bản chính |
| Recall có trọng số | Tính lại với class 4–5 hệ số 2, class 1–3 hệ số 1 | v1 7.231/8.658; v2 6.762/8.658, khớp bản Hùng. Tên class vẫn tạm; số đo theo mã nguồn |
| Mẫu T4 | 40 ID duy nhất, mã 168, v2, IoU 0.3; CLI và hàm lấy mẫu thật của web cùng thứ tự | Đạt; không lấy mẫu mới |
| Phần Khoa | 8/8 triage có evidence số; 5/5 phản biện Lượng thống nhất | Đã push 2019d42; Lượng xác nhận tiếp nhận/chốt phản biện ở 2554966. Khoa đã chấp nhận phản biện 09–13 của Hùng (b6d8644), giữ LBL tạm |
| Tổng thể T4 | 959a436 có triage.json đúng mẫu/thứ tự, 40 ID duy nhất và evidence số 40/40; giữ nguyên 8/8 phần Khoa, có nhật ký phản biện | Kiểm đạt; MDL 17, LBL 10 (có 1 tạm), SNS 8, PRC 5. Chưa xác nhận gửi coach |
| T5 | Toàn đã bỏ dòng xóa nghi SNS ở 7498139; Khoa kiểm lại 29/29 hợp lệ, 0 lỗi, ID tách giữ đúng; đọc lại căn cứ | [Kiểm fixes hiện hành](2A202603168_fixes_review.md): đạt bước chuẩn bị; chưa nộp/tag và chưa có điểm khôi phục từ coach |
| T6 | 8ca0fce đã cập nhật thống kê 40/40 và fixes 29; Khoa kiểm số liệu/decision, render báo cáo A4 1 trang và xem đủ 5 trang PDF | Đạt phần kiểm/chuẩn bị; [bàn giao cuối](2A202603168_final_handoff.md) liệt kê phần cá nhân/nộp người dùng tự làm |

## Tiếp tục khi có cập nhật

Pull main trước khi đọc bản bàn giao mới. Với triage.json: kiểm đúng 40 ID của mẫu, không trùng, mã hợp lệ và evidence có số 40/40; đối chiếu các ghi chú còn tạm và nhật ký phản biện mỗi người. Với fixes: kiểm tối đa 30 thao tác, schema và trạng thái track từ trên xuống bằng hàm kiểm của giao diện, rồi đọc căn cứ sửa; không gộp/chỉnh class chỉ để khớp dự đoán. Với PDF/báo cáo: kiểm số liệu thống nhất và đủ thành viên, nêu giới hạn class/độ chắc chắn.

Phần LMS, gửi exit ticket và tag nộp do người dùng tự làm theo yêu cầu. Không ghi đã nộp khi mới push commit tiến độ. Payload tính lại chỉ lưu local/khoa_submission_audit.json, mã kiểm local/audit_khoa_handover.py; không commit student_pack hoặc dữ liệu thô.

## Cập nhật T4 cuối

Đã tiếp nhận 959a436 và chạy lại kiểm định độc lập: 40/40 hợp lệ, mẫu số 40; MDL 17/40 (42,5%), LBL 10/40 (25%), SNS 8/40 (20%), PRC 5/40 (12,5%). Giữ một LBL tạm và giả thuyết phân biệt. Số 32/40 trong báo cáo/PDF nháp cần cập nhật trước cổng T6.
