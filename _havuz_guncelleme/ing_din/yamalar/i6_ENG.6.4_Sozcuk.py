# İngilizce 6 · ENG.6.4_Sozcuk
def R(c, ilke, veri, sonuc, **k): return dict(karar="onar", **(c if "secenekler" in c else {"celdiriciler": c}), ilke=ilke, veri=veri, sonuc=sonuc, **k)
def N(kg, alan, neden, kok, s, ilke, veri, sonuc, **k):
    if "g" not in k and not k.pop("kal", 0): k["gorsel"] = None
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **s, ilke=ilke, veri=veri, sonuc=sonuc, **k)
def P(kg, parts, **k): return dict(karar="onar", kurgu=kg, parts=parts, **k)
def Y(kg, alan, neden, kok, parts, **k):
    if "g" not in k and not k.pop("kal", 0): k["gorsel"] = None
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, parts=parts, **k)
BT = []
BO = []
T = {
1: R(sec("C", "firefighter", [("soldier", "Üniformaya bakar; kask ve yangın tüpünü kullanmaz."), ("mechanic", "Tulumu tamirci giysisi sanır, yerdeki yangın tüpünü görmez."), ("factory worker", "Kaskı fabrika kaskıyla karıştırır.")]),
  "Meslek, giysi ve kullanılan araçların tümüne bakılarak bulunur.", "Resimde kırmızı üniforma, kask ve yangın tüpü var.", "Bu kişi itfaiyecidir: firefighter.", kurgu="KG15",
  kok="A visitor comes to Kerem's school on Career Day. He is wearing his work clothes, and his equipment is next to him.\n\n**What is the visitor's job?**"),
2: N("KG15", "şirkette işveren ve çalışan", "Fotoğrafa bakıp 'farm' deme işi T4 ile aynı resimli tekrardı",
  "Two neighbours are talking about work.\n\nMs Ak: \"I started a small company. I <b>employ</b> six people.\"\nMr Er: \"I work at Ms Ak's company. She is a fair boss.\"\n\n**Which sentence is correct?**",
  sec("A", "Ms Ak is an employer, and Mr Er is an employee.", [("Ms Ak is an employee, and Mr Er is an employer.", "'-er' ve '-ee' eklerinin anlamını ters çevirir."), ("Both Ms Ak and Mr Er are employers.", "Aynı şirkette oldukları için ikisini de işveren sanır."), ("Both Ms Ak and Mr Er are employees.", "Ms Ak'ın şirketin sahibi olduğunu gözden kaçırır.")]),
  "Employer iş veren, employee o iş yerinde çalışan kişidir.", "Ms Ak altı kişi çalıştırıyor; Mr Er onun şirketinde çalışıyor.", "Ms Ak employer, Mr Er employee'dir.",
  uyaran="metin"),
3: R({"A": "Listedeki sırayı harflerle aynı sırada eşler, resimlere bakmaz.", "B": "Aşçıyı hayvan kliniğine, veterineri kütüphaneye yerleştirir.", "C": "Veterineri doğru bulur; aşçı ile kütüphanecinin yerini değiştirir."},
  "Her meslek, işin yapıldığı yerle eşleştirilir.", "(a) restaurant, (b) library, (c) animal clinic.", "vet – c, chef – a, librarian – b: doğru eşleştirme D'dir.", kurgu="KG15"),
4: N("KG9", "taşınma günü ev eşyası", "Çiftçi tanımı T2 ile aynı meslek; programdaki ev eşyası sözcükleri hiç yoktu",
  "It is Zeynep's first night in the new flat. This is her note to her dad.\n\n**Which two things does Zeynep need?**",
  sec("D", "a pillow and a blanket", [("a pillow and a carpet", "Başla ilgili ipucunu bulur; yerdeki halıyı üstüne örteceğini sanır."), ("a curtain and a blanket", "Üşüme ipucunu bulur; başını koyacağı eşya yerine perdeyi seçer."), ("a towel and a mirror", "Yatma ihtiyacını değil banyo eşyalarını düşünür.")]),
  "Eşyanın adı, ne işe yaradığını anlatan ipucundan bulunur.", "'I can't put my head on anything soft' → pillow; 'I'm cold in bed' → blanket.", "Zeynep'e yastık ve battaniye gerekir.",
  uyaran="metin", gorsel_islev="İhtiyaç ipuçları yalnız nottadır.",
  g=lambda y: K8.sayfa(y, "Dad, help!", "I'm in my new room. The window is closed, and the lamp works. But I'm cold in bed, and I can't put my head on anything soft. Which box are my things in?", tur="not", imza="Zeynep")),
5: R(sec("C", "a block of flats", [("a detached house", "Çatıyı görüp tek aile evi sanır; binada on daire var."), ("a village house", "Binanın kat sayısını ve daire numaralarını dikkate almaz."), ("a hotel", "Numaralı odalar sanır; başlıkta 'Apartment' ve 'Flat' yazıyor.")]),
  "Ev türü, binadaki kat ve daire sayısına bakılarak söylenir.", "Beş kat, on daire; Ece 'Flat 10'da oturuyor.", "Ece bir apartmanda yaşıyor: a block of flats.", kurgu="KG7"),
6: R({"A": "Diş hekiminin ekmek satmadığını fark etmez; ekmeği fırıncı satar.", "B": "II'yi doğru sayar, hemşireyle ilgili III'ü okumaz.", "D": "Pilot cümlesini atlayıp yanlış olan II'yi seçer."},
  "Her cümlede meslek ile yapılan iş ya da yer uyuşmalıdır.", "I pilot – planes (doğru); II dentist – bread (yanlış); III nurse – hospital (doğru).", "Doğru cümleler I ve III'tür.", kurgu="KG4"),
7: R(sec("B", "She is checking a patient.", [("She is giving a patient medicine.", "Hastanede olmasına bakıp ilaç verdiğini varsayar; elinde ilaç yok."), ("She is writing a report about a patient.", "Doktorun masada yazı yazmadığını resimde kontrol etmez."), ("She is visiting a patient at home.", "Hasta yatağını ve ilaç dolabını görmez, evi düşünür.")]),
  "Resimdeki eylem, yalnız görülen ayrıntılara dayanarak anlatılır.", "Doktor muayene odasında, oturan çocuğun karşısında; elinde ilaç ya da kâğıt yok.", "Doktor bir hastaya bakıyor: checking a patient.", kurgu="KG15"),
8: R(sec("B", "gardener", [("kitchen", "Bunun evin bir bölümü olduğunu, gruba uyduğunu düşünmez."), ("bathroom", "İçinde 'bath' geçtiği için gruptan ayrı sanır."), ("balcony", "Dışarıda olduğu için eve ait saymaz; yine evin bölümüdür.")]),
  "Grup dışı sözcük, ötekilerin ortak özelliğini taşımayan sözcüktür.", "kitchen, bathroom, balcony evin bölümleri; gardener bir meslek.", "Gruba uymayan sözcük 'gardener'dır.", kurgu="KG14",
  kok="Ali is making a word group for his vocabulary notebook. The name of the group is <b>Parts of a Home</b>, but one word is in the wrong group.\n\n**Which word should Ali take out?**"),
9: R({"A": "En kısa sütunu en uzun sanır; hastane 1 tanedir.", "B": "Baca simgesine takılır; fabrika 3 tanedir.", "D": "İkinci en uzun sütunu seçer; okul 5 tanedir."},
  "'The most' en uzun sütunu gösterir.", "hospital 1, factory 3, school 5, shop 9.", "Kasabada en çok bulunan iş yeri dükkândır.", kurgu="KG7",
  kok="Ece counted the workplaces in her town and made a chart for her project.\n\n**Which workplaces are the most common in Ece's town?**"),
10: N("KG8", "mutfaktaki eşyaların işi", "Taş duvarlı ev sorusu Okuma T19'da da vardı",
  "Kerem's uncle is a cook, and today he is teaching Kerem to make a salad. Kerem says, \"I'm ready! I washed the tomatoes, and I've got the knife.\" His uncle says, \"Wait! Don't cut them on the table.\"\n\n**What does Kerem need?**",
  sec("D", "a chopping board", [("a cooker", "Mutfak işi deyince pişirmeyi düşünür; salata pişmez."), ("a bookshelf", "'Board' yerine tahtadan yapılmış başka bir eşyayı seçer."), ("a refrigerator", "Domatesin saklandığı yeri düşünür, kesme işini atlar.")]),
  "Eşya, yapılacak işe göre seçilir.", "Kerem domates kesecek ve amcası masada kesmemesini söylüyor.", "Gerekli eşya kesme tahtasıdır: chopping board.",
  uyaran="metin"),
11: R(sec("A", "a scientist", [("a doctor", "Beyaz önlüğe ve 'medicines' sözcüğüne bakar; hasta yoktur."), ("a teacher", "'Dr Aksoy'u okulda ders veren biri sanır."), ("a reporter", "'Writes reports' ifadesini gazetecilik diye anlar.")]),
  "Mesleği bulmak için afişteki dört maddeye birlikte bakılır.", "laboratory, experiments, microscope, reports about new medicines.", "Bu işleri yapan kişi bilim insanıdır.", kurgu="KG15"),
12: R(sec("B", "different working times", [("long working days", "Gece çalışmasını uzun gün sanır; her gün 8 saattir."), ("different workplaces", "Değişen şeyin yer olduğunu düşünür; çizelgede yalnız saat var."), ("days without work", "Gece çalışılan günleri tatil günü diye okur.")]),
  "Sözcüğün anlamı çizelgede neyin değiştiğine bakılarak bulunur.", "Pzt, Çar, Cum 8–16; Sal, Per 22–6: süre aynı, saatler değişiyor.", "Shifts, değişen çalışma saatleri demektir.", kurgu="KG2"),
13: N("KG3", "duvardan gelen arıza", "Bacalı binaya 'factory' deme işi T9 ve Okuma T4'te de vardı",
  "It's a cold evening in January. Ali's family can't sit in the living room without coats. The windows and the doors are closed. Ali's mum phones a repair company.\n\n**What does Ali's mum probably say?**",
  sec("B", "Hello, our heating isn't working.", [("Hello, our refrigerator isn't working.", "Soğuk sözcüğünü buzdolabına bağlar; soğuk olan odadır."), ("Hello, our lights aren't working.", "Akşam olduğu için ışığı düşünür; metinde karanlık yok."), ("Hello, our sink isn't working.", "Tamirci deyince su arızası düşünür, ipuçlarını kullanmaz.")]),
  "Arızanın ne olduğu, metindeki belirtilerden çıkarılır.", "Ocak ayı, kapı ve pencere kapalı, ama evde montla oturuyorlar.", "Çalışmayan şey ısıtmadır: heating.",
  uyaran="metin"),
14: R(sec("C", "a cleaner", [("a gardener", "Resimdeki süpürgeyi bahçe işi sanır; işler sınıflarda yapılıyor."), ("a teacher", "'Classrooms' sözcüğüne bakıp görevleri okumaz."), ("a repairman", "Okulda akşam yapılan her işi tamir sanır.")]),
  "İlandaki görevler, aranan mesleği gösterir.", "clean the classrooms, sweep the floors, empty the rubbish bins.", "Bu görevleri temizlik görevlisi yapar: a cleaner.", kurgu="KG15"),
15: N("KG17", "yardım isteyen baba", "Astronot tanımı cevabı şıklardaki 'an' ekiyle ve afişle hemen veriyordu",
  "It is Saturday morning in Yusuf's home. Complete the conversation.\n\nMum: \"Your dad is washing the car, but he's very tired.\"\nYusuf: \"Oh, really?\"\nMum: \"Yes. ___\"\nYusuf: \"Of course! I'll bring a bucket and help him.\"\n\n**Which sentence completes the conversation?**",
  sec("D", "Can you lend your father a hand?", [("Can you make yourself at home?", "Konuğa söylenen sözü yardım isteği sanır."), ("Can you keep it a secret?", "Yusuf'un yardım teklif eden cevabına bakmaz."), ("Can you lend your father the car?", "'Lend' sözcüğünü yalnız 'ödünç vermek' diye bilir.")]),
  "'Lend somebody a hand' birine yardım etmek demektir.", "Yusuf 'Of course! I'll bring a bucket and help him' diyor.", "Bu cevaptan önce yardım isteyen D cümlesi gelir.",
  uyaran="metin"),
16: R({"A": "Garajı da insanların yaşadığı yerler arasında sayar.", "B": "I'deki 'all of them' ifadesini garaj için sınamaz.", "D": "Beş sözcüğü tek tek denemeden üç cümleyi de onaylar."},
  "'All' içeren bir cümle, tek bir uymayan örnekle yanlış olur.", "flat, cottage, igloo, tent içinde yaşanır; garage arabalar içindir. İglo kardan yapılır.", "I yanlış; II ve III doğrudur.", kurgu="KG10"),
17: N("KG7", "evin bölümleri", "'Wooden house' resmi üç birimde yineleniyordu; öteki şıklar resimle ilgisizdi",
  "Defne is learning words for the outside of a house. She looks at the picture and makes four cards. One card is wrong.\n\n**Which card is WRONG?**",
  sec("C", "The entrance is on the roof.", [("The roof is red.", "Roof sözcüğünü duvar sanıp rengini yanlış bulur."), ("There is a chimney on the roof.", "Chimney sözcüğünü tanımaz, bu yüzden kartı yanlış sayar."), ("The walls are lighter than the roof.", "Duvar ile çatının renklerini karşılaştırırken yönü karıştırır.")]),
  "Her kart, resimde ilgili bölüm bulunarak sınanır.", "Resimde çatı kırmızı ve bacalı, duvarlar açık renk; giriş kapısı aşağıda.", "Giriş çatıda değil zemindedir; yanlış kart C'dir.",
  uyaran="gorsel", gorsel_islev="Evin bölümleri ve renkleri resimden okunur.",
  g=lambda y: F.paneller(y, [lambda x, yy, w, h: F.K.ikon("mustakil_ev")(x + w / 2, yy + h / 2, h * 1.4)], sutun=1, H=460)),
18: R(sec("A", "mechanic", [("driver", "Arabayı görünce kullananı düşünür; metinde 'fixes' yazıyor."), ("engineer", "Arabayı tasarlayan kişiyle tamir edeni karıştırır."), ("shop assistant", "Garajı araba satılan yer sanır.")]),
  "Meslek adı, kişinin yaptığı eylemden bulunur.", "'Ali's dad fixes cars … in his garage.'", "Araba tamir eden kişi mechanic'tir.", kurgu="KG15"),
19: R(sec("B", "shop assistant", [("customer", "Dükkânda bulunan kişiyi seçer; müşteri orada çalışmaz."), ("waiter", "Müşteriye hizmet edeni düşünür; garson restoranda çalışır."), ("farmer", "Satılan sebzeyi yetiştireni seçer; iş yeri tarladır.")]),
  "Tabloda her satır, bir iş yeri ile orada çalışan mesleği eşler.", "hospital – nurse, school – teacher, shop – ?", "Dükkânda çalışan kişi shop assistant'tır.", kurgu="KG14"),
20: R(sec("A", "chef", [("cooker", "'-er' ekine bakıp kişi sanır; cooker ocak demektir."), ("waiter", "Otelde yemek getiren kişiyle yemek yapanı karıştırır."), ("baker", "Mutfakta çalışan her kişiyi fırıncı sanır; metinde çorba ve makarna var.")]),
  "Eş anlamlı sözcük, cümlede yerine konduğunda anlam değişmez.", "'He makes soup and pasta for the guests.'", "Cook yerine 'chef' gelebilir; cooker ise bir araçtır.", kurgu="KG2"),
}
O = {
1: P("KG7", [
  ("Write the job of each person from left to right.", "doctor, farmer, shop assistant (shopkeeper), cleaner", 4, (1, "Doğru yazılan her meslek 1 puandır; sıra karışıksa yalnız yerinde olanlar sayılır.")),
  ("Write where the first and the second person work.", "The doctor works in a hospital. The farmer works on a farm.", 2, (1, "Yalnız bir iş yerini doğru yazan cevap 1 puan alır.")),
  ("Explain how you know the job of the last person.", "He is a cleaner because he is holding a mop.", 2, (1, "Mesleği yineleyip resimden ipucu göstermeyen cevap 1 puan alır."))]),
2: P("KG8", [
  ("Write the name of each home from left to right.", "block of flats, detached house, wooden house", 3, (1, "Doğru yazılan her ad 1 puandır.")),
  ("Write which home you want to live in and give a reason.", "I want to live in the detached house because I can play in the garden.", 3, (1, "Yalnız evi seçip neden yazmayan cevap 1 puan alır.")),
  ("Write one problem that you can have in the home you chose.", "The school can be far from the house.", 2, (1, "Seçtiği evle ilişkisi anlaşılmayan sorun 1 puan alır."))]),
3: P("KG14", [
  ("Write the job: \"This person flies planes.\"", "pilot", 1, None),
  ("Write the job: \"This person looks after your teeth.\"", "dentist", 1, None),
  ("Write a definition for \"journalist\" in the same way.", "This person writes news for a newspaper.", 3, (1, "Yalnız iş yerini ya da tek sözcük yazan cevap 1 puan alır.")),
  ("Kerem's definition for \"nurse\" is \"This person works in a hospital.\" Explain why this is not enough.", "Because doctors and cleaners work in hospitals too.", 3, (1, "\"Kısa\" deyip başka mesleklere de uyduğunu belirtmeyen cevap 1 puan alır."))]),
4: P("KG8", [
  ("Write two family members' jobs and workplaces.", "My mother is a nurse. She works in a hospital. My uncle is a driver. He works at a bus station.", 4, (2, "Mesleği ve iş yeri doğru yazılan her kişi 2 puandır.")),
  ("Choose one of these jobs and write why it is difficult.", "A nurse's job is difficult because she sometimes works at night.", 3, (1, "Zorluğu söyleyip işle ilgili neden yazmayan cevap 1 puan alır."))]),
5: Y("KG15", "yeni eve eşya yerleştirme", "Meslek-yer tablosu test T3, T19 ve ENG.6.4 Dinleme'de de vardı",
  "Ali's family is moving today, and the workers don't know where to put the boxes. Ali looks at the list on the wall.",
  [("Write the right room for the boxes 1, 2 and 3.", "1: kitchen, 2: bathroom, 3: bedroom", 3, (1, "Doğru yazılan her oda 1 puandır.")),
   ("Write one more thing for box 3.", "a carpet (a curtain, a mirror, a lamp)", 1, None),
   ("There is a mirror in box 4, but there is no room name on it. Write two rooms for the mirror and give a reason for one of them.", "The bathroom or the entrance. We look in the mirror before we go out.", 4, (2, "İki uygun oda yazıp neden vermeyen cevap 2 puan alır."))],
  uyaran="tablo", gorsel_islev="Kutuların içindekiler yalnız listededir.",
  g=lambda y: F.tablo(y, "Moving Day - Boxes", ["Box", "What is in it?", "Room"], [["1", "chopping board, plates, spoons", "?"], ["2", "towels, soap, toothbrushes", "?"], ["3", "pillows, blankets", "?"], ["4", "a mirror", "?"]], boy=34, ilk_gen=70)),
}
T[3]["istem"] = "Three separate panels side by side, with no people in them. Panel 1: a restaurant kitchen with a big cooker, pots and a pizza on a counter. Panel 2: a library with tall bookshelves and a desk with a pile of books. Panel 3: an animal clinic with an examination table, a cat and a dog sitting on the floor. Leave an empty strip under each panel for a label."
T[20]["istem"] = "A hotel kitchen. One man aged about 40 with a moustache, in a white chef's jacket and hat, stands behind a counter and puts pasta on a plate. A bowl of soup stands flat on the counter next to a big cooker with two pots. No waiter, no guests, nothing floating in the air."
O[2]["istem"] = "Three separate panels side by side, each showing one home standing firmly on the ground. Panel 1: a five-floor block of flats in a city street. Panel 2: a detached house with a red roof and a small garden. Panel 3: a two-floor wooden house at the edge of a forest. No people. Leave an empty strip under each panel for a number."
