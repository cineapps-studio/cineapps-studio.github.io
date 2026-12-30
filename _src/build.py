#!/usr/bin/env python3
"""Builds the CineApps site (Vietnamese at the root, English under /en/).

Run from anywhere:  python3 _src/build.py
Needs: jinja2 (pip install jinja2). Output goes to the repository root.
"""
import json
import os
import pathlib
import re
from urllib.parse import quote

from jinja2 import Environment, FileSystemLoader, pass_context
from markupsafe import Markup, escape

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
SITE_URL = "https://cineapps-studio.github.io/"

# Launch switch. "soon": every main button leads to the place where the launch date is posted first.
# "live": the same buttons become Google Play buttons. Change this one word on launch day and rebuild.
# (LAUNCH=live python3 _src/build.py previews it.)
LAUNCH = os.environ.get("LAUNCH", "soon")
PLAY_ID = {"raw": "com.cineapps.raw", "hue": "com.cineapps.hue"}
# Short links for the channels' profiles: /tt/ in the TikTok bio, and so on. After launch, Play Console
# (Acquisition reports) shows how many installs came from each one, with no tracking on this site.
SOURCES = {"tt": "tiktok", "fb": "facebook", "yt": "youtube", "dc": "discord", "rd": "reddit"}


def play(app, source="website", place="site"):
    ref = "utm_source=%s&utm_medium=%s&utm_campaign=launch" % (source, place)
    return "https://play.google.com/store/apps/details?id=%s&referrer=%s" % (PLAY_ID[app], quote(ref, safe=""))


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


# ---------------------------------------------------------------- pages
PAGES = [
    ("index.html", "index.html", {}),
    ("app.html", "apps/cineraw/index.html", {"app": "raw"}),
    ("app.html", "apps/cinehue/index.html", {"app": "hue"}),
    ("app.html", "apps/cineonset/index.html", {"app": "mon"}),
    ("app.html", "apps/cinepicture/index.html", {"app": "pic"}),
    ("refund.html", "refund/index.html", {}),
    ("guide.html", "cineraw/index.html", {}),
]


# old addresses that lead to the new page
MOVED = {"apps/cinemonitor/": "apps/cineonset/", "en/apps/cinemonitor/": "en/apps/cineonset/"}


def write_moved():
    for old, new in MOVED.items():
        p = ROOT / old / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text('<!DOCTYPE html>\n<html><head><meta charset="utf-8"><title>CineApps</title><meta name="robots" content="noindex">'
                     '<link rel="canonical" href="%s"><meta http-equiv="refresh" content="0; url=%s"></head>'
                     '<body><a href="%s">CineOnset</a></body></html>\n' % ((SITE_URL + new,) * 3))
        print("wrote", old + "index.html")


def clean(path):
    return path.replace("index.html", "")


ORG = {"@type": "Organization", "@id": SITE_URL + "#org", "name": "CineApps", "url": SITE_URL,
       "logo": SITE_URL + "assets/img/og-home-vi.jpg", "email": "cineapps.studio@gmail.com",
       "sameAs": ["https://www.facebook.com/cineapps.vn/", "https://www.youtube.com/@cineappsvn", "https://www.tiktok.com/@cineapps.vn", "https://discord.gg/zWeCMemPWH"]}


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


def fill_pc(s):
    """Masks and effect nodes on the CineHue PC page come from hue_tools.py, between <!--name--> and <!--/name-->."""
    from hue_tools import FX, FX_COUNT, MASKS, MASK_NOTE
    parts = {
        "masks": "\n".join('<div><img src="../assets/shots/%s" width="960" height="540" loading="lazy" decoding="async" alt="%s"><h3>%s</h3><p>%s</p></div>'
                           % (f, alt[0], n[0], t[0]) for f, n, t, alt in MASKS),
        "masknote": MASK_NOTE[0],
        "fx": "\n".join("<div><h3>%s</h3><dl>%s</dl></div>" % (g[0], "".join("<div><dt>%s</dt><dd>%s</dd></div>" % (n, t[0]) for n, t in rows))
                        for g, rows in FX),
        "fxcount": str(FX_COUNT),
    }
    for k, v in parts.items():
        s, n = re.subn(r"(<!--%s-->).*?(<!--/%s-->)" % (k, k), lambda m: m.group(1) + v + m.group(2), s, flags=re.S)
        assert n, k
    return s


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
    env.globals.update(T=T, u=u, ua=ua, LAUNCH=LAUNCH, PLAY_ID=PLAY_ID, play=play)
    from apps import APPS  # noqa: E402  (data lives beside this script)
    env.globals["APPS"] = APPS
    # YouTube @cineappsvn: (id, landscape?, caption). The English pages keep the two clips without speech.
    env.globals["VIDEOS"] = {
        "en": [("aBfS3NBPFHE", False, "Watch on YouTube"), ("k4WjBSEOgw8", False, "Watch on YouTube")],
        "home": [("viI8OFrRvfI", False, "CineRAW trong 15 giây"), ("dYJWHsu6s1E", False, "CineHue trong 15 giây")],
        "raw": [("k64beYyVVMU", True, "Cách dùng CineRAW từ A đến Z, 4 phút"), ("A4EP__CzkO0", False, "4 cảnh là đủ dựng một video")],
        "hue": [("39Ml647auqM", True, "Cách dùng CineHue từ A đến Z, 4 phút"), ("YUpY2EiRUVo", False, "Clip Log xám thành nắng vàng, bật từng node")],
        "guide": [("k64beYyVVMU", True, "Cách dùng CineRAW từ A đến Z, 4 phút")]}
    from guide import SECTIONS  # noqa: E402
    env.globals["SECTIONS"] = SECTIONS

    import hue_tools  # noqa: E402
    import shots  # noqa: E402
    env.globals.update(MASKS=hue_tools.MASKS, MASK_NOTE=hue_tools.MASK_NOTE, FX=hue_tools.FX,
                       FX_COUNT=hue_tools.FX_COUNT, SPECIAL=hue_tools.SPECIAL,
                       HUE_STEPS=shots.HUE, GARDEN=shots.GARDEN, STREET=shots.STREET)

    css = (SRC / "site.css").read_text().replace("@@FONTS@@", font_css())
    (ROOT / "assets" / "site.css").write_text(css)
    # the fonts alone, for cinehue-pc/ (a hand-written page with its own styles)
    (ROOT / "assets" / "fonts.css").write_text(font_css())
    (ROOT / "assets" / "site.js").write_text((SRC / "site.js").read_text())

    if LAUNCH == "live":
        for k in PLAY_ID:
            APPS[k]["status"], APPS[k]["pill"] = ("Đã có trên Google Play", "On Google Play"), "test"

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

    for code, source in SOURCES.items():
        for lang, path in (("vi", code + "/index.html"), ("en", "en/" + code + "/index.html")):
            depth = path.count("/")
            html = env.get_template("go.html").render(
                lang=lang, rel="../" * depth, page=code + "/index.html", path=path, source=source,
                alt="../" * depth + (("en/" if lang == "vi" else "") + code + "/index.html"),
                canonical=SITE_URL + ("" if lang == "vi" else "en/"))
            (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
            (ROOT / path).write_text(html)
            print("wrote", path)

    # cinehue-pc/ is written by hand in Vietnamese; its English page is made from it
    from pc_en import translate  # noqa: E402
    dest = ROOT / "en" / "cinehue-pc" / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    vi = ROOT / "cinehue-pc" / "index.html"
    vi.write_text(fill_pc(vi.read_text()))
    dest.write_text(translate(vi.read_text()))
    print("wrote en/cinehue-pc/index.html")
    write_moved()
    write_sitemap([out for _, out, _ in PAGES] + ["cinehue-pc/index.html"])
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    import sys
    sys.path.insert(0, str(SRC))
    main()
