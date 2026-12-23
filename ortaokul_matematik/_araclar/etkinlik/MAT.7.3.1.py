def _z(W, H, k, P, x0=10, y0=10):
    """W x H birim kareli zemin; P: ("s", [(x,y)…], [ad…], renk) | ("d", x1,y1,x2,y2,ad) | ("c", …kesikli) | ("n", x, y, ad)."""
    X = lambda v: x0 + v * k; Y = lambda v: y0 + v * k
    o = K.dik(x0, y0, W * k, H * k, "#fff", "#8fa0b5", sw=1.2) + "".join(K.cz(X(i), Y(0), X(i), Y(H), "#b9c5d4", 1) for i in range(1, W)) + "".join(K.cz(X(0), Y(j), X(W), Y(j), "#b9c5d4", 1) for j in range(1, H))
    for t, *a in P:
        if t == "s":
            N = a[0]; mx, my = sum(p[0] for p in N) / len(N), sum(p[1] for p in N) / len(N)
            o += f'<polygon points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in N)}" fill="{a[2]}" fill-opacity=".75" stroke="#1f2a33" stroke-width="2.4" stroke-linejoin="round"/>'
            for (x, y), n in zip(N, a[1]): d = math.hypot(x - mx, y - my) or 1; o += f'<circle cx="{X(x):.1f}" cy="{Y(y):.1f}" r="4" fill="#1f2a33"/>' + (K.yaz(X(x) + float(n.split("|")[1]), Y(y) + float(n.split("|")[2]), n.split("|")[0], 17, w=700) if "|" in n else K.yaz(X(x) + 15 * (x - mx) / d, Y(y) + 6 + 15 * (y - my) / d, n, 17, w=700))
        elif t == "d": x1, y1, x2, y2, n, nx, ny = a; o += K.cz(X(x1), Y(y1), X(x2), Y(y2), "#d9465f", 3.4) + K.yaz(X(nx), Y(ny) + 6, n, 19, "#b3243d", w=700)
        elif t == "c": o += K.cz(*(z for i in (0, 2) for z in (X(a[i]), Y(a[i + 1]))), "#2563eb", 1.6, "5 4")
        elif t == "g": o += "".join(K.yaz(X(x), Y(y) + 6, n, 19, K.K, w=700) for x, y, n in a[0])
    return K.svg(W * k + 2 * x0, H * k + 2 * y0, o)
import math
MA, SA, YE = "#a9c1f7", "#ffd889", "#a3dcbd"
yan = lambda N, m: [(2 * m - x, y) for x, y in N]
M1 = [(7, 1), (7, 7), (4, 7), (4, 4), (1, 4)]; AD = list("ABCDE")
d1 = ("d", 8, 0, 8, 8, "d", 8.4, .6)
# başlık: kilim, sağ yarısı boş
_r = ["#b3243d", "#1e3a8a", "#f59e0b", "#15936b"]; _m = ["33311333", "33100133", "31022013", "10233201", "31022013", "33100133", "33311333"]; _g = ""
_b = {"0": "#f59e0b", "1": "#b3243d", "2": "#1e3a8a", "3": "#f6ead2"}
_y = ["1111111111", "1333333331", "1331113330", "1310001300", "1102220100", "1310001300", "1331113330", "1333333331", "1111111111"]
for i, s in enumerate(_y):
    for j, c in enumerate(s): _g += K.dik(26 + j * 22, 12 + i * 22, 22, 22, _b[c], _b[c], sw=.6)
_g += "".join(K.cz(6, 18 + 11 * i, 26, 18 + 11 * i, "#8a5a2b", 2) for i in range(18)) + K.dik(246, 12, 220, 198, "#fff", "#8fa0b5", sw=1.6) + K.cz(246, 4, 246, 218, "#d9465f", 3.4, "9 6") + "".join(K.cz(466, 18 + 11 * i, 486, 18 + 11 * i, "#c9b79f", 2) for i in range(18)) + K.yaz(356, 122, "Örülecek yarı", 22, K.K, w=700)
S2 = [(2, 4), (6, 4), (5, 1), (2, 2)]; S3 = [(1, 3), (1, 6), (2, 6), (2, 4), (3, 4)]
z2 = lambda c: _z(8, 8, 34, [("s", S2, ["K|-12|21", "L|10|21", "M", "N"], SA), ("d", 0, 4, 8, 4, "e", 7.5, 3.5)] + ([("s", [(x, 8 - y) for x, y in S2], ["", "", "M'", "N'"], MA)] if c else []))
z3 = lambda c: _z(8, 8, 34, [("s", S3, ["P", "R", "S", "T|13|20", "U"], YE), ("d", 0, 0, 8, 8, "f", 7.5, 6.7)] + ([("s", [(y, x) for x, y in S3], ["P'", "R'", "S'", "T'|14|-6", "U'"], MA)] if c else []))
F1 = [(1, 1), (4, 2), (3, 5), (1, 4)]
def cift(c):
    a = [("s", F1, list("ABCD"), SA), ("s", yan(F1, 5.5), list("KLMN"), MA)]; F2 = [(x + 6, y) for x, y in F1]; b = [("s", F1, list("ABCD"), SA), ("s", F2, list("KLMN"), MA)]
    if c: a += [("c", *p, *q) for p, q in zip(F1, yan(F1, 5.5))] + [("d", 5.5, 0, 5.5, 6, "", 0, 0)]; b += [("c", *p, *q) for p, q in zip(F1, F2)]
    return _z(11, 6, 30, a), _z(11, 6, 30, b)
def yy(a, b, g=80, ea="", eb=""): return f'<div style="display:flex;justify-content:space-around;gap:4mm;margin:1mm 0">' + "".join(f'<div style="width:{g}mm;text-align:center;font-weight:600">{s.replace("<svg ", chr(60) + "svg style=\"width:100%;height:auto;display:block\" ", 1)}{e}</div>' for s, e in ((a, ea), (b, eb))) + "</div>"
E = dict(kod="MAT.7.3.1", sinif=7, cikti="Şekillerin yansıma dönüşümü altındaki görüntülerinin oluşturulmasına dair çıkarım yapabilme", tur="Yapılandırma (konu sırasında)", ad="Kilimin Eksik Yarısı", calisma="İkili çalışma", sure="35 dakika",
 amac="Bir motifin öteki yarısını örmek için nelerin ölçülmesi gerektiğini bulmak.",
 giris="<p>Uşaklı dokumacı Gülsüm, yarısı sökülmüş eski bir kilimi onaracaktır. Kilimin iki yarısı, ortadaki kırmızı çizgiden katlanınca üst üste gelmektedir.</p><p>Gülsüm her motifi önce kareli kâğıda geçirir. Bir kareyi bir birim sayar.</p><p><b>Araçlar:</b> cetvel, gönye, açıölçer.</p>",
 gorsel=K.svg(492, 222, _g), gorsel_mm=76, kes=4,
 gorevler=[
  ("ÖNCE TAHMİN, SONRA ÇİZİM", "A köşesinin <i>d</i> çizgisinin öbür yanında geleceği noktayı tahmin edip işaretleyiniz. Sonra bütün motifi tamamlayıp köşelere A', B', C', D', E' adlarını veriniz.", [("svg", _z(16, 8, 34, [("s", M1, AD, MA), d1]), 134)], "Çizim, kâğıt <i>d</i> boyunca katlanıp ışığa tutularak denetlenir. Beklenen çizim öğretmen sayfasındadır."),
  ("KÖŞELERİ ÖLÇ", "Her köşeyi kendi görüntüsüyle birleştiriniz. Uzaklıkları kare sayarak, açıyı gönye ya da açıölçerle bulunuz.", [("tablo", ["", "A", "B", "C", "D", "E"], [["Köşenin <i>d</i>'ye uzaklığı (birim)"] + [C(z) for z in "11447"], ["Görüntüsünün <i>d</i>'ye uzaklığı (birim)"] + [C(z) for z in "11447"], ["Birleştiren doğru parçasının <i>d</i> ile yaptığı açı"] + [C("90°")] * 5], [3.6, 1, 1, 1, 1, 1], 8.5)], None),
  ("KENARLARI VE AÇILARI ÖLÇ", "Aynı ölçüleri motifte ve görüntüsünde bulunuz. Uzunlukları cetvelle ölçünüz.", [("tablo", ["", "AB kenarı", "EA kenarı", "C açısı", "E açısı"], [["Motif", C("6 birim"), C("yaklaşık 6,7 birim"), C("90°"), C("yaklaşık 27°")], ["Görüntüsü", C("6 birim"), C("yaklaşık 6,7 birim"), C("90°"), C("yaklaşık 27°")]], [1.2, 1.5, 1.5, 1.5, 1.5], 8.5)], "Cetvelle ölçülen uzunluk santimetre olarak da yazılabilir; önemli olan iki satırın aynı çıkmasıdır. Açılarda 2°'lik fark ölçme hatası sayılır."),
  ("KURALINI YAZ", "Gülsüm'ün yeni çırağına, bir noktanın görüntüsünü bulması için kısa bir yönerge yazınız. Altına, bir şekil ile görüntüsü arasında değişmeyen özellikleri ekleyiniz.", [("satir", 5)], "Örnek yönerge: Noktadan çizgiye dik in, uzaklığı say, çizginin öbür yanına aynı doğrultuda aynı uzaklık kadar git. Değişmeyenler: kenar uzunlukları ve açılar, yani şekil ile görüntüsü eştir. Değişen: şeklin yönü, sağı ile solu."),
  ("KURALINI SINA", "Kuralınızı kullanarak iki motifin <i>e</i> ve <i>f</i> çizgilerine göre görüntülerini çiziniz. Çizgi eğikken neye dikkat ettiğinizi yazınız.", [("metin", yy(z2(0), z3(0), 66)), ("satir", 2)], "Çizginin üstündeki köşelerin (K ve L) uzaklığı 0'dır, görüntüleri kendileridir. <i>f</i> eğik olduğundan dik gidiş, karelerin köşegenleri boyuncadır; kare köşegeni sayılır. Çizimler öğretmen sayfasındadır."),
  ("GİZLİ ÇİZGİYİ BUL", "Her zeminde iki eş motif vardır. Karşılıklı köşeleri birleştirerek hangi zeminde bir motifin ötekinin yansıması olduğunu belirleyiniz; o zeminde simetri doğrusunu çizip nedenini yazınız.", [("metin", yy(*cift(0), 80, "1. zemin", "2. zemin")), ("satir", 3)], "1. zeminde yansıma vardır: AK, BL, CM ve DN birbirine paraleldir, orta noktaları tek bir doğru üzerindedir ve bu doğru hepsine diktir. 2. zeminde parçalar paraleldir ama hepsi 6 birimdir; orta noktalarından geçen, hepsine dik tek bir doğru yoktur. Motif yalnız kaydırılmıştır." + yy(*cift(1), 60, "1. zemin", "2. zemin"))],
 ogretmen=[("Yanıt çizimleri", ["1. görev<div style=\"width:76mm;margin:1mm auto\">" + _z(16, 8, 34, [("s", M1, AD, MA), ("s", yan(M1, 8), [a + "'" for a in AD], SA), d1]).replace("<svg ", '<svg style="width:100%;height:auto;display:block" ', 1) + "</div>", "5. görev" + yy(z2(1), z3(1), 39)]), ("Süreç", "Varsayımda bulunma ve görüntüyü oluşturma (1. görev), ölçerek karşılaştırma (2 ve 3), önerme yazma (4), yatay ve eğik doğruda uygulama (5), önermeyi simetri doğrusunu bulmakta kullanma (6)."),
  ("Uygulama", ["7 dk: Tahmin işaretlenir, motif çizilir, kâğıt katlanıp denetlenir.", "7 dk: 2 ve 3. görevde biri ölçer, öteki yazar.", "6 dk: Herkes yönergesini yazar, sıra arkadaşı bu yönergeyle bir nokta çizer.", "8 dk: 5. görev yapılır.", "7 dk: 6. görev yapılır, bulunan çizgi katlayarak denetlenir."]),
  ("Hazırlık", "Varsa simetri aynası dağıtınız. Yoksa kâğıt katlama yeterlidir."),
  ("Dikkat", "Kural kâğıtta yazmaz, 4. görevde öğrenci yazar. \"Yansıma\", \"görüntü\" ve \"simetri doğrusu\" adlarını 1. görevde sözle tanıtabilirsiniz."),
  ("Olası yanılgılar ve sorulacak soru", ["Motifi çevirmeden yana kaydırır. Sorunuz: Kâğıdı katlayınca A köşesi hangi köşenin üstüne geliyor?", "Eğik çizgide yatay ya da dikey sayar. Sorunuz: Birleştirdiğiniz doğru parçası <i>f</i>'yi 90° ile mi kesiyor?", "\"Çizginin üstündeki köşenin görüntüsü yoktur.\" Sorunuz: Uzaklığı 0 olan nokta karşı yanda kaç birim uzağa gider?"]),
  ("Destek", "5. görevde eğik çizgi yatay duruma gelene kadar kâğıdı döndürünüz ve önce yalnız P köşesini çizdiriniz."),
  ("Zenginleştirme", "Yaşadıkları yörenin bir kilim motifini kareli kâğıda çizip bütün simetri doğrularını bulsunlar."), ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.7.3.1. Motifler bu etkinlik için çizilmiştir.")])
