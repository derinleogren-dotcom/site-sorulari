# ITA825 · Görsel yenileme denetimi (19.12.2026)

Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md (+ DIL_DUZELTME_BRIEFI.md). Kapsam: setler/T01–T11 sorular.json (test + açık uçlu); ornek_v2 / pilot / eski dışarıda. Görsel dosyalarına (png/svg), PDF'lere ve git'e dokunulmadı.

## Sayılar
- Görselli soru: **148**
- Korunan: **64** (tablo: 11, sahne/resim: 8, D/Y ağacı: 8, kutu şeması (sette tek): 6, sütun grafiği: 5, belge (özgün metinli): 5, eşleştirme şeması (sette tek): 5, zaman şeridi: 5, harita: 4, çizgi grafiği: 4, daire grafiği: 3)
- Yenilenen: **84** — paylaşım: 54, basit: 3, kutu: 27
  - Gemini istemi yazılan (`gorsel_bekleyen`): **72** → /mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt (relay: _relay/paket_21_inkilap_825.txt)
  - Kodla çizilecek (`gorsel_cizilecek`): **12** — T01_Y2, T02_Y2, T03_Y2, T04_Y2, T05_Y2, T05_Y3, T06_Y2, T07_Y2, T08_3, T09_Y1, T11_Y1, T11_Y2
- Kökü / açık uçlu maddesi yeni görsele uyarlanan (dil_surum 3): 76 — T01_8, T01_10, T01_13, T01_Y1, T01_Y2, T01_Y3, T02_3, T02_8, T02_11, T02_Y2, T02_Y3, T02_Y4, T03_3, T03_7, T03_10, T03_Y1, T03_Y2, T03_Y4, T04_9, T04_10, T04_11, T04_Y2, T04_Y3, T04_Y4, T05_8, T05_9, T05_10, T05_Y1, T05_Y2, T05_Y3, T05_Y4, T06_1, T06_3, T06_8, T06_10, T06_11, T06_Y1, T06_Y2, T06_Y3, T06_Y4, T07_3, T07_7, T07_10, T07_Y1, T07_Y2, T07_Y3, T07_Y4, T08_1, T08_3, T08_8, T08_9, T08_11, T08_Y1, T08_Y2, T08_Y3, T09_1, T09_3, T09_7, T09_8, T09_9, T09_10, T09_Y1, T09_Y2, T09_Y3, T10_1, T10_7, T10_8, T10_9, T10_Y1, T10_Y2, T10_Y3, T11_7, T11_8, T11_Y1, T11_Y2, T11_Y3

## Karar notları
- Paylaşılan taban (her taban 3 soruda kullanılıyordu): resim/haritada ilk kullanan soru tabanı tuttu, diğer ikisi yenilendi; aynı görünen imzalı kod çizimleri (aynı taban + aynı yazılar) de paylaşım sayıldı.
- Kutu: kavram haritası, kart, eşleştirme, basamak, sonuç şeması, Venn, terazi, konuşma balonu gibi yalnız kökteki bilgiyi kutulara yazan şablonlar. Her sette en çok 1 kutu soru bırakıldı (DENETIM kuralı), diğerleri gerçek sahne/nesne (müze vitrini, gazete sayfası, defter, sınıf tahtası, dizi karesi + alt yazı, telgraf vb.) olarak yeniden tasarlandı; çözüm için gereken metin görselde tırnak içinde aynen yazılı.
- Basit: paylaşılmasa da konuya zayıf bağlı / süs niteliğindeki sahneler.
- Korunanlar: kodla çizilmiş veri grafikleri ve tablolar, zaman şeritleri, D/Y ağaçları, soruya özgü haritalar, özgün metin taşıyan belge görselleri (sette tekse).
- Sayısal veri gerektiren paylaşımlı grafik/tablo yenilemeleri Gemini'ye verilmedi; değerler mevcut görselden okunup `gorsel_cizilecek` alanına yazıldı.
- İstemlerde STİL EKİ'nin 'yazı yok' satırına karşı 'Text rule' cümlesi var: yalnız tırnak içindeki Türkçe yazılar görselde yer alır. Cevabı ele veren yazı konmadı (ör. tarih, sonuç, kurum adı soran maddelerde etiket boş/soru işaretli).
- Seçenek sırası ve cevaplar değişmedi; `gorsel` alanına dokunulmadı.
- Not: Korunan bazı soruların kökü hâlâ "Görselde …" ile açılıyor; bunlar bu görevin kapsamı dışında bırakıldı (dil düzeltmesinde ele alınmalı).

## Örnekler
### ITA825 T01_Y1 · paylasim (taban ITA825_V03)
- Eski: Karadeniz'de dalgalı denizde eski buharlı vapur, uzakta kıyı
- Yeni: `ITA825_T01_Y1.png` istemi: Samsun harbour at dawn in spring 1919. An old, small black-hulled steamship lies anchored offshore. In the foreground a wooden rowing boat with a few Ottoman officers in 1919 khaki uniforms and kalpak caps approaches a wooden pier where local townspeople in period clothes wait. One officer holds a brown leather document case with a small paper label reading "9. Ordu Müfettişliği". Behind the pier: low tiled-roof hous…
- Kök değişti mi: evet (dil_surum 3)

### ITA825 T01_8 · kutu (taban ITA825_V17)
- Eski: Kavram haritası: merkez + dallar (n=5) — görseldeki yazı: Vatanın bütünlüğü | tehlikede | İstanbul hükûmeti | görevini yapamıyor | Sivas'ta kongre | toplanacak | Kurtuluş millet | eliyle olacak | ? | Amasya Genelgesi
- Yeni: `ITA825_T01_08.png` istemi: A museum display case photographed from the front. Inside, on dark red velvet, lies an aged, folded Ottoman-era handwritten document (script illegible, only texture). A brass title plaque above it reads "Amasya Genelgesi · 22 Haziran 1919". Below the document, five small rectangular brass information plates are mounted in a row. Four of them carry engraved text: "Vatanın bütünlüğü tehlikededir.", "İstanbul hükûmeti g…
- Kök değişti mi: evet (dil_surum 3)

### ITA825 T02_11 · basit (taban ITA825_V26)
- Eski: Telgrafhane: telgraf makinesi, görevli ve asker; boş bant — görseldeki yazı: “İstanbul hükûmeti millî iradeye karşı gelmektedir. Temsil Heyeti'nin kararı | gereğince bu hükûmetle bütün yazışmalar kesilmiştir.” (temsilî)
- Yeni: `ITA825_T02_11.png` istemi: A realistic close-up of a 1919 telegraph office counter in Sivas. A telegraph operator's hand rests on a brass Morse key; beside it lies a filled-in telegraph form with a printed header "Telgraf · Sivas'tan İstanbul'a" and the handwritten message in neat modern Turkish letters on two lines: "İstanbul hükûmeti millî iradeye karşı gelmektedir." and "Temsil Heyeti'nin kararı gereğince bu hükûmetle bütün yazışmalar kesil…
- Kök değişti mi: evet (dil_surum 3)
