# Nguồn dữ liệu chính thức cho Day28 — Nhóm 168

## Kết luận kiểm tra ngày 15/12/2026

Dùng **student_pack/** cho bài Day28. Gói có đủ nhãn 3D, dự đoán v1/v2, số điểm hỗ trợ, ego, dữ liệu BEV và dữ liệu triage cho 5 sequence. Không cần tự gán nhãn lại Data-VF hoặc dùng task CVAT 68 để hoàn thành quy trình của đề hiện tại.

Gói tìm thấy tại `D:/VinCon/Day27/K5-L23-Day27-NhomTop1IT-Fusion-Audit-Student/student_pack.zip`. Đã giải nén 37 tệp vào `student_pack/` trong repo Day28 sau khi kiểm đường dẫn và không ghi đè tệp có sẵn. Lưu đường dẫn nguồn và SHA-256 trong `local/student_pack_source.json`.

## Kiểm chứng thực tế

- `python check_setup.py`: **Sẵn sàng**, exit code 0.
- `python -m evalkit --metrics all --v1`: chạy thành công.
- `python -m evalkit --metrics all`: chạy thành công.
- Giao thức mặc định: BEV IoU ≥ 0,3, khớp tham lam theo IoU, không xét class, cộng tử số/mẫu số của 5 sequence rồi chia. IDSW theo quy tắc mặc định, không bật --consecutive-idsw.

| Chỉ số gộp | v1 tái lập | v2 tái lập | Công bố trong đề |
| --- | --- | --- | --- |
| Hộp nhãn | 6.816 | 6.816 | Dùng mẫu số tái lập |
| Hộp dự đoán | 5.869 | 5.673 | Dùng mẫu số tái lập |
| TP | 5.683 | 5.438 | Dùng tử số tái lập |
| Recall | 5.683/6.816 = 83,4% | 5.438/6.816 = 79,8% | 83,4% → 79,8% |
| Precision | 5.683/5.869 = 96,8% | 5.438/5.673 = 95,9% | 96,8% → 95,9% |
| IDSW | 49 | 94 | 49 → 94 |
| Frag | 207 | 225 | 207 → 225 |

Tỉ lệ làm tròn một chữ số thập phân khớp công bố; các số đếm IDSW/Frag khớp chính xác. Chưa phân loại nguyên nhân hoặc quy phần giảm recall cho từng nguyên nhân.

## Bỏ quy trình VF khỏi công việc Day28

- Tạm dừng toàn bộ kế hoạch gán nhãn mới trong `work/manual_annotation.md`; thiếu bảng tên class Ngày 24 không chặn bước chạy evalkit/triage với nhãn đã cung cấp. Vẫn cần bảng khi diễn giải tên class hoặc sửa class.
- Đã đọc lại task CVAT 68: 0 track, 0 shape, 0 tag. Đổi tên thành **[KHONG-DUNG-D28] D28-168-VF-ManualAnnotation-5Sequences** để nhóm không làm nhầm; không xóa task/job.
- Giữ Data-VF/, Data-VF.zip và bản nhập CVAT local như dữ liệu dự phòng. Không xóa dữ liệu gốc, không thay task Day27 và không đổi tunnel/quyền truy cập.
- Các nhật ký trước đây về thiếu student_pack và yêu cầu tự gán VF là lịch sử trước khi nhận gói; tài liệu này thay thế các chỉ dẫn công việc đó.

## Việc tiếp theo theo đề gốc

1. Hùng dùng kết quả tái lập để hoàn thiện ket-qua/metrics_repro.md và cắt lát trong ket-qua/slices.md, kiểm nguồn và giao thức.
2. Lượng tạo một mẫu cố định bằng `python -m evalkit --sample 168`, đối chiếu với giao diện rồi chia theo TEAM.md. Không tạo mẫu lại nếu đã có bản chốt của nhóm.
3. Mỗi người phân loại 8 episode, phản biện ít nhất 5 episode. Khoa nhận vị trí 09–16 và phản biện 17–21 trong cùng mẫu.
4. Dùng error_triage.html với mã 168 để xem bằng chứng và lập fixes.csv; tối đa 30 thao tác sửa cho cả nhóm, không phải giới hạn số nhãn được cung cấp.

Chưa tạo sample40.json trong lần kiểm này; chưa gán mã nguyên nhân, sửa nhãn hoặc ghi nhận người khác đã hoàn thành việc. Báo cáo chỉ ghi số tổng hợp.
