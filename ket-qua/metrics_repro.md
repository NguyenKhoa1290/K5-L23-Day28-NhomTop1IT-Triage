# Tái lập số liệu — Nhóm Top1IT (mã 168)

Người thực hiện: Phạm Văn Hùng — 2A202603161 (Trưởng đánh giá), có hỗ trợ AI khi chạy lệnh và lập bảng. Ngày chạy: 15/12/2026.
Nguồn: `student_pack/` (đã qua `python check_setup.py` → "Sẵn sàng."), số công bố lấy từ `student_pack/model_report.json`.

Lệnh đã chạy (dán nguyên văn, chạy từ gốc repo):

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
```

Đầu ra:

```
Phiên bản v1, BEV IoU >= 0.3
sequence          GT   Pred     TP   Recall     Prec  IDSW  Frag
sequence_01     1662   1450   1431    86.1%    98.7%    18    57
sequence_02     1079    987    987    91.5%   100.0%     0    26
sequence_03     1155   1006    869    75.2%    86.4%    12    33
sequence_04     1422   1125   1110    78.1%    98.7%    10    50
sequence_05     1498   1301   1286    85.8%    98.8%     9    41
GỘP             6816   5869   5683    83.4%    96.8%    49   207

Phiên bản v2, BEV IoU >= 0.3
sequence          GT   Pred     TP   Recall     Prec  IDSW  Frag
sequence_01     1662   1378   1350    81.2%    98.0%    25    62
sequence_02     1079    941    931    86.3%    98.9%    11    32
sequence_03     1155    969    825    71.4%    85.1%    22    34
sequence_04     1422   1099   1071    75.3%    97.5%    20    54
sequence_05     1498   1286   1261    84.2%    98.1%    16    43
GỘP             6816   5673   5438    79.8%    95.9%    94   225
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0 | 5.683 / 6.816 | Khớp (công bố 0,8338) |
| Recall | v2 | 79,8% | 79,8% | 0 | 5.438 / 6.816 | Khớp (công bố 0,7978) |
| Precision | v1 | 96,8% | 96,8% | 0 | 5.683 / 5.869 | Khớp (công bố 0,9683) |
| Precision | v2 | 95,9% | 95,9% | 0 | 5.438 / 5.673 | Khớp (công bố 0,9586) |
| IDSW | v1 | 49 | 49 | 0 | 49 sự kiện | Đếm trên mỗi track nhãn: pred ID của lần khớp khác pred ID của lần khớp gần nhất trước đó |
| IDSW | v2 | 94 | 94 | 0 | 94 sự kiện | Như trên |
| Frag | v1 | 207 | 207 | 0 | 207 sự kiện | Trên mỗi track nhãn: (số đoạn frame được khớp liên tiếp) − 1, cộng qua các track |
| Frag | v2 | 225 | 225 | 0 | 225 sự kiện | Như trên |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. Cùng mẫu số 6.816 hộp nhãn cho hai bản. Từ v1 sang v2: TP giảm 245 hộp (5.683 → 5.438), IDSW tăng 45 (49 → 94), Frag tăng 18 (207 → 225).

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1.662 | 1.450 | 1.431 | 86,1% (1.431/1.662) | 98,7% (1.431/1.450) | 18 | 57 |
| sequence_02 | 1.079 | 987 | 987 | 91,5% (987/1.079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1.155 | 1.006 | 869 | 75,2% (869/1.155) | 86,4% (869/1.006) | 12 | 33 |
| sequence_04 | 1.422 | 1.125 | 1.110 | 78,1% (1.110/1.422) | 98,7% (1.110/1.125) | 10 | 50 |
| sequence_05 | 1.498 | 1.301 | 1.286 | 85,8% (1.286/1.498) | 98,8% (1.286/1.301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1.662 | 1.378 | 1.350 | 81,2% (1.350/1.662) | 98,0% (1.350/1.378) | 25 | 62 |
| sequence_02 | 1.079 | 941 | 931 | 86,3% (931/1.079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1.155 | 969 | 825 | 71,4% (825/1.155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1.422 | 1.099 | 1.071 | 75,3% (1.071/1.422) | 97,5% (1.071/1.099) | 20 | 54 |
| sequence_05 | 1.498 | 1.286 | 1.261 | 84,2% (1.261/1.498) | 98,1% (1.261/1.286) | 16 | 43 |

Số theo sequence của cả hai bản cũng khớp `per_sequence` trong `model_report.json`. Lưu ý làm tròn: thẻ 1 của error_triage.html hiển thị sequence_05 v1 là 85,9% / 98,9%, vì làm tròn lại số công bố 0,8585 / 0,9885; tính từ số đếm thì 1.286/1.498 = 85,85% → 85,8% và 1.286/1.301 = 98,85% → 98,8%. Số đếm TP/GT/Pred giống nhau, chênh lệch chỉ do làm tròn hai lần. Recall v2 thấp hơn v1 ở cả 5 sequence; sequence_03 thấp nhất ở cả hai bản (75,2% → 71,4%) và có precision thấp nhất (86,4% → 85,1%).

## Giao thức đã kiểm

- Ngưỡng IoU: BEV IoU ≥ 0,3 (mặc định `--iou 0.3`, trùng `protocol.iou_bev` trong model_report.json).
- Cách khớp: tham lam theo IoU giảm dần trong từng frame, mỗi hộp nhãn/dự đoán khớp tối đa một lần (`evalkit/core.py`, `match_boxes`).
- Có xét class không: không (class-agnostic, trùng `protocol.class_agnostic = true`).
- Cách gộp sequence: cộng tử số và mẫu số của 5 sequence rồi mới chia (`summarize`), không lấy trung bình tỉ lệ.
- IDSW: quy tắc mặc định, không bật `--consecutive-idsw`. Phép thử bổ sung: với `--consecutive-idsw` (chỉ đếm khi lần khớp trước ở frame liền kề), IDSW gộp v1 = 27, v2 = 51; số công bố 49/94 chỉ khớp với quy tắc mặc định.
- Nếu có số không khớp công bố: không có — mọi số gộp và theo sequence khớp chính xác ở giao thức mặc định.
- Phép thử ngưỡng IoU (`python -m evalkit --metrics all --v1 --iou 0.5` và `python -m evalkit --metrics all --iou 0.5`): recall v1 82,1% (5.598/6.816), v2 78,6% (5.359/6.816), giảm 3,5 điểm (−239 TP) so với 3,6 điểm (−245 TP) ở IoU 0,3; precision 95,4% (5.598/5.869) → 94,5% (5.359/5.673); IDSW 48 → 92; Frag 221 → 233. Mức suy giảm v1 → v2 gần như không đổi khi siết ngưỡng, nên không phải hệ quả của việc chọn IoU 0,3.
