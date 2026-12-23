def kutu(a, b, c, x, y, k, kup=(), renk=("#ffe3b0", "#f7c948", "#e0a92e"), dolgu="none"):
    """Saydam açık kutu: (x, y) ön yüzün sol alt köşesi; a en, b derinlik, c yükseklik; ayrıtlarda birim çentikleri; kup: [(i, j, z)] içteki küpler"""
    p = lambda i, j, z: (x + (i + .42*j)*k, y - (z + .36*j)*k); o = ""
    pg = lambda L, f, s=K.C, w=1.3: f'<polygon points="{" ".join(f"{q[0]:.1f},{q[1]:.1f}" for q in L)}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round"/>'
    cz = lambda s, e, w=2, d="", r=K.C: K.cz(*p(*s), *p(*e), r, w, d)
    o += pg([p(0,0,0), p(a,0,0), p(a,b,0), p(0,b,0)], "#f3f6fb", "none") + pg([p(0,b,0), p(a,b,0), p(a,b,c), p(0,b,c)], dolgu, "none")
    o += cz((0,b,0), (a,b,0), 1.4, "6 4") + cz((0,b,0), (0,b,c), 1.4, "6 4") + cz((0,0,0), (0,b,0), 1.4, "6 4")
    for i, j, z in sorted(kup, key=lambda q: (-q[1], q[2], q[0])):
        o += pg([p(i,j,z), p(i+1,j,z), p(i+1,j,z+1), p(i,j,z+1)], renk[0]) + pg([p(i,j,z+1), p(i+1,j,z+1), p(i+1,j+1,z+1), p(i,j+1,z+1)], renk[1]) + pg([p(i+1,j,z), p(i+1,j+1,z), p(i+1,j+1,z+1), p(i+1,j,z+1)], renk[2])
    for s, e in (((0,0,0),(a,0,0)), ((0,0,0),(0,0,c)), ((a,0,0),(a,0,c)), ((0,0,c),(a,0,c)), ((a,0,0),(a,b,0)), ((a,b,0),(a,b,c)), ((0,0,c),(0,b,c)), ((a,0,c),(a,b,c)), ((0,b,c),(a,b,c))): o += cz(s, e)
    for i in range(1, a): q = p(i,0,0); o += K.cz(q[0], q[1], q[0], q[1]+8, K.K, 2)
    for i in range(1, c): q = p(0,0,i); o += K.cz(q[0]-8, q[1], q[0], q[1], K.K, 2)
    for i in range(1, b): q = p(a,i,0); o += K.cz(q[0], q[1], q[0]+8, q[1]+3, K.K, 2)
    return o
k = 27
tb = lambda a, b, c: [(i, j, 0) for i in range(a) for j in range(b)] + [(0, b-1, z) for z in range(1, c)]
mavi = "#e3f2fb"
dort = K.svg(740, 168, "".join(kutu(a, b, c, x, 126, k, tb(a, b, c), dolgu=mavi) + K.yaz(x + a*k/2, 160, ad, 20, K.K, w=700) for a, b, c, x, ad in ((3, 2, 2, 20, "I"), (4, 3, 2, 160, "II"), (5, 2, 3, 352, "III"), (4, 4, 3, 560, "IV"))))
def balik(x, y, r, s=1): return f'<g transform="translate({x} {y}) scale({s} 1)"><path d="M-14 0l-13 -9v18Z" fill="{r}"/><ellipse rx="17" ry="9" fill="{r}"/><circle cx="9" cy="-2" r="1.8" fill="#fff"/></g>'
def vitrin():
    x, y, w, h, dx, dy = 50, 78, 220, 146, 60, 42; g = K.C
    o = f'<polygon points="{x},{y+22} {x+dx},{y+22-dy} {x+w+dx},{y+22-dy} {x+w},{y+22}" fill="#bfe3f5"/>' + K.dik(x, y+22, w, h-22, "#d6eefa") + f'<polygon points="{x+w},{y+22} {x+w+dx},{y+22-dy} {x+w+dx},{y+h-dy} {x+w},{y+h}" fill="#aed8ee"/>' + K.dik(x, y+h-9, w, 9, "#f3d9a4")
    o += f'<path d="M{x+30} {y+h-9}q-12 -30 2 -58M{x+38} {y+h-9}q10 -24 0 -46" fill="none" stroke="#15936b" stroke-width="4"/>' + balik(130, 150, "#f59e0b") + balik(205, 180, "#d9465f", -1) + balik(180, 128, "#7c5cc4")
    o += K.dik(x, y, w, h, "none", g, sw=2.4) + f'<path d="M{x} {y}l{dx} {-dy}h{w}l{-dx} {dy}M{x+w+dx} {y-dy}v{h}l{-dx} {dy}" fill="none" stroke="{g}" stroke-width="2.4"/>'
    return K.svg(400, 262, o + K.yaz(x+w/2, y+h+26, "60 cm", 19, w=700) + K.yaz(x+w+38, y+h-6, "30 cm", 19, a="start", w=700) + K.yaz(x+w+dx+6, y+36, "40 cm", 19, a="start", w=700))
E = dict(kod="MAT.7.4.4", sinif=7, cikti="Dikdörtgenler prizmasının hacim bağıntısını değerlendirebilme", tur="Yapılandırma (konu sırasında)", ad="Akvaryumcunun Küp Hesabı", calisma="Grup çalışması (3-4 kişi)", sure="30 dakika",
 amac="Kutuları küplerle doldurup hacmi küpleri tek tek saymadan bulmanın yolunu keşfetmek.",
 giris="<p>Akvaryumcu Deniz, camdan akvaryum yapıp satmaktadır. Müşterileri her akvaryumun ne kadar yer kapladığını sormaktadır.</p><p>Deniz önce küçük modelleri birimküplerle doldurup saymıştır. Vitrindeki büyük akvaryumu ise 1 cm³'lük küplerle doldurması günler sürecektir. Ona daha kısa bir yol gerekmektedir.</p>",
 gorsel=vitrin(), gorsel_mm=66, kes=3,
 gorevler=[
  ("TABANI DÖŞE, KATLARI SAY", "Modellerin yalnız tabanı ve bir köşesi küplerle döşenmiştir. Kalan boşluğu zihninizde ya da küplerle doldurup tabloyu tamamlayınız.", [("svg", dort, 172), ("tablo", ["Model", "Tabanın kenarları (birim)", "Tabanın alanı (birimkare)", "Bir kattaki küp", "Yükseklik (birim)", "Toplam küp"], [[O(z) for z in ("I", "3 ve 2", "6", "6", "2", "12")], ["II"] + [C(z) for z in ("4 ve 3", "12", "12", "2", "24")], ["III"] + [C(z) for z in ("5 ve 2", "10", "10", "3", "30")], ["IV"] + [C(z) for z in ("4 ve 4", "16", "16", "3", "48")]], [.8, 1.7, 1.7, 1.3, 1.3, 1.3], 8.5)], None),
  ("ÇEVİR, YENİDEN SAY", "II numaralı modeli küplerle kurunuz. Modeli başka yüzlerinin üzerine oturtup her duruşta katları yeniden sayınız.", [("tablo", ["Alta gelen yüz", "Bir kattaki küp", "Kat sayısı", "Toplam küp"], [["4 × 3'lük yüz", C("12"), C("2"), C("24")], ["4 × 2'lik yüz", C("8"), C("3"), C("24")], ["3 × 2'lik yüz", C("6"), C("4"), C("24")]], [1.6, 1.3, 1.3, 1.3], 8), ("metin", "Değişenleri ve değişmeyeni yazınız."), ("satir", 2)], "Bir kattaki küp sayısı ve kat sayısı değişir. Toplam küp sayısı değişmez, çünkü küp eklenmemiş ya da alınmamıştır."),
  ("DENİZ'E KISA YOL", "Küpleri tek tek saymadan hacmi bulmanın yolunu bir cümleyle yazınız. Bu yolun neden işe yaradığını kat düşüncesiyle açıklayınız.", [("satir", 4)], "Hacim, taban alanı ile yüksekliğin çarpımına eşittir. Taban alanı bir kata sığan küp sayısını, yükseklik kat sayısını verir. \"Üç ayrıtı çarparız.\" cümlesi de kabul edilir; hangi iki ayrıtın tabanı verdiği sorulur."),
  ("GERÇEK ÖLÇÜLERLE SINA", "Yolunuzla üç hacmi bulunuz. Sonra başka bir yüzü taban alıp sonucu denetleyiniz.", [("tablo", ["", "Ayrıtlar (cm)", "Kendi yolumla hacim (cm³)", "Başka bir yüzü taban alınca (cm³)"], [["Vitrindeki akvaryum", "Taban 60 ve 30, yükseklik 40", C("1800 · 40 = 72 000"), C("2400 · 30 = 72 000")], ["Kare tabanlı akvaryum", "Taban 25 ve 25, yükseklik 32", C("625 · 32 = 20 000"), C("800 · 25 = 20 000")], ["Vitrindekinin tabanına serilen kum", "Taban 60 ve 30, yükseklik 2,5", C("1800 · 2,5 = 4500"), C("150 · 30 = 4500")]], [1.8, 2, 2.2, 2.2], 14)], "Kumda yükseklik doğal sayı değildir ama yol yine işler: iki tam kat ve bir yarım kat vardır, 1800 + 1800 + 900 = 4500."),
  ("MÜŞTERİNİN SORUSU", "Bir müşteri, taban alanı vitrindekinin iki katı, yüksekliği yarısı olan bir akvaryum istiyor. Hacmin nasıl değişeceğini önce tahmin edip sonra hesaplayınız.", [("metin", "Tahminim: …………………………………………………………………………"), ("bos", 30)], "Hacim değişmez: 3600 · 20 = 72 000 cm³. Bir kattaki küp iki katına çıkar, kat sayısı yarıya iner."),
  ("KENDİ AKVARYUMUN", "Hacmi 48 000 cm³ olan iki farklı akvaryum tasarlayınız. Yükseklikleri 25 cm ile 40 cm arasında olsun.", [("metin", "Akvaryumları çizip ayrıtlarını üzerine yazınız. Hangisini seçeceğinizi nedeniyle belirtiniz."), ("bos", 62)], "Örnekler: 40 × 40 × 30; 50 × 32 × 30; 64 × 30 × 25. Çarpımı 48 000 olan ve yüksekliği 25 ile 40 arasında kalan her ölçü kabul edilir. Seçim serbesttir; örneğin \"64 cm'lik olan duvar dibine sığar.\" gibi bir neden beklenir.")],
 ogretmen=[("Süreç", "a) Birimküp ölçüt alınır, b) küpler sayılır (1), c) toplam küp ile ayrıtlar karşılaştırılır (1 ve 2), ç) taban alanı ile yüksekliğin çarpımına ulaşılır (3) ve bu yol sınanır (4, 5, 6)."),
  ("Hazırlık", "Her gruba 24 eş küp verilir. Küpler 2. görevde kullanılır. 1. görevde zorlanan grup modeli küplerle kurar."),
  ("Uygulama", ["8 dk: 1. görevde satırlar bölüşülür, sonra karşılaştırılır.", "5 dk: 2. görev küplerle yapılır.", "4 dk: 3. görev. Önce herkes kendi cümlesini yazar, sonra grup uzlaşır. \"Hacim bağıntısı\" sözü bundan sonra kullanılır.", "5 dk: 4. görev.", "3 dk: 5. görev.", "5 dk: 6. görev. Tasarımlar gruplar arasında değişilip denetlenir."]),
  ("Olası yanılgılar ve sorulacak soru", ["Yalnız görünen küpleri sayar. Sorunuz: Üst katlar da tabandaki gibi dolsa kaç küp olur?", "Taban alanı yerine tabanın çevresini kullanır. Sorunuz: Tabandaki küpleri sayınca kaç buldunuz, çevre kaç birim?", "Yüksekliği hep en uzun ayrıt sanır. Sorunuz: Modeli çevirince yükseklik hangi ayrıt oldu?"]),
  ("Kabul edilen farklı yanıtlar", "3. görevde \"bir kattaki küp sayısı × kat sayısı\" yanıtı doğrudur. Öğrenciden bunu taban alanı ve yükseklik sözcükleriyle yeniden söylemesi istenir."),
  ("Destek", "1. görevde öğrenci önce tek katı kurar, sonra aynı kattan üst üste koyar ve her katta toplamı yazar."),
  ("Zenginleştirme", "Bütün ayrıtları iki katına çıkarılan akvaryumun hacmini araştırsınlar: 72 000 · 8 = 576 000 cm³."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.7.4.4. Ölçüler kurgudur, cam kalınlığı hesaba katılmaz.")])
