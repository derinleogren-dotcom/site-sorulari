SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
MASA = '<path d="M90 60H590v12H90z" fill="#d9b27a" stroke="#7a5a30" stroke-width="1.6"/><path d="M120 72v88M560 72v88" stroke="#7a5a30" stroke-width="7"/><path d="M340 60v-5" stroke="#c01f1f" stroke-width="3"/><path d="M60 162H620" stroke="#777" stroke-width="2"/><rect x="312" y="34" width="56" height="16" rx="4" fill="#15936b" stroke="#0b5e44"/><rect x="322" y="24" width="36" height="11" rx="3" fill="#bfe3d5" stroke="#0b5e44"/><circle cx="325" cy="53" r="7" fill="#444"/><circle cx="355" cy="53" r="7" fill="#444"/>'
YARIM = f'<svg viewBox="0 0 680 172" preserveAspectRatio="xMidYMid meet">{MASA}<text x="340" y="88" font-size="12" text-anchor="middle" fill="#c01f1f">Başlangıç çizgisi</text></svg>'
TAM = f'<svg viewBox="0 0 680 172" width="150mm">{MASA}<g fill="none" stroke="#333" stroke-width="1.6"><path d="M312 44H92M368 44H588"/><path d="M80 54V104M600 54V104"/></g><circle cx="90" cy="54" r="10" fill="#eee" stroke="#333" stroke-width="2"/><circle cx="590" cy="54" r="10" fill="#eee" stroke="#333" stroke-width="2"/><path d="M64 104h32l-5 34H69zM584 104h32l-5 34h-22z" fill="#fff" stroke="#333" stroke-width="1.8"/><g fill="#2f6fb0"><circle cx="74" cy="131" r="4"/><circle cx="84" cy="131" r="4"/><circle cx="79" cy="123" r="4"/><circle cx="594" cy="131" r="4"/><circle cx="604" cy="131" r="4"/><circle cx="599" cy="123" r="4"/></g><path d="M300 30H250m9-5l-9 5 9 5M380 30H430m-9-5l9 5-9 5" fill="none" stroke="#c01f1f" stroke-width="2.4"/><g font-size="12"><text x="200" y="26" fill="#c01f1f">Kuvvet</text><text x="438" y="26" fill="#c01f1f">Kuvvet</text><text x="110" y="34">Makara</text><text x="24" y="154">Bardak, bilyeler</text></g></svg>'
E = dict(
 kod="FB.6.2.2", sinif=6, tur="Deney", baslik="Sahanın Üstünde Duran Kamera", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Dengelenmiş ve dengelenmemiş kuvvetlerin etkisi altındaki bir cismin hareketine yönelik deney yapabilme",
 amac="Duran bir cismin hangi kuvvetlerle durmaya devam ettiğini, hangileriyle harekete geçtiğini deneyle bulmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.2.2_E4_G1", en=84, metin="<p>Büyük stadyumlarda maçı, kablolarla sahanın üstünde gezdirilen bir kamera çeker. Kabloları motorlar çeker. Kamera bir an havada durur, bir an sonra kaleye doğru gider.</p><p>Kamera operatörü Selin’in sorusu şu: Motorlar çekmeyi sürdürürken kamera nasıl durabiliyor?</p>"),
  dict(t="iki", b=[
   dict(t="guv", m=["Arabayı masanın kenarında yakalayacak bir görevli seçiniz.", "Yere düşen bilyeyi hemen toplayınız; basan kayar.", "Ayaklarınızı bardakların altına koymayınız."]),
   dict(t="mal", m=["1 oyuncak araba (kolay yuvarlanan)", "2 makara, 2 parça ip (yaklaşık 80’er cm)", "2 özdeş karton bardak, 40 özdeş bilye", "Bant, cetvel, renkli kalem"])]),
  dict(t="gorev", no=1, tur="Düzeneğini tasarla", k="Araba, kamera olacak. İki yana bardaklarla çeken bir düzenek çiziniz; arabaya etki eden iki kuvveti okla gösteriniz.", kutu=58, zemin=YARIM, kutu_gizle=1,
       cev="Arabanın iki ucuna birer ip bağlanır. İpler masanın iki kenarındaki makaralardan geçer, uçlarına birer bardak asılır. Oklar arabadan iki yana doğrudur." + f'<div class="cz">{TAM}</div>'),
  dict(t="gorev", no=2, tur="Hipotez kur", k="Tahmininizi iki cümleyle yazınız: “İki bardaktaki bilyeler eşitse araba …” ve “Bir bardakta daha çok bilye varsa araba …”", satir=3,
       cev="Bilyeler eşitse araba durmaya devam eder. Bir bardakta daha çok bilye varsa araba o yana doğru harekete geçer. (Yanlış tahmin de sınanacağı için kabul edilir.)"),
 ],[
  dict(t="bas", m=["Masanın ortasına renkli kalemle başlangıç çizgisi çekiniz.", "Makaraları masanın karşılıklı iki kenarına bantlayınız.", "Arabanın iki ucuna birer ip bağlayınız. İpleri makaralardan geçirip uçlarına bardakları asınız.", "Arabayı çizgide tutunuz, bilyeleri bardaklara koyunuz.", "Arabayı itmeden bırakınız. 3 saniye izleyiniz.", "Arabayı çizgiye geri getiriniz. Her denemeyi üç kez yapınız."]),
  dict(t="gorev", no=3, tur="Değişkenleri belirle", k="İşlem basamaklarına ve 4. görevdeki tabloya bakarak değişkenleri yazınız.",
       tablo=dict(yuk=12, bas=["Değiştirdiğimiz<br>(bağımsız değişken)", "Gözlediğimiz<br>(bağımlı değişken)", "Aynı tuttuğumuz<br>(kontrol edilen değişken)"], satir=[[("?", "Bardaklardaki bilye sayısı (kuvvetin büyüklüğü)"), ("?", "Arabanın hareketi: durması ya da gittiği yön"), ("?", "Araba, masa, ipler, başlangıç çizgisi")]])),
  dict(t="gorev", no=4, tur="Dene ve kaydet", k="Her denemede arabanın durumunu yazınız. Üç tekrarda da aynı sonucu aldıysanız kutuya ✓ koyunuz.",
       tablo=dict(yuk=9, gen=["20mm", "28mm", "28mm", "", "36mm"], bas=["Deneme", "Sol bardak", "Sağ bardak", "Arabanın durumu", "Üçü de aynı mı?"], satir=[
        ["1", "10 bilye", "10 bilye", ("?", "Durdu"), ("?", "✓")], ["2", "10 bilye", "20 bilye", ("?", "Sağa gitti"), ("?", "✓")],
        ["3", "20 bilye", "10 bilye", ("?", "Sola gitti"), ("?", "✓")], ["4", "20 bilye", "20 bilye", ("?", "Durdu"), ("?", "✓")]])),
  dict(t="gorev", no=5, tur="Sırlı paketi çöz", k="Öğretmeniniz sağ bardağın yerine içi görünmeyen bir paket asacak. Araba duruncaya kadar sol bardağa bilye ekleyip kullandığınız sayıyı yazınız.", satir=1,
       cev="Paketteki bilye sayısı kadar, 15 bilye. (13–17 kabul edilir.) Eklenen bilyeler, paketin kuvvetini dengeleyen kuvveti oluşturur."),
  dict(t="gorev", no=6, tur="Sonuca ulaş", k="1 ve 2. denemeyi karşılaştırınız. “Dengelenmiş kuvvet” ve “dengelenmemiş kuvvet” sözlerini kullanarak sonucunuzu yazınız.", satir=4,
       cev="1. denemede iki yandaki kuvvetler eşit ve zıt yönlüdür, bileşke sıfırdır. Dengelenmiş kuvvetlerin etkisindeki duran araba durmaya devam etti. 2. denemede kuvvetler eşit değildir. Dengelenmemiş kuvvet, duran arabayı büyük kuvvetin yönünde harekete geçirdi."),
 ],[
  dict(t="gorev", no=7, tur="Hata kaynağını bul", k="Bir grup 10 ve 11 bilyeyle denedi, araba kıpırdamadı. Grup, “Demek ki kuvvetler eşit.” dedi. Bu sonucun neden yanlış olduğunu açıklayınız.", satir=3,
       cev="11 bilye daha büyük kuvvet uygular. Fark çok küçük olduğu için tekerlek ve makaralardaki sürtünme arabayı tutmuştur. Fark büyütülmeli, tekerlekler ve ipler kontrol edilmelidir."),
  dict(t="gorev", no=8, tur="Kamerayı yönet", k="Kamera orta çizgide duruyor. Selin’in motorlara vereceği komutları tamamlayınız.",
       tablo=dict(yuk=12, gen=["66mm", "30mm", "30mm", ""], bas=["İstenen", "Sol motor", "Sağ motor", "Nedeni"], satir=[
        ["Kamera olduğu yerde kalsın.", ("o", "50 N"), ("?", "50 N"), ("?", "Kuvvetler dengelenir, bileşke sıfır olur.")],
        ["Kamera sağdaki kaleye doğru harekete geçsin.", ("o", "50 N"), ("?", "50 N’dan büyük, ör. 70 N"), ("?", "Kuvvetler dengelenmez, bileşke sağa doğrudur.")]])),
  dict(t="gorev", no=9, tur="Selin’e yanıt yaz", k="Motorlar çekmeyi sürdürürken kameranın nasıl durabildiğini Selin’e açıklayınız.", satir=4,
       cev="Motorlar kamerayı zıt yönlerde, eşit büyüklükte kuvvetlerle çeker. Kuvvetler birbirini dengeler, bileşke kuvvet sıfır olur. Duran kamera durmaya devam eder."),
  dict(t="gorev", no=10, tur="Çevrende bul", k="Evinizde ya da sokakta gördüğünüz birer örnek çiziniz: solda dengelenmiş kuvvetlerin etkisinde duran bir cisim, sağda dengelenmemiş kuvvetle harekete geçen bir cisim.", kutu=48, zemin='<svg viewBox="0 0 400 100" preserveAspectRatio="none"><path d="M200 0V100" stroke="#bbb" stroke-width="1"/></svg>',
       cev="Örnek: Solda tavana asılı duran lamba ya da masadaki kitap. Sağda itilince kapanan kapı ya da daldan kopup düşen elma."),
  dict(t="rubrik", m=[["Tasarım", "Tek yönde kuvvet var", "İki kuvvet var, düzenek eksik", "Düzenek ve kuvvet okları tam"], ["Deneme ve kayıt", "Kayıtlar eksik", "Dört deneme var, tekrar yok", "Denemeler ve tekrarlar tam"], ["Sonuç", "Gözleme dayanmıyor", "Bir durumu açıklıyor", "İki durumu gözlemle açıklıyor"], ["Hata kaynağı ve aktarma", "Yanıt yok", "Biri doğru", "İkisi de gerekçeli"]]),
 ]],
 istem={"FB.6.2.2_E4_G1": "Wide view of a large football stadium in the evening, green field below, full stands blurred in the background. In the centre of the picture, high above the middle line of the field, hangs one small dark grey camera pod. Two straight steel cables are attached to the pod: one runs to the left up to an electric winch on a mast at the left edge of the stadium, the other runs to the right up to an identical winch on a mast at the right edge. The picture is symmetric: both cables have the same length and the same slope, and the pod is exactly in the middle. On the field below, a few small players run. In the lower right corner a woman operator with headphones stands holding a control box with two levers and looks up at the camera." + SON},
 ogretmen=[
  ("Süreç bileşenleri", "a) Deney düzeneği tasarlama (1–3. görev). b) Ölçme ve veri analizi (4–8. görev)."),
  ("Uygulama", ["10 dk: metin, 1 ve 2. görev. Çizimler görülmeden düzeneği göstermeyiniz.", "20 dk: kurulum, 3–6. görev.", "10 dk: 7–9. görev. 10. görev evde bitirilebilir."]),
  ("Hazırlık", ["Makara yoksa kalem üzerinde dönen boş iplik makarası kullanınız. Düz masa kenarında sürtünme sonucu bozar.", "Bilye yerine özdeş metal pul da olur. Beş grup için 200, sırlı paketler için 75 bilye daha gerekir.", "Her grup için içinde 15 bilye bulunan, bardakla aynı ağırlıkta kapalı bir paket hazırlayınız.", "İpin boyunu, bardak yere değmeyecek biçimde ayarlayınız."]),
  ("Beklenen sonuç", "Eşit bilyede araba durur; 10 bilye farkta fazla olan yana gider. Kırmızı yanıtlar örnek kayıttır."),
  ("Malzeme yoksa", "Öğretmen sürümündeki kayıtları tahtaya yazınız; öğrenciler 5. görev dışındaki görevleri bu kayıtlarla tamamlar."),
  ("Hata kaynakları", ["Arabayı bırakırken itmek", "İplerin masaya ya da kenara sürtmesi", "Arabanın eğri durması, masanın eğimli olması"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Duran cisme kuvvet etki etmez.” Sorunuz: 1. denemede bir bardağı çıkarsak ne olur?", "“Çok bilye varsa araba gider.” Sorunuz: 4. denemede 40 bilye vardı, araba neden durdu?", "“Dengeleyici kuvvet hareketi başlatır.” Sorunuz: Pakette denge kurulunca araba ne yaptı?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Atık ve temizlik", "Bilyeler sayılarak toplanır; bardak ve ipler yeniden kullanılır."),
  ("Destek", "1. görevde “Arabayı sağa çekecek ipi nereden geçirirsin?” diye sorup yalnız bir yanı birlikte çiziniz."),
  ("Zenginleştirme", "Sol 10, sağ 30 bilyeyle deneyip arabanın hareketini 10–20 denemesiyle karşılaştırsınlar."),
  ("Dayanak", "Program FB.6.2.2. Kablolu stadyum kameraları gerçektir; gerçek düzende dört kablo bulunur, etkinlikte iki kabloya sadeleştirilmiştir. Selin ve kuvvet değerleri kurgudur."),
 ])
