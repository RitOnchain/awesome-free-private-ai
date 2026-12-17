#!/usr/bin/env python3
"""Redraw the banner, the comparison chart, the cheat sheet and the social preview.

    pip install cairocffi
    python scripts/banner.py
"""
import math
import pathlib

import cairocffi as cairo

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"
MINT = (0.239, 0.863, 0.592)
MINT_D = (0.071, 0.557, 0.365)        # mint that reads on a light background
THEMES = {
    "dark":  dict(bg=(0.039, 0.047, 0.063), bg2=(0.071, 0.090, 0.118), ink=(0.96, 0.97, 0.98), sub=(0.62, 0.66, 0.72), faint=(0.30, 0.34, 0.40),
                  card=(0.086, 0.106, 0.137), line=(0.16, 0.19, 0.24), acc=MINT),
    "light": dict(bg=(0.980, 0.984, 0.976), bg2=(0.925, 0.953, 0.937), ink=(0.07, 0.09, 0.11), sub=(0.36, 0.40, 0.45), faint=(0.72, 0.75, 0.78),
                  card=(1, 1, 1), line=(0.86, 0.89, 0.88), acc=MINT_D),
}
# Scores published by the model's makers (see Credits in the README).
TESTS = [("Following instructions", "IFEval", 91.3, 90.8, 91.8), ("Following new rules", "IFBench", 71.0, 71.0, 75.9),
         ("Solving a user's problem", "τ²-bench", 80.6, 82.0, 82.4), ("Calling tools", "BFCL v3", 71.2, 72.6, 76.2),
         ("Tools and memory", "BFCL v4", 70.8, 67.2, 75.0), ("Finishing a whole task", "τ³-bench", 72.8, 73.9, 84.2)]


def text(c, s, x, y, size, col, bold=False, family="Inter", center=False, right=False):
    c.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    w = c.text_extents(s)[4]
    c.move_to(x - w / 2 if center else (x - w if right else x), y)
    c.set_source_rgb(*col)
    c.show_text(s)
    return w


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def backdrop(c, W, H, th, glow_x, glow_y, glow_r):
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *th["bg"]); g.add_color_stop_rgb(1, *th["bg2"])
    c.set_source(g); c.paint()
    r = cairo.RadialGradient(glow_x, glow_y, 0, glow_x, glow_y, glow_r)
    r.add_color_stop_rgba(0, *th["acc"], 0.20); r.add_color_stop_rgba(1, *th["acc"], 0)
    c.set_source(r); c.paint()


def versus(c, x, y, h, k, th):
    """Two columns side by side: paid AI apps (crossed) against this one (ticked). Both columns share the same top and bottom."""
    red = (0.96, 0.36, 0.36)
    cw, cw2, gap, head = 290 * k, 334 * k, 20 * k, 78 * k
    rows = [("$200 a month", "$0, forever"), ("Needs internet", "Works offline"), ("Message limits", "No limits"), ("Chats on servers", "Chats stay private")]
    rh = (h - head) / len(rows)
    x2 = x + cw + gap
    g = cairo.RadialGradient(x2 + cw2 / 2, y + h / 2, 80 * k, x2 + cw2 / 2, y + h / 2, 520 * k)
    g.add_color_stop_rgba(0, *th["acc"], 0.26); g.add_color_stop_rgba(1, *th["acc"], 0); c.set_source(g); c.paint()
    c.set_source_rgb(*th["card"]); rrect(c, x, y, cw, h, 24 * k); c.fill_preserve(); c.set_source_rgb(*th["line"]); c.set_line_width(3 * k); c.stroke()
    c.set_source_rgb(0.07, 0.16, 0.13); rrect(c, x2, y, cw2, h, 24 * k); c.fill_preserve(); c.set_source_rgb(*th["acc"]); c.set_line_width(4 * k); c.stroke()
    text(c, "Paid AI apps", x + 30 * k, y + 52 * k, 27 * k, th["sub"], True); text(c, "This one", x2 + 30 * k, y + 52 * k, 27 * k, th["acc"], True)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i, (a, b) in enumerate(rows):
        yy = y + head + i * rh; mid = yy + rh / 2
        c.set_source_rgb(*th["line"]); c.rectangle(x + 24 * k, yy, cw - 48 * k, 2 * k); c.fill()
        c.set_source_rgba(*th["acc"], 0.25); c.rectangle(x2 + 24 * k, yy, cw2 - 48 * k, 2 * k); c.fill()
        c.set_source_rgb(*red); c.set_line_width(5 * k); cx = x + 46 * k
        c.move_to(cx - 9 * k, mid - 9 * k); c.line_to(cx + 9 * k, mid + 9 * k); c.move_to(cx + 9 * k, mid - 9 * k); c.line_to(cx - 9 * k, mid + 9 * k); c.stroke()
        text(c, a, x + 72 * k, mid + 8 * k, 23 * k, th["sub"], True)
        c.set_source_rgb(*th["acc"]); c.set_line_width(6 * k); cx = x2 + 46 * k
        c.move_to(cx - 11 * k, mid); c.line_to(cx - 3 * k, mid + 9 * k); c.line_to(cx + 12 * k, mid - 9 * k); c.stroke()
        text(c, b, x2 + 72 * k, mid + 8 * k, 24 * k, th["ink"], True)


def pills(c, items, x, y, size, th, center_w=None):
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(size)
    pad, gap, h = size * 0.9, size * 0.55, size * 2.1
    ws = [c.text_extents(t)[4] + 2 * pad for t in items]
    if center_w: x = (center_w - (sum(ws) + gap * (len(ws) - 1))) / 2
    for t, w in zip(items, ws):
        c.set_source_rgb(*th["card"]); rrect(c, x, y, w, h, h / 2); c.fill_preserve()
        c.set_source_rgb(*th["line"]); c.set_line_width(2); c.stroke()
        text(c, t, x + pad, y + h * 0.66, size, th["ink"], True)
        x += w + gap


def banner(path, theme, W=1600, H=700, social=False):
    th = THEMES[theme]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    k = W / 1600
    top = (H - 700 * k) / 2                                              # centre the layout when the canvas is taller (social preview)
    backdrop(c, W, H, th, W * 0.76, H * 0.5, 700 * k)
    c.translate(0, top)
    L = 92 * k                                                           # same margin on the left and on the right
    w = text(c, "awesome-free-", L, 112 * k, 36 * k, th["sub"], True)
    text(c, "private-ai", L + w, 112 * k, 36 * k, th["acc"], True)
    text(c, "Free AI", L, 236 * k, 100 * k, th["ink"], True, "Inter Display")
    text(c, "on your laptop.", L, 342 * k, 100 * k, th["acc"], True, "Inter Display")
    w = text(c, "The ", L, 424 * k, 33 * k, th["ink"], True); w54 = text(c, "54 GB", L + w, 424 * k, 33 * k, th["sub"], True)
    c.set_line_width(4 * k); c.set_source_rgb(*th["sub"]); c.move_to(L + w - 4 * k, 413 * k); c.line_to(L + w + w54 + 4 * k, 413 * k); c.stroke()
    w2 = text(c, " Qwen 3.8 27B AI, now in ", L + w + w54, 424 * k, 33 * k, th["ink"], True)
    text(c, "6 GB.", L + w + w54 + w2, 424 * k, 33 * k, th["acc"], True)
    text(c, "Chat with it from your phone too.", L, 474 * k, 29 * k, th["sub"])
    pills(c, ["$0", "offline", "Windows · Mac · Linux · Phone"], L, 566 * k, 22 * k, th)
    y0, y1 = 86 * k, 614 * k                                             # the table spans the same height as the text block, so both ends line up
    versus(c, W - L - 644 * k, y0, y1 - y0, k, th)
    s.write_to_png(str(path))


def chart(path, theme, W=1600, H=1010):
    th = THEMES[theme]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    backdrop(c, W, H, th, W * 0.5, -120, 900)
    w = text(c, "Same tests. ", 0, 0, 66, th["ink"], True, "Inter Display"); w2 = text(c, "9× smaller.", 0, 0, 66, th["acc"], True, "Inter Display")
    c.set_source_rgb(*th["bg"]); c.rectangle(0, -80, w + w2 + 20, 100); c.fill()          # measured off-canvas, now draw centred
    backdrop(c, W, H, th, W * 0.5, -120, 900)
    x = (W - w - w2) / 2
    text(c, "Same tests. ", x, 104, 66, th["ink"], True, "Inter Display"); text(c, "9× smaller.", x + w, 104, 66, th["acc"], True, "Inter Display")
    legend = [("Qwen 3.8 27B, full size · 53.8 GB", th["faint"]), ("Bonsai 2.5 27B", th["sub"]), ("This one · 6.16 GB", th["acc"])]
    c.select_font_face("Inter", cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); c.set_font_size(24)
    total = sum(c.text_extents(t)[4] + 34 for t, _ in legend) + 44 * (len(legend) - 1); lx = (W - total) / 2
    for t, col in legend:
        c.set_source_rgb(*col); rrect(c, lx, 150, 22, 22, 6); c.fill()
        lx += 34 + text(c, t, lx + 34, 170, 24, th["ink"], True) + 44
    X0, X1, y, bar_h, row = 470, 1380, 230, 26, 122
    for name, bench, full, other, this in TESTS:
        c.set_source_rgb(*th["card"]); rrect(c, 70, y - 14, W - 140, row - 14, 18); c.fill()
        text(c, name, 104, y + 42, 27, th["ink"], True)
        text(c, bench, 104, y + 76, 22, th["sub"])
        for i, (v, col, bold) in enumerate([(full, th["faint"], False), (other, th["sub"], False), (this, th["acc"], True)]):
            by = y + 4 + i * (bar_h + 4)
            c.set_source_rgb(*th["line"]); rrect(c, X0, by, X1 - X0, bar_h, bar_h / 2); c.fill()
            c.set_source_rgb(*col); rrect(c, X0, by, (X1 - X0) * v / 100, bar_h, bar_h / 2); c.fill()
            text(c, f"{v:.1f}", X1 + 24, by + bar_h - 5, 25 if bold else 22, th["acc"] if bold else th["sub"], bold)
        y += row
    text(c, "Higher is better. Scores out of 100, published by the 6 GB model's makers. Sources are in Credits.", W / 2, H - 34, 22, th["sub"], center=True)
    s.write_to_png(str(path))


def cheatsheet(path, W=1600, H=1330):
    th = THEMES["dark"]
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(s)
    backdrop(c, W, H, th, W * 0.85, 0, 800)
    w = text(c, "Private AI ", 80, 112, 62, th["ink"], True, "Inter Display"); text(c, "cheat sheet", 80 + w, 112, 62, th["acc"], True, "Inter Display")
    text(c, "Qwen 3.8 27B is 54 GB. This version of it is 6 GB. Free, private, offline.", 82, 160, 26, th["sub"])
    boxes = [
        ("1  Get it", ["git clone https://github.com/RitOnchain/awesome-free-private-ai", "cd awesome-free-private-ai", "python scripts/check.py"], "check.py tells you if your computer can run it"),
        ("2  Install (once)", ["Mac / Linux   bash scripts/install.sh", "Windows       .\\scripts\\install.ps1"], "downloads 6.16 GB, then builds the engine"),
        ("3  Start", ["Mac / Linux   bash scripts/start.sh", "Windows       .\\scripts\\start.ps1"], "then open http://127.0.0.1:8080"),
        ("4  Use it on your phone", ["Mac / Linux   bash scripts/start.sh --phone", "Windows       .\\scripts\\start.ps1 -Phone"], "same Wi-Fi, open the address it prints"),
        ("5  Tune it", ["More chat memory   CTX=32768 bash scripts/start.sh", "Out of memory      CTX=8192 bash scripts/start.sh", "Force CPU          GPU_LAYERS=0 bash scripts/start.sh"], "Windows: -Ctx 32768, -Ctx 8192, -GpuLayers 0"),
    ]
    y = 204
    for title, lines, note in boxes:
        h = 96 + 38 * len(lines)
        c.set_source_rgb(*th["card"]); rrect(c, 70, y, W - 140, h, 22); c.fill_preserve(); c.set_source_rgb(*th["line"]); c.set_line_width(2); c.stroke()
        text(c, title, 104, y + 46, 30, th["acc"], True)
        text(c, note, W - 104, y + 46, 23, th["sub"], right=True)
        for i, ln in enumerate(lines):
            text(c, ln, 104, y + 92 + i * 38, 26, th["ink"], False, "DejaVu Sans Mono")
        y += h + 20
    text(c, "github.com/RitOnchain/awesome-free-private-ai", 80, H - 34, 24, th["sub"], True)
    text(c, "@RitOnchain", W - 80, H - 34, 24, th["acc"], True, right=True)
    s.write_to_png(str(path))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    banner(OUT / "free-ai-banner.png", "dark")           # the README uses the dark banner in both themes
    for t in ("dark", "light"):
        chart(OUT / f"qwen-vs-6gb-chart-{t}.png", t)
    cheatsheet(OUT / "cheat-sheet.png")
    banner(OUT / "social-preview.png", "dark", 1280, 640, social=True)
    print("wrote", ", ".join(sorted(p.name for p in OUT.glob("*.png"))))
