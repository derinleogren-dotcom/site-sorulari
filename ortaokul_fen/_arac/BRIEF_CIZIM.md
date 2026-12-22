# Görselleri kodla (SVG) çizme briefi

Çalışma dizini: /home/user/site-sorulari/ortaokul_fen. Araç: `_arac/svciz.py` (baştan sona OKU: nesne kitaplığı ve `bas`, `paneller`). Örnek nesne sayfası: `/tmp/w/dene/ham/Pt.png` (bir kez bak; kalite ve tarz ölçüsü budur).

## Akış (her kazanım için)
1. `python3 _arac/gorsel_gorev.py <KOD> P04 P12 ...` istemi, etiketleri ve görseli kullanan soruları basar. İstem ne isteniyorsa ONU anlatır; ama asıl ölçü SORUDUR: öğrenci cevabı çizimden doğru okuyabilmeli, çizim cevabı bedavaya vermemeli, soru metniyle ve sayılarla çelişmemeli.
2. Kaynağı `<KLASÖR>/svg/ciz.py` dosyasına yaz (R["Pxx"] = (W, H, svg)); çalıştırınca `<KLASÖR>/ham/Pxx.png` oluşur. Tek görseli yenilemek: `python3 .../svg/ciz.py P12`.
3. `python3 _arac/gorsel_kolaj.py /tmp/w/kol_<KOD>_1.jpg <ham png'ler>` (en çok 6) ile kolaj yap, Read ile BAK. Her birini soruyla karşılaştır: nesne sayısı, sıra, seviye, yön, renk, büyüklük oranı, gölge/ışık yönü, işaretin gösterdiği yer. Kusurluyu düzelt, yeniden bak. Bakmadan bitmiş sayma.

## Kurallar
- Tarz: düz vektör ders kitabı çizimi, ince koyu dış çizgi (K), yumuşak renkler, temiz arka plan. Nesneler tanınır, orantılı, büyük olsun; tuvali doldur (boş alan bırakma), hiçbir şey kenardan taşmasın, üst üste binip okunmaz olmasın. Tuval genişliği 1500-1900 px; yatay oran 16:9 ile 3:1 arası. Panel sayısı çoksa panelleri dar uzun yap (ör. 4 panel: 420×520).
- Kitaplıktaki nesne yoksa ya da basit kalıyorsa kendin çiz: yeterli ayrıntı ver (birkaç eğri, iç çizgi, parlama, gölge). Çocuk çizimi gibi kaba şekil bırakma. Doku ve organlarda yumuşak eğriler (C/S/Q) kullan; dikdörtgenden organ yapma.
- ÇEŞİTLİLİK: Aynı kazanımdaki çizimler birbirinin şablonu gibi durmasın. Zemin (ahşap masa, beyaz tezgâh, koyu lab masası, mutfak tezgâhı, düz açık fon, dış mekân), renk düzeni, kap türü, boyut, yerleşim ve bakış (yandan, üstten, kesit) değişsin. "Malzemeler masada" görsellerinin hepsini aynı sırayla dizme.
- Yazı YOK. Etiketleri (K, L, 1, 2 ...) kurucu alta kendisi ekler: çizime KOYMA; ama panel sayısı ve sırası etiketlerle bire bir uysun ve paneller eşit genişlikte olsun. Etiket listesi boşsa ve soru sembolle (yıldız, üçgen, daire, kare) gösteriyorsa `isaret()` kullan. Termometre/terazide sayı ancak istem ya da soru istiyorsa.
- Gizli ipucu verme: istem "ok çizme, yazma" diyorsa uy. Doğru seçeneği ötekilerden farklı renkte/büyüklükte çizme.
- Bilimsel doğruluk istemden önce gelir: ör. alev altta, hazne sıvının içinde, sıvı yüzeyi yatay, yoğunluk sırası, ışın yönleri, devrenin kapalı olması, kan damarı renkleri, kök/gövde. İstem fiziksel olarak yanlışsa ya da soruyla çelişiyorsa çizimi SORUYA göre yap ve raporla.
- İnsan çizme. İstemde el varsa eli atla ya da kıskaç/destekle değiştir (soru eli gerektirmiyorsa). El, insan, hayvan şart ise ve düzgün çıkmıyorsa o görseli BIRAK, raporda "Gemini'ye geri" diye yaz. Kalitesi içine sinmeyen her çizimi de böyle bildir (ham/ içine dosya bırakma).
- YALNIZ sana verilen kazanımların `svg/` ve `ham/Pxx.png` dosyalarına yaz. sorular.py, _arac, PDF, öteki klasörler ve git'e DOKUNMA; kur2.py çalıştırma. Kitaplığa ortak nesne eklemek istersen kendi ciz.py dosyana yaz. /mnt/project-files altına yazma. Geçici dosyalar /tmp/w altında.
- Alt ajan açma.

- Etiketler tek satırda, alta, eşit sütunlarla basılır: etiketli ögeleri yan yana eşit sütunlara diz (alt alta ya da 2×2 istenmiş olsa bile). Tek sahnede hangi ögenin hangisi olduğu alttaki yazıdan anlaşılmıyorsa yanına küçük rakam koy.
- Eşit miktar, oran, sayı ve konumları sayısal hesapla yerleştir (uzama, yansıma açısı, gölge, gezegen boyu). Cevap sayıya bağlıysa çizimden sayarak doğrula.

## Rapor (kısa)
Çizilenler; "Gemini'ye geri" adları ve nedeni; istemden saptığın yerler; soruda gördüğün hata (varsa satır alıntısı ve öneri).
