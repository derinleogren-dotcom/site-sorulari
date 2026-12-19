# ITA824 · Görsel yenileme denetimi (19.12.2026)

Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md. Kapsam: setler/T01–T11 sorular.json (test + açık uçlu); ornek_v2 dışarıda.

## Sayılar
- Görselli soru: **140**
- Korunan: **50** (harita: 6, veri grafigi/tablo/agac: 41, D/Y agaci (yapi): 3)
- Yenilenen: **90** — paylaşım: 35, basit: 12, kutu: 43
  - Gemini istemi yazılan (`gorsel_bekleyen`): **75** → /mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt
  - Kodla çizilecek (`gorsel_cizilecek`): **15** (paylaşılan harita tabanı yerine soruya özgü harita: 12; zaman şeridi/tablo: 3)
- Kökü yeni görsele uyarlanan (dil_surum 3): 4 — ITA824_T01_10, ITA824_T05_Y2, ITA824_T05_Y3, ITA824_T06_Y2

## Karar notları
- Paylaşılan taban: listedeki ilk soru tabanı tuttu (yalnız haritalarda; kod çizimi sahneler basit/kutu olduğu için hiçbiri tutmadı), diğerleri yenilendi.
- Kod çizimi sahneler (ITA82x_V04–V07, V22–V29 vb.) clip-art düzeyinde ve çoğu kökteki bilgiyi bir banda/kutuya yazmaktan ibaret: paylaşılmasa da 'basit' sayılıp yenilendi.
- Şablon tabanlar (konuşma balonu, olay kartı, eşleştirme, kavram haritası, neden-sonuç, basamak, belge kâğıdı, telgraf, gazete, terazi) ve kod çizimi eşleştirme/kart/not/Venn şemaları 'kutu' sayıldı. Belgeler gerçekçi arşiv nesnesi (telgraf, gazete, mektup), görüş balonları sınıf tahtası/forum/yapışkan not sahnesi olarak yeniden tasarlandı; çözüm için gereken metin görselde tırnak içinde aynen yazılı.
- Korunanlar: kodla çizilmiş sütun/çizgi/daire grafikleri ve tablolar, D/Y ağaçları (yapı taşıyan şema), paylaşılmayan ya da paylaşımı tutan haritalar.
- Paylaşılan harita ve şablon zaman şeridi/tablo yenilemeleri Gemini'ye yazılmadı: sorunun cevabı noktaların/yılların tam yerine bağlı, `gorsel_cizilecek` alanına soruya özgü tarif yazıldı.
- İstemlerde STİL EKİ'nin 'yazı yok' kuralına karşı satır: 'TEXT EXCEPTION … quoted Turkish texts must appear exactly'. Cevabı ele veren yazı konmadı (ör. tarih/yer adı soran açık uçlularda takvim/etiket yok).

## Örnekler
### ITA824 T01_1 · basit (taban ITA824_V03)
- Eski: köy meydanı: gönüllüler toplanıyor, kağnıda cephane sandıkları
- Yeni: `ITA824_T01_01.png` istemi: A large realistic oil painting in a gallery frame: the square of an Anatolian village in summer 1919 — village men of all ages with old rifles, a few in worn Ottoman army jackets, gather around a plane tree and a fountain; women bring bundles of bread and woollen socks; an old imam blesses them; an ox-cart (kağnı) loaded with wooden ammunition crates waits to leave toward the mountains. No uniform…

### ITA824 T09_10 · paylasim (taban ITA824_V22)
- Eski: Dağ eteğinde toplanan gönüllüler; boş bant — üst yazı: “Düşman çok, biz az; ama bu dağları en iyi biz biliriz. Gece baskınla | vurur, gündüz dağlara çekiliriz.” (temsilî)
- Yeni: `ITA824_T09_10.png` istemi: A novel page spread with an illustration: night in the western Anatolian mountains, a small band of Kuvâ-yı Millîye volunteers creep down a forested ravine toward the campfires of a much larger enemy camp in the valley; one volunteer, crouching, whispers to the others. Under the illustration a printed quotation in the book's typeface, clearly legible: "“Düşman çok, biz az; ama bu dağları en iyi bi…

### ITA824 T05_9 · paylasim (taban ITA824_V19)
- Eski: Türkiye: Ayvalık, İzmir, Adana, Maraş, Urfa, Kars halkalı — üst yazı: 1 | 2 | 3 | 4 | 5 | 6
- Yeni (çizilecek): Harita (kodla, yalnız bu soruya): Türkiye; 1 Ayvalık, 2 İzmir, 3 Adana, 4 Maraş, 5 Urfa, 6 Kars halkalı (adlar yazısız); İzmir'den iç bölgelere kesikli oklar; işgalci renkleri yok. V19'dan farklı çerçeve.

