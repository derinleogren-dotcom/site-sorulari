V=("?","✓"); X=("?","✗")
E = dict(
 kod="F.8.2.5.2", sinif=8, tur="Karar etkinliği (konu sonu)", baslik="Kestane Ormanını Nasıl Kurtaralım?", bicim="Grup çalışması (4 kişi)", sure="40 dakika",
 kazanim="Biyoteknolojik uygulamalar kapsamında oluşturulan ikilemlerle bu uygulamaların insanlık için yararlı ve zararlı yönlerini tartışır.",
 amac="Biyoteknolojik uygulamaların yararlı ve zararlı yönlerini kanıt kartlarıyla tartışıp bir karara varmak.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.5.2_E5_G1", en=62, metin="<p>Kestane kanseri, bir mantarın ağaç kabuğunda yara açtığı bir hastalıktır. Yara gövdeyi sardığında üstteki dallar kurur. Kastamonu’da geçimini kestane ve kestane balından sağlayan bir köyün ormanında hastalık hızla yayılıyor.</p><p>Siz köyün danışma kurulusunuz. Dört uygulamadan birini seçeceksiniz.</p>"),
  dict(t="kart", k=2, m=[
   ("Kart A · Gen aktarılmış fidan", [("Nasıl", "Buğdaydan alınan bir gen kestaneye aktarılır, laboratuvarda çoğaltılan fidanlar ormana dikilir."), ("Yararlı yönü", "Fidanların hastalığa daha dayanıklı olması beklenir."), ("Zararlı yönü", "Polenlerle yabani kestanelere geçebilir. Bazı denemelerde fidanlar yavaş büyümüştür."), ("Süre", "Fidanların ormana dönüşmesi onlarca yıl sürer.")]),
   ("Kart B · Zayıf mantarla aşılama", [("Nasıl", "Laboratuvarda çoğaltılan, virüs taşıdığı için zayıflamış mantar ağaçtaki yaranın çevresine aşılanır."), ("Yararlı yönü", "Virüs hastalık yapan mantara geçer, onu zayıflatır; yara kapanabilir. Ağaç kesilmez."), ("Zararlı yönü", "Yaralar tek tek aşılanır. Her bölgede aynı başarıyı vermeyebilir."), ("Süre", "Aşılama hemen başlayabilir, iyileşme birkaç yıl sürer.")]),
   ("Kart C · Kesip uzaklaştırma", [("Nasıl", "Hastalıklı ağaçlar kesilir, dalları ormandan çıkarılır."), ("Yararlı yönü", "Hastalığın kaynağı azalır, en ucuz yoldur."), ("Zararlı yönü", "Yüz yaşını aşmış ağaçlar kaybedilir; kestane ve bal geliri düşer."), ("Süre", "Hemen başlayabilir, birkaç ayda biter.")]),
   ("Kart D · Dayanıklı melez", [("Nasıl", "Yerli kestane, hastalığa dayanıklı Asya kestanesiyle çaprazlanır; dayanıklı yavrular seçilir."), ("Yararlı yönü", "Laboratuvarda gen aktarılmadan dayanıklılık kazandırılır."), ("Zararlı yönü", "Yerli kestanenin tadı ve boyu gibi özellikleri değişebilir."), ("Süre", "Birkaç kuşak seçim gerekir, onlarca yıl sürer.")])]),
  dict(t="gorev", no=1, tur="Kartları çözümle", k="Rolleri paylaşınız: Her üye bir kartı savunan uzman olsun. Kendi kartınızın en güçlü yararını ve en önemli zararını birer cümleyle gruba anlatınız, tabloya yazınız.",
       tablo=dict(yuk=8, gen=["32mm","",""], bas=["Uygulama", "En güçlü yararı", "En önemli zararı"], satir=[
        ["A · Gen aktarımı", ("?", "Dayanıklı ağaç elde edilebilir."), ("?", "Aktarılan gen yabani kestanelere geçebilir, geri alınamaz.")],
        ["B · Aşılama", ("?", "Ağaç kesilmeden iyileşebilir."), ("?", "Tek tek uygulanır, her yerde tutmayabilir.")],
        ["C · Kesme", ("?", "Hastalık kaynağı hızla azalır."), ("?", "Yaşlı ağaçlar ve gelir kaybolur.")],
        ["D · Melezleme", ("?", "Gen aktarmadan dayanıklılık kazanılır."), ("?", "Yerli özellikler değişebilir, çok uzun sürer.")]])),
  dict(t="gorev", no=2, tur="Ölçütlerle sına", k="Köy meclisi üç ölçüt belirledi. Kartlardaki bilgiye göre ölçütü karşılayana ✓, karşılamayana ✗ koyunuz.<br><span style='font-weight:400'><b>Kural bilgisi:</b> Türkiye’de Biyogüvenlik Kanunu, genetiği değiştirilmiş bitkilerin üretimini yasaklar.</span>",
       tablo=dict(yuk=6.6, gen=["","26mm","26mm","26mm","26mm"], bas=["Ölçüt", "A", "B", "C", "D"], satir=[
        ["Yaşlı kestane ağaçları yerinde kalmalı", V, V, X, V], ["Yürürlükteki kurallara uygun olmalı", X, V, V, V], ["Hastalıklı ağaçlara bu yıl müdahale edilmeli", X, V, V, X]])),
  ],[
  dict(t="gorev", no=3, tur="Kararını savun", k="Üç ölçütü de karşılayan uygulamayı seçiniz ve kararınızı savununuz.",
       tablo=dict(yuk=17, gen=["38mm",""], bas=["Bölüm", "Grubumuzun yanıtı"], satir=[
        ["<b>İddiamız</b><br>Hangisini öneriyoruz?", ("?", "Zayıf mantarla aşılama (B) uygulanmalıdır.")],
        ["<b>Kanıtımız</b><br>Hangi kart bilgisi?", ("?", "Ağaç kesilmez, hemen başlanabilir, bitkinin genetiği değiştirilmez.")],
        ["<b>Gerekçemiz</b><br>Kanıt iddiayı neden destekler?", ("?", "Üç ölçütü birlikte karşılayan tek yol budur: C yaşlı ağaçları yok eder, A kurallara uymaz, A ve D bugünkü hasta ağaçlara yetişmez.")]])),
  dict(t="gorev", no=4, tur="İkilemi tartış", k="Gen aktarılmış fidan dikmek yasak olmasaydı bu fidanlar ormana dikilmeli miydi? Grup ikiye ayrılsın; her taraf kendi görüşünün en güçlü iki gerekçesini yazsın.",
       tablo=dict(yuk=31, gen=["50%","50%"], bas=["Dikilmeli diyenler", "Dikilmemeli diyenler"], satir=[[("?", "Kestane türü yok olmaktan korunabilir.<br>Köyün geliri ve ormandaki canlıların besini sürer."), ("?", "Gen yabani kestanelere yayılırsa geri toplanamaz.<br>Uzun dönemde böceklere, bala ve insana etkisi yeterince bilinmiyor.")]])),
  dict(t="gorev", no=5, tur="Kendi görüşün", k="Tartışmadan sonra kendi görüşünüzü yazınız. Karşı tarafın sizi en çok düşündüren gerekçesini de belirtiniz.", satir=4,
       cev="İki görüş de kabul edilir. Yeterli yanıt; bir görüş, onu destekleyen bir gerekçe ve karşı tarafın bir gerekçesini içerir."),
  dict(t="gorev", no=6, tur="Kararın sınırı", k="Hangi yeni bilgi 3. görevdeki kararınızı değiştirirdi? Bir örnek veriniz.", satir=2,
       cev="Örnek: Zayıf mantarın bu ormandaki mantara etki etmediğinin denemelerle görülmesi; ağaçların çoğunun zaten kurumuş olması."),
  dict(t="rubrik", m=[["Yarar ve zarar", "Tek yön yazılmış", "Bazı kartlar eksik", "Dört kart için iki yön de doğru"], ["Ölçüt kullanma", "Ölçütlere bakılmamış", "1–2 hatalı işaret", "Tabloda hata yok"], ["Karar ve gerekçe", "Gerekçe yok", "Gerekçe tek ölçüte dayanıyor", "Gerekçe üç ölçüte dayanıyor"], ["Tartışma", "Yalnız görüş var", "Görüş ve gerekçe var", "Karşı gerekçe de değerlendirilmiş"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["5 dk: Metin okunur, roller dağıtılır.", "10 dk: Uzmanlar kartlarını anlatır, 1. görev dolar.", "10 dk: 2 ve 3. görev; her grup kararını bir cümleyle sınıfa söyler.", "10 dk: 4. görevde grup içi ikiye ikiye tartışma.", "5 dk: 5 ve 6. görev bireysel yazılır."]),
  ("Kararın anahtarı", "Ölçütler birlikte alındığında yalnız B kalır. A kartı “en dayanıklı ağaç” düşüncesiyle, C kartı “en ucuz ve hızlı” olmasıyla öğrenciyi çeker; ikisi de bir ölçütte elenir."),
  ("Dikkat", "4. görevde tek doğru görüş yoktur. Siz taraf tutmayınız; gerekçesiz görüşe “Bunu hangi kart bilgisine dayandırıyorsun?” diye sorunuz."),
  ("Olası yanılgılar ve sorulacak soru", ["“Biyoteknoloji yalnız gen aktarmaktır.” Sorunuz: B kartında laboratuvarda çoğaltılan canlı hangisi?", "“Genetiği değiştirilen her ürün zararlıdır.” Sorunuz: İnsülin üreten bakteriler kime yarar sağlıyor?", "“Virüsün her türü zararlıdır.” Sorunuz: B kartında virüs neyi zayıflatıyor?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Kartlarda yararlı yönü yeşil, zararlı yönü turuncu kalemle çizdiriniz; tabloya yalnız anahtar sözcük yazılabilir."),
  ("Zenginleştirme", "Ailelerine “Bu fidanlar ormana dikilsin mi?” diye sorup gerekçeleri iki sütunda toplasınlar, sonuçları sınıfta karşılaştırsınlar."),
  ("Bilgi notu", "Kestane kanserine virüslü zayıf mantarla karşı koyma yöntemi Türkiye’de araştırılmış ve arazide denenmiştir; sonuçlar bölgeye göre değişmektedir. Buğday geni taşıyan kestane ABD’de geliştirilmiştir. 5977 sayılı Biyogüvenlik Kanunu’nun 5. maddesi genetiği değiştirilmiş bitki üretimini yasaklar."),
  ("Dayanak", "Program F.8.2.5.2. Köy, danışma kurulu ve ölçütler kurgudur."),
 ])
