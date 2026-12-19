# ITA811 · Görsel yenileme denetimi (19.12.2026)

Kapsam: havuzdaki test (T..) ve yazılı (8_..._Yazili, _B, _C) setlerinin sorular.json dosyaları; eski/pilot/ornek hariç. Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md.

- Görselli soru: **101**
- Korunan: **45** (14 veri grafiği, 8 harita, 5 zaman şeridi, 5 resim, 4 eşleştirme şeması, 3 dallanmış ağaç, 3 D/Y ağacı, 2 tarihî harita, 1 iki panelli resim)
- Yenilenecek: **56** — paylaşım 0, basit 0, kutu 56
- Çizilecek (gorsel_cizilecek): **0** — korunan veri grafikleri, tablolar, zaman şeritleri ve haritalar soruya özgü; yeni veri grafiği gerekmedi.
- Taban paylaşımı (paylasilan_tabanlar.json): bu kapsamda kayıt yok; ancak kodla çizilen bazı sahne resimleri birden çok soruda aynı çizimle kullanılmış (paylaşım sütunu).

Yenilenen soruların türleri: numaralı not kartı 12, kavram haritası 8, olay kartları 8, akış şeması 7, Venn şeması 5, öğrenci kartları 5, görüş kartları 5, küme şeması 2, konuşma balonu 1, şema 1, numaralı kavram kartları 1, gazete manşetleri 1

Her yenilenen soruya `gorsel_bekleyen: <KOD>` eklendi; `gorsel` alanına dokunulmadı. İstemler: `/mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt`, toplu: `_relay/paket_21_inkilap_81.txt`.
Kökü yeni görsele göre değişen sorularda ("Görselde…" açılışı ya da "görseldeki kartlar" yerine somut ortam) `dil_surum: 3` yapıldı; şık sırası ve cevap değişmedi.

## Soru listesi

| Kod | Set / no | Tür | Karar |
|---|---|---|---|
| – | 8_ITA811_Yazili #6 | harita | KORU |
| – | 8_ITA811_Yazili #8 | zaman şeridi | KORU |
| ITA811_YA_12 | 8_ITA811_Yazili #12 | konuşma balonu | YENİLE (kutu) |
| – | 8_ITA811_Yazili_B #1 | harita | KORU |
| – | 8_ITA811_Yazili_B #2 | zaman şeridi | KORU |
| – | 8_ITA811_Yazili_B #3 | sütun grafik | KORU |
| ITA811_YB_04 | 8_ITA811_Yazili_B #4 | Venn şeması | YENİLE (kutu) |
| ITA811_YB_05 | 8_ITA811_Yazili_B #5 | öğrenci kartları | YENİLE (kutu) |
| – | 8_ITA811_Yazili_B #6 | eşleştirme şeması | KORU |
| – | 8_ITA811_Yazili_B #7 | sütun grafik | KORU |
| ITA811_YB_08 | 8_ITA811_Yazili_B #8 | akış şeması | YENİLE (kutu) |
| ITA811_YB_09 | 8_ITA811_Yazili_B #9 | numaralı not kartı | YENİLE (kutu) |
| – | 8_ITA811_Yazili_C #1 | harita | KORU |
| – | 8_ITA811_Yazili_C #2 | sütun grafik | KORU |
| ITA811_YC_03 | 8_ITA811_Yazili_C #3 | öğrenci kartları | YENİLE (kutu) |
| – | 8_ITA811_Yazili_C #4 | zaman şeridi | KORU |
| ITA811_YC_05 | 8_ITA811_Yazili_C #5 | Venn şeması | YENİLE (kutu) |
| – | 8_ITA811_Yazili_C #6 | harita | KORU |
| ITA811_YC_07 | 8_ITA811_Yazili_C #7 | akış şeması | YENİLE (kutu) |
| – | 8_ITA811_Yazili_C #8 | sütun grafik | KORU |
| ITA811_YC_09 | 8_ITA811_Yazili_C #9 | kavram haritası | YENİLE (kutu) |
| ITA811_T02_01 | setler/T02 #1 | akış şeması | YENİLE (kutu) |
| – | setler/T02 #2 | çizgi grafiği | KORU |
| – | setler/T02 #5 | tarihî harita | KORU |
| – | setler/T02 #6 | dallanmış ağaç | KORU |
| ITA811_T02_07 | setler/T02 #7 | görüş kartları | YENİLE (kutu) |
| ITA811_T02_08 | setler/T02 #8 | kavram haritası | YENİLE (kutu) |
| – | setler/T02 #10 | iki panelli resim | KORU |
| ITA811_T02_11 | setler/T02 #11 | akış şeması | YENİLE (kutu) |
| ITA811_T03_01 | setler/T03 #1 | olay kartları | YENİLE (kutu) |
| – | setler/T03 #2 | sütun grafiği | KORU |
| ITA811_T03_03 | setler/T03 #3 | kavram haritası | YENİLE (kutu) |
| – | setler/T03 #6 | tarihî harita | KORU |
| ITA811_T03_07 | setler/T03 #7 | görüş kartları | YENİLE (kutu) |
| ITA811_T03_08 | setler/T03 #8 | akış şeması | YENİLE (kutu) |
| – | setler/T03 #10 | resim | KORU |
| ITA811_T03_11 | setler/T03 #11 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T03_12 | setler/T03 #12 | şema | YENİLE (kutu) |
| ITA811_T04_01 | setler/T04 #1 | küme şeması | YENİLE (kutu) |
| – | setler/T04 #2 | sütun grafiği | KORU |
| ITA811_T04_03 | setler/T04 #3 | görüş kartları | YENİLE (kutu) |
| – | setler/T04 #5 | zaman şeridi | KORU |
| ITA811_T04_06 | setler/T04 #6 | akış şeması | YENİLE (kutu) |
| ITA811_T04_07 | setler/T04 #7 | numaralı not kartı | YENİLE (kutu) |
| – | setler/T04 #8 | resim | KORU |
| – | setler/T04 #12 | daire grafiği | KORU |
| ITA811_T04_13 | setler/T04 #13 | olay kartları | YENİLE (kutu) |
| – | setler/T05 #1 | dallanmış ağaç | KORU |
| ITA811_T05_03 | setler/T05 #3 | görüş kartları | YENİLE (kutu) |
| – | setler/T05 #4 | sütun grafiği | KORU |
| ITA811_T05_06 | setler/T05 #6 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T05_07 | setler/T05 #7 | olay kartları | YENİLE (kutu) |
| ITA811_T05_08 | setler/T05 #8 | kavram haritası | YENİLE (kutu) |
| – | setler/T05 #10 | resim | KORU |
| – | setler/T05 #13 | eşleştirme şeması | KORU |
| – | setler/T06 #1 | eşleştirme şeması | KORU |
| – | setler/T06 #2 | çizgi grafiği | KORU |
| ITA811_T06_04 | setler/T06 #4 | olay kartları | YENİLE (kutu) |
| ITA811_T06_06 | setler/T06 #6 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T06_07 | setler/T06 #7 | görüş kartları | YENİLE (kutu) |
| ITA811_T06_08 | setler/T06 #8 | küme şeması | YENİLE (kutu) |
| – | setler/T06 #9 | resim | KORU |
| – | setler/T06 #12 | zaman şeridi | KORU |
| ITA811_T07_01 | setler/T07 #1 | kavram haritası | YENİLE (kutu) |
| – | setler/T07 #2 | eşleştirme şeması | KORU |
| – | setler/T07 #3 | çizgi grafiği | KORU |
| – | setler/T07 #5 | dallanmış ağaç | KORU |
| ITA811_T07_07 | setler/T07 #7 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T07_09 | setler/T07 #9 | olay kartları | YENİLE (kutu) |
| ITA811_T07_10 | setler/T07 #10 | akış şeması | YENİLE (kutu) |
| – | setler/T07 #13 | resim | KORU |
| – | setler/T08 #1 | harita | KORU |
| – | setler/T08 #2 | harita | KORU |
| ITA811_T08_03 | setler/T08 #3 | olay kartları | YENİLE (kutu) |
| ITA811_T08_04 | setler/T08 #4 | kavram haritası | YENİLE (kutu) |
| – | setler/T08 #6 | sütun grafik | KORU |
| ITA811_T08_07 | setler/T08 #7 | öğrenci kartları | YENİLE (kutu) |
| – | setler/T08 #9 | D/Y ağacı | KORU |
| ITA811_T08_10 | setler/T08 #10 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T08_11 | setler/T08 #11 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T08_15 | setler/T08 #15 | Venn şeması | YENİLE (kutu) |
| – | setler/T09 #1 | harita | KORU |
| ITA811_T09_03 | setler/T09 #3 | olay kartları | YENİLE (kutu) |
| ITA811_T09_04 | setler/T09 #4 | kavram haritası | YENİLE (kutu) |
| – | setler/T09 #6 | sütun grafik | KORU |
| ITA811_T09_07 | setler/T09 #7 | öğrenci kartları | YENİLE (kutu) |
| – | setler/T09 #9 | D/Y ağacı | KORU |
| ITA811_T09_10 | setler/T09 #10 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T09_11 | setler/T09 #11 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T09_13 | setler/T09 #13 | numaralı kavram kartları | YENİLE (kutu) |
| ITA811_T09_15 | setler/T09 #15 | Venn şeması | YENİLE (kutu) |
| – | setler/T10 #1 | harita | KORU |
| ITA811_T10_03 | setler/T10 #3 | olay kartları | YENİLE (kutu) |
| ITA811_T10_04 | setler/T10 #4 | kavram haritası | YENİLE (kutu) |
| – | setler/T10 #6 | çizgi grafik | KORU |
| ITA811_T10_07 | setler/T10 #7 | öğrenci kartları | YENİLE (kutu) |
| – | setler/T10 #9 | D/Y ağacı | KORU |
| ITA811_T10_10 | setler/T10 #10 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T10_11 | setler/T10 #11 | numaralı not kartı | YENİLE (kutu) |
| ITA811_T10_13 | setler/T10 #13 | gazete manşetleri | YENİLE (kutu) |
| ITA811_T10_15 | setler/T10 #15 | Venn şeması | YENİLE (kutu) |

## Örnekler

**ITA811_T08_15** (Venn şeması, kutu) — eski: İki küme, ortak alan '?'.
> Aspect ratio 4:3 (landscape). For an 8th-grade Turkish history (T.C. İnkılap Tarihi) test. Setting: a dark green chalkboard in a present-day Turkish middle-school history classroom, written neatly in large white chalk letters, with coloured chalk for frames and arrows; the edge of the teacher's desk with a box of chalk in the foreground. On it, a large comparison diagram of two overlapping circles (a Venn diagram) drawn by hand. Above the left circle the heading "I. Meşrutiyet"; above the right circle the heading "II. Meşrutiyet". Inside the left-only part: "1876" / "93 Harbi bahanesiyle meclis kapatıldı" (each on its own line). Inside the right-only part: "1908" / "İttihat ve Terakki etkili…

**ITA811_T03_12** (şema, kutu) — eski: İki başlık kutusu, numaralı dört etki.
> Aspect ratio 4:3 (landscape). For an 8th-grade Turkish history test. Setting: a dark green chalkboard in a present-day Turkish middle-school history classroom, written neatly in large white chalk letters. At the top of the board two framed headings side by side with an empty column under each: left heading "Fransız İhtilali" (with a small taped-on sepia picture of crowds storming the Bastille, no text) and right heading "Sanayi İnkılabı" (with a small taped-on sepia picture of a 19th-century factory with smoking chimneys, no text). Below them, across the full width, the title "Osmanlı Devleti'ne etkileri" and four numbered lines: "1. Azınlıklar bağımsızlık için ayaklandı.", "2. El tezgâhları…

**ITA811_T10_13** (gazete manşetleri, kutu) — eski: Dört temsilî gazete kutusu.
> Aspect ratio 4:3 (landscape). For an 8th-grade Turkish history (T.C. İnkılap Tarihi) test. Setting: four old late-Ottoman era newspaper front pages (printed in modern Turkish Latin letters for the test) laid side by side on a wooden table, yellowed paper, each with a dark masthead band and a large headline; body columns only as grey lines. Mastheads and headlines exactly: masthead "GAZETE I" with headline "Kırım'da müttefik ordular Sivastopol önünde!"; masthead "GAZETE II" with headline "Kanun-ı Esasi ilan edildi, ilk meclis toplanıyor!"; masthead "GAZETE III" with headline "Hürriyet ilan edildi, Meclis yeniden açılıyor!"; masthead "GAZETE IV" with headline "Trablusgarp'a İtalyan çıkarması!"…

