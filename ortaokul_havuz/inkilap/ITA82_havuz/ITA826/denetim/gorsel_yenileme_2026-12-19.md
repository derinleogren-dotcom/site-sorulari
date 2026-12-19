# ITA826 · Görsel yenileme denetimi (19.12.2026)

Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md (+ DIL_DUZELTME_BRIEFI.md). Kapsam: setler/T01–T11 sorular.json (test + açık uçlu); ornek_v2 / pilot / eski dışarıda. Görsel dosyalarına (png/svg), PDF'lere ve git'e dokunulmadı.

## Sayılar
- Görselli soru: **144**
- Korunan: **64** (tablo: 11, D/Y ağacı: 7, sahne/resim: 6, kutu şeması (sette tek): 6, belge (özgün metinli): 6, harita: 5, sütun grafiği: 5, eşleştirme şeması (sette tek): 5, zaman şeridi: 5, çizgi grafiği: 4, daire grafiği: 3, kodla çizilmiş özgün şema/tablo: 1)
- Yenilenen: **80** — paylaşım: 44, basit: 4, kutu: 32
  - Gemini istemi yazılan (`gorsel_bekleyen`): **68** → /mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt (relay: _relay/paket_21_inkilap_825.txt)
  - Kodla çizilecek (`gorsel_cizilecek`): **12** — T01_Y3, T02_Y4, T03_Y3, T04_Y3, T05_Y1, T05_Y4, T06_Y4, T07_Y4, T08_Y4, T09_Y3, T10_Y1, T11_Y1
- Kökü / açık uçlu maddesi yeni görsele uyarlanan (dil_surum 3): 66 — T01_8, T01_10, T01_13, T01_Y1, T01_Y3, T02_10, T02_13, T02_Y1, T02_Y2, T02_Y4, T03_7, T03_8, T03_10, T03_13, T03_Y1, T03_Y2, T03_Y3, T03_Y4, T04_9, T04_10, T04_12, T04_Y2, T04_Y3, T04_Y4, T05_1, T05_8, T05_9, T05_Y1, T05_Y2, T05_Y4, T06_1, T06_7, T06_9, T06_12, T06_Y1, T06_Y3, T06_Y4, T07_1, T07_3, T07_8, T07_9, T07_10, T07_Y1, T07_Y4, T08_1, T08_8, T08_12, T08_Y2, T08_Y3, T08_Y4, T09_1, T09_7, T09_9, T09_12, T09_Y1, T09_Y2, T09_Y3, T10_1, T10_9, T10_10, T10_12, T10_Y1, T10_Y2, T11_1, T11_9, T11_Y1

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
### ITA826 T01_Y1 · paylasim (taban ITA826_V06)
- Eski: seçim: sandık başında sırayla oy veren halk (ulusal egemenlik)
- Yeni: `ITA826_T01_Y1.png` istemi: A realistic 1920 election poster pasted on a stone wall in an Anatolian town. The poster shows a painted scene of townspeople — farmers, shopkeepers, a teacher, elderly men — queueing in front of a wooden ballot box in a town hall. The poster headline in bold modern Turkish letters reads "Ankara'daki Meclis için seçim" and below it the line "Her sancaktan beş temsilci". Some passers-by read the poster. Text rule: the…
- Kök değişti mi: evet (dil_surum 3)

### ITA826 T01_8 · kutu (taban ITA826_V08)
- Eski: Kavram haritası: merkez + dallar (n=6) — görseldeki yazı: Millî sınırlar | bölünmez | Kars, Ardahan, | Batum'da halk | oylaması | Batı Trakya'da halk | oylaması | Kapitülasyonlar kabul | edilmez | ? | Azınlık hakları | karşılıklılık esasına | göre | Misakımi
- Yeni: `ITA826_T01_08.png` istemi: A museum display case holding a large aged parchment document titled in bold modern Turkish letters "Misakımillî · 28 Ocak 1920", its body text illegible. Around it, six small brass plates are mounted in a ring, five engraved and one missing:
"Millî sınırlar bölünmez."
"Kars, Ardahan, Batum'da halk oylaması"
"Batı Trakya'da halk oylaması"
"Kapitülasyonlar kabul edilmez."
"Azınlık hakları karşılıklılık esasına göre"
T…
- Kök değişti mi: evet (dil_surum 3)

### ITA826 T04_9 · basit (taban ITA826_V24)
- Eski: Masada gazete, kitap, mektup; boş bant — görseldeki yazı: Hâkimiyet-i Milliye, Ankara, 1920 (temsilî)
- Yeni: `ITA826_T04_09.png` istemi: An archive table in a museum with one 1920 newspaper laid flat under a magnifying glass. The masthead in bold modern Turkish letters reads "HÂKİMİYET-İ MİLLİYE" and the date line "Ankara · 1920". Its main headline reads "Büyük Millet Meclisi açıldı". Next to the newspaper a museum label card is pinned, its text illegible. In the background, shelves with bound volumes and a small window to an Ankara street. Text rule:…
- Kök değişti mi: evet (dil_surum 3)
