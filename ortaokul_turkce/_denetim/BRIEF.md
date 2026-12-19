# Türkçe soru dili ve görsel düzeltmesi · Adım A (işçi talimatı)

Repo: /home/user/site-sorulari/ortaokul_turkce. Sana verilen kazanım klasörlerinin altındaki her set (`test01/`, `OYSS/oyss01/` vb., içinde `sorular.json` olan her klasör) senin işin. Başka klasöre dokunma, git commit atma, alt ajan açma.

## Sorun (Mert'in şikâyeti)
- Soruların yarısı "Görseli inceleyiniz." / "Resmi inceleyiniz." / "Resimleri inceleyiniz." ile başlıyor; kökler kalıp ("Numaralanmış yargılardan hangileri doğrudur?" vb.). Soru dili hep aynı.
- 8. sınıfta çizim talimatı köke sızmış: "Görsel: Şiir dinletisi: sahnede ...; solda boş numara." Bu satırlar öğrenci PDF'inde basılı ve bozuk görünüyor.
- Çoğu soru görseli metinde baştan anlatıyor; görsel süs kalıyor.
- 8. sınıf (ve bazı diğer) görsellerde numara kutuları/daireleri boş kalmış.

Hedef örnek (Maarif tarzı, Mert'in beğendiği): "Görseldeki galvanik hücre standart koşullarda kurulmuştur. [görsel: tablo + düzenek] Tablodaki verilere göre hücrenin anodu ve standart hücre potansiyeli aşağıdakilerin hangisinde doğru verilmiştir?" Metin yalnız bağlamı kurar; çözüm için gereken veriyi görsel taşır; kök işe özgü ve kısadır.

## Her soru için yapılacak
1. Görselli soruysa önce görseli Read ile aç (`<set>/<gorsel>` yolu). Görselde ne okunabiliyor, gör.
2. `kok` metnini yeniden yaz:
   - "… inceleyiniz." açılışını ve "Görsel: …" satırını tamamen kaldır.
   - Görselde açıkça görülen şeyi metinde tekrar anlatma. Metinde yalnız görselin gösteremediği bağlam kalsın: kişinin adı ve amacı, durum, kural, görselde okunamayan sayı/değer. Görsel bir veriyi okunaklı göstermiyorsa (ör. grafikte değer etiketi yok ve kesin sayı gerekiyor) o veriyi kısa bir cümleyle koru.
   - Soru, görsele bakmadan çözülemeyecek hâle gelsin ama görselle tek ve doğru cevaba (mevcut `cevap`) ulaşılsın. Emin değilsen bilgiyi koru; cevabı değiştirecek hiçbir şey yapma.
   - Bağlam cümlesini durumla başlat, kalıpla değil. Örnek açılış çeşitleri (hiçbirini sete yayma, her birini sette en çok bir kez kullan): "Sınıf panosuna asılan afişte …", "Elif'in hazırladığı kavram haritası aşağıdadır.", "Okul gazetesinin bu sayısında …", "Can, dinlediği belgeselden aşağıdaki notları çıkarmıştır.", "Grafikte 7/B öğrencilerinin … gösterilmiştir." ya da doğrudan durum cümlesi.
   - Kalın kökü (`<b>…</b>`) çeşitlendir: aynı set içinde iki soruda aynı kök cümlesi olmasın. Öncüllü sorularda "Numaralanmış yargılardan hangileri doğrudur?" yerine işe özgü kökler kur ("Ece'nin notlarından hangileri grafikle doğrulanır?", "Bu ifadelerden hangilerine görseldeki bilgilerle ulaşılabilir?" gibi), ama kökün sorduğu şey değişmesin.
   - Aynı görseli paylaşan sorularda (Adım B'de ayrılacak) bağlam cümlesi kopya olmasın; her biri farklı söylensin.
   - `<b>`, `<u>` (olumsuz kökte "değildir/söylenemez" altı çizili kalır), `\n\n` paragraf yapısını koru. Seçenekleri, `cevap`ı, `mantik`ı, `veri`/`sonuc`/`ilke`/`celdiriciler`'i değiştirme; yalnız kökteki silinen bilgiye atıf yapan bir çözüm cümlesi varsa ona uydur.
   - OYSS'de hem ana `kok` hem `parts[].kok` için aynı kurallar; `beklenen` ve puanlama değişmez.
   - Görselsiz sorularda da "… inceleyiniz" kalıbı ve set içi kök tekrarı varsa düzelt.
   - Dil: sınıf düzeyine uygun, doğru yazım ve noktalama, Maarif tonu.
3. JSON'u `json.dump(d, f, ensure_ascii=False, indent=1)` ile yaz (python ile oku-değiştir-yaz; elle bozmamaya dikkat).

## Boş numara kutuları
- `python3 /home/user/arac/etiket.py <png> --dene` boş kutu/daireleri okuma sırasıyla listeler.
- Kutu, soruda atıf yapılan bir numara/etiket yeri ise (panel numarası, kişi/nesne işareti) kökteki atıfla uyumlu etiketleri yaz: `python3 /home/user/arac/etiket.py <png> "1,2,3"` (gerekirse `--sira 2,0,1`, ya da "I,II,III", "K,L,M"). Sonra görseli Read ile açıp doğru yere yazıldığını gör.
- Kontrol listesi onay kutusu gibi boş kalması gereken kutulara yazma. Kök bir numaraya atıf yapıyorsa ama görselde etiket yoksa, ya etiketi yaz ya da kökü görseldeki konum ifadesiyle ("soldaki ekran") kur.
- Aynı görselin aynı kazanımın diğer setinde (ör. OYSS/oyss01/gorseller) özdeş kopyası varsa (md5 aynı), etiketledikten sonra onun üstüne kopyala; atıflar orada da uyumlu olsun.

## Bitirme (her set için)
- `python3 /home/user/arac/denetle.py <set>` → TEMİZ olmalı.
- `python3 /home/user/arac/bas.py <set>` → PDF'ler yeniden basılır; HATA ya da "UYARI: sütuna sığmayan" çıkarsa düzelt (kökü kısalt) ve yeniden bas.
- Her 3-4 sette bir, basılan öğrenci PDF'inin bir sayfasını pymupdf ile PNG'ye çevirip (dpi 70) bak.

## Rapor (son mesajın, kısa)
- Set sayısı, değiştirilen soru sayısı, etiket yazılan görsel sayısı.
- Bilgi taşımayan görseller listesi (gri çizgili sahte metin kartı, tek simge, sorunun çözümüne katkısı olmayan): soru kodu + bir cümle neden. Bunlar Adım B'de yeniden çizilecek; şimdi değiştirme.
- Cevabı belirsizleşebileceği için bilgiyi koruduğun ya da emin olmadığın sorular.
