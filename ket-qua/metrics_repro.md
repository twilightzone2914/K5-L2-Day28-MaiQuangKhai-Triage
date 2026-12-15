# Tái lập số liệu — Nhóm MaiQuangKhai (N04)

Lệnh đã chạy:

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% | 0 | 5683 / 6816 | khớp |
| Recall | v2 | 79,8% | 79,8% | 0 | 5438 / 6816 | khớp |
| Precision | v1 | 96,8% | 96,8% | 0 | 5683 / 5869 | khớp |
| Precision | v2 | 95,9% | 95,9% | 0 | 5438 / 5673 | khớp |
| IDSW | v1 | 49 | 49 | 0 | 49 lần | khớp, đếm theo cách mặc định của evalkit |
| IDSW | v2 | 94 | 94 | 0 | 94 lần | khớp |
| Frag | v1 | 207 | 207 | 0 | 207 lần | khớp |
| Frag | v2 | 225 | 225 | 0 | 225 lần | khớp |

Recall = TP / số hộp nhãn, precision = TP / số hộp dự đoán.

Cách đếm IDSW và Frag (mình đọc trong hàm `count_seq` ở `evalkit/core.py`):
- IDSW: với mỗi track nhãn, cứ lần khớp nào có pred id khác pred id của lần khớp trước đó thì cộng 1. Mặc định không cần hai lần khớp ở hai frame liền nhau.
- Frag: với mỗi track nhãn, lấy số đoạn frame được khớp liên tục trừ 1.

Số nhóm đo ra khớp hết với thẻ báo cáo, nên phần giảm của v2 là có thật chứ không phải do cách đo. So với v1, v2 khớp ít hơn 245 hộp (5683 xuống 5438), IDSW tăng thêm 45 (49 lên 94), Frag tăng thêm 18 (207 lên 225).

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

Sequence 02 có IDSW từ 0 lên 11, còn sequence 03 thì precision thấp ở cả hai bản (khoảng 85–86%), thấp hơn hẳn mấy sequence khác.

## Giao thức đã kiểm

- Ngưỡng IoU: BEV IoU ≥ 0,3, đúng như đội mô hình dùng (cũng là mặc định của evalkit).
- Cách khớp: tham lam, cặp có IoU cao nhất được nhận trước.
- Có xét class không: không.
- Cách gộp sequence: cộng tử số và mẫu số của 5 sequence rồi mới chia.
- Nếu có số không khớp công bố: không có số nào lệch. Mình vẫn thử đổi `--iou` và `--consecutive-idsw` để xem kết luận có đổi không (bảng dưới).

## Thử đổi giao thức

Chạy thêm `--iou 0.5` và `--consecutive-idsw` cho cả v1 và v2, số gộp 5 sequence:

| Phép thử | Bản | Recall | Precision | IDSW | Frag |
| --- | --- | --- | --- | --- | --- |
| Mặc định (IoU 0,3) | v1 | 83,4% (5683/6816) | 96,8% (5683/5869) | 49 | 207 |
| Mặc định (IoU 0,3) | v2 | 79,8% (5438/6816) | 95,9% (5438/5673) | 94 | 225 |
| `--iou 0.5` | v1 | 82,1% (5598/6816) | 95,4% (5598/5869) | 48 | 221 |
| `--iou 0.5` | v2 | 78,6% (5359/6816) | 94,5% (5359/5673) | 92 | 233 |
| `--consecutive-idsw` | v1 | 83,4% (5683/6816) | 96,8% (5683/5869) | 27 | 207 |
| `--consecutive-idsw` | v2 | 79,8% (5438/6816) | 95,9% (5438/5673) | 51 | 225 |

Với IoU 0,5 thì recall và precision đều giảm khoảng 1,2–1,4 điểm, Frag tăng lên, nhưng v2 vẫn thua v1 khoảng 3,5 điểm recall và IDSW vẫn gần gấp đôi (48 và 92). Nếu chỉ đếm IDSW khi hai lần khớp nằm ở hai frame liền nhau thì IDSW giảm còn 27 (v1) và 51 (v2), v2 vẫn gần gấp đôi. Nên dù đổi cách đo thì v2 vẫn tệ hơn v1.

Có một điểm mình để ý: gần một nửa số IDSW xảy ra sau khi track bị mất khớp ít nhất 1 frame (v1 là 22/49, v2 là 43/94), nên khi xem IDSW cũng nên xem Frag cùng lúc.
