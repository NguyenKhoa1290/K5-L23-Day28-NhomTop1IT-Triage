# Công việc cá nhân — Bùi Văn Thắng

- **Họ và tên:** Bùi Văn Thắng · **MSSV:** 2A202603150.
- **Vai trò:** Trưởng báo cáo · **Nhóm:** Top1IT · **Mã nhóm:** **168**.
- **Cập nhật kế hoạch:** 15/12/2026 (GMT+7). Mốc phút tính từ giờ bắt đầu lab do nhóm xác nhận.
- **Đầu vào:** student_pack/ · **Công cụ:** error_triage.html và python -m evalkit.
- **Sản phẩm phụ trách:** report/team/group_report.md; ket-qua/decision.md; ket-qua/present.pdf.
- [Phân công nhóm](../TEAM.md) · [Tiến độ nhóm](README.md) · [Báo cáo cá nhân](../report/team/2A202603150_BuiVanThang.md) · [Kiểm tra đầu vào](student_pack_review.md).

## Bắt đầu từ đâu

**Đã bàn giao báo cáo, quyết định Hold và PDF 5 trang; tiếp theo rà lại báo cáo cá nhân, chốt người nói và thực hiện trình bày/chất vấn.**

student_pack đã qua kiểm thiết lập và tái lập số liệu. Không tiếp tục tự gán Data-VF hoặc làm job CVAT 68 cho bài này. Dùng quy ước tạm đã được nhóm trưởng cho phép: **1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist**; xem [tham chiếu class](../docs/class_reference.md). Khi ghi tên phải nêu là tạm quy ước; giữ mã số nguồn. Sửa class vẫn cần bằng chứng riêng.

Mỗi thành viên vẫn có **8 episode phân loại** và **ít nhất 5 episode phản biện**. Số thứ tự là vị trí trong cùng mẫu 40, không phải ID hoặc số frame. Việc kiểm môi trường trước đây không xác nhận mỗi thành viên đã hoàn thành phần chuyên môn.

## 1. Checklist theo vai trò

- [x] Đọc nguồn yêu cầu và xác nhận phần việc tại TEAM.md; dùng student_pack/ và mã nhóm 168. (Đã sửa lồng thư mục `student_pack/` và kiểm `python check_setup.py` trả `Sẵn sàng.`).
- [x] Trước T6: chuẩn bị bố cục báo cáo một trang và 5 slide; nhận metrics/slices từ Hùng, thống kê nguyên nhân từ Lượng, căn cứ sửa từ Toàn; dùng student_pack_review.md làm minh chứng kiểm ban đầu, không gán thành tích cho người chưa làm.
- [x] T6 · phút 110–135: hoàn thiện report/team/group_report.md, đủ tên/MSSV, 2 câu kết luận, recall/precision/IDSW/Frag, phân bố nguyên nhân, căn cứ sửa và 3 phát hiện kèm số, khuyến nghị, ưu tiên.
- [x] T6: đưa recall có trọng số và lý do chọn trọng số từ Hùng vào báo cáo; so với recall thường, báo IDSW riêng. Nêu giới hạn mẫu v2, không quy trực tiếp tỉ lệ nguyên nhân thành phần giảm recall.
- [x] Hoàn thiện ket-qua/decision.md: Thắng xác nhận quyết định **Hold** trực tiếp trong hội thoại ngày 15/12/2026; có bằng chứng, điều kiện, đầu mối và phép đo tiếp theo. Không xác nhận mốc giờ nộp trong lab.
- [x] T6 · phút 135: xuất ket-qua/present.pdf gồm 5 slide, mở kiểm PDF và thống nhất số liệu với hồ sơ; bàn giao báo cáo, quyết định và PDF cho Khoa.
- [ ] Phút 135–175: phân phần nói/hỗ trợ; tổ chức trình bày 6 phút và chất vấn 2 phút theo lịch lớp, dùng số đã kiểm chứng.

- [x] Xuất PDF nháp 5 trang tại ket-qua/present.pdf; render và kiểm trực quan cả 5 trang, chưa thay trạng thái bản cuối.
- [x] Viết 3 phát hiện có số, khuyến nghị và bảng quyết định đề xuất; giữ rõ phần chờ triage 40/40/đồng thuận nhóm.

- [x] Rút gọn báo cáo nhóm, kiểm bản dàn A4 đạt 1 trang; cập nhật góp ý Khoa về 29/29 fixes và phạm vi Hold/Rework trên báo cáo, quyết định, PDF.

## 2. Phân loại 8 episode — phút 45–90

- [x] Nhận episode thứ tự **33–40** từ cùng bản ket-qua/sample40.json đã chốt theo mã 168, điền ID thật vào bảng.
- [x] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode (có hỗ trợ AI chạy script `evalkit`/BEV, lưu nháp tại `local/thang_triage_33_40.json`; nên rà thêm trên `error_triage.html` trước khi hợp nhất).
- [x] Trường hợp chưa chắc chắn: ghi mã tạm, giả thuyết còn lại và phép đo phân biệt; trao đổi với Lượng.
- [x] Xuất và bàn giao 8 episode cho Lượng; Toàn đã chốt 33–37 tại 3c32024, Lượng tiếp nhận 33–40 và giữ SNS #40 tại 7a6436d. Không xác nhận thời điểm bàn giao đạt hạn phút 90.

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 33 | 04-fp-P20155-21 | [x] | [x] | [x] Toàn chốt `3c32024` | LBL — f=21–25 cách 23,0–39,9 m (`pts_med=78`, `14–207` điểm, cụm BEV `3,6–4,0×1,0–1,9 m` ở f=21–23), score TB `0,813`, v1 IoU `1,000`, f=26 khớp `L1335` IoU `0,724` (`L1335` chỉ có 1 frame f=26); ở góc `-163,7°..+127,2°` ngoài vùng mất điểm `0°..+120°`, không lệch khung (`df=0` khớp `24–32/52–55` vs `df=±1` chỉ `1–5`). Thiếu nhãn f=21–25 (khuyến nghị báo cáo, `fixes.csv` không có `add_label`). (`local/thang_triage_33_40.json`, đã hợp nhất `959a436`) |
| 34 | 05-fp-P20034-7 | [x] | [x] | [x] Toàn chốt `3c32024` | LBL — `P20034` khớp `L1141` ở f=3–6 (IoU `0,883–0,937`) và f=12–19 (IoU `0,756–0,940`), nhưng `L1141` đứt nhãn ở f=7–11 dù cách `4,85–10,25 m` (`pts_med=2.952,5`, `1.643–5.043` điểm, cụm BEV `4,70–4,72×1,73–1,91 m`), score `0,916–0,929`, v1 IoU `1,000`; không gần gap. Thiếu nhãn giữa track (khuyến nghị báo cáo). (`local/thang_triage_33_40.json`, đã hợp nhất `959a436`) |
| 35 | 01-miss-L1239-24 | [x] | [x] | [x] Toàn chốt `3c32024` | MDL — `sequence_01` không có gap; `L1239` (class 4) ổn định (`lab_size_jump=0,60`, `lab_yaw_jump=10,9°`), f=24–26 cách `7,64–24,00 m`, `40–603` điểm (`pts_med=420`); v1 khớp liên tục 8/8 frame `P1=20128` (f=24–26 IoU `0,888/0,862/0,792`), nhưng v2 bỏ sót 3/3 frame (`bestP2=0,000`) và đổi ID `P20129→P20189` ở f=27. (`local/thang_triage_33_40.json`, đã hợp nhất `959a436`) |
| 36 | 03-fp-P20268-56 | [x] | [x] | [x] Toàn chốt `3c32024` | MDL — xa gap (`f=5,21`), ego đứng yên (`|tx|,|ty|≤0,001 m`); hộp cố định tại `(13,89, -15,57)`, `d=20,87 m`, `0–1` điểm LiDAR (`pts_med=0`, `0` điểm BEV trong hộp dù cung `-60°..-30°` có `210–244` điểm bình thường), score thấp `0,368–0,518` (TB `0,451`), v1 không dự đoán (`bestV1=0,000`), không có nhãn -> hộp ảo của v2. (`local/thang_triage_33_40.json`, đã hợp nhất `959a436`) |
| 37 | 02-miss-L1188-9 | [x] | [x] | [x] Toàn chốt `3c32024` | MDL — `L1188` (class 5) xa gap (`f=28,49,52`), f=9–11 cách `23,32–34,81 m` (`d_med=28,92 m`), `32–68` điểm (`pts_med=50`, cung `-150°..-90°` bình thường `240–361` điểm); v1 khớp 3/3 frame `P1=20087` IoU `0,825/0,790/0,699` và f=12 cả v1/v2 cùng khớp IoU `0,845`, riêng v2 miss f=9–11 (`bestP2=0,000`). (`local/thang_triage_33_40.json`, đã hợp nhất `959a436`) |
| 38 | 03-fp-P20139-22 | [x] | [x] | không thuộc phần phản biện bắt buộc (`959a436`) | PRC — ngay sau ego gap f=21 (`dt=2.000 ms`, `near_gap=true`, `co_eps=87`): f=21 khớp `L1269` IoU `0,808` (`578` điểm), f=22–24 có `5–103` điểm (`pts_med=49`, v1 IoU `1,000`), mất khớp ở `df=0` nhưng `P20139[23..24]` khớp `L1269[22..23]` (`df=-1`) IoU `0,910/0,649`; toàn cảnh f=22–24 khớp `30/35, 20/24, 16/16` khi dịch `+1` frame vs `1–2` hộp ở `df=0`. (`local/thang_triage_33_40.json`) |
| 39 | 03-fp-P20169-24 | [x] | [x] | không thuộc phần phản biện bắt buộc (`959a436`) | PRC — cùng lỗi lệch `+1` frame kéo dài sau ego gap f=21 (`co_eps=48`): f=21 khớp `L1258` IoU `0,703` (`298` điểm); f=24–27 có `9–43` điểm (`pts_med=20`, v1 IoU `1,000`), 4/4 frame `P20169[24..27]` khớp `L1258[23..26]` (`df=-1`) IoU `0,876/0,580/0,642/0,852`; toàn cảnh f=24–27 khớp `100%` (`16/16, 10/10, 6/6, 5/5`) ở `df=+1` vs `1` hộp ở `df=0`. (`local/thang_triage_33_40.json`) |
| 40 | 04-miss-L1302-22 | [x] | [x] | Lượng xác nhận SNS (`7a6436d`, `959a436`) | SNS — ở xa `42,28–52,86 m` (`d_med=45,50 m`), điểm thưa `6/21/0` (`pts_med=6`, `min=0`) và f=24 (`+11,8°`) lọt vùng mất điểm `0°..+120°` của `seq_04` (cung `10°..20°` còn `0` điểm BEV); cả v1/v2 cùng miss f=22–24 rồi cùng khớp lại ngay khi cung `0°..30°` phục hồi lên `170` điểm ở f=25–27 (IoU `0,875/0,543/0,649`). Ghi chú giữ kèm yếu tố chồng lấn f=23 có `21` điểm ở `45,5 m`. (`local/thang_triage_33_40.json`) |

## 3. Phản biện chéo tối thiểu 5 episode

- [x] Kiểm độc lập episode thứ tự **01–05** do **Phạm Văn Hùng** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác (đã kiểm trên `student_pack` bằng `evalkit`/BEV và đối chiếu với mã nháp của Hùng trong `work/2A202603161_PhamVanHung.md`; chờ bản bằng chứng đầy đủ và kiểm giao diện của Hùng để chốt).
- [x] Ghi đồng ý / cần sửa / chưa đủ chứng cứ; trao đổi và chốt xử lý cùng chủ sở hữu và Lượng theo bản hợp nhất Lượng 959a436; không xác nhận đã hoàn thành đúng hạn buổi lab.

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 01 | 03-id-L1329-51 | Đồng ý SNS (đã chốt mã `959a436`; chờ Hùng–Lượng đồng bộ câu evidence `f38–50`) | Cung góc `-180°..-60°` của `seq_03` mất sạch điểm LiDAR suốt 13 frame f=38–50 (`0–1` điểm BEV/cung 30° vs `>800` ở f=37, 51). `L1329` (góc `-98,6°`, `22,2 m`) tụt về `0` điểm f=38–50 khiến cả v1/v2 cùng miss (trừ 1 hit yếu f=47 `P2=20236`/`P1=20239`), tới f=51 cung `-120°..-90°` hồi `249` điểm (`L1329` có `78` điểm) thì cả v1/v2 cùng tạo track mới (`P20236→P20246`, `P20239→P20249`, IoU `0,907`). | [x] mã chốt (`de9c600`, `959a436`); còn đồng bộ câu evidence |
| 02 | 04-id-P20164-23 | Đồng ý MDL (chốt `de9c600`, `959a436`) | Hai xe thật chạy song song cách `~3,5–4 m`: `L1287` (`x≈10,0–10,7 m`) và `L1289` (`x≈13,1–14,5 m`, cùng tồn tại f=21–26). Bản v1 bám đúng liên tục `L1287↔P1=20172` và `L1289↔P1=20174` không đổi ID; riêng v2 tráo chéo `(P20162, P20164)` ngay tại f=23 khi rất gần (`18,5–19,0 m`) và rất dày điểm (`558` và `634` điểm LiDAR, `P20164` IoU `0,870`, score `0,947`) — xảy ra trước khi vào vùng mất điểm f=24. | [x] |
| 03 | 01-id-P20116-20 | Đồng ý LBL (chốt `de9c600`, `959a436`; đã đưa dòng 1 `fixes.csv`) | `seq_01` không có gap; cả v2 (`P20116`) và v1 (`P1=20115`, IoU `1,000`) bám liên tục 4/4 frame f=18–21 một xe chạy đều (`y: -33,9→-4,2→+26,2→+58,9 m`, `cls=1`, `yaw≈89–92°`, `60/615/102/8` điểm, IoU `0,769–0,956`), nhưng nhãn bị cắt đôi thành `L1225` (f=18–19) và `L1233` (f=20–21), chồng lấn frame `= 0`. Đã đưa vào `merge,sequence_01,1225,1233`. | [x] |
| 04 | 01-id-P20271-54 | Đồng ý LBL (chốt `de9c600`, `959a436`; đã đưa dòng 2 `fixes.csv`) | `seq_01` không có gap; tại vị trí xe đứng yên `(2,90, -34,04)`, `d≈34,1 m`, `152–162` điểm LiDAR, hai track nhãn `L1385` (`cls=1`, f=45–56) và `L1404` (`cls=2`, f=48–59) trùng khít nhau 8 frame f=48–55 (**IoU `0,923–0,960`**, lệch tâm `0,04–0,07 m`), sau đó f=56 `L1385` nhảy `3,3 m` sang xe khác tại `(-0,27, -33,22)`. Đã đưa vào `delete_label,sequence_01,1385,48,55`. | [x] |
| 05 | 05-yaw-L1184-6 | Đồng ý MDL (chốt `de9c600`, `959a436`) | `L1184` (class 4, `2,30×0,77×1,43 m`, đứng yên tốc độ `0,07 m/s`, xa gap) giữ `yaw` nhãn nhất quán `80,8°–93,3°` suốt 8/8 frame f=6–13 (`lab_yaw_jump=10,0°`, cùng hướng các xe lân cận `87–95°`). Bản v1 (`P1=20076`) dự đoán đúng hướng suốt 7/7 frame khớp (`|Δyaw| = 0,1°–2,5°`), trong khi v2 (`P2=20076`) lật ngược 180° ở 4 frame xa f=6–9 (`51,0–75,5 m`, `7–22` điểm, `|Δyaw| = 178,3°–179,9°`) rồi tự xoay lại đúng `|Δyaw| = 0,4°–2,5°` ở f=11–13 (`26,8–35,7 m`, `30–69` điểm). | [x] |

## 4. Bàn giao và hoàn tất

- [x] Kiểm sản phẩm phụ trách đúng đường dẫn, có nguồn số liệu và ghi phần còn thiếu; bàn giao cho người nhận.
- [x] Điền file báo cáo cá nhân theo kết quả đã kiểm chứng; phân biệt việc tự làm và việc hỗ trợ. Không xác nhận đã nộp đúng hạn trong buổi lab.
- [x] Chuẩn bị phần trình bày / câu trả lời chất vấn có căn cứ; [ghi chú và phân thời gian đề xuất](2A202603150_present_notes.md). Chờ nhóm xác nhận người nói.
- [ ] Phút 175–180: tự trả lời và gửi 3 câu exit ticket theo kênh coach thông báo.
- [ ] Nộp URL repo lên LMS bằng tài khoản cá nhân theo hạn coach xác nhận.

## 5. Tổng hợp tiến độ và vướng mắc

**Tiến độ checklist:** 18/21 mục = 85.7%. T4 đủ 40/40, hồ sơ T6 đã cập nhật và quyết định Hold được Thắng xác nhận. Còn trình bày, gửi exit ticket và nộp LMS chưa có xác nhận.

**Phân loại:** 8/8 (đã bàn giao JSON tại [2A202603150_triage.md](2A202603150_triage.md), Toàn chốt 33–37, Lượng tiếp nhận 33–40 tại 7a6436d) · **Phản biện:** 5/5 đã chốt theo bản hợp nhất Lượng 959a436; phần evidence #01 được theo dõi cập nhật riêng với Hùng/Lượng · **Bàn giao:** hồ sơ T6 gồm [group_report.md](../report/team/group_report.md), [decision.md](../ket-qua/decision.md) và PDF 5 trang đã chuyển Khoa kiểm; Hold được Thắng xác nhận tại e297640.

**Cập nhật tiếp nhận:** Toàn đã chốt 33–37 (3c32024); Lượng tiếp nhận đủ 33–40 và xác nhận #40 SNS, giữ ghi chú f23 có 21 điểm (7a6436d). Khoa bàn giao phương án Hold phát hành kèm Rework mô hình/nhãn/đồng bộ, Hold nguyên nhân vật lý cảm biến và trọng số 4–5=2, 1–3=1 (6245656).

**Vướng mắc hiện tại:** đã dọn gọn các mô tả lịch sử `30 thao tác`/`chờ triage`, bổ sung mục `Điều bản thân đã học` trong [báo cáo cá nhân](../report/team/2A202603150_BuiVanThang.md) (Thắng tự rà lại trước khi nộp), cập nhật [kịch bản trình bày](2A202603150_present_notes.md) sang số liệu `40/40` và chuẩn hóa metadata của [present.pdf](../ket-qua/present.pdf). Còn lại: (1) theo dõi Hùng/Lượng đồng bộ câu evidence `#01` và rà ảnh hưởng (nếu có); (2) xác nhận phân công nói, thực hiện trình bày/chất vấn, tự gửi exit ticket và nộp URL LMS; (3) Khoa tự tạo/push tag `fixes-d28` và `nop-d28`. Giữ ba mục trình bày/exit ticket/LMS chưa tick và checklist **18/21**. [Đối chiếu tiến độ cả nhóm ngày 15/12/2026](README.md).

**Quy tắc lưu và bàn giao:** mỗi người dùng trình duyệt/profile riêng với cùng mã 168; xuất phần triage của mình thường xuyên vì dữ liệu nhập được lưu localStorage. Giữ bản xuất tạm trong local/ để tránh ghi đè bản nhóm. Chỉ Lượng hợp nhất triage cuối, Toàn giữ fixes cuối, Thắng giữ báo cáo cuối. Không tải student_pack, ảnh, nhãn hoặc dữ liệu chi tiết lên dịch vụ bên ngoài.

**Tiếp nhận de9c600:** đã kiểm độc lập cùng frame seq03 f23–30 v1/v2 đều 7/83 TP; đưa giới hạn PRC vào báo cáo, quyết định và PDF. Đây là cập nhật bằng chứng của mục báo cáo đã tick, không tăng số mục hoàn thành. Hùng ghi đã gửi 8/8 cho Lượng nhưng ket-qua/triage.json chưa có trên Git; chờ Lượng xuất bản hợp nhất chính thức.

**Tiếp nhận c4ab8fa:** đối chiếu JSON hỗ trợ 01–08 đủ 8 ID đúng sample, bằng chứng có số 8/8 và 5/5 mã phản biện Thắng khớp. Đã sửa trạng thái đầu vào trên báo cáo/PDF; giữ 12/21 vì chưa có bản hợp nhất được Lượng xác nhận, không tự tick thay việc chốt của người khác.

**Chốt đầu vào T4 (959a436):** kiểm đúng 40 ID duy nhất theo sample, evidence có số 40/40; MDL 17/40, LBL 10/40, SNS 8/40, PRC 5/40. Đối chiếu 5 mã 01–05 của Thắng được giữ trong bản Lượng hợp nhất; chốt kiểm phản biện theo hồ sơ Git. Bàn giao báo cáo nhóm, decision và PDF cập nhật cho Khoa qua Git, không xác nhận mốc giờ nộp. Các ghi chú thiếu T4 phía trên là lịch sử đã được thay thế.

**Chuẩn bị exit ticket:** đã điền 3 câu trả lời kỹ thuật có căn cứ trong báo cáo cá nhân từ kết quả kiểm episode; có ghi AI hỗ trợ và yêu cầu Thắng tự rà. Mục gửi exit ticket vẫn chưa tick vì không có xác nhận gửi; checklist giữ 17/21.

**Chốt quyết định:** Thắng xác nhận “Quyết định là Hold” trong hội thoại ngày 15/12/2026. Đã cập nhật đồng bộ decision.md, báo cáo nhóm và PDF; Rework là việc khắc phục, không phải quyết định phát hành thay thế. Các ghi chú chờ quyết định ở trên là lịch sử trước xác nhận này.
