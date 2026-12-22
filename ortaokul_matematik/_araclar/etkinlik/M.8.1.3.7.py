# Ölçüler gerçektir: çizim birimi 1/40 cm, basım genişliği = birim / 4 mm.
def pul(x, y, k, no):
    a = k * 40; s = K.dik(x, y, a, a, "#fff", K.C, sw=1.6) + K.dik(x + a*.09, y + a*.09, a*.82, a*.82, K.ACIK[no], "none"); X = lambda t: x + a*t; Y = lambda t: y + a*t; p = lambda L, f: f'<polygon points="{" ".join(f"{X(i):.1f},{Y(j):.1f}" for i, j in L)}" fill="{f}"/>'
    if no == 0: s += K.cz(X(.5), Y(.5), X(.5), Y(.84), "#15936b", 3) + p([(.32, .22), (.42, .34), (.5, .18), (.58, .34), (.68, .22), (.64, .52), (.36, .52)], "#d9465f")
    if no == 1: s += p([(.2, .62), (.8, .62), (.68, .8), (.32, .8)], "#1e3a8a") + p([(.48, .2), (.48, .57), (.24, .57)], "#2563eb") + p([(.53, .28), (.53, .57), (.74, .57)], "#f59e0b")
    if no == 2: s += p([(.38, .4), (.62, .4), (.66, .84), (.34, .84)], "#7c5cc4") + p([(.33, .4), (.67, .4), (.5, .16)], "#1e3a8a")
    if no == 3: s += p([(.14, .82), (.42, .34), (.58, .58), (.66, .46), (.86, .82)], "#15936b") + f'<circle cx="{X(.7):.1f}" cy="{Y(.27):.1f}" r="{a*.08:.1f}" fill="#f59e0b"/>'
    return s
P = [("Lale", "1,44", 1.2), ("Yelkenli", "2,25", 1.5), ("Kule", "4,41", 2.1), ("Dağ", "6,25", 2.5)]
g = ""; x = 40
for i, (ad, al, k) in enumerate(P): g += pul(x + 60 - k*20, 106 - k*40, k, i) + K.yaz(x + 60, 126, ad, 15.5, K.K, w=700) + K.yaz(x + 60, 145, al + " cm²", 15.5, w=600); x += 158
pullar = K.svg(640, 154, g)
def mm(w, h):
    o = ""
    for i in range(w * 10 + 1): o += K.cz(4 + i*4, 4, 4 + i*4, 4 + h*40, "#5b7fc7" if i % 10 == 0 else "#c5d2ee", 1.3 if i % 10 == 0 else .6)
    for i in range(h * 10 + 1): o += K.cz(4, 4 + i*4, 4 + w*40, 4 + i*4, "#5b7fc7" if i % 10 == 0 else "#c5d2ee", 1.3 if i % 10 == 0 else .6)
    return K.svg(w*40 + 8, h*40 + 8, o)
b = 74; tb = "".join(pul(30 + j*b, 12 + i*b, b/40, (i + 2*j) % 4) for i in range(3) for j in range(3)) + K.yaz(30 + 1.5*b, 12 + 3*b + 28, "Tablanın alanı 29,16 cm²", 19, K.K, w=700)
E = dict(kod="M.8.1.3.7", sinif=8, cikti="Ondalık ifadelerin kareköklerini belirler.", tur="Pekiştirme (konu bitince)", ad="Küçük Pulların Kenarı", calisma="Bireysel, sonra ikili denetim", sure="15 dakika",
 amac="Alanı ondalık sayı olan karelerin kenarını hesaplamak, çizerek ve ölçerek doğrulamak.",
 giris="<p>Nadire, dedesinden kalan kare biçimli pulları albüme yerleştirmektedir. Eski defterde pulların yalnız alanları yazılıdır. Albüm cepleri ise kenar uzunluğuna göre seçilmektedir.</p><p>Dedesi en sevdiği dokuz eş pulu, aralarında boşluk bırakmadan kare bir tablaya dizmiştir. Bu tablaya en sonda döneceksiniz.</p>",
 gorsel=K.svg(282, 270, tb), gorsel_mm=52, kes=3,
 gorevler=[
  ("HESAPLA, SONRA ÖLÇ", "Pulların kenarlarını önce hesapla bulunuz. Sonra çizimdeki pulları cetvelle ölçüp son sütunu doldurunuz.", [("svg", pullar, 160), ("tablo", ["Pul", "Alanı (cm²)", "Alanın kesirli yazılışı", "Kesrin karekökü", "Hesapladığım kenar (cm)", "Ölçtüğüm kenar (cm)"], [["Lale", "1,44", O("144/100"), O("12/10"), O("1,2"), C("1,2")], ["Yelkenli", "2,25", C("225/100"), C("15/10"), C("1,5"), C("1,5")], ["Kule", "4,41", C("441/100"), C("21/10"), C("2,1"), C("2,1")], ["Dağ", "6,25", C("625/100"), C("25/10"), C("2,5"), C("2,5")]], [1, 1.1, 1.5, 1.3, 1.6, 1.5], 10)], "Ölçümde 1 mm'lik sapma kabul edilir. Kesirler sadeleştirilmişse (9/4 gibi) sonuç yine doğrudur."),
  ("MİLİMETRELİ KÂĞITTA ÇİZ", "Alanı 0,64 cm² ve 2,56 cm² olan iki pul çiziniz. Her pulun içine kaç küçük kare düştüğünü yanına yazınız.", [("svg", mm(12, 4), 122)], "Kenarlar 0,8 cm ve 1,6 cm'dir: 8 ve 16 küçük bölme. İçlerine 8 · 8 = 64 ve 16 · 16 = 256 küçük kare düşer. Küçük kare 1 mm², yani 0,01 cm²'dir; 64 tanesi 0,64 cm² eder."),
  ("ALBÜM ETİKETLERİNİ DENETLE", "Etiketlerin bir kısmı hatalıdır. Her etiketi kendisiyle çarpma yaparak sınayınız, hatalı olanın doğrusunu yazınız.", [("tablo", ["Etiket", "Alan", "Yazılan kenar", "Kenar × kenar", "Doğru kenar"], [["K", "5,76 cm²", "2,4 cm", C("5,76"), C("2,4 cm")], ["L", "0,36 cm²", "0,06 cm", C("0,0036"), C("0,6 cm")], ["M", "1,69 cm²", "1,3 cm", C("1,69"), C("1,3 cm")], ["N", "4,84 cm²", "2,42 cm", C("5,8564"), C("2,2 cm")], ["P", "0,0225 m²", "0,15 m", C("0,0225"), C("0,15 m")], ["R", "0,49 cm²", "0,07 cm", C("0,0049"), C("0,7 cm")]], [.8, 1.3, 1.4, 1.6, 1.4], 10.5)], "Hatalı olanlar L, N ve R'dir."),
  ("HATANIN KAYNAĞINI BUL", "Üç hatalı etikette iki ayrı düşünme hatası vardır. Bu iki hatayı yazınız.", [("satir", 5)], "L ve R: Sayının ve kökünün virgülden sonraki basamak sayısı aynı sanılmıştır. Oysa 0,6 · 0,6 = 0,36'dır; virgülden sonraki iki basamak kökte bire iner. N: Karekök almak yerine alan ikiye bölünmüştür (4,84 : 2 = 2,42)."),
  ("TABLADAKİ BİR PUL", "Baştaki tabla karedir ve içinde dokuz eş kare pul vardır. Bir pulun kenarını iki farklı yoldan bulunuz.", [("bos", 82)], "1. yol: Tablanın kenarı " + "√29,16 = 5,4 cm'dir. Bir sırada 3 pul vardır, 5,4 : 3 = 1,8 cm. 2. yol: Bir pulun alanı 29,16 : 9 = 3,24 cm²'dir, √3,24 = 1,8 cm.")],
 ogretmen=[("Dersteki yeri", "Ondalık ifadelerin karekökü işlendikten hemen sonra yapılır. Sayıların tümü, kesirli yazılışında payı ve paydası tam kare olan ondalık ifadelerdir."),
  ("Hazırlık", "Kâğıdı \"gerçek boyut\" (%100) seçeneğiyle bastırınız; yoksa ölçümler tutmaz. Cetvel gerekir."),
  ("Uygulama", ["5 dk: 1. görev bireysel yapılır, ölçümler ikili denetlenir.", "3 dk: 2. görevde pullar çizilir.", "4 dk: 3. görevde etiketler ikili arasında bölüşülür, 4. görev birlikte yazılır.", "3 dk: 5. görev bireysel yapılır, iki yol tahtada yan yana yazılır."]),
  ("Olası yanılgılar ve sorulacak soru", ["\"√0,36 = 0,06\" Sorunuz: 0,06 cm kenarlı pul cetvelde görünür mü? 0,06 · 0,06 kaç eder?", "\"Karekök, sayıyı ikiye bölmektir.\" Sorunuz: 1. görevde Dağ pulunun kenarını ölçünce 3,125 cm mi buldunuz?", "\"Karekök hep sayıdan küçüktür.\" Sorunuz: 0,64 ile kökü 0,8'i sayı doğrusunda karşılaştırınız. Hangisi büyük?"]),
  ("Kabul edilen farklı yanıtlar", "2. görevde pulların yeri serbesttir. 4. görevde L ve R için \"payda 100'ün kökü 10'dur, 100 alınmış\" açıklaması da kabul edilir."),
  ("Destek", "1, 4, 9, …, 625 tam karelerinin listesi verilir. Öğrenci ondalık sayıyı önce paydası 100 olan kesre çevirir."),
  ("Zenginleştirme", "Alanı 0,0144 m² olan kare albüm kapağının kenarını önce metre, sonra santimetre olarak bulsunlar (0,12 m = 12 cm); alanı cm²'ye çevirip denetlesinler (144 cm²)."), ("Dayanak", "2018 programı M.8.1.3.7. Bağlam kurgudur.")])
