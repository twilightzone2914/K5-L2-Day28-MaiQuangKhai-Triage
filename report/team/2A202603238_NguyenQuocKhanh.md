# Báo cáo cá nhân · Day 28

- MSSV: `2A202603238`
- Họ và tên: Nguyễn Quốc Khánh
- Mã nhóm và vai trò: `N04` · P4 — Trưởng báo cáo

## Việc đã thực hiện

- **T1:** Kiểm tra cài đặt môi trường Python/NumPy và dữ liệu `student_pack` bằng `check_setup.py` và `python -m evalkit --metrics sequence_01`; tham gia thống nhất phân công trong [TEAM.md](../../TEAM.md).
- **T4:** Phân loại 10 episode được giao (STT 31–40 của mẫu `N04` trong [sample40.json](../../ket-qua/sample40.json)), ghi bằng chứng có số đo (điểm LiDAR, khoảng cách, vị trí so với gap/cụm lỗi, v1 vs v2) trước khi hợp nhất vào [triage.json](../../ket-qua/triage.json) (giữ 7 mã ban đầu và ghi nhận 3 mã tạm được P2 đối chiếu vùng góc `±15°` điều chỉnh sang `SNS`). Phản biện chéo 5 episode đầu của P1 (STT 1–5): thống nhất giữ nguyên `2 MDL` và `3 LBL` (STT 1 và 5 có bằng chứng rõ khi nhãn và v1 đều phù hợp với LiDAR, trong khi v2 sai kích thước hoặc đảo hướng gần 180°; STT 2 và 3 cùng xuất phát từ hiện tượng tráo ID nhãn tại `f33`; riêng STT 4 tạm đồng ý `LBL` và đề xuất bổ sung độ dịch chuyển tâm của hai track nhãn tại `f37–38` để xác nhận tráo ID).
- **T6 (chủ trì):**
  - Tính **recall có trọng số theo class** ưu tiên rủi ro an toàn cho người đi bộ (`w = [1, 1, 1, 2, 3]`) trên cả v1 và v2, đồng thời đối chiếu cặp từng hộp khớp giữa v1 và v2 trên `6.816` hộp nhãn.
  - Biên tập báo cáo một trang [group_report.md](group_report.md) (kèm đối chiếu căn cứ LiDAR cho 4 thao tác trong [fixes.csv](../../ket-qua/fixes.csv)), bảng quyết định [decision.md](../../ket-qua/decision.md) và bộ 6 slide trình bày [present.pdf](../../ket-qua/present.pdf) (gồm 5 slide chính và Slide 6 phần nâng cao A+B tại [cvat_features.md](../../ket-qua/cvat_features.md)).

## Kiểm chứng và điều đã học

Em đã chạy script trên `evalkit` (`load_seq`, `match_all` với BEV IoU ≥ 0,3, không xét class) để kiểm chứng độc lập bảng class trong [slices.md](../../ket-qua/slices.md) và tính recall có trọng số:

- **Kết quả kiểm chứng trọng số (`w = [1, 1, 1, 2, 3]` cho Class 1–5):**
  - v1: `7.672 / 9.180 = 83,6%` (`83,57%`); v2: `6.993 / 9.180 = 76,2%` (`76,18%`), chênh lệch **−7,4 điểm %** (gấp hơn hai lần mức giảm −3,6 điểm % của recall thường).
  - Đối chiếu từng cặp hộp trên `6.816` hộp nhãn: có `245` hộp v1 khớp nhưng v2 bỏ sót (`243/245` hộp có `≥ 8` điểm LiDAR, `210` thuộc Class 5 người đi bộ) và `0` hộp v2 khớp vượt v1; `1.133` hộp cả hai bản cùng bỏ sót.
- **Điều đã học:**
  1. Một chỉ số recall gộp (`−3,6` điểm %) có thể che giấu mức suy giảm nghiêm trọng ở nhóm rủi ro cao nhất (Class 5 tụt `−40,2` điểm %, làm recall có trọng số an toàn giảm `−7,4` điểm %).
  2. Không thể lấy thẳng tỉ lệ nguyên nhân của mẫu ưu tiên 40 episode (`20 MDL / 8 LBL / 9 SNS / 3 PRC`) để chia phần chênh lệch `v1 → v2`; muốn quy trách nhiệm công bằng cần đối chiếu cùng hộp và cùng frame giữa hai phiên bản.
  3. Hộp có `0` điểm LiDAR gần xe chưa đủ để kết luận ngay `LBL` hay `PRC`: cần đo mật độ điểm của cả vùng góc `±15°` quanh vật và kiểm xem v1 có bị giống hệt hay không.
