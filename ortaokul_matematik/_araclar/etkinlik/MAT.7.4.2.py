k = 30
def acinim(D, x, y, ad="", r="#a9c1f7"):
    o = "".join(K.dik(x + a*k, y + b*k, w*k, h*k, r, K.C, sw=2.2) + "".join(K.cz(x + (a+i)*k, y + b*k, x + (a+i)*k, y + (b+h)*k, "#6f8fd6", .9, "3 3") for i in range(1, w)) + "".join(K.cz(x + a*k, y + (b+i)*k, x + (a+w)*k, y + (b+i)*k, "#6f8fd6", .9, "3 3") for i in range(1, h)) for a, b, w, h in D)
    return o + (K.yaz(x + max(a+w for a, b, w, h in D)*k/2, y - 12, ad, 19, K.K, w=700) if ad else "")
# (x, y, en, boy) dikdörtgenleri: 3 x 2 x 1'lik kutu
N1 = [(1, 0, 3, 1), (1, 1, 3, 2), (1, 3, 3, 1), (1, 4, 3, 2), (0, 1, 1, 2), (4, 1, 1, 2)]
N2 = [(1, 0, 3, 1), (1, 1, 3, 2), (1, 3, 3, 1), (1, 4, 3, 2), (0, 1, 1, 2), (0, 4, 1, 2)]
N3 = [(1, 0, 3, 2), (1, 2, 3, 1), (1, 3, 3, 2), (1, 5, 3, 1), (4, 2, 2, 1), (0, 3, 1, 2)]
N4 = [(1, 0, 3, 2), (1, 2, 3, 2), (1, 4, 3, 1), (1, 5, 3, 1), (0, 0, 1, 2), (4, 0, 1, 2)]
dort = K.svg(710, 222, acinim(N1, 8, 32, "I") + acinim(N2, 192, 32, "II") + acinim(N3, 346, 32, "III") + acinim(N4, 552, 32, "IV"))
NO = [(0, 1, 3, 2), (3, 1, 1, 2), (4, 1, 3, 2), (7, 1, 1, 2), (0, 0, 3, 1), (4, 3, 3, 1)]
kareli = K.izgara(8, 24, kare=30)
sar = lambda s, mm, n="": (f"<style>.{n}{{display:none}}</style>" if n else "") + f'<div class="svg" style="width:{mm}mm;margin:1mm auto">{s}</div>'  # n: öğretmen kâğıdında gizlenecek boş çizimin adı
gor = lambda s, n: f'<div class="{n}">{s}</div>'
def sandik():
    x, y, w, h, d = 40, 110, 230, 110, 70
    o = f'<polygon points="{x},{y} {x+d},{y-46} {x+w+d},{y-46} {x+w},{y}" fill="#e3c39a" stroke="{K.C}" stroke-width="2.2"/><polygon points="{x+w},{y} {x+w+d},{y-46} {x+w+d},{y+h-46} {x+w},{y+h}" fill="#a87848" stroke="{K.C}" stroke-width="2.2"/>' + K.dik(x, y, w, h, "#c99a64", K.C, sw=2.2)
    o += K.cz(x, y+26, x+w, y+26, K.C, 1.6) + K.cz(x+w, y+26, x+w+d, y-20, K.C, 1.6) + K.dik(x+w/2-11, y+18, 22, 22, "#f7c948", K.C, 3, 1.6)
    for i in (1, 2, 3): o += f'<path d="M{x+14} {y+30+i*20}q50 -9 100 0t100 0" fill="none" stroke="#a87848" stroke-width="1.5"/>'
    return K.svg(400, 270, o + K.yaz(x+w/2, y+h+26, "90 cm", 19, w=700) + K.yaz(x+w+48, y+h+2, "50 cm", 19, a="start", w=700) + K.yaz(x+w+d+8, y+24, "45 cm", 19, a="start", w=700))
E = dict(kod="MAT.7.4.2", sinif=7, cikti="Dikdörtgenler prizmasının yüzey alanını yorumlayabilme", tur="Yapılandırma (konu sırasında)", ad="Sandığa Ne Kadar Kaplama Gider?", calisma="Grup çalışması (4 kişi)", sure="35 dakika",
 amac="Kutu modellerini kesip katlayarak bir kutuyu kaplamak için gereken alanı hesaplamanın yolunu bulmak.",
 giris="<p>Marangoz Rıfat usta, eski bir çeyiz sandığının altı yüzünü de ceviz kaplamayla kaplayacaktır. Kaplama pahalıdır, bu yüzden önce kâğıttan küçük modellerle çalışır.</p><p>İlk modelinin ayrıtları 3, 2 ve 1 birimdir. Rıfat usta, modelin açılmış hâli için dört çizim yapmıştır.</p><p><b>Gerekenler:</b> 1 cm'lik kareli kâğıt, makas, cetvel, evden getirilen küçük bir kutu</p>",
 gorsel=sandik(), gorsel_mm=66, kes=3,
 gorevler=[
  ("KES, KATLA, DENE", "Her biriniz bir çizimi kareli kâğıda aktarıp kesiniz. Koyu çizgilerden katlayıp sonucu tabloya yazınız.", [("svg", dort, 172), ("tablo", ["Çizim", "Kutu kapandı mı?", "Kapanmadıysa hangi yüzler yanlış yere geldi?"], [["I", C("Evet"), C("–")], ["II", C("Hayır"), C("2 × 1'lik iki yüz aynı yanda üst üste gelir, karşı yan açık kalır.")], ["III", C("Evet"), C("–")], ["IV", C("Hayır"), C("İki 3 × 2'lik yüz karşılıklı olmak yerine yan yana gelir, kutunun bir yanı açık kalır.")]], [.7, 1.5, 4.6], 9)], None),
  ("BAŞKA BİR YOL BUL", "Aynı kutunun, dört çizimden farklı bir açılmış hâlini çiziniz. Kesip katlamadan önce karşılıklı yüzleri aynı renge boyayınız.", [("svg", gor(kareli, "b1"), 172)], "Örnek aşağıdadır. 3 × 2, 3 × 1 ve 2 × 1'lik yüzlerden ikişer tane bulunan ve katlanınca kapanan her çizim kabul edilir. Karşılıklı yüzler eştir." + sar(K.svg(256, 130, acinim(NO, 8, 5)), 62, "b1")),
  ("İKİ YOLDAN ALAN", "Dört kutunun açınımlarını kareli kâğıda çizip karelerini sayınız. Sonra yüzlerin alanlarından toplamı bulunuz (alanlar birimkare).", [("tablo", ["Ayrıtlar", "1. yüz çifti (her biri)", "2. yüz çifti (her biri)", "3. yüz çifti (her biri)", "Açınımda saydığım kare", "Yüzlerin toplam alanı"], [[O(z) for z in ("3, 2, 1", "3 × 2 = 6", "3 × 1 = 3", "2 × 1 = 2", "22", "6 + 6 + 3 + 3 + 2 + 2 = 22")], ["4, 2, 1"] + [C(z) for z in ("8", "4", "2", "28", "28")], ["3, 2, 2"] + [C(z) for z in ("6", "6", "4", "32", "32")], ["2, 2, 2"] + [C(z) for z in ("4", "4", "4", "24", "24")]], [1, 1.3, 1.3, 1.3, 1.4, 2.4], 12)], None),
  ("RIFAT USTAYA NOT", "Bir kutunun yalnız üç ayrıtı biliniyor. Açınım çizmeden kaplama alanını bulmanın yolunu Rıfat ustaya anlatan bir not yazınız.", [("metin", "Notunuzda bu yolun açınımla ilgisini de belirtiniz."), ("satir", 4)], "Örnek: Ayrıtları ikişer ikişer çarpıp üç farklı yüzün alanını buluruz. Her yüzden iki tane olduğu için toplamı 2 ile çarparız. Bulduğumuz sayı açınımın alanıdır, çünkü açınım altı yüzün yan yana açılmış hâlidir. \"Altı yüzün alanını toplarız.\" cümlesi de kabul edilir."),
  ("YOLUNU SINA", "Notunuzdaki yolla üç kutunun kaplama alanını bulunuz. Son kutuyu kendiniz ölçünüz.", [("tablo", ["Kutu", "Ayrıtlar (cm)", "Yüzlerin alanları (cm²)", "Kaplanacak alan (cm²)"], [["Çeyiz sandığı, altı yüzü kaplanır", "90, 50, 45", C("4500, 4050, 2250 (ikişer tane)"), C("2 · 10 800 = 21 600")], ["Üstü açık çekmece, dıştan beş yüzü kaplanır", "Taban 20, 15; yükseklik 10", C("300 (bir tane), 200 ve 150 (ikişer tane)"), C("300 + 400 + 300 = 1000")], ["Evden getirdiğim kutu", C("Ölçüme göre"), C("Ölçüme göre"), C("Ölçüme göre")]], [2.4, 1.6, 2.6, 2], 13)], "Üstü açık çekmecede kural olduğu gibi işlemez: 2 · 650 = 1300 cm²'den üst yüzün 300 cm²'si çıkarılır."),
  ("ARTAN PARÇA", "I ve III numaralı açınım kenarları kare çizgilerine paralel birer dikdörtgen kâğıttan kesilecek. Her biri için gereken en küçük dikdörtgeni ve artan kare sayısını bulunuz.", [("bos", 32)], "I: 5 × 6 = 30 kare, 30 − 22 = 8 kare artar. III: 6 × 6 = 36 kare, 36 − 22 = 14 kare artar. İki açınımın alanı aynıdır ama I daha az artık bırakır.")],
 ogretmen=[("Süreç", "a) Farklı açınımlar incelenir (1 ve 2). b) Açınımın alanı ile yüzlerin alanı arasındaki ilişki yazılır (3 ve 4). c) Yüzey alanı hesaplanır (5), tasarruf düşünülür (6)."),
  ("Hazırlık", "Her gruba dört yaprak 1 cm'lik kareli kâğıt ve iki makas verilir. Bir gün önce küçük kutu (ilaç, diş macunu, çay) istenir. Makası oturarak kullanmaları hatırlatılır."),
  ("Uygulama", ["10 dk: 1. görev. Çizimler grupta bölüşülür, katlama birlikte denetlenir.", "6 dk: 2. görev. \"Açınım\" sözcüğü burada hatırlatılır.", "7 dk: 3. görevde satırlar bölüşülür.", "4 dk: 4. görev. Önce herkes kendi notunu yazar. \"Yüzey alanı\" adı bu görevden sonra tanıtılır.", "6 dk: 5. görev.", "2 dk: 6. görev."]),
  ("Olası yanılgılar ve sorulacak soru", ["Yalnız üç yüzün alanını toplar. Sorunuz: Katladığınız kutuda kaç yüz saydınız?", "Farklı açınımın alanı da farklı olur sanır. Sorunuz: İki çizimde hangi yüzler var, birinde eksik olan var mı?", "Üç ayrıtı çarpar. Sorunuz: 3, 2, 1 kutusunda 6 buldunuz, açınımda kaç kare saydınız?"]),
  ("Destek", "Evden getirilen kutu ayrıtlarından kesilip açılır. Öğrenci yüzleri çift çift aynı harfle adlandırır."),
  ("Zenginleştirme", "I numaralı açınımdan iki tanesini tek bir dikdörtgen kâğıda en az artıkla yerleştirmeyi denesinler."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.7.4.2. Ölçüler kurgudur, kaplama payı hesaba katılmaz.")])
