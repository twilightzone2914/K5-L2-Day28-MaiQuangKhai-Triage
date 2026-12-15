# CVAT 3D Pre-Close Track Health & Auto-QC Gate (`src/tinh-nang/`)

Công cụ kiểm tra sức khỏe track 3D tự động (mở rộng `evalkit`, chỉ dùng `numpy`), hiện thực tính năng #1 trong [ket-qua/cvat_features.md](../../ket-qua/cvat_features.md).

## Cách chạy (từ thư mục gốc repo, cần `student_pack/`)

```sh
python3 src/tinh-nang/track_health_qc.py
python3 src/tinh-nang/track_health_qc.py --verify-triage ket-qua/triage.json
python3 src/tinh-nang/track_health_qc.py --seq sequence_05 --detail
```

## Tóm tắt kết quả đo (trên `student_pack/` 5 sequence · 6.816 hộp nhãn)

- **Thời gian quét:** `0,37 giây` cho `6.816` hộp / `1.763` track / `300` frame.
- **Cảnh báo tự động:** `3` cặp tráo ID (`id_swap`), `33` cặp hộp trùng `BEV IoU ≥ 0,5` (`duplicate`), `49` frame có `≥ 5` hộp `0` điểm (`zero_pt_cluster`), `137` bước nhảy `yaw ≥ 90°`, `398` bước nhảy `size ≥ 1,3×`.
- **Đối chiếu `ket-qua/triage.json`:** Tự động gắn cờ **`7/8` (`87,5%`)** ca `LBL` và **`2/3` (`66,7%`)** ca `PRC` mà không dùng dự đoán v1/v2.

## Giới hạn

- Không phát hiện được lỗi thiếu nhãn hoàn toàn (`missing label` kiểu `fp` kéo dài) vì cố ý không đọc `predictions.csv`.
- Chưa nhúng trực tiếp thành extension UI trong CVAT; chạy như bước cổng kiểm (Auto-QC gate) trước khi đóng job/bàn giao.
