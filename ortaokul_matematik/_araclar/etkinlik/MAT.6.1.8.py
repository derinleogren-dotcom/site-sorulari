def _kur():
    o = ""  # 10 birim = 1 mm, gerçek boy
    for i, (ad, x, u, r) in enumerate((("K", 90, 840, 0), ("L", 90, 1270, 1), ("M", 1080, 560, 2))):
        y = (20, 160, 20)[i]; o += K.dik(x, y, u, 90, K.ACIK[r], K.C, sw=4) + K.yaz(x - 42, y + 62, ad, 46, w=700)
        o += "".join(K.cz(x + 40 + 80 * j, y + 45, x + 80 + 80 * j, y + 45, "#7f8ea3", 5) for j in range(int((u - 40) // 80)))
    return K.svg(1700, 270, o)
BR = ("km", "m", "dm", "cm", "mm"); CR = [("Patika", ("0,48", "480", "4800", "48 000", "480 000"), 0, (0, 1)), ("Kumaş topu", ("0,0035", "3,5", "35", "350", "3500"), 1, (1,)), ("Yaka", ("", "0,072", "0,72", "7,2", "72"), 4, (3, 4))]
def _zincir(c):
    o = ""; X = lambda j: 104 + 124 * j
    for j, b in enumerate(BR): o += K.yaz(X(j) + 42, 20, b, 18, K.K, w=700)
    for j in range(4): o += f'<path d="M{X(j)+56} 26q48 -22 92 0" fill="none" stroke="{K.M}" stroke-width="2"/><path d="M{X(j)+152} 28l-12 -1l6 -9Z" fill="{K.M}"/>' + K.dik(X(j) + 82, 2, 48, 24, "#fff", K.M, 5, 1.4) + (K.yaz(X(j) + 106, 20, ("×1000" if not j else "×10"), 14, "#c0392b", w=700) if c else K.yaz(X(j) + 88, 20, "×", 16, K.M, "start", 700))
    for i, (ad, v, g, uy) in enumerate(CR):
        y = 40 + 48 * i; o += K.yaz(4, y + 24, ad, 16, a="start", w=700)
        for j in range(5):
            if not v[j]: continue
            o += K.dik(X(j), y, 84, 36, K.Z if j == g else "#fff", "#46566b", 6, 1.5) + (K.yaz(X(j) + 42, y + 24, v[j], 17, w=700) if j == g else K.yaz(X(j) + 42, y + 24, v[j], 16, "#c0392b", w=700) if c else "")
            if j < 4 and v[j + 1]: o += K.cz(X(j) + 84, y + 18, X(j + 1), y + 18, "#7f8ea3", 1.6)
            if c and j in uy: o += f'<ellipse cx="{X(j)+42}" cy="{y+18}" rx="46" ry="21" fill="none" stroke="#c0392b" stroke-width="1.8"/>'
    return K.svg(690, 180, o)
_m = '<path d="M20 96C20 40 110 40 110 96S44 142 44 100S86 66 86 96" fill="none" stroke="#f7c948" stroke-width="17"/><path d="M12 150H210" stroke="#f7c948" stroke-width="26"/>' + "".join(K.cz(18 + 12 * i, 137, 18 + 12 * i, 137 + (14 if i % 5 == 0 else 8), K.C, 1.6) for i in range(16)) + K.dik(200, 133, 12, 34, "#5b6b7a") + K.yaz(112, 194, "Terzinin mezurası", 17, K.K, w=700)
_m += '<path d="M236 40l52 -14l52 14l52 -14v124l-52 14l-52 -14l-52 14Z" fill="#dff1e2" stroke="#46566b" stroke-width="1.8"/><path d="M288 26v124M340 40v124" stroke="#9db8a4" stroke-width="1.4"/><path d="M236 116q50 -22 76 0t80 -8v14q-52 22 -80 8t-76 0Z" fill="#a9c1f7"/><path d="M254 90q26 -44 60 -20t58 -12" fill="none" stroke="#d9465f" stroke-width="3" stroke-dasharray="7 5"/><circle cx="254" cy="90" r="6" fill="#d9465f"/><path d="M372 60l-9 -20a9 9 0 1 1 18 0Z" fill="#d9465f"/>' + K.yaz(314, 194, "Haritacının paftası", 17, K.K, w=700)
E = dict(kod="MAT.6.1.8", sinif=6, cikti="Karşılaştığı günlük hayat ya da matematiksel durumlarda standart uzunluk ölçme birimlerini değerlendirebilme", tur="Pekiştirme (konu bitince)", ad="Terzi ile Haritacı", calisma="İkili çalışma", sure="15 dakika",
 amac="Uzunlukları ölçüp metreyle karşılaştırmak, birimler arasında doğru çevirme yapmak.",
 giris="<p>Terzi Melahat, kardeşi haritacı Kerem ile aynı dükkânı paylaşır. Melahat'in işinde bir milimetre bile önemlidir. Kerem ise kilometrelerce yol ölçer.</p><p>İkisi de ölçüye metreden başlar. Siz de cetvelinizi ve mezuranızı hazırlayınız.</p>",
 gorsel=K.svg(404, 204, _m), gorsel_mm=68, kes=3,
 gorevler=[
  ("BEDENİNDEKİ METRE", "Her uzunluğu önce tahmin edip sonra mezurayla ölçünüz. Ölçümünüzü metreyle karşılaştırınız.", [("tablo", ["Uzunluk", "Tahminim (cm)", "Ölçümüm (cm)", "Ölçümüm (m)", "1 metreden ne kadar kısa ya da uzun?"], [["Bir karışım", C("20"), C("18,5"), C("0,185"), C("81,5 cm kısa")], ["Burnumun ucundan, yana uzattığım kolumun parmak ucuna", C("70"), C("76"), C("0,76"), C("24 cm kısa")], ["İki kolum açıkken parmak uçlarımın arası", C("140"), C("152"), C("1,52"), C("52 cm uzun")]], [2.7, 1.2, 1.2, 1.2, 2], 17)], "Değerler örnektir, her öğrencide değişir. Metreye çevirme ve fark, öğrencinin kendi ölçümüyle tutmalıdır."),
  ("KURDELELERİ ÖLÇ", "Terzinin kestiği kurdeleler gerçek boyda çizilmiştir. Boylarını cetvelle ölçüp tabloyu tamamlayınız.", [("svg", _kur(), 170), ("tablo", ["Kurdele", "mm", "cm", "cm ve mm", "m"], [["K", C("84"), C("8,4"), C("8 cm 4 mm"), C("0,084")], ["L", C("127"), C("12,7"), C("12 cm 7 mm"), C("0,127")], ["M", C("56"), C("5,6"), C("5 cm 6 mm"), C("0,056")]], [1, 1.4, 1.4, 1.8, 1.4], 13)], "Ölçmede 1 mm fark kabul edilir."),
  ("ÇEVİRME ZİNCİRİ", "Okların üstündeki sayıları bulup zincirleri tamamlayınız. Sonra her satırda, o uzunluğu söylemek için en uygun gördüğünüz birimi daire içine alınız.", [("svg", _zincir(False), 176, _zincir(True))], "Sola giderken aynı sayıya bölünür. Uygun birim örnektir: Patikada m ya da km, kumaşta m, yakada cm ya da mm. Gerekçesi olan başka seçim kabul edilir."),
  ("KARIŞAN NOTLAR", "Çırak, iki ustanın notlarını temize çekerken bazı ölçüleri yanlış çevirmiştir. Her notu inceleyip yanlış olanı düzeltiniz ve nedenini yazınız.", [("tablo", ["Çırağın notu", "Doğru mu? Doğrusu ne?", "Nasıl anladım?"], [["Köyün çeşmesi 1,25 km, yani 125 m uzakta.", C("Yanlış. 1250 m"), C("1 km 1000 m'dir; 1,25 km, 1000 m'den kısa olamaz.")], ["Perde 2 m 5 cm, yani 2,5 m.", C("Yanlış. 2,05 m"), C("5 cm, metrenin yüzde 5'idir. 2,5 m, 2 m 50 cm demektir.")], ["Kapı 2100 mm, yani 2,1 m yüksek.", C("Doğru"), C("1000 mm 1 m'dir. 2100 : 1000 = 2,1")]], [2.6, 2, 3], 21)], None),
  ("HANGİ USTAYA GİDER?", "Aşağıdaki işleri yapacak ustayı ve kullanacağı birimi seçip yazınız. Son satıra kendi örneğinizi ekleyiniz.", [("tablo", ["Ölçülecek uzunluk", "Usta", "Birim", "Metreye göre gerekçem"], [["İki köy arasındaki yol", C("Haritacı"), C("km"), C("1 m'den binlerce kat uzundur.")], ["İğne deliğinin genişliği", C("Terzi"), C("mm"), C("1 m'nin binde biri kadardır.")], [C("Tarlanın kenarı"), C("Haritacı"), C("m"), C("Metre tek tek sayılabilir.")]], [2.2, 1.2, .9, 3], 15)], "Son satır örnektir. Uzunluğa uygun birim ve metreyle yapılan her karşılaştırma kabul edilir.")],
 ogretmen=[("Süreç", "Metreyi ölçüt alma (1. görev), standart birimle ölçme (1 ve 2), sonuçları başka birimlerle karşılaştırma (3), karşılaştırmaya dayanarak yargıda bulunma (4 ve 5)."),
  ("Hazırlık", "Her ikiliye bir mezura ve cetvel gerekir. Kâğıdı yüzde 100 ölçekle bastırınız; \"sayfaya sığdır\" seçilirse kurdelelerin boyu değişir. K kurdelesi 8,4 cm çıkmalıdır."),
  ("Uygulama", ["4 dk: İkililer birbirini ölçer, tahminle karşılaştırır.", "3 dk: Kurdeleler ölçülür.", "3 dk: Zincir tamamlanır.", "3 dk: Çırağın notları düzeltilir.", "2 dk: 5. görev yapılır, birkaç örnek okunur."]),
  ("Dikkat", "Ölçülen bedenler karşılaştırılmaz, sonuçlar sınıfta okunmaz. İstemeyen öğrenci kendi yerine masa ve kapı gibi eşyaları ölçebilir."),
  ("Olası yanılgılar ve sorulacak soru", ["\"2 m 5 cm = 2,5 m.\" Sorunuz: Yarım metre kaç santimetredir?", "Küçük birime geçerken böler. Sorunuz: Aynı yolu küçük adımla mı, büyük adımla mı daha çok adımda yürürsünüz?", "Cetvelin ucundan ölçmeye başlar. Sorunuz: Sıfır çizgisi cetvelin neresinde?"]),
  ("Destek", "Mezurayı açıp 1 metrenin içindeki 10 desimetreyi renkli mandallarla işaretletiniz."),
  ("Zenginleştirme", "Adımlarını kullanarak bir koridorun uzunluğunu tahmin etsinler, sonra mezurayla denetlesinler."), ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.6.1.8. Çevirmeler m-km ve m-dm-cm-mm ile sınırlıdır. Kişiler kurgudur.")])
