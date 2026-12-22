SON = " Horizontal 16:9. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
ZEMIN = '<svg viewBox="0 0 400 170" preserveAspectRatio="xMidYMid meet"><rect x="60" y="6" width="150" height="14" fill="#c79a5e" stroke="#7a5320" stroke-width="1.6"/><path d="M110 20v8q0 6 6 6t6-6" fill="none" stroke="#555" stroke-width="2.4"/><rect x="150" y="20" width="34" height="140" fill="#fff" stroke="#888" stroke-width="1.6"/><g font-size="11.5"><text x="222" y="17">Masa kenarı ya da askı</text><text x="222" y="40">Kanca</text><path d="M126 32H218" stroke="#aaa"/><text x="222" y="92">Karton şerit (15 cm)</text><path d="M184 88H218" stroke="#aaa"/></g></svg>'
def serit():
    s = '<svg viewBox="0 0 180 42" width="180mm"><g font-size="3.6">'
    for y, t in [(2, "İlk model"), (22, "Yeni model")]:
        s += f'<rect x="24" y="{y}" width="150" height="12" fill="#fffdf2" stroke="#888" stroke-width=".4"/><path d="M24 {y}v12" stroke="#c01f1f" stroke-width=".9"/><text x="1" y="{y+7.5}" font-weight="700">{t}</text><text x="22.8" y="{y+17}" fill="#c01f1f">0 N</text>'
        for i in range(1, 15): s += f'<path d="M{24+i*10} {y+12}v-2" stroke="#999" stroke-width=".3"/>'
    return s + '<text x="174" y="19" text-anchor="end" fill="#555">Şerit gerçek boyundadır: 15 cm</text></g></svg>'
def okuma():
    s = '<svg viewBox="0 0 560 186" width="136mm"><g font-size="13">'
    for ox, y, t in [(60, 58, "Kap boşken"), (340, 122, "Elma konunca")]:
        s += f'<rect x="{ox+70}" y="8" width="44" height="154" fill="#fffdf2" stroke="#888" stroke-width="1.6"/>'
        for i in range(5): s += f'<path d="M{ox+70} {26+i*32}h16" stroke="#333" stroke-width="2"/><text x="{ox+92}" y="{30.5+i*32}">{i}</text>'
        s += f'<path d="M{ox+66} {y}l-14-6v12z" fill="#c01f1f"/><path d="M{ox+30} {y}h22" stroke="#c01f1f" stroke-width="2.4"/><path d="M{ox+26} 8V{y}" stroke="#c9682a" stroke-width="4"/><path d="M{ox+26} {y}v14M{ox+6} {y+14}h40l-6 30h-28z" fill="#e8f1f6" stroke="#456" stroke-width="2"/><text x="{ox+92}" y="181" text-anchor="middle" font-weight="700">{t}</text><text x="{ox+122}" y="22">N</text>'
        if ox > 100: s += f'<circle cx="{ox+26}" cy="{y+28}" r="10" fill="#d8443a" stroke="#7a1d17" stroke-width="1.6"/>'
    return s + "</g></svg>"
E = dict(
 kod="FB.5.2.2", sinif=5, tur="Yapım ve sınama", baslik="İnce Dal Kaç Serçe Taşır?", bicim="Yapım · Grup (4 kişi)", sure="40 dakika",
 kazanim="Basit araç gereçle bilimsel bir dinamometre modeli oluşturabilme",
 amac="Basit malzemelerle kuvvet ölçen bir model önermek, sınamak ve yeni kanıta göre yenilemek.",
 istem={"FB.5.2.2_E4_G1": "A snowy garden in winter, side view. From one thin bare tree branch hangs a small wooden bird feeder full of seeds on a string. The thin branch bends down clearly under the feeder. Exactly two sparrows sit on the feeder and exactly one more sparrow is flying toward it from the right. On the left an old man in a wool hat and scarf looks up at the bending branch with a worried face. A bag of seeds stands at his feet." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.5.2.2_E4_G1", en=74, metin="<p>Emekli marangoz Yakup Dede, kışın aç kalan serçeler için bir yemlik yaptı ve ince bir dala astı. Kuşlar konunca dal iyice eğildi.</p><p>Dal, en çok 4 N’lik çekme kuvvetine dayanıyor. Yakup Dede’nin, yemliğin dalı ne kadar çektiğini ölçmesi gerek ama dinamometresi yok. Modeli siz yapacaksınız.</p>"),
  dict(t="iki", b=[
   dict(t="mal", m=["4 ince paket lastiği (hepsi aynı)", "İpli plastik kap (yarım litrelik), 2 ataç", "15 cm’lik karton şerit, bant, kalem, cetvel", "Yarım litre su, dereceli kap, leğen", "Ölçülecek bir elma"]),
   dict(t="guv", m=["Lastik kopabilir. Yüzünüzü lastiğe yaklaştırmayınız.", "Kabın altında leğen dursun, elinizi ve ayağınızı uzak tutunuz.", "Dökülen suyu hemen siliniz.", "Kaba 400 mL’den çok su koymayınız."])]),
  dict(t="kart", k=4, m=[("1. ölçüt", [("Sıfır", "Kap boşken gösterge 0 çizgisindedir.")]), ("2. ölçüt", [("Sınır", "0’dan 4 N’a bütün çizgiler şeride sığar.")]), ("3. ölçüt", [("Okunma", "İki çizginin arası en az 1 cm’dir.")]), ("4. ölçüt", [("Güven", "Aynı yük iki kez aynı yeri gösterir.")])]),
  dict(t="gorev", no=1, tur="Model öner", k="Malzemelerle yapacağınız modeli çiziniz. Çizimde <b>esnek parça</b>, <b>gösterge</b> ve <b>kap</b> yerlerini yazınız.", kutu=58, zemin=ZEMIN,
       cev="Örnek: Lastik kancaya takılır, ucuna ataçla kap asılır. Lastiğin altındaki ataç şeridi gösterir ve gösterge olur. Şerit lastiğin hemen arkasında durur."),
  dict(t="bas", m=["Modeli planınıza göre <b>tek lastikle</b> kurunuz. Şeridi, göstergenin arkasına bantlayınız.", "Boş kabı asınız. Göstergenin yerine 0 yazınız.", "Kaba 100 mL su koyunuz, gösterge durunca yerini işaretleyiniz. Her 100 mL su, kabın lastiği yaklaşık <b>1 N</b> daha büyük kuvvetle çekmesini sağlar.", "200, 300 ve 400 mL için de aynısını yapınız. Gösterge şeridin dışına çıkarsa su eklemeyi bırakınız."]),
 ],[
  dict(t="gorev", no=2, tur="Ölç ve kaydet", k="Her çizginin 0’a uzaklığını cetvelle ölçüp yazınız. Şeridin dışına çıkan ölçüm için ✗ koyunuz.",
       tablo=dict(yuk=9, gen=["46mm", "", "", "", "", ""], bas=["Kaptaki su", "0 mL", "100 mL", "200 mL", "300 mL", "400 mL"], satir=[
        ["Çekme kuvveti", "0 N", "1 N", "2 N", "3 N", "4 N"],
        ["<b>İlk model:</b> 0’a uzaklık (cm)", ("o", "0"), ("?", "2,5"), ("?", "6"), ("?", "11"), ("?", "✗")]])),
  dict(t="kart", k=2, m=[("Yeni kanıt 1 · Yay ustasından", [("Bilgi", "Yan yana takılan iki lastik yükü paylaşır. Her biri daha az uzar.")]), ("Yeni kanıt 2 · Yay ustasından", [("Bilgi", "Yük altında uzun süre bekleyen lastik gevşer. Ölçümden sonra 0 yeniden denetlenir.")])]),
  dict(t="gorev", no=3, tur="Sına ve modeli yenile", k="İlk modelde karşılanan ölçütlere ✓, karşılanmayanlara ✗ koyunuz. Yeni kanıtları kullanarak yapacağınız değişikliği yazınız.",
       tablo=dict(yuk=17, gen=["19mm", "19mm", "19mm", "19mm", ""], bas=["1. ölçüt", "2. ölçüt", "3. ölçüt", "4. ölçüt", "Modelde yapacağımız değişiklik"], satir=[[("?", "✓"), ("?", "✗"), ("?", "✓"), ("?", "✓"), ("?", "Örnek: Kancaya iki lastiği yan yana takacağız. Şeridi çevirip yeni çizgiler çizeceğiz.")]])),
  dict(t="gorev", no=4, tur="Yeniden ölç", k="Yenilediğiniz modelin çizgilerini baştan çiziniz ve ölçümleri yazınız.",
       tablo=dict(yuk=9, gen=["46mm", "", "", "", "", ""], bas=["Çekme kuvveti", "0 N", "1 N", "2 N", "3 N", "4 N"], satir=[["<b>Yeni model:</b> 0’a uzaklık (cm)", ("o", "0"), ("?", "1,2"), ("?", "2,6"), ("?", "4,2"), ("?", "6,2")]])),
  dict(t="gorev", no=5, tur="Modeli kullan", k="Suyu boşaltıp kaba elmayı koyunuz. İki kez ölçüp sonuçları yazınız.",
       tablo=dict(yuk=9, gen=["", "", "", ""], bas=["Önce tahminimiz (N)", "1. ölçüm (N)", "2. ölçüm (N)", "4. ölçüt karşılandı mı?"], satir=[[("?", "Serbest"), ("?", "Örnek: 2’ye yakın"), ("?", "Örnek: 2’ye yakın"), ("?", "Evet")]])),
  dict(t="gorev", no=6, tur="Sonuca ulaş", k="İki modelin 1, 2, 3 ve 4 N çizgilerini aşağıdaki şeritlere işaretleyiniz. Değişikliğinizin neyi düzelttiğini yazınız.", ciz=serit(), satir=3,
       cev="Çizgiler, 2 ve 4. görevde ölçülen uzaklıklara konur. Örnek: İlk modelde 4 N şeride sığmadı. İki lastik yan yana olunca 4 N’da uzama 6,2 cm oldu, bütün çizgiler sığdı. Çizgiler sıklaştı ama aralarında yine en az 1 cm var."),
 ],[
  dict(t="gorev", no=7, tur="Hata kaynağını bul", k="Başka bir grubun modeli çizimdeki gibidir. Grup, “Elma lastiği 3 N’lik kuvvetle çekiyor.” diyor. Hatayı bulup doğru sonucu yazınız.", ciz=okuma(), satir=3,
       cev="Kap boşken gösterge 0’ı değil 1 N’ı gösteriyor. Elma göstergeyi 1’den 3’e indirmiş; demek ki elma 2 N’lik kuvvet uyguluyor. Ölçümden önce şerit kaydırılıp 0 düzeltilmelidir."),
  dict(t="gorev", no=8, tur="Yakup Dede’ye karar ver", k="Dolu yemlik dalı 3 N’lik kuvvetle çekiyor. Üç serçe birlikte yaklaşık 1 N’lik kuvvet ekliyor. Dal en çok 4 N’a dayanıyor. Tabloyu doldurunuz.",
       tablo=dict(yuk=28, gen=["50%", "50%"], bas=["Dal aynı anda en çok kaç serçe taşır? (hesabımız)", "Altı serçe gelirse Yakup Dede ne yapsın?"], satir=[[("?", "4 − 3 = 1 N kalır. Bu, 3 serçe demektir."), ("?", "Örnek: Yemliğe daha az yem koymalı ya da yemliği kalın bir dala asmalı.")]])),
  dict(t="gorev", no=9, tur="Kendi modelini anlat", k="Modelinizle yalnız küçük kuvvetleri ölçebilirsiniz. Dolu bir okul çantası için modelde neyi değiştireceğinizi nedeniyle yazınız.", satir=3,
       cev="Örnek: Çok daha kalın lastikler ya da kalın bir yay kullanırım. Büyük kuvvet ince lastiği koparır ya da şeridin dışına çıkarır."),
  dict(t="rubrik", m=[["Model önerisi (1)", "Esnek parça ya da gösterge yok", "Parçalar var, adları eksik", "Bütün parçalar çizilmiş ve yazılmış"], ["Ölçüm ve kayıt (2, 4, 5)", "Ölçümler eksik", "Ölçüm var, tablo eksik", "İki modelin ölçümleri tam"], ["Yenileme (3, 6)", "Değişiklik yapılmamış", "Değişiklik var, nedeni yazılmamış", "Değişiklik kanıta ve ölçüme dayanıyor"], ["Kullanma (7, 8, 9)", "En çok bir yanıt gerekçeli", "İki yanıt gerekçeli", "Üç yanıt da gerekçeli"]]),
 ]],
 ogretmen=[
  ("Hazırlık (15 dk)", ["5 grup için: 20 ince lastik, 5 yarım litrelik yoğurt kabı, 10 ataç, 5 karton şerit, 5 elma, 2,5 litre su.", "Kapların deliğini siz açıp iplerini bağlayınız.", "Bir lastiği 400 mL suyla önceden deneyiniz. 4 N’da şeridin dışına çıkan ince lastik seçilirse öğrenci yenileme gereğini kendi görür."]),
  ("Süre", "8 dk plan, 12 dk ilk model ve ölçüm, 10 dk yenileme ve yeniden ölçüm, 10 dk sonuç. Süre yetmezse 9. görev evde yapılır."),
  ("Beklenen sonuç", "Kırmızı sayılar örnek ölçümdür. Lastiğin türüne göre değişir; iki lastikte uzama her zaman daha azdır. Lastikte çizgi araları birbirine eşit çıkmayabilir, bu yüzden çizgiler tek tek yükle bulunur."),
  ("Malzeme yoksa", "Kırmızı örnek ölçümleri tahtaya yazınız. Öğrenciler ilk modelin çizgilerini 15 cm’lik şeride çizer ve 3, 6, 7, 8, 9. görevleri yapar."),
  ("İlk model bütün ölçütleri karşılarsa", "Grup, 3. ölçütü iyileştirmeyi dener: Lastikler uç uca bağlanırsa çizgi araları açılır. Şeride sığıp sığmadığı yeniden ölçülür."),
  ("Hata kaynakları", ["Göstergeye yukarıdan ya da aşağıdan bakmak", "Kap sallanırken okumak", "0 çizgisini denetlememek", "Lastiğin yükle uzun süre beklemesi"]),
  ("Olası yanılgılar ve sorulacak soru", ["“Çizgileri 1 cm arayla çizmek yeter.” Sorunuz: 1 N’da lastik gerçekten 1 cm mi uzadı?", "“İki lastik iki kat uzar.” Sorunuz: Yükü paylaşınca her lastiğe ne kadar düşer?", "“Lastik her yükü ölçer.” Sorunuz: Çanta asılınca lastiğe ne olur?"]),
  ("Atık", "Su bitkilere verilir, kap ve lastikler yeniden kullanılır. Elma yenecekse temiz kaba konur ve yıkanır."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "1. görevde lastiği, ataçı ve kabı eline verip yerlerini parmakla göstertiniz, sonra çizdiriniz."),
  ("Zenginleştirme", "1,5 N için çizgi eklesinler; çizginin tam ortada olup olmadığını 150 mL suyla sınasınlar."),
  ("Dayanak", "Program FB.5.2.2. Öykü ve ölçümler kurgudur. 100 mL suyun ağırlığı yaklaşık 1 N’dır. Bir ev serçesi yaklaşık 30 g’dır; üçü birlikte 1 N’a yakın kuvvet uygular."),
 ])
