# Công việc cá nhân — Phạm Văn Hùng

- **Họ và tên:** Phạm Văn Hùng
- **Mã sinh viên:** 2A202603161
- **Vai trò:** Trưởng đánh giá
- **Nhóm:** Top1IT (tạm theo tên thư mục) · **Mã nhóm:** [chờ xác nhận].
- **Ngày thực hiện / cập nhật:** [điền].
- **Sản phẩm phụ trách:** ket-qua/metrics_repro.md; ket-qua/slices.md; recall có trọng số.
- [Phân công chung](../TEAM.md) · [Báo cáo cá nhân](../report/team/2A202603161_PhamVanHung.md) · [Tiến độ nhóm](README.md).

Đây là kế hoạch theo dõi công việc. Đổi `- [ ]` thành `- [x]` khi hoàn thành và kiểm chứng; trong bảng đổi `[ ]` thành `[x]`. Tiến độ = số mục checklist hoàn thành / tổng mục checklist × 100%; các dòng bảng là chi tiết, không cộng lặp vào tổng checklist.

## 1. Checklist theo vai trò

- [ ] Đọc README.md, TEAM.md, SUBMISSION.md, CHECKPOINTS.md, RUBRIC.md; xác nhận phần việc.
- [ ] Phút 10–30: chạy kiểm tra thiết lập; tái lập cả v1/v2 bằng evalkit, ghi lệnh và giao thức đo.
- [ ] Phút 30: hoàn thiện ket-qua/metrics_repro.md từ mẫu; có số gộp và từng sequence, recall/precision có tử số/mẫu số; IDSW/Frag có số đếm và cách đếm; giải thích chênh lệch với công bố.
- [ ] Phút 30–45: hoàn thiện ket-qua/slices.md với ít nhất 4 lát, cùng điều kiện lọc cho hai bản, recall có a/b; đánh dấu ít mẫu khi mẫu số dưới 30.
- [ ] Phút 45: phân tích thời gian/khoảng đứt; chỉ ra lát làm thay đổi kết luận và lát thấp ở cả hai bản.
- [ ] Phút 110–135: tính recall có trọng số class dương, cùng trọng số cho v1/v2; ghi lý do, tử số/mẫu số, so với recall thường và bàn giao cho Thắng; báo IDSW riêng.

## 2. Phân loại 8 episode — phút 45–90

- [ ] Nhận episode thứ tự **01–08** từ cùng bản sample40.json, điền ID thật vào bảng.
- [ ] Kiểm đủ 8 episode: xem các frame liên quan, nhãn, v1/v2, LiDAR; có mã MDL/LBL/SNS/PRC và bằng chứng ít nhất một con số cho mỗi episode.
- [ ] Trường hợp chưa chắc chắn: ghi mã tạm, giả thuyết còn lại và phép đo phân biệt; trao đổi với Lượng.
- [ ] Xuất phần triage, bàn giao cho Lượng trước phút 90; nhận phản biện và xác nhận phần đã thống nhất.

Số thứ tự là vị trí trong mẫu, không phải ID. Chi tiết theo episode lưu trong hồ sơ triage được phép; file báo cáo cá nhân chỉ dùng số tổng hợp.

| STT mẫu | ID episode thật | Đã xem | Có mã + bằng chứng số | Đã thống nhất sau phản biện | Tham chiếu triage / ghi chú |
| --- | --- | --- | --- | --- | --- |
| 01 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 02 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 03 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 04 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 05 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 06 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 07 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |
| 08 | [điền ID thật] | [ ] | [ ] | [ ] | [chưa có] |

## 3. Phản biện chéo tối thiểu 5 episode

- [ ] Kiểm độc lập episode thứ tự **09–13** do **Nguyễn Đăng Khoa** phụ trách; đối chiếu bằng chứng, mã nguyên nhân và giả thuyết khác.
- [ ] Ghi đồng ý / cần sửa / chưa đủ chứng cứ; trao đổi và chốt xử lý cùng chủ sở hữu và Lượng trước phút 90.

| STT mẫu | ID episode thật | Kết luận phản biện | Căn cứ số / phép đo cần thêm | Đã trao đổi, chốt xử lý |
| --- | --- | --- | --- | --- |
| 09 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 10 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 11 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 12 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |
| 13 | [điền ID thật] | [chưa kiểm] | [chưa có] | [ ] |

## 4. Bàn giao và hoàn tất

- [ ] Kiểm sản phẩm phụ trách đúng đường dẫn, có nguồn số liệu và ghi phần còn thiếu; bàn giao cho người nhận.
- [ ] Điền file báo cáo cá nhân trước phút 135; phân biệt việc tự làm và việc hỗ trợ.
- [ ] Chuẩn bị phần trình bày / câu trả lời chất vấn có căn cứ theo phân công nhóm.
- [ ] Phút 175–180: tự trả lời và gửi 3 câu exit ticket theo kênh coach thông báo.
- [ ] Nộp URL repo lên LMS bằng tài khoản cá nhân theo hạn coach xác nhận.

## 5. Tổng hợp tiến độ và vướng mắc

**Tiến độ:** [số checklist hoàn thành]/[tổng checklist] = [điền]%. Phân loại: [n]/8; phản biện: [n]/5.

**Vướng mắc / hỗ trợ cần thiết:** [vấn đề, người phối hợp, hạn xử lý].
