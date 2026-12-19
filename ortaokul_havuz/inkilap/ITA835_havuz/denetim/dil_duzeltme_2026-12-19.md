# İTA.8.3.5 (Sakarya Meydan Muharebesi ve Büyük Taarruz'da Mustafa Kemal) soru dili düzeltmesi (19.12.2026)

Kapsam: `setler/T01`–`T09` (135 çoktan seçmeli) ve `oyss/O01`–`O05` (41 açık uçlu). Toplam 176 soru. `ornek` klasörüne dokunulmadı.

## Sayılar
- Değişen soru: **176 / 176** (`dil_surum: 2`). Kökü yeniden yazılan: 175. Kökü değişmeyen tek soru (O05/8) açık uçludur. Girişi zaten özgün bir bağlamla açılıyordu, yalnız alt maddeleri yeniden yazıldı.
- Yeniden yazılan açık uçlu alt madde kökü: 121. `beklenen` ve `puan` aynen kaldı.
- Kazanım içinde soru cümlesinin birebir tekrarı (`_gorsel_onarim/soru_dili_tekrar.py` yöntemi): **önce 43/135 (%32), sonra 0/135 (%0)**. Set içinde tekrar: 0.
- Kazanım içinde aynı başlayan giriş (ilk 50 karakter): önce 43, sonra 0.
- "Yukarıdaki / Yukarıda …" kalıbı içeren kök: önce 104, sonra 0.

## Yöntem
Her set için `/tmp/ita83_dil/<kazanım>_<set>.py` betiği yazıldı. Her sorunun `kok` metni, açık uçlu sorularda da alt madde kökleri, içeriğe bakılarak elle yazıldı. Eşanlamlı değiştirme ya da şablon döndürme yapılmadı. Girişler bir kaynak ya da durumla açılıyor: ders kitabı, ansiklopedi maddesi, tarihçi yorumu, hatırat, Meclis tutanağı, müze panosu, gazete haberi, sınıf tartışması, öğrenci ödevi, bilgi yarışması gibi. Soru cümlesi o kişiyi, belgeyi ya da veriyi anıyor. D/Y ağacı, not kâğıdı, eşleştirme, boş dal ve kronoloji kartlarında yönerge her soruda farklı bir öğrenci ve bağlamla yazıldı. Görseldeki numara ve etiketler (I–IV, 1–3, a–d, X/Y/Z, K/L/M/N) aynen anıldı. Olumsuz köklerde `<u>` korundu.

Şıklar, şık sırası, `cevap`, `gorsel`, `cizim`, `mantik`, `zorluk`, `veri`, `beklenen` ve `puan` değişmedi. Bu yedekle alan alan karşılaştırılarak doğrulandı. Her değişen kök kör çözüldü ve kayıtlı cevapla karşılaştırıldı. Hepsi tuttu. Kökün cevabı ele vermesi de ayrıca denetlendi. Örneğin "ifadelerden ikisi yanlıştır" gibi sayı ipuçları ya da yanlış maddenin konusunu söyleyen cümleler bulundu ve kaldırıldı. Değişen her soruya `dil_surum: 2` yazıldı. JSON'lar `indent=1, ensure_ascii=False` biçiminde yeniden yazıldı ve geçerli. Üretim betikleri (`betikler/`) çalıştırılmadı. Görsellere, PDF'lere ve git'e dokunulmadı.

## Önce → sonra örnekleri
1. **T01/3 (görsel yorumlama)**
   Önce: "Yukarıdaki görselde 26 Ağustos 1922 sabahı, bir tepede topçu ateşiyle başlayan bir saldırının ilk anları temsilî olarak canlandırılmıştır. … **Görselde canlandırılan askerî harekât aşağıdakilerden hangisidir?**"
   Sonra: "Bir panorama müzesindeki tabloda, 26 Ağustos 1922 sabahı şafak vakti Afyon yakınlarındaki bir tepede topçu ateşiyle başlayan bir saldırının ilk anları canlandırılmıştır. Rehber, Mustafa Kemal'in saldırıyı bu tepeden yönettiğini anlatmaktadır. **Panoramada canlandırılan askerî harekâtın adı nedir?**"
2. **T05/11 (görüş değerlendirme, Meclis tartışması)**
   Önce: "Yukarıdaki görselde 1922 baharında TBMM'de yapılan bir tartışma temsilî olarak canlandırılmıştır. **İki milletvekilinin görüşlerinin ortak noktası aşağıdakilerden hangisidir?**"
   Sonra: "1922 baharında TBMM'de yapılan bir tartışma temsilî bir resimle canlandırılmıştır. Resimdeki balonlarda iki milletvekili taarruzun zamanlaması konusunda farklı görüşler dile getirmektedir. **Zamanlama konusunda ayrışan iki milletvekili hangi temel hedefte birleşmektedir?**"
3. **T08/5 (grafik yorumlama)**
   Önce: "Yukarıdaki grafikte Türk ordusunun iki büyük savaştan önceki yaklaşık hazırlık süreleri gösterilmiştir. **Hazırlık sürelerinin bu kadar farklı olmasının en önemli nedeni aşağıdakilerden hangisidir?**"
   Sonra: "Türk ordusunun Sakarya'dan ve Büyük Taarruz'dan önceki yaklaşık hazırlık süreleri bir sütun grafiğinde karşılaştırılmıştır. Sütunlardan biri yaklaşık bir ayı, diğeri yaklaşık on bir ayı göstermektedir. **İki savaş öncesindeki hazırlık süreleri arasındaki bu büyük fark en iyi nasıl açıklanır?**"

## Kuşkulu ya da göz atılması gereken sorular
- **T02/4, T03/4, T04/4, T06/4, T07/4, T08/4:** `veri` alanında "A, B, C … doğrudur" kalıbı kalmış, harf etiketleri şıklarla örtüşmüyor. Bütün bu sorularda `cevap` doğru, `veri` değiştirilmedi.
- **PDF'ler:** `Txx-ogrenci.pdf`, `Txx-cozumlu.pdf` ve OYSS PDF'leri eski kökleri taşıyor. Yeni metnin görünmesi için PDF'lerin yeniden basılması gerekir. Bu çalışmada PDF'lere dokunulmadı.
