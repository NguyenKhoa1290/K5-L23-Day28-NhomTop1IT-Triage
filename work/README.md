# Công việc và tiến độ nhóm — Day28, mã 168

Kế hoạch hiện hành dùng **student_pack/**, **error_triage.html** và **evalkit**. Không làm các job tự gán VF của task CVAT 68 cho bài này. [Kết quả kiểm đầu vào](student_pack_review.md) đã ghi thiết lập đạt và số v1/v2 khớp đề. Báo cáo ở report/team/ chỉ ghi nội dung/kết quả, không có ô tick.

## Ai làm gì

| Thành viên | MSSV | Trách nhiệm chính | Checklist | Báo cáo |
| --- | --- | --- | --- | --- |
| Phạm Văn Hùng | 2A202603161 | Tái lập, cắt lát, recall có trọng số | [Công việc](2A202603161_PhamVanHung.md) | [Báo cáo](../report/team/2A202603161_PhamVanHung.md) |
| Nguyễn Đăng Khoa — Nhóm trưởng | 2A202603168 | Điều phối, kiểm hồ sơ, các mốc nộp | [Công việc](2A202603168_NguyenDangKhoa.md) | [Báo cáo](../report/team/2A202603168_NguyenDangKhoa.md) |
| Lê Đức Lượng | 2A202603137 | Chốt mẫu 168, hợp nhất và kiểm triage | [Công việc](2A202603137_LeDucLuong.md) | [Báo cáo](../report/team/2A202603137_LeDucLuong.md) |
| Trịnh Xuân Toàn | 2A202603121 | Sửa nhãn có căn cứ, giữ fixes.csv cuối | [Công việc](2A202603121_TrinhXuanToan.md) | [Báo cáo](../report/team/2A202603121_TrinhXuanToan.md) |
| Bùi Văn Thắng | 2A202603150 | Báo cáo nhóm, quyết định và PDF 5 slide | [Công việc](2A202603150_BuiVanThang.md) | [Báo cáo](../report/team/2A202603150_BuiVanThang.md) |

## Thứ tự làm việc

1. T1 đã hoàn thành; nhóm trưởng chốt tên Top1IT, mã 168 và giữ phân công hiện tại. Hùng hoàn thiện số liệu/cắt lát; Lượng chuẩn bị mẫu 40 đồng thời. Không cần chờ bảng tên class để kiểm chỉ số bằng mã class đã có.
2. Lượng đối chiếu CLI/giao diện cùng mã 168, chốt thứ tự 1–40 và điền ID thật vào bảng mỗi người. Giữ bản mẫu cố định; không lấy mẫu riêng theo MSSV hoặc chia theo các job VF.
3. Cả 5 người phân loại 8 episode, phản biện ít nhất 5 episode theo TEAM.md. Mỗi mã cần bằng chứng có số; chưa chắc thì ghi mã tạm và phép đo phân biệt.
4. Lượng hợp nhất triage; Toàn kiểm ứng viên LBL và xuất fixes.csv. Hùng chuyển số liệu/trọng số, Lượng chuyển thống kê và Toàn chuyển căn cứ sửa cho Thắng.
5. Thắng hoàn thiện báo cáo/quyết định/PDF; Khoa kiểm hồ sơ, thực hiện mốc nộp theo SUBMISSION.md; mỗi người hoàn thiện báo cáo và exit ticket của mình.

## Chia phần phân loại và phản biện

| Thành viên | 8 episode phụ trách | Ít nhất 5 episode phản biện |
| --- | --- | --- |
| Hùng | 01–08 | 09–13 của Khoa |
| Khoa | 09–16 | 17–21 của Lượng |
| Lượng | 17–24 | 25–29 của Toàn |
| Toàn | 25–32 | 33–37 của Thắng |
| Thắng | 33–40 | 01–05 của Hùng |

Đây là thứ tự trong cùng mẫu đã chốt, không phải ID. Mỗi người dùng trình duyệt/profile riêng và xuất phần việc thường xuyên vào local/; Lượng giữ bản hợp nhất cuối, tránh ghi đè lẫn nhau. Xem [TEAM.md](../TEAM.md) để kiểm người phụ trách và sản phẩm.

## Chuẩn bị đã kiểm chứng

- [x] student_pack đã qua python check_setup.py, kết quả Sẵn sàng.
- [x] Tái lập v1/v2 khớp công bố; ghi bằng chứng tại student_pack_review.md.
- [x] Lượng đã đẩy sample40.json mã 168 (32e495d); Khoa đã kiểm CLI và nguyên hàm giao diện, khớp 40/40 ID/thứ tự, nhận đúng phần được giao.

Các việc đã kiểm ở trên là chuẩn bị chung có hỗ trợ AI, không đánh dấu thay phần chuyên môn của từng thành viên. Chỉ tick khi đã kiểm sản phẩm.

## Mốc bàn giao

- [x] T1: đủ tên/MSSV/vai trò; tên Top1IT và mã 168 đã chốt; thiết lập đạt; giờ bắt đầu được nhóm trưởng xác nhận.
- [x] T2: đã có bản metrics của Hùng trên Git; Khoa kiểm độc lập 10 dòng sequence v1/v2, số gộp và tỉ lệ có tử số/mẫu số khớp (xem bảng kiểm điều phối).
- [x] T3: đã có slices của Hùng, đủ 20 lát và phân tích thời gian/gap; Khoa kiểm độc lập 40 ô recall khớp (xem bảng kiểm điều phối).
- [x] Kiểm T4: Lượng đã push 959a436, Khoa kiểm đúng 40/40 ID/mẫu và evidence số 40/40, đủ nhật ký ít nhất 5 phản biện/người. Thống kê 17 MDL, 10 LBL, 8 SNS, 5 PRC; bước gửi coach do người dùng tự làm.
- [x] Kiểm chuẩn bị T5: Toàn bàn giao và xử lý phản biện, Khoa kiểm fixes 29/29 hợp lệ, 0 lỗi; đã bỏ xóa vùng nghi SNS. **Tag/gửi fixes-d28 do người dùng tự thực hiện, chưa xác nhận đã nộp.**
- [ ] Phút 135: Thắng bàn giao báo cáo nhóm, quyết định và PDF 5 slide; đủ 5 báo cáo cá nhân; Khoa kiểm hồ sơ; người dùng tự thực hiện mốc nộp nop-d28.
- [ ] Phút 135–175: trình bày và chất vấn theo lịch lớp.
- [ ] Phút 175–180: cả 5 người gửi exit ticket; mỗi người nộp URL repo lên LMS theo thông báo coach.

Chỉ tick khi đã kiểm chứng. Xem [báo cáo nhóm](../report/team/group_report.md), [SUBMISSION.md](../SUBMISSION.md), [CHECKPOINTS.md](../CHECKPOINTS.md), [RUBRIC.md](../RUBRIC.md).

## Giờ bắt đầu và mốc thực tế

**Bắt đầu: 11:07:39 ngày 15/12/2026 (GMT+7).** Tất cả mốc dưới đây trong ngày 15/12/2026, GMT+7. Đây là lịch theo giờ bắt đầu nhóm trưởng vừa chốt; không tự thay thế hạn LMS do coach công bố.

| Phút | Giờ Việt Nam | Sản phẩm / hoạt động |
| --- | --- | --- |
| 10 | 11:17:39 | T1 — hoàn thành trước mốc này |
| 30 | 11:37:39 | T2 — metrics_repro.md |
| 45 | 11:52:39 | T3 — slices.md |
| 90 | 12:37:39 | T4 — triage.json và sample40.json |
| 110 | 12:57:39 | T5 — fixes.csv, tag fixes-d28 |
| 135 | 13:22:39 | T6 — báo cáo, decision.md, present.pdf, tag nop-d28 |
| 175 | 14:02:39 | Kết thúc trình bày/chất vấn, bắt đầu exit ticket |
| 180 | 14:07:39 | Kết thúc lab, gửi exit ticket |

## Bàn giao của Khoa trên Git

Đã hoàn thành [phân loại 09–16 và phản biện 17–21](2A202603168_triage.md), [báo cáo cá nhân](../report/team/2A202603168_NguyenDangKhoa.md) và [ghi chú nói/chất vấn](2A202603168_present_notes.md). Đã nhận/chấp nhận 5 phản biện của Hùng (b6d8644); chờ Lượng tích hợp triage nhóm (đã chốt phản biện của Khoa ở 2554966), Toàn bàn giao fixes và Thắng hoàn thiện hồ sơ. [Bảng kiểm điều phối](2A202603168_coordinator_audit.md). Phần nộp LMS/exit ticket/tag nộp do người dùng tự làm theo xác nhận mới.

Bản fixes hiện hành là **29 thao tác** (7498139), Khoa đã kiểm lại; các con số 30 ở bản nháp/lịch sử cần được Thắng cập nhật trước khi xuất hồ sơ cuối.

T4 đã kiểm đủ 40/40 tại 959a436; Thắng dùng thống kê cuối 17/10/8/5 để cập nhật báo cáo, quyết định và PDF. Không tiếp tục dùng số 32/40 hoặc phần mẫu riêng làm phân bố nhóm.

## Bàn giao kiểm hồ sơ của Khoa

Đã kiểm T6 8ca0fce: triage 40/40, fixes 29/29, báo cáo A4 một trang, PDF 5 trang và đủ 5 file cá nhân. Xem [bàn giao cuối và phần người dùng/thành viên tự làm](2A202603168_final_handoff.md). Phần AI của Khoa 19/19 hoàn thành; 3 mục tự nộp giữ chưa tick. Không xác nhận mọi phần tự đánh giá/exit ticket của nhóm đã được điền hoặc gửi.
