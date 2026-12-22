# Matematik havuzu yeniden yazım: çalışma notu

Kural kaynağı: `/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` (§2-8 ve §10; önce oku) ve Mert'in kararı: "sorular ve görseller tekrara düşmesin".
Örnek ve kalite çıtası: `kazanim/M.8.1.3.1.py` (baştan sona incele).

## Akış (kazanım başına)
1. Setin tamamını oku: `python3 _araclar/oku.py <KOD> test 1 60`, `… 61 120`, `… OYSS 1 40`; görsellerin kolajına bir kez bak.
2. Her soru için karar: `birak` / `onar` / `yenile`. Soru sayısı, `no` ve öğrenme çıktısı değişmez.
   - Her görsel test + OYSS toplamında **yalnız bir** soruda kalır (en iyi soruda); ötekiler `yeni`/`oyeni`.
   - Süs bağlam, ezber, tek adımlı çıplak işlem → `yenile`. Korunan soruda "Görselde…" açılışı ve "Buna göre" kalıbı kaldırılır; çözüm ya da gerekçe zayıfsa `ilke`, `sonuc`, `celdiriciler` de onarılır.
3. `kazanim/<KOD>.py` dosyasını yaz (parça parça ekleyebilirsin), `python3 uret.py <KOD>` temiz geçene kadar düzelt, sonra `python3 uret.py <KOD> --yaz`.
4. `python3 bas.py <KOD> --taslak` ve sayfalara bak (`pdftoppm -r 62`, 8 sayfalık kolajlar): görsel, metin ve şıklar tutuyor mu? Düzeltip yeniden yaz.

## Fonksiyonlar
- `onar(no, kok=…, s=[…], c=[…], ilke=…, sonuc=…, g=…)`
- `yeni(no, kurgu, zorluk(kol/ort/zor), mantık, kok, [doğru, ç1, ç2, ç3], [ç1 gerekçesi, ç2, ç3], ilke, sonuc, görsel, "doğrulama ifadesi", bağlam alanı, islev=…)`
  Doğru şık hep ilk yazılır; araç sayıları ve öncülleri sıralar, ötekilerde harfi dengeler. `v` gerçek hesap olsun; "True" yalnız sözel soruda.
- `oyeni(no, kalıp ailesi, zorluk, kok, [(görev, beklenen, puan, "2: bu soruya özel kısmi ölçüt" ya da None), …], ilke, görsel, bağlam, v, kurgu)`; `oonar(no, kok, parts)`.
- Görsel: `G("tablo", başlıklar, satırlar)`, `G("sutun"|"cizgi", kategoriler, değerler ya da {seri: değerler}, "y adı", "x adı", deger=…)`, `G("daire", {ad: değer}, {ad: "dilim yazısı"})`, `G("nokta", [(ad, x, y)], "x adı", "y adı")`, `G("belge", başlık, [satır ya da (sol, sağ)], no=True)`.
- Sahne/nesne görseli kodla çizilmez: `AI("İngilizce istem")`. İstem az ve sayılabilir nesne içerir; yazı, sayı ve harf istemez; cevabı sızdırmaz. Kazanım başına en çok 8.

## Aracın görmediği, senin bakman gerekenler
- Gerekçe gerçekten o şıkka götürüyor mu? Hatayı hesapla; uydurma gerekçe yazma.
- İkinci savunulabilir şık, eksik koşul, program dışına taşma, gerçek dışı ölçü.
- Başka kazanımlarda kullanılan bağlam ve sayıların kopyası (aynı olayı yalnız sayı değiştirerek yazma).
- 8. sınıf 2018 programı, 5-7 Maarif programıdır.
- Git komutu çalıştırma, başka klasöre yazma; commit'i ana iş yapar.
