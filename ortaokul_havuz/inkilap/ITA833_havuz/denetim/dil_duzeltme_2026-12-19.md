# İTA.8.3.3 (Maarif Kongresi ve Mustafa Kemal'in eğitim anlayışı) soru dili düzeltmesi (19.12.2026)

Kapsam: `setler/T01`–`T09` (135 çoktan seçmeli) ve `oyss/O01`–`O05` (41 açık uçlu). Toplam 176 soru. `ornek` klasörüne dokunulmadı.

## Sayılar
- Değişen soru: **176 / 176** (`dil_surum: 2`). Kökü yeniden yazılan: 176.
- Yeniden yazılan açık uçlu alt madde kökü: 103. `beklenen` ve `puan` aynen kaldı.
- Kazanım içinde soru cümlesinin birebir tekrarı (`_gorsel_onarim/soru_dili_tekrar.py` yöntemi): **önce 40/135 (%30), sonra 0/135 (%0)**. Set içinde tekrar: 0.
- Kazanım içinde aynı başlayan giriş (ilk 50 karakter): önce 68, sonra 0.
- "Yukarıdaki / Yukarıda …" kalıbı içeren kök: önce 101, sonra 0.

## Yöntem
Her set için `/tmp/ita83_dil/<kazanım>_<set>.py` betiği yazıldı. Her sorunun `kok` metni, açık uçlu sorularda da alt madde kökleri, içeriğe bakılarak elle yazıldı. Eşanlamlı değiştirme ya da şablon döndürme yapılmadı. Girişler bir kaynak ya da durumla açılıyor: ders kitabı, ansiklopedi maddesi, tarihçi yorumu, hatırat, Meclis tutanağı, müze panosu, gazete haberi, sınıf tartışması, öğrenci ödevi, bilgi yarışması gibi. Soru cümlesi o kişiyi, belgeyi ya da veriyi anıyor. D/Y ağacı, not kâğıdı, eşleştirme, boş dal ve kronoloji kartlarında yönerge her soruda farklı bir öğrenci ve bağlamla yazıldı. Görseldeki numara ve etiketler (I–IV, 1–3, a–d, X/Y/Z, K/L/M/N) aynen anıldı. Olumsuz köklerde `<u>` korundu.

Şıklar, şık sırası, `cevap`, `gorsel`, `cizim`, `mantik`, `zorluk`, `veri`, `beklenen` ve `puan` değişmedi. Bu yedekle alan alan karşılaştırılarak doğrulandı. Her değişen kök kör çözüldü ve kayıtlı cevapla karşılaştırıldı. Hepsi tuttu. Kökün cevabı ele vermesi de ayrıca denetlendi. Örneğin "ifadelerden ikisi yanlıştır" gibi sayı ipuçları ya da yanlış maddenin konusunu söyleyen cümleler bulundu ve kaldırıldı. Değişen her soruya `dil_surum: 2` yazıldı. JSON'lar `indent=1, ensure_ascii=False` biçiminde yeniden yazıldı ve geçerli. Üretim betikleri (`betikler/`) çalıştırılmadı. Görsellere, PDF'lere ve git'e dokunulmadı.

## Önce → sonra örnekleri
1. **T05/10 (tanılayıcı ağaç)**
   Önce: "Yukarıdaki tanılayıcı ağaçta öğrenci, en üstteki yargıdan başlayarak … **Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?**"
   Sonra: "Maarif Kongresi'ne katılanları ve kongrede savunulan görüşleri çalışan Kerem, tanılayıcı ağaçta en üstteki yargıdan yola çıkıyor. … **Kerem bütün yargıları doğru değerlendirirse hangi numaralı çıkışa ulaşır?**"
2. **T02/2 (öncüllü)**
   Önce: "Mustafa Kemal'in 1922 yılında yaptığı iki konuşmadan sadeleştirilmiş bölümler şunlardır: … **Bu sözlere göre** … **yargılarından hangilerine ulaşılabilir?**"
   Sonra: "… bölümler bir sınıf panosuna asılmıştır: … Panoyu inceleyen öğrenciler şu yorumları yapmıştır: … **Panodaki sözler öğrencilerin yorumlarından hangilerini doğrular?**"
3. **T09/8 (D/Y, kronolojik akıl yürütme)**
   Önce: "I. Maarif Kongresi, TBMM açıldıktan sonra toplanmıştır. … **Yukarıdaki ifadeler sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendirildiğinde hangi sıralama elde edilir?**"
   Sonra: "Maarif Kongresi'ni diğer önemli gelişmelerle karşılaştıran Yunus şu dört cümleyi yazmıştır: … **Yunus'un cümleleri tarihlerle karşılaştırılıp doğru (D) ya da yanlış (Y) diye işaretlenirse hangi sıra elde edilir?**"

## Kuşkulu ya da göz atılması gereken sorular
- **T02/4, T04/3, T08/3:** `veri` alanındaki harf etiketleri şıklarla örtüşmüyor. `cevap` doğru, `veri` değiştirilmedi.
- **T09/4:** `veri` açıklaması kayıtlı cevapla tutarsız. Kök "çelişir" diye soruyor, ancak orijinalinde olduğu gibi `<u>` yok. Kör çözümde cevap tuttu, yine de bir göz atılmalı.
- **PDF'ler:** `Txx-ogrenci.pdf`, `Txx-cozumlu.pdf` ve OYSS PDF'leri eski kökleri taşıyor. Yeni metnin görünmesi için PDF'lerin yeniden basılması gerekir. Bu çalışmada PDF'lere dokunulmadı.
