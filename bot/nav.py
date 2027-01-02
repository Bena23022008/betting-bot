"""Společné záložky nahoře na všech stránkách webu (Tikety · Statistiky · Tipy)."""

TABS = [("jistoty", "jistoty.html", "🎯 Jistoty živě"), ("tikety", "tikety.html", "🎫 Dnešní tikety"), ("bilance", "bilance.html", "📊 Statistiky"), ("rozbor", "rozbor.html", "🔎 Rozbory zápasů"), ("tipy", "./", "⚽ Tipy"), ("hokej", "hokej.html", "🏒 Hokej")]


def match_slug(name):
    """Kotva zápasu na stránce rozbor.html (stejná ze všech stránek)."""
    import re
    import unicodedata
    t = unicodedata.normalize("NFKD", str(name or "")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") or "zapas"


def match_link(name, text=None):
    """Odkaz z názvu zápasu na jeho rozbor (uživatel 21. 12.: klik na zápas → rozbor)."""
    import html
    return f'<a class="mlink" href="rozbor.html#{match_slug(name)}">{html.escape(str(text if text is not None else name or ""))}</a>'


def nav_html(active):
    links = "".join(f'<a href="{href}" class="{"on" if key == active else ""}">{text}</a>' for key, href, text in TABS)
    return ('<style>.topnav{position:sticky;top:0;z-index:50;display:flex;justify-content:center;gap:8px;flex-wrap:wrap;'
            'padding:10px;background:rgba(6,9,13,.92);backdrop-filter:blur(6px);border-bottom:1px solid #1a2430;'
            'font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}'
            '.topnav a{color:#c9d4df;text-decoration:none;font-weight:700;font-size:15px;padding:9px 16px;border-radius:999px;border:1px solid #1f2b38}'
            '.topnav a:hover{border-color:#3b9bff}.topnav a.on{background:#1f7fff;border-color:#1f7fff;color:#fff}</style>'
            f'<nav class="topnav" data-gen="{GEN}">{links}</nav>' + REFRESH_JS)


import time as _time

GEN = str(int(_time.time()))  # čas sestavení webu; novější verze na serveru = obnovit

# Každých 10 s stáhne stránku znovu (bez cache) a když je na webu novější sestavení (data-gen)
# než to, co je v prohlížeči (i stará kopie z mezipaměti), načte novou verzi s ?v= mimo cache. Když se nic nezměnilo, nic neblikne.
REFRESH_JS = """<script>(function(){
var url=location.pathname,n=document.querySelector('nav[data-gen]'),mine=n?+n.dataset.gen:0;
function chk(){if(document.hidden)return;
fetch(url+'?v='+Date.now(),{cache:'no-store'}).then(function(r){return r.ok?r.text():null}).then(function(t){
var m=t&&t.match(/data-gen="(\d+)"/); if(m&&+m[1]>mine){sessionStorage.setItem('sy',scrollY);location.replace(url+'?v='+m[1]+location.hash)}}).catch(function(){})}
var y=sessionStorage.getItem('sy'); if(y!==null){sessionStorage.removeItem('sy');addEventListener('load',function(){scrollTo(0,+y)})}
chk(); setInterval(chk,10000); document.addEventListener('visibilitychange',chk);
})();</script>"""
