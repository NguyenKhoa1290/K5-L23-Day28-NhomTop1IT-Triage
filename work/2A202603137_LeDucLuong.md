# Công việc cá nhân — Lê Đức Lượng

- **Họ và tên:** Lê Đức Lượng · **MSSV:** 2A202603137.
- **Vai trò:** Trưởng phân loại · **Nhóm:** Top1IT · **Mã nhóm:** **168**.
- **Cập nhật kế hoạch:** 15/12/2026 (GMT+7). Mốc phút tính từ giờ bắt đầu lab do nhóm xác nhận.
- **Đầu vào:** student_pack/ · **Công cụ:** error_triage.html và python -m evalkit.
- **Sản phẩm phụ trách:** ket-qua/sample40.json; ket-qua/triage.json; thống kê nguyên nhân cho báo cáo.
- [Phân công nhóm](../TEAM.md) · [Tiến độ nhóm](README.md) · [Báo cáo cá nhân](../report/team/2A202603137_LeDucLuong.md) · [Kiểm tra đầu vào](student_pack_review.md).

## Bắt đầu từ đâu

**Tạo và chốt một mẫu 40 episode bằng mã 168, đối chiếu giao diện rồi gửi thứ tự/ID cho cả nhóm.**

student_pack đã qua kiểm thiết lập và tái lập số liệu. Không tiếp tục tự gán Data-VF hoặc làm job CVAT 68 cho bài này. Dùng quy ước tạm đã được nhóm trưởng cho phép: **1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist**; xem [tham chiếu class](../docs/class_reference.md). Khi ghi tên phải nêu là tạm quy ước; giữ mã số nguồn. Sửa class vẫn cần bằng chứng riêng.

Mỗi thành viên vẫn có **8 episode phân loại** và **ít nhất 5 episode phản biện**. Số thứ tự là vị trí trong cùng mẫu 40, không phải ID hoặc số frame. Việc kiểm môi trường trước đây không xác nhận mỗi thành viên đã hoàn thành phần chuyên môn.

## 1. Checklist theo vai trò

- [x] Đọc nguồn yêu cầu và xác nhận phần việc tại TEAM.md; dùng student_pack/ và mã nhóm 168.
- [x] Trước T4: kiểm ket-qua/sample40.json đã tồn tại hay chưa. Nếu chưa có, chạy python -m evalkit --sample 168; nếu đã có bản chốt, giữ nguyên và xác nhận mã 168, version v2, IoU 0.3.
- [x] Trước T4: mở error_triage.html, nhập 168, đối chiếu danh sách mẫu với JSON; chốt thứ tự 1–40 và bàn giao ID thật theo TEAM.md. Không lấy mẫu riêng theo MSSV hoặc chia theo sequence CVAT. *(Đã đối chiếu trực tiếp hàm `fnv1a`/`sampleEps('168')` của `error_triage.html` trên `student_pack/triage_data.js`: khớp 40/40 thứ tự và ID với `ket-qua/sample40.json`, đã push commit `32e495d`.)*
- [x] T4 · phút 45–90: thống nhất MDL/LBL/SNS/PRC và bằng chứng có số; chưa đủ chứng cứ thì ghi mã tạm, giả thuyết còn lại và phép đo phân biệt. *(Đã đủ 40/40 mã hợp lệ và bằng chứng có số; 5 cặp phản biện chéo 5/5 đều đồng thuận; giữ mã tạm `LBL` cho `#13` kèm giả thuyết còn lại và phép đo phân biệt.)*
- [x] T4 · trước phút 90: nhận bản xuất từng người, nhập/hợp nhất và rà cảnh báo trùng/thiếu; xử lý bất đồng cùng chủ sở hữu và người phản biện, giữ bằng chứng thống nhất. *(Đã nhận đủ 5/5 thành viên: Hùng `01–08`, Khoa `09–16`, Lượng `17–24`, Toàn `25–32`, Thắng `33–40`; hợp nhất vào `ket-qua/triage.json`, 0 trùng, 0 thiếu, 0 lỗi định dạng.)*
- [ ] T4 · phút 90: xuất ket-qua/triage.json và ket-qua/sample40.json; kiểm đủ 40 episode duy nhất đúng mẫu, evidence có số 40/40; bàn giao cho Khoa và gửi kênh coach theo thông báo. *(Đã xuất, kiểm đạt 40/40 bằng cả Python và nguyên hàm JS của `error_triage.html` [`skip=0, dup=0, noNum=0`], đẩy lên `main` commit `959a436` và lập bàn giao tại [2A202603137_triage_handoff.md](2A202603137_triage_handoff.md); chỉ còn bước người dùng tự gửi qua kênh coach theo thông báo.)*
- [x] T5–T6: bàn giao ứng viên LBL và căn cứ cho Toàn; gửi số MDL/LBL/SNS/PRC, mẫu số, trường hợp mã tạm và giới hạn suy luận cho Thắng. *(Đã bàn giao đầy đủ 40/40 thống kê, mã tạm `#13`, giới hạn suy luận và đối chiếu 10/40 `LBL` với `ket-qua/fixes.csv` bản 29 dòng tại [2A202603137_triage_handoff.md](2A202603137_triage_handoff.md).)*

## 2. Phân loại 8 episode — phút 45–90

- [x] Nhận episode thứ tự **17–24** từ cùng bản ket-qua/sample40.json đã chốt theo mã 168, điền ID thật vào bảng.
- [x] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode. *(Lưu tạm tại `local/luong_triage_17_24.json`: `2 MDL`, `3 LBL`, `3 SNS`, `0 PRC`.)*
- [x] Trường hợp chưa chắc chắn: ghi mã tạm, giả thuyết còn lại và phép đo phân biệt; ghi rõ giả thuyết và trao đổi với người phản biện hoặc Khoa. *(Cả 8/8 episode `17–24` đều đủ chứng cứ định lượng, không có mã tạm; Khoa đã kiểm độc lập và đồng ý `5/5` cho `17–21` tại `work/2A202603168_triage.md`.)*
- [x] Xuất phần triage, đưa vào bản hợp nhất nhóm trước phút 90; nhận phản biện và xác nhận phần đã thống nhất. *(Đã đưa đủ `17–24` từ `local/luong_triage_17_24.json` vào bản hợp nhất `ket-qua/triage.json` 40/40.)*

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 17 | `04-id-L1240-25` | [x] | [x] | [x] | SNS (thống nhất với Khoa, `2019d42`) — cung góc LiDAR +30°..+90° mất điểm hoàn toàn (0 điểm) f=19–24 (20–28 nhãn/frame về 0 điểm); L1240 tụt 1761→0 điểm f=21–24 (4.8–39.9m), hồi 44 điểm f=25; cả v1/v2 đổi ID y hệt (`local/luong_triage_17_24.json`) |
| 18 | `02-id-L1319-46` | [x] | [x] | [x] | MDL (thống nhất với Khoa, `2019d42`) — class 5 (tạm: Cyclist), không gần gap, có 28–196 điểm f=41–45 (9.7–32.6m); v1 bám liên tục 1 ID P1=20211 (6/7 frame, IoU 0.43–0.84), v2 miss 5 frame f=41–45 nên đổi ID ở f=46 (`local/luong_triage_17_24.json`) |
| 19 | `04-id-L1230-25` | [x] | [x] | [x] | SNS (thống nhất với Khoa, `2019d42`) — cùng cung góc mất điểm +30°..+90° của seq_04 f=21–24; L1230 tụt 1082→0 điểm f=21–24 (6.9–39.5m), hồi 45 điểm f=25; nhãn ổn định (size_jump=0.60), cả v1/v2 đổi ID y hệt (`local/luong_triage_17_24.json`) |
| 20 | `01-size-L1182-8` | [x] | [x] | [x] | MDL (thống nhất với Khoa, `2019d42`) — class 3 (tạm: Bus), 18 frame f=8–26, pts_med=615 (tới 12692 điểm); LiDAR BEV dài 11.40–12.73m khớp nhãn (12.26m) & v1 (11.45–13.07m, IoU 0.80–0.95); v2 co ngắn còn 7.52m (`local/luong_triage_17_24.json`) |
| 21 | `03-id-L1329-47` | [x] | [x] | [x] | SNS (thống nhất với Khoa, `2019d42`) — cung góc LiDAR -180°..-60° mất điểm hoàn toàn (0–1 điểm/frame) suốt 13 frame f=38–50 (4–16 nhãn/frame về 0 điểm); L1329 về 0 điểm f=38–50 rồi hồi 78 điểm f=51 (22.2m); v1/v2 đổi ID y hệt (`local/luong_triage_17_24.json`) |
| 22 | `01-id-L1329-38` | [x] | [x] | [ ] | LBL (khớp đối ứng `#14: 01-id-L1324-38` của Khoa) — tráo track ID nhãn L1329↔L1324 tại f=38 (50 điểm, 29.4m): L1324 nhảy 7.57m sau bù ego (gấp đôi bước 3.5–3.9m) & đổi chiều dài 1.35→2.30m; cả v1/v2 bám mượt không tráo. Ứng viên LBL cho Toàn (`local/luong_triage_17_24.json`) |
| 23 | `05-id-L1427-33` | [x] | [x] | [ ] | LBL — tráo track ID nhãn L1427↔L1423 tại f=33 (13 điểm, 52.8m, không gần gap): L1427 nhảy ngang làn 4.09m (-4.37→-8.46m), L1423 nhảy ngược +3.80m; cả v1/v2 giữ đúng làn. Ứng viên LBL cho Toàn (`local/luong_triage_17_24.json`) |
| 24 | `01-cls-L1434-58` | [x] | [x] | [ ] | LBL — nhãn trùng lặp chồng khít: L1434 (cls=1) nhảy 4.3m ở f=56–59 đè lên L1404 (cls=2, 152–161 điểm f=50–59), cách tâm 0.06–0.10m, BEV IoU=0.908–0.935; cả v1/v2 (cls=2) khớp nhầm sang L1434. Ứng viên LBL (`delete_label` f=56–59) cho Toàn (`local/luong_triage_17_24.json`) |

## 3. Phản biện chéo tối thiểu 5 episode

- [x] Kiểm độc lập episode thứ tự **25–29** do **Trịnh Xuân Toàn** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác. *(Đã kiểm độc lập trên `student_pack` bằng `evalkit` và đối chiếu bản nháp của Toàn trong `work/2A202603121_TrinhXuanToan.md`.)*
- [x] Ghi đồng ý / cần sửa / chưa đủ chứng cứ; trao đổi và chốt xử lý cùng chủ sở hữu và Lượng trước phút 90. *(Toàn đã tiếp nhận, bổ sung đủ số IoU lệch `df=±1` + thống kê 6 frame và chốt `5/5` ở commit `c3187a5`.)*

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 25 | `03-miss-L1250-21` | Đồng ý PRC (đã chốt `c3187a5`) | Kiểm chéo xác nhận f=22–24 (3/4 frame) có `L1250[f]` khớp `P2=20173[f+1]` và `P1=20174[f+1]` với IoU `0.716 / 0.787 / 0.430` (toàn seq_03 f=22–30 lệch +1 frame sau ego gap f=21, khớp 83–100% ở `df=+1` vs 1–2 hộp ở `df=0`). Toàn đã bổ sung số IoU `df=+1` và ghi chú yếu tố chồng lấn MDL ở f=21 (92 điểm, v1 IoU 0.803). | [x] |
| 26 | `01-fp-P20206-33` | Đồng ý LBL (đã chốt `c3187a5`) | Kiểm chéo xác nhận 6/6 frame v1 IoU=1.00, pts_med=60 (min=8 ở f=33, max=1946 ở f=35), phủ LiDAR BEV rõ hình khối xe (`5.30–5.50 m × 1.69–2.18 m` ở f=34–36), score TB 0.831 nhưng thiếu nhãn hoàn toàn. Toàn đã bổ sung đủ thống kê 6 frame và ghi đưa vào khuyến nghị báo cáo. | [x] |
| 27 | `03-miss-L1266-22` | Đồng ý PRC (đã chốt `c3187a5`) | Kiểm chéo xác nhận f=21 khớp `P2=20125`/`P1=20128` IoU=0.783, còn 4/4 frame f=22–25 `L1266[f]` khớp `P2=20125[f+1]` và `P1=20128[f+1]` với IoU `0.846 / 0.935 / 0.906 / 0.801` (so với 0.136 và 0.00 tại `df=0`). Toàn đã cập nhật đủ số IoU `df=+1`. | [x] |
| 28 | `03-fp-P20124-22` | Đồng ý PRC (đã chốt `c3187a5`) | Kiểm chéo xác nhận f=21 khớp `L1267[21]` IoU=0.838 (515 điểm); f=22–25 có 7–792 điểm (pts_med=110.5, v1 IoU=1.00) và `P20124[23..25]` khớp `L1267[22..24]` với IoU `0.862 / 0.844 / 0.550` (lệch 1 frame sau gap f=21). Toàn đã cập nhật khoảng điểm `7–792` và IoU `df=-1`. | [x] |
| 29 | `02-miss-L1189-9` | Đồng ý MDL (đã chốt `c3187a5`) | Kiểm chéo khớp hoàn toàn: class 5 (tạm: Cyclist), không gần gap (gaps f=28, 49, 52), 28–111 điểm (pts_med=57, d=16.8–34.9 m), v1 khớp 5/5 frame IoU `0.40–0.86` và f=14 cả hai bản cùng khớp IoU 0.68, riêng v2 miss 5/5 frame f=9–13. | [x] |

## 4. Bàn giao và hoàn tất

- [x] Kiểm sản phẩm phụ trách đúng đường dẫn, có nguồn số liệu và ghi phần còn thiếu; bàn giao cho người nhận. *(Đã kiểm `ket-qua/sample40.json` và `ket-qua/triage.json` bằng Python + nguyên hàm JS của `error_triage.html`, ghi SHA-256 và bàn giao tại [2A202603137_triage_handoff.md](2A202603137_triage_handoff.md).)*
- [ ] Điền file báo cáo cá nhân trước phút 135; phân biệt việc tự làm và việc hỗ trợ. *(Đã cập nhật phần công việc thực tế và kiểm chứng có hỗ trợ AI tại `report/team/2A202603137_LeDucLuong.md`; giữ chưa tick chờ người dùng tự điền mục `Điều bản thân đã học` và 3 câu `Exit ticket`.)*
- [x] Chuẩn bị phần trình bày / câu trả lời chất vấn có căn cứ theo phân công nhóm. *(Đã soạn bản nháp kịch bản nói Slide 4 và 6 câu hỏi chất vấn có số liệu tại [2A202603137_present_notes.md](2A202603137_present_notes.md); người dùng rà lại và tự trình bày.)*
- [ ] Phút 175–180: tự trả lời và gửi 3 câu exit ticket theo kênh coach thông báo. *(Phần người dùng tự thực hiện.)*
- [ ] Nộp URL repo lên LMS bằng tài khoản cá nhân theo hạn coach xác nhận. *(Phần người dùng tự thực hiện.)*

## 5. Tổng hợp tiến độ và vướng mắc

**Tiến độ checklist:** 14/18 mục = 77.8% *(4 mục còn lại thuộc phần người dùng tự thực hiện: gửi `triage.json`+`sample40.json` qua kênh coach, tự điền phần học được/exit ticket trong báo cáo cá nhân, gửi exit ticket phút 175–180 và nộp URL repo lên LMS)*. Đã kiểm `python check_setup.py` (`Sẵn sàng.`), tạo và đối chiếu khớp 40/40 `ket-qua/sample40.json` với `error_triage.html` mã `168`, hoàn thành và chốt phản biện `17–21` với Khoa (`5/5`), chốt phản biện `25–29` với Toàn (`5/5`), hợp nhất và kiểm chuẩn đủ **`40/40`** vào `ket-qua/triage.json` (`959a436`, JS checker `skip=0, dup=0, noNum=0`), lập bàn giao chính thức tại [2A202603137_triage_handoff.md](2A202603137_triage_handoff.md) và soạn ghi chú trình bày/chất vấn tại [2A202603137_present_notes.md](2A202603137_present_notes.md). Bảng episode là chi tiết, không cộng lặp vào số mục checklist.

**Phân loại:** 8/8 (đã thống nhất `17–21` với Khoa; lưu `local/luong_triage_17_24.json`: `2 MDL, 3 LBL, 3 SNS, 0 PRC`) · **Phản biện:** 5/5 (đã chốt `25–29` với Toàn) · **Hợp nhất nhóm (`ket-qua/triage.json` — đủ `40/40`):**
- **Theo nguyên nhân gốc (`n = 40`):** `MDL`: **17/40 (42,5%)** · `LBL`: **10/40 (25,0%)** *(gồm 1 mã tạm `#13`)* · `SNS`: **8/40 (20,0%)** · `PRC`: **5/40 (12,5%)**.
- **Theo thành viên:** Hùng `01–08` (`5 MDL, 2 LBL, 1 SNS, 0 PRC`, Thắng đã phản biện đồng ý `5/5` cho `01–05`) · Khoa `09–16` (`3 MDL, 2 LBL [1 tạm], 3 SNS, 0 PRC`) · Lượng `17–24` (`2 MDL, 3 LBL, 3 SNS, 0 PRC`) · Toàn `25–32` (`4 MDL, 1 LBL, 0 SNS, 3 PRC`) · Thắng `33–40` (`3 MDL, 2 LBL, 1 SNS, 2 PRC`).
- **Theo loại episode (`n = 40`):** `id` (`18`: `6 MDL, 5 LBL, 7 SNS`), `miss` (`8`: `5 MDL, 1 SNS, 2 PRC`), `fp` (`8`: `2 MDL, 3 LBL, 3 PRC`), `cls` (`2`: `2 LBL`), `yaw` (`2`: `2 MDL`), `size` (`2`: `2 MDL`).
- **Theo sequence (`n = 40`):** `sequence_01` (`10`: `3 MDL, 7 LBL`), `sequence_02` (`5`: `5 MDL`), `sequence_03` (`11`: `3 MDL, 3 SNS, 5 PRC`), `sequence_04` (`9`: `3 MDL, 1 LBL, 5 SNS`), `sequence_05` (`5`: `3 MDL, 2 LBL`).
- **Mã tạm / giả thuyết phụ cần nêu khi bàn giao Thắng:** `#13 (01-cls-L1116-0)` giữ mã tạm `LBL` (chưa loại trừ lỗi chung mô hình, cần bảng class chính thức/camera); các mục ghi chú giả thuyết phụ/chồng lấn gồm `#01 (SNS/PRC)`, `#02 (MDL/SNS)`, `#05 (MDL/SNS)`, `#16 (SNS/PRC)`, `#25 (PRC/MDL tại f=21)`, `#40 (SNS/MDL tại f=23)`. **Giới hạn suy luận:** mẫu 40 ưu tiên episode cấu trúc (`24/40`) và chỉ lấy trên `v2` (`40/1.009`), nên không quy trực tiếp tỉ lệ `MDL/LBL/SNS/PRC` sang phần giảm recall `v1 → v2` nếu không đối chiếu cùng hộp/frame hai bản.

**Ứng viên `LBL` tổng hợp đầy đủ 10/40 (đối chiếu `ket-qua/fixes.csv` hiện hành của Toàn):**
- `#03 (01-id-P20116-20)` *(Hùng, Thắng đồng ý)*: xe bị tách thành `L1225` (f18–19) và `L1233` (f20–21) → đã có trong `fixes.csv` dòng 1 (`merge,sequence_01,1225,1233`).
- `#04 (01-id-P20271-54)` *(Hùng, Thắng đồng ý)*: nhãn trùng `L1385` (`cls=1`) và `L1404` (`cls=2`) chồng khít f48–55 (BEV IoU `0.92–0.96`) → đã có trong `fixes.csv` dòng 2 (`delete_label,sequence_01,1385,48,55`).
- `#14 (01-id-L1324-38)` & `#22 (01-id-L1329-38)`: cặp tráo ID nhãn `L1324↔L1329` tại `f=38` (đã đưa vào `fixes.csv` dòng 4–7).
- `#23 (05-id-L1427-33)`: tráo ID nhãn `L1427↔L1423` tại `f=33` (đã đưa vào `fixes.csv` dòng 8–11).
- `#24 (01-cls-L1434-58)`: nhãn trùng lặp `L1434` (`cls=1`) đè lên `L1404` (`cls=2`) tại `f=56–59`, BEV IoU `0.908–0.935` (đã đưa vào `fixes.csv` dòng 3).
- `#13 (01-cls-L1116-0)` *(mã tạm LBL từ Khoa, Hùng đồng ý `65ec711`)*: giữ ngoài `fixes.csv` khi chưa có bảng class chính thức/camera.
- `#26 (01-fp-P20206-33)` *(Toàn)*, `#33 (04-fp-P20155-21)` & `#34 (05-fp-P20034-7)` *(Thắng, Toàn đồng ý `3c32024`)*: 3 ca thiếu nhãn vật thể thật — không có thao tác `add_label` trong `fixes.csv`, chuyển thành khuyến nghị trong báo cáo nhóm.

**Vướng mắc hiện tại:** toàn bộ phần việc chuyên môn của Trưởng phân loại (`sample40.json`, `triage.json` 40/40, bàn giao thống kê & 10/40 `LBL` cho Khoa/Thắng/Toàn, ghi chú trình bày Slide 4) đã hoàn tất và đẩy lên `main`. Chỉ còn 4 thao tác cá nhân của người dùng: (1) gửi `ket-qua/triage.json` + `ket-qua/sample40.json` qua kênh coach mốc phút 90, (2) tự điền `Điều bản thân đã học` & 3 câu `Exit ticket` trong `report/team/2A202603137_LeDucLuong.md` trước phút 135, (3) gửi exit ticket phút 175–180 và (4) nộp URL repo lên LMS.

**Quy tắc lưu và bàn giao:** mỗi người dùng trình duyệt/profile riêng với cùng mã 168; xuất phần triage của mình thường xuyên vì dữ liệu nhập được lưu localStorage. Giữ bản xuất tạm trong local/ để tránh ghi đè bản nhóm. Chỉ Lượng hợp nhất triage cuối, Toàn giữ fixes cuối, Thắng giữ báo cáo cuối. Không tải student_pack, ảnh, nhãn hoặc dữ liệu chi tiết lên dịch vụ bên ngoài.
