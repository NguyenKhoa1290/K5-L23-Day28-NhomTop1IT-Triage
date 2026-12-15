# Bàn giao kết quả hợp nhất phân loại 40/40 — Lê Đức Lượng, 2A202603137

- **Vai trò:** Trưởng phân loại · **Nhóm:** Top1IT · **Mã nhóm:** **168** · **Ngày:** 15/12/2026 (GMT+7).
- **Người nhận:** Nguyễn Đăng Khoa (kiểm điều phối), Bùi Văn Thắng (cập nhật `report/team/group_report.md`, `ket-qua/decision.md`, `ket-qua/present.pdf`), Trịnh Xuân Toàn (đối chiếu 10/40 ứng viên `LBL` với `ket-qua/fixes.csv`).
- **Sản phẩm chính thức trên repo:**
  - [ket-qua/sample40.json](../ket-qua/sample40.json) — SHA-256: `b25c95d7b2c68c70bb2a698d367e213b7379ee0f060c3241133771e5e8ee6588`
  - [ket-qua/triage.json](../ket-qua/triage.json) — SHA-256: `37cd108e73b2e0bc59081c565853500e940f2e231143efe0b83fab6e4de59cda`

## 1. Kết quả kiểm chuẩn tự động (`error_triage.html` + Python)

Đã kiểm tra `ket-qua/triage.json` bằng cả Python và nguyên hàm `fnv1a` / `sampleEps('168')` / logic `importTriage` của `error_triage.html` trên `student_pack/triage_data.js`:
- **Khớp mẫu:** `40/40` ID duy nhất, đúng thứ tự `ket-qua/sample40.json` (`group_code=168`, `version=v2`, `iou=0.3`).
- **Định dạng và bằng chứng:** `0` mục bỏ qua (`skip=0`), `0` trùng lặp (`dup=0`), `40/40` mã thuộc `{MDL, LBL, SNS, PRC}`, `40/40` `evidence` có chữ số (`noNum=0`).
- **Phản biện chéo:** đủ 5 cặp phản biện (`5/5` đồng thuận mỗi cặp): Hùng `09–13` (Khoa), Khoa `17–21` (Lượng), Lượng `25–29` (Toàn), Toàn `33–37` (Thắng), Thắng `01–05` (Hùng).

## 2. Bảng thống kê 40/40 cho `report/team/group_report.md` và `ket-qua/present.pdf`

### Theo nguyên nhân gốc (`n = 40`)
| Nguyên nhân | Số episode trong mẫu v2 | Mẫu số đã phân loại | Tỉ lệ | Ghi chú |
| --- | ---: | ---: | ---: | --- |
| **MDL — Mô hình** | 17 | 40 | 42,5% | 6 `id`, 5 `miss`, 2 `fp`, 2 `yaw`, 2 `size` |
| **LBL — Nhãn** | 10 | 40 | 25,0% | Gồm **1 mã tạm** (`#13 01-cls-L1116-0`); 5 `id`, 3 `fp`, 2 `cls` |
| **SNS — Cảm biến** | 8 | 40 | 20,0% | 7 `id`, 1 `miss` (mất điểm LiDAR theo cung góc ở `seq03`, `seq04`) |
| **PRC — Quy trình** | 5 | 40 | 12,5% | 3 `fp`, 2 `miss` (100% tập trung sau khoảng đứt `f=21` của `seq03`) |
| **Tổng** | **40** | **40** | **100,0%** | 40/40 có mã hợp lệ và bằng chứng có số |

### Theo thành viên, loại episode và sequence
- **Theo thành viên:** Hùng `01–08` (`5 MDL, 2 LBL, 1 SNS, 0 PRC`) · Khoa `09–16` (`3 MDL, 2 LBL [1 tạm], 3 SNS, 0 PRC`) · Lượng `17–24` (`2 MDL, 3 LBL, 3 SNS, 0 PRC`) · Toàn `25–32` (`4 MDL, 1 LBL, 0 SNS, 3 PRC`) · Thắng `33–40` (`3 MDL, 2 LBL, 1 SNS, 2 PRC`).
- **Theo loại episode (`n = 40`):** `id` (`18`: `6 MDL, 5 LBL, 7 SNS`), `miss` (`8`: `5 MDL, 1 SNS, 2 PRC`), `fp` (`8`: `2 MDL, 3 LBL, 3 PRC`), `cls` (`2`: `2 LBL`), `yaw` (`2`: `2 MDL`), `size` (`2`: `2 MDL`).
- **Theo sequence (`n = 40`):** `sequence_01` (`10`: `3 MDL, 7 LBL`), `sequence_02` (`5`: `5 MDL`), `sequence_03` (`11`: `3 MDL, 3 SNS, 5 PRC`), `sequence_04` (`9`: `3 MDL, 1 LBL, 5 SNS`), `sequence_05` (`5`: `3 MDL, 2 LBL`).

### Mã tạm, giả thuyết phụ và giới hạn suy luận (bắt buộc nêu trong báo cáo)
- **Mã tạm (`1/40`):** `#13 (01-cls-L1116-0)` giữ mã tạm `LBL` — dù kích thước `4,19×1,80×1,46 m` thiên về class 1 và cả `v1/v2` cùng dự đoán class 1, vẫn chưa loại trừ lỗi chung mô hình khi chưa có bảng class chính thức và đối chiếu camera; **không** đưa vào `ket-qua/fixes.csv`.
- **Giả thuyết phụ / chồng lấn đã ghi trong `evidence`:** `#01 (SNS/PRC)`, `#02 (MDL/SNS)`, `#05 (MDL/SNS)`, `#16 (SNS/PRC)`, `#25 (PRC/MDL tại f=21)`, `#40 (SNS/MDL tại f=23)`.
- **Giới hạn suy luận:** mẫu 40 chỉ lấy trên **bản `v2`** (`40/1.009` episode) và ưu tiên tối đa `24/40` episode cấu trúc (`id/cls/yaw/size`). Do đó **không quy trực tiếp tỉ lệ `42,5% / 25,0% / 20,0% / 12,5%` sang phần giảm recall `−3,59` điểm (`v1 → v2`)**; phần giảm recall gộp phải đối chiếu trên cùng hộp và cùng frame giữa `v1` và `v2` (như [ket-qua/slices.md](../ket-qua/slices.md): mất ròng `245` TP, trong đó `210/245` ở class 5).

## 3. Đối chiếu đầy đủ 10/40 ứng viên `LBL` với `ket-qua/fixes.csv` (29/30 thao tác)

| STT | Episode | Bản chất lỗi nhãn | Xử lý tại `ket-qua/fixes.csv` (bản 29 dòng, Khoa đã kiểm `cde4e40`) |
| ---: | --- | --- | --- |
| 03 | `01-id-P20116-20` | Xe bị tách 2 track `L1225` (f18–19) / `L1233` (f20–21) | Đã xử lý — dòng 1 (`merge,sequence_01,1225,1233`) |
| 04 | `01-id-P20271-54` | Trùng hộp `L1385` (`cls=1`) đè `L1404` (`cls=2`), IoU `0,92–0,96` | Đã xử lý — dòng 2 (`delete_label,sequence_01,1385,48,55`) |
| 13 | `01-cls-L1116-0` | Mã tạm `LBL` (`cls=2` vs dự đoán `1`, `4,2×1,8×1,5 m`) | Giữ ngoài `fixes.csv` (chờ bảng class chính thức/camera) |
| 14 | `01-id-L1324-38` | Tráo ID nhãn `L1324↔L1329` tại `f=38` (bước nhảy `7,57 m`) | Đã xử lý — dòng 4–7 (`split` + `merge` cặp `1324/1329`) |
| 22 | `01-id-L1329-38` | Đối ứng của `#14` (`L1329↔L1324` tại `f=38`) | Đã xử lý cùng `#14` — dòng 4–7 |
| 23 | `05-id-L1427-33` | Tráo ID nhãn `L1427↔L1423` tại `f=33` (nhảy ngang `4,09 m`) | Đã xử lý — dòng 8–11 (`split` + `merge` cặp `1427/1423`) |
| 24 | `01-cls-L1434-58` | Trùng hộp `L1434` (`cls=1`) đè `L1404` (`cls=2`), IoU `0,908–0,935` | Đã xử lý — dòng 3 (`delete_label,sequence_01,1434,56,59`) |
| 26 | `01-fp-P20206-33` | Thiếu nhãn vật thể thật 6 frame (`f=33–38`, tối đa `1.946` điểm) | Không có `add_label` trong schema → chuyển khuyến nghị báo cáo |
| 33 | `04-fp-P20155-21` | Thiếu nhãn `L1335` ở `f=21–25` (`14–207` điểm, v1 IoU `1,00`) | Không có `add_label` trong schema → chuyển khuyến nghị báo cáo |
| 34 | `05-fp-P20034-7` | Đứt nhãn giữa track `L1141` ở `f=7–11` (`1.643–5.043` điểm) | Không có `add_label` trong schema → chuyển khuyến nghị báo cáo |

*Lưu ý nộp bài:* Bàn giao Git này giúp Khoa, Thắng và Toàn hoàn thiện T5/T6; việc **gửi `ket-qua/triage.json` và `ket-qua/sample40.json` qua kênh nội bộ coach thông báo** (mốc phút 90) do Lê Đức Lượng tự thực hiện.
