---
name: denetim-motoru
description: Soruyu ve sayfayı baskıdan önce denetler; geçmeyen basılmaz. Soruları cevapsız pakete döküp yazmayana çözdürür, anahtarla karşılaştırır, geçeni mühürler; öğrenci ve öğretmen PDF'sinde eksik soru, bozuk grafik, sızmış cevap, taşan yazı, yanlış sayfa ve test numarası arar. Kullanıcı "denetle", "kontrol et", "baskıya hazır mı", "PDF'ye bak", "hata var mı", "cevap anahtarı doğru mu", "soruları çöz bakalım", "basmadan önce", "dağıtabilir miyim" dediğinde ve bir test, deneme, yazılı, etkinlik ya da bölüm PDF'si teslim edilecekken her zaman bu skill'i kullan.
---

# Denetim Motoru

Üç kapı var: **soru, görsel, sayfa.** Kurallar ve yaşanmış kusurlar: `references/Denetim_Katalogu.md`. Komutlar FeWrite klasöründe çalışır (`python3 standart/araclar/denetim.py …`; skill kuruluysa `scripts/denetim.py`).

## Sıra

1. **Kapıya bak**
   ```bash
   python3 standart/araclar/denetim.py kapi 10-1
   ```
   `10-1` yerine konu (`10-1-6`), soru (`10-1-6/613`), içerik dosyası (`.md`) ya da test (`.json`) yazılabilir. Hepsi mühürlüyse 4. adıma geç.
2. **Cevapsız paket çıkar:** `denetim.py paket 10-1`. Yalnız mühürsüz sorular girer. Paketi soruyu **yazmayan** çözer: Claude yazdıysa Codex'e ortak günlükten haber ver (`Haber: Codex`, paket dosyasının adıyla). Kullanıcı isterse temiz bir alt ajan da çözebilir; ona yalnız paket dosyası verilir.
3. **İşle:** `denetim.py isle denetim/10-1_cevaplar.json --kim Codex`. Geçen mühürlenir. Kalan soruda iki görüş tartışılır; soru düzeltilirse paket yeniden çıkar. Anlaşılamazsa iki görüş birer cümleyle kullanıcıya sunulur. Çözen "K: kimyasız çözülür" dediyse soru mühürlenmez. Eleştiri tartışmalıysa üç denetçi oylar (katalog S6): kimya bilmeyen çözücü, kimya öğretmeni ve MEB'deki karşılığını arayan. En az ikisi haklı derse soru yeniden yazılır. Eleştiri çürürse `sorun` boşaltılır, gerekçe günlüğe yazılır, `isle` yeniden çalışır.
4. **Çizimlere bak:** Görsel Motoru'nun ölçümü ve büyütülmüş prova.
5. **PDF'yi denetle**
   ```bash
   python3 standart/araclar/denetim.py pdf Ogrenci.pdf Ogretmen.pdf --icerik 10-1 --levha $TMPDIR/levha
   ```
   ✗ satırlarını düzelttir. Sonra **bütün levhalara gözle bak**; şüpheli sayfayı büyüt. Makine yalnız yazıyı görür, çizimin doğru olduğunu görmez.
6. **Sonucu yaz:** "Basılabilir" ya da "basılmaz". Basılmazsa hangi sayfa, hangi soru, ne yapılacak; en önemlisi üstte. Codex düzeltecekse günlüğe yaz.

## Codex çözüyorsa

Paket dosyasını oku, havuza, çözüme ve `icerik-yonergesi/` dosyalarına bakma (cevaplar orada). Her soruya harf yaz; katalogdaki yedi kusurdan birini görürsen `sorun` alanına tek cümle yaz. Her soruyu bir kez de kimya bilmeyen biri gibi çöz: doğru seçenek kimyasız kesin bulunuyorsa `sorun` alanına "K: …" yaz. Emin olmadığın soruyu geçirme. Bitince `isle` komutunu çalıştır ve sonucu günlüğe yaz.

## Kurallar

- Mührü elle yazma, `muhurler.json` dosyasını düzenleme; mühür yalnız `isle` ile basılır.
- Geçmeyen soruyu baskıdan çıkarmak ya da yenisiyle değiştirmek kullanıcının kararıdır.
- Yeni tür bir kusur bulursan kataloğun kusur defterine bir satır ekle; makine yakalayabiliyorsa `denetim.py`'ye kontrol yaz.
- "Kaç soru denetlendi?" sorusuna `denetim.py durum`. Mühürsüz soru yanlış demek değildir.
