import math as _m
S = 4
_p = lambda c, r, t: (c[0] + r * _m.cos(_m.radians(t)), c[1] - r * _m.sin(_m.radians(t)))
def _dl(c, r, a, b, f, w=2.6, st=K.C): (x1, y1), (x2, y2) = _p(c, r, a), _p(c, r, b); return f'<path d="M{c[0]:.1f} {c[1]:.1f}L{x1:.1f} {y1:.1f}A{r} {r} 0 0 0 {x2:.1f} {y2:.1f}Z" fill="{f}" stroke="{st}" stroke-width="{w}" stroke-linejoin="round"/>'
def _yel(ad, cx, cy, r, a, ac, f, n, dx, dy):
    c = (cx * S, cy * S); r *= S; ic = "".join(f'<path d="M{_p(c, r * k, a)[0]:.1f} {_p(c, r * k, a)[1]:.1f}A{r * k} {r * k} 0 0 0 {_p(c, r * k, a + ac)[0]:.1f} {_p(c, r * k, a + ac)[1]:.1f}" fill="none" stroke="{n}" stroke-width="{w}"/>' for k, w in ((.9, 9), (.74, 3), (.66, 3)))
    return _dl(c, r, a, a + ac, f) + ic + _dl(c, r, a, a + ac, "none") + f'<circle cx="{c[0]}" cy="{c[1]}" r="5" fill="{K.C}"/>' + K.yaz(c[0] + dx * S, c[1] + dy * S + 6, ad, 20, K.K, w=700)
# K 70, L 110, M 45, N 135, P 90 derece
_yy = K.svg(174 * S, 72 * S, _yel("K", 8, 33, 30, 15, 70, "#cfe0ff", "#2563eb", 0, 4.5) + _yel("L", 78, 29, 22, 40, 110, "#ffe3b0", "#f59e0b", 0, 5) + _yel("M", 127, 34, 39, 4, 45, "#c9ecd9", "#15936b", -4.5, 0) + _yel("N", 48, 62, 23, 5, 135, "#f8cfd7", "#d9465f", 0, 5) + _yel("P", 112, 65, 27, 38, 90, "#dfd6f5", "#7c5cc4", 0, 5))
_o = lambda x: K.cz(x, 80, x + 24, 80, K.M, 3) + f'<path d="M{x + 32} 80l-12 -7v14Z" fill="{K.M}"/>'
_c0, _c1, _c2 = (12, 126), (160, 126), (308, 126)
_t = _m.tan(_m.radians(22.5)) * 92
_g = f'<rect x="12" y="34" width="92" height="92" fill="#fff8e6" stroke="{K.C}" stroke-width="2.2"/>' + K.cz(12, 126, 104, 34, "#5b6b7a", 2, "7 5") + _o(114) + f'<path d="M160 126H252V34Z" fill="#fff3c9" stroke="{K.C}" stroke-width="2.2"/>' + K.cz(160, 126, 252, 126 - _t, "#5b6b7a", 2, "7 5") + _o(262) + f'<path d="M308 126H400V{126 - _t:.1f}Z" fill="#f7c948" stroke="{K.C}" stroke-width="2.2"/>' + K.yaz(58, 152, "kare kâğıt", 18) + K.yaz(206, 152, "bir kez katla", 18) + K.yaz(354, 152, "bir daha: 1 dilim", 18, w=700)
E = dict(kod="MAT.5.3.3", sinif=5, cikti="Açıları ölçmek için matematiksel araç ve teknolojiden yararlanabilme", tur="Keşif (konudan önce)", ad="Yelpaze Ne Kadar Açıldı?", calisma="İkili çalışma", sure="10 dakika",
 amac="Yelpazelerin açıklığını önce gözle, sonra kendi yaptığımız kâğıt dilimle karşılaştırmak.",
 giris="<p>Yelpaze ustası Nesrin'in tezgâhında beş yelpaze durmaktadır. Müşteriler \"en çok açılanı\" istemektedir.</p><p>Nesrin, açıklığı ölçmek için kare bir kâğıdın köşesini çizimdeki gibi iki kez katlayıp bir <b>dilim</b> yapmıştır. Siz de bir dilim yapınız.</p>",
 gorsel=K.svg(436, 168, _g), gorsel_mm=78,
 gorevler=[
  ("GÖZLE SIRALA", "Yelpazeleri en az açılandan en çok açılana doğru sıralayınız. Sıralarken hiçbir araç kullanmayınız.", [("svg", _yy, 174), ("tablo", ["En az açılan", "2.", "3.", "4.", "En çok açılan"], [[C("M"), C("K"), C("P"), C("L"), C("N")]], [1, 1, 1, 1, 1], 7.5)], "Bu görevde her sıralama kabul edilir; doğru sıra M, K, P, L, N'dir."),
  ("TAHMİN ET, DİLİMLE DENE", "Önce tahmin ve gerekçe sütunlarını doldurunuz. Sonra dilimi yelpazenin içine yan yana yerleştirip sayınız.", [("tablo", ["Yelpaze", "Tahminim: kaç dilim?", "Gerekçem", "Dilimle bulduğum", "Konu sonunda: Düzeltmem"], [["K", C("Serbest"), C("Serbest"), C("3'ten biraz çok"), C("70°")], ["L", C("Serbest"), "", C("5'e çok yakın"), C("110°")], ["M", C("Serbest"), "", C("2"), C("45°")], ["N", C("Serbest"), "", C("6"), C("135°")], ["P", C("Serbest"), "", C("4"), C("90°")]], [1, 1.9, 3, 1.9, 2.3], 7.5)], "Son sütun konu bitince, açıölçerle doldurulur."),
  ("NE FARK ETTİNİZ?", "Çıtaları en uzun olan M, en çok açılan yelpaze midir, neden? Dilimler tam sığmadığında açıklığı daha kesin söylemek için ne yapardınız?", [("satir", 3)], "M en çok açılan değildir. Çıtaları en uzundur ama yalnız 2 dilim açılmıştır. Açıklık çıta uzunluğuna bağlı değildir.<br>Dilim K ve L'ye tam sığmaz. Örnek: Dilimi bir kez daha katlardım. Daha küçük ve eş bir birim isteyen her yanıt kabul edilir.")],
 ogretmen=[("Dersteki yeri", "Açı ölçmeye geçmeden hemen önce yapılır, puanlanmaz. Öğrenci kâğıdında \"derece\" ve \"açıölçer\" sözcükleri bilerek geçmez; siz de konu sonuna kadar kullanmayınız."),
  ("Hazırlık", "Her ikiliye kenarı 6-7 cm olan bir kare kâğıt veriniz. Kâğıdı renkli ya da koyu gri bastırınız. Yelpazelerin rengi yalnız ayırt etmek içindir."),
  ("Uygulama", ["1 dk: Dilim katlanır.", "2 dk: 1. görev bireysel yapılır, sıralamalar ikilide karşılaştırılır.", "4 dk: 2. görev. Biri dilimi tutar, öteki kalemle yerini işaretler.", "3 dk: 3. görev konuşulur, yazılır."]),
  ("Geri dönüş", "Açıölçer işlendikten sonra son sütun doldurulur. Çıtalar kısa gelirse cetvelle uzatılır. Bir dilim 22 buçuk derecedir: dik köşe iki kez ikiye bölünmüştür. Öğrenci 1. görevdeki sırasını bu ölçülerle yeniden denetler."),
  ("Olası yanılgılar ve sorulacak soru", ["Çıtası uzun olan yelpazeyi daha açık sanır. Sorunuz: M'nin çıtalarını yarısından keserseniz içine giren dilim sayısı değişir mi?", "Yelpazenin uçları arasındaki uzaklığı karşılaştırır. Sorunuz: Dilimin sivri köşesini nereye koymalısınız?", "Dönük duran P'yi dik köşe saymaz. Sorunuz: Kâğıdı çevirince içine giren dilim sayısı değişir mi?"]),
  ("Destek", "Sıralamada zorlanan öğrenci önce kare kâğıdın köşesini yelpazelere koyar ve \"köşeden az, köşe kadar, köşeden çok\" diye ayırır."),
  ("Zenginleştirme", "Dilimi bir kez daha katlayıp K ve L'yi yeniden ölçsünler. K'ye 6'dan biraz çok, L'ye 10'dan biraz az küçük dilim sığar."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.5.3.3. Bağlam kurgudur.")])
