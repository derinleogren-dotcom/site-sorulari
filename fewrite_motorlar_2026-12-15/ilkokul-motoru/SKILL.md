---
name: ilkokul-motoru
description: İlkokul (1., 2., 3. ve 4. sınıf) Türkçe, Matematik, Hayat Bilgisi, Fen Bilimleri, Sosyal Bilgiler ve İngilizce için MEB tarzında soru, mini test, ünite değerlendirme ve çalışma yaprağı sorusu yazar. Seçenek sayısını, resim ve tablo dağılımını, okuma yükünü, cümle uzunluğunu ve yazı boyunu YKS'den değil MEB'in ilkokul ölçme örneklerinden (ABİDE 4. sınıf, Maarif modeli programlarının ölçme önerileri, MEB örnek soruları) sayılmış kademe profilinden alır; resmi işlevsel ve özgün, dizgisi büyük puntolu tek sütun Ferrum dizgisidir; kör çözümden geçirip A4 basar. Kullanıcı "ilkokul", "1. sınıf", "2. sınıf", "3. sınıf", "4. sınıf", "Hayat Bilgisi", "ilkokul Türkçe", "ilkokul matematik", "ABİDE", "ünite değerlendirme", "ilkokul mini test", "resimli soru", "çocuklar için test" dediğinde bu skill'i kullan. 5–8. sınıf ve LGS için ortaokul-motoru kullanılır.
---

# İlkokul Motoru

İlkokul sorusunu MEB'in ilkokul ölçme örneklerine benzetir. Oranlar `references/brans_ilkokul_Kademe_Profili.md`'dedir ve gerçek MEB maddelerinden sayılmıştır. Ortaokul, LGS ya da YKS oranı buraya taşınmaz.

## Dosyalar

| Dosya | Ne zaman |
|---|---|
| `references/Kademe_Kalite_Standardi.md` | **Her soruda.** KK1 dizgi, KK2 tablo, KK3 görsel, KK4 dağılım, KK5 dil ve okuma yükü, KK6 baskı (büyük punto, tek sütun), KK7 kör çözüm; bitti ölçütü KB1–KB8 |
| `references/brans_ilkokul_Sayim_Ilkokul.md` | Oran değiştirilecekse ya da kaynağı sorulursa: ham sayım ve URL'ler |
| `references/brans_ilkokul_Kademe_Profili.md` | **Yazmadan önce.** Ders × sınıf profili: seçenek sayısı, soru türleri, uyaran dağılımı, kelime ve cümle sınırı, kök kalıpları, program, sayım kaynakları |
| `references/brans_ilkokul_kademe.json` | `kademe.py`'nin ölçtüğü hedefler |
| `references/Soru_Tipleri_Yazim_Standardi.md` | Bölüm 0: soru parçaları, çeldirici kaynakları, son kontrol |
| `references/Gorsel_Standardi.md` | Resimli soru yazarken: `cizim` tarifi buna göre |
| `references/Denetim_Katalogu.md` | Kör çözüm ve PDF kapısı |

Komutlar FeWrite klasöründe çalışır:

```bash
python3 standart/araclar/kademe.py durum ilkokul
python3 standart/araclar/kademe.py durum ilkokul/matematik/3_Mini_Test --liste
python3 standart/araclar/kademe.py grafik <set>
python3 standart/araclar/kademe.py paket <set>
python3 standart/araclar/kademe_baski.py <set> [--cozumlu]
```

## Yer ve biçim

Set klasörü: `ilkokul/<ders_kod>/<sınıf>_<Ad>/sorular.json`. Ders kodları: `turkce`, `matematik`, `hayat`, `fen`, `sosyal`, `ingilizce`. JSON biçimi ortaokul-motoru'yla aynıdır (`kademe: "ilkokul"`); alanlar Kademe_Kalite_Standardi §Biçim'dedir.

## İş akışı

1. **Parametreler:** ders, sınıf, öğrenme çıktısı, soru sayısı. Sınıf belli değilse sor: ilkokulda bir yıl fark okuma yükünü ikiye katlar.
2. **Program:** Profil §1: hangi sınıf Maarif modelinde, hangisi 2018 programında. Hayat Bilgisi 1–3, Fen Bilimleri 3–4, Sosyal Bilgiler 4, İngilizce 2–4.
3. **Dağılım:** Ders × sınıf satırından al. İlkokulda resim baskındır; uyaransız soru azdır.
4. **Yaz:**
   - Seçenek sayısı profildedir (1–3. sınıfta 3, 4. sınıfta 4).
   - Kısa ve somut cümle. Bir cümlede tek bilgi.
   - Kelime sınırı sınıfa göredir. 1–2. sınıfta soyut terim ve öncüllü soru yazılmaz.
   - Olumsuz kök profilin izin verdiği yerde kullanılır ve altı çizilir.
   - Resim süs değildir: soru resme bakılarak çözülür.
   - Karakter adları kısa ve Türkçedir. Gerçek marka ya da kişi adı yazılmaz.
   - Seçenekler kısa; mümkünse resim ya da tek kelime (görsel seçenek: `cizim.secenekler`).
   - Öncüllü soru (I–II–III) yazılmaz: MEB'in merkezî ilkokul maddelerinde hiç yoktur (0/~130).
   - Etiket, bilet, afiş ve konuşma balonu `belge` alanına yazılır.
   - ABİDE tarzı bağlam çiftinde aynı bağlama 1 çoktan seçmeli ve 1 açık uçlu madde bağlanır (`tur: "açık uçlu"`).
5. **Çözüm:** `ilke`, `veri`, `sonuc` öğretmenin çocuğa söyleyeceği dille; her çeldiriciye gerekçe.
6. **Öz denetim:** `kademe.py durum <set> --liste` → KB1–KB6 ✓.
7. **Grafik ve resim:** Şekil ve sütun grafiği `kademe.py grafik`; resimler Codex'e (`Haber: Codex`).
8. **Kör çözüm:** `kademe.py paket <set>`; yazmayan çözer; `denetim/kademe/<ad>_kor.json`.
9. **Bas:** `kademe_baski.py <set>`: 1–3. sınıf 14 pt, 4. sınıf 12 pt, tek sütun (ÖDSGM 3. sınıf sonu kitapçığı gibi). PDF'ye göz kontrolü.

## Sınırlar

- Çocuğu korkutan, üzen ya da tehlikeli davranışı özendiren bağlam yazılmaz. Güvenlik sorusunda doğru davranış öğretilir.
- Oran değişikliği yeni kaynak sayımıyla olur (`motorlari-egit`).
- Program: 1–3. sınıf Maarif, 4. sınıf 2018 programı (2026-27 yıllık planı). 4. sınıf matematikte bursluluk tarzı
  yeni nesil kalıplar (abaküs, boncuk örüntüsü, puanlama tablosu, fatura) kullanılabilir.
- İlkokulda ortak yazılı yok; OYSS kalıbı yerine ABİDE çifti kullanılır (aynı bağlama 1 ÇS + 1 açık uçlu).
  Mert'in "her sette OYSS" kuralı ilkokulda bu çiftle karşılanır. 1–3. sınıfta öncüllü soru yazılmaz; 4. sınıfta
  profil izin verirse en çok 1. Görsel ≥ %60, sınıf öğretmeni sitesi için tek havuz.
- Öncüllü kuralı (Mert kararı 11.12.2026: "MEB ne diyorsa öyle"): 1–3. sınıfta öncüllü soru yazılmaz; 4. sınıfta yalnız profil izin verirse en çok 1. Mert'in "her sette öncüllü" kuralı ilkokulda uygulanmaz.
- Commit, GitHub ve yayın yalnız kullanıcının açık onayıyla.

## Rapor

Kısa: hazır setler, KB tablosu, kör çözüm, Codex'e giden resimler, en çok 3 karar.

## Yeni skill (FeWrite 15.12.2026) ile birlikte uygulama (Mert onayı 17.12.2026)
- Varsayılan kural seti FeWrite 15.12.2026 paketidir; yukarıdaki SİTE SORULARI kuralları onun üstünde geçerlidir.
- ÖSYM dizgisi (Soru_Tipleri_Yazim_Standardi.md §0.7, ÖY kuralları) bütün derslerde uygulanır: öncül öncesi giriş kalın ve noktalamasız, kapanış kalın, seçenek harfi normal, olumsuzluk sözcüğü kalın + altı çizili, testte aynı cevap harfi art arda en çok 2.
- Kaynak etiketi (KE1–KE5) her soruda `kaynak` alanında, öğrenci sayfasında basılmaz. Ortaokul ve ilkokulda MEB ders kitabı sayfası görülerek yazılır; görülmediyse `Program <ÖÇ kodu> · <ÖÇ ifadesi> — dayanak`.
- Kapsama tablosu (KP1–KP5) her yeni ÖÇ yazılmadan önce çıkarılır (MEB ders kitabı, MEBİ, OGM Materyal).
- OYSS maddelerinde OY kuralları (OYSS_Yazim_ve_Puanlama_Kurallari.md): ana soru "1.", alt soru "1.1.", görev 2. çoğul emir kipinde ve kalın, her alt soruda TAM PUAN / KISMİ PUAN / SIFIR PUAN; SIFIR PUAN cümlesi: "Yetersiz, yanlış, belirsiz cevaplar veya sorunun boş bırakılması sıfır puandır."
- BK10–BK13 (fotogerçekçi bağlam sahnesi) yalnız kimya 9–12 içindir; bu projede görsel stili "Vektör ders kitabı stili" ve Gemini kuyruğudur.
- Femily çok ajanlı kurul ve Codex kör çözümü bu projede çalıştırılmaz (token kararı, 17.12.2026); tek geçiş yazım + betik denetimi yapılır.
