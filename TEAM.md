# Thành viên và phân công · Day 28

- Tên nhóm: **Top1IT**.
- Mã nhóm cho evalkit và giao diện: **168** (Nguyễn Đăng Khoa xác nhận trong phiên làm việc ngày 15/12/2026).
- Nhóm trưởng: **Nguyễn Đăng Khoa — 2A202603168**.
- Ngày / giờ bắt đầu: **11:07:39 ngày 15/12/2026 (GMT+7)**, theo yêu cầu bắt đầu ngay của nhóm trưởng.
- Nguồn dữ liệu Day28 hiện tại: **student_pack/**, đã kiểm thiết lập và tái lập số liệu. Xem [kết luận kiểm tra](work/student_pack_review.md).
- Trạng thái: **T1 hoàn thành** — đủ thành viên/MSSV, phân công, mã nhóm và kiểm thiết lập đạt. Giữ nguyên phân công hiện tại theo nhóm trưởng; dùng student_pack.

- Quy ước class tạm theo nhóm trưởng: **1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist**. [Nguồn, giới hạn và cách sửa](docs/class_reference.md).

## Phân công

| Họ và tên | MSSV | Vai trò | Sản phẩm phụ trách | Công việc / Báo cáo |
| --- | --- | --- | --- | --- |
| Phạm Văn Hùng | 2A202603161 | Trưởng đánh giá | ket-qua/metrics_repro.md; ket-qua/slices.md; recall có trọng số | [Công việc](work/2A202603161_PhamVanHung.md) · [Báo cáo](report/team/2A202603161_PhamVanHung.md) |
| Nguyễn Đăng Khoa | 2A202603168 | Nhóm trưởng — Điều phối | TEAM.md; kiểm hồ sơ và mốc nộp/tag | [Công việc](work/2A202603168_NguyenDangKhoa.md) · [Báo cáo](report/team/2A202603168_NguyenDangKhoa.md) |
| Lê Đức Lượng | 2A202603137 | Trưởng phân loại | ket-qua/triage.json; ket-qua/sample40.json | [Công việc](work/2A202603137_LeDucLuong.md) · [Báo cáo](report/team/2A202603137_LeDucLuong.md) |
| Trịnh Xuân Toàn | 2A202603121 | Trưởng sửa nhãn | ket-qua/fixes.csv; căn cứ sửa nhãn | [Công việc](work/2A202603121_TrinhXuanToan.md) · [Báo cáo](report/team/2A202603121_TrinhXuanToan.md) |
| Bùi Văn Thắng | 2A202603150 | Trưởng báo cáo | report/team/group_report.md; ket-qua/decision.md; ket-qua/present.pdf | [Công việc](work/2A202603150_BuiVanThang.md) · [Báo cáo](report/team/2A202603150_BuiVanThang.md) |

Nếu đổi vai trò, cập nhật bảng, file công việc và báo cáo cá nhân cùng lúc. Mỗi người vẫn thực hiện phân loại, phản biện, báo cáo và exit ticket của mình.

## Việc cần bắt đầu và bàn giao

| Thành viên | Bắt đầu ngay | Bàn giao chính | Người nhận / hạn theo đề |
| --- | --- | --- | --- |
| Hùng | Kiểm kết quả tái lập có sẵn, hoàn thiện metrics rồi cắt lát | metrics_repro.md, slices.md; bảng recall có trọng số | Khoa/Thắng: phút 30, 45 và 135 |
| Khoa | T1 đã chốt; theo dõi bàn giao, kiểm hồ sơ và xử lý vướng mắc | TEAM.md, kiểm hồ sơ và xác nhận mốc nộp | Cả nhóm; mốc 90/110/135 |
| Lượng | Tạo/đối chiếu mẫu mã 168, giữ cố định thứ tự và phân ID | sample40.json, triage.json và thống kê nguyên nhân | Cả nhóm trước T4; Khoa/Thắng trước phút 90 |
| Toàn | Chuẩn bị bảng sửa; nhận và kiểm ứng viên LBL | fixes.csv hợp lệ, tối đa 30 thao tác và căn cứ sửa | Khoa trước phút 110; Thắng trước phút 135 |
| Thắng | Chuẩn bị bố cục một trang và 5 slide, thu minh chứng | group_report.md, decision.md, present.pdf | Khoa trước phút 135 |

Hùng có thể làm số liệu/cắt lát đồng thời với Lượng chuẩn bị mẫu. Cả nhóm chỉ bắt đầu phần 8 episode sau khi Lượng chốt cùng một sample40.json. Các đường dẫn sản phẩm trong bảng là mục phải hoàn thiện, chưa xác nhận đã có tệp.

## Chia 40 episode và phản biện chéo

Lượng kiểm bản mẫu đã có trước khi tạo. Nếu chưa có, chạy `python -m evalkit --sample 168`, đối chiếu mẫu trong `error_triage.html` với mã **168**, rồi chốt một `ket-qua/sample40.json` cố định. Số thứ tự dưới đây là vị trí **1–40 trong cùng bản mẫu đã xuất**, không phải ID episode. Ghi ID thật vào bảng cá nhân sau khi xuất mẫu. Không sắp xếp lại hay lấy mẫu riêng cho từng người.

| Thành viên | 8 episode phụ trách | 5 episode phải phản biện | Chủ sở hữu phần phản biện |
| --- | --- | --- | --- |
| Phạm Văn Hùng | 01–08 | 09–13 | Nguyễn Đăng Khoa |
| Nguyễn Đăng Khoa | 09–16 | 17–21 | Lê Đức Lượng |
| Lê Đức Lượng | 17–24 | 25–29 | Trịnh Xuân Toàn |
| Trịnh Xuân Toàn | 25–32 | 33–37 | Bùi Văn Thắng |
| Bùi Văn Thắng | 33–40 | 01–05 | Phạm Văn Hùng |

Mỗi episode cần MDL/LBL/SNS/PRC và bằng chứng có số. Chưa đủ chứng cứ thì ghi mã tạm, giả thuyết còn lại và phép đo phân biệt. Người phản biện, chủ sở hữu và Lượng thống nhất bất đồng trước khi hợp nhất.

## Theo dõi tiến độ

Checklist mốc bàn giao và liên kết công việc của 5 thành viên nằm tại [work/README.md](work/README.md). Báo cáo trong `report/team/` chỉ ghi nội dung và kết quả, không có ô tick.

Nguồn yêu cầu: [SUBMISSION.md](SUBMISSION.md), [CHECKPOINTS.md](CHECKPOINTS.md), [RUBRIC.md](RUBRIC.md).

## Lịch sử task gán nhãn VF

Task 68 đã đổi tên thành `[KHONG-DUNG-D28] ...`; nhóm không làm các job VF cho bài này. Dùng student_pack và error_triage.html theo [kết luận kiểm tra](work/student_pack_review.md). [Hồ sơ task cũ](work/cvat_task_168.md) được giữ để tra cứu.
