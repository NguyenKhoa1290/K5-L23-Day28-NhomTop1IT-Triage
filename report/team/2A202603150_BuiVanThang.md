# Báo cáo cá nhân — Bùi Văn Thắng

- **Họ và tên:** Bùi Văn Thắng
- **Mã sinh viên:** 2A202603150
- **Vai trò:** Trưởng báo cáo
- **Nhóm:** Top1IT · **Mã nhóm:** 168.
- **Ngày thực hiện / cập nhật:** 15/12/2026 (GMT+7).
- **Sản phẩm phụ trách:** report/team/group_report.md; ket-qua/decision.md; ket-qua/present.pdf.
- [Phân công chung](../../TEAM.md) · [File công việc và tiến độ](../../work/2A202603150_BuiVanThang.md) · [Báo cáo nhóm](group_report.md).

Mẫu ghi nhận kết quả thực tế, sử dụng số liệu tổng hợp và dẫn nguồn kiểm chứng. Theo dõi công việc và đánh dấu tiến độ trong file riêng tại `work/`.

## 1. Công việc thực tế đã thực hiện

Chỉ điền sau khi làm; không chuyển nguyên kế hoạch thành thành tích. Có thể thêm dòng.

| Chặng | Việc thực tế / phạm vi đóng góp | Kết quả tổng hợp | File / commit kiểm chứng | Người nhận / thời điểm |
| --- | --- | --- | --- | --- |
| T1 / Chuẩn bị | Sửa cấu trúc thư mục `student_pack/`, kiểm thiết lập bằng `check_setup.py` và đối chiếu `ket-qua/sample40.json` mã `168` | `Sẵn sàng.` (Python `3.12.6`, exit 0); xác nhận 40 ID duy nhất (`v2`, `IoU 0,3`) trên tổng 1.009 episode | `check_setup.py`, `ket-qua/sample40.json`, [work/2A202603150_BuiVanThang.md](../../work/2A202603150_BuiVanThang.md) | Ghi nhận nội bộ / 15/12/2026 |
| T4 (phân loại) | Phân loại độc lập 8 episode vị trí 33–40 (có hỗ trợ AI chạy kiểm tra số liệu `evalkit`, `support.csv`, `bev_points.json` và đối chiếu `v1`/`v2`), lập file bàn giao JSON | 8/8 episode có mã và bằng chứng số (`2 LBL`, `3 MDL`, `2 PRC`, `1 SNS`); 5/5 mục `33–37` trùng đề xuất của Toàn; ghi chú yếu tố chồng lấn f=23 ở `#40` | `local/thang_triage_33_40.json`, [work/2A202603150_triage.md](../../work/2A202603150_triage.md), [work/2A202603150_BuiVanThang.md](../../work/2A202603150_BuiVanThang.md) | Bàn giao Lượng (hợp nhất) & Toàn (chốt phản biện `33–37`) / 15/12/2026 |
| T4 (phản biện) | Kiểm độc lập 5 episode vị trí 01–05 của Phạm Văn Hùng (so sánh v1/v2, cung góc LiDAR, chồng lấn nhãn và góc `yaw`) | 5/5 đồng ý với mã nháp của Hùng (`1 SNS`, `2 MDL`, `2 LBL`), bổ sung bằng chứng định lượng; 2 ca `LBL` (`#03`, `#04`) khớp dòng 1–2 của `ket-qua/fixes.csv` | [work/2A202603150_triage.md](../../work/2A202603150_triage.md), [work/2A202603150_BuiVanThang.md](../../work/2A202603150_BuiVanThang.md) | Chuyển Hùng & Lượng / 15/12/2026 |
| T6 (chuẩn bị) | Tự kiểm chứng lại số liệu T2/T3, recall có trọng số và tổng hợp T5 (`ket-qua/fixes.csv`); dựng trước khung báo cáo nhóm, bảng quyết định và dàn ý 5 slide | Khớp 100% v1/v2 (`83,4% → 79,8%`, IDSW `49 → 94`, recall có trọng số `83,5% → 78,1%`) và `30/30` thao tác `fixes.csv` (`11 delete_label`, `10 merge`, `4 split`, `5 set_class`); đã lập khung chờ số T4 40/40 | [group_report.md](group_report.md), [decision.md](../../ket-qua/decision.md), [present_plan_168.md](../../work/present_plan_168.md) | Cả nhóm / 15/12/2026 (chưa chốt cuối) |

## Bổ sung kết quả kiểm độc lập và bản trình bày

Đã tái tạo mẫu trong bộ nhớ, khớp đủ 40 ID/thứ tự; tự chạy evalkit xác nhận TP v1/v2 5683/5438 trên 6816 hộp nhãn, IDSW 49/94. Đối chiếu lệch frame ở sequence 03 theo mẫu số dự đoán: f23–27 khớp nhãn frame trước 30/30, 20/20, 16/16, 10/10, 6/6, cùng frame chỉ 1 hộp/frame. Kết quả bổ sung tại [bàn giao](../../work/2A202603150_triage.md), không thay giao thức tính chỉ số chính.

Đã viết 3 phát hiện có khuyến nghị, đưa recall có trọng số từ Hùng vào [báo cáo nhóm](group_report.md), soạn [quyết định đề xuất](../../ket-qua/decision.md), xuất [PDF nháp 5 trang](../../ket-qua/present.pdf) và kiểm trực quan cả 5 trang (font tiếng Việt, bố cục, số trang). Có [script tái xuất](../../work/export_present.py), [kịch bản 6 phút và chất vấn](../../work/2A202603150_present_notes.md). Đây là công việc chuẩn bị có hỗ trợ AI; chưa xác nhận đồng thuận nhóm, hoàn tất T4, đã trình bày hoặc đã gửi LMS/exit ticket.

**Vướng mắc / hỗ trợ cần thiết:** Chờ Hùng đẩy bàn giao `01–08` để chốt phản biện `01–05`; chờ Toàn xác nhận chốt `33–37` và Khoa kiểm độc lập `ket-qua/fixes.csv`; chờ Lượng hợp nhất `ket-qua/triage.json` 40/40 (phút 90); chờ nhóm thống nhất tên hiển thị class 4/5, lý do trọng số `2:1` và quyết định cuối để hoàn thiện `group_report.md`, `decision.md` và cập nhật PDF cuối (đã có bản nháp 5 trang, chưa xác nhận nộp đúng mốc).

## 2. Kiểm chứng và điều đã học

- Kết quả đã kiểm bằng số liệu tổng hợp: `check_setup.py` đạt `Sẵn sàng.`; tái lập độc lập v1/v2 khớp `ket-qua/metrics_repro.md` (recall `5.683/6.816 = 83,4%` → `5.438/6.816 = 79,8%`, precision `96,8%` → `95,9%`, IDSW `49 → 94`, Frag `207 → 225`); recall có trọng số (class 4–5 = 2, class 1–3 = 1) khớp `ket-qua/slices.md` (`7.231/8.658 = 83,5%` → `6.762/8.658 = 78,1%`); đối chiếu `ket-qua/fixes.csv` đủ `30/30` thao tác (`11 delete_label`, `10 merge`, `4 split`, `5 set_class`); hoàn thành bàn giao nháp 8/8 phân loại (`2 LBL, 3 MDL, 2 PRC, 1 SNS`) và 5/5 phản biện (`1 SNS, 2 MDL, 2 LBL`); PDF nháp 5 trang đã xuất và kiểm trực quan 5/5; hồ sơ T6 cuối vẫn chưa chốt.
- Lệnh / cách kiểm, giao thức, nguồn file: `python check_setup.py`, `python -m evalkit --metrics all --v1`, `python -m evalkit --metrics all`, kiểm đếm `ket-qua/fixes.csv`, và script kiểm tra cục bộ dùng `evalkit.load_seq`, `match_all`, `build_episodes`, `iou_bev`, `support.csv`, `ego.json`, `bev_points.json` trên `student_pack/` (giao thức mặc định `BEV IoU ≥ 0,3`, khớp tham lam, không xét class, gộp tử số/mẫu số 5 sequence).
- Kết luận và giới hạn phép kiểm: Dữ liệu định lượng đã tách rõ 4 cơ chế lỗi trên 13 episode đã kiểm (`33–40` và `01–05`), gồm thiếu nhãn (`LBL`), nhãn đứt/trùng hộp (`LBL`), suy giảm/hộp ảo/tráo ID/lật hướng ở v2 (`MDL`), lệch `+1` frame sau khoảng đứt `f=21` ở `sequence_03` (`PRC`) và mất điểm cung góc LiDAR ở `sequence_03`/`sequence_04` (`SNS`). Giới hạn: phần triage hiện dựa trên phân tích số liệu/BEV bằng script, chưa rà trực quan toàn bộ trên trình duyệt `error_triage.html`; chưa có bản hợp nhất 40/40 (`ket-qua/triage.json`) và chưa có kết quả chấm `fixes.csv` từ coach nên chưa chốt quyết định cuối.
- Điều bản thân đã học: [tự điền sau khi làm].

## 3. Exit ticket cá nhân

Theo [mẫu của đề](../../templates/exit_ticket.md). Bản trả lời dưới đây có AI hỗ trợ tổng hợp từ dữ liệu đã kiểm; Thắng cần tự rà và gửi theo quy định lớp. Chưa xác nhận đã gửi.

1. **Phép đo phân biệt miss do nhãn và mô hình:** kiểm số điểm LiDAR, tính liên tục hình học nhãn và dự đoán v1/v2 tại cùng hộp/frame. Trong phần Thắng, episode miss 3 frame có 40–603 điểm, v1 khớp IoU 0,792–0,888 nhưng v2 không có hộp chồng lấn; bằng chứng ưu tiên MDL. Nếu nhãn nhảy kích thước/vị trí hoặc bị trùng mà dữ liệu độc lập không hỗ trợ, cần kiểm LBL; đồng thuận hai mô hình không phải nhãn chuẩn.
2. **Dùng episode để tránh đếm lặp cùng lỗi kéo dài:** gộp cùng track/cùng loại khi khoảng trống không quá 2 frame. Trong 8 episode Thắng: LBL và PRC đều có 2 episode, nhưng LBL gồm 9 frame lỗi còn PRC gồm 7 frame lỗi; kết luận “hai nguyên nhân xuất hiện bằng nhau” chỉ đúng theo episode, không đúng theo số frame lỗi. Mẫu này có 3 MDL/10 frame, 2 LBL/9 frame, 2 PRC/7 frame và 1 SNS/3 frame; số frame là số lượt lỗi của các episode, không suy thành số hộp độc lập hay phần giảm recall.
3. **Chưa chắc SNS giải thích trọn miss khi có 21 điểm:** một frame trong episode SNS vẫn có 21 điểm ở 45,5 m nhưng cả v1/v2 bỏ sót. Cần xem point cloud đầy đủ, phân bố điểm theo chiều cao, vùng che khuất và nhãn/ảnh độc lập; giữ khả năng lỗi chung mô hình hoặc nhãn cho tới khi có phép đo phân biệt. Không kết luận hỏng phần cứng hoặc xóa nhãn chỉ từ 0 điểm.

## Cập nhật đầu vào sau pull

Đã nhận phản biện Toàn 33–37 và tiếp nhận Lượng 33–40 (#40 giữ SNS kèm yếu tố chồng lấn), nguồn commit 3c32024/7a6436d. Toàn bỏ thao tác xóa vùng nghi SNS, bản fixes mới còn 29 thao tác (10 delete_label, 10 merge, 4 split, 5 set_class), nguồn 7498139. Các con số 30 thao tác ở phần ghi nhận trước đó là trạng thái lịch sử đã được thay thế; báo cáo nhóm/PDF hiện dùng 29. Đã dùng phương án Rework mô hình/nhãn/đồng bộ, Hold nguyên nhân vật lý cảm biến và trọng số từ bàn giao Khoa 6245656. Chưa có triage 40/40 hoặc bằng chứng đã nộp.

Đã tiếp nhận kiểm độc lập bản fixes mới của Khoa (cde4e40): 29/29 hợp lệ, 0 lỗi. Đã xử lý góp ý PDF e98d70e: cập nhật trạng thái tiếp nhận T4, phân biệt Hold phát hành với Rework phần lỗi, thống nhất báo cáo/quyết định/slide. Báo cáo nhóm được rút gọn và kiểm bản dàn A4 đúng 1 trang (Arial 9pt, bảng 8,2pt, lề ngang 30pt/dọc 24pt); bản kiểm giữ trong local/group_report_preview.pdf. PDF trình bày vẫn đúng 5 trang, kiểm lại trực quan không tràn/chồng chữ.

Tiếp nhận phép kiểm Hùng de9c600 và kiểm độc lập seq03 f23–30: cả v1/v2 cùng 7/83 TP bằng giao thức cùng frame. Đã cập nhật phát hiện PRC trên báo cáo/quyết định/PDF: ảnh hưởng recall tuyệt đối, không tạo chênh TP v1–v2 tại đoạn này; không diễn giải tỉ lệ PRC như phần suy giảm v2. Chưa có bản triage 40/40 để chốt phân bố nguyên nhân.

Đối chiếu JSON hỗ trợ 01–08 do Khoa chuẩn hóa (c4ab8fa): đúng 8 ID/thứ tự mẫu, evidence có số 8/8; mã 01–05 trùng cả 5 phản biện Thắng. Đã cập nhật tình trạng bàn giao trên báo cáo/PDF; chờ Lượng rà và xuất triage.json cuối. Không coi bản hỗ trợ là bản xuất trực tiếp của Hùng hoặc xác nhận chốt thay Lượng.

## Kết quả bàn giao T6 sau hợp nhất T4

Đã nhận 959a436, kiểm triage.json đủ 40 ID duy nhất, đúng mẫu 168, evidence có số 40/40: MDL 17/40, LBL 10/40, SNS 8/40, PRC 5/40. Năm mã phản biện 01–05 được giữ trong bản hợp nhất. Đã cập nhật bảng nguyên nhân báo cáo nhóm, quyết định và PDF 5 trang, kiểm lại dàn A4 một trang và bố cục PDF trước khi bàn giao qua Git cho Khoa. Giữ mã tạm, giới hạn lấy mẫu và trạng thái chưa xác nhận đồng thuận/trình bày/nộp. Các mô tả thiếu T4 ở phần lịch sử đã được thay thế bởi kết quả này.

## Xác nhận quyết định cuối

Ngày 15/12/2026, Thắng xác nhận trực tiếp trong hội thoại: **“Quyết định là Hold”**. Đã cập nhật decision.md, báo cáo nhóm và PDF theo Hold phát hành v2; Rework mô hình/nhãn/đồng bộ là công việc khắc phục trước lần xét tiếp theo. Chưa xác nhận đã trình bày, gửi exit ticket hoặc nộp LMS.
