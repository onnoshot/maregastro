# -*- coding: utf-8 -*-
"""Helpers shared by the EN/AR/RU translations of the New Year 2027 cluster (posts_yilbasi_{en,ar,ru}.py).
Links to other blog posts use the Turkish URL (P(slug)); build_blog_i18n.localize_links() re-points
them to the same-language page at build time."""
import html

SITE = "https://maregastro.com"
WA = "https://wa.me/905323540888"
TEL = "+90 532 354 08 88"
TEL_HREF = "tel:+905323540888"
MAPS = "https://maps.google.com/?cid=7177941338358519695"
DIDIW = "https://www.sapancadidiotel.com/"
DIDIWA = "https://wa.me/905331350888"
ADRES = "Kırkpınar Soğuksu, İstasyon 3 Cad. No:55, Sapanca/Sakarya"
SRC_NG = "https://www.nghotels.com.tr/tr/otellerimiz/ng-sapanca/firsatlar-ve-paketler/yilbasi-paketi/"
SRC_YP = "https://www.yilbasiprogramlari.com/sapanca/programlar/"
SRC_HL = "https://www.haberlisin.com/sakaryada-dudak-ucuklatan-yilbasi-tarifesi-sahne-alacak-sarkicilar-belli-oldu"
SRC_MGM = "https://www.mgm.gov.tr/veridegerlendirme/il-ve-ilceler-istatistik.aspx?m=SAKARYA"
DATE = "2026-12-08"
VIDEO_ID = "Asn8FZ0nFX0"
VIDEO_TITLE = "Şef Doğan Anapa'nın Sunumuyla: Mare Gastro'da İmza Tabak Kuzu İncik ve Keşkek"  # channel's own (Turkish) title
WATCH = {"en": "Watch on YouTube", "ar": "شاهد على يوتيوب", "ru": "Смотреть на YouTube"}

def MENU(lang): return "%s/menu/%s/" % (SITE, lang)
def REZ(lang): return "%s/%s/#reservation" % (SITE, lang)
def L(url, txt): return '<a href="%s">%s</a>' % (url, txt)
def ext(url, txt): return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, txt)
def P(slug): return "%s/blog/%s.html" % (SITE, slug)
def ul(items): return "<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>"
def ol(items): return "<ol>" + "".join("<li>%s</li>" % i for i in items) + "</ol>"
def table(head, rows):
    th = "".join("<th>%s</th>" % h for h in head)
    tr = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in rows)
    return '<div class="btable"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (th, tr)
def fig(img, alt, caption):
    return ('<figure class="bbody-fig"><img src="/images/%s" alt="%s" loading="lazy">'
            '<figcaption>%s</figcaption></figure>' % (img, html.escape(alt), html.escape(caption)))
def poster(img, alt, caption):
    return ('<figure class="bbody-fig bfig-poster"><img src="/images/%s" alt="%s" loading="lazy">'
            '<figcaption>%s</figcaption></figure>' % (img, html.escape(alt), html.escape(caption)))
def video(lang, caption):
    return ('<figure class="bvideo"><div class="bvideo-frame"><iframe src="https://www.youtube-nocookie.com/embed/%s" '
            'title="%s" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'
            '<figcaption>%s · <a href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">%s</a></figcaption></figure>'
            % (VIDEO_ID, html.escape(VIDEO_TITLE), html.escape(caption), VIDEO_ID, WATCH[lang]))


# ── Didi Otel + Mare Gastro yılbaşı tanıtım filmi (self-hosted, dikey 25 sn; eklenme 2026-12-09) ──
FILM_MP4 = "/images/video/yilbasi-didi-mare-2027.mp4"
FILM_POSTER = "/images/video/yilbasi-didi-mare-2027-poster.jpg"
FILM_SLUGS = ["sapanca-yilbasi-mekanlari-2027", "sevgiliyle-yilbasi-sapanca",
              "sapanca-yilbasi-konaklama-ve-yemek", "sapanca-yilbasi-tatili-3-gunluk-plan"]
FILM_TEXT = {
 "tr": ("Didi Otel ve Mare Gastro 2027 Yılbaşı Tanıtım Filmi",
        "Didi Otel ve Mare Gastro'nun 2027 yılbaşı tanıtım filmi (25 saniye).",
        "Sapanca'da Didi Otel'de konaklama ve Mare Gastro'da yılbaşı yemeği için hazırlanan 25 saniyelik tanıtım filmi."),
 "en": ("Didi Otel and Mare Gastro New Year 2027 Promotional Film",
        "Didi Otel and Mare Gastro's New Year 2027 promotional film (25 seconds, in Turkish).",
        "A 25-second promotional film for a New Year stay at Didi Otel and New Year's Eve dinner at Mare Gastro in Sapanca."),
 "ar": ("الفيلم الترويجي لرأس السنة 2027 من Didi Otel و Mare Gastro",
        "الفيلم الترويجي لرأس السنة 2027 من Didi Otel و Mare Gastro (25 ثانية، بالتركية).",
        "فيلم ترويجي مدته 25 ثانية عن الإقامة في Didi Otel وعشاء رأس السنة في Mare Gastro في سابانجا."),
 "ru": ("Новогодний промо-ролик Didi Otel и Mare Gastro 2027",
        "Новогодний промо-ролик Didi Otel и Mare Gastro 2027 (25 секунд, на турецком).",
        "25-секундный промо-ролик о проживании в Didi Otel и новогоднем ужине в Mare Gastro в Сапандже."),
}
def film(lang):
    title, caption, _ = FILM_TEXT[lang]
    return ('<figure class="bvideo bvideo-portrait"><video controls playsinline preload="none" poster="%s" aria-label="%s">'
            '<source src="%s" type="video/mp4"></video><figcaption>%s</figcaption></figure>'
            % (FILM_POSTER, html.escape(title), FILM_MP4, html.escape(caption)))
def film_schema(lang):
    title, _, desc = FILM_TEXT[lang]
    return {"@type": "VideoObject", "name": title, "description": desc, "uploadDate": "2026-12-09T12:00:00+03:00",
            "duration": "PT25S", "thumbnailUrl": SITE + FILM_POSTER, "contentUrl": SITE + FILM_MP4, "inLanguage": "tr"}
def add_film(posts, lang):
    """posts: {slug: post} — filmi ilk bölümün sonuna ekler (idempotent)."""
    for slug in FILM_SLUGS:
        p = posts.get(slug)
        if p and not p.get("video_objects"):
            h, blocks = p["body"][0]
            p["body"][0] = (h, list(blocks) + [film(lang)])
            p["video_objects"] = [film_schema(lang)]
