# Công việc cá nhân — Phạm Văn Hùng

- **Họ và tên:** Phạm Văn Hùng · **MSSV:** 2A202603161.
- **Vai trò:** Trưởng đánh giá · **Nhóm:** Top1IT · **Mã nhóm:** **168**.
- **Cập nhật kế hoạch:** 15/12/2026 (GMT+7). Mốc phút tính từ giờ bắt đầu lab do nhóm xác nhận.
- **Đầu vào:** student_pack/ · **Công cụ:** error_triage.html và python -m evalkit.
- **Sản phẩm phụ trách:** ket-qua/metrics_repro.md; ket-qua/slices.md; bảng recall có trọng số cho báo cáo nhóm.
- [Phân công nhóm](../TEAM.md) · [Tiến độ nhóm](README.md) · [Báo cáo cá nhân](../report/team/2A202603161_PhamVanHung.md) · [Kiểm tra đầu vào](student_pack_review.md).

## Bắt đầu từ đâu

**Nhận số kiểm tra ban đầu trong student_pack_review.md, kiểm nguồn rồi hoàn thiện metrics_repro.md và slices.md.**

student_pack đã qua kiểm thiết lập và tái lập số liệu. Không tiếp tục tự gán Data-VF hoặc làm job CVAT 68 cho bài này. Dùng quy ước tạm đã được nhóm trưởng cho phép: **1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist**; xem [tham chiếu class](../docs/class_reference.md). Khi ghi tên phải nêu là tạm quy ước; giữ mã số nguồn. Sửa class vẫn cần bằng chứng riêng.

Mỗi thành viên vẫn có **8 episode phân loại** và **ít nhất 5 episode phản biện**. Số thứ tự là vị trí trong cùng mẫu 40, không phải ID hoặc số frame. Việc kiểm môi trường trước đây không xác nhận mỗi thành viên đã hoàn thành phần chuyên môn.

## 1. Checklist theo vai trò

- [ ] Đọc nguồn yêu cầu và xác nhận phần việc tại TEAM.md; dùng student_pack/ và mã nhóm 168.
- [x] T2 · trước phút 30: kiểm lại số đã tái lập trong student_pack_review.md, chạy hai lệnh metrics khi cần xác minh; ghi nguyên lệnh, IoU, cách khớp, cách gộp và cách đếm IDSW.
- [x] T2 · trước phút 30: hoàn thiện ket-qua/metrics_repro.md từ templates/metrics_repro.md; đủ v1/v2, 5 sequence và gộp, tỉ lệ có tử số/mẫu số, số đếm IDSW/Frag và đối chiếu công bố. Bàn giao cho Khoa và Thắng.
- [x] T3 · trước phút 45: hoàn thiện ket-qua/slices.md từ mẫu; ít nhất 4 lát, cùng điều kiện lọc nhãn v1/v2; mỗi recall có a/b; ghi ít mẫu khi mẫu số dưới 30.
- [x] T3 · trước phút 45: phân tích vị trí đầu/giữa/cuối sequence và khoảng đứt; chỉ ra lát làm thay đổi kết luận và lát thấp ở cả hai bản. Chuyển phát hiện cho Lượng và Thắng.
- [x] T6 · trước phút 135: tính recall có trọng số class dương; dùng cùng trọng số cho v1/v2, ghi lý do và tử số/mẫu số; bàn giao bảng so với recall thường cho Thắng, báo IDSW riêng.

## 2. Phân loại 8 episode — phút 45–90

- [x] Nhận episode thứ tự **01–08** từ cùng bản ket-qua/sample40.json đã chốt theo mã 168, điền ID thật vào bảng.
- [x] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode.
- [x] Trường hợp chưa chắc chắn: ghi mã tạm, giả thuyết còn lại và phép đo phân biệt; trao đổi với Lượng.
- [x] Xuất phần triage, bàn giao cho Lượng trước phút 90; nhận phản biện và xác nhận phần đã thống nhất.

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 01 | 03-id-L1329-51 | [x] | [x] | [x] Thắng đồng ý (ec8b58c) | SNS; xuất từ error_triage.html, gửi Lượng 15/12/2026; sửa evidence f38–50 theo góp ý Thắng |
| 02 | 04-id-P20164-23 | [x] | [x] | [x] Thắng đồng ý (ec8b58c) | MDL; xuất từ error_triage.html, gửi Lượng 15/12/2026 |
| 03 | 01-id-P20116-20 | [x] | [x] | [x] Thắng đồng ý (ec8b58c) | LBL; xuất từ error_triage.html, gửi Lượng 15/12/2026 |
| 04 | 01-id-P20271-54 | [x] | [x] | [x] Thắng đồng ý (ec8b58c) | LBL; xuất từ error_triage.html, gửi Lượng 15/12/2026 |
| 05 | 05-yaw-L1184-6 | [x] | [x] | [x] Thắng đồng ý (ec8b58c) | MDL; xuất từ error_triage.html, gửi Lượng 15/12/2026 |
| 06 | 02-id-L1221-24 | [x] | [x] | không thuộc phần phản biện bắt buộc | MDL; xuất từ error_triage.html, gửi Lượng 15/12/2026 |
| 07 | 03-id-P20066-18 | [x] | [x] | không thuộc phần phản biện bắt buộc | MDL; xuất từ error_triage.html, gửi Lượng 15/12/2026 |
| 08 | 03-id-L1140-15 | [x] | [x] | không thuộc phần phản biện bắt buộc | MDL; xuất từ error_triage.html, gửi Lượng 15/12/2026 |

## 3. Phản biện chéo tối thiểu 5 episode

- [x] Kiểm độc lập episode thứ tự **09–13** do **Nguyễn Đăng Khoa** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác.
- [x] Ghi đồng ý / cần sửa / chưa đủ chứng cứ; trao đổi và chốt xử lý cùng chủ sở hữu và Lượng trước phút 90. Khoa chấp nhận 5/5 (commit 65ec711); vị trí 13 giữ LBL tạm, chưa sửa class.

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 09 | 04-id-P20227-39 | đồng ý MDL | Đo độc lập: P20227 theo nhãn 1361 (class 2, 6,7×2,4 m, chạy khoảng 22 m/frame) ở f36–38 với IoU 0,89–0,92, rồi ở f39 nhảy khoảng 22 m sang nhãn 1358 (class 1, 4,1×2,1 m, đứng gần 37 m), IoU 0,87; class và kích thước dự đoán đổi theo. Hai nhãn giữ vị trí ổn định, v1 không có episode id ở frame này. | [x] Khoa chấp nhận, commit 65ec711 |
| 10 | 02-yaw-L1142-6 | đồng ý MDL | Đo độc lập ở f6: yaw nhãn 186°; v1 dự đoán −171° (lệch khoảng 3°), v2 dự đoán 9° (lệch khoảng 177°); IoU 0,80, 37 điểm, 30,9 m. Yaw nhãn f4–7 ổn định (nhảy tối đa 8,7°). Cùng kiểu với 05-yaw-L1184-6 (class 4, v2 lật hướng). | [x] Khoa chấp nhận, commit 65ec711 |
| 11 | 03-id-L1334-48 | đồng ý SNS | Bổ sung: L1334 ở góc khoảng −96°, nằm trong cung mất điểm của seq03 f43–50 (10–16/17–21 hộp nhãn mỗi frame có 0 điểm, góc từ −176° đến −66°); 0 điểm ở f45–50, hồi 25 điểm ở f51; v1 cũng đổi ID ở f48. Cùng cơ chế với 03-id-L1329-51. | [x] Khoa chấp nhận, commit 65ec711 |
| 12 | 04-id-L1183-25 | đồng ý SNS | Bổ sung: L1183 (xe chạy 9,97 m/s) ở góc khoảng 99°, nằm trong cung mất điểm của seq04 f10–24 (8–28 hộp nhãn mỗi frame có 0 điểm, góc khoảng 11°–113°); 0 điểm ở f22–24, hồi 153 điểm ở f25; v1 cũng đổi ID ở f21 và f25. | [x] Khoa chấp nhận, commit 65ec711 |
| 13 | 01-cls-L1116-0 | đồng ý LBL (mã tạm) | Bổ sung tính nhất quán nhãn, không dựa vào dự đoán: L1116 có kích thước trung vị 4,19×1,80×1,46 m; trong toàn bộ dữ liệu, 17/222 hộp class 2 có l ≤ 4,8 m và h ≤ 1,6 m (tính cả các frame của chính L1116), so với 3.342/4.597 hộp class 1. Chiều cao class 2 ở phân vị 10 là 1,83 m. Ứng viên set_class 2→1 cho Toàn, vẫn chờ nguồn class chính thức. | [x] Khoa chấp nhận, commit 65ec711 |

## 4. Bàn giao và hoàn tất

- [ ] Kiểm sản phẩm phụ trách đúng đường dẫn, có nguồn số liệu và ghi phần còn thiếu; bàn giao cho người nhận.
- [x] Điền file báo cáo cá nhân trước phút 135; phân biệt việc tự làm và việc hỗ trợ.
- [ ] Chuẩn bị phần trình bày / câu trả lời chất vấn có căn cứ theo phân công nhóm.
- [ ] Phút 175–180: tự trả lời và gửi 3 câu exit ticket theo kênh coach thông báo.
- [ ] Nộp URL repo lên LMS bằng tài khoản cá nhân theo hạn coach xác nhận.

## 5. Tổng hợp tiến độ và vướng mắc

**Tiến độ checklist:** 12/17 mục = 70,6%. Báo cáo cá nhân đã điền đủ (có hỗ trợ AI theo cho phép của giảng viên). T2/T3 đã push và được Khoa kiểm đạt; phân loại 8/8 đã gửi Lượng (Thắng đồng ý 5/5 mã ở 01–05); phản biện 09–13 được Khoa chấp nhận (65ec711). Recall có trọng số: Khoa chốt lý do (work/2A202603168_decision_handoff.md), Thắng đưa vào báo cáo nhóm. Đã đo lệch frame theo decision.md: chỉ sequence_03 f23–30, như nhau ở v1/v2. Đây là trạng thái có minh chứng trong phiên làm việc; thành viên cập nhật sau khi thực hiện. Bảng episode là chi tiết, không cộng lặp vào số mục checklist.

**Phân loại:** 8/8 đã gửi Lượng (2 LBL, 5 MDL, 1 SNS) · **Phản biện:** 5/5 đã chốt · **Bàn giao gần nhất:** Lượng / triage 01–08 hợp nhất vào ket-qua/triage.json (959a436) / 15/12/2026; bằng chứng sửa cho episode #01 cần gửi Lượng để thay.

**Vướng mắc hiện tại:** ket-qua/triage.json (959a436) còn bằng chứng cũ của episode #01; cần gửi Lượng câu thay. Tên class 4/5 chờ nguồn chính thức.

**Quy tắc lưu và bàn giao:** mỗi người dùng trình duyệt/profile riêng với cùng mã 168; xuất phần triage của mình thường xuyên vì dữ liệu nhập được lưu localStorage. Giữ bản xuất tạm trong local/ để tránh ghi đè bản nhóm. Chỉ Lượng hợp nhất triage cuối, Toàn giữ fixes cuối, Thắng giữ báo cáo cuối. Không tải student_pack, ảnh, nhãn hoặc dữ liệu chi tiết lên dịch vụ bên ngoài.

**Kiểm điều phối của Khoa:** đã sửa ánh xạ ID của các dòng phản biện 09–13 theo đúng sample40.json (bản trước lệch 1 vị trí). Chỉ sửa ID, giữ nguyên trạng thái chưa kiểm và các nội dung của Hùng. Dùng mẫu gốc làm chuẩn khi phản biện.
