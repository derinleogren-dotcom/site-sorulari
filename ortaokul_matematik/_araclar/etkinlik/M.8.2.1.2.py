def avlu(x, y, en, boy, X, u):
    """en ve boy: (x sayısı, 1 sayısı). Karolar tek tek çizilir."""
    o = ""; yy = y
    for h in [X] * boy[0] + [u] * boy[1]:
        xx = x
        for w in [X] * en[0] + [u] * en[1]:
            o += K.dik(xx, yy, w, h, K.ACIK[0] if w == h == X else K.ACIK[1] if w != h else K.ACIK[2], K.C, sw=1.6); xx += w
        yy += h
    return o
L = [("I", (1, 2), (1, 0)), ("II", (1, 2), (1, 1)), ("III", (1, 1), (2, 0)), ("IV", (1, 3), (1, 2))]
X, u = 62, 17; o = ""; x = 14
for ad, en, boy in L: w = en[0]*X + en[1]*u; h = boy[0]*X + boy[1]*u; o += avlu(x, 134 - h, en, boy, X, u) + K.yaz(x + w/2, 158, "Avlu " + ad, 17, K.K, w=700); x += w + 62
dort = K.svg(x - 48, 168, o)
A, q = 110, 30
t = K.dik(40, 14, A, A, K.ACIK[0], K.C, sw=2) + K.dik(212, 14, q, A, K.ACIK[1], K.C, sw=2) + K.dik(312, 14 + A - q, q, q, K.ACIK[2], K.C, sw=2)
t += K.yaz(95, 150, "x", 22, w=700) + K.yaz(26, 76, "x", 22, w=700) + K.yaz(227, 150, "1", 22, w=700) + K.yaz(198, 76, "x", 22, w=700) + K.yaz(327, 150, "1", 22, w=700) + K.yaz(298, 116, "1", 22, w=700) + K.yaz(95, 184, "büyük kare", 20, K.K, w=700) + K.yaz(227, 184, "şerit", 20, K.K, w=700) + K.yaz(327, 184, "küçük kare", 20, K.K, w=700)
E = dict(kod="M.8.2.1.2", sinif=8, cikti="Cebirsel ifadelerin çarpımını yapar.", tur="Yapılandırma (konu sırasında)", ad="Karo Karo Avlu", calisma="Grup çalışması (3-4 kişi)", sure="35 dakika",
 amac="Dikdörtgen avluları karolarla döşeyip alanı döşemeden bulmanın yolunu keşfetmek.",
 giris="<p>Taş ustası Yusuf avluları üç çeşit karoyla döşer: büyük kare, şerit ve küçük kare. Küçük karenin kenarı 1 birimdir. Büyük karenin kenarı her siparişte değiştiği için usta ona <b>x</b> birim der.</p><p>Bir avluya kaçar karo gideceğini önceden bilirse taşı boşa kesmeyecektir. Ona karo sayılarını döşemeden bulduran bir yol gerekmektedir.</p>",
 gorsel=K.svg(380, 196, t), gorsel_mm=70, kes=3,
 gorevler=[
  ("DÖŞENMİŞ AVLULARI SAY", "Çizimlerdeki karoları sayarak tabloyu doldurunuz. Bütün avlularda karolar boşluksuz dizilmiştir.", [("svg", dort, 158), ("tablo", ["Avlu", "Bir kenarı", "Öteki kenarı", "Büyük kare", "Şerit", "Küçük kare", "Karolarla alanı"], [["I", O("x"), O("x + 2"), O("1"), O("2"), O("0"), O("x² + 2x")], ["II", C("x + 1"), C("x + 2"), C("1"), C("3"), C("2"), C("x² + 3x + 2")], ["III", C("2x"), C("x + 1"), C("2"), C("2"), C("0"), C("2x² + 2x")], ["IV", C("x + 2"), C("x + 3"), C("1"), C("5"), C("6"), C("x² + 5x + 6")]], [.7, 1.2, 1.3, 1.1, .9, 1.1, 1.9], 10)], "Kenarların sırası değişebilir. Bir büyük kare x², bir şerit x, bir küçük kare 1 birimkaredir."),
  ("SİPARİŞİ SEN DÖŞE", "Kenarları x + 1 ve 2x + 3 olan avlunun karolarını çiziniz. Çiziminize bakarak alanını yazınız.", [("bos", 66)], "2 büyük kare, 5 şerit, 3 küçük kare: 2x² + 5x + 3. Şeritlerin 2'si kısa kenardaki 1 ile 2x'in, 3'ü x ile 3'ün çarpımından gelir. Şeridin yönü değişebilir, sayılar değişmez."),
  ("USTAYA YOLUNU ANLAT", "Avlunun iki kenarı bilinince her karodan kaç tane gerektiği döşemeden nasıl bulunur? Yolunuzu avlu IV üzerinde göstererek yazınız.", [("bos", 68)], "Bir kenarın her parçası, öteki kenarın her parçasıyla ayrı ayrı çarpılır, sonra aynı tür karolar toplanır. Avlu IV: x · x = x² (büyük kare), x · 3 ve 2 · x (3 + 2 = 5 şerit), 2 · 3 = 6 (küçük kare). Ok çizerek ya da bölmeli dikdörtgenle anlatan da kabul edilir."),
  ("YENİ SİPARİŞLERDE SINA", "Alanları karo çizmeden bulunuz. Sonra x yerine 10 koyarak iki sonucu karşılaştırınız.", [("tablo", ["Kenarlar", "Yolumla bulduğum alan", "x = 10 iken kenar × kenar", "x = 10 iken bulduğum alan"], [["x + 4 ve x + 2", C("x² + 6x + 8"), C("14 · 12 = 168"), C("100 + 60 + 8 = 168")], ["3x + 1 ve x + 2", C("3x² + 7x + 2"), C("31 · 12 = 372"), C("300 + 70 + 2 = 372")], ["5 ve 2x + 3", C("10x + 15"), C("5 · 23 = 115"), C("100 + 15 = 115")]], [1.5, 2.1, 2, 2.2], 14)], "İki sonuç tutmazsa öğrenci yolunu 3. görevde düzeltir."),
  ("ÇİÇEKLİK AYRILINCA", "Kenarları x ve x + 3 olan bir avluda, uzun kenar boyunca 1 birim enindeki şerit çiçekliğe ayrılıyor. Döşenecek yerin kenarlarını ve alanını, çizim yaparak bulunuz.", [("bos", 76)], "Kenarlar x − 1 ve x + 3'tür. Bütün avlu x² + 3x, çiçeklik 1 · (x + 3) = x + 3'tür. Kalan alan x² + 3x − (x + 3) = x² + 2x − 3. Aynı yolla: x · x + x · 3 − 1 · x − 1 · 3 = x² + 2x − 3.")],
 ogretmen=[("Süreç", "Öğrenci dört hazır örneği okur (1), bir örneği kendisi kurar (2), yolu sözle geneller (3), yeni çarpımlarda sınar (4) ve çıkarma içeren kenara taşır (5)."),
  ("Hazırlık", "İsteyen grup için kartondan 2 büyük kare, 8 şerit ve 8 küçük kare kesiniz (x yerine 6,5 cm, 1 yerine 2 cm alınabilir). x'in 1'in tam katı olmaması önemlidir."),
  ("Uygulama", ["9 dk: 1. görev grupta bölüşülür, sayımlar değişilerek denetlenir.", "7 dk: 2. görevde herkes kendi kâğıdına çizer.", "7 dk: 3. görevde yol yazılır, iki grup tahtada anlatır.", "6 dk: 4. görev bireysel yapılır.", "6 dk: 5. görev grupça yapılır."]),
  ("Kabul edilen farklı yanıtlar", ["1. görev, avlu II: (x + 1) · (x + 2) = x² + 2x + x + 2 yazılışı kabul edilir; benzer terimler birleştirilir.", "5. görev: x − 1'e x + 3'ü doğrudan dağıtan çözüm de doğrudur."]),
  ("Olası yanılgılar ve sorulacak soru", ["\"(x + 2) · (x + 3) = x² + 6\" Sorunuz: Avlu IV'teki şeritleri nereye koydunuz? x = 10 için 12 · 13, 106 eder mi?", "\"x · x = 2x\" Sorunuz: Büyük kare ile yan yana iki şerit aynı yeri mi kaplar?", "\"Çiçeklikten sonra kenarlar x − 1 ve x + 2 olur.\" Sorunuz: Çiçeklik hangi kenar boyunca uzanıyor? O kenar kısaldı mı?"]),
  ("Destek", "2. görevde kenarları önce çizgi üzerinde parçalara ayırtınız: 2x + 3 kenarı x, x, 1, 1, 1 olarak işaretlenir."),
  ("Zenginleştirme", "Aynı sayıda şerit kullanan ama alanı farklı iki avlu bulsunlar (örnek: x + 1 ile x + 4 ve x + 2 ile x + 3; ikisinde de 5 şerit vardır, küçük kareler 4 ve 6'dır)."), ("Dayanak", "2018 programı M.8.2.1.2. Bağlam kurgudur.")])
