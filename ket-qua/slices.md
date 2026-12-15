# Cắt lát — Nhóm Top1IT (mã 168)

Người thực hiện: Phạm Văn Hùng — 2A202603161, có hỗ trợ AI khi viết script và lập bảng. Ngày chạy: 15/12/2026.

Phương pháp: dùng `evalkit.load_seq` và `evalkit.match_all` (BEV IoU ≥ 0,3, khớp tham lam, không xét class) như ví dụ mục 5 của `docs/lab-day28.html`. Một hộp nhãn được tính vào tử số khi `lab_match >= 0`. Mỗi lát dùng **cùng tập hộp nhãn** (6.816 hộp của 5 sequence) cho v1 và v2; chỉ thay tệp dự đoán. Tử số/mẫu số cộng qua 5 sequence rồi mới chia. Không có lát nào có mẫu số dưới 30.

Định nghĩa cột:
- Khoảng cách: `hypot(x, y)` của tâm hộp nhãn trong hệ LiDAR của frame.
- Số điểm LiDAR: cột `n_points` của dòng `src=label` trong `support.csv`, ghép theo frame và track_id (6.816/6.816 hộp có dòng support).
- Vị trí: frame 0–19 / 20–39 / 40–59 (mỗi sequence có 60 frame).
- Khoảng đứt: frame k có `ego.T[k] = null` (k ≥ 1); "gần khoảng đứt" = |frame − k| ≤ 2 với k gần nhất.
- Tên class: theo quy ước **tạm** được nhóm trưởng cho phép ngày 15/12/2026 ([docs/class_reference.md](../docs/class_reference.md)), chưa phải class map chính thức. Mọi số liệu tính theo mã `cls` gốc; nếu bảng chính thức khác thì chỉ đổi tên hiển thị, trừ phần lý do chọn trọng số.
- **Lưu ý về ánh xạ class 4/5:** kích thước trung vị của hộp nhãn (toàn bộ 5 sequence) là class 4: 2,3×0,8×1,4 m (n = 1.320) và class 5: 0,8×0,8×1,7 m (n = 522). Hình dạng class 4 giống xe hai bánh, class 5 giống người đi bộ, tức ngược với quy ước tạm (4 Pedestrian, 5 Cyclist). Tài liệu Ngày 24 cũng liệt kê hai lớp này theo thứ tự khác nhau. Nhóm trưởng cần xác nhận lại; số liệu và trọng số (4–5 = 2) không đổi, chỉ đổi tên hiển thị.

## Bảng chính

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Khoảng cách 0–10 m | khoảng cách BEV tâm hộp nhãn < 10 m | 92,3% (492/533) | 91,2% (486/533) | Gần như không đổi (−6 hộp) |
| Khoảng cách 10–20 m | 10 ≤ d < 20 m | 89,2% (1.044/1.171) | 80,8% (946/1.171) | Giảm mạnh nhất theo khoảng cách (−98 hộp) |
| Khoảng cách 20–30 m | 20 ≤ d < 30 m | 84,8% (1.077/1.270) | 79,1% (1.004/1.270) | −73 hộp |
| Khoảng cách 30–50 m | 30 ≤ d < 50 m | 83,2% (1.985/2.386) | 80,4% (1.919/2.386) | −66 hộp |
| Khoảng cách ≥ 50 m | d ≥ 50 m | 74,5% (1.085/1.456) | 74,4% (1.083/1.456) | Thấp ở cả hai bản, gần như không đổi |
| Class 1 (tạm quy ước: Car) | `cls = 1` | 82,8% (3.808/4.597) | 82,4% (3.787/4.597) | −21 hộp |
| Class 2 (tạm quy ước: Truck) | `cls = 2` | 91,0% (202/222) | 91,0% (202/222) | Không đổi |
| Class 3 (tạm quy ước: Bus) | `cls = 3` | 80,6% (125/155) | 80,6% (125/155) | Không đổi |
| Class 4 (tạm quy ước: Pedestrian) | `cls = 4` | 83,9% (1.107/1.320) | 82,8% (1.093/1.320) | −14 hộp |
| **Class 5 (tạm quy ước: Cyclist)** | `cls = 5` | **84,5% (441/522)** | **44,3% (231/522)** | **Giảm 40,2 điểm (−210 hộp); giảm ở cả 5 sequence** |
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

## Kiểm lệch frame giữa nhãn và dự đoán (đo lại cùng frame, theo decision.md)

Phép đo: với mỗi frame f, khớp dự đoán của frame f lần lượt với nhãn của frame f−1, f và f+1 (cùng `match_boxes`, BEV IoU ≥ 0,3); đánh dấu frame khi số cặp khớp với nhãn frame lân cận nhiều hơn với nhãn cùng frame. Chạy cho cả 5 sequence, cả v1 và v2.

- **Chỉ sequence_03, frame 23–30 (8 frame)** bị lệch, và lệch đúng +1 frame: dự đoán ở frame f khớp nhãn frame f−1. Ví dụ f23: v1 31 cặp với nhãn f22 so với 1 cặp cùng frame (v2: 30 so với 1); f30: 6 so với 1. sequence_01, 02, 04, 05: 0 frame lệch ở cả hai bản.
- Khoảng lệch bắt đầu 2 frame sau khoảng đứt f21 (2.000 ms) của sequence_03.
- Trong f23–30 có 83 hộp nhãn; khớp cùng frame chỉ 7/83 ở **cả v1 và v2**. Nếu ghép dự đoán frame f với nhãn frame f−1 thì khớp 99/107 (v1) và 98/107 (v2) hộp nhãn của f22–29. 57/83 hộp nhãn f23–30 có 0 điểm LiDAR, phù hợp với nhãn đặt sai thời điểm.
- Liên hệ với các lát ở trên: lát "gần khoảng đứt" chỉ lấy ±2 frame quanh frame sau khoảng đứt, nên chỉ chứa 24/83 hộp của đoạn lệch f23–30; kết luận "khoảng đứt không giải thích phần giảm" vẫn đúng cho v1 → v2 nhưng lát đó không đo được tác động của đoạn lệch. Lát "< 8 điểm LiDAR" có 64/888 hộp nằm trong đoạn lệch (57 hộp 0 điểm), nên nguyên nhân khả dĩ của lát này gồm cả PRC (nhãn sai thời điểm), không chỉ SNS/LBL.
- Hệ quả: khoảng lệch làm khoảng 76 hộp nhãn bị tính là miss ở **cả hai bản như nhau**, nên kéo recall tuyệt đối của sequence_03 xuống nhưng không đóng góp vào phần giảm v1 → v2 (cùng 7/83 TP ở hai bản). Không tự dịch nhãn để tính lại recall chính thức; cần đầu mối dữ liệu kiểm timestamp/ghép khung sau gap rồi chạy lại cả v1/v2.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

**Class 5**: 84,5% (441/522) → 44,3% (231/522), mất 210 hộp. Đây là 210/245 hộp v1 khớp mà v2 không khớp, và mức giảm xuất hiện ở cả 5 sequence. Khi bỏ class 5, recall chỉ đổi từ 83,3% (5.242/6.294) xuống 82,7% (5.207/6.294). Lát này làm thay đổi kết luận: phần giảm recall gộp (83,4% → 79,8%) tập trung ở một class chứ không giảm đều. Theo quy ước tạm, class 5 là Cyclist. Model report ghi "v2 ổn định hơn ở xe lớn"; với cùng quy ước, class 2 (tạm: Truck) giữ 202/222 và class 3 (tạm: Bus) giữ 125/155 ở cả hai bản, tức không đổi chứ không tốt hơn, trong khi class 5 giảm mạnh. Nhận định này phụ thuộc ánh xạ tạm.

Theo khoảng cách, 10–20 m giảm nhiều nhất (−98 hộp). Theo số điểm, 30–99 điểm giảm nhiều nhất (−123 hộp). Tách theo class 5 để kiểm phần giảm này có trùng class 5 không (cột "mất" = số hộp v1 khớp mà v2 không khớp):

| Lát con | Class 5: v1 → v2 (a/b) | Mất | Class khác 5: v1 → v2 (a/b) | Mất |
| --- | --- | --- | --- | --- |
| 0–10 m | 13/14 → 13/14 (ít mẫu) | 0 | 479/519 → 473/519 | 6 |
| 10–20 m | 108/118 → 22/118 | 86 | 936/1.053 → 924/1.053 | 12 |
| 20–30 m | 88/97 → 19/97 | 69 | 989/1.173 → 985/1.173 | 4 |
| 30–50 m | 191/218 → 136/218 | 55 | 1.794/2.168 → 1.783/2.168 | 11 |
| ≥ 50 m | 41/75 → 41/75 | 0 | 1.044/1.381 → 1.042/1.381 | 2 |
| < 8 điểm | 8/64 → 6/64 | 2 | 65/824 → 65/824 | 0 |
| 8–29 điểm | 220/236 → 168/236 | 52 | 1.417/1.528 → 1.408/1.528 | 9 |
| 30–99 điểm | 153/160 → 36/160 | 117 | 1.462/1.572 → 1.456/1.572 | 6 |
| ≥ 100 điểm | 60/62 → 21/62 | 39 | 2.298/2.370 → 2.278/2.370 | 20 |

Phần giảm ở 10–20 m, 20–30 m và 30–99 điểm gần như toàn bộ là class 5: cả 210/210 hộp class 5 bị mất nằm ở 10–50 m, và 156/210 hộp có từ 30 điểm LiDAR trở lên. Với các class khác, mọi lát con đổi không quá 20 hộp. Hộp class 5 bị mất phần lớn có đủ điểm LiDAR và ở cự ly trung bình, nên giả thuyết cảm biến (thiếu điểm, quá xa) khó giải thích phần giảm này. Giả thuyết mô hình (MDL) được ưu tiên kiểm, nhưng vẫn phải xác nhận bằng episode: xem dự đoán v2 bị thiếu hẳn, lệch hộp (IoU < 0,3) hay đổi class tại các frame đó.

Các lát gần như không đổi: 0–10 m, ≥ 50 m, class 2, class 3, < 8 điểm, gần khoảng đứt so với xa khoảng đứt.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

- **< 8 điểm LiDAR**: 8,2% (73/888) → 8,0% (71/888). Hộp nhãn có rất ít điểm LiDAR thì gần như không được phát hiện ở cả hai bản. Đây là ứng viên cho nguyên nhân cảm biến, nhãn hoặc quy trình (SNS/LBL/PRC; 64/888 hộp nằm trong đoạn lệch frame seq03 f23–30), chưa kết luận: cần xem từng episode trong error_triage.html.
- **≥ 50 m**: 74,5% → 74,4%, thấp như nhau ở cả hai bản.
- **Cuối sequence (frame 40–59)**: 76,9% → 74,6%, chủ yếu do sequence_03 (230/360 → 228/360) và sequence_05 (206/312 → 205/312) thấp từ v1.

Các nhận xét trên là giả thuyết từ số tổng hợp. Nguyên nhân gốc phải xác định bằng phân loại episode (MDL/LBL/SNS/PRC) có bằng chứng số.

## Recall có trọng số theo class

Trọng số dương: class 4 (tạm: Pedestrian) và class 5 (tạm: Cyclist) = 2; class 1–3 (tạm: Car, Truck, Bus) = 1. Mức này trùng ví dụ trong mục T6 của guide. Áp dụng cùng trọng số và cùng cách khớp cho v1 và v2. Mẫu số = tổng trọng số của mọi hộp nhãn = 6.816 + 1.320 + 522 = 8.658.

| Bản | Recall thường | Recall có trọng số | IDSW (báo riêng) |
| --- | --- | --- | --- |
| v1 | 83,4% (5.683/6.816) | 83,5% (7.231/8.658) | 49 |
| v2 | 79,8% (5.438/6.816) | 78,1% (6.762/8.658) | 94 |

Với trọng số này, recall có trọng số giảm 5,4 điểm, nhiều hơn recall thường (3,6 điểm), vì phần lớn hộp bị mất là class 5. Lý do chọn trọng số: người đi bộ và người đi xe hai bánh là người tham gia giao thông dễ bị tổn thương, không có khung xe bảo vệ; bỏ sót họ có hậu quả nặng hơn bỏ sót xe con/xe tải/xe buýt, nên mỗi hộp được tính gấp đôi. Lý do này dựa trên quy ước class **tạm**; nếu bảng chính thức gán mã 4–5 cho loại khác thì phải chọn lại trọng số và tính lại bảng này. Mức 2:1 là lựa chọn của nhóm, chưa hiệu chỉnh theo dữ liệu tai nạn.
