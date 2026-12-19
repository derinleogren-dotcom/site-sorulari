# Türkçe · Adım B: her soruya kendi görseli, bilgi taşıyan görsel (işçi talimatı)

Repo: /home/user/site-sorulari/ortaokul_turkce. Adım A bitti: kökler temiz, "inceleyiniz" yok. Şimdi görselleri düzeltiyoruz. Sana verilen kazanım klasörlerindeki setler (test01, OYSS/oyss01, varsa test02/03) senin işin. Başka klasöre dokunma, git commit atma, alt ajan açma.

## Önce oku
- Mert'in onayladığı örnek ve kurallar: /mnt/project-files/matematik_dil_ornegi/MAT.7.1.1_ornek_12_soru.md ve YENIDEN_YAZIM_KURALLARI.md. Türkçeye uyarla: her soru kendi görselini alır, görsel süs değildir, soru cümlesi görselin türünü adlandırır ("Afişteki bilgilere göre…", "Mesajlaşmaya göre…", "Kavram haritasına göre…").
- Mevcut istem biçimi örneği: /mnt/project-files/gemini_kuyruk/turkce/T5_T1_OT_01.txt

## Hangi sorular yeni görsel alır
1. **Tekrar:** Aynı kazanımda (test + OYSS birlikte) bir görsel (md5 aynı) birden çok soruda kullanılıyorsa ilk soru görselini korur; sonrakilerin hepsi yeni görsel alır.
2. **Bilgi taşımayan:** Görseli aç (Read). Gri çizgili sahte metin kartı/sayfa/balon, boş bant/boş etiketli şema, yalnız süs sahnesi (cevap tümüyle metinde ya da alıntıda), tek nesneli çok basit görsel, tarifle çelişen görsel (ör. metin "karlı dağ" diyor, görselde yok), etiketsiz pasta/sütun grafiği (değerler metinde). Bunlar da yeni görsel alır.
Görselsiz sorulara dokunma; görselli soru oranı düşmesin.

## Her yeni görsel için
- Önce soruyu yeni görsele göre yeniden tasarla: farklı bağlam/sahne/veri; soru tekrarı yok; cevap tek ve kesin; çeldiriciler gerçek öğrenci hatası. Gerekirse `secenekler`, `cevap`, `veri`, `sonuc`, `ilke`, `celdiriciler` (OYSS'de `parts[].kok`, `beklenen`, `puanlama_anahtari`) yeni soruya göre güncellenir. `ogrenme_ciktisi`, `kod`, `no`, `mantik` türü, zorluk, kalıplar korunur. Set içinde aynı açılış ve aynı kalın kök yine olmasın (Adım A kuralları geçerli).
- Görselin türünü seç:
  a) **Sahne/nesne (Gemini):** `/mnt/project-files/gemini_kuyruk/turkce/<soru_kodu>.txt` yaz. Biçim: ilk satır "Question code: <kod> (<sınıf>th grade Turkish, <konu>) — output file: <kod>.png", sonra İngilizce tek görsel tarifi: yatay 16:9, sahnede çözüm için gereken her şey açıkça görünür (kişiler, eylem, duygu, nesneler, konumlar), numaralanacak bölümler için boş beyaz yuvarlak rozetler ("small empty white circle badge in the top-left corner of each panel"), son satır "TEXT RULES: No text at all anywhere in the image." Stil eki relay işi tarafından eklenir (animasyon stili); sen ekleme. Görselde okunması gereken Türkçe yazı varsa onu Gemini'ye yazdırma: (b)'deki kartla birleştirilecek.
  b) **Okunaklı Türkçe metin gereken öğe** (afiş, ilan, mesaj, gazete başlığı, not, sözlük maddesi, konuşma balonu metni): kodla çizilen kart. `python3 /home/user/arac/kompoze.py <sahne.png|-> <kart.json> <cikti.png>` (kart.json biçimi dosyanın başında). Sahne gerekiyorsa sahne Gemini'den gelir; o durumda kart.json'u `<set>/revizyon_B/<kod>.kart.json` olarak kaydet, birleştirme PNG gelince yapılır. Sahne gerekmiyorsa (yalnız kartlar) PNG'yi şimdi üret.
  c) **Veri grafiği/tablo/şema:** matplotlib/PIL ile şimdi çiz; değer etiketleri, eksen adları, lejant ve Türkçe başlık okunaklı olsun (DejaVuSans). Grafikte cevabı ele veren işaret olmasın.
- Şimdi üretilen PNG'leri (b-yalnız kart, c) `<set>/gorseller/<soru_kodu>.png` olarak kaydet ve Read ile bak.

## Kaydetme (sorular.json'u ŞİMDİ DEĞİŞTİRME, PDF kırılmasın)
Her set için `<set>/revizyon_B.json` yaz: `{"sorular": [ {"no": <no>, "kaynak": "gemini"|"kart"|"gemini+kart"|"kod", "gorsel": "gorseller/<soru_kodu>.png", "neden": "tekrar"|"bilgisiz: <kısa>", "soru": { ...sorunun TAM yeni JSON nesnesi, tüm alanlarıyla, "gorsel" alanı yeni yolu gösterir... } } ]}`.
- kaynak "kod" ya da "kart" olanlar hemen uygulanabilir; gemini olanlar PNG gelince uygulanır.
- `json.dump(..., ensure_ascii=False, indent=1)`.

## Kalite
- Her yeni soruyu, cevabı görmeyen biri gibi bir kez çöz: görsel tarifi + kök + şıklarla tek cevap çıkıyor mu?
- Kişi adları çeşitli, aynı ad sette en çok 3 kez. 7. ve 8. sınıfta soru kalitesi özellikle artmalı: çıkarım, karşılaştırma, gerekçelendirme; 8. sınıf LGS düzeyi.

## Rapor (kısa)
Set sayısı; yeni görsel sayısı türlerine göre (gemini / kart / kod / gemini+kart); yazılan istem dosyası sayısı; emin olmadığın sorular.
