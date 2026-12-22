# Kesinlik isteyen şekilleri kodla çizme (ilkokul)

1. Liste: `cd /home/user/site-sorulari/ilkokul_havuz && python3 _betikler/guncelle/cizilecek.py <ders>/<n>_sinif <kazanımlar>`.
2. Her madde için `/tmp/w/ciz/<kazanım>/<görsel kodu>.png` üret. Yöntem: SVG/HTML yaz, hazır Playwright Chromium ile PNG al (`require('playwright')`, tek tarayıcı, `deviceScaleFactor: 2`, genişlik ~900 px, beyaz zemin, içerik kadar yükseklik). Bir kazanımın bütün çizimlerini tek betikte yap; ortak parçaları (nesne, kart, grafik, saat, kareli zemin, defter satırı) işlev olarak yaz. Betiği `/tmp/w/ciz/` altında tut.
3. Stil: sade, düz renkli ders kitabı vektörü; ince koyu gri kontur; 6-8 uyumlu orta doygun renk; siyah beyaz baskıda ayırt edilir (renk yanında biçim ya da desen farkı). Gölge ve gradyan yok. Emoji kullanma. Yazılar net sans-serif (DejaVu Sans / Nunito benzeri), Türkçe karakterler doğru, en az 26 px.
4. Çizimler birbirinin aynısı gibi durmasın: nesne, renk ve yerleşimi soruya göre değiştir. Çocuğun tanıyacağı ayrıntı ver; yalnız kutu ve yazıdan oluşan çizim yapma (soru kutu/tablo istiyorsa hariç).
5. Tarifteki bütün sayılar, sıralar ve yazılar birebir. ETİKET satırındaki yazıları da çiz. Cevabı ele veren işaret koyma. Tarif ile soru çelişirse soruyu esas al, raporda söyle.
6. **Kontrol:** her kazanımın çizimlerini tek temas sayfasında birleştirip Read ile bak; sayıları soruyla karşılaştır; taşma, üst üste binme, kesik yazı varsa düzelt.
7. Bitince `python3 _betikler/guncelle/yerlestir.py /tmp/w/ciz/<kazanım>` ile sorulara bağla (yalnız PNG'leri alır; temas sayfasını başka klasöre koy).

Yasak: git, soru metnini değiştirme, `/mnt/project-files` altına yazma, başka ajan başlatma. Kodla iyi çizilemeyecek (sahne, insan) bir tarif varsa çizme; raporda kodunu yaz.
Son mesaj: çizilen sayısı, çizilmeyenler, tarif–soru çelişkileri.

## Hazır parçalar
`_betikler/cizim/` altında önceki sınıfların betikleri duruyor (yalnız oku, `/tmp/w/ciz/<kendi klasörün>/` altına kopyalayıp kullan): `_b1/lib.js`, `m1a/lib.js`, `m2a/lib.js` (sayı blokları, abaküs, para, zar, tablo), `_m2a/lib.js` (3B cisimler, geometri), `_betik_t2/lib.js`+`ortak.js` (kişiler, defter satırı, balon, not, grafik), `_h2/lib.js`+`og.js` (levha, eşya, yapı, saat, grafik). Nesne ve kişileri buralardan al, yeniden yazma. İlk yardım levhasında kırmızı artı değil kırmızı ay kullan.
