---
name: sonuc-motoru
description: Sınıfta uygulanan testin sonuçlarını sisteme döndürür. Öğrencilerin cevaplarından her sorunun gerçekte kolay mı, zor mu, hatalı mı olduğunu, hangi seçeneğin yanılttığını, sınıfın hangi beceride zayıf kaldığını bulur; tekrar ödevini önerir ve motorları gerçek sonuçla geliştirir. Kullanıcı "sonuçları gir", "sınıf sonuçları", "öğrencilerin cevapları", "kaç kişi doğru yaptı", "hangi soru zor geldi", "bu soruyu kimse yapamadı", "10A'nın testi", "analiz et", "tekrar ödevi ver" dediğinde ya da cevap listesi, optik okuma dosyası veya cevap kâğıdı fotoğrafı yolladığında bu skill'i kullan.
---

# Sonuç Motoru

Sorunun iyi olup olmadığını en son sınıf söyler. Bu motor cevapları alır, öğretmene dersini, sisteme hatasını gösterir. Komutlar FeWrite klasöründe `python3 standart/araclar/sonuc.py …` ile çalışır.

## Sonuç girme

1. **Testi bul:** `sonuc.py testler 10-1`. Adlar basılı PDF'deki gibidir: "10-1 Test 6", "10-1 Deneme 3".
2. **Cevapları al.** Kullanıcı hangisini yollarsa:
   - **Liste yapıştırdıysa** (BCAED CADBE…) ya da **fotoğraf** yolladıysa dosyayı sen doldur. Fotoğrafta okuyamadığın harfi uydurma, sor.
   - **Dosya istiyorsa** `sonuc.py sablon "10-1 Test 6" --sinif 10A` ile Excel dosyasını aç ve gönder.
   - **Yalnız "4. soruyu 5 kişi yaptı" dediyse** betik çalıştırma; o soruya bakıp yorumla.
3. **Hesapla:** `sonuc.py isle sonuclar/10-1_Test_6_10A.csv`

## Öğretmene cevap

Kısa yaz, tabloyu dökme:

- Sınıf ortalaması, tek cümle.
- **Derste çözülecek** en çok üç soru ve öğrencinin neden yanıldığı. En çok işaretlenen yanlış seçeneğin nedeni sorunun çözümünde yazar: `havuz.py --cevap 10-1-6/637`.
- **Tekrar edilecek** beceri ve önerilen ödev: `bolum.py sec 10-1-6 --tekrar` aynı konudan, basılmamış soruları seçer.
- Hatalı olabilecek soru varsa en başta söyle.

## Motorlara dönüş

`sonuc.py rapor` (bölüm için `rapor 10-1`) bütün sınıfları toplar.

| Not | Ne yap |
|---|---|
| **Hatalı olabilir** | Soruyu cevaba bakmadan yeniden çöz. Anahtar yanlışsa kullanıcıya söyle, onayla düzelt, Denetim Motoru'nun mührünü yenile. |
| **Çok zor** | Öğretilmemiş bilgi ya da karışık kök var mı bak. Soru sağlamsa konu anlatımı eksiktir. |
| **Çok kolay**, etiketi yanlış | Zorluk etiketini düzeltmeyi öner; bir sonraki testte yeri değişsin. |
| **Ayırmıyor**, seçilmeyen seçenek | Çeldiriciyi yanılgıya dayandırarak yenile. |
| **Bir soru tipi hep zor ya da hep kolay** | Motorları Eğit'e öneri olarak götür; kural tek sınıfla değişmez. |

Havuzda soru değiştirmek kullanıcının onayına bağlıdır. Hepsini tek listede sun, tek onay al.

## Kurallar

- **Öğrenci adı yok.** Dosyada numara yeter; isim gelirse silip numara yaz. Sistem yalnız soru başına sayıları saklar (`sonuclar/sonuclar.json`).
- Öğrenciyi öğrenciyle karşılaştırma, sıralama yapma; soru ve beceri konuşulur.
- 20'den az öğrencide "fikir verir" de; kural değiştirmek için en az iki sınıf ve 60 kâğıt gerekir.

**Eşikler:** çok kolay ≥ %90 doğru · çok zor ≤ %20 · boş ≥ %25 · ayırmıyor: bağıntı < 0,10 (60 kâğıttan sonra) · hatalı olabilir: başarılı öğrenciler anahtar yerine başka seçenekte birleşiyor.
