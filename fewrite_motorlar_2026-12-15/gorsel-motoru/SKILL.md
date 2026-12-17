---
name: gorsel-motoru
description: Sorunun ve ders notunun görselini onaylı hazır parçalarla kurar, yeni çizimi ölçer ve baskıya uygunluğunu denetler. Hangi konuda hangi hazır çizimin olduğunu (tanecik kabı, piston, deney düzeneği, orbital, periyodik tablo, grafik, terazi…) bulur, çizim verisini verir; yazı boyunu, çakışmayı, gri kutu riskini ölçer. Kullanıcı "görsel", "çizim", "düzenek", "grafik çiz", "bu görseli düzelt", "görselli soru", "hangi görseller var", "parça levhası", "görsel kalitesi" dediğinde; görselli ya da grafikli soru yazılırken soru-motoru ile birlikte ve Codex çizim yaparken her zaman bu skill'i kullan.
---

# Görsel Motoru

Soruyu yazan da çizen de aynı parça kutusunu kullanır. Böylece çizim baştan onaylı kalitede çıkar, soru da çizilebilecek biçimde yazılır. Yeni çizim son çaredir.

- **Resimli parça listesi:** `output/pdf/Gorsel_Parca_Levhasi.pdf` · yazılı hâli ve çizim verileri: `references/Gorsel_Parca_Katalogu.md`
- **Kalite tabanı, grafik ve tablo kuralları:** `references/Gorsel_Standardi.md`

Komutlar FeWrite klasöründe `python3 standart/araclar/…` ile çalışır.

## Soruyu yazan (Claude)

1. **Önce parça ara:** `gorsel_parca.py bul piston basınç`. Uyan parçaları, örnek soruları ve kopyalanacak çizim verisini verir.
2. Soruyu o parçaya göre kur: veriyi `gs` (grafikte `gr`) alanına kopyala, değerleri değiştir. Bu alanlar yalnız havuz sorusunda çizilir; test JSON'unda görsel `gv` alanına SVG olarak yazılır. Çizimdeki sayı sorudakiyle aynı olsun; çizim cevabı vermesin.
3. **Uyan parça yoksa** önce soruyu tablolu ya da yazılı kurmayı dene. Çizim şartsa `cizim` alanına `yeni parça:` diye başla; ne görünecek, kaç tanecik, hangi etiket, hangi ölçü, bir iki cümleyle yaz. Codex çizer.
   **Bağlam sorusunda (Sınıf3–5, BK10–BK13) bu yol kapalı:** görsel zorunludur ve `cizim` alanı `sahne:` ile başlayan ayrıntılı tariftir: panel sayısı ve soldan sağa yerleşim; her nesne, malzeme ve bakış; önce/sonra, numaralı aşama ya da etiketli ölçü; büyüteç dairesinde tanecik modeli ve tanecik sayısı; etiketler ve yerleri; renk kodu, lejant, renk skalası; bilerek gösterilmeyen ayrıntı. Kalite tabanı `Gorsel_Standardi.md` §2 "Bağlam sahnesi" satırı ve kullanıcının 13.12.2026 örnekleridir.
4. Derleyince ölç: `gorsel_olc.py havuz 10-1-6` (soru, konu ya da bölüm). ✗ kalmasın. Havuz ölçümü yazı boyuna ve çakışmaya bakmaz; onları provada gör.

## Çizen (Codex)

1. Parça varsa onu kullan. Yoksa çiz ve motora **yeniden kullanılabilir parça** olarak ekle; sonra `gorsel_parca.py katalog` ve `levha` ile listeyi yenile.
2. Aşağıdaki ölçülere uy, `gorsel_olc.py` ile ölç (`havuz 10-1`, `bolum 10-1` ders notu, `dosya x.svg --en 88`).
3. **Baskı provasını büyütüp gözünle gör, sonra "bitti" yaz.** Kod doğru görünse de çizim yanlış basılabiliyor: bir turda "bitti" denen 203 görselden 141'i bitmemişti.

## Ölçüler

| Ne | Kural |
|---|---|
| Yazı | Baskıda 8–9 punto, en az 6,5. Çizim küçülünce yazı küçülmez. |
| En | Tek parça 50–60 mm, iki parça 65–75, üç ve fazlası 75–81. Ders notunda en çok 88 mm. |
| Boy | En çok 85 mm. Sığmıyorsa küçültme, yeniden diz. |
| Yer | Ortada; tek kalan son kart da ortada. Kap ile adı arası en çok 4 mm, boş bant yok. |
| Eş parçalar | Aynı çizimdeki aynı kaplar aynı boyda; öncesi ve sonrası aynı ölçekte. |
| Sıvı | Camın içine kırpılır, yüzeyi elips; kabarcık parlak küre. |
| Tanecik | En küçük atom 3,5 mm, ışık hep aynı yönden, üst üste binmez, sayısı soruyla aynı. Yük ve alt simge kürenin içinde. |
| Grafik | Eğriler renk, çizgi türü ve işaretle ayrılır. Ad eğrinin ucunda sıkışmaz. Eksen sıfırdan başlamıyorsa kırık çizgi konur. |
| Gösterge çizgisi | Anlattığı parçanın üstünde biter. |

## Baskıda bozulanlar

- `<mask>`, `feDropShadow`, `box-shadow` ve geçişli şekilde `opacity` gri kutu yapar. Yerine kırpma yolu, açık renk geçiş, `fill-opacity` ya da `stroke-opacity`.
- `mix-blend-mode` yalnız fotoğrafta ve yalıtılmış grubun içinde. Beyaz zeminli JPG yerine saydam WebP ya da PNG.
- SVG yazısına HTML etiketi girerse (ör. "(g)" bölünmesin diye eklenen `<span>`) grafiğin kalanı basılmaz. 10-1'de yedi grafiğin eğrisi böyle kayboldu.

## Biterken

- [ ] `gorsel_olc.py` ✗ vermiyor, ⚠ satırlarına bakıldı.
- [ ] Büyütülmüş baskı görüldü: kesik, üst üste, boş bant, gri kutu yok.
- [ ] Çizim soruyla aynı şeyi söylüyor, cevabı vermiyor, bilimsel olarak doğru (GS3).
- [ ] Yeni parça kataloğa ve levhaya girdi.
