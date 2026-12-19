"""Společné záložky nahoře na všech stránkách webu (Tikety · Statistiky · Tipy)."""

TABS = [("tikety", "tikety.html", "🎫 Dnešní tikety"), ("bilance", "bilance.html", "📊 Statistiky"), ("tipy", "./", "⚽ Tipy a rozbory")]


def nav_html(active):
    links = "".join(f'<a href="{href}" class="{"on" if key == active else ""}">{text}</a>' for key, href, text in TABS)
    return ('<style>.topnav{position:sticky;top:0;z-index:50;display:flex;justify-content:center;gap:8px;flex-wrap:wrap;'
            'padding:10px;background:rgba(6,9,13,.92);backdrop-filter:blur(6px);border-bottom:1px solid #1a2430;'
            'font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}'
            '.topnav a{color:#c9d4df;text-decoration:none;font-weight:700;font-size:15px;padding:9px 16px;border-radius:999px;border:1px solid #1f2b38}'
            '.topnav a:hover{border-color:#3b9bff}.topnav a.on{background:#1f7fff;border-color:#1f7fff;color:#fff}</style>'
            f'<nav class="topnav">{links}</nav>')
