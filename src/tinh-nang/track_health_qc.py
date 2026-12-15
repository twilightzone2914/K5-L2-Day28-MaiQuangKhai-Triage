#!/usr/bin/env python3
"""CVAT 3D Pre-Close Track Health & Auto-QC Gate (Day 28 - Phan nang cao B).

Mo rong evalkit (chi dung numpy) de tu dong quet 5 sequence nhan 3D va phat hien:
  1. SWAP / JUMP: hoan doi ID giua 2 track gan nhau hoac nhay vi tri bat thuong sau khi bu ego.
  2. DUPLICATE: 2 hop nhan khac track_id chong khit (BEV IoU >= 0.5) trong cung 1 frame.
  3. ZERO_PT_CLUSTER: cum frame co nhieu hop nhan 0 diem LiDAR (dac biet sau khoang dut ego).
  4. YAW_JUMP / SIZE_JUMP: huong nhan lat >= 90 do hoac kich thuoc (l, w, h) nhay >= 1.3x.

Chay tu goc repo:
  python3 src/tinh-nang/track_health_qc.py
  python3 src/tinh-nang/track_health_qc.py --seq sequence_01 --detail
  python3 src/tinh-nang/track_health_qc.py --verify-triage ket-qua/triage.json
"""
from __future__ import annotations

import argparse
import collections
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evalkit.core import SEQS, _track_rows, iou_bev, load_seq, wrap  # noqa: E402


def _ego_step(seq: dict, f_prev: int, b_prev: np.ndarray, f_curr: int, b_curr: np.ndarray):
    """Tinh (dx, dy, dist_m, speed_mps) da bu ego giua 2 frame lien ke."""
    if f_curr != f_prev + 1 or seq["ego"][f_curr] is None:
        return None
    p = seq["ego"][f_curr] @ np.array([b_prev[0], b_prev[1], 1.0])
    dx = float(b_curr[0] - p[0])
    dy = float(b_curr[1] - p[1])
    dt = (seq["ts"][f_curr] - seq["ts"][f_prev]) / 1000.0
    dist = math.hypot(dx, dy)
    speed = dist / dt if dt > 0 else 0.0
    return dx, dy, dist, speed, float(p[0]), float(p[1])


def scan_sequence(
    seq_name: str,
    pack: str | None = None,
    dup_iou_thr: float = 0.5,
    yaw_jump_deg: float = 90.0,
    size_ratio_thr: float = 1.3,
    swap_match_m: float = 3.0,
    cluster_zero_thr: int = 5,
) -> dict:
    """Quet 1 sequence va tra ve danh sach canh bao theo 4 nhom suc khoe track."""
    seq = load_seq(seq_name, pack=pack, v1=False)
    L = seq["labels"]
    tracks = _track_rows(L)
    gaps = set(seq["gaps"])

    alerts = {
        "duplicate": [],
        "id_swap": [],
        "traj_jump": [],
        "yaw_jump": [],
        "size_jump": [],
        "zero_pt_cluster": [],
    }

    # 1. Phat hien trung hop nhan trong cung frame (BEV IoU >= dup_iou_thr)
    for f in range(seq["n_frames"]):
        li = np.flatnonzero(L["frame"] == f)
        if len(li) >= 2:
            boxes = L["box"][li]
            for a in range(len(li)):
                for b in range(a + 1, len(li)):
                    v = iou_bev(boxes[a], boxes[b])
                    if v >= dup_iou_thr:
                        ia, ib = int(li[a]), int(li[b])
                        t1, t2 = int(L["id"][ia]), int(L["id"][ib])
                        c1, c2 = int(L["cls"][ia]), int(L["cls"][ib])
                        alerts["duplicate"].append({
                            "seq": seq_name, "frame": f, "tracks": [t1, t2],
                            "classes": [c1, c2], "cls_conflict": c1 != c2,
                            "iou": round(float(v), 3),
                        })

        # 2. Phat hien cum frame co nhieu hop nhan 0 diem LiDAR (nghi PRC / SNS)
        if len(li):
            n_zero = sum(
                1 for idx in li
                if seq["support"].get(("label", f, int(L["id"][idx])), (-1, 0.0))[0] == 0
            )
            if n_zero >= cluster_zero_thr:
                near_gap = any(abs(f - g) <= 2 for g in gaps)
                alerts["zero_pt_cluster"].append({
                    "seq": seq_name, "frame": f, "n_zero": n_zero, "n_gt": int(len(li)),
                    "zero_ratio": round(n_zero / len(li), 3), "near_gap": near_gap,
                })

    # 3. Quet noi bo tung track: nhay yaw, nhay size, va buoc nhay quy dao bu ego
    # Luu buoc chuyen trang thai theo frame de phat hien cap track trao ID cho nhau
    by_frame_steps: dict[int, list[dict]] = collections.defaultdict(list)
    for tid, rows in tracks.items():
        steps_dist = []
        raw_steps = []
        for r_prev, r_curr in zip(rows[:-1], rows[1:]):
            f0, f1 = int(L["frame"][r_prev]), int(L["frame"][r_curr])
            b0, b1 = L["box"][r_prev], L["box"][r_curr]

            # Nhay huong yaw >= 90 do
            dyaw = abs(math.degrees(float(wrap(b1[6] - b0[6]))))
            if dyaw >= yaw_jump_deg:
                alerts["yaw_jump"].append({
                    "seq": seq_name, "track": tid, "f_prev": f0, "frame": f1,
                    "dyaw_deg": round(dyaw, 1),
                })

            # Nhay kich thuoc l, w, h >= size_ratio_thr
            ratios = np.exp(np.abs(np.log(np.maximum(b1[3:6], 1e-3) / np.maximum(b0[3:6], 1e-3))))
            max_r = float(ratios.max())
            if max_r >= size_ratio_thr:
                alerts["size_jump"].append({
                    "seq": seq_name, "track": tid, "f_prev": f0, "frame": f1,
                    "max_ratio": round(max_r, 2),
                })

            st = _ego_step(seq, f0, b0, f1, b1)
            if st is not None:
                dx, dy, dist, speed, px, py = st
                steps_dist.append(dist)
                rec = {
                    "track": tid, "f_prev": f0, "frame": f1,
                    "dx": dx, "dy": dy, "dist": dist, "speed": speed,
                    "pred_xy": (px, py), "curr_xy": (float(b1[0]), float(b1[1])),
                }
                raw_steps.append(rec)
                by_frame_steps[f1].append(rec)

        # Phat hien nhay vi tri dot bien so voi trung vi van toc cua chinh track (vd xe nhay lan)
        if len(raw_steps) >= 2:
            med_dx = float(np.median([s["dx"] for s in raw_steps]))
            med_dy = float(np.median([s["dy"] for s in raw_steps]))
        elif len(raw_steps) == 1:
            med_dx, med_dy = 0.0, 0.0
        else:
            continue

        for s in raw_steps:
            # Du doan vi tri theo van toc hang (ego-compensated constant velocity)
            s["cv_pred_xy"] = (s["pred_xy"][0] + med_dx, s["pred_xy"][1] + med_dy)
            dev = math.hypot(s["curr_xy"][0] - s["cv_pred_xy"][0], s["curr_xy"][1] - s["cv_pred_xy"][1])
            s["cv_err"] = dev
            if len(raw_steps) >= 2 and dev >= 2.5:
                alerts["traj_jump"].append({
                    "seq": seq_name, "track": tid, "frame": s["frame"],
                    "dev_m": round(dev, 2), "dx": round(s["dx"], 2), "dy": round(s["dy"], 2),
                })

    # 4. Phat hien cap track trao ID cho nhau (du doan van toc hang bu ego):
    # A roi vao dung vi tri du doan cua B va B roi vao dung vi tri du doan cua A
    seen_swaps = set()
    for f, step_list in sorted(by_frame_steps.items()):
        if len(step_list) < 2:
            continue
        for i in range(len(step_list)):
            a = step_list[i]
            for j in range(i + 1, len(step_list)):
                b = step_list[j]
                if "cv_pred_xy" not in a or "cv_pred_xy" not in b:
                    continue
                if math.hypot(a["curr_xy"][0] - b["curr_xy"][0], a["curr_xy"][1] - b["curr_xy"][1]) > 10.0:
                    continue
                d_self = a["cv_err"] + b["cv_err"]
                d_ab = math.hypot(a["curr_xy"][0] - b["cv_pred_xy"][0], a["curr_xy"][1] - b["cv_pred_xy"][1])
                d_ba = math.hypot(b["curr_xy"][0] - a["cv_pred_xy"][0], b["curr_xy"][1] - a["cv_pred_xy"][1])
                d_cross = d_ab + d_ba
                if d_self >= 3.0 and d_cross <= swap_match_m and d_cross + 2.5 < d_self:
                    pair_key = (f, min(a["track"], b["track"]), max(a["track"], b["track"]))
                    if pair_key not in seen_swaps:
                        seen_swaps.add(pair_key)
                        alerts["id_swap"].append({
                            "seq": seq_name, "frame": f,
                            "tracks": [a["track"], b["track"]],
                            "d_self_m": round(d_self, 2), "d_cross_m": round(d_cross, 2),
                            "gain_m": round(d_self - d_cross, 2),
                            "suggest": f"split,{seq_name},{a['track']},{f} & split,{seq_name},{b['track']},{f} -> merge cheo",
                        })

    return {
        "seq": seq_name,
        "n_frames": seq["n_frames"],
        "n_gt": int(len(L["id"])),
        "n_tracks": len(tracks),
        "gaps": sorted(gaps),
        "alerts": alerts,
    }


def verify_against_triage(results: list[dict], triage_path: Path) -> dict:
    """Doi chieu muc do phu cua cong cu QC voi cac ca LBL/PRC trong triage.json."""
    triage = json.loads(triage_path.read_text(encoding="utf-8"))
    by_seq = {r["seq"]: r["alerts"] for r in results}

    checked = {"LBL": [0, 0], "PRC": [0, 0]}
    matched_eps = []
    missed_eps = []

    for item in triage:
        rc = item.get("root_cause")
        if rc not in checked:
            continue
        checked[rc][1] += 1
        ep = item["ep"]  # e.g. "05-id-L1423-33"
        parts = ep.split("-")
        seq_name = f"sequence_{parts[0]}"
        side = parts[2][0]
        tid = int(parts[2][1:])
        f0 = int(parts[3])
        al = by_seq.get(seq_name)
        if not al:
            missed_eps.append((ep, rc))
            continue

        hit_reasons = []
        if side == "L":
            if any(tid in x["tracks"] and abs(x["frame"] - f0) <= 3 for x in al["id_swap"]):
                hit_reasons.append("id_swap")
            if any(x["track"] == tid and abs(x["frame"] - f0) <= 3 for x in al["traj_jump"]):
                hit_reasons.append("traj_jump")
            if any(tid in x["tracks"] and abs(x["frame"] - f0) <= 3 for x in al["duplicate"]):
                hit_reasons.append("duplicate")
            if any(x["track"] == tid and abs(x["frame"] - f0) <= 3 for x in al["yaw_jump"]):
                hit_reasons.append("yaw_jump")
            if any(x["track"] == tid and abs(x["frame"] - f0) <= 3 for x in al["size_jump"]):
                hit_reasons.append("size_jump")
        else:
            # P-side episode (vd 05-id-P20309-33): kiem tra xem tai dung frame do co id_swap nhan khong
            if any(abs(x["frame"] - f0) <= 1 for x in al["id_swap"]):
                hit_reasons.append("id_swap_at_frame")

        if any(abs(x["frame"] - f0) <= 2 for x in al["zero_pt_cluster"]):
            hit_reasons.append("zero_pt_cluster")

        if hit_reasons:
            checked[rc][0] += 1
            matched_eps.append((ep, rc, hit_reasons))
        else:
            missed_eps.append((ep, rc))

    return {"checked": checked, "matched": matched_eps, "missed": missed_eps}


def main(argv=None):
    ap = argparse.ArgumentParser(description="CVAT 3D Pre-Close Track Health & Auto-QC Gate")
    ap.add_argument("--seq", default="all", help="sequence_01..sequence_05 hoac all (mac dinh: all)")
    ap.add_argument("--pack", default=None, help="duong dan student_pack/ (mac dinh tu tim)")
    ap.add_argument("--detail", action="store_true", help="in chi tiet cac canh bao (chi dung noi bo)")
    ap.add_argument("--verify-triage", type=Path, default=None, help="doi chieu do phu voi triage.json")
    a = ap.parse_args(argv)

    seqs = SEQS if a.seq == "all" else [a.seq]
    t0 = time.perf_counter()
    results = [scan_sequence(s, pack=a.pack) for s in seqs]
    elapsed = time.perf_counter() - t0

    tot_gt = sum(r["n_gt"] for r in results)
    tot_trk = sum(r["n_tracks"] for r in results)
    print(f"CVAT 3D Track Health QC — quet {len(results)} sequence ({tot_gt} hop nhan, {tot_trk} track) trong {elapsed:.2f}s")
    print(f"{'sequence':<13}{'GT':>6}{'Trk':>5}{'Dup':>5}{'Swap':>6}{'Jump':>6}{'Yaw':>5}{'Size':>6}{'0pt-F':>7}")
    sums = collections.Counter()
    for r in results:
        al = r["alerts"]
        counts = {k: len(v) for k, v in al.items()}
        for k, v in counts.items():
            sums[k] += v
        print(
            f"{r['seq']:<13}{r['n_gt']:>6}{r['n_tracks']:>5}"
            f"{counts['duplicate']:>5}{counts['id_swap']:>6}{counts['traj_jump']:>6}"
            f"{counts['yaw_jump']:>5}{counts['size_jump']:>6}{counts['zero_pt_cluster']:>7}"
        )
    if len(results) > 1:
        print(
            f"{'TONG':<13}{tot_gt:>6}{tot_trk:>5}"
            f"{sums['duplicate']:>5}{sums['id_swap']:>6}{sums['traj_jump']:>6}"
            f"{sums['yaw_jump']:>5}{sums['size_jump']:>6}{sums['zero_pt_cluster']:>7}"
        )

    if a.detail:
        for r in results:
            al = r["alerts"]
            print(f"\n--- Chi tiet {r['seq']} (gaps={r['gaps']}) ---")
            for kind in ("id_swap", "duplicate", "traj_jump", "zero_pt_cluster"):
                if al[kind]:
                    print(f"  [{kind}] ({len(al[kind])} muc, hien toi da 5):")
                    for item in al[kind][:5]:
                        print(f"    {item}")

    if a.verify_triage and a.verify_triage.is_file():
        v = verify_against_triage(results, a.verify_triage)
        print(f"\nDoi chieu voi {a.verify_triage}:")
        for rc, (hit, total) in v["checked"].items():
            pct = (hit / total * 100) if total else 0.0
            print(f"  {rc}: tu dong gan co {hit}/{total} ({pct:.1f}%)")
        if v["missed"]:
            print(f"  Chua bat duoc (can xem BEV/bo sung luat): {[ep for ep, _ in v['missed']]}")


if __name__ == "__main__":
    main()
