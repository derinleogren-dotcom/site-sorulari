# Fen 7-8 · soru soru denetim ve onarım briefi (22.12.2026)

Önce oku: `/mnt/project-files/fewrite_motorlar/soru-yazim-motoru/SKILL.md` (§2-§10; çelişkide o geçerli) ve bu dosya.
Çıta: Mert'in onayladığı örnekler `/mnt/project-files/asama5_skill_v2/ornekler/Ornek_1-3_ilk_taslak.pdf` (bir kez bak).
Çalışma yeri: `/home/user/site-sorulari/ortaokul_fen`. Kaynak dosya her kazanımın `sorular.py`'si (KOD, AD, CIZ, GEM, T, O; biçim `_arac/kur2.py` başında). site.json ve oyss.json üretilir, elle değiştirme.

## Her kazanım için sıra
1. `python3 _arac/oku.py <klasör> T` ve `... O`: 65 sorunun **hepsini** oku. Çıktı uzunsa dosyaya yazıp parça parça oku.
2. `python3 _arac/kur2.py <klasör> --denetle`: biçim kusurlarını listeler.
3. Her soruya karar ver: `birak` / `onar` / `yenile` (skill §10).
   - Cevaba bakmadan çöz; ikinci savunulabilir şık, yanlış bilim, tutmayan sayı varsa düzelt.
   - Kod görseline bağlı soruda görseli Read ile aç; görsel ile metin aynı şeyi söylüyor mu, okunuyor mu bak.
   - Doğru şık belirgin uzunsa kısalt ya da çeldiricileri aynı yapıya getir (doldurma söz ekleme).
   - Aynı kazanım içinde (test+OYSS) aynı kurgu + aynı uyaran türü + aynı bağlam alanı tekrar ediyorsa birini `yenile`: yeni kurgu (KG1-KG18) ve yeni bağlam. Yalnız ad/sayı değişikliği yenileme değildir.
   - Ezber, tek adımlı okuma, süs bağlam, süs görsel: `yenile`.
   - İyi soruya dokunma. Yenileme oranı ölçü değil; gerekiyorsa 2, gerekiyorsa 15 soru.
4. OYSS: her alt soru "-ınız/-iniz" görev cümlesi; alt soru başına en çok 2 görev; yargı kökte verilmez; kısmi puan o soruya özgü.
5. `--denetle` TEMİZ olunca `python3 _arac/kur2.py <klasör> --pdfsiz`. `--zorla` YASAK.

## Görsel
- Var olan GEM istemleri üretime gönderildi: istemi değiştirme, anahtarı başka soruya verme. İstem soruyla çelişiyorsa ya da soru yenileniyorsa **yeni anahtar** aç (P70'ten başla), eskisini GEM'den sil.
- Yeni sahne/organ/canlı/düzenek görseli: GEM (İngilizce istem, yazı-sayı-harf yok, cevabı sızdıran ögenin gösterilmeyeceği açık). Veri grafiği ve veri tablosu: CIZ, çizdikten sonra Read ile bak.
- Aşağıdaki istemler başka bir istemin benzeri olduğu için üretime gönderilmedi; bu soruları yeni sahneyle `yenile`: FB.7.3.6 P40 ve P38, FB.7.3.8 P43, FB.7.3.3 P38, FB.7.1.4 P35, F.8.2.2.3 P33, F.8.2.3.1 P22, F.8.4.4.1 P42, F.8.4.5.2 P38, F.8.4.5.1 P38, F.8.4.3.1 P31, F.8.4.4.6 P47.
- Her görsel tek soruda; test görselli oranı ≥ %60.

## Yazım
Yeni ya da onarılan soruya `kurgu="KG.."` ekle; görselliyse `islev="Öğrenci … bilgisini yalnız görselden alır."`. `tip`, `kalip`, `z` korunur ya da doğru değere çekilir. Sayı 50 + 15 kalır. Kapsam: 7. sınıf `/tmp/fen.txt` (program 2026) ve `/mnt/project-files/meb_belgeleri/yillik_planlar/okunur/Fen_7.md`; 8. sınıf 2018 programı (`Fen_8.md`). Program dışına çıkma.
Kök dili: kişi/yer/amaç taşıyan durumla açılır, "Görselde/Şekilde/Tabloda" ile açılmaz, kalın soru cümlesi cevabı sezdirmez.
Değişiklikleri küçük Python betikleriyle ya da Edit ile yap; betiklerini `/tmp/w/<KOD>/` altına koy. Yalnız sana verilen klasörlere yaz. `/mnt/project-files`'a YAZMA (dosya sınırı). Git komutu çalıştırma. Alt ajan başlatma.

## Dönüş (yalnız bu)
Kazanım başına tek satır: KOD · birak/onar/yenile sayıları · düzelttiğin gerçek hata (yanlış cevap, bilim hatası, görsel uyuşmazlığı) kısa · silinen GEM anahtarları · yeni GEM anahtarları. Yapmadığın kontrolü yapıldı diye yazma.
