# Sahne ve nesne görsellerini kodla çizme (ilkokul)

Bunlar önce Gemini'ye yazılmıştı; hızlansın diye kendimiz çiziyoruz. Yanlarında Gemini'nin ders kitabı çizimleri duracağı için **resim gibi** görünmeliler, şema gibi değil.

1. Liste: `cd /home/user/site-sorulari/ilkokul_havuz && python3 _betikler/guncelle/kendim.py <kazanımlar>`. TARİF İngilizcedir; soru ve cevap altındadır.
2. Betiklerini `/tmp/w/ciz/<iş adın>/` altına yaz. SVG'yi hazır Playwright Chromium ile PNG'ye çevir (`require('playwright')`, tek tarayıcı açıp hepsini bas, `deviceScaleFactor: 2`, genişlik 900 px, yükseklik 500-650 px; tek nesnede 600x500 yeter). Çıktı: `/tmp/w/ciz/<iş adın>/png/<görsel kodu>.png`, klasörde yalnız bunlar olsun.
3. **Hazır parçalar** (oku, kopyala, yeniden yazma): `_betikler/cizim/` altında `s4a/nes.js` (yaklaşık 100 nesne), `_h2/og.js` (eşya, yapı, levha), `_betik_t2/lib.js` + `ortak.js` (kişiler), `d4`, `f4a`-`f4c` (doğa, deney), `t4d/a0.js`, `t4f/obj.js`, `m4j/f`, `m2a`, `m1a`. **En iyileri yeni 1. sınıf partileri:** `sahne_02/p.js`+`o.js`+`h.js` (eklemli kişi, nesne, hayvan), `sahne_01/lib.js`+`nes.js`, `sahne_06/kod/k.js`+`s.js` (pozlu çocuk ve yetişkin, oda, sokak), `sahne_04/h.js`, `sahne_05/lib.js`+`hay.js`, `sahne_03/n.js`. Bunların çizgisini ve renklerini sürdür. Önce işine yarayanları listele. Eksik olanı aynı çizgide yeni işlev olarak yaz.
4. **Görünüm:**
   - Düz renk; her nesnede iki ton (ana renk + bir ton koyusu bölge) ve ince koyu gri kontur (#3a3a3a, 2-3 px, yuvarlak uç). Gradyan, bulanıklık, parlaklık, emoji yok.
   - Sahne tuvali doldurur: zemin, duvar ya da ufuk ve tarifte geçen arka plan ögeleri çizilir; nesneler zemine oturur, havada durmaz, masadaki şey masanın üstünde durur. Uzak küçük, yakın büyük.
   - Biçimler yaklaşık daire ve dikdörtgenden ibaret kalmasın: eğri (`C`, `Q`) yollarla tanınır siluet çiz. Hayvanda kulak, kuyruk, ayak, desen; bitkide yaprak damarı; araçta cam, teker, far olsun. 1. sınıf çocuğu yazısız tanıyabilmeli.
   - Kişi varsa oranları doğal, yüzü dost, eli nesneyi gerçekten tutuyor.
   - Aynı kazanımda iki görsel birbirinin şablonu gibi durmaz: açı, yerleşim, renk ve mekân değişir.
   - Siyah beyaz baskıda da ayırt edilir.
5. Sayı, sıra, yön, renk ve durum tarifle birebir. Görselde **yazı ve rakam yok**; yalnız ETİKET satırında istenenler (DejaVu Sans Bold, en az 26 px) yazılır. "N. resim/kart" diyen soruda paneller altına numara koy. Tarif soruyla çelişirse soruyu esas al. Cevabı ele veren işaret koyma. Bayrak, kişi ve dinî içerikte tarifteki yasaklara uy. İlk yardım işareti kırmızı aydır.
6. **Kontrol:** çizimleri 6'lı temas sayfalarında (her biri en az 600 px geniş) Read ile gör. Her biri için sor: nesne hemen tanınıyor mu, sayılar tutuyor mu, soru bu resimle doğru cevaba gidiyor mu, ders kitabına konur mu? Hayırsa düzelt, yeniden bak.
7. İki denemede iyi çıkmayanı (karmaşık insan sahnesi, ince mimari vb.) çizme: kodunu ve bir cümle nedenini `/tmp/w/ciz/<iş adın>/birak.txt`'ye yaz; Gemini'ye geri verilecek. Kötü çizimi teslim etme, ama kolay diye de bırakma; hedef en az %90'ını çizmek.
8. Bağla: `python3 _betikler/guncelle/yerlestir.py /tmp/w/ciz/<iş adın>/png --cizim`.

Yasak: git, soru metnini değiştirme, `/mnt/project-files` altına yazma, başka ajan başlatma, dosya silme, kapsam dışına yazma.
Rapor (en çok 10 satır): çizilen sayısı, bırakılan kodlar, tarif-soru çelişkileri.


## Kişili sahneler (kisi.js)
Önce `_betikler/cizim/kisi.js` ve `_betikler/cizim/arkaplan.js` dosyalarının başındaki açıklamayı oku; kişi ve fonları onlardan kur, yeniden yazma. Örnek: `_betikler/cizim/sahne_d01/`. İki dosyayı DEĞİŞTİRME (başka ajanlar da kullanıyor); yeni parçaları kendi klasöründe yaz.
- Kollar göğse çok yakınken dirsek yana kabarır: `dirsek:'asagi'` ver. Kavuşuk kol, eğilme, yatma, kucakta bebek, sarılma, bisiklet, tekerlekli sandalye, meslek giysileri hazır; başlıktaki listeye bak. "Düşünceli" yerine `normal` + `goz:'asagi'`.
- Aynı kazanımın görsellerinde fon, kişi (saç, giysi, yaş) ve kadraj değişsin; art arda iki görsel birbirine benzemesin.
- Ön planda en çok 4-5 kişi; kalabalıkta arkadakiler küçülür.
- Duruş doğal çıkmıyorsa üç denemeden sonra bırak, kodu `birak.txt`ye yaz; kötü görsel bağlama.
- Listeyi /tmp/w/ciz/<iş adın>/ içine yaz, ortak /tmp adlarını kullanma.
