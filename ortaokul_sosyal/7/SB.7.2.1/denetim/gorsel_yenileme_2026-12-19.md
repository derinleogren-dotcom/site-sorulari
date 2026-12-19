# SB.7.2.1 · Görsel yenileme denetimi (19.12.2026)

Kural kaynağı: `_gorsel_onarim/GORSEL_YENILEME_BRIEFI.md`. Görsel dosyalarına (png/svg) dokunulmadı; yenilenecek sorulara `gorsel_bekleyen` / `gorsel_cizilecek` alanı eklendi, `gorsel` alanı aynen duruyor.

| Ölçü | Sayı |
|---|---|
| Görselli soru (test + OYSS) | 74 |
| Korunan | 26 |
| Yenilenecek (toplam) | 48 |
| · paylaşılan taban (tek soru tabanı korur) | 16 |
| · paylaşılan + kutu/kavram haritası taban | 12 |
| · kökü kutulara yazan / basit kodlu görsel | 20 |
| Gemini istemi yazılan | 46 |
| Çizilecek (veri grafiği/tablo, `gorsel_cizilecek`) | 2 |

Korunanlar: soruya özgü kodlu veri grafikleri/tablolar/zaman şeritleri, soruya özgü haritalar ve yapısal şemalar ile paylaşılan taban grubunda tabanı tutan tek soru.
İstem dosyaları: `/mnt/project-files/gemini_kuyruk/sosyal/<KOD>.txt`; toplu paket: `gemini_kuyruk/_relay/paket_21_sosyal_7.txt`.

## Örnekler

**SB.7.2.1_O1_01** (paylasim)
- Önce: harita (paylaşılan taban V01): Kırmızı kesik çizgi: hava yolu · Mavi kesik çizgi: deniz yolu 1 2 3 4 5 6 7
- Sonra (istem): An airport departure-hall information screen mounted on a wall, showing a clean world map (atlas style, light colours) with Istanbul marked by a red dot. Seven numbered yellow badges on cities: "1" New York, "2" London, "3" Tokyo, "4" São Paulo, "5" Sydney, "6…

**SB.7.2.1_O1_03** (paylasim+kutu)
- Önce: sahne (paylaşılan taban V06)
- Sonra (istem): A busy Turkish container port at sunrise (like Mersin): a huge container ship moored at the quay, giant gantry cranes lifting coloured containers onto a line of trucks; container stacks with generic codes; in the background a dark smoke plume from a ship's fun…
- Kök: “kıyıda bekleyen kamyonların yük dolu konteyner gemisinden ürün almasını” → “limanda vinçlerin konteyner gemisinden kamyonlara yük aktarmasını” (dil_surum 3)

**SB.7.2.1_O2_07** (kutu)
- Önce: belge: Kargo takip belgesi KARGO TAKİP BİLGİSİ Sipariş tarihi: 3 Mart · Çıkış ülkesi: Almanya · Taşıma: Uçak · Türkiye'ye varış ve gümrük işlemi: 6
- Sonra (istem): A smartphone screen showing a parcel tracking page of a generic courier app (no real logo), title "KARGO TAKİP BİLGİSİ", with a vertical timeline: "3 Mart · Sipariş alındı · Almanya", "4 Mart · Uçakla yola çıktı", "6 Mart · Türkiye'ye varış ve gümrük işlemi", …
- Kök: “görseldeki kargo takip bilgisini almıştır” → “telefonundaki uygulamadan kargo takip bilgisine bakmıştır” (dil_surum 3)
