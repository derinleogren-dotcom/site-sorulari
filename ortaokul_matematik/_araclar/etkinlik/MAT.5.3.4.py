u = 4  # çizimde 1 mm = 4 birim; açılar gerçek ölçüsündedir
rad, cos, sin = K.math.radians, K.math.cos, K.math.sin
RK = "#c0392b"
def uc(cx, cy, t, r): return cx + r*cos(rad(t)), cy - r*sin(rad(t))
def dogru(cx, cy, t, r1, r2=None, renk=K.C, w=2.6):
    a, b = uc(cx, cy, t, r1), uc(cx, cy, t + 180, r1 if r2 is None else r2); return K.cz(*a, *b, renk, w)
def yay(cx, cy, t1, t2, r, renk=K.M): a, b = uc(cx, cy, t1, r), uc(cx, cy, t2, r); return f'<path d="M{a[0]:.1f} {a[1]:.1f}A{r} {r} 0 {int(t2-t1>180)} 0 {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{renk}" stroke-width="2"/>'
def et(cx, cy, t1, t2, r, s, renk=K.K, b=17): x, y = uc(cx, cy, (t1 + t2)/2, r); return K.yaz(x, y + 6, s, b, renk, w=700)
def cer(x, y, w, h, alt=None): return K.dik(x, y, w, h, "#fbfcff", "#8aa5e6", 8, 1.4) + (K.yaz(x + w/2, y + h + 20, alt, 16) if alt else "")
# giriş: kuşbakışı kavşak ve üstüne konan iki çubuk
def yol(t): (a, b), (c, d) = uc(200, 118, t, 260), uc(200, 118, t + 180, 260); return K.cz(a, b, c, d, "#9aa5b1", 46), K.cz(a, b, c, d, "#fff", 2.4, "14 10")
y1, y2 = yol(14), yol(72)
ag = lambda x, y, r=15: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#a3dcbd" stroke="#15936b" stroke-width="1.5"/>'
gir = K.svg(400, 236, '<defs><clipPath id="gk"><rect x="2" y="2" width="396" height="232" rx="10"/></clipPath></defs><g clip-path="url(#gk)">' + K.dik(0, 0, 400, 236, "#eaf5df") + y1[0] + y2[0] + y1[1] + y2[1] + ag(60, 60) + ag(98, 40, 11) + ag(335, 175) + ag(300, 205, 11) + ag(70, 205) + K.dik(300, 22, 46, 30, "#f3c98b", "#8d6e63", 3) + K.dik(118, 178, 40, 28, "#f3b3a7", "#8d6e63", 3) + "</g>" + K.dik(2, 2, 396, 232, "none", "#b7c9a3", 10, 1.5))
# 1. görev: iki çubuğun durumları
def dort(alt, ic=None):
    o = ""
    for i in range(4): x = 2 + i*174; o += cer(x, 2, 162, 118, alt[i][0]) + K.yaz(x + 81, 166, alt[i][1], 16, alt[i][2], w=700) + (ic[i](x + 81, 61) if ic else "")
    return K.svg(692, 176, o)
q = lambda *L: (lambda cx, cy: "".join(dogru(cx + dx, cy + dy, t, 52, None, RK) for dx, dy, t in L))
b1 = dort([("Açı sayısı: ……", "", K.C)]*4).replace('height="176"', 'height="146"').replace("0 0 692 176", "0 0 692 146")
c1 = dort([("Açı sayısı: 4", "Eğik kesişir", RK), ("Açı sayısı: 4", "Dik kesişir", RK), ("Açı sayısı: 0", "Hiç kesişmez", RK), ("Açı sayısı: 0", "Üst üste gelir", RK)], [q((0, 0, 10), (0, 0, 60)), q((0, 0, 20), (0, 0, 110)), q((0, -20, 15), (0, 20, 15)), q((0, 0, 15))])
# 2. görev: ölçülecek üç kavşak
def kav(x, ad, t1, t2, L, W=224, H=206, r=104, r2=None, b=17):
    cx, cy = x + W/2, 2 + H/2; o = cer(x, 2, W, H) + K.yaz(x + 14, 24, ad, 18, K.K, "start", 700) + dogru(cx, cy, t1, r) + dogru(cx, cy, t2, r2 or r); T = [t1, t2, t1 + 180, t2 + 180, t1 + 360]
    for i, s in enumerate(L): g = T[i+1] - T[i]; o += yay(cx, cy, T[i], T[i+1], 17 + 3*(i % 2)) + et(cx, cy, T[i], T[i+1], 50 if g < 60 else 40 if g < 100 else 36, s, b=b)
    return o
s2 = K.svg(692, 212, kav(2, "A", 8, 48, "1234") + kav(234, "B", 160, 225, "1234") + kav(466, "C", 25, 115, "1234", r=92))
s4 = K.svg(692, 176, kav(100, "D", 20, 148, ["128°", "a", "b", "c"], H=170, r=88, b=18) + kav(368, "E", 5, 78, ["73°", "a", "b", "c"], H=170, r=88, r2=78, b=18))
# 5. görev: üç çubuk
s5 = lambda ic: K.svg(692, 150, "".join(cer(2 + i*174, 26, 162, 100) + K.yaz(83 + i*174, 18, f"{i} kesişme noktası", 16, K.K, w=700) + (K.yaz(83 + i*174, 146, f"Açı sayısı: {ic[i][0]}", 16, RK, w=700) + "".join(dogru(83 + i*174 + dx, 76 + dy, t, r, None, RK) for dx, dy, t, r in ic[i][1]) if ic else K.yaz(83 + i*174, 146, "Açı sayısı: ……", 16)) for i in range(4)))
c5 = s5([(0, [(0, -26, 8, 60), (0, 0, 8, 60), (0, 26, 8, 60)]), (6, [(0, 0, 5, 60), (0, 0, 62, 46), (0, 0, 125, 46)]), (8, [(0, -18, 8, 60), (0, 18, 8, 60), (0, 0, 60, 48)]), (12, [(0, 24, 4, 66), (-12, 0, 58, 46), (14, 0, 122, 46)])])
# 6. görev: tek noktada kesişen üç yol, 50° ve 60°
T6 = [10, 60, 120, 190, 240, 300, 370]
def alti(L, r): return cer(2, 2, 300, 196) + "".join(dogru(152, 100, t, 92) for t in T6[:3]) + "".join(yay(152, 100, T6[i], T6[i+1], 22) + et(152, 100, T6[i], T6[i+1], 50, s, K.K if i < 2 else r) for i, s in enumerate(L))
yan = lambda L, r, m: '<div style="display:flex;gap:4mm;align-items:center;text-align:left"><div style="width:71mm">' + K.svg(304, 200, alti(L, r)) + f'</div><div style="flex:1">{m}</div></div>'
nok = "……………"
E = dict(kod="MAT.5.3.4", sinif=5, cikti="Düzlemde iki veya üç doğrunun birbirine göre durumuna bağlı olarak oluşabilecek açılara dair çıkarım yapabilme", tur="Yapılandırma (konu sırasında)", ad="Kavşakta Kaç Açı Var?", calisma="İkili çalışma", sure="35 dakika",
 amac="İki ve üç doğruyu değişik biçimlerde yerleştirmek, oluşan açıları ölçüp aralarındaki ilişkileri bulmak.",
 giris="<p>Yol mühendisi Nermin, yeni bir mahallenin yollarını çiziyor. Araçların rahat dönebilmesi için yolların arasındaki açıları bilmesi gerekiyor.</p><p>Siz de her yolun yerine bir çubuk koyacaksınız. Çubukları iki ucundan sonsuza kadar uzayan birer doğru gibi düşününüz.</p><p><b>Gerekenler:</b> üç ince çubuk, açıölçer, cetvel</p>",
 gorsel=gir, gorsel_mm=62, kes=3,
 gorevler=[
  ("KUR VE TAHMİN ET", "İki çubuğu masaya değişik biçimlerde koyup bulduğunuz durumları çiziniz. Her durumda kaç açı oluştuğunu altına yazınız.", [("svg", b1, 173, c1), ("metin", f"Kutuların hepsini kullanmanız gerekmez. Sizce iki çubuk kesişince hangi açılar birbirine eş olur?<br>Tahminimiz: {nok}{nok}{nok}{nok}{nok}{nok}")], "Tahmin için her yanıt kabul edilir. 3. görevde bu tahmine geri dönülür."),
  ("ÖLÇ VE LİSTELE", "Her kavşaktaki dört açıyı ölçünüz. Son satır için çubuklarla kendi kavşağınızı kurunuz.", [("svg", s2, 178), ("tablo", ["Kavşak", "1", "2", "3", "4", "Eş açılar", "Toplamı 180° olan ikililer"], [[k] + [C(z) for z in v] for k, v in (("A", ("40°", "140°", "40°", "140°", "1 ile 3, 2 ile 4", "1-2, 2-3, 3-4, 4-1")), ("B", ("65°", "115°", "65°", "115°", "1 ile 3, 2 ile 4", "1-2, 2-3, 3-4, 4-1")), ("C", ("90°", "90°", "90°", "90°", "Dördü de", "Bütün ikililer")), ("Bizimki", ("Serbest", "", "", "", "1 ile 3, 2 ile 4", "1-2, 2-3, 3-4, 4-1")))], [1, .8, .8, .8, .8, 1.9, 2.5], 10.5)], "Ölçümde 2° sapma kabul edilir. Kısa gelen kol cetvelle uzatılır, açının ölçüsü değişmez."),
  ("ÖNERMELERİNİ YAZ", "Tablonuza dayanarak kesişen iki doğrunun açıları hakkında iki önerme yazınız. İlk tahmininizde neyi değiştirdiğinizi belirtiniz.", [("satir", 4)], "Örnek önermeler: Karşılıklı duran iki açı eştir. Yan yana duran, birlikte bir doğru oluşturan iki açının ölçüleri toplamı 180°'dir. İki doğru ya iki dar iki geniş açı ya da dört dik açı oluşturur. Kesişmeyen iki doğru açı oluşturmaz."),
  ("YENİ KAVŞAKTA SINA", "a, b ve c açılarını önermelerinizle, ölçmeden bulunuz. Sonra açıölçerle denetleyiniz.", [("svg", s4, 158), ("tablo", ["Kavşak", "a", "b", "c", "Hangi önermeyi, nerede kullandık?"], [["D", C("52°"), C("128°"), C("52°"), C("a: 180 − 128, yan yana. b ve c: karşılıklı açılar eş.")], ["E", C("107°"), C("73°"), C("107°"), C("a: 180 − 73, yan yana. b ve c: karşılıklı açılar eş.")]], [.9, .8, .8, .8, 4.2], 9.5)], None),
  ("ÜÇÜNCÜ YOL GELİYOR", "Üç çubuğu, üstte yazan sayıda kesişme noktası oluşacak biçimde dizip çiziniz. Kesişme noktalarının çevresindeki açıları sayınız.", [("svg", s5(None), 173, c5)], "Bir noktada iki doğru kesişince yan yana 4 açı, üç doğru kesişince 6 açı oluşur. 2 nokta için 4 + 4 = 8, 3 nokta için 4 + 4 + 4 = 12."),
  ("İKİ ÖLÇÜMDEN ALTI AÇI", "Nermin, tek noktada kesişen üç yolda yalnız iki açıyı ölçmüştür. Öteki dört açıyı bulup önermelerinizin bu işte neyi kolaylaştırdığını yazınız.", [("svg", yan(["50°", "60°", "?", "?", "?", "?"], K.M, '<div class="sat"></div>'*5), 176, yan(["50°", "60°", "70°", "50°", "60°", "70°"], RK, '<div class="cev">50 + 60 = 110, 180 − 110 = 70. Üç açı bir doğrunun aynı yanındadır, toplamları 180°\'dir. Karşılıklı açılar eş olduğundan kalanlar 50°, 60° ve 70°\'dir.<br>Önermeler sayesinde altı açı için iki ölçüm yeter. Daha çok doğru kesiştiğinde de her açıyı ölçmek gerekmez.</div>'))], "Aynı düşünceyi kendi sözleriyle anlatan her yanıt kabul edilir.")],
 ogretmen=[("Süreç", "a) Durumlar ve açılar hakkında varsayım kurulur (1). b) Açılar ölçülüp listelenir (2). c) Tahminle karşılaştırılır (3). ç) Önerme yazılır, yeni kavşaklarda ve üç doğruda sınanır (3, 4 ve 5). d) Önermenin ne işe yaradığı gerekçelendirilir (6)."),
  ("Hazırlık", "Her ikiliye üç kürdan, çöp şiş ya da pipet verilir. Kâğıdı küçültmeden basınız, açılar gerçek ölçüsündedir."),
  ("Uygulama", ["5 dk: 1. görev. Üst üste gelen çubukları kimse bulmazsa siz sorunuz.", "9 dk: 2. görev. A ile B ikili içinde bölüşülür, C birlikte ölçülür.", "6 dk: 3. görev. Önce herkes kendi önermesini yazar, sonra ikili uzlaşır.", "5 dk: 4. görev.", "6 dk: 5. görev.", "4 dk: 6. görev bireysel çıkış yanıtıdır."]),
  ("Adlar ne zaman verilir?", "Kesişen, dik, paralel ve çakışık doğruları 1. görevin çizimleri üzerinde, 3. görevden sonra adlandırınız. Ters, komşu, bütünler ve komşu bütünler açıları 2. görevin tablosunda gösteriniz. 5. görevde üçüncü doğruya \"kesen\" adını veriniz."),
  ("Olası yanılgılar ve sorulacak soru", ["Açıölçerin öteki ölçeğini okur, 40° yerine 140° yazar. Sorunuz: Bu açı dik açıdan küçük mü, büyük mü?", "Kolu uzun olan açıyı büyük sanır. Sorunuz: Kolları cetvelle uzatınca ölçü değişti mi?", "Kâğıtta kesişmeyen her iki doğruya paralel der. Sorunuz: Çubukları uzatsak bir yerde kesişirler mi?"]),
  ("Kabul edilen farklı yanıtlar", "6. görevde 70°'yi, altı açının toplamının 360° olmasından bulan öğrencinin yolu da doğrudur: 360 − 50 − 60 − 50 − 60 = 140, 140 ÷ 2 = 70."),
  ("Destek", "Karşılıklı açılar aynı renge boyatılır. 5. görevde 0 ve 1 kesişme noktasıyla başlanır."),
  ("Zenginleştirme", "Dört doğru tek noktada kesişirse kaç açı oluşur ve en az kaçını ölçmek yeter? (8 açı, 3 ölçüm)"),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.5.3.4. Paralel iki doğru ile kesenin oluşturduğu açıların eşliği istenmez. Mahalle kurgudur.")])
