# Sosyal Bilgiler 5–7 · 1. dönem havuz üretimi · çalışma düzeni ve durum

Karar (Mert, 11.12.2026): Yalnız 1. dönem kazanımları. Her kazanım: 100 test (4 şıklı) + 30 OYSS (açık uçlu, a/b/c). Görsel ≥ %60 (işlevsel), zorluk kolay/orta/zor homojen. Görsel stil: vektör ders kitabı. Baskı: A düzeni (sayfa_duzeni/kod/a_duzeni.py).

1. dönem kazanımları (29): 5. sınıf SB.5.1.1–5.3.3 (10) · 6. sınıf SB.6.1.1–6.3.4 (10) · 7. sınıf SB.7.1.1–7.4.1 (9).

## Set düzeni (her kazanım)
- Test: T01 (12, pilot) + T02–T08 (13,13,13,13,12,12,12) = 100 soru. Her sette: öncüllü, bağlam, grafikli, görselli, uzun şıklı (15–25 kelime) en az 1; görselli ≥ %60; zorluk ≈ 4/5/4; harf dengeli, aynı harf üst üste en çok 2; olumsuz kök ≤ %25, ilk soru değil.
- OYSS: A (4, pilot) + B–F = 30 soru; her soru a/b/c maddeli, 25 puan; K1–K18 kalıplarından en az 3 farklısı.
- Görseller kodla çizilir (betikler/havuz_lib.py: balonlar, kavram, zaman, kartlar, sutun_grafik, daire_grafik, akis, karsilastir, tablo_svg). Gemini yalnız sahne gerektiğinde.
- Kör çözüm: betikler/kor_pdf.py ile anahtarsız PDF → ayrı alt ajan çözer → denetim/kademe/*_kor.json.

## Çalışma kökü
/home/claude/fw/ortaokul/sosyal/5_SB.5.1.1_T0n/ (sorular.json + gorseller). Betikler: /home/claude/scripts/s<sınıf>_<kod>_<set>.py (yedek: ortaokul_sosyal/betikler/).

## Durum
| Kazanım | Test | OYSS | Not |
|---|---|---|---|
| SB.5.1.1 | T01 ✓, T02 ✓, T03 ✓ (38/100) | A ✓ (4/30) | T02-8 ve T03-9 çeldirici güçlendirildi (sürüm 2), yeniden kör çözüm bekliyor |
