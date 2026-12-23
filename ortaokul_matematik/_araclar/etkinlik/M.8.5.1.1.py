def _top(x, y, r, f): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{K.C}" stroke-width="1.8"/>'
def vitrin():
    o = K.dik(6, 6, 388, 216, "#f7faff", "#8aa5e6", 12, 2) + K.yaz(26, 34, "Kap", 19, K.K, "start", 700) + K.yaz(176, 34, "Tat", 19, K.K, "start", 700) + K.cz(158, 18, 158, 210, "#8aa5e6", 1.4)
    o += f'<path d="M42 82h42l-21 64Z" fill="#e2b77c" stroke="{K.C}" stroke-width="1.8"/><path d="M52 82l20 36M74 82l-20 36" stroke="#a87b3d" stroke-width="1.3"/>' + K.yaz(63, 192, "külah", 19)
    o += f'<path d="M98 104h48l-8 42h-32Z" fill="#cfe0ff" stroke="{K.C}" stroke-width="1.8"/>' + K.yaz(122, 192, "kâse", 19)
    for x, f, ad in ((206, "#fffdf2", "kaymak"), (276, "#d9465f", "vişne"), (346, "#a8c97f", "fıstık")): o += _top(x, 114, 29, f) + K.yaz(x, 192, ad, 19)
    return K.svg(400, 228, o)
def kutular(n=10):
    o = ""
    for i in range(n): x, y = 6 + 150 * (i % 5), 6 + 62 * (i // 5); o += K.dik(x, y, 140, 52, "#fff", "#7f8ea3", 8, 1.5)
    return K.svg(756, 126, o)
def kap():
    o = K.dik(6, 16, 508, 84, "#eaf1ff", "#46566b", 12, 2); L = "KVKLKVKKLV"
    for i, h in enumerate(L): o += _top(36 + 50 * i, 58, 20, {"K": "#fffdf2", "V": "#d9465f", "L": "#f7e463"}[h]) + K.yaz(36 + 50 * i, 64, h, 17, "#fff" if h == "V" else K.C, w=700)
    return K.svg(520, 132, o + K.yaz(260, 124, "K: kaymak · V: vişne · L: limon", 17, w=700))
E = dict(kod="M.8.5.1.1", sinif=8, cikti="Bir olaya ait olası durumları belirler.", tur="Keşif (konudan önce)", ad="Dondurmacı Kaç Farklı Sipariş Duyar?", calisma="İkili çalışma", sure="10 dakika",
 amac="Karşımıza çıkabilecek siparişlerin hepsini, eksiksiz ve yinelemeden yazmanın yolunu aramak.",
 giris="<p>Dondurmacı Kadir'e gelen her müşteri <b>bir kap</b> ve <b>bir tat</b> seçer. Kadir, müşteri konuşmadan önce ne duyabileceğini merak ediyor.</p><p>Bugün vitrinde çizimdeki 2 kap ve 3 tat var.</p>",
 gorsel=vitrin(), gorsel_mm=62,
 gorevler=[
  ("ÖNCE TAHMİN ET", "Müşterinin kaç farklı sipariş verebileceğini tahmin edip gerekçenizi yazınız. Dördüncü sütunu 2. görevden sonra doldurunuz.", [("tablo", ["Vitrinde ne var?", "Tahminim", "Gerekçem", "Yazıp saydım", "Konu sonunda: Düzeltmem"], [["2 kap, 3 tat", C("5 ya da 6"), C("Serbest"), C("6"), C("Konu bitince")], ["2 kap, 4 tat", C("6 ya da 8"), C("Serbest"), C("8"), ""], ["3 kap, 3 tat", C("6 ya da 9"), C("Serbest"), C("9"), ""]], [1.6, 1.2, 3.2, 1.4, 2.4], 10)], "Tahminler örnektir; gerekçesi olan her tahmin kabul edilir, puanlanmaz."),
  ("HEPSİNİ YAZ", "Bugünkü vitrine göre her kutuya farklı bir sipariş yazınız. Bütün kutuların dolması gerekmez.", [("svg", kutular(), 172), ("metin", "Öteki iki vitrini de burada, kısaltarak deneyebilirsiniz:"), ("bos", 16)], "6 sipariş: külah kaymak, külah vişne, külah fıstık, kâse kaymak, kâse vişne, kâse fıstık. Öteki vitrinlerde 8 ve 9 sipariş çıkar. Kısaltma, renk ya da çizim kullanan listeler de kabul edilir."),
  ("İKİSİ DE HAKLI OLABİLİR Mİ?", "Kadir, çizimdeki tepsiden bakmadan bir top alıyor. Ela “3 farklı sonuç var.”, Umut “10 farklı sonuç var.” diyor. İkisinin neyi saydığını yazınız.", [("svg", kap(), 116), ("satir", 3)], "Ela gelebilecek tatları saymıştır: kaymak, vişne, limon. Umut tepsideki topları tek tek saymıştır: 5 kaymak, 3 vişne, 2 limon, toplam 10 top. İkisi de kendi saydığı şey için haklıdır.")],
 ogretmen=[("Dersteki yeri", "Olasılık konusuna başlarken yapılır, puanlanmaz. “Olası durum”, “çıktı” ve “olasılık” sözcükleri öğrenci kâğıdında bilerek geçmez; siz de konu işlenene kadar kullanmayınız."),
  ("Uygulama", ["3 dk: Tahmin ve gerekçe yazılır, doğru sayı söylenmez.", "4 dk: 2. görev yapılır, tablonun dördüncü sütunu doldurulur.", "3 dk: 3. görev konuşularak yazılır."]),
  ("Geri dönüş", "Çıktı işlenince son sütun doldurulur. Öğrenci 3. göreve dönüp şu cümleyi tamamlar: “Bir topun çekilmesinde … olası durum vardır, çünkü …”"),
  ("Dikkat", "3. görevde kimseyi yanlış ilan etmeyiniz. Bundan sonraki derslerde her topun ayrı sayıldığını, eş şansın böyle görüldüğünü bu tepsiyle anlatabilirsiniz."),
  ("Olası yanılgılar ve sorulacak soru", ["“2 kap ile 3 tat 5 sipariş eder.” Sorunuz: Külah isteyen müşteri kaç ayrı tat söyleyebilir? Kâse isteyen?", "Külah vişne ile vişne külahı iki sipariş sayar. Sorunuz: Kadir bu iki müşteriye farklı bir şey mi verir?", "Siparişleri gelişigüzel yazıp birini unutur. Sorunuz: Listenizde her kabın yanında üç tat da var mı?"]),
  ("Destek", "İki kap için iki satır açtırınız. Öğrenci her satıra üç tadı sırayla yazsın."),
  ("Zenginleştirme", "Bir külaha üst üste iki top konuyor, tatlar kaymak ve vişne. Hangi top altta diye bakılırsa kaç farklı külah olur? (4: KK, KV, VK, VV)"), ("Dayanak", "2018 programı M.8.5.1.1. Bağlam kurgudur.")])
