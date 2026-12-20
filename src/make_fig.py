"""Draw fig_headline.png from saved measure B estimates only.

Run with python3 -B src/make_fig.py from the repository root.
Requires Pillow. No model, bootstrap, network access or raw replies.
"""

from functools import lru_cache
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, PngImagePlugin

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / "results/main/analysis.json"
OUTPUT = HERE.parent / "writeup/fig_headline.png"
LABELS = ("month", "quarter", "year")
FLASH = "gemini-3.8-flash"
GEMMAS = ("gemma4:e2b", "gemma4:e4b", "gemma4:12b")

# Coordinates in logical pixels. Both linear axes put zero in the same place.
W, H, SCALE = 1260, 1190, 3
LEFT, RIGHT, ZERO, UNIT = 38, 1222, 380, 2110
INK, SECONDARY = "#12283B", "#415969"
TEAL, BLUE, BAR = "#006A63", "#285780", "#AE480D"
RULE, GRID = "#CDDBDF", "#DCE6E8"


def read_results():
    saved = json.loads(INPUT.read_text(encoding="utf8"))
    assert saved["headline"]["model"] == FLASH
    rows = {}
    for name in (FLASH, *GEMMAS):
        for label in LABELS:
            fit = saved["models"][name]["levels"][label]["B"]
            assert fit["measure"] == "B" and fit["n_boot"] == saved["n_boot"]
            assert fit["n_clusters"] == (33 if label == "year" else 99)
            b, lo, hi = (fit[field] for field in ("b", "lo", "hi"))
            assert lo <= b <= hi
            rows[name, label] = (b, lo, hi)
    bar = saved["worth_caring"]
    # Don't silently carry the headline into a different data release.
    assert {k for k, (_, lo, _) in rows.items() if lo > bar} == {
        (FLASH, "month"), (FLASH, "quarter")
    }
    assert rows[FLASH, "month"] == tuple(saved["headline"][k] for k in ("b", "lo", "hi"))
    return rows, bar


@lru_cache(maxsize=None)
def font(size, bold):
    # Use the platform sans family, with free fallbacks for Linux/Windows.
    face = "Bold" if bold else "Regular"
    suffix = "-Bold" if bold else ""
    candidates = [
        ("/System/Library/Fonts/HelveticaNeue.ttc", int(bold)),
        (f"DejaVuSans{suffix}.ttf", 0),
        (f"LiberationSans-{face}.ttf", 0),
        ("arialbd.ttf" if bold else "arial.ttf", 0),
    ]
    for path, index in candidates:
        try:
            return ImageFont.truetype(path, size * SCALE, index=index)
        except OSError:
            continue
    raise OSError("Install DejaVu Sans or use a system with Helvetica Neue or Arial.")


def number(n):
    return f"{n:.4f}".replace("-", "−")


def render(width=2 * W):
    rows, bar = read_results()
    im = Image.new("RGB", (W * SCALE, H * SCALE), "white")
    pen = ImageDraw.Draw(im)

    def px(*coords):
        return tuple(round(x * SCALE) for x in coords)

    def line(x1, y1, x2, y2, color, weight=1.5):
        pen.line(px(x1, y1, x2, y2), fill=color, width=round(weight * SCALE))

    def text(x, y, msg, size, color=INK, bold=False, align="l", limit=None):
        while limit and pen.textlength(msg, font(size, bold)) > limit * SCALE:
            size -= 1
        pen.text(px(x, y), msg, anchor=align + "m", fill=color, font=font(size, bold))

    def panel(title, names, y, first, pitch, zoom, ticks, color):
        def x(v):
            return ZERO + UNIT * zoom * v

        bottom = first + (3 * len(names) - 1) * pitch + pitch * 0.5
        top = first - pitch * 0.5
        text(LEFT, y, title, 32, color, True, limit=302)
        if zoom > 1:
            text(241, y, f"Axis enlarged {zoom}×", 24, SECONDARY, True, limit=228)
        text(x(bar), y, f"{bar:.2f} bar", 25, BAR, True, "m")
        text(976, y, "Slope", 24, SECONDARY, True, "r")
        text(RIGHT, y, "95% interval", 24, SECONDARY, True, "r")
        line(LEFT, top, RIGHT, top, RULE)
        line(LEFT, bottom, RIGHT, bottom, RULE)
        for t in ticks:
            line(x(t), top, x(t), bottom, "#7A8F99" if t == 0 else GRID, 2 if t == 0 else 1.5)
            tick = "0" if t == 0 else f"{t:.2f}".replace("-", "−")
            text(x(t), bottom + 24, tick, 23, SECONDARY, t == 0, "m")
        for yy in range(round(top), round(bottom), 14):
            line(x(bar), yy, x(bar), min(yy + 8, bottom), BAR, 3.2)
        for i, name in enumerate(names):
            start = first + i * 3 * pitch
            if i:
                line(LEFT, start - pitch / 2, RIGHT, start - pitch / 2, RULE)
            if name != FLASH:
                text(LEFT, start + pitch, name.split(":")[1].upper(), 30, color, True)
            for j, label in enumerate(LABELS):
                b, lo, hi = rows[name, label]
                yy = start + pitch * j
                primary = (name, label) == (FLASH, "month")
                assert 257 <= x(lo) <= x(b) <= x(hi) < 851
                text(LEFT if name == FLASH else 137, yy, label.title(),
                     28 if name == FLASH else 25, INK, primary, limit=118)
                if primary:
                    text(149, yy, "Primary", 22, color, True, limit=94)
                # The point and both endpoints come from the same saved fit.
                cap = 10 if name == FLASH else 8
                line(x(lo), yy, x(hi), yy, color, 5)
                for end in (lo, hi):
                    line(x(end), yy - cap, x(end), yy + cap, color, 3)
                r = 11 if name == FLASH else 8
                pen.ellipse(px(x(b) - r, yy - r, x(b) + r, yy + r), fill=color,
                            outline="white", width=2 * SCALE)
                text(976, yy, number(b), 28 if name == FLASH else 25, color, True, "r", 118)
                text(RIGHT, yy, f"[{number(lo)}, {number(hi)}]", 24, INK, primary, "r", 225)

    text(LEFT, 55, "Real dates shifted Gemini 3.8 Flash's forecasts of invented data", 53, INK, True, limit=1184)
    text(LEFT, 112, f"Only Gemini’s month and quarter intervals clear the {bar:.2f} threshold.",
         32, SECONDARY, limit=1184)
    panel("Gemini 3.8 Flash", (FLASH,), 191, 256, 57, 1, (0, .05, .10, .15, .20), TEAL)
    panel("Gemma 4", GEMMAS, 492, 550, 50, 5, (-.01, 0, .01, .02, .03, .04), BLUE)

    line(LEFT, 1043, RIGHT, 1043, INK, 2)
    text(LEFT, 1075, "Shift = dated forecast minus neutral forecast, in units of typical monthly noise.",
         25, INK, True, limit=1184)
    text(LEFT, 1113, "Slope = shift per percentage point of US industrial production growth over the next 3 months.",
         25, INK, limit=1184)
    text(LEFT, 1152, "Adjusted for the prior 3 months. Whiskers show 95% bootstrap intervals. Only Gemini month was primary.",
         23, SECONDARY, limit=1184)
    return im.resize((width, round(H * width / W)), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    metadata = PngImagePlugin.PngInfo()
    metadata.add_text("Source", "results/main/analysis.json, models.*.levels.*.B and worth_caring")
    metadata.add_text("Description", "Forecast shift from a real date versus its neutral label. "
                      "Whiskers are saved 95% bootstrap intervals. Gemma's axis is magnified fivefold.")
    render().save(OUTPUT, pnginfo=metadata)
    print(f"{OUTPUT.name}: 12 saved slopes with intervals, {2 * W} x {2 * H} pixels")
