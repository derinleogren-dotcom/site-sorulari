# SB.7.3.3 · Görsel yenileme denetimi (19.12.2026)

Kural kaynağı: `_gorsel_onarim/GORSEL_YENILEME_BRIEFI.md`. Görsel dosyalarına (png/svg) dokunulmadı; yenilenecek sorulara `gorsel_bekleyen` / `gorsel_cizilecek` alanı eklendi, `gorsel` alanı aynen duruyor.

| Ölçü | Sayı |
|---|---|
| Görselli soru (test + OYSS) | 74 |
| Korunan | 23 |
| Yenilenecek (toplam) | 51 |
| · paylaşılan taban (tek soru tabanı korur) | 18 |
| · paylaşılan + kutu/kavram haritası taban | 9 |
| · kökü kutulara yazan / basit kodlu görsel | 24 |
| Gemini istemi yazılan | 49 |
| Çizilecek (veri grafiği/tablo, `gorsel_cizilecek`) | 2 |

Korunanlar: soruya özgü kodlu veri grafikleri/tablolar/zaman şeritleri, soruya özgü haritalar ve yapısal şemalar ile paylaşılan taban grubunda tabanı tutan tek soru.
İstem dosyaları: `/mnt/project-files/gemini_kuyruk/sosyal/<KOD>.txt`; toplu paket: `gemini_kuyruk/_relay/paket_21_sosyal_7.txt`.

## Örnekler

**SB.7.3.3_O1_01** (paylasim)
- Önce: kroki (paylaşılan taban V01): 1 2 3 4 5 6
- Sonra (istem): A city guide page with a bird's-eye illustration of an Ottoman külliye complex in a courtyard, realistic architectural rendering with lead domes and stone walls: a large domed mosque with four minarets in the centre (yellow badge "1"); top-left a medrese with …
- Kök: “kuşbakışı çizimde” → “kuşbakışı resimde” (dil_surum 3)

**SB.7.3.3_O1_03** (paylasim+kutu)
- Önce: akış (paylaşılan taban V06)
- Sonra (istem): A project guide booklet page titled "Ürün Hazırlama Süreci", four photo boxes with arrows: 1 a student with a magnifying glass over old photos of Ottoman buildings, 2 a student reading a thick library book and taking notes, 3 a student painting a tile pattern …
- Kök: “büyüteç, kitap, boya paleti ve pano simgeleriyle” → “büyüteç, kitap, boya paleti ve pano bulunan fotoğraflarla” (dil_surum 3)

**SB.7.3.3_O1_06** (kutu)
- Önce: kartlar: Model ve kanıtlar Model Kanıt: Sadaka taşında yardım eden ile yardım alan birbirini görmezdi. → Çıkarım: Osmanlı'da yardımlaşma, alanı incit
- Sonra (istem): A worksheet on a desk, heading "Kanıttan Çıkarım". A shaded model box: "Kanıt: Sadaka taşında yardım eden ile yardım alan birbirini görmezdi. → Çıkarım: Osmanlı'da yardımlaşma, alanı incitmeden ve gizlilik içinde yapılırdı." with a small photo of a stone chari…
