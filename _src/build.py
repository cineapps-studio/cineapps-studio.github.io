#!/usr/bin/env python3
"""Builds the CineApps site (Vietnamese at the root, English under /en/).

Run from anywhere:  python3 _src/build.py
Needs: jinja2 (pip install jinja2). Output goes to the repository root.
"""
import json
import math
import pathlib
import random

from jinja2 import Environment, FileSystemLoader, pass_context
from markupsafe import Markup, escape

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
SITE_URL = "https://cineapps-studio.github.io/"

FONT_FILES = [
    ("Be Vietnam Pro", "be-vietnam-pro", w) for w in (400, 500, 600, 700, 800)
] + [("Space Grotesk", "space-grotesk", w) for w in (500, 700)]
RANGES = {
    "vietnamese": "U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB",
    "latin-ext": "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF",
    "latin": "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD",
}


def font_css():
    out = []
    for family, slug, w in FONT_FILES:
        for sub, rng in RANGES.items():
            out.append(
                "@font-face{font-family:'%s';font-style:normal;font-display:swap;font-weight:%d;"
                "src:url(fonts/%s-%s-%d-normal.woff2) format('woff2');unicode-range:%s}"
                % (family, w, slug, sub, w, rng)
            )
    return "\n".join(out)


# ---------------------------------------------------------------- the scene
def _skyline(rng, x0, x1, base, hmin, hmax, wmin, wmax):
    x, out = x0, []
    while x < x1:
        w = rng.randint(wmin, wmax)
        h = rng.randint(hmin, hmax)
        out.append((x, base - h, w, h))
        x += w + rng.randint(-4, 6)
    return out


def scene_defs():
    """Hidden SVG holding the scene once (symbol #scn) and the monitoring filters."""
    return Markup('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
                  + FILTERS + '</defs>' + _scene_symbol() + '</svg>')


def scene(viewbox="0 0 1200 502", cls="scene", label=""):
    """One view of the scene. viewbox picks the crop."""
    role = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return Markup(f'<svg class="{cls}" viewBox="{viewbox}" preserveAspectRatio="xMidYMid slice"{role}>'
                  '<g class="sg"><use href="#scn" width="1200" height="502"/></g></svg>')


FILTERS = (
    # Log: flat, low contrast, low saturation, lifted blacks
    '<filter id="fLog" color-interpolation-filters="sRGB"><feColorMatrix type="saturate" values=".42"/>'
    '<feComponentTransfer><feFuncR type="linear" slope=".6" intercept=".22"/><feFuncG type="linear" slope=".6" intercept=".22"/>'
    '<feFuncB type="linear" slope=".6" intercept=".24"/></feComponentTransfer></filter>'
    # False colour: luminance in ten bands, each band a colour
    '<filter id="fFalse" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".2126 .7152 .0722 0 0  .2126 .7152 .0722 0 0  .2126 .7152 .0722 0 0  0 0 0 1 0"/>'
    '<feComponentTransfer><feFuncR type="discrete" tableValues=".5 .12 .22 .32 .22 .5 .96 .66 1 1"/>'
    '<feFuncG type="discrete" tableValues=".12 .36 .22 .32 .8 .5 .55 .66 .86 .14"/>'
    '<feFuncB type="discrete" tableValues=".78 .95 .22 .32 .34 .5 .66 .66 .1 .1"/></feComponentTransfer></filter>'
    # Peaking: edges of the luminance, painted red over the picture
    '<filter id="fPeak" color-interpolation-filters="sRGB" x="0" y="0" width="100%" height="100%">'
    '<feColorMatrix in="SourceGraphic" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  .2126 .7152 .0722 0 0" result="lum"/>'
    '<feConvolveMatrix in="lum" order="3" kernelMatrix="-1 -1 -1 -1 8 -1 -1 -1 -1" preserveAlpha="false" result="edge"/>'
    '<feComponentTransfer in="edge" result="edgeA"><feFuncA type="linear" slope="9"/></feComponentTransfer>'
    '<feFlood flood-color="#ff2d2d"/><feComposite in2="edgeA" operator="in" result="red"/>'
    '<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="red"/></feMerge></filter>'
)


def _scene_symbol():
    """A dusk riverside skyline with a filmmaker holding a phone on a gimbal."""
    rng = random.Random(20261208)
    p = "s-"
    figure = True
    W, horizon = 1200, 392
    far = _skyline(rng, -20, W + 20, horizon, 40, 150, 34, 80)
    near = _skyline(rng, -20, W + 20, horizon, 30, 190, 22, 62)
    # a landmark tower near the sun side
    near.append((700, horizon - 268, 34, 268))
    s = []
    s.append('<symbol id="scn" viewBox="0 0 1200 502">')
    s.append(f'<defs><linearGradient id="{p}sky" x1="0" y1="0" x2="0" y2="1">'
             '<stop offset="0" stop-color="#11162e"/><stop offset=".38" stop-color="#3d2c5c"/>'
             '<stop offset=".62" stop-color="#b4506f"/><stop offset=".8" stop-color="#f08a64"/>'
             '<stop offset="1" stop-color="#ffc07a"/></linearGradient>'
             f'<radialGradient id="{p}sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d8"/>'
             '<stop offset=".45" stop-color="#ffd08a"/><stop offset="1" stop-color="#ff9c5a" stop-opacity="0"/></radialGradient>'
             f'<linearGradient id="{p}river" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a3d5e"/>'
             '<stop offset=".5" stop-color="#2e1c37"/><stop offset="1" stop-color="#0d0a14"/></linearGradient>'
             f'<linearGradient id="{p}haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffb27a" stop-opacity="0"/>'
             '<stop offset="1" stop-color="#ffb27a" stop-opacity=".55"/></linearGradient></defs>')
    s.append(f'<g><rect width="{W}" height="{horizon}" fill="url(#{p}sky)"/>')
    for i in range(46):
        sx, sy = rng.uniform(0, W), rng.uniform(4, 150)
        s.append(f'<circle cx="{sx:.0f}" cy="{sy:.0f}" r="{rng.uniform(.6, 1.5):.1f}" fill="#fff" opacity="{rng.uniform(.25, .7):.2f}"/>')
    s.append(f'<circle cx="830" cy="262" r="230" fill="url(#{p}sun)" opacity=".55"/>')
    s.append('<circle cx="830" cy="262" r="54" fill="#fff1cf"/>')
    s.append(f'<rect y="250" width="{W}" height="{horizon - 250}" fill="url(#{p}haze)"/>')
    for (x, y, w, h) in far:
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h + 2}" fill="#8a4766" opacity=".55"/>')
    for (x, y, w, h) in near:
        s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h + 2}" fill="#26162f"/>')
    s.append(f'<path d="M717 {horizon - 268}l0 -40l3 0l0 40z" fill="#26162f"/>')
    win = []
    for (x, y, w, h) in near:
        for _ in range(int(h / 26)):
            if rng.random() < .55:
                wx = x + rng.randint(3, max(4, w - 7))
                wy = y + rng.randint(8, max(9, h - 10))
                win.append(f'<rect x="{wx}" y="{wy}" width="3" height="4"/>')
    s.append('<g fill="#ffd38a" opacity=".85">' + "".join(win) + "</g>")
    # river with reflections
    s.append(f'<rect y="{horizon}" width="{W}" height="{502 - horizon}" fill="url(#{p}river)"/>')
    s.append(f'<g transform="translate(0 {horizon * 2}) scale(1 -1)" opacity=".22">')
    for (x, y, w, h) in near:
        hh = h * .45
        s.append(f'<rect x="{x}" y="{horizon - hh:.0f}" width="{w}" height="{hh:.0f}" fill="#120a18"/>')
    s.append("</g>")
    for i in range(9):
        yy = horizon + 8 + i * 10
        ww = 90 - i * 8 + rng.randint(-6, 6)
        s.append(f'<rect x="{830 - ww / 2:.0f}" y="{yy}" width="{ww}" height="2.4" rx="1.2" fill="#ffd9a0" opacity="{.75 - i * .07:.2f}"/>')
    # birds
    for (bx, by, bs) in ((420, 150, 1), (452, 168, .8), (486, 142, .9), (1010, 110, .7)):
        s.append(f'<path d="M{bx} {by}q{7 * bs:.1f} {-7 * bs:.1f} {14 * bs:.1f} 0q{7 * bs:.1f} {-7 * bs:.1f} {14 * bs:.1f} 0" fill="none" stroke="#1d1229" stroke-width="2.2"/>')
    # embankment and railing
    s.append(f'<rect y="468" width="{W}" height="40" fill="#09070d"/>')
    s.append('<g stroke="#09070d" stroke-width="3">' + "".join(
        f'<line x1="{x}" y1="436" x2="{x}" y2="470"/>' for x in range(0, W + 1, 46)) + '</g>')
    s.append(f'<rect y="432" width="{W}" height="6" fill="#09070d"/>')
    if figure:
        # filmmaker, side view, facing right, phone on a gimbal
        s.append('<g fill="#09070d">'
                 '<circle cx="232" cy="318" r="15"/>'
                 '<path d="M220 300q12-14 26-4q-6 4-8 10z"/>'
                 '<path d="M214 338q18-10 34 0l6 66q-22 6-46 0z"/>'
                 '<path d="M214 400h40l-4 70h-12l-4-50l-4 50h-12z"/>'
                 '<path d="M246 346l38 6l-2 8l-40-4z"/>'
                 '<path d="M281 346l4-8l5 1v30h-6z"/>'
                 '<rect x="284" y="322" width="9" height="20" rx="2"/>'
                 '<rect x="286" y="316" width="30" height="16" rx="3"/>'
                 '</g>'
                 '<rect x="289" y="319" width="24" height="10" rx="1.5" fill="#ff8a5c" opacity=".55"/>')
    s.append("</g></symbol>")
    return "".join(s)


def waveform():
    """A small luminance waveform that matches the scene: bright where the sun is."""
    rng = random.Random(7)
    pts = []
    for i in range(0, 200, 2):
        x = i
        sun = math.exp(-((i - 138) / 16) ** 2)
        sky = 52 + 14 * math.sin(i / 30)
        for _ in range(5):
            y = 92 - (sky * rng.uniform(.6, 1.15) + sun * 40 * rng.random())
            pts.append(f'<rect x="{x}" y="{max(4, y):.0f}" width="1.6" height="1.6"/>')
        for _ in range(3):
            y = 92 - rng.uniform(4, 22)
            pts.append(f'<rect x="{x}" y="{y:.0f}" width="1.6" height="1.6"/>')
    return Markup('<svg viewBox="0 0 200 100" preserveAspectRatio="none" aria-hidden="true">'
                  '<g stroke="#ffffff22" stroke-width="1"><line x1="0" y1="8" x2="200" y2="8"/><line x1="0" y1="50" x2="200" y2="50"/><line x1="0" y1="92" x2="200" y2="92"/></g>'
                  '<g fill="#9dffb0" opacity=".85">' + "".join(pts) + "</g></svg>")


# ---------------------------------------------------------------- pages
PAGES = [
    ("index.html", "index.html", {}),
    ("app.html", "apps/cineraw/index.html", {"app": "raw"}),
    ("app.html", "apps/cinehue/index.html", {"app": "hue"}),
    ("app.html", "apps/cinemonitor/index.html", {"app": "mon"}),
    ("app.html", "apps/cinepicture/index.html", {"app": "pic"}),
    ("refund.html", "refund/index.html", {}),
    ("guide.html", "cineraw/index.html", {}),
]


def clean(path):
    return path.replace("index.html", "")


ORG = {"@type": "Organization", "@id": SITE_URL + "#org", "name": "CineApps", "url": SITE_URL,
       "logo": SITE_URL + "assets/img/og.png", "email": "cineapps.studio@gmail.com",
       "sameAs": ["https://www.facebook.com/cineapps.vn/", "https://www.youtube.com/@cineappsvn"]}


def _ld(data):
    """Structured data for search engines (schema.org, JSON-LD)."""
    return Markup('<script type="application/ld+json">%s</script>'
                  % json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c"))


def ld_site(lang):
    return _ld({"@context": "https://schema.org", "@graph": [
        ORG, {"@type": "WebSite", "name": "CineApps", "url": SITE_URL, "inLanguage": ["vi", "en"],
              "publisher": {"@id": ORG["@id"]}}]})


def ld_app(a, lang, url):
    return _ld({"@context": "https://schema.org", "@type": "MobileApplication", "name": a["name"], "url": url,
                "description": a["tagline"][0 if lang == "vi" else 1], "operatingSystem": "Android",
                "applicationCategory": "MultimediaApplication", "author": ORG})


def write_sitemap(pages):
    """pages: those in both languages, then robots.txt pointing to the map."""
    row = []
    for out in pages:
        vi, en = SITE_URL + clean(out), SITE_URL + "en/" + clean(out)
        alt = "".join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % x
                      for x in (("vi", vi), ("en", en), ("x-default", en)))
        row += ["<url><loc>%s</loc>%s</url>" % (loc, alt) for loc in (vi, en)]
    row.append("<url><loc>%sprivacy/</loc></url>" % SITE_URL)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
        'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(row) + "\n</urlset>\n")
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /_src/\n\nSitemap: %ssitemap.xml\n" % SITE_URL)


def main():
    env = Environment(loader=FileSystemLoader(SRC / "templates"), autoescape=True,
                      trim_blocks=True, lstrip_blocks=True)

    @pass_context
    def T(ctx, vi, en):
        s = vi if ctx["lang"] == "vi" else en
        return Markup(s) if "<" in s else escape(s)

    @pass_context
    def u(ctx, path):
        """Link to a file of the same language, relative to the current page."""
        target = ("en/" + path) if ctx["lang"] == "en" else path
        return ctx["rel"] + target

    @pass_context
    def ua(ctx, path):
        """Link to a shared file (assets, privacy), relative to the current page."""
        return ctx["rel"] + path

    env.globals.update(SITE_URL=SITE_URL, clean=clean, ld_site=ld_site, ld_app=ld_app)
    env.globals.update(T=T, u=u, ua=ua, scene=scene, scene_defs=scene_defs, waveform=waveform)
    from apps import APPS  # noqa: E402  (data lives beside this script)
    env.globals["APPS"] = APPS
    env.globals["VIDEOS"] = ["aBfS3NBPFHE", "k4WjBSEOgw8"]   # YouTube @cineappsvn, shot and graded with the apps
    from guide import SECTIONS  # noqa: E402
    env.globals["SECTIONS"] = SECTIONS

    css = (SRC / "site.css").read_text().replace("@@FONTS@@", font_css())
    (ROOT / "assets" / "site.css").write_text(css)
    # the fonts alone, for cinehue-pc/ (a hand-written page with its own styles)
    (ROOT / "assets" / "fonts.css").write_text(font_css())
    (ROOT / "assets" / "site.js").write_text((SRC / "site.js").read_text())

    for tpl, out, extra in PAGES:
        for lang in ("vi", "en"):
            path = out if lang == "vi" else "en/" + out
            depth = path.count("/")
            ctx = dict(lang=lang, rel="../" * depth, page=out, path=path,
                       alt=("../" * depth) + (("en/" + out) if lang == "vi" else out),
                       canonical=SITE_URL + path.replace("index.html", ""), **extra)
            if "app" in extra:
                ctx["a"] = APPS[extra["app"]]
            html = env.get_template(tpl).render(**ctx)
            dest = ROOT / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(html)
            print("wrote", path)
    for tpl, out in (("privacy.html", "privacy/index.html"), ("404.html", "404.html")):
        depth = out.count("/")
        html = env.get_template(tpl).render(lang="vi", rel=("/" if out == "404.html" else "../" * depth), page=out, path=out,
                                            alt=None, canonical=SITE_URL + out.replace("index.html", ""))
        (ROOT / out).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / out).write_text(html)
        print("wrote", out)

    # cinehue-pc/ is written by hand in Vietnamese; its English page is made from it
    from pc_en import translate  # noqa: E402
    dest = ROOT / "en" / "cinehue-pc" / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(translate((ROOT / "cinehue-pc" / "index.html").read_text()))
    print("wrote en/cinehue-pc/index.html")
    write_sitemap([out for _, out, _ in PAGES] + ["cinehue-pc/index.html"])
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(SRC))
    main()
