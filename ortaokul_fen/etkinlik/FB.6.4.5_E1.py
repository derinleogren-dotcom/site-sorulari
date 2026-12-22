import math
SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def cark(renk):
    n = len(renk); s = '<svg viewBox="-26 -26 52 52" width="13mm" style="vertical-align:middle;margin-right:2mm">'
    for i, r in enumerate(renk):
        a, b = [math.radians(360 / n * k - 90) for k in (i, i + 1)]
        s += f'<path d="M0 0L{24*math.cos(a):.2f} {24*math.sin(a):.2f}A24 24 0 0 1 {24*math.cos(b):.2f} {24*math.sin(b):.2f}Z" fill="{r}" stroke="#555" stroke-width=".7"/>'
    return s + '<circle r="2.2" fill="#333"/></svg>'
Y7 = ["#e02b2b", "#f28c1e", "#f7dd2e", "#3aa84a", "#3fb8e6", "#2a4fb5", "#7d3fa8"]; KS = ["#e02b2b", "#f7dd2e"] * 3; KYM = ["#e02b2b", "#2fa845", "#2a4fd0"] * 2
h = lambda r, m: f'<div style="display:flex;align-items:center;text-align:left"><div>{cark(r)}</div><div>{m}</div></div>'
ZEMIN = '''<svg viewBox="0 0 720 190" preserveAspectRatio="xMidYMid meet"><g><circle cx="60" cy="42" r="20" fill="#ffd84d" stroke="#d99a00" stroke-width="1.5"/><path d="M60 10v-6M60 74v6M28 42h-6M92 42h6M37 19l-4-4M83 65l4 4M83 19l4-4M37 65l-4 4" stroke="#d99a00" stroke-width="2.4"/><text x="60" y="100" font-size="14" text-anchor="middle">Güneş</text>
<g fill="#cfe8f7" stroke="#3b7ea6" stroke-width="1.6"><circle cx="430" cy="60" r="13"/><circle cx="470" cy="92" r="13"/><circle cx="418" cy="112" r="13"/></g><text x="444" y="150" font-size="14" text-anchor="middle">Su damlaları</text><path d="M590 166q18-20 36 0q-18 20-36 0z" fill="#fff" stroke="#444" stroke-width="2" transform="translate(-300 -10)"/><circle cx="308" cy="156" r="6" fill="#444"/><text x="308" y="186" font-size="14" text-anchor="middle">Göz</text></g></svg>'''
E = dict(
 kod="FB.6.4.5", sinif=6, tur="Keşif (konudan önce)", baslik="Rüzgâr Çıkınca Renkler Nereye Gitti?", bicim="İkili çalışma", sure="10 dakika",
 kazanim="Beyaz ışığın tüm ışık renklerinin bileşiminden oluştuğuna ilişkin bilimsel çıkarım yapabilme",
 amac="Dönen renkli çarkların görünüşünü gözlemek, nedeniyle ilgili bir tahmin ortaya koymak.",
 istem={"FB.6.4.5_E1_G1": "A seaside promenade with an old street vendor and a wooden cart. On the cart exactly two large identical round flat disc-shaped pinwheels stand on sticks, side by side, at the same height, both seen straight from the front. LEFT disc: completely still, divided like a pie into seven equal bright sectors in this order: red, orange, yellow, green, light blue, dark blue, purple; sheltered from the wind by the cart's awning. RIGHT disc: spinning very fast in the wind, so that no separate colours or sectors can be seen; its whole face looks one even pale greyish-white, with faint circular motion lines. A girl points at the right disc in surprise; her scarf and the vendor's coat blow to the right in the wind." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.4.5_E1_G1", en=72, metin="<p>Sahilde rüzgâr çarkı satan Hüseyin Amca, arabasına birbirinin eşi iki çark takmış. İkisi de aynı renklere boyalı. Biri tentenin arkasında duruyor. Öteki rüzgârı yakalayınca hızla dönmeye başlıyor.</p><p>Nehir dönen çarka bakıp şaşırıyor: “Bunun renkleri nereye gitti?”</p>"),
  dict(t="gorev", no=1, tur="Gözlem", k="Görseldeki iki çarkı karşılaştırınız. Farkları yazınız.", satir=2,
       cev="Duran çarkta yedi renk ayrı ayrı görünüyor. Dönen çarkta renkler seçilmiyor, çark beyaza yakın, açık gri görünüyor."),
  dict(t="gorev", no=2, tur="Tahmin et, sonra dene", k="Çarkları kalemle ya da iple döndüreceksiniz. Önce ilk iki sütunu doldurunuz, sonra deneyip gördüğünüzü yazınız.",
       tablo=dict(yuk=14.5, gen=["56mm", "28mm", "34mm", "34mm", ""], bas=["Çark", "Tahminim: Ne renk görünür?", "Gerekçem", "Denedim, gördüğüm", "Konu sonunda: Düzeltmem"], satir=[
        [h(Y7, "Yedi renk, <b>yavaş</b>"), ("?", "Serbest"), ("?", "Serbest"), ("?", "Renkler ayrı ayrı seçilir."), ("?", "Konu bitince")],
        [h(Y7, "Yedi renk, <b>hızlı</b>"), ("?", ""), ("?", ""), ("?", "Beyaza yakın, açık gri"), ("?", "")],
        [h(KS, "Kırmızı ve sarı, <b>hızlı</b>"), ("?", ""), ("?", ""), ("?", "Turuncu"), ("?", "")],
        [h(KYM, "Kırmızı, yeşil, mavi, <b>hızlı</b>"), ("?", ""), ("?", ""), ("?", "Tek renk, grimsi"), ("?", "")]])),
  dict(t="gorev", no=3, tur="Düşünceni çiz", k="Güneşli günde bahçe hortumundan su püskürtünce damlaların arasında renkli bir şerit belirir. Bu renkler nereden geliyor? Tahmininizi oklarla çiziniz.", kutu=42, zemin=ZEMIN,
       cev="Bu aşamada her gerekçeli çizim kabul edilir. Konu sonunda beklenen: Renkler suyun boyası değildir. Güneş’ten gelen ışık bütün renkleri içinde taşır; damlalardan geçince renkler ayrılır ve göze ulaşır."),
 ]],
 ogretmen=[
  ("Dersteki yeri", "Beyaz ışık konusundan hemen önce yapılır, puanlanmaz. “Beyaz ışık”, “ışığın birleşmesi” ve “Newton çarkı” sözleri kâğıtta bilerek yoktur; tahminler görülmeden siz de kullanmayınız."),
  ("Hazırlık", ["Her ikiliye 10 cm çapında üç karton çark: yedi renkli, kırmızı ve sarı, kırmızı yeşil mavi. Bölümler eşit olsun.", "Çarkın ortasından kurşun kalem geçirip topaç gibi çeviriniz ya da iki delikten ip geçirip çekiniz. Kalemi avuçlarınızın arasında hızla yuvarlamak da olur.", "Boyaları açık ve parlak seçiniz. Koyu boya sonucu griye çeker. Önceden deneyiniz."]),
  ("Beklenen açıklama", "Çark hızlanınca göz renkleri ayrı ayrı seçemez; renkli ışıkları birlikte algılar. Bütün renkler birlikte beyaza yakın görünür. Çark tam beyaz olmaz, çünkü boyalar ışığın bir bölümünü soğurur. Güneş ışığı ve beyaz ışık, bütün ışık renklerinin bileşimidir."),
  ("Olası yanılgılar ve sorulacak soru", ["“Boyalar birbirine karıştı.” Sorunuz: Çark durunca renkler neden yine yerli yerinde?", "“Damlalar renkli.” Sorunuz: Hortumun suyunu bardağa koysan ne renk görürsün?", "“Hızlı dönen her çark beyaz olur.” Sorunuz: Kırmızı ve sarı çark ne renk oldu?"]),
  ("Geri dönüş", "Beyaz ışığın bileşimi işlendikten sonra 2. görevin son sütunu doldurulur, 3. görevdeki çizim farklı renk kalemle düzeltilir."),
  ("Kabul edilen farklı yanıtlar", "Dönen çark için “gri”, “krem”, “soluk beyaz” denebilir. Boyaya göre hafif renk kalabilir; öğrenci gördüğünü yazar."),
  ("Destek", "Tahmin yazamayan öğrenci düşündüğü rengi hücreye boyayabilir; gerekçesini sözlü alınız."),
  ("Zenginleştirme", "Kendi seçtikleri iki renkle çark yapıp dönerken görünecek rengi önce tahmin etsinler."),
  ("Dayanak", "Program FB.6.4.5. Rüzgâr çarkı satıcısı kurgudur; gözlemler sınıfta denenerek görülebilir."),
 ])
