import math
SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
V, X = ("?", "✓"), ("?", "✗")
def xy(l, b): return (l-23.5)*.88*111.3/25, (41.9-b)*111.3/25  # mm; 1 mm = 25 km
def yol(n): return "M" + "L".join("%.1f %.1f" % xy(*p) for p in n)
AKD = [(23.5,41),(24.5,40.9),(26,40.7),(26.2,40),(26.9,39.2),(26.9,38.3),(27.3,37.1),(28.3,36.7),(29.2,36.3),(30.5,36.8),(31.3,36.7),(32.5,36.1),(33.7,36.2),(34.6,36.8),(36,36.8),(35.8,35.6),(35.9,34.5),(35.1,33),(34.5,31.7),(33.8,31.1),(32.3,31.2),(31,31.5),(29.9,31.2),(28.5,31),(27,31.3),(25,31.6),(23.5,32.3)]
KIB = [(32.3,35),(33,35.4),(34.5,35.6),(33.9,35),(33,34.6),(32.4,34.7)]
KD = [(28,41.9),(29,41.2),(31.3,41.2),(33,41.9)]
KZ = [(32.5,29.9),(33.2,28.6),(33.9,27.1),(35.2,24.5),(35.6,23.5),(37.2,21),(37.3,19.5),(38.4,18),(39.3,15.7),(40.4,14.5),(40.4,19.6),(39.1,21.5),(37.3,24.3),(35.6,27),(34.8,28),(35,29.5),(34.7,29.4),(34.4,28.2),(34.2,27.8),(33.3,28.7),(32.7,29.9)]
ROTA = [(29.1,40.2),(32.5,37.9),(36.3,36.9),(36.6,33.5),(35.6,31.5),(35.0,29.6),(34.2,27.8),(33.6,27.1),(32.6,26),(32.9,24),(31.5,21.8),(33.3,19.5),(32.6,15.6),(33,13.6)]
UZ = sum(math.dist(xy(*a), xy(*b)) for a, b in zip(ROTA, ROTA[1:])); DUZ = math.dist(xy(*ROTA[0]), xy(*ROTA[-1]))
W, H = 66, 130
def yaz(l, b, t, r="#333", a="middle"): x, y = xy(l, b); return f'<text x="{x:.1f}" y="{y:.1f}" font-size="3.2" fill="{r}" text-anchor="{a}">{t}</text>'
a, z = xy(*ROTA[0]), xy(*ROTA[-1])
HARITA = (f'<svg viewBox="0 0 {W} {H}" width="{W}mm"><rect width="{W}" height="{H}" fill="#f6eed8"/><g fill="#bfe0f2" stroke="#6ea6c6" stroke-width=".3"><path d="{yol(AKD)}z"/><path d="{yol(KD)}z"/><path d="{yol(KZ)}z"/></g><path d="{yol(KIB)}z" fill="#f6eed8" stroke="#6ea6c6" stroke-width=".3"/>'
 f'<path d="{yol(ROTA)}" fill="none" stroke="#c01f1f" stroke-width=".9" stroke-linejoin="round"/><circle cx="{a[0]:.1f}" cy="{a[1]:.1f}" r="1.3"/><circle cx="{z[0]:.1f}" cy="{z[1]:.1f}" r="1.3"/>'
 + yaz(29.6,40.55,"Bursa",a="start") + yaz(33.7,13.4,"Varış",a="start") + yaz(33.5,39.3,"TÜRKİYE") + yaz(28,33.6,"Akdeniz","#1f5f86") + yaz(28,27.3,"MISIR") + yaz(28.3,16.5,"SUDAN") + yaz(37.9,25.2,"Kızıldeniz","#1f5f86")
 + f'<rect x=".2" y=".2" width="{W-.4}" height="{H-.4}" fill="none" stroke="#999" stroke-width=".4"/></svg>')
E = dict(
 kod="FB.6.2.3", sinif=6, tur="Pekiştirme (konu bitince)", baslik="Leylek Neden Dümdüz Uçmadı?", bicim="Bireysel", sure="20 dakika",
 kazanim="Sürat ve hız kavramlarını karşılaştırabilme",
 amac="Bir göç haritasında alınan yolu ve yer değiştirmeyi bulmak, sürat ile hızı ayırt etmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.2.3_E3_G1", en=78, metin="<p>Kuş gözlemcisi Melek, Bursa’da bir leyleğin sırtına küçük bir verici taktı. Leylek ağustosta yola çıktı, haftalar sonra Afrika’ya vardı. Kırmızı çizgi leyleğin izidir.</p><p>Leylekler yükselen sıcak havayla süzülür. Bu hava denizin üstünde azdır; bu yüzden leylekler büyük denizlerin çevresinden dolaşır.</p>"),
  dict(t="iki", b=[
   dict(t="gorev", no=1, tur="Ölç ve çiz", k="Kırmızı izin üstüne ip yatırıp boyunu ölçünüz. Sonra leyleğin yer değiştirmesini haritaya okla çiziniz.", ciz=HARITA,
        cev=f"Kırmızı iz yaklaşık {UZ/10:.0f} cm. Ok, Bursa’dan varış noktasına dümdüz çizilir; ucu varıştadır, boyu yaklaşık {DUZ/10:.0f} cm’dir."),
   dict(t="gorev", no=2, tur="Haritadan çıkar", k="Bulduklarınızı yazınız, sonra soruları kısaca yanıtlayınız.",
        tablo=dict(yuk=20, gen=["40mm", ""], bas=["Soru", "Yanıtım"], satir=[
         ["Kırmızı izin boyu (cm)", ("?", f"Yaklaşık {UZ/10:.0f} cm")],
         ["Okun boyu (cm)", ("?", f"Yaklaşık {DUZ/10:.0f} cm")],
         ["Kırmızı iz neyi gösterir?", ("?", "Alınan yolu")],
         ["Ok neyi gösterir?", ("?", "Yer değiştirmeyi")],
         ["Süratini bulurken hangisi kullanılır?", ("?", "Alınan yol (kırmızı iz)")],
         ["Hızını bulurken hangisi kullanılır?", ("?", "Yer değiştirme (ok)")]]))]),
 ],[
  dict(t="gorev", no=3, tur="Özellikleri işaretle", k="Özellik hangi kavrama uyuyorsa ✓, uymuyorsa ✗ koyunuz.",
       tablo=dict(yuk=8, gen=["96mm", "", ""], bas=["Özellik", "Sürat", "Hız"], satir=[
        [("o", "Birimi km/h ya da m/s olabilir."), ("o", "✓"), ("o", "✓")],
        ["Alınan yola bağlıdır.", V, X], ["Yer değiştirmeye bağlıdır.", X, V], ["Bulmak için geçen süreyi bilmek gerekir.", V, V], ["Söylerken yönünü de belirtmek gerekir.", X, V]])),
  dict(t="gorev", no=4, tur="Kuşları karşılaştır", k="Dört leylek o anda düz bir çizgide uçuyor: <b>K</b> 40 km/h güneye, <b>L</b> 40 km/h doğuya, <b>M</b> 40 km/h güneye, <b>N</b> 30 km/h güneye. Boşluklara “aynı” ya da “farklı” yazınız.",
       tablo=dict(yuk=10, gen=["32mm", "30mm", "30mm", ""], bas=["Leylekler", "Süratleri", "Hızları", "Nedeni"], satir=[
        ["K ile L", ("?", "Aynı"), ("?", "Farklı"), ("?", "Yönleri farklı.")],
        ["K ile M", ("?", "Aynı"), ("?", "Aynı"), ("?", "Büyüklükleri de yönleri de aynı.")],
        ["K ile N", ("?", "Farklı"), ("?", "Farklı"), ("?", "Yönleri aynı ama büyüklükleri farklı.")]])),
  dict(t="gorev", no=5, tur="Notları düzelt", k="Melek’in yardımcısı deftere üç not yazdı. Doğru ya da yanlış olduğunu belirtiniz, yanlışı düzeltiniz.",
       tablo=dict(yuk=21, gen=["72mm", "24mm", ""], bas=["Not", "Doğru / Yanlış", "Düzeltilmiş not"], satir=[
        ["“Leyleğin aldığı yol, yer değiştirmesinden uzundur.”", ("?", "Doğru"), ("?", "Düzeltme gerekmez.")],
        ["“Leylek 40 km/h hızla uçuyor.” cümlesi hızı tam anlatır.", ("?", "Yanlış"), ("?", "Yön de söylenmelidir: “Leylek güneye doğru 40 km/h hızla uçuyor.”")],
        ["“Leylek ilkbaharda Bursa’daki yuvasına dönünce yıl boyu aldığı yol sıfır olur.”", ("?", "Yanlış"), ("?", "Yer değiştirmesi sıfır olur. Aldığı yol gidiş ve dönüşte toplanır, sıfır olmaz.")]])),
  dict(t="gorev", no=6, tur="Gerekçeni yaz", k="Bir martı, Bursa’dan aynı varış noktasına denizin üstünden dümdüz, leylekle aynı sürede gitseydi hangisinin sürati daha büyük olurdu? Gerekçenizi yazınız.", satir=4,
       cev="Leyleğin. İkisinin süresi aynıdır ama leylek daha uzun yol almıştır; birim zamanda aldığı yol daha büyüktür. (Yer değiştirmeleri ve süreleri aynı olduğu için bütün yolculuktaki hızları aynı olurdu.)"),
 ]],
 istem={"FB.6.2.3_E3_G1": "Wide view of a sunny coast in late summer. Exactly five white storks with black wing edges, long red beaks and long red legs glide with fully spread wings in a rising circle over green hills on the left half of the picture. The biggest stork, in the foreground, carries one tiny grey tracking box with a short antenna on its back. The right half of the picture is a wide calm blue sea with no birds above it. The storks all head along the shore toward the lower left, keeping to the land. On a hill at the lower left a woman with binoculars and a notebook watches them." + SON},
 ogretmen=[
  ("Süreç bileşenleri", "a) Sürat ve hızın özelliklerini belirleme (1 ve 2. görev). b, c) Benzerlik ve farklılıkları listeleme (3 ve 4. görev), kullanma (5 ve 6. görev)."),
  ("Hazırlık", ["Her öğrenciye yaklaşık 25 cm ince ip ve cetvel.", "Çıktı %100 ölçekle alınmalıdır. Ölçek değişirse sayılar değişir, kırmızı izin uzun olması değişmez."]),
  ("Uygulama", ["8 dk: 1 ve 2. görev.", "7 dk: 3 ve 4. görev.", "5 dk: 5 ve 6. görev."]),
  ("Dikkat", "Program bu çıktıda hesap ve grafik istemez. Haritadaki uzunluklar yalnız karşılaştırmak içindir; kilometreye çevirtmeyiniz."),
  ("Kabul edilen farklı yanıtlar", [f"1. görevde iz için {UZ/10-1.5:.0f}–{UZ/10+1.5:.0f} cm, ok için {DUZ/10-.5:.0f}–{DUZ/10+.6:.0f} cm.".replace(".", ".", 1), "4. görevde K ile N için “biri daha yavaş” gerekçesi yeterlidir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Sürat ile hız aynı şeydir.” Sorunuz: K ile L bir saat sonra aynı yerde mi olur?", "“Yer değiştirme, gidilen yoldur.” Sorunuz: Leylek yuvasına dönünce başladığı yerden ne kadar uzaktadır?", "“Hızları eşit demek için sayıların eşit olması yeter.” Sorunuz: K ile L’nin yönü aynı mı?"]),
  ("İsteğe bağlı puanlama", "1 ve 2. görev 4, 3. görev 4, 4. görev 3, 5. görev 3, 6. görev 2; toplam 16 puan."),
  ("Destek", "Kırmızı izi parmakla, oku kalemle izletip “hangisi leyleğin gerçekten geçtiği yer?” diye sorunuz."),
  ("Zenginleştirme", "Evden okula gelişlerini krokiyle çizip alınan yolu kırmızı, yer değiştirmeyi mavi göstersinler."),
  ("Dayanak", "Program FB.6.2.3. Leyleklerin Anadolu, Doğu Akdeniz kıyısı, Sina ve Nil boyunca göçtüğü ve Akdeniz’in çevresinden dolaştığı bilinir. Bu leyleğin izi, Melek ve uçuş değerleri kurgudur; harita sadeleştirilmiştir."),
 ])
