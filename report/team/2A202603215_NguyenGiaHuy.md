# Báo cáo cá nhân · Day 28

- MSSV: `2A202603215`
- Họ và tên: Nguyễn Gia Huy
- Mã nhóm và vai trò: `N04` · P2 — Trưởng phân loại

## Việc đã thực hiện

- T4: em đã tạo và kiểm tra [mẫu 40 episode](../../ket-qua/sample40.json) theo mã `N04`; đối chiếu thứ tự mẫu với dữ liệu tính sẵn của giao diện. Phân công 8/12/10/10 episode và mỗi người ít nhất 5 mục phản biện trong [TEAM.md](../../TEAM.md). Căn cứ: `docs/lab-day28.html`, dòng 216 và 220; `TEAM.md`, dòng 8–11 và 21.
- T4: phân loại 12 episode được giao (STT 9–20), đối chiếu v1/v2, số điểm LiDAR, các lần khớp trước/sau, chuyển động đã bù ego và hình học điểm BEV. Kết quả phần cá nhân: 9 MDL, 3 SNS; trong đó 1 mã MDL được ghi rõ là tạm. Căn cứ: `TEAM.md`, dòng 9 và 36; `docs/lab-day28.html`, dòng 217–219.
- T4: phản biện đủ 5 episode của P3 (STT 21–25), giữ 5 mã nguyên nhân sau kiểm chứng; sửa số đo/diễn giải sai ở 3 mục và bổ sung thông tin kiểm tra ở các mục còn lại. Không coi sự đồng thuận của hai mô hình là nhãn chuẩn. Căn cứ: `TEAM.md`, dòng 21 và 36; `docs/lab-day28.html`, dòng 219–220.
- T4: hợp nhất đủ 40 episode từ bốn thành viên vào [triage.json](../../ket-qua/triage.json), theo nguyên thứ tự mẫu; kiểm trùng, thiếu, mã ngoài mẫu, enum và bằng chứng có số. Sau đối chiếu bổ sung, điều chỉnh 3 mã tạm của P4 sang SNS dựa trên mất điểm theo vùng. Phân bố bản hợp nhất: 20 MDL, 8 LBL, 9 SNS, 3 PRC. Giữ nguyên các tệp nguồn đã nhận. Căn cứ: `SUBMISSION.md`, dòng 25 và 35; `CHECKPOINTS.md`, dòng 10.

## Kiểm chứng và điều đã học

Em đã kiểm lại chỉ số gộp bằng evalkit: v1 khớp 5683/6816 hộp nhãn (83,38%), v2 khớp 5438/6816 (79,78%); chênh lệch khoảng −3,59 điểm phần trăm. Giao thức dùng BEV IoU ≥ 0,3, ghép tham lam, không xét class và cộng tử số/mẫu số trước khi chia. Chi tiết trong [metrics_repro.md](../../ket-qua/metrics_repro.md).

Khi kiểm tra các mã tạm, em dùng phép đo vùng góc ±15° quanh hướng tới track, bán kính từ 5 m trên điểm BEV. Mất điểm đồng thời trong hộp và cả vùng góc, có phục hồi trước/sau và có lỗi ở cả v1/v2 là bằng chứng hỗ trợ SNS mạnh hơn việc chỉ đếm số episode cùng lúc. Ngược lại, nhiều hộp có điểm nhưng mất khớp nhãn sau ranh giới frame cần được kiểm bằng giả thuyết lệch chỉ số frame, thay vì tự động kết luận thiếu nhãn.

Em rút ra rằng cần tách số frame lỗi thực tế khỏi độ dài cửa sổ episode; cùng một episode có thể chứa frame khớp xen giữa và frame lỗi chung của cả hai bản. Một chỉ số tổng hợp hoặc một lần có 0 điểm không đủ để kết luận nguyên nhân.

## Giới hạn và kiểm tra tiếp

Bản hợp nhất có 3 mục ghi mã tạm rõ trong bằng chứng, kèm giả thuyết còn lại và phép đo phân biệt. Không có nhãn chuẩn trong gói. Tỷ lệ nguyên nhân 20/40, 8/40, 9/40, 3/40 chỉ mô tả mẫu ưu tiên loại lỗi; chưa đủ chứng cứ để chia mức suy giảm recall gộp theo các nguyên nhân này.
