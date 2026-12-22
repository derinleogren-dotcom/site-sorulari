RK = ["#c8553d", "#f2d7a6"]
def hali(sat, sut, k=30, ort="", cizgi=""):
    """Kare desenli halı; ort: üstünü örten çizim."""
    w, h = sut * k, sat * k; o = K.dik(16, 6, w + 12, h + 12, "#8c2f2b", K.C, sw=1.5)
    for j in range(sat * 3 + 1): y = 10 + j * (h + 4) / (sat * 3); o += K.cz(5, y, 16, y, "#b9a27a", 2) + K.cz(w + 28, y, w + 39, y, "#b9a27a", 2)
    for i in range(sat):
        for j in range(sut): o += K.dik(22 + j * k, 12 + i * k, k, k, RK[(i + j) % 2], "#5a2a1f", sw=1.2) + f'<path d="M{22+(j+.5)*k:.1f} {12+(i+.28)*k:.1f}l{k*.22:.1f} {k*.22:.1f}l-{k*.22:.1f} {k*.22:.1f}l-{k*.22:.1f} -{k*.22:.1f}Z" fill="{RK[(i+j+1)%2]}"/>'
    return w + 44, h + 24, o + ort + cizgi
def yan(L, ad, ara=40):
    o = ""; x = 0; H = max(l[1] for l in L)
    for (w, h, s), a in zip(L, ad): o += f'<g transform="translate({x} {(H-h)/2:.0f})">{s}</g>' + K.yaz(x + w / 2, H + 18, a, 20, w=700); x += w + ara
    return K.svg(x - ara, H + 26, o)
cz_ = lambda x1, y1, x2, y2: K.cz(x1, y1, x2, y2, "#0b57ff", 5)
A1 = hali(4, 6); A2 = hali(4, 6, cizgi="".join(cz_(22, 12 + i * 30, 202, 12 + i * 30) for i in range(5)) + cz_(22, 12, 22, 132) + cz_(202, 12, 202, 132)); A3 = hali(4, 6, cizgi="".join(cz_(22 + j * 60, 12, 22 + j * 60, 132) for j in range(4)) + cz_(22, 12, 202, 12) + cz_(22, 132, 202, 132) + cz_(22, 72, 202, 72))
yastik = f'<rect x="60" y="48" width="180" height="82" rx="26" fill="#3f7f86" stroke="{K.C}" stroke-width="2"/><path d="M78 66q72 16 144 0M78 112q72 -16 144 0" fill="none" stroke="#cfe9ea" stroke-width="2.5"/>'
kilim = K.dik(53, 43, 252, 190, "#e4e0d6", K.C, sw=2) + "".join(K.cz(61, 53 + i * 18, 297, 53 + i * 18, "#c9c2b2", 2) for i in range(10)) + K.yaz(178, 146, "ikinci kilim", 20, w=700)
B = hali(5, 8, ort=yastik); D = hali(7, 9, ort=kilim)
def noktali(sut, sat, P=(), k=30):
    o = "".join(K.dik(10 + x * k, 10 + y * k, a * k, b * k, "#ffe3b0", K.C, sw=2.4) for x, y, a, b in P) + "".join(K.cz(10 + (x + i) * k, 10 + y * k, 10 + (x + i) * k, 10 + (y + b) * k, "#8a6a3b", 1.2) for x, y, a, b in P for i in range(1, a)) + "".join(K.cz(10 + x * k, 10 + (y + j) * k, 10 + (x + a) * k, 10 + (y + j) * k, "#8a6a3b", 1.2) for x, y, a, b in P for j in range(1, b))
    return K.svg(sut * k + 20, sat * k + 20, o + "".join(f'<circle cx="{10+i*k}" cy="{10+j*k}" r="2.6" fill="#5b6b7a"/>' for i in range(sut + 1) for j in range(sat + 1)))
ko = hali(3, 4, 22)
kapak = K.svg(210, 128, K.dik(8, 4, 194, 7, "#8a6a3b", K.C) + f'<g transform="translate(6 16)">{ko[2]}</g>' + f'<g><ellipse cx="172" cy="62" rx="24" ry="44" fill="#8c2f2b" stroke="{K.C}" stroke-width="1.6"/><ellipse cx="172" cy="62" rx="15" ry="30" fill="#f2d7a6" stroke="{K.C}" stroke-width="1.4"/><ellipse cx="172" cy="62" rx="7" ry="15" fill="#c8553d" stroke="{K.C}" stroke-width="1.4"/></g>' + K.cz(4, 116, 206, 116, "#8a6a3b", 3))
E = dict(kod="MAT.5.4.2", sinif=5, cikti="Birim karelerden yola çıkarak dikdörtgenin alanını değerlendirebilme", tur="Keşif (konudan önce)", ad="Yastığın Altında Kaç Kare Var?", calisma="İkili çalışma", sure="10 dakika",
 amac="Bir halıdaki kare desenlerin sayısını kısa yoldan bulmayı denemek.",
 giris="<p>Halıcı Zehra, halılarını yan yana dizilmiş eş kare desenlerle dokur. Bir halının fiyatını söylemeden önce üzerindeki kare sayısını bilmek ister.</p><p>Dükkânda bazı halıların üstü eşyayla örtülüdür. Zehra onları kaldırmadan kareleri bulmaya çalışmaktadır.</p>",
 gorsel=kapak, gorsel_mm=50,
 gorevler=[
  ("İKİ FARKLI YOL", "Halıdaki kareleri tek tek saymadan, gruplayarak bulunuz. Her çizimde başka bir gruplama yapıp gruplarınızı kalemle çevreleyiniz.", [("svg", yan([A1, A1], ["1. yolum", "2. yolum"], 130), 114, yan([A2, A3], ["4 tane 6'lı sıra", "6 tane 4'lü grup"], 130))], "24 kare vardır. Sıra sıra, sütun sütun ya da küçük öbeklerle sayan her öğrencinin yolu kabul edilir."),
  ("TAHMİN ET", "K ve L halılarında örtülü kareleri de sayarak tabloyu doldurunuz. M halısının çizimi yoktur: 6 sırası vardır, her sırasında 11 kare bulunur.", [("svg", yan([B, D], ["K halısı", "L halısı"], 70), 102), ("tablo", ["Halı", "Kaç kare var?", "Nasıl düşündüm?", "Konu sonunda: Düzeltmem"], [["K", C("40"), C("Örnek: 5 sıra var, her sırada 8 kare: 8 + 8 + 8 + 8 + 8"), C("Konu bitince")], ["L", C("63"), C("Örnek: 7 sıra var, her sırada 9 kare"), ""], ["M", C("66"), C("Örnek: 6 tane 11"), ""]], [.7, 1.3, 4, 2.6], 9)], "Yazılan sayılar doğru sonuçlardır. Bu aşamada gerekçesi olan her tahmin kabul edilir."),
  ("SİPARİŞİ DEĞİŞTİR", "Bir müşteri 12 kareden oluşan dikdörtgen bir halı istiyor. Zehra'nın dokuyabileceği iki farklı halıyı noktaları birleştirerek çiziniz.", [("svg", noktali(20, 3), 122, noktali(20, 3, [(1, 0, 4, 3), (8, 1, 6, 2)]))], "Örnek: 3 sıra 4 kare ile 2 sıra 6 kare. 1 sıra 12 kare de kabul edilir.")],
 ogretmen=[("Dersteki yeri", "Dikdörtgenin alanına geçmeden hemen önce yapılır, puanlanmaz. \"Alan\" ve \"birim kare\" terimleri öğrenci kâğıdında bilerek geçmez; siz de bu aşamada kullanmayınız."),
  ("Uygulama", ["3 dk: 1. görev bireysel yapılır, ikililer yollarını karşılaştırır.", "5 dk: 2. görevde önce sayı, sonra düşünce yazılır.", "2 dk: 3. görev ikili yapılır."]),
  ("Geri dönüş", "Alan bağıntısı bulunduktan sonra tablonun son sütunu doldurulur. Öğrenci her halı için \"… sıra × … kare\" yazar ve sıra ile kare sayılarının halının kenarlarını gösterdiğini söyler."),
  ("Olası yanılgılar ve sorulacak soru", ["Yalnız görünen kareleri sayar. Sorunuz: Yastığı kaldırsak altında ne görürüz?", "K halısı için 5 + 8 = 13 der. Sorunuz: Yalnız ilk sırada kaç kare var? Beş sırada kaç kare olur?", "Kenardaki kareleri sayıp içtekileri unutur. Sorunuz: Halının ortası boş mu dokunmuş?"]),
  ("Destek", "K halısının sıralarını kareli kâğıda çizdirip her sırayı ayrı renge boyatınız."),
  ("Zenginleştirme", "Aynı büyüklükte iki halıdan birinin kareleri iri, ötekininki ufaktır. Kare sayılarına bakarak hangisinin yerde daha çok yer kapladığı söylenebilir mi? (Söylenemez; karelerin aynı büyüklükte olması gerekir. Bu konuşma ortak ölçü birimi gereğini hazırlar.)"),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.5.4.2. Bağlam kurgudur.")])
