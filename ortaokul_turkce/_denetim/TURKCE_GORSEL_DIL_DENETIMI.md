# Ortaokul Türkçe · Görsel ve soru dili denetimi (19 Aralık 2026)

Kapsam: repodaki `ortaokul_turkce/` altındaki 452 set (test + OYSS), 5.655 soru, 904 PDF. Set bazlı sayılar: `set_bazli_denetim.csv`.

## 1. Kırık görsel
- Repodaki ve Drive'daki Türkçe PDF'ler aynı dosya (boyutlar birebir). 904 PDF'in hepsinde her görselli soruya bir resim basılmış; matematikteki gibi yol hatası **yok**.
- Kırık görünen asıl sorun 8. sınıfta: görsel çizim tarifi soru metnine sızmış. 1.086 soruda kökte "Görsel: Şiir dinletisi: sahnede mikrofon önünde ... ; solda boş numara." gibi çizim talimatı basılı.
- 8. sınıf panel görsellerinde numara kutuları boş kalmış (1, 2, 3 yazılmamış; ör. T8_3_2_V11 "solda boş numara").

## 2. Aynı görselin tekrarı
| Sınıf | Soru | Görselli soru | Görseli başka soruyla paylaşan soru |
|---|---|---|---|
| 5 | 1.030 | 761 | 491 (%65) |
| 6 | 1.475 | 1.039 | 779 (%75) |
| 7 | 1.525 | 1.022 | 524 (%51) |
| 8 | 1.625 | 1.103 | 2 |

Örnek: 5 · T.D.5.1 test01'de V01 üç soruda, G01 üç soruda art arda basılmış. 3.925 görselli soruya yalnızca 2.181 farklı görsel düşüyor.

## 3. Soru dili hep aynı
- 5.655 sorunun 2.747'si "Görseli inceleyiniz." ile, 401'i "Resmi inceleyiniz." ile başlıyor (toplam %56 aynı açılış).
- Görseli metinde baştan anlatan soru: 8. sınıf 1.103/1.103, 7. sınıf 843/1.022, 6. sınıf 455/1.039. Bu sorularda görsel çözüm için gereksiz, süs kalıyor.
- En sık kökler: "Numaralanmış yargılardan hangileri doğrudur?" (96), "Hangileri doğrudur?" (38), "Grafiğe göre ... söylenemez?" (38), "Hangileri grafikle desteklenir?" (37).

## 4. Örnek Maarif sorusuyla kıyas (Mert'in gönderdiği galvanik hücre ve paslanma soruları)
- Örnekte görsel çözüm için gereken veriyi taşır (tablo, düzenek, tüp içerikleri); metin görseli anlatmaz, yalnızca bağlamı kurar.
- Kök kısa ve işe özgüdür: "Tablodaki verilere göre ... hangisinde doğru verilmiştir?", "Bu gözlemlerden ... hangisine ulaşılabilir?"
- Bizde: açılış kalıbı sabit, görsel metinde tarif ediliyor, aynı görsel 2-3 soruda tekrar ediyor, bazı görseller gri çizgili "sahte metin" kartlarından ibaret (bilgi taşımıyor).

## 5. Önerilen düzeltme (onay bekliyor)
**Adım A · yeni görsel gerektirmeyen düzeltmeler**
1. 8. sınıf: sızan "Görsel: ..." tariflerini kökten sil; çözüm için gereken bilgi görselde yoksa kısa bağlam cümlesine çevir. Boş numara kutularına 1, 2, 3 yaz.
2. Tüm sınıflar: "Görseli/Resmi inceleyiniz." açılışını kaldır; her soruya bağlama özgü, birbirini tekrar etmeyen giriş ve kök yaz (set içinde aynı açılış ve aynı kök en çok 1 kez).
3. Görseli metinde anlatan sorularda tarifi çıkar, görsel veriyi taşısın.
4. PDF'leri yeniden bas, kör çözümle denetle.

**Adım B · yeni görsel üretimi**
5. Görsel paylaşan ~1.800 sorunun her birine kendi görseli: istemler `gemini_kuyruk/turkce/<soru_kodu>.txt` kuyruğuna (veri grafikleri kodla çizilir).
6. Bilgi taşımayan (gri çizgili kart, tek simge) görselleri, çözüm için veri taşıyan görsellerle değiştir.
