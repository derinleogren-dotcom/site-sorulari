YIL = ["2021", "2022", "2023", "2024", "2025"]
BAL = {"Ayşe": [120, 120, 140, 160, 160], "Bekir": [200, 180, 140, 100, 80], "Zehra": [60, 100, 140, 180, 200]}
def _im(j, x, y, r): return (f'<circle cx="{x}" cy="{y}" r="6" fill="{r}"/>', K.dik(x - 6, y - 6, 12, 12, "#fff", r, sw=2.6), f'<path d="M{x} {y-8}l8 14h-16Z" fill="{r}"/>')[j]
def bal():
    Y = lambda v: 290 - v * 1.2; X = [120 + 105 * i for i in range(5)]; o = K.yaz(14, 22, "Bal (kg)", 15, K.K, "start", 700)
    for v in range(0, 201, 20): o += K.cz(66, Y(v), 570, Y(v), K.C if v == 0 else "#d5dbe3", 1.6 if v == 0 else 1) + K.yaz(58, Y(v) + 5, v, 14, a="end")
    o += K.cz(66, 40, 66, 290, K.C, 1.6)
    for x, y in zip(X, YIL): o += K.cz(x, 46, x, 290, "#e6eaf0") + K.yaz(x, 311, y, 15)
    for j, (ad, L) in enumerate(BAL.items()):
        r = ("#2563eb", "#b45309", "#15936b")[j]
        for i in range(4): o += K.cz(X[i], Y(L[i]), X[i + 1], Y(L[i + 1]), r, 2.8, ("", "9 5", "2 4")[j])
        for i in range(5):
            if i != 2: o += _im(j, X[i], Y(L[i]), r)
        o += K.yaz(584, Y(L[4]) + 5, ad, 16, r, "start", 700)
    return K.svg(650, 322, o + f'<circle cx="{X[2]}" cy="{Y(140)}" r="7" fill="{K.C}"/>')
def ilan():
    Y = lambda v: 260 - (v - 140) * 3; o = K.dik(4, 4, 372, 302, "#fffaf0", "#b45309", 8, 2) + K.yaz(190, 34, "2025'in şampiyonu Zehra!", 19, "#b45309", w=700) + K.yaz(18, 62, "Bal (kg)", 15, a="start", w=700)
    for v in (140, 160, 180, 200): o += K.cz(70, Y(v), 350, Y(v), K.C if v == 140 else "#cfd6df", 1.4) + K.yaz(62, Y(v) + 5, v, 15, a="end")
    for x, ad, v in ((110, "Ayşe", 160), (230, "Zehra", 200)): o += K.dik(x, Y(v), 70, Y(140) - Y(v), "#7ea6f5" if ad == "Ayşe" else "#f7c948", K.C, sw=1.4) + K.yaz(x + 35, 284, ad, 16, w=700)
    return K.svg(380, 310, o)
def bos():
    Y = lambda v: 260 - v * 1.1; o = K.yaz(18, 24, "Bal (kg)", 15, a="start", w=700)
    for v in range(0, 201, 20): o += K.cz(70, Y(v), 350, Y(v), K.C if v == 0 else "#b9c3d0", 1.6 if v == 0 else 1) + K.yaz(62, Y(v) + 5, v, 14, a="end")
    for x, ad, v in ((110, "Ayşe", 160), (230, "Zehra", 200)): o += '<g class="cvp" display="none">' + K.dik(x, Y(v), 70, 260 - Y(v), "#f3b5ad", "#c0392b", sw=1.4) + "</g>" + K.yaz(x + 35, 284, ad, 16, w=700)
    return K.svg(380, 296, o + K.cz(70, 36, 70, 260, K.C, 1.6))
def ari():
    o = ""
    for i, (x, y, r) in enumerate([(70, 60, "#f7c948"), (132, 60, "#fbe08a"), (101, 114, "#f7c948"), (163, 114, "#fbe08a"), (194, 60, "#f7c948"), (39, 114, "#fbe08a"), (225, 114, "#f7c948")]):
        o += f'<path d="M{x} {y-34}l30 17v34l-30 17l-30 -17v-34Z" fill="{r}" stroke="#b45309" stroke-width="2.4"/>'
    for x, y in ((101, 112), (194, 58)):
        o += f'<ellipse cx="{x-3}" cy="{y-13}" rx="8" ry="11" fill="#fff" stroke="#46566b" stroke-width="1.4"/><ellipse cx="{x+9}" cy="{y-12}" rx="7" ry="10" fill="#fff" stroke="#46566b" stroke-width="1.4"/><ellipse cx="{x}" cy="{y}" rx="18" ry="10" fill="#f59e0b" stroke="#1f2a33" stroke-width="1.8"/><path d="M{x-6} {y-9}v18M{x+3} {y-9}v18" stroke="#1f2a33" stroke-width="4"/><circle cx="{x+17}" cy="{y}" r="6" fill="#1f2a33"/>'
    return K.svg(264, 160, o)
E = dict(kod="M.8.4.1.1", sinif=8, cikti="En fazla üç veri grubuna ait çizgi ve sütun grafiklerini yorumlar.", tur="Pekiştirme (konu bitince)", ad="Üç Arıcının Bal Hasadı", calisma="Bireysel başlanır, ikili tamamlanır", sure="15 dakika",
 amac="Üç veri grubunu gösteren grafiği okuyup ona soru yazmak, eksenin bizi nasıl yanıltabileceğini görmek.",
 giris="<p>Ayşe, Bekir ve Zehra aynı yaylada arıcılık yapmaktadır. Kooperatif, üçünün beş yıllık bal hasadını tek çizgi grafiğinde toplamıştır.</p><p>Bu grafik önce sizi sorulara, sonra da pazarda asılı bir ilana götürecektir.</p>",
 gorsel=ari(), gorsel_mm=52, kes=3,
 gorevler=[
  ("CEVABI VERDİK, SORUYU SİZ YAZIN", "Aşağıdaki her cevaba uyan bir soru yazınız. Soruyu yanıtlamak için grafikten en az iki veri okumak gereksin.", [("svg", bal(), 146), ("tablo", ["Cevap", "Benim sorum", "Grafikten okunacak veriler"], [["2023", C("Hangi yıl üç arıcı da aynı miktarda bal almıştır?"), C("2023: 140, 140, 140 kg")], ["40 kg", C("Zehra'nın hasadı 2021'den 2022'ye kaç kilogram artmıştır?"), C("60 ve 100 kg")], ["Ayşe", C("2021'den 2025'e hasadındaki değişim en az olan arıcı kimdir?"), C("Ayşe 120 → 160, Bekir 200 → 80, Zehra 60 → 200 kg")]], [.8, 3.6, 2.6], 16)], "Örnek sorulardır. 40 kg için “2025'te Zehra, Ayşe'den kaç kilogram fazla bal almıştır?” sorusu da uyar. Cevabı tek olan ve iki veri kullanan her soru kabul edilir."),
  ("CÜMLEYİ ONAR", "Yerel gazetedeki üç cümlenin hiçbiri grafikle tam uyuşmuyor. Her cümleyi grafikteki verilere göre düzeltiniz.", [("tablo", ["Gazetedeki cümle", "Grafiğin söylediği", "Düzelttiğim cümle"], [["Bekir'in hasadı her yıl aynı miktarda azaldı.", C("Azalmalar 20, 40, 40 ve 20 kg"), C("Bekir'in hasadı her yıl azaldı ama azalma miktarı değişti.")], ["Üç arıcının toplam hasadı her yıl arttı.", C("380, 400, 420, 440, 440 kg"), C("Toplam 2024'e kadar arttı, 2025'te değişmedi.")], ["Zehra 2026'da 220 kg bal alacak.", C("Grafik 2025'te bitiyor, son değer 200 kg"), C("Zehra'nın hasadı 2025'e kadar arttı; 2026'yı grafikten bilemeyiz.")]], [2.3, 2.3, 3], 15)], None),
  ("İLANA CETVEL TUT", "Zehra'nın pazardaki ilanında “Balım, Ayşe'ninkinin üç katı!” yazıyor. İki sütunun boyunu ölçüp tabloyu doldurunuz.", [("svg", ilan(), 88), ("tablo", ["", "Ayşe", "Zehra", "Zehra ÷ Ayşe"], [["Sütunun boyu (cm)", C("yaklaşık 1,4"), C("yaklaşık 4,2"), C("3")], ["2025 hasadı (kg)", C("160"), C("200"), C("1,25")]], [1.6, 1, 1, 1.2], 10)], None),
  ("DÜRÜST GRAFİĞİ ÇİZ", "Aynı iki veriyi dikey ekseni 0'dan başlayan sütun grafiğiyle gösteriniz. İlanın okuyanı nasıl yanılttığını ve doğru sözün ne olabileceğini yazınız.", [("svg", bos(), 96), ("satir", 4)], "<style>.cvp{display:inline}</style>İlanda dikey eksen 140'tan başlıyor. Sütunlar hasadın yalnız 140 kg'ı aşan bölümünü gösteriyor: 20 ve 60. Bu yüzden biri ötekinin üç katı görünüyor. Doğru söz: “Ayşe'den 40 kg fazla bal aldım.” ya da “Hasadım Ayşe'ninkinin 1,25 katı.”")],
 ogretmen=[("Süreç", "Öğrenci üç veri grubunu karşılaştırarak okur (1), yoruma kanıt arar (2), eksenin görünüşe etkisini ölçerek bulur (3) ve grafiği yeniden kurar (4)."),
  ("Hazırlık", "Her öğrencide cetvel bulunsun. Kâğıdı yüzde yüz ölçekle basınız; ölçek değişse de iki sütunun oranı 3 kalır."),
  ("Uygulama", ["5 dk: 1. görev bireysel yapılır. İkililer sorularını değişip yanıtlar.", "3 dk: 2. görevde her öğrenci en az iki cümle düzeltir.", "3 dk: 3. görevde sütunlar ölçülür.", "4 dk: 4. görev yapılır, iki doğru ilan sözü okunur."]),
  ("Olası yanılgılar ve sorulacak soru", ["Bütün soruları tek noktadan yanıtlanacak biçimde yazar. Sorunuz: Cevabı bulmak için parmağınızı grafikte kaç yere koydunuz?", "“Çizgi yukarı gidiyorsa gelecek yıl da artar.” Sorunuz: Grafikte 2026 için bir nokta var mı?", "“Sütun üç kat uzunsa miktar da üç kattır.” Sorunuz: Sütunun alt ucu hangi sayıda?"]),
  ("Destek", "Üç çizgiden birini izlerken ötekileri kâğıt şeritle kapatsın, yılların altına değerleri yazsın."),
  ("Zenginleştirme", "Aynı iki veriyi, farkı olduğundan küçük gösterecek bir eksenle çizsinler. Örnek: 0'dan 1000'e giden eksen."), ("Dayanak", "2018 programı M.8.4.1.1. Kişiler ve veriler kurgudur.")])
