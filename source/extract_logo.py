"""
Trace the CoG Bikes logo artwork into vector outlines for the CAD model.

    python source/extract_logo.py path/to/logo.jpg

Writes source/logo_outlines.json:
    "badge":  outer silhouette ("cookie cutter") of the planet-and-ring badge
    "words":  COG (solid letters) and BIKES (outlined letters, stroke thickened
              slightly, inner outlines kept separate), as outer contours with holes
All coordinates are normalised: badge to unit width, words to unit cap height,
y up, centred on the origin.

Copyright (c) 2026 COG BIKES LIMITED. CERN-OHL-P-2.0. The logo itself is a
trade mark of COG BIKES LIMITED - see NOTICE.md section 7.
"""
import json
import os
import sys

import cv2
import numpy as np

HERE = os.path.dirname(__file__)


def load(path):
    im = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    im = cv2.GaussianBlur(im, (3, 3), 0)
    _, b = cv2.threshold(im, 128, 255, cv2.THRESH_BINARY_INV)
    h, w = b.shape
    b[:30, :] = 0; b[h - 30:, :] = 0; b[:, :30] = 0; b[:, w - 30:] = 0   # drop frame
    return b


def bands(b):
    prof = b.max(1) > 0
    runs, s = [], None
    for i, v in enumerate(prof):
        if v and s is None:
            s = i
        if not v and s is not None:
            runs.append((s, i)); s = None
    return runs


def contour_pts(c, eps):
    c = cv2.approxPolyDP(c, eps, True)[:, 0, :].astype(float)
    return c


def badge(b, y0, y1):
    m = b[y0:y1].copy()
    # close the white detail lines so only the outer silhouette remains
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25)))
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    p = contour_pts(c, 0.8)
    x0, x1 = p[:, 0].min(), p[:, 0].max()
    ymn, ymx = p[:, 1].min(), p[:, 1].max()
    s = 1.0 / (x1 - x0)
    q = np.c_[(p[:, 0] - (x0 + x1) / 2) * s, -(p[:, 1] - (ymn + ymx) / 2) * s]
    return q.tolist(), float((ymx - ymn) * s)


def words(b, y0, y1, stroke_px):
    m = b[y0 - 2:y1 + 2].copy()
    cols = np.where(m.max(0) > 0)[0]
    # split COG (solid) from BIKES (outline) at the widest column gap
    gaps = np.diff(cols)
    split = cols[np.argmax(gaps)] + gaps.max() // 2
    cog, bikes = m.copy(), m.copy()
    cog[:, split:] = 0
    bikes[:, :split] = 0
    # thicken the BIKES outline stroke so it survives FDM printing
    bikes = cv2.dilate(bikes, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (stroke_px, stroke_px)))
    m = cv2.bitwise_or(cog, bikes)
    cs, hier = cv2.findContours(m, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    hier = hier[0]
    ys = np.where(m.max(1) > 0)[0]
    cap = ys.max() - ys.min()
    xs = np.where(m.max(0) > 0)[0]
    cx, cy = (xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2
    norm = lambda p: np.c_[(p[:, 0] - cx) / cap, -(p[:, 1] - cy) / cap].tolist()
    shapes = []
    for i, c in enumerate(cs):
        if hier[i][3] != -1 or cv2.contourArea(c) < 30:
            continue
        holes = []
        j = hier[i][2]
        while j != -1:
            if cv2.contourArea(cs[j]) > 20:
                holes.append(norm(contour_pts(cs[j], 0.4)))
            j = hier[j][0]
        shapes.append({"outer": norm(contour_pts(c, 0.4)), "holes": holes})
    return shapes, float((xs.max() - xs.min()) / cap)


def main(path):
    b = load(path)
    runs = [r for r in bands(b) if r[1] - r[0] > 50]
    (iy0, iy1), (ty0, ty1) = runs[0], runs[-1]
    bq, bh = badge(b, iy0, iy1)
    cap_px = ty1 - ty0
    # BIKES outline: keep the artwork's own line spacing (outer outline vs the
    # inner outlines of B's counters etc.) and only thicken the stroke slightly,
    # to ~0.55 mm at a 12.5 mm cap height, so the inner lines stay separate.
    stroke_px = 3
    wq, ww = words(b, ty0, ty1, stroke_px)
    out = {"badge": bq, "badge_height_per_width": bh,
           "words": wq, "words_width_per_cap": ww,
           "source": os.path.basename(path)}
    with open(os.path.join(HERE, "logo_outlines.json"), "w") as f:
        json.dump(out, f)
    print(f"badge: {len(bq)} pts, h/w={bh:.3f}; words: {len(wq)} letters, w/cap={ww:.2f}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "images", "cog_bikes_logo.jpg"))
