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

- [ ] Đọc nguồn yêu cầu và xác nhận phần việc tại TEAM.md; dùng student_pack/ và mã nhóm 168.
- [ ] Trước T4: kiểm ket-qua/sample40.json đã tồn tại hay chưa. Nếu chưa có, chạy python -m evalkit --sample 168; nếu đã có bản chốt, giữ nguyên và xác nhận mã 168, version v2, IoU 0.3.
- [ ] Trước T4: mở error_triage.html, nhập 168, đối chiếu danh sách mẫu với JSON; chốt thứ tự 1–40 và bàn giao ID thật theo TEAM.md. Không lấy mẫu riêng theo MSSV hoặc chia theo sequence CVAT.
- [ ] T4 · phút 45–90: thống nhất MDL/LBL/SNS/PRC và bằng chứng có số; chưa đủ chứng cứ thì ghi mã tạm, giả thuyết còn lại và phép đo phân biệt.
- [ ] T4 · trước phút 90: nhận bản xuất từng người, nhập/hợp nhất và rà cảnh báo trùng/thiếu; xử lý bất đồng cùng chủ sở hữu và người phản biện, giữ bằng chứng thống nhất.
- [ ] T4 · phút 90: xuất ket-qua/triage.json và ket-qua/sample40.json; kiểm đủ 40 episode duy nhất đúng mẫu, evidence có số 40/40; bàn giao cho Khoa và gửi kênh coach theo thông báo.
- [ ] T5–T6: bàn giao ứng viên LBL và căn cứ cho Toàn; gửi số MDL/LBL/SNS/PRC, mẫu số, trường hợp mã tạm và giới hạn suy luận cho Thắng.

## 2. Phân loại 8 episode — phút 45–90

- [ ] Nhận episode thứ tự **17–24** từ cùng bản ket-qua/sample40.json đã chốt theo mã 168, điền ID thật vào bảng.
- [ ] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode.
- [ ] Trường hợp chưa chắc chắn: ghi mã tạm, giả thuyết còn lại và phép đo phân biệt; ghi rõ giả thuyết và trao đổi với người phản biện hoặc Khoa.
- [ ] Xuất phần triage, đưa vào bản hợp nhất nhóm trước phút 90; nhận phản biện và xác nhận phần đã thống nhất.

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 17 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 18 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 19 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 20 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 21 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 22 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 23 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 24 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |

## 3. Phản biện chéo tối thiểu 5 episode

- [ ] Kiểm độc lập episode thứ tự **25–29** do **Trịnh Xuân Toàn** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác.
- [ ] Ghi đồng ý / cần sửa / chưa đủ chứng cứ; trao đổi và chốt xử lý cùng chủ sở hữu và Lượng trước phút 90.

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 25 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 26 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 27 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 28 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 29 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |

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
