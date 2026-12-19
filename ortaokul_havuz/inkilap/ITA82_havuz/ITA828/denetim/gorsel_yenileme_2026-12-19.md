# ITA828 · Görsel yenileme denetimi (19.12.2026)

Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md (+ DIL_DUZELTME_BRIEFI.md). Kapsam: setler/T01–T11 sorular.json (test + açık uçlu); ornek_v2 / pilot / eski dışarıda. Görsel dosyalarına (png/svg), PDF'lere ve git'e dokunulmadı.

## Sayılar
- Görselli soru: **141**
- Korunan: **77** (tablo: 12, kodla çizilmiş özgün şema/tablo: 11, belge (özgün metinli): 9, harita: 7, sütun grafiği: 7, kutu şeması (sette tek): 6, zaman şeridi: 6, D/Y ağacı: 5, eşleştirme şeması (sette tek): 5, sahne/resim: 4, çizgi grafiği: 3, daire grafiği: 2)
- Yenilenen: **64** — paylaşım: 30, basit: 3, kutu: 31
  - Gemini istemi yazılan (`gorsel_bekleyen`): **64** → /mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt (relay: _relay/paket_21_inkilap_825.txt)
  - Kodla çizilecek (`gorsel_cizilecek`): **0**
- Kökü / açık uçlu maddesi yeni görsele uyarlanan (dil_surum 3): 50 — T01_8, T01_12, T01_Y1, T01_Y3, T02_13, T02_Y1, T02_Y2, T02_Y3, T03_7, T03_8, T03_9, T03_11, T03_13, T03_Y2, T04_8, T04_9, T04_Y1, T04_Y2, T04_Y3, T05_1, T05_3, T05_8, T05_12, T05_Y1, T06_3, T06_7, T06_9, T06_12, T06_Y1, T06_Y2, T07_3, T07_8, T07_9, T07_Y3, T07_Y4, T08_3, T08_9, T08_11, T08_12, T08_Y3, T09_1, T09_3, T09_7, T09_8, T09_9, T09_11, T09_Y1, T09_Y3, T11_3, T11_8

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
### ITA828 T01_Y1 · paylasim (taban ITA828_V02)
- Eski: sevr_numarali — görseldeki yazı: 1 | 2 | 3 | 4 | 5 | 6 | 7
- Yeni: `ITA828_T01_Y1.png` istemi: A history atlas page: a clean school-atlas map of Anatolia and Eastern Thrace showing the partition planned by the Treaty of Sèvres (1920): Eastern Thrace and the İzmir region in blue, the Straits zone around İstanbul and Çanakkale in yellow, south-western Anatolia (Antalya and south of Konya) in green, Adana and Cilicia in purple, south-eastern Anatolia in orange, north-eastern Anatolia in red, the remaining central…
- Kök değişti mi: evet (dil_surum 3)

### ITA828 T01_8 · kutu (taban ITA828_V15)
- Eski: Kavram haritası: merkez + dallar (n=5) — görseldeki yazı: Boğazlar uluslararası | komisyona | Kapitülasyonlar | genişletilecek | Ordu | sınırlandırılacak | Doğu'da Ermeni | devleti | ? | Sevr Antlaşması'nın | hükümleri
- Yeni: `ITA828_T01_08.png` istemi: A museum display case holding a large bound treaty document with a ribbon and wax seals, open at its title page which reads "Sevr Antlaşması · 10 Ağustos 1920". Around the case, five brass plates on the wall: "Boğazlar uluslararası komisyona", "Kapitülasyonlar genişletilecek", "Ordu sınırlandırılacak", "Doğu'da Ermeni devleti". The fifth plate position is empty with screw holes. Behind the case hangs a small map of t…
- Kök değişti mi: evet (dil_surum 3)

### ITA828 T03_11 · basit (taban ITA828_V25)
- Eski: Karargâh çadırı önünde askerler; boş bant — görseldeki yazı: Karargâh, 1920 (temsilî)
- Yeni: `ITA828_T03_11.png` istemi: A realistic painting, late 1920: a front-line headquarters in a stone farmhouse. Officers bend over a large map of Anatolia on which the partition zones of the 1920 treaty are drawn in colour and crossed by bold red arrows of the Turkish army pointing outward toward the coasts. On the wall, a telegram headed "İtilaf devletleri Sevr'i silahla uygulatacak". Outside the window, artillery is being moved forward. Text rul…
- Kök değişti mi: evet (dil_surum 3)
