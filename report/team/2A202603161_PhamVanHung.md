# Báo cáo cá nhân — Phạm Văn Hùng

- **Họ và tên:** Phạm Văn Hùng
- **Mã sinh viên:** 2A202603161
- **Vai trò:** Trưởng đánh giá
- **Nhóm:** Top1IT · **Mã nhóm:** 168.
- **Ngày thực hiện / cập nhật:** 15/12/2026 (GMT+7); lab bắt đầu 11:07:39.
- **Sản phẩm phụ trách:** ket-qua/metrics_repro.md; ket-qua/slices.md; recall có trọng số.
- [Phân công chung](../../TEAM.md) · [File công việc và tiến độ](../../work/2A202603161_PhamVanHung.md) · [Báo cáo nhóm](group_report.md).

Mẫu ghi nhận kết quả thực tế, sử dụng số liệu tổng hợp và dẫn nguồn kiểm chứng. Theo dõi công việc và đánh dấu tiến độ trong file riêng tại `work/`.

## 1. Công việc thực tế đã thực hiện

Chỉ điền sau khi làm; không chuyển nguyên kế hoạch thành thành tích. Có thể thêm dòng.

| Chặng | Việc thực tế / phạm vi đóng góp | Kết quả tổng hợp | File / commit kiểm chứng | Người nhận / thời điểm |
| --- | --- | --- | --- | --- |
| T2 · tái lập | Chạy `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all`; lập bảng v1/v2 gộp và theo 5 sequence, ghi giao thức, đối chiếu số công bố | Recall 5.683/6.816 = 83,4% → 5.438/6.816 = 79,8%; precision 96,8% → 95,9%; IDSW 49 → 94; Frag 207 → 225; mọi số đếm gộp và theo sequence khớp model_report.json | [ket-qua/metrics_repro.md](../../ket-qua/metrics_repro.md) · commit c10c437 | [điền người nhận / giờ gửi] |
| T3 · cắt lát | Cắt recall theo khoảng cách, class, số điểm LiDAR, vị trí trong sequence, khoảng đứt; so cùng hộp nhãn giữa v1 và v2; tách class 5 theo khoảng cách và số điểm | Class 5: 441/522 = 84,5% → 231/522 = 44,3%; 210/245 hộp v1 khớp mà v2 không khớp là class 5; bỏ class 5 thì recall 83,3% → 82,7%; lát < 8 điểm thấp ở cả hai bản (8,2% → 8,0%) | [ket-qua/slices.md](../../ket-qua/slices.md) · commit c10c437, fd090a8, cffed71 | [điền người nhận / giờ gửi] |
| T6 · recall có trọng số | Trọng số class 4–5 = 2, class 1–3 = 1, cùng trọng số và cách khớp cho v1/v2; IDSW báo riêng | 7.231/8.658 = 83,5% → 6.762/8.658 = 78,1% (recall thường 83,4% → 79,8%) | [ket-qua/slices.md](../../ket-qua/slices.md), mục recall có trọng số | Thắng · [điền giờ gửi]; lý do trọng số chờ nhóm xác nhận |
| T4 · phân loại | 8 episode vị trí 01–08 trong mẫu 168; đo số điểm, khoảng cách, IoU, yaw, đối chiếu v1/v2 và vùng mất điểm theo cung góc | Bản nháp: 5 MDL, 2 LBL, 1 SNS; 8/8 bằng chứng có số; 2 ứng viên sửa nhãn chuyển Toàn | Triage xuất từ error_triage.html gửi Lượng; ID và mã trong [file công việc](../../work/2A202603161_PhamVanHung.md) · commit cffed71 | Lượng · [điền giờ gửi] |
| T4 · phản biện | Phản biện độc lập vị trí 09–13 của Khoa | [điền sau khi chốt]: bản nháp nhất quán 5/5 mã của Khoa, bổ sung số đo cung góc mất điểm và thống kê kích thước nhãn class 1/2 | [file công việc](../../work/2A202603161_PhamVanHung.md) · commit 4f4f395, b6d8644 | Khoa, Lượng · [điền giờ chốt] |
| Phát hiện phụ | Thống kê kích thước trung vị hộp nhãn theo class | Class 4: 2,3×0,8×1,4 m (n = 1.320); class 5: 0,8×0,8×1,7 m (n = 522), ngược với quy ước tên tạm 4/5 | [ket-qua/slices.md](../../ket-qua/slices.md) | Khoa · [điền giờ báo] |

Việc chạy lệnh, viết script cắt lát và soạn bảng có hỗ trợ AI; kết quả được đối chiếu lại bằng evalkit và model_report.json.

**Vướng mắc / hỗ trợ cần thiết:** cần nhóm trưởng xác nhận ánh xạ tên class 4/5 và lý do chọn trọng số trước khi đưa vào báo cáo nhóm; mã cuối của 8 episode chờ phản biện của Thắng (vị trí 01–05) và Lượng hợp nhất.

## 2. Kiểm chứng và điều đã học

- Kết quả đã kiểm bằng số liệu tổng hợp: tái lập khớp số công bố (recall 83,4% → 79,8%, IDSW 49 → 94); so cùng hộp nhãn, v2 mất 245 hộp mà v1 khớp và không khớp thêm hộp nào, trong đó 210 hộp là class 5, toàn bộ 210 hộp ở 10–50 m.
- Lệnh / cách kiểm, giao thức, nguồn file: `python check_setup.py` ("Sẵn sàng."); hai lệnh `--metrics` ở trên; BEV IoU ≥ 0,3, khớp tham lam, không xét class, cộng tử số/mẫu số qua 5 sequence; đối chiếu tự động 5 chỉ số × 5 sequence × 2 bản với model_report.json, 0 chỗ lệch; thử thêm `--consecutive-idsw` (IDSW 27 → 51) để xác nhận số công bố dùng quy tắc mặc định.
- Kết luận và giới hạn phép kiểm: phần giảm recall tập trung ở class 5, không giảm đều; chưa quy phần giảm cho từng nguyên nhân gốc vì phân loại chỉ có trên mẫu 40 episode của v2. Tên class đang theo quy ước tạm, kích thước nhãn cho thấy class 4/5 có thể bị đảo tên.
- Điều bản thân đã học: [tự điền sau khi làm].

## 3. Exit ticket cá nhân

Theo [mẫu của đề](../../templates/exit_ticket.md); mỗi người tự trả lời và gửi theo quy định lớp.

1. Phép đo nào phân biệt lỗi nhãn với lỗi mô hình khi đều xuất hiện miss, và vì sao? [điền]
2. Vì sao dùng episode thay cho frame lỗi? Nêu ví dụ thực tế của nhóm khi hai cách đếm cho kết luận khác. [điền]
3. Kết luận nào còn chưa chắc chắn, và phép đo nào giúp kiểm chứng? [điền]
