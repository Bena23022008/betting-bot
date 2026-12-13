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


# ---------- velká tabulka na šířku: bloky ve dvou polovinách ----------

def _blocks(rows):
    out, cur = [], None
    for r in rows:
        if r[3] == "sec":
            cur = [r]
            out.append(cur)
        elif cur is not None:
            cur.append(r)
    return out


def _panel(d, x0, y0, widths, home, away, blocks, F):
    """Nakreslí jednu polovinu (hlavička sloupců + bloky). Vrací spodní y."""
    f, fb, fs, fsec = F
    W = sum(widths)
    hh, rh, sh = 76, 44, 38
    y = y0
    d.rectangle([x0, y, x0 + W, y + hh - 1], fill=PURPLE_2)
    x = x0 + widths[0]
    for w, t, col, lab in ((widths[1], home, HOME, "DOMÁCÍ"), (widths[2], away, AWAY, "HOSTÉ")):
        lines = [lab] + _wrap(d, t.upper(), fs, w - 44)[:2]
        ty = y + (hh - 19 * len(lines)) / 2
        d.ellipse([x + 16, y + hh / 2 - 6, x + 28, y + hh / 2 + 6], fill=col)
        for ln in lines:
            d.text((x + 36, ty), ln, font=fs, fill=(196, 182, 214) if ln == lab else WHITE)
            ty += 19
        x += w
    y += hh
    for blk in blocks:
        for r in blk:
            kind = r[3]
            if kind == "sec":
                d.rectangle([x0, y, x0 + W, y + sh - 1], fill=SEC_BG)
                d.rectangle([x0, y, x0 + 6, y + sh - 1], fill=PURPLE_2)
                d.text((x0 + 18, y + 8), r[0].upper(), font=fsec, fill=PURPLE)
                y += sh
                continue
            if kind in ("safe", "value"):
                col = SAFE if kind == "safe" else VALUE
                lab = r[0].upper()
                tw = d.textlength(lab, font=fs)
                d.rounded_rectangle([x0 + 16, y + 10, x0 + 16 + tw + 22, y + 34], radius=12, fill=col)
                d.text((x0 + 27, y + 12), lab, font=fs, fill=WHITE)
                room = widths[1] + widths[2] - 24
                for size in (17, 16, 15, 14, 13):  # celý tip radši menším písmem než useknutý
                    ftip = _font(True, size)
                    if d.textlength(r[1] or "", font=ftip) <= room:
                        break
                d.text((x0 + widths[0] + 16, y + 11 + (17 - size) // 2), _fit(d, r[1], ftip, room), font=ftip, fill=TEXT)
                d.line([x0, y + rh - 1, x0 + W, y + rh - 1], fill=LINE)
                y += rh
                continue
            d.text((x0 + 18, y + 11), r[0], font=f, fill=TEXT)
            a, b = _num(r[1]), _num(r[2])
            mx = max(a or 0, b or 0) or 1
            x = x0 + widths[0]
            for w, t, v, col in ((widths[1], r[1], a, HOME), (widths[2], r[2], b, AWAY)):
                best = v is not None and v == mx and a != b
                d.text((x + 16, y + 6), t, font=fb if best else f, fill=TEXT)
                if v is not None:
                    bx0, bx1 = x + 16, x + w - 24
                    d.rounded_rectangle([bx0, y + 33, bx1, y + 37], radius=2, fill=BAR_BG)
                    d.rounded_rectangle([bx0, y + 33, bx0 + max(5, (bx1 - bx0) * v / mx), y + 37], radius=2, fill=col)
                x += w
            d.line([x0, y + rh - 1, x0 + W, y + rh - 1], fill=LINE)
            y += rh
    return y


def _panel_height(blocks):
    return 76 + sum(38 if r[3] == "sec" else 44 for blk in blocks for r in blk)


def render_wide(title, subtitle, home, away, rows, h2h_rows=None, h2h_cols=None):
    F = (_font(size=19), _font(True, 19), _font(True, 15), _font(True, 18))
    ft, fsub = _font(True, 30), _font(size=19)
    widths = [240, 285, 285]
    PW, GAP, M = sum(widths), 28, 24
    W = M * 2 + PW * 2 + GAP
    blocks = _blocks(rows)
    half = (len(blocks) + 1) // 2
    left, right = blocks[:half], blocks[half:]
    ph = max(_panel_height(left), _panel_height(right))
    h2h_img = render_h2h_big(h2h_rows, h2h_cols, W - 2 * M) if h2h_rows else None
    H = 110 + ph + M + ((h2h_img.height + M) if h2h_img else 0)
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 95], fill=PURPLE)
    d.text((M, 14), _fit(d, title, ft, W - 2 * M), font=ft, fill=WHITE)
    d.text((M, 58), _fit(d, subtitle, fsub, W - 2 * M), font=fsub, fill=(196, 182, 214))
    y0 = 110
    _panel(d, M, y0, widths, home, away, left, F)
    _panel(d, M + PW + GAP, y0, widths, home, away, right, F)
    if h2h_img:
        img.paste(h2h_img, (M, y0 + ph + M))
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def render_h2h_big(rows, cols, width):
    f, fb, fs = _font(size=18), _font(True, 18), _font(True, 15)
    rh = 40
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    extra = [int(max(90, probe.textlength(lab.upper(), font=fs) + 30)) for _, lab in cols]
    base = [140, 0, 120]
    base[1] = int(width - base[0] - base[2] - sum(extra))
    widths = base + extra
    W = sum(widths)
    H = 46 + 38 + rh * len(rows) + 2
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 45], fill=PURPLE)
    d.text((18, 11), f"HEAD TO HEAD · POSLEDNÍCH {len(rows)} VZÁJEMNÝCH ZÁPASŮ", font=_font(True, 19), fill=WHITE)
    y, x = 46, 0
    d.rectangle([0, y, W, y + 37], fill=PURPLE_2)
    for i, (w, t) in enumerate(zip(widths, ["DATUM", "ZÁPAS", "VÝSLEDEK"] + [lab.upper() for _, lab in cols])):
        tw = d.textlength(t, font=fs)
        d.text((x + 16 if i == 1 else x + (w - tw) / 2, y + 10), t, font=fs, fill=WHITE)
        x += w
    y += 38
    for i, r in enumerate(rows):
        if i % 2:
            d.rectangle([0, y, W, y + rh - 1], fill=(250, 248, 252))
        vals = [date.fromisoformat(r["date"]).strftime("%d.%m.%Y"), f"{r['home']} – {r['away']}", r["ft"]] + \
               [r.get(k) or "" for k, _ in cols]
        x = 0
        for j, (w, t) in enumerate(zip(widths, vals)):
            font = fb if j == 2 else f
            t = _fit(d, t, font, w - 20)
            tw = d.textlength(t, font=font)
            if j == 2:
                d.rounded_rectangle([x + (w - tw) / 2 - 10, y + 7, x + (w + tw) / 2 + 10, y + 33], radius=12, fill=TOT_BG)
            d.text((x + 16 if j == 1 else x + (w - tw) / 2, y + 9), t, font=font, fill=MUTED if j == 0 else TEXT)
            x += w
        d.line([0, y + rh - 1, W, y + rh - 1], fill=LINE)
        y += rh
    return img


def _clean(text):
    """Barevné emoji DejaVu neumí: hvězdy na ★, ostatní emoji pryč."""
    text = text.replace("⭐", "★")
    return "".join(ch for ch in text if ord(ch) < 0x2190 or ch in "★⌀…").strip()


def render_analysis(title, items, width=1696):
    """items = [(téma, text, zvýraznění)]; zvýraznění: None / "tip" / "bb"."""
    f, fb, ft = _font(size=19), _font(True, 19), _font(True, 22)
    M, LW, LH = 24, 270, 27
    TW = width - 2 * M - LW - 32
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    prepared = []
    for topic, text, hl in items:
        lines = []
        for para in _clean(text).split("\n"):
            words, cur = para.split(), ""
            for w in words:
                t = f"{cur} {w}".strip()
                if probe.textlength(t, font=fb if hl in ("tip", "bb") else f) <= TW or not cur:
                    cur = t
                else:
                    lines.append(cur)
                    cur = w
            lines.append(cur)
        prepared.append((_clean(topic), lines, hl, max(48 if len(topic) < 18 else 75, 20 + LH * len(lines))))
    H = 70 + sum(p[3] for p in prepared) + M
    img = Image.new("RGB", (width, H), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, width, 55], fill=PURPLE)
    d.text((M, 14), _fit(d, title, ft, width - 2 * M), font=ft, fill=WHITE)
    y = 62
    for topic, lines, hl, h in prepared:
        bg = {"tip": TOT_BG, "bb": EXP_BG, "safe": (226, 245, 235), "value": (255, 238, 218),
              "ai": (225, 238, 252), "drop": (252, 226, 226)}.get(hl, SEC_BG)
        bar = {"tip": SAFE, "bb": VALUE, "safe": SAFE, "value": VALUE, "ai": (30, 110, 210), "drop": (200, 40, 40)}.get(hl, PURPLE_2)
        d.rectangle([M, y, M + LW, y + h - 1], fill=bg)
        d.rectangle([M, y, M + 6, y + h - 1], fill=bar)
        tl = _wrap(d, topic.upper(), fb, LW - 28)
        for i, ln in enumerate(tl[:2]):
            d.text((M + 18, y + 12 + i * LH), ln, font=fb, fill=PURPLE)
        if hl in ("tip", "bb"):
            d.rectangle([M + LW, y, width - M, y + h - 1], fill=bg)
        ty = y + 11
        for ln in lines:
            d.text((M + LW + 18, ty), ln, font=fb if hl in ("tip", "bb") else f, fill=TEXT)
            ty += LH
        d.line([M, y + h - 1, width - M, y + h - 1], fill=LINE)
        y += h
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue()


def join_pngs(pngs, gap=10):
    """Spojí obrázky pod sebe do jednoho (stejná šířka, bílé pozadí)."""
    ims = [Image.open(io.BytesIO(p)).convert("RGB") for p in pngs]
    W = max(i.width for i in ims)
    out = Image.new("RGB", (W, sum(i.height for i in ims) + gap * (len(ims) - 1)), WHITE)
    y = 0
    for i in ims:
        out.paste(i, (0, y))
        y += i.height + gap
    buf = io.BytesIO()
    out.save(buf, "PNG", optimize=True)
    return buf.getvalue()


# ---------- tabulka hráčů (tipy jen na hráče) ----------

PCOLS = [("HRÁČ", None), ("ZÁP.", "n"), ("G", "goals"), ("A", "assists"), ("SNB ⌀", "sot"), ("STŘ. ⌀", "shots"),
         ("MIMO ⌀", "off"), ("ŽK", "yc"), ("FAUL ⌀", "fouls"), ("SNB POSL. 5", "last5_sot")]


def _players_panel(d, x0, y0, W, team, col, rows, F):
    f, fb, fs = F
    widths = [W - 70 * 6 - 80 - 130] + [70, 50, 50, 80, 80, 80, 50, 80, 130][:0]
    widths = [W - (60 + 46 + 46 + 78 + 78 + 78 + 46 + 78 + 120)] + [60, 46, 46, 78, 78, 78, 46, 78, 120]
    d.rectangle([x0, y0, x0 + W, y0 + 44], fill=PURPLE_2)
    d.ellipse([x0 + 14, y0 + 16, x0 + 26, y0 + 28], fill=col)
    d.text((x0 + 34, y0 + 11), _fit(d, team.upper(), _font(True, 18), W - 50), font=_font(True, 18), fill=WHITE)
    y = y0 + 44
    d.rectangle([x0, y, x0 + W, y + 32], fill=SEC_BG)
    x = x0
    for w, (lab, _) in zip(widths, PCOLS):
        tw = d.textlength(lab, font=fs)
        d.text((x + 12 if lab == "HRÁČ" else x + (w - tw) / 2, y + 8), lab, font=fs, fill=PURPLE)
        x += w
    y += 32
    best = {k: max((r.get(k) or 0) for r in rows) if rows else 0 for _, k in PCOLS if k and k != "last5_sot"}
    for i, r in enumerate(rows):
        if i % 2:
            d.rectangle([x0, y, x0 + W, y + 37], fill=(250, 248, 252))
        x = x0
        for w, (lab, k) in zip(widths, PCOLS):
            if k is None:
                t = r["name"] + ("" if r.get("lineup") else " *")
            elif k == "last5_sot":
                t = " ".join(str(v) for v in r.get(k) or []) or "–"
            elif k in ("sot", "shots", "off", "fouls"):
                t = "–" if r.get(k) is None else f"{r[k]:.1f}".replace(".", ",")
            else:
                t = str(r.get(k) if r.get(k) is not None else "–")
            hi = k and k != "last5_sot" and r.get(k) and r.get(k) == best.get(k) and best.get(k)
            font = fb if (k is None or hi) else f
            t = _fit(d, t, font, w - 14)
            tw = d.textlength(t, font=font)
            d.text((x + 12 if k is None else x + (w - tw) / 2, y + 8), t, font=font, fill=TEXT)
            x += w
        d.line([x0, y + 37, x0 + W, y + 37], fill=LINE)
        y += 38
    return y


def render_players(title, subtitle, home, away, rows_home, rows_away):
    F = (_font(size=17), _font(True, 17), _font(True, 14))
    M, GAP, PW = 24, 28, 820
    W = M * 2 + PW * 2 + GAP
    n = max(len(rows_home), len(rows_away), 1)
    H = 110 + 44 + 32 + 38 * n + 50
    img = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 95], fill=PURPLE)
    d.text((M, 14), _fit(d, title, _font(True, 30), W - 2 * M), font=_font(True, 30), fill=WHITE)
    d.text((M, 58), _fit(d, subtitle, _font(size=19), W - 2 * M), font=_font(size=19), fill=(196, 182, 214))
    _players_panel(d, M, 110, PW, home, HOME, rows_home, F)
    _players_panel(d, M + PW + GAP, 110, PW, away, AWAY, rows_away, F)
    d.text((M, H - 34), "Průměry na zápas v základu · ZÁP. = počet zápasů v základu · * = není v předpokládané sestavě, "
           "vybrán podle posledních zápasů", font=_font(size=15), fill=MUTED)
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue()
