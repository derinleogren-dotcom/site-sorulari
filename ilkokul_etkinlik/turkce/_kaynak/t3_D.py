import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = sys.argv[1:] and [a for a in sys.argv[1:] if not a.startswith("-")]

def yap(kod):
    return not SEC or kod in SEC

# ---------------- T.D.3.1 ----------------
if yap("T.D.3.1"): E(3, "T.D.3.1", None, "Dinlemeye Hazırım!", [
 [
  resim("Kerem iki farklı yerde dinliyor. Hangisinde daha iyi anlar? Nedenini yaz.", "3/T.D.3.1/V05", gyuk=42, satir=2,
        cevap="Kütüphanede daha iyi anlar. Orası sessizdir; sokaktaki gürültü dikkatini dağıtır."),
  esl("Dinlemeden önce amacını belirle. Her durumu dinleme amacıyla eşleştir.",
      ["Hava durumu haberini dinleyeceğim.", "Dedem masal anlatacak.", "Öğretmenim gezi kurallarını söyleyecek.", "Kurtlarla ilgili belgesel izleyeceğim."],
      ["Kurtlar hakkında bilgi edinmek", "Yarın şemsiye alıp almayacağımı öğrenmek", "Gezide ne yapacağımı öğrenmek", "Eğlenmek, hoşça vakit geçirmek"],
      "Hava durumu → şemsiye · Masal → eğlenmek · Gezi kuralları → ne yapacağımı öğrenmek · Belgesel → kurtlar hakkında bilgi"),
  resim("Ne dinlemek ya da izlemek istersin? Bu araçlardan birini seç, neden seçtiğini yaz.", "3/T.D.3.1/V02", gyuk=34, satir=1,
        cevap="Öğrenciye özgü (ör. Belgesel ekranını seçerim, hayvanları görerek öğrenmek isterim.)", ikon="dusun"),
 ],
 [
  resim("Öğretmenin “Uçurtma Yarışı” metnini okuyacak. Dinlerken simgelerin yanına kısa notlar al. Sonra tabloyu doldur.",
        "3/T.D.3.1/V14", gyuk=34, ikon="dinle", alt=[
   T(["Kim?", "Nerede?", "Ne zaman?", "Ne oldu?"],
     [["?Kerem ve dedesi", "?Köydeki tepede", "?Pazar sabahı", "?Uçurtma ağaca takıldı, birlikte kurtarıp yarışı bitirdiler"]], yuk=16)],
   cevap="Kerem ve dedesi · köydeki tepe · pazar sabahı · uçurtma ağaca takıldı, kurtarıp yarışı tamamladılar"),
  G(isaret("Ece anlatıyor, Yusuf dinliyor. İyi bir dinleyici neler yapar? İşaretle.", [
   ("Konuşan kişinin yüzüne bakarım.", 1), ("Anlamadığım yeri, söz bitince sorarım.", 1),
   ("Arkadaşımla fısıldaşırım.", 0), ("Önemli yerleri kısaca not alırım.", 1), ("Telefonla oynarım.", 0)]),
   "3/T.K.3.3/V08", gyuk=30),
  adim("Kulaktan kulağa oynayın. Oyundan sonra soruyu cevaplayın.", [
   "Sıra olun. Öğretmeniniz ilk kişiye bir cümle fısıldasın.",
   "Cümleyi bir kez, yavaşça yanınızdakine fısıldayın.", "Son kişi cümleyi yüksek sesle söylesin."],
   rozet="Oyun", ikon="grup", alt=[M("Cümle değişti mi? Dinlerken nelere dikkat etmeliyiz?"), Y(1)],
   cevap="Cümle genellikle değişir. Dikkatle, sessiz bir ortamda ve konuşana odaklanarak dinlemeliyiz."),
 ]],
 ["Dinlemeden önce amacımı belirleyebiliyorum.", "Dinlerken kısa notlar alabiliyorum.", "Dinleme kurallarına uyuyorum."],
 dinle="Pazar sabahı Kerem, dedesiyle köydeki tepeye çıktı. Köyde uçurtma yarışı vardı. Kerem'in kırmızı uçurtması hızla yükseldi. "
       "Birden rüzgâr sertleşti ve uçurtma yaşlı ceviz ağacının dalına takıldı. Kerem çok üzüldü. Dedesi uzun bir sopayla ipi yavaşça çözdü. "
       "Uçurtma yeniden göğe yükseldi. Kerem yarışı birinci bitiremedi ama dedesine sarılıp “Asıl ödül seninle uçurtma uçurmak!” dedi.",
 amac="Öğrenci dinlemeden önce amacını belirler, uygun ortamı seçer, dinlerken not alır ve dinleme kurallarına uyar.",
 materyal=["Etkinlik sayfası", "Dinleme metni (öğretmen okur)"],
 uygulama=["1-3. görevleri dinleme öncesinde yaptırın. “Neden dinliyoruz?” sorusunu tartışın.",
           "4. görevde önce simgeleri birlikte inceleyin. Metni ilk okuyuşta yalnız dinletin, ikinci okuyuşta not aldırın.",
           "6. görevi sınıfça oynayın; oyundan sonra cümlenin neden değiştiğini konuşun."],
 destek="Not alırken yalnız tek kelime yazmasına izin verin (ör. Kerem, tepe, pazar, ağaç).",
 zengin="Evde bir hava durumu haberi dinleyip yarının havasını ve ne giyeceğini iki cümleyle yazsın.",
 olcme="Öğrenci dinleme amacını durumla ilişkilendirebiliyor mu? Notları kişi, yer, zaman, olay sorularına cevap verecek kadar yeterli mi? Dinlerken konuşana yöneliyor mu?")

# ---------------- T.D.3.2 ----------------
if yap("T.D.3.2"): E(3, "T.D.3.2", None, "Dinle, Anla, Sırala", [
 [
  resim("Öğretmenin “Deprem Tatbikatı” metnini okuyacak. Dinle ve resimlerin altına olayların sırasını yaz.", "3/T.D.3.2/V01",
        gyuk=40, ikon="dinle", alt=[O(["1. resim: ___", "2. resim: ___", "3. resim: ___", "4. resim: ___"])],
        cevap="Doğru sıra: 2 (alarm), 3 (sırayla yürüyüş), 4 (alana varış), 1 (sayım). Resimlere göre: 1. resim 4, 2. resim 1, 3. resim 2, 4. resim 3."),
  tablo("Metni dinlerken bu soruların cevabını bul. Kısaca yaz.", ["Soru", "Cevap"], [
   ["Tatbikat nerede yapıldı?", "?Okulda"], ["Alarm çalınca çocuklar ilk ne yaptı?", "?Çök-kapan-tutun yaptılar"],
   ["Toplanma alanında öğretmen ne yaptı?", "?Öğrencileri saydı"], ["Ece neden “Tatbikat önemli.” dedi?", "?Gerçek depremde ne yapacağını öğrendiği için"]],
   yuk=9, ikon="dinle"),
  esl("Metinde geçen kelimelerin anlamını tahmin et. Eşleştir.",
      ["tatbikat", "toplanma alanı", "sakin"],
      ["Telaşsız, heyecanlanmadan", "Tehlike anında toplanılan güvenli yer", "Bir şeyin gerçekmiş gibi denenmesi"],
      "tatbikat → gerçekmiş gibi deneme · toplanma alanı → güvenli toplanma yeri · sakin → telaşsız"),
 ],
 [
  resimler("Dinlediğin metnin konusu hangi resimle ilgilidir? İşaret koy. Seçimini bir cümleyle açıkla.", [
   ("3/T.O.3.2/V08", "A", " ✓"), ("3/T.D.3.2/V05", "B", ""), ("3/T.D.3.2/V12", "C", "")], gyuk=26, sutun=33, bos_en=10, satir=1,
   cevap="A. Metin okulda yapılan deprem tatbikatını anlatıyor."),
  yazi("Dinlediğin metnin ana fikri nedir? Yaz.", "Deprem gibi tehlikelere karşı önceden hazırlanmalı, tatbikatlarda kurallara uymalıyız.", satir=2, ikon="dusun"),
  adim("Sınıfça kısa bir tatbikat yapın. Öğretmeninizin işaretiyle adımları sırayla uygulayın.", [
   "Çök: Masanın yanına çömel.", "Kapan: Başını ve enseni kollarınla koru.", "Tutun: Masanın ayağına sıkıca tutun.",
   "Öğretmenin işaret edince sakince sıraya geç."], rozet="Hareketli", ikon="grup", gorsel_ekle=("4/T.4.3.25/V05", 30),
   cevap="Gözlem: adımları doğru sırada ve sakin uyguluyor mu?"),
 ]],
 ["Dinlediğim metindeki olayları sıralayabiliyorum.", "Bilmediğim kelimelerin anlamını tahmin edebiliyorum.", "Dinlediğimin konusunu ve ana fikrini söyleyebiliyorum."],
 dinle="Sabah ders sırasında okulda deprem alarmı çaldı. Bu bir tatbikattı. Öğrenciler hemen masalarının yanına çöktü, başlarını kollarıyla kapattı ve masanın ayağına tutundu. "
       "Alarm susunca öğretmenleri “Sakin olun, sırayla çıkıyoruz.” dedi. Çocuklar koşmadan, itişmeden merdivenlerden indi ve okul bahçesindeki toplanma alanına yürüdü. "
       "Öğretmen orada herkesi tek tek saydı. Kimse eksik değildi. Ece, “Tatbikat önemli. Gerçek bir depremde ne yapacağımı artık biliyorum.” dedi.",
 amac="Öğrenci dinlediği metindeki olayları sıralar, 5N1K sorularını cevaplar, bilmediği kelimelerin anlamını tahmin eder; konu ve ana fikri belirler.",
 materyal=["Etkinlik sayfası", "Dinleme metni (öğretmen okur)"],
 uygulama=["Dinlemeden önce 1. görevdeki resimleri inceletip “Burada ne oluyor olabilir?” diye tahmin ettirin.",
           "Metni bir kez okuyun; 1. görevi yaptırın. İkinci okuyuşta 2. görevin sorularını cevaplatın.",
           "3-5. görevlerde cevapları sınıfça karşılaştırın.", "6. görevi güvenli biçimde, okulun tatbikat kurallarına uygun yaptırın."],
 destek="Resim kartlarını keserek sıralamayı elle yapmasına izin verin; kelime eşleştirmede cümleyi yeniden okuyun.",
 zengin="Evde ailesiyle bir deprem çantası listesi hazırlayıp sınıfta anlatsın.",
 olcme="Olay sırasını metindeki ipuçlarıyla (önce, alarm susunca, orada) mı kuruyor? Kelime anlamını bağlamdan çıkarabiliyor mu? Konu ile ana fikri ayırt ediyor mu?",
 sure="2 ders saati", bicim="grup")

# ---------------- T.D.3.3 ----------------
if yap("T.D.3.3"): E(3, "T.D.3.3", None, "Hikâyenin Parçaları", [
 [
  resim("Öğretmenin “Kayıp Kuzu” hikâyesini okuyacak. Dinle ve hikâye haritasını doldur.", "3/T.D.3.3/V12", gyuk=36, ikon="dinle", alt=[
   T(["Kişiler", "Yer", "Zaman", "Olay"], [["?Çoban Ali Dede, köpeği Karabaş", "?Dağdaki yayla", "?Bir sonbahar akşamı", "?Kaybolan kuzu bulundu"]], yuk=16)],
   cevap="Kişiler: Ali Dede, Karabaş · Yer: dağdaki yayla · Zaman: sonbahar akşamı · Olay: kaybolan kuzunun bulunması"),
  tablo("Hikâyedeki olayların nedenini ve sonucunu yaz.", ["Neden?", "Sonuç"], [
   ["Kuzu kelebeğin peşinden koştu.", "?Sürüden ayrıldı, kayboldu."], ["?Karabaş kuzunun kokusunu aldı.", "Kuzu çalıların arasında bulundu."],
   ["Hava kararıyordu.", "?Ali Dede kuzuyu bir an önce bulmak istedi."]], yuk=10, ikon="dusun"),
  sinif("Hikâyede geçen hangi olaylar gerçekte olabilir, hangileri olamaz? Harflerini doğru sütuna yaz.",
        [("Gerçekte olabilir", "A, C, D"), ("Gerçekte olamaz (hayal)", "B")],
        ogeler=["A. Köpek kokuyu takip etti.", "B. Kuzu çobana teşekkür etti.", "C. Hava karardı.", "D. Kuzu kelebeğe koştu."], yuk=16),
 ],
 [
  resimler("Hikâyenin girişi, gelişmesi ve sonucu hangi resimlere benziyor? Kutulara yaz.", [
   ("3/T.D.3.3/V08", "", "Giriş", [0, 0, .335, 1]), ("3/T.D.3.3/V08", "", "Gelişme", [.335, 0, .667, 1]),
   ("3/T.D.3.3/V08", "", "Sonuç", [.667, 0, 1, 1])], gyuk=28, sutun=33, bos_en=24,
   alt=[M("Bu resimler başka bir hikâyeyi anlatıyor: ağaçta kalan kedi kurtarılıyor. Hangi resim girişe, hangisi gelişmeye, hangisi sonuca uyar?")],
   cevap="1. resim giriş (kedi ağaçta), 2. resim gelişme (itfaiyeci uzanıyor), 3. resim sonuç (kedi Ece'nin yanında)", ikon="gozle"),
  yazi("Ali Dede'nin yerinde olsaydın kuzuyu bulduktan sonra ne yapardın? Neden?", "Öğrenciye özgü (ör. Kuzuyu sürüye götürür, bir daha kaybolmaması için sürüyü sayardım.)", satir=2, ikon="dusun"),
  adim("Hikâyeyi dörder kişilik gruplarla canlandırın: Ali Dede, Karabaş, kuzu ve anlatıcı.", [
   "Rolleri paylaşın.", "Giriş, gelişme ve sonuç bölümlerini sırayla oynayın.", "İzleyenler hikâyenin yerini ve zamanını söylesin."],
   rozet="Grup", ikon="grup", gorsel_ekle=("4/T.4.1.1/V01", 30), cevap="Gözlem: olay sırasını koruyorlar mı, unsurları doğru söylüyorlar mı?"),
 ]],
 ["Dinlediğim hikâyenin kişilerini, yerini ve zamanını bulabiliyorum.", "Olayların neden ve sonuçlarını söyleyebiliyorum.", "Gerçek ve hayal olan olayları ayırt edebiliyorum."],
 dinle="Bir sonbahar akşamı çoban Ali Dede, sürüsünü dağdaki yayladan köye indiriyordu. Yanında sadık köpeği Karabaş vardı. "
       "Köyün girişinde koyunları saydı. Bir kuzu eksikti! Meğer küçük kuzu, bir kelebeğin peşinden koşarken sürüden ayrılmıştı. "
       "Hava kararıyordu. Ali Dede telaşla geri döndü. Karabaş burnunu yere yaklaştırdı, kuzunun kokusunu aldı ve çalılara doğru koştu. "
       "Kuzu çalıların arasında titriyordu. Ali Dede onu kucağına aldı, Karabaş'ın başını okşadı. O gece sürüde kimse eksik değildi.",
 amac="Öğrenci dinlediği hikâyenin kişi, yer, zaman ve olay unsurlarını belirler; neden-sonuç ilişkisi kurar, gerçek ve hayalî olayları ayırt eder.",
 materyal=["Etkinlik sayfası", "Dinleme metni (öğretmen okur)", "Canlandırma için basit kartlar (isteğe bağlı)"],
 uygulama=["1. görevdeki resmi inceletip hikâyenin ne hakkında olabileceğini sorun; sonra metni okuyun.",
           "2. görevde “Bu neden oldu?” sorusunu metinden örnekle modelleyin.",
           "3. görevdeki B maddesi metinde yoktur; öğrencilerin bunu fark edip etmediğine bakın.",
           "6. görevde grupları sırayla sahneye çağırın."],
 destek="Hikâye haritasında yalnız kişi ve yer sütunlarını doldurmasını isteyin; diğerlerini sözlü sorun.",
 zengin="Hikâyeyi kuzunun gözünden, “Ben” diyerek üç cümleyle yeniden anlatsın.",
 olcme="Hikâye unsurlarını karıştırıyor mu (yer ile zaman)? Neden ile sonucu doğru yöne bağlıyor mu? Hayalî bir olayı metinde varmış gibi kabul ediyor mu?",
 bicim="grup")

# ---------------- T.D.3.4 ----------------
if yap("T.D.3.4"): E(3, "T.D.3.4", None, "Dinlerken Ne Oldu?", [
 [
  resim("Kerem radyodan masal dinlerken Yusuf top oynuyor. Kerem'in dinlemesini zorlaştıran şey nedir? Ne yapılabilir?",
        "2/T.D.2.1/V05", gyuk=40, satir=2, cevap="Yusuf'un topla oynarken çıkardığı ses Kerem'in dikkatini dağıtıyor. Yusuf başka odada oynayabilir ya da masal bitene kadar bekleyebilir."),
  sinif("Dinlemeyi kolaylaştıran ve zorlaştıran durumları ayır. Harflerini yaz.",
        [("Kolaylaştırır", "A, D, E"), ("Zorlaştırır", "B, C, F")],
        ogeler=["A. Sessiz bir oda", "B. Açık kalan televizyon", "C. Çok yorgun olmak", "D. Konuyu merak etmek", "E. Konuşana yakın oturmak", "F. Aynı anda iki kişinin konuşması"], yuk=18),
  resim("Ayşe ile Kerem ne yapıyor? Bu durum dinleyenleri nasıl etkiler? Yaz.", "2/T.D.2.1/V12", gyuk=32, satir=2,
        cevap="2. resimde Ayşe Kerem'e dönüp konuşuyor. Hem kendileri hem de arkadaşları öğretmeni dinleyemez, dikkat dağılır."),
 ],
 [
  dy("Kendi dinleme alışkanlıklarını düşün. Her cümle için senin durumunu işaretle: Doğru (D) ya da Yanlış (Y).", [
   ("Dinlerken aklım sık sık başka yerlere gidiyor.", "-"), ("Konu ilgimi çekmeyince hemen sıkılıyorum.", "-"),
   ("Anlamadığımda sormaktan çekinmiyorum.", "-")], duz="Öğrenciye özgü yanıt; amaç kendi dinleme sürecini gözden geçirmesidir."),
  isaret("Dikkatin dağıldığında neler yapabilirsin? Sana uyanları işaretle, bir tane de sen ekle.", [
   ("Konuşan kişiye bakarım.", 1), ("Önemli kelimeleri not alırım.", 1), ("Kendime “Bu konudan ne öğreneceğim?” diye sorarım.", 1),
   ("Yerimi değiştirip öne geçmeyi isterim.", 1)], ikon="dusun", gorsel_ekle=("2/T.D.2.1/V10", 28), cevap="Tüm maddeler uygundur; öğrenci kendi önerisini ekler."),
  adim("Sınıfça iki kez dinleme deneyi yapın.", [
   "Öğretmeniniz bir fıkra okurken arkadan bir müzik açılsın.", "Aynı fıkrayı sessiz ortamda bir kez daha dinleyin.",
   "Hangisinde daha çok şey hatırladığınızı karşılaştırın."], rozet="Grup", ikon="grup",
   alt=[Y(1)], cevap="Sessiz ortamda daha çok ayrıntı hatırlanır."),
 ]],
 ["Dinlememi zorlaştıran durumları fark edebiliyorum.", "Dikkatim dağılınca ne yapacağımı biliyorum.", "Dinleme ortamımı düzenleyebiliyorum."],
 amac="Öğrenci dinleme sürecini etkileyen ortam, dikkat, ilgi ve yorgunluk gibi durumları fark eder; dinlemesini kolaylaştıracak önlemler alır.",
 materyal=["Etkinlik sayfası", "Kısa bir fıkra ya da masal", "Hafif bir müzik (6. görev için)"],
 uygulama=["1. görevde resmi inceletin, öğrencilerin kendi evlerinden benzer örnekler vermesini isteyin.",
           "4. görevde doğru-yanlış cevap yoktur; öğrenciler dürüstçe işaretlesin.",
           "6. görevde aynı fıkrayı iki farklı ortamda okuyun; her seferinde üç soru sorarak hatırlananları karşılaştırın."],
 destek="Dinlemeyi zorlaştıran durumları resimlerle (televizyon, gürültü, uyku) göstererek konuşun.",
 zengin="Bir hafta boyunca dinleme günlüğü tutsun: nerede dinledi, ne dikkatini dağıttı, ne işe yaradı?",
 olcme="Öğrenci kendi dinleme engellerini adlandırabiliyor mu? Önerdiği çözümler duruma uygun mu?",
 sure="1 ders saati", bicim="grup")

# ---------------- T.D.3.5 ----------------
if yap("T.D.3.5"): E(3, "T.D.3.5", None, "Dinledim, Düşündüm", [
 [
  resim("Öğretmenin “Çınarın Sesi” şiirini okuyacak. Dinle, sonra soruları cevapla.", "2/T.O.2.3/V06", gyuk=34, ikon="dinle", alt=[
   T(["Soru", "Cevap"], [["Şiirde kim konuşuyor?", "?Yaşlı çınar ağacı"], ["Çınar çocuklardan ne istiyor?", "?Dallarını kırmamalarını, ona su vermelerini"],
                         ["Şiirin sana verdiği duygu nedir?", "?Öğrenciye özgü (sevgi, hüzün…)"]], yuk=9)],
   cevap="Konuşan çınar · dallarını kırmayın, su verin · duygu öğrenciye özgü"),
  G(isaret("Şiiri beğendin mi? Seni en çok ne etkiledi? İşaretle.", [
   ("Ağacın konuşması", 0), ("Şiirin ahengi, ritmi", 0), ("Şiirin verdiği öğüt", 0), ("Başka: ______", 0)], ikon="dusun",
   cevap="Öğrenciye özgü."), "4/T.4.3.17/V15", gyuk=18, kirp=[0, 0, 1, .5]),
 ],
 [
  yazi("Şiirde verilen mesajı kendi hayatından bir örnekle açıkla.", "Öğrenciye özgü (ör. Parktaki ağaçların dallarına asılmıyorum.)", satir=2, ikon="dusun"),
  resim("Dinlediğin şiir mi daha çok ilgini çekti, yoksa izlediğin bir belgesel mi? Neden?", "3/T.D.3.1/V04", gyuk=30, satir=2, ikon="dusun",
        cevap="Öğrenciye özgü; gerekçe istenir (ör. Belgesel, çünkü hayvanları görerek öğreniyorum)."),
  tablo("Arkadaşınla şiir hakkında konuşun. Birbirinizin görüşlerini yazın.", ["", "Beğendiği yer", "Beğenmediği ya da anlamadığı yer"],
        [["Ben", "?", "?"], ["Arkadaşım", "?", "?"]], yuk=13, rozet="İkili", ikon="konus", cevap="Öğrenciye özgü."),
  isaret("Dinlerken kendimi nasıl buldum? Uygun olanları işaretle.", [
   ("Şiiri baştan sona dikkatle dinledim.", 0), ("Bazı yerlerde dikkatim dağıldı.", 0), ("Anlamadığım kelimeyi sordum.", 0),
   ("Bir dahaki sefere not alacağım.", 0)], cevap="Öğrenciye özgü öz değerlendirme."),
 ]],
 ["Dinlediğim metin hakkında görüşümü söyleyebiliyorum.", "Beğendiğim ve beğenmediğim yerlerin nedenini açıklayabiliyorum.", "Kendi dinleme sürecimi değerlendirebiliyorum."],
 dinle="<br>Ben yaşlı bir çınarım, köyün tam ortasında,<br>Yüz yıldır gölge verdim, yazın sıcak yazında.<br>"
       "Dallarıma kuş konar, kökümde serin bir su,<br>Çocuklar oyun oynar, duyarım kahkahasını.<br>"
       "Kırmayın dallarımı, bir kova su verin,<br>Yüz yıl daha gölgemde, oynasın torunlarınız.",
 amac="Öğrenci dinlediği şiirin içeriği hakkında görüş bildirir, beğendiği ve beğenmediği yönleri gerekçelendirir, kendi dinleme sürecini değerlendirir.",
 materyal=["Etkinlik sayfası", "Dinleme metni (şiir, öğretmen okur)"],
 uygulama=["Şiiri iki kez okuyun; ikinci okuyuşta öğrenciler gözlerini kapatıp dinlesin.",
           "1. görevden sonra şiirde konuşanın bir ağaç olduğunu fark ettirin.",
           "5. görevi ikili yaptırın; görüş bildirirken “Bence…, çünkü…” kalıbını tahtaya yazın.",
           "6. görevde öğrencilerin dürüst olmasını teşvik edin."],
 destek="Görüş bildirirken seçenek sunun: “Beğendim çünkü… / Beğenmedim çünkü…”.",
 zengin="Şiire bir kıta daha eklesin: çınar bu kez kuşlara seslensin.",
 olcme="Öğrenci görüşünü gerekçeyle destekliyor mu? Şiirin mesajını kendi yaşantısıyla ilişkilendirebiliyor mu?",
 sure="1 ders saati", bicim="ikili")
