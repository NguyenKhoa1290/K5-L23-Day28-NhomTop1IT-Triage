# Công việc cá nhân — Nguyễn Đăng Khoa

- **Họ và tên:** Nguyễn Đăng Khoa · **MSSV:** 2A202603168.
- **Vai trò:** Nhóm trưởng — Điều phối · **Nhóm:** Top1IT · **Mã nhóm:** **168**.
- **Cập nhật kế hoạch:** 15/12/2026 (GMT+7). Mốc phút tính từ giờ bắt đầu lab do nhóm xác nhận.
- **Đầu vào:** student_pack/ · **Công cụ:** error_triage.html và python -m evalkit.
- **Sản phẩm phụ trách:** TEAM.md; kiểm tiến độ/hồ sơ, mốc fixes-d28 và nop-d28.
- [Phân công nhóm](../TEAM.md) · [Tiến độ nhóm](README.md) · [Báo cáo cá nhân](../report/team/2A202603168_NguyenDangKhoa.md) · [Kiểm tra đầu vào](student_pack_review.md).

## Bắt đầu từ đâu

**Phần chuẩn bị/kiểm hồ sơ của Khoa đã hoàn thành. Xem [bàn giao cuối](2A202603168_final_handoff.md); ba mục người dùng tự nộp giữ chưa tick.**

student_pack đã qua kiểm thiết lập và tái lập số liệu. Không tiếp tục tự gán Data-VF hoặc làm job CVAT 68 cho bài này. Dùng quy ước tạm đã được nhóm trưởng cho phép: **1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist**; xem [tham chiếu class](../docs/class_reference.md). Khi ghi tên phải nêu là tạm quy ước; giữ mã số nguồn. Sửa class vẫn cần bằng chứng riêng.

Mỗi thành viên vẫn có **8 episode phân loại** và **ít nhất 5 episode phản biện**. Số thứ tự là vị trí trong cùng mẫu 40, không phải ID hoặc số frame. Việc kiểm môi trường trước đây không xác nhận mỗi thành viên đã hoàn thành phần chuyên môn.

## 1. Checklist theo vai trò

- [x] Đọc README.md, TEAM.md, SUBMISSION.md, CHECKPOINTS.md, RUBRIC.md; xác nhận phần việc điều phối theo yêu cầu của Nguyễn Đăng Khoa.
- [x] Đã xác nhận mã 168, kiểm student_pack đạt và chuyển nhóm khỏi quy trình gán VF; minh chứng tại student_pack_review.md. Việc chuẩn bị có hỗ trợ AI.
- [x] T1: nhóm trưởng chốt Top1IT, mã 168, giữ phân công hiện tại và bắt đầu lúc 11:07:39 ngày 15/12/2026 (GMT+7); TEAM.md đã cập nhật, thiết lập đạt.
- [x] Đã theo dõi/tiếp nhận Hùng → Lượng → Toàn → Thắng, đồng bộ cập nhật và kiểm cùng mẫu 168; các góp ý ID, triage, fixes và T6 được lưu work/ và push từng mốc.
- [x] T4: nhận bản hợp nhất 959a436, kiểm đúng 40/40 ID theo mẫu/thứ tự, evidence số 40/40 và mã hợp lệ; nhật ký phản biện 5/người đã có trên Git. Giữ LBL tạm, giới hạn SNS/PRC và chưa xác nhận đã gửi coach.
- [x] T5: đã kiểm bản 30 và nêu góp ý; Toàn xử lý ở 7498139, Khoa kiểm lại **29/29 hợp lệ, 0 lỗi**, đã bỏ xóa L1488 nghi SNS; [kết quả kiểm hiện hành](2A202603168_fixes_review.md). Bản 29 sẵn cho bước chuẩn bị nộp, chưa ghi đã nộp. Quyền coach/phần nộp do người dùng tự thực hiện.
- [ ] T5 · phần người dùng tự nộp: kiểm/chốt commit fixes.csv và tag fixes-d28 theo SUBMISSION.md. AI chỉ chuẩn bị/kiểm hồ sơ và push commit tiến độ; không tự đánh dấu đã nộp.
- [x] T6: đã kiểm đủ sản phẩm T1–T6 và 5 báo cáo đúng tên/MSSV, kiểm báo cáo nhóm A4 1 trang và PDF 5 trang; [bàn giao phần đã kiểm cùng giới hạn cá nhân](2A202603168_final_handoff.md). Tag/gửi bài do người dùng tự thực hiện, không coi phần tự đánh giá/exit ticket còn trống của thành viên là đã xong.

## 2. Phân loại 8 episode — phút 45–90

- [x] Nhận episode thứ tự **09–16** từ cùng bản ket-qua/sample40.json đã chốt theo mã 168, điền ID thật vào bảng.
- [x] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode.
- [x] Ghi mã tạm và phép đo phân biệt cho trường hợp chưa chắc chắn; bàn giao ghi chú cho Lượng qua [phần triage của Khoa](2A202603168_triage.md), không tự nhận đã được reviewer chốt.
- [x] Xuất phần triage 09–16 và bàn giao cho Lượng qua [mảng JSON cùng evidence](2A202603168_triage.md); có 8/8 mã và bằng chứng số.
- [x] Nhận phản biện 09–13 của Hùng (b6d8644), đối chiếu và chấp nhận 5/5 mã; giữ LBL tạm ở vị trí 13 và yêu cầu chưa sửa class. Đã ghi phản hồi cho Lượng trong phần bàn giao.
- [x] Kiểm bản hợp nhất 959a436: 8/8 ID, mã và toàn bộ evidence của Khoa được giữ nguyên, ca LBL tạm có phép đo tiếp theo; phản biện 17–21 đã chốt với Lượng.

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 09 | `04-id-P20227-39` | [x] | [x] | [x] | MDL — xem [bàn giao](2A202603168_triage.md) |
| 10 | `02-yaw-L1142-6` | [x] | [x] | [x] | MDL — xem [bàn giao](2A202603168_triage.md) |
| 11 | `03-id-L1334-48` | [x] | [x] | [x] | SNS — xem [bàn giao](2A202603168_triage.md) |
| 12 | `04-id-L1183-25` | [x] | [x] | [x] | SNS — xem [bàn giao](2A202603168_triage.md) |
| 13 | `01-cls-L1116-0` | [x] | [x] | [x] | LBL tạm — xem [bàn giao](2A202603168_triage.md) |
| 14 | `01-id-L1324-38` | [x] | [x] | [ ] | LBL — xem [bàn giao](2A202603168_triage.md) |
| 15 | `05-size-L1366-26` | [x] | [x] | [ ] | MDL — xem [bàn giao](2A202603168_triage.md) |
| 16 | `04-id-L1183-21` | [x] | [x] | [ ] | SNS — xem [bàn giao](2A202603168_triage.md) |

## 3. Phản biện chéo tối thiểu 5 episode

- [x] Kiểm độc lập episode thứ tự **17–21** do **Lê Đức Lượng** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác.
- [x] Ghi phản biện 5/5 episode 17–21, đối chiếu kết luận Lượng ở commit 5bc6ebe: đồng ý 5/5 mã; đã bàn giao căn cứ qua [hồ sơ phản biện](2A202603168_triage.md).
- [x] Lượng đã xác nhận nhận phần 09–16 và chốt phản biện 17–21 trong commit 2554966; đang giữ evidence để hợp nhất 40/40. Bản triage nhóm cuối vẫn chờ và được kiểm riêng ở T4.

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 17 | `04-id-L1240-25` | Đồng ý SNS | Đã đo độc lập, đối chiếu 5bc6ebe; [căn cứ](2A202603168_triage.md) | [x] |
| 18 | `02-id-L1319-46` | Đồng ý MDL | Đã đo độc lập, đối chiếu 5bc6ebe; [căn cứ](2A202603168_triage.md) | [x] |
| 19 | `04-id-L1230-25` | Đồng ý SNS | Đã đo độc lập, đối chiếu 5bc6ebe; [căn cứ](2A202603168_triage.md) | [x] |
| 20 | `01-size-L1182-8` | Đồng ý MDL | Đã đo độc lập, đối chiếu 5bc6ebe; [căn cứ](2A202603168_triage.md) | [x] |
| 21 | `03-id-L1329-47` | Đồng ý SNS | Đã đo độc lập, đối chiếu 5bc6ebe; [căn cứ](2A202603168_triage.md) | [x] |

## 4. Bàn giao và hoàn tất

- [x] Kiểm phần triage/phản biện và báo cáo cá nhân đúng đường dẫn, có nguồn và giới hạn; bàn giao qua Git. Các mục kiểm toàn bộ hồ sơ nhóm vẫn theo checklist T4–T6 riêng.
- [x] Hoàn thiện báo cáo cá nhân bằng kết quả thực tế, ghi rõ hỗ trợ AI, phần đã bàn giao và phần chưa chốt; không ghi đã nộp hoặc trải nghiệm cá nhân chưa được xác nhận.
- [x] Chuẩn bị [phần mở đầu và câu trả lời chất vấn](2A202603168_present_notes.md); chưa xác nhận đã tập nói/trình bày. Dự thảo exit ticket có căn cứ ở báo cáo để Khoa rà và tự gửi.
- [ ] Phần người dùng tự thực hiện: rà câu trả lời exit ticket và gửi theo kênh coach; AI chỉ hỗ trợ chuẩn bị bản nháp có căn cứ.
- [ ] Phần người dùng tự thực hiện: nộp URL repo lên LMS bằng tài khoản cá nhân theo hạn coach xác nhận.

## 5. Tổng hợp tiến độ và vướng mắc

**Tiến độ checklist:** 19/22 mục = 86.4%. **Phần AI được giao: 19/19 hoàn thành; 3 mục còn lại do người dùng tự nộp theo xác nhận.** Các mục người dùng tự nộp được giữ nguyên chưa tick, không thuộc hành động AI tự thực hiện. Bảng episode là chi tiết, không cộng lặp vào số mục checklist.

**Phân loại:** 8/8 có mã/bằng chứng số, đã tiếp nhận 5 phản biện của Hùng; 1 LBL giữ mã tạm · **Phản biện:** 5/5 đã chốt với Lượng (2554966) · **Bàn giao:** [triage và phản biện Khoa](2A202603168_triage.md).

**Trạng thái hiện tại:** phần chuẩn bị/kiểm của Khoa hoàn thành, [bàn giao cuối](2A202603168_final_handoff.md) ghi đầy đủ kết quả, hash và phần cá nhân cần tự rà. Chưa xác nhận đã gửi bài/trình bày hoặc kết quả coach.

**Quy tắc lưu và bàn giao:** mỗi người dùng trình duyệt/profile riêng với cùng mã 168; xuất phần triage của mình thường xuyên vì dữ liệu nhập được lưu localStorage. Giữ bản xuất tạm trong local/ để tránh ghi đè bản nhóm. Chỉ Lượng hợp nhất triage cuối, Toàn giữ fixes cuối, Thắng giữ báo cáo cuối. Không tải student_pack, ảnh, nhãn hoặc dữ liệu chi tiết lên dịch vụ bên ngoài.

## Nhật ký đồng bộ và bàn giao

- Đã pull main và xác nhận mẫu 168 từ commit 32e495d: đủ 40 ID duy nhất, v2, IoU 0.3. Kiểm lại CLI xuất vào local/, không ghi đè mẫu nhóm; nguyên hàm sampleEps của giao diện trả cùng thứ tự.
- Đã nhận đúng 09–16 và phản biện 17–21. Đây là nhận đầu việc, chưa xác nhận nguyên nhân hoặc đã đọc BEV.

- Hoàn thành phân tích 8 episode và phản biện độc lập 5 episode bằng nhãn, v1/v2, support, ego và BEV tính toán; không xác nhận quan sát camera. Phần nộp LMS/exit ticket/tag nộp do người dùng tự làm theo yêu cầu mới.

- Đã chuẩn bị báo cáo cá nhân, ghi chú nói/chất vấn và dự thảo exit ticket; phát hiện/sửa 5 ID phản biện bị lệch trong file Hùng, không đánh dấu thay việc Hùng chưa làm. Người dùng đã nhận phần tự nộp.

- Pull tới 043e211, xác nhận Lượng chốt phản biện 17–21 (2554966). Kiểm độc lập số liệu T2/T3 và trọng số đạt; các tệp triage/fixes/decision/PDF cuối chưa có tại lần kiểm này.

- Pull và đọc bản phản biện Hùng b6d8644, chấp nhận 5/5 mã với ghi chú mã tạm; không chờ nộp bài để tiếp tục kiểm hồ sơ. Chưa tick cổng bản hợp nhất cuối khi triage.json chưa tồn tại.

- Nhận df1bbbc, kiểm fixes bằng nguyên hàm checker giao diện: 30/30 schema hợp lệ, 0 lỗi; báo một dòng xóa còn nghi mất điểm theo vùng. Đã đẩy phản biện cho Toàn/người dùng, không tự sửa file Toàn hoặc tạo tag nộp.

- Đã bàn giao [đầu vào class/trọng số, phương án quyết định và điều kiện kiểm lại cho Thắng](2A202603168_decision_handoff.md). Giữ class tạm theo người dùng, đề nghị Rework v2 bằng số liệu đã đo; chưa tự nhận đồng thuận tập thể hoặc đã nộp.

- Đồng bộ 7498139 và kiểm lại fixes 29/29 sau phản biện; không còn xóa L1488 và các ID split không đổi. Không tạo tag nộp thay người dùng.

- Đã kiểm đủ 5 trang PDF nháp 69c9bf0, bố cục/tiếng Việt đạt; [góp ý PDF](2A202603168_pdf_review.md) yêu cầu cập nhật 30→29 thao tác và trạng thái dữ liệu trước khi chốt. Chưa tick cổng T6 cuối vì triage nhóm còn thiếu.

- Kiểm de9c600: Hùng đã ghi gửi 8/8 nhưng chưa có JSON di động trên Git; Khoa chuẩn hóa [bản hỗ trợ 01–08](2A202603168_support_01_08.md) từ mã Hùng/phản biện Thắng và đo độc lập bổ sung để Lượng tiếp nhận, không giả bản xuất trình duyệt Hùng.

- Đã kiểm lại PDF 5 trang sau 03c4908: xử lý đầy đủ góp ý 29 thao tác, phạm vi Hold/Rework và giới hạn PRC; bố cục đạt. Chưa tick hồ sơ cuối vì thiếu triage.json 40/40.

- Nhận 959a436: đã kiểm 40/40 mẫu đúng thứ tự, 40 evidence có số; 8/8 phần Khoa giữ nguyên cả mã/evidence. Tỉ lệ mẫu: MDL 42,5%, LBL 25%, SNS 20%, PRC 12,5%; không phân rã suy giảm recall từ các tỉ lệ này.

- Tiếp nhận T6 8ca0fce, kiểm lại độc lập triage/fixes, xem 5 trang PDF và báo cáo A4 1 trang; kiểm 5 báo cáo có tên/MSSV, không tick. Đã liệt kê phần cá nhân còn trống để nhóm tự làm, không viết thay trải nghiệm. Hoàn tất phần AI 19/19, bàn giao người dùng tự nộp.
