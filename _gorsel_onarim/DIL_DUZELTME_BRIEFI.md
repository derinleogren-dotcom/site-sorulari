# Soru dili düzeltme briefi (Mert, 19.12.2026: "soru dillerini düzenle, özellikle 7. ve 8. sınıfta soru kalitesi artmalı")

## Sorun (denetimden)
- Aynı kazanımda soru cümlesi birebir tekrar ediyor: İnkılap %38, Sosyal %14. En sık: "Doğru eşleştirme aşağıdakilerden hangisidir?", "Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?", "Bunlardan hangileri doğrudur?", "“?” yerine aşağıdakilerden hangisi yazılabilir?", "Boş kutuya aşağıdakilerden hangisi yazılmalıdır?", "…öğrenci hangi çıkışa ulaşır?".
- D/Y tanılayıcı ağaç yönergesi 3 sabit metinle 90+ soruda aynen tekrar ediyor ("Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y)…", "Yukarıdaki tanılayıcı ağaçta öğrenci…", "Yukarıdaki etkinlikte Y1'den başlanarak…"). Girişler "Yukarıdaki kavram haritasında…", "Şemanın sol sütununda…", "Bir öğrenci şu…" kalıplarıyla başlıyor.
- Mert'in beğendiği örnek (LGS/Maarif tarzı): giriş gerçek bir durumu anlatır ("Bir öğrenci, demir çivilerin paslanmasına etki eden faktörleri incelemek için dört tüp hazırlıyor… bir hafta sonra… gözlemliyor."), soru cümlesi o duruma özgüdür ("Bu gözlemlerden aşağıdaki sonuçlardan hangisine ulaşılabilir?", "Tablodaki verilere göre hücrenin anodu ve standart hücre potansiyeli aşağıdakilerin hangisinde doğru verilmiştir?").

## Yapılacak (yalnız dil; görsel, cevap ve soru mantığı aynı kalır)
1. Her sorunun `kok` alanını Maarif/LGS diline göre yeniden yaz:
   - Giriş, bir bağlam ya da kaynak sunsun (bir öğrencinin çalışması, bir belge, bir tarihçinin yorumu, bir gazete haberi, bir müze gezisi, bir sınıf tartışması, bir gezi notu…). Kalıp "Yukarıdaki X'te…" ile başlayan girişleri değiştir.
   - Soru cümlesi duruma özgü olsun; içerikteki kişi, belge ya da veriyi ansın ("Ayşe'nin notlarındaki bilgilerden hangisi…", "Bu antlaşma maddelerinden hareketle…").
   - Kazanım içinde aynı soru cümlesi en çok 2 kez; aynı set içinde hiç tekrar yok. Aynı giriş cümlesi kazanım içinde tekrar etmesin.
   - D/Y ağacı, eşleştirme, boş kutu, "?" yerine gibi şablon sorularda yönergeyi her soruda farklı ve doğal yaz, bağlamla birleştir (ör. "Tarih kulübündeki Efe, öğretmeninin hazırladığı doğru-yanlış etkinliğini Y1'den başlayarak çözüyor…").
   - Vurgulu soru cümlesi `<b>…</b>` biçimini ve olumsuz köklerde `<u>…</u>` altı çizili sözcüğü koru.
   - 7. ve 8. sınıfta düzey: kuru bilgi soran kökü ("…hangisidir?" ezber) mümkünse çıkarım, yorum, karşılaştırma, kanıt değerlendirme isteyen köke çevir; ancak doğru şık değişmeyecek ve tek doğru kalacak.
2. `secenekler` sırası, `cevap`, `gorsel`, `cizim`, `mantik`, `zorluk` DEĞİŞMEZ. Şık metnini yalnız dil bozukluğu ya da belirsizlik varsa düzelt; hangi şıkkın doğru olduğu değişmemeli.
3. Görsel kökte anılıyorsa (görselde numara/etiket varsa) bu adlar korunmalı; görselde olmayan bir şeyi kök anmamalı.
4. `acik_uclu` / `parts` maddelerinde de girişleri ve soru cümlelerini aynı ölçütle çeşitlendir; `beklenen` ve `puan` aynı kalır (beklenen, yeni soru cümlesine uymuyorsa yalnız ifadeyi uyarla).
5. Her değişen soruda `dil_surum` alanını 2 yap.
6. Her soruyu değiştirdikten sonra kendin kör çöz: yeni kökle tek doğru cevap hâlâ `cevap` mı? Değilse kökü düzelt.
7. Kazanım klasörüne `denetim/dil_duzeltme_2026-12-19.md` yaz: kaç soru değişti, önce/sonra soru cümlesi tekrar oranı, 3 önce→sonra örneği, kuşkulu kalan sorular.

## Ölçüm
`python3 _gorsel_onarim/soru_dili_tekrar.py` (repo kökünden) kazanım içi birebir tekrar oranını verir. Hedef: %5'in altı.

## Yasak
- Görsel dosyalarına, PDF'lere, git'e dokunma (commit/push yok). Yalnız kapsamındaki `sorular.json` dosyalarını ve denetim raporunu yaz.
- `eski`, `pilot`, `ornek_v2` klasörlerine dokunma.

## Ek (13:25): Mert'in onayladığı referans dil — matematik örneği
Örnek: /mnt/project-files/matematik_dil_ornegi/MAT.7.1.1_ornek_12_soru.md (oku). Kurallar:
- Kök "Görseldeki…/Görselde…/Yukarıdaki…" diye AÇILMAZ. Somut bir durumla başlar (kişi + yer + yaptığı iş): "Erzurum'da bir kış sabahı Ayşe, balkondaki termometreye bakıyor."
- Soru cümlesi görselin türünü adlandırır: "Termometreye göre…", "Panodaki bilgilere göre…", "Tablodaki puanlara göre…", "Haritaya göre…", "Afişteki bilgilere göre…".
- "Buna göre" bir sette en çok birkaç kez.
- Kısa, akıcı, 5-8. sınıf öğrencisinin okuyacağı dil; gereksiz uzunluk yok.
