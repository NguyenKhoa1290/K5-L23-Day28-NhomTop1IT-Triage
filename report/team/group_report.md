# Báo cáo gửi đội mô hình — Nhóm Top1IT

> Bản nháp đang tổng hợp phần T2/T3 và T5 (`ket-qua/fixes.csv`) đã kiểm chứng; còn chờ kết quả T4 hợp nhất (`ket-qua/triage.json` 40/40 từ Lượng) và xác nhận quyết định nhóm để chốt trước phút 135. Khi hoàn thiện, giữ trong một trang, chỉ ghi số tổng hợp; không dán ảnh, nhãn hoặc số liệu từng hộp VinFast. Phân công tại [TEAM.md](../../TEAM.md); theo dõi tiến độ tại [work/README.md](../../work/README.md).

Mã nhóm: 168 · Ngày thực hiện: 15/12/2026 (GMT+7) · Repo / commit kiểm chứng: [chờ commit cuối nop-d28; T2/T3/T5 đối chiếu tới `df1bbbc`]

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

Giao thức thực tế: BEV IoU ≥ 0,3, khớp tham lam theo IoU giảm dần, không xét class (`class_agnostic = true`), gộp tử số và mẫu số cả 5 sequence rồi mới chia; IDSW mặc định (không bật `--consecutive-idsw`). Nguồn đã kiểm chứng bằng `python -m evalkit --metrics all [--v1]`: [metrics_repro.md](../../ket-qua/metrics_repro.md), [slices.md](../../ket-qua/slices.md).

| Chỉ số | v1 đã đo | v2 đã đo | Chênh lệch v2 − v1 |
| --- | --- | --- | --- |
| Recall gộp | 5.683 / 6.816 = 83,4% | 5.438 / 6.816 = 79,8% | −3,6 điểm phần trăm (−245 TP) |
| Precision gộp | 5.683 / 5.869 = 96,8% | 5.438 / 5.673 = 95,9% | −1,0 điểm phần trăm (làm tròn từ 96,83% → 95,86%) |
| IDSW / Frag | 49 / 207 | 94 / 225 | +45 / +18 |

| Nguyên nhân | Số episode mẫu v2 | Mẫu số đã phân loại | Tỉ lệ |
| --- | --- | --- | --- |
| MDL — Mô hình | [chưa có] | [chưa có] | [chờ T4: `ket-qua/triage.json`] |
| LBL — Nhãn | [chưa có] | [chưa có] | [chờ T4: `ket-qua/triage.json`] |
| SNS — Cảm biến | [chưa có] | [chưa có] | [chờ T4: `ket-qua/triage.json`] |
| PRC — Quy trình | [chưa có] | [chưa có] | [chờ T4: `ket-qua/triage.json`] |

Đã phân loại [chờ hợp nhất 40/40 từ Lượng]; còn mã tạm/chưa chắc chắn [chưa có]. Lát làm thay đổi kết luận ([slices.md](../../ket-qua/slices.md)): **class 5** giảm mạnh nhất từ 84,5% (441/522) xuống 44,3% (231/522), mất 210/245 hộp mà v1 khớp còn v2 bỏ sót (0 hộp ngược lại), xuất hiện ở cả 5 sequence và tập trung ở 10–50 m (156/210 hộp có ≥ 30 điểm LiDAR); khi bỏ class 5, recall chỉ đổi từ 83,3% (5.242/6.294) xuống 82,7% (5.207/6.294). Lát `< 8` điểm LiDAR thấp ở cả hai bản: 8,2% (73/888) → 8,0% (71/888). Lát gần khoảng đứt (±2 frame) giảm tương đương phần còn lại (88,5% → 84,8% so với 82,2% → 78,6%); tác động cụ thể sau khoảng đứt và vùng mất điểm LiDAR đang kiểm ở T4. Tỉ lệ nguyên nhân trong mẫu v2 không trực tiếp là phần giảm recall v1 → v2 vì mẫu ưu tiên loại lỗi và chỉ lấy trên v2; phần quy chênh lệch chỉ kết luận sau khi đối chiếu cùng hộp/frame v1–v2 và hoàn tất T4 (hiện chưa đủ chứng cứ để quy toàn bộ phần chênh lệch).

## Căn cứ sửa nhãn

Đã thực hiện **30/30** thao tác trong [fixes.csv](../../ket-qua/fixes.csv) (`11 delete_label`, `10 merge`, `4 split`, `5 set_class`; phân bố: `seq01: 12`, `seq05: 11`, `seq04: 4`, `seq02: 2`, `seq03: 1`; chi tiết tại [2A202603121_fixes_rationale.md](../../work/2A202603121_fixes_rationale.md)). Nhóm thao tác theo LiDAR và tính tự nhất quán nhãn (không sửa để khớp dự đoán): dòng 1–3 gộp track đứt liền kề không chồng frame (`merge`) và xóa 2 đoạn nhãn trùng khít BEV IoU `0,908–0,960`; dòng 4–11 xử lý 2 cặp tráo ID nhãn bằng `split` + `merge` (giảm sai số quỹ đạo sau bù ego từ `3,61–4,11 m` xuống `0,24–0,26 m` và loại nhảy ngang làn `~4 m`); dòng 12–20 xóa `9` track rỗng điểm (`0` điểm LiDAR suốt `5–8` frame liên tiếp ở `12,1–32,5 m`, ngoài vùng mất cung góc); dòng 21–25 gộp `5` cặp track đứt 1 frame (sai số bù ego `0,08–0,69 m`); dòng 26–30 chuẩn hóa `5` track nhảy class ở 1–2 frame lẻ theo class đa số và kích thước chính track đó. Kiểm tra tuần tự theo `checkFixRows` (ID sau `split`: `30004/30005/30008/30009`): **30/30 dòng hợp lệ, 0 lỗi** (chờ Khoa kiểm độc lập trước tag `fixes-d28`). Giữ ngoài `fixes.csv`: `1` ca lệch class chưa đủ ảnh/class map chính thức (`#13`) và `3` ca thiếu nhãn vật thể thật (`#26, #33, #34` do schema không có `add_label`). Chất lượng nhãn khôi phục theo coach: **[chưa có]**.

## Phát hiện và khuyến nghị

| # | Nguyên nhân gốc | Bằng chứng bằng số / nguồn | Khuyến nghị | Ưu tiên / người phụ trách |
| --- | --- | --- | --- | --- |
| 1 | [chờ T4/T5] | [chờ `ket-qua/triage.json` và đối chiếu `slices.md`] | [điền] | [điền] |
| 2 | [chờ T4/T5] | [chờ `ket-qua/triage.json` và `ket-qua/fixes.csv`] | [điền] | [điền] |
| 3 | [chờ T4/T5] | [chờ `ket-qua/triage.json`] | [điền] | [điền] |

## Recall có trọng số theo class

Ánh xạ tên class đang dùng là **quy ước tạm do nhóm trưởng chấp nhận**, chưa xác nhận từ gói: 1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist. Giữ mã class khi trình bày; xem [tham chiếu](../../docs/class_reference.md). Lưu ý kiểm tra hình học từ [slices.md](../../ket-qua/slices.md): kích thước trung vị toàn bộ 5 sequence của class 4 là 2,3×0,8×1,4 m (`n = 1.320`, giống xe hai bánh) và class 5 là 0,8×0,8×1,7 m (`n = 522`, giống người đi bộ), ngược thứ tự tên tạm — nhóm trưởng cần xác nhận lại tên hiển thị; số liệu và bộ trọng số không đổi vì cả hai đều thuộc nhóm dễ bị tổn thương.

Trọng số dương từng class: **class 4 và class 5 = 2**, **class 1–3 = 1** (cùng bộ trọng số và cách khớp cho v1/v2; lý do đề xuất: ưu tiên gấp đôi người đi bộ và người đi xe hai bánh là nhóm dễ bị tổn thương, mức 2:1 chưa hiệu chỉnh theo dữ liệu tai nạn — chờ nhóm chốt trước phút 135). Công thức: tổng trọng số hộp nhãn đã khớp / tổng trọng số mọi hộp nhãn (`6.816 + 1.320 + 522 = 8.658`).

| Bản | Tử số có trọng số | Mẫu số có trọng số | Recall có trọng số |
| --- | --- | --- | --- |
| v1 | 7.231 | 8.658 | 83,5% |
| v2 | 6.762 | 8.658 | 78,1% |

So với recall thường (83,4% → 79,8%, giảm 3,6 điểm), recall có trọng số giảm **5,4 điểm phần trăm** (83,5% → 78,1%) vì 210/245 hộp mất nằm ở class 5 (trọng số 2). IDSW được báo riêng ở bảng chỉ số trên (49 → 94, +45).

## Quyết định và điều kiện

**[Chưa chốt — chờ đủ bằng chứng T4 (`ket-qua/triage.json` 40/40) và kiểm độc lập T5 (`ket-qua/fixes.csv`) để thống nhất Release / Hold / Rework]** — Lý do: [chờ tổng hợp số liệu T4 40/40]. Điều kiện / phép đo tiếp theo / người phụ trách / hạn: [điền]. Chi tiết dự kiến: [decision.md](../../ket-qua/decision.md); dàn ý slide: [present_plan_168.md](../../work/present_plan_168.md); slide nộp dự kiến: `ket-qua/present.pdf`.
