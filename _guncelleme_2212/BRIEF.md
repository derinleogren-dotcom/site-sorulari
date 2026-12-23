# Sosyal 5-7 ve İnkılap 8 havuz güncelleme briefi (22.12.2026)

Mert'in isteği: bütün sorulara bak, yeni skill'e göre güncelle; soru, tarz ve görsel tekrar etmesin; 7 ve 8. sınıf çok önemli. Önce oku:
`/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` (§2-7 ve §10). Kalite çıtası odur.

## Akış (her set için)
1. `/tmp/paket/<KAZ>_<SET>.txt` dökümünü **baştan sona oku** (`python3 paket.py <KAZ>` yeniden üretir). Kazanımın bütün setlerini görmeden yazmaya başlama; tekrarlar setler arasındadır.
2. Her soruya karar ver: `birak`, `onar`, `yenile`. Karar verilmeyen soru kalmaz.
3. Yamayı `/tmp/yama/<KAZ>_<SET>.json` dosyasına yaz (Write aracı).
4. `cd /home/user/site-sorulari/_guncelleme_2212 && python3 uygula.py /tmp/yama/<KAZ>_*.json --dene` → hataları düzelt → `--dene` olmadan uygula. Uygulanan yamayı düzeltmen gerekirse aynı dosyayı düzeltip yeniden uygula.
Betik şunları kendisi yapar: cevap harfi dengesi, `sonuc` sonuna "Cevap X.", sürüm, OYSS puanlama başlıkları, grafik çizimi. sorular.json dosyasını elle düzenleme. git kullanma, PDF basma, başka kazanımın dosyasına dokunma.

## Ne bozuk? (ölçüldü)
- **Aynı kalıp, aynı sıra.** Setlerin çoğunda 7 öncüllü, 8 "hangisi değildir", 10 "… olmasaydı ne olurdu?", 11 uzun metin, 12 tanım verip kavram adı sorma, 13 grafikten iki değerin farkı, 14 "boş kutuya hangi adım gelir?". Öğrenci ikinci sette kalıbı ezberliyor. Bir **kazanımda** şu kalıpların her biri en çok 2 kez kalsın (öncüllü hariç): tanımdan kavram adı · iki değerin farkı/toplamı · "olmasaydı" · boş kutu/eksik adım · "hangi öğrenci doğru söylüyor". D/Y dizisi ve tanılayıcı ağaç toplam en çok 3.
- **Okumadan bulunan cevap.** Çeldiriciler saçma ("Ders iptal edilir", "Ülkelerin birbirinden tamamen kopması", yalnızca/tamamen/hiç). Böyle sorular `yenile` ya da çeldiricileriyle `onar`. Çeldirici, konuyu yarım bilen öğrencinin gerçekten seçeceği yargı olmalı.
- **Süs bağlam ve süs görsel.** Kök, olayı ve cevabı anlatıyor; görsele bakmadan çözülüyor. Veriyi kökten çıkar, uyarana bırak.
- Çeldirici gerekçesi 4 sözcükten kısa ya da "II yanlıştır" gibi. Gerekçe, öğrencinin hangi yanlış düşünceyle o şıkka gittiğini söyler.
- OYSS kısmi puanı her soruya yapışan cümle ("öğelerin yalnız bir kısmını yazan"). Bu soruda hangi parçanın kaç puan ettiğini yaz.

Sosyal'de genelde soruların %35-55'i, İnkılap'ta %20-35'i `yenile` ister; kota değildir, soru iyiyse `birak`. Kazanımda en çok düşünen, veri kullanan sorular kalsın.

## Yenilerken
- Kurgu kodu (KG1-KG18) her test sorusuna verilir, bırakılanlara da. Bir kurgu bir sette en çok 3. Kazanım içinde aynı kurgu + aynı uyaran türü + aynı bağlam alanı iki kez olmaz.
- Zorluk ve öğrenme çıktısı değişmez (yanlış etiketse zorluğu düzelt). Sette öncüllü, bağlam, grafikli ya da tablolu, görselli, uzun şıklı bulunur; ama yerleri setten sete değişsin. Örneğin 13. soru bir sette iki tabloyu birleştirme (KG15), ötekinde iddiaya kanıt seçme (KG18) olsun.
- Kök: durum kısa anlatılır, soru cümlesi `<b>…</b>` içinde, olumsuz sözcük `<u>`. "Görseldeki", "Yukarıdaki" ile başlama. Paragraf arası `\n\n`, öncüller `\nI. …`.
- **Doğru şık en uzun şık olmasın.** İlk turda sorularının %40'ında doğru şık en uzundu; öğrenci okumadan buluyor. Setin dörtte birinden fazlasında en uzun şık doğru olmaz; betik bir setin %20'sinden çoğunda belirgin uzunsa ve tek soruda 1,25 katı aşarsa durdurur. Çeldiriciyi doğru şık kadar ayrıntılı ve inandırıcı yaz.
- Test sorusunun soru cümlesi `<b>…</b>` içinde olur (bırakılan sorularda betik sonradan yapar).
- Betikleri kendi klasörünüzde tutun: `/tmp/uret_<KAZ>/`. `/tmp/uret` gibi ortak klasör kullanma, başka ajanın betiğini çalıştırma.
- Tarih, yer, sayı ve alıntı doğru olacak. Gerçek alıntıyı ancak kesin biliyorsan yaz; değilse "temsilî" de ya da alıntı yapma. Gerçek istatistik için kaynak gerekir; kaynağın yoksa kurmaca okul/mahalle verisi kullan. Emin olmadığın bilgiyi soruya koyma; şüphede kalırsan rapora yaz. Eski soruda yanlış bilgi görürsen düzelt.
- Kavga, siyaset, güncel parti ve kişi yok. Atatürk için saygılı dil.

## Görsel (önce eldekini kullan)
Her sorunun paketinde görselin ne olduğu yazar.
- **"Gemini'de üretiliyor"**: istem gönderildi, bu görsel gelecek. Soruyu yenilersen o görselin **içeriğiyle uyumlu** kur, alan ekleme. İstemdeki yazı cevabı veriyorsa ya da soru tamamen değişiyorsa yeni istem yaz.
- "BENZER: farklı sahne ister": mutlaka yeni `istem` yaz (farklı mekân, kadraj, kurgu); gerekirse soruyu da ona göre değiştir.
- **Aynı taban N soruda**: o tabanı en çok 2 soru tutabilir. Fazlasına veri grafiği/tablo (`ciz`) ya da yeni `istem`.
- **Veri grafiği, tablo, zaman şeridi**: `ciz` alanıyla sen verirsin, betik çizer. Tercih et; ucuz ve hatasız. "GÖRSEL ÇİZİLECEK" yazan grafik/tablo/şeritleri de `ciz` ile bitir. Harita ise dokunma (ben çizeceğim); soruyu yenileme.
- Yeni `istem`: İngilizce, 60-120 sözcük; sahne, nesneler, sayıları, konumları, bakış açısı, görünmemesi gereken öge. **Görselde yazı, sayı, harf isteme**; etiketleri `etiketler` alanına Türkçe yaz ("1 = sol üstteki gemi"), kod ekler. İnsanlar kurmaca; dönem kıyafeti doğru (1919'da kot pantolon yok). Toplam yeni istem kazanım başına en çok 12.
- Görselli oran sette %60 altına inmez.

## Yama biçimi
```json
{"kazanim":"SB.7.2.1","set":"T01","sorular":[
 {"no":1,"karar":"birak","kurgu":"KG3"},
 {"no":2,"karar":"onar","kurgu":"KG12","neden":"çeldiriciler saçmaydı","secenekler":["…","…","…","…"],"cevap":"B","celdiriciler":{"A":"…","C":"…","D":"…"},"sonuc":"…"},
 {"no":13,"karar":"yenile","kurgu":"KG15","baglam_alani":"liman işletmesi","kalip":"tablolu + bağlam","neden":"iki değerin farkı kalıbı 6 sette vardı",
  "kok":"…\n\n<b>…?</b>","secenekler":["…"],"cevap":"C","celdiriciler":{},"ilke":"…","veri":"…","sonuc":"…","gorsel_islev":"Öğrenci … yalnız görselden alır.",
  "ciz":{"tur":"tablo","baslik":"…","basliklar":["…","…"],"satirlar":[["…","…"]]}}]}
```
- `onar` yalnız verdiğin alanları değiştirir; yalnız `celdiriciler` verirsen verdiğin harfler değişir.
- `ciz` türleri: `{"tur":"sutun|yatay|cizgi","baslik","x":[…],"seriler":{"ad":[sayılar]},"birim","deger":true}` · `{"tur":"daire","dilimler":{"ad":sayı},"birim":"%"}` · `{"tur":"tablo",…}` · `{"tur":"serit","baslik","duraklar":[["1919","metin"],["1920","?"]]}`. En çok 4 seri, 7 sütun, 6 durak; hücre metni kısa.
- `"istem":"…","etiketler":["…"]` yeni Gemini görseli. `"gorselsiz":true` görseli kaldırır. `"sira_sabit":true` şık sırası anlamlıysa.
- OYSS: `"parts":[{"label":"a","kok":"…yazınız.","puan":6,"beklenen":"…; kabul: …","kismi":"Yalnız … yazan cevap 3 puan."}]`. `onar`da yalnız değişen alt soruları, `yenile`de hepsini ver. Alt puan toplamı sorunun puanına eşit kalır. Kısmi puan yoksa `"kismi":"Kısmi puan yoktur."`. İTA.8.2.x setlerinde OYSS maddeleri aynı dosyada Y1, Y2… numarasıyladır.
- Metinde çift tırnak için “ ” kullan (JSON bozulmaz).

## Etkinlik
Kazanım başına bir Maarif etkinliği yaz: SKILL §9'a uygun, `/tmp/yama/etkinlik_<KAZ>.json`. Alanlar: `kazanim, sinif_kodu (E1-E6), baslik, amac, sure, calisma, yonerge[], uyaran{metin, ciz?}, gorevler[{no, kok, tip, alan}], ogretmen{bilesen, beklenen[], kabul_edilen[], yanilgilar[{yanilgi, duzeltici_soru}], destek, zenginlestirme}, puanlama?[[ölçüt, 3, 2, 1]]`. `alan` şunlardan biri: `{"satir":4}` · `{"tablo":{"basliklar":[…],"satirlar":[["dolu","",""]],"yukseklik":14}}` · `{"kartlar":["…"],"satir":3}` · `{"cizim_mm":60}`. Toplam 1-2 sayfa, 2-4 görev, çoktan seçmeli yok; konu metni değil iş yaptırır. Aldığın kazanımlarda aynı iskeleti kullanma.

## Bitince (kısa rapor)
Kazanım başına bırak/onar/yenile sayısı, düzelttiğin bilgi yanlışları, emin olamadıkların. Süreci anlatma.
