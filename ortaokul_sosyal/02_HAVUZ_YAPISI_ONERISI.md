# Ortaokul Sosyal Bilgiler 5–7 · Soru havuzu yapısı (ÖNERİ, onay bekliyor)

Dayanak: `fewrite_motorlar/ortaokul-motoru/SKILL.md` ve `references/brans_ortaokul_Kademe_Profili.md` (§1, §2c, §3). 5–7. sınıflar Maarif modelindedir; kod olarak öğrenme çıktısı (SB.5.1.1 …) ve süreç bileşeni (a, b, c …) kullanılır.

## Öğrenme çıktısı başına havuz

| Parça | Motor | Adet | Biçim |
|---|---|---|---|
| Çoktan seçmeli soru | soru-motoru + ortaokul-motoru (`okul` profili) | 12 | 4 seçenek (A–D). Her süreç bileşeninden en az 2 soru. Zorluk: 4 kolay, 5 orta, 3 zor |
| Açık uçlu soru (ortak yazılı tipi) | ortaokul-motoru (`ortak sınav` profili) | 4 | a/b/c alt maddeli, puanlı, `beklenen` cevaplı |
| Etkinlik | etkinlik-motoru | 1 | Çalışma kâğıdı (eşleştirme, tablo doldurma, harita ya da zaman şeridi) |
| Konu anlatımı | konu-motoru | 1 | Kısa anlatım ve UYGULA |

Uyaran dağılımı (profil §2c, taban değerler): metin en az %50, harita, zaman şeridi ya da görsel belge en az %20, tablo en az %10. Olumsuz kök en çok %35.

Görseller (harita, zaman şeridi, tablo, grafik, şema) kendimiz çizilir; gerekirse bilgi için internete bakılır. Ders kitabı ve yayınevi görseli kopyalanmaz.

## Öğrenme alanı ve dönem düzeyi

- Her öğrenme alanının sonunda havuzdan 15–20 soruluk ünite testi (test-motoru).
- Her dönem için bir deneme (deneme-motoru).

## Toplam

| Sınıf | Çıktı | ÇS | Açık uçlu | Etkinlik | Konu anlatımı |
|---|---|---|---|---|---|
| 5 | 19 | 228 | 76 | 19 | 19 |
| 6 | 18 | 216 | 72 | 18 | 18 |
| 7 | 17 | 204 | 68 | 17 | 17 |
| **Toplam** | **54** | **648** | **216** | **54** | **54** |

## Çıktı biçimi ve yer

- Sorular: `ortaokul_sosyal/<sınıf>/<kod>/sorular.json` (ortaokul-motoru JSON şeması). Siteye aktarmak da bu dosyadan kolay olur.
- Her çıktı için öğrenci ve çözümlü PDF (Ferrum A4, iki sütun).
- Her parti kör çözümden (KK7) ve kademe denetiminden (KB1–KB8) geçer.

## Sıra

1. Pilot: 5. sınıf SB.5.1.1 (12 ÇS + 4 açık uçlu). Mert onaylarsa biçim kilitlenir.
2. 5. sınıfın kalan çıktıları, öğrenme alanı alanı. Her alan bitince onay.
3. 6. ve 7. sınıf.
