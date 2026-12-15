# Cắt lát — Nhóm Top1IT (mã 168)

Người thực hiện: Phạm Văn Hùng — 2A202603161, có hỗ trợ AI khi viết script và lập bảng. Ngày chạy: 15/12/2026.

Phương pháp: dùng `evalkit.load_seq` và `evalkit.match_all` (BEV IoU ≥ 0,3, khớp tham lam, không xét class) như ví dụ mục 5 của `docs/lab-day28.html`. Một hộp nhãn được tính vào tử số khi `lab_match >= 0`. Mỗi lát dùng **cùng tập hộp nhãn** (6.816 hộp của 5 sequence) cho v1 và v2; chỉ thay tệp dự đoán. Tử số/mẫu số cộng qua 5 sequence rồi mới chia. Không có lát nào có mẫu số dưới 30.

Định nghĩa cột:
- Khoảng cách: `hypot(x, y)` của tâm hộp nhãn trong hệ LiDAR của frame.
- Số điểm LiDAR: cột `n_points` của dòng `src=label` trong `support.csv`, ghép theo frame và track_id (6.816/6.816 hộp có dòng support).
- Vị trí: frame 0–19 / 20–39 / 40–59 (mỗi sequence có 60 frame).
- Khoảng đứt: frame k có `ego.T[k] = null` (k ≥ 1); "gần khoảng đứt" = |frame − k| ≤ 2 với k gần nhất.

## Bảng chính

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Khoảng cách 0–10 m | khoảng cách BEV tâm hộp nhãn < 10 m | 92,3% (492/533) | 91,2% (486/533) | Gần như không đổi (−6 hộp) |
| Khoảng cách 10–20 m | 10 ≤ d < 20 m | 89,2% (1.044/1.171) | 80,8% (946/1.171) | Giảm mạnh nhất theo khoảng cách (−98 hộp) |
| Khoảng cách 20–30 m | 20 ≤ d < 30 m | 84,8% (1.077/1.270) | 79,1% (1.004/1.270) | −73 hộp |
| Khoảng cách 30–50 m | 30 ≤ d < 50 m | 83,2% (1.985/2.386) | 80,4% (1.919/2.386) | −66 hộp |
| Khoảng cách ≥ 50 m | d ≥ 50 m | 74,5% (1.085/1.456) | 74,4% (1.083/1.456) | Thấp ở cả hai bản, gần như không đổi |
| Class 1 | `cls = 1` | 82,8% (3.808/4.597) | 82,4% (3.787/4.597) | −21 hộp |
| Class 2 | `cls = 2` | 91,0% (202/222) | 91,0% (202/222) | Không đổi |
| Class 3 | `cls = 3` | 80,6% (125/155) | 80,6% (125/155) | Không đổi |
| Class 4 | `cls = 4` | 83,9% (1.107/1.320) | 82,8% (1.093/1.320) | −14 hộp |
| **Class 5** | `cls = 5` | **84,5% (441/522)** | **44,3% (231/522)** | **Giảm 40,2 điểm (−210 hộp); giảm ở cả 5 sequence** |
| < 8 điểm LiDAR trong hộp | `n_points` 0–7 | 8,2% (73/888) | 8,0% (71/888) | Rất thấp ở cả hai bản |
| 8–29 điểm | `n_points` 8–29 | 92,8% (1.637/1.764) | 89,3% (1.576/1.764) | −61 hộp |
| 30–99 điểm | `n_points` 30–99 | 93,2% (1.615/1.732) | 86,1% (1.492/1.732) | −123 hộp |
| ≥ 100 điểm | `n_points` ≥ 100 | 97,0% (2.358/2.432) | 94,5% (2.299/2.432) | −59 hộp |
| Đầu sequence | frame 0–19 | 88,0% (2.427/2.758) | 83,8% (2.310/2.758) | −117 hộp |
| Giữa sequence | frame 20–39 | 83,2% (1.808/2.174) | 79,2% (1.722/2.174) | −86 hộp |
| Cuối sequence | frame 40–59 | 76,9% (1.448/1.884) | 74,6% (1.406/1.884) | Thấp nhất theo vị trí ở cả hai bản |
| Gần khoảng đứt dữ liệu | \|frame − k\| ≤ 2 với k là frame sau khoảng đứt | 88,5% (1.127/1.274) | 84,8% (1.080/1.274) | Không thấp hơn phần còn lại |
| Xa khoảng đứt | còn lại, gồm toàn bộ sequence_01 | 82,2% (4.556/5.542) | 78,6% (4.358/5.542) | Mức giảm tương đương lát gần khoảng đứt |
| (nhóm tự chọn) Bỏ class 5 | `cls ≠ 5` | 83,3% (5.242/6.294) | 82,7% (5.207/6.294) | Khi bỏ class 5, recall gần như giữ nguyên |

Kiểm theo từng hộp (cùng hộp nhãn, cùng frame): có 245 hộp v1 khớp mà v2 không khớp, và 0 hộp v2 khớp mà v1 không khớp. 245 bằng đúng phần chênh TP gộp (5.683 − 5.438). Chia theo class: class 5 = 210, class 1 = 21, class 4 = 14, class 2 và 3 = 0.

Class 5 theo sequence (recall v1 → v2): sequence_01 132/151 → 59/151; sequence_02 96/108 → 45/108; sequence_03 70/94 → 34/94; sequence_04 59/73 → 28/73; sequence_05 84/96 → 65/96.

## Phân tích theo thời gian và khoảng đứt

Nhịp lấy mẫu bình thường khoảng 1.000 ms/frame (998–1.002 ms). Có 12 khoảng đứt (`ego.T = null`), ghi theo dạng frame k (thời gian từ frame k−1 tới k):

| Sequence | Khoảng đứt |
| --- | --- |
| sequence_01 | không có |
| sequence_02 | 28 (1.501 ms), 49 (1.500 ms), 52 (1.501 ms) |
| sequence_03 | 5 (13.500 ms), 21 (2.000 ms) |
| sequence_04 | 4 (1.499 ms), 7 (2.001 ms) |
| sequence_05 | 3 (2.999 ms), 20 (13.499 ms), 26 (1.499 ms), 29 (1.499 ms), 36 (1.500 ms) |

Recall theo sequence × vị trí (v1 → v2):

| Sequence | Đầu (0–19) | Giữa (20–39) | Cuối (40–59) |
| --- | --- | --- | --- |
| sequence_01 | 458/499 → 435/499 | 427/462 → 396/462 | 546/701 → 519/701 |
| sequence_02 | 505/556 → 472/556 | 299/323 → 285/323 | 183/200 → 174/200 |
| sequence_03 | 458/490 → 431/490 | **181/305 → 166/305** | **230/360 → 228/360** |
| sequence_04 | **401/541 → 379/541** | **426/570 → 412/570** | 283/311 → 280/311 |
| sequence_05 | 605/672 → 593/672 | 475/514 → 463/514 | **206/312 → 205/312** |

Các ô in đậm có recall dưới 75% ở cả hai bản: sequence_03 giữa (59,3% → 54,4%) và cuối (63,9% → 63,3%), sequence_04 đầu (74,1% → 70,1%) và giữa (74,7% → 72,3%), sequence_05 cuối (66,0% → 65,7%). Các đoạn này đều thấp từ v1, nên phần thấp chủ yếu không do thay đổi v1 → v2.

Lát gần khoảng đứt (±2 frame) có recall cao hơn phần còn lại ở cả hai bản và giảm tương đương (−3,7 so với −3,6 điểm). Với định nghĩa này, khoảng đứt không giải thích phần giảm recall từ v1 sang v2. Chưa kiểm riêng hai khoảng đứt dài khoảng 13,5 s (sequence_03 frame 5, sequence_05 frame 20) và tác động lên IDSW/Frag ở hai bên khoảng đứt; việc này cần làm khi phân loại episode.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

**Class 5**: 84,5% (441/522) → 44,3% (231/522), mất 210 hộp. Đây là 210/245 hộp v1 khớp mà v2 không khớp, và mức giảm xuất hiện ở cả 5 sequence. Khi bỏ class 5, recall chỉ đổi từ 83,3% (5.242/6.294) xuống 82,7% (5.207/6.294). Lát này làm thay đổi kết luận: phần giảm recall gộp (83,4% → 79,8%) tập trung ở một class chứ không giảm đều. Model report ghi "v2 ổn định hơn ở xe lớn", nhưng nhóm chưa có bảng tên class Ngày 24 nên **chưa xác định class 5 là loại đối tượng nào**. Không suy luận tên class từ số.

Theo khoảng cách, 10–20 m giảm nhiều nhất (−98 hộp). Theo số điểm, 30–99 điểm giảm nhiều nhất (−123 hộp). Chưa tách các lát này theo class, nên chưa biết phần giảm ở đây có trùng với class 5 hay không. Phép đo tiếp theo: lát class 5 × khoảng cách và class 5 × số điểm.

Các lát gần như không đổi: 0–10 m, ≥ 50 m, class 2, class 3, < 8 điểm, gần khoảng đứt so với xa khoảng đứt.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

- **< 8 điểm LiDAR**: 8,2% (73/888) → 8,0% (71/888). Hộp nhãn có rất ít điểm LiDAR thì gần như không được phát hiện ở cả hai bản. Đây là ứng viên cho nguyên nhân cảm biến hoặc nhãn (SNS/LBL), chưa kết luận: cần xem từng episode trong error_triage.html.
- **≥ 50 m**: 74,5% → 74,4%, thấp như nhau ở cả hai bản.
- **Cuối sequence (frame 40–59)**: 76,9% → 74,6%, do các đoạn sequence_01 cuối, sequence_03 giữa/cuối, sequence_04 đầu/giữa và sequence_05 cuối thấp từ v1.

Các nhận xét trên là giả thuyết từ số tổng hợp. Nguyên nhân gốc phải xác định bằng phân loại episode (MDL/LBL/SNS/PRC) có bằng chứng số.

## Recall có trọng số theo class (nháp, chờ nhóm chốt lý do)

Trọng số dương dùng tạm theo ví dụ trong mục T6 của guide: class 4–5 = 2, class 1–3 = 1. Áp dụng cùng trọng số và cùng cách khớp cho v1 và v2. Mẫu số = tổng trọng số của mọi hộp nhãn = 6.816 + 1.320 + 522 = 8.658.

| Bản | Recall thường | Recall có trọng số | IDSW (báo riêng) |
| --- | --- | --- | --- |
| v1 | 83,4% (5.683/6.816) | 83,5% (7.231/8.658) | 49 |
| v2 | 79,8% (5.438/6.816) | 78,1% (6.762/8.658) | 94 |

Với trọng số này, recall có trọng số giảm 5,4 điểm, nhiều hơn recall thường (3,6 điểm), vì phần lớn hộp bị mất là class 5. Lý do chọn trọng số: [điền — nhóm xác nhận theo mức độ nghiêm trọng của từng class; bảng tên class Ngày 24 chưa có, chưa gán ý nghĩa cho class số].
