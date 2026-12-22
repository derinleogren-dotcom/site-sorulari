# Maarif etkinliği yazma yönergesi (ortaokul Türkçe)

Mert'in onayladığı örnekler: `../etkinlik/7/T.O.7.20_E1.json` (ESınıf2) ve `../etkinlik/8/T.8.3.31_E1.json` (ESınıf5a). İkisini de baştan sona oku; nitelik ve biçim ölçüsü bunlardır. Alanların tanımı `etkinlik.py` başında, `uyaran` türleri `belge.py` başındadır (`sahne` türünü ve `sahne` alanını kullanma).
Her kazanım için bir dosya: `etkinlik/<sınıf>/<KAZANIM>_E1.json`. `no` paketinde yazılıdır. `cikti` alanına yalnız kazanım cümlesi yazılır (süreç bileşenleri değil), birebir.

## İçerik
1. Etkinlik **kazanımın fiilini yaptırır**: konuşma kazanımında öğrenci konuşur, yazma kazanımında yazar, dinleme kazanımında dinler. Bilgi sorusu yetmez.
2. 5, 6 ve 7. sınıfta görevler süreç bileşenlerini (a, b, c…) sırasıyla izler; `bilesen` alanına "(a) …" yazılır. 8. sınıf programında bileşen yoktur; alan kullanılmaz ya da "Sınama" gibi kısa bir başlık olur.
3. Türü kazanıma göre seç ve paketinde dağıt: ESınıf1 Keşif (tahmin tablosu: Tahminim, Gerekçem, Konu sonunda: Doğru muydu?, Düzeltmem), ESınıf2 Yapılandırma (en az 4 örnek, kuralı öğrenci kendi cümlesiyle yazar, en az 2 yeni örnekte sınar, kural metinde söylenmez), ESınıf3 Pekiştirme (2-3 görev, farklı tipler, en az biri gerekçe ya da yanlış düzeltme), ESınıf5a Karar (3-5 kaynak ya da kart, biri yanıltıcı ama gerçek; ölçüt, karar, gerekçe, kararın sınırı; `olcek` zorunlu), ESınıf5b Ürün (ürün ölçütleri önceden verilir; `olcek` zorunlu). Hiçbir tür paketin yarısını geçmesin.
   Tipler: boşluk doldurma, doğru/yanlış + düzeltme, eşleştirme, sınıflandırma matrisi, tablo tamamlama, veri/kanıt yorumlama, şifre, sıralama/akış, tartışma ve ürün. Art arda iki etkinlik aynı düzende olmasın.
   Kodlar: ETip1 boşluk (a havuzlu, b havuzsuz) · ETip2 D/Y (a liste, b yanlışı düzelt) · ETip3a eşleştirme · ETip4 sınıflandırma (a ✓ matrisi, b gruplama) · ETip5 tablo tamamlama (a örnek satırlı, b hesaplı) · ETip7 (a uyaran + açık uçlu, b kanıt kartları) · ETip9b şifre · ETip10 (a grup tartışması, b görüş + gerekçe, c ürün: konuşma, yazı, sunum) · ETip11 sıralama (a kronoloji, b işlem basamağı).
   `etiket` örneği: "ESınıf2 · ETip5a + ETip7a · T.O.7.20 (a, b) · Tümevarım · Grup".
4. 3-6 görev, 15-40 dakika. Çoktan seçmeli soru yok. En az bir görevde hatalı bir öğrenci sözü/ürünü ya da kanıtla düzeltme bulunması iyidir.
5. Bağlam: paketindeki alanlardan, her etkinlikte başka bir yer, kişi ve olay. Ana bağlam okul, kulüp, şenlik, yarışma olamaz. Ekmek israfı ile köprü tabelası kullanıldı, yineleme. Uyaran metinleri özgün yazılır; gerçek yazar, şarkı ya da kitap metni alıntılanmaz. Gerçek kişi, kurum ve marka adı yok; internet adresleri `.example`.
6. Her uyaran işe yarar: Görev uyarana bakmadan yapılamaz. Uyaran türlerini çeşitlendir (grafik, tablo, harita benzeri akış, mesaj, afiş, künye, diyalog, defter, gazete…). Sayılar tutarlı olsun; hesapları doğrula.
7. Dinleme kazanımlarında `dinleme: {baslik, metin[ ]}` kullan (120-220 sözcük, sınıf düzeyine uygun, anlatımı canlı). Metin öğrenci kâğıdında basılmaz; öğrenci görevleri metni dinlemeden yapılamaz.
8. Beden dili ve ses kazanımlarında durumları sahne açıklamalı `diyalog` ya da kartlarla ver.
9. Dil: "siz"li yönerge (yazınız), kısa ve doğal cümleler, TDK yazımı. Yönergede en çok 2 emir. "Görsel" sözü yerine türün adı kullanılır (grafik, afiş, mesaj). Dilbilgisi ve edebiyat bilgisi kesin doğru olmalı; tartışmalı örnek kullanma.
10. Başlık merak uyandırır, kazanımın terimini ele vermez.

## Cevaplar ve öğretmen sürümü
- Her görevin tam cevabı `cevap` ya da `tablo.cevaplar` içindedir. Açık uçlularda örnek cevap ile kabul ölçütü birlikte yazılır.
- `ogretmen`: "Uygulama" (1-3 madde), "Kabul edilebilir yanıtlar" (gerekirse), "Olası yanılgılar" (2-3 madde, her biri etkinlikteki kanıtla çürütülür). Kurmaca kişi/veri notu Uygulama'nın son maddesidir.
- `tablo.satirlar` içinde boş hücre "", dolu hücrenin `cevaplar` karşılığı "" olur. Öğrenci boş hücreye sığacak kadar yazar.

## Ölçü ve denetim
Öğrenci kâğıdı en çok 2 sayfa, öğretmen kâğıdı en çok 3 sayfa. İkinci sayfada yalnız birkaç satır kalmasın. `python3 ../_guncelleme/etkinlik.py <dosyalar>` hem denetler hem basar; ✗ satırı kalmamalı.

## 5 ve 6. sınıf ölçüsü
- Uyaran metinleri 5. sınıfta 60-130, 6. sınıfta 80-150 sözcük; dinleme metni 90-140 sözcük. Cümleler kısa, sözcükler yaşa uygun.
- 3-5 görev, 15-30 dakika. Yazma satırları bol, tablolarda hücreler geniş. İlk tablo satırı gerektiğinde örnek olarak doldurulur.
- 7 ve 8. sınıf etkinliklerinin başlıkları `/tmp/etk5/basliklar.txt` içindedir; aynı başlığı, kişiyi-olayı kurma. Okunan iki örneğin nitelik düzeyi korunur, dili sadeleşir.
- Bilgi bakımından emin olmadığın söz varlığı için TDK'ye bakılabilir: `curl -s -A Mozilla/5.0 -G https://sozluk.gov.tr/gts --data-urlencode "ara=sözcük"`.
