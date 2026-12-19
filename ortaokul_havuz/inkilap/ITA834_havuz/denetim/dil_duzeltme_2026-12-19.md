# İTA.8.3.4 (Başkomutanlık Kanunu ve Tekâlif-i Millîye Emirleri) soru dili düzeltmesi (19.12.2026)

Kapsam: `setler/T01`–`T09` (135 çoktan seçmeli) ve `oyss/O01`–`O05` (41 açık uçlu). Toplam 176 soru. `ornek` klasörüne dokunulmadı.

## Sayılar
- Değişen soru: **176 / 176** (`dil_surum: 2`). Kökü yeniden yazılan: 175. Kökü değişmeyen tek soru (O05/4) açık uçludur. Girişi zaten özgün bir bağlamla açılıyordu, yalnız alt maddeleri yeniden yazıldı.
- Yeniden yazılan açık uçlu alt madde kökü: 123. `beklenen` ve `puan` aynen kaldı.
- Kazanım içinde soru cümlesinin birebir tekrarı (`_gorsel_onarim/soru_dili_tekrar.py` yöntemi): **önce 45/135 (%33), sonra 0/135 (%0)**. Set içinde tekrar: 0.
- Kazanım içinde aynı başlayan giriş (ilk 50 karakter): önce 56, sonra 0.
- "Yukarıdaki / Yukarıda …" kalıbı içeren kök: önce 114, sonra 0.

## Yöntem
Her set için `/tmp/ita83_dil/<kazanım>_<set>.py` betiği yazıldı. Her sorunun `kok` metni, açık uçlu sorularda da alt madde kökleri, içeriğe bakılarak elle yazıldı. Eşanlamlı değiştirme ya da şablon döndürme yapılmadı. Girişler bir kaynak ya da durumla açılıyor: ders kitabı, ansiklopedi maddesi, tarihçi yorumu, hatırat, Meclis tutanağı, müze panosu, gazete haberi, sınıf tartışması, öğrenci ödevi, bilgi yarışması gibi. Soru cümlesi o kişiyi, belgeyi ya da veriyi anıyor. D/Y ağacı, not kâğıdı, eşleştirme, boş dal ve kronoloji kartlarında yönerge her soruda farklı bir öğrenci ve bağlamla yazıldı. Görseldeki numara ve etiketler (I–IV, 1–3, a–d, X/Y/Z, K/L/M/N) aynen anıldı. Olumsuz köklerde `<u>` korundu.

Şıklar, şık sırası, `cevap`, `gorsel`, `cizim`, `mantik`, `zorluk`, `veri`, `beklenen` ve `puan` değişmedi. Bu yedekle alan alan karşılaştırılarak doğrulandı. Her değişen kök kör çözüldü ve kayıtlı cevapla karşılaştırıldı. Hepsi tuttu. Kökün cevabı ele vermesi de ayrıca denetlendi. Örneğin "ifadelerden ikisi yanlıştır" gibi sayı ipuçları ya da yanlış maddenin konusunu söyleyen cümleler bulundu ve kaldırıldı. Değişen her soruya `dil_surum: 2` yazıldı. JSON'lar `indent=1, ensure_ascii=False` biçiminde yeniden yazıldı ve geçerli. Üretim betikleri (`betikler/`) çalıştırılmadı. Görsellere, PDF'lere ve git'e dokunulmadı.

## Önce → sonra örnekleri
1. **T01/11 (tanılayıcı ağaç)**
   Önce: "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak her yargıyı doğru (D) ya da yanlış (Y) olarak değerlendirmekte … **Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?**"
   Sonra: "Tanılayıcı ağaç etkinliğinde öğrenci en üstteki yargıdan başlar … Ağaçtaki yargılardan biri emirleri kimin yayımladığıyla ilgilidir. **Tekâlif-i Millîye Emirleri'ni iyi bilen ve hiç hata yapmayan bir öğrencinin yolu hangi çıkışta sona erer?**"
2. **T06/1 (öncüllü)**
   Önce: "Tekâlif-i Millîye Emirleri'nden birine göre halkın elindeki silah ve cephane üç gün içinde orduya teslim edilecekti. Bu hükme bakılarak, I. … **yargılarından hangilerine ulaşılabilir?**"
   Sonra: "Bir ilçe komisyonunun kapısına asılan temsilî bir duyuruda şöyle yazmaktadır: “Halkın elindeki silah ve cephane, üç gün içinde komisyona teslim edilecektir.” Duyuruyu okuyan öğrenciler şu çıkarımlarda bulunmuştur: … **Duyurudaki hüküm, öğrencilerin çıkarımlarından hangilerini mantıklı kılar?**"
3. **T07/13 (kanıt değerlendirme)**
   Önce: "Bir öğrenci şu sonuca ulaşmıştır: “Tekâlif-i Millîye Emirleri planlı ve düzenli bir uygulamadır.” **Aşağıdakilerden hangisi öğrencinin bu sonucunu destekleyen bir kanıttır?**"
   Sonra: "Bir münazarada “Tekâlif-i Millîye Emirleri planlı ve düzenli bir uygulamadır.” görüşünü savunan grup, jüriden bu görüşü kanıtlamasını isteyen bir soru almıştır. **Grubun görüşünü kanıtlamak için sunabileceği en uygun örnek hangisidir?**"

## Kuşkulu ya da göz atılması gereken sorular
- **T01/4, T03/4, T07/4, T08/4:** `veri` alanındaki harf etiketleri şıklarla örtüşmüyor (doğru şıkkı başka harfle anıyor). `cevap` doğru, `veri` değiştirilmedi.
- **T06/5:** `veri` "B, C, D'de ters değerler" diyor, oysa ters değerler A, C ve D'de. `cevap` (B) doğru.
- **T07/6 ve T07/9:** `veri` açıklamaları şıklarla tam örtüşmüyor. T07/9'da doğru şık B ("Sakarya'dan önce gerçekleşti"), ama `veri` B'yi tek tarafa ait gösteriyor. `cevap` doğru.
- **T04/4 ve T07/4:** Olumsuz köklerde orijinalde `<u>` yoktu. Diğer olumsuz köklerle tutarlı olsun diye `<u>yer almaz</u>` eklendi.
- **PDF'ler:** `Txx-ogrenci.pdf`, `Txx-cozumlu.pdf` ve OYSS PDF'leri eski kökleri taşıyor. Yeni metnin görünmesi için PDF'lerin yeniden basılması gerekir. Bu çalışmada PDF'lere dokunulmadı.
