# Ortaokul Fen Bilimleri soru havuzu · Yapı önerisi (onaylandı, 10.12.2026)

## Kapsam
- **5, 6, 7. sınıf:** Maarif modeli (TYMM 2026) öğrenme çıktıları. 27 + 36 + 35 = **98 çıktı**, haftalık liste MEB 2026-27 resmî yıllık planından: `01_HAFTALIK_PLAN_FEN_5/6/7.md`.
- **8. sınıf:** 2026-27'de hâlâ 2018 programı okutuluyor ve LGS 2027 bu programdan soruluyor (7 ünite, 61 kazanım; liste: `01_HAFTALIK_PLAN_FEN_8.md`). Karar: 8. sınıf bu programla, sorular Maarif tarzında.

## Her öğrenme çıktısı için havuz (öneri)
| Parça | Motor | Adet | Biçim |
|---|---|---|---|
| Kısa konu özeti | konu-motoru | 1 sayfa | Kısa maddeler, not, 1 UYGULA |
| Çoktan seçmeli | ortaokul-motoru + soru-motoru | 12 | 4 seçenek (A–D). Şekil/düzenek ≥ %40, tablo ≥ %15, öncüllü ≥ %20. Zorluk 4 kolay, 6 orta, 2 zor |
| Açık uçlu (ortak yazılı tarzı) | ortaokul-motoru | 4 | a/b/c alt maddeli, puanlı, cevap anahtarı esnek |
| Etkinlik | etkinlik-motoru | 1 | Çalışma kâğıdı: eşleştirme, D/Y, dallanmış ağaç ya da grid |

Çıktı başına ~16 soru + 1 etkinlik + 1 özet. 5–7 için toplam ~1.570 soru.

## Ünite ve dönem düzeyi
- Ünite sonu test: 20 soru (test-motoru).
- Dönem başına 1 ortak yazılı hazırlık denemesi, açık uçlu 6–8 soru (deneme-motoru).
- 8. sınıfta ayrıca LGS tarzı ünite denemeleri.

## Görsel
Görseller Gemini ile üretilecek. Sorularda görsel gereken yere çizim tarifi yazılır ve "çizilecek" diye işaretlenir. Ders kitabı ve yayınevi görseli kopyalanmaz.

## Dosya ve çıktı
- `ortaokul_fen/<sınıf>_<ünite>/<kod>/sorular.json` (motorun şeması)
- Her set için Ferrum A4 PDF: öğrenci sürümü + çözümlü sürüm.
- Her set kör çözümden (ayrı çözücü) geçer; tutmayan soru düzeltilir.

## Sıra
1. Pilot: 5. sınıf **FB.5.1.1** (Güneş'in yapısı ve dönme hareketi), tek çıktının tam havuzu. Onaylanırsa kalıp sabitlenir.
2. 5. sınıfın kalan çıktıları, ünite ünite (her ünite sonunda onay).
3. 6 → 7 → 8.
