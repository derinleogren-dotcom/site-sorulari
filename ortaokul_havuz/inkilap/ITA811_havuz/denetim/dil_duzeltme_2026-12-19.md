# İTA.8.1.1 soru dili düzeltmesi (19.12.2026)

Kapsam: `setler/T02`–`T10` (123 çoktan seçmeli) ve `8_ITA811_Yazili`, `_B`, `_C` (41 açık uçlu, 102 alt madde). Görsellere, PDF'lere, şıklara, cevaplara, `mantik`, `zorluk`, `beklenen` ve `puan` alanlarına dokunulmadı.

## Sayılar
- Değişen soru: **160 / 164** (`dil_surum: 2`). Değişmeyen 4 soru (T02/2, T02/4, T02/7, T03/5) zaten gerçek bir bağlamla açılıyordu ve kendine özgü bir soru cümlesi vardı.
- Yeniden yazılan açık uçlu alt madde kökü: 33.
- Kazanım içinde soru cümlesinin birebir tekrarı (`_gorsel_onarim/soru_dili_tekrar.py` yöntemi): **önce 48/123 (%39), sonra 0/123 (%0)**.
- "Yukarıdaki …" kalıbı içeren kök: önce 67, sonra 0.
- "… göre aşağıdaki soruları yanıtlayınız." kalıbıyla biten yazılı kökü: önce 37, sonra 0.
- Kazanım içinde aynı cümleyle başlayan giriş kalmadı (ilk 45 karakterle denetlendi). Betiğin "giriş" sayımı "19." ve "20." satırlarını tekrar sayıyor. Bunun nedeni, "19. yüzyıl" ifadesindeki noktadan cümleyi bölmesidir. Gerçek bir tekrar yok.

## Yöntem
Her setin kökü `/tmp/dil_811_T0x.py` betikleriyle soruya özgü olarak elle yazıldı. Girişler bir kaynak ya da durumla açılıyor: atlas, müze panosu, ansiklopedi maddesi, tarihçinin şeması, öğrenci ödevi, sınıf yarışması gibi. Soru cümlesi bu kişiyi ya da belgeyi anıyor. D/Y ağaçları, eşleştirme, boş kutu ve kronoloji kartlarında yönerge her soruda farklı bir öğrenci ve bağlamla yazıldı. Olumsuz köklerde `<u>` korundu. Görseldeki numaralar ve etiketler (I–IV, 1–4, Y1–Y3, L/S/H) aynen anıldı. Her değişiklikten sonra soru kör çözüldü ve kayıtlı cevapla karşılaştırıldı. Hepsi tuttu.

## Önce → sonra örnekleri
1. **T05/1 (D/Y ağacı)**
   Önce: "18. yüzyılın ikinci yarısında başlayan Sanayi İnkılabı … Yukarıdaki etkinlikte bu gelişmeyle ilgili üç yargı … **Bütün yargıları doğru değerlendiren bir öğrenci kaç numaralı çıkışa ulaşır?**"
   Sonra: "İnkılap Tarihi dersinde Melis, Sanayi İnkılabı'yla ilgili üç yargının (Y1, Y2, Y3) yer aldığı bir doğru-yanlış ağacı üzerinde çalışıyor … **Melis yargıların hiçbirinde hata yapmazsa hangi numaralı çıkışa varır?**"
2. **T09/13 (kavram kartı)**
   Önce: "… Yukarıda bazı kavramların tanımları numaralandırılmıştır. **“Moratoryum” kavramının tanımı hangi numaralı karttadır?**"
   Sonra: "… Ekonomi kavramlarını çalışan Hande, dört kavramın tanımını numaralı kartlara yazmış, ancak kartların üzerine kavramların adlarını yazmamıştır. **Hande'nin kartlarından hangisi, Osmanlı Devleti'nin 1875'teki bu açıklamasının adını taşıyan kavramı tanımlamaktadır?**" Kök artık terimi vermiyor. Öğrencinin olaydan kavrama kendisi gitmesi gerekiyor.
3. **T08/2 (harita + çıkarım)**
   Önce: "Yukarıdaki haritada İngiltere'den (L) … **Bu bilgilere göre aşağıdaki yargılardan hangisine ulaşılabilir?**"
   Sonra: "Bir denizcilik müzesindeki haritada İngiltere'den (L) Süveyş Kanalı (S) üzerinden Hindistan'a (H) uzanan deniz yolu … **Müzedeki harita ve not, büyük devletlerin dış politikası hakkında aşağıdaki genellemelerden hangisini destekler?**"

## Kuşkulu ya da göz atılması gereken sorular
- **T08/1, T09/1 (PNG haritalar) ve T10/13 (PNG gazete manşetleri):** Görsel içeriği bu çalışmada açılıp yeniden doğrulanmadı. Kök yalnız görseldeki numaraları anıyor ve cevap mantığı değişmedi.
- **T06/12:** Zaman şeridinde son iki yıl "…" ile gizli. Kök, öğrencinin yılları bilgisiyle tamamlayacağını artık açıkça söylüyor, ama soru alan bilgisi istiyor.
- **T10/12, C şıkkı:** Mehmet Ali Paşa isyanında Rusya'dan yardım istenmesi denge politikasına örnek sayılıyor. Bu yorum tartışılabilir, ama doğru şık (D) tektir.
- **PDF'ler:** `T0x-ogrenci.pdf` ve `-cozumlu.pdf` dosyaları eski kökleri taşıyor. Sitede yeni metnin görünmesi için yeniden basılmaları gerekir. Bu çalışmada PDF'e dokunulmadı.
