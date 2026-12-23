"""Share pictures (1200x630) for every page, from the site's own frames. Run by hand: python3 _src/og.py"""
import base64, pathlib
from playwright.sync_api import sync_playwright
from apps import APPS
R = pathlib.Path(__file__).resolve().parent.parent
b = lambda p, m: f"data:{m};base64," + base64.b64encode((R / p).read_bytes()).decode()
face = lambda n, f, w: f"@font-face{{font-family:'{n}';font-weight:{w};src:url({b('assets/fonts/' + f, 'font/woff2')})}}"
FONTS = "".join(face(n + s, f"{q}-{x}-{w}-normal.woff2", w) for n, q, w in (("D", "space-grotesk", 700), ("B", "be-vietnam-pro", 500))
                for s, x in (("l", "latin"), ("e", "latin-ext"), ("v", "vietnamese")))
HOME = dict(name="CineApps", icon="cineapps-icon.svg", tagline=("Làm phim từ chiếc điện thoại.", "Cinema from your phone."))
JOBS = {"home": (HOME, "slog3-5-done", "50% 60%"), "raw": (APPS["raw"], "slog3-5-done", "50% 60%"), "hue": (APPS["hue"], "slog3-6-done", "50% 50%"),
        "mon": (APPS["mon"], "monitor", "50% 50%"), "pic": (APPS["pic"], "pic-garden-done", "50% 42%")}
with sync_playwright() as p:
    br = p.chromium.launch(); g = br.new_page(viewport={"width": 1200, "height": 630})
    for k, (a, img, pos) in JOBS.items():
        for i, l in enumerate(("vi", "en")):
            g.set_content(f"""<style>{FONTS}*{{margin:0}}body{{width:1200px;height:630px;position:relative;background:#0a0a0c;color:#fff;overflow:hidden}}
.p{{position:absolute;inset:0;background:url({b(f'assets/shots/{img}.webp', 'image/webp')}) {pos}/cover}}
.s{{position:absolute;inset:0;background:linear-gradient(0deg,#0a0a0cf5 0,#0a0a0cd0 32%,#0a0a0c30 62%,#0a0a0c00 80%)}}
.t{{position:absolute;left:64px;right:64px;bottom:56px;display:grid;gap:18px}}.n{{display:flex;align-items:center;gap:24px;font:700 84px/1 Dl,De,Dv}}.n img{{width:92px;height:92px;border-radius:22px}}
p{{font:500 38px/1.35 Bl,Be,Bv;color:#e6e6ec;max-width:1000px}}</style><div class=p></div><div class=s></div>
<div class=t><div class=n><img src="{b('assets/img/' + a['icon'], 'image/svg+xml')}">{a['name']}</div><p>{a['tagline'][i]}</p></div>""")
            g.evaluate("document.fonts.ready"); g.wait_for_timeout(300)
            g.screenshot(path=str(R / f"assets/img/og-{k}-{l}.jpg"), type="jpeg", quality=86)
