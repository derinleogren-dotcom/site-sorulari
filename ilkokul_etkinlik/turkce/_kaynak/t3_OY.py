import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC

# ---------------- T.O.3.1 ----------------
if yap("T.O.3.1"): E(3, "T.O.3.1", None, "Okumaya Hazırlanıyorum", [
 [
  esl("Ne öğrenmek istiyorsan doğru kaynağı seç. Eşleştir.", ["Bir kelimenin anlamını", "Güneş sistemiyle ilgili bilgiyi", "Dünkü maçın sonucunu", "Kütüphanenin yerini"],
      ["Harita ya da kroki", "Gazete", "Sözlük", "Ansiklopedi"],
      "Kelime anlamı → sözlük · Güneş sistemi → ansiklopedi · Maç sonucu → gazete · Kütüphanenin yeri → harita", gorsel_ekle=("3/T.O.3.1/V01", 26)),
  resim("Ayşe bu kitabı okumadan önce kapağına bakıyor. Kitap ne hakkında olabilir? Tahminini yaz.", "3/T.O.3.1/V07", gyuk=28, satir=2, ikon="dusun",
        cevap="Dünya, uzay, roketler ve gezegenler hakkında olabilir."),
  resimler("Kerem üç yerde okumak istiyor. Hangisi okumak için en uygundur? Altına ✓ koy, nedenini yaz.", [
   ("3/T.O.3.1/V08", "Durak", "", [0, 0, .335, 1]), ("3/T.O.3.1/V08", "Park", "", [.335, 0, .667, 1]), ("3/T.O.3.1/V08", "Oda", "✓", [.667, 0, 1, 1])],
   gyuk=26, sutun=33, bos_en=10, satir=1, cevap="Oda: sessiz, aydınlık ve rahat bir ortamdır."),
 ],
 [
  sinif("Aşağıdaki durumlarda sesli mi, sessiz mi okursun? Harflerini yaz.", [("Sesli okurum", "A, C"), ("Sessiz okurum", "B, D")],
        ogeler=["A. Sınıfta şiir okuma günü", "B. Kütüphanede araştırma", "C. Nineme masal okuma", "D. Otobüste kitap okuma"], yuk=14,
        gorsel_ekle=("3/T.O.3.1/V06", 22)),
  resim("Okuma adımlarını sırala. Kutulara 1, 2, 3, 4 yaz.", "3/T.O.3.1/V05", gyuk=24, ikon="isaretle", alt=[
   T(["Kapağa ve başlığa bakarım.", "Metne göz gezdiririm.", "Dikkatle okurum.", "Kısaca özetlerim."], [["?1", "?2", "?3", "?4"]], yuk=9)],
   cevap="Kapak 1 · göz gezdirme 2 · okuma 3 · özetleme 4"),
  adim("Arkadaşınla okuma takvimi hazırlayın.", ["Bu hafta okuyacağınız kitabı seçin.", "Her gün kaç sayfa okuyacağınızı yazın.",
   "Hafta sonunda birbirinize kitabınızı tanıtın."], rozet="İkili", ikon="grup", alt=[
   T(["Pzt", "Sal", "Çar", "Per", "Cum"], [["?", "?", "?", "?", "?"]], yuk=10)], cevap="Öğrenciye özgü okuma planı."),
 ]],
 ["Okuma amacıma uygun kaynak seçebiliyorum.", "Okumadan önce tahminde bulunabiliyorum.", "Okumak için uygun ortamı ve yöntemi seçebiliyorum."],
 amac="Öğrenci okuma amacına uygun kaynağı seçer, okuma öncesinde tahminde bulunur, uygun ortam ve yöntemi (sesli/sessiz) belirler, okumasını planlar.",
 materyal=["Etkinlik sayfası", "Sözlük, ansiklopedi, gazete (varsa)", "Sınıf kitaplığı"],
 uygulama=["1. görevde gerçek kaynakları masaya koyun; öğrenciler dokunarak incelesin.",
           "2. görevde tahminleri tahtaya yazın; uygun bir kitapla kontrol edin.",
           "6. görev için sınıf kitaplığından kitap seçtirin ve takvimi panoya asın."],
 destek="Kaynak eşleştirmede gerçek kaynakların resimli kartlarını kullanın.",
 zengin="Seçtiği kitabın içindekiler bölümüne bakarak hangi bölümü önce okuyacağını gerekçesiyle söylesin.",
 olcme="Amaçla kaynağı doğru ilişkilendiriyor mu? Tahminlerinde kapak ve başlık ipuçlarını kullanıyor mu?",
 bicim="ikili")

# ---------------- T.O.3.3 ----------------
if yap("T.O.3.3"): E(3, "T.O.3.3", None, "Metni Parçalarına Ayırıyorum", [
 [
  metin("Masalı oku.", "<b>Kurt ile Ceylan</b><br>Bir zamanlar ormanın derinliklerinde açgözlü bir kurt yaşarmış. Bir gece ay ışığında su içen ceylanı görmüş. "
        "“Gel, sana ormanın en tatlı otlarını göstereyim.” demiş. Akıllı ceylan, kurdun gözlerindeki parıltıyı fark etmiş. "
        "“Teşekkür ederim ama annem beni bekliyor.” deyip sıçrayarak uzaklaşmış. Kurt, o gece aç kalmış. Ceylan da yabancılara hemen güvenmemeyi hiç unutmamış.",
        gorsel_ekle=("3/T.O.3.3/V05", 30)),
  tablo("Hikâye haritasını kullanarak masalın unsurlarını yaz.", ["Kişiler", "Yer", "Zaman", "Olay"], [["?Kurt, ceylan", "?Orman", "?Bir gece", "?Kurt ceylanı kandırmak ister, ceylan anlayıp kaçar."]], yuk=14,
        gorsel_ekle=("4/T.4.3.20/V08", 20)),
  tablo("Kahramanları karşılaştır.", ["", "Kurt", "Ceylan"], [["Nasıl biri?", "?Açgözlü, kurnaz", "?Akıllı, dikkatli"],
       ["Sonunda ne oldu?", "?Aç kaldı", "?Kurtuldu, ders aldı"]], yuk=9, ikon="dusun", gorsel_ekle=("4/T.4.3.17/V14", 22)),
 ],
 [
  sinif("Masaldaki olaylardan hangileri gerçekte olabilir? Harflerini yaz.", [("Gerçek", "A, C"), ("Hayal", "B, D")],
        ogeler=["A. Ceylan su içer.", "B. Kurt konuşur.", "C. Ceylan sıçrayarak kaçar.", "D. Ceylan “Teşekkür ederim.” der."], yuk=14),
  resimler("Bu metinler hangi türde? Resmin altına türünü yaz: şiir, masal, tarif, mektup, afiş, bilgi kartı.", [
   ("3/T.O.3.3/V01", "A", "Şiir", [0, 0, .335, .5]), ("3/T.O.3.3/V01", "B", "Mektup", [.335, 0, .667, .5]),
   ("3/T.O.3.3/V01", "C", "Bilgi kartı", [.667, 0, 1, .5])], gyuk=24, sutun=33, bos_en=26, cevap="A şiir, B mektup, C bilgi kartı"),
  yazi("Masalda verilmek istenen ders nedir? Sen olsan ceylana ne söylerdin?", "Yabancılara hemen güvenmemeliyiz. Öğrenciye özgü öneri.", satir=2, ikon="dusun",
       rozet="İkili"),
 ]],
 ["Metindeki kişi, yer, zaman ve olayı bulabiliyorum.", "Gerçek ve hayal ögelerini ayırt edebiliyorum.", "Metin türlerini tanıyabiliyorum."],
 amac="Öğrenci okuduğu metnin hikâye unsurlarını belirler, kahramanları karşılaştırır, gerçek ve hayal ögelerini ayırt eder, metin türünü tanır, iletiyi çıkarır.",
 materyal=["Etkinlik sayfası", "Renkli kalem"],
 uygulama=["Masalı önce sessiz, sonra rol dağıtarak sesli okutun.", "3. görevde kahraman özelliklerini metindeki davranışlardan çıkardığını göstersinler.",
           "5. görevde görsellerdeki ipuçlarını (dize düzeni, zarf, resimli kart) konuşun.", "6. görevi ikililer tartışsın."],
 destek="Unsurları bulurken soruları tek tek sorun: Kim? Nerede? Ne zaman? Ne oldu?",
 zengin="Masalın sonunu değiştirip yeni bir son yazsın.",
 olcme="Kahraman özelliklerini davranışlarla gerekçelendiriyor mu? Hayal ögesi olarak konuşan hayvanları fark ediyor mu?",
 bicim="ikili")

# ---------------- T.O.3.5 ----------------
if yap("T.O.3.5"): E(3, "T.O.3.5", None, "Okumamı Değerlendiriyorum", [
 [
  resim("Ayşe bu hafta okuduğu kitap sayısını grafikte gösterdi. Grafiğe bak, soruları cevapla.", "3/T.O.3.1/V10", gyuk=34, ikon="gozle", alt=[
   T(["Soru", "Cevap"], [["En çok hangi gün okumuş?", "?5. gün (6 kitap)"], ["En az hangi gün okumuş?", "?3. gün (2 kitap)"], ["Toplam kaç kitap?", "?20"]], yuk=9)],
   cevap="En çok 5. gün · en az 3. gün · toplam 3+5+2+4+6=20"),
  tablo("Bu hafta okuduğun bir kitabı değerlendir.", ["Kitabın adı", "En sevdiğim bölüm", "Kaç yıldız verirsin? (1-5)"], [["?", "?", "?"]], yuk=14,
        ikon="yaz", cevap="Öğrenciye özgü."),
  esl("Okurken karşılaşılan sorunları çözümleriyle eşleştir.", ["Oda karanlık, gözlerim yoruluyor.", "Bir kelimenin anlamını bilmiyorum.",
       "Okuduğumu unutuyorum.", "Çok hızlı okuyup takılıyorum."], ["Önemli yerleri not alırım.", "Işığı açar, aydınlık yere geçerim.",
       "Yavaşlar, noktalarda dururum.", "Sözlüğe bakarım ya da sorarım."],
      "Karanlık → ışığı açarım · Kelime → sözlük · Unutma → not alırım · Hızlı okuma → yavaşlarım", gorsel_ekle=("2/T.O.2.1/V02", 22)),
 ],
 [
  isaret("Okurken nasıl biriyim? Sana uyanları işaretle.", [("Okumadan önce kapağa bakarım.", 0), ("Anlamadığım kelimeyi sorarım ya da sözlüğe bakarım.", 0),
   ("Noktada dururum, soruyu soru gibi okurum.", 0), ("Okuduğumu birine anlatabilirim.", 0), ("Yarıda bırakmadan okurum.", 0)], ikon="dusun",
   cevap="Öğrenciye özgü öz değerlendirme.", gorsel_ekle=("3/T.O.3.1/V15", 24)),
  yazi("Okurken zorlandığın bir an oldu mu? Ne yaptın? Bir dahaki sefere ne yapacaksın?", "Öğrenciye özgü (ör. Uzun kelimelerde takıldım, heceleyerek okudum. Bir dahaki sefere önce sessiz okuyacağım.)",
       satir=2, ikon="yaz"),
  adim("Okuma eşinle birer sayfa sesli okuyun. Birbirinizi değerlendirin.", ["Biri okurken diğeri dinlesin.", "Dinleyen, akıcılık ve noktalama için bir öneri versin.",
   "Rolleri değiştirin."], rozet="İkili", ikon="grup", alt=[T(["", "Akıcı okudu", "Noktalamaya uydu", "Anlaşılır okudu"], [["Arkadaşım", "?", "?", "?"]], yuk=10)],
   cevap="Gözlem: okuma eşinin geri bildirimi yapıcı mı?"),
 ]],
 ["Okuduğum kitabı değerlendirebiliyorum.", "Okurken güçlü ve zayıf yönlerimi biliyorum.", "Okumamı geliştirmek için ne yapacağımı biliyorum."],
 amac="Öğrenci okuma sürecini ve okuduğu metni değerlendirir, okuma alışkanlıklarını gözden geçirir, arkadaşına yapıcı geri bildirim verir.",
 materyal=["Etkinlik sayfası", "Öğrencinin okuduğu kitap"],
 uygulama=["1. görevde grafiği okumayı modelleyin.", "2. görev için öğrenciler kitaplarını yanlarında getirsin.",
           "5. görevde okuma eşlerini önceden belirleyin; geri bildirimde “Beğendim… Önerim…” kalıbını kullanın."],
 destek="Öz değerlendirme maddelerini birlikte okuyun.", zengin="Kitabı için arkadaşlarını okumaya özendiren bir tanıtım kartı yazsın.",
 olcme="Değerlendirmesini gerekçelendiriyor mu? Kendi okuma güçlüğünü tanıyıp çözüm önerebiliyor mu?",
 sure="1 ders saati", bicim="ikili")

# ---------------- T.Y.3.1 ----------------
if yap("T.Y.3.1"): E(3, "T.Y.3.1", None, "Yazmadan Önce Düşünürüm", [
 [
  resimler("Ece bir yazı hazırlıyor. Resimleri doğru sıraya koy. Kutulara 1, 2, 3, 4 yaz.", [
   ("3/T.Y.3.1/V01", "", "3", [0, 0, .25, 1]), ("3/T.Y.3.1/V01", "", "1", [.25, 0, .5, 1]),
   ("3/T.Y.3.1/V01", "", "2", [.5, 0, .75, 1]), ("3/T.Y.3.1/V01", "", "4", [.75, 0, 1, 1])], gyuk=28, sutun=25, bos_en=12,
   cevap="Düşünme 1, yazma 2, kontrol 3, panoya asma 4"),
  esl("Yazma amacına uygun yazı türünü eşleştir.", ["Arkadaşlarımı doğum günüme çağıracağım.", "Uzaktaki dedeme haber vereceğim.",
       "Okul şenliğini herkese duyuracağım.", "Markette alınacakları unutmayacağım."], ["Afiş", "Liste", "Davetiye", "Mektup"],
      "Doğum günü → davetiye · Dede → mektup · Şenlik → afiş · Market → liste", gorsel_ekle=("3/T.Y.3.1/V03", 22)),
  isaret("Ece iki farklı yerde yazıyor. Yazarken nelere dikkat etmeliyiz? İşaretle.", [("Dik ve rahat otururum.", 1), ("Aydınlık bir yerde yazarım.", 1),
   ("Ayakta eğilerek yazarım.", 0), ("Kalemimi ve defterimi hazırlarım.", 1)], gorsel_ekle=("3/T.Y.3.1/V07", 24)),
 ],
 [
  resim("Zihin haritasını incele. Sen de “Okulum” konusu için bir zihin haritası çiz.", "3/T.Y.3.1/V04", gyuk=26, ikon="ciz", alt=[C(34, "Okulum")],
        cevap="Öğrenciye özgü (ör. öğretmenim, arkadaşlarım, bahçe, kütüphane)."),
  resim("Karalamalı taslak ve temiz kopya. Temize çekmeden önce neleri kontrol edersin? Yaz.", "3/T.Y.3.1/V05", gyuk=24, satir=2,
        cevap="Başlık, büyük harf, noktalama, yazım ve okunaklılık kontrol edilir."),
  adim("Zihin haritanı kullanarak “Okulum” başlıklı dört-beş cümlelik bir taslak yaz. Arkadaşına okut.", ["Taslağını yaz.",
   "Arkadaşın en beğendiği cümlenin altını çizsin.", "Arkadaşının önerisine göre taslağını düzelt."], rozet="İkili", ikon="yaz",
   alt=[Y(3)], cevap="Öğrenciye özgü taslak."),
 ]],
 ["Yazmadan önce amacımı ve okurumu belirleyebiliyorum.", "Yazmadan önce plan yapabiliyorum.", "Taslağımı kontrol edip düzeltebiliyorum."],
 amac="Öğrenci yazma sürecini düşünme, plan, taslak, kontrol ve paylaşım adımlarıyla yönetir; amaca uygun yazı türünü seçer.",
 materyal=["Etkinlik sayfası", "Renkli kalemler"],
 uygulama=["1. görevde yazma adımlarını “önce, sonra, en son” sözleriyle anlattırın.", "3. görevde tahtada birlikte bir zihin haritası örneği yapın.",
           "5. görevde arkadaş geri bildirimi için tek bir öneri sınırı koyun."],
 destek="Zihin haritasına resim ya da tek kelime yazabilir.", zengin="Taslağını temize çekip sınıf panosuna assın.",
 olcme="Yazma öncesinde plan yapıyor mu? Geri bildirimi taslağına yansıtıyor mu?",
 bicim="ikili")

# ---------------- T.Y.3.2 ----------------
if yap("T.Y.3.2"): E(3, "T.Y.3.2", None, "Yazılarıma İçerik Buluyorum", [
 [
  resim("Resimli hikâyeyi incele. Her resim için bir cümle yaz.", "3/T.Y.3.2/V01", gyuk=32, ikon="gozle", alt=[Y(4)],
        cevap="Örnek: Ece parkta yavru bir kedi buldu. Kedinin sahibi için ilan astı. Bir gün yaşlı bir nine geldi. Kedi sahibine kavuştu."),
  resim("Hikâyenin sonu boş kalmış. Sen tamamla: Sonunu çiz ve bir cümleyle yaz.", "3/T.Y.3.2/V04", gyuk=28, ikon="ciz", satir=1,
        cevap="Örnek: Çocuk kitabını alıp eve koştu ve yağmuru pencereden izledi."),
  sinif("Bu sözler hikâyenin hangi bölümüne uyar? Harflerini yaz.", [("Giriş", "A, D"), ("Gelişme", "B, E"), ("Sonuç", "C, F")],
        ogeler=["A. Bir varmış bir yokmuş", "B. Derken", "C. Sonunda", "D. Bir gün", "E. Birden", "F. O günden sonra"], yuk=14),
 ],
 [
  resim("Kış resmini betimle. Hangi duyularınla neler hissedersin? Tabloyu doldur.", "3/T.Y.3.2/V06", gyuk=26, ikon="gozle", alt=[
   T(["Görürüm", "Duyarım", "Hissederim"], [["?Beyaz kar, kardan adam", "?Karın çıtırtısı, çocuk sesleri", "?Soğuk, üşüme, sevinç"]], yuk=14)],
   cevap="Örnek betimleme sözcükleri."),
  esl("Yazı türüyle içeriğini eşleştir.", ["Teşekkür kartı", "Anı", "Bilgilendirici yazı"], ["Leyleklerin nasıl göç ettiğini anlatır.",
       "Kediyi kurtaran itfaiyeciye minnetini anlatır.", "29 Ekim'de okulda yaşadıklarını anlatır."],
      "Teşekkür kartı → itfaiyeciye minnet · Anı → 29 Ekim · Bilgilendirici → leyleklerin göçü", gorsel_ekle=("3/T.Y.3.2/V08", 20)),
  yazi("Arkadaşınla birlikte resimdeki dede ve Yusuf için kısa bir konuşma yazın.", "Öğrenciye özgü diyalog (ör. Dede: Çayın tadı nasıl? Yusuf: Çok güzel, teşekkürler dedeciğim.)",
       satir=3, rozet="İkili", ikon="konus", gorsel_ekle=("3/T.Y.3.2/V11", 22)),
 ]],
 ["Resimlerden hareketle hikâye yazabiliyorum.", "Duyularımı kullanarak betimleyebiliyorum.", "Farklı türde yazılar için içerik bulabiliyorum."],
 amac="Öğrenci görsellerden hareketle olay yazısı, betimleme ve diyalog yazar; yazı türüne uygun içerik belirler.",
 materyal=["Etkinlik sayfası", "Renkli kalemler"],
 uygulama=["1. görevde önce sözlü anlattırın, sonra yazdırın.", "3. görevde gözlerini kapatıp kış gününü hayal etmelerini isteyin.",
           "5. görevi ikililer yazsın ve canlandırsın."],
 destek="Cümle başlatıcılar verin: Bir gün…, Sonra…, En sonunda…", zengin="Resimli hikâyeye bir başlık bulup giriş-gelişme-sonuç bölümleriyle temize çeksin.",
 olcme="Cümleleri resimlerle ilişkili ve sıralı mı? Betimlemede farklı duyulara ait sözcükler kullanıyor mu?",
 bicim="ikili")

# ---------------- T.Y.3.3 ----------------
if yap("T.Y.3.3"): E(3, "T.Y.3.3", None, "Yazım Kurallarına Uyarım", [
 [
  resim("Resimlere uygun cümleleri oku. Cümlenin sonuna uygun noktalama işaretini koy.", "3/T.Y.3.3/V03", gyuk=34, ikon="yaz", alt=[T(["Kedi uyuyor", "Yangın var, hemen çıkın", "Bu ne kadar büyük"], [["?.", "?!", "?! ya da ?"]], yuk=9)],
   cevap="Kedi uyuyor. · Yangın var, hemen çıkın! · Bu ne kadar büyük!"),
  resim("Sepetteki yiyecekleri sayarak bir cümle yaz. Virgülü doğru kullan.", "3/T.Y.3.3/V02", gyuk=22, satir=1, ikon="yaz",
        cevap="Annem sepete elma, armut, muz ve ekmek koydu."),
  dy("Büyük harf kullanımına dikkat et. Doğru yazılmış cümleler için D, yanlışlar için Y'yi daire içine al.", [
   ("ayşe ile Ankara'ya gittik.", "Y"), ("Dünya, Güneş'in çevresinde dolanır.", "D"), ("Kedimin adı pamuk.", "Y"), ("Bugün 29 Ekim Cumhuriyet Bayramı.", "D")],
   duz="1. Ayşe (cümle başı ve özel ad büyük). 3. Pamuk (özel ad).", alt=[Y(1)]),
 ],
 [
  resim("Kerem'in defterini öğretmeni kontrol ediyor. Yazısında hangi hataları bulabilir? İşaretle.", "3/T.Y.3.3/V10", gyuk=24, ikon="isaretle", alt=[
   M("bugün okulda yangın tatbikatı yaptık alarm çalınca sıraya girdik öğretmenimiz “Sakin olun” dedi")],
   satir=2, cevap="Bugün okulda yangın tatbikatı yaptık. Alarm çalınca sıraya girdik. Öğretmenimiz “Sakin olun.” dedi."),
  esl("Noktalama işaretlerini görevleriyle eşleştir.", ["Nokta ( . )", "Soru işareti ( ? )", "Ünlem ( ! )", "Virgül ( , )"],
      ["Sıralanan kelimeleri ayırır.", "Biten cümlenin sonuna konur.", "Heyecan, korku, sevinç bildirir.", "Soru cümlesinin sonuna konur."],
      "Nokta → biten cümle · Soru işareti → soru · Ünlem → heyecan · Virgül → sıralama"),
  adim("Noktalama oyunu oynayın.", ["Öğretmeniniz bir cümle okusun.", "Nokta ise oturun, soru ise elinizi kaldırın, ünlem ise ayağa kalkın.",
   "Yanlış hareket eden bir sonraki cümleyi okusun."], rozet="Oyun", ikon="grup", cevap="Gözlem: cümle türüne uygun işareti seçiyor mu?"),
 ]],
 ["Büyük harfleri doğru yerde kullanıyorum.", "Nokta, virgül, soru ve ünlem işaretini yerinde kullanıyorum.", "Yazımı kontrol edip düzeltebiliyorum."],
 amac="Öğrenci büyük harf ve noktalama işaretlerini (nokta, virgül, soru, ünlem, tırnak) kurallarına uygun kullanır, yazısını kontrol edip düzeltir.",
 materyal=["Etkinlik sayfası", "Renkli kalem"],
 uygulama=["1. görevde cümleleri farklı tonlamalarla okuyun; işaret seçimini tonlamayla ilişkilendirin.",
           "4. görevde düzeltmeleri renkli kalemle yaptırın.", "6. görevi sınıfça oynayın; cümleleri önceden hazırlayın."],
 destek="Noktalama işaretlerini kartlara çizin; cümleyi okurken uygun kartı kaldırsın.", zengin="Bir arkadaşının yazısını kurallara göre kontrol etsin.",
 olcme="Özel adları büyük harfle başlatıyor mu? Cümle sonunda uygun işareti seçiyor mu? Virgülü sıralamada kullanıyor mu?",
 bicim="bireysel")

# ---------------- T.Y.3.5 ----------------
if yap("T.Y.3.5"): E(3, "T.Y.3.5", None, "Yazımı Değerlendiriyorum", [
 [
  metin("Ece'nin yazısını oku.", "<b>Sonbahar</b><br>sonbahar geldi. Ağaçlardaki yapraklar sarardı Rüzgâr esince yapraklar dans ediyor. Ben yaprakları toplayıp "
        "bir defterin arasına koydum. Sonbahar çok güzel bir mevsim", gorsel_ekle=("3/T.Y.3.2/V02", 24)),
  tablo("Ece'nin yazısını kontrol listesine göre değerlendir. ✓ ya da ✗ koy.", ["Ölçüt", "✓ / ✗"], [
   ["Başlık var ve ortada.", "?✓"], ["Cümleler büyük harfle başlıyor.", "?✗ (sonbahar)"], ["Cümle sonlarında nokta var.", "?✗ (2 nokta eksik)"],
   ["Yazı konuya uygun.", "?✓"]], yuk=8, ikon="isaretle", gorsel_ekle=("3/T.Y.3.1/V11", 20)),
  dy("Yazımızı kontrol ederken hangileri doğrudur? D ya da Y'yi daire içine al.", [("Yazıyı bitirince bir kez daha okurum.", "D"),
   ("Hataları bulmak öğretmenin işidir.", "Y"), ("Kontrol listesi kullanmak işimi kolaylaştırır.", "D")], duz="2. Hatalarımızı önce kendimiz bulmalıyız."),
 ],
 [
  yazi("Ece'nin yazısını düzelterek yeniden yaz.", "Sonbahar geldi. Ağaçlardaki yapraklar sarardı. Rüzgâr esince yapraklar dans ediyor. Ben yaprakları toplayıp bir defterin arasına koydum. Sonbahar çok güzel bir mevsim.",
       satir=3),
  resim("Kerem yazısını arkadaşına okutuyor. Arkadaşının yazısı için bir öneri ver.", "3/T.Y.3.1/V12", gyuk=24, satir=1, ikon="konus", rozet="İkili",
        cevap="Öğrenciye özgü (ör. Daha çok betimleme kelimesi kullanabilirsin.)"),
  isaret("Kendi yazımı değerlendiriyorum. Bir yazını seç ve işaretle.", [("Yazmadan önce plan yaptım.", 0), ("Başlığım içeriğe uygun.", 0),
   ("Yazım ve noktalamayı kontrol ettim.", 0), ("Okunaklı yazdım.", 0), ("Arkadaşımın önerisini dikkate aldım.", 0)], ikon="dusun",
   cevap="Öğrenciye özgü öz değerlendirme.", gorsel_ekle=("3/T.Y.3.3/V13", 22)),
 ]],
 ["Bir yazıyı ölçütlere göre değerlendirebiliyorum.", "Yazımdaki hataları bulup düzeltebiliyorum.", "Arkadaşıma yapıcı öneriler verebiliyorum."],
 amac="Öğrenci yazıyı kontrol listesine göre değerlendirir, hataları düzeltir, akran ve öz değerlendirme yapar.",
 materyal=["Etkinlik sayfası", "Öğrencinin daha önce yazdığı bir yazı"],
 uygulama=["1-2. görevlerde hataları birlikte bulmayın; önce öğrenciler bağımsız denesin.", "4. görevde akran geri bildirimini nazik dille yapmalarını hatırlatın.",
           "5. görev için öğrenciler kendi defterinden bir yazı seçsin."],
 destek="Kontrol listesinin ilk iki maddesiyle başlayın.", zengin="Kendi kontrol listesine yeni bir ölçüt eklesin (ör. paragraf başı).",
 olcme="Hataları bulup doğru düzeltiyor mu? Öz değerlendirmesi gerçekçi mi?",
 sure="1 ders saati", bicim="ikili")
