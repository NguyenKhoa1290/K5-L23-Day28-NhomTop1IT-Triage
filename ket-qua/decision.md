# Quyết định — Nhóm Top1IT (mã 168)

> Bản khung chờ hoàn tất T4 hợp nhất (`ket-qua/triage.json` 40/40 từ Lượng) và kiểm độc lập T5 (`ket-qua/fixes.csv`) trước phút 135. Chưa chốt quyết định cuối.

Release = đủ tốt để dùng tiếp; Hold = chưa đủ bằng chứng, nêu phép đo cần làm; Rework = lỗi đã xác nhận, nêu phần phải làm lại và ai làm.

| Đối tượng (bản mô hình / sequence) | Quyết định | Lý do (kèm số liệu) | Điều kiện / việc cần làm |
| --- | --- | --- | --- |
| Mô hình v2 (detector + tracker) | [chờ chốt T4/T5] | T2/T3 đã đo: recall gộp giảm 83,4% → 79,8% (−3,6 điểm, −245 TP), tập trung mạnh ở class 5: 84,5% (441/522) → 44,3% (231/522) (−210/245 hộp, 156/210 có ≥ 30 điểm LiDAR); recall có trọng số giảm 83,5% → 78,1% (−5,4 điểm); IDSW tăng 49 → 94 (+45). Còn chờ phân bố `MDL` trên mẫu 40/40 (`ket-qua/triage.json`). | [chờ T4/T5 để chốt ngưỡng đạt lại class 5, IDSW, người phụ trách và phép đo xác nhận] |
| Bộ nhãn (5 sequence) | [chờ chốt T4/T5] | Đã có bản [fixes.csv](fixes.csv) `30/30` thao tác (`11 delete_label`, `10 merge`, `4 split`, `5 set_class`) theo LiDAR và tự nhất quán nhãn ([căn cứ sửa](../work/2A202603121_fixes_rationale.md)); còn 3 trường hợp thiếu nhãn vật thể thật (`#26, #33, #34`) không có thao tác `add_label` và 1 ca class (`#13`) thiếu bảng class chính thức/ảnh. Chờ tỉ lệ `LBL` cuối trong `ket-qua/triage.json`, kiểm độc lập của Khoa và kết quả khôi phục nhãn từ coach (`[chưa có]`). | [chờ Khoa kiểm `fixes.csv` mốc `fixes-d28`, chốt tỉ lệ `LBL` 40/40 và đề xuất bổ sung nhãn còn thiếu] |
| Quy trình đồng bộ & dữ liệu cảm biến (`sequence_03`, `sequence_04`) | [chờ chốt T4] | T3 ghi nhận 12 khoảng đứt `ego.T = null` và lát `< 8` điểm LiDAR có recall 8,2% → 8,0% (73/888 → 71/888). Chờ thống kê đủ `PRC` và `SNS` trên 40/40 episode trong `ket-qua/triage.json` để xác nhận phạm vi lệch khung và vùng mất điểm LiDAR. | [chờ T4 để chốt kiểm tra đồng bộ frame sau gap và kiểm định cảm biến LiDAR theo cung góc] |
