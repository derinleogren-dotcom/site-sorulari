# ITA821 · Görsel yenileme denetimi (19.12.2026)

Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md. Kapsam: setler/T01–T11 sorular.json (test + açık uçlu); ornek_v2 dışarıda.

## Sayılar
- Görselli soru: **103**
- Korunan: **37** (harita: 7, veri grafigi/tablo/agac: 28, D/Y agaci (yapi): 2)
- Yenilenen: **66** — paylaşım: 13, basit: 9, kutu: 44
  - Gemini istemi yazılan (`gorsel_bekleyen`): **53** → /mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt
  - Kodla çizilecek (`gorsel_cizilecek`): **13** (paylaşılan harita tabanı yerine soruya özgü harita: 9; zaman şeridi/tablo: 4)
- Kökü yeni görsele uyarlanan (dil_surum 3): 8 — ITA821_T01_5, ITA821_T03_3, ITA821_T04_5, ITA821_T04_12, ITA821_T05_7, ITA821_T07_3, ITA821_T08_9, ITA821_T10_7

## Karar notları
- Paylaşılan taban: listedeki ilk soru tabanı tuttu (yalnız haritalarda; kod çizimi sahneler basit/kutu olduğu için hiçbiri tutmadı), diğerleri yenilendi.
- Kod çizimi sahneler (ITA82x_V04–V07, V22–V29 vb.) clip-art düzeyinde ve çoğu kökteki bilgiyi bir banda/kutuya yazmaktan ibaret: paylaşılmasa da 'basit' sayılıp yenilendi.
- Şablon tabanlar (konuşma balonu, olay kartı, eşleştirme, kavram haritası, neden-sonuç, basamak, belge kâğıdı, telgraf, gazete, terazi) ve kod çizimi eşleştirme/kart/not/Venn şemaları 'kutu' sayıldı. Belgeler gerçekçi arşiv nesnesi (telgraf, gazete, mektup), görüş balonları sınıf tahtası/forum/yapışkan not sahnesi olarak yeniden tasarlandı; çözüm için gereken metin görselde tırnak içinde aynen yazılı.
- Korunanlar: kodla çizilmiş sütun/çizgi/daire grafikleri ve tablolar, D/Y ağaçları (yapı taşıyan şema), paylaşılmayan ya da paylaşımı tutan haritalar.
- Paylaşılan harita ve şablon zaman şeridi/tablo yenilemeleri Gemini'ye yazılmadı: sorunun cevabı noktaların/yılların tam yerine bağlı, `gorsel_cizilecek` alanına soruya özgü tarif yazıldı.
- İstemlerde STİL EKİ'nin 'yazı yok' kuralına karşı satır: 'TEXT EXCEPTION … quoted Turkish texts must appear exactly'. Cevabı ele veren yazı konmadı (ör. tarih/yer adı soran açık uçlularda takvim/etiket yok).

## Örnekler
### ITA821 T01_9 · kutu (taban None)
- Eski: numarali — üst yazı: Kerem'in notları: Savaşın | sebepleri | 1 | Sanayi İnkılabı, devletlerin ham madde | ihtiyacını artırdı. | 2 | Fransız İ
- Yeni: `ITA821_T01_09.png` istemi: An open lined school notebook lying on a desk with a pencil and an eraser, photographed from above. At the top, handwritten title "Savaşın sebepleri". Below, four numbered notes written neatly in blue ink: "1. Sanayi İnkılabı, devletlerin ham madde ihtiyacını artırdı." "2. Fransız İhtilali'nin yaydığı milliyetçilik, çok uluslu imparatorlukları zayıflattı." "3. Osmanlı Devleti'nin Rus limanlarını b…

### ITA821 T06_6 · basit (taban ITA821_V22)
- Eski: Kahvede gazete okuyan dede ve esnaf, boş manşet panosu — üst yazı: SAVAŞ İLAN EDİLDİ! | Askerlerimiz yılbaşından | önce evlerine dönecek
- Yeni: `ITA821_T06_06.png` istemi: A film set recreating a European city coffeehouse in August 1914: marble tables, bentwood chairs, an elderly man in a waistcoat and a shopkeeper in an apron reading newspapers over coffee; waiters in the background. On the wall hangs a large printed newspaper front page, clearly legible headline: "SAVAŞ İLAN EDİLDİ!" and sub-headline: "Askerlerimiz yılbaşından önce evlerine dönecek". Through the w…

### ITA821 T09_4 · kutu (taban ITA821_V14)
- Eski: Boş tablo (ikonlu satırlar) (satir=4, sutun=3, ikonlar=['fabrika', 'top', 'buharli_gemi', 'top_mermisi']) — üst yazı: Gelişme | Örnek | İlgili devlet | Sanayileşme | Ham madde ve pazar | arayışı | Almanya, İngiltere | Silahlanma | Büyük s
- Yeni (çizilecek): Tablo (kodla, ikonlu satırlar, satır numaraları 1-4 görünür): sütunlar "Gelişme | Örnek | İlgili devlet"; 1 (fabrika ikonu) Sanayileşme | Ham madde ve pazar arayışı | Almanya, İngiltere; 2 (top ikonu) Silahlanma | Büyük savaş gemisi yarışı | İngiltere, Almanya; 3 (gemi ikonu) Sömürge yolları | Süveyş ve Hindistan yolu | Rusya; 4 (mermi ikonu) Silahlı barış | Savaşsız silahlanma (1871-1914) | Bütün büyük devletler. Ortak V14 tabanı kullanılmadan, yeni tasarım.

