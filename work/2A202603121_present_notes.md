# Ghi chú trình bày Slide 4 — Trịnh Xuân Toàn, 2A202603121

Mã nhóm **168**. Phần nói dự kiến **~40–45 giây** ở nửa sau **Slide 4** (`3:15–4:45`, tiếp lời Lượng về triage và chuyển sang Thắng ở Slide 5). Bản chuẩn bị có hỗ trợ AI từ số liệu đã kiểm chứng tại [fixes.csv](../ket-qua/fixes.csv), [2A202603121_fixes_rationale.md](2A202603121_fixes_rationale.md) và [2A202603168_fixes_review.md](2A202603168_fixes_review.md); Toàn tự rà và trình bày.

## Lời thoại đọc trực tiếp (~40 giây)

> “Tiếp theo phần phân loại của Lượng, về sửa nhãn ở chặng T5, nhóm thực hiện **29 trên tối đa 30 thao tác** trong `ket-qua/fixes.csv`, gồm **10 `delete_label`, 10 `merge`, 4 `split` và 5 `set_class`**. Toàn bộ 29 dòng đã được kiểm tuần tự theo đúng `checkFixRows` của công cụ với **0 lỗi** và đã được nhóm trưởng kiểm độc lập.
>
> Mọi thao tác đều dựa trên điểm LiDAR và tính tự nhất quán của nhãn, **không sửa để khớp dự đoán**: `11` thao tác xử lý trực tiếp các lỗi nhãn từ mẫu 40 như tách track, 2 đoạn trùng hộp với IoU `0,91–0,96` và 2 cặp tráo ID nhãn; `18` thao tác còn lại xử lý các lỗi tự nhất quán rõ rệt trên 5 sequence gồm 8 track rỗng điểm ở vùng còn LiDAR lân cận, 5 cặp đứt 1 frame bù ego `0,08–0,69 m` và 5 track nhảy class ở 1–2 frame lẻ — dự kiến xóa `52` hộp và chuẩn hóa `6` frame.
>
> Nhóm chủ động giữ ngoài `fixes.csv` 1 ca `0` điểm nghi mất điểm vùng cảm biến (`seq05 L1488`), 1 ca lệch class chưa đủ ảnh/class map (`#13`) và 3 ca thiếu nhãn vật thể thật (`#26, #33, #34`) do schema không có thao tác thêm hộp. Mức cải thiện chất lượng nhãn hiện chờ kết quả chấm từ coach. Xin chuyển sang Thắng trình bày Slide 5 về quyết định và điều kiện.”

## Câu hỏi chất vấn 2 phút (căn cứ trả lời nhanh)

| Câu hỏi chất vấn | Căn cứ trả lời ngắn gọn (có số) |
| --- | --- |
| **1. Vì sao chỉ dùng 29/30 thao tác mà bỏ dòng 20 (`seq05 L1488`)?** | `L1488` (`f=39–46`) có `0` điểm nhưng kiểm BEV cho thấy cả bán kính `10 m` và cung `±15°` xung quanh đều `0` điểm, các nhãn lân cận trong `15 m` cũng về `0` điểm (`2/2` tới `4/4`). Đây là dấu hiệu mất điểm theo vùng (`SNS`), chưa đủ chứng cứ kết luận nhãn ma nên nhóm chủ động bỏ thay vì cố dùng đủ 30 thao tác. |
| **2. Vì sao không sửa `#13 (01-cls-L1116-0)` từ `cls=2` sang `cls=1` khi cả `v1` và `v2` đều đoán `1`?** | Đồng thuận giữa `v1` và `v2` không phải nhãn chuẩn. Hiện chưa có bảng class chính thức Ngày 24 và ảnh camera nên nhóm không tự đổi `2→1` để khớp dự đoán. |
| **3. Vì sao `#26`, `#33`, `#34` được gán `LBL` nhưng không có trong `fixes.csv`?** | Cả 3 đều là thiếu nhãn vật thể thật (có từ `14` tới `5.043` điểm LiDAR), nhưng schema `fixes.csv` chỉ có 6 thao tác (`delete_label, set_size, set_yaw, set_class, merge, split`), không có thao tác thêm hộp mới. Nhóm đưa vào khuyến nghị rà soát bộ nhãn trong báo cáo. |
| **4. Kiểm tra ID sau `split` và `merge` thế nào để không lỗi dòng sau?** | Trong `error_triage.html`, lệnh `split` ở dòng thứ `k` (1-based) sinh ID mới `30000 + k`. Hai cặp tráo ID `#14/#22` (dòng `4–7`, ID mới `30004/30005`) và `#23` (dòng `8–11`, ID mới `30008/30009`) đều đứng trước dòng 20 nên khi bỏ dòng 20 không bị lệch ID; đã chạy lại `checkFixRows` đạt `29/29` hợp lệ, `0` lỗi. |
| **5. Vì sao `0` điểm ở 8 track dòng 12–19 lại xóa, còn `L1488` thì không?** | 8 track dòng 12–19 (`12,1–24,4 m`) đều `0` điểm suốt 100% vòng đời (`5` frame) trong khi cung góc/vùng lân cận BEV vẫn còn điểm LiDAR bình thường, khác với `L1488` mất điểm cả vùng `±15°` và các nhãn xung quanh. |
