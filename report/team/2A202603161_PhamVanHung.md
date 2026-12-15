# Báo cáo cá nhân — Phạm Văn Hùng

- **Họ và tên:** Phạm Văn Hùng
- **Mã sinh viên:** 2A202603161
- **Vai trò:** Trưởng đánh giá
- **Nhóm:** Top1IT · **Mã nhóm:** 168.
- **Ngày thực hiện / cập nhật:** 15/12/2026 (GMT+7); lab bắt đầu 11:07:39.
- **Sản phẩm phụ trách:** ket-qua/metrics_repro.md; ket-qua/slices.md; recall có trọng số.
- [Phân công chung](../../TEAM.md) · [File công việc và tiến độ](../../work/2A202603161_PhamVanHung.md) · [Báo cáo nhóm](group_report.md).

Mẫu ghi nhận kết quả thực tế, sử dụng số liệu tổng hợp và dẫn nguồn kiểm chứng. Theo dõi công việc và đánh dấu tiến độ trong file riêng tại `work/`.

## 1. Công việc thực tế đã thực hiện

Chỉ điền sau khi làm; không chuyển nguyên kế hoạch thành thành tích. Có thể thêm dòng.

| Chặng | Việc thực tế / phạm vi đóng góp | Kết quả tổng hợp | File / commit kiểm chứng | Người nhận / thời điểm |
| --- | --- | --- | --- | --- |
| T2 · tái lập | Chạy `python -m evalkit --metrics all --v1` và `python -m evalkit --metrics all`; lập bảng v1/v2 gộp và theo 5 sequence, ghi giao thức, đối chiếu số công bố | Recall 5.683/6.816 = 83,4% → 5.438/6.816 = 79,8%; precision 96,8% → 95,9%; IDSW 49 → 94; Frag 207 → 225; mọi số đếm gộp và theo sequence khớp model_report.json | [ket-qua/metrics_repro.md](../../ket-qua/metrics_repro.md) · commit c10c437; phép thử IoU 0,5 bổ sung sau | Khoa kiểm độc lập đạt (4dcbe0b), Thắng dùng trong báo cáo nhóm · 15/12/2026 |
| T3 · cắt lát | Cắt recall theo khoảng cách, class, số điểm LiDAR, vị trí trong sequence, khoảng đứt; so cùng hộp nhãn giữa v1 và v2; tách class 5 theo khoảng cách và số điểm | Class 5: 441/522 = 84,5% → 231/522 = 44,3%; 210/245 hộp v1 khớp mà v2 không khớp là class 5; bỏ class 5 thì recall 83,3% → 82,7%; lát < 8 điểm thấp ở cả hai bản (8,2% → 8,0%) | [ket-qua/slices.md](../../ket-qua/slices.md) · commit c10c437, fd090a8, cffed71 | Khoa kiểm độc lập đạt (4dcbe0b), Lượng và Thắng nhận · 15/12/2026 |
| T6 · recall có trọng số | Trọng số class 4–5 = 2, class 1–3 = 1, cùng trọng số và cách khớp cho v1/v2; IDSW báo riêng | 7.231/8.658 = 83,5% → 6.762/8.658 = 78,1% (recall thường 83,4% → 79,8%) | [ket-qua/slices.md](../../ket-qua/slices.md), mục recall có trọng số | Thắng · 15/12/2026; Khoa chốt lý do trọng số (6245656) |
| T4 · phân loại | 8 episode vị trí 01–08 trong mẫu 168; đo số điểm, khoảng cách, IoU, yaw, đối chiếu v1/v2 và vùng mất điểm theo cung góc | 5 MDL, 2 LBL, 1 SNS; 8/8 bằng chứng có số; Thắng phản biện 01–05 đồng ý 5/5 mã, sửa 1 bằng chứng theo góp ý; 2 ứng viên sửa nhãn được Toàn đưa vào fixes.csv | Triage xuất từ error_triage.html gửi Lượng; ID và mã trong [file công việc](../../work/2A202603161_PhamVanHung.md) · commit cffed71 | Lượng hợp nhất vào ket-qua/triage.json (959a436) · 15/12/2026; bằng chứng #01 cần Lượng thay theo bản đã sửa |
| T4 · phản biện | Phản biện độc lập vị trí 09–13 của Khoa | Nhất quán 5/5 mã của Khoa, Khoa chấp nhận (65ec711); bổ sung số đo cung góc mất điểm và thống kê kích thước nhãn class 1/2 | [file công việc](../../work/2A202603161_PhamVanHung.md) · commit 4f4f395, b6d8644 | Khoa, Lượng · 15/12/2026 (65ec711) |
| T6 · đo lại cùng frame | Theo phân công trong decision.md: khớp dự đoán frame f với nhãn f−1, f, f+1 trên 5 sequence, cả v1 và v2 | Chỉ sequence_03 f23–30 lệch +1 frame; cùng frame khớp 7/83 hộp nhãn ở cả hai bản, ghép với nhãn f−1 khớp 99/107 (v1) và 98/107 (v2); không đóng góp vào phần giảm v1 → v2 | [ket-qua/slices.md](../../ket-qua/slices.md), mục kiểm lệch frame | Thắng tiếp nhận (03c4908) · 15/12/2026 |
| Phát hiện phụ | Thống kê kích thước trung vị hộp nhãn theo class | Class 4: 2,3×0,8×1,4 m (n = 1.320); class 5: 0,8×0,8×1,7 m (n = 522), ngược với quy ước tên tạm 4/5 | [ket-qua/slices.md](../../ket-qua/slices.md) | Khoa · 15/12/2026 (cffed71) |

Việc chạy lệnh, viết script cắt lát và soạn bảng có hỗ trợ AI; kết quả được đối chiếu lại bằng evalkit và model_report.json.

**Vướng mắc / hỗ trợ cần thiết:** cần nhóm trưởng xác nhận ánh xạ tên class 4/5 khi có nguồn chính thức; Lượng thay bằng chứng episode #01 trong ket-qua/triage.json theo bản đã sửa.

## 2. Kiểm chứng và điều đã học

- Kết quả đã kiểm bằng số liệu tổng hợp: tái lập khớp số công bố (recall 83,4% → 79,8%, IDSW 49 → 94); so cùng hộp nhãn, v2 mất 245 hộp mà v1 khớp và không khớp thêm hộp nào, trong đó 210 hộp là class 5, toàn bộ 210 hộp ở 10–50 m.
- Lệnh / cách kiểm, giao thức, nguồn file: `python check_setup.py` ("Sẵn sàng."); hai lệnh `--metrics` ở trên; BEV IoU ≥ 0,3, khớp tham lam, không xét class, cộng tử số/mẫu số qua 5 sequence; đối chiếu tự động 5 chỉ số × 5 sequence × 2 bản với model_report.json, 0 chỗ lệch; thử thêm `--consecutive-idsw` (IDSW 27 → 51) để xác nhận số công bố dùng quy tắc mặc định.
- Kết luận và giới hạn phép kiểm: phần giảm recall tập trung ở class 5, không giảm đều; chưa quy phần giảm cho từng nguyên nhân gốc vì phân loại chỉ có trên mẫu 40 episode của v2. Tên class đang theo quy ước tạm, kích thước nhãn cho thấy class 4/5 có thể bị đảo tên.
- Điều bản thân đã học:
  - Một con số gộp có thể che chỗ hỏng thật: recall chỉ giảm 3,6 điểm, nhưng cắt theo class thì class 5 giảm 40,2 điểm (441/522 → 231/522), còn bỏ class 5 thì gần như không đổi (83,3% → 82,7%). Cần so cùng hộp nhãn giữa hai bản trước khi kết luận "giảm nhẹ".
  - Lát thấp ở cả hai bản (hộp < 8 điểm LiDAR: 8,2% → 8,0%; lệch frame seq03 f23–30: cùng frame khớp 7/83 ở cả v1 và v2) kéo recall tuyệt đối xuống nhưng không giải thích phần giảm v1 → v2; phải tách hai câu hỏi "vì sao thấp" và "vì sao giảm".
  - Không quy nguyên nhân theo loại lỗi: trong 8 episode được giao, 7 episode cùng loại `id` cho ra 3 mã khác nhau (SNS, MDL, LBL) khi đo số điểm, quỹ đạo nhãn và đối chiếu v1.

## 3. Exit ticket cá nhân

Theo [mẫu của đề](../../templates/exit_ticket.md); mỗi người tự trả lời và gửi theo quy định lớp.

1. Phép đo nào phân biệt lỗi nhãn với lỗi mô hình khi đều xuất hiện miss, và vì sao? Đo số điểm LiDAR trong hộp nhãn ở các frame miss, rồi đối chiếu cùng hộp/frame với bản mô hình kia. Nếu hộp có nhiều điểm mà v2 miss trong khi v1 khớp (ví dụ một xe đỗ ở 17–24 m có 76–264 điểm, v2 miss 3 frame, v1 khớp liên tục), vật có thật trong dữ liệu và nhãn đúng chỗ, nên lỗi ở mô hình. Nếu hộp nhãn có 0 điểm và cả hai bản đều miss, cần xét tiếp nhãn sai vị trí/thời điểm (LBL/PRC) hoặc vùng mất điểm (SNS) bằng số hộp lân cận cùng mất điểm và phép ghép với frame kề.
2. Vì sao dùng episode thay cho frame lỗi? Nêu ví dụ thực tế của nhóm khi hai cách đếm cho kết luận khác. Một nguyên nhân thường kéo dài nhiều frame liên tiếp trên cùng track; episode gom chúng thành một sự kiện để mỗi nguyên nhân được đếm một lần và có thể xem đủ bối cảnh trước/sau. Ví dụ: track xe đỗ trong vùng mất điểm ở seq03 có 12/13 frame miss trong f38–50 (trừ f47 vẫn khớp) chỉ do một lần mất điểm theo cung góc; đếm theo frame thì nguyên nhân này nặng gấp 12 lần một lần đổi ID một frame, còn theo episode là 1 miss + 2 đổi ID. Toàn v2 có 1.378 hộp miss nhưng chỉ 724 episode miss, nên tỉ lệ nguyên nhân theo frame thiên về các sự kiện kéo dài.
3. Kết luận nào còn chưa chắc chắn, và phép đo nào giúp kiểm chứng? Tên class của mã 4 và 5: nhóm dùng quy ước tạm 4 Pedestrian, 5 Cyclist, nhưng kích thước trung vị nhãn là 2,3×0,8×1,4 m (class 4) và 0,8×0,8×1,7 m (class 5), giống thứ tự ngược lại. Kết luận "v2 hỏng nặng ở class 5" về số liệu thì chắc, nhưng tên đối tượng chưa chắc. Phép đo: đối chiếu bảng class chính thức của Ngày 24 hoặc ảnh camera của một số hộp class 4/5; nếu tên đổi thì chỉ sửa tên hiển thị, trọng số 4–5 = 2 và số liệu giữ nguyên.
