import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC

# ---------------- T.K.3.1 ----------------
if yap("T.K.3.1"): E(3, "T.K.3.1", None, "Konuşmamı Planlıyorum", [
 [
  resimler("Yusuf sınıfta sunum yapacak. Hazırlık resimlerini doğru sıraya koy. Kutulara 1, 2, 3, 4 yaz.", [
   ("3/T.K.3.1/V03", "", "4", [0, 0, .25, 1]), ("3/T.K.3.1/V03", "", "1", [.25, 0, .5, 1]),
   ("3/T.K.3.1/V03", "", "2", [.5, 0, .75, 1]), ("3/T.K.3.1/V03", "", "3", [.75, 0, 1, 1])], gyuk=30, sutun=25, bos_en=12,
   cevap="Araştırma 1, not kartı 2, prova 3, sunum 4"),
  resim("Aynı konuyu üç farklı kişiye anlatacaksın. Konuşmanı nasıl değiştirirsin? Tabloyu doldur.", "3/T.K.3.1/V04", gyuk=30, ikon="konus", alt=[
   T(["Kime?", "Nasıl konuşurum?"], [["Küçük kardeşime", "?Basit kelimelerle, kısa ve yavaş"], ["Sınıfa", "?Herkesin duyacağı sesle, sırayla, açık"],
                                    ["Dedeme ve nineme", "?Saygılı, tane tane, gerekirse yüksek sesle"]], yuk=9)],
   cevap="Dinleyiciye göre kelime seçimi, ses ve hız değişir."),
  esl("Her konuşma durumunu amacıyla eşleştir.", ["Kendimi yeni sınıfa tanıtıyorum.", "Arkadaşıma oyunun kurallarını anlatıyorum.",
       "Kütüphaneye gitmeyi öneriyorum.", "Doğum günü için teşekkür ediyorum."],
      ["Bilgi vermek", "Duygumu ifade etmek", "Tanışmak", "İkna etmek"],
      "Tanıtma → tanışmak · Kurallar → bilgi vermek · Kütüphane önerisi → ikna etmek · Teşekkür → duygumu ifade etmek"),
 ],
 [
  resim("Konuşma planını incele. Sen de “En sevdiğim hayvan” konusu için bir plan hazırla.", "3/T.K.3.1/V07", gyuk=26, ikon="yaz", alt=[
   T(["Selamlama", "Konu", "Örnek / ayrıntı", "Kapanış"], [["?", "?", "?", "?"]], yuk=18)],
   cevap="Öğrenciye özgü plan (ör. Merhaba arkadaşlar · Kediler · Kedim Pamuk süt içmeyi sever · Dinlediğiniz için teşekkürler)."),
  G(isaret("Konuşmadan önce hangi hazırlıkları yaparsın? İşaretle.", [
   ("Konumu ve amacımı belirlerim.", 1), ("Kime konuşacağımı düşünürüm.", 1), ("Hiç hazırlanmadan çıkarım.", 0),
   ("Not kartı hazırlarım.", 1), ("Süremi ayarlar, prova yaparım.", 1)]), "3/T.K.3.1/V05", gyuk=24),
  adim("Hazırladığın planla iki dakikalık bir konuşma yap.", ["Arkadaşına ya da grubuna konuş.", "Kum saati ya da saatle süreni tut.",
   "Dinleyen arkadaşın, planındaki dört bölümü duyup duymadığını söylesin."], rozet="İkili", ikon="konus",
   cevap="Gözlem: plana uyuyor mu, süreyi yönetiyor mu?"),
 ]],
 ["Konuşmamın amacını ve dinleyicisini belirleyebiliyorum.", "Konuşmadan önce plan yapabiliyorum.", "Konuşmamı süresine göre ayarlayabiliyorum."],
 amac="Öğrenci konuşmasının amacını ve dinleyicisini belirler, hazırlık adımlarını sıralar, konuşma planı yapıp süreyi yöneterek konuşur.",
 materyal=["Etkinlik sayfası", "Not kartları", "Kum saati ya da saat"],
 uygulama=["1. görevde resimleri birlikte anlatın; “Önce ne yapılmalı?” sorusunu tartışın.",
           "2. görevde aynı cümleyi farklı dinleyicilere söyleyerek canlandırma yaptırın.",
           "4. görevde örnek planı tahtada birlikte doldurun, sonra bireysel plan yaptırın.",
           "6. görevde eşler rol değiştirsin."],
 destek="Planı sözlü hazırlasın; her bölüm için tek kelimelik not kartı kullansın.",
 zengin="Planını afişle destekleyerek sınıfa sunsun.",
 olcme="Amaç ve dinleyiciye uygun dil seçiyor mu? Planında giriş, gelişme ve kapanış var mı? Süreyi aşıyor mu?",
 bicim="ikili")

# ---------------- T.K.3.2 ----------------
if yap("T.K.3.2"): E(3, "T.K.3.2", None, "Anlatacaklarım Var", [
 [
  resim("Resimdeki pikniği anlatacaksın. Her resim için anlatacağın bir cümleyi yaz.", "3/T.K.3.2/V01", gyuk=30, ikon="konus", alt=[
   O(["önce", "sonra", "ardından", "en sonunda"]), Y(3)],
   cevap="Örnek: Önce sepeti hazırladık. Sonra otobüse bindik. Ardından gölün kenarında yemek yedik. En sonunda çöplerimizi topladık."),
  resim("Köy evi ile apartmanı karşılaştırarak anlat. Benzer ve farklı yönleri yaz.", "3/T.K.3.2/V03", gyuk=28, ikon="gozle", alt=[
   T(["Benzer yönleri", "Farklı yönleri"], [["?İkisinde de insanlar yaşar, pencere ve kapıları var.", "?Köy evi alçak, bahçeli; apartman yüksek, çok katlı."]], yuk=16)],
   cevap="Benzer: barınma, kapı-pencere · Farklı: kat sayısı, bahçe, malzeme"),
  esl("Bir şeyi anlatırken onu betimleriz. Her varlığı onu en iyi anlatan sözlerle eşleştir.", ["Kilim", "Çini tabak", "Ceylan", "Kar"],
      ["İnce bacaklı, çevik, utangaç", "Beyaz, yumuşak, soğuk", "Renkli desenli, yünden dokunmuş", "Mavi beyaz desenli, parlak"],
      "Kilim → renkli desenli, yünden · Çini tabak → mavi beyaz, parlak · Ceylan → ince bacaklı, çevik · Kar → beyaz, yumuşak, soğuk",
      gorsel_ekle=("3/T.K.3.2/V02", 22)),
 ],
 [
  resim("Bu fotoğraf makinesiyle bir hatıranı anlatacaksın. Kim, nerede, ne zaman, ne oldu sorularına göre not al.", "3/T.K.3.2/V06", gyuk=26, ikon="konus",
        alt=[T(["Kim?", "Nerede?", "Ne zaman?", "Ne oldu?"], [["?", "?", "?", "?"]], yuk=14)], cevap="Öğrenciye özgü hatıra notları."),
  yazi("Ece ve Kerem tartışıyor: Kitap mı daha iyi, tablet mi? Senin görüşün ne? Bir gerekçeyle yaz.",
       "Öğrenciye özgü; “Bence…, çünkü…” yapısında gerekçeli görüş.", satir=2, ikon="dusun", gorsel_ekle=("3/T.K.3.2/V12", 24)),
  adim("Görüşlerinizi sınıfta paylaşın.", ["Kitaptan yana olanlar bir tarafa, tabletten yana olanlar diğer tarafa geçsin.",
   "Her grup sırayla bir gerekçe söylesin.", "İkna olan, öbür tarafa geçebilir."], rozet="Hareketli", ikon="grup",
   cevap="Gözlem: gerekçeli konuşuyor mu, karşı görüşü dinliyor mu?"),
 ]],
 ["Bir olayı sırasıyla anlatabiliyorum.", "Bir şeyi betimleyip karşılaştırabiliyorum.", "Görüşümü gerekçesiyle söyleyebiliyorum."],
 amac="Öğrenci olayları sırasıyla anlatır, varlıkları betimleyip karşılaştırır, bir konuda gerekçeli görüş bildirir.",
 materyal=["Etkinlik sayfası", "İsteğe bağlı aile fotoğrafı"],
 uygulama=["1. görevde sıra bildiren kelimeleri kullanarak sözlü anlatım yaptırın; sonra cümleleri yazsınlar.",
           "2. görevde “ikisi de…”, “ama…” kalıplarını modelleyin.",
           "3. görev için öğrenciler önceden evden bir fotoğraf getirebilir.",
           "5. görevde sınıfı ikiye ayırın; konuşmalar sırayla ve kısa olsun."],
 destek="Anlatımını resimlere bakarak, öğretmenin sorularıyla adım adım yapsın.",
 zengin="Hatırasını giriş-gelişme-sonuç bölümleriyle bir dakikalık konuşmaya dönüştürüp sunsun.",
 olcme="Olayları doğru sırayla, sıra bildiren kelimelerle anlatıyor mu? Görüşünü gerekçelendiriyor mu? Betimlemede ayrıntı kullanıyor mu?",
 bicim="grup")

# ---------------- T.K.3.3 ----------------
if yap("T.K.3.3"): E(3, "T.K.3.3", None, "Nazik ve Anlaşılır Konuşurum", [
 [
  resimler("Ayşe üç farklı şekilde konuşuyor. Hangisi doğru? Altına ✓ ya da ✗ koy.", [
   ("3/T.K.3.3/V01", "", "✓", [0, 0, .335, 1]), ("3/T.K.3.3/V01", "", "✗", [.335, 0, .667, 1]), ("3/T.K.3.3/V01", "", "✗", [.667, 0, 1, 1])],
   gyuk=30, sutun=33, bos_en=10, satir=1, cevap="Yalnız 1. resim doğru: dinleyiciye dönük konuşmak gerekir."),
  esl("Ses ölçerdeki çubuk sayısı sesin yüksekliğini gösterir. Her yeri uygun ses düzeyiyle eşleştir.",
      ["Kütüphane", "Sınıfta sunum", "Bahçede oyun"], ["3 çubuk (yüksek)", "1 çubuk (fısıltı)", "2 çubuk (orta)"],
      "Kütüphane → 1 çubuk · Sunum → 2 çubuk · Bahçe → 3 çubuk", gorsel_ekle=("3/T.K.3.3/V06", 22)),
  resim("Yusuf, Ayşe'ye çarptı. Bu durumda neler söylemeli? Konuşma balonlarını yaz.", "3/T.K.3.3/V03", gyuk=30, ikon="konus", alt=[
   T(["Yusuf", "Ayşe"], [["?Özür dilerim, görmedim. Kitaplarını toplamana yardım edeyim.", "?Önemli değil, teşekkür ederim."]], yuk=14)],
   cevap="Özür dileme ve teşekkür kalıpları kullanılır."),
 ],
 [
  sinif("Hangi sözler nazik, hangileri kırıcıdır? Harflerini yaz.", [("Nazik sözler", "A, C, E"), ("Kırıcı sözler", "B, D")],
        ogeler=["A. Rica etsem…", "B. Sus da ben konuşayım!", "C. Sözünü kestim, kusura bakma.", "D. Ne saçma bir fikir!", "E. Sıranı bekliyorum."], yuk=16),
  resim("Herkes aynı anda konuşmak istiyor. Söz almak için ne yapmalılar? Yaz.", "3/T.K.3.3/V07", gyuk=26, satir=2,
        cevap="Parmak kaldırıp sırasını beklemeli, öğretmen söz verince konuşmalılar."),
  adim("“Konuşma topu” oyunu oynayın.", ["Halka olun. Top kimdeyse yalnız o konuşur.", "Konu: Hafta sonu ne yaptım?",
   "Konuşan bitirince topu nazikçe birine verir: “Buyurun, söz sizde.”"], rozet="Oyun", ikon="grup", gorsel_ekle=("2/T.K.2.3/V15", 24),
   cevap="Gözlem: sırasını bekliyor mu, sözü kesmeden dinliyor mu?"),
 ]],
 ["Konuşurken dinleyicime dönerim.", "Ortama uygun ses tonuyla konuşurum.", "Söz almak için sıramı beklerim, nazik sözler kullanırım."],
 amac="Öğrenci konuşurken beden dili, ses düzeyi, söz alma ve nezaket kurallarına uyar.",
 materyal=["Etkinlik sayfası", "Yumuşak bir top"],
 uygulama=["1. görevde resimleri tek tek canlandırtın; doğru duruşu sınıfça gösterin.",
           "2. görevde aynı cümleyi fısıltı, orta ve yüksek sesle söyletin.",
           "3. görevi ikililer canlandırsın.", "6. görevi sınıf halkasında oynayın; topun kurallarını önceden açıklayın."],
 destek="Nazik sözleri kartlara yazın; konuşurken kartlardan seçerek kullansın.",
 zengin="Sınıf için “Konuşma kurallarımız” afişi hazırlasın.",
 olcme="Ses düzeyini ortama göre ayarlıyor mu? Sözü kesiyor mu? Özür, teşekkür, rica kalıplarını yerinde kullanıyor mu?",
 bicim="grup")

# ---------------- T.K.3.5 ----------------
if yap("T.K.3.5"): E(3, "T.K.3.5", None, "Konuşmamı Değerlendiriyorum", [
 [
  resim("Kerem sahneye çıkmadan önce korkuyor. Ona ne tavsiye edersin? Yaz.", "3/T.K.3.1/V15", gyuk=32, satir=2, ikon="dusun",
        cevap="Örnek: Derin nefes al, prova yaptığını hatırla, dinleyicilerden birine bakarak başla."),
  tablo("Arkadaşını dinle. Konuşmasını değerlendir: Her ölçüt için ✓ ya da ✗ koy.", ["Ölçüt", "Arkadaşım", "Ben"], [
   ["Sesi duyulacak kadar yüksekti.", "?", "?"], ["Dinleyicilere baktı.", "?", "?"], ["Konuşması planlı ve sıralıydı.", "?", "?"],
   ["Süreye uydu.", "?", "?"]], yuk=9, rozet="İkili", ikon="isaretle", cevap="Öğrenciye özgü değerlendirme.",
   gorsel_ekle=("3/T.K.3.1/V01", 26)),
  dy("Konuşmayı değerlendirirken hangileri doğrudur? D ya da Y'yi daire içine al.", [
   ("Yalnız eksikleri söylemek yeterlidir.", "Y"), ("Önce beğendiğimiz yönü söyleriz.", "D"),
   ("Önerimizi kırıcı olmadan, açıkça söyleriz.", "D"), ("Kendi konuşmamızı değerlendirmemize gerek yoktur.", "Y")],
   duz="1. Güçlü yönler de söylenir. 4. Kendi konuşmamızı da değerlendirmeliyiz."),
 ],
 [
  resim("İki konuşmayı karşılaştır. Hangisinde dinleyiciler ilgili? Konuşmacı ne yapmış olabilir?", "2/T.K.2.1/V14", gyuk=28, satir=2,
        cevap="1. resimde dinleyiciler ilgili. Konuşmacı onlara bakmış, anlaşılır ve ilgi çekici konuşmuş olabilir."),
  yazi("Arkadaşının konuşmasında beğendiğin bir şeyi ve geliştirmesi gereken bir şeyi nazikçe yaz.", "Öğrenciye özgü (ör. Örneklerin çok güzeldi. Biraz daha yüksek sesle konuşabilirsin.)",
       satir=2, balon="Beğendim: … · Önerim: …", ikon="konus"),
  isaret("Bir sonraki konuşmamda neyi daha iyi yapacağım? Kendin için en az iki hedef seç.", [
   ("Daha yüksek ve net konuşacağım.", 0), ("Dinleyicilere bakacağım.", 0), ("Daha iyi hazırlanacağım.", 0),
   ("Örnekler vereceğim.", 0), ("Süreme dikkat edeceğim.", 0)], ikon="dusun", cevap="Öğrenciye özgü hedefler.",
   gorsel_ekle=("3/T.K.3.1/V05", 20)),
 ]],
 ["Arkadaşımın konuşmasını ölçütlere göre değerlendirebiliyorum.", "Kendi konuşmamın güçlü ve eksik yanlarını görebiliyorum.", "Konuşmamı geliştirmek için hedef koyabiliyorum."],
 amac="Öğrenci kendi ve arkadaşının konuşmasını ölçütlere göre değerlendirir, yapıcı geri bildirim verir, gelişim hedefi belirler.",
 materyal=["Etkinlik sayfası", "Kısa konuşma konuları (ör. En sevdiğim oyun)"],
 uygulama=["Öğrenciler bir dakikalık konuşmalar yapsın; eşi 2. görevdeki tabloyu doldursun.",
           "Geri bildirimde önce beğenilen yönün söylenmesini kural yapın.",
           "5. görevdeki hedefleri bir sonraki konuşma etkinliğinde hatırlatın."],
 destek="Değerlendirme tablosunu yalnız iki ölçütle başlatın.",
 zengin="Kendi konuşmasını (veli izniyle) kaydedip dinlesin ve tabloyu kendisi için doldursun.",
 olcme="Geri bildirimi nazik ve somut mu? Kendi konuşması için gerçekçi hedef koyuyor mu?",
 sure="1 ders saati", bicim="ikili")
