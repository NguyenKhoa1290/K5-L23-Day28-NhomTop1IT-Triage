# Công việc cá nhân — Trịnh Xuân Toàn

- **Họ và tên:** Trịnh Xuân Toàn · **MSSV:** 2A202603121.
- **Vai trò:** Trưởng sửa nhãn · **Nhóm:** Top1IT · **Mã nhóm:** **168**.
- **Cập nhật kế hoạch:** 15/12/2026 (GMT+7). Mốc phút tính từ giờ bắt đầu lab do nhóm xác nhận.
- **Đầu vào:** student_pack/ · **Công cụ:** error_triage.html và python -m evalkit.
- **Sản phẩm phụ trách:** ket-qua/fixes.csv; căn cứ sửa và tổng số thao tác cho báo cáo.
- [Phân công nhóm](../TEAM.md) · [Tiến độ nhóm](README.md) · [Báo cáo cá nhân](../report/team/2A202603121_TrinhXuanToan.md) · [Kiểm tra đầu vào](student_pack_review.md).

## Bắt đầu từ đâu

**Chuẩn bị bảng fixes từ mẫu; sau khi nhận ứng viên LBL của Lượng, kiểm lại bằng chứng trên student_pack trước khi sửa.**

student_pack đã qua kiểm thiết lập và tái lập số liệu. Không tiếp tục tự gán Data-VF hoặc làm job CVAT 68 cho bài này. Dùng quy ước tạm đã được nhóm trưởng cho phép: **1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist**; xem [tham chiếu class](../docs/class_reference.md). Khi ghi tên phải nêu là tạm quy ước; giữ mã số nguồn. Sửa class vẫn cần bằng chứng riêng.

Mỗi thành viên vẫn có **8 episode phân loại** và **ít nhất 5 episode phản biện**. Số thứ tự là vị trí trong cùng mẫu 40, không phải ID hoặc số frame. Việc kiểm môi trường trước đây không xác nhận mỗi thành viên đã hoàn thành phần chuyên môn.

## 1. Checklist theo vai trò

- [x] Đọc nguồn yêu cầu và xác nhận phần việc tại TEAM.md; dùng student_pack/ và mã nhóm 168. (`check_setup.py` trả `Sẵn sàng.` trên máy local sau khi giải nén `student_pack.zip`).
- [x] Trước T5: chuẩn bị bảng sửa theo templates/fixes.csv; nhận ứng viên LBL từ Lượng (và Hùng, Khoa), kiểm LiDAR và tính nhất quán nhãn theo frame. Sửa nhãn có sẵn trong student_pack, không gán lại toàn bộ VF.
- [x] T5 · phút 90–110: nhập thao tác có căn cứ (`29/30` thao tác sau khi tiếp thu góp ý kiểm độc lập của Khoa bỏ `seq05 L1488`, mỗi thao tác có lý do và số đo LiDAR/tự nhất quán tại `work/2A202603121_fixes_rationale.md`). Không sửa cho khớp dự đoán.
- [x] T5 · trước phút 110: kiểm bảng từ trên xuống theo đúng hàm `checkFixRows` của `error_triage.html` (`29/29` hợp lệ, `0` lỗi); sau tách/gộp track đã kiểm chính xác ID mới `SPLIT_ID_BASE = 30000 + dòng` (`30004, 30005, 30008, 30009`). Không suy đoán ý nghĩa class số khi chưa có hướng dẫn (loại `#13` và `seq05 L1488` khỏi `fixes.csv`).
- [x] T5 · phút 110: xuất `ket-qua/fixes.csv` hợp lệ (`29` thao tác), bàn giao bản chốt cho Khoa kiểm lại hash/định dạng (người dùng tự thực hiện tag `fixes-d28`); bàn giao căn cứ và tổng số thao tác tại `work/2A202603121_fixes_rationale.md` cho Thắng.
- [x] T6: chỉ ghi mức chất lượng nhãn khôi phục khi coach trả kết quả; chưa có thì ghi chưa có. Giữ phần đề xuất chưa đủ bằng chứng ra khỏi bản sửa đã chốt (`#13`, `#26`, `#33`, `#34` giữ ngoài `ket-qua/fixes.csv`, ghi rõ `[chưa có]` cho điểm coach tại `work/2A202603121_fixes_rationale.md` và báo cáo cá nhân).

## 2. Phân loại 8 episode — phút 45–90

- [x] Nhận episode thứ tự **25–32** từ cùng bản `ket-qua/sample40.json` đã chốt theo mã 168 (đã đối chiếu khớp 100% với bản Lượng vừa đẩy trên `main`).
- [x] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode (lưu tạm tại `local/toan_triage_25_32.json`).
- [x] Trường hợp chưa chắc chắn: ghi mã tạm, giả thuyết còn lại và phép đo phân biệt; trao đổi với Lượng (đã ghi chú yếu tố chồng lấn MDL tại f=21 của `#25` và yếu tố thưa điểm tại f=6 của `#30`).
- [x] Xuất phần triage, bàn giao cho Lượng trước phút 90; nhận phản biện và xác nhận phần đã thống nhất (đã nhận phản biện chéo `25–29` từ Lượng ở commit `5bc6ebe`, đồng ý 5/5 mã và đã bổ sung đủ số IoU lệch `df=±1` cùng thống kê 6 frame vào bảng và `local/toan_triage_25_32.json`).

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 25 | 03-miss-L1250-21 | [x] | [x] | [x] | PRC (thống nhất với Lượng) — ego gap f=21 (`co_eps=91`), f=22–24 `L1250[f]` khớp `P2=20173[f+1]`/`P1=20174[f+1]` IoU `0.716/0.787/0.430` (lệch +1 frame); ghi chú f=21 (92 điểm, v1 IoU=0.803, v2 miss) có yếu tố chồng lấn MDL (`local/toan_triage_25_32.json`) |
| 26 | 01-fp-P20206-33 | [x] | [x] | [x] | LBL (thống nhất với Lượng) — 6/6 frame f=33–38 ổn định (`score TB 0.831`, `pts_med=60`, `min=8`, `max=1946`), v1 IoU=1.00, thiếu nhãn; đưa vào khuyến nghị báo cáo do `fixes.csv` không có thao tác thêm hộp (`local/toan_triage_25_32.json`) |
| 27 | 03-miss-L1266-22 | [x] | [x] | [x] | PRC (thống nhất với Lượng) — ngay sau ego gap f=21 (`co_eps=93`), f=21 IoU=0.783; 4/4 frame f=22–25 `L1266[f]` khớp `P2=20125[f+1]`/`P1=20128[f+1]` IoU `0.846/0.935/0.906/0.801` (vs `0.136/0.00` ở `df=0`) (`local/toan_triage_25_32.json`) |
| 28 | 03-fp-P20124-22 | [x] | [x] | [x] | PRC (thống nhất với Lượng) — ngay sau ego gap f=21 (`co_eps=93`), f=21 khớp `L1267[21]` IoU=0.838; f=22–25 có `7–792` điểm (`pts_med=110.5`, v1 IoU=1.00) và `P20124[23..25]` khớp `L1267[22..24]` IoU `0.862/0.844/0.550` (`df=-1`) (`local/toan_triage_25_32.json`) |
| 29 | 02-miss-L1189-9 | [x] | [x] | [x] | MDL (thống nhất với Lượng) — class 5 (tạm: Cyclist), không gần gap, `28–111` điểm (`pts_med=57`, `16.8–34.9 m`), v1 khớp 5/5 frame IoU `0.40–0.86`, v2 miss (`local/toan_triage_25_32.json`) |
| 30 | 05-miss-L1179-6 | [x] | [x] | [ ] | MDL — bật/tắt trên track (class 5), f=11–12 có `39–50` điểm (`26.7–29.9 m`), v1 khớp IoU `0.67–0.88`, v2 miss; ghi chú f=6 (`60.2 m`, 7 điểm) có yếu tố thưa điểm (`local/toan_triage_25_32.json`) |
| 31 | 04-miss-L1133-1 | [x] | [x] | [ ] | MDL — trước gap f=4 (`co_eps=13`), `55–121` điểm (`14.7–26.0 m`), v1 khớp 3/3 frame IoU `0.74–0.89`, v2 miss (`local/toan_triage_25_32.json`) |
| 32 | 01-fp-P20339-52 | [x] | [x] | [ ] | MDL — đứng yên tại `(18.06, -9.99)`, `0` điểm LiDAR cả 4 frame (`20.64 m`), `score 0.339–0.500`, v1 không dự đoán (`local/toan_triage_25_32.json`) |

## 3. Phản biện chéo tối thiểu 5 episode

- [x] Kiểm độc lập episode thứ tự **33–37** do **Bùi Văn Thắng** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác (đã kiểm trên `student_pack` bằng `evalkit` và đối chiếu `work/2A202603150_triage.md` commit `ec8b58c`).
- [x] Ghi đồng ý / cần sửa / chưa đủ chứng cứ; trao đổi và chốt xử lý cùng chủ sở hữu và Lượng trước phút 90 (**đồng ý và chốt 5/5 mã** với Thắng tại `work/2A202603121_triage.md`).

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 33 | 04-fp-P20155-21 | Đồng ý LBL (chốt với Thắng) | f=21–23 có `78–207` điểm (`23.0–28.7 m`), score `0.91–0.99`, v1 IoU=1.00, f=26 khớp `L1335` IoU `0.724`; ngoài vùng mất điểm `0..+120°` của `seq04` và không lệch khung `df=±1` → thiếu nhãn f=21–25. | [x] |
| 34 | 05-fp-P20034-7 | Đồng ý LBL (chốt với Thắng) | f=3–6 và f=12–19 khớp nhãn `L1141` IoU `0.756–0.940`; mất nhãn đoạn giữa f=7,8,9,11 dù cách `4.85–10.25 m`, có `1.643–5.043` điểm LiDAR, score `0.916–0.929` và v1 IoU=1.00. | [x] |
| 35 | 01-miss-L1239-24 | Đồng ý MDL (chốt với Thắng) | f=21–23 và 27–28 khớp; riêng f=24–26 cách `7.64–24.00 m` có `40–603` điểm LiDAR, v1 khớp 3/3 frame IoU `0.792–0.888` nhưng v2 bỏ sót (`0.00`). | [x] |
| 36 | 03-fp-P20268-56 | Đồng ý MDL (chốt với Thắng) | Đứng yên tại `(13.89, -15.57)` ở `20.87 m` với `0–1` điểm LiDAR, score `0.368–0.518`, v1 không dự đoán (`bestV1_IoU=0.00`). | [x] |
| 37 | 02-miss-L1188-9 | Đồng ý MDL (chốt với Thắng) | f=9–11 có `32–68` điểm LiDAR (`23.32–34.81 m`), v1 khớp 3/3 frame IoU `0.699–0.825` và f=12 cùng khớp `0.845`, nhưng v2 bỏ sót f=9–11. | [x] |

## 4. Bàn giao và hoàn tất

- [x] Kiểm sản phẩm phụ trách đúng đường dẫn (`ket-qua/fixes.csv`, `work/2A202603121_fixes_rationale.md`, `work/2A202603121_triage.md`), có nguồn số liệu và ghi phần còn thiếu; bàn giao cho Khoa, Lượng, Thắng.
- [x] Điền file báo cáo cá nhân (`report/team/2A202603121_TrinhXuanToan.md`) trước phút 135; phân biệt việc tự làm và việc hỗ trợ.
- [x] Chuẩn bị phần trình bày / câu trả lời chất vấn có căn cứ theo phân công nhóm (ghi chú Slide 4 & 3 câu chất vấn tại `work/2A202603121_fixes_rationale.md`).
- [ ] Phút 175–180: tự trả lời và gửi 3 câu exit ticket theo kênh coach thông báo. *(Đã có bản nháp 3 câu trong báo cáo cá nhân; thành viên tự gửi.)*
- [ ] Nộp URL repo lên LMS bằng tài khoản cá nhân theo hạn coach xác nhận. *(Thành viên tự nộp trên LMS.)*

## 5. Tổng hợp tiến độ và vướng mắc

**Tiến độ checklist:** 15/17 mục = 88.2%. Đã hoàn tất 100% phần việc kỹ thuật và bàn giao trên Git (`work/2A202603121_triage.md`, chốt phản biện `25–29` với Lượng và `33–37` với Thắng, cập nhật `ket-qua/fixes.csv` còn `29/30` dòng hợp lệ theo góp ý kiểm độc lập của Khoa tại `work/2A202603168_fixes_review.md` kèm `work/2A202603121_fixes_rationale.md`, hoàn thiện `report/team/2A202603121_TrinhXuanToan.md` và ghi chú trình bày/chất vấn). Chỉ còn 2 thao tác cá nhân do thành viên tự thực hiện (gửi exit ticket và nộp URL repo lên LMS).

**Phân loại:** 8/8 (đã bàn giao & thống nhất `25–29` với Lượng) · **Phản biện:** 5/5 (đã chốt `33–37` với Thắng) · **Bàn giao gần nhất:** Khoa, Lượng & Thắng / chốt phản biện `33–37` + `ket-qua/fixes.csv` + ghi chú Slide 4 / 15/12/2026 (GMT+7).

**Vướng mắc hiện tại:** Không còn vướng mắc chặn tiến độ cá nhân; tiếp tục theo dõi kiểm hồ sơ T5 của Khoa và bản hợp nhất `ket-qua/triage.json` của Lượng để chỉnh sửa kịp thời nếu có yêu cầu trước mốc tag `fixes-d28` (`12:57:39`).

**Quy tắc lưu và bàn giao:** mỗi người dùng trình duyệt/profile riêng với cùng mã 168; xuất phần triage của mình thường xuyên vì dữ liệu nhập được lưu localStorage. Giữ bản xuất tạm trong local/ để tránh ghi đè bản nhóm. Chỉ Lượng hợp nhất triage cuối, Toàn giữ fixes cuối, Thắng giữ báo cáo cuối. Không tải student_pack, ảnh, nhãn hoặc dữ liệu chi tiết lên dịch vụ bên ngoài.
