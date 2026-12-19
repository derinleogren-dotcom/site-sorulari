# İTA.8.3.1 (Doğu ve Güney cepheleri) soru dili düzeltmesi (19.12.2026)

Kapsam: `setler/T01`–`T09` (135 çoktan seçmeli) ve `oyss/O01`–`O05` (41 açık uçlu). Toplam 176 soru. `ornek` klasörüne dokunulmadı.

## Sayılar
- Değişen soru: **176 / 176** (`dil_surum: 2`). Kökü yeniden yazılan: 175. Kökü değişmeyen tek soru (O02/6) açık uçludur. Girişi zaten özgün bir bağlamla açılıyordu, yalnız alt maddeleri yeniden yazıldı.
- Yeniden yazılan açık uçlu alt madde kökü: 98. `beklenen` ve `puan` aynen kaldı.
- Kazanım içinde soru cümlesinin birebir tekrarı (`_gorsel_onarim/soru_dili_tekrar.py` yöntemi): **önce 25/135 (%19), sonra 0/135 (%0)**. Set içinde tekrar: 0.
- Kazanım içinde aynı başlayan giriş (ilk 50 karakter): önce 16, sonra 0.
- "Yukarıdaki / Yukarıda …" kalıbı içeren kök: önce 103, sonra 0.

## Yöntem
Her set için `/tmp/ita83_dil/<kazanım>_<set>.py` betiği yazıldı. Her sorunun `kok` metni, açık uçlu sorularda da alt madde kökleri, içeriğe bakılarak elle yazıldı. Eşanlamlı değiştirme ya da şablon döndürme yapılmadı. Girişler bir kaynak ya da durumla açılıyor: ders kitabı, ansiklopedi maddesi, tarihçi yorumu, hatırat, Meclis tutanağı, müze panosu, gazete haberi, sınıf tartışması, öğrenci ödevi, bilgi yarışması gibi. Soru cümlesi o kişiyi, belgeyi ya da veriyi anıyor. D/Y ağacı, not kâğıdı, eşleştirme, boş dal ve kronoloji kartlarında yönerge her soruda farklı bir öğrenci ve bağlamla yazıldı. Görseldeki numara ve etiketler (I–IV, 1–3, a–d, X/Y/Z, K/L/M/N) aynen anıldı. Olumsuz köklerde `<u>` korundu.

Şıklar, şık sırası, `cevap`, `gorsel`, `cizim`, `mantik`, `zorluk`, `veri`, `beklenen` ve `puan` değişmedi. Bu yedekle alan alan karşılaştırılarak doğrulandı. Her değişen kök kör çözüldü ve kayıtlı cevapla karşılaştırıldı. Hepsi tuttu. Kökün cevabı ele vermesi de ayrıca denetlendi. Örneğin "ifadelerden ikisi yanlıştır" gibi sayı ipuçları ya da yanlış maddenin konusunu söyleyen cümleler bulundu ve kaldırıldı. Değişen her soruya `dil_surum: 2` yazıldı. JSON'lar `indent=1, ensure_ascii=False` biçiminde yeniden yazıldı ve geçerli. Üretim betikleri (`betikler/`) çalıştırılmadı. Görsellere, PDF'lere ve git'e dokunulmadı.

## Önce → sonra örnekleri
1. **T05/2 (öncül bilgiden çıkarım)**
   Önce: "Türk ordusu Kars'ı 30 Ekim 1920'de aldı … **Buna göre doğu sınırını kesinleştiren antlaşma ve imzalandığı yıl aşağıdakilerin hangisinde doğru verilmiştir?**"
   Sonra: "Bir tarih ansiklopedisinde şu bilgiler yer almaktadır: "Türk ordusu Kars'ı 30 Ekim 1920'de aldı …" **Ansiklopedideki tarih ipuçları kullanıldığında, doğu sınırını kesinleştiren antlaşmanın adı ve yılı hangi seçenekte doğru verilmiştir?**"
2. **T07/9 (D/Y)**
   Önce: "• Doğu Cephesi, Batı Cephesi'nden önce kapanmıştır. … **Yukarıdaki yargılar sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde aşağıdakilerden hangisi elde edilir?**"
   Sonra: "Kardeşine ders çalıştıran Ozan şu üç soruyu sormuş, kardeşinden her birinin doğru mu yanlış mı olduğunu söylemesini istemiştir: … **Kardeşinin hiç hata yapmadan verdiği doğru (D) ve yanlış (Y) cevapları hangi sırayla dizilir?**"
3. **T03/10 (görüş değerlendirme)**
   Önce: "… Elif, Emre ve Defne'nin verdiği cevaplar yukarıdaki balonlarda yer almaktadır. **Buna göre hangi öğrencilerin cevabı Doğu Cephesi'nin sonuçlarıyla uyumludur?**"
   Sonra: "… Öğretmen, cevaplarda başka cephelere ait sonuçların Doğu'ya mal edilip edilmediğine dikkat edilmesini istemiştir. **Hangi öğrencilerin cevabı gerçekten Doğu Cephesi'nin sonuçlarını yansıtmaktadır?**"

## Kuşkulu ya da göz atılması gereken sorular
- **T08/3:** `veri` alanındaki harf etiketleri şıklarla örtüşmüyor. `cevap` doğru, `veri` değiştirilmedi.
- **T04/10:** D şıkkı "Hiçbiri". Doğru cevap (C) tek, ama bu şık Maarif/LGS üslubuna pek uymuyor. Şık metnine dokunulmadı.
- **PDF'ler:** `Txx-ogrenci.pdf`, `Txx-cozumlu.pdf` ve OYSS PDF'leri eski kökleri taşıyor. Yeni metnin görünmesi için PDF'lerin yeniden basılması gerekir. Bu çalışmada PDF'lere dokunulmadı.
