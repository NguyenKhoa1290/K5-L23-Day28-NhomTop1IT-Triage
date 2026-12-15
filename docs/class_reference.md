# Tham chiếu class cho Day28

## Ánh xạ tạm thời được nhóm trưởng cho phép

Ngày 15/12/2026, Nguyễn Đăng Khoa đồng ý dùng tạm và sửa khi có nguồn chính thức. Áp dụng thống nhất quy ước dưới đây cho công việc nhóm; đây là **giả định làm việc**, chưa phải class map được xác nhận từ student_pack.

| Mã cls | Tên tạm dùng |
| --- | --- |
| 1 | Car |
| 2 | Truck |
| 3 | Bus |
| 4 | Pedestrian |
| 5 | Cyclist |

Khi báo cáo, ghi mã cùng tên, ví dụ `class 4 (tạm quy ước: Pedestrian)`. Giữ nguyên mã số trong dữ liệu nguồn và tệp kết quả; không đổi số cls chỉ để khớp tên tạm. Quy ước này không tự xác nhận bất kỳ thao tác set_class nào: việc sửa nhãn vẫn cần bằng chứng riêng của episode.

## Phạm vi tên class có nguồn

Đã tìm hướng dẫn Ngày 24 trong máy. Tài liệu Day28 dẫn class về Ngày 24, nhưng chưa tìm được bảng mã số trong nguồn đã kiểm. Hai đoạn của tài liệu Ngày 24 liệt kê Pedestrian/Cyclist theo thứ tự khác nhau; ánh xạ ở trên được dùng theo quyết định tạm thời của nhóm trưởng.

| Tên class | Phạm vi trong guideline v1 của nhóm Ngày 24 |
| --- | --- |
| Car | Sedan, hatchback, wagon, SUV, minivan, van chở người; taxi/cảnh sát thân xe con |
| Truck | Bán tải, van chở hàng, xe tải/ben/đầu kéo/xe công trình; rơ-moóc là hộp Truck riêng |
| Bus | Buýt thường, nối toa, minibus/xe khách |
| Pedestrian | Người đi bộ và người dắt xe hai bánh |
| Cyclist | Xe đạp/xe máy/xe ba bánh có người lái; một hộp gồm người và xe. Xe dựng trống không vẽ theo guideline này |

Nguồn có thể mở tại máy:

- [Guideline v1 của nhóm Ngày 24](D:/VinCon/Day24/K5-L23-Day24-NhomTop1IT-Cuboid-Chain-Student/ket-qua/guideline_v1.md), quy tắc R-NhomTop1IT-05.
- [Tài liệu lab Ngày 24](D:/VinCon/Day24/K5-L23-Day24-NhomTop1IT-Cuboid-Chain-Student/docs/lab-day24.html:181), tập 5 lớp; dòng 220 có thứ tự liệt kê khác ở hai lớp cuối.
- [Tài liệu Day28](lab-day28.html:117), cls là số nguyên 1–5 theo hướng dẫn Ngày 24.

## Khi có bảng mã chính thức

student_pack/model_report.json và triage_data.js hiện không cung cấp class map. Nếu có nguồn chính thức khác quy ước tạm, cập nhật bảng này và đối chiếu lại tên class trong slices, lý do chọn trọng số, evidence liên quan đến class và báo cáo. Nếu chỉ đổi tên hiển thị thì giữ số liệu tính theo mã; nếu thay trọng số hoặc sửa mã nhãn thì tính lại phần bị ảnh hưởng. Guideline Ngày 24 là nguồn mô tả loại vật thể, không được trích làm bằng chứng rằng ánh xạ số đã được xác nhận.
