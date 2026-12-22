SR = 'font-family="Georgia, serif"'
def bas_(n, s, h, g):
    y = 34; o = f'<path d="M4 6L30 3L62 8L120 3L200 7L300 3L420 8L540 3L636 7V{h-6}L560 {h-3}L470 {h-8}L330 {h-3}L210 {h-8}L90 {h-3}L4 {h-7}Z" fill="#fbf7ec" stroke="#a89b7c" stroke-width="1.6"/>' + K.dik(16, 18, 92, 24, "#1f2a33", rx=3) + K.yaz(62, 35, f"{n}. KUPÜR", 14, "#fff", w=700)
    return o + g
def baslik(L, y=66): return "".join(f'<text x="16" y="{y + 25 * i}" font-size="21" font-weight="700" fill="#1f2a33" {SR}>{t}</text>' for i, t in enumerate(L))
def govde(L, y): return "".join(K.yaz(16, y + 20 * i, t, 15.5, a="start") for i, t in enumerate(L))
# 1. kupür: sütun
V = [("Tramvay", 33), ("Otobüs", 15), ("Bisiklet yolu", 12)]; g1 = ""; Y = lambda v: 148 - 3 * v
for v in range(0, 41, 10): g1 += K.cz(330, Y(v), 622, Y(v), K.C if not v else "#cfc7b0", 1.6 if not v else 1) + K.yaz(322, Y(v) + 5, v, 15, a="end")
for i, (a, v) in enumerate(V): g1 += K.dik(352 + 97 * i, Y(v), 54, 3 * v, "#2563eb") + K.yaz(379 + 97 * i, Y(v) - 5, v, 15, w=700) + K.yaz(379 + 97 * i, 166, a, 15)
g1 += K.yaz(330, 20, "Kişi sayısı", 14, K.K, "start", 700)
k1 = K.svg(640, 180, bas_(1, "", 180, baslik(["Şehrin yarısından", "çoğu tramvay istiyor!"]) + govde(["\"Yeni yatırım ne olsun?\" diye", "sorduk. 60 kişiyle, tramvay", "durağında görüştük."], 118) + g1))
# 2. kupür: çizgi
T = [("Nis", 8), ("Ağu", 6), ("Ara", 7), ("Nis", 8), ("Ağu", 6), ("Ara", 7), ("Nis", 8)]; g2 = ""; Y2 = lambda v: 138 - 11 * v; X2 = lambda i: 350 + 43 * i
for v in range(0, 11, 2): g2 += K.cz(330, Y2(v), 622, Y2(v), K.C if not v else "#cfc7b0", 1.6 if not v else 1) + K.yaz(322, Y2(v) + 5, v, 15, a="end")
g2 += "".join(K.cz(X2(i), Y2(T[i][1]), X2(i+1), Y2(T[i+1][1]), "#2563eb", 2.8) for i in range(6)) + "".join(f'<circle cx="{X2(i)}" cy="{Y2(v)}" r="5" fill="#2563eb"/>' + K.yaz(X2(i), 156, a, 15) for i, (a, v) in enumerate(T))
g2 += K.yaz(X2(1), 174, "2024", 14, w=700) + K.yaz(X2(4), 174, "2025", 14, w=700) + K.yaz(X2(6), 174, "2026", 14, w=700) + K.yaz(330, 20, "Su derinliği (m)", 14, K.K, "start", 700)
k2 = K.svg(640, 188, bas_(2, "", 188, baslik(["Göl kuruyor: Su dört", "ayda 2 metre çekildi!"]) + govde(["Gölün derinliği nisanda 8 m iken", "ağustosta 6 m'ye indi. Böyle giderse", "gölde su kalmayacak."], 118) + g2))
# 3. kupür: nokta
F1 = [12, 13, 15, 16, 18, 20, 22]; F2 = [15, 16, 16, 17, 17, 17, 18]; g3 = ""; X3 = lambda v: 372 + 21.5 * (v - 11)
for y, a, D in ((58, "A tohumu", F1), (128, "B tohumu", F2)):
    g3 += K.cz(360, y, 624, y, K.C, 1.8) + K.yaz(352, y + 5, a, 14, a="end", w=700)
    for v in range(11, 23): g3 += K.cz(X3(v), y - 4, X3(v), y + 4, K.C, 1.3) + K.yaz(X3(v), y + 20, v, 14)
    for v in set(D): g3 += "".join(f'<circle cx="{X3(v):.1f}" cy="{y - 11 - 13 * t}" r="5.5" fill="#2563eb"/>' for t in range(D.count(v)))
g3 += K.yaz(490, 168, "Fide boyu (cm)", 14, K.K, w=700)
k3 = K.svg(640, 180, bas_(3, "", 180, baslik(["B tohumunun fideleri", "daha eşit boyda"]) + govde(["Sera, her tohumdan rastgele", "seçilen 7 fideyi aynı gün", "ölçtü."], 118) + g3))
satirlar = lambda x, y, w, n: "".join(K.cz(x, y + 11 * i, x + w * (.6 if i == n - 1 else 1), y + 11 * i, "#b9b09a", 3) for i in range(n))
gor = K.svg(400, 200, '<g transform="rotate(-4 200 100)">' + K.dik(60, 22, 230, 160, "#fbf7ec", "#a89b7c", 3, 2) + f'<text x="175" y="54" font-size="24" font-weight="700" text-anchor="middle" fill="#1f2a33" {SR}>GÜNÜN HABERİ</text>' + K.cz(74, 64, 276, 64, "#1f2a33", 2) + satirlar(76, 82, 90, 8) + K.dik(182, 78, 94, 82, "#fff", "#a89b7c") + "".join(K.dik(192 + 20 * i, 154 - h, 14, h, "#2563eb") for i, h in enumerate((22, 38, 30, 60))) + '</g><circle cx="318" cy="96" r="40" fill="#e8efff" fill-opacity=".75" stroke="#1e3a8a" stroke-width="6"/><line x1="346" y1="125" x2="380" y2="162" stroke="#1e3a8a" stroke-width="11" stroke-linecap="round"/>' + K.yaz(318, 109, "?", 38, "#1e3a8a", w=700))
E = dict(kod="MAT.7.6.2", sinif=7, cikti="Başkaları tarafından oluşturulan kategorik veya nicel (sürekli) veriye dayalı istatistiksel sonuç veya yorumları tartışabilme", tur="Pekiştirme (konu bitince)", ad="Başlık Doğru mu Söylüyor?", calisma="İkili çalışma", sure="15 dakika",
 amac="Haberlerdeki yorumların veriye dayanıp dayanmadığını tartışmak, gerekçeyle kabul etmek ya da çürütmek.",
 giris="<p>Emekli gazeteci Rıfat Bey, eski haberleri keserek saklar. Bu akşam üç kupürü masaya koymuş, torunu Defne'ye sormuştur: \"Grafikler doğru çizilmiş. Peki başlıklar bu verilerden çıkar mı?\"</p>",
 gorsel=gor, gorsel_mm=58, kes=2,
 gorevler=[
  ("KUPÜRLERİ OKU", "Her kupürün başlığını, grafiğini ve haber metnini okuyunuz. Başlık için en önemli gördüğünüz bilgiyi daire içine alınız.", [("svg", k1, 177), ("svg", k2, 177), ("svg", k3, 177)], "Örnek: 1. kupürde \"tramvay durağında görüştük\", 2. kupürde her nisanda 8 m olan noktalar, 3. kupürde noktaların yayıldığı aralıklar."),
  ("TARTIŞ VE KARAR VER", "Bir arkadaşınız başlığı savunsun, öteki sorgulasın. Vardığınız kararı grafikten ya da metinden kanıtla yazınız.", [("tablo", ["Kupür", "Başlığı savunan kanıt", "Başlığı sorgulatan kanıt", "Kararımız: kabul mü, ret mi? Neden?"], [
    ["1", C("60 kişiden 33'ü tramvay demiş; 33, 60'ın yarısından çoktur."), C("Görüşme yalnız tramvay durağında yapılmış."), C("Ret. Sorulanlar zaten tramvaya binenler; bütün şehri temsil etmez.")],
    ["2", C("Nisandan ağustosa derinlik 8 m'den 6 m'ye inmiş."), C("Her nisanda derinlik yeniden 8 m olmuş."), C("Ret. Düşüş mevsimliktir; iki yılda kalıcı bir azalma görülmüyor.")],
    ["3", C("B'nin açıklığı 18 − 15 = 3 cm, A'nınki 22 − 12 = 10 cm."), C("Her tohumdan yalnız 7 fide ölçülmüş."), C("Kabul. Fideler rastgele seçilmiş, B'nin boyları birbirine çok daha yakın.")]], [.7, 2.4, 2.4, 3], 31)], None),
  ("BAŞLIĞI YENİDEN YAZ", "Reddettiğiniz başlıklardan her biri için verinin gerçekten gösterdiği yeni bir başlık yazınız.", [("satir", 4)], "Örnek: 1. kupür: \"Tramvay durağındaki 60 kişinin 33'ü yeni tramvay istiyor.\" 2. kupür: \"Göl yazın çekiliyor, nisanda yeniden 8 metreye çıkıyor.\" Veriyi abartmayan her başlık kabul edilir."),
  ("MUHABİRE SOR", "Her kupürün muhabirine, haberin güvenilirliğini anlamak için bir soru yazınız.", [("tablo", ["Kupür", "Sorum", "Yanıtı neyi değiştirir?"], [
    ["1", C("Başka semtlerde ve başka duraklarda da sordunuz mu?"), C("Örneklem şehri temsil ederse başlık kabul edilebilir.")],
    ["2", C("Daha önceki yılların nisan ölçümleri kaç metreydi?"), C("Nisan değerleri yıldan yıla düşüyorsa kuruma iddiası güçlenir.")],
    ["3", C("Fideler aynı miktarda su ve ışık aldı mı?"), C("Koşullar farklıysa farkın nedeni tohum olmayabilir.")]], [.7, 3, 3], 20)], "Sorular örnektir. Veri toplama, örneklem, ölçme zamanı ya da ölçme koşulu ile ilgili her soru kabul edilir.")],
 ogretmen=[("Süreç", "Öğrenci yorumun dayandığı veriyi bulur (1. görev), hatayı ya da yanlılığı belirler, kabul eder ya da çürütür (2). Yorumu düzeltir (3) ve güvenilirliği sorgular (4)."),
  ("Uygulama", ["3 dk: Kupürler okunur.", "6 dk: İkililer her kupürde rol değiştirerek tartışır, tabloyu doldurur.", "3 dk: Yeni başlıklar yazılır, birkaçı okunur.", "3 dk: Sorular yazılır, sınıfça en işe yarayan soru seçilir."]),
  ("Dikkat", "Üç grafik de doğru çizilmiştir. 1. kupürde sorun örneklemde, 2. kupürde yorumdadır. 3. kupürün başlığı veriyle desteklenir. Öğrenciye \"Hepsi yanlış.\" izlenimi vermeyiniz."),
  ("Olası yanılgılar ve sorulacak soru", ["\"33, 60'ın yarısından çok; başlık doğrudur.\" Sorunuz: Aynı soruyu otobüs durağında sorsaydık ne çıkardı?", "\"Çizgi iniyorsa göl kuruyordur.\" Sorunuz: Üç nisan noktasını birleştirirseniz çizgi iniyor mu?", "\"A tohumu daha uzun fide vermiş, B başlığı yanlıştır.\" Sorunuz: Başlık uzunluktan mı, boyların yakınlığından mı söz ediyor?"]),
  ("Kabul edilen farklı yanıtlar", "3. kupürde \"7 fide azdır, daha çok ölçüm gerekir.\" diyerek kararsız kalan öğrencinin gerekçesi kabul edilir. 1. kupürde \"Başlık yalnız sorulan kişiler için doğrudur.\" yanıtı da geçerlidir."),
  ("Destek", "Her kupürde önce şu üç soruyu sordurunuz: Kime soruldu? Ne zaman ölçüldü? Kaç ölçüm var?"),
  ("Zenginleştirme", "Bir gazeteden ya da internetten grafikli bir haber bulup aynı tabloyla incelesinler."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.7.6.2. Haberler ve veriler kurgudur.")])
