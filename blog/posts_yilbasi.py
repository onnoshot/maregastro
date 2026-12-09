# -*- coding: utf-8 -*-
"""2026-12-08 Yılbaşı 2027 kümesi — 10 yeni TR yazı + mevcut sapanca-yilbasi-yemegi güncellemesi.

Araştırma (8 Aralık 2026): Sapanca'da duyurulan 2027 yılbaşı programlarının tamamı konaklamalı otel/bungalov
paketi (NG Sapanca, NG Enjoy, Elite World Grand, Tree Home, MC Sapanca, Dedeman Village...). Konaklama şartı
olmayan, "yalnızca yılbaşı yemeği" aramalarına cevap veren sayfa yok; küme bu boşluğu hedefler.

Yalnızca doğrulanmış bilgiler:
- Mare Gastro yılbaşı duyurusu (outputs/mare-yilbasi-2027/src/build.py): 31 Aralık, menü, sınırsız içecek
  (Tekirdağ Altın Serisi rakı, kırmızı/beyaz şarap), meyve tabağı + çerez, "diğer alkollü içecekler ücrete tabidir",
  sınırlı masa. Fiyat kişi başı 7.500 TL (kullanıcı 2026-12-08). Canlı müzik VAR (kullanıcı 2026-12-08); başlangıç saati ve sanatçı adı verilmedi, yazılmaz.
- Didi Otel yılbaşı kampanyası (kullanıcı teyidi 2026-12-08): 2 gece fiyatına 3 gece, kahvaltı dahil,
  31 Aralık, 1 ve 2 Ocak geceleri; 3 gece Superior 20.000 / Junior Suit 25.000 / King Suit 35.000 TL.
- Rakip programları: nghotels.com.tr (resmi), yilbasiprogramlari.com, haberlisin.com (12.11.2026) — kaynak linkli.
- İklim: MGM Sakarya resmi istatistikleri (1951–2025).
- Mare kuralları: akşam çocuk kabul edilmez (çocuklar 15:00'e kadar), Salı–Pazar 09:00–00:00, mutfak 23:00,
  kahvaltı 09:00–15:00, konum "gölün hemen yanında" (kıyısında DEĞİL), Google 4,9.
build_blog.py bu modülü BY_SLUG'dan önce POSTS'a ekler; HUB_UPDATE en sonda uygulanır.
"""
import html

SITE = "https://maregastro.com"
MENU = SITE + "/menu/"
REZ = SITE + "/tr/#reservation"
CHEF = SITE + "/tr/#chef"
FOTO = SITE + "/fotograflar.html"
WA = "https://wa.me/905323540888"
TEL = "+90 532 354 08 88"
MAPS = "https://maps.google.com/?cid=7177941338358519695"
DIDIW = "https://www.sapancadidiotel.com/"
DIDIWA = "https://wa.me/905331350888"
ADRES = "Kırkpınar Soğuksu, İstasyon 3 Cad. No:55, Sapanca/Sakarya"
SRC_NG = "https://www.nghotels.com.tr/tr/otellerimiz/ng-sapanca/firsatlar-ve-paketler/yilbasi-paketi/"
SRC_YP = "https://www.yilbasiprogramlari.com/sapanca/programlar/"
SRC_HL = "https://www.haberlisin.com/sakaryada-dudak-ucuklatan-yilbasi-tarifesi-sahne-alacak-sarkicilar-belli-oldu"
SRC_MGM = "https://www.mgm.gov.tr/veridegerlendirme/il-ve-ilceler-istatistik.aspx?m=SAKARYA"
DATE = "2026-12-08"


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
    return ('<figure class="bbody-fig"><img src="../images/%s" alt="%s" loading="lazy">'
            '<figcaption>%s</figcaption></figure>' % (img, html.escape(alt), html.escape(caption)))
def poster(img, alt, caption):
    return ('<figure class="bbody-fig bfig-poster"><img src="../images/%s" alt="%s" loading="lazy">'
            '<figcaption>%s</figcaption></figure>' % (img, html.escape(alt), html.escape(caption)))
def video(vid, title, caption):
    return ('<figure class="bvideo"><div class="bvideo-frame"><iframe src="https://www.youtube-nocookie.com/embed/%s" '
            'title="%s" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'
            '<figcaption>%s · <a href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">YouTube\'da izle</a></figcaption></figure>'
            % (vid, html.escape(title), html.escape(caption), vid))


# ── Tekrar kullanılan, doğrulanmış bloklar ─────────────────────────────────────────────
MENU_TABLE = table(["Aşama", "Tabaklar"], [
    ["Başlangıç", "Havuç Tarator · Humus · Pancar Borani · Girit Ezme (pancar, portakal) · Köz Kırmızı Biber (ceviz) · Roka Salata"],
    ["Ara Sıcak", "Patates Terin (mantar, krema, isli et) · Yaprak Ciğer · Dana Kuyruk Mantı"],
    ["Ana Yemek", "Yavaş Pişmiş Kuzu Tandır, Mare usulü keşkek ile"],
    ["Tatlı", "Kabak Tatlısı (tahin, ceviz, kaymak)"],
    ["Sınırsız içecek", "Tekirdağ Altın Serisi rakı, kırmızı şarap, beyaz şarap"],
    ["Yemekten sonra", "Meyve tabağı ve çerez servisi"],
    ["Müzik", "Canlı müzik"],
    ["Fiyat", "Kişi başı 7.500 TL"],
])
FIYAT_NOT = ("Yılbaşı menüsü <strong>kişi başı 7.500 TL</strong>; sınırsız rakı ve şarap bu ücrete dahil. Gecede <strong>canlı müzik</strong> var. Başlangıç saatini ve "
             "programın ayrıntılarını restoran rezervasyon sırasında paylaşıyor. Rezervasyon hattı: %s (%s)." % (L("tel:+905323540888", TEL), ext(WA, "WhatsApp")))
DIDI_KAMPANYA = table(["Oda", "Öne çıkan özellik", "3 gece (31 Aralık–2 Ocak), 2 kişi"], [
    ["Superior Oda", "Çift kişilik yatak, Fransız balkon", "20.000 TL"],
    ["Junior Suit", "King yatak, şömine, oturma köşesi", "25.000 TL"],
    ["King Suit", "King yatak, şömine, oda içi jakuzi", "35.000 TL"],
])
DIDI_NOT = ("Tablodaki rakamlar Didi Otel'in Aralık 2026'da duyurduğu <strong>“2 Gece Fiyatına 3 Gece”</strong> yılbaşı konaklama "
            "kampanyasına ait ve kahvaltı dahil; kampanya <strong>31 Aralık, 1 Ocak ve 2 Ocak geceleri</strong> için geçerli. Müsaitlik ve rezervasyon için %s ya da %s."
            % (ext(DIDIW, "sapancadidiotel.com"), ext(DIDIWA, "Didi Otel WhatsApp hattı (0533 135 08 88)")))
DIDI_KISA = ("Aynı bahçedeki %s yılbaşı için <strong>2 gece fiyatına 3 gece</strong> kampanyası duyurdu: 31 Aralık, 1 ve 2 Ocak geceleri, kahvaltı dahil 3 gece, "
             "2 kişi için 20.000 TL'den başlıyor; Junior Suit ve King Suit odalarda şömine var." % ext(DIDIW, "Didi Otel"))
RAKIP_TABLE = table(["Mekan", "Tür", "Duyurulan program", "Konaklama şartı", "Duyurulan fiyat"], [
    ["Mare Gastro (Didi Otel bahçesi)", "Fine dining restoran", "4 aşamalı yılbaşı menüsü, sınırsız rakı ve şarap, canlı müzik", "Yok; isteyen Didi Otel'de kalır", "Kişi başı 7.500 TL (yalnızca yemek ve içecek)"],
    ["NG Sapanca", "Otel", "Grup Karnaval ile gala (20:00–00:00), limitsiz yerli içecek; 12 yaş ve üzeri", "Var, 3 gece", "Çift kişilik odada kişi başı 50.000 TL'den başlayan"],
    ["NG Enjoy Sapanca", "Otel", "Muazzez Ersoy konseri ve gala yemeği", "Konaklamalı paket", "3 gece 100–276 bin TL (habere göre)"],
    ["Elite World Grand Sapanca", "Otel", "Derya Bedavacı konseri, limitsiz içecekli gala; salona 13 yaş altı alınmıyor", "Var, oda rezervasyonu şart", "Ortalama 200 bin TL bandı (habere göre)"],
    ["Tree Home Sapanca", "Bungalov", "Muhammet Karaaslan ve DJ, akşam yemeği, havai fişek", "Var, 3 gece", "60.000–80.000 TL (bungalov tipine göre)"],
    ["MC Sapanca Doğal Yaşam Oteli", "Otel", "Gala menüsü, canlı müzik, havai fişek, 1 Ocak brunch", "Konaklamalı paket", "Belirtilmemiş"],
    ["Dedeman Village Sapanca", "Bungalov köyü", "Hilal Sarıbaş ve Orkestrası", "Belirtilmemiş", "Belirtilmemiş"],
])
RAKIP_KAYNAK = ("Tablodaki bilgiler 8 Aralık 2026'da şu kaynaklardan derlendi: %s, %s ve %s. Program, fiyat ve kontenjan her an "
                "değişebilir; karar vermeden önce ilgili işletmeden teyit alın."
                % (ext(SRC_NG, "NG Sapanca'nın resmi yılbaşı paketi sayfası"), ext(SRC_YP, "yilbasiprogramlari.com Sapanca listesi"),
                   ext(SRC_HL, "Haberlisin'in 12 Kasım 2026 tarihli haberi")))
COCUK = ("Mare Gastro akşam servisinde çocuk misafir kabul etmiyor; çocuklar yalnızca kahvaltı saatlerinde, 15:00'e kadar ağırlanıyor. "
         "Yılbaşı gecesi bu yüzden yetişkinlere yönelik bir sofra.")

YILBASI_POSTS = [
# ───────────────────────────── 1. HUB: mekanlar karşılaştırması ─────────────────────────────
{
 "slug": "sapanca-yilbasi-mekanlari-2027",
 "cat": "yilbasi", "date": DATE, "read": "9 dk",
 "img": "mare-k-yilbasi-salon.jpg", "alt": "Yılbaşı için süslenmiş Mare Gastro salonu — Sapanca yılbaşı mekanları 2027",
 "h1": "Sapanca <em>Yılbaşı Mekanları</em> 2027: Otel, Bungalov, Restoran",
 "title": "Sapanca Yılbaşı Mekanları 2027: Otel, Bungalov, Restoran",
 "desc": "Sapanca'da 2027 yılbaşı nerede kutlanır? Otel galaları, bungalov paketleri ve konaklama şartı olmayan restoran seçeneği tek tabloda; fiyat ve koşullar.",
 "kw": "sapanca yılbaşı mekanları, sapanca yılbaşı 2027, sapanca yılbaşı programları, sapanca yılbaşı otelleri, sapanca yılbaşı restoran, sapanca'da yılbaşı nerede kutlanır",
 "lead": "<strong>Kısa cevap:</strong> Sapanca'da 2027 yılbaşı için üç tür seçenek var: sanatçılı otel galaları (çoğu 3 gece konaklama şartlı), bungalov paketleri ve konaklama şartı olmayan restoran sofraları. 8 Aralık 2026 itibarıyla duyurulan otel paketleri kişi başı 50.000 TL'den başlıyor. Yalnızca yılbaşı yemeği arayanlar için Didi Otel bahçesindeki Mare Gastro, 31 Aralık'ta 4 aşamalı menü ve sınırsız rakı-şarabı kişi başı 7.500 TL'ye sunuyor.",
 "body": [
  ("Sapanca'da 2027 Yılbaşı Programları: Karşılaştırma Tablosu",
   ["31 Aralık 2026 Perşembe gecesi için Sapanca'da duyurulan programları tür, içerik, konaklama şartı ve fiyat açısından yan yana koyduk. Amaç bir sıralama yapmak değil; hangi seçeneğin hangi beklentiye uyduğunu göstermek.",
    RAKIP_TABLE,
    RAKIP_KAYNAK]),
  ("Otel Galası, Bungalov, Restoran: Hangisi Kime Uygun?",
   [table(["Beklentiniz", "Uygun seçenek", "Neden"], [
     ["Ünlü sanatçı konseri, büyük salon, kalabalık eğlence", "Otel galası", "Sahne programı ve orkestra paketin merkezinde"],
     ["Arkadaş grubuyla kendi alanınızda, şömine ve mangal", "Bungalov paketi", "Müstakil alan; program işletmeye göre değişir"],
     ["İyi bir sofra, sınırlı masa, sakin ama keyifli bir gece", "Restoran (Mare Gastro)", "Konaklama şartı yok; şef menüsü ve sınırsız içecek"],
     ["Sofra ve konaklama aynı yerde, daha küçük bütçe", "Mare Gastro + Didi Otel", "Restoran otelin bahçesinde; yürüyerek odaya dönülür"],
    ]),
    "Otel galalarında fiyatın büyük bölümünü 3 gecelik konaklama ve sahne programı oluşturuyor. Yalnızca 31 Aralık akşamı için Sapanca'ya gelecekseniz, ya da konaklamayı kendiniz seçmek istiyorsanız restoran seçeneği daha esnek."]),
  ("Mare Gastro'da Yılbaşı: Konaklama Şartı Olmayan Seçenek",
   ["Mare Gastro, Sapanca Gölü'nün hemen yanında, Didi Otel'in bahçesinde bir fine dining restoran; %s var. Yılbaşı duyurusunun başlığı “Sınırlı Masa, Sınırsız Yılbaşı Eğlencesi”. Menü Yönetici Şef Doğan Anapa'nın mutfağından çıkıyor:" % ext(MAPS, "Google Haritalar'da 4,9 puanı"),
    MENU_TABLE,
    "Duyuruya göre listede olmayan diğer alkollü içecekler ücrete tabi. " + FIYAT_NOT,
    fig("mare-k-yilbasi-kutlama-sofrasi.jpg", "Mare Gastro yılbaşı sofrası: kuzu tandır, mezeler ve kadeh tokuşturan iki kişi", "Mare Gastro'nun 2027 yılbaşı sofrası (duyuru görseli)"),
    "Menünün tabak tabak anlatımı %s." % L(P("mare-gastro-yilbasi-menusu-2027"), "Mare Gastro yılbaşı menüsü yazımızda")]),
  ("Yemek Mare'de, Konaklama Didi Otel'de",
   ["Sapanca'daki otel paketlerinin çoğu 3 gece ve kişi başı fiyatlandırılıyor. Didi Otel'in kampanyası ise oda başına ve 2 kişilik:",
    DIDI_KAMPANYA,
    DIDI_NOT,
    fig("didi-otel-junior-suit-somine.jpg", "Didi Otel Junior Suit: king yatak, şömine ve oturma köşesi", "Didi Otel Junior Suit; şömineli odalardan biri"),
    "Konaklama ile yılbaşı yemeği ayrı ayrı rezerve ediliyor: oda için Didi Otel, sofra için Mare Gastro. Ayrıntılar %s." % L(P("sapanca-yilbasi-konaklama-ve-yemek"), "Sapanca yılbaşı konaklaması rehberimizde")]),
  ("Yılbaşı Mekanı Seçerken Sorulacak 7 Soru",
   [ol([
     "<strong>Konaklama şart mı?</strong> Çoğu otel galasına yalnızca konaklayan misafirler katılabiliyor.",
     "<strong>Fiyat kişi başı mı, oda başı mı?</strong> İkisi arasında iki kat fark olur.",
     "<strong>İçecek “limitsiz” derken ne kastediliyor?</strong> Hangi içecekler, hangi saatler arasında?",
     "<strong>Çocuk kabul ediliyor mu?</strong> Bazı gala salonlarında 12 ya da 13 yaş sınırı var; Mare Gastro akşam servisinde çocuk kabul etmiyor.",
     "<strong>Masa nerede?</strong> Sahneye, çıkışa ve ısıtmaya göre konumu sorun.",
     "<strong>Dönüş nasıl olacak?</strong> Alkol alınacaksa konaklama ya da şoförlü dönüş planlayın.",
     "<strong>İptal koşulu ne?</strong> Ön ödeme ve iade şartlarını yazılı isteyin.",
    ]),
    "İçecek paketlerinin nasıl okunacağını %s ayrıntılı anlattık." % L(P("yilbasi-fix-menu-sinirsiz-icecek-rehberi"), "fix menü ve sınırsız içecek rehberimizde")]),
 ],
 "faq": [
  ("Sapanca'da 2027 yılbaşı nerede kutlanır?", "Üç tür seçenek var: NG Sapanca, NG Enjoy ve Elite World Grand gibi otellerin sanatçılı galaları, Tree Home gibi bungalov paketleri ve konaklama şartı olmayan restoranlar. Didi Otel bahçesindeki Mare Gastro 31 Aralık'ta 4 aşamalı menü ve sınırsız rakı-şarap sunuyor."),
  ("Sapanca'da konaklama yapmadan yılbaşı yemeğine gidilebilir mi?", "Evet. Mare Gastro bir restoran olduğu için yılbaşı sofrası konaklama şartına bağlı değil; isteyenler aynı bahçedeki Didi Otel'de ayrıca oda ayırtabiliyor."),
  ("Sapanca yılbaşı otel paketleri ne kadar?", "8 Aralık 2026'da yayımlanan bilgilere göre NG Sapanca'da 3 gecelik paket çift kişilik odada kişi başı 50.000 TL'den başlıyor; Tree Home bungalovları 3 gece 60.000–80.000 TL; habere göre NG Enjoy'da 3 gece 100–276 bin TL arasında."),
  ("Mare Gastro yılbaşı menüsünde neler var?", "Altı başlangıç (Havuç Tarator, Humus, Pancar Borani, Girit Ezme, Köz Kırmızı Biber, Roka Salata), üç ara sıcak (Patates Terin, Yaprak Ciğer, Dana Kuyruk Mantı), Yavaş Pişmiş Kuzu Tandır ve Kabak Tatlısı; sınırsız Tekirdağ Altın Serisi rakı, kırmızı ve beyaz şarap."),
  ("Didi Otel'in yılbaşı kampanyası nedir?", "Didi Otel Aralık 2026'da 2 gece fiyatına 3 gece kampanyası duyurdu: kahvaltı dahil 3 gece, 2 kişi için Superior Oda 20.000 TL, Junior Suit 25.000 TL, King Suit 35.000 TL. Kampanya 31 Aralık, 1 ve 2 Ocak geceleri için geçerli."),
  ("Yılbaşı için ne zaman rezervasyon yapılmalı?", "Mare Gastro'da masa sayısı sınırlı; Sapanca'da oteller de yılbaşında erken doluyor. Karar verdiğiniz gün rezervasyon yapmanız önerilir."),
 ],
 "rel": ["mare-gastro-yilbasi-menusu-2027", "sapanca-konaklamasiz-yilbasi-yemegi", "sapanca-yilbasi-konaklama-ve-yemek"],
},
# ───────────────────────────── 2. Menü yazısı (yılbaşı görselleri) ─────────────────────────────
{
 "slug": "mare-gastro-yilbasi-menusu-2027",
 "cat": "yilbasi", "date": DATE, "read": "8 dk",
 "img": "mare-k-yilbasi-kutlama-sofrasi.jpg", "alt": "Mare Gastro yılbaşı menüsü: kuzu tandır, mezeler ve kadeh tokuşturan iki kişi",
 "h1": "Mare Gastro <em>Yılbaşı Menüsü</em> 2027: Tabak Tabak 31 Aralık",
 "title": "Mare Gastro Yılbaşı Menüsü 2027 | Sapanca 31 Aralık",
 "desc": "Mare Gastro 2027 yılbaşı menüsü kişi başı 7.500 TL: 6 başlangıç, 3 ara sıcak, kuzu tandır, kabak tatlısı; sınırsız rakı ve şarap. Sapanca, 31 Aralık.",
 "kw": "mare gastro yılbaşı menüsü, sapanca yılbaşı menüsü, yılbaşı menüsü 2027, sapanca yılbaşı yemeği, yılbaşı fix menü sapanca, 31 aralık sapanca restoran",
 "lead": "<strong>Kısa cevap:</strong> Mare Gastro'nun 31 Aralık 2026 yılbaşı menüsü dört aşamadan oluşuyor: altı başlangıç, üç ara sıcak, ana yemekte Mare usulü keşkekle yavaş pişmiş kuzu tandır ve tatlıda kabak tatlısı. Tekirdağ Altın Serisi rakı ile kırmızı ve beyaz şarap sınırsız; yemekten sonra meyve tabağı ve çerez geliyor. Fiyat kişi başı 7.500 TL; masa sayısı sınırlı.",
 "body": [
  ("Mare Gastro 2027 Yılbaşı Menüsünde Neler Var?",
   ["Yılbaşı gecesinin menüsü, Mare Gastro'nun yıl boyu sevilen tabaklarından kuruldu: paylaşılan mezeler, sıcak ara tabaklar ve uzun pişen bir et. Tamamı tek tabloda:",
    MENU_TABLE,
    poster("yilbasi-2027-yazili-menu.jpg", "Mare Gastro 31 Aralık yılbaşı menüsü: başlangıç, ara sıcak, ana yemek, tatlı ve sınırsız içecek listesi", "Mare Gastro'nun 31 Aralık yılbaşı menüsü duyurusu")]),
  ("Başlangıçlar: Sofranın Ortasına Altı Meze",
   ["Gece, masanın ortasına gelen altı başlangıçla açılıyor. Havuç tarator ve pancar borani yoğurtlu, ferah mezeler; humus nohut ve tahinin klasiği. Girit Ezme, Mare Gastro'da pancar ve portakalla hazırlanıyor. Köz kırmızı biber cevizle, roka salata ise sofranın yeşil tarafı olarak geliyor.",
    poster("yilbasi-2027-baslangic.jpg", "Mare Gastro yılbaşı menüsü başlangıçları: havuç tarator, humus, pancar borani, Girit ezme ve roka salata", "Birinci aşama: başlangıçlar"),
    "Mezelerin hikâyesini merak edenler için %s var." % L(P("sapanca-meze-cesitleri"), "Sapanca meze çeşitleri rehberimiz")]),
  ("Ara Sıcaklar: Patates Terin, Yaprak Ciğer, Dana Kuyruk Mantı",
   ["İkinci aşamada üç sıcak tabak var. <strong>Patates Terin</strong> mantar, krema ve isli etle servis ediliyor. <strong>Yaprak Ciğer</strong> ince dilimlenmiş, hızlı pişen bir klasik. <strong>Dana Kuyruk Mantı</strong> ise uzun pişen kuyruk etini hamurla buluşturuyor; yılbaşı menüsüne özel tabaklardan biri.",
    poster("yilbasi-2027-ara-sicak.jpg", "Mare Gastro yılbaşı menüsü ara sıcakları: patates terin ve yaprak ciğer", "İkinci aşama: ara sıcaklar")]),
  ("Ana Yemek: Yavaş Pişmiş Kuzu Tandır ve Mare Usulü Keşkek",
   ["Gecenin ana tabağı, kemiksiz servis edilen yavaş pişmiş kuzu tandır. Yanında Mare usulü keşkek var: dövme buğdayın etle uzun süre pişirilmesiyle yapılan, Anadolu'nun tören yemeği.",
    poster("yilbasi-2027-ana-yemek.jpg", "Mare Gastro yılbaşı ana yemeği: keşkek üzerinde yavaş pişmiş kuzu tandır", "Üçüncü aşama: kuzu tandır ve keşkek"),
    "Şef Doğan Anapa'nın keşkeği nasıl kurduğunu, restoranın imza tabağı kuzu incik üzerinden anlattığı videoda görebilirsiniz:",
    video("Asn8FZ0nFX0", "Şef Doğan Anapa'nın Sunumuyla: Mare Gastro'da İmza Tabak Kuzu İncik ve Keşkek", "Şef Doğan Anapa keşkeği ve uzun pişen kuzuyu anlatıyor (yılbaşında et kemiksiz kuzu tandır olarak servis ediliyor)")]),
  ("Tatlı ve Yemek Sonrası",
   ["Kapanışta tahin, ceviz ve kaymakla servis edilen kabak tatlısı var; kışın en bilinen Türk tatlılarından. Yemek servisinden sonra masaya meyve tabağı ve çerez geliyor; yani sofra saat 00:00'a kadar boş kalmıyor.",
    poster("yilbasi-2027-tatli.jpg", "Mare Gastro yılbaşı tatlısı: tahin, ceviz ve kaymaklı kabak tatlısı", "Dördüncü aşama: kabak tatlısı")]),
  ("Sınırsız İçecek Neleri Kapsıyor?",
   [table(["Dahil (sınırsız)", "Ücrete tabi"], [
     ["Tekirdağ Altın Serisi rakı", "Listede olmayan diğer alkollü içecekler"],
     ["Kırmızı şarap", "Örneğin kokteyl, viski, köpüklü şarap"],
     ["Beyaz şarap", ""],
    ]),
    "Duyurudaki ifade net: “Diğer alkollü içecekler ücrete tabidir.” Restoranın geniş içki listesinin tamamını %s görebilirsiniz." % L(P("sapanca-alkollu-restoran"), "alkollü restoran yazımızda"),
    poster("yilbasi-2027-kutlama-sofrasi.jpg", "Mare Gastro 31 Aralık yılbaşı gecesi afişi: Sınırlı Masa, Sınırsız Yılbaşı Eğlencesi", "“Sınırlı Masa, Sınırsız Yılbaşı Eğlencesi”")]),
  ("Fiyat, Saat ve Rezervasyon",
   [FIYAT_NOT,
    ul([
     "Tarih: 31 Aralık 2026 Perşembe",
     "Yer: Didi Otel bahçesi, %s" % ADRES,
     "Masa sayısı sınırlı; erken rezervasyon gerekiyor",
     "Ücretsiz otopark ve vale hizmeti var",
     COCUK,
    ])]),
  ("Gece Bitince: Didi Otel'de Konaklama",
   ["Sınırsız rakı ve şarap olan bir gecenin sonunda direksiyona geçmemek gerekiyor. " + DIDI_KISA,
    fig("didi-otel-king-suit.jpg", "Didi Otel King Suit odası", "Didi Otel King Suit; şömine ve oda içi jakuzi"),
    "Oda seçenekleri ve kampanya tablosu %s." % L(P("sapanca-yilbasi-konaklama-ve-yemek"), "yılbaşı konaklaması yazımızda")]),
 ],
 "videos": ["Asn8FZ0nFX0"],
 "faq": [
  ("Mare Gastro yılbaşı menüsünde neler var?", "Başlangıçta Havuç Tarator, Humus, Pancar Borani, Girit Ezme, Köz Kırmızı Biber ve Roka Salata; ara sıcakta Patates Terin, Yaprak Ciğer ve Dana Kuyruk Mantı; ana yemekte Mare usulü keşkekle Yavaş Pişmiş Kuzu Tandır; tatlıda Kabak Tatlısı var."),
  ("Mare Gastro yılbaşında içecekler dahil mi?", "Tekirdağ Altın Serisi rakı, kırmızı şarap ve beyaz şarap sınırsız. Duyuruya göre diğer alkollü içecekler ücrete tabi."),
  ("Mare Gastro yılbaşı menüsü kaç lira?", "Mare Gastro 2027 yılbaşı menüsü kişi başı 7.500 TL. Ücrete 4 aşamalı menü, sınırsız Tekirdağ Altın Serisi rakı, kırmızı ve beyaz şarap ile yemek sonrası meyve tabağı ve çerez dahil. Rezervasyon: +90 532 354 08 88."),
  ("Yılbaşı yemeği için konaklama şart mı?", "Hayır. Mare Gastro bir restoran; yılbaşı sofrası konaklama şartına bağlı değil. Konaklamak isteyenler aynı bahçedeki Didi Otel'den ayrıca oda ayırtabiliyor."),
  ("Yılbaşı gecesi çocuk kabul ediliyor mu?", "Mare Gastro akşam servisinde çocuk misafir kabul etmiyor; çocuklar yalnızca kahvaltı saatlerinde, 15:00'e kadar ağırlanıyor."),
  ("Mare Gastro yılbaşı rezervasyonu nasıl yapılır?", "+90 532 354 08 88 numaralı telefondan, WhatsApp'tan ya da maregastro.com'daki rezervasyon formundan. Masa sayısı sınırlı olduğu için erken yazmanız önerilir."),
 ],
 "rel": ["sapanca-yilbasi-mekanlari-2027", "yilbasi-fix-menu-sinirsiz-icecek-rehberi", "sapanca-konaklamasiz-yilbasi-yemegi"],
},
# ───────────────────────────── 3. Konaklamasız yılbaşı yemeği ─────────────────────────────
{
 "slug": "sapanca-konaklamasiz-yilbasi-yemegi",
 "cat": "yilbasi", "date": DATE, "read": "7 dk",
 "img": "mare-k-ic-salon-gece-cam-cephe.jpg", "alt": "Mare Gastro cam cepheli salonu gece — Sapanca'da konaklamasız yılbaşı yemeği",
 "h1": "Sapanca'da <em>Konaklamasız</em> Yılbaşı Yemeği: Sadece 31 Aralık Akşamı",
 "title": "Sapanca'da Konaklamasız Yılbaşı Yemeği (Sadece Akşam)",
 "desc": "Sapanca'da otel paketi almadan yılbaşı yemeği nerede yenir? Konaklama şartı olmayan restoran seçeneği, menü, sınırsız içecek ve dönüş planı.",
 "kw": "sapanca konaklamasız yılbaşı, sapanca yılbaşı yemeği, sapanca yılbaşı restoran, sadece yılbaşı yemeği sapanca, sakarya yılbaşı yemeği, günübirlik yılbaşı sapanca",
 "lead": "<strong>Kısa cevap:</strong> Sapanca'da duyurulan 2027 yılbaşı programlarının çoğu 3 gecelik konaklama paketine bağlı. Otel paketi almadan yalnızca 31 Aralık akşamı yemeğe gelmek isteyenler için Didi Otel bahçesindeki Mare Gastro, konaklama şartı olmayan bir yılbaşı sofrası kuruyor: 4 aşamalı menü, sınırsız rakı ve şarap, kişi başı 7.500 TL, sınırlı sayıda masa.",
 "body": [
  ("Sapanca'da Otel Paketi Almadan Yılbaşı Yemeği Yenir mi?",
   ["Evet, ama seçenek az. 8 Aralık 2026'da taradığımız yılbaşı listelerinde Sapanca'daki programların neredeyse tamamı “konaklamalı paket” olarak geçiyor; gala yemeğine katılmak için oda ya da bungalov rezervasyonu gerekiyor.",
    table(["Seçenek", "Ne satın alıyorsunuz?", "En kısa süre"], [
     ["Otel galası", "Konaklama + gala yemeği + sahne programı", "Çoğunlukla 3 gece"],
     ["Bungalov paketi", "Bungalov + akşam yemeği + program", "Çoğunlukla 3 gece"],
     ["Restoran (Mare Gastro)", "Yılbaşı menüsü + sınırsız rakı ve şarap", "Tek akşam"],
    ]),
    "Adapazarı, İzmit, Düzce ya da İstanbul'un Anadolu yakasından tek geceliğine gelenler için fark büyük: yalnızca sofranın ücretini ödersiniz. Tüm programların karşılaştırması %s." % L(P("sapanca-yilbasi-mekanlari-2027"), "Sapanca yılbaşı mekanları 2027 yazımızda")]),
  ("Mare Gastro'da 31 Aralık Akşamı Nasıl Geçiyor?",
   ["Mare Gastro, Sapanca Gölü'nün hemen yanında; açık bahçesi ve cam cepheli kapalı salonu olan bir fine dining restoran. Yılbaşı gecesinin kurgusu basit: masanıza oturursunuz, menü aşama aşama gelir, kadehiniz boş kalmaz.",
    MENU_TABLE,
    FIYAT_NOT,
    fig("mare-k-yilbasi-tabaklar.jpg", "Mare Gastro yılbaşı sofrasında kuzu tandır, mezeler, şarap ve mum ışığı", "Yılbaşı sofrasından tabaklar (duyuru görseli)")]),
  ("Konaklamasız Geliyorsanız Dönüşü Nasıl Planlarsınız?",
   ["Sınırsız içecek olan bir gecede en önemli plan dönüş. Üç gerçekçi yol var:",
    ol([
     "<strong>İçmeyen bir sürücü belirleyin.</strong> Grubun biri alkol almaz; restoranda ücretsiz otopark ve vale var.",
     "<strong>Şoförlü araç ya da transfer ayarlayın.</strong> Yılbaşı gecesi taksi ve transfer bulmak zorlaşır; dönüş saatini önceden rezerve edin.",
     "<strong>Fikir değiştirip kalın.</strong> " + DIDI_KISA,
    ]),
    table(["Nereden", "Sapanca'ya yaklaşık süre"], [
     ["Adapazarı merkez", "20–25 dakika"],
     ["İzmit", "30–40 dakika"],
     ["İstanbul (Anadolu yakası)", "Yaklaşık 1,5 saat"],
    ]),
    "Süreler normal trafik içindir; 31 Aralık öğleden sonra İstanbul çıkışı yoğun olur. Yol tarifi %s." % L(P("sapancaya-nasil-gidilir"), "Sapanca'ya nasıl gidilir yazımızda")]),
  ("Konaklamasız Yılbaşı Yemeği Kimler İçin Doğru Seçim?",
   [ul([
     "Sakarya, Kocaeli ve çevresinde yaşayıp geceyi evinde bitirmek isteyenler",
     "Sapanca'da kendi evinde, kiraladığı villada ya da başka bir otelde kalanlar",
     "Sanatçılı büyük gala yerine iyi bir sofra ve sohbet arayan çiftler ve arkadaş grupları",
     "Bütçesini konaklamaya değil sofraya ayırmak isteyenler",
    ]),
    COCUK]),
  ("Rezervasyon Yaparken Sorulacaklar",
   [ul([
     "Ön ödeme ve iptal koşulu",
     "Başlangıç saati ve gecenin programı",
     "Masanın yeri (salon içi, cam kenarı)",
     "Menüdeki tabaklarla ilgili alerji ya da diyet durumunuz",
     "Sınırsız içecek dışındaki içeceklerin fiyatı",
    ]),
    "Rezervasyon için %s yazabilir ya da %s kullanabilirsiniz." % (ext(WA, "WhatsApp'tan"), L(REZ, "rezervasyon formunu"))]),
 ],
 "faq": [
  ("Sapanca'da konaklama yapmadan yılbaşı yemeğine gidilir mi?", "Evet. Didi Otel bahçesindeki Mare Gastro'nun 31 Aralık yılbaşı sofrası konaklama şartına bağlı değil; yalnızca akşam yemeği için rezervasyon yapılabiliyor."),
  ("Sapanca otellerindeki yılbaşı galalarına dışarıdan katılmak mümkün mü?", "Duyurulan programların çoğu konaklamalı paket olarak satılıyor ve gala için oda rezervasyonu isteniyor. Dışarıdan katılım olup olmadığını ilgili otelden teyit etmek gerekir."),
  ("Mare Gastro yılbaşı sofrasında neler dahil?", "Kişi başı 7.500 TL'lik ücrete 4 aşamalı menü (6 başlangıç, 3 ara sıcak, yavaş pişmiş kuzu tandır, kabak tatlısı), sınırsız Tekirdağ Altın Serisi rakı ile kırmızı ve beyaz şarap, yemek sonrası meyve tabağı ve çerez dahil."),
  ("Yılbaşı yemeğinden sonra Sapanca'da nerede kalınır?", "Mare Gastro, Didi Otel'in bahçesinde. Otel yılbaşı için 2 gece fiyatına 3 gece kampanyası duyurdu; kahvaltı dahil 3 gece 2 kişi için 20.000 TL'den başlıyor."),
  ("Mare Gastro'da otopark var mı?", "Evet, ücretsiz otopark ve vale hizmeti var."),
 ],
 "rel": ["sapanca-yilbasi-mekanlari-2027", "mare-gastro-yilbasi-menusu-2027", "sapanca-yilbasi-yemegi"],
},
# ───────────────────────────── 4. İstanbul'a yakın yılbaşı ─────────────────────────────
{
 "slug": "istanbula-yakin-yilbasi-nerede-kutlanir",
 "cat": "yilbasi", "date": DATE, "read": "8 dk",
 "img": "mare-k-drone-gece-bahce-2.jpg", "alt": "Didi Otel ve Mare Gastro bahçesi gece havadan — İstanbul'a yakın yılbaşı rotası Sapanca",
 "h1": "<em>İstanbul'a Yakın</em> Yılbaşı: 2027'ye Nerede Girilir? 6 Rota",
 "title": "İstanbul'a Yakın Yılbaşı Nerede Kutlanır? 6 Rota (2027)",
 "desc": "İstanbul'a yakın yılbaşı tatili için 6 rota: Sapanca, Kartepe, Abant, Ağva, Yalova, Uludağ. Mesafe, atmosfer ve kime uygun olduğu tek tabloda.",
 "kw": "istanbul'a yakın yılbaşı, istanbul'a yakın yılbaşı tatili, yılbaşında nereye gidilir, yılbaşı kaçamağı istanbul'a yakın, yılbaşı nerede kutlanır, sapanca yılbaşı",
 "lead": "<strong>Kısa cevap:</strong> İstanbul'dan arabayla 1,5–3,5 saat içinde yılbaşı için altı güçlü rota var: Sapanca, Kartepe, Abant, Ağva, Yalova Termal ve Uludağ. En yakın ve yolu en kolay olanlar Sapanca ve Ağva. 1 Ocak 2027 Cuma'ya denk geldiği için yılbaşı bu yıl üç günlük bir hafta sonuyla birleşiyor.",
 "body": [
  ("İstanbul'a Yakın 6 Yılbaşı Rotası: Karşılaştırma",
   [table(["Rota", "İstanbul'dan yaklaşık", "Atmosfer", "Kime uygun"], [
     ["Sapanca (Sakarya)", "130 km · 1,5 saat", "Göl, orman, şömineli oteller, iyi restoranlar", "Çiftler, sakin kutlama ve iyi sofra arayanlar"],
     ["Kartepe (Kocaeli)", "125 km · 2 saat", "Kayak merkezi, kar ihtimali yüksek", "Kayak ve kar isteyenler"],
     ["Abant (Bolu)", "270 km · 3 saat", "Göl çevresi, orman, sessizlik", "Doğa yürüyüşü ve uzun tatil"],
     ["Ağva (Şile)", "100 km · 1,5–2 saat", "Dere kenarı butik oteller", "Kısa kaçamak"],
     ["Yalova Termal", "100 km · 1,5 saat", "Kaplıca ve termal oteller", "Dinlenme odaklı tatil"],
     ["Uludağ (Bursa)", "200 km · 3 saat", "Kayak, kalabalık ve hareketli otel eğlenceleri", "Kış sporu ve parti"],
    ]),
    "Mesafe ve süreler İstanbul'un Anadolu yakasından, normal trafikte yaklaşık değerlerdir. 31 Aralık öğleden sonra çıkışlarda süre belirgin biçimde uzar; mümkünse sabah yola çıkın."]),
  ("Neden Sapanca? Yakınlık, Göl ve Sofra",
   ["Sapanca'nın üstünlüğü dengesinde: otoyoldan çıktıktan birkaç dakika sonra göldesiniz, dağ yolu ve zincir derdi yok, Kartepe Kayak Merkezi yaklaşık 25 km ötede. Karı görmek isteyen gündüz Kartepe'ye çıkıp akşam Sapanca'da sofraya oturabiliyor.",
    "Yılbaşı gecesi için seçenekler de çeşitli: büyük otellerde sanatçılı galalar, bungalov paketleri ve Mare Gastro gibi konaklama şartı olmayan restoranlar. Tamamını %s karşılaştırdık." % L(P("sapanca-yilbasi-mekanlari-2027"), "Sapanca yılbaşı mekanları 2027 yazımızda"),
    fig("mare-k-yilbasi-salon.jpg", "Yılbaşı için süslenmiş Mare Gastro salonu", "Mare Gastro salonu, yılbaşı hazırlığı (duyuru görseli)")]),
  ("Sapanca'da Yılbaşı Gecesi: Mare Gastro ve Didi Otel",
   ["Mare Gastro, Sapanca Gölü'nün hemen yanında, Didi Otel'in bahçesinde. 31 Aralık'ta 4 aşamalı bir yılbaşı menüsü sunuyor; Tekirdağ Altın Serisi rakı, kırmızı ve beyaz şarap sınırsız.",
    MENU_TABLE,
    FIYAT_NOT,
    "Konaklama tarafında " + DIDI_KISA + " Yani sofradan odaya yürüyerek dönüyorsunuz.",
    DIDI_KAMPANYA,
    DIDI_NOT]),
  ("Kartepe, Abant, Ağva: Ne Zaman Daha Doğru Seçim?",
   [ul([
     "<strong>Kartepe:</strong> Önceliğiniz kayak ya da garantiye yakın kar ise. Zirve yolunda kış lastiği ve zincir gerekebilir; otel sayısı sınırlı olduğu için erken dolar.",
     "<strong>Abant:</strong> Üç gece ve daha uzun kalacaksanız. Yol daha uzun; Bolu Dağı geçişinde kış koşullarını kontrol edin.",
     "<strong>Ağva:</strong> Tek gecelik, sade bir kaçamak için. Restoran ve etkinlik seçeneği Sapanca'ya göre daha az.",
     "<strong>Yalova Termal:</strong> Gece hayatı değil, sıcak su ve dinlenme istiyorsanız.",
    ])]),
  ("Yola Çıkmadan: 5 Maddelik Kontrol Listesi",
   [ol([
     "Konaklama ve yılbaşı yemeği rezervasyonunu ayrı ayrı teyit edin; ön ödeme dekontunu saklayın.",
     "31 Aralık'ta öğleden önce yola çıkın.",
     "Kış lastiği takılı olsun; Kartepe ve Abant için zincir bulundurun.",
     "Alkol alınacaksa dönüşü ya da konaklamayı baştan çözün.",
     "1 Ocak sabahı için planı hafif tutun: geç kahvaltı ve göl yürüyüşü yeterli.",
    ]),
    "Üç günlük örnek program %s." % L(P("sapanca-yilbasi-tatili-3-gunluk-plan"), "Sapanca yılbaşı tatili planımızda")]),
 ],
 "faq": [
  ("İstanbul'a en yakın yılbaşı tatil yerleri hangileri?", "Arabayla 1,5–2 saat içinde Sapanca, Kartepe, Ağva ve Yalova Termal; 3 saat civarında Abant ve Uludağ. Yolu en kolay olanlar Sapanca ve Ağva."),
  ("Sapanca İstanbul'a kaç saat?", "Yaklaşık 130 km; normal trafikte İstanbul'un Anadolu yakasından 1,5 saat civarında. 31 Aralık öğleden sonra bu süre uzar."),
  ("Yılbaşında kar görmek için nereye gidilir?", "İstanbul'a yakın rotalar içinde kar ihtimali en yüksek yerler Kartepe ve Uludağ. Sapanca'da konaklayıp gündüz yaklaşık 25 km uzaklıktaki Kartepe'ye çıkmak mümkün."),
  ("2027 yılbaşı tatili kaç gün?", "1 Ocak 2027 Cuma günü resmi tatil; Cumartesi ve Pazar ile birlikte üç gün. 31 Aralık Perşembe akşamı yola çıkanlar için dört geceye kadar uzuyor."),
  ("Sapanca'da yılbaşı yemeği nerede yenir?", "Otel galalarının yanında, konaklama şartı olmayan bir seçenek olarak Didi Otel bahçesindeki Mare Gastro 31 Aralık'ta 4 aşamalı menü ve sınırsız rakı-şarap sunuyor."),
 ],
 "rel": ["sapanca-yilbasi-mekanlari-2027", "sapanca-yilbasi-tatili-3-gunluk-plan", "sapanca-yilbasinda-kar-yagar-mi"],
},
# ───────────────────────────── 5. Sevgiliyle yılbaşı ─────────────────────────────
{
 "slug": "sevgiliyle-yilbasi-sapanca",
 "cat": "yilbasi", "date": DATE, "read": "7 dk",
 "img": "mare-k-yilbasi-tabaklar.jpg", "alt": "Mum ışığında iki kişilik yılbaşı sofrası, şarap ve mezeler — sevgiliyle yılbaşı Sapanca",
 "h1": "<em>Sevgiliyle Yılbaşı</em>: Sapanca'da Romantik Bir 31 Aralık Planı",
 "title": "Sevgiliyle Yılbaşı: Sapanca'da Romantik 31 Aralık Planı",
 "desc": "Sevgiliyle yılbaşı nerede geçirilir? Sapanca'da iki kişilik plan: şömineli oda, gölün hemen yanında yılbaşı sofrası, sınırsız şarap ve 1 Ocak kahvaltısı.",
 "kw": "sevgiliyle yılbaşı, sevgiliyle yılbaşı nerede geçirilir, romantik yılbaşı, çiftler için yılbaşı, sapanca romantik yılbaşı, yılbaşı kaçamağı sevgiliyle",
 "lead": "<strong>Kısa cevap:</strong> Sevgiliyle yılbaşı için kalabalık bir gala yerine iki kişilik bir sofra ve yürüme mesafesinde bir oda en rahat plan. Sapanca'da bu ikisi aynı bahçede: Didi Otel'de şömineli bir suit, Mare Gastro'da kişi başı 7.500 TL'ye 4 aşamalı yılbaşı menüsü ve sınırsız şarap. İstanbul'dan yaklaşık 1,5 saat.",
 "body": [
  ("Sevgiliyle Yılbaşı Nerede Geçirilir? Üç Model",
   [table(["Model", "Artısı", "Eksisi"], [
     ["Büyük otel galası", "Sanatçı, sahne, kalabalık enerji", "Kalabalık salon, yüksek ses; baş başa konuşmak zor"],
     ["Bungalov ya da villa", "Baş başa, kendi alanınız", "Yemek ve servis size kalır"],
     ["Restoran sofrası + otel odası", "Servis hazır, sofra iki kişilik, oda yakın", "Canlı müzik var; büyük sahne şovu yok"],
    ]),
    "Yılın son gecesini birbirinizi duyarak geçirmek istiyorsanız üçüncü model öne çıkıyor. Bunun Sapanca'daki karşılığı, Didi Otel ile bahçesindeki Mare Gastro."]),
  ("Saat Saat İki Kişilik 31 Aralık Planı",
   [table(["Zaman", "Plan"], [
     ["Öğleden önce", "İstanbul'dan çıkış; trafik sıkışmadan Sapanca'ya varış"],
     ["Öğleden sonra", "Didi Otel'e giriş, şömine başında dinlenme"],
     ["Gün batımı (17:45 civarı)", "Göl kenarında kısa yürüyüş; fotoğraf için en iyi ışık"],
     ["Akşam", "Mare Gastro'da yılbaşı sofrası: mezeler, ara sıcaklar, kuzu tandır"],
     ["Gece yarısı", "Kadeh kaldırma; ardından meyve tabağı ve çerez"],
     ["Gece", "Bahçeden yürüyerek odaya dönüş"],
     ["1 Ocak", "Geç kahvaltı, Maşukiye ya da Kartepe gezisi"],
    ]),
    "Yılbaşı gecesinin başlangıç saatini restoran rezervasyonda bildiriyor; tabloyu ona göre uyarlayın.",
    fig("mare-k-yilbasi-kutlama-sofrasi.jpg", "Yılbaşı sofrasında kadeh tokuşturan çift", "Mare Gastro yılbaşı sofrası (duyuru görseli)")]),
  ("Sofra: İki Kişi İçin Yılbaşı Menüsü",
   ["Mare Gastro'nun yılbaşı menüsü paylaşmaya göre kurulmuş: altı meze masanın ortasına geliyor, ardından üç ara sıcak, ana yemekte keşkekli kuzu tandır ve kabak tatlısı. Kırmızı ve beyaz şarap ile Tekirdağ Altın Serisi rakı sınırsız.",
    MENU_TABLE,
    FIYAT_NOT,
    "Tabakların ayrıntısı %s." % L(P("mare-gastro-yilbasi-menusu-2027"), "yılbaşı menüsü yazımızda")]),
  ("Oda: Şömineli Suit mi, Superior mı?",
   ["Didi Otel'in yılbaşı kampanyasında üç oda tipi var. Romantik bir gece için fark yaratanlar şömineli Junior Suit ve şömineye ek olarak oda içi jakuzisi olan King Suit.",
    DIDI_KAMPANYA,
    DIDI_NOT,
    fig("didi-otel-junior-suit-somine.jpg", "Didi Otel Junior Suit odasında şömine ve oturma köşesi", "Didi Otel Junior Suit")]),
  ("Geceyi Özel Kılacak Küçük Dokunuşlar",
   [ul([
     "<strong>Masa tercihinizi önceden iletin.</strong> Sakin bir köşe ya da cam kenarı isteğinizi rezervasyon yaparken WhatsApp'tan yazın.",
     "<strong>Sürpriz planlıyorsanız restoranla konuşun.</strong> Çiçek, pasta ya da evlilik teklifi gibi organizasyonlar her etkinlik için ayrı planlanıyor.",
     "<strong>Hediyeyi masaya değil odaya bırakın.</strong> Gece yarısından sonra şömine başında vermek daha sakin bir an.",
     "<strong>Telefonu sessize alın.</strong> Gece yarısı mesajları ertesi sabaha kalabilir.",
    ]),
    "Yılbaşında teklif düşünenler için %s; yıl boyu romantik sofra fikirleri için %s." % (L(P("sapanca-evlilik-teklifi"), "Sapanca'da evlilik teklifi rehberi"), L(P("sapanca-romantik-aksam-yemegi"), "romantik akşam yemeği yazımız"))]),
 ],
 "faq": [
  ("Sevgiliyle yılbaşı nerede geçirilir?", "Kalabalıktan uzak bir gece için iki kişilik restoran sofrası ile yakın bir otel odasını birleştirmek en rahat plan. Sapanca'da Didi Otel'de konaklayıp bahçesindeki Mare Gastro'da yılbaşı yemeği yiyebilirsiniz."),
  ("İstanbul'a yakın romantik yılbaşı kaçamağı için Sapanca uygun mu?", "Evet. İstanbul'a yaklaşık 1,5 saat mesafede; göl, orman ve şömineli odalar var. Yol otoyol üzerinden, dağ geçişi yok."),
  ("Didi Otel'de şömineli oda var mı?", "Evet. Junior Suit ve King Suit odalarda şömine var; King Suit'te ayrıca oda içi jakuzi bulunuyor."),
  ("Mare Gastro'da yılbaşı gecesi evlilik teklifi yapılabilir mi?", "Organizasyon kuralları her etkinlik için ayrı belirleniyor; planınızı rezervasyondan önce restoranla iletişime geçip konuşmanız gerekiyor."),
  ("Yılbaşı menüsünde şarap dahil mi?", "Evet. Kırmızı şarap, beyaz şarap ve Tekirdağ Altın Serisi rakı sınırsız; diğer alkollü içecekler ücrete tabi."),
 ],
 "rel": ["mare-gastro-yilbasi-menusu-2027", "sapanca-yilbasi-konaklama-ve-yemek", "sapanca-sevgiliyle-yemek-ve-konaklama"],
},
# ───────────────────────────── 6. Fix menü + sınırsız içecek rehberi ─────────────────────────────
{
 "slug": "yilbasi-fix-menu-sinirsiz-icecek-rehberi",
 "cat": "yilbasi", "date": DATE, "read": "7 dk",
 "img": "mare-k-ic-salon-gece-masa-duzeni.jpg", "alt": "Mare Gastro salonunda akşam masa düzeni — yılbaşı fix menü ve sınırsız içecek rehberi",
 "h1": "Yılbaşı <em>Fix Menü</em> ve Sınırsız İçecek: Rezervasyondan Önce Nelere Bakılır?",
 "title": "Yılbaşı Fix Menü ve Sınırsız İçecek: Nelere Bakılır?",
 "desc": "Yılbaşı fix menü nedir, sınırsız (limitsiz) içecek neleri kapsar? Rezervasyondan önce sorulacak 8 soru, sık yapılan hatalar ve örnek bir yılbaşı menüsü.",
 "kw": "yılbaşı fix menü, yılbaşı sınırsız içki, limitsiz içki yılbaşı, yılbaşı menüsü fiyat, fix menü nedir, yılbaşı gala yemeği, yılbaşı restoran rezervasyon",
 "lead": "<strong>Kısa cevap:</strong> Fix menü, herkese aynı tabakların sabit bir kişi başı ücretle servis edildiği menüdür. “Sınırsız” ya da “limitsiz” içecek ise yalnızca duyuruda adı geçen içecekleri, çoğu zaman belirli saatler arasında kapsar. Yılbaşı rezervasyonundan önce hangi içeceklerin dahil olduğunu, saat aralığını ve fiyatın kişi başı mı oda başı mı olduğunu yazılı öğrenin.",
 "body": [
  ("Fix Menü Nedir? À la Carte'tan Farkı",
   [table(["", "Fix menü", "À la carte"], [
     ["Tabaklar", "Önceden belirlenmiş, herkese aynı", "Menüden kişisel seçim"],
     ["Fiyat", "Kişi başı sabit", "Sipariş edilene göre"],
     ["Servis akışı", "Tüm salon aynı ritimde", "Masaya göre"],
     ["Ne zaman tercih edilir", "Yılbaşı, gala, kalabalık geceler", "Olağan günler"],
    ]),
    "Yılbaşı gibi tüm masaların aynı anda dolu olduğu gecelerde mutfağın kaliteyi koruyabilmesinin yolu fix menüdür. Misafir için artısı da açık: hesap sürprizi olmaz."]),
  ("“Sınırsız İçecek” Tam Olarak Ne Demek?",
   ["Türkiye'deki yılbaşı duyurularında en çok karıştırılan ifade bu. Üç farklı anlam taşıyabilir:",
    table(["İfade", "Genellikle kapsadığı", "Sorulması gereken"], [
     ["Limitsiz yerli içecek", "Yerli rakı, şarap, bira, votka ve alkolsüzler", "Hangi markalar? İthal içki farkı ne kadar?"],
     ["Belirli içecekler sınırsız", "Yalnızca adı yazılan içecekler", "Listede olmayanların fiyatı"],
     ["Gala süresince limitsiz", "Yalnızca belirtilen saat aralığı", "Gece yarısından sonra ne oluyor?"],
    ]),
    "Örnek: Mare Gastro'nun 2027 yılbaşı duyurusunda sınırsız olanlar tek tek yazıyor: Tekirdağ Altın Serisi rakı, kırmızı şarap ve beyaz şarap. Altında da şu not var: “Diğer alkollü içecekler ücrete tabidir.” Bu açıklık, hesap geldiğinde tartışma çıkmamasını sağlıyor."]),
  ("Rezervasyondan Önce Sorulacak 8 Soru",
   [ol([
     "Fiyat kişi başı mı, çift mi, oda başı mı? KDV ve servis dahil mi?",
     "Menüde tam olarak hangi tabaklar var? Yazılı menü istenebilir mi?",
     "Hangi içecekler sınırsız, hangi saatler arasında?",
     "Program ne zaman başlıyor, ne zaman bitiyor?",
     "Müzik ya da sahne programı var mı?",
     "Konaklama şartı var mı?",
     "Çocuk kabul ediliyor mu; yaş sınırı var mı?",
     "Ön ödeme ne kadar; iptal ve iade koşulu ne?",
    ])]),
  ("Örnek: Dört Aşamalı Bir Yılbaşı Menüsü Nasıl Okunur?",
   ["İyi kurulmuş bir yılbaşı menüsü hafiften ağıra ilerler ve gece yarısına kadar sofrayı canlı tutar. Mare Gastro'nun 31 Aralık menüsü bu yapının tipik bir örneği:",
    MENU_TABLE,
    ul([
     "<strong>Başlangıçlar paylaşımlı:</strong> altı meze masanın ortasına gelir, sohbet başlar.",
     "<strong>Ara sıcaklar ritmi yükseltir:</strong> üç sıcak tabak, ana yemekten önce.",
     "<strong>Ana yemek tek ve güçlü:</strong> uzun pişen kuzu tandır, keşkekle.",
     "<strong>Yemek sonrası boş kalmaz:</strong> meyve tabağı ve çerez, kadehe eşlik eder.",
    ]),
    fig("mare-k-yilbasi-tabaklar.jpg", "Yılbaşı fix menüsünden tabaklar: kuzu tandır, mezeler ve ara sıcaklar", "Mare Gastro yılbaşı menüsünden tabaklar (duyuru görseli)"),
    "Tabakların ayrıntısı %s." % L(P("mare-gastro-yilbasi-menusu-2027"), "Mare Gastro yılbaşı menüsü yazımızda")]),
  ("Sık Yapılan 5 Hata",
   [ul([
     "<strong>Yalnızca fiyata bakmak.</strong> Konaklamalı 3 gecelik paket ile tek akşamlık sofra aynı şey değil.",
     "<strong>“Limitsiz” kelimesini sorgulamamak.</strong> Kapsam her işletmede farklı.",
     "<strong>Dönüşü planlamamak.</strong> Sınırsız içecek varsa ya konaklayın ya da içmeyen bir sürücü belirleyin.",
     "<strong>Diyet ve alerjiyi son gün söylemek.</strong> Fix menüde değişiklik ancak önceden haber verilirse mümkün olabilir.",
     "<strong>Son haftaya bırakmak.</strong> Sınırlı masalı mekanlar erken dolar.",
    ]),
    "Sınırsız rakı ve şarap olan bir gecede en rahat çözüm yürüyerek odaya dönmek. " + DIDI_KISA + " Sapanca'daki seçeneklerin tamamı %s." % L(P("sapanca-yilbasi-mekanlari-2027"), "yılbaşı mekanları karşılaştırmamızda")]),
 ],
 "faq": [
  ("Yılbaşı fix menü nedir?", "Tüm misafirlere aynı tabakların, önceden duyurulan sabit bir kişi başı ücretle servis edildiği menüdür. Yılbaşı gibi yoğun gecelerde mutfağın kaliteyi koruması için tercih edilir."),
  ("Sınırsız içecek neleri kapsar?", "Yalnızca duyuruda belirtilen içecekleri kapsar. Örneğin Mare Gastro'nun yılbaşı menüsünde Tekirdağ Altın Serisi rakı, kırmızı ve beyaz şarap sınırsız; diğer alkollü içecekler ücrete tabi."),
  ("Limitsiz yerli içki ile sınırsız içecek aynı şey mi?", "Her zaman değil. “Limitsiz yerli içki” çoğunlukla yerli üretim içkilerin tamamını, “sınırsız” ifadesi ise bazen yalnızca adı yazılan içecekleri kapsar. Kapsamı rezervasyondan önce yazılı öğrenin."),
  ("Fix menüde vejetaryen ya da alerjisi olanlar ne yapmalı?", "Durumunuzu rezervasyon sırasında bildirin. Fix menüde değişiklik yapılıp yapılamayacağı işletmeye ve önceden haber verilmesine bağlıdır."),
  ("Yılbaşı fix menü fiyatına neler dahil olur?", "Genellikle yemek ve duyurulan içecekler dahildir. Konaklama, ek içecekler ve bazı işletmelerde servis ücreti ayrı olabilir; kalemleri tek tek sorun."),
 ],
 "rel": ["mare-gastro-yilbasi-menusu-2027", "sapanca-yilbasi-mekanlari-2027", "sapanca-alkollu-restoran"],
},
# ───────────────────────────── 7. Konaklama + yemek (Didi Otel) ─────────────────────────────
{
 "slug": "sapanca-yilbasi-konaklama-ve-yemek",
 "cat": "yilbasi", "date": DATE, "read": "8 dk",
 "img": "mare-k-didi-otel-havuz-cephe.jpg", "alt": "Didi Otel havuz ve cephe görünümü — Sapanca yılbaşı konaklaması",
 "h1": "Sapanca'da <em>Yılbaşı Konaklaması</em>: Didi Otel'de 3 Gece, Mare Gastro'da Sofra",
 "title": "Sapanca Yılbaşı Konaklaması: Didi Otel ve Mare Gastro",
 "desc": "Sapanca'da yılbaşında nerede kalınır? Didi Otel'in 2 gece fiyatına 3 gece kampanyası, şömineli suitler, otel-bungalov karşılaştırması ve bahçedeki yılbaşı sofrası.",
 "kw": "sapanca yılbaşı konaklama, sapanca yılbaşı otel, sapanca yılbaşı otelleri 2027, didi otel yılbaşı, sapanca şömineli otel, sapanca yılbaşı bungalov, sapanca yılbaşı otel fiyatları",
 "lead": "<strong>Kısa cevap:</strong> Sapanca'da yılbaşı konaklaması için üç yol var: galalı büyük oteller, bungalovlar ve butik oteller. Didi Otel, yılbaşı için 2 gece fiyatına 3 gece kampanyası duyurdu: kahvaltı dahil 3 gece, 2 kişi için 20.000 TL'den başlıyor; Junior Suit ve King Suit şömineli. Yılbaşı yemeği için otelin bahçesindeki Mare Gastro'ya yürüyorsunuz; menü kişi başı 7.500 TL.",
 "body": [
  ("Didi Otel Yılbaşı Kampanyası: 2 Gece Fiyatına 3 Gece",
   ["Didi Otel, Sapanca Gölü'nün hemen yanında, Kırkpınar'da; Mare Gastro'nun da içinde yer aldığı bahçesi ve havuzuyla bilinen bir otel. Aralık 2026'da duyurduğu yılbaşı kampanyasında üç oda tipi var ve fiyat oda başına, iki kişi için:",
    DIDI_KAMPANYA,
    DIDI_NOT,
    fig("didi-otel-junior-suit-somine.jpg", "Didi Otel Junior Suit: king yatak, şömine ve oturma köşesi", "Junior Suit: king yatak, şömine, oturma köşesi"),
    fig("didi-otel-king-suit.jpg", "Didi Otel King Suit odası", "King Suit: king yatak, şömine, oda içi jakuzi"),
    fig("didi-otel-superior-oda.jpg", "Didi Otel Superior Oda", "Superior Oda: çift kişilik yatak, Fransız balkon")]),
  ("Sapanca'da Yılbaşı Konaklaması: Fiyat Karşılaştırması",
   ["Aynı tarihler için Sapanca'da duyurulan diğer paketlerle yan yana koyduğumuzda tablo şöyle:",
    table(["Tesis", "Paket", "Duyurulan fiyat", "Fiyata dahil olan"], [
     ["Didi Otel", "3 gece, 2 kişi", "20.000 / 25.000 / 35.000 TL (oda tipine göre)", "Konaklama ve kahvaltı"],
     ["NG Sapanca", "3 gece", "Çift kişilik odada kişi başı 50.000 TL'den başlayan", "Yarım pansiyon, Grup Karnaval ile gala, limitsiz yerli içecek"],
     ["Tree Home Sapanca", "3 gece bungalov", "60.000 / 70.000 / 80.000 TL (bungalov tipine göre)", "Kahvaltı, yılbaşı akşam yemeği, sahne programı"],
     ["NG Enjoy Sapanca", "3 gece", "100–276 bin TL (habere göre, oda tipine göre)", "Gala yemeği ve Muazzez Ersoy konseri"],
    ]),
    "Karşılaştırırken dikkat: galalı otellerde yılbaşı yemeği ve sahne programı fiyatın içinde; Didi Otel'de fiyat konaklama ve kahvaltıyı kapsıyor, yılbaşı yemeği Mare Gastro'dan ayrıca rezerve ediliyor (kişi başı 7.500 TL). İkisi birlikte, Superior Oda ile iki kişi için toplam 35.000 TL ediyor. " + RAKIP_KAYNAK]),
  ("Otel mi, Bungalov mu? Yılbaşı İçin Karşılaştırma",
   [table(["Kriter", "Butik otel (Didi Otel)", "Bungalov", "Büyük otel galası"], [
     ["Yemek", "Bahçede fine dining restoran", "Çoğunlukla kendiniz ya da paket yemeği", "Gala salonu"],
     ["Şömine", "Junior Suit ve King Suit odalarda", "Tesise göre değişir", "Çoğunlukla yok"],
     ["Kalabalık", "Sakin, otel ölçeği küçük", "Kendi alanınız", "Büyük salon, çok sayıda misafir"],
     ["Duyurulan 3 gecelik fiyat", "20.000–35.000 TL (2 kişi)", "60.000–80.000 TL (Tree Home)", "Kişi başı 50.000 TL'den (NG Sapanca)"],
    ]),
    "Bungalovun cazibesi mahremiyet; ama yılbaşı gecesi yemek ve servis konusunda iş size düşebiliyor. Didi Otel'de sofra bahçedeki restoranda hazır."]),
  ("Yılbaşı Yemeği: Otelin Bahçesinde, Mare Gastro'da",
   ["Didi Otel'de kalmanın yılbaşındaki en büyük avantajı, gecenin sofrasının bahçenin içinde olması. Mare Gastro 31 Aralık'ta şu menüyü sunuyor:",
    MENU_TABLE,
    FIYAT_NOT,
    fig("mare-k-yilbasi-kutlama-sofrasi.jpg", "Mare Gastro yılbaşı sofrası", "Mare Gastro'nun yılbaşı sofrası (duyuru görseli)"),
    "Sınırsız rakı ve şarap olan bir gecenin sonunda araç kullanmak yok; odanız birkaç adım ötede. Menü ayrıntıları %s." % L(P("mare-gastro-yilbasi-menusu-2027"), "yılbaşı menüsü yazımızda")]),
  ("Konaklayanlar İçin Kahvaltı ve 1 Ocak",
   ["Didi Otel'de konaklayan misafirlerin kahvaltısı Mare Gastro'da veriliyor; konaklamaya dahil olan tabak kahvaltı. Serpme kahvaltıya geçmek isteyenler farkını ödeyerek geçebiliyor. Kahvaltı servisi 09:00–15:00 arasında, yani yılbaşı sabahı geç kalkmak sorun değil.",
    "1 Ocak için fikirler %s." % L(P("sapanca-yeni-yil-kahvaltisi-1-ocak"), "yeni yılın ilk kahvaltısı yazımızda")]),
  ("Rezervasyon Nasıl Yapılır?",
   [ol([
     "<strong>Oda:</strong> %s ya da %s üzerinden Didi Otel." % (ext(DIDIW, "sapancadidiotel.com"), ext(DIDIWA, "WhatsApp 0533 135 08 88")),
     "<strong>Yılbaşı yemeği:</strong> %s ya da %s üzerinden Mare Gastro." % (ext(WA, "WhatsApp " + TEL), L(REZ, "rezervasyon formu")),
     "İki rezervasyonu da yaparken diğerini belirtin; masa ve oda planı birlikte yapılabilsin.",
    ]),
    "Adres: %s. Ücretsiz otopark var." % ADRES]),
 ],
 "faq": [
  ("Sapanca'da yılbaşında nerede kalınır?", "Galalı büyük oteller, bungalovlar ve butik oteller arasından seçebilirsiniz. Gölün hemen yanındaki Didi Otel yılbaşı için 2 gece fiyatına 3 gece kampanyası sunuyor ve bahçesinde Mare Gastro restoranı var."),
  ("Didi Otel yılbaşı fiyatları ne kadar?", "Aralık 2026'da duyurulan kampanyaya göre kahvaltı dahil 3 gece, 2 kişi için Superior Oda 20.000 TL, Junior Suit 25.000 TL, King Suit 35.000 TL. Kampanya 31 Aralık, 1 ve 2 Ocak geceleri için geçerli."),
  ("Didi Otel'de şömineli oda var mı?", "Evet. Junior Suit ve King Suit odalarda şömine var; King Suit'te oda içi jakuzi de bulunuyor."),
  ("Didi Otel'de yılbaşı yemeği fiyata dahil mi?", "Kampanya fiyatı konaklama ve kahvaltıyı kapsıyor. Yılbaşı yemeği otelin bahçesindeki Mare Gastro'da ve ayrıca rezerve ediliyor."),
  ("Sapanca'da yılbaşı için otel mi bungalov mu?", "Mahremiyet önceliğinizse bungalov; yemek, servis ve ısınmanın hazır olmasını istiyorsanız otel daha rahat. Didi Otel'de şömineli suitler iki seçeneğin ortasında duruyor."),
  ("Yılbaşında Sapanca otelleri ne zaman dolar?", "Sapanca yılbaşında en çok talep gören yakın rotalardan biri; kampanyalı odalar sınırlı olduğu için Aralık ortasından itibaren müsaitlik azalır. Erken rezervasyon önerilir."),
 ],
 "rel": ["sapanca-yilbasi-mekanlari-2027", "sevgiliyle-yilbasi-sapanca", "didi-otel-restoran"],
},
# ───────────────────────────── 8. 3 günlük plan ─────────────────────────────
{
 "slug": "sapanca-yilbasi-tatili-3-gunluk-plan",
 "cat": "yilbasi", "date": DATE, "read": "8 dk",
 "img": "mare-k-drone-gece-bahce-1.jpg", "alt": "Didi Otel ve Mare Gastro bahçesi gece havadan — Sapanca yılbaşı tatili planı",
 "h1": "Sapanca <em>Yılbaşı Tatili</em>: 31 Aralık–3 Ocak İçin 3 Günlük Plan",
 "title": "Sapanca Yılbaşı Tatili: 31 Aralık–3 Ocak 3 Günlük Plan",
 "desc": "2027 yılbaşı 3 günlük hafta sonuna denk geliyor. Sapanca'da gün gün plan: yılbaşı sofrası, Maşukiye, Kartepe, göl yürüyüşü, kahvaltı ve konaklama.",
 "kw": "sapanca yılbaşı tatili, yılbaşı tatili 2027, sapanca gezi planı, sapanca'da yılbaşında ne yapılır, sapanca maşukiye kartepe yılbaşı, sapanca 3 günlük gezi",
 "lead": "<strong>Kısa cevap:</strong> 1 Ocak 2027 Cuma'ya denk geliyor; 31 Aralık Perşembe akşamından 3 Ocak Pazar'a kadar üç gece, üç günlük bir tatil çıkıyor. Sapanca'da bu süre yılbaşı sofrası, Maşukiye ve Kartepe gezisi, göl yürüyüşü ve uzun kahvaltılar için tam yetiyor. Plan, tek bir otelde kalıp günübirlik kısa gezilere dayanıyor.",
 "body": [
  ("2027 Yılbaşı Tatili Kaç Gün?",
   [table(["Tarih", "Gün", "Durum"], [
     ["31 Aralık 2026", "Perşembe", "Çalışma günü; yılbaşı gecesi"],
     ["1 Ocak 2027", "Cuma", "Resmi tatil"],
     ["2 Ocak 2027", "Cumartesi", "Hafta sonu"],
     ["3 Ocak 2027", "Pazar", "Hafta sonu; dönüş"],
    ]),
    "Sapanca'daki konaklama kampanyalarının çoğu da bu yüzden 3 gece üzerine kurulu. " + DIDI_KISA]),
  ("1. Gün (31 Aralık Perşembe): Varış ve Yılbaşı Sofrası",
   [table(["Zaman", "Plan"], [
     ["Öğleden önce", "Yola çıkış. İstanbul'dan Sapanca yaklaşık 1,5 saat; öğleden sonra trafik yoğunlaşır"],
     ["Öğleden sonra", "Otele giriş, dinlenme"],
     ["Gün batımı (17:45 civarı)", "Sapanca sahilinde kısa yürüyüş"],
     ["Akşam", "Mare Gastro'da yılbaşı menüsü"],
     ["Gece yarısı", "Yeni yıl kadehi; meyve tabağı ve çerez"],
    ]),
    "Mare Gastro'nun 31 Aralık menüsü dört aşamalı; Tekirdağ Altın Serisi rakı ile kırmızı ve beyaz şarap sınırsız.",
    MENU_TABLE,
    FIYAT_NOT,
    fig("mare-k-yilbasi-kutlama-sofrasi.jpg", "Mare Gastro yılbaşı sofrası", "31 Aralık sofrası (duyuru görseli)")]),
  ("2. Gün (1 Ocak Cuma): Geç Kahvaltı, Maşukiye ve Göl",
   [table(["Zaman", "Plan"], [
     ["Geç sabah", "Uzun bir kahvaltı; acele yok"],
     ["Öğlen", "Maşukiye: şelale yürüyüşü ve dere kenarı (Sapanca'dan yaklaşık 15 dakika)"],
     ["Öğleden sonra", "Sapanca Gölü sahil yürüyüşü; hava açıksa gün batımı"],
     ["Akşam", "Otelde şömine başı ya da sakin bir akşam yemeği"],
    ]),
    "Resmi tatil günlerinde işletmelerin çalışma saatleri değişebiliyor; 1 Ocak için gitmeyi düşündüğünüz her yeri önceden arayın. Mare Gastro'nun olağan düzeni Salı–Pazar 09:00–00:00; yılbaşı sonrası günün saatlerini rezervasyon hattından teyit edin."]),
  ("3. Gün (2 Ocak Cumartesi): Kartepe'de Kar, Akşam Fine Dining",
   [table(["Zaman", "Plan"], [
     ["Sabah", "Kartepe Kayak Merkezi (Sapanca'dan yaklaşık 25 km). Kış lastiği şart; zincir bulundurun"],
     ["Öğlen", "Zirvede kar yürüyüşü, kızak ya da teleferik"],
     ["Öğleden sonra", "Sapanca'ya dönüş, dinlenme"],
     ["Akşam", "Mare Gastro'da à la carte akşam yemeği: deniz ürünleri ve şefin imza tabakları"],
    ]),
    "Yılbaşı gecesi fix menü yediyseniz, ikinci akşam à la carte menüyü denemek iyi bir tamamlayıcı. Çoğu hafta sonu canlı müzik de oluyor. Ne sipariş edeceğinize %s bakarak karar verebilirsiniz." % L(P("sapanca-aksam-yemegi-rehberi"), "akşam yemeği rehberimize"),
    "Sapanca'da kar olup olmayacağını merak ediyorsanız %s." % L(P("sapanca-yilbasinda-kar-yagar-mi"), "resmi iklim verilerine baktığımız yazıyı okuyun")]),
  ("4. Sabah (3 Ocak Pazar): Kahvaltı ve Dönüş",
   ["Pazar günü dönüş trafiği öğleden sonra yoğunlaşır. İki seçenek var: kahvaltıdan hemen sonra, öğleden önce yola çıkmak ya da günü Sapanca'da geçirip akşam yemeğinden sonra dönmek.",
    "Gölün hemen yanında kahvaltı için %s." % L(P("sapanca-gol-manzarali-kahvalti"), "kahvaltı rehberimize bakabilirsiniz")]),
  ("Bütçe: Üç Gecelik Tatilin Kalemleri",
   [table(["Kalem", "Not"], [
     ["Konaklama", "Didi Otel kampanyası: 31 Aralık, 1 ve 2 Ocak geceleri, 2 kişi, kahvaltı dahil 20.000 TL'den başlıyor"],
     ["Yılbaşı yemeği", "Mare Gastro: kişi başı 7.500 TL, sınırsız rakı ve şarap dahil"],
     ["Diğer akşam yemekleri", "À la carte; güncel fiyatlar dijital menüde"],
     ["Ulaşım", "İstanbul–Sapanca gidiş-dönüş yaklaşık 260 km; otoyol ve köprü geçişleri"],
     ["Kartepe", "Otopark ve teleferik ücretleri tesiste"],
    ]),
    DIDI_NOT + " Oda seçenekleri %s." % L(P("sapanca-yilbasi-konaklama-ve-yemek"), "konaklama yazımızda")]),
 ],
 "faq": [
  ("2027 yılbaşı tatili kaç gün?", "1 Ocak 2027 Cuma günü resmi tatil; Cumartesi ve Pazar ile birleşince üç gün ediyor. 31 Aralık Perşembe akşamı başlayanlar için üç gece."),
  ("Sapanca'da yılbaşında ne yapılır?", "Yılbaşı gecesi sofrası, Maşukiye şelale yürüyüşü, Kartepe'de kar, Sapanca Gölü sahil yürüyüşü ve uzun kahvaltılar üç günlük bir planı rahatça doldurur."),
  ("Sapanca'dan Kartepe'ye ne kadar sürer?", "Kartepe Kayak Merkezi Sapanca'ya yaklaşık 25 km. Kışın yol koşullarına göre 40–50 dakika sürebilir; kış lastiği gerekir."),
  ("Sapanca'da 3 gece nerede kalınır?", "Gölün hemen yanındaki Didi Otel yılbaşı için 2 gece fiyatına 3 gece kampanyası sunuyor; kahvaltı dahil 3 gece 2 kişi için 20.000 TL'den başlıyor."),
  ("1 Ocak'ta Sapanca'da restoranlar açık mı?", "Resmi tatilde çalışma saatleri işletmeden işletmeye değişir. Mare Gastro'nun olağan düzeni Salı–Pazar 09:00–00:00; 1 Ocak saatlerini gitmeden önce teyit edin."),
 ],
 "rel": ["istanbula-yakin-yilbasi-nerede-kutlanir", "sapanca-yilbasi-konaklama-ve-yemek", "sapanca-hafta-sonu-rotasi"],
},
# ───────────────────────────── 9. Kar / hava ─────────────────────────────
{
 "slug": "sapanca-yilbasinda-kar-yagar-mi",
 "cat": "yilbasi", "date": DATE, "read": "6 dk",
 "img": "mare-k-ic-salon-gece-tas-duvar.jpg", "alt": "Mare Gastro kapalı salonu, taş duvar ve sıcak ışık — Sapanca'da yılbaşında hava",
 "h1": "Sapanca'da <em>Yılbaşında Kar</em> Yağar mı? Hava, Yol ve Ne Giyilir",
 "title": "Sapanca'da Yılbaşında Kar Yağar mı? Hava ve Ne Giyilir",
 "desc": "Sapanca'da yılbaşında hava nasıl olur, kar yağar mı? Resmi MGM verileriyle Aralık–Ocak sıcaklıkları, kar için Kartepe, yol durumu ve yılbaşı gecesi ne giyilir.",
 "kw": "sapanca'da kar var mı, sapanca yılbaşı hava durumu, sapanca aralık hava, sapanca ocak ayında kar, sapanca kışın gidilir mi, yılbaşında kar yağan yerler istanbul'a yakın",
 "lead": "<strong>Kısa cevap:</strong> Sapanca'da yılbaşında kar mümkün ama garanti değil. Meteoroloji Genel Müdürlüğü'nün Sakarya için uzun yıllar verilerine göre Aralık ayı ortalama sıcaklığı 8,4 °C, Ocak 6,3 °C; bu aylarda ortalama 15 gün yağışlı ve çoğu yağış yağmur. Kar görmek isteyenler için en yakın adres, yaklaşık 25 km uzaklıktaki Kartepe.",
 "body": [
  ("Sapanca'da Aralık ve Ocak Ayında Hava Nasıl?",
   [table(["Gösterge", "Aralık", "Ocak"], [
     ["Ortalama sıcaklık", "8,4 °C", "6,3 °C"],
     ["Ortalama en yüksek", "12,1 °C", "10,0 °C"],
     ["Ortalama en düşük", "5,2 °C", "3,1 °C"],
     ["Ortalama yağışlı gün", "15,5", "15,4"],
     ["Aylık toplam yağış", "106,0 mm", "93,4 mm"],
     ["Ölçülen en düşük sıcaklık", "−9,1 °C", "−14,5 °C"],
    ]),
    "Kaynak: %s, ölçüm dönemi 1951–2025. Veriler Sakarya il istasyonuna ait; Sapanca için yaklaşık değer olarak okunmalı, yüksek kesimler daha soğuktur." % ext(SRC_MGM, "Meteoroloji Genel Müdürlüğü Sakarya iklim istatistikleri"),
    "Özetle: yılbaşı haftasında gündüz 8–12 °C, gece 0–5 °C arası bir hava ve iki günde bir yağış beklemek gerçekçi."]),
  ("Yılbaşında Kar Yağar mı?",
   ["Ortalama en düşük sıcaklıklar sıfırın üzerinde olduğu için göl seviyesinde yağışın çoğu yağmur olarak düşüyor. Kar, soğuk hava dalgası geldiğinde yağıyor ve bu çoğunlukla Ocak ortası ile Şubat arasına denk geliyor; Sakarya'da ölçülen en yüksek kar kalınlığı 54 cm ile 18 Şubat 2008'e ait.",
    "Yani 31 Aralık'ta beyaz bir Sapanca görmek şansa bağlı. Kesin bilgi için yola çıkmadan 3–4 gün önce Meteoroloji'nin günlük tahminine bakın."]),
  ("Kar İstiyorsanız: Kartepe ve Yüksek Kesimler",
   [table(["Nokta", "Sapanca'dan", "Kar ihtimali", "Not"], [
     ["Kartepe Kayak Merkezi", "Yaklaşık 25 km", "Yüksek", "Kış lastiği şart, zincir bulundurun"],
     ["Maşukiye üstü, Soğuksu", "15–20 dakika", "Orta", "Orman içi yürüyüş"],
     ["Sapanca göl seviyesi", "", "Düşük-orta", "Soğuk dalgada yağar, çabuk erir"],
    ]),
    "En rahat plan, Sapanca'da kalıp gündüz Kartepe'ye çıkmak: karı görürsünüz, akşam ılıman göl kenarına ve sıcak bir sofraya dönersiniz. Gün gün program %s." % L(P("sapanca-yilbasi-tatili-3-gunluk-plan"), "3 günlük yılbaşı planımızda")]),
  ("Yılbaşı Gecesi Ne Giyilir?",
   [ul([
     "<strong>Restoran içi:</strong> Şık bir akşam kıyafeti yeterli; sofra kapalı salonda.",
     "<strong>Dışarısı için:</strong> Kalın bir palto ve atkı. Otoparktan salona, salondan odaya yürüyüş kısa ama gece ayaz olur.",
     "<strong>Ayakkabı:</strong> Yağışlı zeminde kaymayan tabanlı; topuklu giyecekseniz bahçe yolunu hesaba katın.",
     "<strong>Gündüz gezileri:</strong> Su geçirmez mont, bot ve Kartepe için eldiven, bere.",
    ]),
    "Mare Gastro'nun açık bahçesinin yanında cam cepheli kapalı bir salonu var; kış akşamlarında sofra bu salonda kuruluyor. Kış sofrası hakkında daha fazlası %s." % L(P("sapanca-kis-restoran"), "Sapanca'da kış restoranı yazımızda"),
    fig("mare-k-yilbasi-salon.jpg", "Yılbaşı için süslenmiş Mare Gastro kapalı salonu", "Mare Gastro kapalı salonu, yılbaşı hazırlığı (duyuru görseli)")]),
  ("Yol Durumu: 31 Aralık'ta Sapanca'ya Ulaşım",
   ["İstanbul–Sapanca arası otoyol; dağ geçişi yok, bu yüzden kar yağsa bile yol çoğu zaman açık kalıyor. Asıl risk trafik: 31 Aralık öğleden sonra İstanbul çıkışı yoğunlaşıyor. Özel araçla geliyorsanız kış lastiği takılı olsun.",
    "Soğuk bir gecede en iyi plan, sofradan sonra yola çıkmamak. " + DIDI_KISA]),
 ],
 "faq": [
  ("Sapanca'da yılbaşında kar yağar mı?", "Mümkün ama garanti değil. Resmi verilere göre Sakarya'da Aralık ortalaması 8,4 °C, Ocak 6,3 °C; göl seviyesinde yağışın çoğu yağmur. Kar daha çok Ocak ortası ile Şubat arasında görülüyor."),
  ("Sapanca'da Aralık ayında hava kaç derece?", "Meteoroloji Genel Müdürlüğü'nün 1951–2025 verilerine göre Sakarya'da Aralık ayında ortalama sıcaklık 8,4 °C; ortalama en yüksek 12,1 °C, en düşük 5,2 °C."),
  ("Sapanca'ya yakın nerede kar var?", "En yakın ve kar ihtimali en yüksek nokta, Sapanca'ya yaklaşık 25 km uzaklıktaki Kartepe Kayak Merkezi."),
  ("Sapanca'ya kışın gidilir mi?", "Evet. Yol otoyol üzerinden ve dağ geçişi yok; şömineli oteller, kapalı salonlu restoranlar ve yakındaki Kartepe ile kış, Sapanca'nın en sevilen dönemlerinden."),
  ("Yılbaşı gecesi Mare Gastro'da dışarıda mı oturuluyor?", "Mare Gastro'nun cam cepheli kapalı bir salonu var; kış akşamlarında sofra bu salonda kuruluyor."),
 ],
 "rel": ["sapanca-yilbasi-tatili-3-gunluk-plan", "sapanca-kis-restoran", "istanbula-yakin-yilbasi-nerede-kutlanir"],
},
# ───────────────────────────── 10. 1 Ocak kahvaltısı ─────────────────────────────
{
 "slug": "sapanca-yeni-yil-kahvaltisi-1-ocak",
 "cat": "yilbasi", "date": DATE, "read": "6 dk",
 "img": "mare-k-gun-isigi-kahvalti-sofrasi.jpg", "alt": "Gün ışığında Mare Gastro kahvaltı sofrası — 1 Ocak yeni yıl kahvaltısı Sapanca",
 "h1": "1 Ocak'ta Sapanca: <em>Yeni Yılın İlk Kahvaltısı</em> ve Günün Planı",
 "title": "1 Ocak'ta Sapanca: Yeni Yılın İlk Kahvaltısı Nerede?",
 "desc": "1 Ocak'ta Sapanca'da ne yapılır, yeni yıl kahvaltısı nerede yapılır? Gölün hemen yanında geç kahvaltı, çocuklu aileler için plan ve günün rotası.",
 "kw": "1 ocak sapanca, yeni yıl kahvaltısı, yılbaşı kahvaltısı, sapanca kahvaltı 1 ocak, 1 ocak nereye gidilir, yılbaşı brunch sapanca, sapanca serpme kahvaltı",
 "lead": "<strong>Kısa cevap:</strong> 1 Ocak 2027 Cuma günü için en iyi plan geç ve uzun bir kahvaltı. Mare Gastro'da kahvaltı servisi 09:00–15:00 arasında; yani öğlen kalkanlar da yetişiyor. Kahvaltı saatleri aynı zamanda çocuklu ailelerin restoranda ağırlandığı dilim. Resmi tatil olduğu için gitmeden önce o günün saatlerini teyit edin.",
 "body": [
  ("1 Ocak'ta Sapanca'da Kahvaltı Nerede Yapılır?",
   ["Yılbaşı gecesinden sonraki sabah kimse erken kalkmak istemez. Bu yüzden 1 Ocak kahvaltısında aranan üç şey var: geç saate kadar servis, sıcak bir salon ve acele ettirmeyen bir ekip.",
    table(["Bilgi", "Mare Gastro"], [
     ["Kahvaltı saatleri", "09:00–15:00"],
     ["Seçenekler", "Serpme kahvaltı (21 çeşit) ve kahvaltı tabakları"],
     ["Konum", "Sapanca Gölü'nün hemen yanında, Didi Otel bahçesi"],
     ["Alan", "Cam cepheli kapalı salon ve bahçe"],
     ["Otopark", "Ücretsiz otopark ve vale"],
     ["Çocuklar", "Kahvaltı saatlerinde, 15:00'e kadar kabul ediliyor"],
    ]),
    "Mare Gastro'nun olağan çalışma düzeni Salı–Pazar 09:00–00:00 ve 1 Ocak 2027 Cuma'ya denk geliyor. Yine de resmi tatil ve yılbaşı gecesinin ertesi günü olduğu için o günün saatlerini %s üzerinden teyit etmenizi öneririz." % ext(WA, "WhatsApp"),
    fig("mare-k-gun-isigi-kahvalti-havuz-manzara.jpg", "Mare Gastro'da gün ışığında kahvaltı masası", "Mare Gastro'da kahvaltı")]),
  ("Yeni Yıl Kahvaltısında Ne Yenir?",
   ["Yoğun bir yılbaşı sofrasının ertesi sabahı için iki yol var:",
    ul([
     "<strong>Serpme kahvaltı:</strong> Masayı paylaşan gruplar ve aileler için; 21 çeşit geliyor, uzun uzun oturuluyor.",
     "<strong>Kahvaltı tabakları:</strong> Daha hafif başlamak isteyenler için, örneğin Brioche Benedict.",
    ]),
    "Güncel içerik ve fiyatlar %s. Kahvaltının ayrıntılarını %s anlattık." % (L(MENU, "dijital menüde"), L(P("sapanca-gol-manzarali-kahvalti"), "Sapanca kahvaltı yazımızda"))]),
  ("Çocuklu Aileler İçin 1 Ocak Planı",
   ["Mare Gastro'nun yılbaşı gecesi sofrası yetişkinlere yönelik; restoran akşam servisinde çocuk misafir kabul etmiyor. Çocuklu aileler için yeni yılı birlikte kutlamanın yolu 1 Ocak kahvaltısı: çocuklar 15:00'e kadar ağırlanıyor.",
    table(["Zaman", "Aile planı"], [
     ["10:30–11:00", "Sapanca'ya varış"],
     ["11:00–13:00", "Serpme kahvaltı"],
     ["13:00–14:30", "Göl kenarında yürüyüş, Sapanca sahil parkı"],
     ["Öğleden sonra", "Maşukiye ya da dönüş"],
    ]),
    "Çocukla kahvaltı için ipuçları %s." % L(P("sapanca-cocukla-kahvalti"), "çocukla kahvaltı yazımızda")]),
  ("Didi Otel'de Kalanlar İçin Kahvaltı",
   ["Didi Otel misafirlerinin kahvaltısı Mare Gastro'da veriliyor. Konaklamaya dahil olan tabak kahvaltı; serpme kahvaltıya fark ödeyerek geçilebiliyor. Yılbaşı gecesini aynı bahçede geçirenler için sabah planı basit: odadan çıkıp bahçeyi geçmek.",
    DIDI_KISA,
    fig("didi-otel-superior-oda.jpg", "Didi Otel Superior Oda", "Didi Otel Superior Oda")]),
  ("Kahvaltıdan Sonra: 1 Ocak'ta Sapanca'da Ne Yapılır?",
   [ol([
     "<strong>Göl yürüyüşü.</strong> Sapanca sahilinde düz ve kolay bir parkur; kış ışığında göl sakin olur.",
     "<strong>Maşukiye.</strong> Yaklaşık 15 dakika; şelale yürüyüşü ve dere kenarı.",
     "<strong>Kartepe.</strong> Kar görmek isteyenler için yaklaşık 25 km.",
     "<strong>Hiçbir şey yapmamak.</strong> Şömine başında bir kahve, yeni yılın en iyi başlangıçlarından biri.",
    ]),
    "Üç günlük tatilin tamamı için %s." % L(P("sapanca-yilbasi-tatili-3-gunluk-plan"), "Sapanca yılbaşı tatili planımıza bakın")]),
 ],
 "faq": [
  ("1 Ocak'ta Sapanca'da kahvaltı nerede yapılır?", "Gölün hemen yanındaki Mare Gastro'da kahvaltı servisi 09:00–15:00 arasında. 1 Ocak resmi tatil olduğu için gitmeden önce o günün saatlerini teyit edin."),
  ("Mare Gastro'da kahvaltı kaça kadar?", "Kahvaltı servisi 09:00–15:00 arasında yapılıyor."),
  ("Mare Gastro'ya çocukla gidilir mi?", "Evet, kahvaltı saatlerinde. Çocuk misafirler 15:00'e kadar kabul ediliyor; akşam servisinde çocuk kabul edilmiyor."),
  ("Mare Gastro serpme kahvaltıda kaç çeşit var?", "Serpme kahvaltı 21 çeşitten oluşuyor. Güncel içerik ve fiyat dijital menüde yer alıyor."),
  ("Didi Otel'de kahvaltı dahil mi?", "Evet. Didi Otel misafirlerinin tabak kahvaltısı Mare Gastro'da veriliyor; serpme kahvaltıya fark ödeyerek geçilebiliyor."),
 ],
 "rel": ["sapanca-gol-manzarali-kahvalti", "sapanca-yilbasi-tatili-3-gunluk-plan", "sapanca-cocukla-kahvalti"],
},
]

# ── Mevcut "sapanca-yilbasi-yemegi" yazısının 2027 güncellemesi (yeni kümeye bağlar) ──
HUB_UPDATE = {
 "slug": "sapanca-yilbasi-yemegi", "updated": DATE, "read": "7 dk",
 "img": "mare-k-yilbasi-kutlama-sofrasi.jpg", "alt": "Mare Gastro yılbaşı sofrası — Sapanca'da yılbaşı yemeği",
 "title": "Sapanca'da Yılbaşı Yemeği 2027: Menü ve Rezervasyon",
 "desc": "Sapanca'da yılbaşı yemeği nerede yenir? Mare Gastro 31 Aralık 2026 menüsü: 4 aşama, sınırsız rakı ve şarap, kişi başı 7.500 TL. Konaklama şartı yok.",
 "lead": "<strong>Kısa cevap:</strong> Sapanca'da yılbaşı yemeği için konaklama şartı olmayan seçenek, Didi Otel bahçesindeki Mare Gastro. 31 Aralık 2026 menüsü açıklandı: altı başlangıç, üç ara sıcak, yavaş pişmiş kuzu tandır ve kabak tatlısı; Tekirdağ Altın Serisi rakı, kırmızı ve beyaz şarap sınırsız. Kişi başı 7.500 TL; masa sayısı sınırlı.",
 "insert_top": [
  ("2027 Yılbaşı Menüsü Açıklandı",
   [MENU_TABLE,
    "Duyuruya göre diğer alkollü içecekler ücrete tabi. " + FIYAT_NOT,
    fig("mare-k-yilbasi-tabaklar.jpg", "Mare Gastro yılbaşı sofrasından tabaklar", "Mare Gastro yılbaşı sofrası (duyuru görseli)"),
    "Tabak tabak anlatım %s; Sapanca'daki otel ve bungalov programlarıyla karşılaştırma %s." % (
        L(P("mare-gastro-yilbasi-menusu-2027"), "yılbaşı menüsü yazımızda"), L(P("sapanca-yilbasi-mekanlari-2027"), "yılbaşı mekanları 2027 rehberimizde")),
    DIDI_KISA + " Ayrıntılar %s." % L(P("sapanca-yilbasi-konaklama-ve-yemek"), "yılbaşı konaklaması yazımızda")]),
 ],
 "faq_replace": {
  "Yeni yıl menüsü hakkında nasıl bilgi alırım?": "2027 yılbaşı menüsü açıklandı: 6 başlangıç, 3 ara sıcak, yavaş pişmiş kuzu tandır ve kabak tatlısı; Tekirdağ Altın Serisi rakı, kırmızı ve beyaz şarap sınırsız. Kişi başı 7.500 TL. Saat bilgisi ve rezervasyon için +90 532 354 08 88 numarasını arayabilir ya da WhatsApp'tan yazabilirsiniz.",
  "Yılbaşında Sapanca'da konaklama var mı?": "Mare Gastro, Didi Otel'in bahçesinde. Otel yılbaşı için 2 gece fiyatına 3 gece kampanyası duyurdu; kahvaltı dahil 3 gece 2 kişi için 20.000 TL'den başlıyor. Yılbaşı yemeği için konaklama şart değil.",
 },
 "rel": ["mare-gastro-yilbasi-menusu-2027", "sapanca-yilbasi-mekanlari-2027", "sapanca-konaklamasiz-yilbasi-yemegi"],
}

# ── Ek bölümler: {slug: (gövdedeki konum, [(H2, [paragraf...])])} ──
_EXTRA = {
 "mare-gastro-yilbasi-menusu-2027": (6, [
  ("Menü Kimlere Uygun? Alerji ve Diyet Notları",
   ["Fix menüde tabaklar herkese aynı geldiği için içerikleri önceden bilmek önemli. Duyuruda ve restoranın güncel menüsünde adı geçen malzemelere göre:",
    table(["Konu", "Menüdeki tabaklar"], [
     ["Kuruyemiş", "Köz Kırmızı Biber (ceviz), Pancar Borani (cevizli salsa), Humus (fındık), Kabak Tatlısı (ceviz)"],
     ["Süt ürünü", "Patates Terin (krema), Kabak Tatlısı (kaymak), Roka Salata (parmesan)"],
     ["Susam", "Humus ve Kabak Tatlısı (tahin)"],
     ["Et", "Patates Terin (isli et), Yaprak Ciğer, Dana Kuyruk Mantı, Kuzu Tandır"],
     ["Etsiz tabaklar", "Altı başlangıcın tamamı sebze ve bakliyat temelli"],
    ]),
    "Bu tablo bir alerjen beyanı değil, yalnızca yol gösterici. Alerjiniz ya da vejetaryen gibi bir diyetiniz varsa rezervasyon yaparken mutlaka bildirin; ne yapılabileceğini mutfak ekibi netleştirir."]),
 ]),
 "sapanca-konaklamasiz-yilbasi-yemegi": (1, [
  ("Otel Paketi mi, Tek Akşam mı? Neye Para Ödüyorsunuz?",
   ["Duyurulan rakamlarla basit bir karşılaştırma yapalım. Örnek, iki kişilik bir çift için:",
    table(["Senaryo", "Ödenen", "Duyurulan fiyat"], [
     ["Galalı otel paketi (örnek: NG Sapanca)", "3 gece konaklama, yarım pansiyon, gala, limitsiz yerli içecek", "Kişi başı 50.000 TL'den, iki kişi 100.000 TL'den başlıyor"],
     ["Bungalov paketi (örnek: Tree Home 1+1)", "3 gece bungalov, kahvaltı, yılbaşı akşam yemeği, program", "60.000 TL"],
     ["Yalnızca yılbaşı yemeği (Mare Gastro)", "4 aşamalı menü, sınırsız rakı ve şarap", "Kişi başı 7.500 TL, iki kişi 15.000 TL"],
     ["Yemek + ayrı konaklama (Mare Gastro + Didi Otel)", "Yukarıdaki sofra ve kahvaltı dahil 3 gece", "İki kişi toplam 35.000 TL'den başlıyor (15.000 TL sofra + 20.000 TL oda)"],
    ]),
    RAKIP_KAYNAK,
    "Sonuç: üç gece kalmayacaksanız ya da sahne programı önceliğiniz değilse, paketin içindeki kalemlerin çoğuna para ödememiş olursunuz."]),
 ]),
 "sevgiliyle-yilbasi-sapanca": (4, [
  ("İki Kişilik Yılbaşı Bütçesi Nasıl Kurulur?",
   [table(["Kalem", "Ne bilmeniz gerekir"], [
     ["Konaklama", "Didi Otel kampanyası: 3 gece, 2 kişi, kahvaltı dahil Superior 20.000 TL, Junior Suit 25.000 TL, King Suit 35.000 TL"],
     ["Yılbaşı yemeği", "Kişi başı 7.500 TL, iki kişi 15.000 TL; rakı ve şarap ücrete dahil"],
     ["Ek içecekler", "Köpüklü şarap ya da kokteyl isterseniz ayrıca ücretlendiriliyor"],
     ["Ulaşım", "İstanbul'dan gidiş-dönüş yaklaşık 260 km"],
     ["Toplam (Superior Oda ile)", "İki kişi için 35.000 TL: 3 gece konaklama, kahvaltılar ve yılbaşı sofrası"],
    ]),
    "Karşılaştırma için: Sapanca'da duyurulan galalı otel paketleri üç gece için kişi başı 50.000 TL'den, yani iki kişi için 100.000 TL'den başlıyor. Tüm seçenekler %s." % L(P("sapanca-yilbasi-mekanlari-2027"), "yılbaşı mekanları 2027 rehberimizde")]),
 ]),
 "sapanca-yilbasinda-kar-yagar-mi": (3, [
  ("Kar İçin Kartepe'de mi, Sapanca'da mı Kalmalı?",
   [table(["Kriter", "Sapanca'da kalmak", "Kartepe zirvede kalmak"], [
     ["Kar", "Şansa bağlı; gündüz Kartepe'ye çıkılır", "İhtimal yüksek"],
     ["Yol", "Otoyol, dağ geçişi yok", "Virajlı dağ yolu; zincir gerekebilir"],
     ["Akşam seçenekleri", "Göl çevresinde çok sayıda restoran", "Sınırlı"],
     ["Hava", "Daha ılıman", "Belirgin biçimde daha soğuk"],
    ]),
    "Kayak yapmayacaksanız Sapanca'da kalıp karı günübirlik görmek daha konforlu. Kayak tatili planlıyorsanız zirvede kalmak mantıklı."]),
 ]),
 "sapanca-yeni-yil-kahvaltisi-1-ocak": (2, [
  ("1 Ocak Kahvaltısı İçin Rezervasyon Gerekir mi?",
   ["Evet, öneririz. Yılbaşını Sapanca'da geçirenlerin çoğu 1 Ocak'ta geç kahvaltıya çıkıyor ve en yoğun dilim 11:00–13:00 arası oluyor.",
    ul([
     "Kişi sayısını ve geliş saatinizi bir gün önceden %s yazın." % ext(WA, "WhatsApp'tan"),
     "Çocukla geliyorsanız belirtin; 15:00'ten sonra çocuk misafir kabul edilmiyor.",
     "Yılbaşı gecesi Mare Gastro'daysanız, ertesi sabahın masasını o akşam ayırtabilirsiniz.",
    ]),
    "Yılbaşı gecesinin kendisi için %s bakın." % L(P("mare-gastro-yilbasi-menusu-2027"), "31 Aralık menüsüne")]),
 ]),
}
for _p in YILBASI_POSTS:
    if _p["slug"] in _EXTRA:
        _at, _secs = _EXTRA[_p["slug"]]
        _p["body"] = _p["body"][:_at] + _secs + _p["body"][_at:]

# 2026-12-09: Didi Otel + Mare Gastro yılbaşı tanıtım filmi (kullanıcının DidiMareFinalSon.mov dosyası) — 4 yazıda
from posts_yilbasi_common import add_film as _add_film
_add_film({_p["slug"]: _p for _p in YILBASI_POSTS}, "tr")
