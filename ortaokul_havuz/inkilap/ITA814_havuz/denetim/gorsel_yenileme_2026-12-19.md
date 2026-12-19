# ITA814 · Görsel yenileme denetimi (19.12.2026)

Kapsam: havuzdaki test (T..) ve yazılı (8_..._Yazili, _B, _C) setlerinin sorular.json dosyaları; eski/pilot/ornek hariç. Kural: _gorsel_onarim/GORSEL_YENILEME_BRIEFI.md.

- Görselli soru: **146**
- Korunan: **67** (15 harita, 14 veri grafiği, 14 D/Y ağacı, 13 eşleştirme tablosu, 6 zaman şeridi, 3 eşleştirme şeması, 2 yatay zaman çubukları)
- Yenilenecek: **79** — paylaşım 8, basit 0, kutu 71
- Çizilecek (gorsel_cizilecek): **0** — korunan veri grafikleri, tablolar, zaman şeritleri ve haritalar soruya özgü; yeni veri grafiği gerekmedi.
- Taban paylaşımı (paylasilan_tabanlar.json): bu kapsamda kayıt yok; ancak kodla çizilen bazı sahne resimleri birden çok soruda aynı çizimle kullanılmış (paylaşım sütunu).

Yenilenen soruların türleri: öğrenci kartları 16, Venn şeması 16, numaralı not kartı 13, kavram haritası 8, olay kartları 8, sahne 8, numaralı liste 3, belge 3, akış şeması 2, basamak şeması 1, numaralı kaynak kartı 1

Her yenilenen soruya `gorsel_bekleyen: <KOD>` eklendi; `gorsel` alanına dokunulmadı. İstemler: `/mnt/project-files/gemini_kuyruk/inkilap/<KOD>.txt`, toplu: `_relay/paket_21_inkilap_81.txt`.
Kökü yeni görsele göre değişen sorularda ("Görselde…" açılışı ya da "görseldeki kartlar" yerine somut ortam) `dil_surum: 3` yapıldı; şık sırası ve cevap değişmedi.

## Soru listesi

| Kod | Set / no | Tür | Karar |
|---|---|---|---|
| ITA814_YA_01 | 8_ITA814_Yazili #1 | kavram haritası | YENİLE (kutu) |
| – | 8_ITA814_Yazili #2 | harita | KORU |
| – | 8_ITA814_Yazili #3 | basamak grafik | KORU |
| ITA814_YA_04 | 8_ITA814_Yazili #4 | öğrenci kartları | YENİLE (kutu) |
| ITA814_YA_05 | 8_ITA814_Yazili #5 | akış şeması | YENİLE (kutu) |
| ITA814_YA_06 | 8_ITA814_Yazili #6 | numaralı liste | YENİLE (kutu) |
| ITA814_YA_07 | 8_ITA814_Yazili #7 | Venn şeması | YENİLE (kutu) |
| ITA814_YA_08 | 8_ITA814_Yazili #8 | kavram haritası | YENİLE (kutu) |
| – | 8_ITA814_Yazili #9 | zaman şeridi | KORU |
| – | 8_ITA814_Yazili #13 | eşleştirme şeması | KORU |
| ITA814_YB_01 | 8_ITA814_Yazili_B #1 | numaralı liste | YENİLE (kutu) |
| ITA814_YB_02 | 8_ITA814_Yazili_B #2 | akış şeması | YENİLE (kutu) |
| ITA814_YB_03 | 8_ITA814_Yazili_B #3 | öğrenci kartları | YENİLE (kutu) |
| – | 8_ITA814_Yazili_B #4 | yatay çubuk grafik | KORU |
| ITA814_YB_05 | 8_ITA814_Yazili_B #5 | Venn şeması | YENİLE (kutu) |
| ITA814_YB_06 | 8_ITA814_Yazili_B #6 | kavram haritası | YENİLE (kutu) |
| – | 8_ITA814_Yazili_B #7 | eşleştirme şeması | KORU |
| – | 8_ITA814_Yazili_B #8 | zaman şeridi | KORU |
| – | 8_ITA814_Yazili_B #9 | harita | KORU |
| ITA814_YB_10 | 8_ITA814_Yazili_B #10 | olay kartları | YENİLE (kutu) |
| – | 8_ITA814_Yazili_C #1 | D/Y ağacı | KORU |
| – | 8_ITA814_Yazili_C #2 | harita | KORU |
| – | 8_ITA814_Yazili_C #3 | daire grafik | KORU |
| ITA814_YC_04 | 8_ITA814_Yazili_C #4 | Venn şeması | YENİLE (kutu) |
| ITA814_YC_05 | 8_ITA814_Yazili_C #5 | öğrenci kartları | YENİLE (kutu) |
| – | 8_ITA814_Yazili_C #6 | zaman şeridi | KORU |
| – | 8_ITA814_Yazili_C #7 | eşleştirme şeması | KORU |
| ITA814_YC_08 | 8_ITA814_Yazili_C #8 | kavram haritası | YENİLE (kutu) |
| ITA814_YC_09 | 8_ITA814_Yazili_C #9 | numaralı liste | YENİLE (kutu) |
| – | ITA814/T01 #1 | harita | KORU |
| ITA814_T01_02 | ITA814/T01 #2 | sahne | YENİLE (paylaşım) · kök güncellendi |
| ITA814_T01_03 | ITA814/T01 #3 | olay kartları | YENİLE (kutu) |
| – | ITA814/T01 #5 | basamak grafiği | KORU |
| ITA814_T01_06 | ITA814/T01 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T01 #8 | D/Y ağacı | KORU |
| ITA814_T01_09 | ITA814/T01 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T01_13 | ITA814/T01 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T01 #14 | eşleştirme tablosu | KORU |
| ITA814_T02_01 | ITA814/T02 #1 | sahne | YENİLE (paylaşım) |
| ITA814_T02_02 | ITA814/T02 #2 | belge | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T02 #3 | zaman şeridi | KORU |
| – | ITA814/T02 #5 | yatay çubuk grafik | KORU |
| ITA814_T02_06 | ITA814/T02 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T02 #8 | D/Y ağacı | KORU |
| ITA814_T02_09 | ITA814/T02 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T02_13 | ITA814/T02 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T02 #14 | eşleştirme tablosu | KORU |
| – | ITA814/T03 #1 | harita | KORU |
| ITA814_T03_02 | ITA814/T03 #2 | sahne | YENİLE (paylaşım) · kök güncellendi |
| ITA814_T03_03 | ITA814/T03 #3 | olay kartları | YENİLE (kutu) |
| – | ITA814/T03 #5 | sütun grafiği | KORU |
| ITA814_T03_06 | ITA814/T03 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T03 #8 | D/Y ağacı | KORU |
| ITA814_T03_09 | ITA814/T03 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T03_13 | ITA814/T03 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T03 #14 | eşleştirme tablosu | KORU |
| ITA814_T04_01 | ITA814/T04 #1 | basamak şeması | YENİLE (kutu) |
| – | ITA814/T04 #2 | harita | KORU |
| ITA814_T04_03 | ITA814/T04 #3 | sahne | YENİLE (paylaşım) · kök güncellendi |
| – | ITA814/T04 #5 | zaman grafiği | KORU |
| ITA814_T04_06 | ITA814/T04 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T04 #8 | D/Y ağacı | KORU |
| ITA814_T04_09 | ITA814/T04 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T04_13 | ITA814/T04 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T04 #14 | eşleştirme tablosu | KORU |
| – | ITA814/T05 #1 | harita | KORU |
| – | ITA814/T05 #2 | zaman şeridi | KORU |
| ITA814_T05_04 | ITA814/T05 #4 | sahne | YENİLE (paylaşım) · kök güncellendi |
| – | ITA814/T05 #5 | pasta grafik | KORU |
| ITA814_T05_06 | ITA814/T05 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T05 #8 | D/Y ağacı | KORU |
| ITA814_T05_09 | ITA814/T05 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T05_13 | ITA814/T05 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T05 #14 | eşleştirme tablosu | KORU |
| ITA814_T06_01 | ITA814/T06 #1 | belge | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T06 #2 | harita | KORU |
| ITA814_T06_03 | ITA814/T06 #3 | olay kartları | YENİLE (kutu) |
| – | ITA814/T06 #5 | sütun grafiği | KORU |
| ITA814_T06_06 | ITA814/T06 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T06 #8 | D/Y ağacı | KORU |
| ITA814_T06_09 | ITA814/T06 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T06_13 | ITA814/T06 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T06 #14 | eşleştirme tablosu | KORU |
| ITA814_T07_01 | ITA814/T07 #1 | kavram haritası | YENİLE (kutu) |
| – | ITA814/T07 #2 | harita | KORU |
| ITA814_T07_03 | ITA814/T07 #3 | olay kartları | YENİLE (kutu) |
| – | ITA814/T07 #5 | zaman grafiği | KORU |
| ITA814_T07_06 | ITA814/T07 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T07 #8 | D/Y ağacı | KORU |
| ITA814_T07_09 | ITA814/T07 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T07_13 | ITA814/T07 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T07 #14 | eşleştirme tablosu | KORU |
| – | ITA814/T08 #1 | harita | KORU |
| ITA814_T08_02 | ITA814/T08 #2 | sahne | YENİLE (paylaşım) · kök güncellendi |
| ITA814_T08_03 | ITA814/T08 #3 | olay kartları | YENİLE (kutu) |
| – | ITA814/T08 #5 | yatay zaman çubukları | KORU |
| ITA814_T08_06 | ITA814/T08 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T08 #8 | D/Y ağacı | KORU |
| ITA814_T08_09 | ITA814/T08 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T08_13 | ITA814/T08 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T08 #14 | eşleştirme tablosu | KORU |
| – | ITA814/T09 #1 | harita | KORU |
| ITA814_T09_02 | ITA814/T09 #2 | sahne | YENİLE (paylaşım) · kök güncellendi |
| ITA814_T09_03 | ITA814/T09 #3 | kavram haritası | YENİLE (kutu) |
| – | ITA814/T09 #5 | sütun grafik | KORU |
| ITA814_T09_06 | ITA814/T09 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T09 #8 | D/Y ağacı | KORU |
| ITA814_T09_09 | ITA814/T09 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T09_13 | ITA814/T09 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T09 #14 | eşleştirme tablosu | KORU |
| – | ITA814/T10 #1 | harita | KORU |
| ITA814_T10_02 | ITA814/T10 #2 | sahne | YENİLE (paylaşım) · kök güncellendi |
| ITA814_T10_03 | ITA814/T10 #3 | olay kartları | YENİLE (kutu) |
| – | ITA814/T10 #5 | yatay çubuk grafik | KORU |
| ITA814_T10_06 | ITA814/T10 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T10 #8 | D/Y ağacı | KORU |
| ITA814_T10_09 | ITA814/T10 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T10_13 | ITA814/T10 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T10 #14 | eşleştirme tablosu | KORU |
| – | ITA814/T11 #1 | harita | KORU |
| ITA814_T11_03 | ITA814/T11 #3 | kavram haritası | YENİLE (kutu) |
| – | ITA814/T11 #5 | sütun grafik | KORU |
| ITA814_T11_06 | ITA814/T11 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T11 #8 | D/Y ağacı | KORU |
| ITA814_T11_09 | ITA814/T11 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T11_11 | ITA814/T11 #11 | belge | YENİLE (kutu) · kök güncellendi |
| ITA814_T11_13 | ITA814/T11 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T11 #14 | eşleştirme tablosu | KORU |
| – | ITA814/T12 #1 | harita | KORU |
| ITA814_T12_03 | ITA814/T12 #3 | olay kartları | YENİLE (kutu) |
| – | ITA814/T12 #5 | yatay zaman çubukları | KORU |
| ITA814_T12_06 | ITA814/T12 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T12 #8 | D/Y ağacı | KORU |
| ITA814_T12_09 | ITA814/T12 #9 | numaralı not kartı | YENİLE (kutu) |
| – | ITA814/T12 #11 | zaman şeridi | KORU |
| ITA814_T12_13 | ITA814/T12 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T12 #14 | eşleştirme tablosu | KORU |
| – | ITA814/T13 #1 | harita | KORU |
| ITA814_T13_03 | ITA814/T13 #3 | kavram haritası | YENİLE (kutu) |
| – | ITA814/T13 #5 | pasta grafik | KORU |
| ITA814_T13_06 | ITA814/T13 #6 | öğrenci kartları | YENİLE (kutu) · kök güncellendi |
| – | ITA814/T13 #8 | D/Y ağacı | KORU |
| ITA814_T13_09 | ITA814/T13 #9 | numaralı not kartı | YENİLE (kutu) |
| ITA814_T13_11 | ITA814/T13 #11 | numaralı kaynak kartı | YENİLE (kutu) |
| ITA814_T13_13 | ITA814/T13 #13 | Venn şeması | YENİLE (kutu) |
| – | ITA814/T13 #14 | eşleştirme tablosu | KORU |

## Örnekler

**ITA814_T01_02** (sahne, paylaşım) — eski: Kum torbalı siper, nöbet tutan iki asker.
> Aspect ratio 4:3 (landscape). A museum scale model (diorama) under glass of the Arıburnu ridges at Gallipoli on 25 April 1915: steep scrub-covered hills, a line of Ottoman trenches on the crest with soldiers fixing bayonets and preparing to charge, enemy soldiers climbing from the beach below, warships offshore. A brass plaque on the model reads "Arıburnu · 25 Nisan 1915 · 57. Alay". The quoted plaque text is the only text.

**ITA814_T01_09** (numaralı not kartı, kutu) — eski: 1–4 not.
> Aspect ratio 4:3 (landscape). For an 8th-grade Turkish history (T.C. İnkılap Tarihi) test. Setting: an open printed textbook page lying flat on a desk, clean publisher layout with coloured headings. At the top, the heading "Can'ın notları: Balkan Savaşları ve Mustafa Kemal". Below it 4 numbered items, one per line, each starting with its number in a circle: "1. Mustafa Kemal, Gelibolu Yarımadası'nın savunmasında görev aldı."; "2. Osmanlı Devleti bu savaşlar sonunda Balkanlardaki topraklarını genişletti."; "3. II. Balkan Savaşı sırasında Edirne geri alındı."; "4. Mustafa Kemal'in doğduğu şehir Selanik bu savaşlarda kaybedildi.". Beside the items, small taped-on or printed sepia pictures witho…

**ITA814_T02_02** (belge, kutu) — eski: Telgraf kâğıdı; başlıkta komutanlık, gövdede sadeleştirilmiş metin.
> Aspect ratio 4:3 (landscape). An archive exhibition: a yellowed Ottoman military telegraph form from November 1918 lying on a desk beside a brass telegraph key and an inkwell. Printed header line on the form: "Yıldırım Orduları Grubu Komutanlığından · Kasım 1918". The message area contains, typed in modern Turkish letters, exactly: "İskenderun'un İngilizlere teslim edilmesi ateşkes şartlarına uygun değildir. Bu şehri teslim etmek için emir veremem. Bu konuda gereken önlemleri alacağım." and the signature line "Mustafa Kemal (Sadeleştirilmiş özet)". These quoted lines are the only text; spell them exactly.

