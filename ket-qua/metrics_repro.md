# Tái lập số liệu — Nhóm MaiQuangKhai (N04)

Lệnh đã chạy (dán nguyên văn):

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0,0 điểm | 5683 / 6816 | Khớp công bố khi dùng đúng giao thức của đội mô hình |
| Recall | v2 | 79,8% | 79,8% | 0,0 điểm | 5438 / 6816 | Khớp công bố |
| Precision | v1 | 96,8% | 96,8% | 0,0 điểm | 5683 / 5869 | Khớp công bố |
| Precision | v2 | 95,9% | 95,9% | 0,0 điểm | 5438 / 5673 | Khớp công bố |
| IDSW | v1 | 49 | 49 | 0 | 49 sự kiện | Khớp công bố. Cách đếm mặc định của `evalkit` (xem bên dưới) |
| IDSW | v2 | 94 | 94 | 0 | 94 sự kiện | Khớp công bố |
| Frag | v1 | 207 | 207 | 0 | 207 sự kiện | Khớp công bố |
| Frag | v2 | 225 | 225 | 0 | 225 sự kiện | Khớp công bố |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện, ghi số đếm và cách đếm vào cột bằng chứng.

Cách đếm (theo `evalkit/core.py`, hàm `count_seq`):
- **IDSW:** trên mỗi track nhãn, đếm một lần khi ID dự đoán khớp ở frame này khác ID dự đoán ở lần khớp gần nhất trước đó. Mặc định không yêu cầu hai lần khớp ở frame liền kề (tùy chọn `--consecutive-idsw` mới yêu cầu).
- **Frag:** trên mỗi track nhãn, (số đoạn frame liên tiếp được khớp) − 1.

Nhận xét: tái lập khớp hoàn toàn thẻ báo cáo, nên chênh lệch recall và IDSW giữa v1 và v2 là thật theo giao thức này, không do cách đo. Recall gộp giảm 245 hộp khớp (5683 → 5438), IDSW tăng 45 (49 → 94), Frag tăng 18 (207 → 225).

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% (1431/1662) | 98,7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% (987/1079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% (869/1155) | 86,4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% (1110/1422) | 98,7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% (1286/1498) | 98,8% (1286/1301) | 9 | 41 |
| Gộp | 6816 | 5869 | 5683 | 83,4% (5683/6816) | 96,8% (5683/5869) | 49 | 207 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% (1350/1662) | 98,0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% (931/1079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% (825/1155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% (1071/1422) | 97,5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% (1261/1498) | 98,1% (1261/1286) | 16 | 43 |
| Gộp | 6816 | 5673 | 5438 | 79,8% (5438/6816) | 95,9% (5438/5673) | 94 | 225 |

## Giao thức đã kiểm

- Ngưỡng IoU: BEV IoU ≥ 0,3 (mặc định của `evalkit`, đúng giao thức đội mô hình).
- Cách khớp: tham lam, cặp IoU cao nhất trước.
- Có xét class không: Không.
- Cách gộp sequence: cộng tử số và mẫu số của 5 sequence rồi mới chia, không lấy trung bình các tỉ lệ theo sequence.
- Nếu có số không khớp công bố: không có số nào lệch, nên không cần đổi `--iou` hay `--consecutive-idsw` để giải thích.

## Độ nhạy với giao thức (gộp 5 sequence)

Lệnh đã chạy thêm: `python -m evalkit --metrics all [--v1] --iou 0.5` và `python -m evalkit --metrics all [--v1] --consecutive-idsw`.

| Phép thử | Bản | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- |
| Mặc định (IoU 0,3) | v1 | 83,4% (5683/6816) | 96,8% (5683/5869) | 49 | 207 |
| Mặc định (IoU 0,3) | v2 | 79,8% (5438/6816) | 95,9% (5438/5673) | 94 | 225 |
| `--iou 0.5` | v1 | 82,1% (5598/6816) | 95,4% (5598/5869) | 48 | 221 |
| `--iou 0.5` | v2 | 78,6% (5359/6816) | 94,5% (5359/5673) | 92 | 233 |
| `--consecutive-idsw` | v1 | 83,4% | 96,8% | 27 | 207 |
| `--consecutive-idsw` | v2 | 79,8% | 95,9% | 51 | 225 |

Kết luận: đổi IoU sang 0,5 làm recall và precision giảm 1,2–1,4 điểm, Frag tăng (v1 207 → 221, v2 225 → 233), nhưng v2 vẫn kém v1 (recall giảm 3,5 điểm, IDSW 48 → 92). Chỉ tính IDSW khi hai lần khớp ở frame liền kề thì số IDSW giảm (v1 49 → 27, v2 94 → 51) nhưng v2 vẫn gần gấp đôi v1. Vậy kết luận "v2 tệ hơn v1" không phụ thuộc vào lựa chọn giao thức. Gần một nửa số IDSW xảy ra sau ít nhất 1 frame track không được khớp (v1: 22/49, v2: 43/94), nên IDSW và Frag cần đọc cùng nhau.
