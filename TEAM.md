# Thành viên và phân công · Day 28

- **Tên nhóm:** `MaiQuangKhai`
- **Mã nhóm dùng cho evalkit và giao diện:** `N04` *(2–24 ký tự in hoa không dấu, số, `-` hoặc `_`; giữ nguyên đến lúc nộp)*

| Họ và tên | MSSV | Vai trò | Phần việc |
| --- | --- | --- | --- |
| Mai Quang Khải | `2A202603204` | P1 · Trưởng đánh giá | Dẫn T2–T3 (10–45′): chạy `evalkit`, chốt giao thức đo (IoU, cách khớp, cách đếm IDSW/Frag), hoàn thiện `ket-qua/metrics_repro.md` và `ket-qua/slices.md` (đủ tử số/mẫu số); hỗ trợ đối chiếu nhanh số liệu v1/v2 khi cần; phân loại 8 episode và phản biện chéo ≥ 5 episode ở T4; viết báo cáo cá nhân & exit ticket |
| Nguyễn Gia Huy | `2A202603215` | P2 · Trưởng phân loại | Dẫn T4 (45–90′): xuất `ket-qua/sample40.json`, điều phối phân loại 40 episode, hợp nhất `ket-qua/triage.json`, rà xung đột và kiểm đủ 40/40 bằng chứng có số, gửi mốc phút 90; phân loại 12 episode và phản biện chéo ≥ 5 episode ở T4; viết báo cáo cá nhân & exit ticket |
| Đoàn Quang Minh | `2A202603228` | P3 · Trưởng sửa nhãn kiêm P5 · Điều phối | Dẫn T1, T5 (90–110′) và điều phối cả buổi: hoàn thiện `TEAM.md`, chạy `check_setup.py`, giữ mốc giờ, kiểm quy định bảo mật dữ liệu VinFast và danh sách file stage; tổng hợp căn cứ LiDAR lập và kiểm tra thứ tự thao tác `ket-qua/fixes.csv` (≤ 30 dòng), tạo/push tag `fixes-d28` (110′) và `nop-d28` (135′); phân loại 10 episode và phản biện chéo ≥ 5 episode ở T4; viết báo cáo cá nhân & exit ticket |
| Nguyễn Quốc Khánh | `2A202603238` | P4 · Trưởng báo cáo | Dẫn T6 (110–135′): tính recall có trọng số theo class, biên tập `report/team/group_report.md`, `ket-qua/decision.md` và `ket-qua/present.pdf` (5 slide), chịu trách nhiệm chốt quyết định Release / Hold / Rework và điều phối phần trình bày; phân loại 10 episode và phản biện chéo ≥ 5 episode ở T4; viết báo cáo cá nhân & exit ticket |

| Mã | Vai trò | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`, giữ `metrics_repro.md` và `slices.md`; mọi số đều có tử số và mẫu số |
| P2 | Trưởng phân loại | T4 (45–90′) | Giữ `triage.json`; mỗi nguyên nhân gốc có bằng chứng bằng số |
| P3 | Trưởng sửa nhãn | T5 (90–110′) | Giữ `fixes.csv`; mỗi thao tác sửa có bằng chứng LiDAR ghi kèm |
| P4 | Trưởng báo cáo | T6 (110–135′) | Giữ `report/team/group_report.md`, `decision.md`, `present.pdf` |
| P5 | Điều phối | cả buổi | Giữ giờ, kiểm mốc nộp và tag, giữ quy tắc bảo mật dữ liệu |

Trưởng đánh giá dẫn cả T2 và T3. Nhóm 5 người có Điều phối riêng. Nhóm 4 người giao Trưởng sửa nhãn kiêm Điều phối. Ở T4, chia 40 episode cho cả nhóm và phản biện chéo ít nhất 5 episode của người khác mỗi người.

Điền tệp này trước phút 10. Dùng mã nhóm 2–24 ký tự gồm chữ in hoa không dấu, số, dấu - hoặc _. Giữ nguyên mã đến lúc nộp. Từng thành viên ghi phần đóng góp và điều đã học vào [mẫu báo cáo cá nhân](templates/individual_report.md).

## Phân công mẫu 40 episode · T4

Mẫu cố định: `ket-qua/sample40.json`, mã nhóm `N04`, phiên bản `v2`, BEV IoU `0.3`. Số thứ tự dưới đây tính từ 1 theo đúng thứ tự trong mảng `sample`; không thay đổi danh sách hoặc thứ tự của mẫu.

Căn cứ: số lượng mỗi người theo bảng thành viên ở dòng 8–11 của tệp này; phản biện chéo ít nhất 5 episode theo dòng 21; chia mẫu và hợp nhất theo `docs/lab-day28.html`, dòng 220; hai tệp nộp theo `SUBMISSION.md`, dòng 25 và 35.

Chia các đoạn liên tiếp và vòng phản biện dưới đây là phương án triển khai của nhóm. Đề bài không chỉ định cụ thể episode nào cho từng người.

| Thành viên | Mã | Episode tự phân loại (STT) | Số lượng | Phản biện chéo (STT) | Người phụ trách phần được phản biện |
| --- | --- | --- | ---: | --- | --- |
| Mai Quang Khải | P1 | 1–8 | 8 | 9–13 | P2 |
| Nguyễn Gia Huy | P2 | 9–20 | 12 | 21–25 | P3 |
| Đoàn Quang Minh | P3 | 21–30 | 10 | 31–35 | P4 |
| Nguyễn Quốc Khánh | P4 | 31–40 | 10 | 1–5 | P1 |

Đối chiếu mã episode để tránh nhầm với số frame hoặc số track. Dấu `—` ở cột phản biện nghĩa là chưa phân công phản biện bổ sung cho episode đó.

| STT | Mã episode | Người phân loại | Người phản biện |
| ---: | --- | --- | --- |
| 1 | `03-size-L1272-21` | P1 | P4 |
| 2 | `05-id-L1423-33` | P1 | P4 |
| 3 | `05-id-P20309-33` | P1 | P4 |
| 4 | `01-id-L1329-38` | P1 | P4 |
| 5 | `01-yaw-L1416-50` | P1 | P4 |
| 6 | `04-id-P20164-23` | P1 | — |
| 7 | `01-cls-L1434-58` | P1 | — |
| 8 | `04-id-L1337-32` | P1 | — |
| 9 | `01-yaw-L1401-55` | P2 | P1 |
| 10 | `01-id-L1106-55` | P2 | P1 |
| 11 | `03-id-L1329-51` | P2 | P1 |
| 12 | `01-id-L1106-26` | P2 | P1 |
| 13 | `05-yaw-L1227-11` | P2 | P1 |
| 14 | `03-id-L1329-47` | P2 | — |
| 15 | `04-yaw-L1362-35` | P2 | — |
| 16 | `02-id-P20042-6` | P2 | — |
| 17 | `05-size-L1366-26` | P2 | — |
| 18 | `01-size-L1411-49` | P2 | — |
| 19 | `05-id-P20081-16` | P2 | — |
| 20 | `02-size-L1133-3` | P2 | — |
| 21 | `01-id-P20231-43` | P3 | P2 |
| 22 | `03-id-L1108-5` | P3 | P2 |
| 23 | `05-size-L1420-32` | P3 | P2 |
| 24 | `05-cls-L1181-6` | P3 | P2 |
| 25 | `03-fp-P20131-27` | P3 | P2 |
| 26 | `01-miss-L1448-56` | P3 | — |
| 27 | `04-miss-L1302-22` | P3 | — |
| 28 | `01-miss-L1214-17` | P3 | — |
| 29 | `05-miss-L1206-9` | P3 | — |
| 30 | `03-fp-P20000-0` | P3 | — |
| 31 | `05-miss-L1502-42` | P4 | P3 |
| 32 | `05-miss-L1230-13` | P4 | P3 |
| 33 | `04-miss-L1371-38` | P4 | P3 |
| 34 | `01-miss-L1449-56` | P4 | P3 |
| 35 | `03-fp-P20267-30` | P4 | P3 |
| 36 | `03-miss-L1126-5` | P4 | — |
| 37 | `05-miss-L1537-43` | P4 | — |
| 38 | `02-miss-L1221-15` | P4 | — |
| 39 | `04-miss-L1183-11` | P4 | — |
| 40 | `03-fp-P20140-22` | P4 | — |

Mỗi người phân loại phần được giao và xuất phần `triage.json` của mình để P2 nhập vào bản nhóm; xử lý các mục trùng hoặc xung đột trước khi xuất bản cuối. Mỗi mục cần mã nguyên nhân và bằng chứng có số, theo `docs/lab-day28.html`, dòng 217–220. Giữ các bản xuất tạm ngoài Git theo `SUBMISSION.md`, dòng 40.

P2 kiểm đủ 40/40 mục đã gán, 40/40 bằng chứng có số, mẫu khớp giao diện, rồi bàn giao `ket-qua/triage.json` và `ket-qua/sample40.json` ở mốc phút 90; căn cứ `CHECKPOINTS.md`, dòng 10 và `SUBMISSION.md`, dòng 35.
