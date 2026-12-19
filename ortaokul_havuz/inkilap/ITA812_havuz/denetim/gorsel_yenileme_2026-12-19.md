# ITA812 · Görsel yenileme denetimi (19.12.2026)

Kapsam: havuzdaki test (T..) ve yazılı (8_..._Yazili, _B, _C) setlerinin sorular.json dosyaları; eski/pilot/ornek hariç. Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md.

- Görselli soru: **100**
- Korunan: **42** (12 veri grafiği, 8 harita, 8 D/Y ağacı, 5 zaman şeridi, 3 eşleştirme tablosu, 3 tablo, 2 eşleştirme şeması, 1 ikonlu tablo)
- Yenilenecek: **58** — paylaşım 13, basit 2, kutu 43
- Çizilecek (gorsel_cizilecek): **0** — korunan veri grafikleri, tablolar, zaman şeritleri ve haritalar soruya özgü; yeni veri grafiği gerekmedi.
- Taban paylaşımı (paylasilan_tabanlar.json): bu kapsamda kayıt yok; ancak kodla çizilen bazı sahne resimleri birden çok soruda aynı çizimle kullanılmış (paylaşım sütunu).

Yenilenen soruların türleri: sahne 12, kavram haritası 7, öğrenci kartları 6, numaralı not kartı 6, olay kartları 5, Venn şeması 4, konuşma balonları 4, akış şeması 3, numaralı ifade kartı 3, belge 2, öğrenciler ve balonlar 2, karşılaştırma resmi 1, basamak şeması 1, iki panel sahne 1, venn şeması 1

Her yenilenen soruya `gorsel_bekleyen: <KOD>` eklendi; `gorsel` alanına dokunulmadı. İstemler: `/mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt`, toplu: `_relay/paket_21_inkilap_81.txt`.
Kökü yeni görsele göre değişen sorularda ("Görselde…" açılışı ya da "görseldeki kartlar" yerine somut ortam) `dil_surum: 3` yapıldı; şık sırası ve cevap değişmedi.

## Soru listesi

| Kod | Set / no | Tür | Karar |
|---|---|---|---|
| ITA812_YA_01 | 8_ITA812_Yazili #1 | sahne | YENİLE (paylaşım) |
| – | 8_ITA812_Yazili #2 | harita | KORU |
| – | 8_ITA812_Yazili #8 | yatay çubuk (zaman) grafiği | KORU |
| ITA812_YA_14 | 8_ITA812_Yazili #14 | sahne | YENİLE (paylaşım) |
| ITA812_YA_15 | 8_ITA812_Yazili #15 | kavram haritası | YENİLE (kutu) |
| ITA812_YB_01 | 8_ITA812_Yazili_B #1 | öğrenci kartları | YENİLE (kutu) |
| – | 8_ITA812_Yazili_B #2 | harita | KORU |
| – | 8_ITA812_Yazili_B #3 | sütun grafik | KORU |
| ITA812_YB_04 | 8_ITA812_Yazili_B #4 | Venn şeması | YENİLE (kutu) |
| ITA812_YB_05 | 8_ITA812_Yazili_B #5 | akış şeması | YENİLE (kutu) |
| – | 8_ITA812_Yazili_B #6 | harita | KORU |
| ITA812_YB_07 | 8_ITA812_Yazili_B #7 | numaralı not kartı | YENİLE (kutu) |
| ITA812_YB_08 | 8_ITA812_Yazili_B #8 | akış şeması | YENİLE (kutu) |
| ITA812_YB_09 | 8_ITA812_Yazili_B #9 | kavram haritası | YENİLE (kutu) |
| ITA812_YC_01 | 8_ITA812_Yazili_C #1 | öğrenci kartları | YENİLE (kutu) |
| – | 8_ITA812_Yazili_C #2 | zaman şeridi | KORU |
| – | 8_ITA812_Yazili_C #3 | sütun grafik | KORU |
| – | 8_ITA812_Yazili_C #4 | eşleştirme şeması | KORU |
| ITA812_YC_05 | 8_ITA812_Yazili_C #5 | Venn şeması | YENİLE (kutu) |
| – | 8_ITA812_Yazili_C #6 | daire grafik | KORU |
| ITA812_YC_07 | 8_ITA812_Yazili_C #7 | olay kartları | YENİLE (kutu) |
| ITA812_YC_08 | 8_ITA812_Yazili_C #8 | kavram haritası | YENİLE (kutu) |
| – | 8_ITA812_Yazili_C #9 | zaman şeridi | KORU |
| – | ITA812/T01 #1 | harita | KORU |
| ITA812_T01_02 | ITA812/T01 #2 | olay kartları | YENİLE (kutu) |
| ITA812_T01_03 | ITA812/T01 #3 | karşılaştırma resmi | YENİLE (paylaşım) |
| ITA812_T01_04 | ITA812/T01 #4 | konuşma balonları | YENİLE (kutu) |
| – | ITA812/T01 #5 | sütun grafiği | KORU |
| – | ITA812/T01 #7 | D/Y ağacı | KORU |
| ITA812_T01_08 | ITA812/T01 #8 | kavram haritası | YENİLE (kutu) |
| ITA812_T01_09 | ITA812/T01 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA812_T01_12 | ITA812/T01 #12 | belge | YENİLE (kutu) |
| – | ITA812/T01 #13 | zaman şeridi | KORU |
| ITA812_T02_01 | ITA812/T02 #1 | konuşma balonları | YENİLE (paylaşım) |
| ITA812_T02_02 | ITA812/T02 #2 | konuşma balonları | YENİLE (kutu) |
| – | ITA812/T02 #3 | ikonlu tablo | KORU |
| ITA812_T02_04 | ITA812/T02 #4 | Venn şeması | YENİLE (kutu) |
| – | ITA812/T02 #5 | zaman şeridi | KORU |
| ITA812_T02_06 | ITA812/T02 #6 | kavram haritası | YENİLE (kutu) |
| – | ITA812/T02 #7 | D/Y ağacı | KORU |
| – | ITA812/T02 #8 | daire grafiği | KORU |
| ITA812_T02_11 | ITA812/T02 #11 | olay kartları | YENİLE (kutu) |
| ITA812_T03_01 | ITA812/T03 #1 | basamak şeması | YENİLE (kutu) |
| ITA812_T03_04 | ITA812/T03 #4 | numaralı not kartı | YENİLE (kutu) |
| – | ITA812/T03 #5 | eşleştirme şeması | KORU |
| – | ITA812/T03 #8 | basamak grafiği | KORU |
| – | ITA812/T03 #9 | harita | KORU |
| – | ITA812/T03 #10 | D/Y ağacı | KORU |
| ITA812_T03_11 | ITA812/T03 #11 | konuşma balonları | YENİLE (kutu) |
| ITA812_T03_12 | ITA812/T03 #12 | kavram haritası | YENİLE (kutu) |
| ITA812_T03_13 | ITA812/T03 #13 | iki panel sahne | YENİLE (paylaşım) |
| ITA812_T03_14 | ITA812/T03 #14 | belge | YENİLE (kutu) |
| ITA812_T04_01 | ITA812/T04 #1 | sahne | YENİLE (paylaşım) |
| – | ITA812/T04 #2 | harita | KORU |
| ITA812_T04_03 | ITA812/T04 #3 | öğrenciler ve balonlar | YENİLE (kutu) |
| ITA812_T04_04 | ITA812/T04 #4 | sahne | YENİLE (paylaşım) |
| ITA812_T04_05 | ITA812/T04 #5 | sahne | YENİLE (paylaşım) |
| – | ITA812/T04 #7 | yatay çubuk (zaman) grafiği | KORU |
| – | ITA812/T04 #8 | eşleştirme tablosu | KORU |
| – | ITA812/T04 #10 | tablo | KORU |
| ITA812_T04_11 | ITA812/T04 #11 | sahne | YENİLE (basit) |
| – | ITA812/T04 #14 | D/Y ağacı | KORU |
| ITA812_T05_01 | ITA812/T05 #1 | sahne | YENİLE (basit) |
| ITA812_T05_02 | ITA812/T05 #2 | sahne | YENİLE (paylaşım) |
| ITA812_T05_03 | ITA812/T05 #3 | venn şeması | YENİLE (kutu) |
| ITA812_T05_04 | ITA812/T05 #4 | öğrenci kartları | YENİLE (kutu) |
| – | ITA812/T05 #5 | sütun grafiği | KORU |
| ITA812_T05_07 | ITA812/T05 #7 | öğrenciler ve balonlar | YENİLE (kutu) |
| ITA812_T05_08 | ITA812/T05 #8 | olay kartları | YENİLE (kutu) |
| – | ITA812/T05 #10 | D/Y ağacı | KORU |
| – | ITA812/T05 #11 | tablo | KORU |
| ITA812_T05_14 | ITA812/T05 #14 | numaralı ifade kartı | YENİLE (kutu) |
| ITA812_T06_01 | ITA812/T06 #1 | akış şeması | YENİLE (kutu) |
| – | ITA812/T06 #2 | zaman şeridi | KORU |
| – | ITA812/T06 #4 | sütun grafiği | KORU |
| ITA812_T06_05 | ITA812/T06 #5 | öğrenci kartları | YENİLE (kutu) |
| – | ITA812/T06 #7 | D/Y ağacı | KORU |
| – | ITA812/T06 #8 | eşleştirme tablosu | KORU |
| ITA812_T06_09 | ITA812/T06 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA812_T06_10 | ITA812/T06 #10 | olay kartları | YENİLE (kutu) |
| ITA812_T06_13 | ITA812/T06 #13 | sahne | YENİLE (paylaşım) |
| ITA812_T07_02 | ITA812/T07 #2 | numaralı ifade kartı | YENİLE (kutu) |
| ITA812_T07_03 | ITA812/T07 #3 | sahne | YENİLE (paylaşım) |
| – | ITA812/T07 #4 | daire grafiği | KORU |
| ITA812_T07_05 | ITA812/T07 #5 | öğrenci kartları | YENİLE (kutu) |
| ITA812_T07_07 | ITA812/T07 #7 | kavram haritası | YENİLE (kutu) |
| – | ITA812/T07 #8 | D/Y ağacı | KORU |
| – | ITA812/T07 #9 | tablo | KORU |
| – | ITA812/T07 #10 | harita | KORU |
| ITA812_T07_13 | ITA812/T07 #13 | sahne | YENİLE (paylaşım) |
| ITA812_T07_14 | ITA812/T07 #14 | numaralı ifade kartı | YENİLE (kutu) |
| – | ITA812/T08 #1 | harita | KORU |
| ITA812_T08_02 | ITA812/T08 #2 | sahne | YENİLE (paylaşım) |
| ITA812_T08_03 | ITA812/T08 #3 | öğrenci kartları | YENİLE (kutu) |
| – | ITA812/T08 #5 | sütun grafik | KORU |
| – | ITA812/T08 #6 | D/Y ağacı | KORU |
| ITA812_T08_08 | ITA812/T08 #8 | numaralı not kartı | YENİLE (kutu) |
| ITA812_T08_09 | ITA812/T08 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA812_T08_13 | ITA812/T08 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA812/T08 #14 | eşleştirme tablosu | KORU |

## Örnekler

**ITA812_T04_04** (sahne, paylaşım) — eski: İki katlı taş okul binası, önünde dönem üniformalı askerler.
> Aspect ratio 4:3 (landscape). A frame from a documentary: inside an Ottoman military middle school dormitory and courtyard around 1893, realistic historical illustration. On the left, a large wall clock shows 5:30 and boys in military uniform make their iron beds perfectly in a row; in the centre a duty officer reads a written daily schedule pinned on a board (only grey lines); on the right through an arched doorway cadets march in two straight lines to the classroom. Everything is orderly and symmetrical. No text, no readable letters.

**ITA812_T01_03** (karşılaştırma resmi, paylaşım) — eski: I eski usul mektep (rahle, minder) – II yeni usul okul (tahta, sıra).
> Aspect ratio 16:9 (landscape). Two equal panels side by side separated by a thin grey gap, Salonica around 1887, realistic historical illustration.
LEFT panel (old-style neighbourhood school, mahalle mektebi): a small room with carpets; about eight young boys sit cross-legged on floor cushions in front of low wooden reading stands (rahle), reciting aloud from books in unison; an elderly teacher with a white beard, turban and long robe sits on a cushion with a long pointer stick. No desks, no blackboard.
RIGHT panel (new-style school, Şemsi Efendi Mektebi): a bright classroom with rows of wooden desks with benches, a large black chalkboard on which simple syllables are written as lines, a wal…

**ITA812_T03_14** (belge, kutu) — eski: Eski kâğıt üzerinde hatıra metni.
> Aspect ratio 4:3 (landscape). A yellowed page from an old memoir collection, lying open on a wooden table next to a small sepia photograph of a boy in a military middle-school uniform. The page shows exactly this text, printed in an old-style serif typeface in modern Turkish letters: "Mahallemizde bir binbaşı vardı. Oğlu askerî rüştiyeye gidiyordu ve okulun üniformasını giyiyordu. Onu böyle gördükçe ben de aynı elbiseyi giymek istiyordum. Sokakta gördüğüm subaylar da bana örnek oluyordu. Askerî rüştiyeye girmek için annemden habersiz sınava girdim." The quoted passage is the only text; spell it exactly.

