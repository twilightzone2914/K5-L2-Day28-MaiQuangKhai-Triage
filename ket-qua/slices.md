# Cắt lát và phân tích theo thời gian — Nhóm MaiQuangKhai

Mọi tỉ lệ đều ghi kèm tử số / mẫu số (`TP / số hộp nhãn`) trên cùng tập hộp nhãn cho cả v1 và v2 theo giao thức mặc định (BEV IoU ≥ 0,3, không xét class). Không có lát nào trong bảng chính có mẫu số dưới 30.

## 1. Bảng cắt lát tổng hợp

| Nhóm lát | Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Chênh lệch (v2 − v1) | Nhận xét |
| --- | --- | --- | ---: | ---: | ---: | --- |
| **Khoảng cách** | 0–10 m | Khoảng cách BEV `hypot(x, y) < 10 m` | 92,3% (492/533) | 91,2% (486/533) | −1,1 điểm % | Ổn định ở gần xe thu |
| | 10–20 m | `10 ≤ hypot(x, y) < 20 m` | 89,2% (1044/1171) | 80,8% (946/1171) | **−8,4 điểm %** | Suy giảm mạnh nhất theo khoảng cách (−98 TP) |
| | 20–30 m | `20 ≤ hypot(x, y) < 30 m` | 84,8% (1077/1270) | 79,1% (1004/1270) | −5,7 điểm % | Giảm đáng kể (−73 TP) |
| | 30–50 m | `30 ≤ hypot(x, y) < 50 m` | 83,2% (1985/2386) | 80,4% (1919/2386) | −2,8 điểm % | Giảm nhẹ (−66 TP) |
| | ≥ 50 m | `hypot(x, y) ≥ 50 m` | 74,5% (1085/1456) | 74,4% (1083/1456) | −0,1 điểm % | Recall thấp ở cả hai bản, gần như không đổi |
| **Class** | Class 1 | `cls == 1` (xe con, med `4,42×1,80×1,55` m) | 82,8% (3808/4597) | 82,4% (3787/4597) | −0,5 điểm % | Gần như giữ nguyên (−21 TP) |
| | Class 2 | `cls == 2` (xe tải/bán tải, med `5,99×2,36×2,43` m) | 91,0% (202/222) | 91,0% (202/222) | 0,0 điểm % | Không đổi (không cải thiện như tuyên bố) |
| | Class 3 | `cls == 3` (xe buýt/cỡ lớn, med `12,00×2,90×3,23` m) | 80,6% (125/155) | 80,6% (125/155) | 0,0 điểm % | Không đổi (không cải thiện như tuyên bố) |
| | Class 4 | `cls == 4` (xe 2 bánh, med `2,30×0,80×1,40` m) | 83,9% (1107/1320) | 82,8% (1093/1320) | −1,1 điểm % | Giảm nhẹ (−14 TP) |
| | **Class 5** | `cls == 5` (người đi bộ, med `0,80×0,80×1,70` m) | **84,5% (441/522)** | **44,3% (231/522)** | **−40,2 điểm %** | **Suy giảm đột biến (−210 TP = 85,7% tổng mức tụt)** |
| **Điểm LiDAR** | **< 8 điểm (gộp)** | `n_points < 8` (`src=label` trong `support.csv`) | **8,2% (73/888)** | **8,0% (71/888)** | −0,2 điểm % | Cực thấp ở cả v1 và v2 (chủ yếu không có điểm) |
| | — `0` điểm | `n_points == 0` | 7,1% (46/649) | 6,9% (45/649) | −0,2 điểm % | 649 hộp nhãn hoàn toàn trống điểm LiDAR |
| | — `1–7` điểm | `1 ≤ n_points < 8` | 11,3% (27/239) | 10,9% (26/239) | −0,4 điểm % | Vật quá thưa điểm ở cả hai bản |
| | 8–19 điểm | `8 ≤ n_points < 20` | 93,8% (1010/1077) | 91,5% (985/1077) | −2,3 điểm % | Tốt trên cả hai bản |
| | 20–49 điểm | `20 ≤ n_points < 50` | 91,5% (1353/1479) | 85,3% (1262/1479) | −6,2 điểm % | Giảm trên vùng đủ điểm (−91 TP) |
| | ≥ 50 điểm | `n_points ≥ 50` | 96,3% (3247/3372) | 92,5% (3120/3372) | −3,8 điểm % | Hộp rất dày điểm nhưng v2 vẫn sót (−127 TP) |
| **Vị trí sequence** | Đầu (f0–19) | `0 ≤ frame ≤ 19` | 88,0% (2427/2758) | 83,8% (2310/2758) | −4,2 điểm % | Tụt mạnh ở v2 trên cả đoạn đầu |
| | Giữa (f20–39) | `20 ≤ frame ≤ 39` | 83,2% (1808/2174) | 79,2% (1722/2174) | −4,0 điểm % | Có cụm lỗi đột biến ở `sequence_03`, `04` |
| | Cuối (f40–59) | `40 ≤ frame ≤ 59` | 76,9% (1448/1884) | 74,6% (1406/1884) | −2,2 điểm % | Thấp ở cả v1 và v2 (`seq_01, 03, 05`) |
| **Khoảng đứt** | Quanh gap (`\|f−g\| ≤ 1`) | Trong vòng 1 frame quanh `ego["T"][g] == None` | 88,8% (757/852) | 85,2% (726/852) | −3,6 điểm % | Tỉ lệ giảm ngang phần còn lại |
| | Cạnh gap (`f ∈ {g−1, g}`) | Ngay trước và tại frame đứt | 93,2% (544/584) | 88,2% (515/584) | −5,0 điểm % | Bị ảnh hưởng rõ hơn ở frame sát mép đứt |
| | Ngoài gap (`\|f−g\| > 1`) | Các frame không sát khoảng đứt | 82,6% (4926/5964) | 79,0% (4712/5964) | −3,6 điểm % | Tỉ lệ giảm giống quanh gap |

## 2. Lát nào làm thay đổi bức tranh chung (suy giảm nhiều nhất từ v1 sang v2)?

1. **Lát Class 5 (người đi bộ — `cls == 5`) đảo ngược hoàn toàn kết luận ban đầu:**
   - Trong toàn bộ 6.816 hộp nhãn, v2 mất `245` TP (`5683 → 5438`). Riêng **Class 5** tụt từ **84,5% (441/522)** xuống **44,3% (231/522)** (`−40,2` điểm %, mất **210 TP**, chiếm **85,7%** tổng mức suy giảm recall của cả hệ thống).
   - Ngay cả khi chỉ xét các hộp **đủ dày điểm LiDAR (`n_points ≥ 8`)**, Class 5 vẫn tụt từ **94,5% (433/458)** xuống **49,1% (225/458)** (`−45,4` điểm %), trong khi các class 1–4 chỉ giảm `0,0` đến `−1,2` điểm % (Class 1: `94,8% → 94,3%`; Class 2: `94,8% → 94,8%`; Class 3: `92,6% → 92,6%`; Class 4: `94,2% → 93,0%`).
   - Điều này trực tiếp **bác bỏ tuyên bố** của đội mô hình rằng *"v2 giảm nhẹ recall do nhãn, nhưng ổn định hơn ở xe lớn"*: thực tế xe lớn (Class 2, Class 3) không hề cải thiện (`0,0` điểm %), còn phần lớn suy giảm recall nằm tập trung ở **mô hình v2 bỏ sót Class 5** ở tầm gần–trung bình (**10–20 m** giảm `−8,4` điểm %, **≥ 20 điểm LiDAR** vẫn giảm `−3,8` đến `−6,2` điểm %).

## 3. Lát nào có recall thấp ở cả hai bản (khả năng không phải do lỗi v2)?

1. **Hộp nhãn `< 8 điểm LiDAR`:** Recall chỉ đạt **8,2% (73/888)** ở v1 và **8,0% (71/888)** ở v2. Trong đó riêng nhóm **`0 điểm` LiDAR** (`649` hộp) chỉ đạt **7,1% (46/649)** ở v1 và **6,9% (45/649)** ở v2. Khi hộp nhãn gần như hoặc hoàn toàn không có điểm phản xạ (do bị che khuất, xa hoặc lệch quy trình/nhãn), cả hai phiên bản mô hình đều không thể phát hiện.
2. **Hộp nhãn ở xa `≥ 50 m`:** Recall đạt **74,5% (1085/1456)** ở v1 và **74,4% (1083/1456)** ở v2 (chênh chỉ `−0,1` điểm %), phản ánh giới hạn vật lý thưa điểm của cảm biến ở cự ly xa (`SNS`) hoặc phạm vi gán nhãn.

## 4. Phân tích theo thời gian và khoảng đứt dữ liệu

- **Lát theo vị trí sequence tách biệt rõ theo từng sequence:**
  - `sequence_01` (không có khoảng đứt): đoạn đầu (`f0–19`) và giữa (`f20–39`) đạt `91,8%–92,4%` (v1) / `85,7%–87,2%` (v2), nhưng đoạn cuối (`f40–59`) giảm ở cả hai bản xuống **77,9% (546/701)** ở v1 và **74,0% (519/701)** ở v2; các frame có nhiều track lỗi đồng thời nhất là `f48` (`17` episode), `f50` (`16`) và `f54` (`16`).
  - `sequence_02` (khoảng đứt trước `f28, f49, f52`): recall đồng đều trên cả 3 đoạn (`90,8%–92,6%` ở v1 và `84,9%–88,2%` ở v2), độ chênh `−4,4` đến `−5,9` điểm % dàn đều theo thời gian.
  - **`sequence_03` (khoảng đứt trước `f5` (`Δt = 13,5 s`) và `f21` (`Δt = 2,0 s`)) — cụm lỗi đồng loạt lớn nhất:**
    - Đoạn đầu (`f0–19`) đạt **93,5% (458/490)** ở v1 và **88,0% (431/490)** ở v2.
    - Đến `f21` (tại khoảng đứt), recall vẫn đạt **96,2% (51/53)** (v1) và **90,6% (48/53)** (v2) với `0 FP`.
    - **Ngay từ `f22` trở đi (sau khoảng đứt `f21`)**, cả v1 và v2 sụp đổ giống hệt nhau: tại `f22`, recall rơi xuống **5,7% (2/35)** ở cả hai bản (`21/35` hộp nhãn có `0` điểm LiDAR), kèm **38 FP** (v1) và **34 FP** (v2); tại `f23`, recall còn **4,2% (1/24)** (`18/24` hộp nhãn `0` điểm), kèm **30 FP** (v1) và **29 FP** (v2); tình trạng lặp lại ở `f24–f27` (`TP = 1` ở mỗi frame). Đây là dấu hiệu điển hình của **lỗi quy trình/đồng bộ dữ liệu sau khoảng đứt (`PRC`)**, đồng thời giải thích vì sao Precision của riêng `sequence_03` tụt xuống `86,4%` (v1) / `85,1%` (v2).
  - **`sequence_04` (khoảng đứt trước `f4`, `f7` (`Δt = 2,0 s`)):** Recall thấp ở cả v1 và v2 trong đoạn `f0–39` (`74,1%–74,7%` ở v1; `70,1%–72,3%` ở v2) rồi tăng lên `91,0%` / `90,0%` ở `f40–59`. Cụm lỗi dồn mạnh ở `f19–f24` (đỉnh `f23` với `40` episode đồng thời và `f24` với `31` episode): có tới `15–28` hộp nhãn mỗi frame có **`0` điểm LiDAR** (`f24`: `28/52` hộp `0` điểm, recall `48,1%` v1 / `46,2%` v2), sau đó ngay tại `f25` số hộp `0` điểm về `0` và recall nhảy lên **96,9% (31/32)** ở cả hai bản.
  - **`sequence_05` (5 khoảng đứt trước `f3, f20, f26, f29, f36`):** Đoạn `f0–39` đạt `90,0%–92,4%` (v1) / `88,2%–90,1%` (v2), nhưng đoạn cuối `f40–59` tụt giống nhau ở cả hai bản xuống **66,0% (206/312)** (v1) và **65,7% (205/312)** (v2), tập trung ở cụm `f42–f47` (đỉnh `f45` với `22` episode `miss` và `f46` recall `37,5% (9/24)` khi `18/24` hộp nhãn có `0` điểm LiDAR).
- **Về IDSW quanh khoảng đứt:** Tổng IDSW tăng mạnh từ `49` (v1) lên `94` (v2), nhưng phần lớn sự kiện đổi ID phía nhãn nằm **ngoài khoảng đứt** (`v1: 9 gần gap / 40 ngoài gap`; `v2: 12 gần gap / 82 ngoài gap`). Do đó sự gia tăng IDSW của v2 chủ yếu xuất phát từ theo dõi kém trên chuỗi liên tục (hoặc nhãn/đứt quãng cục bộ), không chỉ riêng tại các điểm đứt `ego = null`.
