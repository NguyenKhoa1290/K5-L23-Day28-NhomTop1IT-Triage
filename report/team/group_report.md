# Báo cáo gửi đội mô hình — Nhóm Top1IT

> Mẫu chờ điền kết quả thực tế. Khi hoàn thiện, giữ trong một trang, chỉ ghi số tổng hợp; không dán ảnh, nhãn hoặc số liệu từng hộp VinFast. Phân công tại [TEAM.md](../../TEAM.md); theo dõi tiến độ tại [work/README.md](../../work/README.md).

Mã nhóm: 168 · Ngày thực hiện: [điền] · Repo / commit kiểm chứng: [điền]

| Họ và tên | MSSV | Vai trò / phần phụ trách |
| --- | --- | --- |
| Phạm Văn Hùng | 2A202603161 | Đánh giá, cắt lát, recall có trọng số |
| Nguyễn Đăng Khoa | 2A202603168 | Nhóm trưởng, điều phối, kiểm hồ sơ |
| Lê Đức Lượng | 2A202603137 | Phân loại, hợp nhất 40 episode |
| Trịnh Xuân Toàn | 2A202603121 | Sửa nhãn, kiểm bằng chứng |
| Bùi Văn Thắng | 2A202603150 | Báo cáo, quyết định, trình bày |

## Kết luận ngắn (2 câu)

[Câu 1: so sánh v1/v2 có số liệu đã đo.] [Câu 2: quyết định, lý do và điều kiện.]

## Suy giảm recall và phân loại nguyên nhân

Giao thức thực tế: IoU [điền], cách khớp [điền], xét class [điền], cách gộp [điền]. Nguồn dự kiến sau khi đo: `ket-qua/metrics_repro.md`, `ket-qua/slices.md`.

| Chỉ số | v1 đã đo | v2 đã đo | Chênh lệch v2 − v1 |
| --- | --- | --- | --- |
| Recall gộp | [TP / số hộp nhãn = %] | [TP / số hộp nhãn = %] | [điểm phần trăm] |
| Precision gộp | [TP / số hộp dự đoán = %] | [TP / số hộp dự đoán = %] | [điểm phần trăm] |
| IDSW / Frag | [số đếm / số đếm] | [số đếm / số đếm] | [số đếm / số đếm] |

| Nguyên nhân | Số episode mẫu v2 | Mẫu số đã phân loại | Tỉ lệ |
| --- | --- | --- | --- |
| MDL — Mô hình | [điền] | [điền] | [a/b = %] |
| LBL — Nhãn | [điền] | [điền] | [a/b = %] |
| SNS — Cảm biến | [điền] | [điền] | [a/b = %] |
| PRC — Quy trình | [điền] | [điền] | [a/b = %] |

Đã phân loại [n]/40; còn mã tạm/chưa chắc chắn [n]. Lát làm thay đổi kết luận và ảnh hưởng thời gian/khoảng đứt: [số tổng hợp + nguồn]. Tỉ lệ nguyên nhân mẫu v2 không trực tiếp là phần giảm recall. Nếu quy phần chênh lệch, ghi cách so cùng hộp/frame v1–v2, xử lý mẫu ưu tiên loại lỗi và giả định; nếu chưa có phép kiểm, ghi “chưa đủ chứng cứ để quy phần chênh lệch”.

## Căn cứ sửa nhãn

Đã thực hiện [n]/30 thao tác trong `ket-qua/fixes.csv`. Thao tác số [điền]: [lý do + phép đo LiDAR tổng hợp]; kiểm ID sau tách/gộp: [kết quả]. Chất lượng nhãn khôi phục theo coach: [chưa có / kết quả thực tế].

## Phát hiện và khuyến nghị

| # | Nguyên nhân gốc | Bằng chứng bằng số / nguồn | Khuyến nghị | Ưu tiên / người phụ trách |
| --- | --- | --- | --- | --- |
| 1 | [điền] | [điền] | [điền] | [điền] |
| 2 | [điền] | [điền] | [điền] | [điền] |
| 3 | [điền] | [điền] | [điền] | [điền] |

## Recall có trọng số theo class

Ánh xạ tên class đang dùng là **quy ước tạm do nhóm trưởng chấp nhận**, chưa xác nhận từ gói: 1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist. Giữ mã class khi trình bày; xem [tham chiếu](../../docs/class_reference.md).

Trọng số dương từng class và lý do: [điền]; dùng cùng bộ trọng số cho hai bản. Công thức: tổng trọng số hộp nhãn đã khớp / tổng trọng số mọi hộp nhãn.

| Bản | Tử số có trọng số | Mẫu số có trọng số | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | [điền] | [điền] | [điền] |
| v2 | [điền] | [điền] | [điền] |

So với recall thường, chênh lệch v1 → v2 thay đổi: [điền]. Báo IDSW riêng trong bảng chỉ số.

## Quyết định và điều kiện

**[Chọn Release / Hold / Rework sau khi kiểm bằng chứng]** — Lý do: [số liệu]. Điều kiện / phép đo tiếp theo / người phụ trách / hạn: [điền]. Chi tiết dự kiến: `ket-qua/decision.md`; slide: `ket-qua/present.pdf`.
