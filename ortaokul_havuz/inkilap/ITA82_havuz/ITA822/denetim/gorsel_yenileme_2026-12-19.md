# ITA822 · Görsel yenileme denetimi (19.12.2026)

Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md. Kapsam: setler/T01–T11 sorular.json (test + açık uçlu); ornek_v2 dışarıda.

## Sayılar
- Görselli soru: **121**
- Korunan: **43** (harita: 10, veri grafigi/tablo/agac: 31, D/Y agaci (yapi): 2)
- Yenilenen: **78** — paylaşım: 25, basit: 7, kutu: 46
  - Gemini istemi yazılan (`gorsel_bekleyen`): **60** → /mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt
  - Kodla çizilecek (`gorsel_cizilecek`): **18** (paylaşılan harita tabanı yerine soruya özgü harita: 14; zaman şeridi/tablo: 4)
- Kökü yeni görsele uyarlanan (dil_surum 3): 9 — ITA822_T01_4, ITA822_T02_6, ITA822_T03_9, ITA822_T04_11, ITA822_T05_9, ITA822_T06_9, ITA822_T07_9, ITA822_T08_9, ITA822_T11_8

## Karar notları
- Paylaşılan taban: listedeki ilk soru tabanı tuttu (yalnız haritalarda; kod çizimi sahneler basit/kutu olduğu için hiçbiri tutmadı), diğerleri yenilendi.
- Kod çizimi sahneler (ITA82x_V04–V07, V22–V29 vb.) clip-art düzeyinde ve çoğu kökteki bilgiyi bir banda/kutuya yazmaktan ibaret: paylaşılmasa da 'basit' sayılıp yenilendi.
- Şablon tabanlar (konuşma balonu, olay kartı, eşleştirme, kavram haritası, neden-sonuç, basamak, belge kâğıdı, telgraf, gazete, terazi) ve kod çizimi eşleştirme/kart/not/Venn şemaları 'kutu' sayıldı. Belgeler gerçekçi arşiv nesnesi (telgraf, gazete, mektup), görüş balonları sınıf tahtası/forum/yapışkan not sahnesi olarak yeniden tasarlandı; çözüm için gereken metin görselde tırnak içinde aynen yazılı.
- Korunanlar: kodla çizilmiş sütun/çizgi/daire grafikleri ve tablolar, D/Y ağaçları (yapı taşıyan şema), paylaşılmayan ya da paylaşımı tutan haritalar.
- Paylaşılan harita ve şablon zaman şeridi/tablo yenilemeleri Gemini'ye yazılmadı: sorunun cevabı noktaların/yılların tam yerine bağlı, `gorsel_cizilecek` alanına soruya özgü tarif yazıldı.
- İstemlerde STİL EKİ'nin 'yazı yok' kuralına karşı satır: 'TEXT EXCEPTION … quoted Turkish texts must appear exactly'. Cevabı ele veren yazı konmadı (ör. tarih/yer adı soran açık uçlularda takvim/etiket yok).

## Örnekler
### ITA822 T02_10 · basit (taban ITA822_V05)
- Eski: karlı dağda yürüyen askerler
- Yeni: `ITA822_T02_10.png` istemi: A museum exhibition wall: a large realistic painting of Ottoman soldiers in thin uniforms and worn boots struggling through deep snow on the Allahuekber mountains during a blizzard in January 1915, some helping exhausted comrades, frozen pine trees. Beside the painting, a printed info panel reads (legible): "Sarıkamış Harekâtı · Aralık 1914 – Ocak 1915" "Harekâta katılan asker: yaklaşık 90 bin" "S…

### ITA822 T05_12 · basit (taban ITA822_V28)
- Eski: Karargâh çadırı, askerler, yardım kolisi; iki boş bant — üst yazı: Nisan 1917 | ABD, İtilaf devletlerinin | yanında savaşa girdi.
- Yeni: `ITA822_T05_12.png` istemi: Inside a WWI-era army headquarters tent: officers in Ottoman uniforms bend over a map table, a field telephone, kerosene lamp. Pinned on the tent's wooden notice board is a newspaper clipping with a legible headline "Nisan 1917: ABD, İtilaf devletlerinin yanında savaşa girdi." Next to it pinned is a small photo print showing long lines of American soldiers with crates of rifles and ammunition dise…

### ITA822 T07_1 · paylasim (taban ITA822_V19)
- Eski: Dokuz cephe noktasında boş halka: Galiçya, Bükreş, Selanik, Çanakkale, Sarıkamış, Kut, Kudüs, Süveyş, Medine — üst yazı: 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9
- Yeni (çizilecek): Harita (kodla, yalnız bu soruya): Osmanlı'nın savaştığı cepheler, Avrupa–Orta Doğu; 9 numaralı halka: 1 Galiçya, 2 Bükreş, 3 Selanik, 4 Çanakkale, 5 Sarıkamış, 6 Kut, 7 Kudüs, 8 Süveyş, 9 Medine (numaralar kökle aynı); cephe bölgeleri hafif renkli; V19'dan farklı çerçeve.

