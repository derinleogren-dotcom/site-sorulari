u = lambda n: f"10<sup>{str(n).replace('-', '−')}</sup>"
D = {1: ("#f7c948", 74, 46), 0: ("#a9c1f7", 68, 42), -2: ("#a3dcbd", 64, 38), -3: ("#f8cfd7", 60, 34)}
R = [[-2, 1, 0, -3, -2], [0, -3, -2, 1, -3], [-2, -3, 0, -2]]; g = ""
for i, r in enumerate(R):
    x = 200 - sum(D[n][1] + 5 for n in r) / 2
    for n in r: f, w, h = D[n]; g += K.dik(x, 62 + 56 * i - h, w, h, f, K.C, 7, 1.6) + K.yaz(x + w / 2 - 1, 62 + 56 * i - h / 2 + 8, u(n), 21, w=700); x += w + 5
g += f'<path d="M8 180H392L364 198H36Z" fill="#dfe4ea" stroke="{K.C}" stroke-width="2"/>' + K.dik(170, 198, 60, 16, "#5b6b7a") + K.dik(110, 214, 180, 34, "#5b6b7a", K.C, 6, 1.6) + K.yaz(200, 238, "Eczane tartısı", 19, "#fff", w=700)
E = dict(kod="M.8.1.2.3", sinif=8, cikti="Sayıların ondalık gösterimlerini 10'un tam sayı kuvvetlerini kullanarak çözümler.", tur="Pekiştirme (konu bitince)", ad="Eczacının Küçük Parçaları", calisma="Bireysel, sonra ikili denetim", sure="15 dakika",
 amac="Bir kütleyi 10'un kuvvetleriyle parçalara ayırmak ve parçalardan yeniden sayıyı kurmak.",
 giris="<p>Eczacı Derya, merhem hazırlarken kütleleri beş çeşit metal parçayla ölçer. Parçaların kütleleri 10<sup>1</sup> g, 10<sup>0</sup> g, 10<sup>−1</sup> g, 10<sup>−2</sup> g ve 10<sup>−3</sup> g'dır.</p><p>Çizimde, tartının üstüne konan parçalar görülmektedir. Her parçanın üzerinde gram olarak kütlesi yazılıdır.</p>",
 gorsel=K.svg(400, 254, g), gorsel_mm=78, kes=3,
 gorevler=[
  ("TARTIYI OKU", "Tartıdaki parçaları çeşitlerine göre sayıp toplam kütleyi 10'un kuvvetleriyle çözümleyiniz. Sonra kütleyi ondalık gösterimle yazınız.", [("bos", 42)], "2 · 10<sup>1</sup> + 3 · 10<sup>0</sup> + 5 · 10<sup>−2</sup> + 4 · 10<sup>−3</sup> = 23,054 g. 10<sup>−1</sup> g'lık parça olmadığı için onda birler basamağı 0'dır."),
  ("PARÇALARI HAZIRLA", "Her kütle için gereken parça sayılarını ya da kütlenin kendisini bulunuz. Bir çeşitten en çok 9 parça vardır.", [("tablo", ["Kütle (g)"] + [u(n) for n in (1, 0, -1, -2, -3)] + ["Çözümlenmiş hâli"], [
    [O("6,3"), O("0"), O("6"), O("3"), O("0"), O("0"), O("6 · 10<sup>0</sup> + 3 · 10<sup>−1</sup>")],
    ["40,207"] + [C(z) for z in "40207"] + [C("4 · 10<sup>1</sup> + 2 · 10<sup>−1</sup> + 7 · 10<sup>−3</sup>")],
    ["0,518"] + [C(z) for z in "00518"] + [C("5 · 10<sup>−1</sup> + 1 · 10<sup>−2</sup> + 8 · 10<sup>−3</sup>")],
    [C("17,06"), "1", "7", "0", "6", "0", C("1 · 10<sup>1</sup> + 7 · 10<sup>0</sup> + 6 · 10<sup>−2</sup>")],
    [C("5,008")] + [C(z) for z in "05008"] + ["5 · 10<sup>0</sup> + 8 · 10<sup>−3</sup>"],
    [C("90,09")] + [C(z) for z in "90090"] + ["9 · 10<sup>1</sup> + 9 · 10<sup>−2</sup>"]], [1.2, .7, .7, .7, .7, .7, 3.6], 13)], None),
  ("ETİKETLERİ DENETLE", "Çırak dört kavanozun etiketine çözümleme yazmıştır. Yanlış etiketleri bulup doğrusunu ve çırağın neyi karıştırdığını yazınız.", [("tablo", ["Kavanoz", "Kütle (g)", "Etiketteki çözümleme", "Denetim notum"], [
    ["K", "7,052", "7 · 10<sup>0</sup> + 5 · 10<sup>−1</sup> + 2 · 10<sup>−2</sup>", C("Yanlış. 7 · 10<sup>0</sup> + 5 · 10<sup>−2</sup> + 2 · 10<sup>−3</sup>. Onda birler basamağındaki 0'ı atlamış.")],
    ["L", "30,4", "3 · 10<sup>1</sup> + 4 · 10<sup>−1</sup>", C("Doğru. Birler basamağı 0 olduğundan yazılmamış.")],
    ["M", "0,069", "6 · 10<sup>−1</sup> + 9 · 10<sup>−2</sup>", C("Yanlış. 6 · 10<sup>−2</sup> + 9 · 10<sup>−3</sup>. Virgülden sonraki ilk 0'ı saymamış.")],
    ["N", "12,5", "1 · 10<sup>2</sup> + 2 · 10<sup>1</sup> + 5 · 10<sup>0</sup>", C("Yanlış. 1 · 10<sup>1</sup> + 2 · 10<sup>0</sup> + 5 · 10<sup>−1</sup>. Virgülü yok sayıp 125'i çözümlemiş.")]], [1, 1.1, 3, 4.4], 24)], None),
  ("ALTI PARÇALIK BULMACA", "Tam altı parça ve tam üç farklı çeşit kullanınız. Bu koşulla kurulabilecek en ağır ve en hafif kütleyi bulunuz.", [("tablo", ["", "Kullandığım parçalar", "Çözümlenmiş hâli", "Kütle (g)"], [["En ağır", C("4 tane 10<sup>1</sup>, 1 tane 10<sup>0</sup>, 1 tane 10<sup>−1</sup>"), C("4 · 10<sup>1</sup> + 1 · 10<sup>0</sup> + 1 · 10<sup>−1</sup>"), C("41,1")], ["En hafif", C("1 tane 10<sup>−1</sup>, 1 tane 10<sup>−2</sup>, 4 tane 10<sup>−3</sup>"), C("1 · 10<sup>−1</sup> + 1 · 10<sup>−2</sup> + 4 · 10<sup>−3</sup>"), C("0,114")]], [1, 3, 3, 1.1], 18), ("metin", "En ağır kütleyi ararken parçaları nasıl seçtiğimi anlatıyorum:"), ("satir", 3)], "Altı parçanın üçü üç farklı çeşide birer birer ayrılır. Geri kalan üç parça, en ağırda en büyük kuvvetten (10<sup>1</sup>), en hafifte en küçük kuvvetten (10<sup>−3</sup>) seçilir."),
  ("SIRA SENDE", "Virgülden sonra üç basamağı olan ve içinde en az bir 0 bulunan bir kütle seçip yalnız çözümlemesini yazınız. Kâğıdı arkadaşınıza veriniz, kütleyi o bulsun.", [("tablo", ["Benim çözümlemem", "Arkadaşımın bulduğu kütle (g)", "Denetimim"], [[C("Örnek: 3 · 10<sup>1</sup> + 2 · 10<sup>−1</sup> + 5 · 10<sup>−3</sup>"), C("30,205"), C("Tuttu.")]], [3.4, 2.2, 1.6], 18)], "Koşula uyan her sayı kabul edilir.")],
 ogretmen=[("Dersteki yeri", "Negatif üsler ve ondalık çözümleme işlendikten sonra yapılır. Okuma (1), iki yönlü çevirme (2), hata bulma (3), koşullu kurma (4) ve üretme (5) görevleri vardır."),
  ("Uygulama", ["2 dk: 1. görev bireysel.", "4 dk: 2. görev bireysel, satırlar ikili denetlenir.", "4 dk: 3. görev ikili konuşularak yazılır.", "3 dk: 4. görev ikili.", "2 dk: 5. görevde kâğıtlar değiştirilir."]),
  ("Kabul edilen farklı yanıtlar", ["Katsayısı 0 olan terimleri yazan öğrencinin çözümlemesi de doğrudur: 7 · 10<sup>0</sup> + 0 · 10<sup>−1</sup> + …", "Terimlerin sırası değişebilir.", "3. görevde hatanın nedeni başka sözcüklerle anlatılabilir; hangi basamağın atlandığı belli olmalıdır."]),
  ("Olası yanılgılar ve sorulacak soru", ["\"Birler basamağı 10<sup>1</sup>'dir.\" Sorunuz: 10<sup>1</sup> g'lık parça kaç gramdır? Bir gramlık parçanın üstünde ne yazar?", "\"0,518'de 5'in kuvveti −3'tür, çünkü üç basamak var.\" Sorunuz: 0,5 g'ı hangi parçadan beş tane koyarak kurarsınız?", "\"5 · 10<sup>0</sup> + 8 · 10<sup>−3</sup> = 5,8\" Sorunuz: 10<sup>−3</sup>, virgülden sonra kaçıncı basamaktır?"]),
  ("Destek", "Öğrenci sayıyı, sütunlarında 10<sup>1</sup>, 10<sup>0</sup>, 10<sup>−1</sup>, 10<sup>−2</sup>, 10<sup>−3</sup> yazan bir basamak tablosuna yerleştirerek başlar."),
  ("Zenginleştirme", "Tam üç çeşitten altı parçayla 1 g'dan hafif en ağır kütleyi arasınlar: 4 · 10<sup>−1</sup> + 1 · 10<sup>−2</sup> + 1 · 10<sup>−3</sup> = 0,411 g."), ("Dayanak", "2018 programı M.8.1.2.3. Eczane ve ölçüler kurgudur.")])
