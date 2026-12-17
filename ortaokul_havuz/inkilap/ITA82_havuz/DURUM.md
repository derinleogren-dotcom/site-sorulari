# İnkılap 8 · 2. ünite (İTA.8.2.1–8.2.8) soru havuzu · Durum

Hat: 2. ünite paralel thread'i. Yalnız bu klasöre ve gorseller/inkilap/8/ITA.8.2.x/ ek dosyalarına yazar.
Hedef (Mert 11.12): kazanım başına 135 test + 41 açık uçlu (OYSS). Düzen: 11 set/kazanım (3×13 + 8×12 soru), her sette 3–4 açık uçlu madde (8 set ×4 + 3 set ×3 = 41).

## Düzen
- Betikler: `betikler/arac.py` (q/oy, set_kaydet, denetim, kör paket, baski), `betikler/ita82K_tNN.py` (her set bir betik).
- Çıktı: `ITA82K/setler/TNN/sorular.json` + `gorseller/*.svg`. Açık uçlu maddeler aynı dosyada `acik_uclu` listesinde (a_duzeni biçimi: parts label/kok/puan/beklenen).
- Görsel: taban PNG'ye göreli bağlantılı SVG (gömülü parça yok) ya da gkit vektör şeması / kendi veri grafiği. Taban görsel kazanımda en çok 3 kullanım (kazanim_denetim kontrol eder).
- Ek taban görseller: `gorseller/inkilap/8/ITA.8.2.K/ek_sahneler.py` (V18–V35) + EK_GORSEL_PLANI.md. Etiket alanları `_etiket_alanlari.json`.
- Set kuralları (set_kaydet raporlar): ≥10 mantık, hiçbiri %20'yi geçmez (13'lük sette en çok 2), görsel ≥%60, beş kalıp (öncüllü, bağlam, grafikli, görselli, uzun şıklı) + açık uçlu, zorluk ~4/5/4, harf dengesi otomatik.
- Baskı önizleme: `arac.baski(kz, set)` → /tmp/ita82/... (Chrome img içinde bağlantılı SVG açmadığı için PNG'ye çevirir).

## İlerleme
| Kazanım | Ek görsel | Setler | Test | Açık uçlu | Kör çözüm |
|---|---|---|---|---|---|
| 8.2.1 | V18–V35 ✓ | T01–T11 ✓ | 135 | 41 | 135/135 eşleşti; bulgular düzeltildi (denetim/) |
| 8.2.2 | V19–V35 ✓ | T01–T11 ✓ | 135 | 41 | 135/135 eşleşti; bulgular düzeltildi (denetim/) |
| 8.2.3 | V18–V35 ✓ | T01–T11 ✓ | 135 | 41 | 135/135 eşleşti; bulgular düzeltildi (denetim/) |
| 8.2.4 | V18–V35 ✓ | T01–T11 ✓ | 135 | 41 | 135/135 eşleşti; bulgular düzeltildi (denetim/) |
| 8.2.5 | V21–V35 ✓ | T01–T11 ✓ | 135 | 41 | 133/135 eşleşti; 2 belirsiz öncül netleştirildi, bulgular düzeltildi (denetim/) |
| 8.2.6 | V18–V35 ✓ | T01–T11 ✓ | 135 | 41 | 135/135 eşleşti; bulgular düzeltildi (denetim/) |
| 8.2.7 | V18–V35 ✓ | T01–T11 ✓ | 135 | 41 | 134/135 eşleşti; T10-11 ve tarih/anakronizm bulguları düzeltildi (Ankara fetvası Nisan 1920) (denetim/) |
| 8.2.8 | V18–V35 ✓ | T01–T11 ✓ (örnek PDF alan açılınca) | 135 | 41 | 135/135 eşleşti; T06-7 ve T09-8 ifade düzeltmesi (denetim/) |
