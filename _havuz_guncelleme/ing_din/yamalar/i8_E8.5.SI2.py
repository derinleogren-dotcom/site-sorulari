# İngilizce 8 · E8.5.SI2
def N(kg, alan, neden, kok, harf, dogru, c, ilke, veri, sonuc, **k):
    return dict(karar="yenile", kurgu=kg, baglam_alani=alan, neden=neden, kok=kok, **sec(harf, dogru, c), ilke=ilke, veri=veri, sonuc=sonuc, **({"gorsel": None} if "g" not in k else {}), **k)
def X(ilke, veri, sonuc, cd=None, **k):
    d = dict(karar="onar", ilke=ilke, veri=veri, sonuc=sonuc, **k)
    if cd: d["celdiriciler"] = cd
    return d
BT = []; BO = []
T = {
1: X("Yanıt hem güvenlik sorusuna uymalı hem de 'Good advice!' tepkisini açıklamalıdır.", "'What's the best way to stay safe online?' … 'Good advice! Thanks.'", "Güvenli olan öneri, şifreyi kimseyle paylaşmamaktır.",
  **sec("C", "Never share your password with anyone.", [("Use the same easy password for every account.", "Öneri biçimindedir ama hesapları tehlikeye atar."), ("I opened my first account two years ago.", "Kendi deneyimini anlatır, öneri vermez."), ("Add everyone who sends you a message.", "Arkadaş edinmeyi güvenli kalmakla karıştırır.")])),
2: X("İyi bir yanıt soruya karşılık verir ve nedenini açıklar.", "'Is it safe to download games from any website?'", "Virüs tehlikesini söyleyen yanıt D'dir.",
  **sec("D", "No, it isn't. Some websites have viruses.", [("Yes, it is. All the games online are free.", "Ücretsiz olmayı güvenli olmak sanır."), ("No, it isn't. Games are bad for his eyes.", "Doğru başlar ama nedeni site güvenliğiyle ilgili değildir."), ("Yes, it is. I play games every weekend.", "Kendi alışkanlığını güvenlik kanıtı gibi sunar.")]),
  istem="A two-panel illustration of a phone call, divided by a thin vertical line. Left panel: a girl aged 13 with a long black braid and a purple cardigan stands in a living room holding a phone; behind her a small boy aged 6 sits on a carpet with a tablet. Right panel: a boy aged 14 with glasses and a red checked shirt sits at a workbench with an open computer case and small screwdrivers, talking on the phone. Leave the top third of each panel plain and empty for a speech bubble. No writing anywhere."),
3: X("Dezavantaj, internetin olumsuz etkisini bildirir.", "'Spend too much time online and don't sleep enough.'", "Olumsuz etkiyi anlatan cümle A'dır.",
  **sec("A", "Some people spend too much time online and don't sleep enough.", [("Some people don't have to wait in a queue because they pay online.", "'Don't have to' olumsuz göründüğü için dezavantaj sanır."), ("Students who can't come to school don't miss their lessons.", "'Can't' ve 'miss' sözcüklerine takılır; cümle bir yararı anlatıyor."), ("People don't lose their old friends when they move to another city.", "'Lose' sözcüğüne takılır, 'don't' ile olumlu olduğunu görmez.")])),
4: X("Sorulan grubun (8. sınıf) sütunu okunur.", "5: %20, 6: %35, 7: %50, 8: %70.", "8. sınıfların yüzde 70'inin hesabı vardır.",
  dict(A="Yanındaki 7. sınıf sütununu okur.", C="Sütunları karıştırıp 6. sınıfın değerini söyler.", D="Grafiği ters yönden okuyup ilk sütunu 8. sınıf sanır.")),
5: N("KG6", "eksik bilgili etkinlik notu", "etiketsiz simgeli tik/çarpı tablosu",
  "Elif and Emre are going to join an online talk. Elif wrote some notes about it, but one piece of information is missing. She phones Emre.\n\n**Which question does Elif need to ask Emre?**",
  "D", "What time does the talk start?", [("Which day is the talk on?", "Gün satırının dolu olduğunu (Friday) görmez."), ("Who is going to give the talk?", "Konuşmacının adının yazılı olduğunu atlar."), ("Where can I find the link?", "Bağlantının okul sitesinde olduğunu okumaz.")],
  "Sorulacak soru, notlarda boş kalan bilgiyi istemelidir.", "Konu, konuşmacı, gün ve bağlantı yazılı; saat boş.", "Elif saati sormalıdır.",
  uyaran="tablo", gorsel_islev="Hangi bilginin eksik olduğu yalnız notlardadır.",
  g=lambda y: K8.tablo(y, "Online talk · Elif's notes", ["", ""], [["Topic", "Safe passwords"], ["Speaker", "Mrs. Tan, an engineer"], ["Day", "Friday"], ["Time", "?"], ["Link", "on the school website"]], ilk_gen=0.3, renk="sari", H=800)),
6: X("Her öneri, uygulanırsa ne olacağı düşünülerek değerlendirilir.", "I: güçlü şifre; II: yabancının bağlantısına tıklamak; III: yetişkine haber vermek.", "Güvenli öneriler I ve III'tür.",
  **sec("C", "I and III", [("I and II", "I'i bulur, yabancının bağlantısının zararlı olabileceğini düşünmez."), ("II and III", "'Stranger' geçen iki öneriyi de güvenlik önerisi sanır."), ("I, II and III", "Üç öneriyi de güvenlik başlığı altında olduğu için doğru sayar.")])),
7: X("Verilen bilginin türü, cümledeki tarihten ve olaydan anlaşılır.", "'The first website was made in 1991.'", "Ece ilk sitenin yapıldığı yılı söylüyor.",
  **sec("B", "The year the first website was made", [("The name of the first website", "'First website' ifadesini bulur; sitenin adı söylenmiyor."), ("The person who made the first website", "'Was made' ifadesini görüp yapan kişiyi bulduğunu sanır."), ("The number of websites in 1991", "1991 ile 'more than a billion' bilgisini birleştirir.")])),
8: N("KG9", "site adresi uzantıları", "afişteki bilgiler O1 ile aynıydı",
  "Kerem and Defne are doing homework about e-scooters. They have a table about the endings of web addresses.\nKerem: I need the government's rules about e-scooters. Which page should I open first?\n\n**What is Defne's best answer, according to the table?**",
  "A", "Open www.cityroads.gov because it belongs to a government office.", [("Open www.e-scooter.com because it belongs to a government office.", "Konu adını gören ilk adresi seçer; '.com' şirketler içindir."), ("Open www.scooterclub.org because clubs write the rules in a country.", "Kulüp kurallarını devletin kurallarıyla karıştırır."), ("Open www.roadschool.edu because universities make the road rules.", "Bilgi veren kurum ile kural koyan kurumu karıştırır.")],
  "Aranan bilginin sahibi, adresin uzantısıyla eşleştirilir.", "Aranan: 'the government's rules'; tablo: .gov → government offices.", "Önce .gov uzantılı sayfa açılmalıdır.",
  uyaran="tablo", gorsel_islev="Uzantıların anlamı yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "What does the ending tell you?", ["Ending", "Who uses it?"], [[".com", "shops and companies"], [".edu", "universities"], [".gov", "government offices"], [".org", "clubs and organisations"]], ilk_gen=0.32, renk="yesil", H=780)),
9: X("Kibar katılmama, yumuşatıcı bir girişten sonra kendi görüşünü söylemektir.", "'I'm not sure about that. I think real friends are more important.'", "Hem kibar hem karşıt görüş bildiren yanıt C'dir.",
  **sec("C", "I'm not sure about that. I think real friends are more important.", [("You're right. I think online friends are very important, too.", "Kibardır ama Kerem'e katılıyor."), ("That's nonsense! You don't know anything about real friends.", "Katılmıyor ama kaba bir dil kullanıyor."), ("I'm not sure. How many online friends do you have, Kerem?", "Yumuşak başlar ama karşı görüş bildirmeden soru sorar.")])),
10: X("Eksik soru, ardından gelen yanıttaki bilgi türüyle bulunur.", "'It's a science website. You can watch videos about planets.'", "Sitenin türünü soran soru B'dir.",
  **sec("B", "What kind of website is it?", [("How did you find the website?", "'I found' ifadesine takılır; yanıt nasıl bulduğunu söylemiyor."), ("How often do you visit it?", "Site hakkında bir soru seçer; yanıtta sıklık yok."), ("Who told you about it?", "Kişi sorar; yanıtta bir kişiden söz edilmiyor.")])),
11: X("İyi öneri, sorunun nedenini ortadan kaldırır.", "Yorgunluğun nedeni: geceye kadar oyun.", "Oyunu erken bırakıp telefonu uzaklaştırmak nedeni ortadan kaldırır.",
  **sec("D", "You should stop playing an hour before bedtime and put your phone in another room.", [("You should sleep in the afternoon, so you can play your games until late at night.", "Yorgunluğu azaltmaya çalışır, geç yatma alışkanlığını sürdürür."), ("You should play with your friends at night because you won't feel sleepy then.", "Uykunun gelmemesini çözüm sanır; sorun uyumamaktır."), ("You should choose shorter games, and play more of them before you go to bed.", "Oyunun türünü değiştirir, toplam süreyi azaltmaz.")])),
12: N("KG13", "ev interneti paketi", "telefon–bilgisayar–e-okuyucu pastası R1'de de aynı",
  "Defne's family is moving to a new house. Her mother asks her:\nMother: There are five of us, and we all need the Internet. Which package is the cheapest one for us?\n\n**What does Defne answer, according to the table?**",
  "A", "Family. It's 450 TL a month.", [("Student. It's 200 TL a month.", "Yalnız en düşük fiyatı arar, bir kişilik olduğunu görmez."), ("Basic. It's 300 TL a month.", "İki kişilik paketin beş kişiye yeteceğini sanır."), ("Super. It's 600 TL a month.", "Beş kişiye yeten bir paket bulur, daha ucuzunu aramaz.")],
  "Önce kişi sayısına uyan paketler, sonra aralarında en ucuzu bulunur.", "Beş kişiye uyanlar: Family (450 TL) ve Super (600 TL).", "En ucuz uygun paket Family'dir.",
  uyaran="tablo", gorsel_islev="Paketlerin kişi sayısı ve fiyatı yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "Home Internet packages", ["Package", "For", "A month"], [["Student", "1 person", "200 TL"], ["Basic", "1–2 people", "300 TL"], ["Family", "up to 5 people", "450 TL"], ["Super", "up to 10 people", "600 TL"]], ilk_gen=0.3, renk="mavi", H=780)),
13: X("Görüş cümlesi kişiden kişiye değişen bir düşünceyi bildirir.", "'In my opinion, the Internet makes our lives easier.'", "Görüş bildiren cümle B'dir.",
  **sec("B", "In my opinion, the Internet makes our lives easier.", [("Today, more than five billion people use the Internet.", "Büyük sayıyı abartı sanır; bu denetlenebilir bir bilgidir."), ("My father works for a big Internet company in Ankara.", "'My' sözcüğünü kişisel görüş işareti sanır."), ("The first website was made more than thirty years ago.", "Geçmişle ilgili bir bilgiyi yorum sanır.")])),
14: X("Habere iyi tepki, ilgi gösterir ve konuyla ilgili soru sorar.", "'Did you hear? Our school has a new website!'", "Şaşırıp site hakkında soru soran yanıt C'dir.",
  **sec("C", "Really? What can we do on it?", [("Really? When did you change schools?", "'New' sözcüğünü siteye değil okula bağlar."), ("Great! Shall I tell you the news?", "Haberi verenin karşısındaki kişi olduğunu atlar."), ("Sorry, I don't have a website.", "Okulun sitesini kendi sitesi soruluyormuş gibi anlar.")]),
  istem="A two-panel illustration of a phone call, divided by a thin vertical line. Left panel: a boy aged 13 with short blond-brown hair, a blue raincoat and a backpack stands excitedly at a school gate on a rainy day and speaks on his phone under an umbrella. Right panel: a girl aged 13 with short dark hair and a bandaged ankle sits on a sofa at home, holding a phone with a surprised smile. Leave the top third of each panel plain and empty for a speech bubble. No writing or flags anywhere."),
15: N("KG2", "yıllar sonra bulunan arkadaş", "telefon–kitap–sepet–e-okuyucu resimleri L1 ve L2'de de aynı",
  "In a class discussion about technology, Emre gives an example:\nEmre: My grandfather didn't hear from his friend from the army for forty years. Last week, he typed his name into a search engine. Yesterday, they had tea together!\n\n**Which advantage of the Internet does Emre's example show?**",
  "A", "It helps people to find each other again.", [("It helps old people to learn new jobs.", "'Grandfather' ve yeni bir beceriyi eşler; iş öğrenmekten söz edilmiyor."), ("It helps friends to work in the army.", "'Friend from the army' ifadesini iş arkadaşlığı sanır."), ("It helps people to order food and tea.", "'Had tea' ayrıntısını çevrim içi sipariş sanır.")],
  "Örneğin gösterdiği yarar, olayın sonucundan çıkarılır.", "Kırk yıl haber alamamış, arama motorunda bulmuş, dün buluşmuşlar.", "İnternet insanların birbirini yeniden bulmasını sağlıyor."),
16: N("KG5", "kasabada ücretsiz Wi-Fi", "park–market–sahil–kütüphane resimleri; yanıt metinde söyleniyordu",
  "It is 6 p.m. on Monday. There is no Internet at home, and Ali needs it for his homework.\nAli: Where can I use free Wi-Fi now? I only have my library card with me. I don't have any money or a phone.\n\n**What does Defne answer, according to the table?**",
  "D", "Go to the library. It's open until 8 p.m.", [("Go to the park café. It's near your house.", "Kafenin 17.00'de kapandığını ve içecek almak gerektiğini görmez."), ("Go to the bus station. It's always open.", "Saat koşulunu bulur, telefon numarası istendiğini atlar."), ("Go to the museum. You need only a card.", "Müzenin pazartesi kapalı olduğunu ve bilet istediğini görmez.")],
  "Yer, hem saate hem Ali'nin yanındaki şeye uymalıdır.", "Pazartesi 18.00; yanında yalnız kütüphane kartı var. Kütüphane 20.00'ye kadar açık.", "Ali kütüphaneye gitmelidir.",
  uyaran="tablo", gorsel_islev="Yerlerin saatleri ve koşulları yalnız tablodadır.",
  g=lambda y: K8.tablo(y, "Free Wi-Fi in our town", ["Place", "Open", "You need"], [["Park café", "9 a.m. – 5 p.m.", "a drink"], ["Bus station", "24 hours", "a phone number"], ["Museum", "closed on Mondays", "a ticket"], ["Library", "9 a.m. – 8 p.m.", "a library card"]], ilk_gen=0.28, renk="turuncu", H=780)),
17: X("Takip sorusu, söylenen konuyu derinleştirir ve yeni bilgi ister.", "Zeynep: 'I use a free app to learn Spanish.'", "Çalışma süresini soran soru konuyu ilerletir.",
  **sec("C", "How long do you study with it every day?", [("Which language do you learn with the app?", "Zeynep'in zaten söylediği bilgiyi yeniden sorar."), ("How much do you pay for the app a month?", "Uygulamanın ücretsiz olduğu bilgisini atlar."), ("Is it an app or a book for learning Spanish?", "Cümlede açıkça geçen 'app' bilgisini sorar.")])),
18: X("İsteğin türü, kullanılan fiilden anlaşılır.", "'Can you recommend a good website for learning English?'", "Zeynep bir öneri istiyor.",
  **sec("A", "A recommendation", [("An explanation", "Kuzeninin İngilizceyi anlatmasını istediğini sanır."), ("A correction", "'Improve' sözcüğünü yanlışların düzeltilmesi diye anlar."), ("An invitation", "'Can you' ile başlayan her soruyu davet sanır.")]),
  istem="A teenage girl aged 14 with a curly brown ponytail and an orange hoodie sits cross-legged on her bed with a laptop on a cushion and headphones around her neck, talking to the laptop during a video call with a hopeful expression. An English dictionary without readable text and a cat next to her. Evening light through a round window. Leave the upper third of the picture plain and empty for a speech bubble. No writing anywhere."),
19: X("Özet, iki konuşmacının da kabul ettiği düşünceyi verir.", "Yararlı: hızlı bilgi; sorun: yanlış bilgi; çözüm: birden çok siteye bakmak.", "Yararlı ama denetlenmeli diyen özet B'dir.",
  **sec("B", "They agree the Internet is useful for homework, but information should be checked.", [("They agree the Internet is too slow for homework, so they should use one website.", "'Fast' bilgisini ve 'more than one' ifadesini tersine çevirir."), ("They think the Internet has wrong information, so students shouldn't use it at all.", "Can'ın uyarısını bulur, Elif'in olumlu görüşünü atlar."), ("They think all the websites are correct, and students can use them for homework.", "Yararlı olduğunu bulur, yanlış bilgi uyarısını atlar.")])),
20: X("Şüpheli bilgiye iyi yanıt, kaynağı sorgulamaktır.", "'Eating chocolate every day makes you a genius!' bir sitede okunmuş.", "Kaynağı denetlemeyi öneren yanıt D'dir.",
  **sec("D", "Are you sure? Check if the website is reliable.", [("Great news! Share it with all your friends now.", "Bilgiyi denetlemeden yaymayı önerir."), ("It must be true because it's on a website.", "İnternette yazan her şeyi doğru sayar."), ("I don't agree. Chocolate isn't very cheap.", "Karşı çıkar ama bilginin doğruluğunu değil fiyatı tartışır.")])),
}
O = {
1: dict(karar="onar", kurgu="KG8", parts=[
  ("Friend: \"How many people use the Internet, and what do they mostly do?\" Write your answer.", "More than five billion people use it, and they mostly watch videos.", 3, (1, "İki bilgiden yalnız birini yazan cevap 1 puan alır.")),
  ("Write ONE question that you can ask your friend about the other fact on the screen. Write the answer too.", "How long do people spend online? — Six hours a day.", 3, (1, "Yalnız soru yazıp yanıtını eklemeyen cevap 1 puan alır.")),
  ("Your friend says, \"I'm online for two hours a day. Is it a lot?\" Compare it with the fact on the screen.", "No, it isn't. People spend six hours a day online on average, so you spend less time.", 2, (1, "Yalnız \"No\" yazıp altı saatle karşılaştırmayan cevap 1 puan alır."))]),
2: dict(karar="onar", kurgu="KG2", parts=[
  ("Write TWO advantages of the Internet for students.", "We can find information quickly. / We can learn languages for free.", 2, (1, "Yalnız bir yarar yazan cevap 1 puan alır.")),
  ("Write ONE disadvantage and suggest a solution for it.", "Some websites have wrong information. We should check more than one website.", 3, (1, "Olumsuz yönü yazıp çözüm önermeyen cevap 1 puan alır.")),
  ("Write your opinion in ONE sentence with a reason. Use 'In my opinion' or 'I think'.", "In my opinion, the Internet is useful because it saves time.", 2, (1, "Görüş kalıbını kullanıp neden yazmayan cevap 1 puan alır."))]),
3: dict(karar="onar", kurgu="KG15", parts=[
  ("Write TWO sentences that give information from the graph.", "Class 8A spends four hours online. Class 8C spends the least time, only one hour.", 2, (1, "Grafiğe uyan yalnız bir cümle yazan cevap 1 puan alır.")),
  ("Compare 8A and 8D. Use the numbers in the graph.", "8A spends twice as much time online as 8D: four hours and two hours.", 3, (1, "\"8A spends more\" yazıp sayıları kullanmayan cevap 1 puan alır.")),
  ("Write ONE piece of advice for the class that spends the most time online. Give a reason.", "8A should spend less time online because their eyes can hurt.", 2, (1, "Öneri yazıp neden belirtmeyen cevap 1 puan alır."))]),
4: dict(karar="onar", kurgu="KG6", parts=[
  ("Write Zeynep's TWO answers.", "It's a website for learning maths with games. / Yes, it's free. You just need an e-mail address.", 4, (2, "Ali'nin iki sorusundan yalnız birine uygun yanıt yazan cevap 2 puan alır.")),
  ("Write ONE more question that Ali can ask to find out if the website is safe.", "Does it ask for my home address?", 2, (1, "Siteyle ilgili ama güvenlikle ilgisi olmayan bir soru 1 puan alır."))]),
5: dict(karar="onar", kurgu="KG9", parts=[
  ("Write THREE safety tips that Elif can give her little brother.", "Never share your password. / Don't talk to strangers. / Tell Mum or Dad if something is strange.", 3, (1, "Yalnız bir öneri yazan cevap 1 puan alır; iki öneri 2 puandır.")),
  ("Her brother asks \"Why?\" about ONE of the tips. Write the tip and Elif's explanation.", "Don't talk to strangers, because you don't know who they really are.", 3, (1, "Öneriyi yineleyip nedenini açıklamayan cevap 1 puan alır."))]),
}

# ---- Düzeltme turu (kör çözüm kusurları) ----
T[8].update(kok=T[8]["kok"].replace("the endings of web addresses", "the endings of web addresses in Türkiye"),   # .gov ve .edu ABD kurumlarına ayrılmıştır; Türkiye'de .gov.tr, .edu.tr
  **sec("A", "Open www.cityroads.gov.tr because it belongs to a government office.", [
    ("Open www.e-scooter.com.tr because it belongs to a government office.", "Konu adını gören ilk adresi seçer; '.com.tr' şirketler içindir."),
    ("Open www.scooterclub.org.tr because clubs write the rules in a country.", "Kulüp kurallarını devletin kurallarıyla karıştırır."),
    ("Open www.roadschool.edu.tr because universities make the road rules.", "Bilgi veren kurum ile kural koyan kurumu karıştırır.")]),
  veri="Aranan: 'the government's rules'; tablo: .gov.tr → government offices.", sonuc="Önce .gov.tr uzantılı sayfa açılmalıdır.",
  g=lambda y: K8.tablo(y, "What does the ending tell you?", ["Ending", "Who uses it?"], [[".com.tr", "shops and companies"], [".edu.tr", "universities"], [".gov.tr", "government offices"], [".org.tr", "clubs and organisations"]], ilk_gen=0.32, renk="yesil", H=780))
