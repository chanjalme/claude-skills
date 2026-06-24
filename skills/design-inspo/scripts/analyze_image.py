#!/usr/bin/env python3
"""Exact pixel/color analysis for the design-inspo skill.

Run with the skill's venv python:
  ~/.claude/skills/design-inspo/.venv/bin/python analyze_image.py <image> [--colors N] [--json]

Prints a structured report: dimensions, aspect ratio, dominant color palette with
hex + percentage, average brightness/contrast/saturation, temperature, and a quick
read on whether the image is light/dark and muted/vivid. Pair this with a visual
Read of the same image: the script gives exact numbers, your eyes give meaning.
"""
from __future__ import annotations
import argparse, json, math, sys
from collections import Counter

from PIL import Image
import numpy as np


def to_hex(rgb):
    return "#{:02X}{:02X}{:02X}".format(int(rgb[0]), int(rgb[1]), int(rgb[2]))


def luminance(rgb):
    # perceived luminance (sRGB-ish), 0..255
    r, g, b = rgb
    return 0.299 * r + 0.587 * g + 0.114 * b


def analyze(path, n_colors=8):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    arr = np.asarray(im).reshape(-1, 3).astype(float)

    # Aspect ratio as a clean fraction guess
    g = math.gcd(w, h)
    ar = f"{w//g}:{h//g}" if g else f"{w}x{h}"
    common = {(16, 9): "16:9", (9, 16): "9:16", (4, 5): "4:5", (1, 1): "1:1",
              (4, 3): "4:3", (3, 2): "3:2", (21, 9): "21:9", (2, 3): "2:3"}
    arf = w / h
    closest = min(common, key=lambda k: abs(k[0] / k[1] - arf))
    if abs(closest[0] / closest[1] - arf) < 0.03:
        ar = common[closest]

    # Palette via Pillow adaptive quantization (fast, deterministic)
    pal_img = im.convert("RGB").quantize(colors=n_colors, method=Image.Quantize.FASTOCTREE)
    palette = pal_img.getpalette()
    counts = Counter(np.asarray(pal_img).ravel().tolist())
    total = sum(counts.values())
    swatches = []
    for idx, cnt in counts.most_common(n_colors):
        rgb = palette[idx * 3: idx * 3 + 3]
        swatches.append({
            "hex": to_hex(rgb),
            "rgb": [int(c) for c in rgb],
            "pct": round(100 * cnt / total, 1),
            "role": None,
        })

    # Global stats
    lum = 0.299 * arr[:, 0] + 0.587 * arr[:, 1] + 0.114 * arr[:, 2]
    brightness = float(lum.mean())
    contrast = float(lum.std())
    mx = arr.max(axis=1); mn = arr.min(axis=1)
    sat = np.where(mx == 0, 0, (mx - mn) / np.where(mx == 0, 1, mx))
    saturation = float(sat.mean()) * 100
    r_mean, g_mean, b_mean = arr[:, 0].mean(), arr[:, 1].mean(), arr[:, 2].mean()
    temp = "warm" if r_mean > b_mean + 6 else ("cool" if b_mean > r_mean + 6 else "neutral")

    # Tag palette roles by luminance/area
    if swatches:
        by_lum = sorted(swatches, key=lambda s: luminance(s["rgb"]))
        by_lum[0]["role"] = "darkest"
        by_lum[-1]["role"] = "lightest"
        swatches[0]["role"] = (swatches[0]["role"] + "+dominant") if swatches[0]["role"] else "dominant"
        # most saturated = likely accent
        def s_of(c):
            mx2, mn2 = max(c["rgb"]), min(c["rgb"])
            return 0 if mx2 == 0 else (mx2 - mn2) / mx2
        acc = max(swatches, key=s_of)
        acc["role"] = (acc["role"] + "+accent") if acc["role"] else "accent"

    return {
        "file": path,
        "dimensions": {"width": w, "height": h, "aspect_ratio": ar, "megapixels": round(w * h / 1e6, 2)},
        "palette": swatches,
        "stats": {
            "brightness_0_255": round(brightness, 1),
            "key": "dark" if brightness < 90 else ("bright" if brightness > 175 else "mid"),
            "contrast_std": round(contrast, 1),
            "contrast_read": "low" if contrast < 40 else ("high" if contrast > 75 else "medium"),
            "saturation_pct": round(saturation, 1),
            "saturation_read": "muted" if saturation < 25 else ("vivid" if saturation > 55 else "moderate"),
            "temperature": temp,
            "rgb_means": [round(r_mean, 1), round(g_mean, 1), round(b_mean, 1)],
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("image")
    ap.add_argument("--colors", type=int, default=8)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    try:
        rep = analyze(a.image, a.colors)
    except Exception as e:
        print(f"ERROR analyzing {a.image}: {e}", file=sys.stderr)
        sys.exit(1)

    if a.json:
        print(json.dumps(rep, indent=2))
        return

    d, s = rep["dimensions"], rep["stats"]
    print(f"# Pixel analysis: {rep['file']}")
    print(f"Size: {d['width']}x{d['height']} ({d['aspect_ratio']}, {d['megapixels']} MP)")
    print(f"Key: {s['key']} (brightness {s['brightness_0_255']}/255) | "
          f"Contrast: {s['contrast_read']} ({s['contrast_std']}) | "
          f"Saturation: {s['saturation_read']} ({s['saturation_pct']}%) | "
          f"Temperature: {s['temperature']}")
    print("Palette (most to least area):")
    for c in rep["palette"]:
        role = f"  <- {c['role']}" if c["role"] else ""
        print(f"  {c['hex']}  rgb{tuple(c['rgb'])}  {c['pct']:>5}%{role}")


if __name__ == "__main__":
    main()
