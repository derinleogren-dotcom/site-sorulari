import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC

# ---------------- T.4.3.18 ----------------
if yap("T.4.3.18"): E(4, "T.4.3.18", None, "Metinle İlgili Sorular", [
 [
  metin("Metni oku.", "<b>Çiftlikte Bir Gün</b><br>Cumartesi sabahı Ayşe, dedesinin çiftliğine gitti. Önce tavuklara yem verdi, kümesten altı yumurta topladı. "
        "Öğleye doğru dedesiyle inekleri sağdılar. Dedesi sütten yoğurt yapmayı öğretti. Akşam olunca Ayşe çok yorulmuştu ama çok mutluydu. "
        "“Çiftlikte iş hiç bitmiyor ama her işin tadı başka.” dedi.", gorsel_ekle=("4/T.4.3.26/V12", 22)),
  tablo("Soruları metne göre cevapla.", ["Soru", "Cevap"], [["Ayşe çiftliğe ne zaman gitti?", "?Cumartesi sabahı"], ["Kümesten kaç yumurta topladı?", "?Altı"],
   ["Dedesi ona neyi öğretti?", "?Sütten yoğurt yapmayı"], ["Ayşe akşam neden yorgundu?", "?Gün boyu çiftlik işleri yaptığı için"]], yuk=8),
  esl("Soru kelimelerini metindeki cevaplarla eşleştir.", ["Kim?", "Nerede?", "Ne zaman?"], ["Çiftlikte", "Ayşe ve dedesi", "Cumartesi"], "Kim → Ayşe ve dedesi · Nerede → çiftlik · Ne zaman → cumartesi"),
 ],
 [
  resim("Resme bak. Metinde anlatılmayan ama resimde görülen bir şey yaz.", "4/T.4.1.1/V14", gyuk=22, satir=1, ikon="gozle", cevap="Örnek: Çiftlikte koyunlar ve civcivler de var."),
  yazi("Metinle ilgili sen de “Neden?” diye başlayan bir soru yaz ve cevapla.", "Örnek: Ayşe neden mutluydu? Çünkü çiftlik işlerini yapmaktan keyif aldı.", satir=2,
       gorsel_ekle=("4/T.4.3.28/V09", 16)),
  adim("Soru topu: Eşinle metinle ilgili sırayla soru sorun ve cevaplayın.", ["Her soru farklı bir soru kelimesiyle başlasın.", "Doğru cevaba puan verin."], rozet="İkili",
       cevap="Gözlem."),
 ]],
 ["Metinle ilgili sorulara metne dayanarak cevap verebiliyorum.", "Metinle ilgili soru sorabiliyorum.", "Neden sorularını cevaplayabiliyorum."],
 amac="Öğrenci okuduğu metinle ilgili soruları cevaplar ve soru üretir.", materyal=["Etkinlik sayfası"], uygulama=["Cevabın metindeki yerini göstermelerini isteyin."],
 destek="Cevabın geçtiği cümlenin altını çizsin.", zengin="Metin için beş soruluk bir yarışma hazırlasın.", olcme="Cevapları metinle tutarlı mı?", bicim="ikili")

# ---------------- T.4.3.20 ----------------
if yap("T.4.3.20"): E(4, "T.4.3.20", None, "Hikâye Unsurları", [
 [
  metin("Hikâyeyi oku.", "Kış gecesi kar yağarken dede ile Yusuf dağ yolundaki evlerine dönüyordu. Yolda karlar arasında üşümüş bir köpek yavrusu gördüler. "
        "Yusuf yavruyu montunun içine aldı. Eve gelince ona sıcak süt verdiler. Ertesi sabah yavru, kuyruğunu sallayarak Yusuf'u uyandırdı.", gorsel_ekle=("4/T.4.3.20/V15", 22)),
  resim("Hikâye haritasını doldur.", "4/T.4.3.20/V08", gyuk=20, ikon="yaz", alt=[
   T(["Kişiler", "Yer", "Zaman", "Olay"], [["?Dede, Yusuf, köpek yavrusu", "?Dağ yolu, ev", "?Kış gecesi", "?Üşümüş yavru kurtarılır."]], yuk=13)],
   cevap="Dede, Yusuf, yavru · dağ yolu/ev · kış gecesi · yavrunun kurtarılması"),
  resimler("Bu resimlerdeki zaman unsurunu yaz.", [("4/T.4.3.20/V01", "", "Sabah", [0, 0, .25, 1]), ("4/T.4.3.20/V01", "", "Öğle", [.25, 0, .5, 1]),
   ("4/T.4.3.20/V01", "", "Akşam", [.5, 0, .75, 1]), ("4/T.4.3.20/V01", "", "Gece", [.75, 0, 1, 1])], gyuk=16, sutun=25, bos_en=24, cevap="Sabah · öğle · akşam · gece"),
 ],
 [
  resimler("Kayıp köpek hikâyesinin resimleri karışmış. Doğru sırayı kutulara yaz.", [("4/T.4.3.20/V07", "", "3", [0, 0, .25, 1]), ("4/T.4.3.20/V07", "", "1", [.25, 0, .5, 1]),
   ("4/T.4.3.20/V07", "", "4", [.5, 0, .75, 1]), ("4/T.4.3.20/V07", "", "2", [.75, 0, 1, 1])], gyuk=20, sutun=25, bos_en=10, cevap="Kaçış 1, ilan 2, kavuşma 3, oyun 4"),
  sinif("Kelimeleri hikâye unsurlarına göre ayır.", [("Kişi", "itfaiyeci, ceylan"), ("Yer", "hastane, laboratuvar"), ("Zaman", "sonbahar, gece")],
        ogeler=["itfaiyeci", "hastane", "sonbahar", "ceylan", "gece", "laboratuvar"], yuk=12),
  adim("Unsur zarı: Grupça birer kişi, yer, zaman seçin ve bunlarla bir hikâye anlatın.", ["Kişi seçin.", "Yer ve zaman seçin.", "Bir olay uydurun."], rozet="Grup", cevap="Gözlem."),
 ]],
 ["Hikâyedeki kişileri, yeri ve zamanı bulabiliyorum.", "Olay sırasını belirleyebiliyorum.", "Unsurları kullanarak hikâye oluşturabiliyorum."],
 amac="Öğrenci okuduğu metinlerdeki hikâye unsurlarını (kişi, yer, zaman, olay) belirler.", materyal=["Etkinlik sayfası"], uygulama=["6. görevde unsur kartları kullanın."],
 destek="Haritayı soru soruya doldursun.", zengin="Hikâyeyi farklı bir yer ve zamanda yeniden yazsın.", olcme="Unsurları karıştırıyor mu?", bicim="grup")

# ---------------- T.4.3.21 ----------------
if yap("T.4.3.21"): E(4, "T.4.3.21", None, "Başlık Buluyorum", [
 [
  metin("Metni oku. Başlığı boş bırakılmış.", "Arılar çiçekten çiçeğe uçarak nektar toplar. Kovana dönünce bu nektarı peteklere doldururlar. Kanatlarıyla petekleri havalandırır, "
        "nektarı bala dönüştürürler. Bir kavanoz bal için arıların binlerce çiçeği ziyaret etmesi gerekir.", gorsel_ekle=("3/T.D.3.3/V10", 20)),
  isaret("Bu metne en uygun başlık hangisi?", [("Balın Yolculuğu", 1), ("Bahçemizdeki Kediler", 0), ("Çiçeklerin Renkleri", 0)]),
  yazi("Sen de metne bir başlık öner.", "Örnek: Çalışkan Arılar / Bal Nasıl Yapılır?", satir=1),
 ],
 [
  resimler("Resimli hikâyelere başlık yaz.", [("3/T.Y.3.2/V01", "", "Kayıp Yavru", None), ("4/T.4.3.17/V06", "", "Pes Etmek Yok", None)], gyuk=22, sutun=50, bos_en=40,
   cevap="Öğrenciye özgü başlıklar."),
  dy("Başlık için doğru mu?", [("Başlık metnin konusuyla ilgili olmalıdır.", "D"), ("Başlık çok uzun bir paragraf olmalıdır.", "Y"), ("Başlık merak uyandırabilir.", "D")]),
  adim("Başlık yarışması: Öğretmen kısa bir metin okusun, gruplar başlık yazsın, en uygun başlık oylansın.", ["Dinleyin.", "Başlık yazın.", "Oylayın."], rozet="Grup", alt=[Y(1)],
       cevap="Öğrenciye özgü.", gorsel_ekle=("3/T.D.3.3/V07", 14)),
 ]],
 ["Metnin içeriğine uygun başlık bulabiliyorum.", "Başlık ile konu arasındaki ilişkiyi kurabiliyorum.", "Başlıkları karşılaştırabiliyorum."],
 amac="Öğrenci okuduğu metnin içeriğine uygun başlık belirler.", materyal=["Etkinlik sayfası"], uygulama=["Başlıkları tahtada karşılaştırın."], destek="Seçeneklerden seçsin.",
 zengin="Bir gazete haberine dikkat çekici başlık yazsın.", olcme="Başlık içerikle uyumlu mu?", bicim="grup")

# ---------------- T.4.3.22 ----------------
if yap("T.4.3.22"): E(4, "T.4.3.22", None, "Şekil, Sembol, İşaret", [
 [
  resim("Levhaların anlamlarını yaz.", "4/T.4.3.22/V01", gyuk=22, ikon="gozle", alt=[T(["1", "2", "3", "4"], [["?Köpek giremez", "?Bisiklet yolu", "?Yangın söndürücü", "?Kar/buzlanma uyarısı"]], yuk=10)],
        cevap="Köpek yasak · bisiklet zorunlu · söndürücü · kar uyarısı"),
  resim("Hava durumu simgelerini adlarıyla yaz.", "4/T.4.3.22/V04", gyuk=20, satir=1, cevap="güneşli, bulutlu, yağmurlu, karlı, rüzgârlı, gece"),
  esl("Trafik ışığındaki renkleri anlamlarıyla eşleştir.", ["Kırmızı", "Sarı", "Yeşil"], ["Hazırlan", "Geç", "Dur"], "Kırmızı → dur · Sarı → hazırlan · Yeşil → geç", gorsel_ekle=("4/T.4.3.22/V08", 16)),
 ],
 [
  resim("Krokideki simgelere bak. Okuldan hastaneye nasıl gidilir? Yaz.", "4/T.4.3.22/V03", gyuk=24, satir=2, cevap="Krokideki yolu takip ederek (öğretmen krokiye göre kontrol eder)."),
  sinif("Levhaları türlerine göre ayır.", [("Yasaklayıcı", "A, C"), ("Uyarıcı", "B"), ("Bilgilendirici", "D")], ogeler=["A. Fotoğraf çekmek yasak", "B. Dikkat, kaygan yol",
        "C. Top oynamak yasak", "D. Kütüphane bu yönde"], yuk=12),
  adim("Grubunuzla sınıfınız için yeni bir işaret tasarlayın (ör. “Sessiz okuma köşesi”).", ["Anlamını kararlaştırın.", "Yazısız bir simge çizin.", "Diğer gruplar anlamını tahmin etsin."],
       rozet="Grup", alt=[C(26)], cevap="Öğrenciye özgü."),
 ]],
 ["Şekil, sembol ve işaretlerin anlamlarını biliyorum.", "Krokideki simgeleri okuyabiliyorum.", "Anlamı açık bir simge tasarlayabiliyorum."],
 amac="Öğrenci şekil, sembol ve işaretlerin anlamlarını kavrar.", materyal=["Etkinlik sayfası", "Boya kalemleri"], uygulama=["Okul çevresindeki levhalarla ilişkilendirin."],
 destek="Levhaları renklerine göre gruplasın.", zengin="Evden okula yol krokisi çizip simgeler eklesin.", olcme="Simgeleri doğru yorumluyor mu?", bicim="grup")

# ---------------- T.4.3.23 ----------------
if yap("T.4.3.23"): E(4, "T.4.3.23", None, "Metin Türleri", [
 [
  resimler("Bu metinler hangi türde? Altına yaz.", [("3/T.O.3.3/V01", "A", "Şiir", [0, 0, .335, .5]), ("3/T.O.3.3/V01", "B", "Mektup", [.335, 0, .667, .5]),
   ("3/T.O.3.3/V01", "C", "Bilgi kartı", [.667, 0, 1, .5]), ("3/T.O.3.3/V01", "D", "Masal", [0, .5, .335, 1]), ("3/T.O.3.3/V01", "E", "Afiş", [.335, .5, .667, 1]),
   ("3/T.O.3.3/V01", "F", "Tarif", [.667, .5, 1, 1])], gyuk=20, sutun=33, bos_en=26, cevap="A şiir · B mektup · C bilgi kartı · D masal · E afiş · F tarif"),
  esl("Metin türlerini özellikleriyle eşleştir.", ["Masal", "Şiir", "Bilgilendirici metin", "Hikâye"], ["Gerçek bilgiler verir.", "“Bir varmış bir yokmuş” diye başlayabilir.",
      "Dizeler ve kıtalardan oluşur.", "Gerçekte olabilecek olayları anlatır."], "Masal → bir varmış · Şiir → dize, kıta · Bilgilendirici → gerçek bilgi · Hikâye → olabilecek olaylar"),
  metin("Metni oku ve türünü yaz.", "Bir varmış bir yokmuş, evvel zaman içinde, ormanın derinliklerinde konuşan bir çınar ağacı yaşarmış. Bu ağaç, yolunu kaybeden her çocuğa evinin yolunu gösterirmiş.",
        alt=[Y(1)], cevap="Masal", gorsel_ekle=("4/T.4.3.26/V01", 16)),
 ],
 [
  sinif("Cümleleri türlerine göre ayır.", [("Bilgilendirici", "A, C"), ("Hikâye edici", "B, D")], ogeler=["A. Leylekler göçmen kuşlardır.", "B. Kerem uçurtmasını alıp tepeye koştu.",
        "C. Su 100 derecede kaynar.", "D. O gün Ece'nin en mutlu günüydü."], yuk=12),
  yazi("En sevdiğin metin türü hangisi? Neden?", "Öğrenciye özgü gerekçeli cevap.", satir=1, ikon="dusun"),
  adim("Kitaplık avı: Grubunuzla sınıf kitaplığından farklı türlerde üç kitap bulun.", ["Kitapları seçin.", "Türlerini kartlara yazın.", "Sınıfa tanıtın."], rozet="Grup", cevap="Gözlem.",
       gorsel_ekle=("4/T.4.3.16/V15", 16)),
 ]],
 ["Metin türlerini ayırt edebiliyorum.", "Türlerin özelliklerini biliyorum.", "Okuduğum metnin türünü söyleyebiliyorum."],
 amac="Öğrenci metin türlerini (hikâye, masal, şiir, bilgilendirici metin vb.) ayırt eder.", materyal=["Etkinlik sayfası", "Sınıf kitaplığı"], uygulama=["Türlerin örneklerini sınıfa getirin."],
 destek="Türleri resimli kartlarla tanısın.", zengin="Aynı konuyu iki farklı türde yazsın.", olcme="Türleri özelliklerine göre ayırıyor mu?", bicim="grup")

# ---------------- T.4.3.25 ----------------
if yap("T.4.3.25"): E(4, "T.4.3.25", None, "Yönergeleri Uyguluyorum", [
 [
  resim("Kâğıt uçak yapım kartlarını incele. Yönergelere uyarak sen de bir uçak yap.", "4/T.4.3.25/V01", gyuk=24, ikon="oku", rozet="Hareketli",
        alt=[A(["Kâğıdı uzun kenarından ikiye katla, aç.", "Üst köşeleri orta çizgiye doğru katla.", "Kenarları yeniden ortaya katla.", "Kanatları aşağı indir ve uçur."])],
        cevap="Gözlem: yönergeleri sırasıyla uyguluyor mu?"),
  resim("Yönergeyi oku ve uygula.", "4/T.4.3.25/V07", gyuk=18, ikon="oku", alt=[M("Daireyi kırmızıya, kareyi maviye boya. Üçgenin içine bir yıldız çiz. Yıldızı sarıya boya.")],
        cevap="Daire kırmızı, kare mavi, üçgende sarı yıldız."),
  resimler("Yönergeye uyan şekli bul: “Dairenin içine bir üçgen çiz.” Doğru şeklin altına ✓ koy.", [("4/T.4.3.25/V13", "", "", [0, 0, .335, 1]),
   ("4/T.4.3.25/V13", "", "✓", [.335, 0, .667, 1]), ("4/T.4.3.25/V13", "", "", [.667, 0, 1, 1])], gyuk=18, sutun=33, bos_en=10, cevap="Ortadaki: daire içinde üçgen"),
 ],
 [
  resimler("Sandviç yapımının adımları karışmış. Doğru sırayı yaz.", [("4/T.4.3.25/V02", "", "4", [0, 0, .25, 1]), ("4/T.4.3.25/V02", "", "1", [.25, 0, .5, 1]),
   ("4/T.4.3.25/V02", "", "3", [.5, 0, .75, 1]), ("4/T.4.3.25/V02", "", "2", [.75, 0, 1, 1])], gyuk=18, sutun=25, bos_en=10, cevap="Ekmek 1, salata 2, ekmek+salata 3, sandviç 4"),
  dy("Yönergeleri uygularken doğru mu?", [("Önce bütün yönergeyi okurum.", "D"), ("Adımları istediğim sırayla yaparım.", "Y"), ("Anlamadığım adımı tekrar okurum.", "D")]),
  yazi("Labirent yönergesi yaz: Ece okula nasıl gider? “İleri git, sağa dön…” gibi yaz.", "Örnek: 2 kare ileri git, sağa dön, 3 kare ileri git, sola dön, okula ulaş.", satir=2,
       gorsel_ekle=("4/T.4.3.25/V06", 22)),
 ]],
 ["Yönergeleri sırasıyla okuyup uygulayabiliyorum.", "Adımların sırasına dikkat ediyorum.", "Basit yönergeler yazabiliyorum."],
 amac="Öğrenci yönergeleri kavrar ve sırasıyla uygular.", materyal=["Etkinlik sayfası", "A4 kâğıt", "Boya kalemleri"], uygulama=["1. görevde uçakları sınıfta uçurun."],
 destek="Yönergeleri tek tek okuyun, her adımdan sonra kontrol edin.", zengin="Bir oyun için yönerge kartı hazırlasın.", olcme="Adımları atlamadan uyguluyor mu?")

# ---------------- T.4.3.26 ----------------
if yap("T.4.3.26"): E(4, "T.4.3.26", None, "Gerçek mi, Hayal mi?", [
 [
  resimler("Resimlerin altına “gerçek” ya da “hayal” yaz.", [("4/T.4.3.26/V02", "", "Hayal", None), ("4/T.4.3.26/V03", "", "Gerçek", None), ("4/T.4.3.26/V04", "", "Hayal", None),
   ("4/T.4.3.26/V12", "", "Gerçek", None)], gyuk=20, sutun=25, bos_en=22, cevap="Uçan inek hayal · çiftlikte inek gerçek · kitap okuyan kedi hayal · tavuklara yem veren Ayşe gerçek"),
  metin("Metni oku. Gerçek ve hayal ögelerin altını farklı renkle çiz.", "Ece bahçede kitap okuyordu. Birden yanındaki çınar ağacı konuşmaya başladı: “Bana da okur musun?” "
        "Ece şaşırdı ama okumaya devam etti. Akşam olunca annesi onu yemeğe çağırdı. Ece kitabını alıp eve girdi.", gorsel_ekle=("4/T.4.3.26/V01", 18)),
  sinif("Metindeki olayları ayır.", [("Gerçek", "A, C, D"), ("Hayal", "B")], ogeler=["A. Ece bahçede kitap okudu.", "B. Çınar ağacı konuştu.", "C. Annesi yemeğe çağırdı.",
        "D. Ece eve girdi."], yuk=12),
 ],
 [
  resim("İki kediyi karşılaştır. Hangisi gerçekte olabilir? Neden?", "4/T.4.3.26/V15", gyuk=20, satir=1, cevap="Ağaçtaki kedi gerçek; kediler uçurtma uçuramaz."),
  yazi("Gerçek bir olayı hayal ögesi ekleyerek yeniden yaz.", "Örnek: Okula giderken bisikletim kanatlanıp uçtu.", satir=2, ikon="dusun"),
  adim("“Olur mu, olmaz mı?” oyunu: Öğretmen cümle okusun; gerçekse ayağa kalk, hayalse otur.", ["Dinle.", "Karar ver."], rozet="Hareketli", cevap="Gözlem."),
 ]],
 ["Metindeki gerçek ve hayal ögelerini ayırt edebiliyorum.", "Neden gerçek olmadığını açıklayabiliyorum.", "Hayal ögesi kullanarak yazabiliyorum."],
 amac="Öğrenci metindeki gerçek ve hayalî ögeleri ayırt eder.", materyal=["Etkinlik sayfası", "İki renk kalem"], uygulama=["6. görevi sınıfça oynayın."],
 destek="Resimlerle başlayın.", zengin="Bir masal yazıp hayal ögelerini işaretlesin.", olcme="Gerekçesini açıklayabiliyor mu?")

# ---------------- T.4.3.27 ----------------
if yap("T.4.3.27"): E(4, "T.4.3.27", None, "Kahramanları Karşılaştırıyorum", [
 [
  metin("Hikâyeyi oku.", "Kerem ile Yusuf aynı sınıftaydı. Kerem çok konuşkandı, herkesle hemen arkadaş olurdu ama ödevlerini son ana bırakırdı. "
        "Yusuf ise sessiz ve utangaçtı; ödevlerini her zaman zamanında yapardı. Okulda bir bilim şenliği düzenlendi. İkisi aynı gruba düştü. "
        "Yusuf deneyi hazırladı, Kerem ise sunumu yaptı. Grupları birinci oldu.", gorsel_ekle=("3/T.D.3.3/V07", 20)),
  tablo("Kahramanları karşılaştır.", ["", "Kerem", "Yusuf"], [["Kişilik özelliği", "?Konuşkan, sosyal", "?Sessiz, utangaç"], ["Çalışma alışkanlığı", "?Son ana bırakır", "?Zamanında yapar"],
   ["Şenlikteki görevi", "?Sunum", "?Deney"]], yuk=9, ikon="dusun"),
  isaret("İki kahramanın ortak özelliği hangisidir?", [("İkisi de aynı sınıftadır.", 1), ("İkisi de utangaçtır.", 0), ("İkisi de grubun başarısına katkı verdi.", 1)]),
 ],
 [
  resim("Kurt ile ceylanı karşılaştır. Birer özellik yaz.", "4/T.4.3.17/V14", gyuk=20, satir=1, cevap="Kurt: güçlü, kurnaz · Ceylan: hızlı, ürkek/dikkatli"),
  esl("Kahramanların davranışlarını özellikleriyle eşleştir.", ["Bulduğu parayı geri verdi.", "Arkadaşına sandviçini verdi.", "Düşse de denemeyi sürdürdü."], ["Kararlı", "Dürüst", "Paylaşımcı"],
      "Para → dürüst · Sandviç → paylaşımcı · Denemek → kararlı", gorsel_ekle=("4/T.4.3.17/V03", 14)),
  yazi("Kerem mi Yusuf mu sana daha çok benziyor? Neden?", "Öğrenciye özgü gerekçeli cevap.", satir=1, ikon="dusun", rozet="İkili"),
 ]],
 ["Kahramanların özelliklerini bulabiliyorum.", "Kahramanları benzerlik ve farklılıklarına göre karşılaştırabiliyorum.", "Özellikleri davranışlarla gerekçelendirebiliyorum."],
 amac="Öğrenci okuduğu metindeki kahramanların özelliklerini karşılaştırır.", materyal=["Etkinlik sayfası"], uygulama=["Özelliği hangi davranıştan çıkardıklarını sorun."],
 destek="Özellik kelime kartlarından seçsin.", zengin="Venn şeması çizerek karşılaştırsın.", olcme="Özellikleri metindeki davranışlarla destekliyor mu?", bicim="ikili")

# ---------------- T.4.3.28 ----------------
if yap("T.4.3.28"): E(4, "T.4.3.28", None, "İpuçlarından Çıkarım", [
 [
  resim("Resme bak. Burada ne olmuş olabilir? İpuçlarını yaz.", "4/T.4.3.28/V01", gyuk=24, satir=2, ikon="dusun", cevap="Köpek keki yemiş; ipuçları: yarım kek, kırıntılar, köpeğin yanında olması."),
  resim("Kerem neden koşuyor? Çıkarımını yaz.", "4/T.4.3.28/V03", gyuk=22, satir=1, cevap="Okula geç kalmış; kapı kapalı ve saat 8.30."),
  resim("Karda izler var. Ne olmuş olabilir?", "4/T.4.3.28/V07", gyuk=20, satir=1, cevap="Bir hayvan (kedi/köpek) ağaca doğru gitmiş."),
 ],
 [
  metin("Metni oku ve soruyu cevapla.", "Ayşe pencereden baktı. Herkes şemsiyesini açmıştı, yollarda su birikintileri vardı. Ayşe çizmelerini giydi ve kapıdan çıktı.",
        alt=[M("Hava nasıl? Bunu nereden anladın?"), Y(1)], cevap="Yağmurlu; şemsiyeler ve su birikintilerinden.", gorsel_ekle=("3/T.O.3.2/V07", 16)),
  tablo("İpucu ve çıkarım tablosunu doldur.", ["İpucu", "Çıkarımım"], [["Yusuf'un yanında kırık vazo ve top var, başı eğik.", "?Topla oynarken vazoyu kırmış, üzgün."],
   ["Ece termometreyle hastanede.", "?Ece hasta, ateşi var."], ["Saat 11, Kerem hâlâ ders çalışıyor.", "?Yarın sınavı var ya da ödevi yetişmedi."]], yuk=9, ikon="dusun"),
  adim("Dedektif oyunu: Eşin bir eşyayı tarif etmeden üç ipucu versin, sen ne olduğunu çıkar.", ["İpucu ver.", "Tahmin et.", "Yer değiştirin."], rozet="Oyun", cevap="Gözlem."),
 ]],
 ["İpuçlarından çıkarım yapabiliyorum.", "Çıkarımımı ipuçlarıyla açıklayabiliyorum.", "Metinde açıkça yazılmayanı anlayabiliyorum."],
 amac="Öğrenci okudukları ve gördükleriyle ilgili ipuçlarından çıkarım yapar.", materyal=["Etkinlik sayfası"], uygulama=["Her çıkarım için “Nereden anladın?” diye sorun."],
 destek="Önce ipuçlarını tek tek adlandırsın.", zengin="Kendi ipuçlu resmini çizip arkadaşına sorsun.", olcme="Çıkarımlarını ipuçlarına dayandırıyor mu?", bicim="ikili")

# ---------------- T.4.3.29 ----------------
if yap("T.4.3.29"): E(4, "T.4.3.29", None, "Görsel ve Metin", [
 [
  metin("Metni oku. Sonra görsellere bak.", "Buğday tarlada yetişir. Çiftçi yazın buğdayı biçer. Buğday un fabrikasında öğütülür. Fırıncı bu undan ekmek yapar ve ekmek sofralarımıza gelir.",
        gorsel_ekle=("2/T.K.2.2/V01", 22)),
  tablo("Her cümle hangi resimde anlatılıyor? Resim numarasını yaz.", ["Cümle", "Resim"], [["Buğday tarlada yetişir.", "?1"], ["Un fabrikasında öğütülür.", "?2"],
   ["Fırıncı ekmek yapar.", "?3"], ["Ekmek sofraya gelir.", "?4"]], yuk=8, ikon="eslestir"),
  isaret("Görseller metni okumamıza nasıl yardım eder?", [("Anlatılanı gözümüzde canlandırır.", 1), ("Olay sırasını anlamamızı kolaylaştırır.", 1), ("Metni okumamıza gerek bırakmaz.", 0)]),
 ],
 [
  resim("Bilgi kartında resim var ama yazılar eksik. Resme uygun iki bilgi yaz.", "3/T.O.3.2/V06", gyuk=22, satir=2, cevap="Örnek: Leylekler çatılara yuva yapar. Göl kenarında beslenir."),
  dy("Metinle görsel uyumlu mu?", [("“Kar yağıyor.” — resimde sahilde güneş var.", "Y"), ("“Kerem fidan dikiyor.” — resimde Kerem ve dede toprağı kazıyor.", "D")],
     duz="1. Resim metinle uyumsuz.", gorsel_ekle=("4/T.4.3.16/V01", 16)),
  adim("Grubunuzla bir paragraf seçip ona uygun bir resim çizin; diğer gruplar resimden metni tahmin etsin.", ["Paragrafı okuyun.", "Resmi çizin.", "Tahmin ettirin."],
       rozet="Grup", alt=[C(26)], cevap="Öğrenciye özgü."),
 ]],
 ["Görsellerle metnin içeriğini ilişkilendirebiliyorum.", "Görselin metne uygun olup olmadığını anlayabiliyorum.", "Metne uygun görsel hazırlayabiliyorum."],
 amac="Öğrenci görsellerle okuduğu metnin içeriğini ilişkilendirir.", materyal=["Etkinlik sayfası", "Boya kalemleri"], uygulama=["Görsellerdeki ayrıntıları konuşturun."],
 destek="Resimleri sırayla göstererek eşleştirin.", zengin="Kısa bir bilgi metni için infografik hazırlasın.", olcme="Görsel-metin ilişkisini doğru kuruyor mu?", bicim="grup")
