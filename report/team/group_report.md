# Báo cáo gửi đội mô hình — Nhóm MaiQuangKhai (N04)

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Tái lập trên 5 sequence (6.816 hộp nhãn) khớp 100% thẻ công bố: recall gộp giảm từ 83,4% (v1) xuống 79,8% (v2, mất 245 TP) và IDSW tăng từ 49 lên 94, nhưng nguyên nhân chính không phải do nhãn mà là **v2 suy giảm đột biến trên người đi bộ (Class 5: 84,5% → 44,3%)** và mất ổn định theo dõi. Ngoài ra còn có lỗi quy trình sau khoảng đứt ở `sequence_03`, vùng mất điểm cảm biến và một số lỗi nhãn cục bộ nên cần **Rework** mô hình v2 trước khi phát hành.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp v1 = **83,4%** (`5683 / 6816`), v2 = **79,8%** (`5438 / 6816`). Chênh lệch = **−3,6 điểm phần trăm** (`−245 TP`); Precision gộp giảm `96,8% → 95,9%` (`5683/5869 → 5438/5673`), Frag tăng `207 → 225`.

| Nguyên nhân | Số episode trong mẫu v2 | Số đã phân loại dùng làm mẫu số |
| --- | ---: | ---: |
| MDL | 20 | 40 |
| LBL | 8 | 40 |
| SNS | 9 | 40 |
| PRC | 3 | 40 |

**Giới hạn quy đổi nguyên nhân:** Từ mẫu 40 episode (trên tổng 1.009 episode v2), **chưa đủ chứng cứ để quy phần chênh lệch recall v1 → v2 theo 4 tỉ lệ 20/8/9/3**, vì công cụ lấy mẫu ưu tiên tối đa 24 episode cấu trúc (`id`, `cls`, `yaw`, `size`) trước `miss`/`fp` dài ≥ 3 frame và chỉ mô tả lỗi của v2 (nhiều ca `SNS`, `PRC`, `LBL` xảy ra giống nhau ở cả v1). Tuy nhiên, khi **đối chiếu từng hộp trên cùng frame giữa v1 và v2** (`6816` hộp nhãn dùng chung): có **245 hộp v1 khớp nhưng v2 bỏ sót** và **0 hộp v2 khớp nhưng v1 bỏ sót**; **243/245** hộp mất mới có `≥ 8` điểm LiDAR, trong đó riêng **Class 5 (người đi bộ)** chiếm **210/245 hộp (85,7%)** (`441/522 → 231/522`). Nhóm **1.133 hộp cả v1 và v2 cùng bỏ sót** phản ánh giới hạn nền của cảm biến, nhãn và quy trình.

## Căn cứ sửa nhãn

Đã nộp `ket-qua/fixes.csv` trên remote (đã đẩy tag `fixes-d28` tại commit `bd95c92`, cần `git fetch --tags` để đồng bộ về máy cục bộ) gồm **4 thao tác** sửa nhãn dựa trên điểm LiDAR (không sửa theo dự đoán v2):
1. **Dòng 1 (`delete_label`, `seq_01`, `f56–59`):** Chọn xóa đoạn nhãn 4 frame ở gần (`13,9 m`) có `0/2/0/0` điểm trong hộp trong khi vùng góc `±15°` vẫn dày (`331–347` điểm) và không có cuboid nhãn khác chắn tia 3D. *Thống nhất căn cứ:* trong `ket-qua/triage.json` mục tương ứng vẫn ghi **`LBL` tạm** (trên BEV vẫn có `48–62` điểm nằm dọc đường nhìn phía trước hộp, chưa loại trừ hoàn toàn vật chắn không được gán nhãn hoặc che khuất một phần do thiếu ảnh camera 2D), nên cần xác nhận thêm ảnh 2D/LiDAR 3D ở hậu kiểm trước khi coi thao tác xóa này là chắc chắn tuyệt đối.
2. **Dòng 2 (`set_size`, `seq_05`):** Khôi phục kích thước `4,21 × 1,86 × 1,52 m` theo trung bình 3 frame trước khi hộp nhãn nhảy đồng thời cả 3 chiều (`+43,9% / +38,2% / +41,2%`) lên `5,65 × 2,64 × 1,96 m`.
3. **Dòng 3 (`delete_label`, `seq_01`):** Xóa track nhãn trùng chồng khít lên track nhãn khác trên cùng một vật (`5` frame, khoảng cách tâm `0,04–0,18 m`, IoU `0,88–0,96`, số điểm bằng nhau `56/80/108`).
4. **Dòng 4 (`set_yaw`, `seq_01`):** Chỉnh góc hướng 1 frame từ `90,0°` (`1,5708 rad`) về `270,0°` (`4,7124 rad`) cho khớp chuỗi chuyển động LiDAR các frame kề (`262°–290°`).
*(Phần mức cải thiện chất lượng nhãn khôi phục sẽ cập nhật sau khi coach chấm và trả kết quả tổng hợp.)*

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| ---: | --- | --- | --- | --- |
| 1 | **MDL** | Class 5 tụt `84,5% → 44,3%` (`441/522 → 231/522`); ở `n_points ≥ 8` vẫn tụt `94,5% → 49,1%` (`433/458 → 225/458`), tầm `< 20 m` còn `26,5%` (`35/132`). Class 2 (`91,0%`) & Class 3 (`80,6%`) không đổi (`0,0` điểm %), nhưng v2 co chiều dài Class 3 còn `0,57–0,65×` nhãn; `20/40` mẫu là `MDL`; IDSW ngoài gap `40 → 82`. | Huấn luyện lại / hiệu chỉnh ngưỡng tin cậy cho Class 5 tầm gần–trung; sửa hồi quy kích thước Class 3, lật yaw `180°` và bộ liên kết track. | **P0** |
| 2 | **PRC** | Sau khoảng đứt `f21` của `sequence_03`, recall v1 & v2 tại `f22` cùng rơi xuống `5,7%` (`2/35`) với `21/35` hộp `0` điểm, kèm `38 FP` (v1) và `34 FP` (v2); thử dịch 1 frame tăng IoU lên `0,86–0,92`; tại gap `f5` (`Δt = 13,5 s`), `3/3` track khớp cùng reset ID ở cả hai bản (`3/40` mẫu). | Kiểm tra log đồng bộ timestamp–frame sau khoảng đứt ở `sequence_03` (`f22+`); thống nhất quy tắc xử lý ID qua khoảng đứt `ego = null`. | **P1** |
| 3 | **LBL** | `8/40` mẫu là `LBL` (2 ca tráo ID giữa 2 track nhãn ở `seq_01`/`seq_05`, 2 ca trùng hộp khác class ở `seq_01`, 1 ca nhảy đồng thời 3 chiều kích thước `43,9%/38,2%/41,2%` ở `seq_05`, 2 ca mã tạm cần ảnh/3D). Toàn gói có `289` hộp `< 8` điểm ở `< 30 m` (recall `6,9%` v1 / `6,2%` v2). | Áp các thao tác sửa đã xác minh từ LiDAR trong `fixes.csv`; đối chiếu camera 2D trước khi sửa các hộp gần ít/không điểm. | **P1** |
| 4 | **SNS** | `9/40` mẫu là `SNS`; nhóm `< 8` điểm đạt `8,2%` (`73/888`, v1) và `8,0%` (`71/888`, v2); nhóm `≥ 50 m` đạt `74,5%` (`1085/1456`) và `74,4%` (`1083/1456`). Ghi nhận vùng mất điểm góc `±15°` làm cả v1 và v2 cùng mất khớp ở `seq_01`, `seq_03`, `seq_04`, `seq_05`. | Kiểm tra log quét LiDAR và bộ lọc tiền xử lý tại các đoạn mất điểm theo vùng; không dùng mẫu vật thưa ở xa để đánh giá riêng mô hình. | **P2** |

## Recall có trọng số theo class

Chọn bộ trọng số dương theo **mức độ rủi ro an toàn cho người đi bộ (đối tượng tham gia giao thông dễ tổn thương — VRU)**: **Class 5 (người đi bộ) = `3`**, **Class 4 (xe 2 bánh) = `2`**, **Class 1, 2, 3 (xe con, xe tải/bán tải, xe buýt có khung vỏ bảo vệ) = `1`**. Lý do: người đi bộ có kích thước nhỏ nhất (`0,80×0,80×1,70 m`), không có vỏ bảo vệ và chịu rủi ro chấn thương cao nhất khi bị bỏ sót ở tầm gần–trung bình; xe 2 bánh đứng mức trung gian. Dùng cùng bộ trọng số và giao thức khớp BEV IoU ≥ 0,3 cho cả hai bản:

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số | Recall thường | IDSW (báo riêng) |
| --- | ---: | ---: | ---: | ---: | ---: |
| v1 | `7.672` | `9.180` | **83,6%** (`83,57%`) | `83,4%` (`5683/6816`) | `49` |
| v2 | `6.993` | `9.180` | **76,2%** (`76,18%`) | `79,8%` (`5438/6816`) | `94` |

**So sánh:** Khi ưu tiên rủi ro an toàn cho người đi bộ, mức suy giảm v1 → v2 tăng **hơn gấp đôi** từ **−3,6 điểm %** (recall thường) lên **−7,4 điểm %** (`−7,40` điểm %, mất `679 / 9.180` đơn vị trọng số), vì riêng Class 5 chiếm `210 × 3 = 630` trong `679` điểm trọng số bị mất. Đồng thời **IDSW tăng gần gấp đôi (`49 → 94`, `+45` lần đổi ID)** và cả khi bật `--consecutive-idsw` vẫn tăng `27 → 51`.

## Quyết định: Rework (mô hình v2 và quy trình khoảng đứt) / Hold cục bộ phần nhãn chưa đủ chứng cứ — điều kiện:

Chỉ cho phép phát hành v2 sau khi khắc phục suy giảm Class 5 (`≥ 84,5%`), lỗi co kích thước Class 3 / lật yaw, hạ IDSW ngoài gap và xử lý đồng bộ sau khoảng đứt `sequence_03`. Chi tiết trong `ket-qua/decision.md`.
