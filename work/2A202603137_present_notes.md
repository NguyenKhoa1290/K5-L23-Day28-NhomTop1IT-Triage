# Ghi chú trình bày & chất vấn — Lê Đức Lượng, 2A202603137

- **Vai trò:** Trưởng phân loại · **Nhóm:** Top1IT · **Mã nhóm:** **168**.
- **Lưu ý trung thực:** Bản chuẩn bị có hỗ trợ AI tổng hợp từ dữ liệu đã kiểm chứng; Lê Đức Lượng rà lại, tập nói và tự trình bày trong buổi lab. Không thay thế việc nộp bài hay exit ticket cá nhân.
- **Nguồn số liệu:** [ket-qua/sample40.json](../ket-qua/sample40.json), [ket-qua/triage.json](../ket-qua/triage.json), [ket-qua/slices.md](../ket-qua/slices.md), [ket-qua/fixes.csv](../ket-qua/fixes.csv) và [work/2A202603137_triage_handoff.md](2A202603137_triage_handoff.md).

## Phần trình bày dự kiến — Slide 4: Kết quả phân loại 40 episode (~60–75 giây)

> “Trên mẫu cố định **40/1.009 episode** theo mã nhóm **168** (`v2`, BEV IoU ≥ 0,3, khớp 40/40 giữa `evalkit` và `error_triage.html`), cả 5 thành viên mỗi người phân loại 8 episode và phản biện chéo 5 episode, đạt đồng thuận 5/5 ở cả 5 cặp phản biện. Kết quả phân bố 40/40 có bằng chứng số: **MDL chiếm 17/40 (42,5%)**, **LBL 10/40 (25,0%, gồm 1 mã tạm)**, **SNS 8/40 (20,0%)**, và **PRC 5/40 (12,5%)**.
>
> Điểm quan trọng là nhóm **không gán hàng loạt theo loại lỗi**: riêng 18 episode `id` tách thành **6 MDL** (bỏ sót class 5 hoặc tráo liên kết riêng v2), **5 LBL** (tráo ID nhãn hoặc trùng hộp), và **7 SNS** (mất điểm LiDAR theo cung góc trên `sequence_03` f=38–50 và `sequence_04` f=10–24 khiến cả v1 lẫn v2 cùng mất dấu). Toàn bộ **5/5 PRC** tập trung ngay sau khoảng đứt `f=21` của `sequence_03` do lệch +1 frame.
>
> Nhóm nêu rõ giới hạn: mẫu 40 chỉ lấy trên v2 và ưu tiên 24/40 episode cấu trúc, nên tỉ lệ này **không trực tiếp phân rã 3,6 điểm giảm recall v1→v2**. Khi đối chiếu cùng hộp/frame hai bản ở cắt lát, `210/245` TP bị mất thuộc class 5 có đủ điểm LiDAR — củng cố lỗi mô hình là nguyên nhân chính gây suy giảm v1→v2, còn lỗi nhãn và đồng bộ làm thấp mặt bằng cả hai bản.”

## Câu hỏi chất vấn cần chuẩn bị (đóng vai đội mô hình)

| Câu hỏi chất vấn | Căn cứ trả lời ngắn gọn (có số liệu) |
| --- | --- |
| 1. Tại sao 18 episode `id` không gán hết cho `MDL`, mà lại có `7 SNS` và `5 LBL`? | Vì mỗi episode đều đối chiếu `v1`, số điểm LiDAR theo cung góc và tính liên tục quỹ đạo nhãn. Ví dụ `#17 (04-id-L1240-25)` tụt `1.761 → 0` điểm trong vùng mất cung góc `+30°..+90°` của `seq_04` (`f=21–24`) nên cả `v1` và `v2` đổi ID giống hệt → `SNS`. Còn `#22 (01-id-L1329-38)` và `#23 (05-id-L1427-33)` có nhãn nhảy `7,57 m` và `4,09 m` ngang làn trong khi cả `v1/v2` bám mượt → `LBL`. |
| 2. Làm sao chứng minh `5/5 PRC` ở `sequence_03` là lệch frame chứ không phải lỗi mô hình hay mất cảm biến? | Kiểm tra khớp chéo frame (`df=+1`): tại `f=22–25`, nhãn `#27 (03-miss-L1266-22)` có IoU `0,00–0,136` ở `df=0` nhưng khớp `P2[f+1]` và `P1[f+1]` với IoU **`0,801–0,935`** cả 4 frame; toàn cảnh `seq_03` `f=22–30` khớp `df=+1` tới `83–100%` (ví dụ `30/35` ở `f=22`, `16/16` ở `f=24`) so với chỉ `0–2` hộp ở `df=0`, xảy ra đồng loạt ở cả `v1` lẫn `v2`. |
| 3. Vì sao kết luận `#20 (01-size-L1182-8)` là `MDL` chứ không phải nhãn vẽ hộp dài quá? | Nhãn `L1182` (class 3) có chiều dài trung bình `12,26 m` khớp trực tiếp chiều dài đám mây điểm LiDAR BEV trong hộp (`11,40–12,73 m`, ví dụ `f=22` có `12.692` điểm phủ `12,11 × 2,80 m`) và khớp `v1` (`11,45–13,07 m`, IoU `0,80–0,95`); riêng `v2` co ngắn còn `7,52 m` (`−39%`) làm IoU tụt còn `0,51–0,63`. |
| 4. Nhóm có `10/40 LBL`, vậy có phải đội mô hình nói đúng khi quy giảm recall v2 cho nhãn? | **Không đủ căn cứ để quy giảm recall v1→v2 cho nhãn.** Thứ nhất, mẫu 40 ưu tiên lỗi cấu trúc trên v2 nên `25% LBL` không phải tỉ trọng trong `−3,59` điểm recall. Thứ hai, lỗi nhãn như trùng hộp (`#04`, `#24`), tách track (`#03`), tráo ID (`#14/#22`, `#23`) hay thiếu nhãn (`#26`, `#33`, `#34`) ảnh hưởng đồng đều lên **cả v1 và v2**, trong khi `245` hộp mất thêm ở v2 (`210` ở class 5) là hộp `v1` khớp mà `v2` bỏ sót trên cùng bộ nhãn. |
| 5. Tại sao có `10 LBL` mà không đưa hết 10 ca vào `ket-qua/fixes.csv`? | `6/10` ca (`#03, #04, #14, #22, #23, #24`) đã có thao tác sửa trực tiếp ở dòng `1–11` của `fixes.csv`. `3/10` ca (`#26, #33, #34`) là thiếu nhãn vật thể thật, schema `fixes.csv` không có thao tác `add_label` nên chuyển thành khuyến nghị. Ca còn lại `#13 (01-cls-L1116-0)` giữ mã tạm `LBL` nhưng chưa có bảng class chính thức và ảnh camera nên không tự `set_class 2→1` theo dự đoán mô hình. |
| 6. Có điểm nào nhóm chưa kiểm được trực tiếp? | **Có — trả lời thẳng “chưa kiểm”:** (a) chưa kiểm ảnh camera gốc để xác nhận tên class cho `#13` và xác nhận ánh xạ class 4/5 chính thức; (b) chưa có kết quả chấm điểm khôi phục nhãn từ coach cho `fixes.csv`; (c) chưa tách định lượng cơ chế vật lý gây mất điểm cung góc LiDAR (che khuất cố định vs lỗi quét cảm biến). |

## Phần người dùng tự thực hiện
- Rà lại script, thống nhất thời lượng nói (~60–75 giây cho Slide 4) với Bùi Văn Thắng và Trịnh Xuân Toàn.
- Tự gửi `ket-qua/triage.json` + `ket-qua/sample40.json` qua kênh coach (mốc phút 90), tự điền mục `Điều bản thân đã học` và `Exit ticket` 3 câu (phút 175–180), và tự nộp URL repo lên LMS.
