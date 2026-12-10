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
SAFE = (0, 150, 90)          # zelená – safe tip
VALUE = (232, 120, 0)        # oranžová – value tip


def _font(bold=False, size=15):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def _num(t):
    try:
        return float(str(t).replace(" %", "").rstrip("%").replace(",", "."))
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
    widths = [220, 210, 210]
    if min_width > sum(widths):
        extra = min_width - sum(widths)
        widths = [widths[0] + extra - 2 * (extra * 3 // 8), widths[1] + extra * 3 // 8, widths[2] + extra * 3 // 8]
    W = sum(widths)
    rh, sh, th = 34, 28, 34
    hh = 44
    H = 70 + hh + sum(sh if r[3] == "sec" else th if r[3] in ("safe", "value") else rh for r in rows) + 6
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)

    d.rectangle([0, 0, W, 69], fill=PURPLE)
    d.text((14, 10), _fit(d, title, ft, W - 28), font=ft, fill=WHITE)
    d.text((14, 42), _fit(d, subtitle, f, W - 28), font=f, fill=(196, 182, 214))

    y = 70
    d.rectangle([0, y, W, y + hh - 1], fill=PURPLE_2)
    x = widths[0]
    for w, t, col, lab in ((widths[1], home, HOME, "DOMÁCÍ"), (widths[2], away, AWAY, "HOSTÉ")):
        lines = _wrap(d, t.upper(), fs, w - 36)
        if len(lines) == 1:
            lines = [lab, lines[0]]
        ty = y + (hh - 14 * len(lines)) / 2
        d.ellipse([x + 14, y + hh / 2 - 4, x + 22, y + hh / 2 + 4], fill=col)
        for i, ln in enumerate(lines):
            d.text((x + 28, ty), ln, font=fs, fill=(196, 182, 214) if ln == lab else WHITE)
            ty += 14
        x += w
    y += hh

    for r in rows:
        kind = r[3]
        if kind == "sec":
            d.rectangle([0, y, W, y + sh - 1], fill=SEC_BG)
            d.rectangle([0, y, 4, y + sh - 1], fill=PURPLE_2)
            d.text((14, y + 7), r[0].upper(), font=fb, fill=PURPLE)
            y += sh
            continue
        if kind in ("safe", "value"):
            col = SAFE if kind == "safe" else VALUE
            lab = r[0].upper()
            tw = d.textlength(lab, font=fs)
            d.rounded_rectangle([14, y + 8, 14 + tw + 16, y + 26], radius=9, fill=col)
            d.text((22, y + 10), lab, font=fs, fill=WHITE)
            d.text((widths[0] + 14, y + 9), _fit(d, r[1], fb, widths[1] + widths[2] - 28), font=fb, fill=TEXT)
            d.line([0, y + th - 1, W, y + th - 1], fill=LINE)
            y += th
            continue
        d.text((14, y + 9), r[0], font=f, fill=TEXT)
        a, b = _num(r[1]), _num(r[2])
        mx = max(a or 0, b or 0) or 1
        x = widths[0]
        for w, t, v, col in ((widths[1], r[1], a, HOME), (widths[2], r[2], b, AWAY)):
            best = v is not None and v == mx and a != b
            d.text((x + 14, y + 5), t, font=fb if best else f, fill=TEXT)
            if v is not None:  # srovnávací pruh
                bx0, bx1 = x + 14, x + w - 20
                d.rounded_rectangle([bx0, y + 24, bx1, y + 27], radius=2, fill=BAR_BG)
                d.rounded_rectangle([bx0, y + 24, bx0 + max(4, (bx1 - bx0) * v / mx), y + 27], radius=2, fill=col)
            x += w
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
