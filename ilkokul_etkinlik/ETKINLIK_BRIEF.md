# İlkokul Maarif etkinliklerini yeni kurallara göre düzeltme

Kapsamındaki her `ilkokul_etkinlik/<ders>/<sınıf>/<KOD>_E1.json` dosyasını oku, basılı öğrenci PDF'sine bak, kurallara göre düzelt ve yeniden bas. Kural kaynağı: `/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` §9. Çalışma klasörün `/home/user/site-sorulari`.

## Neye bakacaksın?
1. **Etkinlik test değildir.** Öğrenci yapar, keşfeder, üretir, gerekçelendirir. `isaretle` ile yazılmış çoktan seçmeli görevi değiştir: çizdir, yazdır, kestirip sıralat, canlandırt, gruplat, yanlışı düzelttir ya da seçimin nedenini söylet. Birden çok öğeyi bir ölçüte göre işaretletmek (kontrol listesi, "topladığın yaprakları işaretle") kalabilir. Salt doğru/yanlış listesi yerine "yanlış olanı düzelt" yazılır.
2. **Tek ana iş, büyük görsel.** Sayfada birbirinden kopuk 5-7 küçük alıştırma yerine birbirine bağlanan 2-4 görev olsun: gözle → yap → kural çıkar ya da ürün yap → gerekçelendir. En çok 2 sayfa. Görev başına en çok 2 emir.
3. **En az bir görev** gerçek nesneyle yapma, kesme-yapıştırma, ölçme, oyun ya da canlandırma olsun; **en az bir görev** gerekçe ya da hata düzeltme istesin. 1. sınıfta gerekçe sözlü ya da çizimle verilir, yazdırılmaz; yönergeler kısa olur.
4. **`etk_sinifi`** alanını ekle: `E1` Keşif, `E2` Yapılandırma, `E3` Pekiştirme, `E4` Deney-gözlem, `E5` Karar-proje, `E6` Bütünleştirme. Etkinliği gerçekten o sınıfın kuralına uydur (E2'de kural verilmez, en az 4 örnekten çıkarılır, 2 yeni örnekte sınanır; E4'te tahmin, ölçüm, kayıt, sonuç ve güvenlik uyarısı bulunur; E5'te kanıtla karar ya da ürün ve ölçütler bulunur). Kapsamında hepsi aynı sınıf olmasın.
5. **Tekrar yok.** Aynı iskelet art arda iki kazanımda kullanılmaz (aynı görev dizisi, aynı bitiş görevi, aynı bağlam). Bağlam okul dışına da çıksın: ev, pazar, bahçe, tamirhane, yolculuk, müze, oyun alanı.
6. **Cevap ele verilmez**: yönerge ya da örnek, öğrenciden beklenen kuralı söylemez. Görselle yazı birbirini tutar; sayılar görselde sayılarak doğrulanır.
7. **Öğretmen sayfası**: `ogretmen` içine `yanilgilar: [{"yanilgi": "…", "soru": "yanılgıyı düzeltecek soru?"}]` (2-3 tane) ve gerekiyorsa `kabul: ["kabul edilen başka yanıt", …]` ekle. `uygulama`, `cevap` alanları değişen görevlerle uyumlu olsun; uygulama adımlarındaki görev numaraları doğru olsun. `farklilastirma` destek ve zengin dolu kalsın. E4-E6'da `olcme` içine 3 düzeyli kısa ölçüt yaz.
8. Dil: öğrenciye 1-3. sınıfta "sen", 4. sınıfta da "sen" dili kullanılabilir ama sayfa içinde karıştırılmaz. Kısa, doğal Türkçe; yazım hatası düzeltilir (ör. "beklettı"). İngilizce derste görev dili programdaki gibi kalır.

İyi olan görevi koru; yalnız değiştirmek için değiştirme. Kurallara zaten uyan etkinlikte yalnız eksikleri (etk_sinifi, yanılgılar…) ekle.

## Dokunma
`kod`, `kazanim`, `no`, `ders_kod`, `sinif` alanları değişmez. Ses temelli sayfalarda (SES_*) MEB harf grubu ve sırası değişmez. Üçüncü taraf (telifli) kaynaktan metin alma.

## Görsel
Yeni Gemini istemi yazma. Eldeki görselleri kullan: `gorseller/<ders>/<sınıf>/<KOD>/*.png` (depo köküne göre yol yaz ya da var olan `/mnt/project-files/gorseller/…` yolunu bırak; motor depodaki güncel kopyayı alır). `_y` ile biten yeni çizimler havuz sorularınındır; etkinlikte kullanacaksan cevabı aynı biçimde sorma. Kullandığın her görsele Read ile bak. Ders klasör adları `ls gorseller` ile görülür. Kesip kullanmak için `kirp: [x0,y0,x1,y1]` (0-1 oran).

## Biçim ve baskı
Görev tipleri ve alanları: `ilkokul_etkinlik/_kod/etkinlik.py` içindeki `govde` işlevi. Yeni tip ekleme, motoru değiştirme. Yanıt alanı yeterli olsun (`satir`, `yuk`).
Bas: `python3 ilkokul_etkinlik/_kod/etkinlik.py <json>` → aynı klasöre `_ogrenci.pdf` ve `_ogretmen.pdf`. Yaklaşık 10 sn sürer; "UYARI taşma" çıkarsa içeriği azalt. Sonra `pdftoppm -r 50 -png` ile kendi `/tmp/w/etk/<iş adın>/` klasörüne çevirip birkaç etkinliği tek resimde birleştirerek **bütün öğrenci sayfalarına** ve en az üç öğretmen sayfasına bak: taşma, boş kalan yarım sayfa, okunmayan yazı, yanlış görsel. Bulduğunu düzelt.
`_kaynak*` klasörlerindeki eski Python betiklerini çalıştırma, JSON'ları ez. Başka ajanlar başka kazanımlarda çalışıyor: yalnız kendi kapsamına yaz, git kullanma, dosya silme.

## Rapor (en çok 15 satır)
Bakılan etkinlik sayısı; baştan kurulan / düzeltilen / yalnız eksiği eklenen; kaldırılan çoktan seçmeli görev sayısı; etk_sinifi dağılımı; bulduğun yanlış cevap ya da yanlış görsel (kodlarıyla); çözemediğin maddeler.
