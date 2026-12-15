# Báo cáo cá nhân · Day 28

- MSSV: 2A202603228
- Họ và tên: Đoàn Quang Minh
- Mã nhóm và vai trò: N04, P3 Trưởng sửa nhãn kiêm P5 Điều phối

## Việc đã thực hiện

**T1**
- Điền tên nhóm, mã nhóm N04 và MSSV cả nhóm vào [TEAM.md](../../TEAM.md).
- Giải nén student_pack rồi chạy `python check_setup.py`, ra "Sẵn sàng." thì làm tiếp.

**T2, T3 (phần của Khải, mình phụ)**
- Mình chạy evalkit cho v1, v2 và thử thêm `--iou 0.5`, `--consecutive-idsw`, làm bản đầu [metrics_repro.md](../../ket-qua/metrics_repro.md) và [slices.md](../../ket-qua/slices.md). Sau đó Khải sửa lại và chốt bản cuối.

**T4**
- Mình được chia STT 21–30. Kết quả: 3 MDL, 3 LBL, 2 SNS, 2 PRC, gửi Huy gộp vào [triage.json](../../ket-qua/triage.json).
- Cách mình làm: mở từng episode xem BEV với đồ thị số điểm, rồi so với kết quả v1. Nếu v1 cũng lỗi đúng chỗ đó thì không tính là lỗi v2, xét tiếp số điểm, khoảng cách, khoảng đứt và có nhãn nào nằm sát không.
- Phản biện STT 31–35 của Khánh: mình tự gán trước rồi mới so, khớp 4/5. Câu 31 mình gán LBL, Khánh gán PRC. Mở bản đồ nhiệt thấy nhiều track cùng lỗi ở frame 42–46 nên mình đồng ý PRC.

**T5**
- [fixes.csv](../../ket-qua/fixes.csv) có 4 dòng: xóa 1 nhãn thừa, xóa 1 nhãn bị đúp, sửa kích thước 1 track bị nhảy to ra trong khi đám điểm vẫn như cũ, sửa hướng 1 frame bị lật ngược. Dòng nào cũng dựa vào điểm LiDAR chứ không theo dự đoán của mô hình.
- STT 30 là thiếu nhãn, không có lệnh nào thêm nhãn được nên mình chuyển cho Khánh ghi thành khuyến nghị.
- Tag `fixes-d28` mình push lúc 16:52, tức phút 172, trễ 62 phút so với mốc 110.

**Điều phối**
- Nhắc nhóm các mốc 90, 110, 135, kiểm file trước mỗi lần commit để không đưa student_pack hay file tạm lên Git.
- Tag `nop-d28` push lúc phút ___.

**Dùng AI**
- Mình có dùng Claude Code để chạy lệnh, làm bản đầu metrics_repro và slices, kiểm định dạng fixes.csv và làm git. Đầu buổi có một phần số liệu theo episode đã đưa qua công cụ này trước khi mình đọc kỹ mục 9, mình đã báo coach. Phần phân loại, phản biện và sửa nhãn thì mình tự xem lại trên error_triage.html và so với v1.

## Kiểm chứng và điều đã học

Mình chạy lại evalkit thì recall gộp v1 là 83,4% (5683/6816), v2 là 79,8% (5438/6816), đúng bằng số đội mô hình đưa ra. Đổi IoU lên 0,5 thì cả hai đều giảm hơn 1 điểm nhưng v2 vẫn thua v1 khoảng 3,5 điểm, nên v2 tệ hơn thật chứ không phải do cách đo.

Điều mình học được là phải so với v1 trước khi đổ lỗi cho mô hình. Trong 10 episode của mình chỉ có 3 cái là lỗi mô hình, còn lại là do nhãn, cảm biến hoặc quy trình. Với lại khi sửa nhãn phải nhìn vào điểm LiDAR, không được sửa cho giống với cái mô hình đoán.
