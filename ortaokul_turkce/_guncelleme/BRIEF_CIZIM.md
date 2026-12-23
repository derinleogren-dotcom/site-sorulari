# Sahne çizimi yönergesi (elle SVG)

Örnek ve kalite ölçüsü: `/home/user/cizim/T8_4_9_005.svg` ve `.png`; ikisine de bak. Her sahne için `/home/user/cizim/<KOD>.svg` yazılır, `node /home/user/site-sorulari/ortaokul_turkce/_guncelleme/ciz.js [--montaj <jpg>] <dosyalar>` PNG üretir.

## Biçim
- `viewBox="0 0 1600 900"`, sahne bütün alanı doldurur. Düz dolgulu, temiz vektör ders kitabı çizimi: ana nesnelerde 4-6 px koyu kahve/gri kontur, arka planda kontursuz sade biçimler, ölçülü 6-9 renk. Yalnız gökyüzü ve su gibi geniş alanlarda hafif geçiş olabilir. Filtre, gölge bulanıklığı yok.
- Yazı, harf, sayı, logo, `<text>`, `<image>` yok. Siyah beyaz kopyada da ayırt edilir.
- İnsan çizme. Tarifte önemsiz bir insan varsa çıkar; soru insandan söz ediyorsa yalnız uzaktan, küçük ve yüzsüz siluet kullan ya da raporda belirt. İstemdeki "photo", "watercolor", "realistic" sözlerini yok say; hepsi aynı vektör tarzındadır.
- Ayrıntı düzeyi örnekteki kadar ya da daha zengin olsun: 3 katman (arka plan, ana nesneler, ön plan), nesnelerde malzeme çizgileri. Kaba geometrik yığın, havada duran nesne, yanlış anatomi, üst üste binme kabul edilmez. Hayvanlarda türü tanıtan ayrıntılar (gaga, kuyruk, kulak, ayak sayısı, renk) doğru olsun; hayvanı tek parça organik `path` ile kur, daire yığını yapma.
- Çizimler birbirinin şablonu olmasın: ufuk çizgisi, bakış açısı, ışık, renk paleti ve düzen her sahnede değişsin; ağaç, bulut, ev gibi ögeleri kopyalayıp taşıma, her sahnede yeniden çiz.
- Panelli sahnelerde paneller eşit, arası beyaz ince boşluk; aynı nesne her panelde tanınır biçimde aynı.

## Soruyla uyum (en önemlisi)
Önce soruyu, cevabı, çözümü ve çeldiricileri oku. Doğru cevabı kanıtlayan her ayrıntı açıkça görünmeli; çeldiriciyi doğru yapabilecek hiçbir şey görünmemeli. Çözümde sayılan sayı, renk, yön, sıra birebir olmalı. Resim cevabı yazıyla söylemez.
`BELGE` alanında `etiketler` varsa PNG üstüne sonradan basılır: `[x%, y%, yazı]`; o noktaları boş/uygun bırak, nesneleri etiketin hizasına koy.

## Denetim
Her çizimden sonra PNG'yi Read ile tam boyda aç ve eleştirel bak: "Bunu ders kitabına basar mıydım?" Değilse düzelt ya da yeniden çiz (en az bir düzeltme turu beklenir). Sonra soruyu yalnız resme bakarak çöz.
Rapor (en çok 150 sözcük): biten kodlar, sorunun metniyle uyuşmayan yer (hangi sözün değişmesi gerektiği), kalitesinden emin olmadığın çizimler.
