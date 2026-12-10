"""Tabulky zápasu jako PNG ve stylu stats tabulek Opta Analyst:
bílý podklad, tmavě fialová hlavička, jemné linky, srovnávací pruhy home vs away, anglické popisky."""
import io
import os
from datetime import date

from PIL import Image, ImageDraw, ImageFont

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/dejavu", "/Library/Fonts", "C:/Windows/Fonts"]

PURPLE = (29, 10, 48)        # #1d0a30 – barva Analyst
PURPLE_2 = (58, 28, 92)
WHITE = (255, 255, 255)
MUTED = (118, 106, 133)
LINE = (230, 226, 236)
SEC_BG = (245, 242, 249)
TEXT = (29, 10, 48)
HOME = (122, 63, 242)        # fialová pro domácí
AWAY = (0, 179, 164)         # tyrkysová pro hosty
EXP_BG = (237, 228, 252)
TOT_BG = (255, 236, 179)
BAR_BG = (238, 235, 242)


def _font(bold=False, size=15):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _num(t):
    try:
        return float(str(t).rstrip("%"))
    except ValueError:
        return None


def _fit(d, text, font, w):
    while d.textlength(text, font=font) > w and len(text) > 3:
        text = text[:-2] + "…"
    return text


def _wrap(d, text, font, w):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = f"{cur} {wd}".strip()
        if d.textlength(t, font=font) <= w or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    lines.append(cur)
    if len(lines) > 2:
        lines = [lines[0], _fit(d, " ".join(lines[1:]), font, w)]
    return [_fit(d, ln, font, w) for ln in lines]


def render_png(title, subtitle, home, away, rows, min_width=0):
    f, fb, fs, ft = _font(size=14), _font(True, 14), _font(True, 11), _font(True, 19)
    widths = [230, 185, 185, 80]
    if min_width > sum(widths):
        extra = min_width - sum(widths)
        widths = [widths[0] + extra // 4, widths[1] + extra * 3 // 8, widths[2] + extra * 3 // 8, widths[3]]
        widths[0] += min_width - sum(widths)
    W = sum(widths)
    rh, sh = 34, 26
    H = 70 + 44 + sum(sh if r[1] is None else rh for r in rows) + 6
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 69], fill=PURPLE)
    d.text((14, 10), _fit(d, title, ft, W - 28), font=ft, fill=WHITE)
    d.text((14, 42), _fit(d, subtitle, f, W - 28), font=f, fill=(196, 182, 214))

    y = 70
    hh = 44
    d.rectangle([0, y, W, y + hh - 1], fill=PURPLE_2)
    d.text((14, y + 15), "LAST 15 MATCHES · AVG", font=fs, fill=(196, 182, 214))
    x = widths[0]
    for w, t, col in ((widths[1], home, HOME), (widths[2], away, AWAY)):
        lines = _wrap(d, t.upper(), fs, w - 36)
        ty = y + (hh - 14 * len(lines)) / 2
        d.ellipse([x + 14, y + hh / 2 - 4, x + 22, y + hh / 2 + 4], fill=col)
        for ln in lines:
            d.text((x + 28, ty), ln, font=fs, fill=WHITE)
            ty += 14
        x += w
    d.text((x + (widths[3] - d.textlength("TOTAL", font=fs)) / 2, y + 15), "TOTAL", font=fs, fill=WHITE)
    y += hh

    for r in rows:
        if r[1] is None:
            d.rectangle([0, y, W, y + sh - 1], fill=SEC_BG)
            d.text((14, y + 7), r[0].upper(), font=fs, fill=MUTED)
            y += sh
            continue
        exp = r[0].startswith("Projected")
        if exp:
            d.rectangle([0, y, W, y + rh - 1], fill=EXP_BG)
        d.text((14, y + 9), r[0], font=fb if exp else f, fill=TEXT)
        a, b = _num(r[1]), _num(r[2])
        mx = max(a or 0, b or 0) or 1
        x = widths[0]
        for w, t, v, col in ((widths[1], r[1], a, HOME), (widths[2], r[2], b, AWAY)):
            best = v is not None and v == mx and a != b
            d.text((x + 14, y + 5), t, font=fb if (best or exp) else f, fill=TEXT)
            if v is not None:  # srovnávací pruh
                bx0, bx1 = x + 14, x + w - 16
                d.rounded_rectangle([bx0, y + 24, bx1, y + 27], radius=2, fill=BAR_BG)
                d.rounded_rectangle([bx0, y + 24, bx0 + max(4, (bx1 - bx0) * v / mx), y + 27], radius=2, fill=col)
            x += w
        if r[3]:
            t = r[3]
            tw = d.textlength(t, font=fb)
            cx = x + (widths[3] - tw) / 2
            d.rounded_rectangle([cx - 8, y + 6, cx + tw + 8, y + 27], radius=10, fill=TOT_BG)
            d.text((cx, y + 9), t, font=fb, fill=TEXT)
        d.line([0, y + rh - 1, W, y + rh - 1], fill=LINE)
        y += rh
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def render_h2h(rows, cols, width):
    """Vzájemné zápasy; cols = [(klíč, popisek)]. Vrací PIL obrázek."""
    f, fb, fs = _font(size=13), _font(True, 13), _font(True, 11)
    rh = 30
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    extra = [int(max(64, probe.textlength(lab.upper(), font=fs) + 18)) for _, lab in cols]
    base = [74, 0, 58]
    need = max([probe.textlength(f"{r['home']} – {r['away']}", font=f) for r in rows] + [150]) + 24
    base[1] = int(max(need, width - base[0] - base[2] - sum(extra)))
    widths = base + extra
    W = max(width, sum(widths))
    H = 34 + 28 + rh * len(rows) + 4
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 33], fill=PURPLE)
    d.text((14, 9), f"HEAD TO HEAD · LAST {len(rows)}", font=_font(True, 14), fill=WHITE)
    y, x = 34, 0
    d.rectangle([0, y, W, y + 27], fill=PURPLE_2)
    for i, (w, t) in enumerate(zip(widths, ["DATE", "MATCH", "FT"] + [lab.upper() for _, lab in cols])):
        tw = d.textlength(t, font=fs)
        d.text((x + 10 if i == 1 else x + (w - tw) / 2, y + 7), t, font=fs, fill=WHITE)
        x += w
    y += 28
    for r in rows:
        vals = [date.fromisoformat(r["date"]).strftime("%d/%m/%y"), f"{r['home']} – {r['away']}", r["ft"]] + \
               [r.get(k) or "" for k, _ in cols]
        x = 0
        for j, (w, t) in enumerate(zip(widths, vals)):
            font = fb if j == 2 else f
            t = _fit(d, t, font, w - 14)
            tw = d.textlength(t, font=font)
            if j == 2:
                d.rounded_rectangle([x + (w - tw) / 2 - 7, y + 5, x + (w + tw) / 2 + 7, y + 25], radius=9, fill=TOT_BG)
            d.text((x + 10 if j == 1 else x + (w - tw) / 2, y + 8), t, font=font, fill=MUTED if j == 0 else TEXT)
            x += w
        d.line([0, y + rh - 1, W, y + rh - 1], fill=LINE)
        y += rh
    return img


def stack_png(top_png, bottom_img):
    top = Image.open(io.BytesIO(top_png)).convert("RGB")
    W = max(top.width, bottom_img.width)
    out = Image.new("RGB", (W, top.height + 16 + bottom_img.height), WHITE)
    out.paste(top, (0, 0))
    out.paste(bottom_img, (0, top.height + 16))
    buf = io.BytesIO()
    out.save(buf, "PNG", optimize=True)
    return buf.getvalue()
