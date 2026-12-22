SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def kutu(x, y, w, m, b=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="58" rx="7" fill="{"#fff" if b else "#e6f5ef"}" stroke="#15936b" stroke-width="1.8" {"stroke-dasharray=\"6 4\"" if b else ""}/>' + "".join(f'<text x="{x+w/2}" y="{y+(34 if len(m)==1 else 26)+i*18}" font-size="13.5" text-anchor="middle">{t}</text>' for i, t in enumerate(m))
ok = lambda x, y: f'<path d="M{x} {y}h22m-8-6l9 6-9 6" fill="none" stroke="#c01f1f" stroke-width="2.4"/>'
ZINCIR = '<svg viewBox="0 0 660 160" width="172mm">' + kutu(4,8,150,["Yaz kurak geçti,","gölün suyu azaldı."]) + ok(158,37) + kutu(186,8,222,["Karides sayısı ..............................",""],1) + ok(412,37) + kutu(440,8,216,["Yavruların büyümesi ..................",""],1) + kutu(4,92,150,["Yaz kurak geçti,","gölün suyu azaldı."]) + ok(158,121) + kutu(186,92,222,["Tilki yuvalara ...............................",""],1) + ok(412,121) + kutu(440,92,216,["Uçan yavru sayısı ......................",""],1) + '</svg>'
q = lambda s: ("?", s)
E = dict(
 kod="FB.6.3.4", sinif=6, tur="Pekiştirme (konu bitince)", baslik="Pembe Annenin Gri Yavrusu", bicim="İkili çalışma", sure="20 dakika",
 kazanim="Hayvanlarda üreme, büyüme ve gelişme hakkında bilimsel çıkarım yapabilme",
 amac="Hayvanların üreme, büyüme ve gelişmesini gözlem notlarından çıkarmak, yanlış açıklamaları düzeltmek.",
 istem={"FB.6.3.4_E3_G1": "Flamingo breeding colony on a shallow salt lake in Central Anatolia, low hills far behind. In the foreground, left to right: (1) one adult pink flamingo sitting on a cone-shaped mud nest, one single white egg partly visible under it; (2) one tiny fluffy light-grey newly hatched chick with short legs and a short, almost straight beak standing on a second mud nest; (3) one half-grown grey-brown young flamingo with longer legs, about half the adult's height, walking in shallow water; (4) one tall standing adult pink flamingo with long legs and a strongly bent black-tipped beak, bending its neck to feed. Exactly four birds in the foreground, clearly separated. More pink flamingos tiny in the distance. Side view, landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.3.4_E3_G1", en=92, metin="<p>Her yaz binlerce flamingo Tuz Gölü’nde yuva yapar. Belgesel çeken Aras, pembe kuşların arasında gri, tüylü küçük kuşlar görüyor. Yardımcısı “Bunlar başka bir tür olmalı!” diyor.</p><p>Aras ise o gri kuşların flamingo yavrusu olduğunu biliyor. Belgeselin metnini birlikte denetleyeceksiniz.</p>"),
  dict(t="gorev", no=1, tur="Gözle ve karşılaştır", k="Görseldeki yumurtayı, küçük yavruyu, büyük yavruyu ve ergini inceleyiniz. Tabloyu gördüklerinizle doldurunuz.",
       tablo=dict(yuk=25, gen=["50%", "50%"], bas=["Yavrunun ergine benzeyen iki özelliği", "Yavrunun erginden farklı iki özelliği"], satir=[[q("İki bacağı ve kanatları var; tüylü, gagalı bir kuş."), q("Rengi gri; boyu küçük, bacakları kısa, gagası daha az kıvrık.")]])),
  dict(t="gorev", no=2, tur="Karar ver", k="Flamingo yavrusu başkalaşım geçirir mi? Kararınızı 1. görevdeki gözlemlerle gerekçelendiriniz.", satir=3,
       cev="Geçirmez. Yavru yumurtadan ergine benzeyen küçük bir kuş olarak çıkar; büyürken boyu uzar, rengi ve gagası değişir ama vücut yapısı baştan kurulmaz. Yalnız renk değişimi başkalaşım değildir."),
  dict(t="gorev", no=3, tur="Araziye yerleştir", k="Aras’ın defterindeki yedi hayvanı uygun kutulara yazınız.",
       ciz='<div style="font-size:9.8pt;line-height:1.5;background:#f5f8f7;padding:1.6mm 3mm;border-radius:1.5mm"><b>Flamingo:</b> Yumurtadan ergine benzeyen yavru çıkar. · <b>Tilki:</b> Yavrusu anne sütü emer. · <b>Gece kurbağası:</b> Yumurtadan kuyruklu, solungaçlı yavru çıkar. · <b>Kertenkele:</b> Yumurtadan küçük bir kertenkele çıkar. · <b>Kelebek:</b> Yumurtadan tırtıl çıkar. · <b>Tarla faresi:</b> Tüysüz yavrular doğurur. · <b>Uğur böceği:</b> Yumurtadan kanatsız larva çıkar.</div>',
       tablo=dict(yuk=21, gen=["42mm", "", ""], bas=["", "Yumurtayla çoğalır", "Doğurarak çoğalır"], satir=[
        ["<b>Başkalaşım geçirir</b>", q("Gece kurbağası, kelebek, uğur böceği"), q("Bu notlarda örneği yok.")],
        ["<b>Başkalaşım geçirmez</b>", q("Flamingo, kertenkele"), q("Tilki, tarla faresi")]])),
 ],[
  dict(t="gorev", no=4, tur="Neden sonuç zinciri", k="Aşağıdaki iki arazi notunu okuyunuz. Boş kutuları “arttı, azaldı, yavaşladı, ulaştı” gibi sözcüklerle tamamlayınız.",
       ciz='<div class="kar" style="--k:2;margin-bottom:2.4mm"><div><h4>1. not · Besin</h4><p>Flamingolar suda yaşayan küçük karideslerle beslenir. Göl küçülünce karidesin yaşayacağı yer de daralır.</p></div><div><h4>2. not · Güvenlik</h4><p>Yuvalar suyla çevrili adacıklardadır. Su çekilince tilki yuvalara yürüyerek gelebilir.</p></div></div>' + ZINCIR,
       cev="1. zincir: Karides sayısı azaldı → yavruların büyümesi yavaşladı. 2. zincir: Tilki yuvalara ulaştı → uçan yavru sayısı azaldı."),
  dict(t="gorev", no=5, tur="Metni düzelt", k="Belgeselin metnindeki üç cümlede de hata var. Hatalı bölümün altını çizip cümlenin doğrusunu yazınız.",
       tablo=dict(yuk=19, gen=["76mm", ""], bas=["Metindeki cümle", "Doğrusu"], satir=[
        ["“Flamingo, yavrusunu <b>doğurur</b> ve çamurdan yuvada büyütür.”".replace("<b>","").replace("</b>",""), q("Flamingo yumurtlar; yavru, yuvadaki yumurtadan çıkar.")],
        ["“Tırtıl büyür, büyür, kanatlanır ve kelebek olur; pupa evresi yoktur.”", q("Tırtıl önce pupa olur, kelebek pupadan çıkar.")],
        ["“Yavrunun boyunun uzaması ve kütlesinin artması gelişmedir; uçmayı öğrenmesi büyümedir.”", q("Boyun ve kütlenin artması büyümedir; uçma gibi yeni yetenekler kazanması gelişmedir.")]])),
  dict(t="gorev", no=6, tur="Belgeseli bitir", k="Yavru flamingoların sağlıklı büyümesi için hangi iki koşul korunmalıdır? Belgeselin son karesini çizip altına iki cümle yazınız.", kutu=58, satir=3,
       cev="Örnek: Gölde yeterince su olmalı; çünkü besinleri suda yaşar. Yuvalar rahatsız edilmemeli ve yırtıcılardan uzak kalmalı; çünkü yavrular henüz uçamaz. Uygun sıcaklık, temiz su da kabul edilir."),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) nitelikleri tanımlama (1, 3), b) veri toplama ve kaydetme (1, 4), c) yorumlama ve değerlendirme (2, 4, 5, 6)."),
  ("Uygulama", ["8 dk: 1–3. görev; ikililer önce görseli birlikte konuşur.", "8 dk: 4 ve 5. görev.", "4 dk: 6. görev; birkaç ikili metnini seslendirir."]),
  ("Kabul edilen farklı yanıtlar", ["1. görev: Görselde gerçekten görülen her benzerlik ve fark kabul edilir. Görsel henüz yoksa sınıfa ergin ve yavru flamingo fotoğrafı gösteriniz.", "3. görev: Boş kalan kutuya çizgi çekilebilir.", "4. görev: “Azaldı” yerine “düştü”, “geldi” gibi sözcükler uygundur."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Rengi değişen her yavru başkalaşım geçirir.” Sorunuz: Civcivin sarı tüyleri değişince vücut yapısı da değişir mi?", "“Yumurtadan çıkan her hayvan başkalaşım geçirir.” Sorunuz: Kertenkele hangi kutuda?", "“Büyüme ile gelişme aynı şeydir.” Sorunuz: Uçmayı öğrenen yavrunun boyu o gün uzadı mı?"]),
  ("Kapsam", "İç ve dış döllenme, iç ve dış gelişme bu düzeyde verilmez. Doğurarak ve yumurtayla çoğalma kısaca ele alınır."),
  ("Puanlama", "1. görev 4, 2. görev 2, 3. görev 7, 4. görev 4, 5. görev 3 puan; toplam 20 puan. 6. görev sınıfta paylaşılır."),
  ("Destek", "3. görevde önce yalnız “yumurta mı, doğum mu?” ayrımını yaptırınız; sonra yavrunun ergine benzeyip benzemediğini sorunuz."),
  ("Zenginleştirme", "Bir hayvan seçip yaşam döngüsünü ve büyümesini etkileyen iki koşulu bir belgesel karesi olarak çizsinler."),
  ("Dayanak", "Program FB.6.3.4. Tuz Gölü flamingoların kuluçka alanıdır; suyun çekildiği yazlarda yavru ölümleri basına yansımıştır. Flamingo çamur yuvaya genellikle tek yumurta bırakır, gri yavru birkaç yılda pembeleşir. Aras ve arazi notları kurgudur."),
 ])
