# SB.7.2.2 · Görsel yenileme denetimi (19.12.2026)

Kural kaynağı: `_gorsel_onarim/GORSEL_YENILEME_BRIEFI.md`. Görsel dosyalarına (png/svg) dokunulmadı; yenilenecek sorulara `gorsel_bekleyen` / `gorsel_cizilecek` alanı eklendi, `gorsel` alanı aynen duruyor.

| Ölçü | Sayı |
|---|---|
| Görselli soru (test + OYSS) | 74 |
| Korunan | 25 |
| Yenilenecek (toplam) | 49 |
| · paylaşılan taban (tek soru tabanı korur) | 16 |
| · paylaşılan + kutu/kavram haritası taban | 12 |
| · kökü kutulara yazan / basit kodlu görsel | 21 |
| Gemini istemi yazılan | 47 |
| Çizilecek (veri grafiği/tablo, `gorsel_cizilecek`) | 2 |

Korunanlar: soruya özgü kodlu veri grafikleri/tablolar/zaman şeritleri, soruya özgü haritalar ve yapısal şemalar ile paylaşılan taban grubunda tabanı tutan tek soru.
İstem dosyaları: `/mnt/project-files/gemini_kuyruk/sosyal/<KOD>.txt`; toplu paket: `gemini_kuyruk/_relay/paket_21_sosyal_7.txt`.

## Örnekler

**SB.7.2.2_O1_01** (paylasim)
- Önce: harita (paylaşılan taban V01): 1 Somali · 2 Pakistan · 3 Afganistan · 4 Suriye · 5 Libya 1 2 3 4 5
- Sonra (istem): A printed humanitarian aid annual report page lying on a desk, showing a clean atlas-style map of Africa, the Middle East and South Asia. Türkiye filled orange; red arrows from Türkiye to five countries marked with yellow numbered badges: "1" Somalia, "2" Paki…
- Kök: “Türk Kızılayın yıllık raporundaki haritada” → “Bir yardım kuruluşunun yıllık raporundaki haritada” (dil_surum 3)

**SB.7.2.2_O1_05** (paylasim+kutu)
- Önce: akış (paylaşılan taban V12): Sorunu belirleme Yardım toplama Ulaştırma Kalıcı çözüm
- Sonra (istem): A humanitarian organisation's field-office whiteboard with four numbered photo cards in a row connected by arrows, captions under each: "1 · Sorunu belirleme" (a field worker interviewing a family at a dry well), "2 · Yardım toplama" (volunteers stacking donat…
- Kök: “bir akışla göstermiş” → “ofis panosunda dört adımla göstermiş” (dil_surum 3)

**SB.7.2.2_O1_06** (kutu)
- Önce: konuşma balonu: Zeynep İklim değişikliği gibi küresel sorunları her ülke kendi başına çözebilir; ülkelerin birlikte çalışmasına gerek yoktur.
- Sonra (istem): A school debate hall: two teams at tables facing each other, a banner "Münazara: İklim Değişikliği". A girl (Zeynep, 13) stands at the lectern of one team, speaking. Speech bubble: "İklim değişikliği gibi küresel sorunları her ülke kendi başına çözebilir; ülke…
- Kök: “görseldeki görüşü” → “bir görüşü” (dil_surum 3)
