# .gz: yanıt katmanı; öğrencide gizli, öğretmende cevap metnine konan AC stiliyle görünür
GZ = lambda s: f'<g class="gz" style="display:none">{s}</g>'
AC = "<style>.gz{display:inline!important}.gy{display:none}</style>"
KR = "#c0392b"
def ok(x1, y, x2, r="#5b6b7a"): return K.cz(x1, y, x2 - 8, y, r, 2.4) + f'<path d="M{x2} {y}l-11 -6v12Z" fill="{r}"/>'
def tank(x, y, w, h, d, sut=0):
    a = f'<polygon points="{x},{y} {x+d},{y-d*.6} {x+w+d},{y-d*.6} {x+w},{y}" fill="#f4f7fb" stroke="#1f2a33" stroke-width="2"/><polygon points="{x+w},{y} {x+w+d},{y-d*.6} {x+w+d},{y+h-d*.6} {x+w},{y+h}" fill="#d3dcea" stroke="#1f2a33" stroke-width="2"/>' + K.dik(x, y, w, h, "#e8eef7", "#1f2a33", sw=2)
    if sut:
        z = y + h - h * sut
        a += K.dik(x, z, w, h * sut, "#a9c1f7", "#2563eb", sw=2) + f'<polygon points="{x+w},{z} {x+w+d},{z-d*.6} {x+w+d},{y+h-d*.6} {x+w},{y+h}" fill="#8fadf0" stroke="#2563eb" stroke-width="2"/>'
    return a
gugum = '<path d="M232 72h36v14c0 10 22 16 22 34v62q0 10 -10 10h-60q-10 0 -10 -10v-62c0 -18 22 -24 22 -34Z" fill="#cfd8e3" stroke="#1f2a33" stroke-width="2"/><rect x="226" y="60" width="48" height="13" rx="4" fill="#9fb0c4" stroke="#1f2a33" stroke-width="2"/><path d="M210 128q-16 4 -12 26M290 128q16 4 12 26" fill="none" stroke="#1f2a33" stroke-width="3"/>'
sise = '<path d="M340 104h18v16c0 7 10 10 10 20v46q0 6 -6 6h-26q-6 0 -6 -6v-46c0 -10 10 -13 10 -20Z" fill="#fff" stroke="#1f2a33" stroke-width="2"/><path d="M331 146h36v40q0 5 -5 5h-26q-5 0 -5 -5Z" fill="#cfe0ff"/><rect x="337" y="95" width="24" height="10" rx="3" fill="#2563eb"/>'
gor = K.svg(400, 226, tank(14, 82, 140, 110, 34) + K.dik(66, 192, 10, 8, "#5b6b7a") + K.dik(100, 192, 10, 8, "#5b6b7a") + gugum + sise + K.yaz(90, 220, "Tank", 19, w=700) + K.yaz(250, 218, "Güğüm", 19, w=700) + K.yaz(349, 218, "Şişe", 19, w=700))
SOL = [("Soğutma tankı", "2 m³"), ("Güğüm", "40 dm³"), ("Şişe", "500 cm³"), ("Numune tüpü", "20 cm³"), ("Maya damlalığı", "1000 mm³")]
SAG = ["2 cL", "40 L", "1 mL", "2 L", "5 dL", "2000 L"]; ES = [5, 1, 4, 0, 2]
def esle():
    o = ""; h = 46
    for i, (a, b) in enumerate(SOL): y = 26 + i * h; o += K.dik(8, y, 268, 31, K.Z, "#8aa5e6", 6) + K.yaz(18, y + 21, a, 16, a="start", w=700) + K.yaz(266, y + 21, b, 16, a="end", w=700) + f'<circle cx="290" cy="{y+15.5}" r="4.5" fill="#1e3a8a"/>'
    for i, a in enumerate(SAG): y = 6 + i * h; o += K.dik(504, y, 128, 31, "#fff7e6", "#d9a441", 6) + K.yaz(568, y + 21, a, 16, w=700) + f'<circle cx="490" cy="{y+15.5}" r="4.5" fill="#1e3a8a"/>'
    return K.svg(640, 276, o + GZ("".join(K.cz(290, 41.5 + i * h, 490, 21.5 + j * h, KR, 2.4) for i, j in enumerate(ES))))
def zincir():
    o = ""; ust = [("0,003", "m³"), ("3", "dm³"), ("3000", "cm³"), ("3 000 000", "mm³")]; alt = [("3", "L"), ("30", "dL"), ("300", "cL"), ("3000", "mL")]
    for y, L, v, c in ((24, ust, 1, "× 1000"), (142, alt, 0, "× 10")):
        for i, (d, b) in enumerate(L):
            x = 8 + i * 169; o += K.dik(x, y, 117, 44, "#fff" if i != v else K.Z, "#2563eb", 7, 1.8) + K.yaz(x + 109, y + 28, b, 17, K.K, "end", 700)
            t = K.yaz(x + 38, y + 28, d, 17 if len(d) < 8 else 14, K.C if i == v else KR, w=700); o += t if i == v else GZ(t)
            if i < 3: o += ok(x + 119, y + 22, x + 167) + '<g class="gy">' + K.yaz(x + 143, y + 8, "× …", 15, w=700) + "</g>" + GZ(K.yaz(x + 143, y + 8, c, 14, KR, w=700))
    return K.svg(640, 196, o + GZ(K.cz(235, 68, 66, 142, KR, 2.2, "6 4") + K.cz(404, 68, 573, 142, KR, 2.2, "6 4")))
depo = K.svg(380, 210, tank(74, 62, 220, 110, 56, .4) + K.yaz(184, 198, "2 m", 19, w=700) + K.yaz(340, 178, "1 m", 19, w=700) + K.yaz(66, 156, "40 cm", 19, K.K, "end", 700))
E = dict(kod="MAT.7.4.5", sinif=7, cikti="Hacim ölçme birimleri arasındaki ilişkileri değerlendirebilme", tur="Pekiştirme (konu bitince)", ad="Sütün Yolculuğu", calisma="Bireysel çalışma", sure="15 dakika",
 amac="Aynı hacmi farklı birimlerle yazmak, yanlış yazılmış ölçüleri bulup düzeltmek.",
 giris="<p>Kars'taki bir süt toplama merkezine süt güğümlerle gelir, tankta soğutulur ve şişelenir. Merkezde bazı kapların ölçüsü küp birimleriyle, bazılarınınki litre ve onun küçük birimleriyle yazılmıştır.</p><p>Görevli Songül, ölçüleri karıştırmamak için sizden yardım istemektedir.</p>",
 gorsel=gor, gorsel_mm=68, kes=3,
 gorevler=[
  ("KAPLARI EŞLEŞTİR", "Her kabı, aynı hacmi gösteren etiketle bir çizgiyle birleştiriniz. Bir etiket boşta kalacaktır.", [("svg", esle(), 172)], AC + "Boşta kalan etiket 2 L'dir."),
  ("İKİ ZİNCİR", "Bir güğümden alınan 3 dm³ süt iki ayrı zincirde yazılacaktır. Boş kutuları ve okların çarpanlarını doldurunuz.", [("svg", zincir(), 176), ("metin", "<b>Üst zincirle alt zincirde aynı hacmi gösteren kutuları birer çizgiyle birleştiriniz.</b>")], "3 dm³ = 3 L ve 3000 cm³ = 3000 mL. Eşleşen iki çift vardır."),
  ("DEFTERİ DENETLE", "Defterdeki altı kayıttan üçü yanlıştır. Yanlış olanları düzeltiniz ve yapılan hatayı yazınız.", [("tablo", ["Kayıt", "Doğru mu?", "Doğrusu", "Yapılan hata"], [
    ["1,5 m³ = 1500 L", C("Doğru"), C("–"), C("–")],
    ["35 L = 3500 mL", C("Yanlış"), C("35 000 mL"), C("1000 yerine 100 ile çarpılmış.")],
    ["2 dm³ = 200 cm³", C("Yanlış"), C("2000 cm³"), C("Alandaki gibi 100 ile çarpılmış; 1000 ile çarpılmalıydı.")],
    ["75 cm³ = 75 mL", C("Doğru"), C("–"), C("–")],
    ["2 dL = 200 mL", C("Doğru"), C("–"), C("–")],
    ["50 mm³ = 5 cm³", C("Yanlış"), C("0,05 cm³"), C("1000 yerine 10'a bölünmüş.")]], [1.7, 1.1, 1.5, 3.4], 11.5)], None),
  ("TANKTAN ŞİŞEYE", "Tankın tabanı içten 2 m × 1 m'dir, içindeki sütün yüksekliği 40 cm'dir. Tanktaki sütün kaç litre olduğunu bulunuz.", [("svg", depo, 72), ("bos", 24), ("metin", "<b>Sütün 650 litresi peynire ayrılıyor. Kalan sütle 500 cm³'lük kaç şişe dolacağını hesaplayınız.</b>"), ("bos", 28)], "Taban 20 dm × 10 dm, yükseklik 4 dm: 20 · 10 · 4 = 800 dm³ = 800 L. (2 · 1 · 0,4 = 0,8 m³ yolu da doğrudur.) Kalan 800 − 650 = 150 L = 150 000 mL; 500 cm³ = 500 mL; 150 000 : 500 = 300 şişe."),
  ("SONUCUNU YAZ", "Küp birimlerinin zinciri ile litre zinciri arasındaki farkı yazınız. Farkın nedenini, ayrıtı 1 dm olan bir küpü düşünerek açıklayınız.", [("satir", 4)], "Küp birimlerinde komşu iki birim arasında 1000 kat, litre zincirinde 10 kat vardır. Ayrıtı 1 dm olan küpün ayrıtı 10 cm'dir; içine 10 · 10 · 10 = 1000 tane 1 cm³'lük küp sığar. Litre zincirinde ise her birim bir öncekinin onda biri olarak adlandırılmıştır.")],
 ogretmen=[("Süreç", "Öğrenci iki tür birimi ilişkilendirir (1 ve 2. görev), hazır kayıtları karşılaştırıp düzeltir (3), ilişkiyi hesapta kullanır (4) ve bir yargıya varır (5)."),
  ("Uygulama", ["2 dk: 1. görev yapılır, boşta kalan etiket sorulur.", "3 dk: 2. görev yapılır, zincirler tahtada tamamlanır.", "4 dk: 3. görev bireysel yapılır, sıra arkadaşıyla karşılaştırılır.", "4 dk: 4. görev yapılır.", "2 dk: 5. görev çıkış yanıtı olarak yazılır."]),
  ("Hazırlık", "Varsa ayrıtı 1 dm olan saydam bir küp ile 1 litrelik şişe getiriniz. Şişedeki su küpü tam doldurur."),
  ("Olası yanılgılar ve sorulacak soru", ["\"1 dm³ = 10 cm³\" Sorunuz: 1 dm³'lük küpün tabanına kaç tane 1 cm³'lük küp dizilir? Kaç kat gerekir?", "\"Litre daha büyük yazılır, 1 L 1 dm³'ten fazladır.\" Sorunuz: 1 litrelik şişeyi 1 dm³'lük küpe boşaltınca ne olur?", "Tankta 2 · 1 · 40 = 80 yazar. Sorunuz: Üç uzunluk aynı birimle mi yazıldı?"]),
  ("Kabul edilen farklı yanıtlar", ["2. görevde çizgiler farklı renkte ya da numarayla gösterilebilir.", "4. görevde 150 L = 150 dm³, bir şişe 0,5 dm³ alınarak 150 : 0,5 = 300 bulunabilir."]),
  ("Destek", "3. görevde her kaydın yanına önce büyük birimden küçüğe mi, küçükten büyüğe mi gidildiğini ok ile çizdiriniz."),
  ("Zenginleştirme", "Evdeki üç ambalajın üzerindeki mL ya da L değerini cm³ ve dm³ olarak yazsınlar. Kutunun ayrıtlarını ölçüp sonucu sınasınlar."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.7.4.5. Merkez ve ölçüler kurgudur.")])
