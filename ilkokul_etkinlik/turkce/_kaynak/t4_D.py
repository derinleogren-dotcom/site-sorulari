import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC

ARI = ("Arılar sabahın erken saatlerinde kovandan çıkar. Çiçekten çiçeğe konarak nektar toplarlar. Bir arı, bir günde yüzlerce çiçeği ziyaret eder. "
       "Kovana dönen arılar nektarı peteklerdeki gözlere doldurur. Kanatlarını hızla çırparak nektarın suyunu buharlaştırırlar. Böylece bal oluşur. "
       "Arılar çiçekleri dolaşırken polenleri de taşır. Bu sayede meyve ağaçları ürün verir. Arılar olmasaydı sofralarımızdaki pek çok meyve ve sebze olmazdı.")

# ---------------- T.4.1.1 ----------------
if yap("T.4.1.1"): E(4, "T.4.1.1", None, "Resimden Tahmin Ediyorum", [
 [
  resim("Öğretmenin bir metin okuyacak. Önce resme bak: Metin ne hakkında olabilir? Tahminini yaz.", "4/T.4.1.1/V05", gyuk=34, satir=1, ikon="dusun",
        cevap="Arılar, çiçekler ve balın nasıl yapıldığı hakkında olabilir."),
  resimler("Bu resimlerle ilgili metinlerin konusunu tahmin et. Kutulara yaz.", [
   ("4/T.4.1.1/V04", "A", "Uzay", None), ("4/T.4.1.1/V09", "B", "Ekmeğin yolculuğu", None), ("4/T.4.1.1/V13", "C", "Yenilenebilir enerji", None)],
   gyuk=22, sutun=33, bos_en=36, cevap="A uzay/uydular · B buğdaydan una, ekmeğe · C güneş ve rüzgâr enerjisi"),
 ],
 [
  tablo("Metni dinle. Tahminin doğru çıktı mı? Karşılaştır.", ["Tahminim", "Metnin konusu", "Doğru çıktı mı?"], [["?", "?Arıların bal yapması ve polen taşıması", "?"]], yuk=14,
        ikon="dinle", cevap="Metnin konusu: arıların bal yapması ve bitkilere faydası"),
  dy("Dinlediğin metne göre D ya da Y.", [("Arılar nektarı peteklere doldurur.", "D"), ("Bal, arıların kanat çırpmasıyla suyunu kaybeden nektardan oluşur.", "D"),
   ("Arılar yalnız akşamları çalışır.", "Y")], duz="3. Sabahın erken saatlerinde çıkarlar."),
  isaret("Tahmin yaparken resimde nelere baktın?", [("Resimdeki varlıklara", 1), ("Renklere ve mevsime", 1), ("Resmin boyutuna", 0)], ikon="gozle"),
  adim("“Resim kutusu” oyunu: Gruptan biri bir resim seçsin, diğerleri metnin konusunu tahmin etsin.", ["Resmi gösterin.", "Herkes bir tahmin söylesin.",
   "Resmi seçen kişi kısaca bir hikâye anlatsın."], rozet="Grup", ikon="grup", cevap="Gözlem: tahminleri resimdeki ipuçlarına dayanıyor mu?",
   gorsel_ekle=("4/T.4.1.1/V15", 18)),
 ]],
 ["Görsellere bakarak metnin konusunu tahmin edebiliyorum.", "Tahminimi dinlediklerimle karşılaştırabiliyorum.", "Tahmin yaparken ipuçlarını kullanabiliyorum."],
 dinle=ARI,
 amac="Öğrenci görsellerden hareketle dinleyeceği metnin konusunu tahmin eder ve dinledikten sonra tahminini doğrular.",
 materyal=["Etkinlik sayfası", "Dinleme metni"], uygulama=["1-2. görevleri dinlemeden önce yaptırın.", "Metni okuyun; 3-4. görevleri dinleme sonrası yaptırın."],
 destek="Tahminini tek kelimeyle söylesin.", zengin="Kendi seçtiği bir resim için kısa bir bilgi metni yazsın.",
 olcme="Tahminleri görseldeki ipuçlarıyla tutarlı mı?")

# ---------------- T.4.1.3 ----------------
if yap("T.4.1.3"): E(4, "T.4.1.3", None, "Dinlediğimi Anlatıyorum", [
 [
  resim("Öğretmeninin okuduğu “İtfaiyeci Kerem” hikâyesini dinle. Olayları sırala.", "4/T.4.3.20/V10", gyuk=28, ikon="dinle", alt=[
   T(["Önce", "Sonra", "En sonunda"], [["?Kedi ağaca tırmandı, inemedi.", "?Ece itfaiyeyi aradı, itfaiyeci merdivenle çıktı.", "?Kedi kurtarıldı, Ece teşekkür etti."]], yuk=14)],
   cevap="Kedi ağaçta kaldı → itfaiye çağrıldı, itfaiyeci merdivenle çıktı → kedi kurtarıldı"),
  esl("Hikâyedeki kişileri yaptıklarıyla eşleştir.", ["Ece", "İtfaiyeci", "Kedi"], ["Ağaçtan inemedi.", "Merdivenle ağaca çıktı.", "Yardım istedi, teşekkür etti."],
      "Ece → yardım istedi · İtfaiyeci → merdivenle çıktı · Kedi → inemedi"),
  resim("Resimdeki çocuk gibi Ece'nin duygusu da hikâyede değişti. Başta ve sonda nasıldı? Neden?", "2/T.D.2.3/V13", gyuk=22, satir=1, ikon="dusun",
        cevap="Başta korkmuş, üzgündü; kedisi kurtarılınca sevindi."),
 ],
 [
  yazi("Hikâyeyi ana hatlarıyla, üç-dört cümleyle yaz.", "Ece'nin kedisi ağaca çıkıp inemedi. Ece itfaiyeyi aradı. İtfaiyeci merdivenle çıkıp kediyi kurtardı. Ece ona teşekkür etti.",
       satir=3, gorsel_ekle=("3/T.D.3.3/V08", 22)),
  isaret("Ana hatlarıyla anlatırken nelere dikkat edilir?", [("Olayları sırayla anlatırım.", 1), ("Önemli olayları seçerim.", 1), ("Her ayrıntıyı uzun uzun anlatırım.", 0)]),
  adim("Hikâyeyi bir arkadaşına bir dakikada anlat.", ["Arkadaşın süre tutsun.", "Sıra karışırsa arkadaşın hatırlatsın."], rozet="İkili", ikon="konus", cevap="Gözlem."),
 ]],
 ["Dinlediğim olayları sıralayabiliyorum.", "Önemli olayları seçebiliyorum.", "Dinlediğimi kısaca anlatabiliyorum."],
 dinle="Bir pazar öğleden sonra Ece'nin kedisi Tarçın, bahçedeki yüksek çam ağacına tırmandı. Ama aşağı inemedi, korkuyla miyavlamaya başladı. "
       "Ece önce kediyi çağırdı, olmadı. Sonra annesiyle birlikte itfaiyeyi aradı. Kısa süre sonra itfaiye aracı geldi. Bir itfaiyeci uzun merdiveni ağaca dayadı ve yavaşça tırmandı. "
       "Tarçın'ı kucağına alıp aşağı indirdi. Ece, itfaiyeciye sarılıp “Çok teşekkür ederim!” dedi.",
 amac="Öğrenci dinlediği metni olay sırasını koruyarak ana hatlarıyla anlatır.",
 materyal=["Etkinlik sayfası", "Dinleme metni"], uygulama=["Metni iki kez okuyun.", "4. görevde gereksiz ayrıntıları ayıklamayı modelleyin."],
 destek="Önce-sonra-en sonunda kartlarıyla anlatsın.", zengin="Hikâyeyi kedinin gözünden anlatsın.", olcme="Anlatımı kısa, sıralı ve temel olayları içeriyor mu?")

# ---------------- T.4.1.4 ----------------
if yap("T.4.1.4"): E(4, "T.4.1.4", None, "Bilmediğim Kelimeler", [
 [
  resim("Öğretmenin “Kervansaray” metnini okuyacak. Dinlerken bilmediğin kelimeleri yaz.", "4/T.4.1.1/V06", gyuk=28, ikon="dinle", alt=[O(["… ", "… ", "… "])],
        cevap="Örnek: kervansaray, kervan, han, konaklamak"),
  tablo("Kelimelerin anlamını tahmin et. Sonra sözlükten kontrol et.", ["Kelime", "Tahminim", "Sözlükteki anlamı"], [
   ["kervan", "?", "?Yük taşıyan, birlikte yolculuk eden hayvan ve insan topluluğu"], ["konaklamak", "?", "?Bir yerde geceyi geçirmek"],
   ["avlu", "?", "?Binanın ortasındaki üstü açık alan"]], yuk=10, ikon="dusun"),
  resim("Dede kervansarayı anlatıyor. Yeni öğrendiğin iki kelimeyi kullanarak dedenin söyleyebileceği bir cümle yaz.", "3/T.O.3.2/V11", gyuk=24, satir=1, ikon="konus",
        cevap="Örnek: Eskiden kervanlar bu kervansarayda konaklardı."),
 ],
 [
  esl("Kelimeleri anlamlarıyla eşleştir.", ["tüccar", "yolcu", "kağnı"], ["Yolculuk yapan kimse", "Ticaret yapan kimse", "Öküzlerin çektiği iki tekerlekli araba"],
      "tüccar → ticaret yapan · yolcu → yolculuk yapan · kağnı → öküz arabası", gorsel_ekle=("3/T.O.3.2/V12", 18)),
  yazi("“Konaklamak” kelimesini kendi cümlende kullan.", "Örnek: Tatilde dağdaki bir otelde konakladık.", satir=1),
  adim("Kelime dedektifi: Grubunuzla yeni öğrendiğiniz kelimeler için birer kart yapın.", ["Kelimeyi yazın.", "Anlamını yazın.", "Resmini çizin ve sınıf panosuna asın."],
       rozet="Grup", cevap="Gözlem."),
 ]],
 ["Dinlerken bilmediğim kelimeleri fark edebiliyorum.", "Kelimenin anlamını cümleden tahmin edebiliyorum.", "Tahminimi sözlükle kontrol edebiliyorum."],
 dinle="Eskiden tüccarlar mallarını kervanlarla şehirden şehre taşırdı. Kervanlar develer, atlar ve kağnılardan oluşurdu. Yolculuk günlerce sürerdi. "
       "Yolcular geceleri yollardaki kervansaraylarda konaklardı. Kervansarayların büyük bir kapısı ve ortasında geniş bir avlusu vardı. "
       "Burada hayvanlar dinlenir, yolcular yemek yer ve uyurdu. Kervansaraylar, yolcuların güvenle konakladığı yerlerdi.",
 amac="Öğrenci dinlediği metinde bilmediği kelimelerin anlamını bağlamdan tahmin eder ve sözlükle doğrular.",
 materyal=["Etkinlik sayfası", "Dinleme metni", "Sözlük", "Boş kartlar"], uygulama=["Metni okurken bilinmeyen kelimeleri vurgulayın.", "6. görev için kartları dağıtın."],
 destek="Tahmin için kelimenin geçtiği cümleyi yeniden okuyun.", zengin="Kelimelerle kısa bir yolculuk hikâyesi yazsın.", olcme="Tahminleri bağlama uygun mu?")

# ---------------- T.4.1.5 ----------------
if yap("T.4.1.5"): E(4, "T.4.1.5", None, "Konu Ne?", [
 [
  resim("Öğretmenin bir metin okuyacak. Dinle ve metnin konusunu bul.", "4/T.4.3.16/V02", gyuk=30, satir=1, ikon="dinle",
        cevap="Deprem çantasının hazırlanması."),
  isaret("Metnin konusunu bulmak için hangi soruyu sorarız?", [("Metin ne hakkında?", 1), ("Metin kaç cümle?", 0), ("Metinde kim konuşuyor?", 0)]),
  resimler("Bu resimler hangi konuyu anlatıyor? Altlarına yaz.", [("4/T.4.3.16/V03", "", "Trafik kuralları", None), ("4/T.4.3.16/V04", "", "Sağlıklı beslenme", None),
   ("4/T.4.3.16/V07", "", "Tasarruf", None)], gyuk=22, sutun=33, bos_en=34, cevap="Trafik · sağlıklı beslenme · tasarruf"),
 ],
 [
  sinif("Hangileri deprem çantasına konur?", [("Konur", "A, B, D, E"), ("Konmaz", "C, F")], ogeler=["A. Su", "B. El feneri", "C. Oyun konsolu", "D. İlk yardım çantası",
        "E. Düdük", "F. Ağır kitaplar"], yuk=12),
  yazi("Bu metne bir başlık önerir misin? Başlık ile konu arasındaki farkı düşün.", "Örnek başlık: Hazırlıklı Olalım. Konu: deprem çantası hazırlamak.", satir=1, ikon="dusun",
       gorsel_ekle=("4/T.4.3.28/V12", 20)),
  adim("Ailenle evinizdeki deprem çantasını kontrol edin.", ["Listeyi okuyun.", "Eksikleri yazın."], rozet="Aile", ikon="grup", alt=[Y(1)], cevap="Öğrenciye özgü."),
 ]],
 ["Dinlediğimin konusunu bulabiliyorum.", "Konuyu tek cümleyle söyleyebiliyorum.", "Konu ile başlığı ayırt edebiliyorum."],
 dinle="Deprem ülkemizde sık görülen bir doğal afettir. Bu yüzden her evde bir deprem çantası bulunmalıdır. Çantaya su, uzun süre bozulmayan yiyecekler, el feneri, yedek pil, düdük, "
       "ilk yardım malzemeleri ve önemli belgelerin birer kopyası konmalıdır. Çanta, kapıya yakın ve kolay ulaşılan bir yerde durmalıdır. Çantadaki su ve yiyecekler belirli aralıklarla yenilenmelidir.",
 amac="Öğrenci dinlediği/izlediği metnin konusunu belirler.",
 materyal=["Etkinlik sayfası", "Dinleme metni"], uygulama=["Konunun “Ne hakkında?” sorusunun cevabı olduğunu vurgulayın."],
 destek="Seçenekler arasından konu seçsin.", zengin="Başka bir afet için hazırlık listesi yapsın.", olcme="Konuyu tek ifadeyle doğru söylüyor mu?")

# ---------------- T.4.1.6 ----------------
if yap("T.4.1.6"): E(4, "T.4.1.6", None, "Ana Fikri Buluyorum", [
 [
  resim("Öğretmenin “Lego Kule” hikâyesini okuyacak. Dinle ve ana fikri yaz.", "4/T.4.3.17/V08", gyuk=30, satir=2, ikon="dinle",
        cevap="Birlikte çalışırsak tek başımıza yapamayacağımız işleri başarabiliriz."),
  isaret("Hangisi bu hikâyenin ana fikri değildir?", [("Yardımlaşma başarı getirir.", 0), ("Lego oyuncaktır.", 1), ("Birlikte çalışmak güzeldir.", 0)],
         cevap="“Lego oyuncaktır.” ana fikir değildir."),
  resim("Resimdeki olayın ana fikri ne olabilir? Yaz.", "4/T.4.3.17/V03", gyuk=24, satir=1, ikon="dusun", cevap="Dürüst olmalıyız; bulduğumuzu sahibine vermeliyiz."),
 ],
 [
  resimler("Bu resimler hangi duyguyu veriyor? Altına yaz.", [("4/T.4.3.17/V09", "", "Hüzün, can sıkıntısı", None), ("4/T.4.3.17/V10", "", "Sevinç", None),
   ("4/T.4.3.17/V11", "", "Özlem", None)], gyuk=22, sutun=33, bos_en=30, cevap="Hüzün · sevinç · özlem"),
  esl("Hikâyeleri ana fikirleriyle eşleştir.", ["Bulduğu parayı sahibine verdi.", "Sandviçini arkadaşıyla paylaştı.", "Defalarca düşse de bisiklet sürmeyi öğrendi."],
      ["Paylaşmak mutluluktur.", "Dürüstlük önemlidir.", "Pes etmeyen başarır."], "Para → dürüstlük · Sandviç → paylaşmak · Bisiklet → pes etmemek"),
  adim("Ana fikir avı: Grubunuzla bildiğiniz bir masalı seçin, ana fikrini tek cümleyle yazıp sınıfa okuyun.", ["Masalı seçin.", "Ana fikri yazın.", "Sınıf tahmin etsin."],
       rozet="Grup", alt=[Y(1)], cevap="Öğrenciye özgü."),
 ]],
 ["Dinlediğimin ana fikrini bulabiliyorum.", "Ana fikirle konuyu ayırabiliyorum.", "Metnin ana duygusunu fark edebiliyorum."],
 dinle="Kerem tek başına en yüksek lego kuleyi yapmak istiyordu. Ama kule her seferinde yıkıldı. Ece ile Yusuf yardım etmek istedi. Kerem önce istemedi. "
       "Sonra “Deneyelim.” dedi. Ece parçaları renklerine göre ayırdı, Yusuf alt katları sağlam yaptı, Kerem de üst katları dikkatle dizdi. Sonunda sınıfın en yüksek kulesi ortaya çıktı. Üçü birden sevinçle bağırdı.",
 amac="Öğrenci dinlediği metnin ana fikrini/ana duygusunu belirler.",
 materyal=["Etkinlik sayfası", "Dinleme metni"], uygulama=["Ana fikrin “Yazar bize ne demek istiyor?” sorusunun cevabı olduğunu belirtin."],
 destek="Seçenekli ana fikirlerle başlayın.", zengin="Aynı ana fikre uygun kendi hikâyesini yazsın.", olcme="Ana fikri konudan ayırabiliyor mu?", bicim="grup")

# ---------------- T.4.1.7 ----------------
if yap("T.4.1.7"): E(4, "T.4.1.7", None, "Soruları Cevaplıyorum", [
 [
  resim("Öğretmenin “Ay'a Yolculuk” metnini okuyacak. Dinle ve soruları cevapla.", "4/T.4.3.26/V07", gyuk=28, ikon="dinle", alt=[
   T(["Soru", "Cevap"], [["İnsan Ay'a ilk kez ne zaman ayak bastı?", "?1969 yılında"], ["Astronotlar neden özel giysi giyer?", "?Ay'da hava olmadığı için"],
                         ["Ay'da ayak izleri neden silinmez?", "?Rüzgâr olmadığı için"]], yuk=9)], cevap="1969 · havasızlık · rüzgâr yok"),
  resim("Dinlediklerine göre bu resimde yanlış olan ne? Neden?", "4/T.4.3.26/V06", gyuk=24, satir=2, ikon="dusun",
        cevap="Ay'da hava olmadığı için özel giysi olmadan piknik yapılamaz."),
 ],
 [
  dy("Dinlediklerine göre işaretle.", [("Ay'da yürümek Dünya'dakinden zordur.", "D"), ("Ay'da hava vardır.", "Y"), ("Astronotlar Ay'dan taş getirmiştir.", "D")],
     duz="2. Ay'da hava yoktur.", gorsel_ekle=("4/T.4.1.1/V04", 18)),
  esl("Soru kelimelerini cevaplarıyla eşleştir.", ["Kim?", "Ne zaman?", "Neden?"], ["1969'da", "Astronotlar", "Hava olmadığı için"], "Kim → astronotlar · Ne zaman → 1969 · Neden → hava olmadığı için"),
  yazi("Metinle ilgili sen de bir soru yaz. Arkadaşın cevaplasın.", "Öğrenciye özgü.", satir=2, rozet="İkili", ikon="konus"),
  isaret("Sorulara cevap verirken ne yaptın?", [("Dinlediklerimi hatırladım.", 0), ("Not aldıklarıma baktım.", 0), ("Tahmin ettim.", 0)], cevap="Öğrenciye özgü."),
 ]],
 ["Dinlediklerimle ilgili sorulara cevap verebiliyorum.", "Neden sorularını cevaplayabiliyorum.", "Dinlediğimle ilgili soru sorabiliyorum."],
 dinle="İnsanlar yüzyıllarca Ay'a gitmeyi hayal etti. Bu hayal 1969 yılında gerçek oldu. Astronotlar bir roketle Ay'a ulaştı ve Ay'ın yüzeyinde yürüdü. "
       "Ay'da hava yoktur. Bu yüzden astronotlar nefes almalarını sağlayan özel giysiler giyer. Ay'da yürümek de zordur, astronotlar adeta zıplayarak ilerler. "
       "Ay'da rüzgâr olmadığı için astronotların ayak izleri hâlâ yerinde durur. Astronotlar dönerken incelemek için Ay'dan taş ve toprak getirdiler.",
 amac="Öğrenci dinlediği/izlediği metne yönelik sorulara cevap verir.",
 materyal=["Etkinlik sayfası", "Dinleme metni"], uygulama=["Soruları dinlemeden önce okutun.", "5. görevi ikili yaptırın."],
 destek="Metni bölüm bölüm okuyup soruları ara ara sorun.", zengin="Ay hakkında üç soru daha hazırlasın.", olcme="Neden sorularını metne dayanarak cevaplıyor mu?")

# ---------------- T.4.1.8 ----------------
if yap("T.4.1.8"): E(4, "T.4.1.8", None, "Başlıklar Öneriyorum", [
 [
  resim("Öğretmenin bir hikâye okuyacak. Dinle ve hikâyeye üç farklı başlık öner.", "4/T.4.3.17/V06", gyuk=26, ikon="dinle", alt=[Y(3)],
        cevap="Örnek: Pes Etmeyen Yusuf · Bisiklet Dersi · Dedemle Başardım"),
  isaret("İyi bir başlık nasıl olmalı?", [("Kısa olmalı.", 1), ("Metnin konusuyla ilgili olmalı.", 1), ("Merak uyandırmalı.", 1), ("Çok uzun bir cümle olmalı.", 0)]),
  resim("Bu üç kitap kapağına birer başlık yaz.", "3/T.Y.3.2/V13", gyuk=22, satir=1, ikon="yaz", cevap="Öğrenciye özgü (ör. Yıldızlara Yolculuk, Çevik Ceylan, Mavi Deniz)."),
 ],
 [
  resimler("Resimlere uygun başlıklar yaz.", [("4/T.4.3.17/V12", "", "Yağmurdaki Dost", None), ("4/T.4.3.16/V08", "", "Sokak Kedisi", None),
   ("4/T.4.3.16/V01", "", "Bir Fidan Bir Umut", None)], gyuk=22, sutun=33, bos_en=34, cevap="Öğrenciye özgü başlıklar (ör. Yağmurdaki Dost)."),
  tablo("Arkadaşlarının başlıklarını topla, en beğendiğini işaretle.", ["Arkadaşım", "Önerdiği başlık", "Beğendim ✓"], [["?", "?", "?"], ["?", "?", "?"]], yuk=10,
        rozet="Grup", ikon="grup", cevap="Öğrenciye özgü."),
  yazi("Seçtiğin başlığı neden beğendin?", "Öğrenciye özgü gerekçe.", satir=1, ikon="dusun"),
 ]],
 ["Dinlediğime farklı başlıklar önerebiliyorum.", "Başlığın konuya uygun olmasına dikkat ediyorum.", "Başlıkları karşılaştırıp seçebiliyorum."],
 dinle="Yusuf bisiklet sürmeyi bir türlü öğrenemiyordu. Her denemede düşüyor, dizlerini yaralıyordu. Bir gün dedesi “Gel, birlikte deneyelim.” dedi. "
       "Dedesi bisikletin arkasından tuttu, Yusuf pedal çevirdi. Günlerce çalıştılar. Bir sabah dedesi elini bıraktı ama Yusuf fark etmedi. Kendi başına parkın sonuna kadar gitti. "
       "Döndüğünde dedesi alkışlıyordu. Yusuf o gün pes etmemenin ne demek olduğunu öğrendi.",
 amac="Öğrenci dinlediği/izlediği metne farklı başlıklar önerir.",
 materyal=["Etkinlik sayfası", "Dinleme metni"], uygulama=["Başlıkları tahtaya yazıp oylamayla seçin."], destek="Başlığı iki kelimeyle sınırlayın.",
 zengin="Başlıklarını konu, ana fikir ve kişi adı içerenler diye gruplasın.", olcme="Başlıklar metinle ilgili ve kısa mı?", bicim="grup")

# ---------------- T.4.1.9 ----------------
if yap("T.4.1.9"): E(4, "T.4.1.9", None, "Görüşümü Söylüyorum", [
 [
  resim("Öğretmenin “Güneş ve Rüzgâr” metnini okuyacak. Dinle ve görüşünü yaz: Evlerde güneş paneli kullanılmalı mı?", "4/T.4.1.1/V13", gyuk=28, satir=2, ikon="dinle",
        cevap="Öğrenciye özgü gerekçeli görüş (ör. Evet, çünkü güneş tükenmez ve çevreyi kirletmez)."),
  sinif("Metindeki bilgiler ve kişisel görüşler: Harflerini yaz.", [("Bilgi", "A, C"), ("Görüş", "B, D")], ogeler=["A. Güneş enerjisi tükenmez.", "B. Bence her okula panel konmalı.",
        "C. Rüzgâr türbinleri elektrik üretir.", "D. Türbinler çok güzel görünüyor."], yuk=12),
  resim("Okul bahçesine hangisi yapılsın? Görüşünü bir gerekçeyle yaz.", "3/T.K.3.2/V04", gyuk=22, satir=1, ikon="dusun", cevap="Öğrenciye özgü gerekçeli görüş."),
 ],
 [
  tablo("Görüşünü gerekçeleriyle yaz.", ["Görüşüm", "Birinci gerekçem", "İkinci gerekçem"], [["?", "?", "?"]], yuk=16, ikon="dusun", cevap="Öğrenciye özgü.",
        gorsel_ekle=("3/T.K.3.2/V12", 18)),
  isaret("Görüş bildirirken hangi sözleri kullanabilirim?", [("Bence…", 1), ("Bana göre…", 1), ("Kesinlikle sen yanılıyorsun!", 0), ("Bu konuda düşüncem…", 1)]),
  adim("Dört köşe tartışması: “Okula güneş paneli koyalım mı?”", ["Katılıyorum, katılmıyorum, kararsızım köşelerinden birine geç.", "Görüşünü bir gerekçeyle söyle.",
   "Fikrin değişirse köşe değiştir."], rozet="Hareketli", cevap="Gözlem: görüşünü gerekçelendiriyor mu, saygıyla dinliyor mu?"),
 ]],
 ["Dinlediklerimle ilgili görüşümü söyleyebiliyorum.", "Görüşümü gerekçelerle destekleyebiliyorum.", "Bilgi ile görüşü ayırt edebiliyorum."],
 dinle="Güneş ve rüzgâr, hiç tükenmeyen enerji kaynaklarıdır. Güneş panelleri, güneş ışığını elektriğe dönüştürür. Rüzgâr türbinleri ise rüzgârın gücüyle döner ve elektrik üretir. "
       "Bu kaynaklar havayı kirletmez. Bazı insanlar panellerin pahalı olduğunu söyler. Ancak paneller yıllarca çalışır ve elektrik faturasını azaltır. Pek çok okul ve ev, çatısına güneş paneli kurmaya başladı.",
 amac="Öğrenci dinlediği/izlediği metinle ilgili görüşlerini gerekçeleriyle ifade eder.",
 materyal=["Etkinlik sayfası", "Dinleme metni", "Köşe kartları"], uygulama=["Bilgi ile görüş farkını örnekle açıklayın.", "6. görevi sınıfın köşelerini kullanarak yapın."],
 destek="“Bence…, çünkü…” kalıbını kullansın.", zengin="Görüşünü bir paragraf hâlinde yazsın.", olcme="Gerekçeleri metindeki bilgilere dayanıyor mu?", bicim="grup")

# ---------------- T.4.1.10 ----------------
if yap("T.4.1.10"): E(4, "T.4.1.10", None, "Hikâyeyi Canlandırıyoruz", [
 [
  resim("Öğretmenin “Kurt ile Koyun” masalını okuyacak. Dinle ve kahramanları tanı.", "4/T.4.3.26/V05", gyuk=28, ikon="dinle", alt=[
   T(["Kahraman", "Nasıl biri?", "Nasıl konuşur?"], [["Kurt", "?Kurnaz", "?Tatlı dilli, sinsi"], ["Koyun", "?Akıllı, dikkatli", "?Sakin, nazik"], ["Çoban köpeği", "?Cesur", "?Gür sesli"]], yuk=9)],
   cevap="Kurt kurnaz · koyun akıllı · köpek cesur"),
  adim("Canlandırma planı yapın.", ["Rolleri dağıtın: anlatıcı, kurt, koyun, köpek.", "Olayların sırasını belirleyin.", "Basit maske ya da kart hazırlayın."],
       rozet="Grup", cevap="Gözlem."),
  resim("Bu sahnede kurt ve koyun ne söylüyor olabilir? Birer cümle yaz.", "2/T.O.2.3/V11", gyuk=22, satir=2, ikon="konus",
        cevap="Kurt: Gel, sana tatlı otlar göstereyim. Koyun: Teşekkürler, ama önce sana bir şarkı söyleyeyim."),
 ],
 [
  tablo("Sahneleri sırala, her sahnede kimin ne söylediğini yaz.", ["Sahne", "Kim?", "Ne söylüyor / ne yapıyor?"], [
   ["1", "?Kurt", "?Koyunu kandırmak için tatlı sözler söyler."], ["2", "?Koyun", "?Köpeği çağırmak için zaman kazanır."], ["3", "?Köpek", "?Havlayarak kurdu kovalar."]], yuk=9,
   ikon="konus"),
  isaret("Canlandırırken nelere dikkat ederiz?", [("Kahramana uygun ses tonu", 1), ("Beden dili ve yüz ifadesi", 1), ("Seyircilere arkamızı dönmek", 0)],
         gorsel_ekle=("4/T.4.1.1/V01", 20)),
  yazi("Canlandırmadan sonra: Hangi kahramanı oynamak en zordu? Neden?", "Öğrenciye özgü.", satir=1, ikon="dusun"),
 ]],
 ["Hikâyedeki kahramanları tanıyabiliyorum.", "Rolümü uygun ses ve hareketlerle canlandırabiliyorum.", "Grubumla uyum içinde çalışabiliyorum."],
 dinle="Bir zamanlar yemyeşil bir çayırda bir koyun otluyordu. Ağaçların arkasından bir kurt çıktı. “Ne güzel bir gün, gel seninle şu tepeye çıkalım, oradaki otlar daha tatlı.” dedi. "
       "Koyun kurdun niyetini anladı. “Olur ama önce sana bir şarkı söyleyeyim.” dedi ve yüksek sesle melemeye başladı. Sesi duyan çoban köpeği koşarak geldi, havlayarak kurdu kovaladı. "
       "Koyun, aklını kullanarak kendini kurtarmıştı.",
 amac="Öğrenci dinlediği/izlediği hikâye edici metni canlandırır.",
 materyal=["Etkinlik sayfası", "Dinleme metni", "Maske ya da isim kartları"], uygulama=["Grupları 4 kişilik kurun.", "Canlandırmaları sırayla izleyin, olumlu geri bildirim verin."],
 destek="Anlatıcı rolünü üstlensin.", zengin="Masala yeni bir kahraman ekleyip canlandırsın.", olcme="Kahramanın özelliğini ses ve harekete yansıtıyor mu?", bicim="grup")

# ---------------- T.4.1.11 ----------------
if yap("T.4.1.11"): E(4, "T.4.1.11", None, "Dinlediğimi Değerlendiriyorum", [
 [
  resim("Öğretmenin bir reklam metni okuyacak. Dinle ve değerlendir.", "4/T.4.3.16/V04", gyuk=28, ikon="dinle", alt=[
   T(["Reklam ne öneriyor?", "Doğru bir bilgi mi?", "Neden?"], [["?Her gün şekerli içecek içmek", "?Hayır", "?Fazla şeker sağlığa zararlıdır."]], yuk=14)],
   cevap="Reklam şekerli içeceği öneriyor; abartılı ve sağlığa uygun değil."),
  dy("Reklamdaki ifadeler doğru mu? İşaretle.", [("“Bu içecek seni bir günde şampiyon yapar.”", "Y"), ("“İçinde şeker vardır.”", "D"), ("“Su yerine bunu için.”", "Y")],
     duz="Abartılı ve sağlığa uygun olmayan ifadeler yanlıştır."),
  resim("Dede ve Kerem belgesel izliyor. Belgeselin doğru bilgi verdiğinden nasıl emin olabilirler?", "2/T.D.2.1/V14", gyuk=22, satir=1, ikon="dusun",
        cevap="Bilgiyi başka güvenilir kaynaklarla (kitap, ansiklopedi, uzman) karşılaştırarak."),
 ],
 [
  isaret("Dinlediğim/izlediğim bir içeriği değerlendirirken kendime sorarım:", [("Bu bilgi doğru mu?", 1), ("Abartı var mı?", 1), ("Kim, ne amaçla söylüyor?", 1),
         ("Sesi güzel mi?", 0)], ikon="dusun", gorsel_ekle=("4/T.4.3.22/V14", 18)),
  esl("İçerikleri amaçlarıyla eşleştir.", ["Reklam", "Haber", "Belgesel"], ["Bir olayı duyurmak", "Ürün satmak", "Bilgi vermek"], "Reklam → satmak · Haber → duyurmak · Belgesel → bilgi vermek"),
  adim("Grubunuzla sağlıklı bir yiyecek için doğru bilgiler içeren kısa bir reklam hazırlayıp sunun.", ["Ürünü seçin.", "Doğru bilgileri yazın.", "Sınıfa sunun."],
       rozet="Grup", alt=[Y(1)], cevap="Öğrenciye özgü; abartısız, doğru bilgi."),
 ]],
 ["Dinlediğimin doğru olup olmadığını sorgulayabiliyorum.", "Abartılı ifadeleri fark edebiliyorum.", "İçeriğin amacını belirleyebiliyorum."],
 dinle="(Reklam okuyunuz, abartılı tonla) “Şimşek Gazoz! Her gün üç şişe iç, bir günde şampiyon ol! İçinde bol şeker var, sana enerji verir. Artık su içmene gerek yok, Şimşek Gazoz yeter! Hemen al, hemen iç!”",
 amac="Öğrenci dinlediği/izlediği içeriği doğruluk, abartı ve amaç bakımından değerlendirir.",
 materyal=["Etkinlik sayfası", "Dinleme metni (reklam)"], uygulama=["Reklamı abartılı bir tonla okuyun.", "Sağlıklı beslenme bilgisiyle ilişkilendirin."],
 destek="Doğru ve yanlış ifadeleri renkli kartla ayırsın.", zengin="Evde izlediği bir reklamı değerlendirsin.", olcme="Abartıyı ve amacı fark ediyor mu?", bicim="grup")

# ---------------- T.4.1.12 ----------------
if yap("T.4.1.12"): E(4, "T.4.1.12", None, "Dinleme Stratejilerim", [
 [
  resim("Öğretmenin “Leyleklerin Göçü” metnini okuyacak. Dinlerken not al.", "4/T.4.1.1/V07", gyuk=24, ikon="dinle", alt=[
   T(["Ne zaman göç eder?", "Nereye göç eder?", "Neden göç eder?", "Ne zaman döner?"], [["?Ağustos sonu", "?Afrika'ya", "?Kışın yiyecek bulamadıkları için", "?İlkbaharda"]], yuk=14)],
   cevap="Ağustos sonu · Afrika · yiyecek azlığı · ilkbahar"),
  esl("Dinleme stratejilerini açıklamalarıyla eşleştir.", ["Not alarak dinleme", "Soru sorarak dinleme", "Tahmin ederek dinleme"],
      ["Konuyu önceden kestiririm.", "Önemli bilgileri yazarım.", "Anlamadığım yeri sorarım."], "Not alma → yazarım · Soru sorma → sorarım · Tahmin → kestiririm"),
  resim("Resimdeki çocuk hangi dinleme/izleme stratejilerini kullanıyor? Yaz.", "3/T.D.3.1/V03", gyuk=22, satir=1, ikon="gozle",
        cevap="Önce sorularını yazıyor, sonra izliyor, en son arkadaşına anlatarak özetliyor."),
 ],
 [
  resim("Aşağıdaki not alma şablonunu kullanarak notlarını düzenle.", "3/T.D.3.1/V14", gyuk=22, satir=2, ikon="yaz", cevap="Notlar kişi, yer, zaman, olay simgelerine göre düzenlenir."),
  isaret("Bu etkinlikte hangi stratejileri kullandım?", [("Not aldım.", 0), ("Soru sordum.", 0), ("Tahmin ettim.", 0), ("Özetledim.", 0)], cevap="Öğrenciye özgü."),
  adim("Notlarına bakarak metni arkadaşına özetle.", ["Önce notlarını oku.", "Sırasıyla anlat.", "Arkadaşın eksik bilgiyi tamamlasın."], rozet="İkili", ikon="konus", cevap="Gözlem."),
 ]],
 ["Dinlerken not alabiliyorum.", "Dinlerken soru sorabiliyorum.", "Notlarımla özet yapabiliyorum."],
 dinle="Leylekler baharda ülkemize gelir, çatılara ve bacalara yuva yapar. Yavrularını burada büyütür. Ağustos ayının sonunda gökyüzünde büyük leylek sürüleri görülür. "
       "Çünkü kışın burada kurbağa, balık ve böcek gibi yiyecekleri bulmak zorlaşır. Leylekler binlerce kilometre uçarak Afrika'ya göç eder. İlkbaharda ise aynı yuvalarına geri dönerler.",
 amac="Öğrenci dinleme stratejilerini (not alarak, soru sorarak, tahmin ederek dinleme) uygular.",
 materyal=["Etkinlik sayfası", "Dinleme metni"], uygulama=["Not almayı tahtada modelleyin.", "Metni iki kez okuyun."], destek="Tek kelimelik notlara izin verin.",
 zengin="Başka bir göçmen kuşu araştırıp not alarak sunsun.", olcme="Notları özet çıkarmaya yetiyor mu?", bicim="ikili")
