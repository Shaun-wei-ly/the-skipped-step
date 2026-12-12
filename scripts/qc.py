# -*- coding: utf-8 -*-
"""qc.py — 对渲染帧做量化质检 + 生成总览图"""
import glob
import json
import os

import numpy as np
import cv2
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.dirname(HERE)
FRAMES = os.path.join(PROJ, "03-成片", "frames")
OUT_JSON = os.path.join(PROJ, "03-成片", "qc.json")
SHEET = os.path.join(PROJ, "03-成片", "contact-sheet.jpg")
FPS = 30


def main():
    files = sorted(glob.glob(os.path.join(FRAMES, "*.jpg")))
    if not files:
        raise SystemExit("没有帧")
    prev = None
    diffs, lumas, sats, hues = [], [], [], []
    for p in files:
        im = cv2.imdecode(np.fromfile(p, np.uint8), cv2.IMREAD_COLOR)
        g = cv2.resize(im, (480, 270))
        gray = cv2.cvtColor(g, cv2.COLOR_BGR2GRAY).astype(np.float32)
        lumas.append(float(gray.mean()))
        hsv = cv2.cvtColor(g, cv2.COLOR_BGR2HSV)
        sats.append(float(hsv[..., 1].mean() / 255))
        m = hsv[..., 1] > 60
        hues.append(float(np.median(hsv[..., 0][m])) * 2 if m.sum() > 100 else 0.0)
        if prev is not None:
            diffs.append(float(np.abs(gray - prev).mean()))
        prev = gray
    diffs = np.array(diffs)
    luma = np.array(lumas)
    # 长静止检测（连续 frame_diff < 0.1）
    run = best = 0
    for v in diffs:
        run = run + 1 if v < 0.1 else 0
        best = max(best, run)
    qc = {
        "frames": len(files),
        "duration_s": round(len(files) / FPS, 2),
        "frame_diff_mean": round(float(diffs.mean()), 2),
        "frame_diff_median": round(float(np.median(diffs)), 2),
        "moving_ratio": round(float((diffs > 0.4).mean()), 2),
        "luma_mean": round(float(luma.mean()), 1),
        "luma_min": round(float(luma.min()), 1),
        "luma_max": round(float(luma.max()), 1),
        "sat_mean": round(float(np.mean(sats)), 2),
        "hue_median": round(float(np.median([h for h in hues if h])), 0),
        "longest_still_run_frames": int(best),
        "longest_still_s": round(best / FPS, 2),
        "blackest_mean_luma": round(float(luma.min()), 1),
    }
    print(json.dumps(qc, ensure_ascii=False, indent=2))
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(qc, f, ensure_ascii=False, indent=2)

    # 总览图：每 2 秒一帧
    every = 2 * FPS
    picks = files[::every]
    cols, tw, th = 8, 240, 135
    rows = (len(picks) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw, rows * (th + 16)), (10, 10, 12))
    d = ImageDraw.Draw(sheet)
    for i, p in enumerate(picks):
        im = Image.open(p).convert("RGB").resize((tw, th))
        x = (i % cols) * tw
        y = (i // cols) * (th + 16)
        sheet.paste(im, (x, y + 16))
        d.text((x + 4, y + 2), f"{i * 2}s", fill=(220, 220, 220))
    sheet.save(SHEET, quality=90)
    print("sheet:", SHEET, sheet.size)


if __name__ == "__main__":
    main()
