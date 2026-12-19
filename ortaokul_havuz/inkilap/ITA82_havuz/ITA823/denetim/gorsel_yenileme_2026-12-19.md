# ITA823 · Görsel yenileme denetimi (19.12.2026)

Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md. Kapsam: setler/T01–T11 sorular.json (test + açık uçlu); ornek_v2 dışarıda.

## Sayılar
- Görselli soru: **127**
- Korunan: **43** (harita: 8, veri grafigi/tablo/agac: 32, D/Y agaci (yapi): 3)
- Yenilenen: **84** — paylaşım: 30, basit: 10, kutu: 44
  - Gemini istemi yazılan (`gorsel_bekleyen`): **66** → /mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt
  - Kodla çizilecek (`gorsel_cizilecek`): **18** (paylaşılan harita tabanı yerine soruya özgü harita: 13; zaman şeridi/tablo: 5)
- Kökü yeni görsele uyarlanan (dil_surum 3): 9 — ITA823_T01_4, ITA823_T02_9, ITA823_T03_10, ITA823_T04_9, ITA823_T05_8, ITA823_T06_Y2, ITA823_T07_8, ITA823_T08_Y1, ITA823_T11_Y2

## Karar notları
- Paylaşılan taban: listedeki ilk soru tabanı tuttu (yalnız haritalarda; kod çizimi sahneler basit/kutu olduğu için hiçbiri tutmadı), diğerleri yenilendi.
- Kod çizimi sahneler (ITA82x_V04–V07, V22–V29 vb.) clip-art düzeyinde ve çoğu kökteki bilgiyi bir banda/kutuya yazmaktan ibaret: paylaşılmasa da 'basit' sayılıp yenilendi.
- Şablon tabanlar (konuşma balonu, olay kartı, eşleştirme, kavram haritası, neden-sonuç, basamak, belge kâğıdı, telgraf, gazete, terazi) ve kod çizimi eşleştirme/kart/not/Venn şemaları 'kutu' sayıldı. Belgeler gerçekçi arşiv nesnesi (telgraf, gazete, mektup), görüş balonları sınıf tahtası/forum/yapışkan not sahnesi olarak yeniden tasarlandı; çözüm için gereken metin görselde tırnak içinde aynen yazılı.
- Korunanlar: kodla çizilmiş sütun/çizgi/daire grafikleri ve tablolar, D/Y ağaçları (yapı taşıyan şema), paylaşılmayan ya da paylaşımı tutan haritalar.
- Paylaşılan harita ve şablon zaman şeridi/tablo yenilemeleri Gemini'ye yazılmadı: sorunun cevabı noktaların/yılların tam yerine bağlı, `gorsel_cizilecek` alanına soruya özgü tarif yazıldı.
- İstemlerde STİL EKİ'nin 'yazı yok' kuralına karşı satır: 'TEXT EXCEPTION … quoted Turkish texts must appear exactly'. Cevabı ele veren yazı konmadı (ör. tarih/yer adı soran açık uçlularda takvim/etiket yok).

## Örnekler
### ITA823 T04_3 · basit (taban ITA823_V06)
- Eski: protesto mitingi: kalabalık, boş pankartlar, bayraklar — üst yazı: İZMİR TÜRK'TÜR, TÜRK | KALACAK! | İŞGALİ PROTESTO EDİYORUZ
- Yeni: `ITA823_T04_03.png` istemi: A large realistic documentary-style photograph in a photo archive: a huge protest rally in Istanbul's Sultanahmet square in May 1919, tens of thousands of people — men in fezzes and coats, women in black çarşaf, students — under the minarets of the Blue Mosque; black mourning cloth hangs from a speaker's platform; the crowd holds large cloth banners with clearly legible slogans: "İZMİR TÜRK'TÜR, T…

### ITA823 T06_1 · paylasim (taban ITA823_V01)
- Eski: Limni'de koy, demirli zırhlı gemi, sandal (imza gemisi; yazısız)
- Yeni: `ITA823_T06_01.png` istemi: An oil painting in a gallery with its frame and a small museum label card below it. The painting: the bay of Mudros on the island of Lemnos on 30 October 1918, a large British battleship at anchor, a smaller Ottoman steamship nearby; a boat carries a small delegation in Ottoman naval officers' uniforms (dark naval coats with gold cuff stripes, naval caps — clearly navy, not army) toward the battle…

### ITA823 T03_6 · kutu (taban ITA823_V31)
- Eski: Zaman şeridi 6 — üst yazı: Ekim 1918 · | Yıldırım Orduları | Grubu Komutanı | oldu | Kasım 1918 · | İskenderun için | telgraf çekti | Kasım 1918 · 
- Yeni (çizilecek): Zaman şeridi (kodla, aylarla orantılı eksen Ekim 1918–Haziran 1919): "Ekim 1918 · Yıldırım Orduları Grubu Komutanı oldu" – "Kasım 1918 · İskenderun için telgraf çekti" – "Kasım 1918 · Yıldırım Orduları Grubu kaldırıldı" – kesikli boş kutu "?" – "Nisan 1919 · Dokuzuncu Ordu Müfettişi oldu" – "Mayıs 1919 · Samsun'a çıktı"; başlık "Mustafa Kemal, Ekim 1918 – Mayıs 1919". V31 şablonundan farklı.

