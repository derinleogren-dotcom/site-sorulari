# İTA.8.3.2 (Batı Cephesi, düzenli ordu, İnönüler, Kütahya-Eskişehir) soru dili düzeltmesi (19.12.2026)

Kapsam: `setler/T01`–`T09` (135 çoktan seçmeli) ve `oyss/O01`–`O05` (41 açık uçlu). Toplam 176 soru. `ornek` klasörüne dokunulmadı.

## Sayılar
- Değişen soru: **176 / 176** (`dil_surum: 2`). Kökü yeniden yazılan: 176.
- Yeniden yazılan açık uçlu alt madde kökü: 89. `beklenen` ve `puan` aynen kaldı.
- Kazanım içinde soru cümlesinin birebir tekrarı (`_gorsel_onarim/soru_dili_tekrar.py` yöntemi): **önce 45/135 (%33), sonra 0/135 (%0)**. Set içinde tekrar: 0.
- Kazanım içinde aynı başlayan giriş (ilk 50 karakter): önce 34, sonra 0.
- "Yukarıdaki / Yukarıda …" kalıbı içeren kök: önce 106, sonra 0.

## Yöntem
Her set için `/tmp/ita83_dil/<kazanım>_<set>.py` betiği yazıldı. Her sorunun `kok` metni, açık uçlu sorularda da alt madde kökleri, içeriğe bakılarak elle yazıldı. Eşanlamlı değiştirme ya da şablon döndürme yapılmadı. Girişler bir kaynak ya da durumla açılıyor: ders kitabı, ansiklopedi maddesi, tarihçi yorumu, hatırat, Meclis tutanağı, müze panosu, gazete haberi, sınıf tartışması, öğrenci ödevi, bilgi yarışması gibi. Soru cümlesi o kişiyi, belgeyi ya da veriyi anıyor. D/Y ağacı, not kâğıdı, eşleştirme, boş dal ve kronoloji kartlarında yönerge her soruda farklı bir öğrenci ve bağlamla yazıldı. Görseldeki numara ve etiketler (I–IV, 1–3, a–d, X/Y/Z, K/L/M/N) aynen anıldı. Olumsuz köklerde `<u>` korundu.

Şıklar, şık sırası, `cevap`, `gorsel`, `cizim`, `mantik`, `zorluk`, `veri`, `beklenen` ve `puan` değişmedi. Bu yedekle alan alan karşılaştırılarak doğrulandı. Her değişen kök kör çözüldü ve kayıtlı cevapla karşılaştırıldı. Hepsi tuttu. Kökün cevabı ele vermesi de ayrıca denetlendi. Örneğin "ifadelerden ikisi yanlıştır" gibi sayı ipuçları ya da yanlış maddenin konusunu söyleyen cümleler bulundu ve kaldırıldı. Değişen her soruya `dil_surum: 2` yazıldı. JSON'lar `indent=1, ensure_ascii=False` biçiminde yeniden yazıldı ve geçerli. Üretim betikleri (`betikler/`) çalıştırılmadı. Görsellere, PDF'lere ve git'e dokunulmadı.

## Önce → sonra örnekleri
1. **T04/10 (D/Y)**
   Önce: "I. Afganistan, TBMM Hükûmeti'ni tanıyan ilk Müslüman devlettir. … **Yukarıdaki ifadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?**"
   Sonra: "Tarih kulübündeki Doğa, 1921 yılının ilk aylarına ait şu bilgilerin doğruluğunu tarihlere bakarak kontrol etmek istemektedir: … **Doğa bilgileri doğru (D) ya da yanlış (Y) olarak hatasız değerlendirirse hangi sıralamaya ulaşır?**"
2. **T06/2 (öncüllü)**
   Önce: "I. İnönü zaferinden sonraki birkaç ay içinde TBMM … **Bu bilgilere göre** I. … II. … III. … **yargılarından hangilerine ulaşılabilir?**"
   Sonra: "Bir tarih ansiklopedisinde şu özet yer almaktadır: "…" Bu özetten şu yargılar çıkarılmıştır: I. … **Ansiklopedideki özet, yargılardan hangileri için yeterli dayanak sunar?**"
3. **T03/12 (ek bilgi belirleme)**
   Önce: "… Bir öğrenci şu yorumu yaptı: “…” **Öğrencinin bu yoruma ulaşabilmesi için aşağıdakilerden hangisini bilmesi gerekir?**"
   Sonra: "… Tarih kulübünde Mira şu yorumu yaptı: “…” **Mira'nın yorumunun dayandığı ve bilinmeden bu yoruma ulaşılamayacak bilgi hangisidir?**"

## Kuşkulu ya da göz atılması gereken sorular
- **T02/4, T04/4, T06/4, T07/4, T08/4:** `veri` alanındaki harf etiketleri şıklarla örtüşmüyor (örneğin "A, B, C … D yanlıştır" yazıyor, oysa doğru şık başka). `cevap` alanları doğru, `veri` değiştirilmedi.
- **PDF'ler:** `Txx-ogrenci.pdf`, `Txx-cozumlu.pdf` ve OYSS PDF'leri eski kökleri taşıyor. Yeni metnin görünmesi için PDF'lerin yeniden basılması gerekir. Bu çalışmada PDF'lere dokunulmadı.
