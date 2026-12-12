import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC

# ---------------- T.4.2.2 ----------------
if yap("T.4.2.2"): E(4, "T.4.2.2", None, "Hazırlıksız Konuşuyorum", [
 [
  resim("Resme bak ve bir dakika hiç hazırlanmadan anlat: Burada neler oluyor?", "4/T.4.3.16/V09", gyuk=30, ikon="konus", rozet="İkili",
        alt=[M("Anlatırken şu soruları düşün: Kimler var? Nerede? Ne yapıyorlar? Sence nasıl hissediyorlar?")], cevap="Öğrenciye özgü sözlü anlatım."),
  esl("Hazırlıksız konuşma durumlarını örnekleriyle eşleştir.", ["Selamlaşma", "Yol tarifi", "Telefonla konuşma"],
      ["“Market iki sokak ileride, sağda.”", "“Alo, ben Ece. Annem evde mi?”", "“Günaydın, nasılsınız?”"], "Selamlaşma → Günaydın · Yol tarifi → Market… · Telefon → Alo…",
      gorsel_ekle=("3/T.K.3.3/V10", 20)),
  dy("Hazırlıksız konuşmayla ilgili doğru mu?", [("Hazırlıksız konuşma, önceden plan yapmadan yapılır.", "D"), ("Selamlaşma hazırlıklı bir konuşmadır.", "Y"),
   ("Hazırlıksız konuşurken de nazik olmalıyız.", "D")], duz="2. Selamlaşma hazırlıksız bir konuşmadır."),
 ],
 [
  isaret("Hazırlıksız konuşurken nelere dikkat ederim?", [("Konuyu dağıtmadan konuşurum.", 1), ("Düşünmeden aklıma geleni söylerim.", 0), ("Cümlelerimi tamamlarım.", 1),
         ("Dinleyicime bakarım.", 1)]),
  resimler("Kart çek, konuş! Öğretmenin bir kart gösterecek; o konuda 30 saniye konuş.", [("4/T.4.3.20/V03", "", None, [0, 0, .34, .5]),
   ("4/T.4.3.20/V03", "", None, [.34, 0, .67, .5]), ("4/T.4.3.20/V03", "", None, [.67, 0, 1, .5])], gyuk=22, sutun=33, rozet="Oyun", ikon="grup",
   cevap="Gözlem: konuşma akıcı ve konuyla ilgili mi?"),
  yazi("Hazırlıksız konuşurken seni en çok ne zorladı?", "Öğrenciye özgü.", satir=1, ikon="dusun"),
 ]],
 ["Hazırlık yapmadan bir konuda konuşabiliyorum.", "Konuşurken konuyu dağıtmıyorum.", "Günlük hayattaki konuşmalarda kendimi ifade edebiliyorum."],
 amac="Öğrenci günlük hayatta ve sınıfta hazırlıksız konuşmalar yapar.",
 materyal=["Etkinlik sayfası", "Konu kartları"], uygulama=["1. görevde eşler sırayla anlatsın.", "4. görevde süre tutun; herkese en az bir kez söz verin."],
 destek="Soru ipuçlarıyla konuşturun.", zengin="Sınıfa günün haberini hazırlıksız anlatsın.", olcme="Konuşması akıcı ve konuyla ilgili mi?", bicim="ikili")

# ---------------- T.4.2.3 ----------------
if yap("T.4.2.3"): E(4, "T.4.2.3", None, "Hazırlıklı Konuşma: Sunum", [
 [
  resim("Kerem “Güneş Enerjisi” konulu bir sunum yapacak. Konuşma planını incele.", "3/T.K.3.1/V07", gyuk=24, ikon="gozle", alt=[
   T(["Giriş", "Gelişme", "Sonuç"], [["?Selamlama, konuyu tanıtma", "?Güneş panelinin nasıl çalıştığı, örnek", "?Özet ve teşekkür"]], yuk=12)],
   cevap="Giriş: selam, konu · Gelişme: bilgi ve örnek · Sonuç: özet, teşekkür"),
  resim("Sunum yaparken hangi araçlardan yararlanabilirsin? Seç ve nasıl kullanacağını yaz.", "3/T.K.3.1/V02", gyuk=22, satir=1, ikon="dusun",
        cevap="Örnek: Küreyi gösterip Güneş'in Dünya'ya ışık verdiğini anlatırım."),
  sinif("Bu cümleler sunumun hangi bölümüne uyar?", [("Giriş", "A"), ("Gelişme", "B, D"), ("Sonuç", "C")], ogeler=["A. Bugün size güneş enerjisini anlatacağım.",
        "B. Paneller güneş ışığını elektriğe çevirir.", "C. Dinlediğiniz için teşekkür ederim.", "D. Örneğin okulumuzun çatısında panel var."], yuk=12),
 ],
 [
  tablo("Kendi sunumunu planla. Konu: “Sevdiğim bir meslek”", ["Bölüm", "Ne söyleyeceğim?"], [["Giriş", "?"], ["Gelişme", "?"], ["Sonuç", "?"]], yuk=11,
        cevap="Öğrenciye özgü plan.", gorsel_ekle=("2/T.D.2.2/V10", 18)),
  isaret("Sunumdan önce yaptıklarım:", [("Kaynaklardan bilgi topladım.", 0), ("Not kartı hazırladım.", 0), ("Prova yaptım.", 0), ("Süremi ölçtüm.", 0)], cevap="Öğrenciye özgü."),
  adim("Sunumunu iki dakikada sınıfa yap.", ["Dinleyicilere bak.", "Not kartına yalnız gerekince bak.", "Sonunda soruları cevapla."], rozet="Grup", ikon="konus",
       cevap="Gözlem."),
 ]],
 ["Konuşmamı önceden planlayabiliyorum.", "Konuşmamı görsel araçlarla destekleyebiliyorum.", "Hazırlıklı bir sunum yapabiliyorum."],
 amac="Öğrenci planlı ve hazırlıklı konuşmalar (sunum) yapar.",
 materyal=["Etkinlik sayfası", "Not kartları", "Sunum için görsel/araç"], uygulama=["Planı tahtada birlikte örnekleyin.", "Sunumları birkaç derse yayın."],
 destek="Sunumunu bir resimle destekleyerek yapsın.", zengin="Sunumuna bir soru-cevap bölümü eklesin.", olcme="Giriş-gelişme-sonuç düzeni var mı?", bicim="grup")

# ---------------- T.4.2.5 ----------------
if yap("T.4.2.5"): E(4, "T.4.2.5", None, "Tartışmaya Katılıyorum", [
 [
  resim("Sınıfta tartışma yapılıyor. Kuralı bozan kim? Ne yapmalı?", "3/T.K.3.3/V02", gyuk=28, satir=2,
        cevap="İki öğrenci aynı anda konuşuyor. Sırayla söz alıp birbirini dinlemeliler."),
  esl("Tartışma ifadelerini görevleriyle eşleştir.", ["“Bence…”", "“Katılıyorum çünkü…”", "“Farklı düşünüyorum…”", "“Bunu biraz açar mısın?”"],
      ["Karşı görüş bildirmek", "Görüş bildirmek", "Açıklama istemek", "Desteklemek"], "Bence → görüş · Katılıyorum → desteklemek · Farklı → karşı görüş · Açar mısın → açıklama"),
  resim("Kim söz almak için doğru davranıyor? Yaz.", "3/T.K.3.3/V07", gyuk=22, satir=1, cevap="Parmak kaldırıp bekleyen öğrenciler; öğretmen Ayşe'ye söz veriyor."),
 ],
 [
  tablo("Tartışma konusu: “Teneffüste top oynanmalı mı?” Görüşleri yaz.", ["", "Evet diyenler", "Hayır diyenler"], [["Gerekçe 1", "?", "?"], ["Gerekçe 2", "?", "?"]], yuk=11,
        ikon="dusun", cevap="Örnek: Evet: hareket, eğlence · Hayır: kazalar, camların kırılması.", gorsel_ekle=("4/T.4.3.16/V12", 20)),
  isaret("Tartışmada nasıl davrandım?", [("Sıramı bekledim.", 0), ("Görüşümü gerekçeyle söyledim.", 0), ("Farklı görüşlere saygı gösterdim.", 0)], cevap="Öğrenciye özgü."),
  adim("Sınıf tartışması yapın.", ["Bir başkan seçin; söz o versin.", "Her öğrenci bir kez görüşünü söylesin.", "Sonunda ortak bir öneri yazın."], rozet="Grup",
       alt=[Y(1)], cevap="Ortak öneri (ör. Belirli bir alanda, kurallarla top oynansın)."),
 ]],
 ["Tartışmalara görüşümle katılıyorum.", "Söz almak için sıramı bekliyorum.", "Farklı görüşlere saygı gösteriyorum."],
 amac="Öğrenci sınıf içindeki tartışma ve konuşmalara kurallara uyarak katılır.",
 materyal=["Etkinlik sayfası"], uygulama=["Tartışma kurallarını tahtaya yazın.", "5. görevde başkanlığı sırayla verin."], destek="Hazır ifade kartlarını kullansın.",
 zengin="Tartışmanın özetini yazsın.", olcme="Söz alma ve saygı kurallarına uyuyor mu?", bicim="grup")

# ---------------- T.4.2.6 ----------------
if yap("T.4.2.6"): E(4, "T.4.2.6", None, "Türkçesi Varken", [
 [
  resim("Ece telefonda konuşurken yabancı kelimeler kullandı. Türkçelerini yazarak konuşmayı düzelt.", "3/T.K.3.1/V09", gyuk=24, ikon="konus", alt=[
   M("“<u>Okey</u>, akşam parka gidelim. <u>Sorry</u>, geç kaldım. Bana <u>mesaj</u> at, <u>bye</u>!”"), Y(1)],
   cevap="Tamam, akşam parka gidelim. Özür dilerim, geç kaldım. Bana ileti gönder, hoşça kal!"),
  esl("Yabancı kelimeleri Türkçe karşılıklarıyla eşleştir.", ["full", "event", "selfie", "online"], ["çevrim içi", "etkinlik", "dolu", "özçekim"],
      "full → dolu · event → etkinlik · selfie → özçekim · online → çevrim içi"),
  resim("Kerem dedesine yabancı kelimelerle bir şey anlatıyor, dede anlamıyor. Kerem nasıl konuşmalıydı? Yaz.", "3/T.K.3.1/V11", gyuk=22, satir=1, ikon="dusun",
        cevap="Dede, bu oyunu çevrim içi oynuyoruz, çok güzel!", alt=[M("Kerem: “Dede, bu oyunu <u>online</u> oynuyoruz, çok <u>cool</u>!”")]),
 ],
 [
  resimler("Resimlerdeki şeylerin Türkçe adlarını yaz.", [("4/T.4.4.9/V12", "tablet (form)", "çevrim içi form", None), ("4/T.4.3.22/V06", "ekran", "ileti", None)],
   gyuk=24, sutun=50, bos_en=40, cevap="çevrim içi form · ileti (mesaj)"),
  dy("Doğru mu?", [("Türkçesi varken yabancı kelime kullanmamalıyız.", "D"), ("“Bye” demek daha kibardır.", "Y")], duz="2. “Hoşça kal” Türkçe ve kibardır."),
  adim("“Türkçesini söyle” oyunu: Arkadaşın yabancı bir kelime söylesin, sen Türkçesini bul.", ["Sırayla sorun.", "Doğru bilen puan alır."], rozet="Oyun", ikon="grup",
       cevap="Gözlem."),
 ]],
 ["Yerleşmemiş yabancı kelimeleri fark ediyorum.", "Bu kelimelerin Türkçelerini biliyorum.", "Konuşurken Türkçe karşılıkları kullanıyorum."],
 amac="Öğrenci konuşmalarında dilimize yerleşmemiş yabancı kelimelerin Türkçelerini kullanır.",
 materyal=["Etkinlik sayfası"], uygulama=["Öğrencilerden günlük hayatta duydukları yabancı kelimeleri toplayın."], destek="Kelime-karşılık kartlarıyla çalışsın.",
 zengin="Sınıf için “Türkçesi varken” sözlüğü hazırlasın.", olcme="Konuşmasında Türkçe karşılıkları kullanıyor mu?")
