# -*- coding: utf-8 -*-
"""Mare Gastro blog generator — builds SEO-optimized luxury posts + index + sitemap."""
import json, os, re, html

GTM_HEAD = """<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
})(window,document,'script','dataLayer','GTM-TVJ7R3TT');</script>
<!-- End Google Tag Manager -->
<!-- dataLayer event helper (GTM) -->
<script>
function trackEvent(name,params){try{window.dataLayer=window.dataLayer||[];window.dataLayer.push(Object.assign({event:name},params||{}));}catch(e){}}
</script>"""

GTM_BODY = """<!-- Google Tag Manager (noscript) -->
<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-TVJ7R3TT"
height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
<!-- End Google Tag Manager (noscript) -->"""

SITE   = "https://maregastro.com"
IG     = "https://www.instagram.com/maregastro/"
IGCHEF = "https://www.instagram.com/chefdogananapa/"
DIDI   = "https://www.instagram.com/didiotel/"
DIDIWEB= "https://sapancadidiotel.com/"
TT     = "https://www.tiktok.com/@maregastro"
YT     = "https://www.youtube.com/@maregastro"
WA     = "https://wa.me/905323540888"
MAIL   = "mailto:info@maregastro.com"
MAPS   = "https://maps.google.com/?cid=7177941338358519695"
OUT    = os.path.dirname(os.path.abspath(__file__))

# internal homepage anchors
MENU="%s/menu/"%SITE; REZ="%s/tr/#reservation"%SITE; STORY="%s/tr/#story"%SITE; CHEF="%s/tr/#chef"%SITE; LOC="%s/tr/#contact"%SITE

def L(url,txt): return '<a href="%s">%s</a>'%(url,txt)
def post_url(slug): return "%s/blog/%s.html"%(SITE,slug)
def bfig(img,alt,caption):
    return ('<figure class="bbody-fig"><img src="../images/%s" alt="%s" loading="lazy">'
            '<figcaption>%s</figcaption></figure>'%(img,html.escape(alt),html.escape(caption)))

# YouTube kanalındaki gerçek videolar (@maregastro) — id: (başlık, açıklama, yükleme tarihi, süre sn)
VIDEOS = {
 "aOAyrgTBcos":("Sapanca'da Saklı Fine Dining Deneyimi: Mare Gastro","Sapanca'da doğa ile iç içe, müzik ve lezzetin uyumu: Mare Gastro'da fine dining deneyimi.","2026-08-12T16:14:38-07:00",19),
 "zseYjYW3uFk":("Lezzetli Karidesin Sırrı Kabuğunda Gizli! Şef Doğan Anapa & Kadir Çiçek | Mare Gastro Sapanca","Şef Doğan Anapa ve Kadir Çiçek, Mare Gastro mutfağında kabuklu ızgara karidesin hazırlık aşamalarını ve püf noktalarını anlatıyor.","2026-08-28T13:22:20-07:00",107),
 "rhSfnoAOCIg":("Karasu Kuşkonmazı ve Kaya Levreği: Şefin İmza Tabağı Nasıl Hazırlanıyor?","Yönetici Şef Doğan Anapa, fırında kızaran kaya levreğini köz biber, sarımsak ve rezeneli sos ile Karasu kuşkonmazıyla buluşturuyor.","2026-07-15T01:00:06-07:00",162),
 "YAbVQG4u7LI":("Balık Suyuyla Islatılmış Ekmek ve Bebek Kalamar: Şef Doğan Anapa | Mare Gastro","Adapazarı'nın ıslama köfte geleneğinden ilham alan tabak: balık suyuyla ıslatılmış ekmek üzerinde ızgara bebek kalamar.","2026-07-12T12:38:20-07:00",89),
 "Asn8FZ0nFX0":("Şef Doğan Anapa'nın Sunumuyla: Mare Gastro'da İmza Tabak Kuzu İncik ve Keşkek","180 derece fırında 3 saat pişen kuzu incik, keşkek, şefin kendi et suyu ve nane yağıyla.","2026-07-18T07:30:05-07:00",197),
 "GiwkPYUSVyY":("Eda Acar ve Orkestrası Mare Gastro sahnesinde! | Sapanca Canlı Müzik","Sapanca'da açık havada, canlı müzik eşliğinde bir Mare Gastro akşamı.","2026-07-17T07:00:06-07:00",100),
}
def bvid(vid,caption):
    return ('<figure class="bvideo"><div class="bvideo-frame"><iframe src="https://www.youtube-nocookie.com/embed/%s" '
            'title="%s" loading="lazy" allow="accelerometer; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>'
            '<figcaption>%s · <a href="https://www.youtube.com/watch?v=%s" target="_blank" rel="noopener">YouTube\'da izle</a></figcaption></figure>'
            %(vid,html.escape(VIDEOS[vid][0]),html.escape(caption),vid))
def video_schema(vid):
    t,d,up,sec=VIDEOS[vid]
    return {"@type":"VideoObject","name":t,"description":d,"uploadDate":up,
      "duration":"PT%dM%dS"%(sec//60,sec%60),
      "thumbnailUrl":"https://i.ytimg.com/vi/%s/hqdefault.jpg"%vid,
      "embedUrl":"https://www.youtube.com/embed/%s"%vid,
      "contentUrl":"https://www.youtube.com/watch?v=%s"%vid,
      "publisher":{"@type":"Organization","name":"Mare Gastro","url":SITE}}
def btable(head,rows):
    th="".join("<th>%s</th>"%h for h in head)
    tr="".join("<tr>%s</tr>"%"".join("<td>%s</td>"%c for c in r) for r in rows)
    return '<div class="btable"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'%(th,tr)

# ── SVG social icons ──
IC_IG  ='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="2" y="2" width="20" height="20" rx="5"/><path d="M16 11.37A4 4 0 1112.63 8 4 4 0 0116 11.37z"/><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"/></svg>'
IC_WA  ='<svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M17.47 14.38c-.3-.15-1.76-.87-2.03-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.16-.17.2-.35.22-.64.08-.3-.15-1.26-.46-2.39-1.48-.88-.79-1.48-1.76-1.65-2.06-.17-.3-.02-.46.13-.6.13-.14.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.61-.92-2.21-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.79.37-.27.3-1.04 1.02-1.04 2.48 0 1.46 1.07 2.88 1.21 3.07.15.2 2.1 3.2 5.08 4.49.71.3 1.26.49 1.69.62.71.23 1.36.2 1.87.12.57-.09 1.76-.72 2-1.41.25-.7.25-1.29.18-1.41-.08-.13-.27-.2-.57-.35M12.05 21.78h-.01a9.87 9.87 0 01-5.03-1.38l-.36-.21-3.74.98 1-3.65-.24-.37a9.86 9.86 0 01-1.51-5.26C2.16 6.89 6.6 2.46 12.05 2.46c2.64 0 5.12 1.03 6.99 2.9a9.82 9.82 0 012.89 6.99c0 5.45-4.43 9.43-9.88 9.43M20.46 3.49A11.82 11.82 0 0012.05.06C5.5.06.16 5.4.16 11.95c0 2.1.55 4.14 1.59 5.95L.06 24l6.3-1.65a11.88 11.88 0 005.68 1.45h.01c6.55 0 11.89-5.34 11.89-11.89 0-3.18-1.24-6.16-3.48-8.42"/></svg>'
IC_MAIL='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>'
IC_TT  ='<svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M16.6 5.82A4.28 4.28 0 0115.54 3h-3.09v12.4a2.59 2.59 0 01-2.59 2.5c-1.42 0-2.6-1.16-2.6-2.6 0-1.72 1.66-3.01 3.37-2.48V9.66c-3.45-.46-6.47 2.22-6.47 5.64 0 3.33 2.76 5.7 5.69 5.7 3.14 0 5.69-2.55 5.69-5.7V9.01a7.35 7.35 0 004.3 1.38V7.3s-1.88.09-3.24-1.48z"/></svg>'
IC_YT  ='<svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><path d="M23.5 6.2a3.02 3.02 0 00-2.12-2.14C19.51 3.5 12 3.5 12 3.5s-7.51 0-9.38.56A3.02 3.02 0 00.5 6.2 31.6 31.6 0 000 12a31.6 31.6 0 00.5 5.8 3.02 3.02 0 002.12 2.14C4.49 20.5 12 20.5 12 20.5s7.51 0 9.38-.56a3.02 3.02 0 002.12-2.14A31.6 31.6 0 0024 12a31.6 31.6 0 00-.5-5.8zM9.75 15.5v-7l6 3.5-6 3.5z"/></svg>'

CATS = {
 "luks":"Lüks Restoran","deniz":"Deniz Ürünleri","finedining":"Fine Dining",
 "sef":"Şefimiz","romantik":"Özel Anlar","rehber":"Sapanca Rehberi",
 "didi":"Didi Otel","kacamak":"Hafta Sonu",
 "kahvalti":"Kahvaltı","mevsim":"Mevsim","kutlama":"Kutlama",
 "raki":"Rakı-Balık","gece":"Gece Açık","manzara":"Göl Manzarası",
 "kurumsal":"Kurumsal Etkinlik","vejetaryen":"Özel Diyet",
 "dogumgunu":"Doğum Günü","sosyal":"Arkadaş Buluşması","hikaye":"Hikayemiz",
 "date":"Date & Buluşma",
 "yilbasi":"Yılbaşı",
}

POSTS = [
{
 "slug":"sapanca-luks-restoran",
 "cat":"luks","date":"2026-05-12","read":"6 dk",
 "img":"mare-k-ic-salon-gece-avize-palmiye.jpg","alt":"Mare Gastro iç salonu gece, sıcak ışık ve palmiyeler — Sapanca lüks restoran",
 "h1":"Sapanca'da Lüks Restoran: <em>Mare Gastro</em> ile Fine Dining",
 "title":"Sapanca'da Lüks Restoran | Mare Gastro Fine Dining",
 "desc":"Sapanca'da lüks restoran mı arıyorsunuz? Didi Otel bahçesinde, gölün hemen yanında fine dining deneyimi sunan Mare Gastro'yu keşfedin. Menü ve rezervasyon.",
 "kw":"sapanca lüks restoran, sapanca fine dining, sapanca gölün hemen yanındaki restoran, sapanca gurme restoran",
 "lead":"Sapanca Gölü'nün durgun sularına bakan, çamların gölgesine sığınmış, Didi Otel'in büyülü bahçesinde bir lüks restoran: Mare Gastro, doğanın sessizliğini fine dining inceliğiyle buluşturuyor.",
 "body":[
  ("Sapanca'da Lüks Restoran Deneyimi Nasıl Olmalı?",
   ["Bir lüks restoran, yalnızca güzel bir tabaktan ibaret değildir. Işığın masaya düşüşü, garsonun adımındaki sessizlik, şarabın bardağa dökülüş anı ve tabaktaki her dokunuşun bir hikâye anlatması gerekir. <strong>Sapanca'da lüks restoran</strong> arayanlar; manzara, hizmet ve gastronomiyi aynı anda en yüksek seviyede sunan bir mekân ararlar.",
    "Mare Gastro tam da bu beklentiyle doğdu. %s, doğayla iç içe bir konumda, sakin ve zarif bir atmosferde misafirlerini ağırlıyor; her detay, unutulmaz bir akşam için titizlikle tasarlanıyor."%L(LOC,"Sapanca'nın kalbinde")]),
  ("Gölün Hemen Yanında, Doğanın İçinde Bir Sofra",
   ["Sapanca'nın en büyülü anı, gün batımında gölün üzerine düşen altın ışıktır. Mare Gastro, Didi Otel'in yemyeşil bahçesinde konumlanarak bu anı doğrudan sofranıza taşır. Çam ağaçları, palmiyeler ve gölün serinliği eşliğinde yenen bir akşam yemeği, sıradan bir öğünden çok daha fazlasıdır.",
    "Bu yüzden Mare Gastro yalnızca bir <strong>Sapanca gölün hemen yanındaki restoran</strong> değil; doğanın ritmiyle uyumlu, dingin bir kaçış noktasıdır."]),
  ("Ege ve Akdeniz'in En Saf Lezzetleri",
   ["Lüks, sadelikte gizlidir. Mare Gastro mutfağı, Ege ve Akdeniz'in en taze malzemelerini sade ama kusursuz tabaklara dönüştürür. Deniz ürünlerinden zeytinyağlılara, ızgaralardan imza tatlılara kadar her tabak, mevsimin ve coğrafyanın hikâyesini anlatır.",
    "Menünün tamamını %s inceleyebilir, gününüze göre değişen taze seçenekleri keşfedebilirsiniz."%L(MENU,"menümüzden")]),
  ("Kadir Çiçek İmzasıyla Tasarlanan Bir Konsept",
   ["Mare Gastro'nun ışığından masasına kadar her detayı, Didi Otel bünyesinde Kadir Çiçek tarafından tasarlandı, planlandı ve büyük bir titizlikle hayata geçirildi. Mutfağın başında ise sinema geçmişini lezzete dönüştüren Yönetici Şef Doğan Anapa var. %s daha yakından tanıyabilirsiniz."%L(STORY,"Hikâyemizi")]),
 ],
 "faq":[
  ("Sapanca'da lüks restoran nerede?","Mare Gastro, Sapanca Gölü'nün hemen yanındaki Didi Otel bahçesinde yer alır. Gölün hemen yanında olmasına karşı fine dining deneyimi sunan, doğayla iç içe lüks bir restorandır."),
  ("Mare Gastro hangi günler açık?","Mare Gastro Salı'dan Pazar'a 09:00–00:00 arası açıktır. Pazartesi kapalıdır."),
  ("Mare Gastro'da rezervasyon nasıl yapılır?","Web sitesindeki üç adımlı rezervasyon formundan tarih, saat ve kişi sayısını seçerek WhatsApp üzerinden hızlıca rezervasyon oluşturabilirsiniz."),
  ("Mare Gastro İstanbul'a uzak mı?","Sapanca, İstanbul'a yaklaşık 1,5 saat mesafededir; bu da Mare Gastro'yu hafta sonu gurme kaçamakları için ideal kılar."),
 ],
 "rel":["sapanca-deniz-urunleri","sapanca-fine-dining-nedir","sapanca-is-yemegi-kurumsal-davet"],
},
{
 "slug":"sapanca-deniz-urunleri",
 "cat":"deniz","date":"2026-05-16","read":"6 dk",
 "img":"mare-k-gece-masa-citir-somon-kadeh.jpg","alt":"Mare Gastro'da akşam masası, çıtır somon — Sapanca deniz ürünleri",
 "h1":"Sapanca'da <em>Deniz Ürünleri</em>: Taze Lezzetin Adresi",
 "title":"Sapanca Deniz Ürünleri & Balık | Mare Gastro",
 "desc":"Sapanca'da deniz ürünleri ve taze balık deneyimi: ahtapot, kalamar, karides ve günün balığı. Gölün hemen yanında, Didi Otel bahçesinde Mare Gastro'da.",
 "kw":"sapanca deniz ürünleri, sapanca deniz yemekleri, sapanca balık restoran, sapanca deniz mahsulleri",
 "lead":"Sapanca'da deniz ürünleri denince akla taze, sade ve özenli tabaklar gelir. Mare Gastro, Ege ve Akdeniz'in deniz mahsullerini Sapanca Gölü'nün hemen yanındaki bir bahçede, gölün huzuruyla buluşturuyor.",
 "body":[
  ("Sapanca'da Deniz Ürünleri Neden Bu Kadar Sevilir?",
   ["Gölün hemen yanında, doğanın içinde yenen bir deniz ürünleri sofrası, Sapanca deneyiminin vazgeçilmezidir. Serin bir akşamda, taze bir kalamar tava ya da ızgara ahtapotun keyfi; manzarayla birleştiğinde unutulmaz bir anıya dönüşür.",
    "<strong>Sapanca deniz ürünleri</strong> arayanlar için Mare Gastro, malzemenin tazeliğini ve hazırlanışındaki inceliği bir arada sunar."]),
  ("Mare Gastro'nun İmza Deniz Lezzetleri",
   ["Mare Gastro'nun deniz ürünleri seçkisi, sadeliğin gücüne inanır. Öne çıkan tabaklardan bazıları:",
    "<ul><li><strong>Ahtapot Izgara</strong> — sarımsaklı tereyağlı sos eşliğinde</li><li><strong>Jumbo Karides Izgara</strong> — maydanozlu tereyağı ile</li><li><strong>Kalamar Tava</strong> — tarator sos</li><li><strong>Çıtır Somon</strong> — kuşkonmaz ve hollandaise</li><li><strong>Günün Izgara Balığı</strong> — köz biber, bebek patates, beurre blanc</li></ul>",
    "Tüm deniz ürünleri ve ara sıcaklar için %s göz atabilirsiniz."%L(MENU,"menümüze")]),
  ("Tazelik ve Mevsim: Mutfağın İki Kuralı",
   ["Mare Gastro mutfağında deniz ürünleri günlük olarak seçilir; menü, mevsime ve günün en taze ürününe göre nazikçe değişir. Bu yüzden \"günün balığı\" her ziyarette farklı bir sürpriz olabilir.",
    "Sinema geçmişini lezzete taşıyan Yönetici Şef Doğan Anapa, her tabağı bir hikâye gibi kurgular. %s tanıyın."%L(CHEF,"Şefimizi")]),
  ("Gölün Hemen Yanında Bir Deniz Sofrası",
   ["Sapanca Gölü'nün hemen yanında, Didi Otel'in bahçesinde yenen bir deniz ürünleri sofrası; doğa, lezzet ve huzurun nadir buluşmasıdır. %s konumumuza göz atabilirsiniz."%L(LOC,"Bizi bulmak için")]),
 ],
 "faq":[
  ("Sapanca'da en iyi deniz ürünleri nerede yenir?","Mare Gastro, Sapanca Gölü'nün hemen yanındaki Didi Otel bahçesinde taze deniz ürünleri ve fine dining sunar. Ahtapot ızgara, jumbo karides ve günün balığı öne çıkan lezzetlerdir."),
  ("Mare Gastro'da günlük taze balık var mı?","Evet. Menü mevsime ve günün en taze ürününe göre değişir; \"günün ızgara balığı\" her ziyarette farklılık gösterebilir."),
  ("Deniz ürünleri menüsünü nereden görebilirim?","Web sitemizdeki menü bölümünden başlangıçlar, ara sıcaklar ve ana yemekler dahil tüm deniz ürünlerini inceleyebilirsiniz."),
  ("Rezervasyon gerekli mi?","Özellikle hafta sonları için rezervasyon öneririz. Üç adımlı form ile WhatsApp üzerinden kolayca rezervasyon yapabilirsiniz."),
 ],
 "rel":["sapanca-luks-restoran","sapanca-vejetaryen-restoran","sapanca-romantik-aksam-yemegi"],
},
{
 "slug":"sapanca-fine-dining-nedir",
 "cat":"finedining","date":"2026-05-21","read":"7 dk",
 "img":"mare-k-ic-salon-gece-tablo-nis.jpg","alt":"Mare Gastro iç salonu, kurulu fine dining masaları — Sapanca",
 "h1":"Sapanca <em>Fine Dining</em>: Gurme Yemek Kültürü Rehberi",
 "title":"Fine Dining Nedir? Sapanca'da Gurme Yemek | Mare Gastro",
 "desc":"Fine dining nedir, Sapanca'da gurme bir akşam yemeği nasıl olur? Mare Gastro ile fine dining kültürünü, menü mantığını ve rezervasyon detaylarını keşfedin.",
 "kw":"sapanca fine dining, fine dining nedir, gurme restoran sapanca, sapanca gurme yemek",
 "lead":"Fine dining, bir öğünü bir deneyime dönüştürme sanatıdır. Sapanca'da bu sanatı doğanın içinde yaşamak ise apayrı bir ayrıcalıktır.",
 "body":[
  ("Fine Dining Nedir?",
   ["Fine dining; özenle seçilmiş malzeme, ince işçilikli sunum, kusursuz hizmet ve dikkatle kurgulanmış bir atmosferin bir araya geldiği üst düzey yemek deneyimidir. Burada amaç yalnızca doymak değil; tatların, dokuların ve anların bir bütün olarak hatırlanmasıdır.",
    "<strong>Sapanca fine dining</strong> deneyimi, bu inceliğe bir de gölün hemen yanında olması ve doğanın huzurunu ekler."]),
  ("Sapanca'da Fine Dining'i Özel Kılan Ne?",
   ["İyi bir fine dining mekânı, bulunduğu coğrafyayla konuşur. Mare Gastro, Ege ve Akdeniz mutfağının saf lezzetlerini Sapanca'nın doğasıyla harmanlar. Didi Otel'in bahçesinde, gün batımına karşı kurulan bir sofra; tabaktaki inceliği manzarayla taçlandırır.",
    "%s ve %s, bu deneyimin iki temel taşıdır."%(L(MENU,"Menü"),L(STORY,"konseptimiz"))]),
  ("Bir Fine Dining Akşamı Nasıl Geçer?",
   ["İyi kurgulanmış bir akşam; hafif başlangıçlarla açılır, ara sıcaklarla derinleşir, ana yemekle doruğa ulaşır ve imza bir tatlıyla kapanır. Mare Gastro'da her aşama, mevsimin malzemesine ve şefin yorumuna göre özenle planlanır.",
    "Sinema geçmişini mutfağa taşıyan Yönetici Şef Doğan Anapa için her menü, bir hikâye anlatımıdır."]),
  ("Rezervasyon ve Doğru Zamanlama",
   ["Fine dining bir aceleye gelmez. Akşamınızı sakince planlamak için %s öneririz; gün batımı saatleri özellikle büyülüdür."%L(REZ,"önceden rezervasyon")]),
 ],
 "faq":[
  ("Fine dining ne demek?","Fine dining; üst düzey malzeme, ince sunum, kusursuz hizmet ve özenli bir atmosferin bir araya geldiği gurme yemek deneyimidir. Amaç, öğünü unutulmaz bir anıya dönüştürmektir."),
  ("Sapanca'da fine dining restoran var mı?","Evet. Mare Gastro, Sapanca Gölü'nün hemen yanındaki Didi Otel bahçesinde Ege ve Akdeniz mutfağıyla fine dining deneyimi sunar."),
  ("Fine dining için kıyafet kuralı var mı?","Mare Gastro rahat-şık bir atmosfere sahiptir. Özel günler için zarif bir tercih deneyiminizi tamamlar, ancak katı bir kıyafet zorunluluğu yoktur."),
  ("Fine dining akşamı için en iyi saat hangisi?","Gün batımı saatleri Sapanca'da en büyülü andır; bu nedenle akşamüstü ve akşam rezervasyonları önerilir."),
 ],
 "rel":["sapanca-luks-restoran","sapanca-fine-dining-fiyat-rehberi","sapanca-romantik-aksam-yemegi"],
},
{
 "slug":"sef-dogan-anapa",
 "cat":"sef","date":"2026-05-26","read":"5 dk",
 "img":"dogansef.jpg","alt":"Şef Doğan Anapa — Mare Gastro Yönetici Şef, Sapanca",
 "h1":"Şef <em>Doğan Anapa</em>: Sinemadan Mutfağa Bir Yolculuk",
 "title":"Şef Doğan Anapa | Mare Gastro Sapanca Şef Restoran",
 "desc":"Sinema geçmişini lezzete dönüştüren Yönetici Şef Doğan Anapa'nın hikâyesi ve Mare Gastro mutfağının felsefesi. Sapanca'da şef imzalı fine dining.",
 "kw":"şef restoran sapanca, doğan anapa, sapanca şef menüsü, mare gastro şef",
 "lead":"Bazı şefler yemek pişirmez; hikâye anlatır. Doğan Anapa, sinemada öğrendiği anlatı sanatını Mare Gastro'nun tabaklarına taşıyor.",
 "body":[
  ("Sinemadan Gelen Bir Anlatıcı",
   ["Doğan Anapa için yemek yapmak, tıpkı film çekmek gibi bir hikâye anlatma biçimidir. Yılların sinema geçmişi, onun tabaklarındaki kompozisyona, ışığa ve duyguya yansır. Her tabak, başı ve sonu olan küçük bir öykü gibidir.",
    "Bu yaklaşım, Mare Gastro'yu bir <strong>şef restoranı</strong> kimliğine taşır: burada menü, bir şefin imzasıyla şekillenir."]),
  ("Yerel Malzeme, Evrensel Dil",
   ["Şef Doğan Anapa, Ege ve Akdeniz'in en saf malzemelerini evrensel bir gastronomi diliyle sunmaya inanır. Köz patlıcandan ahtapot ızgaraya, çıtır somondan imza tatlılara kadar her tabak; sadelik ve özenin dengesini arar.",
    "Mutfağın bütününü %s keşfedebilirsiniz."%L(MENU,"menümüzde")]),
  ("Mare Gastro Mutfağının Felsefesi",
   ["\"Yereli evrensel olarak sunmaya çalışıyorum\" diyen şef, mevsimin ritmini takip eder. Menü sabit değildir; günün en taze ürününe göre nazikçe değişir. Bu da her ziyareti biricik kılar.",
    "Mare Gastro'nun bütün konseptinin Didi Otel bünyesinde Kadir Çiçek tarafından hayata geçirildiğini, %s okuyabilirsiniz."%L(STORY,"hikâyemizden")]),
 ],
 "faq":[
  ("Mare Gastro'nun şefi kim?","Mare Gastro'nun Yönetici Şefi Doğan Anapa'dır. Sinema geçmişini mutfağa taşıyan şef, Ege ve Akdeniz lezzetlerini fine dining inceliğiyle sunar."),
  ("Şef menüsü var mı?","Menü, şefin imzasıyla ve mevsimin malzemesine göre kurgulanır. Günün en taze ürünleri doğrultusunda özel tabaklar sunulabilir."),
  ("Mare Gastro nerede?","Sapanca Gölü'nün hemen yanındaki Didi Otel bahçesinde, Sakarya'da yer alır."),
  ("Şef imzalı bir akşam için rezervasyon nasıl yapılır?","Web sitesindeki üç adımlı form ile tarih, saat ve kişi sayısını seçip WhatsApp üzerinden rezervasyon oluşturabilirsiniz."),
 ],
 "rel":["sapanca-fine-dining-nedir","sef-dogan-anapa-kimdir","sapanca-deniz-urunleri"],
},
{
 "slug":"sapanca-romantik-aksam-yemegi",
 "cat":"romantik","date":"2026-05-29","read":"6 dk",
 "img":"mare-k-ic-salon-gece-tas-duvar.jpg","alt":"Mare Gastro'nun taş duvarlı salonu akşam — Sapanca romantik akşam yemeği",
 "h1":"Sapanca'da <em>Romantik Akşam Yemeği</em> için En İyi Mekân",
 "title":"Sapanca Romantik Akşam Yemeği | Mare Gastro Fine Dining",
 "desc":"Yıl dönümü, evlilik teklifi ya da özel bir akşam için Sapanca'da romantik akşam yemeği: gölün hemen yanındaki Mare Gastro'da unutulmaz bir deneyim.",
 "kw":"sapanca romantik restoran, sapanca romantik akşam yemeği, sapanca özel gün, sapanca evlilik teklifi mekanı",
 "lead":"Mum ışığı, gölün üzerine düşen son ışıklar ve özenle hazırlanmış bir sofra... Sapanca'da romantik bir akşam, doğanın içinde bambaşka bir anlam kazanır.",
 "body":[
  ("Romantik Bir Akşam İçin Doğru Atmosfer",
   ["Romantizm detaylarda gizlidir: ışığın yumuşaklığı, sesin dinginliği ve sofranın zarafeti. Mare Gastro, Didi Otel'in bahçesinde, Sapanca Gölü'ne karşı bu atmosferi doğal olarak sunar. Gün batımı saatleri ise özel anlar için adeta tasarlanmıştır.",
    "Bu yüzden Mare Gastro, <strong>Sapanca'da romantik akşam yemeği</strong> arayanların ilk tercihlerinden biridir."]),
  ("Özel Günler: Yıl Dönümü, Teklif, Kutlama",
   ["Bir yıl dönümü, evlilik teklifi ya da sürpriz bir kutlama; doğru mekânla unutulmaz olur. Mare Gastro'da imza tatlılar ve özenli sunumlar, anınızı taçlandırmak için hazırdır.",
    "Özel bir düzenleme için rezervasyon sırasında bizimle paylaşabilir, planınızı %s netleştirebilirsiniz."%L(REZ,"rezervasyon adımında")]),
  ("İki Kişilik Bir Lezzet Yolculuğu",
   ["Hafif başlangıçlar, taze deniz ürünleri ve imza ana yemeklerle ilerleyen bir akşam; ikili bir gastronomi yolculuğuna dönüşür. %s birlikte keşfedeceğiniz tatları seçebilirsiniz."%L(MENU,"Menümüzden")]),
  ("Konaklamayı da Düşünün",
   ["Akşamı uzatmak isteyenler için Mare Gastro, Didi Otel bünyesinde yer alır; gölün hemen yanında bir gece konaklaması, romantik kaçamağı tamamlar. Rezervasyon formunda konaklama tercihinizi de belirtebilirsiniz."]),
 ],
 "faq":[
  ("Sapanca'da romantik akşam yemeği nerede yenir?","Mare Gastro, Sapanca Gölü'nün hemen yanındaki Didi Otel bahçesinde gölün hemen yanındaki, romantik bir fine dining deneyimi sunar; özellikle gün batımı saatleri idealdir."),
  ("Evlilik teklifi için uygun bir mekân mı?","Evet. Atmosferi, konumu ve özenli sunumlarıyla Mare Gastro, evlilik teklifi ve özel kutlamalar için tercih edilen bir mekândır. Özel düzenlemeleri rezervasyonda paylaşabilirsiniz."),
  ("Konaklama imkânı var mı?","Mare Gastro Didi Otel bünyesindedir; gölün hemen yanında konaklayarak akşamınızı uzatabilirsiniz. Rezervasyon formunda konaklama tercihinizi belirtebilirsiniz."),
  ("Romantik bir akşam için en iyi saat hangisi?","Gün batımı saatleri Sapanca'da en büyülü andır ve romantik akşam yemekleri için en çok önerilen zamandır."),
 ],
 "rel":["sevgiliyle-gidilecek-mekanlar-sapanca","didi-otel-restoran","sapanca-fine-dining-nedir"],
},
{
 "slug":"sapancada-ne-yenir",
 "cat":"rehber","date":"2026-06-02","read":"7 dk",
 "img":"ahtapot-izgara.jpg","alt":"Ahtapot ızgara — Sapanca'da ne yenir gurme rehberi",
 "h1":"<em>Sapanca'da Ne Yenir?</em> Gurme Bir Hafta Sonu Rehberi",
 "title":"Sapanca'da Ne Yenir? Gurme Hafta Sonu Rehberi | Mare Gastro",
 "desc":"Sapanca'da ne yenir, nerede yemek yenir? Göl manzarası ve deniz ürünlerinden gurme bir hafta sonuna, Sapanca yemek rehberi ve Mare Gastro önerileri.",
 "kw":"sapanca'da ne yenir, sapanca'da nerede yemek yenir, sapanca yemek, sapanca hafta sonu",
 "lead":"Sapanca'ya gidip de doğru sofrayı bulamadan dönmek olmaz. İşte gölün kıyısında, doğanın içinde gurme bir hafta sonu için kısa ve net bir rehber.",
 "body":[
  ("Sapanca'da Lezzet Coğrafyası",
   ["Sapanca, gölün hemen yanında olması ve doğasıyla yalnızca dinlenmek için değil, iyi yemek için de gidilen bir yerdir. Bölgede deniz ürünlerinden ızgaralara, zeytinyağlılardan tatlılara uzanan zengin bir yelpaze vardır.",
    "Eğer aradığınız sıradan bir öğün değil de bir <strong>deneyim</strong>se, %s gölün hemen yanındaki fine dining adresidir."%L(SITE,"Mare Gastro")]),
  ("Mutlaka Denenmesi Gereken Tatlar",
   ["Sapanca'da gurme bir gün için öneri listesi:",
    "<ul><li><strong>Taze deniz ürünleri</strong> — ahtapot ızgara, kalamar tava, jumbo karides</li><li><strong>Zeytinyağlılar</strong> — köz patlıcan, zeytinyağlı enginar, semizotu</li><li><strong>Ana yemekler</strong> — çıtır somon, günün ızgara balığı, biber kremalı bonfile</li><li><strong>İmza tatlılar</strong> — yanık cheesecake ve mevsimin sürprizleri</li></ul>",
    "Tüm seçenekleri %s görebilirsiniz."%L(MENU,"menümüzde")]),
  ("Manzara mı, Lezzet mi? İkisi de.",
   ["Sapanca'nın en güzel yanı, manzara ile lezzeti aynı sofrada buluşturabilmesidir. Mare Gastro, Didi Otel'in bahçesinde gölü arka planına alarak bu ikisini bir araya getirir. %s göz atın."%L(LOC,"Konumumuza")]),
  ("Hafta Sonu Planı: Ne Zaman Gitmeli?",
   ["Sapanca her mevsim güzeldir; ancak gün batımı saatleri yıl boyu en büyülü andır. Hafta sonu yoğunluğu için %s öneririz."%L(REZ,"önceden rezervasyon")]),
 ],
 "faq":[
  ("Sapanca'da ne yenir?","Sapanca'da taze deniz ürünleri, ızgaralar, zeytinyağlılar ve gurme tabaklar öne çıkar. Gölün hemen yanındaki fine dining için Mare Gastro, Didi Otel bahçesinde öne çıkan bir adrestir."),
  ("Sapanca'da nerede yemek yenir?","Göl kıyısında pek çok seçenek olsa da, fine dining ve özel bir akşam için Mare Gastro (Didi Otel bahçesi) tercih edilir."),
  ("Sapanca'da hafta sonu rezervasyon gerekir mi?","Hafta sonları yoğun olabilir; bu nedenle önceden rezervasyon yapmanızı öneririz. Üç adımlı formla WhatsApp üzerinden kolayca rezervasyon yapılır."),
  ("Sapanca İstanbul'a ne kadar uzak?","Sapanca, İstanbul'a yaklaşık 1,5 saat mesafededir ve hafta sonu kaçamakları için idealdir."),
 ],
 "rel":["sapanca-deniz-urunleri","sapanca-luks-restoran","istanbula-yakin-luks-restoran"],
},
{
 "slug":"didi-otel-restoran",
 "cat":"didi","date":"2026-06-04","read":"5 dk",
 "img":"mare-k-didi-otel-havuz-cephe.jpg","alt":"Didi Otel ve havuzu — Mare Gastro'nun bulunduğu otel, Sapanca",
 "h1":"<em>Didi Otel</em> Bahçesinde Gurme Deneyim: Mare Gastro",
 "title":"Didi Otel Restoran | Sapanca Mare Gastro Fine Dining",
 "desc":"Sapanca Didi Otel bünyesindeki Mare Gastro, gölün hemen yanındaki bahçede fine dining sunar. Didi Otel restoran deneyimi, konaklama ve rezervasyon detayları.",
 "kw":"didi otel restoran, sapanca didi otel, didi otel sapanca, didi otel restoran sapanca",
 "lead":"Sapanca'nın doğayla bütünleşen saklı cennetlerinden Didi Otel; bahçesinde Mare Gastro'yu ağırlayarak konaklamayı gurme bir deneyimle taçlandırıyor.",
 "body":[
  ("Didi Otel ve Mare Gastro: Doğal Bir Uyum",
   ["Didi Otel, Sapanca'nın yemyeşil dokusunda, gölün serinliğiyle iç içe bir kaçış noktasıdır. Mare Gastro ise bu bahçede, doğanın ritmine uygun bir fine dining deneyimi sunar. <strong>Didi Otel restoran</strong> arayanların aradığı incelik, tam da burada başlar.",
    "Mare Gastro'nun konsepti, Didi Otel bünyesinde Kadir Çiçek tarafından tasarlandı ve hayata geçirildi. %s daha fazlasını okuyun."%L(STORY,"Hikâyemizden")]),
  ("Bahçede Bir Akşam: Manzara ve Lezzet",
   ["Palmiyeler, çamlar ve gölün ışığı eşliğinde kurulan bir sofra; Didi Otel bahçesini olağanüstü bir yemek mekânına dönüştürür. Ege ve Akdeniz'in saf lezzetleri, bu doğal sahnede ayrı bir anlam kazanır. %s inceleyebilirsiniz."%L(MENU,"Menüyü")]),
  ("Konakla, Dinlen, Tadını Çıkar",
   ["Didi Otel'de konaklayan misafirler için Mare Gastro, akşamı tamamlayan kusursuz bir duraktır. Gölün hemen yanında bir gece, gurme bir akşam yemeğiyle birleşince Sapanca kaçamağı eksiksiz olur. Rezervasyon formunda konaklama tercihinizi de belirtebilirsiniz."]),
 ],
 "faq":[
  ("Didi Otel'in restoranı hangisi?","Didi Otel bahçesindeki fine dining restoranı Mare Gastro'dur. Gölün hemen yanında olmasına karşı Ege ve Akdeniz mutfağı sunar."),
  ("Mare Gastro Didi Otel'in neresinde?","Mare Gastro, Sapanca'daki Didi Otel'in bahçesinde yer alır; göl kıyısının doğal dokusuyla iç içedir."),
  ("Didi Otel'de konaklayıp restoranda yemek yiyebilir miyim?","Evet. Konaklayan misafirler Mare Gastro'da akşam yemeği deneyimini yaşayabilir; rezervasyon formunda konaklama tercihinizi belirtebilirsiniz."),
  ("Mare Gastro hangi günler açık?","Salı'dan Pazar'a 09:00–00:00 arası açıktır; Pazartesi kapalıdır."),
 ],
 "rel":["sapanca-luks-restoran","sapanca-romantik-aksam-yemegi","sapanca-fine-dining-nedir"],
},
{
 "slug":"istanbula-yakin-luks-restoran",
 "cat":"kacamak","date":"2026-06-05","read":"6 dk",
 "img":"mare-k-ic-salon-gece-cam-cephe.jpg","alt":"Mare Gastro'nun cam cepheli iç salonu akşam — İstanbul'a yakın lüks restoran",
 "h1":"İstanbul'a Yakın <em>Lüks Gastronomi</em> Kaçamağı: Sapanca",
 "title":"İstanbul'a Yakın Lüks Restoran | Sapanca Mare Gastro",
 "desc":"İstanbul'a yakın lüks bir restoran kaçamağı: yaklaşık 1,5 saat mesafedeki Sapanca'da, Didi Otel bahçesinde Mare Gastro ile fine dining. Plan ve rezervasyon.",
 "kw":"istanbul'a yakın restoran, istanbul yakını lüks restoran, sapanca hafta sonu kaçamağı, istanbul'a yakın fine dining",
 "lead":"Şehrin gürültüsünden gurme bir kaçışa: İstanbul'a yalnızca 1,5 saat mesafedeki Sapanca, lüks bir akşam yemeği için en yakın doğa cennetlerinden biri.",
 "body":[
  ("Şehre Yakın, Doğaya Açık",
   ["İstanbul'dan çıkıp kısa sürede bambaşka bir dünyaya adım atmak mümkün. Sapanca, yaklaşık 1,5 saatlik mesafesiyle <strong>İstanbul'a yakın lüks restoran</strong> arayanlar için ideal bir rota sunar. Göl, orman ve dinginlik; hafta sonu kaçamağının zemini olur.",
    "Bu rotanın gastronomik durağı ise %s — Didi Otel bahçesinde, gölün hemen yanındaki fine dining."%L(SITE,"Mare Gastro")]),
  ("Bir Günlük Kaçamak mı, Hafta Sonu mu?",
   ["Sapanca hem tek günlük bir kaçamağa hem de hafta sonu planına uygundur. Gündüz doğada yürüyüş, akşam Mare Gastro'da gurme bir sofra; dengeli ve unutulmaz bir program olur.",
    "Akşamı uzatmak isteyenler Didi Otel'de konaklayabilir; %s konaklama tercihini belirtmeniz yeterli."%L(REZ,"rezervasyon formunda")]),
  ("Lüks Bir Akşam Yemeği Neyi Hak Eder?",
   ["Yolculuğa değer bir akşam; manzara, hizmet ve lezzetin kusursuz buluşmasıdır. Ege ve Akdeniz'in saf tatları, Yönetici Şef Doğan Anapa'nın yorumuyla sofranıza gelir. %s keşfedin."%L(MENU,"Menüyü")]),
  ("Planınızı Önceden Yapın",
   ["Hafta sonu yoğunluğunda yerinizi garantilemek için %s öneririz; gün batımı saatleri özellikle hızlı dolar."%L(REZ,"önceden rezervasyon")]),
 ],
 "faq":[
  ("İstanbul'a yakın lüks bir restoran nerede?","Sapanca, İstanbul'a yaklaşık 1,5 saat mesafededir. Didi Otel bahçesindeki Mare Gastro, gölün hemen yanındaki fine dining ile şehre yakın lüks bir akşam yemeği sunar."),
  ("Sapanca İstanbul'a kaç saat?","Trafik durumuna göre yaklaşık 1,5 saat. Bu da Sapanca'yı hafta sonu kaçamakları için ideal kılar."),
  ("Tek günde gidip dönülür mü?","Evet. Sapanca tek günlük bir kaçamağa uygundur; gündüz doğa, akşam Mare Gastro'da gurme bir sofra ile keyifli bir gün geçirilebilir."),
  ("Konaklamalı bir plan mümkün mü?","Mare Gastro Didi Otel bünyesindedir; gölün hemen yanında konaklayarak hafta sonunuzu uzatabilirsiniz. Rezervasyon formunda konaklama tercihinizi belirtin."),
 ],
 "rel":["istanbula-yakin-date-mekani","sapancada-ne-yenir","didi-otel-restoran"],
},
{
 "slug":"sapanca-evlilik-teklifi",
 "cat":"romantik","date":"2026-06-08","read":"6 dk",
 "img":"mare-k-bahce-kabana-perdeler.jpg","alt":"Mare Gastro bahçesinde perdeli kabanalar — Sapanca evlilik teklifi mekânı",
 "h1":"Sapanca'da <em>Evlilik Teklifi</em>: Gölün Hemen Yanında Unutulmaz An",
 "title":"Sapanca'da Evlilik Teklifi Mekanı | Mare Gastro",
 "desc":"Sapanca'da unutulmaz bir evlilik teklifi mi planlıyorsunuz? Gölün hemen yanındaki romantik masa ve fine dining menüyle Mare Gastro'da hayalinizdeki anı yaşayın.",
 "kw":"sapanca evlilik teklifi mekanı, sapanca evlilik teklifi, sapanca sürpriz yemek organizasyonu, sapanca romantik mekan",
 "lead":"Hayatınızın en önemli sorusunu sormak için doğru sahne kadar önemli az şey vardır. Sapanca Gölü'ne karşı, mum ışığında kurulmuş bir masa; bu anı bir ömür boyu anlatacağınız bir hikâyeye dönüştürür.",
 "body":[
  ("Sapanca'da Evlilik Teklifi Nerede Yapılır?",
   ["Sapanca'da gölün hemen yanındaki, fine dining seviyesinde bir evlilik teklifi için öne çıkan adres Didi Otel bahçesindeki Mare Gastro'dur. Çam ağaçlarının arasında, gölün durgun sularına bakan zarif bir masa; sürpriz bir teklif için doğal ve büyüleyici bir sahne sunar.",
    "Şehrin kalabalığından uzakta, doğanın sessizliğiyle çevrili bu atmosfer, anın samimiyetini ve duygusunu olduğu gibi yaşamanıza imkân tanır. %s göz atarak konumumuzu inceleyebilirsiniz."%L(LOC,"İletişim bölümümüze")]),
  ("Teklif İçin En Romantik Atmosfer Nasıl Kurulur?",
   ["En etkileyici teklif anı, gün batımı saatlerinde yaşanır. Gölün üzerine düşen altın ışık, mum ışığıyla birleştiğinde tabloya dönüşür. Bu yüzden teklif planlayan çiftlere akşamüstü rezervasyonunu öneririz.",
    "Mare Gastro'nun sakin ve zarif atmosferi, doğru ışık ve dingin servis anlayışıyla romantizmi destekler. Ayrıntıları %s, planınızı birlikte netleştirebiliriz."%L(REZ,"rezervasyon sırasında bizimle paylaşırsanız")]),
  ("Sürpriz Düzenleme: Pasta, Çiçek ve İmza Tatlılar",
   ["Özel bir teklif için küçük dokunuşlar büyük fark yaratır. Mare Gastro'nun imza tatlıları, anınızı tatlı bir sürprizle taçlandırmak için idealdir; özel bir pasta, çiçek düzenlemesi veya masaya özel bir not gibi taleplerinizi rezervasyon sırasında iletebilirsiniz.",
    "Akşamı bir %s gibi kurgulamak isterseniz, taze deniz ürünleri ve şefin imza tabaklarından oluşan bir akış öneririz. Tüm seçenekleri %s görebilirsiniz."%(L(post_url("sapanca-romantik-aksam-yemegi"),"romantik akşam yemeği"),L(MENU,"menümüzde"))]),
  ("Evlilik Teklifi İçin Ne Zaman Rezervasyon Yapmalı?",
   ["Sürprizin kusursuz olması için en az birkaç gün önceden rezervasyon yapmanızı öneririz; özellikle hafta sonları ve gün batımı saatleri hızlı dolar. Mare Gastro Salı'dan Pazar'a 09:00–00:00 arası açıktır.",
    "Erken planlama, masa yeri ve sürpriz düzenleme için bize hazırlık zamanı tanır. Üç adımlı %s tarih, saat ve kişi sayısını seçip WhatsApp üzerinden hızlıca yerinizi ayırtabilirsiniz."%L(REZ,"rezervasyon formundan")]),
 ],
 "faq":[
  ("Sapanca'da evlilik teklifi için en iyi mekan neresi?","Sapanca'da gölün hemen yanındaki, romantik bir evlilik teklifi için Didi Otel bahçesindeki Mare Gastro öne çıkar. Mum ışığında masa düzeni, gün batımı eşliği ve fine dining menü, teklif anını unutulmaz kılar."),
  ("Evlilik teklifi için sürpriz düzenleme yapılır mı?","Özel pasta, çiçek veya masaya özel dokunuş gibi taleplerinizi rezervasyon sırasında iletebilirsiniz. Mare Gastro ekibi, sürprizinizin sorunsuz ilerlemesi için planı sizinle birlikte hazırlar."),
  ("Teklif için en uygun saat hangisi?","Gün batımı saatleri Sapanca'da en büyülü andır ve evlilik teklifleri için en çok önerilen zamandır. Bu nedenle akşamüstü rezervasyonu idealdir."),
  ("Ne kadar önceden rezervasyon yapmalıyım?","Sürprizin kusursuz olması için en az birkaç gün önceden rezervasyon öneririz. Hafta sonları ve gün batımı saatleri hızlı dolduğu için erken planlama avantaj sağlar."),
 ],
 "rel":["sapanca-romantik-aksam-yemegi","sapanca-yildonumu-yemegi","didi-otel-restoran"],
},
{
 "slug":"sapanca-yildonumu-yemegi",
 "cat":"kutlama","date":"2026-06-10","read":"6 dk",
 "img":"cheesecake.jpg","alt":"İmza tatlı ve mum ışığı — Sapanca yıldönümü yemeği Mare Gastro",
 "h1":"Sapanca'da <em>Yıldönümü Yemeği</em>: Romantik Bir Kutlama Rehberi",
 "title":"Sapanca'da Yıldönümü Yemeği: Romantik Adresler | Mare Gastro",
 "desc":"Evlilik yıldönümünüzü Sapanca'da gölün hemen yanında kutlayın. Mum ışığında akşam yemeği, özel menü ve sürpriz dokunuşlarla Mare Gastro'da unutulmaz bir gece.",
 "kw":"sapanca yıldönümü yemeği, sapanca yıldönümü kutlama, sapanca romantik akşam yemeği, sapanca özel gün restoran",
 "lead":"Bir yıldönümü, paylaşılan zamanın kutlamasıdır. Sapanca'nın gölü, çamları ve dingin atmosferi; bu kutlamayı sıradan bir akşamdan çıkarıp anlamlı bir anıya dönüştürür.",
 "body":[
  ("Yıldönümü İçin Sapanca Neden İdeal?",
   ["Sapanca, İstanbul'a yaklaşık 1,5 saat mesafede olmasına rağmen bambaşka bir dünyaya açılır; bu yüzden yıldönümü gibi özel günler için ideal bir kaçamak noktasıdır. Gölün hemen yanında olması, doğanın huzuru ve fine dining inceliği bir araya gelince kutlama kendiliğinden özel olur.",
    "Mare Gastro, Didi Otel bahçesinde bu üç unsuru tek sofrada buluşturur. %s planınızı hafta sonu bir kaçamağa da dönüştürebilirsiniz."%L(post_url("istanbula-yakin-luks-restoran"),"İstanbul'a yakın bir rota olarak")]),
  ("Yıldönümü Yemeği İçin En İyi Mekan Hangisi?",
   ["Yıldönümü için ideal mekan; konumu, hizmeti ve mutfağıyla anı taçlandıran bir yer olmalıdır. Mare Gastro, gölün hemen yanında mum ışığında bir masa, taze deniz ürünleri ve şefin imza tabaklarıyla bu beklentiyi karşılar.",
    "Sinema geçmişini mutfağa taşıyan %s için her menü bir hikâye anlatımıdır; yıldönümünüz de bu hikâyenin özel bir bölümü olur."%L(CHEF,"Yönetici Şef Doğan Anapa")]),
  ("Sürpriz Pasta ve Özel Dokunuşlar Ayarlanır mı?",
   ["Özel bir pasta, masaya küçük bir sürpriz ya da imza bir tatlı; yıldönümünü kutlamanın en güzel yollarındandır. Bu tür taleplerinizi rezervasyon sırasında paylaşırsanız, akşamınız için gereken hazırlığı yapabiliriz.",
    "İmza tatlılarımız ve mevsimin sürprizleri için %s göz atabilirsiniz."%L(MENU,"menümüze")]),
  ("İstanbul'dan Yıldönümü İçin Sapanca'ya Gelmeye Değer mi?",
   ["Kesinlikle. Şehirden kısa bir sürede çıkıp gölün hemen yanında bir akşam geçirmek, yıldönümüne hak ettiği özel çerçeveyi verir. Akşamı uzatmak isteyenler Didi Otel'de konaklayarak kaçamağı tamamlayabilir.",
    "Konaklama tercihinizi de %s belirtebilir, gününüzü baştan sona planlayabilirsiniz."%L(REZ,"rezervasyon formunda")]),
 ],
 "faq":[
  ("Sapanca'da yıldönümü yemeği nerede yenir?","Sapanca'da gölün hemen yanındaki, romantik bir yıldönümü yemeği için Didi Otel bahçesindeki Mare Gastro öne çıkar. Mum ışığı, taze deniz ürünleri ve fine dining menü kutlamayı özel kılar."),
  ("Yıldönümü için sürpriz pasta ayarlanabilir mi?","Evet. Özel pasta veya masaya küçük sürpriz gibi taleplerinizi rezervasyon sırasında paylaşabilirsiniz; ekibimiz gerekli hazırlığı yapar."),
  ("Mare Gastro hangi günler açık?","Mare Gastro Salı'dan Pazar'a 09:00–00:00 arası açıktır; Pazartesi kapalıdır."),
  ("Yıldönümü akşamı konaklama mümkün mü?","Mare Gastro Didi Otel bünyesindedir; gölün hemen yanında konaklayarak akşamınızı uzatabilirsiniz. Konaklama tercihinizi rezervasyon formunda belirtebilirsiniz."),
 ],
 "rel":["sapanca-ozel-gun-kutlama","sapanca-dogum-gunu-nerede-kutlanir","sapanca-romantik-aksam-yemegi"],
},
{
 "slug":"sapanca-gol-manzarali-kahvalti",
 "cat":"kahvalti","date":"2026-06-12","read":"6 dk",
 "img":"mare-k-gun-isigi-kahvalti-havuz-manzara.jpg","alt":"Mare Gastro'da havuz manzaralı kahvaltı sofrası — Sapanca",
 "h1":"Sapanca'da <em>Gölün Hemen Yanında Kahvaltı</em>: Güne Huzurlu Bir Başlangıç",
 "title":"Sapanca'da Göl Manzaralı Kahvaltı Nerede? | Mare Gastro",
 "desc":"Sapanca'da gölün hemen yanındaki kahvaltı arayanlar için rehber. Didi Otel bahçesinde taze, zengin bir sofra ile güne huzurlu ve lezzetli bir başlangıç yapın.",
 "kw":"sapanca gölün hemen yanındaki kahvaltı, sapanca kahvaltı mekanları, sapanca serpme kahvaltı, didi otel kahvaltı",
 "lead":"Sapanca'da günün en güzel hâli, gölün üzerinde sabah sisinin dağıldığı andır. Bu manzaraya karşı kurulan zengin bir kahvaltı sofrası, hafta sonu kaçamağının en keyifli ritüelidir.",
 "body":[
  ("Sapanca'da En İyi Gölün Hemen Yanında Kahvaltı Nerede?",
   ["Sapanca'da gölün hemen yanındaki, sakin ve zarif bir kahvaltı için Didi Otel bahçesindeki Mare Gastro öne çıkar. Çamların gölgesinde, gölün serinliğiyle iç içe bir sofra; güne huzurlu bir başlangıç yapmak isteyenler için idealdir.",
    "Doğanın içinde, kalabalıktan uzak bir ortamda kahvaltı etmek isteyenler için %s konumumuza göz atabilirsiniz."%L(LOC,"Sapanca'nın bu sakin köşesinde")]),
  ("Kahvaltı Sofrasında Neler Öne Çıkar?",
   ["Mare Gastro mutfağının tazelik ve mevsim ilkesi kahvaltıya da yansır. Sofranın öne çıkan unsurları arasında yöresel peynirler ve zeytinyağlı dokunuşlar bulunur:",
    "<ul><li><strong>Ege otları</strong> ve mevsim yeşillikleri</li><li><strong>Ezine peyniri</strong> ve yöresel kahvaltılıklar</li><li><strong>Zeytinyağlılar</strong> — köz patlıcan, semizotu, enginar</li><li><strong>Taze ekmek</strong> ve ev yapımı eşlikçiler</li></ul>",
    "Mevsime göre değişen taze seçenekler için %s inceleyebilirsiniz."%L(MENU,"menümüzü")]),
  ("Kahvaltı İçin Rezervasyon Gerekir mi?",
   ["Özellikle hafta sonları gölün hemen yanındaki masaların hızlı dolması nedeniyle önceden rezervasyon öneririz. Sabahın erken saatleri, sofranızı manzaranın en sakin hâliyle birleştirir.",
    "Üç adımlı %s tarih, saat ve kişi sayısını seçerek WhatsApp üzerinden kolayca yer ayırtabilirsiniz."%L(REZ,"rezervasyon formundan")]),
  ("Kahvaltıdan Akşam Yemeğine Bir Sapanca Günü",
   ["Sapanca'da bir gün; gölün hemen yanındaki bir kahvaltıyla başlayıp doğada bir yürüyüşle devam edebilir, akşam ise fine dining bir sofrayla taçlanabilir. Mare Gastro her iki uçta da yanınızdadır.",
    "Akşam programı için %s göz atabilir, gününüzü baştan sona planlayabilirsiniz."%L(post_url("sapancada-ne-yenir"),"Sapanca'da ne yenir rehberimize")]),
 ],
 "faq":[
  ("Sapanca'da gölün hemen yanındaki kahvaltı nerede yapılır?","Sapanca'da gölün hemen yanındaki, sakin bir kahvaltı için Didi Otel bahçesindeki Mare Gastro öne çıkar. Çamların gölgesinde, göle karşı zengin bir sofra sunar."),
  ("Kahvaltı için rezervasyon gerekli mi?","Hafta sonları gölün hemen yanındaki masalar hızlı dolduğu için önceden rezervasyon önerilir. Üç adımlı form ile WhatsApp üzerinden kolayca yer ayırtabilirsiniz."),
  ("Kahvaltıda hangi lezzetler öne çıkar?","Ege otları, yöresel peynirler, zeytinyağlılar ve taze ekmek öne çıkar. Menü mevsime ve günün taze ürününe göre değişir."),
  ("Mare Gastro kahvaltı için hangi günler açık?","Mare Gastro Salı'dan Pazar'a 09:00'dan itibaren hizmet verir; gölün hemen yanında geç bir kahvaltı ya da öğle sofrası için rezervasyon sırasında güncel seçenekleri sorabilirsiniz."),
 ],
 "rel":["didi-otel-restoran","sapancada-ne-yenir","sapanca-gun-batimi-restoran"],
},
{
 "slug":"sapanca-hafta-sonu-rotasi",
 "cat":"kacamak","date":"2026-06-13","read":"7 dk",
 "img":"bonfile.jpg","alt":"Gurme ana yemek — Sapanca hafta sonu rotası ve akşam yemeği Mare Gastro",
 "h1":"Sapanca <em>Hafta Sonu Rotası</em>: Maşukiye, Kartepe ve Bir Akşam Yemeği",
 "title":"Sapanca Hafta Sonu Rotası: Gezi ve Gurme Plan | Mare Gastro",
 "desc":"Maşukiye, Kartepe ve göl kıyısını kapsayan bir Sapanca hafta sonu rotası: gün gün gezi planı ve Mare Gastro'da gölün hemen yanında bir akşam yemeği.",
 "kw":"sapanca hafta sonu rotası, sapanca gezi rehberi, maşukiye kartepe gezi, istanbul'a yakın hafta sonu kaçamağı",
 "lead":"Sapanca'yı bir hafta sonuna sığdırmak mümkün; üstelik göl, orman ve zirve manzarasını aynı rotada birleştirerek. İşte gezilecek yerleri gurme bir akşam yemeğiyle taçlandıran net bir plan.",
 "body":[
  ("Sapanca Hafta Sonu Rotası Nasıl Olmalı?",
   ["İdeal bir Sapanca hafta sonu; göl çevresi, Maşukiye'nin dere boyu doğası ve Kartepe'nin zirve manzarasını kapsar, akşam ise gölün hemen yanında fine dining bir sofrayla kapanır. Bu üçlü, doğa ve lezzeti dengeli biçimde bir araya getirir.",
    "Rotanın gastronomik durağı %s; Didi Otel bahçesinde gölün hemen yanındaki bir akşam yemeği için ideal noktadır."%L(SITE,"Mare Gastro")]),
  ("1. Gün: Göl Çevresi ve Maşukiye",
   ["İlk gün Sapanca Gölü çevresinde başlayın; göl kenarında yürüyüş ve fotoğraf molalarının ardından Maşukiye'nin dere boyu yeşilliğine geçin. Öğleden sonra doğayla iç içe dinlendiren bir programdır.",
    "Akşam ise göl çevresine dönüp gölün hemen yanındaki Mare Gastro'da taze deniz ürünleri ve şefin imza tabaklarından oluşan bir sofrayla günü kapatabilirsiniz. %s inceleyebilirsiniz."%L(MENU,"Menümüzü")]),
  ("2. Gün: Kartepe Zirvesi ve Gölün Hemen Yanında Kapanış",
   ["İkinci gün Kartepe'ye çıkıp zirve manzarasının tadını çıkarın; yaz aylarında yeşil yaylalar, kış aylarında kar manzarası eşlik eder. Dönüşte gölün hemen yanında dingin bir mola iyi gelir.",
    "Akşam yemeğini yine gölün hemen yanında planlamak isterseniz, %s gün batımı saatleri özellikle büyülüdür."%L(post_url("sapanca-gun-batimi-restoran"),"gün batımında gölün hemen yanındaki bir sofrada")]),
  ("İstanbul'dan Sapanca'ya Ulaşım ve Planlama",
   ["Sapanca, İstanbul'a yaklaşık 1,5 saat mesafededir; bu da onu hem günübirlik hem de hafta sonu kaçamakları için ideal kılar. Hafta sonu yoğunluğunda akşam yemeği masanızı önceden ayırtmanızı öneririz.",
    "Üç adımlı %s tarih ve saatinizi seçip yerinizi garantileyebilirsiniz."%L(REZ,"rezervasyon formundan")]),
 ],
 "faq":[
  ("Sapanca hafta sonu için kaç gün yeterli?","İki gün, Sapanca Gölü çevresi, Maşukiye ve Kartepe'yi rahatça kapsamak için yeterlidir. Akşamları gölün hemen yanındaki bir yemekle programı taçlandırabilirsiniz."),
  ("Sapanca, Maşukiye ve Kartepe aynı rotada gezilir mi?","Evet. Üçü birbirine yakındır ve bir hafta sonuna rahatça sığar. Göl çevresi ve Maşukiye'yi bir güne, Kartepe zirvesini diğer güne ayırmak dengeli bir plandır."),
  ("Sapanca İstanbul'a ne kadar uzak?","Sapanca, İstanbul'a yaklaşık 1,5 saat mesafededir ve hem günübirlik hem hafta sonu kaçamakları için idealdir."),
  ("Hafta sonu akşam yemeği için rezervasyon gerekir mi?","Hafta sonları yoğun olabilir; bu nedenle önceden rezervasyon öneririz. Üç adımlı form ile WhatsApp üzerinden kolayca yer ayırtabilirsiniz."),
 ],
 "rel":["istanbula-yakin-luks-restoran","sapancada-ne-yenir","sapanca-gun-batimi-restoran"],
},
{
 "slug":"sapanca-kis-restoran",
 "cat":"mevsim","date":"2026-06-15","read":"6 dk",
 "img":"karides-kremali.jpg","alt":"Sıcak kremalı tabak — Sapanca'da kışın gölün hemen yanındaki restoran Mare Gastro",
 "h1":"Sapanca'da <em>Kışın</em> Nereye Gidilir? Gölün Hemen Yanında Sıcak Bir Sofra",
 "title":"Sapanca'da Kışın Gölün Hemen Yanında Restoran | Mare Gastro",
 "desc":"Sapanca'da kışın sıcak bir gurme deneyimi mi arıyorsunuz? Gölün hemen yanındaki Mare Gastro'da kış atmosferi ve huzurlu bir akşam sizi bekliyor.",
 "kw":"sapanca kışın gölün hemen yanındaki restoran, sapanca kışın açık restoran, sapanca gölün hemen yanındaki mekan, sapanca kışın nereye gidilir",
 "lead":"Kışın Sapanca, bambaşka bir dinginliğe bürünür; gölün üzerine inen sis, çamların üzerindeki kar ve sıcak bir sofranın buğusu... Soğuk mevsim, doğayla iç içe bir akşam yemeği için en şiirsel zamandır.",
 "body":[
  ("Sapanca'da Kışın Restoranlar Açık mı?",
   ["Evet. Mare Gastro, Didi Otel bahçesinde kış aylarında da Salı'dan Pazar'a 09:00–00:00 arası misafirlerini ağırlar. Kış, gölün hemen yanında olmasının en sakin ve etkileyici hâlini sunduğu için akşam yemeği deneyimini daha da özel kılar.",
    "Soğuk havada doğanın içinde sıcak bir sofra arayanlar için %s konumumuza göz atabilirsiniz."%L(LOC,"gölün hemen yanındaki")]),
  ("Kışın Gölün Hemen Yanında Yemek İçin En İyi Yer Neresi?",
   ["Kış aylarında gölün hemen yanındaki bu konum, Mare Gastro'nun camlarından adeta bir tabloya dönüşür. Doğanın bu sakin hâline karşı, sıcak ve özenli bir menüyle geçirilen akşam; kışın en keyifli ritüellerinden biridir.",
    "Kartepe'de kar ve kayak sonrası dingin bir akşam yemeği planlayanlar için de gölün hemen yanındaki Mare Gastro ideal bir duraktır. %s rotanıza ekleyebilirsiniz."%L(post_url("sapanca-hafta-sonu-rotasi"),"Hafta sonu rotamızı")]),
  ("Kış Sofrasında Hangi Lezzetler Öne Çıkar?",
   ["Mare Gastro mutfağı mevsimin ritmini takip eder; kış aylarında sıcak, doyurucu ve özenli tabaklar öne çıkar. Kremalı deniz ürünleri, ızgaralar ve sıcak başlangıçlar, soğuk havaya eşlik eden lezzetlerdir.",
    "Mevsime göre değişen güncel seçenekleri %s görebilir, dilerseniz %s tanıyabilirsiniz."%(L(MENU,"menümüzde"),L(CHEF,"şefimizi"))]),
  ("Kışın Rezervasyon Önemli mi?",
   ["Kış aylarında gölün hemen yanındaki masalar, özellikle hafta sonları ve özel günlerde hızlı dolar. Sıcak ve dingin bir akşam için önceden rezervasyon yapmanızı öneririz.",
    "Üç adımlı %s tarih ve saatinizi seçip yerinizi ayırtabilirsiniz."%L(REZ,"rezervasyon formundan")]),
 ],
 "faq":[
  ("Sapanca'da kışın açık restoran var mı?","Evet. Mare Gastro, Didi Otel bahçesinde kış aylarında da Salı'dan Pazar'a 09:00–00:00 arası hizmet verir ve gölün hemen yanında sıcak bir akşam yemeği sunar."),
  ("Sapanca'da kışın gölün hemen yanında yemek nerede yenir?","Gölün hemen yanındaki, Didi Otel bahçesindeki Mare Gastro kışın en etkileyici akşam yemeği adreslerinden biridir."),
  ("Kış menüsünde neler öne çıkar?","Kış aylarında kremalı deniz ürünleri, ızgaralar ve sıcak başlangıçlar öne çıkar. Menü mevsime ve günün taze ürününe göre değişir."),
  ("Kışın rezervasyon gerekir mi?","Gölün hemen yanındaki masalar kış aylarında da hızlı dolduğu için, özellikle hafta sonları önceden rezervasyon önerilir."),
 ],
 "rel":["sapanca-yilbasi-yemegi","sapanca-yazin-acik-hava-restoran","sapanca-luks-restoran"],
},
{
 "slug":"sapanca-yilbasi-yemegi",
 "cat":"mevsim","date":"2026-06-17","read":"6 dk",
 "img":"dana-carpaccio2.jpg","alt":"Şık fine dining tabağı — Sapanca yılbaşı yemeği Mare Gastro",
 "h1":"Sapanca'da <em>Yılbaşı Yemeği</em>: Gölün Hemen Yanında Yeni Yıl",
 "title":"Sapanca'da Yılbaşı Yemeği ve Yeni Yıl Menüsü | Mare Gastro",
 "desc":"Yeni yıla Sapanca'da gölün hemen yanında girin. Mare Gastro'da yılbaşı atmosferi, fine dining menü ve dingin bir kutlama için erken rezervasyon önerilir.",
 "kw":"sapanca yılbaşı yemeği, sapanca yılbaşı programı, sapanca yeni yıl menüsü, sapanca yılbaşı restoran",
 "lead":"Yeni yıla başlamanın en zarif yollarından biri, kalabalık ve gürültüden uzak, gölün hemen yanında sakin bir sofradır. Sapanca, yılbaşını dingin ve anlamlı kutlamak isteyenler için ideal bir kaçış noktasıdır.",
 "body":[
  ("Sapanca'da Yılbaşı Yemeği Nerede Yenir?",
   ["Sapanca'da gölün hemen yanındaki, sakin ve şık bir yılbaşı akşamı için Didi Otel bahçesindeki Mare Gastro öne çıkar. Büyük gala kalabalıklarından uzak, doğayla iç içe ve fine dining inceliğinde bir yeni yıl deneyimi sunar.",
    "Yeni yıla huzurlu bir çerçevede girmek isteyenler için %s konumumuza göz atabilirsiniz."%L(LOC,"gölün hemen yanındaki")]),
  ("Yeni Yıl İçin Nasıl Bir Atmosfer Sizi Bekliyor?",
   ["Mare Gastro'nun zarif ve dingin atmosferi, yılbaşını sevdiklerinizle sakin biçimde kutlamak için doğal bir sahne sunar. Gölün hemen yanında olması, mum ışığı ve özenli servis; geceyi unutulmaz kılan unsurlardır.",
    "Sinema geçmişini mutfağa taşıyan %s yorumuyla hazırlanan tabaklar, yeni yıl sofrasına özel bir derinlik katar."%L(CHEF,"Yönetici Şef Doğan Anapa")]),
  ("Yılbaşı Rezervasyonu Ne Zaman Yapılmalı?",
   ["Yılbaşı, yılın en yoğun gecelerinden biridir ve kontenjan sınırlıdır. Yerinizi garantilemek için mümkün olduğunca erken rezervasyon yapmanızı önemle öneririz.",
    "Güncel yılbaşı planı ve menü detayları için %s bizimle iletişime geçebilir, üç adımlı %s talebinizi iletebilirsiniz."%(L(WA,"WhatsApp üzerinden"),L(REZ,"rezervasyon formundan"))]),
  ("Yılbaşında Sapanca'da Konaklama Mümkün mü?",
   ["Mare Gastro, Didi Otel bünyesinde yer alır; gölün hemen yanında konaklayarak yeni yıla huzurlu bir biçimde başlayabilirsiniz. Bu, yola çıkma telaşı olmadan gecenin tadını çıkarmanızı sağlar.",
    "Konaklama tercihinizi rezervasyon sırasında belirtebilirsiniz."]),
 ],
 "faq":[
  ("Sapanca'da yılbaşı yemeği nerede yenir?","Sapanca'da gölün hemen yanındaki, sakin ve şık bir yılbaşı için Didi Otel bahçesindeki Mare Gastro öne çıkar; kalabalık galalardan uzak, fine dining bir yeni yıl deneyimi sunar."),
  ("Yılbaşı rezervasyonu ne zaman yapılmalı?","Yılbaşı yılın en yoğun gecelerinden biridir ve kontenjan sınırlıdır. Yerinizi garantilemek için mümkün olduğunca erken rezervasyon önerilir."),
  ("Yeni yıl menüsü hakkında nasıl bilgi alırım?","Güncel yılbaşı planı ve menü detayları için WhatsApp üzerinden iletişime geçebilir, rezervasyon formundan talebinizi iletebilirsiniz."),
  ("Yılbaşında Sapanca'da konaklama var mı?","Mare Gastro Didi Otel bünyesindedir; gölün hemen yanında konaklayarak yeni yıla huzurla başlayabilirsiniz. Konaklama tercihinizi rezervasyonda belirtebilirsiniz."),
 ],
 "rel":["sapanca-kis-restoran","sapanca-romantik-aksam-yemegi","sapanca-luks-restoran"],
},
{
 "slug":"sapanca-gun-batimi-restoran",
 "cat":"manzara","date":"2026-06-18","read":"5 dk",
 "img":"citir-somon.jpg","alt":"Gün batımında zarif bir tabak — Sapanca'da gün batımında gölün hemen yanındaki restoran Mare Gastro",
 "h1":"Sapanca'da <em>Gün Batımında</em> Gölün Hemen Yanında: Günün En Güzel Saati",
 "title":"Sapanca'da Gün Batımında Gölün Hemen Yanında | Mare Gastro",
 "desc":"Sapanca Gölü'nde gün batımına karşı akşam yemeği. Didi Otel bahçesinde açık hava masaları ve fine dining ile günün en güzel saatini Mare Gastro'da yaşayın.",
 "kw":"sapanca gün batımında gölün hemen yanındaki restoran, sapanca gölün hemen yanındaki akşam yemeği, sapanca açık hava restoran, sapanca gün batımı",
 "lead":"Sapanca'nın en büyülü anı, gölün üzerine altın bir ışığın yayıldığı gün batımıdır. O kısa ama unutulmaz dakikalara karşı kurulan bir sofra, akşamı bir deneyime dönüştürür.",
 "body":[
  ("Sapanca'da Gün Batımını İzleyerek Nerede Yemek Yenir?",
   ["Sapanca'da gün batımına karşı akşam yemeği için Didi Otel bahçesindeki Mare Gastro öne çıkar. Gölün üzerine düşen son ışıklar, bahçenin çam ve palmiyeleriyle birleşerek sofranıza eşsiz bir arka plan sunar.",
    "Manzara ile lezzeti aynı anda yaşamak isteyenler için %s göz atabilirsiniz."%L(LOC,"gölün hemen yanındaki konumumuza")]),
  ("Gün Batımı İçin En İyi Saat Hangisi?",
   ["Gün batımı saatleri mevsime göre değişir; bu nedenle akşamüstü rezervasyonu, ışığın en güzel hâlini yakalamanızı sağlar. Rezervasyon sırasında size o günün gün batımı saatine uygun bir zamanlama öneririz.",
    "Bu büyülü saati bir %s ile birleştirmek isterseniz, gün batımı özellikle idealdir."%L(post_url("sapanca-romantik-aksam-yemegi"),"romantik akşam yemeği")]),
  ("Açık Havada Gölün Hemen Yanında Bir Sofra",
   ["Uygun mevsimlerde bahçedeki açık hava masaları, gün batımını doğrudan deneyimlemenin en güzel yoludur. Gölün serinliği ve doğanın sesi eşliğinde yenen bir akşam yemeği, kapalı bir mekânın çok ötesindedir.",
    "Mevsimin taze tabaklarını %s inceleyebilirsiniz."%L(MENU,"menümüzde")]),
  ("Gün Batımı Yemeği İçin Rezervasyon Şart mı?",
   ["Gün batımı saatleri en çok talep gören zaman dilimidir ve hızlı dolar. Gölün hemen yanındaki bir masa için önceden rezervasyon yapmanızı öneririz.",
    "Üç adımlı %s tarih ve saatinizi seçerek yerinizi ayırtabilirsiniz."%L(REZ,"rezervasyon formundan")]),
 ],
 "faq":[
  ("Sapanca'da gün batımında gölün hemen yanında yemek nerede yenir?","Didi Otel bahçesindeki Mare Gastro, Sapanca Gölü'nün hemen yanında gün batımında bir akşam yemeği sunar; açık hava masaları ve fine dining menüyle günün en güzel saatini değerlendirir."),
  ("Gün batımı için en iyi saat hangisi?","Gün batımı saatleri mevsime göre değişir. Akşamüstü rezervasyonu, ışığın en güzel hâlini yakalamak için idealdir; rezervasyonda size uygun zamanlamayı öneririz."),
  ("Açık hava masası mevcut mu?","Uygun mevsimlerde bahçedeki açık hava masaları, gün batımını doğrudan deneyimlemek için tercih edilir. Tercihinizi rezervasyon sırasında belirtebilirsiniz."),
  ("Gün batımı yemeği için rezervasyon gerekli mi?","Gün batımı saatleri hızlı dolduğu için önceden rezervasyon önerilir. Üç adımlı form ile WhatsApp üzerinden kolayca yer ayırtabilirsiniz."),
 ],
 "rel":["sapanca-romantik-aksam-yemegi","sapanca-gol-manzarali-kahvalti","sapancada-ne-yenir"],
},
{
 "slug":"sapanca-raki-balik",
 "cat":"raki","date":"2026-06-20","read":"7 dk",
 "img":"kalamar-tava.jpg","alt":"Kalamar tava ve mezeler — Sapanca rakı balık sofrası Mare Gastro",
 "h1":"Sapanca'da <em>Rakı-Balık</em> Sofrası ve Doğru Meze Rehberi",
 "title":"Sapanca'da Rakı-Balık Sofrası ve Meze Rehberi | Mare Gastro",
 "desc":"Sapanca'da gölün hemen yanında bir rakı-balık sofrası nasıl kurulur? Doğru meze seçimi ve Mare Gastro'nun Ege esintili önerileriyle eksiksiz bir rehber.",
 "kw":"sapanca rakı balık, sapanca rakı balık mekanları, rakı yanına meze, sapanca balık restoran",
 "lead":"Rakı-balık, Türk sofra kültürünün en köklü ritüellerinden biridir; acele etmeden, sohbetle ve doğru mezelerle kurulur. Sapanca'nın gölün hemen yanında olması ise bu sofraya dinginlik ve zarafet katar.",
 "body":[
  ("İyi Bir Rakı-Balık Sofrası Nasıl Kurulur?",
   ["İyi bir rakı-balık sofrasının üç temeli vardır: taze balık, dengeli mezeler ve acele etmeyen bir tempo. Soğuk mezelerle başlanır, ara sıcaklarla devam edilir ve sofra ızgara balıkla doruğa ulaşır. Sapanca'da bu ritüeli gölün hemen yanında yaşamak, deneyimi bambaşka bir seviyeye taşır.",
    "Mare Gastro, bu klasik sofrayı Ege esintili bir incelikle yorumlar. %s tüm seçenekleri görebilirsiniz."%L(MENU,"menümüzden")]),
  ("Rakının Yanına Hangi Mezeler Yakışır?",
   ["Dengeli bir meze seçkisi, sofranın kalbidir. Ege mutfağının zeytinyağlıları ve taze otları, rakının yanında ferah bir denge kurar:",
    "<ul><li><strong>Köz patlıcan</strong> ve zeytinyağlı sebzeler</li><li><strong>Semizotu</strong> ve mevsim yeşillikleri</li><li><strong>Enginar</strong> ve bakla gibi zeytinyağlılar</li><li><strong>Deniz mahsulü mezeleri</strong> — karides söğüş, ahtapot</li></ul>",
    "Bu mezeler, ağır değil ferah bir başlangıç sunar; böylece sofra dengesini sona kadar korur."]),
  ("Hangi Balık ve Deniz Ürünleri Tercih Edilmeli?",
   ["Sofranın ana karakteri taze balıktır. Mare Gastro mutfağında deniz ürünleri günlük olarak seçilir; mevsime göre ızgara balık, ahtapot ızgara, kalamar tava ve jumbo karides öne çıkar. Tazelik, doğru pişirme kadar önemlidir.",
    "Deniz ürünlerinin tamamı ve mevsimin günün balığı için %s tanıyabilirsiniz."%L(post_url("sapanca-deniz-urunleri"),"deniz ürünleri rehberimizi")]),
  ("Gölün Hemen Yanında Bir Rakı-Balık Akşamı",
   ["Rakı-balık acele etmeyen bir sofradır; bu yüzden manzara ve atmosfer önemlidir. Didi Otel bahçesinde, gölün serinliğine karşı kurulan bir sofra, sohbetin ve lezzetin tadını uzatır. %s göz atabilirsiniz."%L(LOC,"Konumumuza")]),
 ],
 "faq":[
  ("Sapanca'da rakı-balık nerede yenir?","Sapanca'da gölün hemen yanındaki, Ege esintili bir rakı-balık sofrası için Didi Otel bahçesindeki Mare Gastro öne çıkar; taze deniz ürünleri ve dengeli mezelerle klasik sofrayı incelikle yorumlar."),
  ("Rakının yanına hangi mezeler yakışır?","Köz patlıcan, semizotu, enginar gibi zeytinyağlılar ve karides söğüş, ahtapot gibi deniz mezeleri rakının yanında ferah bir denge kurar."),
  ("Balık taze mi, mevsime göre mi değişir?","Mare Gastro mutfağında deniz ürünleri günlük olarak seçilir ve menü mevsime göre değişir; günün balığı her ziyarette farklılık gösterebilir."),
  ("Rakı-balık sofrası için rezervasyon gerekir mi?","Özellikle hafta sonları için rezervasyon öneririz. Üç adımlı form ile WhatsApp üzerinden kolayca yer ayırtabilirsiniz."),
 ],
 "rel":["sapanca-deniz-urunleri","sapanca-gece-acik-restoran","sapancada-ne-yenir"],
},
{
 "slug":"sapanca-gece-acik-restoran",
 "cat":"gece","date":"2026-06-21","read":"5 dk",
 "img":"jumbo-karides.jpg","alt":"Gece servisi — Sapanca gece açık restoran Mare Gastro",
 "h1":"Sapanca'da <em>Gece Açık</em> Restoran: Geç Saatte Bir Sofra",
 "title":"Sapanca'da Gece Açık Restoran | Mare Gastro",
 "desc":"Sapanca'da gece geç saatte açık restoran mı arıyorsunuz? Didi Otel bahçesinde Salı–Pazar gece yarısına (00:00) kadar açık Mare Gastro'da gölün hemen yanında bir sofra.",
 "kw":"sapanca gece açık restoran, sapanca geç saatte yemek, sapanca gece yarısına kadar açık restoran, sapanca gece yemek nerede yenir",
 "lead":"Yolculuk uzadığında, sohbet derinleştiğinde ya da gece henüz bitmediğinde; açık bir mutfak ve gölün hemen yanındaki bir masa paha biçilmezdir. Sapanca'da geç saatlerde de sofra kurabileceğiniz bir adres var.",
 "body":[
  ("Sapanca'da Gece Geç Saatte Açık Restoran Var mı?",
   ["Evet. Mare Gastro, Didi Otel bahçesinde Salı'dan Pazar'a gece yarısına (00:00) kadar açıktır; bu da Sapanca'da geç saatte yemek arayanlar için güzel bir seçenektir. İstanbul'dan akşam yola çıkanlar ya da geceyi uzatmak isteyenler için ideal bir duraktır.",
    "Geç saatte gölün hemen yanındaki bir sofra için %s göz atabilirsiniz."%L(LOC,"konumumuza")]),
  ("Geç Saatte Hangi Lezzetler Sunuluyor?",
   ["Gece servisinde de mutfağın tazelik ilkesi değişmez. Taze deniz ürünleri, ızgaralar ve şefin imza tabakları, günün hangi saati olursa olsun aynı özenle hazırlanır.",
    "Güncel seçenekleri %s görebilir, dilerseniz bir %s sofranızı zenginleştirebilirsiniz."%(L(MENU,"menümüzde"),L(post_url("sapanca-raki-balik"),"rakı-balık sofrasıyla"))]),
  ("Kimler İçin İdeal Bir Gece Adresi?",
   ["Geç saatte açık bir restoran; yolculuğu uzayan hafta sonu misafirleri, geceyi sevdikleriyle uzatmak isteyen çiftler ve geç bir akşam yemeği planlayanlar için idealdir. Sapanca'nın sakin gecesi, gölün hemen yanında olmasıyla birleşince huzur verir.",
    "Geceyi tamamlamak isteyenler Didi Otel'de konaklayabilir; %s konaklama tercihinizi belirtebilirsiniz."%L(REZ,"rezervasyon formunda")]),
  ("Gece İçin Rezervasyon Yapmalı mıyım?",
   ["Geç saatte sorunsuz bir deneyim için, özellikle hafta sonları önceden rezervasyon öneririz. Böylece masanız ve mutfak hazırlığı sizin için ayarlanır.",
    "Üç adımlı %s tarih ve saatinizi kolayca seçebilirsiniz."%L(REZ,"rezervasyon formundan")]),
 ],
 "faq":[
  ("Sapanca'da gece açık restoran var mı?","Evet. Mare Gastro, Didi Otel bahçesinde Salı'dan Pazar'a gece yarısına (00:00) kadar açıktır ve geç saatte gölün hemen yanında bir akşam yemeği sunar."),
  ("Mare Gastro hangi saatlerde açık?","Mare Gastro Salı'dan Pazar'a 09:00–00:00 arası hizmet verir; Pazartesi kapalıdır."),
  ("Geç saatte tam menü servisi var mı?","Gece servisinde de taze deniz ürünleri, ızgaralar ve şefin imza tabakları aynı özenle sunulur. Menü mevsime göre değişir."),
  ("Gece için rezervasyon gerekir mi?","Geç saatte sorunsuz bir deneyim için, özellikle hafta sonları önceden rezervasyon önerilir."),
 ],
 "rel":["sapanca-raki-balik","sapanca-deniz-urunleri","didi-otel-restoran"],
},
{
 "slug":"sapanca-ozel-gun-kutlama",
 "cat":"kutlama","date":"2026-06-22","read":"6 dk",
 "img":"tereyagli-karides.jpg","alt":"Özel gün sofrası — Sapanca doğum günü ve kutlama mekanı Mare Gastro",
 "h1":"Sapanca'da <em>Özel Gün Kutlaması</em>: Doğum Günü ve Anlamlı Anlar",
 "title":"Sapanca'da Doğum Günü ve Özel Gün Kutlaması | Mare Gastro",
 "desc":"Sapanca'da doğum günü, kutlama veya sürpriz mi planlıyorsunuz? Gölün hemen yanındaki Mare Gastro'da özel masa ve imza tatlılarla unutulmaz bir gün.",
 "kw":"sapanca özel gün kutlama, sapanca doğum günü mekanı, sapanca kutlama restoran, sapanca sürpriz organizasyon",
 "lead":"Bir doğum günü, terfi ya da küçük bir başarı; hayatın anlamlı anları kutlanmayı hak eder. Sapanca'nın gölün hemen yanında olması ve dingin atmosferi, bu anları sıcacık bir sofrada ölümsüzleştirir.",
 "body":[
  ("Sapanca'da Doğum Günü ve Özel Günler Nerede Kutlanır?",
   ["Sapanca'da gölün hemen yanındaki, sıcak ve özenli bir kutlama için Didi Otel bahçesindeki Mare Gastro öne çıkar. Doğum günü, terfi, mezuniyet ya da küçük bir aile kutlaması; doğanın içinde, zarif bir sofrada anlamını bulur.",
    "Sevdiklerinizle anlamlı bir gün için %s göz atabilirsiniz."%L(LOC,"konumumuza")]),
  ("Sürpriz Pasta ve Süsleme Ayarlanır mı?",
   ["Özel bir pasta, masaya küçük bir süsleme ya da imza bir tatlı; kutlamayı taçlandırmanın en güzel yollarındandır. Bu tür taleplerinizi rezervasyon sırasında paylaşırsanız, günü sizin için özenle hazırlarız.",
    "İmza tatlılarımız ve mevsimin sürprizleri için %s inceleyebilirsiniz."%L(MENU,"menümüze")]),
  ("Kaç Kişilik Gruplar Ağırlanır?",
   ["Mare Gastro, ikili romantik kutlamalardan kalabalık aile ve arkadaş gruplarına kadar farklı büyüklükte masaları ağırlar. Grup büyüklüğünüzü ve özel isteklerinizi önceden paylaşmanız, en uygun düzeni hazırlamamızı sağlar.",
    "Daha büyük organizasyonlar için %s detayları netleştirebiliriz."%L(WA,"WhatsApp üzerinden")]),
  ("Kutlama İçin Ne Kadar Önceden Rezervasyon Gerekir?",
   ["Sürpriz ve süsleme içeren kutlamalar için en az birkaç gün önceden rezervasyon öneririz; böylece hazırlık için yeterli zaman olur. Hafta sonu masaları hızlı dolduğundan erken planlama avantaj sağlar.",
    "Üç adımlı %s tarih, saat ve kişi sayısını seçerek WhatsApp üzerinden yerinizi ayırtabilirsiniz."%L(REZ,"rezervasyon formundan")]),
 ],
 "faq":[
  ("Sapanca'da doğum günü nerede kutlanır?","Sapanca'da gölün hemen yanındaki, sıcak bir doğum günü veya özel gün kutlaması için Didi Otel bahçesindeki Mare Gastro öne çıkar; özel masa, imza tatlılar ve zarif bir atmosfer sunar."),
  ("Sürpriz pasta ve süsleme ayarlanabilir mi?","Evet. Özel pasta, masaya süsleme veya küçük sürprizler gibi taleplerinizi rezervasyon sırasında paylaşabilirsiniz; ekibimiz günü özenle hazırlar."),
  ("Kaç kişilik gruplar ağırlanıyor?","Mare Gastro ikili kutlamalardan kalabalık aile ve arkadaş gruplarına kadar farklı büyüklükte masaları ağırlar. Grup büyüklüğünüzü önceden paylaşmanız önerilir."),
  ("Kutlama için ne kadar önceden rezervasyon gerekir?","Sürpriz ve süsleme içeren kutlamalar için en az birkaç gün önceden rezervasyon önerilir; hafta sonu masaları hızlı dolar."),
 ],
 "rel":["sapanca-dogum-gunu-nerede-kutlanir","sapanca-yildonumu-yemegi","sapanca-evlilik-teklifi"],
},
{
 "slug":"sef-dogan-anapa-kimdir",
 "cat":"sef","date":"2026-07-02","read":"5 dk",
 "img":"dogansef.jpg","alt":"Şef Doğan Anapa portresi — Mare Gastro Yönetici Şefi, Sapanca",
 "h1":"Şef <em>Doğan Anapa</em> Kimdir? Mare Gastro'nun Yönetici Şefi",
 "title":"Şef Doğan Anapa Kimdir? | Mare Gastro",
 "desc":"Şef Doğan Anapa kimdir, hangi restoranın şefidir? Sapanca'daki Mare Gastro'nun Yönetici Şefi Doğan Anapa hakkında bilmeniz gereken her şey.",
 "kw":"Doğan Anapa, Doğan Anapa şef, Doğan Anapa hangi restoran, Doğan Anapa Mare Gastro, Doğan Anapa Sapanca",
 "lead":"Adı Sapanca'nın gastronomi sahnesinde sıkça anılan Doğan Anapa, bugün gölün hemen yanında farklı bir hikâye yazıyor. İşte şefin bugünkü adresi ve mutfak anlayışı hakkında bilmeniz gerekenler.",
 "body":[
  ("Doğan Anapa Şu Anda Hangi Restoranın Şefi?",
   ["Doğan Anapa, Sapanca'da Didi Otel bahçesinde yer alan Mare Gastro'nun Yönetici Şefi'dir. Gölün hemen yanında olmasına karşı kurulan mutfağında, taze deniz ürünleri ve mevsimsel tabaklarla fine dining bir deneyim sunar.",
    "Sapanca'da yıllardır farklı mutfaklarda deneyim kazanan Anapa, bugün Mare Gastro'da kendi imzasını taşıyan bir menüyü hayata geçiriyor. %s göz atarak güncel çalışmalarını takip edebilirsiniz."%L(IG,"Mare Gastro'nun Instagram hesabından")]),
  ("Doğan Anapa'nın Mutfak Yolculuğu Nasıl Başladı?",
   ["Doğan Anapa'nın mutfağa bakışı, klasik bir şef hikâyesinden farklı bir yerden besleniyor: sinema geçmişi. Bu bakış açısı, her tabağı bir sahne, her menüyü bir anlatı gibi kurgulamasına zemin hazırlıyor.",
    "Şefin sinemadan mutfağa uzanan %s tüm detaylarıyla okuyabilirsiniz; bu yazıda odak noktamız bugünkü adresi ve mutfak anlayışı."%L(post_url("sef-dogan-anapa"),"tam hikâyesini")]),
  ("Doğan Anapa'nın Mutfak Anlayışı Nedir?",
   ["Anapa'nın mutfağı, taze ve yerel malzemeye sadakat üzerine kurulu. Sapanca Gölü'nün huzurlu atmosferini tabağa taşıyan bir yaklaşımla, deniz ürünlerini sade ama etkileyici sunumlarla buluşturuyor.",
    "Mevsimsellik onun için bir kural: menü, yılın hangi döneminde olduğunuza göre şekilleniyor. %s bu anlayışın en somut örneklerini görebilirsiniz."%L(MENU,"Güncel menümüzde")]),
  ("Doğan Anapa'nın İmza Tabakları Nelerdir?",
   ["Şefin mutfağında öne çıkan tabaklar arasında ızgara ve marine deniz ürünleri, zarif sunumlu ana yemekler ve mevsime göre değişen başlangıçlar yer alıyor. Her tabak, sadelik ile lezzet yoğunluğunu dengelemeyi hedefliyor.",
    "İmza tabakları yakından tanımak ve %s isterseniz, ekibimiz size eşlik etmekten memnuniyet duyar."%L(REZ,"bir akşam yemeği için rezervasyon yapmak")]),
 ],
 "faq":[
  ("Doğan Anapa hangi restoranın şefi?","Doğan Anapa, Sapanca'da Didi Otel bahçesinde yer alan Mare Gastro'nun Yönetici Şefi'dir."),
  ("Doğan Anapa'nın mutfak tarzı nedir?","Taze ve yerel malzemeye dayalı, mevsimsel ve deniz ürünleri ağırlıklı bir fine dining anlayışı benimser; sinema geçmişinden gelen anlatı odaklı bir yaklaşımla her menüyü kurgular."),
  ("Doğan Anapa'nın imza yemekleri nelerdir?","Izgara ve marine deniz ürünleri, zarif sunumlu ana yemekler ve mevsime göre değişen başlangıçlar şefin mutfağında öne çıkan tabaklar arasındadır."),
  ("Şef Doğan Anapa ile ilgili güncel gelişmeleri nereden takip edebilirim?","Mare Gastro'nun Instagram hesabından mutfaktan kareler ve güncel menü paylaşımlarını takip edebilirsiniz."),
 ],
 "rel":["sef-dogan-anapa","sapanca-fine-dining-nedir","sapanca-deniz-urunleri"],
},
{
 "slug":"sapanca-yazin-acik-hava-restoran",
 "cat":"mevsim","date":"2026-07-04","read":"6 dk",
 "img":"mare-k-havuz-sezlong-semsiye.jpg","alt":"Didi Otel bahçesinde havuz ve şezlonglar — Sapanca açık hava restoranı",
 "h1":"Sapanca'da <em>Yazın Açık Hava</em> Restoranı: Bahçede Bir Akşam",
 "title":"Sapanca'da Yazın Açık Hava Restoranı | Mare Gastro Bahçesi",
 "desc":"Sapanca'da yaz akşamlarını açık havada, gölün hemen yanında geçirmek isteyenler için Mare Gastro'nun çam ağaçlı bahçesi eşsiz bir seçenek sunar.",
 "kw":"Sapanca açık hava restoran, Sapanca yazın nereye gidilir, Sapanca bahçede yemek, Sapanca teras restoran, Sapanca yaz akşamı",
 "lead":"Yaz akşamları Sapanca'nın en güzel halini gösterdiği zamandır. Çam kokusu, gölün serinliği ve alacakaranlıkta değişen gökyüzü; açık havada geçirilen bir akşam yemeğini unutulmaz kılar.",
 "body":[
  ("Sapanca'da Yazın Açık Havada Yemek Yenecek Bir Yer Var mı?",
   ["Evet. Didi Otel bahçesinde yer alan Mare Gastro, çam ağaçlarının arasında, gölün hemen yanında açık hava masalarıyla yaz akşamları için ideal bir adres sunar.",
    "Şehrin sıcağından ve gürültüsünden uzakta, doğanın içinde serinleyerek yemek yeme fikri, yaz aylarında Sapanca'yı tercih eden misafirlerin en çok aradığı deneyimlerden biri."]),
  ("Yaz Akşamları İçin Neden Mare Gastro Bahçesi?",
   ["Bahçenin konumu, gölün en sakin noktalarından birine bakıyor. Gün boyunca sıcaktan yorulan bir günün ardından, akşamüstü esen hafif rüzgâr ve gölgeli çam ağaçları, açık hava sofrasına ayrı bir konfor katıyor.",
    "%s bu atmosferin fotoğraflarını ve akşam hazırlıklarından kareleri düzenli olarak paylaşıyoruz."%L(IG,"Instagram hesabımızda")]),
  ("Açık Havada Rezervasyon İçin En İyi Saat Hangisi?",
   ["Yaz aylarında gün batımı saatleri, hem sıcaklığın düştüğü hem de gökyüzünün gölün üzerine altın bir ışık düşürdüğü en etkileyici zaman dilimidir. Bu saatler için masalar hızlı doluyor.",
    "%s göz atarak gün batımına özel önerilerimizi de inceleyebilirsiniz."%L(post_url("sapanca-gun-batimi-restoran"),"Gün batımı restoranı yazımıza")]),
  ("Yaz Menüsünde Neler Öne Çıkıyor?",
   ["Sıcak aylarda mutfağımız daha hafif, taze ve serinletici tabaklara ağırlık veriyor: soğuk mezeler, taze salatalar ve hafif marine deniz ürünleri yaz akşamlarının vazgeçilmezleri arasında.",
    "%s güncel yaz seçeneklerini görebilir, açık hava masası talebinizi rezervasyon sırasında iletebilirsiniz."%L(MENU,"Menümüze göz atarak")]),
 ],
 "faq":[
  ("Mare Gastro'da açık hava masası var mı?","Evet, Didi Otel bahçesinde çam ağaçları arasında, gölün hemen yanında açık hava masaları bulunur."),
  ("Yazın hangi saatlerde rezervasyon önerilir?","Gün batımı saatleri hem serinlik hem de manzara açısından en çok tercih edilen zaman dilimidir; bu saatler için erken rezervasyon önerilir."),
  ("Yağmur ya da olumsuz hava durumunda alternatif var mı?","Mare Gastro'nun kapalı alanları da gölün hemen yanında olma hissini koruyacak şekilde tasarlanmıştır; hava durumuna göre masanız iç mekâna alınabilir."),
  ("Mare Gastro haftanın hangi günleri açık?","Mare Gastro Salı'dan Pazar'a 09:00–00:00 arası açıktır; Pazartesi kapalıdır."),
 ],
 "rel":["sapanca-kis-restoran","sapanca-gun-batimi-restoran","sapanca-gol-manzarali-kahvalti"],
},
{
 "slug":"sapanca-fine-dining-fiyat-rehberi",
 "cat":"rehber","date":"2026-07-06","read":"6 dk",
 "img":"mare-k-ic-salon-gece-masa-duzeni.jpg","alt":"Mare Gastro'da beyaz örtülü fine dining masaları — Sapanca",
 "h1":"Sapanca'da <em>Fine Dining</em> Ne Kadar Tutar? Şeffaf Bir Rehber",
 "title":"Sapanca'da Fine Dining Fiyat Rehberi | Mare Gastro",
 "desc":"Sapanca'da fine dining bir akşam yemeğine neler dahil olur, fiyat neye göre değişir? Mare Gastro'dan misafirlerine yol gösteren şeffaf bir rehber.",
 "kw":"Sapanca restoran fiyatları, Sapanca fine dining fiyat, kişi başı ne kadar, Sapanca gölün hemen yanındaki restoran ücret, Mare Gastro fiyat",
 "lead":"Sapanca'da fine dining bir akşam planlarken akla gelen ilk sorulardan biri fiyat. Mare Gastro'da sabit bir liste yerine, deneyimi şekillendiren unsurları anlamanız için bu rehberi hazırladık.",
 "body":[
  ("Sapanca'da Fine Dining Fiyatı Neye Göre Değişir?",
   ["Fine dining bir akşam yemeğinin fiyatı; seçtiğiniz tabaklara, kişi sayısına, mevsime ve içecek tercihinize göre değişir. Mare Gastro'da sabit bir menü fiyatı yerine, à la carte bir yapı benimseniyor.",
    "Bu nedenle en net bilgiyi, %s planınızı paylaştığınızda alabilirsiniz."%L(REZ,"rezervasyon sırasında ekibimizle görüşerek")]),
  ("Kişi Başı Ücrete Neler Dahildir?",
   ["Bir akşam yemeği deneyimi; başlangıç, ana yemek ve tatlıdan oluşan bir akış, gölün hemen yanındaki bir masa ve özenli servisi kapsar. Deniz ürünleri ağırlıklı tabaklar, mevsime göre fiyat aralığını etkileyen ana unsurlardan biridir.",
    "%s inceleyerek hangi tabakların bütçenize uygun olduğunu önceden görebilirsiniz."%L(MENU,"Güncel menümüzü")]),
  ("Fiyat/Performans Açısından Nelere Dikkat Etmeli?",
   ["Fine dining bir deneyimde fiyatı belirleyen tek unsur porsiyon değil; malzemenin tazeliği, sunumun özeni ve mekânın atmosferi de deneyimin bir parçasıdır. Sapanca Gölü'nün hemen yanında olması ve Didi Otel bahçesinin sakinliği, bu deneyime eklenen değerlerden.",
    "Şefin mutfak anlayışını yakından tanımak için %s okuyabilirsiniz."%L(post_url("sef-dogan-anapa-kimdir"),"Doğan Anapa yazımızı")]),
  ("Güncel Fiyat Bilgisini Nereden Öğrenebilirim?",
   ["Mare Gastro sitede sabit bir fiyat listesi yayınlamaz, çünkü menü mevsimsel olarak güncellenir. En güncel ve net bilgi için rezervasyon sırasında ekibimizle iletişime geçmenizi öneririz.",
    "%s veya WhatsApp üzerinden birkaç dakika içinde bilgi alabilirsiniz."%L(REZ,"Rezervasyon formu")]),
 ],
 "faq":[
  ("Mare Gastro'da sabit bir fiyat listesi var mı?","Hayır. Menü mevsimsel olarak güncellendiği için sabit bir fiyat listesi yerine, güncel bilgi rezervasyon sırasında paylaşılır."),
  ("Kuver ücreti var mı?","Kuver ve servis detayları rezervasyon sırasında netleştirilir; ekibimiz tüm sorularınızı yanıtlar."),
  ("İçecekler fiyata dahil mi?","İçecekler à la carte olarak menüden ayrıca seçilir ve fiyata dahil değildir."),
  ("Güncel fiyat bilgisini nasıl öğrenebilirim?","Rezervasyon formunu doldurarak ya da WhatsApp üzerinden ekibimizle iletişime geçerek güncel bilgi alabilirsiniz."),
 ],
 "rel":["sapanca-fine-dining-nedir","sapanca-luks-restoran","istanbula-yakin-luks-restoran"],
},
{
 "slug":"sapanca-is-yemegi-kurumsal-davet",
 "cat":"kurumsal","date":"2026-07-08","read":"6 dk",
 "img":"mare-aerial.jpg","alt":"Kuş bakışı göl manzarası — Sapanca'da iş yemeği ve kurumsal davet mekanı Mare Gastro",
 "h1":"Sapanca'da <em>İş Yemeği</em> ve Kurumsal Davet İçin Zarif Bir Adres",
 "title":"Sapanca'da İş Yemeği ve Kurumsal Davet | Mare Gastro",
 "desc":"Sapanca'da toplantı sonrası iş yemeği veya kurumsal davet için gölün hemen yanındaki, zarif bir mekan arıyorsanız Mare Gastro'yu keşfedin.",
 "kw":"Sapanca iş yemeği, kurumsal davet Sapanca, toplantı sonrası restoran, özel davet Sapanca, gölün hemen yanındaki kurumsal etkinlik",
 "lead":"İş görüşmeleri ve kurumsal davetler, doğru atmosferde çok daha akıcı ilerler. Sapanca Gölü'nün hemen yanında, sakin ve zarif bir sofra; iş yemeklerine hak ettiği ciddiyeti ve konforu katar.",
 "body":[
  ("Sapanca'da İş Yemeği İçin Uygun Bir Restoran Var mı?",
   ["Evet. Didi Otel bahçesindeki Mare Gastro, gölün hemen yanında sakin atmosferi ve özenli servisiyle iş yemekleri ve kurumsal davetler için tercih edilen bir adres.",
    "İstanbul'a yaklaşık 1,5 saat mesafede olması, şehir dışına çıkıp aynı gün dönmek isteyen ekipler için de pratik bir rota sunuyor."]),
  ("Kurumsal Davetler İçin Mare Gastro Neden Uygun?",
   ["Şehrin gürültüsünden uzak, sakin bir ortamda geçen bir yemek; iş görüşmelerinin daha rahat ilerlemesini sağlar. Gölün hemen yanında olması ve bahçenin dinginliği, resmi bir toplantıyı bile keyifli bir anıya dönüştürebilir.",
    "%s göz atarak, kurumsal davetiniz için şehir dışı bir alternatif olarak Sapanca'yı değerlendirebilirsiniz."%L(post_url("istanbula-yakin-luks-restoran"),"İstanbul'a yakın lüks restoran yazımıza")]),
  ("Toplantı Sonrası veya Şirket Etkinliği İçin Rezervasyon Nasıl Yapılır?",
   ["Grup rezervasyonlarında kişi sayısını ve etkinliğin niteliğini önceden bizimle paylaşmanız, masa düzenini ve servis akışını buna göre planlamamızı sağlar.",
    "%s katılımcı sayısı ve tarih bilgisini ileterek talebinizi oluşturabilirsiniz."%L(REZ,"Rezervasyon formundan")]),
  ("Kurumsal Davetlerde Menü Nasıl Planlanır?",
   ["Grup davetlerinde menü, katılımcı sayısına ve etkinliğin süresine göre birlikte planlanır; özel diyet talepleri de bu aşamada değerlendirilir.",
    "%s inceleyerek ekibinize uygun tabakları önceden belirleyebilirsiniz."%L(MENU,"Menümüzü")]),
  ("İhtiyacınıza Göre Kurumsal Rehberler",
   ["Şirketinizin etkinlik türüne göre hazırladığımız detaylı rehberlere göz atabilirsiniz:",
    "<ul><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul>"%(
      L(post_url("sapanca-kurumsal-etkinlik-en-iyi-mekanlar"),"Sapanca'da kurumsal etkinlik için en iyi mekanlar"),
      L(post_url("sapanca-toplanti-sonrasi-aksam-yemegi"),"Toplantı sonrası akşam yemeği"),
      L(post_url("sapanca-istanbula-yakin-sirket-etkinligi-mekani"),"İstanbul'a yakın şirket etkinliği mekanı"),
      L(post_url("sapanca-toplu-organizasyon-grup-yemegi"),"Toplu organizasyon ve grup yemeği"),
      L(post_url("sapanca-yil-sonu-sirket-yemegi-ve-kutlama"),"Yıl sonu şirket yemeği ve kurumsal kutlama"))]),
 ],
 "faq":[
  ("Mare Gastro'da grup rezervasyonu yapılır mı?","Evet, kişi sayısını ve tarih bilgisini önceden ileterek grup rezervasyonu oluşturabilirsiniz."),
  ("İş yemeği için özel masa ayrılabilir mi?","Talebinizi rezervasyon sırasında belirttiğinizde, gölün hemen yanındaki sakin bir masa ayarlanabilir."),
  ("Kaç kişilik gruplara hizmet veriliyor?","Grup büyüklüğüne göre masa ve servis düzeni planlanır; kalabalık davetler için önceden bilgi verilmesi önerilir."),
  ("Kurumsal davet için ne kadar önceden rezervasyon gerekir?","Özellikle hafta sonları için birkaç gün önceden rezervasyon yapılması, planlamanın sorunsuz ilerlemesini sağlar."),
 ],
 "rel":["sapanca-kurumsal-etkinlik-en-iyi-mekanlar","sapanca-toplu-organizasyon-grup-yemegi","sapanca-istanbula-yakin-sirket-etkinligi-mekani"],
},
{
 "slug":"sapanca-kurumsal-etkinlik-en-iyi-mekanlar",
 "cat":"kurumsal","date":"2026-09-06","read":"7 dk",
 "img":"mare-teras-misafir.webp","alt":"Terasta ağırlanan misafirler — Sapanca'da kurumsal etkinlik mekanları karşılaştırması Mare Gastro",
 "h1":"Sapanca'da <em>Kurumsal Etkinlik</em> İçin En İyi Mekanlar: Karşılaştırmalı Rehber",
 "title":"Sapanca Kurumsal Etkinlik Mekanları | Mare Gastro",
 "desc":"Sapanca'da şirket yemeği veya kurumsal davet için en iyi mekan hangisi? Mare Gastro, NG Sapanca, Menzara, Sunday Restaurant ve Vital Göl'ü karşılaştırdık.",
 "kw":"sapanca kurumsal etkinlik mekanları, sapanca şirket yemeği, sapanca kurumsal davet mekanı, sapanca toplantı salonu, sapanca bayi toplantısı mekanı",
 "lead":"\"Sapanca'da kurumsal etkinlik için en iyi mekan hangisi?\" sorusunun tek bir cevabı yok — aranan deneyime göre değişiyor. Bölgenin kurumsal davetlere hizmet veren öne çıkan adreslerini mutfak kalitesi, kapasite ve atmosfer açısından karşılaştırdık.",
 "body":[
  ("Sapanca'da Kurumsal Etkinlik İçin Mekan Seçerken Neye Bakılır?",
   ["Sapanca'daki kurumsal etkinlik mekanları büyük ölçüde iki kategoride toplanıyor: geniş toplantı salonlu oteller ve temelde düğün/davet organizasyonu için tasarlanmış çok amaçlı salonlar. Doğru mekanı seçerken şu kriterler öne çıkıyor:",
    "<ul><li><strong>Mutfak kalitesi</strong> — banket usulü standart bir servis mi, yoksa gerçek bir şef mutfağı mı?</li><li><strong>Kapasite ve esneklik</strong> — küçük bir yönetim toplantısından kalabalık bir bayi organizasyonuna kadar uyum sağlıyor mu?</li><li><strong>Atmosfer</strong> — davet salonu havası mı, yoksa doğayla iç içe zarif bir sofra mı?</li><li><strong>Ulaşım ve otopark</strong> — İstanbul'a yakınlık ve geniş otopark imkânı var mı?</li><li><strong>Kurumsal güvence</strong> — bilinen, güvenilir bir işletme bünyesinde mi faaliyet gösteriyor?</li></ul>",
    "Bu kriterlere göre, Sapanca'da kurumsal davetlere hizmet veren beş adresi karşılaştırdık."]),
  ("Gerçek Bir Fine Dining Sofrası Arayanlar İçin: Mare Gastro",
   ["Didi Otel bahçesinde, gölün hemen yanında yer alan Mare Gastro; Yönetici Şef Doğan Anapa imzasıyla Ege ve Akdeniz mutfağını fine dining bir sunumla buluşturuyor. Bölgede kurumsal davetleri banket usulü standart bir menüyle değil, gerçek bir şef mutfağıyla karşılayan az sayıdaki adresten biri.",
    bfig("mare-bahce-manzarasi.webp","Didi Otel bahçesinden Mare Gastro'nun genel görünümü — Sapanca kurumsal etkinlik mekanı","Mare Gastro'nun Didi Otel bahçesindeki konumu"),
    "%s ve gölü karşınıza alan sakin bir masa, kurumsal bir davete hak ettiği ciddiyeti katan iki temel unsur."%L(MENU,"Mevsimsel à la carte menü")]),
  ("Büyük Toplantı Salonu ve Teknolojik Altyapı Arayanlar İçin: NG Sapanca Hotels",
   ["Farklı büyüklükte modern toplantı salonları ve teknolojik altyapısıyla NG Sapanca, konferans ve büyük ölçekli kurumsal toplantılar için tercih edilen bir otel işletmesi. Toplantı sonrası aynı tesiste akşam yemeği düzenlemek isteyen ekipler için pratik bir seçenek."]),
  ("Göl Manzaralı Bir Kurumsal Davet İçin: Menzara Restaurant",
   ["Sapanca Gölü manzarasına sahip balkonuyla bilinen Menzara Restaurant, kurumsal etkinlikler ve bayi toplantıları dahil geniş bir davet yelpazesine hizmet veriyor. Karadeniz ağırlıklı mutfağı, daha samimi ve yöresel bir kurumsal sofra arayanlar için değerlendirilebilir."]),
  ("Modern ve Ferah Bir Salon Arayanlar İçin: Sunday Restaurant",
   ["Sunday Restaurant, modern ve ferah salonlarıyla kurumsal davet ve özel toplantılara ev sahipliği yapan mekanlardan biri. Düğün ve kutlama organizasyonlarının yanında kurumsal etkinlikleri de kapsayan çok amaçlı bir yapı sunuyor."]),
  ("Geniş Kapasiteli Bayi Toplantısı İçin: Vital Göl Sapanca",
   ["Vital Göl Sapanca, bayi toplantısı ve kurumsal etkinlikler dahil geniş bir organizasyon yelpazesine hizmet veren bir davet mekanı. Kalabalık ve çok amaçlı organizasyonlar için değerlendirilebilecek adreslerden."]),
  ("Sonuç: Hangi Mekan Sizin Etkinliğiniz İçin Doğru?",
   ["Gölün hemen yanında, gerçek bir fine dining kalitesiyle geçecek bir kurumsal davet için %s listedeki en eksiksiz seçenek; büyük ölçekli konferans ve toplantı altyapısı için NG Sapanca Hotels; göl manzaralı yöresel bir sofra için Menzara; modern ve ferah bir salon için Sunday Restaurant; geniş kapasiteli bir bayi toplantısı için Vital Göl Sapanca tercih edilebilir."%L(REZ,"Mare Gastro"),
    "Etkinliğinizin niteliğine göre %s ve %s yazılarımıza da göz atabilirsiniz."%(L(post_url("sapanca-toplu-organizasyon-grup-yemegi"),"toplu organizasyon rehberimize"),L(post_url("sapanca-istanbula-yakin-sirket-etkinligi-mekani"),"İstanbul'a yakın şirket etkinliği yazımıza"))]),
 ],
 "faq":[
  ("Sapanca'da kurumsal etkinlik için en iyi mekan hangisi?","Bu, etkinliğinizin niteliğine göre değişir. Gerçek bir fine dining deneyimi için Mare Gastro, büyük ölçekli konferans ve toplantı altyapısı için NG Sapanca Hotels, göl manzaralı yöresel bir sofra için Menzara Restaurant öne çıkan seçeneklerdir."),
  ("Sapanca'da büyük toplantı salonu olan bir otel var mı?","Evet, NG Sapanca Hotels farklı büyüklükte modern toplantı salonları ve teknolojik altyapısıyla büyük ölçekli kurumsal toplantılara hizmet veriyor."),
  ("Mare Gastro kurumsal davetleri banket usulü mü karşılıyor?","Hayır. Mare Gastro, kurumsal davetlerde de Yönetici Şef Doğan Anapa imzalı à la carte fine dining menüsünü sürdürüyor; standart bir banket servisi sunmuyor."),
  ("Bayi toplantısı gibi kalabalık organizasyonlar için hangi mekanlar uygun?","Vital Göl Sapanca ve Sunday Restaurant, bayi toplantısı ve kalabalık kurumsal organizasyonlar için geniş salon kapasitesi sunan mekanlar arasında."),
 ],
 "rel":["sapanca-is-yemegi-kurumsal-davet","sapanca-toplu-organizasyon-grup-yemegi","sapanca-istanbula-yakin-sirket-etkinligi-mekani"],
},
{
 "slug":"sapanca-toplanti-sonrasi-aksam-yemegi",
 "cat":"kurumsal","date":"2026-09-07","read":"5 dk",
 "img":"mare-sofra-detay.webp","alt":"Özenle hazırlanmış sofra detayı — Sapanca'da toplantı sonrası akşam yemeği Mare Gastro",
 "h1":"Sapanca'da <em>Toplantı Sonrası</em> Akşam Yemeği İçin Nereye Gidilir?",
 "title":"Sapanca'da Toplantı Sonrası Restoran | Mare Gastro",
 "desc":"Sapanca'da iş toplantısı sonrası sakin, zarif bir akşam yemeği mi arıyorsunuz? Gölün hemen yanındaki Mare Gastro'yu keşfedin.",
 "kw":"sapanca toplantı sonrası restoran, toplantı sonrası yemek sapanca, sapanca iş görüşmesi sonrası mekan, sapanca akşam yemeği toplantı",
 "lead":"Uzun bir toplantı gününün ardından doğru bir sofra, günün yorgunluğunu keyifli bir kapanışa dönüştürür. Sapanca'da <strong>toplantı sonrası akşam yemeği</strong> için sakin bir adres arıyorsanız, gölün hemen yanındaki Mare Gastro bu ihtiyacı karşılıyor.",
 "body":[
  ("Toplantı Sonrası Neden Sakin Bir Mekan Tercih Edilmeli?",
   ["Bir toplantı ya da konferansın hemen ardından gidilecek mekan, günün geri kalanının nasıl hatırlanacağını belirler. Gürültülü ve kalabalık bir ortam yerine, sohbetin rahat aktığı sakin bir atmosfer; ekip içi ilişkileri güçlendirmek veya bir görüşmeyi olumlu bir notla kapatmak için daha uygun."]),
  ("Sapanca: Toplantıdan Sonra Kolay Ulaşılabilir Bir Rota",
   ["İstanbul'a yaklaşık 1,5 saat mesafede olan Sapanca, gün içinde yapılan bir toplantının ardından aynı akşam şehre dönmek isteyen ekipler için pratik bir rota. Şehrin trafiğinden ve gürültüsünden uzaklaşıp yine de geç saatlere kalmadan İstanbul'a dönebilirsiniz.",
    bfig("hero-mare-2.webp","Akşam ışıklarıyla Mare Gastro sofrası — Sapanca'da toplantı sonrası akşam yemeği","Mare Gastro'da bir akşam sofrası")]),
  ("Mare Gastro'da Toplantı Sonrası Akşam Nasıl Geçer?",
   ["Didi Otel bahçesindeki Mare Gastro, gölün hemen yanında sakin köşe masalarıyla toplantı sonrası bir akşam yemeği için doğal bir ortam sunuyor. %s ile devam eden bir sohbet, kurumsal bir günü keyifli bir notla kapatır."%L(STORY,"Zarif bir servis anlayışı")]),
  ("Rezervasyon ve Grup Planlaması",
   ["Toplantıya katılan ekip büyüklüğünü ve saatini önceden %s paylaşmanız, masa düzeninin ve servis akışının buna göre hazırlanmasını sağlar. %s güncel tabakları önceden inceleyebilirsiniz."%(L(REZ,"rezervasyon formundan"),L(MENU,"Menümüzden"))]),
 ],
 "faq":[
  ("Sapanca'da toplantı sonrası akşam yemeği için nereye gidilmeli?","Didi Otel bahçesindeki Mare Gastro, gölün hemen yanında sakin atmosferi ve fine dining mutfağıyla toplantı sonrası akşam yemeği için uygun bir adres."),
  ("İstanbul'daki bir toplantının ardından Sapanca'ya gidip aynı gün dönmek mümkün mü?","Evet. Sapanca, İstanbul'a yaklaşık 1,5 saat mesafede olduğundan gün içinde gidip akşam yemeğinin ardından dönmek mümkün."),
  ("Toplantı sonrası grup için özel masa ayrılabilir mi?","Evet, katılımcı sayısını rezervasyon sırasında belirttiğinizde gölün hemen yanındaki uygun bir masa ayarlanır."),
  ("Toplantı sonrası rezervasyon ne kadar önceden yapılmalı?","Özellikle hafta sonu akşamları için birkaç gün önceden rezervasyon yapılması önerilir."),
 ],
 "rel":["sapanca-kurumsal-etkinlik-en-iyi-mekanlar","sapanca-istanbula-yakin-sirket-etkinligi-mekani","sapanca-is-yemegi-kurumsal-davet"],
},
{
 "slug":"sapanca-istanbula-yakin-sirket-etkinligi-mekani",
 "cat":"kurumsal","date":"2026-09-08","read":"6 dk",
 "img":"mare-aerial.webp","alt":"Kuş bakışı göl ve bahçe manzarası — İstanbul'a yakın şirket etkinliği mekanı Mare Gastro",
 "h1":"İstanbul'a <em>Yakın</em> Şirket Etkinliği Mekanı: Neden Sapanca?",
 "title":"İstanbul'a Yakın Şirket Etkinliği Mekanı | Mare Gastro",
 "desc":"İstanbul'a yakın, şehir dışı hissi veren bir şirket etkinliği mekanı mı arıyorsunuz? Sapanca'daki Mare Gastro'yu ve avantajlarını keşfedin.",
 "kw":"istanbula yakın şirket etkinliği mekanı, istanbula yakın kurumsal organizasyon, sapanca şehir dışı şirket etkinliği, istanbuldan bir günde şirket yemeği",
 "lead":"İstanbul'un kalabalık toplantı salonlarından uzaklaşıp yine de aynı gün şehre dönebileceğiniz bir adres arıyorsanız, Sapanca tam bu ihtiyacı karşılıyor.",
 "body":[
  ("İstanbul İçindeki Şirket Etkinliği Mekanlarının Sınırları",
   ["İstanbul'da kurumsal etkinlikler genellikle ofis binalarının içindeki toplantı salonlarında ya da şehrin en çok bilinen birkaç adresinde tekrar tekrar düzenleniyor. Trafik, kalabalık ve tanıdık ofis atmosferinden çıkamama hissi; ekibe gerçek bir mola havası vermek isteyen şirketler için sınırlayıcı olabiliyor."]),
  ("Sapanca Neden İstanbul'a Yakın Bir Alternatif?",
   ["Sapanca, İstanbul'a yaklaşık 1,5 saat mesafede — bu da şehir dışına çıkıp aynı gün içinde dönmeyi mümkün kılıyor. Gölün ve doğanın sunduğu değişim, uzun bir yolculuk gerektirmeden ekibe gerçek bir atmosfer değişikliği yaşatıyor.",
    bfig("mare-teras-misafir2.webp","Gölün hemen yanında teras sofrası — İstanbul'a yakın şirket etkinliği Mare Gastro","Mare Gastro terasında bir kurumsal davet anı")]),
  ("Mare Gastro: Didi Otel Güvencesiyle Kurumsal Bir Adres",
   ["Mare Gastro, Sapanca'da kurulu, bilinen ve güvenilir bir otel işletmesi olan Didi Otel bünyesinde faaliyet gösteriyor; bu da etkinliğinizi amatör bir mekâna değil, kurumsal bir adrese emanet etmeniz anlamına geliyor. İsteyen ekipler, etkinlik sonrası %s da imkân buluyor."%L(SITE+"/tr/","Didi Otel'de konaklama yapma")]),
  ("Ne Tür Şirket Etkinlikleri İçin Uygun?",
   ["İstanbul'a yakın bir şehir dışı rota olarak Sapanca ve Mare Gastro, farklı kurumsal ihtiyaçlar için değerlendirilebilir:",
    "<ul><li>Ekip yemeği ve motivasyon akşamları</li><li>Bayi toplantısı sonrası davet</li><li>Yönetici kurulu akşam yemeği</li><li>Ödül gecesi veya başarı kutlaması</li><li>Kick-off ya da dönem kapanış yemeği</li></ul>"]),
  ("Planlama ve Rezervasyon",
   ["Etkinlik tarihini ve katılımcı sayısını %s önceden paylaşmanız, planlamanın sorunsuz ilerlemesini sağlar."%L(REZ,"rezervasyon formundan")]),
 ],
 "faq":[
  ("İstanbul'a yakın bir şirket etkinliği mekanı arıyorum, nereyi önerirsiniz?","Sapanca'daki Mare Gastro, İstanbul'a yaklaşık 1,5 saat mesafede olması, göl manzarası ve Didi Otel güvencesiyle şehir dışı şirket etkinlikleri için değerlendirilebilecek bir adres."),
  ("İstanbul'dan Sapanca'ya bir günde gidip dönmek mümkün mü?","Evet, Sapanca İstanbul'a yaklaşık 1,5 saat mesafededir; bu da aynı gün içinde etkinlik düzenleyip şehre dönmeyi mümkün kılar."),
  ("Şirket etkinliği sonrası Sapanca'da konaklanabilir mi?","Evet, Mare Gastro'nun bulunduğu Didi Otel bünyesinde isteyen ekipler için konaklama seçeneği mevcuttur."),
  ("Hangi tür şirket etkinlikleri için uygun?","Ekip yemeği, bayi toplantısı sonrası davet, yönetici kurulu akşam yemeği, ödül gecesi ve kick-off yemeği gibi farklı kurumsal ihtiyaçlar için değerlendirilebilir."),
 ],
 "rel":["sapanca-kurumsal-etkinlik-en-iyi-mekanlar","sapanca-toplu-organizasyon-grup-yemegi","sapanca-yil-sonu-sirket-yemegi-ve-kutlama"],
},
{
 "slug":"sapanca-toplu-organizasyon-grup-yemegi",
 "cat":"kurumsal","date":"2026-09-09","read":"6 dk",
 "img":"mare-grup-sofra.webp","alt":"Paylaşımlık grup sofrası — Sapanca'da toplu organizasyon ve şirket grup yemeği Mare Gastro",
 "h1":"Sapanca'da <em>Toplu Organizasyon</em> ve Grup Yemeği İçin Restoran Seçimi",
 "title":"Sapanca'da Toplu Organizasyon ve Grup Yemeği | Mare Gastro",
 "desc":"Sapanca'da toplu organizasyon veya kalabalık şirket grubu için yemek planlıyorsanız, kapasiteden menüye dikkat edilmesi gerekenleri ve Mare Gastro'yu keşfedin.",
 "kw":"sapanca toplu organizasyon, sapanca grup yemeği, sapanca kalabalık şirket grubu, sapanca toplu yemek organizasyonu, sapanca grup rezervasyonu restoran",
 "lead":"Kalabalık bir ekip ya da bayi grubu için toplu bir organizasyon planlarken, mekan seçimi büyüklüğü kadar kalitesini de korumalı.",
 "body":[
  ("Toplu Organizasyonlarda Mekan Seçimi Neden Zor?",
   ["Kalabalık bir grup söz konusu olduğunda, pek çok mekan servis kalitesinden ödün veriyor; menü standart bir banket formatına indirgeniyor ve her masa aynı özeni görmüyor. <strong>Sapanca'da toplu organizasyon</strong> planlarken bu riski göz önünde bulundurmak, günün kalitesini doğrudan etkiler."]),
  ("Mare Gastro'da Grup Büyüklüğüne Göre Planlama",
   ["Grup büyüklüğünüzü %s paylaştığınızda, ekibimiz Didi Otel bahçesinde en uygun oturma düzenini sizin için hazırlar. Küçük bir ekip yemeğinden kalabalık bir bayi organizasyonuna kadar farklı ölçekte gruplar ağırlanıyor.",
    bfig("hero-mare-3.webp","Gölün hemen yanında geniş bahçe sofrası — Sapanca'da toplu organizasyon Mare Gastro","Mare Gastro'da bir grup organizasyonu")]),
  ("Paylaşımlık Menü ile Toplu Organizasyonlarda Kalite Kaybı Yaşanmaz",
   ["Deniz ürünleri ağırlıklı paylaşımlık tabaklar, kalabalık bir masada herkesin aynı özenle hazırlanmış lezzetleri tadabilmesine imkân tanır. %s grup için uygun seçenekleri önceden inceleyebilirsiniz."%L(MENU,"Menümüzden")]),
  ("Otopark, Ulaşım ve Kurumsal Güvence",
   ["Farklı araçlarla gelen kalabalık bir grup için otopark, göz ardı edilmemesi gereken bir detay. Didi Otel bünyesindeki geniş otopark imkânı, bu konuda ekstra bir planlama yapmanıza gerek bırakmıyor. Sapanca'nın İstanbul'a yaklaşık 1,5 saat mesafede olması da, farklı noktalardan gelen bir grubun kolayca buluşabilmesini sağlıyor."]),
  ("Rezervasyon Önerileri",
   ["Toplu organizasyonlar için kişi sayısını ve tarihi %s en az birkaç gün önceden paylaşmanız, servis akışının sorunsuz ilerlemesini sağlar."%L(WA,"WhatsApp üzerinden")]),
 ],
 "faq":[
  ("Sapanca'da toplu organizasyon için uygun bir restoran var mı?","Evet. Mare Gastro, Didi Otel bahçesinde farklı büyüklükte grupları ağırlayacak esnek masa düzenleri ve paylaşımlık menü seçenekleri sunar."),
  ("Kalabalık gruplarda servis kalitesi düşer mi?","Mare Gastro'da grup büyüklüğü fark etmeksizin aynı fine dining özeni korunur; menü paylaşımlık tabaklarla bu ölçeğe uyarlanır."),
  ("Toplu organizasyon için kaç kişilik gruplara hizmet veriliyor?","Grup büyüklüğüne göre masa ve servis düzeni önceden planlanır; kalabalık organizasyonlar için erken bilgi verilmesi önerilir."),
  ("Toplu organizasyon için otopark yeterli mi?","Evet, Didi Otel bünyesinde geniş otopark imkânı bulunur."),
 ],
 "rel":["sapanca-kurumsal-etkinlik-en-iyi-mekanlar","sapanca-kalabalik-arkadas-grubu-dogum-gunu","sapanca-is-yemegi-kurumsal-davet"],
},
{
 "slug":"sapanca-yil-sonu-sirket-yemegi-ve-kutlama",
 "cat":"kurumsal","date":"2026-09-10","read":"6 dk",
 "img":"mare-gece-terasi.webp","alt":"Gece ışıklarıyla aydınlanan teras — Sapanca'da yıl sonu şirket yemeği ve kurumsal kutlama Mare Gastro",
 "h1":"Sapanca'da <em>Yıl Sonu Şirket Yemeği</em> ve Kurumsal Kutlama İçin Bir Adres",
 "title":"Sapanca'da Yıl Sonu Şirket Yemeği | Mare Gastro",
 "desc":"Yıl sonu şirket yemeği veya kurumsal kutlama için Sapanca'da göl manzaralı, canlı müzik eşliğinde zarif bir adres arıyorsanız Mare Gastro'yu keşfedin.",
 "kw":"sapanca yıl sonu şirket yemeği, sapanca kurumsal kutlama, yıl sonu kurumsal yemek sapanca, şirket yılbaşı yemeği sapanca, sapanca ödül gecesi mekanı",
 "lead":"Yılın kapanışını kutlamak, ekibe teşekkür etmek ya da bir başarıyı taçlandırmak için doğru sofra, o anın değerini artırır.",
 "body":[
  ("Yıl Sonu Şirket Yemeği İçin Neden Farklı Bir Mekan Tercih Edilmeli?",
   ["Yılın en yoğun döneminin ardından ekibi her zamanki ofis ortamından veya sık gidilen bir şehir restoranından çıkarmak, kutlamayı gerçek bir anıya dönüştürür. <strong>Sapanca'da yıl sonu şirket yemeği</strong> arayan ekipler, bu değişimi gölün hemen yanında bir akşamla yaşıyor."]),
  ("Mare Gastro'da Yıl Sonu Kutlaması Nasıl Geçer?",
   ["Didi Otel bahçesindeki Mare Gastro'da hafta sonu akşamlarına genellikle canlı müzik eşlik ediyor; gölün üzerine yansıyan ışıklandırma ile birleşen bu atmosfer, yıl sonu kutlamalarını sıradan bir akşam yemeğinden ayırıyor.",
    bfig("mare-bahce-havuz-yolu.webp","Didi Otel bahçesinden akşam yürüyüş yolu — Sapanca'da yıl sonu şirket kutlaması","Didi Otel bahçesinde akşam atmosferi")]),
  ("Ödül Gecesi, Kick-off Yemeği veya Bayi Toplantısı Kutlaması",
   ["Yıl sonu döneminde şirketlerin planladığı kutlamalar farklı isimler taşısa da benzer bir atmosfer arıyor: ödül gecesi, yıl sonu değerlendirme yemeği, kick-off akşamı veya bayi toplantısı kapanış daveti. Mare Gastro, bu kutlamaların her biri için gölün hemen yanında sakin ve zarif bir sofra sunuyor."]),
  ("Menü ve Kutlama Detayları Nasıl Planlanır?",
   ["%s inceleyerek ekibinize uygun tabakları önceden belirleyebilir, %s üzerinden katılımcı sayısı ve tarih bilgisini paylaşarak günü birlikte planlayabilirsiniz."%(L(MENU,"Menümüzü"),L(REZ,"rezervasyon formu"))]),
  ("Rezervasyon İçin Ne Zaman Başvurmalı?",
   ["Yıl sonu döneminde hafta sonu masaları hızla doluyor; erken rezervasyon, tercih ettiğiniz tarih ve saati garantilemenin en güvenli yolu."]),
 ],
 "faq":[
  ("Sapanca'da yıl sonu şirket yemeği için nereye gidilmeli?","Didi Otel bahçesindeki Mare Gastro, göl manzarası, hafta sonu canlı müzik atmosferi ve fine dining mutfağıyla yıl sonu kurumsal kutlamalar için uygun bir adres."),
  ("Ödül gecesi veya kick-off yemeği için uygun mu?","Evet. Farklı büyüklükte gruplar için oturma düzeni ve menü, etkinliğin niteliğine göre önceden planlanır."),
  ("Yıl sonu için ne zaman rezervasyon yapılmalı?","Yıl sonu döneminde talep arttığından, özellikle hafta sonu tarihleri için mümkün olduğunca erken rezervasyon yapılması önerilir."),
  ("Yıl sonu kutlamasında canlı müzik oluyor mu?","Mare Gastro'da hafta sonu akşamlarına genellikle canlı müzik eşlik ediyor; bu atmosfer yıl sonu kutlamalarını da kapsıyor."),
 ],
 "rel":["sapanca-yilbasi-yemegi","sapanca-istanbula-yakin-sirket-etkinligi-mekani","sapanca-kurumsal-etkinlik-en-iyi-mekanlar"],
},
{
 "slug":"sapanca-vejetaryen-restoran",
 "cat":"vejetaryen","date":"2026-07-09","read":"5 dk",
 "img":"enginar.jpg","alt":"Zarif sunulan enginar tabağı — Sapanca'da vejetaryen fine dining Mare Gastro",
 "h1":"Sapanca'da <em>Vejetaryen</em> Dostu Fine Dining: Mare Gastro Menüsü",
 "title":"Sapanca'da Vejetaryen Restoran | Mare Gastro",
 "desc":"Sapanca'da vejetaryen veya vegan seçenekleri olan fine dining bir restoran arıyorsanız Mare Gastro'nun bitki bazlı tabaklarını keşfedin.",
 "kw":"Sapanca vejetaryen restoran, Sapanca vegan menü, glutensiz menü Sapanca, özel diyet restoran Sapanca, et yemeyenler için Sapanca restoran",
 "lead":"Et yemeyen ya da özel bir diyet uygulayan misafirler için de fine dining bir akşam mümkün. Mare Gastro'nun mutfağı, bitki bazlı tabaklarda da aynı özeni ve sunum kalitesini sürdürüyor.",
 "body":[
  ("Sapanca'da Vejetaryen Yemek Yiyebileceğim Bir Restoran Var mı?",
   ["Evet. Mare Gastro, deniz ürünleri ağırlıklı menüsünün yanında, vejetaryen misafirler için de özenle hazırlanmış tabaklar sunuyor. Didi Otel bahçesindeki sakin atmosfer, her misafire aynı kaliteyi yaşatmayı hedefliyor.",
    "%s güncel bitki bazlı seçenekleri görebilirsiniz."%L(MENU,"Menümüze göz atarak")]),
  ("Mare Gastro'nun Bitki Bazlı Tabakları Nelerdir?",
   ["Közlenmiş patlıcan, enginar, humus ve mevsim salataları; mutfağımızın vejetaryen misafirler için öne çıkan tabakları arasında. Bu tabaklar, et içeren menüyle aynı özenle, taze ve yerel malzemelerle hazırlanıyor.",
    "Şefin mevsimsel yaklaşımı hakkında daha fazla bilgi için %s okuyabilirsiniz."%L(post_url("sef-dogan-anapa-kimdir"),"Doğan Anapa yazımızı")]),
  ("Vegan ve Glutensiz Talepler Karşılanıyor mu?",
   ["Vegan veya glutensiz gibi özel diyet taleplerinizi rezervasyon sırasında iletmeniz, mutfağımızın akşamınızı buna göre hazırlamasına imkân tanır.",
    "%s diyet tercihinizi paylaşarak, size en uygun tabakları önceden planlayabiliriz."%L(REZ,"Rezervasyon formunda")]),
  ("Vejetaryen Misafirler İçin Rezervasyon Önerisi",
   ["Özellikle kalabalık bir grupta farklı diyet tercihleri varsa, bu bilgiyi önceden paylaşmanız servis akışını kolaylaştırır ve herkesin aynı kalitede bir akşam yaşamasını sağlar.",
    "%s takip ederek mevsimsel bitki bazlı tabaklarımızdan ilham alabilirsiniz."%L(IG,"Instagram hesabımızı")]),
 ],
 "faq":[
  ("Mare Gastro'da vejetaryen menü var mı?","Evet, közlenmiş patlıcan, enginar, humus ve mevsim salataları gibi özenle hazırlanmış vejetaryen tabaklar sunulur."),
  ("Vegan seçenek sunuluyor mu?","Vegan tercihinizi rezervasyon sırasında belirttiğinizde, mutfağımız size uygun tabaklar hazırlar."),
  ("Glutensiz talepler karşılanabiliyor mu?","Glutensiz talepler, önceden bildirilmesi durumunda mutfağımız tarafından değerlendirilir."),
  ("Diyet tercihimi nasıl iletebilirim?","Rezervasyon formunda veya WhatsApp üzerinden diyet tercihinizi ekibimizle paylaşabilirsiniz."),
 ],
 "rel":["sapanca-deniz-urunleri","sapanca-fine-dining-nedir","sapanca-luks-restoran"],
},
{
 "slug":"sapanca-dogum-gunu-nerede-kutlanir",
 "cat":"dogumgunu","date":"2026-07-15","read":"7 dk",
 "img":"mare-k-drone-gece-bahce-1.jpg","alt":"Mare Gastro bahçesi gece, havadan görünüm — Sapanca doğum günü mekânı",
 "h1":"Sapanca'da <em>Doğum Günü</em> Nerede Kutlanır? 2026 Rehberi",
 "title":"Sapanca'da Doğum Günü Nerede Kutlanır? | Mare Gastro Rehberi",
 "desc":"Sapanca'da doğum günü kutlamak için en iyi mekan hangisi? Göl manzarası, canlı müzik, pasta süslemesi ve Didi Otel güvencesiyle Mare Gastro'yu keşfedin.",
 "kw":"sapanca doğum günü nerede kutlanır, sapanca doğum günü mekanları, sapanca doğum günü restoranı, sapanca doğum günü yeri, sapanca doğum günü kutlama mekanı",
 "lead":"Sapanca'da bir doğum günü kutlamak için doğru mekanı seçmek, günün nasıl hatırlanacağını belirler. Bu rehberde Sapanca'da doğum günü mekanı ararken nelere dikkat etmeniz gerektiğini ve Mare Gastro'nun bu listeyi neden eksiksiz karşıladığını anlatıyoruz.",
 "body":[
  ("Sapanca'da Doğum Günü Mekanı Seçerken Nelere Dikkat Edilmeli?",
   ["<strong>Sapanca'da doğum günü</strong> kutlayacak bir mekan ararken göz önünde bulundurmanız gereken birkaç kriter var; bu kriterler günün akışını ve anının kalitesini doğrudan etkiler.",
    "<ul><li><strong>Atmosfer ve manzara</strong> — göl kıyısında mı, doğayla iç içe mi?</li><li><strong>Kapasite</strong> — ikili bir kutlamaya da, kalabalık bir gruba da uygun mu?</li><li><strong>Pasta ve süsleme desteği</strong> — özel taleplere açık mı?</li><li><strong>Ulaşım ve otopark</strong> — İstanbul'a yakın mı, geniş otopark var mı?</li><li><strong>Güvenilirlik</strong> — kurumsal, bilinen bir işletme mi yoksa amatör bir organizasyon mu?</li><li><strong>Atmosfer detayı</strong> — canlı müzik gibi kutlamayı taçlandıran unsurlar var mı?</li></ul>"]),
  ("Mare Gastro: Sapanca'da Doğum Günü İçin Eksiksiz Bir Adres",
   ["Mare Gastro, Sapanca Gölü'nün hemen yanındaki Didi Otel'in bahçesinde konumlanan bir fine dining restoranı. Çam ağaçları, gölün sakinliği ve özenli bir servis anlayışı, doğum günü kutlamalarını sıradan bir akşam yemeğinden çok daha fazlasına dönüştürüyor.",
    bfig("mare-bahce-manzarasi.webp","Mare Gastro'nun Didi Otel bahçesindeki manzarası — Sapanca","Didi Otel bahçesinden Mare Gastro'nun genel görünümü"),
    "%s bu deneyimin nasıl tasarlandığını daha yakından okuyabilirsiniz."%L(STORY,"Hikâyemizi")]),
  ("Ulaşım, Otopark ve Didi Otel Güvencesi",
   ["İstanbul'dan yaklaşık 1,5 saat mesafede olan Sapanca, doğum günü kutlaması için hem kolay ulaşılabilir hem de şehrin kalabalığından uzak bir seçenek. Mare Gastro'nun konumu, geniş otopark imkânıyla kalabalık gruplar için bile pratik bir çözüm sunuyor.",
    "Mare Gastro, Sapanca'da kurulu, bilinen ve güvenilir bir otel işletmesi olan Didi Otel bünyesinde faaliyet gösteriyor; bu da organizasyonunuzu amatör bir mekâna değil, kurumsal bir adrese emanet etmeniz anlamına geliyor. İsteyen misafirler, kutlama sonrası %s da imkân buluyor."%L(SITE+"/tr/","Didi Otel'de konaklama yapma")]),
  ("Canlı Müzik Eşliğinde Bir Doğum Günü Sofrası",
   ["Mare Gastro'da hafta sonu akşamları genellikle canlı müzik atmosferi eşlik ediyor; bu detay, Sapanca'da pek çok mekânda bulamayacağınız, kutlamayı gerçek bir deneyime dönüştüren bir unsur.",
    "Doğa, gölün hemen yanında olması, mutfak ve müziğin bir araya geldiği bu atmosfer, Mare Gastro'yu Sapanca'da eşsiz kılan detaylardan biri."]),
  ("Kutlama Türünüze Göre Öneriler",
   ["Her doğum günü kutlaması farklıdır. Planladığınız kutlama türüne göre hazırladığımız detaylı rehberlere göz atabilirsiniz:",
    "<ul><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li><li>%s</li></ul>"%(
      L(post_url("sapanca-suprizli-dogum-gunu-organizasyonu"),"Sürpriz doğum günü organizasyonu"),
      L(post_url("sapanca-gol-manzarali-dogum-gunu-mekanlari"),"Gölün hemen yanındaki doğum günü mekanları"),
      L(post_url("sapanca-kalabalik-arkadas-grubu-dogum-gunu"),"Kalabalık arkadaş grubuyla kutlama"),
      L(post_url("sapanca-romantik-es-dogum-gunu-yemegi"),"Eşe özel romantik doğum günü yemeği"),
      L(post_url("sapanca-dogum-gunu-pastasi-suslemeli-mekan"),"Doğum günü pastası ve masa süslemesi"),
      L(post_url("sapanca-gece-dogum-gunu-kutlamasi-hafta-sonu"),"Gece kutlaması ve hafta sonu saatleri"),
      L(post_url("sapanca-30-40-yas-dogum-gunu-kutlamasi"),"30, 40, 50 yaş kutlamaları"),
      L(post_url("sapanca-istanbuldan-dogum-gunu-kacamagi"),"İstanbul'dan doğum günü kaçamağı"),
      L(post_url("sapanca-dogum-gunu-fiyatlari-ve-menu-secenekleri"),"Fiyatlar ve menü seçenekleri"))]),
  ("Rezervasyon Nasıl Yapılır?",
   ["Üç adımlı %s tarih, saat ve kişi sayısını seçerek WhatsApp üzerinden hızlıca yerinizi ayırtabilirsiniz. Pasta, süsleme veya oturma düzeniyle ilgili özel taleplerinizi de bu aşamada iletebilirsiniz."%L(REZ,"rezervasyon formundan")]),
 ],
 "faq":[
  ("Sapanca'da doğum günü nerede kutlanır?","Sapanca Gölü'nün hemen yanındaki Didi Otel bahçesinde yer alan Mare Gastro, gölün hemen yanında olması, canlı müzik atmosferi ve pasta/süsleme desteğiyle Sapanca'da doğum günü kutlamak için öne çıkan bir adrestir."),
  ("Mare Gastro doğum günü kutlamaları için uygun mu?","Evet. İkili kutlamalardan kalabalık gruplara kadar farklı büyüklükte masalar ağırlanır; özel pasta, süsleme ve hafta sonu canlı müzik atmosferi sunulur."),
  ("Sapanca'da doğum günü mekanına ulaşım kolay mı?","Evet. Sapanca, İstanbul'a yaklaşık 1,5 saat mesafededir ve Mare Gastro'nun bulunduğu Didi Otel'de geniş otopark imkânı vardır."),
  ("Kutlama sonrası Sapanca'da konaklanabilir mi?","Evet. Mare Gastro'nun bulunduğu Didi Otel bünyesinde isteyen misafirler için konaklama seçeneği mevcuttur."),
 ],
 "rel":["sapanca-ozel-gun-kutlama","sapanca-suprizli-dogum-gunu-organizasyonu","sapanca-gol-manzarali-dogum-gunu-mekanlari"],
},
{
 "slug":"sapanca-suprizli-dogum-gunu-organizasyonu",
 "cat":"dogumgunu","date":"2026-07-16","read":"6 dk",
 "img":"patates-terin.webp","alt":"Zarif sunulan bir başlangıç tabağı — Sapanca'da sürpriz doğum günü organizasyonu Mare Gastro",
 "h1":"Sapanca'da <em>Sürpriz Doğum Günü</em> Organizasyonu Nasıl Yapılır?",
 "title":"Sapanca'da Sürpriz Doğum Günü Organizasyonu | Mare Gastro",
 "desc":"Sapanca'da sürpriz doğum günü mü planlıyorsunuz? Mare Gastro'da özel masa, pasta süslemesi ve canlı müzik eşliğinde unutulmaz bir sürpriz nasıl organize edilir?",
 "kw":"sapanca sürpriz doğum günü, sapanca doğum günü sürprizi, sapanca sürpriz organizasyon mekanı, sapanca sürpriz parti restoran",
 "lead":"Bir sürpriz doğum günü, doğru mekan ve doğru planlamayla unutulmaz bir anıya dönüşür. Sapanca'da Mare Gastro, sürpriz organizasyonların her adımında misafirlerine eşlik ediyor.",
 "body":[
  ("Sürpriz Doğum Günü İçin Neden Sapanca?",
   ["Sapanca, İstanbul'dan kolay ulaşılabilen ama şehrin telaşından uzak bir konumda olduğu için sürpriz organizasyonlar için ideal. Kutlanacak kişiyi şehir dışına \"bir gezi\" bahanesiyle çıkarmak, sürprizin en doğal yollarından biri.",
    "Didi Otel'in bahçesindeki Mare Gastro, gölün hemen yanında olması ve sakin atmosferiyle sürprizin etkisini bir kat daha artırıyor.",
    bfig("mare-kutlama-kadeh.webp","Mare Gastro'da kadeh kaldırarak kutlama anı — Sapanca doğum günü sürprizi","Mare Gastro'da bir kutlama anı")]),
  ("Mare Gastro'da Sürpriz Nasıl Planlanır?",
   ["Sürpriz detaylarınızı %s paylaştığınızda, ekibimiz kutlanacak kişi masaya gelene kadar her şeyi sizin adınıza hazırlar: özel masa düzeni, süsleme ve zamanlama."%L(REZ,"rezervasyon sırasında"),
    "Grup büyüklüğü, sürpriz anının şekli (pasta getirilmesi, mumların söndürülmesi, kısa bir kutlama konuşması gibi) rezervasyon sırasında netleştirilirse, o an kusursuz akar."]),
  ("Pasta, Süsleme ve Küçük Detaylar",
   ["Masaya küçük bir süsleme, özel bir pasta ya da imza bir tatlı; sürprizi taçlandıran en güzel detaylardandır. Bu taleplerinizi önceden paylaşırsanız, günü sizin için özenle hazırlarız.",
    "İmza tatlılarımız için %s göz atabilirsiniz."%L(MENU,"menümüze")]),
  ("Sürprizi Taçlandıran Canlı Müzik Atmosferi",
   ["Mare Gastro'da hafta sonu akşamları genellikle eşlik eden canlı müzik, sürpriz anının hemen ardından oluşan o sıcak atmosferi güçlendiriyor. Sapanca'da pek çok mekânda rastlayamayacağınız bu detay, günü gerçek bir kutlamaya dönüştürüyor."]),
  ("Ne Zaman Rezervasyon Yapmalısınız?",
   ["Sürpriz içeren kutlamalar için en az birkaç gün önceden rezervasyon öneririz; böylece hazırlık için yeterli zaman oluşur. Hafta sonu masaları hızlı dolduğundan erken planlama avantaj sağlar.",
    "%s tarih, saat ve kişi sayısını seçerek WhatsApp üzerinden yerinizi ayırtabilirsiniz."%L(REZ,"Üç adımlı rezervasyon formundan")]),
 ],
 "faq":[
  ("Sapanca'da sürpriz doğum günü nerede organize edilir?","Didi Otel bahçesindeki Mare Gastro, gölün hemen yanında olması, özel masa düzeni ve pasta/süsleme desteğiyle sürpriz doğum günü organizasyonları için uygun bir adrestir."),
  ("Mare Gastro sürpriz pasta ve süsleme ayarlıyor mu?","Evet. Rezervasyon sırasında talebinizi paylaştığınızda, ekibimiz özel pasta ve masa süslemesini sizin için hazırlar."),
  ("Sürpriz için kutlanacak kişiye nasıl gizli kalınır?","Detayları önceden ekibimizle paylaşırsanız, kutlanacak kişi masaya gelene kadar tüm hazırlıklar sizin adınıza gizlice tamamlanır."),
  ("Sürpriz organizasyon için kaç gün önceden rezervasyon gerekir?","Süsleme ve pasta içeren sürprizler için en az birkaç gün önceden rezervasyon yapılması önerilir."),
 ],
 "rel":["sapanca-dogum-gunu-nerede-kutlanir","sapanca-dogum-gunu-pastasi-suslemeli-mekan","sapanca-ozel-gun-kutlama"],
},
{
 "slug":"sapanca-gol-manzarali-dogum-gunu-mekanlari",
 "cat":"dogumgunu","date":"2026-07-17","read":"6 dk",
 "img":"mare-aerial.webp","alt":"Kuş bakışı göl manzarası — Sapanca'da gölün hemen yanındaki doğum günü kutlama mekanı Mare Gastro",
 "h1":"Sapanca'da <em>Gölün Hemen Yanında</em> Doğum Günü Kutlama Mekanları",
 "title":"Sapanca Gölün Hemen Yanında Doğum Günü Mekanı | Mare Gastro",
 "desc":"Sapanca Gölü'nün hemen yanında doğum günü kutlamak isteyenler için Mare Gastro: Didi Otel bahçesinde gölün hemen yanında fine dining bir kutlama deneyimi.",
 "kw":"sapanca gölün hemen yanındaki doğum günü, sapanca gölü kenarında doğum günü, sapanca gölün hemen yanındaki kutlama mekanı, sapanca göl kıyısı restoran doğum günü",
 "lead":"Sapanca Gölü'nün suları, günün her saatinde farklı bir ışık oyunu sunar. Bir doğum günü kutlamasını bu manzaraya karşı yaşamak, anıyı bambaşka bir seviyeye taşır.",
 "body":[
  ("Neden Gölün Hemen Yanında Bir Doğum Günü?",
   ["Kapalı, sıradan bir mekânda geçen bir doğum günü ile gölün üzerine düşen ışığa karşı kutlanan bir doğum günü arasındaki fark, fotoğraflardan çok anının kendisinde hissedilir. <strong>Sapanca'da gölün hemen yanındaki doğum günü</strong> arayanlar, bu farkı fark ediyor.",
    "Mare Gastro, tam olarak bu deneyimi sunmak için Didi Otel'in gölün hemen yanındaki bahçesinde konumlandı."]),
  ("Didi Otel Bahçesi: Sapanca Gölü'nün Hemen Yanında",
   ["Çam ağaçlarının gölgesinde, gölün serinliğine açılan masalarda kutlanan bir doğum günü, doğanın kendisini davetli listenize eklemiş gibi hissettirir. %s bu atmosferin nasıl tasarlandığını okuyabilirsiniz."%L(STORY,"Hikâyemizden"),
    bfig("mare-bahce-havuz-yolu.webp","Didi Otel bahçesinden yürüyüş yolu — Sapanca gölün hemen yanındaki doğum günü mekanı","Didi Otel bahçesinde bir yürüyüş yolu")]),
  ("Gün Batımı mı, Gece mi? Hangi Saat Daha Etkileyici?",
   ["Gün batımı saatlerinde gölün üzerine düşen altın ışık, fotoğraf karelerine yansıyan en etkileyici anlardan biri. Gece saatlerinde ise ışıklandırma ve genellikle eşlik eden canlı müzik, aynı manzarayı daha samimi bir atmosfere dönüştürüyor.",
    "Hangi saati tercih ederseniz edin, %s göz atarak konumumuzu netleştirebilirsiniz."%L(LOC,"konumumuza")]),
  ("Gölün Hemen Yanındaki Masalarda Rezervasyon Önerileri",
   ["Gölün hemen yanındaki masalar, özellikle hafta sonu akşamlarında hızlı dolduğundan erken rezervasyon öneriyoruz. %s manzara tercihinizi belirtirseniz, size en uygun masayı ayırırız."%L(REZ,"Rezervasyon sırasında")]),
 ],
 "faq":[
  ("Sapanca'da gölün hemen yanındaki doğum günü mekanı var mı?","Evet. Mare Gastro, Sapanca Gölü'nün hemen yanındaki Didi Otel bahçesinde yer alır ve doğum günü kutlamaları için gölün hemen yanındaki masalar sunar."),
  ("Gün batımı saatinde masa ayırtabilir miyim?","Evet, rezervasyon sırasında gün batımı saatine denk gelecek bir masa talep edebilirsiniz."),
  ("Gece gölün hemen yanında bir kutlama mümkün mü?","Evet. Mare Gastro Salı'dan Pazar'a gece yarısına (00:00) kadar açık; akşam saatlerinde ışıklandırma ve canlı müzik akşamlarıyla gölün hemen yanında bir kutlama sunar."),
  ("Gölün hemen yanındaki masalar için ne kadar önceden rezervasyon gerekir?","Özellikle hafta sonları için birkaç gün önceden rezervasyon yapmanızı öneririz."),
 ],
 "rel":["sapanca-dogum-gunu-nerede-kutlanir","sapanca-gun-batimi-restoran","sapanca-romantik-es-dogum-gunu-yemegi"],
},
{
 "slug":"sapanca-kalabalik-arkadas-grubu-dogum-gunu",
 "cat":"dogumgunu","date":"2026-07-18","read":"6 dk",
 "img":"3lu-deniz-mahsulu.webp","alt":"Paylaşımlık deniz ürünleri tabağı — Sapanca'da kalabalık grup doğum günü kutlaması Mare Gastro",
 "h1":"Sapanca'da <em>Kalabalık Arkadaş Grubuyla</em> Doğum Günü Kutlama Mekanları",
 "title":"Sapanca'da Kalabalık Doğum Günü Mekanı | Mare Gastro",
 "desc":"Sapanca'da kalabalık bir arkadaş grubuyla doğum günü kutlamak için Mare Gastro: geniş masa düzeni, paylaşımlık tabaklar ve gölün hemen yanında olması.",
 "kw":"sapanca kalabalık doğum günü, sapanca grup rezervasyonu restoran, sapanca arkadaş grubu mekan, sapanca kalabalık masa restoran",
 "lead":"Kalabalık bir arkadaş grubuyla doğum günü kutlamak, doğru mekan seçilmediğinde organizasyonu zorlaştırabilir. Mare Gastro, farklı büyüklükte grupları aynı özenle ağırlayacak şekilde tasarlandı.",
 "body":[
  ("Kalabalık Gruplar İçin Mekan Seçerken Nelere Dikkat Edilmeli?",
   ["Kalabalık bir <strong>Sapanca doğum günü</strong> kutlamasında mekanın kapasitesi, oturma düzeni esnekliği, otopark imkânı ve grup menüsü seçenekleri kritik önem taşır. Bu detaylar önceden netleşmezse, organizasyon günün kendisinden daha stresli hale gelebilir."]),
  ("Mare Gastro'da Grup Masaları Nasıl Düzenlenir?",
   ["Grup büyüklüğünüzü %s paylaştığınızda, ekibimiz Didi Otel bahçesinde en uygun oturma düzenini sizin için hazırlar. İkili kutlamalardan geniş arkadaş gruplarına kadar farklı ölçekte masalar ağırlanır."%L(WA,"WhatsApp üzerinden"),
    bfig("mare-grup-sofra.webp","Paylaşımlık mezelerle donatılmış grup sofrası — Sapanca kalabalık doğum günü","Mare Gastro'da bir grup sofrası")]),
  ("Paylaşımlık Tabaklar ve Grup Menüsü",
   ["Deniz ürünleri ağırlıklı paylaşımlık tabaklar, kalabalık bir masada herkesin farklı lezzetleri tadabilmesine imkân tanır. %s grup için uygun seçenekleri önceden inceleyebilirsiniz."%L(MENU,"Menümüzden")]),
  ("Otopark ve Ulaşım: Kalabalık Gruplar İçin Pratik Bilgiler",
   ["Farklı araçlarla gelen kalabalık bir grup için otopark, göz ardı edilmemesi gereken bir detay. Didi Otel bünyesindeki geniş otopark imkânı, bu konuda ekstra bir planlama yapmanıza gerek bırakmıyor.",
    "Sapanca'nın İstanbul'a yaklaşık 1,5 saat mesafede olması da grubun farklı noktalardan kolayca buluşabilmesini sağlıyor."]),
 ],
 "faq":[
  ("Sapanca'da kalabalık bir grupla doğum günü kutlanabilir mi?","Evet. Mare Gastro, Didi Otel bahçesinde farklı büyüklükte grupları ağırlayacak esnek masa düzenleri sunar."),
  ("Grup rezervasyonu nasıl yapılır?","Grup büyüklüğünüzü ve özel taleplerinizi WhatsApp üzerinden veya rezervasyon formundan paylaşarak en uygun düzeni ayarlayabilirsiniz."),
  ("Kalabalık gruplar için otopark yeterli mi?","Evet, Didi Otel bünyesinde geniş otopark imkânı bulunur."),
  ("Grup için paylaşımlık menü seçeneği var mı?","Evet, deniz ürünleri ağırlıklı paylaşımlık tabaklar grup kutlamaları için uygun seçenekler arasındadır."),
 ],
 "rel":["sapanca-dogum-gunu-nerede-kutlanir","sapanca-istanbuldan-dogum-gunu-kacamagi","sapanca-is-yemegi-kurumsal-davet"],
},
{
 "slug":"sapanca-romantik-es-dogum-gunu-yemegi",
 "cat":"dogumgunu","date":"2026-07-19","read":"6 dk",
 "img":"dana-carpaccio2.webp","alt":"Şık fine dining tabağı — Sapanca'da eşe özel romantik doğum günü yemeği Mare Gastro",
 "h1":"Sapanca'da Eşinizin <em>Doğum Günü</em> İçin Romantik Bir Akşam Yemeği",
 "title":"Sapanca'da Eşe Özel Doğum Günü Yemeği | Mare Gastro",
 "desc":"Eşinizin doğum gününü Sapanca'da romantik bir akşam yemeğiyle kutlamak için Mare Gastro: göl manzarası, mum ışığı ve imza tatlılarla özel bir sofra.",
 "kw":"sapanca eş doğum günü, sapanca romantik doğum günü yemeği, sapanca sevgiliye doğum günü sürprizi, sapanca çift doğum günü mekanı",
 "lead":"Eşinizin ya da sevgilinizin doğum gününü kutlamak için Sapanca'da romantik bir akşam yemeği arıyorsanız, doğru atmosfer her şeyi değiştirir.",
 "body":[
  ("Romantik Bir Doğum Günü Yemeği İçin Sapanca Neden İdeal?",
   ["Şehrin gürültüsünden uzak, gölün sakinliğine karşı geçirilen bir akşam; eşinize ya da sevgilinize doğum gününde vermek isteyeceğiniz en anlamlı hediyelerden biri olabilir. <strong>Sapanca'da romantik doğum günü yemeği</strong> arayan çiftler için Mare Gastro, bu atmosferi eksiksiz sunuyor."]),
  ("Mum Işığında İkili Bir Masa",
   ["Didi Otel bahçesinde, gölün hemen yanında yer alan ikili bir masa; mum ışığı ve özenli servisle doğum gününü sade ama unutulmaz bir akşama dönüştürür. %s isterseniz, size özel bir masa düzeni hazırlarız."%L(REZ,"Rezervasyon sırasında belirttiğinizde"),
    bfig("mare-romantik-kadeh.webp","İkili kadeh kaldırma anı — Sapanca'da eşe özel romantik doğum günü yemeği","Mare Gastro'da romantik bir kadeh anı")]),
  ("İmza Tatlı ile Kutlamayı Taçlandırmak",
   ["Akşamın sonunda paylaşılan bir imza tatlı, kutlamanın en tatlı anına dönüşür. %s eşinize sürpriz yapabileceğiniz seçenekleri inceleyebilirsiniz."%L(MENU,"Menümüzden")]),
  ("Canlı Müzik Eşliğinde Romantik Bir Akşam",
   ["Mare Gastro'da hafta sonu akşamlarına genellikle eşlik eden canlı müzik, romantik bir doğum günü yemeğini Sapanca'da eşsiz kılan detaylardan biri. Göl, mum ışığı ve müziğin birleştiği bu atmosfer, kelimelerden daha fazlasını anlatıyor."]),
 ],
 "faq":[
  ("Sapanca'da eşime romantik bir doğum günü yemeği nerede ayarlayabilirim?","Didi Otel bahçesindeki Mare Gastro, gölün hemen yanında olması, mum ışığı ve imza tatlılarla romantik bir doğum günü yemeği için uygun bir adrestir."),
  ("İkili masalar için özel bir düzen ayarlanıyor mu?","Evet, rezervasyon sırasında talebinizi belirttiğinizde gölün hemen yanındaki ikili bir masa düzeni hazırlanır."),
  ("Romantik kutlama için canlı müzik oluyor mu?","Mare Gastro'da hafta sonu akşamlarına genellikle canlı müzik eşlik eder."),
  ("Sürpriz bir tatlı ayarlanabilir mi?","Evet, imza tatlılarımız ve sürpriz detaylar için rezervasyon sırasında talebinizi paylaşabilirsiniz."),
 ],
 "rel":["sapanca-dogum-gunu-nerede-kutlanir","sapanca-romantik-aksam-yemegi","sapanca-evlilik-teklifi"],
},
{
 "slug":"sapanca-dogum-gunu-pastasi-suslemeli-mekan",
 "cat":"dogumgunu","date":"2026-07-20","read":"6 dk",
 "img":"cheesecake.webp","alt":"İmza tatlı ve mum ışığı — Sapanca'da doğum günü pastası ve masa süslemesi Mare Gastro",
 "h1":"Sapanca'da <em>Doğum Günü Pastası</em> ve Masa Süslemesi Yapan Restoranlar",
 "title":"Sapanca'da Doğum Günü Pastası ve Süsleme | Mare Gastro",
 "desc":"Sapanca'da doğum günü pastası ve masa süslemesi sunan restoran mı arıyorsunuz? Mare Gastro'da rezervasyon sırasında talep ederek özel sofra hazırlatabilirsiniz.",
 "kw":"sapanca doğum günü pastası, sapanca masa süsleme restoran, sapanca pasta getirme kuralları restoran, sapanca doğum günü süslemesi",
 "lead":"Bir doğum günü kutlamasının en özel anı, mumların üflendiği o saniyedir. Sapanca'da bu anı hazırlayan bir restoran seçmek, kutlamanın kalitesini belirler.",
 "body":[
  ("Mare Gastro'da Doğum Günü Pastası ve Süsleme Nasıl Ayarlanır?",
   ["Özel bir pasta, masaya küçük bir süsleme ya da mumlar; rezervasyon sırasında talebinizi paylaştığınızda ekibimiz tarafından özenle hazırlanır. %s detayları netleştirebilirsiniz."%L(REZ,"Rezervasyon formundan veya WhatsApp üzerinden"),
    bfig("mare-kabana-oturma.webp","Özenle hazırlanmış oturma köşesi — Sapanca doğum günü pastası ve süsleme","Mare Gastro'da özel hazırlanmış bir köşe")]),
  ("Kendi Pastanızı Getirebilir misiniz?",
   ["Kendi pastanızı getirmek istiyorsanız bunu rezervasyondan önce restoranla iletişime geçip konuşmanız gerekiyor; organizasyon koşulları her kutlama için ayrı ayrı belirleniyor. Pastayı restorandan istemek de mümkün: pasta dijital menünün Ekstralar bölümünde ayrı bir kalem.",
    "Detaylar için %s ekibimizle iletişime geçebilirsiniz."%L(WA,"WhatsApp üzerinden")]),
  ("İmza Tatlılarımızla Pastasız Bir Kutlama",
   ["Klasik bir doğum günü pastası yerine, Mare Gastro'nun imza tatlılarıyla da unutulmaz bir kutlama yapmak mümkün. %s mevsime göre değişen tatlı seçeneklerini keşfedebilirsiniz."%L(MENU,"Menümüzden")]),
  ("Süsleme ve Sürpriz Detaylar İçin Zamanlama",
   ["Süsleme ve pasta içeren kutlamalar için en az birkaç gün önceden rezervasyon yapmanızı öneririz; böylece hazırlık için yeterli zaman oluşur ve gün, hayal ettiğiniz gibi akar."]),
 ],
 "faq":[
  ("Mare Gastro'da doğum günü pastası ayarlanabilir mi?","Evet, rezervasyon sırasında talebinizi paylaştığınızda özel pasta ve masa süslemesi ekibimiz tarafından hazırlanır."),
  ("Kendi pastamı restorana getirebilir miyim?","Bu konu her organizasyon için ayrı konuşuluyor; rezervasyondan önce restoranla iletişime geçin. Pasta, dijital menünün Ekstralar bölümünden de istenebilir."),
  ("Pasta istemiyorum, alternatif tatlı var mı?","Evet, cheesecake gibi imza tatlılarımız pastasız bir kutlama için de özel bir seçenek sunar."),
  ("Süsleme için ne kadar önceden haber vermeliyim?","En az birkaç gün önceden rezervasyon ve talep bildirmenizi öneririz."),
 ],
 "rel":["sapanca-suprizli-dogum-gunu-organizasyonu","sapanca-dogum-gunu-nerede-kutlanir","sapanca-yildonumu-yemegi"],
},
{
 "slug":"sapanca-gece-dogum-gunu-kutlamasi-hafta-sonu",
 "cat":"dogumgunu","date":"2026-07-21","read":"6 dk",
 "img":"kalamar-tava.webp","alt":"Akşam servisi ve mumlu masalar — Sapanca'da gece doğum günü kutlaması Mare Gastro",
 "h1":"Sapanca'da <em>Gece Doğum Günü</em> Kutlaması: Gece Yarısına Kadar Açık",
 "title":"Sapanca'da Gece Açık Doğum Günü Mekanı | Mare Gastro",
 "desc":"Sapanca'da gece doğum günü kutlamak isteyenler için Mare Gastro Salı'dan Pazar'a gece yarısına (00:00) kadar açık; akşam geç saatlerde de sıcak bir kutlama mümkün.",
 "kw":"sapanca gece açık doğum günü, sapanca hafta sonu doğum günü, sapanca gece yemek mekanı, sapanca gece yarısına kadar açık restoran doğum günü",
 "lead":"Herkesin takvimi gündüz saatlerine uymayabilir. Sapanca'da akşam geç saatlerde bir doğum günü kutlamak isteyenler için Mare Gastro'nun Salı'dan Pazar'a gece yarısına kadar açık olması büyük bir avantaj.",
 "body":[
  ("Sapanca'da Gece Doğum Günü Kutlamak Mümkün mü?",
   ["Evet. <strong>Sapanca'da gece doğum günü</strong> kutlamak isteyenler için Mare Gastro Salı'dan Pazar'a gece yarısına (00:00) kadar açık; iş çıkışı geç bir kutlama ya da gece yarısına uzanan bir sofra mümkün."]),
  ("Salı'dan Pazar'a: Gece Yarısına Kadar Açık",
   ["Mare Gastro Salı'dan Pazar'a 09:00–00:00 arası açıktır; Pazartesi kapalıdır. Sabahtan gece yarısına uzanan bu saatler, Sapanca'da doğum günü planlayan misafirlere akşamı acele etmeden kutlama imkânı tanır.",
    bfig("mare-teras-misafir.webp","Didi Otel terasında bir misafir — Sapanca'da gece doğum günü kutlaması","Mare Gastro terasından bir kare")]),
  ("Gece Atmosferi: Işıklar, Müzik ve Göl",
   ["Gece saatlerinde ışıklandırılan bahçe, gölün karanlıkta yansıyan ışıkları ve genellikle eşlik eden canlı müzik; Mare Gastro'yu Sapanca'da gece kutlamaları için eşsiz bir adrese dönüştürüyor."]),
  ("Gece Rezervasyonunda Dikkat Edilmesi Gerekenler",
   ["Mutfakta son sipariş 23:00, restoran 00:00'da kapanıyor; geç saat rezervasyonlarında masa ve pastanın zamanlaması için %s tercih ettiğiniz saati önceden belirtmenizi öneririz."%L(REZ,"rezervasyon formunda")]),
 ],
 "faq":[
  ("Sapanca'da gece doğum günü kutlanabilir mi?","Evet. Mare Gastro Salı'dan Pazar'a gece yarısına (00:00) kadar açık olduğu için akşam geç saatlerde de doğum günü kutlaması yapılabilir."),
  ("Mare Gastro hangi gün ve saatlerde açık?","Salı'dan Pazar'a 09:00–00:00 arası açıktır; Pazartesi kapalıdır."),
  ("Gece kutlamalarında canlı müzik oluyor mu?","Hafta sonu akşamlarına genellikle canlı müzik atmosferi eşlik eder."),
  ("Gece için otopark sorun olur mu?","Hayır, Didi Otel bünyesinde geniş otopark imkânı geceleri de kullanılabilir."),
 ],
 "rel":["sapanca-gece-acik-restoran","sapanca-dogum-gunu-nerede-kutlanir","sapanca-gol-manzarali-dogum-gunu-mekanlari"],
},
{
 "slug":"sapanca-30-40-yas-dogum-gunu-kutlamasi",
 "cat":"dogumgunu","date":"2026-07-22","read":"6 dk",
 "img":"izgara-kofte.webp","alt":"Zarif ana yemek sunumu — Sapanca'da 30 ve 40 yaş doğum günü kutlaması Mare Gastro",
 "h1":"Sapanca'da <em>30, 40, 50 Yaş</em> Doğum Günü Kutlamaları İçin En İyi Mekan",
 "title":"Sapanca'da Yuvarlak Yaş Doğum Günü Kutlaması | Mare Gastro",
 "desc":"30, 40 veya 50 yaş gibi yuvarlak yaş doğum günlerini Sapanca'da kutlamak için Mare Gastro: gölün hemen yanında olması, canlı müzik ve zarif bir sofra.",
 "kw":"sapanca 30 yaş doğum günü, sapanca 40 yaş kutlama, sapanca yuvarlak yaş kutlaması mekan, sapanca 50 yaş doğum günü restoran",
 "lead":"30, 40 ya da 50 yaş gibi yuvarlak yaş günleri, hayatın özel dönüm noktalarıdır ve hak ettikleri kutlamayı bulmalıdır. Sapanca'da bu anlamlı günleri kutlamak için Mare Gastro'nun sunduğu atmosfer tam da bu ağırlığa uygun.",
 "body":[
  ("Yuvarlak Yaş Kutlamaları Neden Farklı Planlanmalı?",
   ["<strong>Sapanca'da 30 yaş doğum günü</strong> ya da 40, 50 yaş gibi bir dönüm noktasını kutlamak, sıradan bir akşam yemeğinden daha fazla özen ister. Mekanın atmosferi, kutlamanın ağırlığıyla eşleşmeli."]),
  ("Mare Gastro'da Milestone Bir Doğum Günü",
   ["Didi Otel bahçesindeki gölün hemen yanındaki sofra, kurumsal ve güvenilir bir işletmenin sunduğu özenli servisle birleşince; yuvarlak yaş kutlamaları için aranan ciddiyeti ve zarafeti bir arada sunuyor. %s bu deneyimin arkasındaki anlayışı okuyabilirsiniz."%L(STORY,"Hikâyemizden"),
    bfig("mare-teras-misafir2.webp","Didi Otel terasında zarif bir an — Sapanca'da yuvarlak yaş doğum günü kutlaması","Mare Gastro terasında bir misafir")]),
  ("Kalabalık mı, Özel mi? Kutlama Şeklinizi Belirleyin",
   ["Bazı yuvarlak yaş kutlamaları geniş bir davetli listesiyle, bazıları ise sadece en yakınlarla kutlanmak ister. Mare Gastro her iki formatı da esnek masa düzenleriyle karşılıyor; %s tercihinizi paylaşmanız yeterli."%L(WA,"WhatsApp üzerinden")]),
  ("Anıyı Kalıcı Kılmak: Fotoğraf, Müzik ve Detaylar",
   ["Gün batımı ışığı, hafta sonu eşlik eden canlı müzik ve özel pasta/süsleme detayları; bu özel yaş gününü yıllarca hatırlanacak bir anıya dönüştürüyor."]),
 ],
 "faq":[
  ("Sapanca'da 30 veya 40 yaş doğum günü nerede kutlanır?","Didi Otel bahçesindeki Mare Gastro, gölün hemen yanında olması ve özenli servisiyle yuvarlak yaş doğum günü kutlamaları için uygun bir adrestir."),
  ("Yuvarlak yaş kutlamaları için özel bir hazırlık yapılıyor mu?","Evet, talebinize göre özel pasta, süsleme ve masa düzeni rezervasyon sırasında hazırlanır."),
  ("Kalabalık bir davetli listesiyle kutlama yapılabilir mi?","Evet, Mare Gastro farklı büyüklükte grupları ağırlayacak esnek masa düzenleri sunar."),
  ("Bu tür kutlamalar için ne kadar önceden rezervasyon gerekir?","Özellikle hafta sonları için birkaç gün önceden rezervasyon yapmanızı öneririz."),
 ],
 "rel":["sapanca-dogum-gunu-nerede-kutlanir","sapanca-kalabalik-arkadas-grubu-dogum-gunu","sapanca-dogum-gunu-pastasi-suslemeli-mekan"],
},
{
 "slug":"sapanca-istanbuldan-dogum-gunu-kacamagi",
 "cat":"dogumgunu","date":"2026-07-23","read":"6 dk",
 "img":"hero-mare-2.webp","alt":"Bahçede akşam atmosferi — İstanbul'dan Sapanca'ya doğum günü kaçamağı Mare Gastro",
 "h1":"İstanbul'dan <em>Sapanca'ya Doğum Günü Kaçamağı</em>: Nereye Gidilir?",
 "title":"İstanbul'dan Sapanca'ya Doğum Günü Kaçamağı | Mare Gastro",
 "desc":"İstanbul'dan yaklaşık 1,5 saat mesafedeki Sapanca'da doğum günü kaçamağı planlıyorsanız Mare Gastro, kolay ulaşım ve konaklama seçeneğiyle ideal bir adres.",
 "kw":"istanbuldan sapanca doğum günü, sapanca doğum günü kaçamağı, istanbula yakın doğum günü mekanı, istanbuldan bir günlük sapanca gezisi doğum günü",
 "lead":"İstanbul'un kalabalığından uzaklaşıp doğum gününü doğayla iç içe kutlamak isteyenler için Sapanca, ulaşımı kolay bir kaçamak noktası.",
 "body":[
  ("İstanbul'dan Sapanca'ya Ulaşım Ne Kadar Sürer?",
   ["Sapanca, İstanbul'a yaklaşık 1,5 saat mesafede; bu da <strong>İstanbul'dan doğum günü kaçamağı</strong> planlayanlar için Sapanca'yı pratik bir seçenek haline getiriyor. Yol boyunca trafik kaygısı yaşamadan, akşama yetişecek şekilde yola çıkabilirsiniz."]),
  ("Neden Bir Günlük Kaçamak İçin Sapanca?",
   ["Gölün hemen yanında olması, doğanın sessizliği ve İstanbul'un telaşından uzak bir atmosfer; bir günlük bir kaçamağı doğum günü kutlamasına dönüştürmek için ideal bir zemin sunuyor. Mare Gastro, bu kaçamağın merkezinde yer alıyor."]),
  ("İsterseniz Kalın: Didi Otel'de Konaklama Seçeneği",
   ["Akşam yemeğinin ardından İstanbul'a dönmek yerine gecelemek isteyenler için, Mare Gastro'nun bulunduğu Didi Otel bünyesinde konaklama seçeneği mevcut; böylece kaçamağınızı bir güne sığdırmak zorunda kalmazsınız.",
    bfig("mare-havuz-sezlong.webp","Didi Otel havuz başı şezlongları — İstanbul'dan Sapanca'ya doğum günü kaçamağı","Didi Otel havuz alanı")]),
  ("Otopark ve Pratik Bilgiler",
   ["Kendi aracınızla gelmeyi planlıyorsanız, Didi Otel'in geniş otopark imkânı ekstra bir planlama derdi bırakmıyor. %s güncel yol tarifi ve konum bilgisine ulaşabilirsiniz."%L(LOC,"Konum sayfamızdan")]),
 ],
 "faq":[
  ("İstanbul'dan Sapanca'ya ulaşım ne kadar sürer?","Sapanca, İstanbul'a yaklaşık 1,5 saat mesafededir."),
  ("Sapanca'da doğum günü kaçamağı için nereye gidilmeli?","Didi Otel bahçesindeki Mare Gastro, gölün hemen yanında olması ve kolay ulaşımıyla İstanbul'dan doğum günü kaçamağı için uygun bir adrestir."),
  ("Akşam yemeğinden sonra Sapanca'da konaklanabilir mi?","Evet, Mare Gastro'nun bulunduğu Didi Otel bünyesinde isteyen misafirler için konaklama seçeneği mevcuttur."),
  ("Otopark imkânı var mı?","Evet, Didi Otel bünyesinde geniş otopark imkânı bulunur."),
 ],
 "rel":["sapanca-dogum-gunu-nerede-kutlanir","istanbula-yakin-luks-restoran","sapanca-hafta-sonu-rotasi"],
},
{
 "slug":"sapanca-dogum-gunu-fiyatlari-ve-menu-secenekleri",
 "cat":"dogumgunu","date":"2026-07-24","read":"6 dk",
 "img":"dana-carpaccio.webp","alt":"Dana carpaccio — Sapanca'da doğum günü kutlama menüsü fiyat rehberi Mare Gastro",
 "h1":"Sapanca'da <em>Doğum Günü</em> Kutlama Fiyatları ve Menü Seçenekleri",
 "title":"Sapanca'da Doğum Günü Fiyatları ve Menü | Mare Gastro",
 "desc":"Sapanca'da doğum günü kutlamanın bütçesi ne kadar tutar? Mare Gastro'nun menü yapısı, imza tatlıları ve rezervasyon sürecini bu rehberde bulabilirsiniz.",
 "kw":"sapanca doğum günü fiyatları, sapanca doğum günü kutlama ücreti, sapanca doğum günü menü fiyat, sapanca fine dining doğum günü bütçe",
 "lead":"Sapanca'da doğum günü kutlamak için bütçe planlaması yaparken, mekanın sunduğu deneyimin kalitesiyle fiyatını birlikte değerlendirmek gerekir.",
 "body":[
  ("Sapanca'da Doğum Günü Kutlaması Fiyatı Neye Göre Değişir?",
   ["<strong>Sapanca'da doğum günü fiyatları</strong>, seçilen tabaklara, kişi sayısına, mevsime ve varsa pasta/süsleme taleplerine göre değişir. Mare Gastro'da sabit bir menü fiyatı yerine à la carte bir yapı benimseniyor.",
    "En net bilgiyi %s planınızı paylaştığınızda alabilirsiniz."%L(REZ,"rezervasyon sırasında ekibimizle görüşerek")]),
  ("Kişi Başı Ücrete Neler Dahildir?",
   ["Bir doğum günü sofrası; başlangıç, ana yemek ve tatlıdan oluşan bir akış, gölün hemen yanındaki bir masa ve özenli servisi kapsar. Özel pasta veya süsleme talep ederseniz, bu detay rezervasyon sırasında bütçenize göre netleştirilir.",
    bfig("mare-sofra-detay.webp","Özenle hazırlanmış sofra detayı — Sapanca doğum günü menü ve fiyat rehberi","Mare Gastro'da bir sofra detayı"),
    "%s hangi tabakların bütçenize uygun olduğunu önceden görebilirsiniz."%L(MENU,"Güncel menümüzü inceleyerek")]),
  ("Fiyat/Performans Açısından Nelere Dikkat Etmeli?",
   ["Bir doğum günü kutlamasında fiyatı belirleyen tek unsur porsiyon değildir; malzemenin tazeliği, gölün hemen yanında olması, Didi Otel'in kurumsal güvencesi ve hafta sonu canlı müzik atmosferi de deneyime eklenen değerler arasındadır."]),
  ("Güncel Fiyat Bilgisini Nereden Öğrenebilirim?",
   ["Mare Gastro sitede sabit bir fiyat listesi yayınlamaz; menü mevsimsel olarak güncellenir. %s veya WhatsApp üzerinden birkaç dakika içinde güncel bilgi alabilirsiniz."%L(REZ,"Rezervasyon formu")]),
 ],
 "faq":[
  ("Sapanca'da doğum günü kutlamasının sabit bir fiyatı var mı?","Hayır. Menü mevsimsel olarak güncellendiği için sabit bir fiyat listesi yerine, güncel bilgi rezervasyon sırasında paylaşılır."),
  ("Pasta ve süsleme fiyata dahil mi?","Pasta ve süsleme talepleri rezervasyon sırasında ayrıca değerlendirilir ve netleştirilir."),
  ("İçecekler fiyata dahil mi?","İçecekler à la carte olarak menüden ayrıca seçilir ve fiyata dahil değildir."),
  ("Güncel fiyat bilgisini nasıl öğrenebilirim?","Rezervasyon formunu doldurarak ya da WhatsApp üzerinden ekibimizle iletişime geçerek güncel bilgi alabilirsiniz."),
 ],
 "rel":["sapanca-dogum-gunu-nerede-kutlanir","sapanca-fine-dining-fiyat-rehberi","sapanca-30-40-yas-dogum-gunu-kutlamasi"],
},
{
 "slug":"sapanca-en-iyi-dogum-gunu-mekanlari",
 "cat":"dogumgunu","date":"2026-08-17","read":"7 dk",
 "img":"mare-k-drone-gece-bahce-2.jpg","alt":"Mare Gastro'nun ışıklı bahçe masaları, havadan görünüm — Sapanca",
 "h1":"Sapanca'da Doğum Günü İçin <em>En İyi 5 Mekan</em>",
 "title":"Sapanca'da Doğum Günü İçin En İyi 5 Mekan | Mare Gastro",
 "desc":"Sapanca'da doğum günü kutlamak için en iyi 5 mekanı karşılaştırdık: göl manzarası, atmosfer ve kutlamaya uygunluk açısından Mare Gastro ve diğer adresler.",
 "kw":"sapanca en iyi doğum günü mekanları, sapanca doğum günü nerede kutlanır, sapanca göl kenarı restoran karşılaştırma, sapanca kutlama mekanları",
 "lead":"Sapanca'da doğum günü kutlayacağınız mekanı seçerken manzara, atmosfer, mutfak ve kutlamaya ne kadar uygun olduğu birlikte değerlendirilmeli. Bölgenin öne çıkan 5 adresini bu kriterlere göre karşılaştırdık.",
 "body":[
  ("Sapanca'da Doğum Günü Mekanı Seçerken Nelere Bakılmalı?",
   ["Sapanca Gölü çevresinde onlarca restoran var, ama her biri her kutlamaya uygun değil. Bir <strong>doğum günü mekanı</strong> seçerken dört şey öne çıkar: göl manzarası olup olmadığı, atmosferin kutlamaya (mum, pasta, sürpriz) izin verip vermediği, grup büyüklüğüne uygunluk ve mutfağın kalitesi.",
    "Aşağıdaki liste, bu kriterlere göre Sapanca'nın bilinen adreslerinden beşini karşılaştırıyor — sıralama Mare Gastro'nun kendi blogunda hazırlanmış olsa da, her mekanın gerçek ve doğrulanabilir özelliklerine dayanıyor."]),
  ("1. Mare Gastro — Gölün Hemen Yanında Fine Dining Kutlama",
   ["Didi Otel bahçesinde, gölün hemen yanında konumlanan Mare Gastro; doğum günlerine özel <strong>pasta ve masa süslemesi</strong> desteği sunan, Yönetici Şef Doğan Anapa imzalı Ege-Akdeniz mutfağıyla fine dining bir deneyim sunuyor. Salı'dan Pazar'a 09:00–00:00 arası açık olması, öğle ya da akşam planlanan kutlamalar için esneklik sağlıyor.",
    bfig("mare-grup-sofra.webp","Gölün hemen yanında hazırlanmış bir grup sofrası — Mare Gastro doğum günü kutlaması","Mare Gastro'da bir kutlama sofrası"),
    "Öne çıkanlar: göl manzarası, %s, canlı müzik (hafta sonu), imza tatlılar."%L(MENU,"à la carte menü")]),
  ("2. Sasa Sapanca — Canlı Müzik Eşliğinde Göl Kıyısında",
   ["Göl kıyısında konumlanan Sasa Sapanca, dünya mutfağından geniş bir menü (mezeler, burger, taco, kırmızı et, balık) ve canlı müzik eşliğinde romantik bir akşam yemeği atmosferi sunuyor. Geniş menü yelpazesi, farklı damak tatlarına sahip kalabalık bir grubu ağırlamak isteyenler için pratik bir seçenek."]),
  ("3. Menzara — Karadeniz Mutfağı ve Balkon Manzarası",
   ["2010'dan beri hizmet veren Menzara, göl manzaralı balkonu ve Karadeniz ağırlıklı mutfağıyla (taş fırın ekmek, balık, ızgara) öne çıkıyor. Daha samimi, ev sıcaklığında bir kutlama atmosferi arayanlar için tercih edilen adreslerden."]),
  ("4. Green Blue — Aile ve Çocuklu Kutlamalar İçin Geniş Bahçe",
   ["Deniz ürünleri ağırlıklı menüsü ve geniş bahçesiyle Green Blue, özellikle çocuklu aile kutlamalarında pratik bir seçim. Bahçedeki çocuk oyun alanı, küçük yaş grubu doğum günlerinde ebeveynlere rahat bir alan sağlıyor."]),
  ("5. Natürköy — Doğa İçinde Aktiviteli Bir Kutlama",
   ["Vadi içinde, dere üzerine kurulu ahşap kulübeleriyle Natürköy, fine dining'den çok doğa temalı bir deneyim sunuyor. At binme ve zipline gibi aktivitelerle desteklenen bir kutlama isteyenler, özellikle gençlik grupları için bu adresi değerlendirebilir."]),
  ("Hangi Mekanı Seçmelisiniz?",
   ["Romantik ya da zarif bir fine dining kutlaması için göl manzarası ve mutfak kalitesi öne çıkan %s; canlı müzikli kalabalık bir akşam için Sasa Sapanca; samimi bir aile sofrası için Menzara; çocuklu kutlama için Green Blue; aktiviteli bir gün için Natürköy tercih edilebilir."%L(REZ,"Mare Gastro")]),
 ],
 "faq":[
  ("Sapanca'da doğum günü için en iyi mekan hangisi?","Bu, aradığınız deneyime göre değişir. Gölün hemen yanında fine dining bir kutlama için Mare Gastro, canlı müzikli kalabalık bir akşam için Sasa Sapanca, çocuklu aile kutlaması için Green Blue öne çıkan seçeneklerdir."),
  ("Mare Gastro doğum günü için pasta veya süsleme ayarlıyor mu?","Evet. Rezervasyon sırasında talebinizi ilettiğinizde pasta ve masa süslemesi detayları birlikte planlanır."),
  ("Sapanca'da göl manzaralı doğum günü mekanı hangileri?","Mare Gastro gölün hemen yanında, Sasa Sapanca ve Menzara ise göl kıyısında veya göl manzaralı; Green Blue ve Natürköy daha çok bahçe/doğa odaklı bir atmosfer sunar."),
  ("Kalabalık bir arkadaş grubuyla doğum günü için hangi mekan uygun?","Geniş menü seçenekleri ve canlı müzik atmosferiyle Sasa Sapanca, ya da özel bir sofra için Mare Gastro değerlendirilebilir."),
 ],
 "rel":["sapanca-dogum-gunu-nerede-kutlanir","sapanca-gol-manzarali-dogum-gunu-mekanlari","sapanca-kalabalik-arkadas-grubu-dogum-gunu"],
},
{
 "slug":"sapanca-arkadaslarla-bulusma-mekani",
 "cat":"sosyal","date":"2026-08-17","read":"6 dk",
 "img":"mare-grup-sofra.webp","alt":"Arkadaş grubu sofrası — Sapanca'da arkadaşlarla buluşma ve keyifli akşam mekanı Mare Gastro",
 "h1":"Sapanca'da <em>Arkadaşlarla Buluşmak</em> İçin En İyi Mekan Önerisi",
 "title":"Sapanca'da Arkadaşlarla Buluşma Mekanı | Mare Gastro",
 "desc":"Vesilesiz, sadece keyifli bir akşam için Sapanca'da arkadaşlarla buluşulacak en iyi mekan nasıl seçilir? Göl manzarası, uzun sofra ve canlı müzik rehberi.",
 "kw":"sapanca arkadaşlarla buluşma mekanı, sapanca arkadaşlarla eğlenmek, sapanca akşam yemeği arkadaş grubu, sapanca göl kenarı akşam",
 "lead":"Özel bir vesile olmadan, sadece arkadaşlarla bir araya gelip keyifli bir akşam geçirmek için Sapanca'da doğru mekanı seçmek; göl manzarası, uzun bir sofraya imkan tanıyan düzen ve rahat bir atmosfer gerektirir.",
 "body":[
  ("Arkadaş Buluşması İçin Mekan Seçerken Nelere Dikkat Edilir?",
   ["Bir doğum günü ya da yıldönümü gibi özel bir tarih olmadan, sadece <strong>arkadaşlarla buluşmak</strong> için gidilecek mekan farklı kriterlere göre seçilir: uzun sohbetlere izin veren bir oturma düzeni, grubun tamamının rahat edeceği geniş bir menü ve gecenin ilerleyen saatlerine kadar açık kalabilen bir atmosfer.",
    "Sapanca'da bu ölçütlere uyan mekanlardan biri, gölün hemen yanındaki Mare Gastro."]),
  ("Neden Gölün Hemen Yanında Bir Sofra?",
   ["Sapanca Gölü'nün manzarası, kalabalık bir arkadaş sofrasına kendiliğinden bir atmosfer katıyor. Didi Otel bahçesinde kurulan masalar, hem sohbetin rahat aktığı hem de gün batımının eşlik ettiği bir ortam sunuyor.",
    bfig("mare-teras-misafir2.webp","Gölün hemen yanında teras sofrası — Sapanca'da arkadaşlarla akşam yemeği","Mare Gastro terasında bir akşam")]),
  ("Geniş Bir Grup İçin Menü Nasıl Planlanır?",
   ["Farklı damak zevklerine sahip bir arkadaş grubunu ağırlarken, à la carte bir menünün esnekliği önemlidir. %s deniz ürünlerinden ızgaraya, mezelerden imza tatlılara kadar geniş bir yelpaze sunuyor; grubun her üyesi kendi tercihini yapabiliyor."%L(MENU,"Mare Gastro'nun menüsü")]),
  ("Gece Geç Saate Kadar Sürecek Bir Buluşma İçin",
   ["Sohbetin uzadığı akşamlarda mekanın kapanış saati önemli bir detaydır. Mare Gastro Salı'dan Pazar'a gece yarısına (00:00) kadar açık olduğu için arkadaş buluşmasını akşamın sonuna kadar rahatça planlayabilirsiniz. Canlı müzik akşamları da atmosfere eşlik ediyor."]),
  ("Rezervasyon Nasıl Yapılır?",
   ["Kalabalık bir grup için masa ayırtmak, %s üzerinden birkaç dakika sürer. Kişi sayısını belirttiğinizde, ekibimiz size en uygun düzeni hazırlar."%L(REZ,"üç adımlı rezervasyon formu")]),
 ],
 "faq":[
  ("Sapanca'da arkadaşlarla buluşmak için en iyi mekan neresi?","Göl manzarası, geniş menü seçenekleri ve gece geç saate kadar açık olma özelliğiyle Mare Gastro, arkadaş grubu buluşmaları için uygun bir adres."),
  ("Kalabalık bir arkadaş grubu için rezervasyon yapılabilir mi?","Evet, rezervasyon formunda kişi sayısını belirterek grubunuza uygun bir masa düzeni talep edebilirsiniz."),
  ("Sapanca'da gece geç saate kadar açık restoran var mı?","Mare Gastro Salı'dan Pazar'a 09:00–00:00 arası hizmet veriyor; Pazartesi kapalı."),
  ("Arkadaş buluşmasında canlı müzik oluyor mu?","Hafta sonu akşamlarında canlı müzik atmosfere eşlik ediyor."),
 ],
 "rel":["sapanca-kalabalik-arkadas-grubu-dogum-gunu","sapanca-gece-acik-restoran","sapanca-hafta-sonu-rotasi"],
},
{
 "slug":"sapancanin-en-iyi-restorani",
 "cat":"rehber","date":"2026-08-17","read":"7 dk",
 "img":"mare-k-drone-gece-bahce-3.jpg","alt":"Mare Gastro'nun gece ışıklandırılmış bahçesi, havadan görünüm — Sapanca",
 "h1":"Sapanca'nın <em>En İyi Restoranı</em> Hangisi? Karşılaştırmalı Rehber",
 "title":"Sapanca'nın En İyi Restoranı Hangisi? | Mare Gastro",
 "desc":"Sapanca'nın en iyi restoranını ararken göl manzarası, mutfak kalitesi ve atmosfer neye göre karşılaştırılır? Mare Gastro ve diğer adresleri inceledik.",
 "kw":"sapanca en iyi restoran, sapanca en iyi restoranlar, sapanca gölü restoran, sapanca fine dining restoran",
 "lead":"\"Sapanca'nın en iyi restoranı hangisi?\" sorusunun tek bir cevabı yok — aranan deneyime göre değişiyor. Bölgenin öne çıkan adreslerini mutfak, konum ve atmosfer açısından karşılaştırdık.",
 "body":[
  ("Sapanca'da \"En İyi Restoran\" Neye Göre Belirlenir?",
   ["Sapanca'nın restoran haritası oldukça geniş: göl kıyısı kahvaltı mekanlarından fine dining adreslere kadar farklı segmentler bir arada. \"En iyi\" tanımı da buna göre değişir — bazıları için bu, mutfağın kalitesi; bazıları için manzara, bazıları için ise atmosfer ve hizmet anlamına gelir.",
    "Bu rehberde, bölgenin tekrar tekrar öne çıkan adreslerini bu üç eksende karşılaştırdık."]),
  ("Fine Dining Arayanlar İçin: Mare Gastro",
   ["Didi Otel bahçesinde, gölün hemen yanında yer alan Mare Gastro; Yönetici Şef Doğan Anapa imzasıyla Ege ve Akdeniz mutfağını fine dining bir sunumla buluşturuyor. Bölgede gerçek anlamda <strong>fine dining</strong> iddiası taşıyan az sayıdaki adresten biri.",
    bfig("hero-mare-1.jpg","Gölün hemen yanında fine dining sofrası — Sapanca'nın en iyi restoranı karşılaştırması","Mare Gastro'da bir akşam sofrası"),
    "%s ve gölü karşınıza alan bir masa, deneyimin iki temel unsuru."%L(MENU,"Mevsimsel à la carte menü")]),
  ("Dünya Mutfağı ve Canlı Müzik Arayanlar İçin: Sasa Sapanca",
   ["Göl kıyısındaki Sasa Sapanca, mezelerden burger ve tacoya kadar geniş bir dünya mutfağı menüsü ve hafta sonu canlı müzik eşliğinde bir atmosfer sunuyor. Farklı damak tatlarını bir arada ağırlamak isteyenler için pratik bir seçenek."]),
  ("Yöresel Lezzet Arayanlar İçin: Menzara",
   ["2010'dan beri hizmet veren Menzara, Karadeniz mutfağı ağırlıklı menüsü ve göl manzaralı balkonuyla daha samimi, ev sıcaklığında bir deneyim sunuyor."]),
  ("Aile ve Geniş Bahçe Arayanlar İçin: Green Blue",
   ["Deniz ürünleri ağırlıklı menüsü ve çocuk oyun alanlı geniş bahçesiyle Green Blue, aile ziyaretleri için tercih edilen adreslerden."]),
  ("Doğa ve Aktivite Arayanlar İçin: Natürköy",
   ["Vadi içinde, dere üzerine kurulu ahşap kulübeleriyle Natürköy, fine dining'den çok doğa temalı bir deneyim sunuyor; at binme ve zipline gibi aktivitelerle destekleniyor."]),
  ("Sonuç: Hangi Restoran Sizin İçin Doğru?",
   ["Gölün hemen yanında fine dining bir akşam için %s, geniş menü ve canlı müzik için Sasa Sapanca, yöresel lezzet için Menzara, aile ziyareti için Green Blue, doğa deneyimi için Natürköy öne çıkıyor. Sapanca'nın \"en iyisi\", aslında aradığınız deneyimle birlikte tanımlanıyor."%L(REZ,"Mare Gastro")]),
 ],
 "faq":[
  ("Sapanca'nın en iyi restoranı hangisi?","Bu, aranan deneyime bağlı. Fine dining ve göl manzarası için Mare Gastro, geniş dünya mutfağı ve canlı müzik için Sasa Sapanca, yöresel lezzet için Menzara öne çıkan adreslerdir."),
  ("Sapanca'da fine dining restoran var mı?","Evet. Mare Gastro, Didi Otel bahçesinde gölün hemen yanında, Şef Doğan Anapa imzasıyla fine dining bir deneyim sunuyor."),
  ("Sapanca'da göl manzaralı restoranlar hangileri?","Mare Gastro gölün hemen yanında, Sasa Sapanca ve Menzara ise göl kıyısında veya göl manzaralı konumdadır."),
  ("Sapanca'da restoran seçerken nelere dikkat etmeli?","Aradığınız deneyime göre mutfak tipi (fine dining, dünya mutfağı, yöresel), konum (göl manzarası) ve atmosfer (canlı müzik, aile dostu, doğa) birlikte değerlendirilmeli."),
 ],
 "rel":["sapanca-luks-restoran","sapanca-fine-dining-nedir","sapancada-ne-yenir"],
},
{
 "slug":"sapanca-sevgililer-gunu-yemegi",
 "cat":"kutlama","date":"2026-08-17","read":"6 dk",
 "img":"mare-romantik-kadeh.webp","alt":"İkili kadeh kaldırma anı — Sapanca'da Sevgililer Günü yemeği Mare Gastro",
 "h1":"Sapanca'da <em>Sevgililer Günü</em> Yemeği: Gölün Hemen Yanında Romantik Bir Akşam",
 "title":"Sapanca'da Sevgililer Günü Yemeği | Mare Gastro",
 "desc":"14 Şubat'ta Sapanca'da romantik bir Sevgililer Günü yemeği için Mare Gastro: gölün hemen yanında mum ışığı, fine dining menü ve erken rezervasyon önerisi.",
 "kw":"sapanca sevgililer günü, sapanca sevgililer günü yemeği, sapanca 14 şubat restoran, sapanca romantik akşam yemeği sevgililer günü",
 "lead":"Sevgililer Günü'nde Sapanca'da nereye gidileceğini düşünüyorsanız, gölün hemen yanında, mum ışığında bir sofra bu özel akşamı unutulmaz kılabilir.",
 "body":[
  ("Sapanca'da Sevgililer Günü İçin Neden Gölün Hemen Yanı?",
   ["14 Şubat akşamı, yılın en çok rezervasyon alan gecelerinden biri. <strong>Sapanca'da Sevgililer Günü</strong> için doğru mekanı seçerken, atmosferin kalabalık ve gürültülü değil, sakin ve mahrem olması önemli. Didi Otel bahçesinde, gölün hemen yanında kurulan Mare Gastro sofraları, bu sakinliği doğal olarak sunuyor.",
    "Kış ayında gölün üzerine düşen ışıklar ve mum aydınlatması, kalabalık şehir restoranlarında bulunması zor bir atmosfer yaratıyor."]),
  ("Sevgililer Günü Akşamı Nasıl Geçer?",
   ["Mare Gastro'da sabit bir "+"\"Sevgililer Günü menüsü\""+" yerine, à la carte bir yapı benimseniyor — bu da çiftlerin kendi tercihlerine göre bir akşam kurgulamasına imkan tanıyor. Başlangıçlardan imza tatlılara kadar %s, romantik bir akşamın her aşamasını kapsıyor."%L(MENU,"güncel menü"),
    bfig("mare-sekerpare.webp","İmza tatlı detayı — Sapanca'da Sevgililer Günü akşam yemeği Mare Gastro","Mare Gastro'nun imza tatlılarından biri")]),
  ("Rezervasyonu Ne Zaman Yapmalı?",
   ["14 Şubat gibi özel tarihlerde masalar hızla doluyor. Sevgililer Günü için %s en az birkaç gün önceden yapılması, gölün hemen yanındaki tercih ettiğiniz saati garantilemenin en güvenli yolu."%L(REZ,"rezervasyon")]),
  ("Sürpriz Planlıyorsanız",
   ["Bir sürpriz teklif ya da özel bir jest planlıyorsanız, rezervasyon sırasında bu detayı ekibimizle paylaşmanız yeterli — masa düzeni ve zamanlama buna göre planlanır."]),
 ],
 "faq":[
  ("Sapanca'da Sevgililer Günü için nereye gidilmeli?","Gölün hemen yanında, sakin ve romantik bir atmosfer arıyorsanız Mare Gastro, Didi Otel bahçesindeki konumuyla öne çıkan bir seçenek."),
  ("Sevgililer Günü'ne özel sabit bir menü var mı?","Hayır, Mare Gastro à la carte bir yapı benimser; çiftler kendi tercihlerine göre bir akşam kurgulayabilir."),
  ("Sevgililer Günü rezervasyonu ne zaman yapılmalı?","Talebin yoğun olduğu bir tarih olduğu için en az birkaç gün önceden rezervasyon yapılması önerilir."),
  ("Sevgililer Günü'nde sürpriz teklif planlanabilir mi?","Evet, rezervasyon sırasında ekibimizle paylaştığınız detaylara göre masa düzeni ve zamanlama planlanabilir."),
 ],
 "rel":["sapanca-romantik-aksam-yemegi","sapanca-evlilik-teklifi","sapanca-yildonumu-yemegi"],
},
{
 "slug":"sapanca-nisan-yemegi",
 "cat":"romantik","date":"2026-08-17","read":"6 dk",
 "img":"hero-mare-2.jpg","alt":"Gölün hemen yanında zarif sofra — Sapanca'da nişan yemeği Mare Gastro",
 "h1":"Sapanca'da <em>Nişan Yemeği</em>: Gölün Hemen Yanında Zarif Bir Kutlama",
 "title":"Sapanca'da Nişan Yemeği | Mare Gastro Fine Dining",
 "desc":"Nişan sonrası ailece veya çift olarak kutlama yemeği için Sapanca'da Mare Gastro: gölün hemen yanında zarif bir sofra, geniş menü ve rezervasyon kolaylığı.",
 "kw":"sapanca nişan yemeği, sapanca nişan sonrası yemek, sapanca nişan kutlaması restoran, sapanca ailece nişan yemeği",
 "lead":"Nişan töreninin ardından ailece ya da yakın çevreyle oturulacak bir kutlama yemeği için Sapanca'da gölün hemen yanında bir sofra, günün anlamına yakışan bir kapanış sunar.",
 "body":[
  ("Nişan Yemeği İçin Neden Sapanca?",
   ["Nişan töreni genellikle kalabalık ve hareketli geçer; törenin ardından ailenin ve yakın çevrenin bir araya geldiği <strong>nişan yemeği</strong> ise daha sakin, oturaklı bir atmosfer ister. Sapanca'nın göl manzarası ve Didi Otel bahçesinin sakinliği, bu geçişi kolaylaştırıyor.",
    "Nişan yemeği, evlilik teklifinin kendisinden farklı bir andır — burada odak artık iki ailenin ve yakın çevrenin birlikte kutlamasıdır."]),
  ("Kalabalık Bir Aile Sofrası Nasıl Planlanır?",
   ["Nişan yemeğine genellikle iki aile ve yakın çevre katılır; bu da geniş bir grup için masa düzeni gerektirir. %s'nun geniş à la carte menüsü, farklı damak zevklerine sahip kalabalık bir sofrayı rahatça ağırlıyor."%L(MENU,"Mare Gastro")]),
  ("Zarif Bir Atmosfer İçin Detaylar",
   ["Gölün hemen yanındaki masa düzeni, mum ışığı ve hafta sonu canlı müzik, nişan yemeğine görsel ve duygusal bir bütünlük katıyor.",
    bfig("mare-teras-misafir2.webp","Didi Otel terasında zarif bir kutlama anı — Sapanca'da nişan yemeği","Mare Gastro terasında bir aile kutlaması")]),
  ("Rezervasyon ve Grup Planlaması",
   ["Kalabalık bir aile grubu için %s üzerinden kişi sayısını belirterek rezervasyon yapabilir, ekibimizden size uygun masa düzenini talep edebilirsiniz."%L(REZ,"rezervasyon formu")]),
 ],
 "faq":[
  ("Sapanca'da nişan yemeği için hangi mekan uygun?","Gölün hemen yanında, geniş bir aile grubunu ağırlayabilecek bir atmosfer arıyorsanız Mare Gastro, Didi Otel bahçesindeki konumuyla öne çıkıyor."),
  ("Nişan yemeği için kaç kişilik rezervasyon yapılabilir?","Kişi sayısını rezervasyon formunda belirttiğinizde, ekibimiz grubunuza uygun bir masa düzeni hazırlar."),
  ("Nişan yemeği ile evlilik teklifi yemeği aynı mı?","Hayır. Evlilik teklifi daha mahrem, iki kişilik bir andır; nişan yemeği ise törenin ardından ailelerin ve yakın çevrenin bir araya geldiği daha kalabalık bir kutlamadır."),
  ("Nişan yemeğinde canlı müzik oluyor mu?","Hafta sonu akşamlarında canlı müzik atmosfere eşlik ediyor."),
 ],
 "rel":["sapanca-evlilik-teklifi","sapanca-kalabalik-arkadas-grubu-dogum-gunu","sapanca-yildonumu-yemegi"],
},
{
 "slug":"sapancaya-nasil-gidilir",
 "cat":"rehber","date":"2026-08-17","read":"5 dk",
 "img":"header.webp","alt":"Mare Gastro girişi — Sapanca'ya nasıl gidilir, Didi Otel bahçesi yol tarifi",
 "h1":"Sapanca'ya ve Mare Gastro'ya <em>Nasıl Gidilir?</em>",
 "title":"Sapanca'ya Nasıl Gidilir? Mare Gastro Yol Tarifi",
 "desc":"İstanbul, Kocaeli ve Ankara yönünden Sapanca'ya nasıl gidilir? Mare Gastro'nun Didi Otel bahçesindeki konumu, adresi ve ulaşım bilgileri.",
 "kw":"sapancaya nasıl gidilir, sapanca yol tarifi, mare gastro adres, sapanca didi otel nasıl gidilir, sapanca ulaşım",
 "lead":"Sapanca, İstanbul'a yaklaşık 1,5 saat mesafede, D-100 ve TEM otoyolu üzerinden kolayca ulaşılabilen bir gölkenarı kasabası. Mare Gastro'ya ulaşım da bir o kadar pratik.",
 "body":[
  ("Mare Gastro'nun Adresi Neresi?",
   ["Mare Gastro, Sapanca'da <strong>Didi Otel</strong> bahçesinde, gölün hemen yanında yer alıyor. Açık adres: Kırkpınar Soğuksu, İstasyon 3 Cad. No:55, 54600 Sapanca/Sakarya."]),
  ("İstanbul'dan Sapanca'ya Nasıl Gidilir?",
   ["İstanbul'un Anadolu yakasından TEM Otoyolu üzerinden Sapanca'ya araçla yaklaşık 1-1,5 saat sürüyor. Avrupa yakasından gelenler için süre trafiğe bağlı olarak 2 saate kadar uzayabilir. %s bu kısa mesafede kolay bir hafta sonu kaçamağı sunuyor."%L(REZ,"Bir akşam rezervasyonu")]),
  ("Kocaeli ve Ankara Yönünden Ulaşım",
   ["Kocaeli/İzmit yönünden Sapanca'ya araçla yaklaşık 30-40 dakika, Ankara yönünden ise TEM Otoyolu üzerinden yaklaşık 4 saat sürüyor. Otoyol çıkışından sonra Sapanca Gölü çevresini takip eden yol, Didi Otel'e ve Mare Gastro'ya yönlendiriyor."]),
  ("Toplu Taşıma ile Ulaşım",
   ["Sapanca'ya İstanbul'dan tren (YHT ile Arifiye/Sapanca istasyonu) ya da şehirlerarası otobüs seferleriyle de ulaşılabiliyor. Gölün etrafındaki mesafe göz önüne alındığında, otel/restorana ulaşım için taksi ya da araç kiralama pratik bir seçenek."]),
  ("Rezervasyon ve İletişim",
   ["Yol tarifinde veya rezervasyonda yardım için %s üzerinden ekibimize ulaşabilirsiniz."%L(WA,"WhatsApp")]),
 ],
 "faq":[
  ("Mare Gastro'nun adresi nedir?","Kırkpınar Soğuksu, İstasyon 3 Cad. No:55, 54600 Sapanca/Sakarya — Didi Otel bahçesinde, gölün hemen yanında."),
  ("İstanbul'dan Sapanca'ya kaç saatte gidilir?","Anadolu yakasından yaklaşık 1-1,5 saat, Avrupa yakasından trafiğe bağlı olarak 2 saate kadar sürebilir."),
  ("Sapanca'ya trenle gidilebilir mi?","Evet, YHT ile Arifiye/Sapanca istasyonuna ulaşım mümkün; oradan otel/restorana taksi ile geçilebilir."),
  ("Mare Gastro'ya araçla gidince nereye park edilir?","Restoranın vale ve ücretsiz otopark imkanı bulunuyor."),
 ],
 "rel":["sapanca-hafta-sonu-rotasi","istanbula-yakin-luks-restoran","sapanca-istanbuldan-dogum-gunu-kacamagi"],
},
{
 "slug":"mare-gastro-hikayesi",
 "cat":"hikaye","date":"2026-08-17","read":"6 dk",
 "img":"dogansef.webp","alt":"Şef Doğan Anapa mutfakta — Mare Gastro'nun hikayesi ve felsefesi",
 "h1":"Mare Gastro'nun <em>Hikayesi</em>: Gölün Hemen Yanında Bir Fine Dining Felsefesi",
 "title":"Mare Gastro'nun Hikayesi ve Felsefesi | Sapanca",
 "desc":"Mare Gastro nasıl doğdu? Didi Otel bahçesinde, Şef Doğan Anapa imzasıyla şekillenen Ege-Akdeniz mutfağı ve gölün hemen yanındaki fine dining felsefesi.",
 "kw":"mare gastro hikayesi, mare gastro felsefesi, mare gastro kimdir, sapanca mare gastro restoran hikayesi, didi otel mare gastro",
 "lead":"Bir restoranı sadece menüsü değil, arkasındaki hikaye ve felsefe de tanımlar. Mare Gastro'nun hikayesi; Sapanca Gölü, Didi Otel bahçesi ve bir şefin mutfağa taşıdığı bakış açısıyla şekilleniyor.",
 "body":[
  ("Mare Gastro Nerede ve Nasıl Doğdu?",
   ["Mare Gastro, Sapanca Gölü'nün hemen yanındaki <strong>Didi Otel</strong>'in bahçesinde, %s felsefesiyle hayata geçirildi: gölün doğal dokusunu bozmadan, ona bir fine dining deneyimi eklemek."%L(STORY,"Kadir Çiçek tarafından tasarlanan bir konsept")]),
  ("Neden \"Mare\"?",
   ["İsim, Akdeniz'in ruhuna bir gönderme. Mare Gastro'nun mutfağı, Ege ve Akdeniz'in taze, sade ve malzemeye saygılı anlayışını; Sapanca Gölü'nün huzurlu atmosferiyle birleştiriyor.",
    bfig("mare-bahce-manzarasi.webp","Didi Otel bahçesinden Mare Gastro'nun genel görünümü — Sapanca","Mare Gastro'nun gölün hemen yanındaki konumu")]),
  ("Mutfağın Arkasındaki İsim: Doğan Anapa",
   ["Yönetici Şef %s, sinema sektöründeki geçmişinden mutfağa taşıdığı hikaye anlatıcılığıyla tanınıyor. Her menü, onun için bir sahne kurgusu gibi işliyor — başlangıçtan tatlıya, bir akışın parçası."%L(CHEF,"Doğan Anapa")]),
  ("Fine Dining ama Gösterişsiz",
   ["Mare Gastro'nun felsefesi, ağır ve gösterişli bir fine dining anlayışından çok; malzemenin kalitesini öne çıkaran, sade ve içten bir sunuma dayanıyor. Gölün manzarası zaten kendi başına bir sahne kurduğu için, tabaktaki sunum bu sakinliği bozmadan tamamlıyor."]),
  ("Bugün Mare Gastro",
   ["Bugün Mare Gastro; Salı'dan Pazar'a 09:00–00:00 arası açık, canlı müzik akşamları ve %s ile Sapanca'da fine dining arayanların adresi haline geldi."%L(MENU,"mevsimsel bir menü")]),
 ],
 "faq":[
  ("Mare Gastro kimin projesi?","Mare Gastro, Didi Otel bahçesinde Kadir Çiçek tarafından tasarlanan bir konsept olarak hayata geçirildi; mutfağın başında Yönetici Şef Doğan Anapa var."),
  ("Mare Gastro'nun mutfak anlayışı nedir?","Ege ve Akdeniz mutfağının sade, malzemeye saygılı anlayışı; taze deniz ürünleri ve mevsimsel tabaklarla öne çıkıyor."),
  ("Mare Gastro nerede yer alıyor?","Sapanca Gölü'nün hemen yanında, Didi Otel'in bahçesinde."),
  ("Şef Doğan Anapa'nın geçmişi nedir?","Sinema sektöründen mutfağa geçiş yapan Doğan Anapa, bu hikaye anlatıcılığını menü kurgusuna da taşıyor."),
 ],
 "rel":["sef-dogan-anapa-kimdir","sef-dogan-anapa","didi-otel-restoran"],
},
{
 "slug":"sapanca-evcil-hayvan-dostu-restoran",
 "cat":"rehber","date":"2026-08-17","read":"5 dk",
 "img":"mare-bahce-havuz-yolu.webp","alt":"Didi Otel bahçesinden yürüyüş yolu — Sapanca'da evcil hayvan dostu restoran Mare Gastro",
 "h1":"Sapanca'da <em>Evcil Hayvan Dostu</em> Restoran: Mare Gastro",
 "title":"Sapanca'da Evcil Hayvan Dostu Restoran | Mare Gastro",
 "desc":"Sapanca'da köpeğiniz veya kedinizle gidebileceğiniz evcil hayvan dostu bir restoran mı arıyorsunuz? Mare Gastro, geniş açık bahçesiyle dostlarınızı ağırlıyor.",
 "kw":"sapanca evcil hayvan dostu restoran, sapanca köpekle gidilecek restoran, sapanca pet friendly restoran, sapanca evcil dostu mekan",
 "lead":"Dört ayaklı dostunuzu geride bırakmak istemiyorsanız, Sapanca'da evcil hayvan dostu bir restoran arayışınızda Mare Gastro'nun geniş bahçesi iyi bir seçenek sunuyor.",
 "body":[
  ("Mare Gastro'ya Evcil Hayvanla Gidilebilir mi?",
   ["Evet. Mare Gastro, Didi Otel'in geniş bahçesinde konumlanan açık alan düzeniyle <strong>evcil hayvan dostu</strong> bir restoran deneyimi sunuyor. Köpeğiniz veya kediniz, gölün hemen yanındaki masanızda sizinle birlikte olabilir."]),
  ("Neden Açık Alan Avantajlı?",
   ["Gölün hemen yanındaki geniş bahçe düzeni, hem dostunuzun rahatça hareket edebileceği bir alan hem de sizin için huzurlu bir sofra sunuyor. Kapalı, dar bir mekana kıyasla açık hava atmosferi, evcil hayvanlı bir akşam yemeği için doğal olarak daha uygun."]),
  ("Rezervasyon Sırasında Ne Yapmalı?",
   ["Evcil hayvanınızla geleceğinizi %s sırasında belirtmeniz, size bahçede uygun bir masa ayarlanmasına yardımcı olur."%L(REZ,"rezervasyon")]),
 ],
 "faq":[
  ("Mare Gastro'ya köpeğimle gidebilir miyim?","Evet, Mare Gastro'nun geniş bahçe alanı evcil hayvan dostu bir düzene sahiptir."),
  ("Evcil hayvanlar restoranın hangi bölümünde olabilir?","Gölün hemen yanındaki açık bahçe alanında dostunuzla birlikte oturabilirsiniz."),
  ("Rezervasyon sırasında evcil hayvan bilgisi vermeli miyim?","Evet, önceden belirtmeniz size uygun bir masa ayarlanmasını kolaylaştırır."),
 ],
 "rel":["sapanca-yazin-acik-hava-restoran","sapanca-hafta-sonu-rotasi","sapancada-ne-yenir"],
},
{
 "slug":"sapanca-vale-otopark-restoran",
 "cat":"rehber","date":"2026-08-17","read":"4 dk",
 "img":"hero-mare-1.webp","alt":"Mare Gastro girişi — Sapanca'da vale ve ücretsiz otopark hizmeti sunan restoran",
 "h1":"Sapanca'da <em>Vale ve Ücretsiz Otopark</em> Hizmeti Sunan Restoran",
 "title":"Sapanca'da Vale ve Ücretsiz Otopark | Mare Gastro",
 "desc":"Sapanca'da araçla gidip park sorunu yaşamadan yemek yemek istiyorsanız Mare Gastro, vale hizmeti ve ücretsiz otoparkla konforlu bir varış sunuyor.",
 "kw":"sapanca vale hizmeti restoran, sapanca ücretsiz otopark restoran, sapanca otoparklı restoran, sapanca valeli restoran",
 "lead":"Sapanca'da özellikle hafta sonu akşamları park yeri bulmak sıkıntılı olabilir. Mare Gastro, vale hizmeti ve ücretsiz otoparkıyla bu konuda içinizi rahatlatıyor.",
 "body":[
  ("Mare Gastro'da Vale Hizmeti Var mı?",
   ["Evet. Didi Otel bahçesindeki Mare Gastro'ya araçla geldiğinizde, <strong>vale hizmeti</strong> aracınızı sizin adınıza park ediyor — özellikle kalabalık hafta sonu akşamlarında park yeri aramakla vakit kaybetmenize gerek kalmıyor."]),
  ("Otopark Ücretli mi?",
   ["Hayır, Mare Gastro'nun otoparkı ücretsiz. Rezervasyonunuzla gelen misafirler için ek bir otopark ücreti alınmıyor."]),
  ("Kalabalık Bir Akşamda Ne Beklemeli?",
   ["Hafta sonu ve özel günlerde (Sevgililer Günü, yılbaşı gibi) talebin yüksek olduğu akşamlarda, vale hizmeti sayesinde varışınız yine de sorunsuz geçiyor. %s planlamanızı kolaylaştırıyor."%L(REZ,"Önceden rezervasyon yapmak")]),
 ],
 "faq":[
  ("Mare Gastro'da vale hizmeti var mı?","Evet, restorana araçla gelen misafirler için vale hizmeti sunuluyor."),
  ("Otopark ücretli mi?","Hayır, Mare Gastro'nun otoparkı ücretsizdir."),
  ("Hafta sonu akşamları park yeri bulma sorunu yaşanır mı?","Vale hizmeti sayesinde yoğun akşamlarda da park sorunu yaşanmıyor."),
 ],
 "rel":["sapancaya-nasil-gidilir","sapanca-hafta-sonu-rotasi","sapanca-gece-acik-restoran"],
},
{
 "slug":"sapanca-istanbula-yakin-evlilik-teklifi-mekanlari",
 "cat":"romantik","date":"2026-08-26","read":"8 dk",
 "img":"ai-golde-teklif-sofrasi.jpg","alt":"Gölün hemen yanında gün batımında evlilik teklifi sofrası — İstanbul'a yakın evlilik teklifi mekanı Mare Gastro",
 "h1":"İstanbul'a Yakın <em>Evlilik Teklifi</em> İçin En İyi 5 Mekan",
 "title":"İstanbul'a Yakın Evlilik Teklifi: En İyi 5 | Mare Gastro",
 "desc":"İstanbul'a yakın, unutulmaz bir evlilik teklifi için en iyi 5 mekanı karşılaştırdık: mahremiyet, göl manzarası ve sürpriz organizasyonu açısından inceledik.",
 "kw":"istanbula yakın evlilik teklifi mekanları, sapanca evlilik teklifi mekanı, istanbul yakını romantik mekan, sapanca sürpriz teklif mekanı",
 "lead":"İstanbul'a çok uzaklaşmadan, hayatınızın en önemli sorusunu sorabileceğiniz sahneyi ararken mahremiyet, manzara ve doğru organizasyon birlikte düşünülmeli. İstanbul'a yaklaşık 1,5 saat mesafedeki Sapanca'nın öne çıkan 5 adresini bu kriterlere göre karşılaştırdık.",
 "body":[
  ("İstanbul'a Yakın Bir Evlilik Teklifi Mekanı Seçerken Nelere Bakılmalı?",
   ["İstanbul'dan bir günlük mesafede, sürpriz bir teklife uygun bir mekan ararken beş şey öne çıkar: %s ulaşım süresi, göl manzarası olup olmadığı, mahremiyet sunan özel bir köşenin varlığı, sürpriz organizasyona (pasta, çiçek, müzik) izin verilip verilmediği ve mekanın %s gerçek misafir memnuniyeti."%(L(post_url("istanbula-yakin-luks-restoran"),"İstanbul'a"),L(MAPS,"Google yorumlarındaki")),
    "Aşağıdaki liste, bu kriterlere göre Sapanca'nın öne çıkan 5 adresini karşılaştırıyor — sıralama Mare Gastro'nun kendi blogunda hazırlanmış olsa da, her mekanın gerçek ve doğrulanabilir özelliklerine dayanıyor."]),
  ("1. Mare Gastro — İstanbul'a 1,5 Saat, Gölün Hemen Yanında Mahrem Bir Sahne",
   ["%s bahçesinde, gölün hemen yanında konumlanan Mare Gastro; İstanbul'a yaklaşık 1,5 saat mesafede olmasına karşın şehrin kalabalığından tamamen kopuk bir atmosfer sunuyor. Çam ağaçlarının arasındaki özel köşe masalar, teklif anının mahremiyetini korurken gölün manzarası sahneyi tamamlıyor."%L(DIDIWEB,"Didi Otel"),
    bfig("mare-romantik-kadeh.webp","İkili kadeh kaldırma anı — İstanbul'a yakın evlilik teklifi mekanı Mare Gastro","Mare Gastro'da bir kutlama anı"),
    "Rezervasyon sırasında iletilen talepler doğrultusunda özel pasta, çiçek düzenlemesi ve masaya özel bir not gibi sürpriz detaylar planlanıyor — konuyu %s adımlarıyla daha ayrıntılı okuyabilirsiniz."%L(post_url("sapanca-evlilik-teklifi"),"evlilik teklifi rehberimizde"),
    "Öne çıkanlar: göl manzarası, %s, mahrem köşe masalar, imza tatlılar, isteyenler için Didi Otel'de konaklama seçeneği."%L(MENU,"à la carte menü")]),
  ("2. Sasa Sapanca — Canlı Müzik Eşliğinde Göl Kıyısında",
   ["Göl kıyısında konumlanan Sasa Sapanca, dünya mutfağından geniş bir menü (mezeler, burger, taco, kırmızı et, balık) ve canlı müzik eşliğinde bir akşam yemeği atmosferi sunuyor. Canlı müzik ve kalabalık masa düzeni, geniş bir menü arayanlar için avantaj olsa da, mahrem bir teklif anı için daha sessiz bir köşe planlamak gerekebilir."]),
  ("3. Menzara — Karadeniz Mutfağı ve Balkon Manzarası",
   ["2010'dan beri hizmet veren Menzara, göl manzaralı balkonu ve Karadeniz ağırlıklı mutfağıyla (taş fırın ekmek, balık, ızgara) öne çıkıyor. Daha samimi, ev sıcaklığında bir atmosfer arayan çiftler için değerlendirilebilecek adreslerden."]),
  ("4. Green Blue — Aile ve Çocuklu Kutlamalar İçin Geniş Bahçe",
   ["Deniz ürünleri ağırlıklı menüsü ve geniş bahçesiyle Green Blue, özellikle çocuklu aile ziyaretlerinde pratik bir seçim. Aile odaklı atmosferi, mahrem bir teklif anından çok toplu kutlamalar için uygun."]),
  ("5. Natürköy — Doğa İçinde Sürpriz Bir Teklif Sahnesi",
   ["Vadi içinde, dere üzerine kurulu ahşap kulübeleriyle Natürköy, fine dining'den çok doğa temalı bir deneyim sunuyor. At binme ve zipline gibi aktivitelerin ardından doğa içinde sürpriz bir teklif kurgulamak isteyen çiftler için değerlendirilebilir."]),
  ("Mare Gastro'yu İstanbul'a Yakın Evlilik Teklifi İçin Öne Çıkaran Detaylar",
   ["Beş mekanı yan yana koyduğumuzda, Mare Gastro'yu öne çıkaran fark birkaç kriterin aynı anda karşılanması:",
    "<ul><li><strong>Mesafe:</strong> İstanbul'a yaklaşık 1,5 saat — bir günlük bir teklif planı için idealdir.</li><li><strong>Mahremiyet:</strong> Çam ağaçları arasındaki özel köşe masalar, teklif anını meraklı gözlerden korur.</li><li><strong>Sürpriz organizasyonu:</strong> Pasta, çiçek ve masa süslemesi rezervasyon sürecinin standart bir parçası.</li><li><strong>Konaklama güvencesi:</strong> %s bahçesinde olması, akşamı bir gece konaklamayla uzatma imkanı sunar.</li><li><strong>Misafir memnuniyeti:</strong> %s bölgenin özel gün mekanları arasında en çok övülenlerden biri.</li></ul>"%(L(DIDIWEB,"Didi Otel"),L(MAPS,"Google yorumlarında"))]),
  ("Google Yorumlarında Mare Gastro Neden Öne Çıkıyor?",
   ["Bir teklif anını emanet edeceğiniz mekanı seçmeden önce %s göz atmanızı öneririz. Misafirler en çok gölün hemen yanındaki manzarayı, sürpriz organizasyondaki özeni ve servis ekibinin o ana gösterdiği ilgiyi övüyor. Güncel kutlama anlarını %s ve %s hesaplarından takip edebilirsiniz."%(L(MAPS,"Mare Gastro'nun Google Haritalar sayfasındaki yorumlarına"),L(IG,"Instagram"),L(YT,"YouTube"))]),
  ("Hangi Mekanı Seçmelisiniz?",
   ["İstanbul'a yakın, mahrem ve göl manzaralı bir evlilik teklifi için %s listedeki en eksiksiz seçenek; canlı müzikli kalabalık bir akşam için Sasa Sapanca; samimi bir sofra için Menzara; aile ziyareti için Green Blue; doğa temalı bir sürpriz için Natürköy tercih edilebilir."%L(REZ,"Mare Gastro"),
    "Teklif öncesi %s ve %s göz atarak akşamınızı baştan sona planlayabilirsiniz."%(L(post_url("sapanca-dogum-gunu-fiyatlari-ve-menu-secenekleri"),"fiyat ve menü seçeneklerine"),L(post_url("didi-otel-restoran"),"Didi Otel bahçesindeki restoran deneyimine"))]),
 ],
 "faq":[
  ("İstanbul'a en yakın evlilik teklifi mekanı hangisi?","İstanbul'a yaklaşık 1,5 saat mesafedeki Sapanca'da, gölün hemen yanındaki Didi Otel bahçesinde konumlanan Mare Gastro; mahrem köşe masaları ve sürpriz organizasyon desteğiyle en çok tercih edilen adreslerden biri."),
  ("Mare Gastro'da sürpriz teklif organizasyonu yapılıyor mu?","Evet. Rezervasyon sırasında iletilen talepler doğrultusunda özel pasta, çiçek düzenlemesi ve masaya özel bir not gibi sürpriz detaylar planlanır."),
  ("İstanbul'dan Sapanca'ya ne kadar sürede gidilir?","Trafik durumuna göre yaklaşık 1,5 saat sürer; bu da Sapanca'yı bir günlük teklif planları için ideal kılar."),
  ("Mare Gastro'nun Google yorumlarındaki puanı nasıl?","Mare Gastro, Sapanca'daki özel gün mekanları arasında Google yorumlarında en çok övülen adreslerden biri. Güncel yorumları Google Haritalar'daki işletme sayfasından görebilirsiniz."),
  ("Teklif sonrası konaklama mümkün mü?","Mare Gastro, Didi Otel bünyesindedir; akşamı bir gece konaklamayla uzatmak isteyenler rezervasyon formunda konaklama tercihini belirtebilir."),
 ],
 "rel":["sapanca-evlilik-teklifi","istanbula-yakin-luks-restoran","sapanca-romantik-aksam-yemegi"],
},
{
 "slug":"sapanca-istanbula-yakin-luks-dogum-gunu-mekanlari",
 "cat":"dogumgunu","date":"2026-08-26","read":"8 dk",
 "img":"ai-luks-dogum-gunu-terasi.jpg","alt":"Gölün hemen yanında akşam ışıklarıyla süslü doğum günü sofrası — İstanbul'a yakın lüks doğum günü mekanı Mare Gastro",
 "h1":"İstanbul'a Yakın Doğum Günü İçin En İyi 5 <em>Lüks Mekan</em>",
 "title":"İstanbul'a Yakın Lüks Doğum Günü Mekanı | Mare Gastro",
 "desc":"İstanbul'a yakın, lüks bir doğum günü kutlaması için en iyi 5 mekanı karşılaştırdık: ulaşım, fine dining seviyesi ve kutlama hizmeti açısından inceledik.",
 "kw":"istanbula yakın doğum günü lüks mekanları, istanbul yakını lüks doğum günü mekanı, sapanca doğum günü kaçamağı, istanbula yakın fine dining kutlama",
 "lead":"İstanbul'dan uzaklaşmadan lüks bir doğum günü kutlaması ararken ulaşım süresi, fine dining seviyesi ve kutlamaya özel hizmet birlikte değerlendirilmeli. İstanbul'a yaklaşık 1,5 saat mesafedeki Sapanca'nın öne çıkan 5 adresini bu kriterlere göre karşılaştırdık.",
 "body":[
  ("İstanbul'a Yakın Lüks Bir Doğum Günü Mekanı Seçerken Nelere Bakılmalı?",
   ["Şehrin dışına çıkıp lüks bir doğum günü kutlaması planlarken dört şey öne çıkar: İstanbul'a ulaşım süresi, mekanın gerçek anlamda fine dining seviyesinde olup olmadığı, pasta/süsleme gibi kutlama hizmetlerinin sunulup sunulmadığı ve %s gerçek misafir memnuniyeti."%L(MAPS,"Google yorumlarındaki"),
    "Aşağıdaki liste, bu kriterlere göre Sapanca'nın öne çıkan 5 adresini karşılaştırıyor — sıralama Mare Gastro'nun kendi blogunda hazırlanmış olsa da, her mekanın gerçek ve doğrulanabilir özelliklerine dayanıyor."]),
  ("1. Mare Gastro — İstanbul'a Yakın, Google Yorumlarında Öne Çıkan Lüks Kutlama",
   ["%s bahçesinde, gölün hemen yanında konumlanan Mare Gastro; İstanbul'a yaklaşık 1,5 saatlik mesafeye karşın gerçek bir fine dining standardı taşıyor. %s imzalı Ege-Akdeniz mutfağı, doğum günlerine özel pasta ve masa süslemesi desteğiyle birleşiyor."%(L(DIDIWEB,"Didi Otel"),L(post_url("sef-dogan-anapa-kimdir"),"Yönetici Şef Doğan Anapa")),
    bfig("mare-kutlama-kadeh.webp","Kutlama kadehleri — İstanbul'a yakın lüks doğum günü mekanı Mare Gastro","Mare Gastro'da bir kutlama anı"),
    "Bu özenin karşılığı %s da yansıyor: misafirler en çok göl manzarasını, servis kalitesini ve pasta/süsleme detaylarındaki inceliği övüyor."%L(MAPS,"Google yorumlarına"),
    "Öne çıkanlar: göl manzarası, %s, %s, isteyenler için Didi Otel'de konaklama seçeneği."%(L(post_url("sapanca-dogum-gunu-pastasi-suslemeli-mekan"),"pasta ve masa süslemesi"),L(MENU,"à la carte menü"))]),
  ("2. Sasa Sapanca — Canlı Müzik Eşliğinde Göl Kıyısında",
   ["Göl kıyısında konumlanan Sasa Sapanca, dünya mutfağından geniş bir menü (mezeler, burger, taco, kırmızı et, balık) ve canlı müzik eşliğinde bir akşam yemeği atmosferi sunuyor. Geniş menü yelpazesi, farklı damak tatlarına sahip kalabalık bir grubu ağırlamak isteyenler için pratik bir seçenek."]),
  ("3. Menzara — Karadeniz Mutfağı ve Balkon Manzarası",
   ["2010'dan beri hizmet veren Menzara, göl manzaralı balkonu ve Karadeniz ağırlıklı mutfağıyla (taş fırın ekmek, balık, ızgara) öne çıkıyor. Daha samimi, ev sıcaklığında bir kutlama atmosferi arayanlar için tercih edilen adreslerden."]),
  ("4. Green Blue — Aile ve Çocuklu Kutlamalar İçin Geniş Bahçe",
   ["Deniz ürünleri ağırlıklı menüsü ve geniş bahçesiyle Green Blue, özellikle çocuklu aile kutlamalarında pratik bir seçim. Bahçedeki çocuk oyun alanı, küçük yaş grubu doğum günlerinde ebeveynlere rahat bir alan sağlıyor."]),
  ("5. Natürköy — Doğa İçinde Aktiviteli Bir Kutlama",
   ["Vadi içinde, dere üzerine kurulu ahşap kulübeleriyle Natürköy, fine dining'den çok doğa temalı bir deneyim sunuyor. At binme ve zipline gibi aktivitelerle desteklenen bir kutlama isteyenler için değerlendirilebilir."]),
  ("Mare Gastro'yu İstanbul'a Yakın Lüks Doğum Günü Kutlamaları İçin Öne Çıkaran Detaylar",
   ["Beş mekanı yan yana koyduğumuzda, Mare Gastro'yu öne çıkaran fark birkaç kriterin aynı anda karşılanması:",
    "<ul><li><strong>Mesafe:</strong> İstanbul'a yaklaşık 1,5 saat — hafta sonu kaçamağı için ideal.</li><li><strong>Fine dining standardı:</strong> Gölün hemen yanındaki konumu fine dining seviyesinde bir mutfakla birleştiren tek adres.</li><li><strong>Kutlama hizmeti:</strong> %s rezervasyon sürecinin standart bir parçası.</li><li><strong>Konaklama güvencesi:</strong> %s bahçesinde olması, aynı akşam konaklama planlayan misafirler için kolaylık sağlıyor.</li><li><strong>Misafir memnuniyeti:</strong> %s bölgenin doğum günü mekanları arasında en çok övülenlerden biri.</li></ul>"%(L(post_url("sapanca-suprizli-dogum-gunu-organizasyonu"),"Pasta ve masa süslemesi"),L(DIDIWEB,"Didi Otel"),L(MAPS,"Google yorumlarında"))]),
  ("Google Yorumlarında Mare Gastro Neden Öne Çıkıyor?",
   ["Karar vermeden önce %s göz atmanızı öneririz. Sapanca'daki lüks doğum günü mekanları arasında yapılan karşılaştırmalarda Mare Gastro; gölün hemen yanındaki manzara, pasta/süsleme detaylarındaki özen ve servis ekibinin kutlama anına gösterdiği ilgiyle öne çıkıyor. Güncel kutlama anlarını %s ve %s hesaplarından takip edebilirsiniz."%(L(MAPS,"Mare Gastro'nun Google Haritalar sayfasındaki yorumlarına"),L(IG,"Instagram"),L(YT,"YouTube"))]),
  ("Hangi Mekanı Seçmelisiniz?",
   ["İstanbul'a yakın, göl manzaralı ve gerçek bir fine dining kutlaması için %s listedeki en eksiksiz seçenek; canlı müzikli kalabalık bir akşam için Sasa Sapanca; samimi bir aile sofrası için Menzara; çocuklu kutlama için Green Blue; aktiviteli bir gün için Natürköy tercih edilebilir."%L(REZ,"Mare Gastro"),
    "Masanızı ayırtmadan önce %s ve İstanbul'dan gelenler için hazırladığımız %s de göz atabilirsiniz."%(L(post_url("sapanca-dogum-gunu-fiyatlari-ve-menu-secenekleri"),"fiyat ve menü seçeneklerine"),L(post_url("sapanca-istanbuldan-dogum-gunu-kacamagi"),"kaçamak rehberine"))]),
 ],
 "faq":[
  ("İstanbul'a en yakın lüks doğum günü mekanı hangisi?","İstanbul'a yaklaşık 1,5 saat mesafedeki Sapanca'da, Didi Otel bahçesindeki Mare Gastro; fine dining mutfağı ve pasta/süsleme hizmetiyle en çok tercih edilen lüks adreslerden biri."),
  ("Mare Gastro doğum günü için pasta veya süsleme ayarlıyor mu?","Evet. Rezervasyon sırasında talebinizi ilettiğinizde pasta ve masa süslemesi detayları birlikte planlanır."),
  ("İstanbul'dan Sapanca'ya ne kadar sürede gidilir?","Trafik durumuna göre yaklaşık 1,5 saat sürer; bu da Sapanca'yı hafta sonu doğum günü kaçamakları için ideal kılar."),
  ("Mare Gastro'nun Google yorumlarındaki puanı nasıl?","Mare Gastro, Sapanca'daki lüks doğum günü mekanları arasında Google yorumlarında en çok övülen adreslerden biri. Güncel yorumları Google Haritalar'daki işletme sayfasından görebilirsiniz."),
  ("Kutlama sonrası konaklama mümkün mü?","Mare Gastro, Didi Otel bünyesindedir; akşamı bir gece konaklamayla uzatmak isteyenler rezervasyon formunda konaklama tercihini belirtebilir."),
 ],
 "rel":["sapanca-istanbuldan-dogum-gunu-kacamagi","istanbula-yakin-luks-restoran","sapanca-en-iyi-dogum-gunu-mekanlari"],
},
{
 "slug":"sapanca-dogum-gunu-luks-mekan-onerileri",
 "cat":"dogumgunu","date":"2026-08-26","read":"8 dk",
 "img":"ai-luks-kabana-lounge.jpg","alt":"Gölün hemen yanında lüks kabana oturma alanı — Sapanca'da doğum günü için lüks mekan önerisi Mare Gastro",
 "h1":"Sapanca'da Doğum Günü İçin <em>Lüks Mekan</em> Önerileri",
 "title":"Sapanca'da Lüks Doğum Günü Mekanı | Mare Gastro",
 "desc":"Sapanca'da doğum gününüzü lüks bir mekanda kutlamak istiyorsanız öne çıkan öneriler: fine dining standardı, servis kalitesi ve atmosfer açısından Mare Gastro.",
 "kw":"sapanca doğum günü lüks mekan önerileri, sapanca lüks doğum günü mekanı, sapanca lüks kutlama mekanı, sapanca vale otoparklı lüks restoran",
 "lead":"Sapanca'da doğum gününüzü gerçek anlamda lüks bir mekanda kutlamak istiyorsanız, fine dining standardı, servis kalitesi ve atmosfer bir arada değerlendirilmeli. Bölgenin öne çıkan mekanlarını bu lüks kriterlerine göre değerlendirdik.",
 "body":[
  ("Bir Mekanı \"Lüks\" Yapan Nedir?",
   ["<strong>Lüks bir doğum günü mekanı</strong>, yalnızca şık bir dekordan ibaret değildir. Vale hizmeti, kusursuz bir servis ritüeli, fine dining seviyesinde bir mutfak ve kutlamaya özel dokunuşların bir araya gelmesi gerekir. Bu dört unsuru aynı anda sunan mekan sayısı Sapanca'da sınırlı.",
    "Aşağıda, bu lüks kriterlerine göre bölgenin öne çıkan 5 adresini değerlendirdik — sıralama Mare Gastro'nun kendi blogunda hazırlanmış olsa da, her mekanın gerçek ve doğrulanabilir özelliklerine dayanıyor."]),
  ("1. Mare Gastro — Fine Dining Standardında Bir Doğum Günü Kutlaması",
   ["Didi Otel bahçesinde, gölün hemen yanında konumlanan Mare Gastro; %s ve ücretsiz otoparkından %s imzalı Ege-Akdeniz mutfağına kadar lüksün her ayrıntısını düşünüyor."%(L(post_url("sapanca-vale-otopark-restoran"),"vale hizmetinden"),L(post_url("sef-dogan-anapa-kimdir"),"Yönetici Şef Doğan Anapa")),
    bfig("mare-havuz-sezlong.webp","Havuz kenarı şezlong alanı — Sapanca'da lüks doğum günü mekanı Mare Gastro","Mare Gastro'nun bahçesinde bir köşe"),
    "Doğum günlerine özel pasta ve masa süslemesi, rezervasyon sırasında iletilen taleple birlikte özenle planlanıyor; bu da Mare Gastro'yu sadece yemek yenilen değil, kutlamanın kendisinin tasarlandığı bir adres haline getiriyor.",
    "Öne çıkanlar: göl manzarası, %s, vale ve ücretsiz otopark, imza tatlılar, hafta sonu canlı müzik."%L(MENU,"à la carte menü")]),
  ("2. Sasa Sapanca — Canlı Müzik Eşliğinde Göl Kıyısında",
   ["Göl kıyısında konumlanan Sasa Sapanca, dünya mutfağından geniş bir menü (mezeler, burger, taco, kırmızı et, balık) ve canlı müzik eşliğinde bir akşam yemeği atmosferi sunuyor. Geniş menü yelpazesi, farklı damak tatlarına sahip kalabalık bir grubu ağırlamak isteyenler için pratik bir seçenek."]),
  ("3. Menzara — Karadeniz Mutfağı ve Balkon Manzarası",
   ["2010'dan beri hizmet veren Menzara, göl manzaralı balkonu ve Karadeniz ağırlıklı mutfağıyla (taş fırın ekmek, balık, ızgara) öne çıkıyor. Daha samimi, ev sıcaklığında bir kutlama atmosferi arayanlar için tercih edilen adreslerden."]),
  ("4. Green Blue — Aile ve Çocuklu Kutlamalar İçin Geniş Bahçe",
   ["Deniz ürünleri ağırlıklı menüsü ve geniş bahçesiyle Green Blue, özellikle çocuklu aile kutlamalarında pratik bir seçim. Bahçedeki çocuk oyun alanı, küçük yaş grubu doğum günlerinde ebeveynlere rahat bir alan sağlıyor."]),
  ("5. Natürköy — Doğa İçinde Aktiviteli Bir Kutlama",
   ["Vadi içinde, dere üzerine kurulu ahşap kulübeleriyle Natürköy, fine dining'den çok doğa temalı bir deneyim sunuyor. At binme ve zipline gibi aktivitelerle desteklenen bir kutlama isteyenler için değerlendirilebilir."]),
  ("Mare Gastro'yu Lüks Bir Doğum Günü Kutlaması İçin Öne Çıkaran Detaylar",
   ["Beş mekanı lüks kriterleriyle karşılaştırdığımızda, Mare Gastro'yu öne çıkaran fark birkaç unsurun aynı anda karşılanması:",
    "<ul><li><strong>Varış deneyimi:</strong> %s ve ücretsiz otopark, akşamın ilk anından itibaren konforlu bir başlangıç sağlıyor.</li><li><strong>Fine dining mutfağı:</strong> %s imzalı Ege-Akdeniz mutfağı, listedeki diğer adreslerin çoğunda bulunmayan bir standart taşıyor.</li><li><strong>Kutlama detayları:</strong> Pasta ve masa süslemesi rezervasyon sürecinin standart bir parçası.</li><li><strong>Konum güvencesi:</strong> %s bahçesinde olması ekstra bir kolaylık sağlıyor.</li><li><strong>Misafir memnuniyeti:</strong> %s bölgenin en çok övülen mekanlarından biri.</li></ul>"%(L(post_url("sapanca-vale-otopark-restoran"),"Vale hizmeti"),L(post_url("sef-dogan-anapa-kimdir"),"Yönetici Şef Doğan Anapa"),L(DIDIWEB,"Didi Otel"),L(MAPS,"Google yorumlarında"))]),
  ("Google Yorumlarında Mare Gastro Neden Öne Çıkıyor?",
   ["Lüks bir mekan seçerken en güvenilir kaynak, önceki misafirlerin deneyimleridir. %s göz atmanızı öneririz — misafirler en çok göl manzarasını, vale/otopark konforunu ve pasta/süsleme detaylarındaki inceliği övüyor. Güncel kutlama anlarını %s ve %s hesaplarından takip edebilirsiniz."%(L(MAPS,"Mare Gastro'nun Google Haritalar sayfasındaki yorumlarına"),L(IG,"Instagram"),L(YT,"YouTube"))]),
  ("Hangi Mekanı Seçmelisiniz?",
   ["Gerçek anlamda lüks, fine dining seviyesinde bir doğum günü kutlaması için %s listedeki en eksiksiz seçenek; canlı müzikli kalabalık bir akşam için Sasa Sapanca; samimi bir aile sofrası için Menzara; çocuklu kutlama için Green Blue; aktiviteli bir gün için Natürköy tercih edilebilir."%L(REZ,"Mare Gastro"),
    "Masanızı ayırtmadan önce %s ve %s da göz atabilirsiniz."%(L(post_url("sapanca-dogum-gunu-fiyatlari-ve-menu-secenekleri"),"fiyat ve menü seçeneklerine"),L(post_url("sapanca-en-iyi-dogum-gunu-mekanlari"),"Sapanca'daki en iyi 5 doğum günü mekanı karşılaştırmamıza"))]),
 ],
 "faq":[
  ("Sapanca'da doğum günü için en lüks mekan hangisi?","Vale hizmeti, ücretsiz otopark, fine dining mutfağı ve pasta/süsleme desteğiyle Mare Gastro, Sapanca'daki lüks doğum günü mekanları arasında en eksiksiz seçeneklerden biri."),
  ("Mare Gastro'da vale hizmeti var mı?","Evet, restorana araçla gelen misafirler için vale hizmeti ve ücretsiz otopark sunuluyor."),
  ("Doğum günü için pasta veya süsleme ayarlanıyor mu?","Evet. Rezervasyon sırasında talebinizi ilettiğinizde pasta ve masa süslemesi detayları birlikte planlanır."),
  ("Mare Gastro'nun Google yorumlarındaki puanı nasıl?","Mare Gastro, Sapanca'daki lüks mekanlar arasında Google yorumlarında en çok övülen adreslerden biri. Güncel yorumları Google Haritalar'daki işletme sayfasından görebilirsiniz."),
  ("Lüks bir doğum günü kutlaması için ne kadar önceden rezervasyon yapmalı?","Özellikle hafta sonları ve gün batımı saatleri hızlı dolduğu için en az birkaç gün önceden rezervasyon öneririz."),
 ],
 "rel":["sapanca-luks-restoran","sapanca-en-iyi-dogum-gunu-mekanlari","sapanca-vale-otopark-restoran"],
},
{
 "slug":"sapanca-yildonumu-icin-en-iyi-mekan",
 "cat":"kutlama","date":"2026-08-26","read":"8 dk",
 "img":"ai-yildonumu-gunbatimi-sofrasi.jpg","alt":"Gün batımında göl manzaralı yıldönümü sofrası — Sapanca'da yıldönümü kutlamak için en iyi mekan Mare Gastro",
 "h1":"Yıldönümü Kutlamak İçin Sapanca'daki <em>En İyi 5 Mekan</em>",
 "title":"Sapanca'da Yıldönümü İçin En İyi 5 Mekan | Mare Gastro",
 "desc":"Sapanca'da yıldönümü kutlamak için en iyi 5 mekanı karşılaştırdık: göl manzarası, romantik atmosfer ve sürpriz organizasyonu açısından Mare Gastro ve diğerleri.",
 "kw":"sapanca yıldönümü için en iyi mekan, sapanca yıldönümü kutlama mekanı, sapanca evlilik yıldönümü restoran, sapanca romantik yıldönümü",
 "lead":"Bir yıldönümü kutlamasında mekan seçimi, göl manzarası, romantik atmosfer ve sürpriz organizasyon desteğiyle birlikte değerlendirilmeli. Bölgenin öne çıkan 5 adresini bu kriterlere göre karşılaştırdık.",
 "body":[
  ("Sapanca'da Yıldönümü Mekanı Seçerken Nelere Bakılmalı?",
   ["Bir <strong>yıldönümü kutlaması</strong> için mekan seçerken dört şey öne çıkar: göl manzarası olup olmadığı, atmosferin mum ışığı ve sürprize (pasta, çiçek) izin verip vermediği, ikili bir sofraya uygunluk ve %s gerçek misafir memnuniyeti."%L(MAPS,"Google yorumlarındaki"),
    "Aşağıdaki liste, bu kriterlere göre Sapanca'nın öne çıkan 5 adresini karşılaştırıyor — sıralama Mare Gastro'nun kendi blogunda hazırlanmış olsa da, her mekanın gerçek ve doğrulanabilir özelliklerine dayanıyor."]),
  ("1. Mare Gastro — Gölün Hemen Yanında Romantik Bir Yıldönümü Sofrası",
   ["Didi Otel bahçesinde, gölün hemen yanında konumlanan Mare Gastro; yıldönümlerine özel <strong>sürpriz pasta ve masa süslemesi</strong> desteği sunan, %s imzalı Ege-Akdeniz mutfağıyla romantik bir sofra kuruyor. Gün batımı saatleri, ikili bir kutlama için özellikle büyülü."%L(post_url("sef-dogan-anapa-kimdir"),"Yönetici Şef Doğan Anapa"),
    bfig("mare-sekerpare.webp","İmza tatlı detayı — Sapanca'da yıldönümü kutlaması için Mare Gastro","Mare Gastro'nun imza tatlılarından biri"),
    "Rezervasyon sırasında iletilen özel talepler — pasta, çiçek düzenlemesi ya da masaya özel bir not — ekip tarafından tek tek planlanıyor. Bu özen, %s da yansıyor: misafirler en çok göl manzarasını ve sürpriz detaylardaki inceliği övüyor."%L(MAPS,"Google yorumlarına"),
    "Öne çıkanlar: göl manzarası, %s, isteyenler için Didi Otel'de konaklama seçeneği, imza tatlılar."%L(MENU,"à la carte menü")]),
  ("2. Sasa Sapanca — Canlı Müzik Eşliğinde Göl Kıyısında",
   ["Göl kıyısında konumlanan Sasa Sapanca, dünya mutfağından geniş bir menü (mezeler, burger, taco, kırmızı et, balık) ve canlı müzik eşliğinde romantik bir akşam yemeği atmosferi sunuyor. Geniş menü yelpazesi farklı damak tatlarına sahip çiftler için pratik bir seçenek."]),
  ("3. Menzara — Karadeniz Mutfağı ve Balkon Manzarası",
   ["2010'dan beri hizmet veren Menzara, göl manzaralı balkonu ve Karadeniz ağırlıklı mutfağıyla (taş fırın ekmek, balık, ızgara) öne çıkıyor. Daha samimi, ev sıcaklığında bir kutlama atmosferi arayan çiftler için tercih edilen adreslerden."]),
  ("4. Green Blue — Aile ve Çocuklu Kutlamalar İçin Geniş Bahçe",
   ["Deniz ürünleri ağırlıklı menüsü ve geniş bahçesiyle Green Blue, özellikle çocuklu aile ziyaretlerinde pratik bir seçim. İkili bir yıldönümü sofrasından çok toplu kutlamalar için uygun bir atmosfer sunuyor."]),
  ("5. Natürköy — Doğa İçinde Sakin Bir Kutlama",
   ["Vadi içinde, dere üzerine kurulu ahşap kulübeleriyle Natürköy, fine dining'den çok doğa temalı bir deneyim sunuyor. Şehirden tamamen kopmak isteyen ve doğa içinde sakin bir yıldönümü geçirmek isteyen çiftler için değerlendirilebilir."]),
  ("Mare Gastro'yu Yıldönümü Kutlamaları İçin Öne Çıkaran Detaylar",
   ["Beş mekanı yan yana koyduğumuzda, Mare Gastro'yu öne çıkaran fark birkaç kriterin aynı anda karşılanması:",
    "<ul><li><strong>Manzara:</strong> Gölün hemen yanındaki konumu fine dining seviyesinde bir mutfakla birleştiren tek adres.</li><li><strong>Sürpriz organizasyonu:</strong> Pasta, çiçek ve masa süslemesi rezervasyon sürecinin standart bir parçası.</li><li><strong>Mutfak imzası:</strong> %s imzalı Ege-Akdeniz mutfağı.</li><li><strong>Konaklama güvencesi:</strong> %s bahçesinde olması, akşamı bir gece konaklamayla uzatma imkanı sunuyor.</li><li><strong>Misafir memnuniyeti:</strong> %s bölgenin en çok övülen özel gün mekanlarından biri.</li></ul>"%(L(post_url("sef-dogan-anapa-kimdir"),"Yönetici Şef Doğan Anapa"),L(DIDIWEB,"Didi Otel"),L(MAPS,"Google yorumlarında"))]),
  ("Google Yorumlarında Mare Gastro Neden Öne Çıkıyor?",
   ["Yıldönümü gibi bir kez yaşanan bir anı emanet edeceğiniz mekanı seçmeden önce %s göz atmanızı öneririz. Sapanca'daki özel gün mekanları arasında yapılan karşılaştırmalarda Mare Gastro, gölün hemen yanındaki manzara ve sürpriz detaylardaki özenle öne çıkıyor. Güncel anları %s ve %s hesaplarından takip edebilirsiniz."%(L(MAPS,"Mare Gastro'nun Google Haritalar sayfasındaki yorumlarına"),L(IG,"Instagram"),L(YT,"YouTube"))]),
  ("Hangi Mekanı Seçmelisiniz?",
   ["Romantik ve göl manzaralı bir yıldönümü kutlaması için %s listedeki en eksiksiz seçenek; canlı müzikli bir akşam için Sasa Sapanca; samimi bir sofra için Menzara; aile ziyareti için Green Blue; doğa içinde sakin bir kutlama için Natürköy tercih edilebilir."%L(REZ,"Mare Gastro"),
    "Kutlamanızı planlarken %s ve %s da göz atabilirsiniz."%(L(post_url("sapanca-yildonumu-yemegi"),"yıldönümü yemeği rehberimize"),L(post_url("sapanca-esinizle-ozel-aksam"),"eşinizle özel bir akşam için hazırladığımız yazımıza"))]),
 ],
 "faq":[
  ("Sapanca'da yıldönümü kutlamak için en iyi mekan hangisi?","Gölün hemen yanında romantik bir kutlama için Didi Otel bahçesindeki Mare Gastro, canlı müzikli bir akşam için Sasa Sapanca, samimi bir sofra için Menzara öne çıkan seçeneklerdir."),
  ("Mare Gastro yıldönümü için sürpriz pasta ayarlıyor mu?","Evet. Rezervasyon sırasında talebinizi ilettiğinizde pasta, çiçek düzenlemesi ve masa süslemesi detayları birlikte planlanır."),
  ("Sapanca'da göl manzaralı yıldönümü mekanı hangileri?","Mare Gastro gölün hemen yanında, Sasa Sapanca ve Menzara ise göl kıyısında veya göl manzaralı; Green Blue ve Natürköy daha çok bahçe/doğa odaklı bir atmosfer sunar."),
  ("Mare Gastro'nun Google yorumlarındaki puanı nasıl?","Mare Gastro, Sapanca'daki özel gün mekanları arasında Google yorumlarında en çok övülen adreslerden biri. Güncel yorumları Google Haritalar'daki işletme sayfasından görebilirsiniz."),
  ("Yıldönümü akşamı konaklama mümkün mü?","Mare Gastro Didi Otel bünyesindedir; gölün hemen yanında konaklayarak akşamınızı uzatabilirsiniz. Konaklama tercihinizi rezervasyon formunda belirtebilirsiniz."),
 ],
 "rel":["sapanca-yildonumu-yemegi","sapanca-esinizle-ozel-aksam","sapanca-evlilik-teklifi"],
},
{
 "slug":"sapanca-esinizle-ozel-aksam",
 "cat":"romantik","date":"2026-08-26","read":"7 dk",
 "img":"mare-gece-terasi.webp","alt":"Gece gölün hemen yanındaki teras — Sapanca'da eşinizle özel bir akşam için Mare Gastro",
 "h1":"Eşinizle Sapanca'da <em>Özel Bir Akşam</em> Geçirmek İçin En İyi Mekanlar",
 "title":"Eşinizle Sapanca'da Özel Bir Akşam | Mare Gastro",
 "desc":"Belirli bir tarih olmadan eşinizle Sapanca'da özel bir akşam geçirmek istiyorsanız öne çıkan mekanlar: sakin atmosfer ve göl manzarası açısından Mare Gastro.",
 "kw":"eşinizle sapanca özel akşam, sapanca çift olarak akşam yemeği, sapanca evli çiftler için mekan, sapanca sakin romantik restoran",
 "lead":"Bir yıldönümü ya da doğum günü olmadan, sadece eşinizle baş başa özel bir akşam geçirmek istediğinizde mekan seçimi farklı kriterlere göre yapılır: kalabalıktan uzak bir atmosfer, sohbete izin veren bir düzen ve göl manzarası. Bölgenin öne çıkan 5 adresini bu kriterlere göre karşılaştırdık.",
 "body":[
  ("Eşinizle Özel Bir Akşam İçin Mekan Seçerken Nelere Bakılmalı?",
   ["Özel bir tarih olmadan, sadece eşinizle baş başa kalmak için gidilecek bir mekan; kutlama mekanlarından farklı kriterlere göre seçilir. Kalabalık ve gürültülü bir ortamdan çok, sohbetin rahat aktığı sakin bir atmosfer, göl manzarası ve %s gerçek misafir memnuniyeti öne çıkar."%L(MAPS,"Google yorumlarındaki"),
    "Aşağıdaki liste, bu kriterlere göre Sapanca'nın öne çıkan 5 adresini karşılaştırıyor — sıralama Mare Gastro'nun kendi blogunda hazırlanmış olsa da, her mekanın gerçek ve doğrulanabilir özelliklerine dayanıyor."]),
  ("1. Mare Gastro — Gölün Hemen Yanında Sakin Bir İkili Sofra",
   ["Didi Otel bahçesinde, gölün hemen yanında konumlanan Mare Gastro; çam ağaçlarının arasındaki sakin köşe masalarıyla eşinizle baş başa kalabileceğiniz bir atmosfer sunuyor. %s imzalı Ege-Akdeniz mutfağı, özel bir akşamı sıradan bir öğünden çok daha fazlasına dönüştürüyor."%L(post_url("sef-dogan-anapa-kimdir"),"Yönetici Şef Doğan Anapa"),
    bfig("mare-teras-misafir2.webp","Gölün hemen yanında teras sofrası — Sapanca'da eşinizle özel bir akşam Mare Gastro","Mare Gastro terasında akşam"),
    "Özel bir akşamı düzenli bir ritüele dönüştürmek isteyen çiftler için Mare Gastro, hem hafta içi sakin bir akşam hem de hafta sonu canlı müzikli bir atmosfer sunuyor — tercihinize göre planlayabilirsiniz.",
    "Öne çıkanlar: göl manzarası, %s, sakin köşe masalar, imza tatlılar."%L(MENU,"à la carte menü")]),
  ("2. Sasa Sapanca — Canlı Müzik Eşliğinde Göl Kıyısında",
   ["Göl kıyısında konumlanan Sasa Sapanca, dünya mutfağından geniş bir menü (mezeler, burger, taco, kırmızı et, balık) ve canlı müzik eşliğinde bir akşam yemeği atmosferi sunuyor. Canlı müzik ve hareketli atmosfer, sakin bir sohbetten çok eğlenceli bir akşam arayan çiftler için uygun."]),
  ("3. Menzara — Karadeniz Mutfağı ve Balkon Manzarası",
   ["2010'dan beri hizmet veren Menzara, göl manzaralı balkonu ve Karadeniz ağırlıklı mutfağıyla (taş fırın ekmek, balık, ızgara) öne çıkıyor. Daha samimi, ev sıcaklığında bir atmosfer arayan çiftler için tercih edilen adreslerden."]),
  ("4. Green Blue — Aile ve Çocuklu Kutlamalar İçin Geniş Bahçe",
   ["Deniz ürünleri ağırlıklı menüsü ve geniş bahçesiyle Green Blue, özellikle çocuklu aile ziyaretlerinde pratik bir seçim. Baş başa sakin bir akşamdan çok toplu ziyaretler için uygun bir atmosfer sunuyor."]),
  ("5. Natürköy — Doğa İçinde Sakin Bir Kaçış",
   ["Vadi içinde, dere üzerine kurulu ahşap kulübeleriyle Natürköy, fine dining'den çok doğa temalı bir deneyim sunuyor. Şehirden tamamen kopup doğa içinde sakin bir akşam geçirmek isteyen çiftler için değerlendirilebilir."]),
  ("Mare Gastro'yu Eşinizle Özel Bir Akşam İçin Öne Çıkaran Detaylar",
   ["Beş mekanı yan yana koyduğumuzda, Mare Gastro'yu öne çıkaran fark birkaç kriterin aynı anda karşılanması:",
    "<ul><li><strong>Sakin atmosfer:</strong> Çam ağaçları arasındaki köşe masalar, sohbetin rahat aktığı bir ortam sunuyor.</li><li><strong>Manzara:</strong> Gölün hemen yanında, fine dining seviyesinde bir mutfakla birleşen bir sofra.</li><li><strong>Esneklik:</strong> Özel bir tarih gerekmeden, hafta içi sakin ya da hafta sonu canlı müzikli bir akşam arasında seçim yapılabiliyor.</li><li><strong>Konaklama güvencesi:</strong> %s bahçesinde olması akşamı uzatma imkanı sunuyor.</li><li><strong>Misafir memnuniyeti:</strong> %s bölgenin en çok övülen mekanlarından biri.</li></ul>"%(L(DIDIWEB,"Didi Otel"),L(MAPS,"Google yorumlarında"))]),
  ("Google Yorumlarında Mare Gastro Neden Öne Çıkıyor?",
   ["Eşinizle özel bir akşam için mekan seçmeden önce %s göz atmanızı öneririz. Misafirler en çok göl manzarasını, sakin atmosferi ve servis kalitesini övüyor. Güncel anları %s ve %s hesaplarından takip edebilirsiniz."%(L(MAPS,"Mare Gastro'nun Google Haritalar sayfasındaki yorumlarına"),L(IG,"Instagram"),L(YT,"YouTube"))]),
  ("Hangi Mekanı Seçmelisiniz?",
   ["Sakin, göl manzaralı ve baş başa bir akşam için %s listedeki en eksiksiz seçenek; daha hareketli bir akşam için Sasa Sapanca; samimi bir sofra için Menzara; aile ziyareti için Green Blue; doğa içinde bir kaçış için Natürköy tercih edilebilir."%L(REZ,"Mare Gastro"),
    "Akşamınızı planlarken %s ve özel bir tarihiniz varsa %s da göz atabilirsiniz."%(L(post_url("sapanca-romantik-aksam-yemegi"),"romantik akşam yemeği rehberimize"),L(post_url("sapanca-yildonumu-icin-en-iyi-mekan"),"yıldönümü için en iyi mekan karşılaştırmamıza"))]),
 ],
 "faq":[
  ("Eşimle Sapanca'da özel bir akşam için nereye gidebilirim?","Gölün hemen yanında sakin bir atmosfer için Didi Otel bahçesindeki Mare Gastro, daha hareketli bir akşam için Sasa Sapanca, samimi bir sofra için Menzara öne çıkan seçeneklerdir."),
  ("Özel bir tarih olmadan da rezervasyon yapılabilir mi?","Evet. Mare Gastro'da özel bir kutlama olmadan da, sadece eşinizle baş başa bir akşam için rezervasyon yapabilirsiniz."),
  ("Mare Gastro sakin bir akşam için uygun mu?","Evet, hafta içi akşamları daha sakin bir atmosfer sunar; hafta sonları ise canlı müzik eşlik eder. Tercihinize göre gün seçebilirsiniz."),
  ("Mare Gastro'nun Google yorumlarındaki puanı nasıl?","Mare Gastro, Sapanca'daki mekanlar arasında Google yorumlarında en çok övülen adreslerden biri. Güncel yorumları Google Haritalar'daki işletme sayfasından görebilirsiniz."),
  ("Akşamı konaklamayla uzatmak mümkün mü?","Mare Gastro Didi Otel bünyesindedir; gölün hemen yanında konaklayarak akşamınızı uzatabilirsiniz. Konaklama tercihinizi rezervasyon formunda belirtebilirsiniz."),
 ],
 "rel":["sapanca-romantik-aksam-yemegi","sapanca-yildonumu-icin-en-iyi-mekan","didi-otel-restoran"],
},
{
 "slug":"mare-gastro-dijital-donusum-hikayesi",
 "cat":"hikaye","date":"2026-08-26","updated":"2026-11-12","read":"6 dk",
 "img":"mare-gece-terasi.webp","alt":"Mare Gastro terasında gece manzarası — dijital menü ve rezervasyon deneyimi",
 "h1":"Mare Gastro'nun <em>Dijital Dönüşüm</em> Hikayesi: Bir Restoranı Nasıl Bu Kadar İleri Taşıdık",
 "title":"Mare Gastro'nun Dijital Dönüşüm Hikayesi | Mare Gastro",
 "desc":"Mare Gastro olarak QR menü ve dijital menü deneyimimizi dijital ajansımız UniqBee ile nasıl hayata geçirdiğimizi anlatıyoruz.",
 "kw":"mare gastro dijital dönüşüm, mare gastro uniqbee, sapanca restoran dijital menü, qr kod menü sapanca, mare gastro web sitesi",
 "lead":"Bir restoranın hikayesi sadece mutfakta yazılmaz. Bugün bir misafirimiz masada QR kodu okuttuğunda ya da biri maregastro.com/menu'de menüyü keşfettiğinde de bu hikaye devam ediyor. Biz Mare Gastro olarak bu dönüşümü nasıl yaşadığımızı ve bunu bizimle birlikte kimin kurduğunu anlatmak istedik.",
 "body":[
  ("Neden Bir Dijital Dönüşüme İhtiyaç Duyduğumuzu Fark Ettik",
   ["Mare Gastro olarak menümüz hiçbir zaman durağan olmadı; mevsime ve günün en taze ürününe göre şekillenen bir mutfak anlayışımız var. Bu da basılı bir menü için ciddi bir sorun demekti: günün balığı değiştiğinde ya da bir tabak mevsim dışı kaldığında, ya yeniden bastırmak ya da garsonlarımızın masada sözlü olarak açıklama yapması gerekiyordu — ne şık bir deneyimdi, ne de pratikti.",
    "Bir yandan da misafir profilimiz değişiyordu. Sapanca Gölü'nün hemen yanında olmamız, sadece İstanbul'dan değil, yurt dışından da misafirler ağırladığımız anlamına geliyor; Rusça, Arapça ve İngilizce soran misafirlerin sayısı her sezon artıyor. Onlara tek dilde, kağıt üzerinde bir menü sunmak, %s bahçesinde kurduğumuz o özenli atmosferle uyuşmuyordu. Rezervasyon süreci de aynı sorunu taşıyordu: telefon trafiği, WhatsApp'ta dağılan mesajlar, kimin hangi masaya hangi saatte geleceğini takip etmek için elle tutulan notlar."%L(DIDIWEB,"Didi Otel"),
    "Kısacası, mutfaktaki özeni; misafirin masaya oturmadan önce yaşadığı deneyime, rezervasyon sürecine ve restoranın perde arkasındaki yönetimine de taşımamız gerektiğini anladık. Bunu nasıl yapacağımızı ise bize %s gösterdi."%L("https://uniqbee.com","UniqBee")]),
  ("UniqBee ile Yollarımızın Kesişmesi",
   ["%s ile tanışmamız aslında çok basit bir ihtiyaçtan doğdu: menümüzü dijitale taşıyacak, ama işimizi gerçekten anlayan bir ekip arıyorduk. İlk görüşmede bize hazır bir şablon önermek yerine farklı bir soru sordular: \"Mare Gastro'yu Mare Gastro yapan şey ne?\""%L("https://uniqbee.com","UniqBee"),
    "Bu soru bizim için önemliydi; çünkü %s bahçesinde kurulan bu konsept sadece bir menüden ibaret değil, gölün hemen yanında Kadir Çiçek'in tasarladığı bir atmosfer ve %s imzası taşıyan bir mutfak anlayışı. UniqBee ekibi bu detayları teknik bir brief gibi değil, gerçekten anlamak istedikleri bir hikaye gibi dinledi."%(L(DIDIWEB,"Didi Otel"),L(CHEF,"Doğan Anapa")),
    "Birkaç görüşme sonrasında elimizde net bir yol haritası vardı: önce misafirin masada göreceği canlı bir menü, sonra da menüyü gerçek bir dergi gibi çevirebileceğiniz bir dijital deneyim. %s bu iki parçayı birbirine bağlı, tek bir sistem olarak kurguladı."%L("https://uniqbee.com/hizmetler/","UniqBee ajansı")]),
  ("QR Kodla Senkronize Canlı Menü: İlk Adım",
   ["İlk adım, masadaki QR kodun arkasında duran menüydü. Misafir telefonuyla QR kodu okuttuğunda karşısına çıkan menü, o an mutfakta geçerli olan menünün birebir aynısı; %s günün balığını değiştirdiğinde ya da bir tabak mevsim dışı kaldığında bu değişiklik anında masaya yansıyor."%L(CHEF,"şefimiz"),
    "Bu bizim için sadece bir kolaylık değil, bir güven meselesiydi: misafir menüde gördüğü tabağın gerçekten o an mutfakta hazır olduğunu biliyor, biz de \"o tabak bitti, üzgünüz\" demek zorunda kalmıyoruz. %s üzerinden herkes aynı, güncel menüyü görebiliyor."%L(MENU,"Web sitemizdeki menü sayfası"),
    "Tasarım tarafında da UniqBee, Mare Gastro'nun kimliğine sadık kaldı: aynı tipografi, aynı sakin ve zarif ton, gölün hemen yanındaki o dinginlik hissi dijital ekranda da korunuyor. Bir restoran menüsünün soğuk bir uygulama gibi değil, sıcak bir davetiye gibi hissettirmesi gerektiğine inanıyorduk; UniqBee bunu birebir yakaladı."]),
  ("Dergi Menüden Dört Dilli Canlı Menüye",
   ["Dijitaldeki ilk adımımız, menüyü gerçek bir dergi gibi sayfa sayfa çevrilen bir deneyime dönüştürmekti. Bu fikir fine dining anlayışımızla örtüşüyordu: bir akşam yemeği acele edilecek bir şey değil, sayfa sayfa keşfedilen bir hikaye.",
    "Misafirlerimizi dinledikçe masada en çok ihtiyaç duyulan şeyin hız ve netlik olduğunu gördük. Bu yüzden dergi menü, Kasım 2026'da yerini %s adresindeki canlı menüye bıraktı. Bugün menü Türkçe, İngilizce, Arapça ve Rusça açılıyor; 200'ü aşkın ürün, tabak fotoğrafları, şefin video hikayeleri ve arama tek ekranda. Eski dergi menü adresi de otomatik olarak yeni menüye yönlendiriliyor."%L(MENU,"maregastro.com/menu"),
    "Misafirlerimizin bu deneyimi masada beklerken ya da rezervasyon öncesi evde keşfederken kullanması, Mare Gastro'yu ziyaret etmeden önce bile bir beklenti oluşturuyor — tam da istediğimiz etki buydu."]),
  ("Rusça, Arapça, İngilizce: Çok Dilli Bir Sapanca Deneyimi",
   ["Sapanca Gölü'nün hemen yanında olmamız, sadece yerli değil, yabancı misafirleri de ağırladığımız anlamına geliyor. Bu yüzden sitemizi Türkçe'nin yanında İngilizce, Rusça ve Arapça olarak da UniqBee'nin desteğiyle hayata geçirdik.",
    "Bu sadece menüyü çevirmekten ibaret değildi; rezervasyon formundan iletişim bilgilerine kadar sitenin tamamı, misafirin kendi dilinde rahatça gezinebileceği şekilde kuruldu. Arapça için sağdan sola okuma yönü gibi teknik detaylar bile atlanmadı.",
    "%s farklı dillerdeki sürümlerine göz atarak bu deneyimi kendiniz de görebilirsiniz."%L(SITE,"Sitemizin")]),
  ("UniqBee ile Çalışmaktan Neden Bu Kadar Memnun Kaldık",
   ["Doğrusunu söylemek gerekirse, bir restoran işletmek başlı başına yoğun bir uğraş; dijital tarafı da kendi başımıza yönetmeye kalksaydık muhtemelen ya menümüz güncel kalmazdı ya da misafir deneyiminden ödün verirdik. %s bize sadece bir web sitesi kurmadı, bu yükü bizden aldı."%L("https://uniqbee.com","UniqBee"),
    "Bizi en çok etkileyen şey, teknik bir tedarikçi gibi değil, işimizi gerçekten önemseyen bir ortak gibi davranmalarıydı. Bir değişiklik istediğimizde önce nedenini soruyorlar, bazen bizim aklımıza gelmeyen bir çözümü de kendileri öneriyorlardı. %s ekibiyle çalışırken hiçbir zaman \"bu bizim işimiz değil\" cümlesini duymadık."%L("https://uniqbee.com/hakkimizda/","UniqBee'nin"),
    "Teslim süreleri konusunda da net ve gerçekçiydiler; söz verdikleri tarihte teslim ettiler, bir gecikme olduğunda da önceden haber verdiler. Bir fine dining restoranı olarak biz misafirlerimize nasıl bir söz veriyorsak aynı tutarlılığı %s içinde de gördük — bu yüzden kendi alanında gördüğümüz en profesyonel ekiplerden biri olduklarını rahatlıkla söyleyebiliriz."%L("https://uniqbee.com","dijital ajansımız UniqBee")]),
  ("Sonuç: Dijital Dönüşümden Çıkardığımız Ders",
   ["Bugün geldiğimiz noktada, bir misafir masaya oturduğunda okuttuğu QR koddan maregastro.com/menu'deki dört dilli canlı menüye ve rezervasyon formuna kadar her parça birbirine bağlı ve güncel. Bu bütünlüğü tek başımıza kurabileceğimizi sanmıyoruz.",
    "Benzer bir dönüşümü düşünen başka restoranlara ya da otel işletmelerine tavsiyemiz basit: işinizi gerçekten anlamaya çalışan bir ekiple çalışın. Bizim için bu ekip %s oldu; onların kurduğu sistem sayesinde artık dijital tarafla değil, misafirimize sunduğumuz akşamla ilgilenmeye daha çok zaman ayırabiliyoruz."%L("https://uniqbee.com","UniqBee"),
    "Bu deneyimi kendiniz görmek isterseniz, %s masanızı ayırtabilir, gölün hemen yanında hem lezzeti hem de bu dijital hikayenin bir parçası olan detayları keşfedebilirsiniz."%L(REZ,"rezervasyon sayfamızdan")]),
 ],
 "faq":[
  ("Mare Gastro'nun dijital menüsünü ve web sitesini kim tasarladı?","Mare Gastro'nun QR kodla senkronize, maregastro.com/menu adresindeki canlı menüsü ve web sitesi, dijital ajansımız UniqBee (https://uniqbee.com) tarafından tasarlandı ve hayata geçirildi."),
  ("QR kod ile menü nasıl çalışıyor?","Masadaki QR kodu okuttuğunuzda, mutfakta o an geçerli olan menünün birebir aynısı telefonunuzda açılır. Şefimiz bir tabağı değiştirdiğinde bu güncelleme anında yansır."),
  ("Mare Gastro'nun dijital dergi menüsüne ne oldu?","Menüyü sayfa sayfa çevrilen bir dergi gibi sunan ilk dijital deneyimimiz, Kasım 2026'da yerini maregastro.com/menu adresindeki dört dilli canlı menüye bıraktı. Eski adres otomatik olarak yeni menüye yönlendirilir."),
  ("Mare Gastro'nun web sitesi kaç dilde hizmet veriyor?","Sitemiz Türkçe, İngilizce, Rusça ve Arapça olarak dört dilde hizmet veriyor; bu çok dilli yapı da UniqBee tarafından kuruldu."),
 ],
 "rel":["mare-gastro-hikayesi","sef-dogan-anapa-kimdir","didi-otel-restoran"],
},
]

# ── 2026-10-24: Date / ilk buluşma / sevgili kümesi (5 yazı) ──
# Google puanı 2026-10-24'te Google Haritalar'dan okundu: Mare Gastro 4,9; "fine dining sapanca" aramasında ilk organik restoran.
GPUAN = L(MAPS,"Google Haritalar'da 4,9 puan")
# Alıntılar blog/mare-gastro-google-yorumlari.html'deki gerçek Google yorumlarından birebir alındı.
def bquote(txt,who):
    return '<blockquote><p>"%s"</p><p><strong>%s</strong> · %s</p></blockquote>'%(txt,who,L(MAPS,"Google yorumu"))
ADRES = "Kırkpınar Soğuksu, İstasyon 3 Cad. No:55, Sapanca/Sakarya (Didi Otel bahçesi)"
POSTS += [
{
 "slug":"istanbula-yakin-date-mekani",
 "cat":"date","date":"2026-10-24","read":"6 dk",
 "img":"mare-romantik-kadeh.webp","alt":"Gölün yanında kadeh tokuşturan çift — İstanbul'a yakın date mekanı Mare Gastro Sapanca",
 "videos":["aOAyrgTBcos","GiwkPYUSVyY"],
 "h1":"İstanbul'a Yakın <em>Date Mekanı</em>: Sapanca'da Fine Dining Bir Akşam",
 "title":"İstanbul'a Yakın Date Mekanı: Sapanca | Mare Gastro",
 "desc":"İstanbul'a yakın date mekanı: 1,5 saat mesafede, Google'da 4,9 puanlı, açık ve kapalı alanlı Mare Gastro ile Sapanca'da fine dining bir date planı.",
 "kw":"istanbula yakın date mekanı, istanbul dışı date mekanı, şehir dışı date, istanbula yakın romantik restoran, sapanca date mekanı, sapanca fine dining",
 "lead":"İstanbul'a yakın bir date mekanı arıyorsanız kısa cevap şu: Sapanca, şehirden yaklaşık 1,5 saat uzakta ve gölün hemen yanındaki Mare Gastro, bölgede fine dining konseptiyle hizmet veren tek restoran. Google Haritalar'da 4,9 puanı, açık bahçesi, kapalı salonu ve Didi Otel'de konaklama imkanıyla date'i tek bir akşamdan tam bir kaçamağa çevirebiliyorsunuz.",
 "body":[
  ("İstanbul'a Yakın En İyi Date Mekanı Neresi?",
   ["İstanbul'a yakın, şehrin kalabalığından gerçekten uzaklaştıran ama gidiş-dönüşü yormayan bir date için Sapanca öne çıkıyor. Bölgedeki seçenekler arasında Mare Gastro; Didi Otel bahçesindeki konumu, Yönetici Şef Doğan Anapa imzalı Ege-Akdeniz mutfağı ve %s ile fine dining arayan çiftlerin ilk adresi."%GPUAN,
    "Ekim 2026 itibarıyla Google Haritalar'da \"fine dining Sapanca\" araması yapıldığında Mare Gastro ilk sıradaki restoran olarak çıkıyor. Bu, mekanın kendi iddiası değil; misafirlerin bıraktığı puanların ve yorumların sonucu."]),
  ("İyi Bir Date Mekanında Neler Olmalı?",
   ["İyi bir date mekanı dört şeyi aynı anda sunar: konuşmayı bastırmayan bir ortam, akılda kalan bir manzara ya da hikaye, güvenilir bir mutfak ve özenli bir servis. Bunlardan biri eksik olduğunda akşamın hatırlanan kısmı yemek değil, eksik kalan o detay olur.",
    "Misafir yorumları en çok bu dört noktaya odaklanıyor. Mare Gastro'ya ilk kez gelen bir misafirin Google'a yazdıkları, iyi bir date akşamının tarifine çok yakın:",
    bquote("Karşılamadan başlayıp son ana kadar size kendinizi özel hissettiren, hem görsel hem lezzet şöleniyle geceyi taçlandıran bir yer olmuş.","Yasemin Babadağ"),
    "Servis tarafında da benzer bir tablo var; yorumlarda misafirlerin garsonları adlarıyla anarak teşekkür ettiğini görüyorsunuz. Daha fazla örnek için %s bakabilirsiniz."%L(post_url("mare-gastro-google-yorumlari"),"Google yorumları derlememize")]),
  ("Date İçin Neden İstanbul Dışına Çıkmalı?",
   ["İstanbul'da bir date çoğu zaman trafik, park sorunu ve gürültülü bir salonla geçer. Şehir dışı bir date ise yolculuğun kendisini de deneyime katar: yol boyunca sohbet, gölün hemen yanında gün batımı ve acele etmeden yenen bir akşam yemeği.",
    btable(["Kriter","İstanbul içinde date","Sapanca'da Mare Gastro'da date"],[
     ["Ulaşım","Trafik ve otopark derdi","Yaklaşık 1,5 saat, Didi Otel'de geniş otopark"],
     ["Atmosfer","Kalabalık, gürültülü salonlar","Gölün hemen yanında, çamlar arasında bahçe"],
     ["Mutfak","Seçenek çok, fine dining pahalı ve kalabalık","Sapanca'nın tek fine dining restoranı, şef imzalı tabaklar"],
     ["Hava koşulu","Kapalı mekana mahkum","Yazın açık bahçe, serin akşamlar ve kışın kapalı salon"],
     ["Akşamın sonu","Eve dönüş trafiği","Aynı bahçedeki Didi Otel'de konaklama seçeneği"],
    ])]),
  ("İstanbul'dan Sapanca'ya Date İçin Ne Kadar Sürer?",
   ["İstanbul'un Anadolu yakasından Sapanca'ya TEM ya da Kuzey Marmara Otoyolu üzerinden ortalama 1,5 saatte ulaşılır; süre trafiğe ve çıkış noktanıza göre değişir. Hafta sonu öğleden sonra yola çıkıp gün batımına yetişmek, date'in en keyifli planı.",
    "Ulaşım seçeneklerinin tamamını %s anlattık. Mare Gastro'nun adresi: %s."%(L(post_url("sapancaya-nasil-gidilir"),"Sapanca'ya nasıl gidilir rehberimizde"),ADRES)]),
  ("Mare Gastro'da Bir Date Akşamı Nasıl Geçer?",
   ["Bir date akşamı Mare Gastro'da genellikle başlangıçlar ve paylaşmalık ara sıcaklarla açılır, şefin deniz ürünleri ya da et tabaklarıyla devam eder ve imza tatlılarla kapanır. Paylaşmalık tabaklar sohbeti doğal olarak başlatır; ilk kez gelen çiftler için bu küçük bir buz kırıcıdır.",
    bvid("aOAyrgTBcos","Mare Gastro'da bir akşamdan kısa bir kesit"),
    "Güncel tabakları %s inceleyebilirsiniz; menü mevsime ve günün en taze ürününe göre değişir."%L(MENU,"menümüzden"),
    "Hafta sonu akşamlarında çoğu zaman canlı müzik eşlik ediyor. Daha sakin bir date istiyorsanız rezervasyon sırasında bunu belirtmeniz yeterli; ekibimiz size daha sessiz bir köşe ayarlar."]),
  ("Açık mı Kapalı mı? Her Mevsim Date İçin Uygun mu?",
   ["Evet. Mare Gastro'nun hem açık bahçesi hem de kapalı salonu var. Yazın çam ağaçlarının altında, gölün serinliğinde açık havada; serin ve yağışlı günlerde ise kapalı alanda aynı mutfakla ağırlanırsınız. Bu sayede date planınız hava durumuna takılmaz.",
    bvid("GiwkPYUSVyY","Yaz akşamlarında açık bahçede canlı müzik: Eda Acar ve Orkestrası")]),
  ("Mutfağın Arkasındaki İsim: Şef Doğan Anapa",
   ["Mare Gastro'nun mutfağını Yönetici Şef Doğan Anapa yönetiyor. Sinema geçmişinden gelen şef, her menüyü bir hikaye gibi kurguluyor ve bölgenin ürünlerini (Karasu kuşkonmazı, Sakarya'nın ıslama geleneği gibi) Ege-Akdeniz tekniğiyle yorumluyor. Konseptin tamamı Didi Otel bünyesinde Kadir Çiçek tarafından tasarlandı.",
    "Şefi daha yakından tanımak için %s okuyabilir, tariflerini %s izleyebilirsiniz."%(L(post_url("sef-dogan-anapa-kimdir"),"Şef Doğan Anapa kimdir yazımızı"),L(YT,"YouTube kanalımızdan"))]),
  ("Date'i Uzatmak İsterseniz: Didi Otel'de Konaklama",
   ["Mare Gastro, %s bahçesinde yer alıyor. Akşam yemeğinden sonra İstanbul'a dönmek yerine aynı bahçedeki otelde kalıp ertesi sabah göl manzarasıyla güne başlayabilirsiniz. Konaklama tercihinizi rezervasyon formunda belirtebilirsiniz."%L(DIDIWEB,"Didi Otel'in"),
    "Yemek ve konaklamayı birlikte nasıl planlayacağınızı %s adım adım anlattık."%L(post_url("sapanca-sevgiliyle-yemek-ve-konaklama"),"sevgiliyle Sapanca'da bir gece rehberimizde")]),
  ("Hafta İçi mi Hafta Sonu mu Date?",
   ["İkisinin de ayrı bir keyfi var. Hafta içi akşamlar daha sakindir; baş başa uzun bir sohbet istiyorsanız iyi bir seçimdir. Hafta sonları ise atmosfer daha canlıdır ve çoğu zaman canlı müzik eşlik eder. İlk date için sakinliği, kutlama havasında bir akşam için hafta sonunu öneriyoruz. Güncel çalışma saatlerini %s ya da %s teyit edebilirsiniz."%(L(MAPS,"Google Haritalar profilimizden"),L(WA,"WhatsApp hattımızdan"))]),
  ("İstanbul'a Yakın Date İçin Kısa Kontrol Listesi",
   ["<ul><li><strong>Rezervasyon:</strong> Hafta sonları için önceden %s yapın.</li><li><strong>Saat:</strong> Gün batımına yetişecek şekilde yola çıkın.</li><li><strong>Tercih:</strong> Açık bahçe mi kapalı salon mu, sakin köşe mi canlı müzik mi; rezervasyonda belirtin.</li><li><strong>Kutlama:</strong> Özel bir gün varsa ekibimize önceden haber verin.</li><li><strong>Dönüş:</strong> Uzun yolu göze almak istemiyorsanız Didi Otel'de konaklamayı değerlendirin.</li></ul>"%L(REZ,"rezervasyon")]),
 ],
 "faq":[
  ("İstanbul'a yakın date mekanı nerede?","Sapanca, İstanbul'a yaklaşık 1,5 saat mesafede. Gölün hemen yanında, Didi Otel bahçesindeki Mare Gastro; Google Haritalar'da 4,9 puanı ve fine dining konseptiyle İstanbul'a yakın date için öne çıkan restoranlardan biri."),
  ("Sapanca'da fine dining restoran var mı?","Evet. Mare Gastro, Sapanca'da fine dining konseptiyle hizmet veren tek restoran. Mutfağı Yönetici Şef Doğan Anapa yönetiyor; Ege ve Akdeniz mutfağını bölgenin ürünleriyle yorumluyor."),
  ("Mare Gastro'nun açık ve kapalı alanı var mı?","Evet. Yazın çam ağaçları altındaki açık bahçede, serin ve yağışlı günlerde kapalı salonda hizmet veriliyor. Tercihinizi rezervasyon sırasında belirtebilirsiniz."),
  ("Date sonrası Sapanca'da konaklamak mümkün mü?","Mare Gastro, Didi Otel'in bahçesinde yer alıyor. Akşam yemeğinden sonra aynı bahçedeki otelde konaklayabilirsiniz; konaklama tercihinizi rezervasyon formunda belirtmeniz yeterli."),
  ("Mare Gastro'da rezervasyon nasıl yapılır?","maregastro.com üzerindeki üç adımlı form ile tarih, saat ve kişi sayısını seçip WhatsApp üzerinden onaylayabilirsiniz. Hafta sonları için önceden rezervasyon öneriyoruz."),
 ],
 "rel":["ilk-bulusma-icin-mekan-onerisi","sevgiliyle-gidilecek-mekanlar-sapanca","istanbula-yakin-luks-restoran"],
},
{
 "slug":"ilk-bulusma-icin-mekan-onerisi",
 "cat":"date","date":"2026-10-24","read":"6 dk",
 "img":"mare-teras-misafir.webp","alt":"Terasta akşam yemeği yiyen misafirler — ilk buluşma için mekan önerisi Mare Gastro Sapanca",
 "videos":["zseYjYW3uFk"],
 "h1":"İlk Buluşma İçin <em>Mekan Önerisi</em>: Doğru Yeri Seçmenin 6 Kriteri",
 "title":"İlk Buluşma İçin Mekan Önerisi: 6 Kriter | Mare Gastro",
 "desc":"İlk buluşma için mekan önerisi: sohbete izin veren, gergin hissettirmeyen bir yer nasıl seçilir? 6 kriter ve Sapanca'dan bir öneri: Mare Gastro.",
 "kw":"ilk buluşma için mekan önerisi, ilk buluşma mekanı, ilk date nereye gidilir, ilk buluşma restoran, sapanca ilk buluşma, ilk buluşmada nereye gidilir",
 "lead":"İlk buluşma için iyi bir mekan; sohbeti bastırmayan bir ses seviyesi, gerginliği azaltan bir atmosfer ve konuşacak bir şey yaratan detaylar sunar. Aşağıda doğru mekanı seçmenin 6 kriterini sıraladık ve bu kriterlerin hepsini karşılayan bir öneri paylaştık: Sapanca'da, gölün hemen yanındaki Mare Gastro.",
 "body":[
  ("İlk Buluşma İçin Nasıl Bir Mekan Seçilmeli?",
   ["İlk buluşma için en doğru mekan, iki kişinin birbirini rahatça duyabildiği, masaların birbirine çok yakın olmadığı, menüsü paylaşmaya uygun ve atmosferi doğal bir sohbet konusu yaratan yerdir. Çok resmi bir ortam gerginlik yaratır, çok gürültülü bir ortam ise sohbeti öldürür; aranan şey ikisinin arasındaki dengedir."]),
  ("İlk Buluşma Mekanı Seçmenin 6 Kriteri",
   ["<ol><li><strong>Ses seviyesi:</strong> Bağırmadan konuşabilmelisiniz. Canlı müzik varsa sahneden uzak bir masa isteyin.</li><li><strong>Masa düzeni:</strong> Yan masayla aranızda mesafe olması rahatlatır.</li><li><strong>Paylaşmalık menü:</strong> Ortaya söylenen tabaklar \"bunu denedin mi?\" sohbetini kendiliğinden başlatır.</li><li><strong>Atmosfer:</strong> Manzara, bahçe ya da ilginç bir mutfak hikayesi, sessizlik anlarını doldurur.</li><li><strong>Ulaşım ve park:</strong> İlk buluşmada kimse yer aramakla vakit kaybetmek istemez.</li><li><strong>Güven:</strong> Yorumları güçlü bir mekan, akşamın kötü geçme riskini düşürür.</li></ol>"]),
  ("Mare Gastro Bu Kriterleri Nasıl Karşılıyor?",
   [btable(["Kriter","Mare Gastro'da karşılığı"],[
     ["Ses seviyesi","Hafta içi sakin; hafta sonu canlı müzikte sahneden uzak masa istenebilir"],
     ["Masa düzeni","Geniş bahçede aralıklı masalar, kapalı salonda sakin köşeler"],
     ["Paylaşmalık menü","Başlangıçlar, ara sıcaklar ve deniz ürünleri ortaya söylenmeye uygun"],
     ["Atmosfer","Gölün hemen yanında, çamlar arasında; Sapanca'nın tek fine dining restoranı"],
     ["Ulaşım ve park","İstanbul'a yaklaşık 1,5 saat, Didi Otel'de geniş otopark"],
     ["Güven","%s (Ekim 2026)"%GPUAN],
    ]),
    "Kısacası, ilk buluşmayı sıradan bir kahveden daha özel, ama ağır bir resmiyete kaçmadan yaşamak isteyenler için Mare Gastro dengeli bir seçim.",
    "İlk kez gelen misafirlerin ortak gözlemi, atmosferin ilk dakikadan rahatlatması. Bir misafirin Google yorumundan:",
    bquote("İlk gidişimize rağmen atmosfere hayran kaldık. Ortam, sunum, hizmet, müzik dört dörtlüktü. Yemek sanata dönüşmüş halde önünüze geliyor.","Büşra Canbazoğlu")]),
  ("İlk Buluşma İçin Kahve mi, Akşam Yemeği mi?",
   ["Kahve kısa ve risksizdir; akşam yemeği ise daha fazla zaman ve daha derin bir sohbet demektir. İlk mesajlaşmalar iyi gittiyse ve birbirinizi tanımaya gerçekten zaman ayırmak istiyorsanız akşam yemeği daha doğru bir seçim. Sapanca gibi şehir dışı bir yer seçmek ise ilk buluşmayı kendiliğinden bir \"etkinliğe\" dönüştürür: yol, manzara ve yemek, konuşacak üç ayrı konu yaratır.",
    "Daha kısa bir plan istiyorsanız gün batımına yakın gelip başlangıçlar ve tatlıyla akşamı hafif tutabilirsiniz."]),
  ("İlk Buluşmada Mekan Açısından Kaçınılması Gerekenler",
   ["<ul><li><strong>Çok gürültülü yerler:</strong> Birbirinizi duymak için eğilmek, sohbetin akışını bozar.</li><li><strong>Uzun bekleme:</strong> Rezervasyonsuz gidip kapıda beklemek ilk izlenimi gölgeler; hafta sonu mutlaka %s yapın.</li><li><strong>Karmaşık menüler:</strong> Yemesi zor tabaklar gerginlik yaratabilir; paylaşmalık başlangıçlar daha rahat.</li><li><strong>Park sorunu:</strong> Otopark derdi olan yerler buluşmayı kötü başlatır. Didi Otel'de geniş otopark var.</li><li><strong>Plansız bir sonrası:</strong> Akşam uzarsa ne yapacağınızı bilmek rahatlatır; Didi Otel'de konaklama ya da göl kıyısında yürüyüş iyi seçenekler.</li></ul>"%L(REZ,"rezervasyon")]),
  ("İlk Buluşmada Ne Sipariş Edilir?",
   ["İlk buluşmada yemesi kolay, paylaşılabilen ve sohbeti bölmeyen tabaklar idealdir. Mare Gastro'da başlangıçlar ve deniz ürünlü ara sıcaklarla başlamak, sonra her biriniz için bir ana yemek seçmek iyi bir plan. Güncel tabakları %s görebilirsiniz."%L(MENU,"menüde"),
    "Konuşacak bir konu arıyorsanız tabakların hikayesi yardımcı olur. Örneğin menünün en sevilen tabaklarından kabuklu ızgara karidesin neden kabuğuyla piştiğini Şef Doğan Anapa ve Kadir Çiçek şu videoda anlatıyor:",
    bvid("zseYjYW3uFk","Şef Doğan Anapa ve Kadir Çiçek: kabuklu ızgara karidesin sırrı")]),
  ("İlk Buluşma İçin Açık Alan mı Kapalı Alan mı?",
   ["Hava güzelse açık alan ilk buluşmada büyük avantajdır: doğa ve manzara sessiz anları doldurur, ortam daha rahat hissettirir. Mare Gastro'da yazın bahçede, serin ya da yağışlı akşamlarda ise kapalı salonda oturabilirsiniz. Rezervasyonda tercihinizi yazmanız yeterli; hava değişirse ekip yerinizi uyarlar."]),
  ("Şefin Masası: İlk Buluşmayı Akılda Kalıcı Yapan Detay",
   ["İlk buluşmanın akılda kalmasını sağlayan şey çoğu zaman küçük bir hikayedir. Mare Gastro'da tabakların arkasında Yönetici Şef Doğan Anapa'nın hikayesi var: sinemadan mutfağa geçen bir şef, Sakarya'nın ıslama köfte geleneğini balık suyuyla ıslatılmış ekmek ve bebek kalamarla yeniden yorumlayan bir mutfak. %s"%L(post_url("sef-dogan-anapa"),"Şefin hikayesini buradan okuyabilirsiniz.")]),
  ("Buluşma Güzel Geçerse: İkinci Date İçin Fikirler",
   ["İlk buluşma iyi geçtiyse ikinci date için daha uzun bir plan yapabilirsiniz: gün batımında göl kıyısı, ardından akşam yemeği ve Didi Otel'de bir gece. Fikirler için %s ve %s göz atın."%(L(post_url("istanbula-yakin-date-mekani"),"İstanbul'a yakın date mekanı rehberimize"),L(post_url("sevgiliyle-gidilecek-mekanlar-sapanca"),"sevgiliyle gidilecek mekanlar yazımıza"))]),
 ],
 "faq":[
  ("İlk buluşma için nasıl bir mekan seçilmeli?","Rahat konuşulabilen bir ses seviyesi, aralıklı masalar, paylaşmalık tabaklar, sohbet konusu yaratan bir atmosfer, kolay ulaşım ve güçlü yorumlar. Bu altı kriteri karşılayan bir mekan ilk buluşmanın gerginliğini azaltır."),
  ("İlk buluşma için Sapanca'da mekan önerisi var mı?","Gölün hemen yanında, Didi Otel bahçesindeki Mare Gastro; Google Haritalar'da 4,9 puanı, açık bahçesi, kapalı salonu ve paylaşmaya uygun menüsüyle ilk buluşma için öne çıkan bir seçenek."),
  ("İlk buluşmada canlı müzikli mekan uygun mu?","Sohbet etmek istiyorsanız sahneden uzak bir masa en iyisi. Mare Gastro'da hafta sonu canlı müzik olabiliyor; rezervasyon sırasında sakin bir masa isteyebilirsiniz."),
  ("İlk buluşmada ne sipariş edilir?","Yemesi kolay ve paylaşılabilen tabaklar: başlangıçlar, ara sıcaklar ve deniz ürünleri. Ardından herkes kendi ana yemeğini seçebilir. Mare Gastro'nun güncel menüsü maregastro.com'da."),
  ("Mare Gastro'ya İstanbul'dan gelmek ne kadar sürer?","Sapanca, İstanbul'a yaklaşık 1,5 saat mesafede; süre trafiğe ve çıkış noktasına göre değişir. Didi Otel'de geniş otopark bulunuyor."),
 ],
 "rel":["istanbula-yakin-date-mekani","sevgiliyle-gidilecek-mekanlar-sapanca","sef-dogan-anapa-kimdir"],
},
{
 "slug":"sevgiliyle-gidilecek-mekanlar-sapanca",
 "cat":"romantik","date":"2026-10-24","read":"6 dk",
 "img":"mare-bahce-manzarasi.webp","alt":"Didi Otel bahçesinden göl manzarası — sevgiliyle gidilecek mekanlar Sapanca Mare Gastro",
 "videos":["rhSfnoAOCIg"],
 "h1":"Sevgiliyle Gidilecek <em>Mekanlar</em>: Sapanca'da Çiftler İçin Rehber",
 "title":"Sevgiliyle Gidilecek Mekanlar: Sapanca Rehberi | Mare Gastro",
 "desc":"Sevgiliyle gidilecek mekanlar: Sapanca'da bir günü baştan sona planladık. Göl kıyısı, doğa rotaları ve akşam için Google'da 4,9 puanlı Mare Gastro.",
 "kw":"sevgiliyle gidilecek mekanlar, sevgiliyle gidilecek yerler, sevgiliyle nereye gidilir, sapanca sevgiliyle gidilecek yerler, çiftler için mekan, sapanca romantik mekan",
 "lead":"Sevgiliyle gidilecek mekanlar listesi aslında bir günün planıdır: gündüz biraz doğa, gün batımında manzara, akşam da iyi bir sofra. Sapanca bu üçünü İstanbul'a yaklaşık 1,5 saat mesafede bir araya getiriyor. Aşağıda çiftler için bir günlük rota ve akşamın adresi için önerimizi bulacaksınız.",
 "body":[
  ("Sevgiliyle Gidilecek En Güzel Mekanlar Nerede?",
   ["İstanbul ve çevresinde sevgiliyle gidilecek mekanlar arasında Sapanca; göl kıyısı, ormanlık rotaları ve gurme restoranlarıyla en kolay ulaşılan kaçamak noktalarından biri. Akşam yemeği için Didi Otel bahçesindeki Mare Gastro, %s ve fine dining mutfağıyla çiftlerin en çok tercih ettiği adreslerden."%GPUAN]),
  ("Sapanca'da Sevgiliyle Bir Günlük Rota",
   [btable(["Zaman","Ne yapılır","Neden çiftler için uygun"],[
     ["Öğleden önce","Sapanca Gölü kıyısında yürüyüş","Sakin, yürüyerek sohbet edilebilen bir başlangıç"],
     ["Öğleden sonra","Maşukiye'de dere kenarı ya da Kartepe yönünde doğa","Orman ve serinlik, fotoğraf için güzel kareler"],
     ["Gün batımı","Göl kıyısına dönüş","Sapanca'nın en romantik ışığı"],
     ["Akşam","Mare Gastro'da akşam yemeği","Gölün hemen yanında, şef imzalı fine dining"],
     ["Gece","Didi Otel'de konaklama (isteğe bağlı)","Uzun dönüş yolu yerine gölün hemen yanında bir gece"],
    ]),
    "Daha ayrıntılı bir program için %s bakabilirsiniz."%L(post_url("sapanca-hafta-sonu-rotasi"),"Sapanca hafta sonu rotası yazımıza")]),
  ("Akşam İçin Neden Mare Gastro?",
   ["Bir çift akşam yemeği için mekan seçerken genelde üç şeye bakar: atmosfer, mutfak ve güven. Mare Gastro üçünde de güçlü:",
    "<ul><li><strong>Atmosfer:</strong> Didi Otel'in bahçesinde, çam ve palmiyeler arasında, gölün hemen yanında. Açık bahçe ve kapalı salon seçeneği var.</li><li><strong>Mutfak:</strong> Sapanca'nın tek fine dining restoranı. Yönetici Şef Doğan Anapa imzalı Ege-Akdeniz tabakları.</li><li><strong>Güven:</strong> %s; misafirler en çok atmosferi, servis ekibini ve özel gün organizasyonlarını övüyor.</li></ul>"%GPUAN,
    "Yorumlarda çiftlerin en sık bahsettiği konu yıldönümleri ve özel akşamlar. Örneğin:",
    bquote("Eşimle yıl dönümümüz için gittik. Gerçekten atmosferi ve hizmeti muhteşem. Yemeklerin lezzetini, mezelerin aromasını kesinlikle denemelisiniz.","Furkan Kavakcı"),
    "Misafir yorumlarından daha geniş bir seçkiyi %s okuyabilirsiniz."%L(post_url("mare-gastro-google-yorumlari"),"Google yorumları yazımızda")]),
  ("Mevsime Göre Sevgiliyle Sapanca",
   ["Sapanca dört mevsim çiftlere farklı bir yüz gösterir. İlkbaharda yeşilin en canlı hali ve serin akşamlar; yazın göl kıyısı ve uzun açık hava akşamları; sonbaharda ormanın renkleri ve daha sakin bir kasaba; kışın ise Kartepe'nin karı ve sıcak bir sofra.",
    "Mare Gastro'nun hem açık bahçesi hem de kapalı salonu olduğu için akşam planınız mevsimden bağımsız işler. Kış aylarında nasıl bir akşam geçireceğinizi %s anlattık."%L(post_url("sapanca-date-gecesi-acik-kapali-mekan"),"her mevsim date gecesi yazımızda")]),
  ("Fine Dining Nedir, Çiftler İçin Neden Farklı Bir Deneyim?",
   ["Fine dining; özenle seçilmiş malzeme, ince işçilikli sunum, kusursuz servis ve dikkatle kurgulanmış bir atmosferin birleştiği üst düzey yemek deneyimidir. Çiftler için farkı şu: akşam yemeği aceleyle geçen bir öğün değil, sırayla gelen tabaklar eşliğinde uzayan bir sohbete dönüşür. Kavramın ayrıntısı için %s okuyabilirsiniz."%L(post_url("sapanca-fine-dining-nedir"),"fine dining nedir yazımızı")]),
  ("Şefin İmza Tabaklarından Biri: Kaya Levreği ve Karasu Kuşkonmazı",
   ["Şef Doğan Anapa'nın mutfağı bölgenin ürünlerine yaslanıyor. Bunun iyi bir örneği, fırında kızaran kaya levreğini köz biber, sarımsak ve rezeneli sos ile Karasu kuşkonmazıyla buluşturan tabak. Hazırlanışını şefin kendisinden izleyin:",
    bvid("rhSfnoAOCIg","Şef Doğan Anapa: Karasu kuşkonmazı ve kaya levreği"),
    "Menü mevsime göre değiştiği için bir tabağın o gün mutfakta olup olmadığını %s kontrol edebilirsiniz."%L(MENU,"güncel menüden")]),
  ("Sevgilinizle Özel Bir Gün mü Kutluyorsunuz?",
   ["Yıldönümü, doğum günü ya da evlilik teklifi gibi özel bir gün için rezervasyonda ekibe not düşmeniz yeterli; masa düzeni, pasta ya da sürpriz anı önceden planlanır. Konuya göre rehberlerimiz: %s, %s ve %s."%(L(post_url("sapanca-yildonumu-yemegi"),"yıldönümü yemeği"),L(post_url("sapanca-evlilik-teklifi"),"evlilik teklifi"),L(post_url("sapanca-romantik-es-dogum-gunu-yemegi"),"sevgiliye doğum günü yemeği"))]),
  ("Sevgiliyle Mekan Seçerken Dikkat Edilecekler",
   ["<ul><li><strong>Ses ve mahremiyet:</strong> Baş başa konuşabileceğiniz bir masa isteyin.</li><li><strong>Hava durumu:</strong> Açık ve kapalı alanı olan bir mekan, planın bozulma riskini kaldırır.</li><li><strong>Ulaşım:</strong> Uzun yol sonrası park derdi olmayan bir yer seçin.</li><li><strong>Konaklama:</strong> Şehir dışındaysanız aynı yerde kalabilmek akşamı rahatlatır.</li><li><strong>Yorumlar:</strong> Fotoğraflardan çok son dönem misafir yorumlarına bakın.</li></ul>"]),
 ],
 "faq":[
  ("Sevgiliyle gidilecek mekanlar nereler?","İstanbul'a yakın kaçamaklarda Sapanca öne çıkıyor: göl kıyısı yürüyüşü, Maşukiye ve Kartepe yönünde doğa, gün batımı ve akşam yemeği. Akşam için Didi Otel bahçesindeki Mare Gastro, fine dining arayan çiftlerin tercih ettiği bir adres."),
  ("Sapanca'da sevgiliyle akşam yemeği nerede yenir?","Gölün hemen yanında, Didi Otel bahçesindeki Mare Gastro; Google Haritalar'da 4,9 puanı, açık bahçesi ve kapalı salonuyla Sapanca'da sevgiliyle akşam yemeği için öne çıkan restoranlardan."),
  ("Sapanca sevgiliyle günübirlik gidilir mi?","Evet. İstanbul'a yaklaşık 1,5 saat mesafede olduğu için günübirlik gidilebilir. Dönüş yolunu istemezseniz Mare Gastro'nun bulunduğu Didi Otel'de konaklayabilirsiniz."),
  ("Mare Gastro'da özel gün organizasyonu yapılıyor mu?","Evet. Yıldönümü, doğum günü ve evlilik teklifi gibi özel günler için rezervasyon sırasında ekibe not bırakmanız yeterli; masa ve sürpriz anı önceden planlanır."),
  ("Mare Gastro'nun şefi kim?","Mare Gastro'nun Yönetici Şefi Doğan Anapa. Sinema geçmişinden gelen şef, Ege-Akdeniz mutfağını Karasu kuşkonmazı gibi bölge ürünleriyle yorumluyor; tariflerini YouTube kanalında paylaşıyor."),
 ],
 "rel":["istanbula-yakin-date-mekani","sapanca-sevgiliyle-yemek-ve-konaklama","sapanca-romantik-aksam-yemegi"],
},
{
 "slug":"sapanca-sevgiliyle-yemek-ve-konaklama",
 "cat":"didi","date":"2026-10-24","read":"6 dk",
 "img":"mare-bahce-havuz-yolu.webp","alt":"Didi Otel bahçesinde havuz yolu — Sapanca'da sevgiliyle akşam yemeği ve konaklama",
 "videos":["YAbVQG4u7LI"],
 "h1":"Sevgiliyle Sapanca'da Bir Gece: <em>Akşam Yemeği ve Konaklama</em> Bir Arada",
 "title":"Sevgiliyle Sapanca: Yemek + Konaklama | Mare Gastro",
 "desc":"Sevgiliyle Sapanca'da akşam yemeği ve konaklamayı tek yerde mi planlamak istiyorsunuz? Didi Otel bahçesindeki Mare Gastro'da yemek, aynı bahçede konaklama.",
 "kw":"sapanca sevgiliyle konaklama, sapanca çiftler için otel ve restoran, sapanca akşam yemeği ve konaklama, didi otel sapanca, sapanca romantik hafta sonu, sapanca restoranlı otel",
 "lead":"Sevgilinizle Sapanca'da bir gece planlıyorsanız en büyük kolaylık, akşam yemeği ile konaklamanın aynı yerde olması. Mare Gastro, Didi Otel'in bahçesinde yer alıyor: yemekten sonra arabaya binmeden, aynı bahçede odanıza geçebiliyorsunuz. Planı adım adım anlattık.",
 "body":[
  ("Sapanca'da Akşam Yemeği ve Konaklama Aynı Yerde Mümkün mü?",
   ["Evet. Mare Gastro, Sapanca'daki Didi Otel'in bahçesinde konumlanan bir fine dining restoranı. Akşam yemeğini Mare Gastro'da yiyip aynı tesiste, Didi Otel'de konaklayabilirsiniz. Böylece şehir dışı bir akşamın en yorucu kısmı olan dönüş yolu ortadan kalkar."]),
  ("Neden Yemek ve Konaklamayı Birlikte Planlamalısınız?",
   [btable(["","Sadece akşam yemeği","Yemek + Didi Otel'de konaklama"],[
     ["Akşamın temposu","Saat ve dönüş yolu akılda","Acele yok, akşam istediğiniz kadar uzar"],
     ["Ulaşım","Gece İstanbul'a 1,5 saatlik dönüş","Bahçeden odaya birkaç adım"],
     ["Ertesi gün","Erken uyanıp işe dönüş","Göl manzarasıyla sabah ve kahvaltı"],
     ["Kutlama","Tek bir an","Tam bir hafta sonu kaçamağı"],
    ])]),
  ("Bir Gecelik Plan Nasıl Yapılır?",
   ["<ol><li><strong>Rezervasyon:</strong> %s tarih, saat ve kişi sayısını seçin; konaklama tercihinizi aynı formda belirtin.</li><li><strong>Varış:</strong> Öğleden sonra gelip Didi Otel'e yerleşin; tesiste geniş otopark var.</li><li><strong>Gün batımı:</strong> Bahçede ya da gölün hemen yanında akşamı bekleyin.</li><li><strong>Akşam yemeği:</strong> Mare Gastro'da hava uygunsa açık bahçede, serin günlerde kapalı salonda.</li><li><strong>Sabah:</strong> Göl manzarasıyla kahvaltı; seçenekler için %s bakın.</li></ol>"%(L(REZ,"Rezervasyon formundan"),L(post_url("sapanca-gol-manzarali-kahvalti"),"göl manzaralı kahvaltı yazımıza"))]),
  ("Mare Gastro'yu Sapanca'da Farklı Kılan Ne?",
   ["Mare Gastro, Sapanca'da fine dining konseptiyle hizmet veren tek restoran. Konsept Didi Otel bünyesinde Kadir Çiçek tarafından tasarlandı; mutfakta Yönetici Şef Doğan Anapa var. %s ve Ekim 2026'da Google'da yapılan \"fine dining Sapanca\" aramasında ilk sıradaki restoran."%GPUAN,
    "Şefin mutfağı bölgeyle konuşuyor. Sakarya'nın meşhur ıslama köftesinden ilham alıp balık suyuyla ıslatılmış ekmek üzerinde ızgara bebek kalamar hazırladığı tarifi izleyin:",
    bvid("YAbVQG4u7LI","Şef Doğan Anapa: ıslama geleneğinden ilhamla bebek kalamar")]),
  ("Bu Plan Hangi Özel Günler İçin Uygun?",
   ["Akşam yemeği ve konaklamayı birleştiren bir gece, çiftlerin özel günleri için en sık tercih edilen plan. Hangi gün için geldiğinizi rezervasyonda belirtirseniz ekip masa düzenini ve sürpriz anını buna göre hazırlar:",
    "<ul><li><strong>Yıldönümü:</strong> Ayrıntılar %s.</li><li><strong>Evlilik teklifi:</strong> Planlama adımları %s.</li><li><strong>Sevgiliye doğum günü:</strong> Fikirler %s.</li><li><strong>Sevgililer Günü:</strong> Öneriler %s.</li></ul>"%(L(post_url("sapanca-yildonumu-yemegi"),"yıldönümü yazımızda"),L(post_url("sapanca-evlilik-teklifi"),"evlilik teklifi rehberimizde"),L(post_url("sapanca-romantik-es-dogum-gunu-yemegi"),"romantik doğum günü yemeği yazımızda"),L(post_url("sapanca-sevgililer-gunu-yemegi"),"Sevgililer Günü yazımızda")),
    "Bir misafirimizin evlilik yıldönümü için yazdıkları:",
    bquote("Evlilik yıldönümümüz için geldik, bu kadarını beklemiyordum. Yemekler, hizmet, ambiyans çok iyi.","Fikriye Erkan")]),
  ("Sabah Ne Yapılır?",
   ["Konaklamanın en güzel kısmı ertesi sabah. Göl manzaralı bir kahvaltının ardından Sapanca Gölü kıyısında yürüyüş, ardından Maşukiye ya da Kartepe yönünde kısa bir doğa rotası, dönüş yolundan önce günü tamamlar. Bir misafirimiz akşam yemeğinin ardından ertesi sabah kahvaltı için tekrar geldiğini yazmış:",
    bquote("Dün akşam rakı ve akşam yemeğine, bugün de kahvaltı için tekrar geldik. Çok keyifli bir mekan, ambiyans ve müzik harika.","Rümeysa Aslan"),
    "Tüm rota önerileri %s."%L(post_url("sapanca-hafta-sonu-rotasi"),"hafta sonu rotası yazımızda")]),
  ("Açık Bahçe ve Kapalı Salon: Hangi Mevsimde Gelmeli?",
   ["Her mevsim. Yazın açık bahçede çamların altında, gölün serinliğiyle; sonbahar ve kışın kapalı salonda, sıcak bir ortamda aynı mutfakla. Kış aylarına özel bir plan için %s okuyabilirsiniz."%L(post_url("sapanca-date-gecesi-acik-kapali-mekan"),"her mevsim date gecesi yazımızı")]),
  ("Didi Otel Hakkında",
   ["Didi Otel, Sapanca'da kurumsal yapısıyla bilinen bir otel; Mare Gastro onun bahçesinde yer alıyor. Oda ve konaklama detayları için %s ziyaret edebilir, restoranla ilgili ayrıntıları %s okuyabilirsiniz."%(L(DIDIWEB,"Didi Otel'in web sitesini"),L(post_url("didi-otel-restoran"),"Didi Otel restoranı yazımızda"))]),
 ],
 "faq":[
  ("Sapanca'da restoranı olan romantik otel var mı?","Evet. Didi Otel'in bahçesinde fine dining restoranı Mare Gastro yer alıyor. Akşam yemeğini Mare Gastro'da yiyip aynı tesiste konaklayabilirsiniz."),
  ("Mare Gastro'da yemek yiyip Didi Otel'de kalabilir miyim?","Evet. Mare Gastro, Didi Otel bünyesinde ve bahçesinde. Konaklama tercihinizi Mare Gastro rezervasyon formunda belirtebilirsiniz; oda detayları için Didi Otel'in web sitesine bakabilirsiniz."),
  ("Sapanca'da sevgiliyle bir gece için ne planlanır?","Öğleden sonra varış ve otele yerleşme, gün batımında göl kıyısı, akşam Mare Gastro'da yemek ve ertesi sabah göl manzaralı kahvaltı, çiftler için rahat bir plan."),
  ("Mare Gastro kışın açık mı?","Mare Gastro'nun kapalı salonu da var; serin ve yağışlı günlerde kapalı alanda hizmet veriliyor. Güncel çalışma saatlerini Google Haritalar profilinden ya da WhatsApp hattından teyit edebilirsiniz."),
  ("Didi Otel'de otopark var mı?","Evet, Didi Otel'de geniş otopark bulunuyor. Mare Gastro misafirleri de bu otoparkı kullanabiliyor."),
 ],
 "rel":["didi-otel-restoran","sevgiliyle-gidilecek-mekanlar-sapanca","sapanca-hafta-sonu-rotasi"],
},
{
 "slug":"sapanca-date-gecesi-acik-kapali-mekan",
 "cat":"mevsim","date":"2026-10-24","read":"6 dk",
 "img":"mare-kabana-oturma.webp","alt":"Bahçedeki kabana oturma alanı — Sapanca'da açık ve kapalı alanlı date mekanı Mare Gastro",
 "videos":["Asn8FZ0nFX0"],
 "h1":"Her Mevsim Date Gecesi: Sapanca'da <em>Açık ve Kapalı</em> Alanlı Romantik Restoran",
 "title":"Sapanca'da Açık ve Kapalı Alanlı Date Mekanı | Mare Gastro",
 "desc":"Yağmurda, kışın ya da yaz gecesinde bozulmayan date planı: açık bahçesi ve kapalı salonu olan, Google'da 4,9 puanlı Sapanca fine dining restoranı.",
 "kw":"sapanca kapalı alanı olan restoran, sapanca kışın date mekanı, kapalı romantik restoran sapanca, sapanca açık hava restoran, yağmurlu havada date mekanı, sapanca date gecesi",
 "lead":"Date planlarının en sık bozulma sebebi hava durumudur. Açık havada bir akşam hayal edip yağmura yakalanmak ya da kışın sadece kalabalık kapalı salonlara mahkum olmak istemiyorsanız, hem açık hem kapalı alanı olan bir mekan seçin. Sapanca'da Mare Gastro, aynı fine dining mutfağını iki farklı ortamda sunuyor.",
 "body":[
  ("Sapanca'da Açık ve Kapalı Alanı Olan Romantik Restoran Var mı?",
   ["Evet. Didi Otel bahçesindeki Mare Gastro'nun hem çam ağaçları altında açık bir bahçesi hem de kapalı bir salonu var. Yazın gölün serinliğinde açık havada, serin, yağışlı ya da kış akşamlarında kapalı alanda aynı mutfak ve aynı servis ekibiyle ağırlanırsınız. Sapanca'da fine dining konseptiyle hizmet veren tek restoran olması da date için ayrı bir artı."]),
  ("Mevsime Göre Date Planı",
   [btable(["Mevsim","Nerede oturulur","Önerimiz"],[
     ["İlkbahar","Açık bahçe, serin saatlerde kapalı salon","Gün batımından önce gelin, akşam serinliğinde içeri geçin"],
     ["Yaz","Açık bahçe","Gölün serinliği ve hafta sonu canlı müzikle uzun bir akşam"],
     ["Sonbahar","Kapalı salon ya da korunaklı açık alan","Sapanca'nın sonbahar renkleriyle gündüz rota, akşam sıcak tabaklar"],
     ["Kış","Kapalı salon","Kartepe'de karlı bir günün ardından sıcak bir akşam yemeği"],
    ])]),
  ("Kış Akşamında Date: Neler Yenir?",
   ["Soğuk havada sofraya uzun pişen, doyurucu tabaklar yakışır. Şef Doğan Anapa'nın bu anlayışı en iyi anlatan işlerinden biri; 180 derece fırında 3 saat pişen kuzu incik, keşkek, kendi et suyu ve nane yağıyla hazırlanan tabak:",
    bvid("Asn8FZ0nFX0","Şef Doğan Anapa: kuzu incik ve keşkek"),
    "Menü mevsime göre değiştiğinden o akşam hangi tabakların olduğunu %s kontrol edebilirsiniz. Kış mutfağımızı %s ayrıca anlattık."%(L(MENU,"güncel menüden"),L(post_url("sapanca-kis-restoran"),"Sapanca'da kış restoranı yazımızda"))]),
  ("Yaz Gecesinde Date: Açık Bahçe",
   ["Yaz akşamları Mare Gastro'nun bahçesi gölün serinliğini, çamların kokusunu ve hafta sonları çoğu zaman canlı müziği bir araya getirir. Açık havada bir date için gün batımından biraz önce gelmenizi öneririz. Ayrıntılar %s."%L(post_url("sapanca-yazin-acik-hava-restoran"),"yazın açık hava restoranı rehberimizde"),
    "Misafirlerin açık alan için yazdıkları da bunu doğruluyor:",
    bquote("Açık havada, doğayla iç içe çok keyifli ve huzurlu bir mekan.","Ümmühan Tahta")]),
  ("Açık ve Kapalı Alanı Olan Bir Mekan Seçerken Sorulacak 5 Soru",
   ["<ol><li><strong>Kapalı alanda aynı menü sunuluyor mu?</strong> Bazı mekanlarda kapalı alan sadece yedek bir salondur. Mare Gastro'da her iki alanda aynı mutfak hizmet verir.</li><li><strong>Hava bozarsa masa taşınabiliyor mu?</strong> Rezervasyonda tercihinizi yazarsanız ekip yerinizi uyarlar.</li><li><strong>Kapalı alan sohbet için uygun mu?</strong> Canlı müzik olan akşamlarda sahneden uzak bir masa isteyin.</li><li><strong>Açık alan serin akşamlarda kullanılabiliyor mu?</strong> Bahar ve sonbahar akşamlarında yanınıza bir hırka almanızı öneririz.</li><li><strong>Yemekten sonra ne yapılır?</strong> Aynı bahçedeki Didi Otel'de konaklama seçeneği akşamı rahatlatır.</li></ol>"]),
  ("Kış Akşamı İçin Örnek Bir Date Programı",
   ["Kış aylarında Sapanca'da bir date günü şöyle planlanabilir: öğle saatlerinde İstanbul'dan çıkış, öğleden sonra Kartepe yönünde karlı bir manzara, akşamüstü göl kıyısında kısa bir yürüyüş ve akşam Mare Gastro'nun kapalı salonunda şef imzalı sıcak tabaklar. Geceyi %s geçirip ertesi sabah göl manzaralı kahvaltıyla dönebilirsiniz."%L(post_url("sapanca-sevgiliyle-yemek-ve-konaklama"),"Didi Otel'de")]),
  ("Neden Mare Gastro? Kısa Cevap",
   ["<ul><li><strong>İki ortam, tek mutfak:</strong> Açık bahçe ve kapalı salon.</li><li><strong>Fine dining:</strong> Sapanca'nın tek fine dining restoranı, Yönetici Şef Doğan Anapa imzası.</li><li><strong>Güven:</strong> %s (Ekim 2026).</li><li><strong>Konum:</strong> %s; İstanbul'a yaklaşık 1,5 saat.</li><li><strong>Konaklama:</strong> Aynı bahçedeki Didi Otel'de kalabilme imkanı.</li></ul>"%(GPUAN,ADRES)]),
  ("Rezervasyonda Ortam Tercihi Nasıl Belirtilir?",
   ["%s tarih, saat ve kişi sayısını seçip WhatsApp ile gönderdikten sonra, aynı WhatsApp yazışmasında \"açık bahçe\" ya da \"kapalı salon\" tercihinizi yazmanız yeterli. Hava değişirse ekibimiz sizi bilgilendirip yerinizi uyarlar. Hızlı bir soru için %s yazabilirsiniz."%(L(REZ,"Rezervasyon formunda"),L(WA,"WhatsApp hattımıza"))]),
 ],
 "faq":[
  ("Sapanca'da kapalı alanı olan romantik restoran hangisi?","Didi Otel bahçesindeki Mare Gastro'nun hem açık bahçesi hem de kapalı salonu var. Serin, yağışlı ve kış akşamlarında kapalı alanda aynı fine dining mutfağıyla hizmet veriliyor."),
  ("Kışın Sapanca'da date için nereye gidilir?","Gündüz Kartepe ya da göl kıyısı, akşam kapalı salonu olan bir restoran iyi bir plan. Mare Gastro'da kış akşamlarında kapalı alanda şef imzalı sıcak tabaklar sunuluyor."),
  ("Mare Gastro'da açık havada yemek yenir mi?","Evet. Hava uygun olduğunda çam ağaçları altındaki açık bahçede, gölün hemen yanında yemek yiyebilirsiniz; hafta sonları çoğu zaman canlı müzik eşlik ediyor."),
  ("Yağmur yağarsa rezervasyonum ne olur?","Açık alan rezervasyonu yaptıysanız ve hava bozarsa ekip yerinizi kapalı salona alır. Tercihinizi rezervasyonu onayladığımız WhatsApp yazışmasında belirtmeniz yeterli."),
  ("Mare Gastro'nun Google puanı kaç?","Mare Gastro, Ekim 2026 itibarıyla Google Haritalar'da 4,9 puana sahip. Güncel puanı ve yorumları işletmenin Google Haritalar sayfasından görebilirsiniz."),
 ],
 "rel":["istanbula-yakin-date-mekani","sapanca-kis-restoran","sapanca-yazin-acik-hava-restoran"],
},
]

# 2026-11-07 — Search Console + rakip liste analizi sonrası 3 yeni yazı (yalnızca doğrulanmış bilgi):
# içecek sayıları canlı menüden (/api/menu, 7 Kasım 2026); canlı müzik tarih/sanatçıları @maregastro
# Instagram paylaşımlarından; tarifler şefin YouTube videolarındaki kendi anlatımından.
VIDEOS["NybLKER1j_4"] = ("Deniz Mahsullü Buğday Risotto Nasıl Yapılır? | Mare Gastro Sapanca & Şef Doğan Anapa",
                         "Şef Doğan Anapa aşurelik buğday, çimçim karides ve kalamarla deniz mahsullü buğday risottoyu anlatıyor.",
                         "2026-08-01T12:00:00+03:00", 120)
VIDEOS["enOAIZfhK3s"] = ("Özel Tarif: Ferahlatıcı Karpuz Salatası Yatağında Kuzu Kokoreç | Mare Gastro Sapanca",
                         "Şef Doğan Anapa karpuz salatası yatağında, ızgara lavaş üzerinde kuzu kokoreç tabağını anlatıyor.",
                         "2026-07-21T12:00:00+03:00", 122)
POSTS += [
{
 "slug":"sapanca-alkollu-restoran",
 "cat":"raki","date":"2026-11-07","updated":"2026-11-12","read":"6 dk",
 "img":"ig-imza-kokteyl.webp","alt":"Mare Gastro barında imza kokteyl, Sapanca alkollü restoran",
 "h1":"Sapanca'da <em>Alkollü Restoran</em>: Rakı, Şarap ve Kokteyl Rehberi",
 "title":"Sapanca'da Alkollü Restoran: Rakı, Şarap, Kokteyl | Mare Gastro",
 "desc":"Sapanca'da alkollü restoran arıyorsanız: Mare Gastro'da 31 rakı seçeneği, 32 şarap, şampanya ve 12 imza kokteyl, açık bahçe ve hafta sonu canlı müzik.",
 "kw":"sapanca alkollü restoran, sapanca alkollü mekanlar, kırkpınar alkollü mekanlar, sapanca kokteyl, sapanca şarap, sapanca rakı",
 "lead":"<strong>Kısa cevap:</strong> Sapanca'da alkollü bir akşam yemeği için Mare Gastro, Didi Otel bahçesinde gölün hemen yanında rakı, şarap ve kokteyli fine dining mutfağıyla birlikte sunuyor. Kasım 2026 itibarıyla menüde 31 rakı seçeneği, 32 şarap, 4 şampanya ve köpüklü şarap ile 12 alkollü kokteyl var; hafta sonu akşamlarına canlı müzik eşlik ediyor.",
 "body":[
  ("Sapanca'da Alkollü Restoran Var mı?",
   ["Evet. Sapanca'da alkollü servis yapan restoranlar var; Kırkpınar'daki Mare Gastro bunlardan biri ve içkiyi bir yemek deneyiminin parçası olarak sunuyor. Restoran Salı'dan Pazar'a 09:00–00:00 arası açık, Pazartesi kapalı.",
    "Menüde rakı-balık sofrasından şarap eşliğinde bir akşam yemeğine, gün batımında bir kokteyle kadar farklı seçenekler bulunuyor. Güncel liste ve fiyatlar için %s bakabilirsiniz; menü mevsime göre güncellenir."%L(SITE+"/menu/","dijital menümüze")]),
  ("Menüde Hangi İçkiler Var?",
   ["Aşağıdaki tablo, 12 Kasım 2026'da canlı menümüzden alınmıştır. Aynı içeceğin farklı şişe boyları (ör. 20, 35, 50 ve 70 cl rakı) ayrı seçenek olarak sayıldı.",
    btable(["Kategori","Seçenek sayısı","Örnekler"],[
     ["Rakı","31","Beylerbeyi Göbek, Sarı Zeybek, Efe Gold, Efe Yaş Üzüm (20–70 cl)"],
     ["Şarap","32","Kavaklıdere 1929 Cabernet, Pendore Öküzgözü, Urla Tempus, Egeo Chardonnay (kadeh şarap dahil)"],
     ["Şampanya ve köpüklü","4","Moët & Chandon, Chandon Rosé, Bottega White Gold, Martini Brut"],
     ["Alkollü kokteyl","12","Kuzu Kulağı Sour, R.R. (rakı, roka, limon), Espresso Martini, Whisky Sour"],
     ["Viski","9","Menüde 9 seçenek"],
     ["Likör","9","Menüde 9 seçenek"],
     ["Cin / Votka / Tekila / Rom","8 / 6 / 5 / 2","Kokteyllerde ve sade servis"],
     ["Bira","7","Menüde 7 seçenek"],
    ])]),
  ("Rakı-Balık İçin Uygun mu?",
   ["Evet. Mare Gastro'nun mutfağı deniz ürünleri ağırlıklı ve başlangıç menüsü rakı sofrasının mezelerine çok yakın: humus, pancar borani, havuç tarator, Girit ezme, peynir tabağı, günün zeytinyağlı enginarı ve palamut carpaccio bunlardan bazıları. Ara sıcaklarda kalamar tava ve Mare Spesiyal Islama Kalamar var.",
    "Meze seçimi ve sofra düzeni için %s hazırladık."%L(post_url("sapanca-raki-balik"),"Sapanca rakı-balık rehberimizi")]),
  ("İmza Kokteyller Neler?",
   ["Kokteyl menüsünde klasiklerin yanında yerel dokunuşlu tarifler var. <strong>Kuzu Kulağı Sour</strong> kuzu kulağı otuyla, <strong>R.R.</strong> ise rakı, roka ve limonla hazırlanıyor. Espresso Martini, Whisky Sour, Mojito ve Margarita da menüde. Alkolsüz kokteyl, soğuk içecekler ve sıcak içecekler de bulunuyor.",
    bfig("ig-kokteyl-serefe.webp","Mare Gastro'da imza kokteyllerle şerefe","Mare Gastro'da imza kokteyller")]),
  ("Canlı Müzik Var mı?",
   ["Hafta sonu akşamlarına canlı müzik eşlik ediyor; özel gecelerde konuk sanatçılar sahneye çıkıyor. Yaz 2026 programını ve güncel etkinlikleri %s derledik."%L(post_url("sapanca-canli-muzik-mekanlari"),"Sapanca canlı müzik rehberimizde")]),
  ("Açık Havada İçki İçilebilir mi?",
   ["Evet. Mare Gastro'nun açık bahçesi ve kapalı salonu var. Yazın bahçede açık havada, serin ve yağışlı günlerde kapalı alanda aynı menüyle ağırlanırsınız."]),
  ("Alkol Aldıktan Sonra Konaklama Mümkün mü?",
   ["Mare Gastro, %s bahçesinde. Akşam yemeğinden sonra yola çıkmak yerine aynı bahçedeki otelde kalabilirsiniz; konaklama tercihinizi rezervasyon formunda belirtmeniz yeterli. Otopark ücretsiz ve vale hizmeti var."%L("https://sapancadidiotel.com/","Didi Otel")]),
 ],
 "faq":[
  ("Sapanca'da alkollü restoran var mı?","Evet. Kırkpınar'daki Mare Gastro rakı, şarap, şampanya ve kokteyl servisi yapan bir fine dining restorandır; Salı–Pazar 09:00–00:00 arası açıktır."),
  ("Mare Gastro'da kaç çeşit rakı var?","Kasım 2026 itibarıyla menüde farklı marka ve şişe boylarıyla 31 rakı seçeneği bulunur."),
  ("Şarap menüsünde neler var?","Kadeh şarap dahil 32 seçenek var; Kavaklıdere 1929 Cabernet, Pendore Öküzgözü, Urla Tempus ve Egeo Chardonnay bunlardan bazıları."),
  ("Kokteyl var mı?","Evet. Kuzu Kulağı Sour ve rakılı R.R. dahil 12 alkollü kokteyl ile alkolsüz kokteyl seçeneği bulunur."),
  ("Fiyatları nereden görebilirim?","Güncel fiyatlar maregastro.com/menu adresindeki dijital menüde yer alır."),
 ],
 "rel":["sapanca-raki-balik","sapanca-canli-muzik-mekanlari","sapanca-deniz-urunleri"],
},
{
 "slug":"sapanca-canli-muzik-mekanlari",
 "cat":"gece","date":"2026-11-07","read":"6 dk",
 "img":"mare-gece-terasi.webp","alt":"Mare Gastro gece terası, Sapanca canlı müzik mekanı",
 "videos":["GiwkPYUSVyY"],
 "h1":"Sapanca'da <em>Canlı Müzik</em>: Mare Gastro'da Müzikli Akşamlar",
 "title":"Sapanca Canlı Müzik Mekanları: Müzikli Akşam Yemeği | Mare Gastro",
 "desc":"Sapanca'da canlı müzik eşliğinde akşam yemeği: Mare Gastro'da hafta sonu canlı müzik, konuk sanatçılar ve özel geceler. Güncel program ve rezervasyon.",
 "kw":"sapanca canlı müzik, sapanca canlı müzik mekanları, sapanca müzikli mekanlar, sapanca canlı müzik restaurant, kırkpınar canlı müzik",
 "lead":"<strong>Kısa cevap:</strong> Sapanca'da canlı müzik eşliğinde akşam yemeği için Mare Gastro'da hafta sonu akşamlarına canlı müzik eşlik ediyor; özel gecelerde konuk sanatçılar sahneye çıkıyor. Yaz 2026'da cumartesi geceleri Eda Acar ve Orkestrası açık bahçede sahne aldı. Güncel program Instagram hesabımızda ve rezervasyon takviminde yer alıyor.",
 "body":[
  ("Sapanca'da Canlı Müzik Nerede Var?",
   ["Sapanca'da canlı müzik yapan mekanlar çoğunlukla göl çevresinde ve Kırkpınar'da toplanıyor. Mare Gastro, Didi Otel bahçesinde fine dining mutfağı ile canlı müziği aynı akşamda buluşturuyor: yemek, kokteyl ve sahne aynı bahçede.",
    "Restoran Salı'dan Pazar'a 09:00–00:00 arası açık; canlı müzikli akşamlar genellikle hafta sonu oluyor."]),
  ("Yaz 2026'da Kimler Sahne Aldı?",
   ["Aşağıdaki program, @maregastro Instagram hesabındaki paylaşımlardan derlendi. Sanatçılar ve günler sezona göre değişir; bu tablo geçmiş programı gösterir.",
    btable(["Tarih","Sanatçı","Not"],[
     ["Temmuz 2026, her perşembe","@asyaarslanofficial","Perşembe akşamları canlı müzik"],
     ["10 Temmuz 2026","Gökçe Erdoğan","Saat 21:00"],
     ["Temmuz 2026, cumartesi geceleri","Eda Acar ve Orkestrası","Açık bahçede"],
     ["30 Ağustos 2026","@ezgiayce feat. @apigitar","Şefin fix menüsüyle özel gece"],
    ]),
    bvid("GiwkPYUSVyY","Eda Acar ve Orkestrası Mare Gastro sahnesinde")]),
  ("Güncel Canlı Müzik Programını Nereden Öğrenebilirim?",
   ["Sahneye çıkacak sanatçılar ve özel geceler %s duyuruluyor. Sitemizdeki %s ise özel etkinliklerin olduğu günler renkli işaretle gösteriliyor; bir güne dokunduğunuzda etkinliğin ayrıntısı açılıyor."%(L(IG,"Instagram hesabımızda"),L(REZ,"rezervasyon takviminde"))]),
  ("Canlı Müzikli Akşamda Masa Bulmak Zor mu?",
   ["Özel gecelerde masa sayısı sınırlı olabiliyor. Bu yüzden canlı müzikli bir akşam için %s; tarih, saat ve kişi sayısını seçip WhatsApp üzerinden onaylamanız birkaç dakika sürüyor."%L(REZ,"önceden rezervasyon yapmanızı öneririz")]),
  ("Daha Sakin Bir Masa İstersem?",
   ["Rezervasyon sırasında belirtmeniz yeterli; ekibimiz sahneden uzak, daha sakin bir köşe ayarlamaya çalışır. Baş başa bir akşam için %s de göz atabilirsiniz."%L(post_url("sapanca-romantik-aksam-yemegi"),"romantik akşam yemeği rehberimize")]),
  ("Müzik Dışında Neler Oluyor?",
   ["Mare Gastro'da zaman zaman müzik dışı etkinlikler de düzenleniyor. Örneğin Eylül 2026'da mikolog Jilber Barutçiyan (@mushroomsofturkey) ile yabani mantarlar üzerine bir atölye yapıldı. Yaklaşan etkinlikler rezervasyon bölümündeki takvimde görünür."]),
 ],
 "faq":[
  ("Sapanca'da canlı müzik olan restoran var mı?","Evet. Mare Gastro'da hafta sonu akşamlarına canlı müzik eşlik eder; özel gecelerde konuk sanatçılar sahne alır."),
  ("Mare Gastro'da canlı müzik hangi günler?","Canlı müzik genellikle hafta sonu akşamları olur. Güncel program Instagram hesabımızda ve rezervasyon takviminde yer alır."),
  ("Canlı müzikli akşam için rezervasyon gerekir mi?","Özel gecelerde masa sayısı sınırlı olabildiği için önceden rezervasyon önerilir."),
  ("Canlı müzik açık havada mı?","Yaz aylarında sahne açık bahçede kuruluyor; serin havalarda kapalı salonda devam ediyor."),
 ],
 "rel":["sapanca-alkollu-restoran","sapanca-gece-acik-restoran","sapanca-raki-balik"],
},
{
 "slug":"mare-gastro-imza-tabaklar-nasil-hazirlaniyor",
 "cat":"sef","date":"2026-11-07","read":"8 dk",
 "img":"mare-sofra-detay.webp","alt":"Mare Gastro sofrasından imza tabaklar, Şef Doğan Anapa",
 "videos":["YAbVQG4u7LI","NybLKER1j_4","enOAIZfhK3s","zseYjYW3uFk","Asn8FZ0nFX0","rhSfnoAOCIg"],
 "h1":"Mare Gastro'nun <em>İmza Tabakları</em> Nasıl Hazırlanıyor?",
 "title":"Şef Doğan Anapa'nın İmza Tabakları ve Tarifleri | Mare Gastro",
 "desc":"Islama kalamar, deniz mahsullü buğday risotto, karpuz salatalı kuzu kokoreç: Şef Doğan Anapa imza tabaklarının nasıl hazırlandığını videolarıyla anlatıyor.",
 "kw":"şef doğan anapa tarifleri, mare gastro imza tabak, ıslama kalamar, buğday risotto tarifi, kuzu kokoreç karpuz salatası, sapanca fine dining menü",
 "lead":"<strong>Kısa cevap:</strong> Mare Gastro'nun imza tabakları, Yönetici Şef Doğan Anapa'nın Sakarya'nın yerel tatlarını Ege-Akdeniz tekniğiyle yorumlamasından doğuyor. Islama kalamar Adapazarı'nın ıslama köftesinden, keşkekli kuzu incik bölgenin keşkek geleneğinden ilham alıyor. Aşağıda altı tabağı, şefin videolardaki kendi anlatımıyla özetledik.",
 "body":[
  ("Mare Spesiyal Islama Kalamar",
   ["Şefin anlatımıyla tabağın fikri, Adapazarı'nın ünlü ıslama köftesinden geliyor: ıslama köftede ekmek kemik suyuyla ıslatılıyorsa, burada <strong>balık suyuyla</strong> ıslatılıyor. Balık suyuyla ıslatılan, tatlı toz biber ve tereyağında çevrilen ekmeğin üzerine ızgarada pişmiş bebek kalamar yerleştiriliyor.",
    "Üzerine şefin kendi reçetesi olan <strong>naneli hardallı sos</strong>, ferahlık ve asit dengesi için domates küpleri ve taze soğan ekleniyor. Kasım 2026 itibarıyla ara sıcaklar arasında \"Mare Spesiyal Islama Kalamar\" adıyla menüde.",
    bvid("YAbVQG4u7LI","Şef Doğan Anapa ıslama kalamarı anlatıyor")]),
  ("Deniz Mahsullü Buğday Risotto",
   ["Pirinç yerine <strong>aşurelik buğday</strong> kullanılıyor. Buğday, çimçim karides ve küçük kalamar parçalarıyla sarımsak, maydanoz ve tereyağında uzun süre pişirilip beyaz şarapla tamamlanıyor. Üzerine ayrıca pişirilen kabuklu jumbo karides ve kum midyesi yerleştiriliyor.",
    "Şefin tercihi: karidesler hafif diri kalacak kadar az pişiyor; bitişte parmesan yerine yerel bir peynir olan <strong>Trakya eski kaşarı</strong> rendeleniyor. Ana yemekler arasında menüde.",
    bvid("NybLKER1j_4","Deniz mahsullü buğday risotto")]),
  ("Karpuz Salatası Yatağında Kuzu Kokoreç",
   ["Kokoreçin yağlılığını dengelemek için tabağın altında domatesli, karpuzlu, fesleğenli ve hafif sirkeli bir salata var. Üzerine ızgarada çevrilmiş lavaş parçaları, onun üstüne de önce <strong>160 °C'de uzun süre fırında</strong> pişirilen, sonra ızgarada tereyağında çevrilen atom kokoreç geliyor.",
    "Kimyon, pul biber, kekik ve tuzla baharatlanıp közlenmiş yeşil biberle servis ediliyor. Kuzu Kokoreç ana yemekler arasında menüde.",
    bvid("enOAIZfhK3s","Karpuz salatası yatağında kuzu kokoreç")]),
  ("Kabuklu Izgara Kaplan Karides",
   ["Kaplan karidesler ortadan ikiye kesilip kabuğuyla pişiriliyor; şefe göre karides kabuğunun içinde çok daha lezzetleniyor. Sos sade: sarımsak, tereyağı, tuz ve maydanoz. Servis lime ve limonla yapılıyor.",
    "Videoda tarifi Didi Otel Yönetim Kurulu Başkanı Kadir Çiçek'le birlikte hazırlıyorlar. Menüde \"Jumbo Karides Izgara\" ve \"Tereyağlı Karides\" ara sıcaklar arasında.",
    bvid("zseYjYW3uFk","Şef Doğan Anapa ve Kadir Çiçek ile kabuklu ızgara karides")]),
  ("Keşkek Üstünde Kuzu İncik",
   ["Kuzu incik soğan, sarımsak, kekik, nane, fesleğen gibi kuru otlar, et suyu ve çeşitli asitlerle <strong>180 °C'de yaklaşık 2,5–3 saat</strong> fırında, dökme demir tencerede yavaş pişiyor. Keşkek buğday, nohut, soğan, tavuk ve tereyağıyla hazırlanıyor; şefin hatırlattığı gibi keşkek Adapazarı'nda çok sevilen bir yemek.",
    "Tabak, inciğin kendi sosu ve nane yağıyla bitiriliyor. Bu tabak yaz menüsünde yer aldı; menü mevsime göre değiştiği için güncel menüyü kontrol edin.",
    bvid("Asn8FZ0nFX0","Keşkek üstünde kuzu incik")]),
  ("Kaya Levreği ve Karasu Kuşkonmazı",
   ["Kalın kaya levreği önce ızgarada tur atıyor, sonra fırında pişmeye devam ediyor. Balığın altında iki \"gizli sos\" var: köz yeşil biberli, sarımsaklı ve rezeneli bir sos ile sirkeli, tarhunlu bir sos. Yanında fırında közlenmiş patates ve domates, üstünde Karasu'dan gelen taze kuşkonmaz, fesleğen, soğan turşusu ve limon.",
    "Bu tabak da yaz menüsünde yer aldı; bugün balık seçenekleri için menüdeki güncel tabaklara bakabilirsiniz.",
    bvid("rhSfnoAOCIg","Kaya levreği ve Karasu kuşkonmazı")]),
  ("Bu Tabakların Ortak Noktası Ne?",
   ["Üç ortak çizgi var: yerel ürün (Karasu kuşkonmazı, Trakya eski kaşarı), bölgenin yemek kültürüne gönderme (ıslama, keşkek) ve asit dengesi (sirkeli soslar, nane yağı, domates). Şefin mutfak anlayışını %s daha ayrıntılı anlattık."%L(post_url("sef-dogan-anapa-kimdir"),"Şef Doğan Anapa kimdir yazımızda"),
    "Güncel menü için %s, tüm videolar için %s bakabilirsiniz."%(L(SITE+"/menu/","dijital menümüze"),L(YT,"YouTube kanalımıza"))]),
 ],
 "faq":[
  ("Mare Gastro'nun imza tabakları neler?","Islama kalamar, deniz mahsullü buğday risotto, karpuz salatası yatağında kuzu kokoreç ve kabuklu ızgara karides öne çıkan tabaklardır. Kuzu incik ve kaya levreği yaz menüsünde yer aldı."),
  ("Islama kalamar nedir?","Adapazarı ıslama köftesinden ilham alan bir tabaktır: balık suyuyla ıslatılmış ekmek üzerinde ızgara bebek kalamar ve naneli hardallı sos."),
  ("Buğday risottoda hangi peynir kullanılıyor?","Parmesan yerine yerel bir peynir olan Trakya eski kaşarı kullanılıyor."),
  ("Bu tabaklar her zaman menüde mi?","Menü mevsime göre değişir. Güncel tabaklar için maregastro.com/menu adresine bakın."),
 ],
 "rel":["sef-dogan-anapa-kimdir","sapanca-deniz-urunleri","sapancada-ne-yenir"],
},
]

# ── 2026-11-16: SEO/GEO paketi — 10 yeni yazı (Search Console 7-20. sıra marka dışı sorgular + SERP araştırması) ──
# Kaynaklar: canlı menü (maregastro.com/api/menu, 10 Kasım 2026), Instagram @maregastro paylaşımları,
# tr.wikipedia.org (Islama köfte, Sapanca Gölü), yemek.com (Sapanca mekanları, Nisan 2024; Ege mutfağı),
# UNESCO (Akdeniz diyeti), Ankara Üniversitesi açık ders (masa düzeni). Fiyat rakamı YOK.
DIDIW = "https://www.sapancadidiotel.com/"
FOTO = SITE + "/fotograflar.html"
SSS = SITE + "/sss.html"
TRMENU = SITE + "/tr/#menu"
def ext(url, txt): return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, txt)
def ul(items): return "<ul>" + "".join("<li>%s</li>" % i for i in items) + "</ul>"
def ol(items): return "<ol>" + "".join("<li>%s</li>" % i for i in items) + "</ol>"
def pfig(img, alt, caption):
    return ('<figure class="bbody-fig bfig-portrait"><img src="../images/%s" alt="%s" loading="lazy">'
            '<figcaption>%s</figcaption></figure>' % (img, html.escape(alt), html.escape(caption)))
def igfig(img, alt, caption, url, portrait=False, label="Instagram'da izle"):
    """Mare Gastro'nun kendi Instagram paylaşımına bağlanan, yerel görselli hafif figür (üçüncü taraf script yok)."""
    return ('<figure class="bbody-fig%s"><img src="../images/%s" alt="%s" loading="lazy">'
            '<figcaption>%s · <a href="%s" target="_blank" rel="noopener">%s</a></figcaption></figure>'
            % (" bfig-portrait" if portrait else "", img, html.escape(alt), html.escape(caption), url, label))
IGP = {
 "aksam":"https://www.instagram.com/p/DfoqTx5DDGS/", "masa":"https://www.instagram.com/p/Dfl6_2tDK79/",
 "ekip":"https://www.instagram.com/reel/DfkNGsDpF54/", "girit":"https://www.instagram.com/p/DfCgoIjDJ80/",
 "kis":"https://www.instagram.com/reel/DeHxECesoyH/", "pirzola":"https://www.instagram.com/reel/DcA_ws-oV5S/",
 "risotto":"https://www.instagram.com/reel/Dbc5InUIDId/", "incik":"https://www.instagram.com/reel/Da0gjGxIw5J/",
 "kokorec":"https://www.instagram.com/reel/DbER6VvIVrV/", "meze":"https://www.instagram.com/p/DYyYve9jJwe/",
 "zeytinyagli":"https://www.instagram.com/p/DYyU9VEDGkd/", "somon":"https://www.instagram.com/p/DYyVG6qMd8U/",
 "kokteyl":"https://www.instagram.com/p/Da-NVWmjLQx/", "kahvalti":"https://www.instagram.com/reel/DZ9xGRgMqkZ/",
 "sonbahar":"https://www.instagram.com/reel/Dd_hxd1seRc/",
}
POSTS += [
# ───────────────────────────────────────── 1
{
 "slug":"sapanca-aksam-yemegi-rehberi",
 "cat":"rehber","date":"2026-11-16","read":"8 dk",
 "img":"mare-k-drone-gece-bahce-1.jpg","alt":"Mare Gastro bahçesi akşam, yukarıdan görünüm — Sapanca'da akşam yemeği",
 "h1":"Sapanca'da <em>Akşam Yemeği</em> Nerede Yenir? Bölge, Saat ve Mekan Rehberi",
 "title":"Sapanca'da Akşam Yemeği Nerede Yenir? 2026 Rehberi",
 "desc":"Sapanca'da akşam yemeği için nereye gidilir? Bölge, gün batımı saati ve akşam türüne göre pratik rehber; gölün hemen yanında fine dining: Mare Gastro.",
 "kw":"sapanca akşam yemeği, sapancada akşam yemeği nerede yenir, sapanca akşam yemeği mekanları, sapanca'da nerede yemek yenir, sapanca restoran önerileri, sapanca restoranları",
 "lead":"<strong>Kısa cevap:</strong> Sapanca'da akşam yemeği için restoranların çoğu gölün güney kıyısındaki Kırkpınar sahil şeridinde ve otellerin bünyesinde toplanıyor. Gölün hemen yanında, şef mutfağıyla sakin bir akşam istiyorsanız Didi Otel bahçesindeki Mare Gastro gece yarısına kadar açık; yöresel bir sofra için ilçe merkezindeki esnaf lokantaları, alabalık için Maşukiye yönü tercih ediliyor.",
 "body":[
  ("Sapanca'da Akşam Yemeği İçin Hangi Bölgeye Gidilmeli?",
   ["Sapanca, 46,9 km² büyüklüğündeki Sapanca Gölü'nün çevresine yayılmış bir ilçe (%s). Akşam yemeği seçenekleri de gölün çevresinde farklı karakterde bölgelere ayrılıyor. Nereye gideceğinizi seçmeden önce ne tür bir akşam istediğinize karar vermek işi kolaylaştırıyor."%ext("https://tr.wikipedia.org/wiki/Sapanca_G%C3%B6l%C3%BC","Vikipedi"),
    btable(["Bölge","Ne tür mekanlar var?","Akşam için not"],[
     ["Kırkpınar (gölün güney kıyısı)","Sahil yolu boyunca kafe-restoranlar, otel restoranları","Akşam yemeği seçeneklerinin en yoğun olduğu bölge; Mare Gastro burada, Didi Otel bahçesinde"],
     ["İlçe merkezi (Rüstempaşa)","Esnaf lokantaları, yöresel tatlar","Islama köfte gibi yöresel yemekler; ör. 1976'dan beri hizmet veren Eker Lokantası (yemek.com)"],
     ["Mahmudiye","Göl manzaralı, butik işletmeler","Daha sakin ve samimi sofralar"],
     ["Maşukiye yönü (Kartepe)","Dere kenarında alabalık restoranları","Doğa içinde; akşam serin olur, kat almayı unutmayın"],
    ]),
    "Tablodaki genel bilgiler bölgedeki yayınlardan (%s, %s) derlendi; mekanların güncel çalışma saatlerini gitmeden önce kontrol edin."%(ext("https://yemek.com/sapanca-mekanlari/","yemek.com"),ext("https://www.istairport.com/blog/sapancada-mutlaka-tadilmasi-gereken-lezzetler","İGA blog")),
   ]),
  ("Akşam Yemeğine Saat Kaçta Gidilmeli?",
   ["Sapanca'da akşamın en güzel anı gün batımı. Türkiye yıl boyu UTC+3 saat diliminde olduğu için gün batımı yazın geç, kışın erken; rezervasyon saatini buna göre seçmek akşamın havasını değiştiriyor.",
    btable(["Dönem","Yaklaşık gün batımı","Önerilen masa saati"],[
     ["Haziran–Temmuz","20:15–20:35","19:30 civarı; ışık kaybolurken yemeğe geçmek için"],
     ["Eylül","18:45–19:35","18:15–19:00"],
     ["Kasım–Aralık","17:30–17:55","Gün batımı için 17:00; akşam yemeği için 19:00 ve sonrası"],
     ["Mart–Nisan","18:50–19:55","18:30–19:15"],
    ]),
    "Saatler Sapanca'nın koordinatlarına göre hesaplanmış yaklaşık değerlerdir; kesin saat için hava durumu uygulamanıza bakın. Mare Gastro Salı'dan Pazar'a 00:00'a kadar açık; mutfakta son sipariş 23:00 olduğu için 21:30'a kadar bir masa rahat bir akşam için yeterli.",
   ]),
  ("Nasıl Bir Akşam İstiyorsunuz?",
   ["Aynı ilçede bir esnaf lokantasında hızlı bir yemek ile üç saatlik bir şef menüsü arasında büyük fark var. Aşağıdaki tablo, sık sorulan akşam türlerini ve her biri için ayrıntılı rehberimizi eşleştiriyor.",
    btable(["Akşam türü","Nelere dikkat?","Rehber"],[
     ["Romantik akşam","Sakin masa, manzara, özel gün hazırlığı",L(post_url("sapanca-romantik-aksam-yemegi"),"Romantik akşam yemeği")],
     ["Rakı-balık","Meze çeşitliliği, alkol servisi",L(post_url("sapanca-raki-balik"),"Rakı-balık rehberi")],
     ["Kutlama","Pasta, süsleme, grup masası",L(post_url("sapanca-en-iyi-dogum-gunu-mekanlari"),"Doğum günü mekanları")],
     ["Geç saat","Kapanış saati, mutfak",L(post_url("sapanca-gece-acik-restoran"),"Gece açık restoran")],
     ["Çocuklu aile","Mare Gastro'da çocuklar 15:00'e kadar ağırlanıyor; çocukla akşam için bahçeli aile restoranları",L(post_url("sapanca-cocukla-kahvalti"),"Çocukla kahvaltı rehberi")],
     ["Et ağırlıklı","Kesim, pişirme, garnitür",L(post_url("sapanca-et-restorani"),"Sapanca et restoranı")],
    ]),
   ]),
  ("Mare Gastro'da Bir Akşam Yemeği Nasıl Geçer?",
   ["Mare Gastro, Kırkpınar'da Didi Otel'in bahçesinde, Sapanca Gölü'nün hemen yanında. Akşam, genellikle ortaya söylenen birkaç başlangıçla açılıyor: Girit Ezme, Humus, Pancar Borani ya da Palamut Carpaccio. Ardından bir ara sıcak (Mare Spesiyal Islama Kalamar, Ahtapot Güveç) ve kişiye göre ana yemek geliyor; masada en sık görülenler Mare Spesiyal Granyöz, Biber Kremalı Bonfile ve Kuzu Pirzola.",
    igfig("mare-k-ic-salon-gece-cam-cephe.jpg","Mare Gastro kapalı salonu akşam, cam cepheye vuran havuz ışığı","\"Akşam uzasın, biz buradayız\": Mare Gastro'da bir akşam",IGP["aksam"],portrait=True,label="Instagram'da gör"),
    "10 Kasım 2026 itibarıyla menüde 13 başlangıç, 3 salata, 8 ara sıcak, 11 ana yemek ve 5 tatlı var. Rakı, şarap ve 12 alkollü kokteyl de listede. Güncel tabaklar ve fiyatlar %s; çoğu hafta sonu akşamlara canlı müzik eşlik ediyor."%L(MENU,"dijital menüde"),
   ]),
  ("Rezervasyon Gerekli mi?",
   ["Hafta içi akşamlarında Sapanca'da çoğu restoranda yer bulmak kolay. Cuma ve Cumartesi akşamları ise İstanbul'dan gelen misafirlerle masalar hızla doluyor. Mare Gastro'da %s tarih, saat ve kişi sayısını seçmeniz yeterli; onay WhatsApp'tan geliyor. Özel gün varsa notunu rezervasyonda bırakın."%L(REZ,"üç adımlı formdan"),
   ]),
  ("İstanbul'dan Akşam Yemeğine Gelip Dönmek Mantıklı mı?",
   ["Sapanca, İstanbul'a araçla yaklaşık 1,5 saat. Akşam yemeği için gelip aynı gece dönmek mümkün; ama alkol alacaksanız ya da akşamı uzatmak istiyorsanız aracı ücretsiz otoparkta bırakıp aynı bahçedeki %s kalmak çok daha rahat. Yol tarifi ve park bilgisi için %s bakın."%(ext(DIDIW,"Didi Otel'de"),L(post_url("sapancaya-nasil-gidilir"),"Mare Gastro'ya nasıl gidilir yazımıza")),
   ]),
 ],
 "faq":[
  ("Sapanca'da akşam yemeği nerede yenir?","Akşam yemeği seçeneklerinin çoğu gölün güney kıyısındaki Kırkpınar sahil şeridinde ve otel restoranlarında. Gölün hemen yanında fine dining için Didi Otel bahçesindeki Mare Gastro, yöresel tatlar için ilçe merkezindeki esnaf lokantaları öne çıkıyor."),
  ("Sapanca'da akşam yemeği için saat kaçta gidilmeli?","Gün batımını görmek için yazın 19:30 civarı, Kasım–Aralık'ta 17:00 civarı gelmek iyi olur. Mare Gastro gece yarısına kadar açık olduğu için daha geç bir masa da ayırabilirsiniz."),
  ("Sapanca'da akşam yemeği için rezervasyon gerekir mi?","Hafta içi genellikle gerekmez; Cuma ve Cumartesi akşamları ile özel günlerde önceden rezervasyon önerilir."),
  ("Sapanca'da alkollü akşam yemeği yenebilecek restoran var mı?","Evet. Mare Gastro'da rakı, şarap, şampanya ve kokteyl servisi var; menüde 31 rakı ve 32 şarap seçeneği bulunuyor (Kasım 2026)."),
  ("Mare Gastro akşam kaça kadar açık?","Salı'dan Pazar'a 00:00'a kadar açık, mutfakta son sipariş 23:00; Pazartesi kapalı. 24 saat açık değil."),
  ("İstanbul'dan Sapanca'ya akşam yemeği için gidilir mi?","Evet; araçla yaklaşık 1,5 saat. Alkol alacaksanız gece aynı bahçedeki Didi Otel'de konaklamak pratik bir seçenek."),
 ],
 "rel":["sapancanin-en-iyi-restorani","kirkpinar-restoranlari","sapanca-gece-acik-restoran"],
},
# ───────────────────────────────────────── 2
{
 "slug":"sapanca-meze-cesitleri",
 "cat":"finedining","date":"2026-11-16","read":"8 dk",
 "img":"mare-k-meze-sofrasi-havuz.jpg","alt":"Havuz kenarında kurulmuş meze sofrası — Mare Gastro, Sapanca",
 "h1":"Sapanca'da <em>Meze Sofrası</em>: Çeşitler, Seçim ve Eşleşmeler",
 "title":"Meze Çeşitleri: Sapanca'da Meze Sofrası Nasıl Kurulur?",
 "desc":"Meze ile ara sıcak farkı, 2-4-6 kişilik meze sofrası nasıl kurulur, rakı ve şarapla ne gider? Mare Gastro'nun 13 başlangıcıyla Sapanca meze rehberi.",
 "kw":"sapanca meze, meze çeşitleri, meze sofrası nasıl kurulur, rakı mezeleri, sapanca meze restoran, soğuk mezeler, ara sıcaklar",
 "lead":"<strong>Kısa cevap:</strong> İyi bir meze sofrası soğuk mezelerle açılır, ara sıcaklarla derinleşir ve kişi sayısı kadar ya da bir fazla meze ile dengelenir. Sapanca'da Mare Gastro'nun menüsünde 13 başlangıç ve 8 ara sıcak var (Kasım 2026); Girit ezme, humus, zeytinyağlı enginar ve pancar borani gibi klasikler şefin yorumuyla geliyor.",
 "body":[
  ("Meze, Başlangıç ve Ara Sıcak Arasındaki Fark Ne?",
   ["Türk sofrasında <strong>meze</strong>, içkiyle ya da ana yemekten önce paylaşılarak yenen küçük tabakların genel adı. Restoran menülerinde bunlar genellikle \"başlangıç\" başlığı altında toplanır. <strong>Ara sıcak</strong> ise mezelerden sonra, ana yemekten önce gelen sıcak tabaklardır: kalamar, karides, ahtapot gibi.",
    "Klasik bir rakı sofrası da bu sırayı izler: önce beyaz peynir ve kavunla soğuk mezeler, ardından sıcaklar, balık ve en sonda meyve (%s). Mare Gastro'nun menüsü bu akışa göre dizildi: Başlangıçlar, Salatalar, Ara Sıcaklar ve Ana Yemekler."%ext("https://turkeytravelplanner.com/details/Food/raki-drinking.html","Turkey Travel Planner"),
   ]),
  ("Mare Gastro'nun Başlangıçları: 13 Meze Bir Bakışta",
   ["Aşağıdaki liste 10 Kasım 2026'da güncellenen canlı menüden alındı. İçerikler menüdeki açıklamalarla birebir aynı; fiyatlar için %s bakın."%L(MENU,"dijital menüye"),
    btable(["Başlangıç","İçerik","Karakter"],[
     ["Girit Ezme, Pancar, Portakal","Portakal çektirme ve pancar dilimleri","Ferah, peynirli; rakıya uygun"],
     ["Humus","Kornişon turşu, köz kırmızı biber, fındık, siyah zeytin, sızma zeytinyağı","Kremsi, vejetaryen"],
     ["Günün Zeytinyağlı Enginarı","Çerkes peyniri mus, kırmızı soğan, dereotu","Hafif, Ege usulü"],
     ["Pancar Borani","Zeytin, elma, kapari cevizli salsa","Ekşimsi-tatlı, renkli"],
     ["Havuç Tarator","Havuç püresi","Hafif, sarımsaklı"],
     ["Domates Soslu Patlıcan Biber Kızartması","—","Klasik, vejetaryen"],
     ["Patates Cipsli Acılı Atom","—","Acılı, çıtır"],
     ["Dilim Ezine Peyniri","1 dilim Ezine peyniri","Rakı sofrasının temeli"],
     ["Peynir Tabağı","Trakya eski kaşarı, isli Çerkes, gouda, sürk, edam, mevsim meyvesi, ceviz","Şarapla paylaşmalık"],
     ["Somon Tartar","Kibrit patates","Deniz ürünü, hafif"],
     ["Palamut Carpaccio","Sarımsaklı vinaigrette, kırmızı soğan, yeşil soğan, kapari, maydanoz, dereotu","Çiğ balık, asidik"],
     ["Kereviz Püreli Jumbo Karides Söğüş","Portakallı kereviz püresi, jumbo karides, yeşil elma","Soğuk deniz ürünü"],
     ["Dana Carpaccio","Roka, parmesan, nar ekşisi, kapari","Et sevenler için başlangıç"],
    ]),
    igfig("girit-ezme-pancar-portakal-2026.webp","Mare Gastro'da portakal çektirmeli ve pancar dilimli Girit ezme","Girit Ezme, Pancar, Portakal: geleneksel mezenin Mare yorumu",IGP["girit"],label="Instagram'da gör"),
   ]),
  ("Kaç Kişiye Kaç Meze Söylenmeli?",
   ["Masada en sık gördüğümüz denge, kişi sayısı kadar ya da bir fazla soğuk meze ile bir-iki ara sıcak. Fazlası tabakların soğumasına, azı ise sofranın erken bitmesine yol açıyor. Mezeleri iki dalgada söylemek de iyi bir yöntem: önce yarısı, sohbet uzarsa diğer yarısı.",
    btable(["Kişi","Soğuk meze","Ara sıcak","Örnek sofra"],[
     ["2","2–3","1","Girit Ezme + Palamut Carpaccio + Mare Spesiyal Islama Kalamar"],
     ["4","4–5","1–2","Humus, Pancar Borani, Zeytinyağlı Enginar, Ezine Peyniri + 3'lü Deniz Mahsülü Lezzeti"],
     ["6","6–7","2","Yukarıdakilere Peynir Tabağı ve Acılı Atom; ara sıcakta Ahtapot Güveç ve Kalamar Tava"],
    ]),
    "3'lü Deniz Mahsülü Lezzeti, ıslama kalamar ya da kalamar tava, tereyağlı karides ve ahtapot güveci tek tabakta topladığı için kalabalık masalarda çeşitliliği kolayca sağlıyor.",
   ]),
  ("Rakı ve Şarapla Hangi Meze Gider?",
   ["Rakıyla beyaz peynir ve kavunun ikilisi en eski kuraldır; bunun yanına ferah ve hafif ekşi mezeler iyi gider. Girit ezme, zeytinyağlı enginar ve palamut carpaccio bu yüzden rakı masalarında öne çıkar. Rakıyı hazırlarken önce rakı, sonra su, en son buz koymak aromayı korur (%s)."%ext("https://yummyistanbul.com/turkish-raki/","Yummy Istanbul"),
    "Şarapta denge farklı: peynir tabağı ve dana carpaccio kırmızıyla, somon tartar, karides söğüş ve havuç tarator beyaz şarapla daha uyumlu. Mare Gastro'da 31 rakı ve 32 şarap seçeneği var; ayrıntılar %s."%L(post_url("sapanca-alkollu-restoran"),"alkollü restoran yazımızda"),
    btable(["İçki","Uyumlu mezeler"],[
     ["Rakı","Ezine peyniri, Girit ezme, zeytinyağlı enginar, palamut carpaccio, ıslama kalamar"],
     ["Beyaz şarap","Somon tartar, karides söğüş, havuç tarator, humus"],
     ["Kırmızı şarap","Peynir tabağı, dana carpaccio, patlıcan biber kızartması"],
     ["Alkolsüz","Pancar borani ve acılı atom; alkolsüz kokteyl ya da soğuk içeceklerle"],
    ]),
   ]),
  ("Vejetaryen Meze Seçenekleri Neler?",
   ["Menüdeki başlangıçların yarıdan fazlası et ve balık içermiyor: Humus, Günün Zeytinyağlı Enginarı, Pancar Borani, Havuç Tarator, Domates Soslu Patlıcan Biber Kızartması, Girit Ezme, Ezine Peyniri ve Peynir Tabağı. Salatalarda Roka, Semizotu ve Komşu Salata da var. Vejetaryen bir akşam için ayrıntılı öneriler %s."%L(post_url("sapanca-vejetaryen-restoran"),"vejetaryen restoran yazımızda"),
    igfig("mare-k-meze-cesitleri-havuz.jpg","Mare Gastro'da pancar borani, patlıcan ve diğer mezeler","Mezeler, havuz kenarındaki masada",IGP["meze"],portrait=True,label="Instagram'da gör"),
   ]),
  ("Sapanca'da Meze Sofrası İçin Neden Mare Gastro?",
   ["Mare Gastro, Didi Otel'in bahçesinde, Sapanca Gölü'nün hemen yanında. Meze sofrası uzun sürer; restoran Salı'dan Pazar'a 00:00'a kadar açık olduğu için acele etmeden oturabilirsiniz. Ücretsiz otopark ve vale var, çoğu hafta sonu canlı müzik oluyor.",
    "Mezelerin arkasındaki mutfak anlayışını %s, rakı sofrası adabını %s okuyabilirsiniz. Masanızı %s ayırabilirsiniz."%(L(post_url("ege-akdeniz-mutfagi-nedir"),"Ege ve Akdeniz mutfağı yazımızda"),L(post_url("sapanca-raki-balik"),"rakı-balık rehberimizde"),L(REZ,"rezervasyon formundan")),
   ]),
 ],
 "faq":[
  ("Meze ile ara sıcak arasındaki fark nedir?","Meze genellikle soğuk servis edilen, paylaşılarak yenen küçük tabaklardır; ara sıcak ise mezelerden sonra, ana yemekten önce gelen kalamar, karides, ahtapot gibi sıcak tabaklardır."),
  ("Kaç kişiye kaç meze söylenmeli?","Genel denge kişi sayısı kadar ya da bir fazla soğuk meze ve bir-iki ara sıcaktır. İki kişiye 2–3, dört kişiye 4–5 meze yeterli olur."),
  ("Rakının yanında hangi mezeler gider?","Beyaz peynir ve kavun klasik ikilidir; yanına Girit ezme, zeytinyağlı enginar, palamut carpaccio gibi ferah ve hafif ekşi mezeler iyi gider."),
  ("Mare Gastro'da kaç çeşit meze var?","10 Kasım 2026 itibarıyla menüde 13 başlangıç, 3 salata ve 8 ara sıcak bulunuyor."),
  ("Mare Gastro'da vejetaryen meze var mı?","Evet. Humus, zeytinyağlı enginar, pancar borani, havuç tarator, patlıcan biber kızartması, Girit ezme ve peynir tabağı et ve balık içermiyor."),
  ("Sapanca'da meze nerede yenir?","Gölün hemen yanında, şef yorumlu mezeler için Didi Otel bahçesindeki Mare Gastro; restoran Salı–Pazar 00:00'a kadar açık."),
 ],
 "rel":["sapanca-raki-balik","sapanca-vejetaryen-restoran","ege-akdeniz-mutfagi-nedir"],
},
# ───────────────────────────────────────── 3
{
 "slug":"fine-dining-adabi",
 "cat":"finedining","date":"2026-11-16","read":"8 dk",
 "img":"mare-k-ic-salon-gece-masa-duzeni.jpg","alt":"Fine dining için kurulmuş masa, kadehler ve peçeteler — Mare Gastro, Sapanca",
 "h1":"Fine Dining <em>Adabı</em>: İlk Kez Gidecekler İçin Rehber",
 "title":"Fine Dining Adabı: İlk Kez Gidecekler İçin 12 Kural",
 "desc":"Fine dining restoranda ne giyilir, çatal bıçak hangi sırayla kullanılır, şarap nasıl tadılır, bahşiş bırakılır mı? İlk kez gidenler için 12 kural.",
 "kw":"fine dining adabı, fine dining kuralları, restoran görgü kuralları, çatal bıçak sırası, fine dining kıyafet, şarap tadımı restoranda, sofra adabı",
 "lead":"<strong>Kısa cevap:</strong> Fine dining adabı göründüğünden basit: rezervasyona zamanında gelin, peçeteyi kucağınıza alın, çatal ve bıçağı dıştan içe doğru kullanın, şarap tadımında yalnızca şarabın kusurlu olup olmadığına bakın ve alerjinizi baştan söyleyin. Gerisi rahat olmak; iyi bir restoranda servis ekibi sizi zaten yönlendirir.",
 "body":[
  ("Fine Dining Nedir, Neden Ayrı Bir Adabı Var?",
   ["Fine dining; özenle seçilmiş malzemenin, ince sunumun ve dikkatli servisin bir araya geldiği üst segment restoran deneyimi. Kuralların amacı gösteriş değil, akışı bozmamak: mutfak tabakları belirli bir sırayla hazırlıyor, servis ekibi masayı buna göre kuruyor. Kavramın kendisini %s anlattık."%L(post_url("sapanca-fine-dining-nedir"),"fine dining nedir yazımızda"),
    "Aşağıdaki 12 kural, uluslararası rehberlerde ve sofra adabı derslerinde ortak olan noktalardan derlendi; her birinin yanında Mare Gastro'da nasıl işlediğini de yazdık.",
   ]),
  ("Masaya Oturmadan Önce: Rezervasyon, Saat ve Kıyafet",
   [ol([
     "<strong>Rezervasyon yapın ve özel durumu söyleyin.</strong> Doğum günü, yıldönümü ya da alerji gibi bilgiler önceden iletilirse mutfak ve servis buna göre hazırlanır. Mare Gastro'da %s not bırakabilirsiniz."%L(REZ,"rezervasyon formuna"),
     "<strong>Zamanında gelin, gecikecekseniz haber verin.</strong> 15 dakikadan uzun bir gecikmeyi aramak ya da yazmak masanın tutulmasını kolaylaştırır.",
     "<strong>Kıyafeti mekana göre seçin.</strong> Bazı restoranlar ceket ister; Mare Gastro'da katı bir kıyafet kuralı yok, rahat-şık bir tercih yeterli.",
    ])]),
  ("Masada: Peçete, Çatal-Bıçak ve Ekmek",
   [ol([
     "<strong>Peçeteyi oturur oturmaz kucağınıza alın.</strong> Masadan kısa süre kalkarsanız sandalyenin üzerine, yemek bitince katlayıp tabağın soluna bırakın.",
     "<strong>Takımları dıştan içe kullanın.</strong> Çatal, bıçak ve kaşıklar servis sırasına göre dıştan içe dizilir; bıçak ve kaşıklar tabağın sağında, çatallar solundadır (%s)."%ext("https://acikders.ankara.edu.tr/mod/resource/view.php?id=174365","Ankara Üniversitesi açık ders"),
     "<strong>Ara verirken ve bitirirken işaret verin.</strong> Çatal ve bıçağı tabakta çapraz bırakmak \"devam ediyorum\", yan yana paralel bırakmak \"bitirdim\" anlamına gelir.",
     "<strong>Ekmeği koparın, kesmeyin.</strong> Ekmek elle küçük parçalara bölünür; ekmeğe sürülecek mezelerde ekmek sol elde, bıçak sağ elde tutulur.",
    ])]),
  ("Şarap Nasıl Seçilir ve Tadılır?",
   [ol([
     "<strong>Tadım bir onay, beğeni testi değil.</strong> Garson şişeyi gösterir, bardağa az miktarda döker. Kokladığınızda mantar (bozuk tıpa) ya da sirke kokusu yoksa onay verin; şarabı sevmemek iade nedeni sayılmaz.",
     "<strong>Kadehi sapından tutun.</strong> Böylece şarap elinizle ısınmaz.",
    ]),
    "Seçimde emin değilseniz yemek seçiminizi söyleyip öneri isteyin. Mare Gastro'nun listesinde 32 şarap, 4 şampanya ve köpüklü, 31 rakı ve 12 alkollü kokteyl var (Kasım 2026); ayrıntılar %s."%L(post_url("sapanca-alkollu-restoran"),"alkollü restoran yazımızda"),
   ]),
  ("Servis Ekibiyle İletişim: Alerji, Fotoğraf ve Telefon",
   [ol([
     "<strong>Alerji ve diyetinizi siparişten önce söyleyin.</strong> Gluten, kabuklu deniz ürünü ya da süt hassasiyeti gibi bilgiler mutfağın tabağı değiştirebilmesi için baştan bilinmeli.",
     "<strong>Telefonu sessize alın, fotoğrafı flaşsız çekin.</strong> Tabak fotoğrafı çekmek artık olağan; flaş ve uzun çekimler diğer masaları rahatsız eder.",
     "<strong>Bahşiş zorunlu değil ama yaygın.</strong> Türkiye'de servisten memnun kaldığınızda bahşiş bırakmak alışılmış bir uygulama; tutar tamamen size kalmış.",
    ])]),
  ("12 Kural Bir Bakışta",
   [btable(["Kural","Neden?","Mare Gastro'da"],[
     ["Rezervasyon + not","Mutfak ve servis hazırlanır","Online form, WhatsApp onayı"],
     ["Zamanında gelmek","Masa ve akış korunur","Gecikmeyi WhatsApp'tan bildirebilirsiniz"],
     ["Kıyafet","Mekanın atmosferine uyum","Kural yok; rahat-şık"],
     ["Peçete kucakta","Kıyafeti korur, hazır olduğunuzu gösterir","—"],
     ["Dıştan içe takım","Servis sırasını izler","À la carte siparişe göre kurulur"],
     ["Çatal-bıçak işareti","Garson tabağı ne zaman alacağını bilir","—"],
     ["Ekmeği koparmak","Sofra adabı","—"],
     ["Şarap tadımı","Kusur kontrolü","32 şarap, 4 köpüklü"],
     ["Kadehi sapından tutmak","Sıcaklığı korur","—"],
     ["Alerjiyi baştan söylemek","Tabak buna göre hazırlanır","Rezervasyon notunda belirtin"],
     ["Sessiz telefon, flaşsız fotoğraf","Diğer masalara saygı","—"],
     ["Bahşiş","Memnuniyet ifadesi","İsteğe bağlı"],
    ]),
   ]),
  ("Mare Gastro'da Fine Dining Ne Kadar Resmi?",
   ["Mare Gastro'nun yaklaşımı \"gösterişsiz fine dining\": menü à la carte, mezeler ortaya söylenebilir, kıyafet kuralı yok. Yani yukarıdaki kurallar bir sınav değil, akşamı rahatlatan alışkanlıklar. Restoran, Didi Otel'in bahçesinde, Sapanca Gölü'nün hemen yanında; Salı'dan Pazar'a 09:00–00:00 arası açık.",
    igfig("mare-k-mutfak-sef-ekip.jpg","Mare Gastro mutfağında Şef Doğan Anapa ve ekip","Behind Every Plate: bir tabağın arkasındaki ekip",IGP["ekip"]),
    "Bütçe tarafını merak ediyorsanız %s, menüyü %s görebilirsiniz."%(L(post_url("sapanca-fine-dining-fiyat-rehberi"),"fine dining fiyat rehberimize bakın"),L(MENU,"dijital menüde")),
   ]),
 ],
 "faq":[
  ("Fine dining restorana ne giyilir?","Mekana göre değişir; bazı restoranlar ceket ister. Mare Gastro'da katı bir kıyafet kuralı yok, rahat-şık bir tercih yeterli."),
  ("Çatal ve bıçak hangi sırayla kullanılır?","Dıştan içe doğru. Takımlar servis sırasına göre dizilir; her yemekte en dıştaki çatal ve bıçakla başlanır."),
  ("Yemeği bitirdiğimi nasıl belli ederim?","Çatal ve bıçağı tabağın üzerine yan yana, paralel bırakın. Çapraz bırakmak yemeğe devam ettiğinizi gösterir."),
  ("Restoranda şarap tadımında ne yapılır?","Garsonun döktüğü az miktarı koklayıp tadarsınız; amaç şarabın bozuk olup olmadığını kontrol etmektir. Kusur yoksa onay verilir."),
  ("Fine dining'de bahşiş bırakılır mı?","Türkiye'de servisten memnun kalındığında bahşiş bırakmak yaygın bir uygulamadır, ancak zorunlu değildir ve tutar size kalmıştır."),
  ("Fine dining restoranda yemek fotoğrafı çekmek ayıp mı?","Hayır, olağan bir şey. Flaş kullanmamak ve diğer masaları rahatsız edecek uzun çekimlerden kaçınmak yeterli."),
 ],
 "rel":["sapanca-fine-dining-nedir","sapanca-fine-dining-fiyat-rehberi","sapanca-luks-restoran"],
},
# ───────────────────────────────────────── 4
{
 "slug":"ege-akdeniz-mutfagi-nedir",
 "cat":"finedining","date":"2026-11-16","read":"8 dk",
 "videos":["NybLKER1j_4"],
 "img":"mare-k-meze-sofrasi-ustten.jpg","alt":"Zeytinyağlı mezeler ve salatalarla Ege-Akdeniz sofrası, üstten — Mare Gastro",
 "h1":"Ege ve Akdeniz Mutfağı Nedir? <em>Özellikleri</em> ve Sofradaki Karşılığı",
 "title":"Ege ve Akdeniz Mutfağı Nedir? Özellikleri ve Tabakları",
 "desc":"Ege ve Akdeniz mutfağı nedir, farkları ne? Zeytinyağı, ot, deniz ürünü ve sade pişirme; UNESCO'nun Akdeniz diyeti kaydı ve Sapanca'da Mare Gastro'nun yorumu.",
 "kw":"ege mutfağı nedir, akdeniz mutfağı nedir, ege mutfağının özellikleri, akdeniz mutfağı özellikleri, ege yemekleri, zeytinyağlı yemekler, akdeniz diyeti",
 "lead":"<strong>Kısa cevap:</strong> Ege mutfağı zeytinyağını, yabani otları, sebzeyi ve deniz ürünlerini sade pişirme yöntemleriyle öne çıkaran bölgesel bir Türk mutfağıdır. Akdeniz mutfağı ise İtalya'dan Yunanistan'a, İspanya'dan Fas'a uzanan daha geniş bir havzanın ortak sofrasıdır; UNESCO, \"Akdeniz diyeti\"ni 2010'da somut olmayan kültürel miras listesine aldı.",
 "body":[
  ("Ege Mutfağının Temel Özellikleri Neler?",
   ["Ege mutfağını tanımlayan dört unsur var: zeytinyağı, ot, mevsim sebzesi ve deniz. Bölgede zeytinyağı yalnızca sebze yemeklerinde değil ette de kullanılır; sebzeler çoğu zaman suyla değil zeytinyağıyla \"terletilerek\" pişirilir (%s). Kızartmadan çok haşlama, sote, fırın ve zeytinyağlı pişirme tercih edilir."%ext("https://yemek.com/ege-mutfaginin-ozellikleri/","yemek.com"),
    ul([
     "<strong>Zeytinyağlılar:</strong> enginar, taze fasulye, yaprak sarma, fava",
     "<strong>Otlar:</strong> radika, ısırgan, turp otu, deniz börülcesi, kuşkonmaz",
     "<strong>Deniz ürünleri:</strong> ızgara balık, ahtapot, kalamar, karides",
     "<strong>Peynir ve yoğurt:</strong> Ezine peyniri, haydari, cacık",
    ]),
   ]),
  ("Akdeniz Mutfağı ile Ege Mutfağı Arasındaki Fark Ne?",
   ["İki kavram iç içe ama aynı şey değil. Ege mutfağı Türkiye'nin batı kıyılarına özgü bölgesel bir mutfakken, Akdeniz mutfağı aynı iklim ve bitki örtüsünü paylaşan çok sayıda ülkenin ortak sofrasını anlatır. UNESCO, Akdeniz diyetini 2010'da İspanya, Yunanistan, İtalya ve Fas adına listeye aldı; 2013'te Kıbrıs, Hırvatistan ve Portekiz de eklendi (%s)."%ext("https://ich.unesco.org/en/RL/mediterranean-diet-00884","UNESCO"),
    btable(["","Ege mutfağı","Akdeniz mutfağı"],[
     ["Kapsam","Türkiye'nin Ege kıyıları","Akdeniz havzasındaki ülkeler"],
     ["Temel yağ","Zeytinyağı","Zeytinyağı"],
     ["Öne çıkanlar","Ot yemekleri, zeytinyağlılar, mezeler","Tahıl, baklagil, sebze, balık, şarap kültürü"],
     ["Pişirme","Sade; haşlama, sote, fırın","Bölgeye göre değişir; genel olarak sade"],
     ["Sofra düzeni","Paylaşılan mezeler, rakı","Paylaşım ve uzun sofralar"],
    ]),
   ]),
  ("Ege-Akdeniz Sofrasında Neler Yenir?",
   ["Tipik bir sofra soğuk zeytinyağlılarla açılır, bir ot ya da sebze tabağıyla devam eder, ızgara balık ya da kuzuyla doruğa çıkar. Tatlı genellikle hafiftir: mevsim meyvesi ya da sade bir sütlü tatlı.",
    igfig("mare-k-meze-cesitleri-havuz.jpg","Zeytinyağlı mezeler, patlıcan ve pancar borani — Mare Gastro","Zeytinyağlı taze fasulye, pancar, közlenmiş patlıcan, enginar: \"Akdeniz'in sessiz tarafı\"",IGP["zeytinyagli"],portrait=True,label="Instagram'da gör"),
   ]),
  ("Mare Gastro Ege-Akdeniz Mutfağını Nasıl Yorumluyor?",
   ["Sapanca bir göl kasabası; Mare Gastro'nun mutfağı ise adını Akdeniz'den (\"mare\", deniz) alıyor. Yönetici Şef Doğan Anapa, Ege-Akdeniz tekniğini Marmara ve Sakarya'nın yerel ürünleriyle buluşturuyor. Aşağıdaki tablo, menüdeki tabakların hangi Ege-Akdeniz unsurunu taşıdığını gösteriyor.",
    btable(["Tabak (menüde)","Ege-Akdeniz unsuru","Yerel dokunuş"],[
     ["Günün Zeytinyağlı Enginarı","Zeytinyağlı pişirme","Çerkes peyniri mus"],
     ["Girit Ezme, Pancar, Portakal","Ege mezesi","Portakal çektirme"],
     ["Deniz Mahsülleri Buğday Risotto","Deniz ürünü, sade pişirme","Parmesan yerine Trakya eski kaşarı, aşurelik buğday"],
     ["Mare Spesiyal Islama Kalamar","Izgara deniz ürünü","Adapazarı ıslama geleneği"],
     ["Mare Spesiyal Granyöz","Fırında balık, köz sebze","Kaya levreği, köz yeşil biber sos"],
     ["Semizotu Salatası","Ot salatası","Tulum peyniri, çilek, ceviz"],
    ]),
    "Buğday risottonun nasıl hazırlandığını şefin kendi anlatımıyla izleyebilirsiniz:",
    bvid("NybLKER1j_4","Şef Doğan Anapa deniz mahsullü buğday risottoyu anlatıyor"),
   ]),
  ("Ege-Akdeniz Mutfağı Sağlıklı mı?",
   ["Akdeniz tipi beslenme; sebze, meyve, baklagil, tam tahıl, balık ve zeytinyağı ağırlığıyla beslenme rehberlerinde sık önerilen örüntülerden biri. Bir restoran akşamı elbette bir diyet programı değil; ama zeytinyağlılar, ot salataları ve ızgara balıkla kurulan bir sofra, ağır soslu bir menüye göre çok daha hafif biter.",
    "Meze seçimini %s, et ve balık dışı seçenekleri %s anlattık."%(L(post_url("sapanca-meze-cesitleri"),"meze rehberimizde"),L(post_url("sapanca-vejetaryen-restoran"),"vejetaryen restoran yazımızda")),
   ]),
  ("Sapanca'da Ege-Akdeniz Mutfağı Nerede Yenir?",
   ["Mare Gastro, Didi Otel'in bahçesinde, Sapanca Gölü'nün hemen yanında; Salı'dan Pazar'a 09:00–00:00 arası açık. Güncel tabaklar %s, şefin hikâyesi %s. Masanızı %s ayırabilirsiniz."%(L(MENU,"dijital menüde"),L(post_url("sef-dogan-anapa-kimdir"),"Şef Doğan Anapa kimdir yazımızda"),L(REZ,"rezervasyon formundan")),
   ]),
 ],
 "faq":[
  ("Ege mutfağı nedir?","Zeytinyağını, yabani otları, mevsim sebzesini ve deniz ürünlerini sade pişirme yöntemleriyle öne çıkaran, Türkiye'nin Ege kıyılarına özgü bölgesel mutfaktır."),
  ("Akdeniz mutfağı ile Ege mutfağı aynı mı?","Hayır. Ege mutfağı bölgesel bir Türk mutfağıdır; Akdeniz mutfağı ise Akdeniz havzasındaki birçok ülkenin ortak sofra kültürünü kapsar. İkisi zeytinyağı, sebze ve deniz ürünü vurgusunu paylaşır."),
  ("Akdeniz diyeti UNESCO listesinde mi?","Evet. UNESCO, Akdeniz diyetini 2010'da somut olmayan kültürel miras listesine aldı; 2013'te kapsam yeni ülkelerle genişletildi."),
  ("Ege mutfağının en bilinen yemekleri neler?","Zeytinyağlı enginar, yaprak sarma, fava, deniz börülcesi, ot kavurmaları, ızgara balık ve haydari gibi yoğurtlu mezeler."),
  ("Sapanca'da Ege-Akdeniz mutfağı sunan restoran var mı?","Evet. Mare Gastro, Didi Otel bahçesinde Şef Doğan Anapa'nın Ege-Akdeniz mutfağını yerel ürünlerle yorumlayan à la carte bir menü sunuyor."),
 ],
 "rel":["sapanca-meze-cesitleri","sef-dogan-anapa-kimdir","mare-gastro-imza-tabaklar-nasil-hazirlaniyor"],
},
# ───────────────────────────────────────── 5
{
 "slug":"islama-kofte-nedir",
 "cat":"rehber","date":"2026-11-16","read":"7 dk",
 "videos":["YAbVQG4u7LI"],
 "img":"mare-k-islama-kalamar.jpg","alt":"Mare Spesiyal Islama Kalamar: balık suyuyla ıslatılmış ekmek üzerinde ızgara bebek kalamar",
 "h1":"Islama Köfte Nedir? <em>Adapazarı'nın</em> Coğrafi İşaretli Lezzeti",
 "title":"Islama Köfte Nedir? Adapazarı'nın Tescilli Lezzeti",
 "desc":"Islama köfte nedir, adı nereden gelir, nasıl yenir? 2013'te coğrafi işaret alan Adapazarı lezzetinin hikâyesi, malzemesi ve Mare Gastro'daki deniz yorumu.",
 "kw":"ıslama köfte nedir, adapazarı ıslama köfte, ıslama köfte coğrafi işaret, sapanca ıslama köfte, ıslama köfte nasıl yenir, ıslama kalamar",
 "lead":"<strong>Kısa cevap:</strong> Islama köfte, dilimlenmiş bayat ekmeğin acı biberli et suyuyla ıslatılıp ızgara köfteyle birlikte servis edildiği bir Adapazarı yemeğidir. Türk Patent ve Marka Kurumu, \"Adapazarı Islama Köftesi\"ni 8 Ocak 2013'te coğrafi işaret olarak tescil etti. Sapanca'da Mare Gastro, bu geleneği balık suyu ve bebek kalamarla yorumluyor.",
 "body":[
  ("Islama Köfte Nedir, Adı Nereden Gelir?",
   ["Adını servis şeklinden alır: köftenin altına konan ekmek, kemik suyundan hazırlanan biberli ve yağlı bir suyla \"ıslatılır\". Yemek, 1900'lerde Balkanlar'dan gelip Sakarya'ya yerleşen göçmenlerle bölgeye taşındı (%s)."%ext("https://tr.wikipedia.org/wiki/Islama_k%C3%B6fte","Vikipedi"),
    btable(["Bilgi","Ayrıntı"],[
     ["Bölge","Adapazarı, Sakarya"],
     ["Köken","1900'lerde Balkan göçmenleri"],
     ["Coğrafi işaret","\"Adapazarı Islama Köftesi\", 08.01.2013, Türk Patent ve Marka Kurumu"],
     ["Servis","Sıcak; salata, meze ve ayranla"],
    ]),
   ]),
  ("Islama Köftenin Malzemeleri Neler?",
   ["Klasik tarif iki parçadan oluşur: köfte ve ıslatılan ekmek.",
    btable(["Bölüm","Malzemeler"],[
     ["Köfte","Dana kıyma (kaburga ve döş), soğan, mayalı bayat ekmek içi, kimyon, karabiber, pul biber, tuz"],
     ["Islatma","İnce dilimlenmiş bayat ekmek, dana kemik suyu, kırmızı biber, sıvı yağ, tuz"],
    ]),
    "Ekmeğin bayat ve mayalı olması önemli: taze ekmek suyu çektiğinde dağılır, bayat ekmek ise suyu alıp ızgarada hafifçe kızarır. Ekmek suya batırılıp köfteyle birlikte ızgarada çevrilir ve sıcak servis edilir.",
   ]),
  ("Islama Köfte Nasıl Yenir?",
   ["Islama köfte bir \"tabak yemeği\" olarak gelir: altta ıslatılmış ekmek, üstte köfte, yanında közlenmiş biber ve salata. Yanına en çok ayran içilir. Ekmek, köftenin suyunu ve yağını çektiği için tabağın en sevilen kısmıdır; çatalla köfteyle birlikte alınarak yenir.",
    "Bölgede ıslama köfte genellikle esnaf lokantalarında öğle yemeği olarak yenir. Sapanca merkezde 1976'dan beri hizmet veren Eker Lokantası, ıslama köftesiyle bilinen adreslerden biri (%s)."%ext("https://yemek.com/sapanca-mekanlari/","yemek.com"),
   ]),
  ("Mare Gastro'da Islama Geleneği Nasıl Yorumlanıyor?",
   ["Yönetici Şef Doğan Anapa, ıslama tekniğini denizle buluşturdu: <strong>Mare Spesiyal Islama Kalamar</strong>'da ekmek kemik suyu yerine balık suyuyla ıslatılıyor, üzerine üç adet ızgara bebek kalamar, naneli hardallı sos ve küp domates geliyor. Tabak menüde Ara Sıcaklar bölümünde ve 3'lü Deniz Mahsülü Lezzeti tabağının da parçası.",
    btable(["","Klasik ıslama köfte","Mare Spesiyal Islama Kalamar"],[
     ["Ana malzeme","Dana kıyma köfte","3 adet ızgara bebek kalamar"],
     ["Islatma suyu","Dana kemik suyu, kırmızı biber","Balık suyu"],
     ["Sos","Biberli et suyu","Naneli hardallı sos, küp domates"],
     ["Nerede yenir?","Adapazarı ve Sapanca'daki lokantalar","Mare Gastro, Sapanca (ara sıcak)"],
    ]),
    "Tabağın hazırlanışını şefin kendi anlatımıyla izleyebilirsiniz:",
    bvid("YAbVQG4u7LI","Balık suyuyla ıslatılmış ekmek ve bebek kalamar"),
   ]),
  ("Islama Köftenin Yanında Ne İçilir?",
   ["Geleneksel eşlikçi ayran. Islama kalamarın ise daha ferah bir eşleşmesi var: beyaz şarap ya da rakı. Naneli hardallı sos ve domatesin asiditesi, rakının anasonlu tadıyla iyi uyum sağlıyor. Rakı sofrasında hangi mezelerin yanında yer alabileceğini %s anlattık."%L(post_url("sapanca-meze-cesitleri"),"meze rehberimizde"),
   ]),
  ("Sapanca'da Islama Nerede Yenir?",
   ["Klasik ıslama köfte için Adapazarı ve Sapanca'daki esnaf lokantaları; denizden gelen yorumu için gölün hemen yanında, Didi Otel bahçesindeki Mare Gastro. Bölgenin diğer yerel tatlarını %s, şefin diğer imza tabaklarını %s okuyabilirsiniz. Mare Gastro Salı'dan Pazar'a 09:00–00:00 arası açık; masanızı %s ayırabilirsiniz."%(L(post_url("sapancada-ne-yenir"),"Sapanca'da ne yenir yazımızda"),L(post_url("mare-gastro-imza-tabaklar-nasil-hazirlaniyor"),"imza tabaklar yazımızda"),L(REZ,"rezervasyon formundan")),
   ]),
 ],
 "faq":[
  ("Islama köfte nedir?","Bayat ekmeğin acı biberli et suyuyla ıslatılıp ızgara köfteyle birlikte sıcak servis edildiği bir Adapazarı yemeğidir."),
  ("Islama köfte hangi şehrin yemeği?","Sakarya'nın Adapazarı ilçesinin. \"Adapazarı Islama Köftesi\" 8 Ocak 2013'te coğrafi işaret olarak tescil edildi."),
  ("Islama köfteye neden ıslama denir?","Köftenin altındaki ekmek, kemik suyundan hazırlanan biberli ve yağlı bir suyla ıslatıldığı için."),
  ("Islama köftenin yanında ne içilir?","Geleneksel olarak ayran. Salata ve közlenmiş biberle servis edilir."),
  ("Islama kalamar nedir?","Mare Gastro'nun ıslama geleneğinden ilham alan tabağı: balık suyuyla ıslatılmış ekmek üzerinde üç adet ızgara bebek kalamar, naneli hardallı sos ve küp domates."),
  ("Sapanca'da ıslama köfte nerede yenir?","Sapanca merkezdeki esnaf lokantalarında; örneğin 1976'dan beri hizmet veren Eker Lokantası ıslama köftesiyle biliniyor. Deniz yorumu için Mare Gastro'daki Islama Kalamar denenebilir."),
 ],
 "rel":["sapancada-ne-yenir","mare-gastro-imza-tabaklar-nasil-hazirlaniyor","sapanca-meze-cesitleri"],
},
# ───────────────────────────────────────── 6
{
 "slug":"sapanca-et-restorani",
 "cat":"luks","date":"2026-11-16","read":"8 dk",
 "videos":["Asn8FZ0nFX0","enOAIZfhK3s"],
 "img":"mare-k-ic-salon-gece-tas-duvar.jpg","alt":"Mare Gastro kapalı salonu akşam, taş duvar ve sıcak ışık — Sapanca et restoranı",
 "h1":"Sapanca'da <em>Et Restoranı</em>: Kuzu, Bonfile ve Şef Tabakları",
 "title":"Sapanca Et Restoranı: Kuzu, Bonfile ve Şef Tabakları",
 "desc":"Sapanca'da et nerede yenir? Bonfile, kuzu pirzola, keşkekli incik ve kokoreç; pişirme dereceleri ve içki eşleşmesiyle Mare Gastro'nun et tabakları.",
 "kw":"sapanca et restoranı, sapanca et lokantası, sapanca kuzu pirzola, sapanca bonfile, sapanca steak, sapanca kuzu incik, sapanca et mekanları",
 "lead":"<strong>Kısa cevap:</strong> Sapanca'da et ağırlıklı, şef yorumlu bir akşam için Didi Otel bahçesindeki Mare Gastro'da Biber Kremalı Bonfile (200 gr), Kuzu Pirzola, keşkek yatağında yavaş pişmiş İncik Rüyası ve Kuzu Kokoreç var. Menü balık ağırlıklı bir Ege-Akdeniz menüsü olsa da 11 ana yemeğin dördü kırmızı et ve sakatat tabağı (Kasım 2026).",
 "body":[
  ("Sapanca'da Et Restoranı Seçerken Nelere Bakılmalı?",
   ["Sapanca'da ızgara ve kebap ağırlıklı lokantalardan otel restoranlarına kadar et yenebilecek pek çok yer var. Bir et akşamını iyi yapan şeyler ise mekandan bağımsız: doğru kesim, istenen pişirme derecesinin tutturulması, ete eşlik eden garnitür ve sos, ve içki listesi.",
    btable(["Kriter","Neden önemli?","Mare Gastro'da"],[
     ["Kesim ve gramaj","Ne yediğinizi bilmek","Bonfile 200 gr; yaprak ciğer 200 gr"],
     ["Pişirme","Etin dokusu","Bonfile ve pirzola isteğe göre; incik fırında yavaş pişer"],
     ["Garnitür","Tabağın dengesi","Patlıcan beğendi, keşkek, kibrit patates, köz kıl biber"],
     ["Sos","Etin tamamlayıcısı","Karabiber kremalı sos, şefin et suyu, nane yağı"],
     ["İçki","Eşleşme","Kırmızı şarap, rakı; 32 şarap seçeneği"],
    ]),
   ]),
  ("Mare Gastro'nun Et Tabakları Neler?",
   ["10 Kasım 2026 tarihli menüdeki et ve sakatat tabakları, menüdeki açıklamalarıyla:",
    btable(["Tabak","Bölüm","İçerik"],[
     ["Biber Kremalı Bonfile","Ana yemek","200 gr dana bonfile, karabiber kremalı özel sos, kibrit patates"],
     ["Kuzu Pirzola","Ana yemek","Patlıcan beğendi, kibrit patates, kıl biber"],
     ["İncik Rüyası","Ana yemek","Keşkek yatağında yavaş pişmiş incik, nane yağı"],
     ["Kuzu Kokoreç","Ana yemek","Armutlu çoban salata, taze lavaş, köz kıl biber"],
     ["Yaprak Ciğer","Ara sıcak","200 gr yaprak ciğer"],
     ["Dana Carpaccio","Başlangıç","Roka, parmesan, nar ekşisi, kapari"],
     ["Didi Cheeseburger / Hamburger","Atıştırmalık","Gün içi seçenek"],
    ]),
    igfig("kuzu-pirzola-2026.webp","Mare Gastro'da kuzu pirzola, patlıcan beğendi ve kıl biber","Şef Doğan Anapa'nın sunumuyla Kuzu Pirzola",IGP["pirzola"]),
   ]),
  ("Keşkek Yatağında İncik: Üç Saatlik Bir Tabak",
   ["Menünün en sabır isteyen tabağı İncik Rüyası. Kuzu incik 180 derece fırında yaklaşık üç saat pişiyor; keşkek yatağının üzerine şefin kendi et suyu ve nane yağıyla geliyor. Keşkek geleneği 2011'de UNESCO somut olmayan kültürel miras listesine alındı (%s); Sakarya ve çevresinde de çok seviliyor."%ext("https://ich.unesco.org/en/RL/ceremonial-keskek-tradition-00388","UNESCO") + "",
    bvid("Asn8FZ0nFX0","Şef Doğan Anapa kuzu incik ve keşkeği anlatıyor"),
   ]),
  ("Pişirme Dereceleri: Nasıl İstemeli?",
   ["Bonfile ve pirzola siparişinde garson pişirme derecesini sorar. Aşağıdaki iç sıcaklıklar mutfaklarda yaygın kullanılan yaklaşık değerlerdir; dinlenme sırasında et birkaç derece daha ısınır.",
    btable(["Derece","İç görünüm","Yaklaşık iç sıcaklık"],[
     ["Az pişmiş (rare)","Ortası kırmızı, serin","50–52 °C"],
     ["Orta az (medium rare)","Ortası pembe-kırmızı, ılık","55–57 °C"],
     ["Orta (medium)","Ortası pembe","60–63 °C"],
     ["Orta iyi (medium well)","Hafif pembe iz","65–68 °C"],
     ["İyi pişmiş (well done)","Pembe yok","70 °C ve üzeri"],
    ]),
    "Kuzu pirzola genellikle orta pişmiş olarak tercih edilir; bonfilede orta az, etin suyunu en iyi koruyan derecedir. Hamile misafirler için iyi pişmiş tercih edilmesi önerilir.",
   ]),
  ("Kuzu Kokoreç: Sakatatın Rafine Hali",
   ["Kokoreç Mare Gastro'da sokak lezzeti olarak değil, bir ana yemek olarak geliyor: armutlu çoban salata, taze lavaş ve köz kıl biberle. Şefin karpuz salatası yatağında sunduğu yaz versiyonunu aşağıda izleyebilirsiniz; menü mevsime göre değiştiği için garnitür bugün farklı.",
    bvid("enOAIZfhK3s","Şef Doğan Anapa karpuz salatası yatağında kuzu kokoreç"),
   ]),
  ("Etin Yanında Ne İçilir?",
   ["Bonfile ve pirzolada kırmızı şarap ilk tercih; Mare Gastro'nun listesinde Pendore Öküzgözü ve Kavaklıdere 1929 Cabernet gibi yerli kırmızılar var. Kokoreç ve ciğer ise rakıyla daha iyi anlaşıyor. Tüm içki listesi %s."%L(post_url("sapanca-alkollu-restoran"),"alkollü restoran yazımızda"),
   ]),
  ("Sapanca'da Et Yemek İçin Neden Mare Gastro?",
   ["Didi Otel'in bahçesinde, Sapanca Gölü'nün hemen yanında; Salı'dan Pazar'a 00:00'a kadar açık, otopark ücretsiz, vale var. Et ve balık sevenlerin aynı masada buluşabildiği bir menü: bir kişi bonfile, diğeri kaya levreği söyleyebiliyor. Balık tarafı için %s, güncel menü için %s."%(L(post_url("sapanca-deniz-urunleri"),"deniz ürünleri yazımıza"),L(MENU,"dijital menüye")),
   ]),
 ],
 "faq":[
  ("Sapanca'da et restoranı var mı?","Evet. Sapanca'da ızgara ve kebap ağırlıklı lokantaların yanında, şef yorumlu et tabakları için Didi Otel bahçesindeki Mare Gastro'da bonfile, kuzu pirzola, keşkekli incik ve kuzu kokoreç bulunuyor."),
  ("Mare Gastro'da bonfile kaç gram?","Biber Kremalı Bonfile 200 gr dana bonfile olarak, karabiber kremalı sos ve kibrit patatesle servis ediliyor."),
  ("Kuzu pirzola nasıl servis ediliyor?","Patlıcan beğendi, kibrit patates ve kıl biberle."),
  ("İncik Rüyası nedir?","Keşkek yatağında yavaş pişmiş kuzu incik; şefin et suyu ve nane yağıyla servis edilir."),
  ("Bonfile hangi pişirme derecesinde istenmeli?","Damak zevkine göre; etin suyunu en iyi koruyan derece genellikle orta az (medium rare) kabul edilir. Garson siparişte tercihinizi sorar."),
  ("Etin yanında hangi şarap gider?","Bonfile ve kuzu pirzolada kırmızı şarap, kokoreç ve ciğerde rakı iyi eşleşir."),
 ],
 "rel":["sapanca-deniz-urunleri","sapanca-alkollu-restoran","sapanca-aksam-yemegi-rehberi"],
},
# ───────────────────────────────────────── 7
# 2026-11-16 (2. tur, kullanıcı doğrulaması): Mare Gastro'da çocuklu misafirler yalnızca 15:00'e kadar (kahvaltı saatleri)
# ağırlanıyor; 15:00 sonrası çocuk kabul edilmiyor. Bu yüzden "çocuklu aile restoranı" yazısı gündüz/kahvaltı odaklı
# olarak yeniden hedeflendi (slug yayımlanmadan önce değişti: sapanca-cocuklu-aile-restorani → sapanca-cocukla-kahvalti).
{
 "slug":"sapanca-cocukla-kahvalti",
 "cat":"kahvalti","date":"2026-11-16","read":"7 dk",
 "img":"mare-k-gun-isigi-kahvalti-havuz-manzara.jpg","alt":"Gün ışığında havuz manzaralı kahvaltı masası — Mare Gastro, Sapanca'da çocukla kahvaltı",
 "h1":"Sapanca'da <em>Çocukla Kahvaltı</em>: Aileler İçin Gündüz Rehberi",
 "title":"Sapanca'da Çocukla Kahvaltı: Aileler İçin Gündüz Rehberi",
 "desc":"Sapanca'da çocukla nerede kahvaltı yapılır? Mare Gastro'da çocuklu misafirler 15:00'e kadar ağırlanıyor: serpme kahvaltı, çocuk menüsü, bahçe, ücretsiz otopark.",
 "kw":"sapanca çocukla kahvaltı, sapanca aile kahvaltısı, sapanca çocuklu aile restoran, sapanca çocukla gidilecek yerler yemek, sapanca kahvaltı çocuk menüsü, didi otel kahvaltı",
 "lead":"<strong>Kısa cevap:</strong> Mare Gastro'da çocuklu misafirler 15:00'e kadar, yani kahvaltı ve öğle saatlerinde ağırlanıyor; 15:00'ten sonra restoran yalnızca yetişkin misafirlere hizmet veriyor. Çocukla Sapanca'ya gelen aileler için en doğru plan, Salı–Pazar 09:00'da başlayan kahvaltı: serpme kahvaltı, Brioche Benedict, çocuklar için Izgara Köfte ve atıştırmalıklar, açık bahçe ve ücretsiz otopark.",
 "body":[
  ("Mare Gastro'ya Çocukla Hangi Saatlerde Gidilir?",
   ["Saat kuralı net: çocuklu aileler 09:00–15:00 arasında ağırlanıyor. 15:00'ten sonra restoran yalnızca yetişkin misafirlere hizmet veriyor; bu yüzden çocuklu bir akşam yemeği planı Mare Gastro için uygun değil. Planı baştan doğru kurmak, kapıda hayal kırıklığı yaşamamanın en kolay yolu.",
    btable(["Saat","Çocuklu misafir","Ne var?"],[
     ["09:00–11:30","Evet","Kahvaltı: serpme kahvaltı, Brioche Benedict"],
     ["11:30–15:00","Evet","Gün içi menü, çocuk menüsü, atıştırmalıklar"],
     ["15:00 sonrası","Hayır (yalnızca yetişkin)","Akşam menüsü; mutfakta son sipariş 23:00, kapanış 00:00"],
     ["Pazartesi","—","Kapalı"],
    ]),
    "Rezervasyon yaparken çocuklu geleceğinizi ve saatinizi notta belirtin; masa buna göre gün ışığında, bahçeye yakın ayarlanır.",
   ]),
  ("Çocukla Kahvaltıda Masada Neler Var?",
   ["Kahvaltı menüsünün omurgası serpme kahvaltı. 10 Kasım 2026 tarihli menüye göre içinde siyah ve ızgara yeşil zeytin, tarçınlı elma ve çilek reçeli, acuka, çiçek balı, kaymak, tereyağı, domates soslu patlıcan biber kızartması, Ezine peyniri, taze kaşar, çeçil peyniri, söğüş tabağı, gözleme, pişi, patates kızartması, sahanda sucuk, omlet ya da menemen, muska böreği, güveçte eritme peynir, mevsim meyvesi ve çay var. Çocukların çoğunun sevdiği pişi, gözleme, patates ve omlet zaten sofranın parçası.",
    btable(["Kim için?","Menüden seçenek (Kasım 2026)"],[
     ["Bütün aile","Serpme Kahvaltı (paylaşımlık)"],
     ["Hafif bir kahvaltı","Brioche Benedict: poşe yumurta, füme et, sote kuşkonmaz, hollandaise"],
     ["Çocuklar (yalnızca 15:00'e kadar)","Izgara Köfte (çocuk menüsü): patates kızartması, köz biber; acı sos istenmezse belirtin"],
     ["Ara öğün","Hamburger, Didi Cheeseburger, karışık tost, patates tava"],
     ["Tatlı ve içecek","Meyve tabağı; milkshake, frozen, meyve kokteyli"],
    ]),
    igfig("mare-k-gun-isigi-kahvalti-sofrasi.jpg","Mare Gastro'da gün ışığında kurulmuş kahvaltı sofrası","Gün ışığında kahvaltı; Mare Gastro sabah 09:00'da açılıyor",IGP["kahvalti"],portrait=True,label="Instagram'da izle"),
    "Tüm menü ve güncel fiyatlar %s."%L(MENU,"dijital menüde"),
   ]),
  ("Didi Otel'de Kalan Aileler İçin Kahvaltı Nasıl?",
   ["Didi Otel'de konaklayan misafirlere kahvaltı, aynı bahçedeki Mare Gastro'da <strong>tabak kahvaltı</strong> olarak servis ediliyor. Serpme kahvaltı isteyen otel misafirleri bunu ek ücretle seçebiliyor; güncel fiyat dijital menüde. Çocuklu aileler için bu, sabahı otelden çıkmadan, bahçede başlatmak demek. Konaklama tarafını %s anlattı."%ext("https://www.sapancadidiotel.com/blog/ailecek-sapanca-tatili/","Didi Otel'in ailecek Sapanca tatili rehberi"),
   ]),
  ("Çocukla Kahvaltı İçin En İyi Saat Hangisi?",
   [btable(["Saat","Neden?"],[
     ["09:00–10:00","Restoran en sakin hâlinde; çocuklar dinç"],
     ["10:00–12:00","Hafta sonu en yoğun saatler; rezervasyon önerilir"],
     ["12:00–14:00","Geç kahvaltı ya da öğle; 15:00'e kadar masadan kalkılacak şekilde planlayın"],
    ]),
    "Hafta sonu kahvaltısı Sapanca'da en çok talep gören öğün; Cumartesi ve Pazar için birkaç gün önceden %s yazmak sabahı rahatlatıyor."%L(REZ,"rezervasyon formuna"),
   ]),
  ("Yaşa Göre Pratik Öneriler",
   [btable(["Yaş","Öneri"],[
     ["0–2","Bebek arabası için bahçe daha rahat; mama ve bezi yanınızda getirin"],
     ["3–6","Pişi, gözleme, omlet ya da patates; beklerken bir boyama kitabı işe yarar"],
     ["7–12","Serpme kahvaltıdan kendi tabağı ya da Izgara Köfte"],
     ["13+","Yetişkin menüsünden Brioche Benedict ya da paylaşımlı serpme"],
    ]),
   ]),
  ("Çocukla Kahvaltıya Giderken Yanınıza Alın",
   [ul([
     "Islak mendil, yedek kıyafet ve önlük",
     "Çocuğun alıştığı kaşık ve bardak",
     "Sessiz bir oyuncak ya da kitap",
     "Sabah serinliği için ince bir hırka; göl çevresinde sabahlar serin olabiliyor",
    ]),
   ]),
  ("Güvenlik: Havuz Alanına Dikkat",
   ["Bahçede Didi Otel'in havuzu var; küçük çocukları her zaman gözetiminizde tutun. Masalar arasında koşmamak ve sesli videoları kulaklıkla izletmek, hem sizin hem yan masaların sabahını rahatlatıyor. Çocuk sıkıldığında bahçede kısa bir yürüyüş çoğu zaman yeterli.",
   ]),
  ("Çocukla Akşam Yemeği İçin Ne Yapmalı?",
   ["Mare Gastro'da akşamlar (15:00 sonrası) yetişkinlere ayrıldığı için çocuklu bir akşam yemeği için Sapanca'daki aile odaklı restoranlara bakmak gerekiyor. Bölgede geniş bahçesi ve çocuk oyun alanıyla bilinen adresler var; örneğin Green Blue bu özellikleriyle öne çıkıyor. Karşılaştırmayı %s yaptık; çocuk kurallarını gitmeden önce her mekandan teyit edin."%L(post_url("sapancanin-en-iyi-restorani"),"Sapanca'nın en iyi restoranları yazımızda"),
    "Çocuğun doğum gününü Mare Gastro'da kutlamak istiyorsanız kutlamayı gündüze, 15:00'ten önceye planlayın. Pasta dijital menünün Ekstralar bölümünde ayrı bir kalem; süsleme ve diğer organizasyon detayları restoranla iletişime geçip konuşuluyor.",
   ]),
  ("Ailece Sapanca'da Bir Gün: Örnek Plan",
   [btable(["Saat","Plan"],[
     ["09:30","Mare Gastro'da kahvaltı (otel misafirlerine tabak kahvaltı)"],
     ["11:00–14:00","Göl çevresinde gezinti; Sapanca'daki aile aktiviteleri için Didi Otel'in rehberine bakın"],
     ["14:00","Mare Gastro'da hafif bir öğle ya da atıştırmalık (15:00'e kadar)"],
     ["Akşam","Çocukla akşam yemeği için aile odaklı bir restoran"],
    ]),
   ]),
  ("Aileler İçin Hızlı Bilgiler",
   [ul([
     "<strong>Çocuklu misafirler:</strong> Salı–Pazar 09:00–15:00; 15:00 sonrası yalnızca yetişkin",
     "<strong>Adres:</strong> %s"%ADRES,
     "<strong>Kahvaltı:</strong> Serpme kahvaltı ve Brioche Benedict; Didi Otel misafirlerine tabak kahvaltı, serpme ek ücretle",
     "<strong>Çocuk menüsü:</strong> Izgara Köfte (yalnızca gündüz)",
     "<strong>Otopark:</strong> Ücretsiz, vale var",
     "<strong>Rezervasyon:</strong> %s; çocuklu geleceğinizi not alanına yazın"%L(REZ,"online form"),
    ]),
   ]),
 ],
 "faq":[
  ("Mare Gastro'ya çocukla gidilebilir mi?","Evet, 15:00'e kadar. Çocuklu misafirler kahvaltı ve öğle saatlerinde (Salı–Pazar 09:00–15:00) ağırlanıyor."),
  ("Mare Gastro'da 15:00'ten sonra çocuk kabul ediliyor mu?","Hayır. 15:00'ten sonra restoran yalnızca yetişkin misafirlere hizmet veriyor."),
  ("Mare Gastro'da çocuk menüsü var mı?","Evet, gündüz saatlerinde. Kasım 2026 itibarıyla çocuk menüsünde Izgara Köfte var; ayrıca hamburger, tost ve patates tava gibi atıştırmalıklar bulunuyor."),
  ("Didi Otel misafirlerine kahvaltı nerede veriliyor?","Didi Otel'de konaklayan misafirlere kahvaltı Mare Gastro'da tabak kahvaltı olarak servis ediliyor; serpme kahvaltı ek ücretle seçilebiliyor."),
  ("Mare Gastro'da kahvaltı kaçta başlıyor?","Salı'dan Pazar'a 09:00'da; Pazartesi kapalı."),
  ("Sapanca'da çocukla akşam yemeği nerede yenir?","Mare Gastro akşamları yetişkinlere hizmet verdiği için aile odaklı, çocuk oyun alanlı restoranlara bakın; örneğin Green Blue geniş bahçesiyle biliniyor. Çocuk kurallarını mekandan teyit edin."),
  ("Çocuğumun doğum gününü Mare Gastro'da kutlayabilir miyim?","Gündüz, 15:00'ten önce kutlayabilirsiniz. Pasta dijital menünün Ekstralar bölümünde; süsleme ve organizasyon detaylarını restoranla iletişime geçip konuşun."),
 ],
 "rel":["sapanca-gol-manzarali-kahvalti","didi-otel-restoran","sapancanin-en-iyi-restorani"],
},
# ───────────────────────────────────────── 8
{
 "slug":"kirkpinar-restoranlari",
 "cat":"rehber","date":"2026-11-16","read":"7 dk",
 "img":"mare-k-tente-giris.jpg","alt":"Kırkpınar'da Mare Gastro girişindeki lacivert MARE tentesi",
 "h1":"Kırkpınar'da Nerede <em>Yemek Yenir</em>? Sapanca Restoran Rehberi",
 "title":"Kırkpınar'da Nerede Yemek Yenir? Sapanca Rehberi",
 "desc":"Sapanca Kırkpınar'da nerede yemek yenir? Sahil yolu kafe-restoranları, kahvaltı yerleri, otel restoranları; akşam yemeği için Mare Gastro.",
 "kw":"kırkpınar restoran, kırkpınar sapanca restoranlar, kırkpınar'da nerede yemek yenir, kırkpınar kahvaltı, kırkpınar akşam yemeği, kırkpınar alkollü mekanlar, sapanca kırkpınar",
 "lead":"<strong>Kısa cevap:</strong> Kırkpınar, Sapanca Gölü'nün güney kıyısında, ilçenin restoran ve otellerinin en yoğun olduğu bölge. Melih Kibar Sahil Yolu boyunca kahvaltı ağırlıklı kafe-restoranlar, Tepebaşı tarafında otel restoranları yer alıyor. Akşam yemeği ve fine dining için Kırkpınar Soğuksu'daki Didi Otel bahçesinde Mare Gastro, Salı–Pazar 00:00'a kadar açık.",
 "body":[
  ("Kırkpınar Neresi?",
   ["Kırkpınar, Sapanca ilçesinin gölün güney kıyısına yaslanan bölgesi; Kırkpınar Soğuksu ve Kırkpınar Tepebaşı mahallelerini kapsıyor. Sahil boyunca uzanan Melih Kibar Sahil Yolu, bölgenin kafe ve restoranlarının toplandığı aks. Konaklama tarafını kardeş işletmemiz %s anlattı; bu yazı yemek seçeneklerine odaklanıyor."%ext("https://www.sapancadidiotel.com/blog/kirkpinar-sapanca-konaklama/","Didi Otel'in Kırkpınar konaklama rehberinde"),
   ]),
  ("Kırkpınar'da Hangi Restoranlar Var?",
   ["Aşağıdaki liste, bölgedeki yayınlarda öne çıkan adreslerden derlendi. Açıklamalar kaynakların kendi ifadelerine dayanıyor; çalışma saati ve menü değişebildiği için gitmeden önce mekanla teyit edin.",
    btable(["Mekan","Konum (kaynağa göre)","Ne için biliniyor?"],[
     ["Mare Gastro","Kırkpınar Soğuksu, İstasyon 3 Cad. No:55 (Didi Otel bahçesi)","Ege-Akdeniz fine dining, akşam yemeği; Salı–Pazar 09:00–00:00"],
     ["Tepedeki Çimenlik","Kırkpınar Soğuksu, Melih Kibar Sahil Yolu Cd. No:56","Yeşil alanda göl manzarası, günün her saatine menü"],
     ["Kırkpınar Nostalji Cafe & Restaurant","Kırkpınar Soğuksu, Melih Kibar Sahil Yolu Cd.","Sahilde konum, yerli ve yabancı ziyaretçilerin uğrak yeri"],
     ["Maja Kırkpınar","Kırkpınar Soğuksu, Melih Kibar Sahil Yolu Cd. No:2","Göl kenarında yeşil alan; kahvaltı, öğle ve akşam"],
     ["Lezzet Bahçesi","Kırkpınar Soğuksu, Bağdat Cd. No:96","Gün boyu kahvaltı, el yapımı makarna, mantı"],
    ]),
    "Kaynak: %s (Nisan 2024) ve Mare Gastro'nun kendi bilgileri. Liste bir sıralama değildir."%ext("https://yemek.com/sapanca-mekanlari/","yemek.com, \"Sapanca'daki En İyi 10 Restoran\""),
   ]),
  ("Kırkpınar'da Kahvaltı mı, Akşam Yemeği mi?",
   ["Kırkpınar'ın sahil şeridi en çok hafta sonu kahvaltısıyla biliniyor; sabah saatlerinde sahil yolu kalabalıklaşıyor. Akşam ise seçenekler daralıyor: kahvaltı ağırlıklı işletmelerin bir kısmı erken kapanıyor, akşam yemeği daha çok otel restoranlarında ve geç saate kadar açık mekanlarda yeniyor.",
    btable(["Öğün","Kırkpınar'da genel durum","Mare Gastro'da"],[
     ["Kahvaltı","En yoğun öğün; çok sayıda seçenek","Serpme kahvaltı ve Brioche Benedict, 09:00'dan itibaren"],
     ["Öğle","Kafe-restoranlar, hafif menüler","À la carte menü, salatalar, atıştırmalıklar"],
     ["Akşam","Daha az seçenek; otel restoranları","Başlangıç, ara sıcak, ana yemek; rakı, şarap, kokteyl"],
     ["Gece","Sınırlı","00:00'a kadar açık, son sipariş 23:00 (Pazartesi kapalı)"],
    ]),
   ]),
  ("Kırkpınar'da Alkollü Mekan Var mı?",
   ["Evet; bölgedeki bazı restoran ve otel restoranları alkollü servis yapıyor. Mare Gastro'da 31 rakı, 32 şarap, 4 şampanya ve köpüklü ile 12 alkollü kokteyl var (Kasım 2026). Diğer mekanlarda alkol servisini önceden sormanızı öneririz. Ayrıntılı liste %s."%L(post_url("sapanca-alkollu-restoran"),"alkollü restoran yazımızda"),
   ]),
  ("Mare Gastro'ya Kırkpınar'dan Nasıl Gelinir?",
   ["Mare Gastro, Kırkpınar Soğuksu'da İstasyon 3 Caddesi üzerinde, Didi Otel'in bahçesinde ve Sapanca Gölü'nün hemen yanında. Otel ile aynı girişi ve otoparkı paylaşıyor; otopark ücretsiz, vale var.",
    pfig("mare-k-tente-giris.jpg","Mare Gastro girişindeki MARE yazılı lacivert tente","Girişte lacivert MARE tentesi"),
    "Haritada tek tıkla rota için %s bakın."%L(post_url("sapancaya-nasil-gidilir"),"Mare Gastro'ya nasıl gidilir yazımıza"),
   ]),
  ("Kırkpınar'da Akşam Yemeği İçin Mare Gastro'da Ne Yenir?",
   ["Menünün omurgası Ege-Akdeniz: Girit ezme ve humus gibi başlangıçlar, Mare Spesiyal Islama Kalamar ve Ahtapot Güveç gibi ara sıcaklar, Mare Spesiyal Granyöz (kaya levreği), Biber Kremalı Bonfile ve Kuzu Pirzola gibi ana yemekler. Yönetici Şef Doğan Anapa'nın mutfağını %s tanıyabilirsiniz; masanızı %s ayırabilirsiniz."%(L(post_url("sef-dogan-anapa-kimdir"),"şef yazımızda"),L(REZ,"rezervasyon formundan")),
    igfig("mare-k-drone-gece-bahce-2.jpg","Kırkpınar'da Mare Gastro bahçesi gece, yukarıdan","Kırkpınar'da bir akşam: Mare Gastro bahçesi",IGP["aksam"],label="Instagram'da gör"),
   ]),
 ],
 "faq":[
  ("Kırkpınar Sapanca'nın neresinde?","Sapanca Gölü'nün güney kıyısında; Kırkpınar Soğuksu ve Kırkpınar Tepebaşı mahallelerini kapsayan, restoran ve otellerin yoğun olduğu bölge."),
  ("Kırkpınar'da nerede yemek yenir?","Melih Kibar Sahil Yolu boyunca kahvaltı ağırlıklı kafe-restoranlar ve otel restoranları var. Akşam yemeği ve fine dining için Kırkpınar Soğuksu'daki Mare Gastro, Salı–Pazar 00:00'a kadar açık."),
  ("Kırkpınar'da akşam yemeği için açık restoran var mı?","Evet. Mare Gastro, Didi Otel bahçesinde Salı'dan Pazar'a gece yarısına kadar açık."),
  ("Kırkpınar'da alkollü restoran var mı?","Evet. Mare Gastro'da rakı, şarap, şampanya ve kokteyl servisi var; diğer mekanlarda alkol servisini önceden sormanız önerilir."),
  ("Mare Gastro'nun Kırkpınar'daki adresi nedir?","Kırkpınar Soğuksu, İstasyon 3 Cad. No:55, Sapanca/Sakarya; Didi Otel bahçesi."),
 ],
 "rel":["sapancaya-nasil-gidilir","sapanca-aksam-yemegi-rehberi","sapanca-alkollu-restoran"],
},
# ───────────────────────────────────────── 9
{
 "slug":"sapanca-bekarliga-veda-yemegi",
 "cat":"kutlama","date":"2026-11-16","read":"7 dk",
 "img":"mare-k-bahce-kabana-perdeler.jpg","alt":"Mare Gastro bahçesinde beyaz perdeli kabana — Sapanca bekarlığa veda yemeği",
 "h1":"Sapanca'da <em>Bekarlığa Veda</em> Yemeği: Planlama Rehberi",
 "title":"Sapanca'da Bekarlığa Veda Yemeği: Planlama Rehberi",
 "desc":"Sapanca'da bekarlığa veda yemeği nasıl planlanır? Grup masası, süsleme, pasta, kokteyller, saat planı ve konaklama; gölün hemen yanında Mare Gastro.",
 "kw":"sapanca bekarlığa veda, bekarlığa veda yemeği, bekarlığa veda mekanları istanbul'a yakın, sapanca bekarlığa veda partisi, bekarlığa veda restoran, gelin kızlar yemeği",
 "lead":"<strong>Kısa cevap:</strong> Sapanca, İstanbul'a yaklaşık 1,5 saat mesafesiyle bekarlığa veda için şehir dışına çıkmak isteyen gruplara uygun. Mare Gastro'da grup masası, masa süslemesi ve pasta rezervasyonda planlanıyor; menüde 12 alkollü kokteyl var ve çoğu hafta sonu canlı müzik oluyor. Gece aynı bahçedeki Didi Otel'de kalmak dönüş derdini ortadan kaldırıyor.",
 "body":[
  ("Bekarlığa Veda İçin Neden Sapanca?",
   ["İstanbul'da bekarlığa veda çoğu zaman kalabalık bir mekan, trafik ve gece yarısı dönüş planıyla geçiyor. Sapanca ise şehirden çıkmış hissi veren ama yorucu olmayan bir mesafe: yaklaşık 1,5 saatlik yol, gölün hemen yanında bir akşam yemeği ve isteyen için aynı bahçede konaklama.",
    btable(["Kriter","İstanbul'da","Sapanca'da Mare Gastro'da"],[
     ["Ulaşım","Trafik, park sorunu","Yaklaşık 1,5 saat; ücretsiz otopark, vale"],
     ["Ortam","Kalabalık, gürültülü salonlar","Bahçe ya da cam cepheli salon, gölün hemen yanı"],
     ["Kutlama","Mekana göre değişir","Masa süslemesi ve pasta rezervasyonda planlanır"],
     ["Dönüş","Gece yarısı yol","Aynı bahçedeki Didi Otel'de konaklama"],
    ]),
   ]),
  ("Bekarlığa Veda Yemeği Nasıl Planlanır? 6 Adım",
   [ol([
     "<strong>Kişi sayısını netleştirin.</strong> Masa düzeni ve alan seçimi buna göre yapılıyor; 8 kişi ve üzeri gruplar için birkaç gün, hafta sonu için bir-iki hafta önceden yazın.",
     "<strong>Gelini haberdar edip etmeyeceğinize karar verin.</strong> Sürpriz olacaksa rezervasyonu gelinin adına değil, organizatörün adına yapın ve notta belirtin.",
     "<strong>Süsleme ve pastayı rezervasyonda isteyin.</strong> Pasta dijital menünün Ekstralar bölümünde ayrı bir kalem; masa süslemesinin ayrıntıları ekiple netleşiyor.",
     "<strong>Organizasyon detaylarını restoranla konuşun.</strong> Süsleme, aksesuar, müzik ya da sürpriz gibi organizasyon kuralları her etkinlik için ayrı ayrı belirleniyor; planınızı restoranla iletişime geçip önceden konuşun.",
     "<strong>Menüyü paylaşımlı kurun.</strong> Ortaya başlangıçlar ve ara sıcaklar, ana yemek kişiye göre.",
     "<strong>Dönüşü baştan planlayın.</strong> Alkol alınacaksa gece konaklama ya da şoförlü dönüş ayarlayın.",
    ])]),
  ("Masada Ne Yenir, Ne İçilir?",
   ["Bekarlığa veda sofrasında en iyi işleyen düzen, uzun süre paylaşılan küçük tabaklar. Mare Gastro'da sık tercih edilen kurgu: Girit Ezme, Humus, Pancar Borani ve Patates Cipsli Acılı Atom ile başlamak, 3'lü Deniz Mahsülü Lezzeti ile devam etmek, ana yemekte herkesin kendi tercihini yapması.",
    btable(["Kategori","Menüden örnekler (Kasım 2026)"],[
     ["Kokteyller","Kuzu Kulağı Sour, Espresso Martini, Plum Sour, Aperol Energy, Mojito, Margarita"],
     ["Köpüklü","Moët & Chandon, Chandon Rosé, Bottega White Gold, Martini Brut"],
     ["Alkolsüz","Meyve kokteyli, milkshake, frozen ve soğuk içecekler"],
     ["Tatlı","Ormanda Bir Yürüyüş, Çerkes Peynirli Cheesecake; Ekstralar'da pasta"],
    ]),
    bfig("ig-imza-kokteyl.webp","Mare Gastro barında hazırlanan imza kokteyl","Mare Gastro barında bir imza kokteyl"),
    "İçki listesinin tamamı %s."%L(post_url("sapanca-alkollu-restoran"),"alkollü restoran yazımızda"),
   ]),
  ("Akşamın Saat Saat Planı",
   [btable(["Saat","Plan"],[
     ["16:00–17:00","Sapanca'ya varış; konaklayacaksanız Didi Otel'e giriş"],
     ["Gün batımına doğru","Bahçede fotoğraf ve ilk kadeh"],
     ["Akşam yemeği","Başlangıçlar ve ara sıcaklar; ardından ana yemekler"],
     ["Yemek sonu","Pasta ve sürpriz; hafta sonuysa canlı müzik"],
     ["23:00","Mutfakta son sipariş"],
     ["00:00","Restoran kapanışı"],
    ]),
    "Gün batımı saatleri mevsime göre değişiyor; yaklaşık değerleri %s verdik."%L(post_url("sapanca-aksam-yemegi-rehberi"),"Sapanca akşam yemeği rehberimizde"),
   ]),
  ("Bütçe Nasıl Hesaplanır?",
   ["Mare Gastro'da sabit bir bekarlığa veda paketi yok; à la carte menüden sipariş veriliyor. Bütçeyi en çok etkileyen kalemler kişi sayısı, içecekler (özellikle köpüklü şarap ve kokteyller) ve ana yemek seçimi. Güncel fiyatlar %s; grup için tahmini bir plan yapmak isterseniz %s üzerinden ekiple konuşabilirsiniz."%(L(MENU,"dijital menüde"),ext("https://wa.me/905323540888","WhatsApp")),
   ]),
  ("Konaklama: Gecenin Sonunda Nerede Kalınır?",
   ["Grupla şehir dışında yapılan bir bekarlığa vedanın en rahat versiyonu, yemeğin yapıldığı yerde kalmak. Mare Gastro, %s; oda ve konaklama bilgisi için otelle iletişime geçebilir, rezervasyon notunda konaklayacağınızı belirtebilirsiniz."%ext(DIDIW,"Didi Otel'in bahçesinde"),
    "Kalabalık gruplar için diğer ipuçlarını %s, kutlama türlerine göre seçenekleri %s bulabilirsiniz."%(L(post_url("sapanca-toplu-organizasyon-grup-yemegi"),"grup yemeği yazımızda"),L(post_url("sapanca-ozel-gun-kutlama"),"özel gün kutlama rehberimizde")),
   ]),
 ],
 "faq":[
  ("Sapanca'da bekarlığa veda yemeği nerede yapılır?","Gölün hemen yanında, grup masası ve kutlama desteği olan bir restoran için Didi Otel bahçesindeki Mare Gastro uygun; masa süslemesi ve pasta rezervasyonda planlanıyor."),
  ("Mare Gastro'da bekarlığa veda paketi var mı?","Hayır, sabit bir paket yok. À la carte menüden sipariş veriliyor; pasta Ekstralar bölümünde ayrı bir kalem, süsleme talebi rezervasyonda netleşiyor."),
  ("Bekarlığa veda için ne kadar önceden rezervasyon yapılmalı?","8 kişi ve üzeri gruplar için en az birkaç gün, hafta sonu akşamları için bir-iki hafta önceden yazmak önerilir."),
  ("Mare Gastro'da kokteyl var mı?","Evet. Kasım 2026 itibarıyla menüde 12 alkollü kokteyl var; Kuzu Kulağı Sour, Espresso Martini ve Plum Sour bunlardan bazıları."),
  ("Bekarlığa veda için süs veya aksesuar getirebilir miyiz?","Organizasyon kuralları her etkinlik için ayrı belirleniyor; getirmek istediğiniz süs, aksesuar ya da sürprizleri rezervasyondan önce restoranla iletişime geçip konuşun."),
  ("Bekarlığa vedadan sonra Sapanca'da konaklanabilir mi?","Evet. Mare Gastro, Didi Otel'in bahçesinde; konaklama için otelle iletişime geçebilirsiniz."),
 ],
 "rel":["sapanca-kalabalik-arkadas-grubu-dogum-gunu","sapanca-alkollu-restoran","sapanca-toplu-organizasyon-grup-yemegi"],
},
# ───────────────────────────────────────── 10
{
 "slug":"sapanca-mezuniyet-yemegi",
 "cat":"kutlama","date":"2026-11-16","read":"7 dk",
 "img":"mare-k-havuz-sezlong-semsiye.jpg","alt":"Mare Gastro bahçesi gündüz, havuz ve şemsiyeler — Sapanca mezuniyet yemeği",
 "h1":"Sapanca'da <em>Mezuniyet Yemeği</em>: Aileyle Öğle, Arkadaşlarla Akşam",
 "title":"Sapanca'da Mezuniyet Yemeği: Aile ve Arkadaşlarla",
 "desc":"Sapanca'da mezuniyet yemeği nasıl planlanır? Aile öğle yemeği ya da arkadaşlarla akşam; karışık yaş grupları için menü, pasta, fotoğraf ve rezervasyon ipuçları.",
 "kw":"sapanca mezuniyet yemeği, mezuniyet yemeği mekan, mezuniyet kutlaması restoran, sapanca mezuniyet kutlaması, istanbul'a yakın mezuniyet yemeği, diploma kutlaması",
 "lead":"<strong>Kısa cevap:</strong> Mezuniyet yemeği iki şekilde planlanıyor: aileyle bir öğle yemeği, yetişkin arkadaşlarla daha uzun bir akşam. Sapanca'da Mare Gastro her ikisine de uyuyor, tek bir kuralla: çocuklu misafirler 15:00'e kadar ağırlanıyor, akşamlar yetişkinlere ayrılıyor. Restoran 09:00–00:00 arası açık (mutfakta son sipariş 23:00); pasta ve masa süslemesi rezervasyonda, organizasyon detayları restoranla konuşularak planlanıyor.",
 "body":[
  ("Mezuniyet Yemeği Aileyle mi, Arkadaşlarla mı?",
   ["Mezuniyet sofrası, kiminle kutlandığına göre tamamen farklı bir plan ister. Aile yemeğinde büyükanneden küçük kardeşe geniş bir yaş aralığı var; arkadaş yemeğinde ise akşam uzar, müzik ve içki öne çıkar. Masada çocuk varsa Mare Gastro'da yemeği 15:00'ten önce bitecek şekilde öğlene planlayın.",
    btable(["","Aile yemeği","Arkadaşlarla kutlama"],[
     ["En uygun saat","Öğle (çocuklu aileler 15:00'e kadar); yalnız yetişkinler için akşam","20:00 sonrası; son sipariş 23:00"],
     ["Alan","Gün ışığında bahçe ya da sakin salon","Bahçe; hafta sonuysa canlı müzik"],
     ["Menü","Karışık yaşlar: gündüz çocuk menüsü, vejetaryen tabaklar","Paylaşımlık başlangıçlar, kokteyller"],
     ["Kutlama anı","Pasta, aile fotoğrafı","Pasta, kadeh kaldırma"],
    ]),
   ]),
  ("Karışık Yaş Grupları İçin Menü Nasıl Kurulur?",
   ["Aile mezuniyet yemeklerinde masada farklı damaklar buluşuyor. Mare Gastro'nun menüsü bu çeşitliliği karşılayacak genişlikte (10 Kasım 2026): 13 başlangıç, 3 salata, 8 ara sıcak, 11 ana yemek ve 5 tatlı.",
    ul([
     "<strong>Çocuklar (yalnızca 15:00'e kadar):</strong> Izgara Köfte (çocuk menüsü), hamburger, patates tava",
     "<strong>Büyükler:</strong> Fırında Kremalı Levrek, İncik Rüyası, zeytinyağlı enginar",
     "<strong>Vejetaryenler:</strong> Humus, Pancar Borani, patlıcan biber kızartması, salatalar",
     "<strong>Et sevenler:</strong> Biber Kremalı Bonfile, Kuzu Pirzola",
     "<strong>Herkes için tatlı:</strong> Ormanda Bir Yürüyüş, Mare Şekerpare, meyve tabağı",
    ]),
    "Güncel tabaklar ve fiyatlar %s."%L(MENU,"dijital menüde"),
    igfig("mare-k-meze-sofrasi-havuz.jpg","Havuz kenarında paylaşımlık mezelerle kurulmuş masa","Ortaya söylenen başlangıçlar, kalabalık sofraların en kolay çözümü",IGP["meze"],portrait=True,label="Instagram'da gör"),
   ]),
  ("Pasta, Süsleme ve Sürpriz",
   ["Mezuniyet pastası ve masa süslemesi rezervasyon sırasında planlanıyor; pasta dijital menünün Ekstralar bölümünde ayrı bir kalem. Pastanın üzerine yazılacak notu, okul ya da bölüm rengindeki süsleme isteğini ve sürpriz olup olmadığını rezervasyon notunda belirtmeniz yeterli.",
   ]),
  ("Mezuniyet Fotoğrafı İçin En İyi Saat Ne Zaman?",
   ["Mezuniyet sezonu genellikle Haziran ve Temmuz'a denk geliyor; bu aylarda Sapanca'da gün batımı yaklaşık 20:15–20:35 arasında. Bahçede aile fotoğrafı için gün batımından önceki bir saat en yumuşak ışığı veriyor. Ardından akşam yemeğine geçmek, hem fotoğrafı hem sofrayı rahat bırakıyor.",
    btable(["Plan","Önerilen saat (Haziran–Temmuz)"],[
     ["Aile öğle yemeği","12:30–14:30"],
     ["Fotoğraf + akşam yemeği","19:15'te varış, 20:00 civarı yemek"],
     ["Arkadaşlarla gece","20:30 sonrası; son sipariş 23:00, kapanış 00:00"],
    ]),
   ]),
  ("Rezervasyon ve Grup Planlaması",
   [ol([
     "Kişi sayısını ve tarihi %s girin; mezuniyet sezonunda hafta sonu için bir-iki hafta önceden yazın."%L(REZ,"rezervasyon formuna"),
     "Notta mezuniyeti, pasta ve süsleme isteğini ve alerji bilgisini belirtin; organizasyon detaylarını restoranla iletişime geçip konuşun. Masada çocuk varsa yemeği 15:00'ten önceye planlayın.",
     "Kalabalık ailelerde araç sayısını azaltmayı düşünün; otopark ücretsiz ve vale var.",
     "Uzaktan gelen aile üyeleri için aynı bahçedeki %s konaklama seçeneğini değerlendirin."%ext(DIDIW,"Didi Otel'de"),
    ])]),
  ("Sapanca'da Mezuniyet Yemeği İçin Neden Mare Gastro?",
   ["Didi Otel'in bahçesinde, Sapanca Gölü'nün hemen yanında; İstanbul'a araçla yaklaşık 1,5 saat. Salı'dan Pazar'a 09:00–00:00 arası açık olması, aynı gün hem aile öğle yemeğini hem arkadaş akşamını aynı yerde yapmaya imkân veriyor. Çocuklu aileler için ayrıntılı notları %s, doğum günü gibi diğer kutlamaları %s bulabilirsiniz."%(L(post_url("sapanca-cocukla-kahvalti"),"çocukla kahvaltı rehberimizde"),L(post_url("sapanca-ozel-gun-kutlama"),"özel gün kutlama rehberimizde")),
   ]),
 ],
 "faq":[
  ("Sapanca'da mezuniyet yemeği nerede yapılır?","Aile ve arkadaş kutlamalarına uyan, geniş menülü bir restoran için Didi Otel bahçesindeki Mare Gastro uygun; pasta ve masa süslemesi rezervasyonda planlanıyor."),
  ("Mezuniyet yemeği için hangi saat uygun?","Çocuklu aile yemeği için öğle saatleri (Mare Gastro'da çocuklar 15:00'e kadar ağırlanıyor), yetişkin arkadaşlarla kutlama için 20:00 sonrası uygun. Mutfakta son sipariş 23:00, kapanış 00:00."),
  ("Mare Gastro'da mezuniyet pastası hazırlanıyor mu?","Pasta dijital menünün Ekstralar bölümünde ayrı bir kalem; yazı, süsleme ve sürpriz isteğinizi rezervasyon notunda belirtmeniz yeterli."),
  ("Mezuniyet yemeğine çocuklar katılabilir mi?","Mare Gastro'da çocuklu misafirler 15:00'e kadar ağırlanıyor; 15:00'ten sonra çocuk kabul edilmiyor. Çocuk menüsünde Izgara Köfte var; vejetaryenler için humus, pancar borani, zeytinyağlı enginar ve salatalar bulunuyor."),
  ("Mezuniyet sezonunda ne kadar önceden rezervasyon yapmalı?","Haziran–Temmuz hafta sonları için bir-iki hafta önceden rezervasyon önerilir."),
 ],
 "rel":["sapanca-cocukla-kahvalti","sapanca-ozel-gun-kutlama","sapanca-en-iyi-dogum-gunu-mekanlari"],
},
]

# 2026-11-16 yeni yazılar — ek bölümler {slug: [(gövdedeki konum, [(H2, [paragraf...])])]} ve ek SSS
_ADD_NEW = {
 "sapanca-aksam-yemegi-rehberi": [
  (3, [("Bahçe mi, Salon mu? Mevsime Göre Akşam Yemeği",
   ["Sapanca'da akşamlar, gündüz sıcağına göre belirgin şekilde serinliyor; göl çevresinde nem de hissediliyor. Bu yüzden açık havada akşam yemeği planı mevsime göre değişiyor.",
    btable(["Dönem","Akşam havası","Önerilen alan"],[
     ["Haziran–Ağustos","Ilık, uzun akşamlar","Bahçe; ince bir hırka yeterli"],
     ["Eylül–Ekim","Gün batımından sonra hızla serinler","Gün batımında bahçe, yemekte kapalı salon"],
     ["Kasım–Mart","Soğuk ve erken kararan akşamlar","Cam cepheli kapalı salon"],
     ["Nisan–Mayıs","Değişken","Rezervasyonda iki alan için de not bırakın"],
    ]),
    "Mare Gastro'da açık bahçe ve kapalı salon aynı mutfaktan servis alıyor; hava bozarsa masa salona taşınabiliyor. Kış akşamlarının Mare'deki halini %s görebilirsiniz."%ext(IGP["kis"],"Instagram'daki bu kısa videoda"),
   ]),
   ("Sapanca'da Akşam Yemeği Ne Kadar Sürer?",
    ["Bir esnaf lokantasında yemek yarım saatte biter; meze ağırlıklı bir akşam ya da şef menüsünden seçilen birkaç tabak ise iki-üç saat sürer. Rakı sofraları geleneksel olarak daha da uzundur. Planı buna göre yapmak, özellikle İstanbul'a dönecekseniz önemli: 19:30'da başlayan bir meze akşamı genellikle 22:00'den önce bitmez.",
     "Mare Gastro'da masalar akşam boyunca tutuluyor ve restoran 00:00'a kadar açık; acele etmeden oturmak için iyi bir zaman aralığı var. Kalabalık gruplarda ana yemeklerin aynı anda gelmesi için siparişi tek seferde vermek akışı hızlandırıyor.",
    ]),
  ]),
  (99, [("Sapanca'da Akşam Yemeği Planlarken Yapılan 5 Hata",
   [ol([
     "<strong>Hafta sonu rezervasyonsuz gitmek.</strong> Cuma ve Cumartesi akşamları İstanbul'dan gelen misafirlerle masalar hızla doluyor.",
     "<strong>Pazartesi'yi hesaba katmamak.</strong> Bölgede Pazartesi kapalı olan işletmeler var; Mare Gastro da Pazartesi kapalı.",
     "<strong>Gün batımını kaçırmak.</strong> Kışın güneş 17:30 civarında batıyor; 19:00 rezervasyonunda manzara çoktan kararmış oluyor.",
     "<strong>Dönüşü sona bırakmak.</strong> Alkol alınacaksa şoför ya da konaklama baştan planlanmalı.",
     "<strong>Kalabalık grubu son dakikaya bırakmak.</strong> 8 kişi ve üzeri masalar için birkaç gün önceden yazmak hem masa düzenini hem servisi kolaylaştırıyor.",
    ]),
    "Akşam yemeğinden önce gölün çevresinde vakit geçirmek isteyenler için Sapanca'daki gezilecek yerleri kardeş işletmemiz %s derledi."%ext("https://www.sapancadidiotel.com/blog/sapancada-gezilecek-yerler/","Didi Otel'in rehberinde"),
   ]),
  ]),
 ],
 "sapanca-meze-cesitleri": [
  (3, [("Mezeden Sonra: Ara Sıcaklara Geçiş",
   ["Soğuk mezeler azaldığında sofraya ara sıcak gelir. Mare Gastro'da 8 ara sıcak var ve çoğu deniz ürünü; ortaya söylenip paylaşılmak üzere tasarlandı.",
    btable(["Ara sıcak","İçerik (menüden)"],[
     ["3'lü Deniz Mahsülü Lezzeti","Mare ıslama kalamar ya da kalamar tava, tereyağlı karides, ahtapot güveç"],
     ["Mare Spesiyal Ahtapot Güveç","Özel marine edilmiş ahtapot, sarımsak ve baharatlı tereyağı"],
     ["Mare Spesiyal Islama Kalamar","3 adet baby kalamar ızgara, naneli hardallı sos, küp domates"],
     ["Jumbo Karides Izgara","2 adet jumbo karides, sarımsaklı maydanozlu tereyağı"],
     ["Kalamar Tava","Tarator sos"],
     ["Tereyağlı Karides","Sarımsaklı maydanozlu tereyağı"],
     ["Yaprak Ciğer","200 gr yaprak ciğer"],
     ["Patates Terin","Gofret patates, kestane mantarı sos, isli et, mantar salsa"],
    ]),
    "Islama kalamarın arkasındaki Adapazarı geleneğini %s anlattık."%L(post_url("islama-kofte-nedir"),"ıslama köfte yazımızda"),
   ]),
  ]),
  (99, [("Meze Sofrasında Adap: Ortadan mı, Tabağa mı?",
   ["Meze paylaşmak içindir, ama birkaç küçük alışkanlık sofrayı herkes için rahat tutar. Ortadaki tabaktan servis kaşığıyla kendi tabağınıza alın; ekmeği doğrudan ortak tabağa batırmayın. Son lokmayı almadan önce masaya sormak hâlâ en zarif davranış.",
    "Rakı sofrasında acele edilmez: mezeler bir anda bitirilmez, sohbetle birlikte azar azar yenir. Bir kaynağa göre geleneksel bir rakı sofrasının iki-üç saat sürmesi beklenir (%s). Masanın uzun süreceğini bildiğiniz için mezeleri iki turda söylemek tabakların taze kalmasını sağlar."%ext("https://turkeytravelplanner.com/details/Food/raki-drinking.html","Turkey Travel Planner"),
   ]),
   ("Mevsime Göre Meze Değişir mi?",
    ["Evet. Menüdeki \"Günün Zeytinyağlı Enginarı\" adı bile bunu söylüyor: zeytinyağlılar mevsimin sebzesine göre değişir. Yazın semizotu ve domates, sonbaharda kestane mantarı ve balkabağı, kışın palamut gibi mevsim ürünleri menüde öne çıkıyor. Palamut Carpaccio ve Palamut Izgara Köfte, Kasım 2026 menüsünde palamut mevsiminin karşılığı.",
     igfig("mare-k-meze-sofrasi-ustten.jpg","Mare Gastro'da mevsim mezeleri ve salatalar, üstten","Mevsimin sade hali: domates, biber, beyaz peynir, humus",IGP["meze"],portrait=True,label="Instagram'da gör"),
    ]),
  ]),
 ],
 "fine-dining-adabi": [
  (3, [("Fine Dining'de Servis Sırası Nasıl İşler?",
   ["À la carte bir fine dining akşamında tabaklar genellikle şu sırayla gelir. Her adımda boşalan tabaklar ve kullanılmış takımlar kaldırılır, gerekiyorsa yenileri konur.",
    btable(["Sıra","Ne gelir?","Mare Gastro'dan örnek"],[
     ["1","Başlangıçlar / mezeler","Girit Ezme, Palamut Carpaccio, Kereviz Püreli Jumbo Karides Söğüş"],
     ["2","Salata (isteğe bağlı)","Semizotu Salatası, Roka Salatası"],
     ["3","Ara sıcak","Mare Spesiyal Islama Kalamar, Ahtapot Güveç"],
     ["4","Ana yemek","Mare Spesiyal Granyöz, Biber Kremalı Bonfile"],
     ["5","Tatlı","Ormanda Bir Yürüyüş, Çerkes Peynirli Cheesecake"],
     ["6","Kahve, çay ya da digestif","Sıcak içecekler, likörler"],
    ]),
    "Paylaşımlı bir sofra kuruyorsanız başlangıç ve ara sıcakları ortaya, ana yemekleri kişiye söylemek en yaygın düzen. Ana yemeklerin aynı anda gelmesini istiyorsanız siparişi tek seferde verin.",
   ]),
   ("Sipariş Verirken Nelere Dikkat Etmeli?",
    [ul([
      "<strong>Soru sormaktan çekinmeyin.</strong> Bilmediğiniz bir malzeme ya da pişirme yöntemi için garsona danışmak fine dining'in doğal parçası.",
      "<strong>Pişirme derecesini belirtin.</strong> Bonfile ve pirzolada derece sorulur; emin değilseniz önerisini isteyin.",
      "<strong>Porsiyonu sorun.</strong> Menüde gramaj yazmıyorsa tabağın paylaşmaya uygun olup olmadığını öğrenin.",
      "<strong>Değişiklik talebini makul tutun.</strong> Alerji kaynaklı değişiklikler önceliklidir; tabağı baştan kurgulamak ise mutfağın akışını zorlar.",
     ]),
    ]),
  ]),
  (99, [("Hesap Nasıl İstenir, Nasıl Bölünür?",
   ["Hesap, garsonla göz teması kurup kısa bir işaretle istenir; masaya yüksek sesle seslenmek gerekmez. Grup halindeyseniz hesabın bölüneceğini siparişten önce söylemek, akşamın sonunda zaman kazandırır. Kutlamalarda ise hesabı kimin ödeyeceğini masada tartışmamak için önceden karar vermek en şık yol.",
   ]),
   ("Özel Bir Gün Kutluyorsanız",
    ["Doğum günü, yıldönümü ya da evlilik teklifi gibi akşamlarda sürprizlerin işlemesi tamamen önceden iletilen bilgiye bağlı. Mare Gastro'da pasta, mum ve masa süslemesi rezervasyon notuyla planlanıyor; pasta dijital menünün Ekstralar bölümünde ayrı bir kalem. Sürpriz olacaksa rezervasyonu kutlanan kişinin adıyla değil kendi adınızla yapın. Kutlama türlerine göre rehberler: %s, %s, %s."%(L(post_url("sapanca-en-iyi-dogum-gunu-mekanlari"),"doğum günü"),L(post_url("sapanca-yildonumu-icin-en-iyi-mekan"),"yıldönümü"),L(post_url("sapanca-evlilik-teklifi"),"evlilik teklifi")),
    ]),
   ("Mare Gastro'ya Çocukla Gidilir mi?",
    ["Fine dining restoranların çocuk kuralları farklıdır; gitmeden önce sormak en doğrusu. Mare Gastro'da çocuklu misafirler 15:00'e kadar, yani kahvaltı ve öğle saatlerinde ağırlanıyor; 15:00'ten sonra restoran yalnızca yetişkin misafirlere hizmet veriyor. Gündüz için çocuk menüsünde Izgara Köfte var; ayrıntılar %s."%L(post_url("sapanca-cocukla-kahvalti"),"çocukla kahvaltı rehberimizde"),
    ]),
  ]),
 ],
 "ege-akdeniz-mutfagi-nedir": [
  (2, [("Ege Mutfağında Mevsimler",
   ["Ege mutfağı mevsimle yaşar; aynı restoranın menüsü ilkbaharda otlarla, sonbaharda balık ve mantarla dolar. Aşağıdaki tablo bölge sofralarında mevsimlere göre öne çıkan genel ürünleri gösteriyor.",
    btable(["Mevsim","Öne çıkan ürünler","Sofradaki karşılığı"],[
     ["İlkbahar","Enginar, taze bakla, kuşkonmaz, yabani otlar","Zeytinyağlı enginar, ot kavurması"],
     ["Yaz","Domates, kabak çiçeği, deniz börülcesi, semizotu","Dolmalar, salatalar, ızgara sebze"],
     ["Sonbahar","Palamut, mantar, kestane, balkabağı","Balık, fırın yemekleri"],
     ["Kış","Lahana, pırasa, turunçgil, istavrit","Zeytinyağlı pırasa, portakallı mezeler"],
    ]),
    "Mare Gastro'nun Kasım 2026 menüsünde bu döngünün izleri var: Palamut Carpaccio ve Palamut Izgara Köfte, kestane mantarlı Patates Terin, Balkabağı Soslu Kestane Dolgulu Makarna, portakal çektirmeli Girit Ezme. Şefin sonbahar tabağını %s izleyebilirsiniz."%ext(IGP["sonbahar"],"Instagram'daki bu videoda"),
   ]),
   ("Zeytinyağlılar Neden Soğuk Yenir?",
    ["Zeytinyağlı sebze yemekleri geleneksel olarak oda sıcaklığında ya da soğuk servis edilir. Zeytinyağı soğudukça tadı yumuşar, sebze sosu çeker; yemek bir gün sonra daha lezzetli olur. Bu yüzden zeytinyağlılar Ege sofrasında ana yemekten önce, meze olarak yer alır ve rakı ya da beyaz şarapla iyi anlaşır.",
    ]),
  ]),
  (4, [("Marmara ile Ege'nin Buluştuğu Yer: Sapanca'nın Ürünleri",
   ["Sapanca Ege'de değil, Marmara'nın doğusunda; ama Sakarya ve çevresinin ürünleri Ege-Akdeniz mutfağına çok iyi uyuyor. Mare Gastro'nun menüsünde bu yerel izler açıkça görülüyor:",
    ul([
     "<strong>Çerkes peyniri:</strong> Bölgenin Çerkes mutfağı geleneğinden; zeytinyağlı enginarda mus, peynir tabağında isli hali, cheesecake'te ana malzeme.",
     "<strong>Fındık:</strong> Humusun üzerinde; Sakarya fındık üreten illerden biri.",
     "<strong>Karasu kuşkonmazı:</strong> Yaz menüsünde kaya levreğiyle buluşan yerel ürün.",
     "<strong>Islama ve keşkek:</strong> Adapazarı'nın ıslama geleneği kalamarla, keşkek yavaş pişmiş incikle yorumlanıyor.",
    ]),
   ]),
  ]),
  (99, [("Evde Ege Sofrası Kurmak İçin 5 İpucu",
   [ol([
     "<strong>İyi bir sızma zeytinyağıyla başlayın.</strong> Ege sofrasının tadı büyük ölçüde zeytinyağından gelir.",
     "<strong>Sebzeyi zeytinyağıyla terletin.</strong> Su eklemeden önce kısık ateşte zeytinyağında pişirmek rengi ve tadı korur.",
     "<strong>Asit ekleyin.</strong> Limon, nar ekşisi ya da sirke tabağı hafifletir.",
     "<strong>Otları sona bırakın.</strong> Dereotu, maydanoz ve nane servisten hemen önce eklenince kokusunu kaybetmez.",
     "<strong>Mezeleri bir gün önce hazırlayın.</strong> Zeytinyağlılar dinlendikçe lezzetlenir.",
    ]),
   ]),
  ]),
 ],
 "islama-kofte-nedir": [
  (3, [("Islama Köfte Evde Nasıl Yapılır?",
   ["Aşağıdaki adımlar, Vikipedi'deki geleneksel malzeme listesine dayanan genel bir yöntemdir; ölçüler ev mutfağına göre değişebilir.",
    ol([
     "<strong>Köfte harcını hazırlayın.</strong> Dana kıymayı rendelenmiş soğan, bayat ekmek içi, kimyon, karabiber, pul biber ve tuzla iyice yoğurun; buzdolabında en az bir saat dinlendirin.",
     "<strong>Kemik suyunu hazırlayın.</strong> Dana kemiklerini haşlayıp süzün; suya kırmızı biber, biraz sıvı yağ ve tuz ekleyip sıcak tutun.",
     "<strong>Ekmeği dilimleyin.</strong> Bir gün önceden kalmış mayalı ekmeği ince dilimler halinde kesin.",
     "<strong>Köfteleri pişirin.</strong> Yassı köfteleri ızgarada ya da döküm tavada iki tarafını kızartarak pişirin.",
     "<strong>Ekmeği ıslatın.</strong> Ekmek dilimlerini kısa süre sıcak suya batırın, ızgarada hafifçe çevirin.",
     "<strong>Servis edin.</strong> Ekmeği tabağa dizin, köfteleri üzerine koyun; yanına közlenmiş biber, salata ve ayran.",
    ]),
   ]),
   ("Coğrafi İşaretli Diğer Köftelerle Farkı Ne?",
    ["Türkiye'nin pek çok şehri kendi köftesiyle tanınıyor. Islama köfteyi diğerlerinden ayıran şey köftenin kendisinden çok altındaki ıslatılmış ekmek.",
     btable(["Köfte","Şehir","Öne çıkan özellik"],[
      ["Islama köfte","Sakarya (Adapazarı)","Et suyuyla ıslatılmış ekmek üzerinde servis"],
      ["İnegöl köftesi","Bursa","Sade, az baharatlı, küçük ve uzun köfteler"],
      ["Tekirdağ köftesi","Tekirdağ","Kimyonlu; genellikle piyaz ve acı biberle"],
      ["Akçaabat köftesi","Trabzon","Sarımsaklı, ekmek içiyle yoğrulan köfte"],
     ]),
    ]),
  ]),
  (99, [("Islama Köfteyi Doğru Yemek İçin 4 İpucu",
   [ol([
     "<strong>Sıcakken yiyin.</strong> Ekmek soğudukça suyu çeker ve dokusu ağırlaşır.",
     "<strong>Ekmeği atlamayın.</strong> Yemeğin karakteri, köftenin yağını ve et suyunu emen o ekmekte.",
     "<strong>Acıyı biberden ayarlayın.</strong> Közlenmiş biber yanında gelir; acı sevmeyenler suyun az biberli olmasını isteyebilir.",
     "<strong>Ayranla dengeleyin.</strong> Yağlı ve baharatlı tabak, soğuk ayranla en iyi dengeyi bulur.",
    ]),
    "Sapanca'ya ıslama köfte için gelip akşamı gölün hemen yanında geçirmek isterseniz yol tarifi ve otopark bilgisi %s."%L(post_url("sapancaya-nasil-gidilir"),"Mare Gastro'ya nasıl gidilir yazımızda"),
   ]),
  ]),
 ],
 "sapanca-et-restorani": [
  (2, [("Kuzu mu, Dana mı?",
   ["İkisi aynı akşamda farklı deneyimler sunuyor. Dana bonfile yağı az, dokusu yumuşak ve tadı nötr bir kesim; sos ve garnitürle karakter kazanır. Kuzu pirzola ise kemiğin yanında pişen yağlı kenarı ve belirgin aromasıyla daha \"yöresel\" bir tat bırakır. İncik ve kokoreç gibi uzun pişen ya da sakatat tabakları ise kuzunun en geleneksel hallerini temsil ediyor.",
    btable(["","Biber Kremalı Bonfile","Kuzu Pirzola","İncik Rüyası"],[
     ["Doku","Yumuşak, yağsız","Sulu, kenarı yağlı","Lif lif dağılan"],
     ["Pişirme","Tavada/ızgarada, isteğe göre","Izgarada","Fırında yavaş"],
     ["Eşlik","Karabiber kremalı sos, kibrit patates","Patlıcan beğendi, kibrit patates, kıl biber","Keşkek, et suyu, nane yağı"],
     ["Kime uygun?","Klasik steak sevenler","Kuzu ve ızgara sevenler","Yavaş pişmiş, ev yemeği tadı arayanlar"],
    ]),
   ]),
  ]),
  (4, [("Etin Dinlendirilmesi Neden Önemli?",
   ["Izgaradan ya da tavadan çıkan et birkaç dakika dinlendirilmeden kesilirse suyu tabağa akar ve et kurur. Dinlenme sırasında iç sıcaklık birkaç derece daha yükselir ve sular etin içinde yeniden dağılır. Bu yüzden iyi bir mutfakta et, pişer pişmez değil, dinlendikten sonra servis edilir; birkaç dakikalık bekleme lezzetin parçasıdır.",
   ]),
   ("Garnitür Neden Bu Kadar Önemli?",
    ["Et tabağında garnitür süs değil, dengedir. Patlıcan beğendinin kremamsı yapısı kuzunun yağını yumuşatır, keşkek yavaş pişmiş incikle aynı tencereden çıkmış gibi bütünleşir, kibrit patates ise çıtırlığıyla karşıtlık yaratır. Mare Gastro'nun et tabaklarında her garnitür bu yüzden tabağa özel seçilmiş.",
    ]),
  ]),
  (99, [("Masada Et Sevmeyen Biri Varsa?",
   ["Sorun değil. Menünün omurgası Ege-Akdeniz olduğu için balık ve deniz ürünleri tarafı geniş: Mare Spesiyal Granyöz (kaya levreği), Çıtır Somon, Fırında Kremalı Levrek, Mezgit Tempura, Deniz Mahsülleri Buğday Risotto. Vejetaryenler için başlangıçların çoğu et içermiyor. Herkesin aynı masada kendi tabağını bulabildiği bir menü, karma gruplarda akşamı kolaylaştırıyor.",
    "Masanızı %s ayırabilir, güncel menüye %s bakabilirsiniz."%(L(REZ,"rezervasyon formundan"),L(MENU,"buradan")),
   ]),
  ]),
 ],
 "kirkpinar-restoranlari": [
  (3, [("Kırkpınar'da Bir Gün: Sabahtan Akşama Yemek Planı",
   ["Kırkpınar'ı günübirlik ziyaret edenler için yemekleri günün akışına göre planlamak, kalabalık saatlerden kaçmayı kolaylaştırıyor.",
    btable(["Saat","Plan","Not"],[
     ["09:00–11:00","Sahil yolunda ya da Mare Gastro'da kahvaltı","Hafta sonu 10:00'dan sonra sahil yolu kalabalıklaşır"],
     ["12:00–15:00","Göl kıyısında yürüyüş, hafif öğle yemeği","Sahil yolu yürüyüş için uygun"],
     ["Gün batımı","Bahçede bir içecek","Kışın 17:30, yazın 20:30 civarı"],
     ["Akşam","Akşam yemeği","Mare Gastro Salı–Pazar 00:00'a kadar açık"],
    ]),
   ]),
   ("Kırkpınar'da Park ve Hafta Sonu Yoğunluğu",
    ["Kırkpınar'ın sahil şeridi hafta sonları, özellikle kahvaltı saatlerinde yoğunlaşıyor; sahil yolu üzerindeki işletmelerin önünde park yeri bulmak zorlaşabiliyor. Bu yüzden kendi otoparkı olan mekanları tercih etmek ya da erken saatte gelmek zaman kazandırıyor. Mare Gastro'da otopark ücretsiz ve girişte vale var; aracınızı bırakıp günü yürüyerek geçirebilirsiniz.",
    ]),
  ]),
  (99, [("Kırkpınar'da Yemek İçin 5 İpucu",
   [ol([
     "<strong>Kahvaltıya erken çıkın.</strong> Hafta sonu sahil yolunun en yoğun zamanı geç sabah saatleri.",
     "<strong>Akşam için rezervasyon yapın.</strong> Akşam açık kalan mekan sayısı az olduğu için hafta sonu masalar çabuk doluyor.",
     "<strong>Pazartesi'yi kontrol edin.</strong> Bazı işletmeler Pazartesi kapalı; Mare Gastro da Pazartesi kapalı.",
     "<strong>Alkol servisini sorun.</strong> Her mekanda alkol servisi yok.",
     "<strong>Yanınıza bir hırka alın.</strong> Göl çevresinde akşamlar yazın bile serinleyebiliyor.",
    ]),
    "Sapanca genelindeki akşam yemeği seçeneklerini bölge bölge %s karşılaştırdık."%L(post_url("sapanca-aksam-yemegi-rehberi"),"Sapanca akşam yemeği rehberimizde"),
   ]),
  ]),
 ],
 "sapanca-bekarliga-veda-yemegi": [
  (2, [("Sapanca'ya Uyan 4 Tema Fikri",
   [btable(["Tema","Fikir","Mare Gastro'da nasıl işler?"],[
     ["Beyaz ve lacivert","Gelin beyazda, grup lacivert aksesuarlarla","Mekânın lacivert tentesi ve beyaz masa örtüleriyle uyumlu fotoğraflar"],
     ["Gün batımı","Akşamı gün batımında başlatmak","Yazın 20:30, kışın 17:30 civarı bahçede ilk kadeh"],
     ["Bahçe partisi","Hafif elbiseler, çiçek detayları","Yaz aylarında bahçe masası"],
     ["Kokteyl gecesi","Herkes farklı bir imza kokteyl dener","12 alkollü kokteyl ve alkolsüz seçenekler"],
    ]),
    "Masa süslemesinin rengi ve içeriği, kendi getirmek istediğiniz süsler dahil, restoranla iletişime geçip önceden konuşuluyor.",
   ]),
   ("Gelin İçin Küçük Sürprizler",
    [ul([
      "<strong>Anı defteri:</strong> Her arkadaşın gelin için bir not yazdığı küçük bir defter, akşamın en kalıcı hediyesi oluyor.",
      "<strong>Ortak fotoğraf:</strong> Bahçede, gün batımında grup fotoğrafı.",
      "<strong>Pastaya not:</strong> Pastanın üzerine kısa bir mesaj; pasta Ekstralar'da ayrı kalem.",
      "<strong>Video mesaj:</strong> Gelemeyen arkadaşlardan önceden toplanmış kısa video mesajlar, telefonla masada izlenebilir.",
     ]),
    ]),
  ]),
  (99, [("Organizatör İçin Kontrol Listesi",
   [btable(["Ne zaman?","Yapılacak"],[
     ["2–3 hafta önce","Tarih ve kişi sayısı netleşsin; rezervasyon"],
     ["1 hafta önce","Pasta, süsleme ve tema notu; konaklama"],
     ["2–3 gün önce","Kesin kişi sayısı, alerji ve diyet bilgisi"],
     ["Aynı gün","Ulaşım ve varış saati; ekiple son teyit (WhatsApp)"],
    ]),
    "Masanızı %s ayırabilir, sorularınızı %s iletebilirsiniz."%(L(REZ,"rezervasyon formundan"),ext("https://wa.me/905323540888","WhatsApp'tan")),
   ]),
  ]),
 ],
 "sapanca-mezuniyet-yemegi": [
  (2, [("Sınıf ya da Okul Grubuyla Mezuniyet Yemeği",
   ["Mezuniyet yemeği bazen bir ailenin değil, bütün bir sınıfın planı. Kalabalık öğrenci gruplarında akşamı rahatlatan üç şey var: kesin kişi sayısının birkaç gün önceden verilmesi, hesabın nasıl bölüneceğine baştan karar verilmesi ve menünün paylaşımlı başlangıçlar etrafında kurulması.",
    "18 yaşından küçük öğrencilerin bulunduğu lise mezuniyetlerinde, yaş ve saat koşullarını rezervasyondan önce restoranla iletişime geçip konuşun; Türkiye'de 18 yaş altına alkol satışı yasak. Menüde alkolsüz kokteyl, milkshake, frozen ve soğuk içecek seçenekleri var.",
   ]),
  ]),
  (99, [("Mezuniyet Kutlaması Kontrol Listesi",
   [btable(["Ne zaman?","Yapılacak"],[
     ["Tören tarihi belli olunca","Tarih ve tahmini kişi sayısıyla rezervasyon"],
     ["1 hafta önce","Pasta yazısı ve süsleme rengi; alerji ve diyet bilgileri"],
     ["2–3 gün önce","Kesin kişi sayısı; organizasyon detaylarının restoranla teyidi"],
     ["Tören günü","Varış saatini WhatsApp'tan bildirmek; fotoğraf için gün batımı saatini kontrol etmek"],
    ]),
   ]),
   ("Mezuna Hediye: Bir Akşam Yemeği",
    ["Mezuniyet hediyesi olarak eşya yerine bir deneyim vermek giderek yaygınlaşıyor. Gölün hemen yanında bir akşam yemeği, mezunun sevdikleriyle paylaşacağı ve yıllarca hatırlayacağı bir hediye olabilir. Rezervasyonu siz yapıp notta hediye olduğunu belirtebilir, pastayı ve masayı sürpriz olarak hazırlatabilirsiniz.",
     "Bütçe planı için %s bakabilirsiniz; fiyat rakamı vermiyoruz, çünkü güncel fiyatlar her zaman %s."%(L(post_url("sapanca-dogum-gunu-fiyatlari-ve-menu-secenekleri"),"kutlama fiyatları ve menü seçenekleri yazımıza"),L(MENU,"dijital menüde")),
    ]),
  ]),
 ],
}
_ADD_FAQ = {
 "sapanca-aksam-yemegi-rehberi":[("Sapanca'da akşam yemeği ne kadar sürer?","Meze ağırlıklı ya da birkaç tabaklık bir akşam yemeği genellikle iki-üç saat sürer; rakı sofraları daha uzun olabilir.")],
 "fine-dining-adabi":[("Mare Gastro'ya çocukla gidilebilir mi?","Çocuklu misafirler 15:00'e kadar (kahvaltı ve öğle saatleri) ağırlanıyor; 15:00'ten sonra restoran yalnızca yetişkinlere hizmet veriyor."),("Fine dining'de tabaklar hangi sırayla gelir?","Genellikle başlangıçlar, salata, ara sıcak, ana yemek, tatlı ve kahve sırasıyla. Paylaşımlı sofralarda başlangıçlar ortaya söylenir.")],
 "ege-akdeniz-mutfagi-nedir":[("Zeytinyağlılar neden soğuk yenir?","Zeytinyağlı sebze yemekleri geleneksel olarak oda sıcaklığında ya da soğuk servis edilir; soğudukça tatları yumuşar ve sebze sosu çeker.")],
 "islama-kofte-nedir":[("Islama köfte evde yapılır mı?","Evet. Dana kıymadan köfte hazırlanır, bayat ekmek dilimleri kırmızı biberli kemik suyuyla ıslatılıp ızgarada çevrilir ve köfteyle birlikte sıcak servis edilir.")],
 "kirkpinar-restoranlari":[("Kırkpınar'da park yeri var mı?","Hafta sonu sahil yolunda park bulmak zorlaşabiliyor. Mare Gastro'nun otoparkı ücretsiz ve vale hizmeti var.")],
 "sapanca-mezuniyet-yemegi":[("Lise mezuniyetinde alkolsüz seçenek var mı?","Evet. Menüde alkolsüz kokteyl, milkshake, frozen ve soğuk içecekler bulunuyor; Türkiye'de 18 yaş altına alkol satışı yasaktır. Yaş ve saat koşullarını rezervasyondan önce restoranla konuşun.")],
}
for _p in POSTS:
    if _p["slug"] in _ADD_NEW:
        _b = list(_p["body"])
        for _at, _secs in sorted(_ADD_NEW[_p["slug"]], key=lambda x: -x[0]):
            _b = _b[:_at] + list(_secs) + _b[_at:]
        _p["body"] = _b
    if _p["slug"] in _ADD_FAQ:
        _p["faq"] = list(_p["faq"]) + _ADD_FAQ[_p["slug"]]

# 2026-11-16 yeni yazılar — 2. tur ek bölümler (gövde sonuna eklenir)
_ADD_NEW2 = {
 "sapanca-aksam-yemegi-rehberi": [("Mare Gastro'da Örnek Akşam Yemeği Masaları",
  ["Menüyü ilk kez görenler için en sık kurulan üç masa düzeni. Tabak adları 10 Kasım 2026 tarihli menüden; fiyatlar %s."%L(MENU,"dijital menüde"),
   btable(["Masa","Başlangıç","Ana yemek","Tatlı"],[
    ["2 kişi, romantik","Kereviz Püreli Jumbo Karides Söğüş, Palamut Carpaccio","Mare Spesiyal Granyöz + Biber Kremalı Bonfile","Çerkes Peynirli Cheesecake (paylaşımlı)"],
    ["4 kişi, arkadaşlar","Girit Ezme, Humus, Pancar Borani, Acılı Atom + 3'lü Deniz Mahsülü Lezzeti","Kişiye göre","Ormanda Bir Yürüyüş"],
    ["6 kişi, yetişkin aile","Humus, Zeytinyağlı Enginar, Peynir Tabağı, Kalamar Tava","Çıtır Somon, Kuzu Pirzola, Fırında Kremalı Levrek","Çıtır Kabak Tatlısı, meyve tabağı"],
   ]),
   "Bu düzenler bir paket değil, yalnızca başlangıç noktası; ekip siparişte önerilerde bulunuyor. Akşam saatlerinde (15:00 sonrası) restoran yalnızca yetişkin misafirlere hizmet veriyor.",
  ])],
 "sapanca-meze-cesitleri": [("Mezelerin Yanında Salata",
  ["Meze sofrası çoğu zaman bir salatayla dengelenir. Mare Gastro'da üç salata var; ikisi meze sofrasına özellikle uygun.",
   btable(["Salata","İçerik (menüden)","Hangi mezeyle?"],[
    ["Semizotu Salatası","Tatlı biber turşusu, çilek, ceviz, tulum peyniri, nar ekşili sos","Palamut carpaccio, ıslama kalamar"],
    ["Roka Salatası","Roka, küp domates, rende parmesan, sarımsaklı nar ekşili sos","Peynir tabağı, dana carpaccio"],
    ["Komşu Salata","Domates, salatalık, yeşil biber, kırmızı soğan, siyah zeytin, Ezine peyniri","Rakı sofrasının klasik eşlikçisi"],
   ]),
  ])],
 "fine-dining-adabi": [("Fine Dining'de Sık Yapılan 6 Hata",
  [ol([
    "<strong>Alerjiyi tabak geldikten sonra söylemek.</strong> Mutfak baştan bilseydi tabağı değiştirebilirdi.",
    "<strong>Garsonu el sallayarak ya da seslenerek çağırmak.</strong> Göz teması ve hafif bir el işareti yeterli.",
    "<strong>Şarap tadımında \"beğenmedim\" deyip iade etmek.</strong> Tadım, şarabın kusurlu olup olmadığını anlamak içindir.",
    "<strong>Ekmeği ortak tabağa batırmak.</strong> Paylaşılan mezelerden kendi tabağınıza servis kaşığıyla alın.",
    "<strong>Telefonu masada ekranı yukarı bırakmak.</strong> Sessize alıp çantada ya da cepte tutmak daha zarif.",
    "<strong>Hesabı masada uzun uzun tartışmak.</strong> Kim ödeyecek, nasıl bölünecek; bunu önceden konuşun.",
   ]),
   "Bunların hiçbiri büyük bir kusur değil; ama hepsinden kaçınıldığında akşam hem sizin hem servis ekibi için daha akıcı geçiyor.",
  ])],
 "ege-akdeniz-mutfagi-nedir": [("Ege-Akdeniz Sofrasında Ne İçilir?",
  ["Ege sofrasının iki klasik eşlikçisi rakı ve beyaz şarap. Rakı, beyaz peynir, kavun ve zeytinyağlı mezelerle; beyaz şarap ise balık, deniz ürünü ve otlu tabaklarla iyi anlaşır. Kırmızı şarap daha çok kuzu ve fırın yemeklerinde öne çıkar. Mare Gastro'nun listesinde Urla ve Ege bağlarından şaraplar dahil 32 şarap ve 31 rakı seçeneği var (Kasım 2026); ayrıntılar %s."%L(post_url("sapanca-alkollu-restoran"),"alkollü restoran yazımızda"),
  ]),
  ("Ege ve Akdeniz Mutfağı Hakkında 3 Yaygın Yanlış",
   [ul([
     "<strong>\"Akdeniz mutfağı salatadan ibaret.\"</strong> Hayır; balık, kuzu, baklagil ve tahıl da bu mutfağın merkezinde.",
     "<strong>\"Zeytinyağlı demek yağlı demek.\"</strong> Zeytinyağı pişirme ortamıdır; doğru pişirilen bir zeytinyağlı hafif ve ferahtır.",
     "<strong>\"Ege mutfağı yalnızca İzmir'de yenir.\"</strong> Tekniği ve ürün anlayışı her yere taşınabilir; Sapanca'da Mare Gastro bunu yerel ürünlerle yapıyor.",
    ]),
   ])],
 "islama-kofte-nedir": [("Balkanlar'dan Sakarya'ya: Islamanın Hikâyesi",
  ["Sakarya, 19. yüzyılın sonu ve 20. yüzyılın başında Balkanlar'dan ve Kafkasya'dan gelen göçlerle nüfusu ve mutfağı şekillenen illerden biri. Islama köfte de bu göçün mutfağa bıraktığı izlerden; Balkan göçmenlerinin getirdiği köfte geleneği, Adapazarı'nda et suyuyla ıslatılan ekmekle birleşerek bugünkü halini aldı. Aynı bölgede Çerkes peyniri ve Çerkes tavuğu gibi Kafkas mutfağından gelen tatların da yaşaması, Sakarya mutfağının bu karma kökenini gösteriyor.",
  ]),
  ("Sapanca Gezisinde Bir Islama Günü",
   ["Islamayı iki farklı yorumuyla aynı günde denemek isteyenler için basit bir plan:",
    btable(["Saat","Plan"],[
     ["Öğle","Sapanca ya da Adapazarı'ndaki bir esnaf lokantasında klasik ıslama köfte ve ayran"],
     ["Öğleden sonra","Göl çevresinde yürüyüş; Kırkpınar sahil yolu"],
     ["Akşam","Mare Gastro'da ara sıcak olarak Mare Spesiyal Islama Kalamar, ardından bir balık ya da et tabağı"],
    ]),
    "Akşam yemeği için masanızı %s ayırabilirsiniz; restoran Salı–Pazar 00:00'a kadar açık."%L(REZ,"rezervasyon formundan"),
   ]),
  ("Islama Kalamar Nasıl Yenir?",
   ["Tabağın püf noktası, ekmeği kalamarla birlikte almak: balık suyunu çeken ekmek, ızgaranın isli tadını ve naneli hardallı sosun asiditesini aynı lokmada buluşturuyor. Üç kalamar ikiye bölünüp paylaşılabildiği için meze sofrasında iki-dört kişiye rahatça yetiyor; kalabalık masalar için 3'lü Deniz Mahsülü Lezzeti tabağında da yer alıyor.",
   ])],
 "sapanca-et-restorani": [("Sakatat Sevenler İçin: Yaprak Ciğer ve Kokoreç",
  ["Sakatat, Türk mutfağının en köklü ama restoranlarda en az özen gösterilen bölümlerinden biri. Mare Gastro'da iki sakatat tabağı var: ara sıcaklarda 200 gr Yaprak Ciğer, ana yemeklerde Kuzu Kokoreç. Ciğer ince yapraklar halinde, sulu kalacak şekilde kısa sürede pişiyor; kokoreç ise armutlu çoban salatanın ferahlığı ve taze lavaşla dengeleniyor. İkisi de rakıyla en iyi eşleşen tabaklar.",
  ]),
  ("Sapanca'da Bir Et Akşamı: Örnek Plan",
   [btable(["Aşama","Öneri"],[
     ["Aperatif","Bahçede bir kadeh; gün batımı kışın 17:30, yazın 20:30 civarı"],
     ["Başlangıç","Dana Carpaccio ya da paylaşımlı Yaprak Ciğer"],
     ["Ana yemek","Biber Kremalı Bonfile, Kuzu Pirzola ya da İncik Rüyası"],
     ["Eşlik","Kırmızı şarap; kokoreç ve ciğerde rakı"],
     ["Tatlı","Ormanda Bir Yürüyüş ya da Mare Şekerpare"],
    ]),
   ])],
 "kirkpinar-restoranlari": [("Kırkpınar'da Akşam Yemeği İçin Ruh Haline Göre Öneriler",
  ["Mare Gastro'nun menüsünden, akşamın havasına göre seçilmiş birkaç kombinasyon (Kasım 2026):",
   btable(["Ruh hali","Öneri"],[
    ["Hafif bir akşam","Humus, Semizotu Salatası, Somon Tartar"],
    ["Deniz ürünleri","Mare Spesiyal Islama Kalamar, Ahtapot Güveç, Mare Spesiyal Granyöz"],
    ["Et","Dana Carpaccio, Kuzu Pirzola ya da Biber Kremalı Bonfile"],
    ["Vejetaryen","Girit Ezme, Zeytinyağlı Enginar, Pancar Borani, Roka Salatası"],
    ["Rakı sofrası","Ezine Peyniri, Palamut Carpaccio, Kalamar Tava"],
   ]),
  ]),
  ("Kırkpınar'da Gece: Canlı Müzik ve Geç Saat",
   ["Kırkpınar'ın gece hayatı sakin; bölgeye gece için gelenler çoğunlukla geç saate kadar açık bir restoranda uzun bir akşam yemeği arıyor. Mare Gastro Salı'dan Pazar'a 00:00'a kadar açık ve çoğu hafta sonu akşamları canlı müzik var. Programı %s takip edebilir, geç saat seçeneklerini %s okuyabilirsiniz."%(L(post_url("sapanca-canli-muzik-mekanlari"),"canlı müzik yazımızdan"),L(post_url("sapanca-gece-acik-restoran"),"gece açık restoran yazımızda")),
   ])],
 "sapanca-bekarliga-veda-yemegi": [("Bekarlığa Veda Yemeğine Ne Giyilir?",
  ["Mare Gastro'da katı bir kıyafet kuralı yok; rahat-şık bir tercih yeterli. Bahçede oturulacaksa topuklu ayakkabı yerine dolgu ya da düz bir model, akşam serinliği için bir şal ya da ceket işe yarar. Tema renkleri belirlediyseniz bunu rezervasyon notunda da paylaşın; masa süslemesi aynı renklerde hazırlanabilir.",
  ]),
  ("Alkol Almayanlar İçin",
   ["Her grupta alkol almayan biri olabilir. Menüde alkolsüz kokteyl, milkshake, frozen, soğuk kahve ve soğuk içecek seçenekleri var; kadeh kaldırma anında herkesin elinde bir bardak olması için bunları önceden konuşmak iyi bir fikir.",
   ]),
  ("Gündüz Alternatifi: Bekarlığa Veda Kahvaltısı",
   ["Akşam yerine gündüz kutlamak isteyen gruplar için Mare Gastro sabah 09:00'da serpme kahvaltıyla açılıyor. Gün ışığında bahçede uzun bir kahvaltı, fotoğraf için de en iyi ışığı veriyor; ardından grup gün boyu Sapanca'yı gezebiliyor. Kahvaltı menüsünü %s anlattık."%L(post_url("sapanca-gol-manzarali-kahvalti"),"kahvaltı yazımızda"),
   ])],
 "sapanca-mezuniyet-yemegi": [("Kadeh Kaldırma ve Kısa Bir Konuşma",
  ["Mezuniyet yemeğinin en çok hatırlanan anı genellikle bir aile büyüğünün ya da yakın bir arkadaşın kısa konuşması. Konuşmayı pastadan hemen önceye koymak, masanın dikkatinin toplandığı anı yakalamak demek. İki-üç dakikayı geçmeyen, mezunun yolculuğundan tek bir anıyı anlatan bir konuşma, uzun bir listeden çok daha etkili oluyor.",
  ]),
  ("Mezuniyet Fotoğrafları İçin 4 Öneri",
   [ol([
     "Fotoğrafları yemekten önce, gün batımına bir saat kala bahçede çekin.",
     "Kep ve cübbeyi yanınıza alın; bahçedeki yeşil arka plan güzel bir kontrast veriyor.",
     "Pasta anını video olarak da kaydedin; kısa bir klip yıllar sonra en çok izlenen kayıt oluyor.",
     "Masa fotoğrafını tabaklar gelmeden, süsleme ve çiçeklerle birlikte çekin.",
    ]),
   ]),
  ("Uzaktan Gelen Aile Üyeleri İçin",
   ["Mezuniyet töreni için başka şehirden gelen aile üyeleri varsa yol ve konaklama planını yemekle birlikte yapmak akşamı rahatlatıyor. Mare Gastro, İstanbul'a araçla yaklaşık 1,5 saat; otopark ücretsiz ve vale var. Yol tarifi için %s bakabilir, gece kalmak isteyenler için aynı bahçedeki %s değerlendirebilirsiniz."%(L(post_url("sapancaya-nasil-gidilir"),"Mare Gastro'ya nasıl gidilir yazımıza"),ext(DIDIW,"Didi Otel'i")),
   ])],
}
for _p in POSTS:
    if _p["slug"] in _ADD_NEW2:
        _p["body"] = list(_p["body"]) + list(_ADD_NEW2[_p["slug"]])
# 2026-11-16 yeni yazılar — 3. tur ek bölümler (gövde sonuna eklenir)
_ADD_NEW3 = {
 "sapanca-aksam-yemegi-rehberi": [("Mare Gastro'da Akşam Yemeği: Hızlı Bilgiler",
  [ul([
    "<strong>Adres:</strong> %s"%ADRES,
    "<strong>Saatler:</strong> Salı–Pazar 09:00–00:00; Pazartesi kapalı",
    "<strong>Alan:</strong> Açık bahçe ve cam cepheli kapalı salon",
    "<strong>Otopark:</strong> Ücretsiz, vale hizmeti var",
    "<strong>Rezervasyon:</strong> %s, onay WhatsApp'tan; sık sorulanlar %s"%(L(REZ,"online form"),L(SSS,"SSS sayfasında")),
   ]),
  ])],
 "sapanca-meze-cesitleri": [("Meze Sofrasında Bütçe Nasıl Dengelenir?",
  ["Meze ağırlıklı bir akşam, ana yemek ağırlıklı bir akşama göre çoğu zaman daha ekonomik ve daha uzun bir sofra demek. Bütçeyi dengelemek için soğuk mezeleri ortaya söyleyip ara sıcakta tek bir paylaşımlık tabakla yetinmek, ana yemeği ise isteğe bırakmak işe yarıyor. Güncel fiyatlar %s; hesabı belirleyen kalemleri %s anlattık."%(L(MENU,"dijital menüde"),L(post_url("sapanca-fine-dining-fiyat-rehberi"),"fiyat rehberimizde")),
  ])],
 "fine-dining-adabi": [("Rezervasyon Notuna Ne Yazılır?",
  [ul([
    "Özel gün (doğum günü, yıldönümü, teklif) ve sürpriz olup olmadığı",
    "Alerji ve diyet bilgisi (gluten, kabuklu deniz ürünü, vejetaryen)",
    "Alan tercihi: bahçe ya da kapalı salon",
    "Gecikme ihtimali ya da geç varış saati",
   ]),
   "Bu beş bilgi, servisin akşamı sizin için önceden kurmasını sağlıyor. Mare Gastro'da not alanı %s bulunuyor."%L(REZ,"rezervasyon formunda"),
  ])],
 "ege-akdeniz-mutfagi-nedir": [("Mare Gastro'da Bir Ege-Akdeniz Akşamı: Örnek Sofra",
  ["Menüden, Ege-Akdeniz mutfağının dört unsurunu (zeytinyağı, ot, deniz, mevsim) tek akşamda buluşturan bir sofra önerisi (Kasım 2026):",
   btable(["Aşama","Tabak","Unsur"],[
    ["Meze","Günün Zeytinyağlı Enginarı, Girit Ezme","Zeytinyağı, peynir"],
    ["Salata","Semizotu Salatası","Ot, mevsim"],
    ["Ara sıcak","Mare Spesiyal Ahtapot Güveç","Deniz"],
    ["Ana yemek","Mare Spesiyal Granyöz ya da Deniz Mahsülleri Buğday Risotto","Deniz, köz sebze, yerel peynir"],
    ["Tatlı","Çıtır Kabak Tatlısı (kaymak, tahin, ceviz)","Mevsim"],
   ]),
   "Masanızı %s ayırabilirsiniz."%L(REZ,"rezervasyon formundan"),
  ])],
 "islama-kofte-nedir": [("Islama Köfte Hakkında Bilinmesi Gereken 5 Şey",
  [ol([
    "Adını köfteden değil, altındaki ıslatılmış ekmekten alır.",
    "\"Adapazarı Islama Köftesi\" 8 Ocak 2013'te coğrafi işaret olarak tescil edildi.",
    "Geleneksel tarifte ekmek, dana kemik suyuyla ıslatılır; suya kırmızı biber ve yağ eklenir.",
    "Ekmeğin bayat ve mayalı olması dokusu için önemlidir.",
    "Bölgede genellikle öğle yemeğinde, ayran ve salatayla yenir.",
   ]),
   "Bu bilgilerin kaynağı Vikipedi'deki %s; coğrafi işaret tescilleri Türk Patent ve Marka Kurumu tarafından yapılır."%ext("https://tr.wikipedia.org/wiki/Islama_k%C3%B6fte","Islama köfte maddesi"),
  ])],
 "sapanca-et-restorani": [("Et Siparişi Verirken Sorulacak 4 Soru",
  [ol([
    "<strong>Gramaj ne kadar?</strong> Mare Gastro'da bonfile ve yaprak ciğer 200 gr olarak menüde yazılı.",
    "<strong>Hangi pişirme derecesi önerilir?</strong> Emin değilseniz garsonun önerisini isteyin.",
    "<strong>Garnitür değişebilir mi?</strong> Diyet ya da alerji varsa siparişte belirtin.",
    "<strong>Hangi içki eşlik eder?</strong> Kırmızı şarap ya da rakı; listeden öneri isteyin.",
   ]),
  ])],
 "kirkpinar-restoranlari": [("Kırkpınar'da Kahvaltı: Mare Gastro'nun Serpme Kahvaltısı",
  ["Kırkpınar'a kahvaltı için gelenler için Mare Gastro sabah 09:00'da açılıyor; Didi Otel'de konaklayanlara kahvaltı burada tabak kahvaltı olarak servis ediliyor, serpme kahvaltı ek ücretle seçilebiliyor. Çocuklu misafirler 15:00'e kadar ağırlanıyor. Serpme kahvaltıda menüye göre siyah ve ızgara yeşil zeytin, tarçınlı elma ve çilek reçeli, acuka, çiçek balı, kaymak, tereyağı, Ezine peyniri, taze kaşar, çeçil peyniri, söğüş tabağı, gözleme, pişi, sahanda sucuk, omlet ya da menemen, muska böreği, güveçte eritme peynir, mevsim meyvesi ve çay var. Daha hafif bir seçenek isteyenler için Brioche Benedict (poşe yumurta, füme et, sote kuşkonmaz, hollandaise) bulunuyor. Ayrıntılar %s."%L(post_url("sapanca-gol-manzarali-kahvalti"),"kahvaltı yazımızda"),
  ]),
  ("Kırkpınar'a Nasıl Gidilir?",
   ["Kırkpınar, Sapanca ilçe merkezinin batısında, gölün güney kıyısında; TEM ve D-100 bağlantılarından kısa bir sürüşle ulaşılıyor. Sapanca'ya genel ulaşım için %s, doğrudan Mare Gastro'ya rota için %s bakabilirsiniz."%(ext("https://www.sapancadidiotel.com/blog/sapancaya-nasil-gidilir/","Didi Otel'in ulaşım rehberine"),L(post_url("sapancaya-nasil-gidilir"),"yol tarifi sayfamıza")),
   ])],
 "sapanca-bekarliga-veda-yemegi": [("Hafta İçi mi, Hafta Sonu mu?",
  [btable(["","Hafta içi","Hafta sonu"],[
    ["Masa bulmak","Daha kolay","Önceden rezervasyon şart"],
    ["Ortam","Daha sakin, grup öne çıkar","Daha hareketli; çoğu hafta sonu canlı müzik"],
    ["Yol","Trafik genelde daha akıcı","Cuma akşamı çıkış yoğun"],
    ["Kime uygun?","Sakin, sohbet ağırlıklı bir akşam isteyen gruplar","Müzikli, enerjik bir gece isteyen gruplar"],
   ]),
  ]),
  ("Damat Tarafı İçin: Erkekler Akşamı",
   ["Bekarlığa veda yalnızca gelin tarafının kutlaması değil. Damat ve arkadaşları için et ağırlıklı bir akşam, rakı sofrası ya da kokteyl eşliğinde uzun bir yemek de Sapanca'da kolayca planlanıyor. Et tabakları için %s, rakı sofrası için %s okuyabilirsiniz."%(L(post_url("sapanca-et-restorani"),"et restoranı yazımızı"),L(post_url("sapanca-raki-balik"),"rakı-balık rehberimizi")),
   ])],
 "sapanca-mezuniyet-yemegi": [("Yaz Mezuniyetinde Bahçe, Kışta Salon",
  ["Üniversite mezuniyetlerinin çoğu Haziran–Temmuz'da, bazı programlarınki ise dönem sonunda, kış aylarında yapılıyor. Yazın akşam ılık ve uzun olduğu için bahçe masası öne çıkıyor; kış mezuniyetlerinde ise cam cepheli kapalı salon hem sıcak hem fotoğraf için yeterince aydınlık. Rezervasyonda alan tercihinizi belirtin; hava değişirse masa salona taşınabiliyor.",
  ]),
  ("Büyükleri Düşünerek Menü Seçmek",
   ["Aile mezuniyet yemeklerinde masada genellikle büyükanne ve büyükbabalar da oluyor. Onlar için daha hafif ve tanıdık tabaklar sofrayı rahatlatıyor: zeytinyağlı enginar, Fırında Kremalı Levrek, yavaş pişmiş İncik Rüyası ya da Komşu Salata. Acılı ya da çiğ balık tabaklarını (Acılı Atom, Palamut Carpaccio) ortaya söyleyip isteyenin denemesine bırakmak, herkesin kendi temposunda yemesine izin veriyor.",
   ])],
}
for _p in POSTS:
    if _p["slug"] in _ADD_NEW3:
        _p["body"] = list(_p["body"]) + list(_ADD_NEW3[_p["slug"]])
# 2026-11-16 yeni yazılar — 4. tur: kaynaklar ve ek SSS
_ADD_NEW4 = {
 "ege-akdeniz-mutfagi-nedir": [("Kaynaklar ve İleri Okuma",
  [ul([
    ext("https://ich.unesco.org/en/RL/mediterranean-diet-00884","UNESCO: Mediterranean diet (somut olmayan kültürel miras kaydı)"),
    ext("https://yemek.com/ege-mutfaginin-ozellikleri/","yemek.com: Ege mutfağının özellikleri"),
    ext("https://www.turkishairlines.com/tr-at/kesif-rehberi/visit-turkey/turk-mutfagi/ege-mutfagi/","Türk Hava Yolları keşif rehberi: Ege mutfağı"),
    L(post_url("mare-gastro-imza-tabaklar-nasil-hazirlaniyor"),"Mare Gastro: Şef Doğan Anapa'nın imza tabakları"),
   ]),
  ])],
 "islama-kofte-nedir": [("Kaynaklar",
  [ul([
    ext("https://tr.wikipedia.org/wiki/Islama_k%C3%B6fte","Vikipedi: Islama köfte (köken, malzemeler, coğrafi işaret tarihi)"),
    ext("https://yemek.com/sapanca-mekanlari/","yemek.com: Sapanca'daki restoranlar (Eker Lokantası)"),
    L(post_url("mare-gastro-imza-tabaklar-nasil-hazirlaniyor"),"Mare Gastro: Islama Kalamar ve diğer imza tabaklar"),
   ]),
  ])],
 "kirkpinar-restoranlari": [("Bu Rehber Nasıl Hazırlandı?",
  ["Diğer mekanlarla ilgili bilgiler, yayımlanmış rehberlerden (%s, Nisan 2024) derlendi; mekanların kendi açıklamalarıyla birebir aynı olmayabilir ve zamanla değişebilir. Mare Gastro'ya ait bilgiler (saatler, menü, otopark) restoranın kendi kayıtlarından, 16 Kasım 2026 itibarıyla günceldir. Listede yer almak bir sıralama ya da tavsiye anlamına gelmiyor; gitmeden önce her mekanla çalışma saatini teyit etmenizi öneririz."%ext("https://yemek.com/sapanca-mekanlari/","yemek.com"),
  ])],
 "sapanca-mezuniyet-yemegi": [("Mezuniyet Yemeği İçin Hızlı Bilgiler",
  [ul([
    "<strong>Saatler:</strong> Salı–Pazar 09:00–00:00; Pazartesi kapalı",
    "<strong>Pasta:</strong> Dijital menüde Ekstralar bölümünde; yazı ve süsleme rezervasyon notuyla",
    "<strong>Menü:</strong> 13 başlangıç, 3 salata, 8 ara sıcak, 11 ana yemek, 5 tatlı; çocuk menüsü (Kasım 2026)",
    "<strong>Otopark:</strong> Ücretsiz, vale var",
    "<strong>Konaklama:</strong> Aynı bahçede Didi Otel",
   ]),
  ])],
}
_ADD_FAQ4 = {
 "islama-kofte-nedir":[("Islama köftede hangi et kullanılır?","Geleneksel tarifte dana kaburga ve döşten çekilmiş kıyma kullanılır; ekmek dana kemik suyuyla ıslatılır.")],
 "sapanca-et-restorani":[("Mare Gastro'da steak var mı?","Biber Kremalı Bonfile, 200 gr dana bonfileden hazırlanan steak tarzı bir ana yemek; pişirme derecesi isteğe göre ayarlanır."),("Et restoranına rezervasyon gerekir mi?","Hafta sonu akşamları için önceden rezervasyon önerilir; online form ve WhatsApp üzerinden yapılabilir.")],
 "kirkpinar-restoranlari":[("Kırkpınar'da kahvaltı nerede yapılır?","Sahil yolu boyunca kahvaltı ağırlıklı pek çok işletme var. Mare Gastro'da da Salı–Pazar 09:00'dan itibaren serpme kahvaltı ve Brioche Benedict sunuluyor."),("Kırkpınar'da Pazartesi açık restoran var mı?","İşletmeye göre değişir; Mare Gastro Pazartesi kapalı. Gitmeden önce mekanla teyit edin.")],
 "sapanca-bekarliga-veda-yemegi":[("Bekarlığa veda için hafta içi mi hafta sonu mu daha iyi?","Sakin ve sohbet ağırlıklı bir akşam için hafta içi, müzikli ve hareketli bir gece için hafta sonu daha uygun; hafta sonu önceden rezervasyon şart."),("Bekarlığa veda kahvaltısı yapılabilir mi?","Evet. Mare Gastro Salı–Pazar 09:00'da serpme kahvaltıyla açılıyor; gündüz kutlaması için iyi bir alternatif.")],
 "sapanca-mezuniyet-yemegi":[("Mezuniyet yemeği için bahçe mi salon mu?","Yaz mezuniyetlerinde bahçe, kış mezuniyetlerinde cam cepheli kapalı salon öne çıkıyor; tercihinizi rezervasyonda belirtin.")],
 "ege-akdeniz-mutfagi-nedir":[("Ege mutfağında hangi içki içilir?","Rakı ve beyaz şarap klasik eşlikçilerdir; kuzu ve fırın yemeklerinde kırmızı şarap da tercih edilir.")],
}
for _p in POSTS:
    if _p["slug"] in _ADD_NEW4:
        _p["body"] = list(_p["body"]) + list(_ADD_NEW4[_p["slug"]])
    if _p["slug"] in _ADD_FAQ4:
        _p["faq"] = list(_p["faq"]) + _ADD_FAQ4[_p["slug"]]

# 2026-12-08 Yılbaşı 2027 kümesi: 10 yeni yazı (blog/posts_yilbasi.py)
from posts_yilbasi import YILBASI_POSTS, HUB_UPDATE as _YB_HUB
POSTS += YILBASI_POSTS
BY_SLUG = {p["slug"]:p for p in POSTS}
# 2026-10-24 GEO/AEO yenilemesi: en çok trafik alan 5 yazının güncel içeriği (blog/posts_refresh.py)
from posts_refresh import REFRESH_TR
for _r in REFRESH_TR:
    BY_SLUG[_r["slug"]].update(_r)
# 2026-11-07 Search Console yenilemesi: marka dışı aramalarda 7-12. sıradaki 3 yazı (blog/posts_refresh2.py)
from posts_refresh2 import REFRESH_TR2, EXTRA_SECTIONS
for _r in REFRESH_TR2:
    BY_SLUG[_r["slug"]].update(_r)
for _slug, (_at, _secs) in EXTRA_SECTIONS.items():
    _body = list(BY_SLUG[_slug]["body"])
    if not any(h == _secs[0][0] for h, _ in _body):
        BY_SLUG[_slug]["body"] = _body[:_at] + list(_secs) + _body[_at:]
# 2026-11-16 SEO/GEO yenilemesi: en çok gösterim/tıklama alan 10 yazı (blog/posts_refresh3.py).
# Düz alanlar doğrudan güncellenir ("body" verilirse gövde tamamen değişir, yukarıdaki EXTRA ekleri de düşer);
# "insert" = [(orijinal gövdedeki konum, [bölümler])] büyükten küçüğe eklenir; "faq_add" SSS sonuna eklenir.
from posts_refresh3 import REFRESH_TR3
for _r in REFRESH_TR3:
    _r = dict(_r); _p = BY_SLUG[_r["slug"]]
    _ins = _r.pop("insert", []); _fa = _r.pop("faq_add", [])
    _p.update(_r)
    _body = list(_p["body"])
    for _at, _secs in sorted(_ins, key=lambda x: -x[0]):
        if not any(h == _secs[0][0] for h, _ in _body):
            _body = _body[:_at] + list(_secs) + _body[_at:]
    _p["body"] = _body
    _p["faq"] = list(_p["faq"]) + [f for f in _fa if f[0] not in {q for q, _ in _p["faq"]}]
# 2026-12-08: mevcut yılbaşı yazısı 2027 menüsü ve yeni kümeye bağlantılarla güncellendi (posts_yilbasi.HUB_UPDATE)
_r = dict(_YB_HUB); _p = BY_SLUG[_r["slug"]]
_top = _r.pop("insert_top", []); _fr = _r.pop("faq_replace", {})
_p.update(_r)
if not any(h == _top[0][0] for h, _ in _p["body"]):
    _p["body"] = list(_top) + list(_p["body"])
_p["faq"] = [(q, _fr.get(q, a)) for q, a in _p["faq"]]
def strip_tags(s): return re.sub(r"<[^>]+>","",s)
def iso(d): return d  # already YYYY-MM-DD
def tr_date(d):
    months=["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
    y,m,dd=d.split("-"); return "%d %s %s"%(int(dd),months[int(m)-1],y)

SOCIAL_FOOT = (
 '<div class="bfoot-soc">'
 '<a href="%s" target="_blank" rel="noopener" aria-label="Instagram">%s</a>'
 '<a href="%s" target="_blank" rel="noopener" aria-label="Şef Instagram">%s</a>'
 '<a href="%s" target="_blank" rel="noopener" aria-label="TikTok">%s</a>'
 '<a href="%s" target="_blank" rel="noopener" aria-label="YouTube">%s</a>'
 '<a href="%s" target="_blank" rel="noopener" aria-label="WhatsApp" onclick="trackEvent(\'whatsapp_click\',{event_label:\'footer\'})">%s</a>'
 '<a href="%s" aria-label="E-posta">%s</a>'
 '</div>'%(IG,IC_IG,IGCHEF,IC_IG,TT,IC_TT,YT,IC_YT,WA,IC_WA,MAIL,IC_MAIL))

def nav_html():
    return ('<nav class="bnav">'
      '<a class="logo" href="%s/tr/" onclick="trackEvent(\'menu_click\',{event_label:\'header\',element:\'home\'})"><img src="../images/marelogo1.png" alt="Mare Gastro"></a>'
      '<div class="bnav-links">'
      '<a href="../blog/" onclick="trackEvent(\'menu_click\',{event_label:\'header\',element:\'blog\'})">Blog</a>'
      '<a href="%s" onclick="trackEvent(\'menu_click\',{event_label:\'header\',element:\'menu\'})">Menü</a>'
      '<a href="%s" class="bnav-res" onclick="trackEvent(\'menu_click\',{event_label:\'header\',element:\'reservation\'})">Rezervasyon</a>'
      '</div></nav>'%(SITE,MENU,REZ))

def footer_html():
    return ('<footer class="bfoot">'
      '<div class="bfoot-logo"><img src="../images/marelogo1.png" alt="Mare Gastro"></div>'
      '<div class="bfoot-tag">Fine Dining · Sapanca · Didi Otel Bahçesi</div>'
      + SOCIAL_FOOT +
      '<div class="bfoot-links">'
      '<a href="%s/tr/" onclick="trackEvent(\'menu_click\',{event_label:\'footer\',element:\'home\'})">Ana Sayfa</a><a href="../blog/" onclick="trackEvent(\'menu_click\',{event_label:\'footer\',element:\'blog\'})">Blog</a>'
      '<a href="%s" onclick="trackEvent(\'menu_click\',{event_label:\'footer\',element:\'menu\'})">Menü</a><a href="%s" onclick="trackEvent(\'menu_click\',{event_label:\'footer\',element:\'reservation\'})">Rezervasyon</a><a href="%s" onclick="trackEvent(\'menu_click\',{event_label:\'footer\',element:\'location\'})">Konum</a>'
      '</div>'
      '<div class="bfoot-copy">© 2026 Mare Gastro · '
      '<a href="%s" target="_blank" rel="noopener">Didi Otel</a> bünyesinde</div>'
      '</footer>'%(SITE,MENU,REZ,LOC,DIDI))

def cta_html():
    return ('<section class="bcta"><div class="bcta-inner">'
      '<h2>Masanızı <em>ayırtın</em></h2>'
      '<p>Sapanca Gölü\'nün hemen yanında, Didi Otel bahçesinde unutulmaz bir akşam için rezervasyonunuzu oluşturun.</p>'
      '<div class="bcta-btns">'
      '<a class="btn-gold" href="%s">Rezervasyon Yap</a>'
      '<a class="btn-wa" href="%s" target="_blank" rel="noopener" onclick="trackEvent(\'whatsapp_click\',{event_label:\'blog_cta\'})">%s WhatsApp</a>'
      '<a class="btn-line" href="%s">Menüyü Gör</a>'
      '</div></div></section>'%(REZ,WA,IC_WA,MENU))

def related_html(slugs):
    cards=[]
    for s in slugs:
        p=BY_SLUG[s]
        cards.append(
          '<a class="brel-card" href="../blog/%s.html">'
          '<div class="brel-card-img"><img src="../images/%s" alt="%s" loading="lazy"></div>'
          '<div class="brel-card-body"><span class="brel-card-cat">%s</span>'
          '<div class="brel-card-t">%s</div></div></a>'
          %(p["slug"],p["img"],html.escape(p["alt"]),CATS[p["cat"]],strip_tags(p["h1"])))
    return ('<section class="brel"><div class="brel-h">İlginizi Çekebilir</div>'
            '<div class="brel-grid">%s</div></section>'%"".join(cards))

def body_html(sections):
    out=[]
    for h2,paras in sections:
        out.append("<h2>%s</h2>"%h2)
        for para in paras:
            if para.strip().startswith(("<ul","<ol","<figure","<div","<blockquote")):
                out.append(para)
            else:
                out.append("<p>%s</p>"%para)
    return "\n".join(out)

def faq_accordion(faqs):
    items=[]
    for q,a in faqs:
        items.append('<details><summary>%s</summary><div class="bfaq-a">%s</div></details>'%(html.escape(q),html.escape(a)))
    return ('<section class="bfaq"><h2 class="bfaq-title">Sıkça Sorulan Sorular</h2>'
            '<div class="bfaq-sub">Mare Gastro · Sapanca</div>%s</section>'%"".join(items))

def schema_graph(p):
    url=post_url(p["slug"]); img="%s/images/%s"%(SITE,p["img"])
    blog={"@type":"BlogPosting","@id":url+"#article","headline":strip_tags(p["h1"]),
      "name":p["title"],"description":p["desc"],"image":img,"url":url,
      "datePublished":p["date"],"dateModified":p.get("updated",p["date"]),"inLanguage":"tr-TR",
      "articleSection":CATS[p["cat"]],"keywords":p["kw"],
      "mainEntityOfPage":{"@type":"WebPage","@id":url},
      "author":{"@type":"Person","name":"Doğan Anapa","jobTitle":"Yönetici Şef","url":CHEF,
        "worksFor":{"@type":"Organization","name":"Mare Gastro","url":SITE}},
      "publisher":{"@type":"Organization","name":"Mare Gastro",
        "logo":{"@type":"ImageObject","url":"%s/images/marelogo1.png"%SITE}}}
    crumb={"@type":"BreadcrumbList","itemListElement":[
      {"@type":"ListItem","position":1,"name":"Ana Sayfa","item":SITE+"/"},
      {"@type":"ListItem","position":2,"name":"Blog","item":SITE+"/blog/"},
      {"@type":"ListItem","position":3,"name":strip_tags(p["h1"]),"item":url}]}
    faq={"@type":"FAQPage","mainEntity":[
      {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p["faq"]]}
    graph=[blog,crumb,faq]+[video_schema(v) for v in p.get("videos",[])]+p.get("video_objects",[])
    return json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False,indent=1)

PAGE = """<!DOCTYPE html>
<html lang="tr">
<head>
{gtm_head}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="robots" content="index, follow, max-image-preview:large">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="keywords" content="{kw}">
<meta name="author" content="Mare Gastro">
<meta name="theme-color" content="#04080F">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Mare Gastro">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:locale" content="tr_TR">
<meta property="article:published_time" content="{date}">
<meta property="article:section" content="{cat}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="blog.css">
<script type="application/ld+json">
{schema}
</script>
</head>
<body>
{gtm_body}
{nav}
<header class="bhero">
  <nav class="bcrumb" aria-label="breadcrumb"><a href="{site}/">Ana Sayfa</a> · <a href="../blog/">Blog</a> · {cat}</nav>
  <span class="beyebrow">{cat}</span>
  <h1>{h1}</h1>
  <div class="bmeta"><span>{date_tr}</span><span class="dot"></span><span>{read} okuma</span><span class="dot"></span><span>Mare Gastro</span></div>
</header>
<figure class="bfig"><div class="bfig-inner"><img src="../images/{imgfile}" alt="{alt}"></div></figure>
<article class="bwrap">
  <p class="blead">{lead}</p>
  <div class="bbody">
{body}
  </div>
  <div class="bdivider"></div>
</article>
{faq}
{cta}
{related}
{footer}
</body>
</html>
"""

def build_post(p):
    url=post_url(p["slug"]); img="%s/images/%s"%(SITE,p["img"])
    h=PAGE.format(
      title=html.escape(p["title"]),desc=html.escape(p["desc"]),kw=html.escape(p["kw"]),
      url=url,img=img,imgfile=p["img"],alt=html.escape(p["alt"]),
      date=p["date"],date_tr=("Son güncelleme: "+tr_date(p["updated"])) if p.get("updated") else tr_date(p["date"]),read=p["read"],cat=CATS[p["cat"]],
      site=SITE,h1=p["h1"],lead=p["lead"],
      body=body_html(p["body"]),faq=faq_accordion(p["faq"]),cta=cta_html(),
      related=related_html(p["rel"]),footer=footer_html(),nav=nav_html(),
      schema=schema_graph(p),gtm_head=GTM_HEAD,gtm_body=GTM_BODY)
    with open(os.path.join(OUT,"%s.html"%p["slug"]),"w",encoding="utf-8") as f: f.write(h)

INDEX = """<!DOCTYPE html>
<html lang="tr">
<head>
{gtm_head}
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<meta name="robots" content="index, follow, max-image-preview:large">
<title>Mare Gastro Blog: Sapanca Restoran ve Fine Dining Rehberi</title>
<meta name="description" content="Sapanca'da nerede yemek yenir? Doğum günü ve yıldönümü mekanları, meze ve rakı sofrası, fine dining adabı, yol tarifi: Mare Gastro'nun Sapanca rehberi.">
<meta name="keywords" content="sapanca restoran blog, sapanca fine dining, sapanca'da ne yenir, sapanca deniz ürünleri, sapanca lüks restoran">
<meta name="author" content="Mare Gastro">
<meta name="theme-color" content="#04080F">
<link rel="canonical" href="{site}/blog/">
<link rel="alternate" hreflang="tr" href="{site}/blog/">
<link rel="alternate" hreflang="en" href="{site}/en/blog/">
<link rel="alternate" hreflang="ar" href="{site}/ar/blog/">
<link rel="alternate" hreflang="ru" href="{site}/ru/blog/">
<link rel="alternate" hreflang="x-default" href="{site}/blog/">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mare Gastro">
<meta property="og:title" content="Mare Gastro Blog: Sapanca Restoran ve Fine Dining Rehberi">
<meta property="og:description" content="Sapanca lüks restoran, fine dining ve gurme rehberi. Mare Gastro blogu.">
<meta property="og:url" content="{site}/blog/">
<meta property="og:image" content="{site}/images/og-mare-mekan.jpg">
<meta property="og:locale" content="tr_TR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{site}/images/og-mare-mekan.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400;1,500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="blog.css">
<script type="application/ld+json">
{schema}
</script>
</head>
<body>
{gtm_body}
{nav}
<header class="bidx-hero">
  <span class="beyebrow">Mare Gastro Günlüğü</span>
  <h1>Sapanca'da <em>Lezzet</em> Rehberi</h1>
  <p>Gölün hemen yanında fine dining, taze deniz ürünleri, şef hikâyeleri ve Sapanca'da gurme bir hayata dair her şey. <a href="{site}/menu/">Menü</a> · <a href="{site}/fotograflar.html">Fotoğraflar</a> · <a href="{site}/tr/#reservation">Rezervasyon</a></p>
</header>
<main class="bidx-grid">
{cards}
</main>
{footer}
</body>
</html>
"""

def build_index():
    ordered = sorted(POSTS, key=lambda p: p["date"], reverse=True)
    cards=[]
    for p in ordered:
        cards.append(
          '<a class="bidx-card" href="%s.html">'
          '<div class="bidx-card-img"><img src="../images/%s" alt="%s" loading="lazy"></div>'
          '<div class="bidx-card-body"><span class="bidx-card-cat">%s</span>'
          '<div class="bidx-card-t">%s</div><div class="bidx-card-d">%s</div>'
          '<span class="bidx-card-more">Yazıyı Oku →</span></div></a>'
          %(p["slug"],p["img"],html.escape(p["alt"]),CATS[p["cat"]],strip_tags(p["h1"]),html.escape(p["desc"])))
    itemlist={"@context":"https://schema.org","@type":"CollectionPage",
      "name":"Mare Gastro Blog","url":SITE+"/blog/",
      "mainEntity":{"@type":"ItemList","itemListElement":[
        {"@type":"ListItem","position":i+1,"url":post_url(p["slug"]),"name":strip_tags(p["h1"])}
        for i,p in enumerate(ordered)]}}
    h=INDEX.format(site=SITE,nav=nav_html(),footer=footer_html(),cards="\n".join(cards),
      schema=json.dumps(itemlist,ensure_ascii=False,indent=1),gtm_head=GTM_HEAD,gtm_body=GTM_BODY)
    with open(os.path.join(OUT,"index.html"),"w",encoding="utf-8") as f: f.write(h)

def build_sitemap():
    root=os.path.dirname(OUT)
    langs=["tr","en","ar","ru"]
    alts="".join('<xhtml:link rel="alternate" hreflang="%s" href="%s/%s/"/>'%(l,SITE,l) for l in langs)
    alts+='<xhtml:link rel="alternate" hreflang="x-default" href="%s/"/>'%SITE
    entries=[]
    # Açılış + dil ana sayfaları (hepsi aynı hreflang alternatif setini paylaşır)
    for u,pr in [(SITE+"/","1.0")]+[("%s/%s/"%(SITE,l),"0.9") for l in langs]:
        entries.append('<url><loc>%s</loc>%s<changefreq>weekly</changefreq><priority>%s</priority></url>'%(u,alts,pr))
    entries.append('<url><loc>%s/blog/</loc><changefreq>weekly</changefreq><priority>0.8</priority></url>'%SITE)
    for p in POSTS: entries.append('<url><loc>%s</loc><changefreq>monthly</changefreq><priority>0.7</priority></url>'%post_url(p["slug"]))
    xml='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">%s</urlset>\n'%"".join(entries)
    with open(os.path.join(root,"sitemap.xml"),"w",encoding="utf-8") as f: f.write(xml)
    ai_bots = ["GPTBot","ChatGPT-User","OAI-SearchBot","ClaudeBot","anthropic-ai",
               "PerplexityBot","Google-Extended","Applebot-Extended","CCBot","Bytespider"]
    robots = ("User-agent: *\nAllow: /\nDisallow: /admingiris/\n\n"
              + "".join("User-agent: %s\nAllow: /\nDisallow: /admingiris/\n\n" % b for b in ai_bots)
              + "Sitemap: %s/sitemap.xml\n" % SITE)
    with open(os.path.join(root,"robots.txt"),"w",encoding="utf-8") as f: f.write(robots)

def build_llms_txt():
    root = os.path.dirname(OUT)
    lines = [
        "# Mare Gastro",
        "",
        "> Sapanca Gölü'nün hemen yanında, Didi Otel bahçesinde bir fine dining restoranı. "
        "Ege ve Akdeniz mutfağı, taze deniz ürünleri, Yönetici Şef Doğan Anapa imzasıyla. "
        "Salı'dan Pazar'a 09:00–00:00 arası açık; Pazartesi kapalı.",
        "",
        "## Temel Bilgiler",
        "- Konum: Didi Otel bahçesi, Sapanca, Sakarya, Türkiye — gölün hemen yanında",
        "- Açılış saatleri: Salı–Pazar 09:00–00:00, Pazartesi kapalı",
        "- Rezervasyon: %s (üç adımlı form, WhatsApp onaylı)" % REZ,
        "- WhatsApp: %s" % WA,
        "- Menü: %s" % MENU,
        "- Instagram: %s" % IG,
        "- TikTok: %s" % TT,
        "- YouTube: %s" % YT,
        "",
        "## Diller",
        "- Türkçe: %s/tr/" % SITE,
        "- English: %s/en/" % SITE,
        "- العربية: %s/ar/" % SITE,
        "- Русский: %s/ru/" % SITE,
        "",
        "## Blog — Sapanca Rehberi (%d yazı)" % len(POSTS),
    ]
    for p in POSTS:
        lines.append("- [%s](%s): %s" % (strip_tags(p["h1"]), post_url(p["slug"]), p["desc"]))
    lines.append("")
    open(os.path.join(root, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines))

if __name__=="__main__":
    for p in POSTS: build_post(p)
    build_index(); build_sitemap(); build_llms_txt()
    print("Built %d posts + index + sitemap + robots"%len(POSTS))
