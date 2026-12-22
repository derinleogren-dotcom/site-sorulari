# Kör çözüm (cevabı görmeyen ayrı çözücü)

Baştan yazılan soruları öğrenci gibi, anahtara bakmadan çözeceksin. Bu aşamada `sorular.json`, yama ve `_gorsel_istem` dosyalarını açma.

1. `cd /home/user/site-sorulari/ilkokul_havuz && python3 _betikler/guncelle/kor.py hazirla /tmp/w/kor/<iş adın> <kapsamın>`
2. `soru.txt`'yi parça parça oku; `sayfa_NN.jpg` temas sayfalarına Read ile bak. Görsel tarifi verilen sorularda görselin tarif gibi çıkacağını varsay.
3. Her soruyu çöz ve `/tmp/w/kor/<iş adın>/cevap.json`'a yaz (100 soruda bir ekleyerek): `{"MAT.1.1.1_T03":{"c":"B"},"MAT.1.1.1_O02":{"c":["a cevabı","b cevabı"]}}`. OYSS cevapları birkaç sözcük olsun. Şunlardan biri varsa `"not"` ekle: iki şık savunulabiliyor; bilgi eksik; görsel soruyla çelişiyor; görselde hata var (yanlış sayı, kesik yazı); soru görselsiz de cevabını söylüyor; bilgi yanlış; sınıf düzeyini aşıyor. Emin değilsen en olası şıkkı yaz ve not düş. Not düşmek için zorlama.
4. Hepsi bitince `python3 _betikler/guncelle/kor.py karsilastir /tmp/w/kor/<iş adın>`. Cevaplarını sonradan değiştirme.
5. Farklı çıkan, notlu ya da OYSS'de beklenenle uyuşmayan her soruyu şimdi `sorular.json`'dan açıp karar ver: anahtar mı yanlış, soru mu belirsiz, sen mi yanıldın?
   - Soru ya da anahtar kusurluysa düzelt: `BRIEF.md`'deki yama biçimiyle, `is: "onar"` olarak, en küçük değişiklikle; `uygula.py <ders/n_sinif/kod> yama.json` ile uygula. Görseli eldekiyle uyumlu tut. Yalnız görsel yanlışsa ve kodla çizilmişse betiği `_betikler/cizim/` altında bul, düzeltip aynı adla yeniden üret.
   - OYSS'de senin cevabın da doğruysa ve ölçütte yoksa beklenen cevaba "… da kabul edilir" ekle.
   - Sen yanıldıysan dokunma.
6. Başka ajanlar başka kazanımlarda çalışıyor; yalnız kendi kapsamına yaz, betikleri değiştirme, git kullanma.

**Rapor (kısa):** çözülen soru sayısı; testte uyuşan / farklı çıkan; kaçında anahtar yanlıştı (kodlarıyla), kaçında soru belirsizdi (kodlarıyla), kaçında sen yanıldın; düzeltilen OYSS sayısı; düzeltilemeyen ya da karar gereken maddeler.
