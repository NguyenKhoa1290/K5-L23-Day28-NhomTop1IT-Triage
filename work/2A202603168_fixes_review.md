# Kiểm độc lập fixes — Nguyễn Đăng Khoa, 2A202603168

## Kết quả kiểm hiện hành — bản 29 thao tác

Toàn đã xử lý góp ý trong commit **7498139**, loại dòng xóa sequence_05/L1488 do chưa loại trừ SNS. Khoa đã đọc lại CSV và chạy nguyên checker giao diện: **29/29 hợp lệ, 0 lỗi**, gồm **10 delete_label, 10 merge, 4 split, 5 set_class**. ID tách giữ 30004, 30005, 30008, 30009; không còn thao tác xóa L1488 và không sửa class của ca còn mã tạm.

SHA-256 bản kiểm hiện tại: `08ed10660d92086fb607c405612290acede39df4520532fb655a8d2b52d3a95e`.

Tác động dự kiến theo các dòng còn lại: xóa **52 hộp**, đổi class ở **6 frame**; đây không phải điểm khôi phục nhãn hay kết quả coach. Đã kiểm căn cứ theo số liệu và đọc giải trình; có thể dùng bản 29 này cho bước chuẩn bị nộp, người dùng tự chốt/tag/gửi. Nếu có sửa tiếp phải kiểm lại. Nhận xét chi tiết bản 30 trước đó được giữ dưới đây như lịch sử, không phải lỗi còn mở của bản 29.

## Lịch sử kiểm bản 30 thao tác trước góp ý

Bản nhận từ Toàn: commit df1bbbc, 30 thao tác. SHA-256 fixes.csv: `581664a6b8b760216683dcd61c88d970f34a57416eec9d5a839931be587a8b6f`. Đây là kiểm trước nộp; chưa tạo tag fixes-d28 và chưa xác nhận điểm chất lượng từ coach.

## Kiểm định dạng và trạng thái track

Đã chạy nguyên parseFixCsv, idx, fixErrors và checkFixRows trích từ error_triage.html, với dữ liệu student_pack/triage_data.js: **30/30 hợp lệ, 0 lỗi**. Các ID tách đúng theo số thứ tự dòng: 30004, 30005, 30008, 30009. Kết quả chi tiết lưu local/khoa_fixes_schema_audit.json, không sửa source checker để làm đẹp kết quả.

Kiểm độc lập support và nhãn cho thấy tác động dự kiến là xóa 60 hộp và đổi class ở 6 frame (không phải đã sửa labels.csv nguồn). Các dòng set_class 26–30 đưa 1–2 frame ngoại lệ về class đa số của chính track; không đưa ca class chưa chắc chắn ở vị trí 13 của mẫu vào bản sửa.

## Kiểm căn cứ

| Nhóm dòng | Kết quả kiểm |
| --- | --- |
| Dòng 1 | Merge hai đoạn không chồng frame, bước sau bù ego 17,53m là chuyển động xe; kiểm thêm vận tốc hằng cho residual chỉ 0,341m, phù hợp nối track. Không kết luận sai chỉ từ bước 17,53m. |
| Dòng 2–3 | Tái lập hộp trùng lên track được giữ: BEV IoU 0,923–0,960 cho 8 frame và 0,908–0,935 cho 4 frame; có căn cứ trùng lặp, không xóa chỉ vì ít điểm. |
| Dòng 4–11 | ID tách/gộp khớp source checker. Cặp tráo seq01 đã được Khoa/Lượng kiểm vận tốc hằng đối ứng; cặp seq05 có căn cứ hai hướng nhảy đối ứng trong bàn giao Lượng/Toàn. |
| Dòng 12–19 | 8 track có support 0 trong toàn vòng đời; đa số cung góc/vùng lân cận BEV còn điểm. Đây là đối chứng bổ sung cho đề xuất nhãn thừa, chưa thay bằng chứng camera nếu còn nghi ngờ che khuất. |
| **Dòng 20** | **Cần rà trước khi giữ thao tác xóa; chi tiết dưới đây.** |
| Dòng 21–25 | 5 merge cùng class, không chồng frame; bước sau bù ego lần lượt 0,082 / 0,398 / 0,692 / 0,172 / 0,110 m. |
| Dòng 26–30 | Đối chiếu class nguồn theo track: 19:1, 6:1, 14:2, 4:1 và 9:1; tổng 6 frame ngoại lệ. Việc sửa dựa tự nhất quán nhãn, không chỉ dựa dự đoán. |

## Góp ý cần xử lý cho Toàn: dòng 20

Thao tác `delete_label,sequence_05,1488,39,46` dự kiến xóa 8 hộp. Support bằng 0 ở cả 8 frame là đúng, nhưng BEV định lượng còn cho thấy **0 điểm trong cả bán kính 10m quanh tâm và trong cung ±15 độ quanh hướng vật ở toàn bộ f39–46**, trong khi mỗi frame vẫn có 3.000 điểm BEV toàn cảnh. Các nhãn lân cận trong 15m cũng về 0 điểm: f43 là 2/2, f44 là 3/3, f45–46 là 4/4.

Đây là dấu hiệu mất điểm theo vùng, cùng kiểu bằng chứng đã dùng cho SNS ở các episode khác. Chưa đủ để kết luận L1488 là hộp ma; cũng chưa chứng minh chắc chắn nhãn đúng. Đề nghị Toàn **giữ dòng này ngoài bản sửa chốt hoặc bổ sung bằng chứng độc lập loại trừ SNS/che khuất**. Tối đa 30 thao tác không có nghĩa phải dùng đủ 30. Nếu bỏ dòng 20, các split ở dòng 4/5/8/9 xảy ra trước đó nên không đổi ID tách, nhưng vẫn phải chạy lại checker trên bản mới.

Các payload điểm/đo chỉ lưu local/khoa_delete_context_audit.json và local/khoa_row20_context.json; không đưa đám mây điểm hay ảnh vào Git. Bản source labels giữ nguyên. Sau khi Toàn cập nhật, Khoa sẽ pull, kiểm lại hash/định dạng và ghi nhận kết quả; chưa đánh dấu T5 sẵn sàng nộp ở thời điểm này.
