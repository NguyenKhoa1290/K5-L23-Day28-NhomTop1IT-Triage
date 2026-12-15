# Công việc cá nhân — Nguyễn Đăng Khoa

- **Họ và tên:** Nguyễn Đăng Khoa · **MSSV:** 2A202603168.
- **Vai trò:** Nhóm trưởng — Điều phối · **Nhóm:** Top1IT · **Mã nhóm:** **168**.
- **Cập nhật kế hoạch:** 15/12/2026 (GMT+7). Mốc phút tính từ giờ bắt đầu lab do nhóm xác nhận.
- **Đầu vào:** student_pack/ · **Công cụ:** error_triage.html và python -m evalkit.
- **Sản phẩm phụ trách:** TEAM.md; kiểm tiến độ/hồ sơ, mốc fixes-d28 và nop-d28.
- [Phân công nhóm](../TEAM.md) · [Tiến độ nhóm](README.md) · [Báo cáo cá nhân](../report/team/2A202603168_NguyenDangKhoa.md) · [Kiểm tra đầu vào](student_pack_review.md).

## Bắt đầu từ đâu

**T1 đã hoàn thành. Tiếp theo phối hợp Lượng chốt mẫu 168, nhận episode 09–16 và phản biện 17–21; theo dõi Hùng bàn giao số liệu/cắt lát.**

student_pack đã qua kiểm thiết lập và tái lập số liệu. Không tiếp tục tự gán Data-VF hoặc làm job CVAT 68 cho bài này. Dùng quy ước tạm đã được nhóm trưởng cho phép: **1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist**; xem [tham chiếu class](../docs/class_reference.md). Khi ghi tên phải nêu là tạm quy ước; giữ mã số nguồn. Sửa class vẫn cần bằng chứng riêng.

Mỗi thành viên vẫn có **8 episode phân loại** và **ít nhất 5 episode phản biện**. Số thứ tự là vị trí trong cùng mẫu 40, không phải ID hoặc số frame. Việc kiểm môi trường trước đây không xác nhận mỗi thành viên đã hoàn thành phần chuyên môn.

## 1. Checklist theo vai trò

- [x] Đọc README.md, TEAM.md, SUBMISSION.md, CHECKPOINTS.md, RUBRIC.md; xác nhận phần việc điều phối theo yêu cầu của Nguyễn Đăng Khoa.
- [x] Đã xác nhận mã 168, kiểm student_pack đạt và chuyển nhóm khỏi quy trình gán VF; minh chứng tại student_pack_review.md. Việc chuẩn bị có hỗ trợ AI.
- [x] T1: nhóm trưởng chốt Top1IT, mã 168, giữ phân công hiện tại và bắt đầu lúc 11:07:39 ngày 15/12/2026 (GMT+7); TEAM.md đã cập nhật, thiết lập đạt.
- [ ] Cả buổi: theo dõi bàn giao của Hùng → Lượng → Toàn → Thắng; ghi vướng mắc và bảo đảm mỗi người dùng cùng bản mẫu 168.
- [ ] T4 · trước phút 90: kiểm Lượng hợp nhất đúng 40 episode, đúng mẫu, bằng chứng có số 40/40; đủ nhật ký ít nhất 5 phản biện/người và các bất đồng đã được xử lý.
- [ ] T5 · trước phút 110: kiểm coach đọc được repo theo quy định lớp; nhận fixes.csv từ Toàn, rà tối đa 30 thao tác, không có lỗi định dạng và có căn cứ sửa.
- [ ] T5 · phút 110: theo SUBMISSION.md, kiểm danh sách stage, commit fixes.csv trên nhánh nộp, tạo/push tag fixes-d28 và kiểm tag trên remote khi thực hiện nộp.
- [ ] T6 · phút 135: kiểm đủ T1–T6, 5 báo cáo cá nhân và PDF; theo SUBMISSION.md commit hồ sơ, tạo/push tag nop-d28, push nhánh nộp và kiểm trên remote khi thực hiện nộp.

## 2. Phân loại 8 episode — phút 45–90

- [ ] Nhận episode thứ tự **09–16** từ cùng bản ket-qua/sample40.json đã chốt theo mã 168, điền ID thật vào bảng.
- [ ] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode.
- [ ] Trường hợp chưa chắc chắn: ghi mã tạm, giả thuyết còn lại và phép đo phân biệt; trao đổi với Lượng.
- [ ] Xuất phần triage, bàn giao cho Lượng trước phút 90; nhận phản biện và xác nhận phần đã thống nhất.

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 09 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 10 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 11 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 12 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 13 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 14 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 15 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 16 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |

## 3. Phản biện chéo tối thiểu 5 episode

- [ ] Kiểm độc lập episode thứ tự **17–21** do **Lê Đức Lượng** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác.
- [ ] Ghi đồng ý / cần sửa / chưa đủ chứng cứ; trao đổi và chốt xử lý cùng chủ sở hữu và Lượng trước phút 90.

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 17 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 18 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 19 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 20 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 21 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |

## 4. Bàn giao và hoàn tất

- [ ] Kiểm sản phẩm phụ trách đúng đường dẫn, có nguồn số liệu và ghi phần còn thiếu; bàn giao cho người nhận.
- [ ] Điền file báo cáo cá nhân trước phút 135; phân biệt việc tự làm và việc hỗ trợ.
- [ ] Chuẩn bị phần trình bày / câu trả lời chất vấn có căn cứ theo phân công nhóm.
- [ ] Phút 175–180: tự trả lời và gửi 3 câu exit ticket theo kênh coach thông báo.
- [ ] Nộp URL repo lên LMS bằng tài khoản cá nhân theo hạn coach xác nhận.

## 5. Tổng hợp tiến độ và vướng mắc

**Tiến độ checklist:** 3/19 mục = 15.8%. Đây là trạng thái có minh chứng trong phiên làm việc; thành viên cập nhật sau khi thực hiện. Bảng episode là chi tiết, không cộng lặp vào số mục checklist.

**Phân loại:** [n]/8 · **Phản biện:** [n]/5 · **Bàn giao gần nhất:** [người nhận / file / thời điểm].

**Vướng mắc hiện tại:** mẫu 40 chưa được chốt trong ket-qua/; Lượng cần tạo/đối chiếu trước khi điền ID thật. Ghi thêm vấn đề của phần việc mình tại đây: [điền].

**Quy tắc lưu và bàn giao:** mỗi người dùng trình duyệt/profile riêng với cùng mã 168; xuất phần triage của mình thường xuyên vì dữ liệu nhập được lưu localStorage. Giữ bản xuất tạm trong local/ để tránh ghi đè bản nhóm. Chỉ Lượng hợp nhất triage cuối, Toàn giữ fixes cuối, Thắng giữ báo cáo cuối. Không tải student_pack, ảnh, nhãn hoặc dữ liệu chi tiết lên dịch vụ bên ngoài.
