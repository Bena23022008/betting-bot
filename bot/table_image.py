"""Vykreslí tabulku zápasu jako PNG ve stylu Excelu (mřížka, barevná hlavička, bloky)."""
import io
import os

from PIL import Image, ImageDraw, ImageFont

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu", "/usr/share/fonts/dejavu", "/Library/Fonts", "C:/Windows/Fonts"]

HEAD_BG = (31, 78, 121)      # tmavě modrá jako Excel styl tabulky
HEAD_FG = (255, 255, 255)
SEC_BG = (189, 215, 238)     # světle modrá pro bloky
SEC_FG = (31, 56, 100)
ROW_A = (255, 255, 255)
ROW_B = (242, 242, 242)
GRID = (191, 191, 191)
TEXT = (33, 33, 33)
SUM_BG = (255, 242, 204)     # žlutá pro součet
EXP_FG = (0, 97, 0)          # zelená pro řádek „čekám“
TITLE_BG = (68, 114, 196)


def _font(bold=False, size=15):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def render_png(title, subtitle, home, away, rows):
    f, fb, ft = _font(), _font(True), _font(True, 17)
    widths = [190, 130, 130, 70]
    rh = 28
    W = sum(widths) + 1
    n_rows = len(rows) + 1
    H = 56 + n_rows * rh + 1
    img = Image.new("RGB", (W, H), ROW_A)
    d = ImageDraw.Draw(img)

    # titulek
    d.rectangle([0, 0, W, 55], fill=TITLE_BG)
    d.text((10, 6), title, font=ft, fill=HEAD_FG)
    d.text((10, 31), subtitle, font=f, fill=(222, 235, 247))

    def cell(x, y, w, text, bg, fg, font, align="center"):
        d.rectangle([x, y, x + w, y + rh], fill=bg, outline=GRID)
        tw = d.textlength(text, font=font)
        tx = x + 8 if align == "left" else x + (w - tw) / 2
        d.text((tx, y + 6), text, font=font, fill=fg)

    y = 56
    x = 0
    for w, t in zip(widths, ["", home[:16], away[:16], "Součet"]):
        cell(x, y, w, t, HEAD_BG, HEAD_FG, fb)
        x += w
    y += rh
    stripe = 0
    for r in rows:
        if r[1] is None:  # blok
            d.rectangle([0, y, W - 1, y + rh], fill=SEC_BG, outline=GRID)
            d.text((8, y + 6), r[0], font=fb, fill=SEC_FG)
            stripe = 0
        else:
            bg = ROW_A if stripe % 2 == 0 else ROW_B
            exp = r[0] == "čekám"
            fg = EXP_FG if exp else TEXT
            fnt = fb if exp else f
            x = 0
            for i, (w, t) in enumerate(zip(widths, r)):
                cbg = SUM_BG if i == 3 and t else bg
                cell(x, y, w, t, cbg, fg, fb if i == 3 and t else fnt, "left" if i == 0 else "center")
                x += w
            stripe += 1
        y += rh
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return buf.getvalue()
