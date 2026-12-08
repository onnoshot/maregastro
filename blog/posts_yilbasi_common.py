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
