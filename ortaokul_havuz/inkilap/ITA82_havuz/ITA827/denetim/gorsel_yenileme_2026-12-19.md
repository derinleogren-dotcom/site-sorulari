# ITA827 · Görsel yenileme denetimi (19.12.2026)

Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md (+ DIL_DUZELTME_BRIEFI.md). Kapsam: setler/T01–T11 sorular.json (test + açık uçlu); ornek_v2 / pilot / eski dışarıda. Görsel dosyalarına (png/svg), PDF'lere ve git'e dokunulmadı.

## Sayılar
- Görselli soru: **142**
- Korunan: **78** (belge (özgün metinli): 12, tablo: 11, kodla çizilmiş özgün şema/tablo: 9, sahne/resim: 6, kutu şeması (sette tek): 6, D/Y ağacı: 6, zaman şeridi: 6, harita: 5, sütun grafiği: 5, eşleştirme şeması (sette tek): 5, çizgi grafiği: 4, daire grafiği: 3)
- Yenilenen: **64** — paylaşım: 32, basit: 4, kutu: 28
  - Gemini istemi yazılan (`gorsel_bekleyen`): **62** → /mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt (relay: _relay/paket_21_inkilap_825.txt)
  - Kodla çizilecek (`gorsel_cizilecek`): **2** — T02_Y4, T03_Y4
- Kökü / açık uçlu maddesi yeni görsele uyarlanan (dil_surum 3): 53 — T01_8, T01_10, T01_13, T01_Y1, T02_10, T02_13, T02_Y1, T02_Y3, T02_Y4, T03_7, T03_8, T03_13, T03_Y1, T03_Y2, T03_Y4, T04_1, T04_8, T04_11, T04_12, T04_Y1, T04_Y2, T04_Y4, T05_1, T05_3, T05_12, T05_Y1, T05_Y2, T05_Y4, T06_7, T06_8, T06_12, T06_Y2, T07_1, T07_8, T07_9, T07_10, T07_11, T07_12, T07_Y1, T08_Y1, T08_Y2, T08_Y4, T09_1, T09_5, T09_8, T09_11, T09_12, T09_Y1, T10_1, T10_8, T10_9, T10_12, T11_1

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
### ITA827 T01_Y1 · paylasim (taban ITA827_V05)
- Eski: haber ağı: merkez (Ankara) ve çevresindeki telgraf/gazete düğümleri — şema
- Yeni: `ITA827_T01_Y1.png` istemi: A documentary film still: a large wall map of Anatolia in a 1920 Ankara office, with a brass plate at Ankara reading "Ankara · Nisan 1920". From Ankara, thin red telegraph lines radiate to many towns, each with a small pin: "Konya", "Sivas", "Kastamonu", "Eskişehir", "Erzurum", "Adana". In front of the map, two clerks: one taps a Morse telegraph key, the other writes a bulletin whose heading area is blank. Stacks of …
- Kök değişti mi: evet (dil_surum 3)

### ITA827 T01_8 · kutu (taban ITA827_V15)
- Eski: Kavram haritası: merkez + dallar (n=4) — görseldeki yazı: İstanbul hükûmetinin | kışkırtması | İtilaf devletlerinin | kışkırtması | Azınlıkların | ayrılıkçı istekleri | ? | Ayaklanmaların nedenleri
- Yeni: `ITA827_T01_08.png` istemi: A museum wall panel titled on a plate "Ayaklanmaların nedenleri · 1919–1921". Four realistic framed paintings with brass caption plates: an Ottoman official in İstanbul handing money and papers to a horseman — "İstanbul hükûmetinin kışkırtması"; a foreign officer in a 1920 British-style uniform meeting with local notables — "İtilaf devletlerinin kışkırtması"; armed men on a Black Sea hillside — "Azınlıkların ayrılıkç…
- Kök değişti mi: evet (dil_surum 3)

### ITA827 T04_1 · basit (taban ITA827_V24)
- Eski: Masada gazeteler; boş bant — görseldeki yazı: İstanbul gazeteleri, 1920 (temsilî)
- Yeni: `ITA827_T04_01.png` istemi: A realistic museum display case containing three 1920 İstanbul newspapers laid side by side, yellowed. Their mastheads are decorative blank bands, but their headlines are legible in bold modern Turkish letters: "Kuvâ-yı Millîye eşkıyadır", "Ankara'daki meclis meşru değildir", "Halife emrediyor: isyancılara katılmayın". Next to the case, a 1920 Ankara telegraph key and a blank news bulletin sheet are displayed under a…
- Kök değişti mi: evet (dil_surum 3)
