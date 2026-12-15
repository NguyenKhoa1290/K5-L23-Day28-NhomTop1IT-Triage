# Công việc cá nhân — Bùi Văn Thắng

- **Họ và tên:** Bùi Văn Thắng · **MSSV:** 2A202603150.
- **Vai trò:** Trưởng báo cáo · **Nhóm:** Top1IT · **Mã nhóm:** **168**.
- **Cập nhật kế hoạch:** 15/12/2026 (GMT+7). Mốc phút tính từ giờ bắt đầu lab do nhóm xác nhận.
- **Đầu vào:** student_pack/ · **Công cụ:** error_triage.html và python -m evalkit.
- **Sản phẩm phụ trách:** report/team/group_report.md; ket-qua/decision.md; ket-qua/present.pdf.
- [Phân công nhóm](../TEAM.md) · [Tiến độ nhóm](README.md) · [Báo cáo cá nhân](../report/team/2A202603150_BuiVanThang.md) · [Kiểm tra đầu vào](student_pack_review.md).

## Bắt đầu từ đâu

**Chuẩn bị bố cục một trang và 5 slide; nhận số liệu có nguồn từ Hùng, Lượng và Toàn để tổng hợp.**

student_pack đã qua kiểm thiết lập và tái lập số liệu. Không tiếp tục tự gán Data-VF hoặc làm job CVAT 68 cho bài này. Dùng quy ước tạm đã được nhóm trưởng cho phép: **1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist**; xem [tham chiếu class](../docs/class_reference.md). Khi ghi tên phải nêu là tạm quy ước; giữ mã số nguồn. Sửa class vẫn cần bằng chứng riêng.

Mỗi thành viên vẫn có **8 episode phân loại** và **ít nhất 5 episode phản biện**. Số thứ tự là vị trí trong cùng mẫu 40, không phải ID hoặc số frame. Việc kiểm môi trường trước đây không xác nhận mỗi thành viên đã hoàn thành phần chuyên môn.

## 1. Checklist theo vai trò

- [ ] Đọc nguồn yêu cầu và xác nhận phần việc tại TEAM.md; dùng student_pack/ và mã nhóm 168.
- [ ] Trước T6: chuẩn bị bố cục báo cáo một trang và 5 slide; nhận metrics/slices từ Hùng, thống kê nguyên nhân từ Lượng, căn cứ sửa từ Toàn; dùng student_pack_review.md làm minh chứng kiểm ban đầu, không gán thành tích cho người chưa làm.
- [ ] T6 · phút 110–135: hoàn thiện report/team/group_report.md, đủ tên/MSSV, 2 câu kết luận, recall/precision/IDSW/Frag, phân bố nguyên nhân, căn cứ sửa và 3 phát hiện kèm số, khuyến nghị, ưu tiên.
- [ ] T6: đưa recall có trọng số và lý do chọn trọng số từ Hùng vào báo cáo; so với recall thường, báo IDSW riêng. Nêu giới hạn mẫu v2, không quy trực tiếp tỉ lệ nguyên nhân thành phần giảm recall.
- [ ] T6 · trước phút 135: hoàn thiện ket-qua/decision.md từ mẫu; thống nhất Release/Hold/Rework với bằng chứng, điều kiện, người phụ trách và phép đo tiếp theo.
- [ ] T6 · phút 135: xuất ket-qua/present.pdf gồm 5 slide, mở kiểm PDF và thống nhất số liệu với hồ sơ; bàn giao báo cáo, quyết định và PDF cho Khoa.
- [ ] Phút 135–175: phân phần nói/hỗ trợ; tổ chức trình bày 6 phút và chất vấn 2 phút theo lịch lớp, dùng số đã kiểm chứng.

## 2. Phân loại 8 episode — phút 45–90

- [ ] Nhận episode thứ tự **33–40** từ cùng bản ket-qua/sample40.json đã chốt theo mã 168, điền ID thật vào bảng.
- [ ] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode.
- [ ] Trường hợp chưa chắc chắn: ghi mã tạm, giả thuyết còn lại và phép đo phân biệt; trao đổi với Lượng.
- [ ] Xuất phần triage, bàn giao cho Lượng trước phút 90; nhận phản biện và xác nhận phần đã thống nhất.

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 33 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 34 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 35 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 36 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 37 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 38 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 39 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 40 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |

## 3. Phản biện chéo tối thiểu 5 episode

- [ ] Kiểm độc lập episode thứ tự **01–05** do **Phạm Văn Hùng** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác.
- [ ] Ghi đồng ý / cần sửa / chưa đủ chứng cứ; trao đổi và chốt xử lý cùng chủ sở hữu và Lượng trước phút 90.

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 01 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 02 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 03 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 04 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 05 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |

## 4. Bàn giao và hoàn tất

- [ ] Kiểm sản phẩm phụ trách đúng đường dẫn, có nguồn số liệu và ghi phần còn thiếu; bàn giao cho người nhận.
- [ ] Điền file báo cáo cá nhân trước phút 135; phân biệt việc tự làm và việc hỗ trợ.
- [ ] Chuẩn bị phần trình bày / câu trả lời chất vấn có căn cứ theo phân công nhóm.
- [ ] Phút 175–180: tự trả lời và gửi 3 câu exit ticket theo kênh coach thông báo.
- [ ] Nộp URL repo lên LMS bằng tài khoản cá nhân theo hạn coach xác nhận.

## 5. Tổng hợp tiến độ và vướng mắc

**Tiến độ checklist:** 0/18 mục = 0.0%. Đây là trạng thái có minh chứng trong phiên làm việc; thành viên cập nhật sau khi thực hiện. Bảng episode là chi tiết, không cộng lặp vào số mục checklist.

**Phân loại:** [n]/8 · **Phản biện:** [n]/5 · **Bàn giao gần nhất:** [người nhận / file / thời điểm].

**Vướng mắc hiện tại:** mẫu 40 chưa được chốt trong ket-qua/; Lượng cần tạo/đối chiếu trước khi điền ID thật. Ghi thêm vấn đề của phần việc mình tại đây: [điền].

**Quy tắc lưu và bàn giao:** mỗi người dùng trình duyệt/profile riêng với cùng mã 168; xuất phần triage của mình thường xuyên vì dữ liệu nhập được lưu localStorage. Giữ bản xuất tạm trong local/ để tránh ghi đè bản nhóm. Chỉ Lượng hợp nhất triage cuối, Toàn giữ fixes cuối, Thắng giữ báo cáo cuối. Không tải student_pack, ảnh, nhãn hoặc dữ liệu chi tiết lên dịch vụ bên ngoài.
