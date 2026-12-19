# İTA.8.1.2 soru dili düzeltmesi (19.12.2026)

Kapsam: `ITA812/T01`–`T08` (112 çoktan seçmeli) ve `8_ITA812_Yazili`, `_B`, `_C` (41 açık uçlu). Görsellere, PDF'lere, şıklara, cevaplara, `mantik`, `zorluk`, `beklenen` ve `puan` alanlarına dokunulmadı.

## Sayılar
- Değişen soru: **153 / 153** (`dil_surum: 2`).
- Yeniden yazılan açık uçlu alt madde kökü: 31.
- Kazanım içinde soru cümlesinin birebir tekrarı (`_gorsel_onarim/soru_dili_tekrar.py` yöntemi): **önce 23/112 (%21), sonra 0/112 (%0)**. En sık tekrar eden kalıp "Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?" idi ve 8 kez geçiyordu.
- "Yukarıdaki …" kalıbı içeren kök: önce 67, sonra 0.
- "… göre aşağıdaki soruları yanıtlayınız." kalıbıyla biten yazılı kökü: önce 38, sonra 0.
- Aynı cümleyle başlayan giriş: önce 12, sonra 0. İlk 45 karakter ölçüsüyle de kazanım içinde yinelenen giriş kalmadı.

## Yöntem
Her setin kökü `/tmp/dil_812_T0x.py` ve `/tmp/dil_812_Yaz*.py` betikleriyle soruya özgü olarak elle yazıldı. Girişler gerçek bir kaynak ya da durumla açılıyor: anı evi, askerî müze, biyografi kitabı, belgesel kurgu masası, çizgi roman taslağı, okul gezisi, sınıf anketi, tiyatro oyunu gibi. Soru cümlesi bu kişiyi ya da belgeyi anıyor. Kuru bilgi soran kökler mümkün olduğunda çıkarım, kanıt seçme ya da yorum isteyen köklere çevrildi. Örneğin "Selanik'te okuduğu okullardan biri değildir" sorusu bir belgeselin çekim listesine, "bugün hangi ülkede" sorusu bir gezi planına dönüştürüldü. Doğru şık değişmedi. Her soru yeni kökle kör çözüldü ve hepsi kayıtlı cevabı verdi.

## Önce → sonra örnekleri
1. **T03/10 (D/Y ağacı)**
   Önce: "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır. **Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?**"
   Sonra: "Mustafa Kemal'in ailesi ve gençlik yıllarını konu alan bir tarih atölyesinde öğrencilere üç yargılı bir doğru-yanlış ağacı verilmiştir. Atölyeye katılan Irmak, Y1'den başlayarak … **Irmak'ın bütün değerlendirmeleri doğruysa atölye etkinliğini hangi çıkışta tamamlar?**"
2. **T06/14 (olumsuz kök, bilgi → uygulama)**
   Önce: "… **Aşağıdakilerden hangisi Mustafa Kemal'in Selanik'te okuduğu okullardan biri <u>değildir</u>?**"
   Sonra: "… Bir belgesel ekibi, onun Selanik yıllarını anlatan bölüm için çekim yapılacak okulların listesini hazırlamaktadır. **Ekip, aşağıdaki okullardan hangisini Selanik bölümünün çekim listesine <u>almamalıdır</u>?**"
3. **T04/7 (grafik)**
   Önce: "Yukarıdaki grafikte Mustafa Kemal'in askerî öğrenim hayatında okuduğu okullar … **Grafiğe göre Mustafa Kemal'in askerî öğrenimi toplam kaç yıl sürmüştür?**"
   Sonra: "Mustafa Kemal'in askerî öğrenim hayatını görselleştiren Ozan, okuduğu dört okulu ve her okulda bulunduğu yılları yatay çubuklarla bir zaman grafiğine dönüştürmüştür. **Ozan'ın grafiğinde ilk çubuğun başından son çubuğun sonuna kadar geçen süre kaç yıldır?**"

## Kuşkulu ya da göz atılması gereken sorular
- **T02/14, T07/11 ve T08/10:** `veri` açıklama alanındaki şık harfleri gerçek cevapla uyuşmuyor. T02/14'te "A şehir" yazıyor, oysa şehir C şıkkında. T07/11'de "D'deki" yazıyor, doğrusu A. T08/10'da "D yaşanmamıştır" yazıyor, doğrusu C. `cevap` alanı doğru ve kök tek doğruya götürüyor, ama çözüm metinlerinde bu alan kullanılıyorsa düzeltilmeli. Kapsam dışı olduğu için bu alanlara dokunulmadı.
- **T01/5 (SVG sütun grafiği):** Grafikte okunabilir metin etiketi yok, yazılar yol (path) olarak çizilmiş. Görsel içeriği yalnız `cizim.tarif` alanından doğrulanabildi.
- **8_ITA812_Yazili/7a:** "İsteğinin kabul edilmeme nedeni" sorusunun cevabı (yaşının küçük olması) metinde verilmiyor, alan bilgisi gerektiriyor. Bu durum önceden de vardı.
- **PDF'ler:** Öğrenci ve çözümlü PDF'ler eski kökleri taşıyor. Yeniden basılmaları gerekir. Bu çalışmada PDF'e dokunulmadı.
