import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC

# ---------------- T.4.4.1 ----------------
if yap("T.4.4.1"): E(4, "T.4.4.1", None, "Şiir Yazıyorum", [
 [
  metin("Örnek şiiri oku.", "<b>Deniz</b><br>Mavi mavi dalgalar,<br>Kumsala gelir koşar.<br>Martılar uçar havada,<br>Gemiler limana yanaşır.", gorsel_ekle=("3/T.O.3.3/V04", 20)),
  esl("Uyaklı kelimeleri eşleştir.", ["dalga", "kuş", "bahar", "gece"], ["çiçek açar", "hece", "salla", "uç"], "dalga-salla · kuş-uç · bahar-açar · gece-hece"),
  resim("Sonbahar resmine bak. Şiirinde kullanabileceğin kelimeleri yaz.", "3/T.Y.3.2/V02", gyuk=20, ikon="gozle", alt=[O(["Renkler: …", "Sesler: …", "Duygular: …"])],
        cevap="Örnek: sarı, turuncu, hışırtı, rüzgâr, hüzün"),
 ],
 [
  yazi("Topladığın kelimelerle iki kıtalık bir şiir yaz. Başlık koymayı unutma.", "Öğrenciye özgü şiir (başlık, kıta, dize düzeni).", satir=6, ikon="yaz"),
  isaret("Şiirimi kontrol ediyorum:", [("Başlığı var.", 0), ("Dizeler alt alta yazıldı.", 0), ("Kıtalar arasında boşluk var.", 0), ("Uyaklı kelimeler kullandım.", 0)],
         cevap="Öğrenciye özgü.", gorsel_ekle=("3/T.Y.3.3/V06", 16)),
  adim("Şiir dinletisi: Şiirini sınıfa oku.", ["Duyguya uygun tonla oku.", "Arkadaşların en beğendiği dizeyi söylesin."], rozet="Grup", cevap="Gözlem."),
 ]],
 ["Şiir yazmak için kelime toplayabiliyorum.", "Dize ve kıta düzenine uygun şiir yazabiliyorum.", "Şiirimi sınıfta okuyabiliyorum."],
 amac="Öğrenci duygu ve düşüncelerini şiir biçiminde yazar.", materyal=["Etkinlik sayfası"], uygulama=["Örnek şiiri sesli okuyun.", "Şiirleri sınıf panosunda sergileyin."],
 destek="Tek kıta yazsın.", zengin="Şiirini resimlesin.", olcme="Şiir biçimi (dize, kıta, başlık) var mı?", bicim="grup")

# ---------------- T.4.4.2 ----------------
if yap("T.4.4.2"): E(4, "T.4.4.2", None, "Yönerge Yazıyorum", [
 [
  resim("Tohum ekme kartlarını incele. Her kart için bir yönerge cümlesi yaz.", "4/T.4.3.25/V03", gyuk=22, ikon="yaz", alt=[Y(4)],
        cevap="1. Saksıya toprak doldur. 2. Tohumu toprağa göm. 3. Tohumu sula. 4. Güneşli bir yere koy, filizi bekle."),
  isaret("Yönerge yazarken nelere dikkat ederim?", [("İşlem basamaklarını sırayla yazarım.", 1), ("Kısa ve açık cümleler kurarım.", 1), ("Basamakları numaralandırırım.", 1),
         ("Gerekli adımları atlarım.", 0)]),
  resimler("Diş fırçalama adımlarını sırala.", [("4/T.4.3.25/V04", "", "1", [0, 0, .335, 1]), ("4/T.4.3.25/V04", "", "2", [.335, 0, .667, 1]), ("4/T.4.3.25/V04", "", "3", [.667, 0, 1, 1])],
   gyuk=18, sutun=33, bos_en=10, cevap="Fırça hazırlanır, dişler fırçalanır, su ile çalkalanır."),
 ],
 [
  yazi("Bir arkadaşına sınıftan kütüphaneye nasıl gideceğini anlatan yönerge yaz.", "Örnek: 1. Sınıftan çık, sağa dön. 2. Koridorun sonuna kadar yürü. 3. Merdivenden in. 4. Soldaki kapı kütüphanedir.",
       satir=3, gorsel_ekle=("4/T.4.3.25/V10", 20)),
  dy("Bu yönergede eksik var mı?", [("“Keki pişir.” yönergesinde fırının ısısı ve süresi yazılmalıdır.", "D"), ("Yönergede adımların sırası önemli değildir.", "Y")], duz="2. Sıra çok önemlidir.",
     gorsel_ekle=("4/T.4.3.25/V14", 16)),
  adim("Robot oyunu: Eşin “robot” olsun. Yazdığın yönergeleri oku, eşin yalnız söylediklerini yapsın.", ["Yönergeni oku.", "Eşin adım adım uygulasın.", "Eksik adım var mı, bakın."],
       rozet="Oyun", cevap="Gözlem: yönergeler eksiksiz ve sıralı mı?"),
 ]],
 ["Bir işin basamaklarını sırasıyla yazabiliyorum.", "Yönergeleri kısa ve açık yazabiliyorum.", "Eksik adımları fark edebiliyorum."],
 amac="Öğrenci bir işin işlem basamaklarına ilişkin yönergeler yazar.", materyal=["Etkinlik sayfası"], uygulama=["6. görevde robot yalnız söyleneni yapmalı; eksikler eğlenceli biçimde ortaya çıkar."],
 destek="Resimli kartlara bakarak yazsın.", zengin="Bir oyunun kurallarını yönerge olarak yazsın.", olcme="Basamaklar sıralı ve eksiksiz mi?", bicim="ikili")

# ---------------- T.4.4.3 ----------------
if yap("T.4.4.3"): E(4, "T.4.4.3", None, "Hikâye Yazıyorum", [
 [
  resim("Hikâye haritanı planla. Resimlerden birer kişi, yer ve zaman seç.", "4/T.4.3.20/V08", gyuk=18, ikon="yaz", alt=[
   T(["Kişi", "Yer", "Zaman", "Sorun"], [["?", "?", "?", "?"]], yuk=13)], cevap="Öğrenciye özgü plan."),
  resimler("Fikir bulmak için resimlerden birini seç.", [("4/T.4.3.20/V05", "A", None), ("4/T.4.3.20/V11", "B", None), ("4/T.4.3.20/V12", "C", None)], gyuk=20, sutun=33,
   cevap="Öğrenci bir resim seçer."),
  sinif("Bu cümleler hikâyenin hangi bölümüne uyar?", [("Giriş", "A"), ("Gelişme", "B, D"), ("Sonuç", "C")], ogeler=["A. Bir yaz gecesi Kerem babasıyla kampa gitti.",
        "B. Gece çadırın yanında bir ses duydular.", "C. O geceyi hiç unutmadılar.", "D. Fenerle bakınca bir kirpi gördüler."], yuk=12),
 ],
 [
  yazi("Planını kullanarak giriş, gelişme ve sonuç bölümleri olan bir hikâye yaz.", "Öğrenciye özgü hikâye.", satir=7),
  isaret("Hikâyemi kontrol ediyorum:", [("Başlığı var.", 0), ("Kişi, yer, zaman belli.", 0), ("Giriş, gelişme, sonuç var.", 0), ("Yazım ve noktalama doğru.", 0)],
         cevap="Öğrenciye özgü öz denetim.", gorsel_ekle=("3/T.Y.3.1/V11", 14)),
  adim("Hikâyeni eşine oku. Eşin hikâye unsurlarını bulsun.", ["Oku.", "Eşin kişi, yer, zaman ve olayı söylesin."], rozet="İkili", ikon="konus", cevap="Gözlem.",
       gorsel_ekle=("3/T.Y.3.1/V12", 14)),
 ]],
 ["Hikâyemi önceden planlayabiliyorum.", "Hikâyemde giriş, gelişme ve sonuç bölümleri var.", "Hikâye unsurlarını kullanabiliyorum."],
 amac="Öğrenci hikâye edici metin yazar.", materyal=["Etkinlik sayfası"], uygulama=["Planlamayı tahtada modelleyin.", "Hikâyeleri sınıf kitabında toplayın."],
 destek="Resimli hikâyeyi cümlelerle anlatsın.", zengin="Hikâyesine diyalog eklesin.", olcme="Hikâye unsurları ve bölümleri var mı?", bicim="ikili")

# ---------------- T.4.4.4 ----------------
if yap("T.4.4.4"): E(4, "T.4.4.4", None, "Bilgilendirici Metin", [
 [
  resim("Kurbağanın yaşam döngüsünü incele. Her aşamayı bir kelimeyle yaz.", "3/T.D.3.2/V10", gyuk=22, ikon="gozle", alt=[O(["1: …", "2: …", "3: …", "4: …"])],
        cevap="yumurta · iribaş · bacaklı iribaş · kurbağa"),
  esl("Bilgilendirici metnin özelliklerini eşleştir.", ["Amacı", "Bilgiler", "Başlığı"], ["Konuyu açıkça belirtir.", "Gerçek ve doğrudur.", "Okura bilgi vermektir."],
      "Amaç → bilgi vermek · Bilgiler → gerçek · Başlık → konuyu belirtir"),
  sinif("Hangi cümleler bilgilendirici metne uygundur?", [("Uygun", "A, C"), ("Uygun değil", "B, D")], ogeler=["A. Kurbağalar suda yumurtlar.", "B. Bir varmış bir yokmuş bir kurbağa…",
        "C. İribaşlar solungaçla nefes alır.", "D. Bence kurbağalar çok tatlı."], yuk=12,
        gorsel_ekle=("3/T.O.3.3/V12", 14)),
 ],
 [
  yazi("Kurbağanın yaşam döngüsünü anlatan bilgilendirici bir paragraf yaz. Başlık koy.", "Örnek: Kurbağanın Yaşam Döngüsü. Kurbağa suya yumurta bırakır. Yumurtadan iribaş çıkar…", satir=6,
       gorsel_ekle=("3/T.O.3.2/V10", 16)),
  isaret("Bilgi metnimi kontrol ediyorum:", [("Başlık konuyu söylüyor.", 0), ("Bilgiler doğru ve sıralı.", 0), ("Kişisel görüş eklemedim.", 0)], cevap="Öğrenciye özgü."),
  adim("Grubunla bir hayvan seçip “bilgi kartı” hazırlayın.", ["Kaynaklardan bilgi toplayın.", "Kartı yazın ve resimleyin.", "Panoya asın."], rozet="Grup", cevap="Öğrenciye özgü."),
 ]],
 ["Bilgilendirici metnin özelliklerini biliyorum.", "Doğru bilgilerle bir paragraf yazabiliyorum.", "Bilgi kaynaklarından yararlanabiliyorum."],
 amac="Öğrenci bilgilendirici metin yazar.", materyal=["Etkinlik sayfası", "Kaynak kitaplar"], uygulama=["Bilgi ile görüş farkını hatırlatın."], destek="Cümle başlatıcı verin.",
 zengin="Bilgi kartına grafik eklesin.", olcme="Metni bilgi odaklı ve doğru mu?", bicim="grup")

# ---------------- T.4.4.7 ----------------
if yap("T.4.4.7"): E(4, "T.4.4.7", None, "Yazıma Başlık", [
 [
  metin("Ece bir yazı yazdı ama başlık koymadı. Oku.", "Cumartesi günü ailemle hayvanat bahçesine gittik. Önce zürafaları gördük. Sonra fillere yem verdik. En çok penguenleri sevdim. "
        "Akşam yorgun ama mutlu döndük.", gorsel_ekle=("4/T.4.3.17/V13", 16)),
  isaret("Bu yazıya en uygun başlık hangisi?", [("Hayvanat Bahçesinde Bir Gün", 1), ("Penguenler Soğuğu Sever", 0), ("Akşam Yemeği", 0)]),
  resimler("Resimlere başlık yaz.", [("4/T.4.3.20/V05", "", "Ay Işığında Kamp", None), ("4/T.4.3.26/V09", "", "Dev Elma", None)], gyuk=20, sutun=50, bos_en=40, cevap="Öğrenciye özgü."),
 ],
 [
  yazi("Kendi yazdığın bir yazı için üç farklı başlık öner. En beğendiğinin altını çiz.", "Öğrenciye özgü.", satir=3, gorsel_ekle=("3/T.Y.3.3/V15", 16)),
  dy("Başlıkla ilgili doğru mu?", [("Başlık sayfanın ortasına yazılır.", "D"), ("Başlıktaki kelimelerin ilk harfi büyük yazılır.", "D"), ("Başlık yazının sonuna yazılır.", "Y")]),
  adim("Başlık değiş tokuşu: Eşinle yazılarınızı değiştirin, birbirinize başlık önerin.", ["Yazıyı oku.", "Başlık öner.", "Gerekçeni söyle."], rozet="İkili", cevap="Gözlem."),
 ]],
 ["Yazıma içeriğine uygun başlık bulabiliyorum.", "Başlığı doğru yere ve doğru yazabiliyorum.", "Farklı başlıklar önerebiliyorum."],
 amac="Öğrenci yazdıklarının içeriğine uygun başlık belirler.", materyal=["Etkinlik sayfası", "Öğrencinin bir yazısı"], uygulama=["Başlık yazım kuralını tahtada gösterin."],
 destek="Seçeneklerden başlık seçsin.", zengin="Bir hikâye kitabı için kapak ve başlık tasarlasın.", olcme="Başlık içerikle ilişkili mi?", bicim="ikili")

# ---------------- T.4.4.8 ----------------
if yap("T.4.4.8"): E(4, "T.4.4.8", None, "Yazarken Türkçesini Kullanırım", [
 [
  metin("Kerem'in davetiyesindeki yabancı kelimelerin altını çiz.", "Merhaba! Cumartesi bir <u>party</u> veriyorum. Saat 3'te <u>start</u>. <u>Dress code</u> yok, rahat gel. "
        "Gelecekseniz <u>online</u> haber verin. <u>See you</u>!", gorsel_ekle=("2/T.Y.2.2/V04", 16)),
  tablo("Yabancı kelimelerin Türkçelerini yaz.", ["Yabancı kelime", "Türkçesi"], [["party", "?parti, eğlence"], ["start", "?başlangıç"], ["dress code", "?giyim kuralı"],
   ["online", "?çevrim içi"], ["see you", "?görüşürüz"]], yuk=8),
  esl("Eşleştir.", ["shop", "sale", "fast food"], ["indirim", "dükkân", "hazır yemek"], "shop → dükkân · sale → indirim · fast food → hazır yemek", gorsel_ekle=("4/T.4.3.28/V10", 14)),
 ],
 [
  yazi("Kerem'in davetiyesini Türkçe kelimelerle yeniden yaz.", "Merhaba! Cumartesi bir parti veriyorum. Saat 3'te başlıyor. Giyim kuralı yok, rahat gel. Gelecekseniz çevrim içi haber verin. Görüşürüz!",
       satir=3),
  dy("Doğru mu?", [("Türkçesi varken yabancı kelime kullanmak dilimize zarar verir.", "D"), ("Dükkân tabelalarında yabancı kelime kullanmak daha güzeldir.", "Y")]),
  adim("Tabela avı: Ailenle sokakta yabancı kelimeli tabelalar bulun, Türkçelerini yazın.", ["Tabelayı yaz.", "Türkçesini bul."], rozet="Aile", alt=[Y(1)], cevap="Öğrenciye özgü.",
       gorsel_ekle=("3/T.D.3.2/V13", 14)),
 ]],
 ["Yerleşmemiş yabancı kelimeleri fark edebiliyorum.", "Yazılarımda Türkçe karşılıkları kullanıyorum.", "Bir yazıyı Türkçe kelimelerle düzeltebiliyorum."],
 amac="Öğrenci yazdıklarında dilimize henüz yerleşmemiş yabancı kelimelerin Türkçelerini kullanır.", materyal=["Etkinlik sayfası"], uygulama=["Türkçe karşılıklar listesi tahtaya yazılsın."],
 destek="Eşleştirme kartlarıyla çalışsın.", zengin="Sınıf için Türkçe karşılıklar sözlüğü hazırlasın.", olcme="Yazısında Türkçe karşılıkları kullanıyor mu?")

# ---------------- T.4.4.9 ----------------
if yap("T.4.4.9"): E(4, "T.4.4.9", None, "Form Dolduruyorum", [
 [
  resim("Kütüphane üyelik formunu incele. Hangi bilgiler isteniyor?", "4/T.4.4.9/V01", gyuk=22, satir=1, cevap="Fotoğraf, ad soyad, okul/sınıf, adres gibi bilgiler ve imza."),
  resim("İki formu karşılaştır. Hangisi doğru doldurulmuş? Neden?", "4/T.4.4.9/V03", gyuk=20, satir=1, cevap="1. form; eksiksiz ve imzalı. 2. formda boş alan var, imza yok."),
  resim("Tarih kutularına bugünün tarihini yaz.", "4/T.4.4.9/V09", gyuk=14, ikon="yaz", alt=[T(["Gün", "Ay", "Yıl"], [["?", "?", "?"]], yuk=10)], cevap="GG/AA/YYYY biçiminde."),
 ],
 [
  tablo("Spor kulübü başvuru formunu doldur.", ["Adı Soyadı", "Sınıfı", "Seçtiği kulüp", "İmza"], [["?", "?", "?", "?"]], yuk=14, cevap="Öğrenciye özgü; eksiksiz ve okunaklı.",
        gorsel_ekle=("4/T.4.4.9/V02", 18)),
  isaret("Form doldururken nelere dikkat ederim?", [("Yönergeleri okurum.", 1), ("Yazıyı kutunun dışına taşırmam.", 1), ("Boş alan bırakırım.", 0), ("Gerekiyorsa imza atarım.", 1)],
         gorsel_ekle=("4/T.4.4.9/V11", 16)),
  adim("Sınıf kütüphanesi için bir ödünç alma formu tasarlayın ve birbirinize doldurtun.", ["Gerekli alanları belirleyin.", "Formu çizin.", "Arkadaşınıza doldurtun."], rozet="Grup",
       cevap="Gözlem."),
 ]],
 ["Formların ne istediğini anlayabiliyorum.", "Formları yönergeye uygun doldurabiliyorum.", "Eksik ya da hatalı formu fark edebiliyorum."],
 amac="Öğrenci formları yönergelerine uygun doldurur.", materyal=["Etkinlik sayfası", "Örnek formlar"], uygulama=["Gerçek bir form örneği gösterin."], destek="Alanları birlikte okuyun.",
 zengin="Çevrim içi bir formun özelliklerini anlatsın.", olcme="Formu eksiksiz ve kurallara uygun dolduruyor mu?", bicim="grup")

# ---------------- T.4.4.10 ----------------
if yap("T.4.4.10"): E(4, "T.4.4.10", None, "Büyük Harf ve Noktalama", [
 [
  metin("Metinde büyük harf ve noktalama hataları var. Düzelterek yeniden yaz.", "geçen pazar ankara'ya gittik anıtkabir'i ziyaret ettik dedem bize “atatürk'ü çok severdik” dedi "
        "sonra kızılay'da yemek yedik ne güzel bir gündü", alt=[Y(4)], cevap="Geçen pazar Ankara'ya gittik. Anıtkabir'i ziyaret ettik. Dedem bize “Atatürk'ü çok severdik.” dedi. Sonra Kızılay'da yemek yedik. Ne güzel bir gündü!",
        ikon="yaz", gorsel_ekle=("4/T.4.1.1/V10", 18)),
  esl("Noktalama işaretlerini kullanıldığı yerlerle eşleştir.", ["Kesme işareti ( ' )", "Tırnak ( “ ” )", "İki nokta ( : )", "Virgül ( , )"],
      ["Başkasının sözünü aynen aktarırken", "Özel adlara gelen ekleri ayırırken", "Sıralı kelimeleri ayırırken", "Açıklama ya da örnekten önce"],
      "Kesme → özel ad ekleri · Tırnak → aktarılan söz · İki nokta → açıklama/örnek · Virgül → sıralama"),
  yazi("Resimdeki gezegenlerden ikisinin adını, ek alarak birer cümlede kullan. Kesme işaretini unutma.", "Örnek: Mars'ın rengi kırmızıdır. Satürn'ün halkaları vardır.", satir=2,
       gorsel_ekle=("3/T.Y.3.3/V01", 16)),
 ],
 [
  dy("Doğru yazılmış mı?", [("Türkiye'nin başkenti Ankara'dır.", "D"), ("kedimin adı Minnoş.", "Y"), ("Annem: “Ellerini yıka.” dedi.", "D"), ("Pazardan elma armut ve muz aldık.", "Y")],
     duz="2. Kedimin (cümle başı büyük). 4. elma, armut ve muz", gorsel_ekle=("3/T.Y.3.3/V10", 16)),
  resim("Sepetteki meyveleri sayan bir cümle yaz; virgülleri doğru kullan.", "3/T.Y.3.3/V02", gyuk=18, satir=1, cevap="Sepette elma, armut, muz ve ekmek var."),
  adim("Noktalama dikte yarışması: Öğretmen cümle okusun, gruplar doğru yazsın.", ["Dinle.", "Yaz.", "Grubunla kontrol et."], rozet="Grup", alt=[Y(2)], cevap="Gözlem."),
 ]],
 ["Büyük harfleri doğru yerlerde kullanıyorum.", "Noktalama işaretlerini yerinde kullanıyorum.", "Yazımdaki hataları düzeltebiliyorum."],
 amac="Öğrenci büyük harfleri ve noktalama işaretlerini uygun yerlerde kullanır.", materyal=["Etkinlik sayfası"], uygulama=["Kesme işaretini özel adlarla örnekleyin."],
 destek="Kural kartlarını yanında tutsun.", zengin="Arkadaşının yazısını kontrol etsin.", olcme="Özel ad ve noktalama hatası yapıyor mu?", bicim="grup")

# ---------------- T.4.4.12 ----------------
if yap("T.4.4.12"): E(4, "T.4.4.12", None, "Yazdıklarımı Paylaşıyorum", [
 [
  resim("Kerem yazısını sınıf panosuna asıyor. Yazılarımızı başka nasıl paylaşabiliriz?", "3/T.Y.3.1/V14", gyuk=22, satir=1, cevap="Okul dergisi, sınıf kitabı, aileye okuma, mektupla gönderme."),
  resim("Mektubu posta kutusuyla ya da tabletle gönderebiliriz. Hangisini neden seçersin?", "3/T.Y.3.1/V13", gyuk=20, satir=1, ikon="dusun", cevap="Öğrenciye özgü gerekçe."),
  esl("Yazıyı paylaşacağın kişiyle eşleştir.", ["Teşekkür kartı", "Hikâye", "Davetiye"], ["Doğum günüme çağırdığım arkadaşlarım", "Bana yardım eden itfaiyeci", "Sınıf arkadaşlarım"],
      "Teşekkür kartı → itfaiyeci · Hikâye → sınıf arkadaşları · Davetiye → arkadaşlar"),
 ],
 [
  isaret("Yazımı paylaşmadan önce:", [("Yazım ve noktalamayı kontrol ederim.", 1), ("Temize çekerim.", 1), ("Başlığını kontrol ederim.", 1)], gorsel_ekle=("3/T.Y.3.1/V05", 16)),
  tablo("Okuma sandalyesi: Yazını sınıfa oku, arkadaşlarının görüşlerini not al.", ["Arkadaşım", "Beğendiği", "Önerisi"], [["?", "?", "?"], ["?", "?", "?"]], yuk=10, rozet="Grup",
        ikon="konus", cevap="Öğrenciye özgü."),
  yazi("Yazını paylaşınca ne hissettin?", "Öğrenciye özgü.", satir=1, ikon="dusun"),
 ]],
 ["Yazdıklarımı farklı yollarla paylaşabiliyorum.", "Paylaşmadan önce yazımı kontrol ediyorum.", "Arkadaşlarımın görüşlerini dinliyorum."],
 amac="Öğrenci yazdıklarını paylaşır ve geri bildirim alır.", materyal=["Etkinlik sayfası", "Öğrencinin bir yazısı"], uygulama=["“Okuma sandalyesi” için sınıfta bir sandalye ayırın."],
 destek="Kısa bir yazıyla başlasın.", zengin="Yazısını okul dergisine göndersin.", olcme="Geri bildirimi olumlu karşılıyor mu?", bicim="grup")

# ---------------- T.4.4.13 ----------------
if yap("T.4.4.13"): E(4, "T.4.4.13", None, "Eş Seslileri Yazıyorum", [
 [
  resimler("Resimlerdeki “yaz” ve “çay” kelimelerini doğru anlamda kullanarak cümle kur.", [("4/T.4.3.28/V11", "yaz (mevsim)", None), ("3/T.K.3.2/V10", "çay (içecek)", None)],
   gyuk=20, sutun=50, satir=2, cevap="Örnek: Yazın sahile gittik. Ninem bize çay demledi."),
  tablo("Eş sesli kelimeyi iki farklı anlamda cümlede kullan.", ["Kelime", "1. anlam", "2. anlam"], [["gül", "?Bahçede kırmızı bir gül açtı.", "?Fıkrayı duyunca çok güldük."],
   ["at", "?Dedemin atı çok hızlı koşar.", "?Çöpü çöp kutusuna at."]], yuk=12),
  isaret("Hangi cümlede “dolu” gökten yağan buz anlamında?", [("Bardak suyla dolu.", 0), ("Dün öğleden sonra dolu yağdı.", 1), ("Sınıf öğrencilerle dolu.", 0)], gorsel_ekle=("4/T.4.3.7/V02", 14)),
 ],
 [
  yazi("“yüz” kelimesini iki farklı anlamda kullanarak kısa bir paragraf yaz.", "Örnek: Ece yüzünü yıkadı. Sonra havuzda yüz metre yüzdü.", satir=3, gorsel_ekle=("4/T.4.3.26/V14", 16)),
  dy("Doğru mu?", [("Eş sesli kelimelerin anlamını cümle belirler.", "D"), ("“kır” kelimesinin tek anlamı vardır.", "Y")], duz="2. kır: çayır / kırmak"),
  adim("Eş sesli kelime zinciri: Grupça bir eş sesli kelime seçip her biriniz farklı bir cümle söyleyin.", ["Kelimeyi seçin.", "Cümleleri sırayla söyleyin."], rozet="Grup", cevap="Gözlem."),
 ]],
 ["Eş sesli kelimeleri anlamlarına uygun kullanabiliyorum.", "Bir kelimeyi farklı anlamlarda cümlede kullanabiliyorum.", "Anlamı cümleden çıkarabiliyorum."],
 amac="Öğrenci yazılarında eş sesli kelimeleri anlamlarına uygun kullanır.", materyal=["Etkinlik sayfası"], uygulama=["Eş sesli kelime listesi tahtaya yazılsın."],
 destek="İki anlamı resimle gösterin.", zengin="Eş sesli kelimelerle bir bilmece yazsın.", olcme="Kelimeyi doğru anlamda kullanıyor mu?", bicim="grup")

# ---------------- T.4.4.14 ----------------
if yap("T.4.4.14"): E(4, "T.4.4.14", None, "Yazımı Görsellerle Zenginleştiriyorum", [
 [
  resim("Afiş örneklerini incele. Hangisi daha etkili? Neden?", "3/T.Y.3.3/V08", gyuk=20, satir=1, cevap="Başlığı üstte ve resimli olan; dikkat çeker, anlaşılır."),
  resim("Bu grafik bir yazıya nasıl katkı sağlar?", "4/T.4.3.34/V02", gyuk=20, satir=1, ikon="dusun", cevap="Bilgiyi kısa ve görsel olarak gösterir, karşılaştırmayı kolaylaştırır."),
  esl("Yazı türüne uygun görseli eşleştir.", ["Tarif", "Yol tarifi", "Anket sonucu"], ["Grafik", "Kroki", "Adım resimleri"], "Tarif → adım resimleri · Yol tarifi → kroki · Anket → grafik"),
 ],
 [
  yazi("“Sağlıklı beslenme” konusunda üç cümlelik bir bilgi yazısı yaz.", "Örnek: Her gün sebze ve meyve yemeliyiz…", satir=3, gorsel_ekle=("4/T.4.3.16/V04", 16)),
  ciz("Yazına uygun bir resim ya da basit bir tablo çiz.", yuk=36, cevap="Öğrenciye özgü görsel."),
  adim("Grubunuzla “Okulumuzu temiz tutalım” afişi hazırlayın.", ["Başlık yazın.", "Resim çizin.", "Kısa bir mesaj ekleyin."], rozet="Grup", cevap="Öğrenciye özgü."),
 ]],
 ["Yazıma uygun görsel seçebiliyorum.", "Çizim, grafik ve tabloyla yazımı destekleyebiliyorum.", "Görselin yazıyı nasıl güçlendirdiğini açıklayabiliyorum."],
 amac="Öğrenci yazdıklarını zenginleştirmek için çizim, grafik ve görseller kullanır.", materyal=["Etkinlik sayfası", "Boya kalemleri, karton"], uygulama=["Afişleri koridorda sergileyin."],
 destek="Hazır görseller arasından seçsin.", zengin="Bir anket yapıp sonucunu grafikle yazısına eklesin.", olcme="Görsel içerikle uyumlu mu?", bicim="grup")

# ---------------- T.4.4.15 ----------------
if yap("T.4.4.15"): E(4, "T.4.4.15", None, "İmzam", [
 [
  resim("Gezi izin formuna bak. İmza nereye atılır? Kimin imzası gerekir?", "4/T.4.4.9/V04", gyuk=22, satir=1, cevap="Formun altındaki imza alanına; velinin imzası gerekir."),
  isaret("İmza hangi belgelerde kullanılır?", [("Mektup", 1), ("Form ve dilekçe", 1), ("Alışveriş listesi", 0), ("Karne (veli imzası)", 1)], gorsel_ekle=("2/T.Y.2.2/V11", 16)),
  dy("İmza ile ilgili doğru mu?", [("İmza her seferinde aynı biçimde atılır.", "D"), ("Başkasının yerine imza atabiliriz.", "Y"), ("İmza, belgeyi onayladığımızı gösterir.", "D")],
     duz="2. Başkasının yerine imza atılmaz."),
 ],
 [
  ciz("Kendine bir imza tasarla. Üç kez dene, en beğendiğini seç.", yuk=34, etiket="İmza denemelerim", cevap="Öğrenciye özgü; adını ya da soyadını içeren, kolay tekrarlanabilir imza."),
  resim("Öğrenci kartına imzanı at.", "4/T.4.4.9/V06", gyuk=20, ikon="yaz", alt=[C(14, "İmzam")], cevap="Öğrenciye özgü."),
  adim("Sınıf sözleşmesi hazırlayın ve herkes imzalasın.", ["Kuralları birlikte yazın.", "Herkes imza alanına imzasını atsın."], rozet="Grup", cevap="Gözlem."),
 ]],
 ["İmzanın ne işe yaradığını biliyorum.", "Kendime ait bir imza tasarlayabiliyorum.", "İmzayı doğru yere atabiliyorum."],
 amac="Öğrenci imza atar; imzanın anlamını ve kullanıldığı yerleri bilir.", materyal=["Etkinlik sayfası", "Sınıf sözleşmesi kartonu"], uygulama=["İmzanın sorumluluk anlamını vurgulayın."],
 destek="Adının baş harfleriyle imza tasarlasın.", zengin="Ailesindeki kişilerin imzalarını (izinle) karşılaştırsın.", olcme="İmzasını tutarlı atabiliyor mu?", bicim="grup")

# ---------------- T.4.4.18 ----------------
if yap("T.4.4.18"): E(4, "T.4.4.18", None, "Bağlaçlarla Bağlıyorum", [
 [
  metin("Cümleleri oku. Bağlaçların altını çiz.", "Kerem <u>ve</u> Ece parka gitti. Hava güzeldi <u>ama</u> biraz rüzgârlıydı. Top <u>ya da</u> ip atlama oynayacaklardı. "
        "Ece ip getirmişti, <u>çünkü</u> ipi çok seviyordu.", gorsel_ekle=("2/T.O.2.2/V13", 16)),
  esl("Bağlaçları görevleriyle eşleştir.", ["ve", "ama", "çünkü", "ya da"], ["Seçenek bildirir.", "Neden bildirir.", "Karşıtlık bildirir.", "Ekleme yapar."],
      "ve → ekleme · ama → karşıtlık · çünkü → neden · ya da → seçenek"),
  tablo("Cümleleri uygun bağlaçla birleştir.", ["Cümleler", "Birleşmiş hâli"], [["Yağmur yağıyor. Şemsiyem yok.", "?Yağmur yağıyor ama şemsiyem yok."],
   ["Okula erken gittim. Nöbetçiydim.", "?Okula erken gittim çünkü nöbetçiydim."]], yuk=10),
 ],
 [
  dy("“de/da” bağlacı ayrı mı yazılmış?", [("Ben de geleceğim.", "D"), ("Kerem'de bizimle gelsin.", "Y"), ("Sen de mi okudun?", "D")], duz="2. Kerem de (bağlaç ayrı yazılır).",
     gorsel_ekle=("3/T.Y.3.3/V10", 14)),
  yazi("Resme bakarak “ve, ama, çünkü” bağlaçlarını kullanan üç cümle yaz.", "Örnek: Kerem ve Yusuf kar topu oynadı. Hava soğuktu ama eğlendiler. Erken döndüler çünkü üşümüşlerdi.",
       satir=3, gorsel_ekle=("3/T.Y.3.2/V06", 18)),
  adim("Bağlaç zinciri: Grupça bir hikâye kurun; her kişi bir bağlaçla cümleyi sürdürsün.", ["İlk cümleyi söyleyin.", "Sıradaki “ve, ama, çünkü” ile devam etsin."], rozet="Oyun", cevap="Gözlem."),
 ]],
 ["Bağlaçların görevini biliyorum.", "Bağlaçları cümlede doğru kullanıyorum.", "“de/da” bağlacını ayrı yazıyorum."],
 amac="Öğrenci yazılarında bağlaçları kuralına uygun kullanır.", materyal=["Etkinlik sayfası"], uygulama=["de/da bağlacının ayrı yazımını “çıkarınca anlam bozulmaz” kuralıyla gösterin."],
 destek="Bağlaç kartlarından seçsin.", zengin="Bağlaçlarla bir paragraf yazsın.", olcme="Bağlaçları anlama uygun seçiyor mu?", bicim="grup")

# ---------------- T.4.4.19 ----------------
if yap("T.4.4.19"): E(4, "T.4.4.19", None, "Kelimeleri Farklı Anlamlarda Yazarım", [
 [
  tablo("Kelimeleri gerçek ve mecaz anlamda kullan.", ["Kelime", "Gerçek anlam", "Mecaz anlam"], [["tatlı", "?Kek çok tatlı olmuş.", "?Kardeşimin tatlı bir gülüşü var."],
   ["sıcak", "?Çorba çok sıcak.", "?Bizi sıcak bir şekilde karşıladılar."]], yuk=12, gorsel_ekle=("3/T.K.3.3/V09", 16)),
  esl("Terim anlamlı kelimeleri alanlarıyla eşleştir.", ["açı", "hücre", "dize", "gol"], ["Spor", "Matematik", "Fen", "Edebiyat (şiir)"], "açı → matematik · hücre → fen · dize → şiir · gol → spor",
      gorsel_ekle=("4/T.4.3.16/V14", 14)),
  isaret("Hangi cümlede “ağır” mecaz anlamda?", [("Bu çanta ağır.", 0), ("Ağır bir söz söyledi.", 1), ("Ağır bir taş taşıdı.", 0)]),
 ],
 [
  yazi("Resme uygun, bir kelimeyi mecaz anlamda kullanan cümle yaz.", "Örnek: Yusuf'un içi karardı (yağmurlu günde hüzünlenmesi).", satir=1, gorsel_ekle=("4/T.4.3.17/V09", 16)),
  yazi("“Fen” dersinden iki terim anlamlı kelimeyle bir cümle yaz.", "Örnek: Mikroskopla hücreyi inceledik.", satir=1),
  adim("Anlam kartları: Bir kelime kartı çekin, gerçek ve mecaz anlamda birer cümle söyleyin.", ["Kart çek.", "İki cümle söyle.", "Arkadaşların kontrol etsin."], rozet="Oyun", cevap="Gözlem."),
 ]],
 ["Kelimeleri gerçek anlamda kullanabiliyorum.", "Kelimeleri mecaz anlamda kullanabiliyorum.", "Terim anlamlı kelimeleri yerinde kullanıyorum."],
 amac="Öğrenci yazılarında kelimeleri gerçek, mecaz ve terim anlamları ile kullanır.", materyal=["Etkinlik sayfası", "Kelime kartları"], uygulama=["Örnek cümleleri tahtada çözümleyin."],
 destek="Gerçek anlamlı cümleyle başlasın.", zengin="Mecaz anlamlı kelimelerle bir şiir yazsın.", olcme="Mecazı anlamlı ve yerinde kullanıyor mu?")

# ---------------- T.4.4.20 ----------------
if yap("T.4.4.20"): E(4, "T.4.4.20", None, "Okunaklı Yazıyorum", [
 [
  resim("Defterleri karşılaştır. Okunaklı bir yazı için neler gerekir?", "2/T.Y.2.1/V11", gyuk=22, satir=2, cevap="Harflerin düzgün ve aynı büyüklükte olması, satır çizgisine oturması, kelime aralıkları."),
  resim("Hangi satırda kelime aralıkları doğru?", "2/T.Y.2.3/V07", gyuk=18, satir=1, cevap="1. satır: düzenli aralık."),
  isaret("Harfleri yazarken nelere dikkat ederim?", [("Harfleri satır çizgisine oturturum.", 1), ("Büyük ve küçük harfleri ayırırım.", 1), ("Harfleri birbirine çok yaklaştırırım.", 0)]),
 ],
 [
  metin("Aşağıdaki dizeleri en güzel el yazınla temize çek.", "Ağaç ağaç üstüne, yaprak yaprak altına,<br>Kuşlar konar dalına, güneş vurur başına.", alt=[Y(3)],
        cevap="Okunaklı, satır düzenine uygun temiz kopya.", ikon="yaz", gorsel_ekle=("2/T.Y.2.3/V03", 16)),
  dy("Doğru mu?", [("Sayfanın sol ve sağında boşluk bırakılır.", "D"), ("Paragraf başı içeriden başlar.", "D"), ("Yazı eğri satırlarla yazılabilir.", "Y")], gorsel_ekle=("2/T.Y.2.3/V11", 14)),
  adim("Güzel yazı sergisi: Yazdıklarınızı panoya asın, okunaklılığa göre birbirinize yıldız verin.", ["Yazını as.", "Arkadaşlarının yazılarını incele."], rozet="Grup", cevap="Gözlem."),
 ]],
 ["Harfleri yapısına uygun yazıyorum.", "Kelimeler arasında uygun boşluk bırakıyorum.", "Okunaklı ve düzenli yazıyorum."],
 amac="Öğrenci harflerin yapısal özelliklerine uygun, okunaklı metin yazar.", materyal=["Etkinlik sayfası"], uygulama=["Harf yazımını tahtada modelleyin."],
 destek="Kılavuz çizgili kâğıt kullansın.", zengin="Bir şiiri güzel yazıyla yazıp süslesin.", olcme="Harf boyutları ve aralıklar düzenli mi?", bicim="grup")

# ---------------- T.4.4.21 ----------------
if yap("T.4.4.21"): E(4, "T.4.4.21", None, "Yazma Stratejilerim", [
 [
  resim("Zihin haritasını incele. “Orman” konusu için hangi fikirler bulunmuş?", "3/T.Y.3.1/V04", gyuk=22, satir=1, cevap="Kurt, ceylan, akarsu, çınar"),
  resimler("Yazma sürecinin adımlarını sırala.", [("3/T.Y.3.1/V01", "", "3", [0, 0, .25, 1]), ("3/T.Y.3.1/V01", "", "1", [.25, 0, .5, 1]),
   ("3/T.Y.3.1/V01", "", "2", [.5, 0, .75, 1]), ("3/T.Y.3.1/V01", "", "4", [.75, 0, 1, 1])], gyuk=18, sutun=25, bos_en=10, cevap="Düşünme 1, yazma 2, kontrol 3, paylaşma 4"),
  esl("Yazma stratejilerini açıklamalarıyla eşleştir.", ["Zihin haritası", "Serbest yazma", "5N1K"], ["Ne, nerede, ne zaman, nasıl, neden, kim sorularıyla planlama", "Konuyu ortaya yazıp fikirleri dallandırma",
      "Durmadan, aklına geleni yazma"], "Zihin haritası → dallandırma · Serbest yazma → durmadan yazma · 5N1K → sorularla planlama"),
 ],
 [
  ciz("“Okul bahçemiz” konusu için zihin haritası çiz.", yuk=34, etiket="Okul bahçemiz", cevap="Öğrenciye özgü fikirler.", ikon="ciz"),
  yazi("Zihin haritanı kullanarak üç cümle yaz.", "Öğrenciye özgü.", satir=3),
  adim("Eşinle yazılarınızı değiştirip bir öneri yazın; öneriye göre yazınızı geliştirin.", ["Oku.", "Öneri yaz.", "Yazını düzelt."], rozet="İkili", cevap="Gözlem.",
       gorsel_ekle=("3/T.Y.3.1/V12", 14)),
 ]],
 ["Yazmadan önce fikir üretme stratejisi kullanabiliyorum.", "Yazma sürecinin adımlarını uygulayabiliyorum.", "Geri bildirimle yazımı geliştirebiliyorum."],
 amac="Öğrenci yazma stratejilerini (zihin haritası, serbest yazma, 5N1K) uygular.", materyal=["Etkinlik sayfası"], uygulama=["Zihin haritasını tahtada birlikte oluşturun."],
 destek="Haritaya resim çizerek fikir üretsin.", zengin="Haritasından bir paragraf yazsın.", olcme="Planını yazısına yansıtıyor mu?", bicim="ikili")
