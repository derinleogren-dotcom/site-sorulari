# Sosyal Bilgiler 5-7 ve İnkılap 8 · Görsel ve soru dili denetimi (19.12.2026)

## 1. Kırık görseller (düzeltildi)
- 585 PDF'te görseller boş basılmıştı: SVG'ler taban PNG'ye bağlantılı, PDF'ler bu bağlantının çözülmediği bir yerden basılmış.
  - Sosyal 5-6-7: 452 PDF (29 kazanımın test ve OYSS setleri).
  - İnkılap: 2. ünite (İTA.8.2.1–8.2.8) 125 PDF + İTA.8.1.1 T04–T07 8 PDF.
- İnkılap 2. ünitenin taban görselleri (`gorseller/inkilap/8/`) depoya eklendi; SVG yolları artık depoda çözülüyor.
- Hepsi `_gorsel_onarim/yeniden_bas.py` ile yeniden basıldı (SVG → PNG, A düzeni). Denetim: 929 PDF'in hiçbiri boş görselli değil.
- İnkılap 2. ünitede `OYSS-cozumlu.pdf` testin birebir kopyasıydı; artık setin açık uçlu maddelerini basıyor.

## 2. Aynı görselin tekrar kullanımı (onay bekliyor)
| | Sosyal | İnkılap |
|---|---|---|
| Görselli soru | 2.194 | 2.072 |
| Farklı taban görsel | 439 | 962 |
| Görselini başka soruyla paylaşan soru | 1.231 (%56) | 692 (%33) |
| Aynı sette iki soruda aynı görsel | 0 | 50 |
Sosyalde 383 taban görsel 3'er soruda kullanılmış (kural "en çok 3" idi). Mert'in yeni kuralına göre her soru kendi görselini almalı.

## 3. Bilgi taşımayan basit görseller (onay bekliyor)
- Görselli soruların Sosyalde ~%40'ı, İnkılapta ~%22'si kod ile çizilmiş kutu/yazı şeması (kavram haritası, D/Y ağacı, eşleştirme kutuları, not kâğıdı). Bunların çoğunda görsel, kökteki bilgiyi kutuya koymaktan öteye geçmiyor.
- Mert'in örneğindeki gibi (galvanik hücre, çivi deneyi) görsel, sorunun çözümü için gerekli veriyi taşımalı: düzenek, harita, belge, grafik, sahne.

## 4. Tekrar eden soru dili (onay bekliyor)
- Kazanım içinde soru cümlesi birebir tekrar eden soru: Sosyal 337/2.445 (%14), İnkılap 874/2.284 (%38).
- En sık kalıplar: "Boş kutuya aşağıdakilerden hangisi yazılmalıdır?" (Sosyal 87), "Üçüncü kutu boş…" girişi (61), "Doğru eşleştirme aşağıdakilerden hangisidir?" (İnkılap 74), "…öğrenci hangi çıkışa ulaşır?" (84+34).
- İnkılapta D/Y ağacı yönergesi 3 sabit cümleyle 92 soruda aynen tekrar ediyor; soruların %11,5'i bu kalıpta.
- Mert'in örneği ile fark: örnekte giriş, bir deney/düzenek anlatır ("Bir öğrenci… dört tüpü hazırlıyor… bir hafta sonra…"), soru cümlesi duruma özgüdür ("Bu gözlemlerden… hangisine ulaşılabilir?", "Tablodaki verilere göre… doğru verilmiştir?"). Bizde kalıp cümle sabit, yalnız içerik değişiyor.

## Önerilen düzeltme
1. Her görselli soruya kendine özgü görsel (paylaşım 0; Gemini kuyruğu + veri grafikleri kodla).
2. Kutu/yazı şemalarının yerine veri taşıyan görsel; yalnız kutu olan görsel bir sette en çok 1 soru.
3. Kazanımda aynı soru cümlesi en çok 2 kez; D/Y ağacı, boş kutu, eşleştirme kalıpları sette en çok 1'er.
4. Denetim betiği (`_gorsel_onarim/`) her yeni sette bu üç ölçütü raporlar.
