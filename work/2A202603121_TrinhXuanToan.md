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
- [ ] Trước T5: chuẩn bị bảng sửa theo templates/fixes.csv; nhận ứng viên LBL từ Lượng, kiểm LiDAR và tính nhất quán nhãn theo frame. Sửa nhãn có sẵn trong student_pack, không gán lại toàn bộ VF.
- [ ] T5 · phút 90–110: nhập thao tác có căn cứ trong tab 4 của error_triage.html; tổng tối đa 30 thao tác cho cả nhóm, mỗi thao tác có lý do và số đo LiDAR. Không sửa cho khớp dự đoán.
- [ ] T5 · trước phút 110: kiểm bảng từ trên xuống, sửa mọi dòng báo lỗi; sau tách/gộp track, kiểm ID và ảnh hưởng tới các dòng sau. Không suy đoán ý nghĩa class số khi chưa có hướng dẫn.
- [ ] T5 · phút 110: xuất ket-qua/fixes.csv hợp lệ, bàn giao bản cuối cho Khoa thực hiện mốc fixes-d28; gửi số thứ tự thao tác, căn cứ và tổng số thao tác cho Thắng.
- [ ] T6: chỉ ghi mức chất lượng nhãn khôi phục khi coach trả kết quả; chưa có thì ghi chưa có. Giữ phần đề xuất chưa đủ bằng chứng ra khỏi bản sửa đã chốt.

## 2. Phân loại 8 episode — phút 45–90

- [x] Nhận episode thứ tự **25–32** từ cùng bản `ket-qua/sample40.json` đã chốt theo mã 168 (đã đối chiếu khớp 100% với bản Lượng vừa đẩy trên `main`).
- [x] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode (lưu tạm tại `local/toan_triage_25_32.json`).
- [ ] Trường hợp chưa chắc chắn: ghi mã tạm, giả thuyết còn lại và phép đo phân biệt; trao đổi với Lượng.
- [ ] Xuất phần triage, bàn giao cho Lượng trước phút 90; nhận phản biện và xác nhận phần đã thống nhất.

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 25 | 03-miss-L1250-21 | [x] | [x] | [ ] | PRC — ego gap f=21 (`co_eps=91`), f=21 còn 92 điểm v1 IoU=0.80, f=22–24 về 0 điểm (`local/toan_triage_25_32.json`) |
| 26 | 01-fp-P20206-33 | [x] | [x] | [ ] | LBL — 6 frame có 100–1946 điểm (f=34–36, 15–30m), score 0.635–0.990, v1 IoU=1.00, thiếu nhãn (`local/toan_triage_25_32.json`) |
| 27 | 03-miss-L1266-22 | [x] | [x] | [ ] | PRC — ngay sau ego gap f=21 (`co_eps=93`), f=21 IoU=0.78, f=22 tụt 0.14 (93 điểm), f=23–25 về 0 điểm (`local/toan_triage_25_32.json`) |
| 28 | 03-fp-P20124-22 | [x] | [x] | [ ] | PRC — ngay sau ego gap f=21 (`co_eps=93`), f=21 khớp 0.84, f=22–25 mất khớp dù 57–792 điểm và v1 IoU=1.00 (`local/toan_triage_25_32.json`) |
| 29 | 02-miss-L1189-9 | [x] | [x] | [ ] | MDL — không gần gap, 28–111 điểm (16.8–34.9m), v1 khớp 5/5 frame (IoU 0.40–0.86), v2 miss (`local/toan_triage_25_32.json`) |
| 30 | 05-miss-L1179-6 | [x] | [x] | [ ] | MDL — bật/tắt trên track, f=11–12 có 39–50 điểm (26.7–29.9m), v1 khớp IoU 0.67–0.88, v2 miss (`local/toan_triage_25_32.json`) |
| 31 | 04-miss-L1133-1 | [x] | [x] | [ ] | MDL — trước gap f=4 (`co_eps=13`), 55–121 điểm (14.7–26.0m), v1 khớp 3/3 frame IoU 0.74–0.89, v2 miss (`local/toan_triage_25_32.json`) |
| 32 | 01-fp-P20339-52 | [x] | [x] | [ ] | MDL — đứng yên tại (18.06, -9.99), 0 điểm LiDAR cả 4 frame (20.64m), score 0.339–0.500, v1 không dự đoán (`local/toan_triage_25_32.json`) |

## 3. Phản biện chéo tối thiểu 5 episode

- [x] Kiểm độc lập episode thứ tự **33–37** do **Bùi Văn Thắng** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác (đã kiểm trên `student_pack` bằng `evalkit`; chờ bản triage của Thắng để đối chiếu và chốt trước phút 90).
- [ ] Ghi đồng ý / cần sửa / chưa đủ chứng cứ; trao đổi và chốt xử lý cùng chủ sở hữu và Lượng trước phút 90.

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 33 | 04-fp-P20155-21 | Đề xuất LBL hoặc PRC (chờ đối chiếu Thắng) | f=21–23 có 78–207 điểm (23.0–28.7m), score 0.91–0.99, v1 IoU=1.00, f=26 khớp nhãn 0.72; nhưng co_eps=77 (đỉnh lỗi f=21–24 của seq_04, không có ego gap). Cần kiểm heatmap f=21–24. | [ ] |
| 34 | 05-fp-P20034-7 | Đề xuất LBL | f=3–6 và f=12–19 khớp nhãn IoU 0.76–0.94; riêng đoạn giữa f=7,8,9,11 mất nhãn dù cách 4.85–10.25m, có 1.643–5.043 điểm LiDAR, score 0.916–0.929 và v1 IoU=1.00. | [ ] |
| 35 | 01-miss-L1239-24 | Đề xuất MDL | f=21–23 và 27–28 khớp; riêng f=24–26 cách 7.64–24.00m có 40–603 điểm LiDAR, v1 khớp 3/3 frame IoU 0.79–0.89 nhưng v2 bỏ sót (0.00). | [ ] |
| 36 | 03-fp-P20268-56 | Đề xuất MDL | Đứng yên tại (13.89, -15.57) ở 20.87m với 0–1 điểm LiDAR, score 0.368–0.518, v1 không dự đoán (bestV1_IoU=0.00). | [ ] |
| 37 | 02-miss-L1188-9 | Đề xuất MDL | f=9–11 có 32–68 điểm LiDAR (23.32–34.81m), v1 khớp 3/3 frame IoU 0.70–0.83 và f=12 cùng khớp 0.85, nhưng v2 bỏ sót f=9–11. | [ ] |

## 4. Bàn giao và hoàn tất

- [ ] Kiểm sản phẩm phụ trách đúng đường dẫn, có nguồn số liệu và ghi phần còn thiếu; bàn giao cho người nhận.
- [ ] Điền file báo cáo cá nhân trước phút 135; phân biệt việc tự làm và việc hỗ trợ.
- [ ] Chuẩn bị phần trình bày / câu trả lời chất vấn có căn cứ theo phân công nhóm.
- [ ] Phút 175–180: tự trả lời và gửi 3 câu exit ticket theo kênh coach thông báo.
- [ ] Nộp URL repo lên LMS bằng tài khoản cá nhân theo hạn coach xác nhận.

## 5. Tổng hợp tiến độ và vướng mắc

**Tiến độ checklist:** 4/17 mục = 23.5%. Đã giải nén `student_pack.zip` kiểm `Sẵn sàng.`, đối chiếu khớp `ket-qua/sample40.json` (mã `168`), hoàn thành phân loại 8/8 episode (lưu tạm ở `local/toan_triage_25_32.json`) và kiểm độc lập 5/5 episode phản biện chéo bằng `evalkit`.

**Phân loại:** 8/8 (bản nháp tại `local/toan_triage_25_32.json`) · **Phản biện:** 5/5 (đã kiểm số liệu, chờ trao đổi Thắng & Lượng) · **Bàn giao gần nhất:** [chưa bàn giao].

**Vướng mắc hiện tại:** Lượng đã chốt `ket-qua/sample40.json`, nhưng chưa có `ket-qua/triage.json` và danh sách ứng viên `LBL` để chốt `ket-qua/fixes.csv` (T5). Ghi thêm vấn đề của phần việc mình tại đây: [chưa có].

**Quy tắc lưu và bàn giao:** mỗi người dùng trình duyệt/profile riêng với cùng mã 168; xuất phần triage của mình thường xuyên vì dữ liệu nhập được lưu localStorage. Giữ bản xuất tạm trong local/ để tránh ghi đè bản nhóm. Chỉ Lượng hợp nhất triage cuối, Toàn giữ fixes cuối, Thắng giữ báo cáo cuối. Không tải student_pack, ảnh, nhãn hoặc dữ liệu chi tiết lên dịch vụ bên ngoài.
