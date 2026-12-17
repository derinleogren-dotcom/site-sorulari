# Branş Aktarımı — kimya dışı dersler için

Kaynak: Motorlari_Egit_Katalogu.md §4 (onaylı 06.12.2026). Kimya dışı bir derste üretim yaparken bu matrisi uygula; o dersin `brans/<ders>.json` profili varsa önce onu oku.

## Aktarım matrisi

Örneksiz bir branşta motor önce o branşın **programını** okur (ÖÇ, alan becerisi kodları, tema ders saatleri). Ardından aşağıdaki aktarım matrisini uygular.

| Kimyadaki kural | Aktarım | Not |
|---|---|---|
| Sınıf1–5, Tip1–6, ESınıf, ETip, DTür eksenleri | **Aynen** | Ders bağımsız tasarlandı |
| A1–A3 harf dengesi, olumsuz/öncüllü sınırları, A9–A10 | **Aynen** | |
| A8 hesap ≥ %15 | **Uyarla** | Matematik/fizikte "işlem" oranı branşa göre belirlenir. Türkçe/tarihte yerine "metin/belge uyaranı" oranı gelir. 🟡 |
| FBAB beceri kodları | **Uyarla** | Fizik ve biyolojide FBAB ortak. Diğer derslerde o dersin alan becerisi kodları programdan alınır. |
| Tip6 deney / ETip8 Deney föyü | **Uyarla** | Fen derslerinde aynen. Tarih/coğrafyada "kaynak/belge/harita inceleme föyü", Türkçede "metin inceleme föyü" olur. 🟡 |
| G/TB uyaran çeşitleri | **Uyarla** | Grafik ve tablo ortak. Branşa özgü uyaran adayları eklenir (harita, zaman çizelgesi, şiir/metin, geometrik şekil). 🟡 |
| GİS YKS oranı formülü | **Aynen** | Konu ağırlıkları o branşın programından hesaplanır |
| DTür4 dağılım | **Aynen** | `Deneme_Katalogu.md` §1b tablosundaki branş payı (ör. Fizik TYT 7, AYT 14) |
| OYSS senaryo kuralları | **Aynen** | Branşın MEB tablosu yüklenince |
| Kimyaya özgü tashih kontrolleri (formül, birim, izotop) | **Branşa göre yeniden** | Her branşın doğruluk kontrol listesi ayrı yazılır |

**Aktarım çıktısının işaretlenmesi:** 🟡 kural kullanılarak üretilen her soru, etkinlik ve denemenin künyesinde "aktarım" yazar. O branşın ilk örnek kaynağı geldiğinde Ö2 çalışır ve 🟡 kurallar 🟢'ye ya da düzeltmeye gider.

---

