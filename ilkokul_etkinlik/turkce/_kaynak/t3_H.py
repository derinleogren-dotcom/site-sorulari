import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC
HK = dict(sure="1 ders saati")
NOT = "Hatırlatma haftası etkinliğidir; 2. sınıf kazanımını 3. sınıf düzeyinde tekrar eder."

# ---------------- T.D.2.1 ----------------
if yap("T.D.2.1"): E(3, "T.D.2.1", None, "Hatırlayalım: Nasıl Dinlerim?", [
 [
  resim("Sınıfta öğretmen kitap okuyor. Kim dinleme kurallarına uymuyor? Ne yapmalı? Yaz.", "2/T.D.2.1/V01", gyuk=36, satir=2,
        cevap="Yusuf ayakta ve arkasını dönmüş. Oturup öğretmene dönmeli, dikkatle dinlemeli."),
  resim("Hangi levhalar dinleme ortamına uygundur? Levhaların anlamını yaz.", "2/T.D.2.1/V11", gyuk=24, ikon="gozle", alt=[
   T(["1. levha", "2. levha", "3. levha", "4. levha"], [["?Telefon yasak", "?Yiyecek yasak", "?Kitap getir", "?Oyuncak yasak"]], yuk=10)],
   cevap="Telefon, yiyecek ve oyuncak yasaktır; kitap getirilir."),
  esl("Ne dinleyeceğini/izleyeceğini aracıyla eşleştir.", ["Masal", "Hava durumu", "Kuş belgeseli", "Şarkı"], ["Radyo", "Tablet ya da televizyon", "Sesli kitap", "Müzik çalar"],
      "Masal → sesli kitap · Hava durumu → radyo · Kuş belgeseli → tablet/televizyon · Şarkı → müzik çalar", gorsel_ekle=("2/T.D.2.1/V04", 20)),
 ],
 [
  resim("Yusuf dinlerken not alıyor. Not almak ona nasıl yardım eder? Yaz.", "2/T.D.2.1/V10", gyuk=26, satir=1, ikon="dusun",
        cevap="Önemli bilgileri unutmaz, sonra hatırlayıp anlatabilir."),
  isaret("Dinlemeden önce, dinlerken ve dinledikten sonra ne yaparım? Doğru olanları işaretle.", [
   ("Önce konuyu tahmin ederim.", 1), ("Dinlerken konuşanın sözünü keserim.", 0), ("Dinledikten sonra anlamadığımı sorarım.", 1),
   ("Dinlerken önemli yerleri aklımda tutarım.", 1)]),
  adim("“Ses avcısı” oyunu: Gözlerinizi kapatın, bir dakika sessizce dinleyin.", ["Duyduğunuz sesleri sayın.", "Gözlerinizi açınca sesleri arkadaşınıza söyleyin.",
   "En çok sesi kim duymuş, bulun."], rozet="Oyun", alt=[Y(1)], cevap="Öğrenciye özgü (ör. kuş, araba, kapı sesi)."),
 ]],
 ["Konuşana dönerek dinlerim.", "Dinleme ortamının kurallarına uyarım.", "Dinlerken önemli yerleri aklımda tutarım."],
 amac="Öğrenci dinleme kurallarını, uygun ortamı ve dinleme araçlarını hatırlar; dinlemeyi yönetir. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["1. görevde resmi birlikte konuşun.", "6. görevi tüm sınıfla sessizlikte oynayın."],
 destek="Kuralları resimlerle eşleştirerek sözlü söylesin.", zengin="Sınıf için “Dinleme kurallarımız” listesi yazsın.",
 olcme="Dinleme kurallarını davranışla gösterebiliyor mu?", **HK)

# ---------------- T.D.2.2 ----------------
if yap("T.D.2.2"): E(3, "T.D.2.2", None, "Hatırlayalım: Dinlediğimi Anlıyorum", [
 [
  resimler("Öğretmenin “Dağınık Raf” hikâyesini okuyacak. Dinle ve resimlerin altına olay sırasını yaz.", [
   ("2/T.D.2.2/V01", "", "2", [0, 0, .335, 1]), ("2/T.D.2.2/V01", "", "1", [.335, 0, .667, 1]), ("2/T.D.2.2/V01", "", "3", [.667, 0, 1, 1])],
   gyuk=28, sutun=33, bos_en=12, ikon="dinle", cevap="Dağınık kitaplar 1, rafa dizme 2, teşekkür 3"),
  tablo("Dinlediğin hikâyeyle ilgili soruları cevapla.", ["Soru", "Cevap"], [["Hikâyede kim var?", "?Ece ve öğretmeni"],
   ["Olay nerede geçiyor?", "?Sınıfın okuma köşesinde"], ["Ece ne yaptı?", "?Dağınık kitapları rafa dizdi."]], yuk=9, ikon="dinle"),
 ],
 [
  resimler("Ece'nin duygusu hikâyenin sonunda nasıldı? Uygun yüzün altına ✓ koy.", [
   ("2/T.D.2.2/V11", "", "✓", [0, 0, .25, 1]), ("2/T.D.2.2/V11", "", "", [.25, 0, .5, 1]), ("2/T.D.2.2/V11", "", "", [.5, 0, .75, 1]),
   ("2/T.D.2.2/V11", "", "", [.75, 0, 1, 1])], gyuk=18, sutun=25, bos_en=10, cevap="Mutlu yüz"),
  esl("Hikâyedeki kelimeleri anlamlarıyla eşleştir.", ["dağınık", "raf", "teşekkür etmek"], ["Eşyaların konduğu tahta bölme", "Karışık, düzensiz", "İyiliğe karşı sağ ol demek"],
      "dağınık → düzensiz · raf → tahta bölme · teşekkür etmek → sağ ol demek"),
  yazi("Hikâyenin konusunu bir cümleyle yaz.", "Ece'nin dağınık kitapları toplayıp rafa dizmesi.", satir=1, rozet="İkili", ikon="konus"),
  yazi("Sen olsan sınıfta düzen için ne yapardın?", "Öğrenciye özgü.", satir=1, ikon="dusun", gorsel_ekle=("2/T.D.2.2/V07", 16)),
 ]],
 ["Dinlediğim olayları sıralayabilirim.", "Kim, ne, nerede sorularını cevaplayabilirim.", "Dinlediğimin konusunu söyleyebilirim."],
 dinle="Teneffüsten sonra Ece sınıfa ilk giren oldu. Okuma köşesindeki kitaplar yerlere dağılmıştı. Ece hiç düşünmeden kitapları tek tek topladı ve rafa dizdi. "
       "Öğretmen sınıfa girince rafı düzenli gördü. “Bunu kim yaptı?” diye sordu. Arkadaşları Ece'yi gösterdi. Öğretmen gülümseyerek “Teşekkür ederim Ece.” dedi. Ece çok mutlu oldu.",
 amac="Öğrenci dinlediği hikâyedeki olayları sıralar, 5N1K sorularını cevaplar, kelime anlamı tahmin eder ve konuyu belirler. " + NOT,
 materyal=["Etkinlik sayfası", "Dinleme metni"], uygulama=["Resimleri dinlemeden önce inceletin.", "5. görevi eşler konuşarak yapsın."],
 destek="Olay sırasını resim kartlarını keserek yapsın.", zengin="Hikâyeye bir başlık bulsun.",
 olcme="Olay sırasını doğru kuruyor mu? Konuyu tek cümleyle ifade edebiliyor mu?", **HK)

# ---------------- T.D.2.3 ----------------
if yap("T.D.2.3"): E(3, "T.D.2.3", None, "Hatırlayalım: Hikâyenin Unsurları", [
 [
  resim("Hikâye haritasını incele. Resimlere bakarak kutuları doldur.", "2/T.D.2.3/V10", gyuk=34, ikon="gozle", alt=[
   T(["Kim?", "Nerede?", "Ne zaman?", "Ne oldu?"], [["?Kerem", "?Parkta", "?Gündüz", "?Uçurtma uçurdu"]], yuk=10)],
   cevap="Kerem · park · gündüz · uçurtma uçurma"),
  resimler("Öğretmenin okuyacağı şiiri dinle. Şiirde hangi mevsim anlatılıyor? Altına ✓ koy.", [
   ("2/T.D.2.2/V08", "", "✓", [0, 0, .25, 1]), ("2/T.D.2.2/V08", "", "", [.25, 0, .5, 1]), ("2/T.D.2.2/V08", "", "", [.5, 0, .75, 1]),
   ("2/T.D.2.2/V08", "", "", [.75, 0, 1, 1])], gyuk=20, sutun=25, bos_en=10, ikon="dinle", cevap="Sonbahar ağacı"),
 ],
 [
  resim("Ayşe önce üzgün, sonra mutlu. Neden? Dinlediğin hikâyeyle ilişkilendirerek yaz.", "2/T.D.2.3/V13", gyuk=24, satir=2, ikon="dusun",
        cevap="Kedisi kaybolduğu için üzgündü, kedisini bulunca mutlu oldu."),
  dy("Gerçekte olabilir mi? Olabiliyorsa D, olamıyorsa Y'yi daire içine al.", [("Yapraklar sonbaharda sararır.", "D"), ("Ağaçlar şarkı söyler.", "Y"),
   ("Kedi kaybolup bulunabilir.", "D")]),
  sinif("Kelimeleri yer ve zaman olarak ayır.", [("Yer", "orman, sahil, köy"), ("Zaman", "sabah, gece, kış")],
        ogeler=["orman", "sabah", "sahil", "gece", "köy", "kış"], yuk=12),
  adim("Arkadaşınla bir hikâye kurun: Biri kişi, biri yer söylesin; birlikte bir olay uydurun.", ["Kişi: …", "Yer: …", "Olay: …"], rozet="İkili", ikon="konus",
       cevap="Öğrenciye özgü."),
 ]],
 ["Hikâyedeki kişi, yer ve zamanı bulabilirim.", "Olayların nedenini söyleyebilirim.", "Gerçek ve hayali ayırabilirim."],
 dinle="<br>Sarı sarı yapraklar, düşer birer birer,<br>Rüzgâr eser serin serin, ağaçlar ince ince titrer.<br>Göçmen kuşlar yola çıktı, okul zili çaldı yine,<br>Sonbahar geldi bak, şemsiyeni al eline.",
 amac="Öğrenci dinlediği metinde kişi, yer, zaman ve olay unsurlarını belirler, neden-sonuç kurar, gerçek ve hayali ayırt eder. " + NOT,
 materyal=["Etkinlik sayfası", "Dinleme metni (şiir)"], uygulama=["Şiiri iki kez okuyun.", "6. görevde hikâyeleri birkaç ikiliye anlattırın."],
 destek="Unsurları resimlerle eşleştirerek bulsun.", zengin="Şiire uygun bir başlık yazsın.", olcme="Yer ve zaman kavramlarını karıştırıyor mu?", **HK)

# ---------------- T.D.2.5 ----------------
if yap("T.D.2.5"): E(3, "T.D.2.5", None, "Hatırlayalım: Dinledim, Değerlendirdim", [
 [
  resim("Dede ve Kerem belgesel izliyor. Belgeseli beğenip beğenmediğini nasıl anlatabilirsin? Bir cümle yaz.", "2/T.D.2.1/V14", gyuk=30, satir=1, ikon="dusun",
        cevap="Örnek: Belgeseli beğendim çünkü leyleklerin göçünü öğrendim."),
  resimler("Dinlediğin masal sana ne hissettirdi? Yüzü işaretle ve nedenini yaz.", [
   ("2/T.K.2.1/V13", "", "", [0, 0, .25, 1]), ("2/T.K.2.1/V13", "", "", [.25, 0, .5, 1]), ("2/T.K.2.1/V13", "", "", [.5, 0, .75, 1]),
   ("2/T.K.2.1/V13", "", "", [.75, 0, 1, 1])], gyuk=18, sutun=25, bos_en=10, satir=1, cevap="Öğrenciye özgü.", ikon="dusun"),
 ],
 [
  tablo("Bu hafta dinlediğin/izlediğin bir şeyi değerlendir.", ["Ne dinledim/izledim?", "Beğendiğim yer", "Puanım (1-5)"], [["?", "?", "?"]], yuk=14,
        cevap="Öğrenciye özgü.", gorsel_ekle=("2/T.D.2.1/V04", 18)),
  isaret("Dinlerken nasıldım? İşaretle.", [("Baştan sona dikkatle dinledim.", 0), ("Bazen dikkatim dağıldı.", 0), ("Anlamadığımı sordum.", 0)], cevap="Öğrenciye özgü."),
  dy("Görüş bildirirken hangileri doğru? D ya da Y'yi daire içine al.", [("Beğenmediğim bir şeyi nazikçe söylerim.", "D"), ("Görüşümün nedenini söylerim.", "D"),
   ("Arkadaşım benden farklı düşünemez.", "Y")]),
  adim("Arkadaşınla dinlediğiniz masal hakkında konuşun.", ["“Bence…, çünkü…” diye başlayın.", "Arkadaşınızın görüşünü dinleyin."], rozet="İkili", ikon="konus",
       cevap="Gözlem: gerekçeli görüş bildiriyor mu?"),
 ]],
 ["Dinlediğim hakkında görüşümü söyleyebilirim.", "Görüşümün nedenini açıklayabilirim.", "Kendi dinlememi değerlendirebilirim."],
 amac="Öğrenci dinlediği/izlediği içerik hakkında gerekçeli görüş bildirir ve kendi dinleme sürecini değerlendirir. " + NOT,
 materyal=["Etkinlik sayfası", "Kısa bir masal"], uygulama=["Derse kısa bir masal okuyarak başlayın; görevler bu masal üzerinden yapılsın."],
 destek="Görüş kalıplarını tahtaya yazın.", zengin="Masala farklı bir son önersin.", olcme="Görüşünü gerekçelendiriyor mu?", **HK)

# ---------------- T.K.2.1 ----------------
if yap("T.K.2.1"): E(3, "T.K.2.1", None, "Hatırlayalım: Konuşmaya Hazırım", [
 [
  resimler("Yusuf'un konuşmaya hazırlanma adımlarını incele. Her adımın altına ne yaptığını yaz.", [
   ("2/T.K.2.1/V03", "", "Not alıyor", [0, 0, .335, 1]), ("2/T.K.2.1/V03", "", "Prova yapıyor", [.335, 0, .667, 1]),
   ("2/T.K.2.1/V03", "", "Sınıfta anlatıyor", [.667, 0, 1, 1])], gyuk=26, sutun=33, bos_en=34, cevap="Not alma → prova → sınıfta anlatma"),
  resim("Kendini tanıtma planına bak. Sen de kendin için doldur.", "2/T.K.2.1/V07", gyuk=22, ikon="yaz", alt=[
   T(["Adım", "Sevdiğim şey", "Yaşadığım yer"], [["?", "?", "?"]], yuk=12)], cevap="Öğrenciye özgü."),
 ],
 [
  resim("Ece sahnede kalabalığa, Kerem dedesine konuşuyor. Sesleri nasıl olmalı? Yaz.", "2/T.K.2.1/V10", gyuk=24, satir=2,
        cevap="Sahnede herkesin duyacağı kadar yüksek, dedesine yakından normal sesle konuşmalı."),
  esl("Kime nasıl hitap edersin? Eşleştir.", ["Öğretmenime", "Arkadaşıma", "Doktora"], ["“Doktor Bey/Hanım”", "“Öğretmenim”", "Adıyla"],
      "Öğretmen → Öğretmenim · Arkadaş → adıyla · Doktor → Doktor Bey/Hanım", gorsel_ekle=("2/T.K.2.1/V04", 18)),
  isaret("Konuşmadan önce neler yaparım?", [("Ne anlatacağımı düşünürüm.", 1), ("Kime konuşacağımı düşünürüm.", 1), ("Hazırlanmadan başlarım.", 0)]),
  adim("Planını kullanarak sınıfa kendini tanıt.", ["Selam ver.", "Adını, sevdiğin şeyi, yaşadığın yeri söyle.", "Teşekkür ederek bitir."], rozet="Grup", ikon="konus",
       cevap="Gözlem."),
 ]],
 ["Konuşmadan önce hazırlanırım.", "Dinleyiciye uygun konuşurum.", "Kendimi tanıtabilirim."],
 amac="Öğrenci konuşmaya hazırlanır, dinleyiciye uygun ses ve hitap seçer, kendini tanıtır. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["6. görevde her öğrenciye 30 saniye verin."], destek="Planı sözlü doldursun.",
 zengin="Kendini tanıtırken bir hobisini örnekle anlatsın.", olcme="Dinleyiciye uygun ses ve hitap kullanıyor mu?", **HK)

# ---------------- T.K.2.2 ----------------
if yap("T.K.2.2"): E(3, "T.K.2.2", None, "Hatırlayalım: Anlatıyorum", [
 [
  resim("Ekmeğin sofraya gelişini sırayla anlat. Her resim için bir cümle yaz.", "2/T.K.2.2/V01", gyuk=26, ikon="konus", alt=[Y(3)],
        cevap="Çiftçi buğdayı eker ve biçer. Buğday fabrikada un olur. Fırıncı ekmek yapar. Ekmek sofraya gelir."),
  resim("Kediyi betimle. Rengi, büyüklüğü, tüyü ve hareketleri nasıl? Üç betimleme sözcüğü yaz.", "2/T.K.2.2/V02", gyuk=24, ikon="gozle", alt=[O(["Rengi: …", "Tüyü: …", "Hareketi: …"])],
        cevap="Örnek: turuncu, yumuşak tüylü, sevimli, yavaş"),
 ],
 [
  resim("Köy ve şehri karşılaştır. Bir benzerlik, bir farklılık yaz.", "2/T.K.2.2/V08", gyuk=22, satir=2,
        cevap="İkisinde de insanlar yaşar. Köyde tarla ve hayvanlar, şehirde yüksek binalar ve çok araç vardır."),
  sinif("Bu sözler anlatımda nereye uyar? Harflerini yaz.", [("Başlarken", "A, D"), ("Bitirirken", "B, C")], ogeler=["A. Size … anlatmak istiyorum.", "B. Dinlediğiniz için teşekkürler.",
        "C. Sonuç olarak…", "D. Merhaba arkadaşlar,"], yuk=12),
  dy("Doğru mu, yanlış mı?", [("Bir olayı anlatırken sıraya dikkat ederim.", "D"), ("Betimlerken yalnız rengi söylerim.", "Y")], duz="2. Büyüklük, ses, koku gibi özellikleri de söyleriz."),
  adim("“Ben neyim?” oyunu: Bir nesneyi adını söylemeden betimle, arkadaşların tahmin etsin.", ["Rengini söyle.", "Ne işe yaradığını söyle.", "Nerede bulunduğunu söyle."],
       rozet="Oyun", ikon="grup", cevap="Gözlem: betimlemesi ayırt edici mi?", gorsel_ekle=("2/T.K.2.2/V04", 16)),
 ]],
 ["Olayları sırasıyla anlatırım.", "Varlıkları betimleyebilirim.", "İki şeyi karşılaştırabilirim."],
 amac="Öğrenci olayları sırayla anlatır, varlıkları betimler ve karşılaştırır. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["1. görevi önce sözlü yaptırın.", "6. görevi sınıfça oynayın."], destek="Sıra bildiren sözleri kartla verin.",
 zengin="En sevdiği yemeğin yapılışını sırayla anlatsın.", olcme="Anlatımı sıralı ve ayrıntılı mı?", **HK)

# ---------------- T.K.2.3 ----------------
if yap("T.K.2.3"): E(3, "T.K.2.3", None, "Hatırlayalım: Konuşma Kuralları", [
 [
  resim("Hangi resimde konuşma kuralına uyuluyor? Yaz.", "2/T.K.2.3/V02", gyuk=26, satir=1, cevap="2. resimde. Yusuf, Ece'nin sözünü kesmeden dinliyor."),
  resim("Kütüphanede Kerem ne yanlış yapıyor? Nasıl olmalı?", "2/T.K.2.3/V06", gyuk=26, satir=2, cevap="Yüksek sesle sesleniyor. Kütüphanede alçak sesle, yakından konuşmalı."),
  esl("Hangi durumda ne söylersin? Eşleştir.", ["Bir şey isterken", "Yardım alınca", "Yanlışlıkla çarpınca", "Biriyle karşılaşınca"],
      ["Özür dilerim.", "Günaydın / Merhaba", "Rica ederim, … verir misin?", "Teşekkür ederim."],
      "İsterken → rica ederim · Yardım → teşekkür · Çarpınca → özür · Karşılaşınca → merhaba"),
 ],
 [
  resim("Ece dedesine çay ikram ediyor. Aralarında geçen kısa konuşmayı yaz.", "2/T.K.2.3/V12", gyuk=22, satir=2, ikon="konus",
        cevap="Ece: Buyurun dedeciğim, çayınız. Dede: Sağ ol kızım, eline sağlık."),
  dy("Doğru mu, yanlış mı?", [("Söz almak için parmak kaldırırım.", "D"), ("İki kişi aynı anda konuşabilir.", "Y"), ("Konuşurken karşımdakine bakarım.", "D")]),
  adim("Nezaket canlandırması: Eşinle bir durum seçip canlandırın (markette, otobüste, okulda).", ["Kim olduğunuzu seçin.", "Nezaket sözlerini kullanın."], rozet="İkili",
       ikon="konus", cevap="Gözlem.", gorsel_ekle=("2/T.K.2.3/V04", 18)),
 ]],
 ["Sözü kesmem, sıramı beklerim.", "Ortama uygun sesle konuşurum.", "Nezaket sözlerini kullanırım."],
 amac="Öğrenci konuşma kurallarına (söz alma, ses düzeyi, nezaket ifadeleri, göz teması) uyar. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["Resimlerdeki durumları canlandırtın."], destek="Nezaket sözlerini kartlara yazın.",
 zengin="Sınıf için nezaket sözleri afişi yapsın.", olcme="Nezaket ifadelerini yerinde kullanıyor mu?", **HK)

# ---------------- T.K.2.4 ----------------
if yap("T.K.2.4"): E(3, "T.K.2.4", None, "Hatırlayalım: Nasıl Konuştum?", [
 [
  resim("Dinleyenlerin ilgisine bak. Hangi konuşma daha başarılı? Neden?", "2/T.K.2.1/V14", gyuk=26, satir=2,
        cevap="1. resimdeki; dinleyiciler ilgiyle bakıyor. 2. resimde ikisi arkasını dönmüş, konuşma ilgi çekmemiş."),
  resim("Ece sahnede konuşuyor. Konuşmasını değerlendirmek için hangi sorular sorulur? İki soru yaz.", "2/T.K.2.1/V01", gyuk=26, satir=2, ikon="dusun",
        cevap="Sesi duyuldu mu? Dinleyicilere baktı mı? Konuyu anlaşılır anlattı mı?"),
 ],
 [
  tablo("Bir arkadaşını dinle ve değerlendir.", ["", "Evet", "Biraz", "Hayır"], [["Sesi duyuluyordu.", "?", "?", "?"], ["Bize bakıyordu.", "?", "?", "?"],
       ["Anlaşılırdı.", "?", "?", "?"]], yuk=8, rozet="İkili", ikon="isaretle", cevap="Öğrenciye özgü."),
  isaret("Kendi konuşmamda en iyi yaptığım şey:", [("Sesim", 0), ("Bakışım", 0), ("Anlattığım konu", 0)], cevap="Öğrenciye özgü.", gorsel_ekle=("2/T.K.2.3/V10", 14)),
  dy("Doğru mu, yanlış mı?", [("Arkadaşıma önerimi kırmadan söylerim.", "D"), ("Kendi konuşmamı değerlendiremem.", "Y")]),
  yazi("Bir dahaki konuşmanda neyi daha iyi yapacaksın?", "Öğrenciye özgü hedef.", satir=1, ikon="dusun"),
 ]],
 ["Arkadaşımın konuşmasını değerlendirebilirim.", "Kendi konuşmamı değerlendirebilirim.", "Kendime hedef koyabilirim."],
 amac="Öğrenci kendi ve arkadaşının konuşmasını basit ölçütlerle değerlendirir. " + NOT,
 materyal=["Etkinlik sayfası"], uygulama=["Öğrenciler 30 saniyelik konuşmalar yapsın, eşleri tabloyu doldursun."], destek="Tek ölçütle başlayın.",
 zengin="Kendi ölçütünü eklesin.", olcme="Değerlendirmesi somut mu?", **HK)
