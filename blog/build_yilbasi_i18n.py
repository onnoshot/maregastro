# -*- coding: utf-8 -*-
"""Build ONLY the New Year 2027 cluster in EN/AR/RU (10 posts + refreshed sapanca-yilbasi-yemegi), idempotent.

Usage: python3 -I blog/build_yilbasi_i18n.py

Why not rebuild_translations.py: it regenerates the three blog indexes from posts_i18n_data only and would
drop the EN-only posts (added 2026-11-17) from en/blog/index.html. This script instead inserts the new cards
into the existing indexes, adds hreflang to the TR pages, and extends sitemap.xml / llms.txt surgically.
In-text links are localized per language to the pages that really exist in <lang>/blog/.
"""
import glob, html, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import build_blog_i18n as I
import posts_i18n_data as P
import posts_yilbasi_en

SITE = "https://maregastro.com"
HUB = "sapanca-yilbasi-yemegi"
NEW = list(posts_yilbasi_en.POSTS.keys())
LANGS = ("en", "ar", "ru")
TODAY = posts_yilbasi_en.DATE

for lang in LANGS:
    existing = {os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ROOT, lang, "blog", "*.html"))} - {"index"}
    I.SLUGS = existing | set(NEW)
    for slug in NEW + [HUB]:
        data = P.POSTS[slug][lang]
        data["rel"] = I.REL_MAP[slug]
        I.build_post(lang, slug, data, P.POSTS)
    # index: insert cards for the new posts right after <main class="bidx-grid"> (skip ones already there)
    ipath = os.path.join(ROOT, lang, "blog", "index.html")
    idx = open(ipath, encoding="utf-8").read()
    cards = []
    for slug in NEW:
        if 'href="%s.html"' % slug in idx:
            continue
        p = P.POSTS[slug][lang]
        cards.append(
          '<a class="bidx-card" href="%s.html">'
          '<div class="bidx-card-img"><img src="/images/%s" alt="%s" loading="lazy"></div>'
          '<div class="bidx-card-body"><span class="bidx-card-cat">%s</span>'
          '<div class="bidx-card-t">%s</div><div class="bidx-card-d">%s</div>'
          '<span class="bidx-card-more">%s</span></div></a>'
          % (slug, p["img"], html.escape(p["alt"]), I.CATS[p["cat"]][lang], I.strip_tags(p["h1"]),
             html.escape(p["desc"]), I.NAV_LABELS[lang]["read_more"]))
    if cards:
        assert idx.count('<main class="bidx-grid">') == 1
        idx = idx.replace('<main class="bidx-grid">', '<main class="bidx-grid">\n' + "\n".join(cards), 1)
        open(ipath, "w", encoding="utf-8").write(idx)

# TR pages: full hreflang set
for slug in NEW:
    path = os.path.join(HERE, slug + ".html")
    t = open(path, encoding="utf-8").read()
    if 'hreflang="' not in t:
        links = ['<link rel="alternate" hreflang="tr" href="%s/blog/%s.html">' % (SITE, slug)]
        links += ['<link rel="alternate" hreflang="%s" href="%s/%s/blog/%s.html">' % (l, SITE, l, slug) for l in LANGS]
        links.append('<link rel="alternate" hreflang="x-default" href="%s/blog/%s.html">' % (SITE, slug))
        t = re.sub(r'(<link rel="canonical" href="[^"]+">\n)', lambda c: c.group(1) + "\n".join(links) + "\n", t, count=1)
        open(path, "w", encoding="utf-8").write(t)

# sitemap.xml
sp = os.path.join(ROOT, "sitemap.xml")
s = open(sp, encoding="utf-8").read()
add = ""
for lang in LANGS:
    for slug in NEW:
        u = "%s/%s/blog/%s.html" % (SITE, lang, slug)
        if "<loc>%s</loc>" % u not in s:
            add += '<url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>' % (u, TODAY)
    hub = "<loc>%s/%s/blog/%s.html</loc><lastmod>" % (SITE, lang, HUB)
    s = re.sub(re.escape(hub) + r"[^<]+", hub + TODAY, s)
    s = re.sub(r"(<loc>%s/%s/blog/</loc><lastmod>)[^<]+" % (re.escape(SITE), lang), r"\g<1>" + TODAY, s)
open(sp, "w", encoding="utf-8").write(s.replace("</urlset>", add + "</urlset>"))

# llms.txt: append to each language list (after the last line of that language), refresh the hub line
lp = os.path.join(ROOT, "llms.txt")
lines = open(lp, encoding="utf-8").read().split("\n")
for lang in LANGS:
    mark = "(%s/%s/blog/" % (SITE, lang)
    for k, x in enumerate(lines):
        if "(%s/%s/blog/%s.html)" % (SITE, lang, HUB) in x:
            p = P.POSTS[HUB][lang]
            lines[k] = "- [%s](%s/%s/blog/%s.html): %s" % (I.strip_tags(p["h1"]), SITE, lang, HUB, p["desc"])
    last = max(k for k, x in enumerate(lines) if mark in x)
    new = []
    for slug in NEW:
        u = "%s/%s/blog/%s.html" % (SITE, lang, slug)
        if not any("(%s)" % u in x for x in lines):
            p = P.POSTS[slug][lang]
            new.append("- [%s](%s): %s" % (I.strip_tags(p["h1"]), u, p["desc"]))
    lines[last + 1:last + 1] = new
open(lp, "w", encoding="utf-8").write("\n".join(lines))

print("built %d posts x 3 languages + hub x 3" % len(NEW))
subprocess.run([sys.executable, "-I", os.path.join(ROOT, "scripts", "optimize_blog_images.py")], check=False)
