# Tái lập số liệu — Nhóm MaiQuangKhai

Lệnh đã chạy (dán nguyên văn):

```sh
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
```

Các lệnh kiểm thử độ nhạy giao thức đã chạy thêm:

```sh
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --v1 --iou 0.7
python -m evalkit --metrics all --iou 0.7
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
```

## Gộp 5 sequence (BEV IoU ≥ 0,3)

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% (0,8338) | 83,4% (83,38%) | 0,0 điểm % | 5683 / 6816 | Khớp hoàn toàn theo giao thức công bố |
| Recall | v2 | 79,8% (0,7978) | 79,8% (79,78%) | 0,0 điểm % | 5438 / 6816 | Khớp hoàn toàn theo giao thức công bố (giảm 3,6 điểm % so với v1, −245 TP) |
| Precision | v1 | 96,8% (0,9683) | 96,8% (96,83%) | 0,0 điểm % | 5683 / 5869 | Khớp hoàn toàn theo giao thức công bố |
| Precision | v2 | 95,9% (0,9586) | 95,9% (95,86%) | 0,0 điểm % | 5438 / 5673 | Khớp hoàn toàn theo giao thức công bố (giảm 1,0 điểm % so với v1) |
| IDSW | v1 | 49 | 49 | 0 | 49 sự kiện (đếm trên track nhãn qua cả khoảng không khớp) | Khớp hoàn toàn; nếu bật `--consecutive-idsw` chỉ còn 27 |
| IDSW | v2 | 94 | 94 | 0 | 94 sự kiện (đếm trên track nhãn qua cả khoảng không khớp) | Khớp hoàn toàn (tăng +45); nếu bật `--consecutive-idsw` là 51 |
| Frag | v1 | 207 | 207 | 0 | 207 đoạn đứt (tổng `(số đoạn khớp liên tiếp − 1)` trên từng track nhãn) | Khớp hoàn toàn |
| Frag | v2 | 225 | 225 | 0 | 225 đoạn đứt (tổng `(số đoạn khớp liên tiếp − 1)` trên từng track nhãn) | Khớp hoàn toàn (tăng +18) |

Recall = TP / số hộp nhãn (`6816`). Precision = TP / số hộp dự đoán (`5869` ở v1, `5673` ở v2). IDSW đếm số lần pred ID của lần khớp hiện tại khác pred ID của lần khớp gần nhất trước đó trên cùng track nhãn (bất kể có frame trống ở giữa hay không). Frag là tổng `(số đoạn frame khớp liên tiếp − 1)` trên mỗi track nhãn có ít nhất một lần khớp.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1450 | 1431 | 86,1% (1431/1662) | 98,7% (1431/1450) | 18 | 57 |
| sequence_02 | 1079 | 987 | 987 | 91,5% (987/1079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1155 | 1006 | 869 | 75,2% (869/1155) | 86,4% (869/1006) | 12 | 33 |
| sequence_04 | 1422 | 1125 | 1110 | 78,1% (1110/1422) | 98,7% (1110/1125) | 10 | 50 |
| sequence_05 | 1498 | 1301 | 1286 | 85,8% (1286/1498) | 98,8% (1286/1301) | 9 | 41 |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1662 | 1378 | 1350 | 81,2% (1350/1662) | 98,0% (1350/1378) | 25 | 62 |
| sequence_02 | 1079 | 941 | 931 | 86,3% (931/1079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1155 | 969 | 825 | 71,4% (825/1155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1422 | 1099 | 1071 | 75,3% (1071/1422) | 97,5% (1071/1099) | 20 | 54 |
| sequence_05 | 1498 | 1286 | 1261 | 84,2% (1261/1498) | 98,1% (1261/1286) | 16 | 43 |

*Lưu ý theo từng sequence:* Cả 5 sequence đều khớp chính xác với số liệu trong `student_pack/model_report.json` (sai lệch `0`). Mức giảm recall xảy ra ở cả 5 sequence (mạnh nhất ở `sequence_02` −5,2 điểm % và `sequence_01` −4,9 điểm %), đồng thời IDSW tăng ở cả 5 sequence (từ 0 lên 11 ở `sequence_02`, và xấp xỉ gấp đôi ở `sequence_03`, `04`, `05`). Riêng `sequence_03` có Precision thấp bất thường ở cả hai phiên bản (`86,4%` ở v1 và `85,1%` ở v2 so với `97,5%–100,0%` ở 4 sequence còn lại).

## Giao thức đã kiểm và độ nhạy

- **Ngưỡng IoU:** `0,3` (BEV 2D, bỏ qua `z` và `h`).
- **Cách khớp:** Tham lam (greedy) theo cặp có BEV IoU cao nhất trước trong từng frame.
- **Có xét class không:** Không (`class_agnostic: true`).
- **Cách gộp sequence:** Cộng tổng tử số và mẫu số qua 5 sequence rồi mới chia (micro-average).
- **Kiểm tra chênh lệch với số công bố:** Số đo của nhóm khớp 100% với `model_report.json` cả ở bảng gộp và 5 bảng theo sequence.
- **Kiểm tra độ nhạy kết luận khi thay đổi giao thức:**

| Phép thử giao thức | Recall v1 (TP/GT) | Recall v2 (TP/GT) | Chênh lệch Recall | Precision v1 → v2 | IDSW v1 → v2 | Frag v1 → v2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Mặc định (`--iou 0.3`) | 83,4% (5683/6816) | 79,8% (5438/6816) | −3,6 điểm % | 96,8% → 95,9% | 49 → 94 | 207 → 225 |
| Siết ngưỡng (`--iou 0.5`) | 82,1% (5598/6816) | 78,6% (5359/6816) | −3,5 điểm % | 95,4% → 94,5% | 48 → 92 | 221 → 233 |
| Siết chặt (`--iou 0.7`) | 70,3% (4792/6816) | 66,2% (4509/6816) | −4,2 điểm % | 81,6% → 79,5% | 47 → 87 | 345 → 329 |
| `--consecutive-idsw` (`iou 0.3`) | 83,4% (5683/6816) | 79,8% (5438/6816) | −3,6 điểm % | 96,8% → 95,9% | 27 → 51 | 207 → 225 |

**Kết luận về độ nhạy:** Xu hướng suy giảm recall từ v1 xuống v2 (`−3,5` đến `−4,2` điểm %) và xu hướng IDSW tăng xấp xỉ gấp đôi (`49→94` hoặc `27→51`) **không nhạy** với ngưỡng IoU hay quy tắc đếm IDSW liền kề — đây là suy giảm thực sự chứ không phải nhiễu do cách đo.
