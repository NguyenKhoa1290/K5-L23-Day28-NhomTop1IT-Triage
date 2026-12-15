# Hướng dẫn AI làm việc trong dự án Day 28

## Phạm vi và giao tiếp

- Áp dụng cho toàn bộ kho mã; đọc hướng dẫn thư mục con nếu có trước khi sửa tại đó.
- Giao tiếp bằng tiếng Việt, chuyên nghiệp, ngắn gọn; kết thúc bằng tóm tắt file đã đổi, cách kiểm và việc còn thiếu.
- Đọc README.md, TEAM.md, SUBMISSION.md, CHECKPOINTS.md, RUBRIC.md, mẫu trong templates/ và mục liên quan của docs/lab-day28.html trước khi làm phần tương ứng.
- Khi nguồn được dẫn không tồn tại, nói rõ và sử dụng nguồn đang có; không dựng nội dung nguồn bị thiếu.

## Trung thực và kiểm chứng

- Chỉ ghi kết quả khi có đầu ra thực tế; dẫn file nguồn, lệnh và giao thức đã chạy. Phân biệt số công bố của đội mô hình với số nhóm tái lập.
- Không bịa số liệu, ID episode, bằng chứng LiDAR, kết quả coach, đóng góp hoặc trạng thái hoàn thành; dùng [chưa đo], [chưa có], [điền] khi thiếu.
- Chỉ tick hoàn thành sau khi kiểm được sản phẩm và tiêu chí. Không viết trải nghiệm hoặc điều đã học của sinh viên như sự thật khi chưa có thông tin.
- Chưa đủ chứng cứ: dùng mã tạm trong các mã hợp lệ, nêu giả thuyết còn lại và phép đo phân biệt trong evidence; không thêm mã ngoài schema.
- Không quy phần giảm recall v1–v2 trực tiếp từ tỉ lệ nguyên nhân mẫu v2; cần so cùng hộp/frame và nêu giới hạn lấy mẫu.

## Thành viên và hồ sơ

- Giữ đúng tên, MSSV, vai trò tại TEAM.md; Nguyễn Đăng Khoa là nhóm trưởng. Đổi phân công thì cập nhật TEAM.md, file công việc và báo cáo cá nhân nhất quán.
- Báo cáo nhóm: report/team/group_report.md. File cá nhân: report/team/<MSSV>_<HoTenKhongDau>.md.
- Công việc cá nhân và checklist: work/<MSSV>_<HoTenKhongDau>.md; có 8 episode và ít nhất 5 phản biện chéo. Checklist các mốc nhóm đặt tại work/README.md.
- Báo cáo cá nhân chỉ có thông tin sinh viên, công việc thực tế, kết quả, nguồn kiểm chứng, điều đã học và exit ticket. Không đặt ô tick, bảng kiểm hoặc phần trăm checklist trong report/.
- Khi tạo hoặc sửa kế hoạch, đặt tại work/ và liên kết tới báo cáo tương ứng; giữ hai phần riêng biệt.
- Dùng một mã nhóm được nhóm xác nhận cho evalkit và giao diện; không tự điền mã còn trống, đổi mã hay lấy mẫu lại giữa chừng.
- Chia episode theo TEAM.md trên cùng bản sample40.json; số thứ tự trong mẫu không phải ID episode.

## Nguồn dữ liệu đã xác nhận

- Dùng student_pack/ cho Day28; đã qua check_setup.py và tái lập khớp số công bố. Xem work/student_pack_review.md.
- Không giao thêm việc gán nhãn VF/task CVAT 68 cho bài này. Các kế hoạch VF trước đó chỉ là lịch sử; không tự xóa dữ liệu hoặc task cũ.
- Dùng mã nhóm 168. Nhóm trưởng đã cho phép ánh xạ tạm: 1 Car, 2 Truck, 3 Bus, 4 Pedestrian, 5 Cyclist; xem docs/class_reference.md. Luôn phân biệt quy ước này với class map chính thức chưa có. Giữ mã số nguồn; sửa set_class vẫn phải có bằng chứng. Khi có nguồn chính thức, đối chiếu các kết quả phụ thuộc ánh xạ.

## Chuyên môn và dữ liệu

- Tái lập v1/v2 theo sequence và gộp; tỉ lệ có tử số/mẫu số; IDSW/Frag có số đếm và cách đếm.
- Cắt ít nhất 4 lát, cùng điều kiện lọc cho hai bản; ghi ít mẫu khi mẫu số dưới 30; kiểm thời gian/khoảng đứt.
- Triage đúng 40 episode không trùng, đúng mẫu; mỗi evidence có số. Không gán nguyên nhân hàng loạt theo loại lỗi.
- fixes.csv tối đa 30 thao tác cho cả nhóm; sửa theo LiDAR và tính nhất quán nhãn, không sửa để khớp dự đoán. Kiểm ID sau tách/gộp.
- Recall có trọng số dùng trọng số class dương, cùng bộ trọng số cho hai bản; báo IDSW riêng.
- Báo cáo nhóm hoàn thiện trong một trang, chỉ dùng số tổng hợp; không đưa ảnh/nhãn/số liệu từng hộp VinFast vào báo cáo.
- Không commit dữ liệu gốc, student_pack/, Data-VF/, ảnh chụp riêng, nhãn đầu vào hoặc bản xuất tạm; tuân thủ .gitignore và danh sách hồ sơ trong SUBMISSION.md. Không tải dữ liệu nội bộ lên dịch vụ ngoài.

## Thay đổi và kiểm tra

- Giữ phần người dùng đã làm; chỉ sửa trong phạm vi yêu cầu. Không sửa evalkit, giao thức hoặc schema để làm đẹp kết quả.
- Với tài liệu: kiểm tên/MSSV, liên kết, phân công, mốc thời gian, checkbox, UTF-8 tiếng Việt; phân biệt sản phẩm dự kiến với file đã có. Không cần chạy evalkit cho thay đổi chỉ có tài liệu.
- Khi sửa mã tính toán, chạy kiểm tra phù hợp trong tests/ và báo kết quả thật; nếu không chạy được, nêu nguyên nhân.
- Trước commit xem git status --short; stage từng đường dẫn được phép, kiểm git diff --cached --name-only. Không dùng git add . cho bài nộp.
- Mốc phút 90, 110 (fixes-d28), 135 (nop-d28) theo SUBMISSION.md. Checklist không đồng nghĩa đã nộp; chỉ commit/tag/push hoặc gửi bài khi người dùng giao việc đó.
