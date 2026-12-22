def _kare(n): return [("cokgen", [(0, 0)], None)]
p = []
for ox, n, ad in ((20, 4, "1. teras"), (230, 5, "2. teras")):
    b = 30; y0 = 175 - n * b
    p += [("cokgen", [(ox + i * b, y0 + j * b), (ox + i * b + b, y0 + j * b), (ox + i * b + b, y0 + j * b + b), (ox + i * b, y0 + j * b + b)], 1) for i in range(n) for j in range(n)] + [("yazi", ox + n * b / 2, 200, ad)]
E = dict(kod="M.8.1.3.2", sinif=8, cikti="Tam kare olmayan kareköklü bir sayının hangi iki doğal sayı arasında olduğunu belirler.", tur="Keşif (konudan önce)", ad="Terasın Kenarı Kaç Metre?", calisma="İkili çalışma", sure="10 dakika",
 amac="Alanı bilinen bir karenin kenar uzunluğunu tahmin etmek, tahmini deneyerek sınamak.",
 giris="<p>Yayla evinin önüne kare biçimli ahşap bir teras yapılacaktır. Marangoz Nihat, 20 m²'lik döşeme tahtası almıştır ve tahtanın tamamını kullanmak istemektedir.</p><p>Bir kenarın uzunluğunu bilmeden kesime başlayamamaktadır. Çizimde, daha önce yaptığı iki kare teras görülmektedir (her bölme 1 m²).</p>",
 gorsel=K.sekil(400, 212, p), gorsel_mm=78,
 gorevler=[
  ("GÖZLEM", "Çizimdeki iki terasın alanlarını yazınız. 20 m²'lik terasın bu ikisine göre yerini söyleyiniz.", [("satir", 2)], "1. teras 16 m², 2. teras 25 m²'dir. 20 m²'lik teras, birinciden büyük, ikinciden küçüktür."),
  ("TAHMİN ET, SONRA DENE", "Önce ikinci ve üçüncü sütunu doldurunuz. Sonra tahmininizi hesap makinesinde kendisiyle çarpınız.", [("tablo", ["Karenin alanı (m²)", "Kenar için tahminim (m)", "Gerekçem", "Tahminim × tahminim", "Konu sonunda: Düzeltmem"], [["20", C("4,5"), C("Serbest"), C("20,25"), C("Konu bitince")], ["30", C("5,5"), C("Serbest"), C("30,25"), ""], ["40", C("6,3"), C("Serbest"), C("39,69"), ""], ["50", C("7,1"), C("Serbest"), C("50,41"), ""]], [2, 2.2, 3.4, 2.2, 2.6], 11)], "Yazılan sayılar örnektir; gerekçesi olan her tahmin kabul edilir."),
  ("DÜŞÜNCENİ GÖSTER", "Dört karenin kenar uzunluklarını sayı doğrusunda yaklaşık yerlerine işaretleyiniz.", [("svg", K.sayidogru(4, 8, 2), 130)], "20 → 4 ile 5 arası, 30 → 5 ile 6 arası, 40 → 6 ile 7 arası, 50 → 7'nin biraz sağı"),
  ("SÖZÜ SINA", "Nihat'ın çırağı, \"Tahminimiz 4,5 m idi, tam tuttu.\" diyor. Bu sözü bir işlemle sınayınız.", [("satir", 2)], "4,5 · 4,5 = 20,25'tir; 20'den biraz büyüktür. Kenar 4,5 m'den biraz kısadır, söz yaklaşık olarak doğrudur ama tam değildir.")],
 ogretmen=[("Dersteki yeri", "Tam kare olmayan sayılara geçmeden hemen önce yapılır, puanlanmaz. Öğrenci kâğıdında konunun terimi bilerek geçmez; siz de konu sonuna kadar kullanmayınız."),
  ("Uygulama", ["2 dk: 1. görev bireysel yapılır.", "5 dk: Tahminler yazıldıktan sonra hesap makinesi dağıtılır.", "3 dk: İkililer sayı doğrularını karşılaştırır."]),
  ("Geri dönüş", "Çıktı işlendikten sonra tablonun son sütunu doldurulur. Öğrenci her alan için \"… ile … arasındadır\" cümlesini yazar."),
  ("Olası yanılgılar ve sorulacak soru", ["\"Kenar, alanın yarısıdır (10 m).\" Sorunuz: 10 m kenarlı terasın alanı kaç m² olur?", "\"Kenar, alanın dörtte biridir (5 m).\" Sorunuz: 5 × 5 kaç eder? Bölme işleminiz alanla mı, çevreyle mi ilgili?", "\"Böyle bir kare çizilemez.\" Sorunuz: 16 m²'lik kareyi yavaş yavaş büyütüp 25'e getirirken 20'den geçmez miyiz?"]),
  ("Destek", "Tahminde zorlanan öğrenci önce 1, 4, 9, 16, 25, 36, 49, 64 m²'lik karelerin kenarlarını yazar."),
  ("Zenginleştirme", "20 m²'lik terasın kenarını virgülden sonra iki basamakla bulmaya çalışsınlar (4,47 · 4,47 ≈ 19,98)."), ("Dayanak", "2018 programı M.8.1.3.2. Bağlam kurgudur.")])
