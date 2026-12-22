SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def olcek():
    s = '<svg viewBox="0 0 640 196" width="150mm"><g font-size="12.5">'
    for ox, t in [(60, "Dünya’da"), (360, "Ay’da")]:
        s += f'<rect x="{ox+60}" y="10" width="76" height="158" rx="7" fill="#f7fafb" stroke="#456" stroke-width="2"/><path d="M{ox+98} 10V2" stroke="#456" stroke-width="4"/>'
        for i in range(8): s += f'<path d="M{ox+60} {22+i*19}h20" stroke="#333" stroke-width="1.8"/><text x="{ox+86}" y="{26+i*19}">{i*10}</text>'
        s += f'<text x="{ox+118}" y="26">N</text><text x="{ox+98}" y="189" text-anchor="middle" font-size="14" font-weight="700">{t}</text>'
    s += '<path d="M118 79l-14-6v12z" fill="#c01f1f"/><path d="M84 79h20" stroke="#c01f1f" stroke-width="2.4"/><text x="80" y="74" text-anchor="end" fill="#c01f1f">Un paketi</text><text x="80" y="90" text-anchor="end" fill="#c01f1f">30 N</text>'
    return s + "</g></svg>"
E = dict(
 kod="FB.5.2.3", sinif=5, tur="Yapılandırma (konu sırasında)", baslik="Ay Mutfağında Şaşıran Aşçı", bicim="İkili çalışma", sure="35 dakika",
 kazanim="Kütle ve ağırlık kavramlarını karşılaştırabilme",
 amac="Kütle ile ağırlığın benzer ve farklı yönlerini ölçüm sonuçlarından kendimiz bulmak.",
 istem={"FB.5.2.3_E2_G1": "One wide picture split into two kitchens side by side, same camera distance. LEFT half: a cosy kitchen on Earth, through the window green hills and a blue sky. RIGHT half: a kitchen inside a Moon base, through the round window grey craters and a black sky. In EACH kitchen, on the counter: one equal-arm balance scale with a closed white flour sack on its left pan and the same three metal weights on its right pan; both balances are perfectly level. In EACH kitchen, hanging from the ceiling: one identical coil spring with an identical closed white flour sack hanging on it. In the LEFT kitchen the hanging spring is stretched very long and the sack hangs low; in the RIGHT kitchen the spring is stretched only a little and the sack hangs high. In the right kitchen a woman chef in a white hat looks up at the short spring, surprised." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.2.3_E2_G1", en=92, metin="<p>Yıl 2060. Aşçı Meral, Ay’daki bir üssün mutfağında işe başlıyor. Dünya’dan getirdiği kapalı un paketini burada yeniden ölçüyor. İki araçtan biri onu çok şaşırtıyor.</p><p><b>Eşit kollu terazi</b> kütleyi, <b>dinamometre</b> ağırlığı ölçer. Dinamometrenin içinde yay vardır.</p>"),
  dict(t="gorev", no=1, tur="İki mutfağı karşılaştır", k="Resimdeki teraziye ve yaya bakınız. Ay’daki mutfakta aynı kalana “aynı”, değişene “farklı” yazıp gördüğünüzü anlatınız.",
       tablo=dict(yuk=11.5, gen=["36mm", "30mm", ""], bas=["Araç", "Aynı mı, farklı mı?", "Ne gördünüz?"], satir=[
        ["Eşit kollu terazi", ("?", "Aynı"), ("?", "İki mutfakta da un paketi aynı metal kütlelerle dengede.")],
        ["Yay", ("?", "Farklı"), ("?", "Ay’daki yay daha az uzamış, paket daha yukarıda.")]])),
  dict(t="gorev", no=2, tur="Verileri tamamla", k="Meral, dört kapalı paketi iki yerde de ölçtü. Düzeni bulup boşlukları doldurunuz.",
       tablo=dict(yuk=8.8, gen=["36mm", "", "", "", ""], bas=["Paket", "Dünya’da kütle (kg)", "Ay’da kütle (kg)", "Dünya’da ağırlık (N)", "Ay’da ağırlık (N)"], satir=[
        ["Un", ("o", "3"), ("o", "3"), ("o", "30"), ("o", "5")],
        ["Pirinç", "6", ("?", "6"), "60", "10"],
        ["Mercimek", "9", "9", ("?", "90"), "15"],
        ["Su bidonu", "12", ("?", "12"), "120", ("?", "20")]])),
  dict(t="gorev", no=3, tur="Göstergeyi çiz", k="Un paketinin Dünya’daki göstergesi çizilmiş. Un paketinin Ay’daki, pirinç paketinin de iki yerdeki göstergesini çiziniz. Her göstergenin yanına paketin adını yazınız.", ciz=olcek(),
       cev="Un, Ay’da: 5 N (0 ile 10’un tam ortası). Pirinç, Dünya’da: 60 N. Pirinç, Ay’da: 10 N."),
 ],[
  dict(t="gorev", no=4, tur="Kuralını yaz", k="Bir paket Dünya’dan Ay’a götürülünce kütlesi ve ağırlığı ne olur? İki cümleyle yazınız ve tablodan birer sayı kullanınız.", satir=4,
       cev="Kütlesi değişmez; un iki yerde de 3 kg’dır. Ağırlığı azalır, yaklaşık altıda birine iner; unun ağırlığı 30 N’dan 5 N’a düşer."),
  dict(t="gorev", no=5, tur="Benzerlik ve farklılıkları listele", k="Özelliklerin numaralarını uygun bölmeye yazınız.<span style='font-weight:400;display:grid;grid-template-columns:1fr 1fr;margin-top:1mm'><span><b>1</b> Birimi kilogramdır.</span><span><b>2</b> Birimi newtondur.</span><span><b>3</b> Eşit kollu teraziyle ölçülür.</span><span><b>4</b> Dinamometreyle ölçülür.</span><span><b>5</b> Ölçülüp sayıyla yazılır.</span><span><b>6</b> Dünya’da ve Ay’da aynıdır.</span><span><b>7</b> Dünya’da ve Ay’da farklıdır.</span><span><b>8</b> Pakete un eklenince artar.</span></span>",
       tablo=dict(yuk=17, gen=["33%", "34%", "33%"], bas=["Yalnız kütle", "İkisi de", "Yalnız ağırlık"], satir=[[("?", "1, 3, 6"), ("?", "5, 8"), ("?", "2, 4, 7")]])),
  dict(t="gorev", no=6, tur="Kuralını sına", k="Mutfağa iki yeni durum geldi. Kuralınızı ve 2. görevdeki düzeni kullanarak tabloyu doldurunuz.",
       tablo=dict(yuk=13, gen=["84mm", "", ""], bas=["Yeni durum", "Ay’da kütlesi (kg)", "Ay’da ağırlığı (N)"], satir=[
        ["Dünya’da 15 kg ve 150 N ölçülen yağ tenekesi, açılmadan Ay’a getirildi.", ("?", "15"), ("?", "25")],
        ["6 kg’lık pirinç paketinin <b>yarısı</b> Ay’da pişirildi. Pakette kalan pirinç ölçüldü.", ("?", "3"), ("?", "5")]])),
  dict(t="gorev", no=7, tur="Hatayı düzelt", k="Meral’in çırağı not bırakmış: “Pirinç Dünya’da 60 N, burada 10 N çıktı. Yolda pirincin çoğu kaybolmuş, 60 kişilik yemek yapamayız!” Çırağa hatasını açıklayan kısa bir not yazınız.", satir=4,
       cev="Pirinç kaybolmadı. Azalan, pirincin ağırlığıdır; Ay cisimleri Dünya’dan daha küçük bir kuvvetle çeker. Pirincin kütlesi yine 6 kg’dır, aynı sayıda insana yeter."),
  dict(t="gorev", no=8, tur="Çıkış sorusu", k="Ay’da tarif için tam 3 kg un gerekiyor. Meral hangi aracı kullansın? Nedenini yazınız.", satir=3,
       cev="Eşit kollu terazi. Terazi kütleyi ölçer ve Ay’da da aynı sonucu verir. (Dinamometreyle ölçülürse 30 N değil 5 N aranmalıdır.)"),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "Özellikleri belirleme (1–4. görev), benzerlikleri ve farklılıkları listeleme (5. görev), yeni durumda kullanma (6–8. görev)."),
  ("Uygulama", ["13 dk: 1–3. görev ikili yapılır.", "7 dk: 4. görevde herkes önce kendi cümlesini yazar, sonra eşiyle karşılaştırır.", "15 dk: 5–8. görev."]),
  ("Sınıfta araç varsa", "3. görevden önce bir kalem kutusunun kütlesini teraziyle, ağırlığını dinamometreyle ölçtürünüz; iki aracın farklı şeyleri ölçtüğünü görürler."),
  ("Dikkat", "“Kütle değişmez, ağırlık değişir” kuralını siz söylemeyiniz; 4. görevde kendileri yazar. Kütle çekim kuvveti kavramına ve başka gezegenlere girilmez."),
  ("Kabul edilen farklı yanıtlar", ["4. görevde “altıda biri” yerine “çok azalır” ve doğru sayı yeterlidir.", "8. görevde “Dinamometre, ama 5 N’ı gösterene kadar” yanıtı da doğrudur."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Ay’da cisimlerin kütlesi azalır.” Sorunuz: Terazinin karşı kefesindeki metal kütleler değişti mi?", "“Kütle hiçbir durumda değişmez.” Sorunuz: 6. görevde pirincin yarısı pişince ne oldu?", "“Kilogram ağırlık birimidir.” Sorunuz: Tabloda dinamometre hangi birimle okunmuş?"]),
  ("İsteğe bağlı puanlama", "Veriyi tamamlama (2, 3), kuralı yazma (4, 5) ve sınama (6, 7) için 1–3 puan; toplam 9 puan."),
  ("Destek", "2. görevde önce yalnız kütle sütunlarını, sonra yalnız ağırlık sütunlarını kâğıtla kapatarak okutunuz."),
  ("Zenginleştirme", "Dünya’da bir cisim yüksek dağın tepesinde tartılsa ağırlığının çok az değişeceğini söyleyip kütlesinin ne olacağını sorunuz."),
  ("Dayanak", "Program FB.5.2.3. Öykü ve ölçümler kurgudur. Ağırlıklar, 1 kg için Dünya’da yaklaşık 10 N alınarak ve Ay’da bunun altıda biri olarak hesaplanmıştır."),
 ])
