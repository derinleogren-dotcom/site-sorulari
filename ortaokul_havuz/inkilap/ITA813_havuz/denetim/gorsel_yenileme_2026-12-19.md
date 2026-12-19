# ITA813 · Görsel yenileme denetimi (19.12.2026)

Kapsam: havuzdaki test (T..) ve yazılı (8_..._Yazili, _B, _C) setlerinin sorular.json dosyaları; eski/pilot/ornek hariç. Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md.

- Görselli soru: **105**
- Korunan: **44** (11 veri grafiği, 8 harita, 8 D/Y ağacı, 6 eşleştirme tablosu, 5 zaman şeridi, 3 eşleştirme şeması, 3 tablo)
- Yenilenecek: **61** — paylaşım 9, basit 2, kutu 50
- Çizilecek (gorsel_cizilecek): **0** — korunan veri grafikleri, tablolar, zaman şeritleri ve haritalar soruya özgü; yeni veri grafiği gerekmedi.
- Taban paylaşımı (paylasilan_tabanlar.json): bu kapsamda kayıt yok; ancak kodla çizilen bazı sahne resimleri birden çok soruda aynı çizimle kullanılmış (paylaşım sütunu).

Yenilenen soruların türleri: numaralı not kartı 11, sahne 11, öğrenci kartları 8, kavram haritası 7, Venn şeması 6, olay kartları 5, öğrenciler ve balonlar 4, akış şeması 3, belge 3, numaralı liste 1, kitap kapakları 1, numaralı kartlar 1

Her yenilenen soruya `gorsel_bekleyen: <KOD>` eklendi; `gorsel` alanına dokunulmadı. İstemler: `/mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt`, toplu: `_relay/paket_21_inkilap_81.txt`.
Kökü yeni görsele göre değişen sorularda ("Görselde…" açılışı ya da "görseldeki kartlar" yerine somut ortam) `dil_surum: 3` yapıldı; şık sırası ve cevap değişmedi.

## Soru listesi

| Kod | Set / no | Tür | Karar |
|---|---|---|---|
| – | 8_ITA813_Yazili #1 | eşleştirme şeması | KORU |
| – | 8_ITA813_Yazili #2 | zaman şeridi | KORU |
| – | 8_ITA813_Yazili #3 | harita | KORU |
| – | 8_ITA813_Yazili #4 | sütun grafik | KORU |
| ITA813_YA_05 | 8_ITA813_Yazili #5 | öğrenci kartları | YENİLE (kutu) |
| ITA813_YA_06 | 8_ITA813_Yazili #6 | Venn şeması | YENİLE (kutu) |
| ITA813_YA_07 | 8_ITA813_Yazili #7 | kavram haritası | YENİLE (kutu) |
| ITA813_YA_08 | 8_ITA813_Yazili #8 | akış şeması | YENİLE (kutu) |
| ITA813_YA_09 | 8_ITA813_Yazili #9 | numaralı not kartı | YENİLE (kutu) |
| – | 8_ITA813_Yazili_B #1 | eşleştirme şeması | KORU |
| – | 8_ITA813_Yazili_B #2 | sütun grafik | KORU |
| ITA813_YB_03 | 8_ITA813_Yazili_B #3 | kavram haritası | YENİLE (kutu) |
| ITA813_YB_04 | 8_ITA813_Yazili_B #4 | numaralı not kartı | YENİLE (kutu) |
| ITA813_YB_05 | 8_ITA813_Yazili_B #5 | Venn şeması | YENİLE (kutu) |
| ITA813_YB_06 | 8_ITA813_Yazili_B #6 | akış şeması | YENİLE (kutu) |
| – | 8_ITA813_Yazili_B #7 | harita | KORU |
| ITA813_YB_08 | 8_ITA813_Yazili_B #8 | öğrenci kartları | YENİLE (kutu) |
| ITA813_YB_09 | 8_ITA813_Yazili_B #9 | olay kartları | YENİLE (kutu) |
| – | 8_ITA813_Yazili_C #1 | eşleştirme şeması | KORU |
| ITA813_YC_02 | 8_ITA813_Yazili_C #2 | numaralı liste | YENİLE (kutu) |
| – | 8_ITA813_Yazili_C #3 | yatay çubuk grafik | KORU |
| ITA813_YC_04 | 8_ITA813_Yazili_C #4 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| ITA813_YC_05 | 8_ITA813_Yazili_C #5 | Venn şeması | YENİLE (kutu) |
| – | 8_ITA813_Yazili_C #6 | zaman şeridi | KORU |
| ITA813_YC_07 | 8_ITA813_Yazili_C #7 | akış şeması | YENİLE (kutu) |
| ITA813_YC_08 | 8_ITA813_Yazili_C #8 | kavram haritası | YENİLE (kutu) |
| ITA813_YC_09 | 8_ITA813_Yazili_C #9 | numaralı not kartı | YENİLE (kutu) |
| ITA813_T01_01 | ITA813/T01 #1 | sahne | YENİLE (paylaşım) |
| ITA813_T01_02 | ITA813/T01 #2 | kitap kapakları | YENİLE (kutu) · kök güncellendi |
| – | ITA813/T01 #3 | harita | KORU |
| – | ITA813/T01 #4 | yatay çubuk (zaman) grafiği | KORU |
| ITA813_T01_05 | ITA813/T01 #5 | sahne | YENİLE (paylaşım) |
| – | ITA813/T01 #6 | harita | KORU |
| ITA813_T01_07 | ITA813/T01 #7 | sahne | YENİLE (basit) · kök güncellendi |
| ITA813_T01_08 | ITA813/T01 #8 | öğrenciler ve balonlar | YENİLE (kutu) |
| ITA813_T01_09 | ITA813/T01 #9 | olay kartları | YENİLE (kutu) |
| – | ITA813/T01 #10 | D/Y ağacı | KORU |
| ITA813_T01_12 | ITA813/T01 #12 | belge | YENİLE (kutu) |
| ITA813_T02_01 | ITA813/T02 #1 | sahne | YENİLE (paylaşım) |
| – | ITA813/T02 #2 | tablo | KORU |
| ITA813_T02_03 | ITA813/T02 #3 | sahne | YENİLE (paylaşım) |
| ITA813_T02_04 | ITA813/T02 #4 | öğrenciler ve balonlar | YENİLE (kutu) |
| – | ITA813/T02 #5 | zaman şeridi | KORU |
| ITA813_T02_06 | ITA813/T02 #6 | kavram haritası | YENİLE (kutu) |
| – | ITA813/T02 #7 | eşleştirme tablosu | KORU |
| – | ITA813/T02 #8 | sütun grafiği | KORU |
| – | ITA813/T02 #9 | D/Y ağacı | KORU |
| ITA813_T02_12 | ITA813/T02 #12 | numaralı not kartı | YENİLE (kutu) |
| ITA813_T03_01 | ITA813/T03 #1 | olay kartları | YENİLE (kutu) |
| – | ITA813/T03 #2 | D/Y ağacı | KORU |
| – | ITA813/T03 #3 | eşleştirme tablosu | KORU |
| – | ITA813/T03 #4 | sütun grafiği | KORU |
| – | ITA813/T03 #5 | harita | KORU |
| ITA813_T03_06 | ITA813/T03 #6 | öğrenciler ve balonlar | YENİLE (kutu) |
| – | ITA813/T03 #9 | harita | KORU |
| ITA813_T03_10 | ITA813/T03 #10 | sahne | YENİLE (paylaşım) · kök güncellendi |
| ITA813_T03_14 | ITA813/T03 #14 | numaralı not kartı | YENİLE (kutu) |
| ITA813_T04_01 | ITA813/T04 #1 | sahne | YENİLE (basit) · kök güncellendi |
| – | ITA813/T04 #2 | D/Y ağacı | KORU |
| ITA813_T04_03 | ITA813/T04 #3 | öğrenciler ve balonlar | YENİLE (kutu) |
| – | ITA813/T04 #4 | sütun grafiği | KORU |
| ITA813_T04_05 | ITA813/T04 #5 | numaralı kartlar | YENİLE (kutu) |
| – | ITA813/T04 #6 | zaman şeridi | KORU |
| ITA813_T04_09 | ITA813/T04 #9 | sahne | YENİLE (paylaşım) |
| ITA813_T04_11 | ITA813/T04 #11 | numaralı not kartı | YENİLE (kutu) |
| ITA813_T04_12 | ITA813/T04 #12 | numaralı not kartı | YENİLE (kutu) |
| – | ITA813/T04 #13 | tablo | KORU |
| – | ITA813/T05 #1 | tablo | KORU |
| ITA813_T05_02 | ITA813/T05 #2 | belge | YENİLE (kutu) · kök güncellendi |
| ITA813_T05_03 | ITA813/T05 #3 | olay kartları | YENİLE (kutu) |
| ITA813_T05_04 | ITA813/T05 #4 | sahne | YENİLE (paylaşım) · kök güncellendi |
| – | ITA813/T05 #5 | çizgi grafiği | KORU |
| ITA813_T05_06 | ITA813/T05 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA813/T05 #8 | D/Y ağacı | KORU |
| – | ITA813/T05 #9 | eşleştirme tablosu | KORU |
| ITA813_T05_11 | ITA813/T05 #11 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| ITA813_T05_13 | ITA813/T05 #13 | numaralı not kartı | YENİLE (kutu) |
| ITA813_T05_14 | ITA813/T05 #14 | kavram haritası | YENİLE (kutu) |
| – | ITA813/T06 #1 | eşleştirme tablosu | KORU |
| ITA813_T06_02 | ITA813/T06 #2 | sahne | YENİLE (paylaşım) · kök güncellendi |
| – | ITA813/T06 #3 | zaman şeridi | KORU |
| – | ITA813/T06 #5 | zaman çubuğu grafiği | KORU |
| ITA813_T06_06 | ITA813/T06 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA813/T06 #8 | D/Y ağacı | KORU |
| ITA813_T06_09 | ITA813/T06 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA813_T06_13 | ITA813/T06 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA813/T06 #14 | harita | KORU |
| ITA813_T07_01 | ITA813/T07 #1 | olay kartları | YENİLE (kutu) |
| ITA813_T07_02 | ITA813/T07 #2 | sahne | YENİLE (paylaşım) · kök güncellendi |
| ITA813_T07_03 | ITA813/T07 #3 | kavram haritası | YENİLE (kutu) |
| – | ITA813/T07 #5 | yatay çubuk grafik | KORU |
| ITA813_T07_06 | ITA813/T07 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA813/T07 #8 | D/Y ağacı | KORU |
| ITA813_T07_09 | ITA813/T07 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA813_T07_13 | ITA813/T07 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA813/T07 #14 | eşleştirme tablosu | KORU |
| – | ITA813/T08 #1 | harita | KORU |
| ITA813_T08_02 | ITA813/T08 #2 | belge | YENİLE (kutu) · kök güncellendi |
| ITA813_T08_03 | ITA813/T08 #3 | kavram haritası | YENİLE (kutu) |
| – | ITA813/T08 #5 | sütun grafiği | KORU |
| ITA813_T08_06 | ITA813/T08 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA813/T08 #8 | D/Y ağacı | KORU |
| ITA813_T08_09 | ITA813/T08 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA813_T08_13 | ITA813/T08 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA813/T08 #14 | eşleştirme tablosu | KORU |

## Örnekler

**ITA813_T01_07** (sahne, basit) — eski: Sınıfta tahtada Fransızca yazılar, tahtayı gösteren öğretmen, sıralar.
> Aspect ratio 4:3 (landscape). A children's book illustration, realistic style: a French lesson at the Monastir military high school around 1897. A teacher in a frock coat stands at the blackboard on which is written in chalk "Liberté · Égalité · Fraternité" and "Leçon 1"; cadets in uniform sit at wooden desks with French grammar books; one fair-haired cadet in the front row repeats the words carefully. On the teacher's desk lie a few old leather-bound French books with plain spines. The quoted chalk words are the only text.

**ITA813_T05_06** (öğrenci kartları, kutu) — eski: Üç öğrenci yorumu.
> Aspect ratio 4:3 (landscape). For an 8th-grade Turkish history (T.C. İnkılap Tarihi) test. Setting: a cork notice board in a Turkish middle-school corridor; the content is on separate paper cards fixed with coloured pushpins. 3 paper cards are pinned in one row, from left to right; each card has a small realistic photo-style portrait of a Turkish 8th-grade student at the top, the student's name under the photo, and the student's sentence below: card 1: name "Elif", sentence "Milliyetçilik fikri, Osmanlı'daki farklı milletlerin bağımsızlık istemesine yol açtı."; card 2: name "Can", sentence "Özgürlük ve eşitlik fikirleri, Osmanlı'daki meşrutiyet hareketlerini etkiledi."; card 3: name "Defne",…

**ITA813_T08_02** (belge, kutu) — eski: Eski kâğıt üzerinde bildirgeden iki madde.
> Aspect ratio 4:3 (landscape). An 18th-century French parchment poster displayed in a museum frame, decorated with a simple engraved border and a small engraving of the Bastille at the top. Under it, written in Turkish translation in an elegant serif typeface: title "İnsan ve Yurttaş Hakları Bildirgesi'nden (1789)", then "Madde 1: İnsanlar, haklar bakımından özgür ve eşit doğarlar ve öyle yaşarlar." and "Madde 3: Egemenliğin temeli esas olarak ulusa dayanır." These quoted lines are the only text; spell them exactly.

