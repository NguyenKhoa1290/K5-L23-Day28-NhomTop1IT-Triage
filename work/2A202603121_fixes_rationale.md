# Căn cứ sửa nhãn (`ket-qua/fixes.csv`) — Trịnh Xuân Toàn (2A202603121)

- **Người lập:** Trịnh Xuân Toàn (Trưởng sửa nhãn) · **Nhóm:** Top1IT · **Mã nhóm:** `168`.
- **Tổng số thao tác:** **30 / 30** (`11 delete_label`, `10 merge`, `4 split`, `5 set_class`).
- **Kiểm chứng định dạng & ID tuần tự:** Đã kiểm từ trên xuống theo đúng hàm `checkFixRows` của `error_triage.html` (`SPLIT_ID_BASE = 30000 + STT_dòng`), kết quả **30/30 dòng hợp lệ, 0 lỗi**, không chồng lấn frame sau `merge`, không trỏ nhầm ID sau `split`.
- **Nguyên tắc:** Mọi thao tác dựa trên số điểm LiDAR (`support.csv`) và tính tự nhất quán hình học/class/quỹ đạo của nhãn (`labels.csv`, `ego.json`), **không** sửa nhãn để khớp dự đoán. Quy ước tên class là tạm thời theo `docs/class_reference.md`; không đưa các trường hợp chưa đủ chứng cứ vào `fixes.csv`.

## 1. Thao tác từ các ứng viên `LBL` trong mẫu 40 của nhóm (dòng 1–11)

| Dòng | Thao tác | Nguồn ứng viên | Căn cứ định lượng (LiDAR & tính nhất quán nhãn) |
| ---: | --- | --- | --- |
| 1 | `merge,sequence_01,1225,1233` | Hùng `#03` | `L1225` (`f=18–19`) nối liền `L1233` (`f=20–21`), cùng `cls=1`, không chồng lấn frame. |
| 2 | `delete_label,sequence_01,1385,48,55` | Hùng `#04` | Nhãn trùng chồng khít lên `L1404` (`cls=2`, `4.03×2.07×2.20 m`, `152–161` điểm, ổn định `f=48–59`) với BEV IoU `0.923–0.960` suốt `f=48–55`, sau đó `L1385` nhảy `3.2 m` ở `f=56`. |
| 3 | `delete_label,sequence_01,1434,56,59` | Lượng `#24` | Nhãn trùng chồng khít lên chính `L1404` (`cls=2`) với BEV IoU `0.908–0.935` sau khi `L1434` nhảy `4.3 m` ở `f=56`. |
| 4–7 | `split 1329 @ 38` (`30004`), `split 1324 @ 38` (`30005`), `merge 1329+30005`, `merge 1324+30004` | Khoa `#14` & Lượng `#22` | Tráo ID nhãn `L1329↔L1324` tại `f=38` (`sequence_01`): giữ ID cũ gây bước nhảy `7.57 m` sau bù ego (residual `4.11 m / 3.61 m`), nối chéo giảm residual còn `0.264 m / 0.237 m`. |
| 8–11 | `split 1427 @ 33` (`30008`), `split 1423 @ 33` (`30009`), `merge 1427+30009`, `merge 1423+30008` | Lượng `#23` | Tráo ID nhãn `L1427↔L1423` tại `f=33` (`sequence_05`): `L1427` nhảy ngang làn `4.09 m` (`-4.37 → -8.46 m`), `L1423` nhảy ngược `+3.80 m`. |

## 2. Thao tác từ kiểm tra tự nhất quán toàn bộ 5 sequence (dòng 12–30)

- **Dòng 12–20 (`9 delete_label`, xóa 48 hộp rỗng điểm):** Các track `cls=1` có **0 điểm LiDAR suốt 100% vòng đời (`5–8` frame liên tiếp)** ở khoảng cách gần (`12.1–32.5 m`), nằm ngoài vùng mất điểm cung góc `f=19–24` của `sequence_04`: `seq04: 1347 (12.1m), 1201 (15.1m), 1365 (24.4m)`; `seq05: 1223 (17.5m), 1215 (19.8m), 1582 (23.7m), 1488 (32.5m, 8 frame)`; `seq01: 1174 (20.4m), 1414 (21.3m, đứng yên dxy=0)`.
- **Dòng 21–25 (`5 merge`, gộp track đứt 1 frame):** 5 cặp track cùng class, không chồng lấn frame, sai số vị trí sau bù ego chỉ **`0.08–0.69 m`** và kích thước trung vị `l, w, h` khớp nhau: `seq02: 1172+1212 (0.08 m, 17f)`, `seq02: 1198+1217 (0.40 m, 11f)`, `seq04: 1251+1260 (0.69 m, 9f)`, `seq05: 1498+1523 (0.17 m, 5f)`, `seq05: 1525+1548 (0.11 m, 4f)`.
- **Dòng 26–30 (`5 set_class`, sửa frame nhảy class lẻ trên cùng track):** 5 track tự đổi class ở 1–2 frame lẻ so với class đa số và kích thước của chính track đó: `seq01: 1182` (`19×cls3`, `1×cls2`, dài `12.49 m`), `seq01: 1101` (`6×cls3`, `1×cls2`, dài `12.57 m`), `seq03: 1130` (`14×cls1`, `2×cls2`, `4.02×1.76×1.77 m`), `seq05: 1187` (`4×cls1`, `1×cls3`, `4.52×1.96×1.61 m`), `seq01: 1339` (`9×cls2`, `1×cls1`, `4.56×2.02×2.16 m`).

## 3. Các trường hợp giữ ngoài `fixes.csv` (ghi vào báo cáo Thắng)
- **`#13 01-cls-L1116-0`:** Nhãn giữ `cls=2` cả 10 frame, v1/v2 đều `cls=1`; chưa có bảng class chính thức và ảnh camera nên theo thống nhất với Khoa **không** tự `set_class 2→1` để khớp dự đoán.
- **`#26 01-fp-P20206-33`, `#33 04-fp-P20155-21`, `#34 05-fp-P20034-7`:** Các trường hợp thiếu nhãn vật thể thật (`LBL`), nhưng schema `fixes.csv` chỉ có 6 thao tác (`delete_label, set_size, set_yaw, set_class, merge, split`), không có thao tác thêm hộp mới.
- **Mức cải thiện chất lượng nhãn từ coach:** `[chưa có]` (chỉ điền sau khi coach chấm mốc `fixes-d28`).

## 4. Ghi chú trình bày & trả lời chất vấn (Slide 4 — phần sửa nhãn)
- **Tóm tắt 20 giây cho Slide 4:** `ket-qua/fixes.csv` dùng đủ **30/30** thao tác (`11 delete_label`, `10 merge`, `4 split`, `5 set_class`), `0` lỗi khi kiểm tuần tự theo đúng `checkFixRows` của `error_triage.html` (`SPLIT_ID_BASE = 30000 + dòng`). Trong đó `11` thao tác xử lý trực tiếp các ứng viên `LBL` từ mẫu 40 (`#03`, `#04`, `#14/#22`, `#23`, `#24`), `19` thao tác còn lại xử lý các lỗi tự nhất quán rõ rệt trên 5 sequence (`9` track `0` điểm LiDAR ở `12,1–32,5 m`, `5` cặp đứt 1 frame bù ego `0,08–0,69 m`, `5` track tự nhảy class ở `1–2` frame lẻ).
- **Câu hỏi chất vấn 1 — Tại sao không sửa `#13 (01-cls-L1116-0)` từ `cls=2` sang `cls=1`?** Vì chưa có bảng class chính thức Ngày 24 và ảnh camera; chỉ dựa vào đồng thuận của `v1`/`v2` là vi phạm nguyên tắc không sửa nhãn để khớp dự đoán.
- **Câu hỏi chất vấn 2 — Tại sao `#26`, `#33`, `#34` là `LBL` nhưng không có trong `fixes.csv`?** Cả 3 đều là thiếu nhãn vật thể thật (`14–5.043` điểm LiDAR), nhưng schema `fixes.csv` chỉ hỗ trợ 6 thao tác (`delete_label, set_size, set_yaw, set_class, merge, split`), không có thao tác thêm hộp mới; nhóm đưa vào khuyến nghị rà soát nhãn trong báo cáo.
- **Câu hỏi chất vấn 3 — Kiểm ID sau `split`/`merge` thế nào?** Mỗi lệnh `split` ở dòng `k` (1-based) sinh ID mới `30000 + k`; hai cặp tráo ID `#14/#22` (dòng `4–7`, tạo `30004/30005`) và `#23` (dòng `8–11`, tạo `30008/30009`) đã kiểm không chồng lấn frame và không ảnh hưởng các dòng sau.
