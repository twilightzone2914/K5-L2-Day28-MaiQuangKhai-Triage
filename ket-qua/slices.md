# Cắt lát — Nhóm MaiQuangKhai (N04)

Recall ghi dạng tỉ lệ kèm a/b. Cả v1 và v2 dùng chung 6816 hộp nhãn của 5 sequence. Hộp được tính là khớp khi `lab_match >= 0` (IoU BEV 0,3, khớp tham lam, không xét class như đội mô hình).

Mình dùng `load_seq` và `match_all` trong evalkit để lấy kết quả khớp, còn khoảng cách và số điểm thì lấy từ `support.csv` (dòng `src=label`, cột `dist` và `n_points`), ghép theo frame và id nhãn. Khoảng đứt lấy từ `seq["gaps"]`:

- sequence_01: không có
- sequence_02: 28, 49, 52
- sequence_03: 5, 21
- sequence_04: 4, 7
- sequence_05: 3, 20, 26, 29, 36

## Bảng lát

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- | --- |
| Tất cả | gộp 5 sequence | 83,4% (5683/6816) | 79,8% (5438/6816) | v2 mất 245 hộp |
| 0–10 m | khoảng cách BEV từ tâm hộp nhãn tới xe | 92,3% (492/533) | 91,2% (486/533) | gần như không đổi |
| 10–20 m | như trên | 89,2% (1044/1171) | 80,8% (946/1171) | giảm nhiều nhất theo khoảng cách |
| 20–30 m | như trên | 84,8% (1077/1270) | 79,1% (1004/1270) | |
| 30–50 m | như trên | 83,2% (1985/2386) | 80,4% (1919/2386) | |
| ≥ 50 m | như trên | 74,5% (1085/1456) | 74,4% (1083/1456) | thấp ở cả 2 bản |
| Class 1 | cls = 1 | 82,8% (3808/4597) | 82,4% (3787/4597) | |
| Class 2 | cls = 2 | 91,0% (202/222) | 91,0% (202/222) | không đổi |
| Class 3 | cls = 3 | 80,6% (125/155) | 80,6% (125/155) | không đổi |
| Class 4 | cls = 4 | 83,9% (1107/1320) | 82,8% (1093/1320) | |
| Class 5 | cls = 5 (người đi bộ, trung vị 0,8 x 0,8 x 1,7 m) | 84,5% (441/522) | 44,3% (231/522) | mất 210 hộp, gần hết phần giảm |
| < 8 điểm | n_points < 8 (src=label) | 8,2% (73/888) | 8,0% (71/888) | thấp ở cả 2 bản |
| 0 điểm | n_points = 0 | 7,1% (46/649) | 6,9% (45/649) | |
| 8–29 điểm | | 92,8% (1637/1764) | 89,3% (1576/1764) | |
| 30–99 điểm | | 93,2% (1615/1732) | 86,1% (1492/1732) | hộp đủ điểm mà v2 vẫn mất |
| ≥ 100 điểm | | 97,0% (2358/2432) | 94,5% (2299/2432) | |
| Gần khoảng đứt | cách khoảng đứt không quá 2 frame | 89,2% (1333/1495) | 85,2% (1274/1495) | không thấp hơn phần còn lại |
| Xa khoảng đứt | phần còn lại | 81,8% (4350/5321) | 78,3% (4164/5321) | |
| Đầu sequence | frame 0–19 | 88,0% (2427/2758) | 83,8% (2310/2758) | |
| Giữa sequence | frame 20–39 | 83,2% (1808/2174) | 79,2% (1722/2174) | |
| Cuối sequence | frame 40–59 | 76,9% (1448/1884) | 74,6% (1406/1884) | |

## Lát nhóm tự chọn

Thấy class 5 giảm mạnh nên mình tách thêm:

| Lát | Recall v1 (a/b) | Recall v2 (a/b) | Nhận xét |
| --- | --- | --- | --- |
| Class 5, dưới 20 m | 91,7% (121/132) | 26,5% (35/132) | người đi bộ ở gần mà v2 gần như không bắt được |
| Class 5, từ 20 m | 82,1% (320/390) | 50,3% (196/390) | |
| Class 1, dưới 20 m | 90,0% (1096/1218) | 89,0% (1084/1218) | để so sánh |
| Class 4, dưới 20 m | 88,5% (254/287) | 86,4% (248/287) | để so sánh |
| Class 5 seq 01 | 87,4% (132/151) | 39,1% (59/151) | |
| Class 5 seq 02 | 88,9% (96/108) | 41,7% (45/108) | |
| Class 5 seq 03 | 74,5% (70/94) | 36,2% (34/94) | |
| Class 5 seq 04 | 80,8% (59/73) | 38,4% (28/73) | |
| Class 5 seq 05 | 87,5% (84/96) | 67,7% (65/96) | giảm ít nhất |
| < 8 điểm, dưới 30 m | 6,9% (20/289) | 6,2% (18/289) | gần mà ít điểm, cần xem lại nhãn |
| < 8 điểm, từ 50 m | 9,8% (30/305) | 9,8% (30/305) | xa nên thưa điểm |

## Theo thời gian

Mình đếm số hộp v2 bỏ sót theo từng frame, có mấy đoạn nhiều track cùng lỗi một lúc:

| Đoạn | Recall v1 (a/b) | Recall v2 (a/b) | Trung vị số điểm (đoạn / còn lại) | Hộp 0 điểm | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| seq 03, frame 21–24 | 43,0% (55/128) | 40,6% (52/128) | 11 / 38 | 51 | ngay sau khoảng đứt ở 21, frame 22 v2 sót 33/35 hộp |
| seq 04, frame 19–24 | 57,4% (171/298) | 53,7% (160/298) | 11 / 62 | 126 | frame 23 sót 31/55, không sát khoảng đứt |
| seq 05, frame 42–46 | 59,5% (103/173) | 59,5% (103/173) | 17 / 56 | 67 | v1 và v2 bằng nhau |
| seq 01, frame 44–48 | 70,9% (117/165) | 64,2% (106/165) | 34 / 43 | 28 | |
| seq 02, frame 7–11 | 88,7% (157/177) | 78,5% (139/177) | 59 / 66,5 | 0 | đủ điểm mà v2 vẫn mất 18 hộp |

Ba đoạn đầu cả v1 lẫn v2 đều sót nhiều và có rất nhiều hộp 0 điểm, nên mình nghĩ không phải do mô hình mà do dữ liệu hoặc nhãn bị lệch frame. Đoạn seq 02 frame 7–11 thì ngược lại, điểm đủ nên nghiêng về lỗi mô hình. Sẽ kiểm lại khi phân loại episode ở T4.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

Class 5, từ 84,5% (441/522) xuống 44,3% (231/522). Riêng class 5 mất 210 trong 245 hộp v2 bị mất. Nếu bỏ class 5 ra thì recall chỉ giảm từ 83,3% (5242/6294) xuống 82,7% (5207/6294). Class 5 giảm ở cả 5 sequence và nặng nhất ở khoảng cách dưới 20 m. Các lát 10–30 m và 30–99 điểm giảm theo chủ yếu vì có nhiều hộp class 5. Mình xem trung vị kích thước nhãn theo class thì class 5 là 0,8 x 0,8 x 1,7 m (người đi bộ), class 3 là 12 x 2,9 x 3,2 m (xe lớn), class 1 là 4,4 x 1,8 x 1,55 m (xe con). Vậy phần giảm lớn nhất của v2 là ở người đi bộ chứ không phải xe lớn. Còn với xe lớn class 3 thì recall không đổi (125/155 ở cả 2 bản), nhưng khi phân loại episode ở T4 mình thấy v2 đoán chiều dài class 3 ngắn hơn nhãn khoảng 38% (ví dụ nhãn 7,00 m, v1 6,96 m, v2 4,31 m), nên câu "v2 ổn định hơn ở xe lớn" trong báo cáo của đội mô hình là chưa đúng.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

- Hộp dưới 8 điểm: khoảng 8% (73/888 và 71/888), trong đó 649 hộp không có điểm nào. Ở xa từ 50 m thì là do cảm biến (SNS). Còn 289 hộp ở gần dưới 30 m mà vẫn ít điểm thì có thể là nhãn sai (LBL) hoặc bị che.
- Từ 50 m trở lên: 74,5% và 74,4%, gần như không đổi, nghiêng về SNS.
- Các đoạn seq 03 frame 21–24, seq 04 frame 19–24, seq 05 frame 42–46: v1 và v2 sót gần như nhau, nghi PRC, rõ nhất là seq 03 ngay sau khoảng đứt.
- Gộp chung thì lát gần khoảng đứt không thấp hơn phần còn lại (89,2% so với 81,8% ở v1), nên khoảng đứt không giải thích được lỗi nói chung, chỉ có đoạn seq 03 là rõ.
