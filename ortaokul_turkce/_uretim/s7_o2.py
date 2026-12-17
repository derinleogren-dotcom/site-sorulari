"""7 · T.O.7.2 · Okumada strateji ve yöntem seçimlerini yönetebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.2"; MET = "Okumada strateji ve yöntem seçimlerini yönetebilme"
H = "1. Tema · 1-6. hafta · okuma stratejisi ve yöntemi seçme"
ETIKETLI = {}
TARIF = {
 "V01": "Açık rehber sayfası; yukarıdan aşağı kırmızı ok, tek satır sarı vurgulu; yanında eğilmiş Elif.",
 "V02": "İki kare: sınıfta ayakta sesli okuyan Zeynep ve dinleyen arkadaşlar; kütüphanede sessizlik işareti altında sessiz okuyan Zeynep.",
 "V03": "Masada kenarında yıldız ve soru işareti olan açık kitap ve maddeli not kâğıdı; Can.",
 "V04": "Kütüphanede okuyan Defne; çevresinde kişi, ev, saat, soru işareti, dişli, ok kartları; kişi ve saat kartları tikli.",
 "V05": "Sınıfta masada karşılıklı Ali ile Can; Ali sesli okuyor, aralarında açık kitap.",
 "V06": "Masada ayraçlı kitap ve ortada daire, dört dallı kavram haritası; yanında Emre.",
 "V07": "Göz hareketi şeması: üst satırda dört büyük durak ve uzun yaylar; alt satırda on dört küçük durak ve iki geri ok.",
 "V08": "İki kare: aydınlık masada lamba altında dik oturan Elif; karanlık odada yatakta, yanında ekranı açık telefon.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
TR = "Görselde Elif, açık bir rehber sayfasına eğilmiştir. Sayfanın yanında yukarıdan aşağı inen kırmızı bir ok vardır; sayfadaki satırlardan yalnızca biri sarıyla vurgulanmıştır.\n\n"
SS = "Görselde iki kare vardır: 1. karede Zeynep sınıfta ayakta, kitabını tutarak sesli okumakta, arkadaşları onu dinlemektedir. 2. karede Zeynep kütüphanede, duvarda sessizlik işareti (dudakta parmak) bulunan bir ortamda tek başına sessiz okumaktadır.\n\n"
NA = "Görselde Can masasında okumaktadır. Açık kitabın kenar boşluklarında yıldız ve soru işareti gibi küçük işaretler, yanında ise maddeler hâlinde not alınmış bir kâğıt vardır.\n\n"
SK = "Görselde Defne kütüphanede okumaktadır. Çevresinde altı soru kartı vardır: kişi (kim), ev (nerede), saat (ne zaman), soru işareti (ne), dişli (nasıl) ve ok (neden). Kişi ve saat kartlarının yanında tik işareti vardır.\n\n"
EH = "Görselde göz hareketlerini gösteren iki satır vardır. Üstteki satırı okuyan kişinin gözü dört yerde durmuş, duraklar arasında uzun sıçramalar yapmıştır. Alttaki satırı okuyan kişinin gözü on dört yerde durmuş ve iki kez geriye dönmüştür.\n\n"
OR = "Görselde iki kare vardır: 1. karede Elif aydınlık bir odada, masa lambasının altında dik oturarak kitap okumaktadır. 2. karede Elif karanlık bir odada yatağa uzanmış, kitabı yüzüne çok yakın tutmaktadır; yanında ekranı açık bir telefon durmaktadır.\n\n"
KH = "Görselde Emre masasında oturmaktadır. Masada ayraçla işaretlenmiş açık bir kitap ve ortada bir daireden dört yöne dallanan bir kavram haritası vardır.\n\n"
S = []
S.append(Q("K", ["görselli", "tarama"], "resim", R + TR + "<b>Elif'in kullandığı okuma tekniği ve bu tekniği seçme amacı hangisidir?</b>",
  ["Tarama; belirli bir bilgiyi hızlıca bulmak", "Ayrıntılı okuma; metnin tamamını anlamak", "Sesli okuma; başkalarına aktarmak", "Eleştirel okuma; metni değerlendirmek"], "A", "Tarama aranan bilgiye hızla ulaşmak için yapılır.", "Aşağı ok ve tek vurgulu satır.", "Doğru cevap A'dır.",
  {"B": "Amaca uymayan teknik: tamamı okunmuyor.", "C": "Amaca uymayan teknik: ses yok.", "D": "Amaca uymayan teknik: değerlendirme yok."}, beceri="teknik tanıma", mantik="K2 tarama", **V("V01")))
S.append(Q("O", ["görselli", "tarama", "bağlam"], "resim", R + TR + "<b>Aşağıdaki durumların hangisinde Elif'in kullandığı teknik en uygundur?</b>",
  ["Sözlükte \"seyyah\" kelimesinin anlamını bulmak", "Bir romanın duygusal bölümünü anlamak", "Bir şiiri ezberlemek", "Bir hikâyenin ana fikrini çıkarmak"], "A", "Tarama belirli bilgi aramada kullanılır.", "Sözlükte tek kelime aranır.", "Doğru cevap A'dır.",
  {"B": "Amaca uymayan teknik: ayrıntılı okuma gerekir.", "C": "Amaca uymayan teknik: tekrarlı okuma gerekir.", "D": "Amaca uymayan teknik: bütünü okumak gerekir."}, beceri="durum-teknik", mantik="K6 durum", baglam=True, **V("V01")))
S.append(Q("Z", ["görselli", "sesli-sessiz"], "resim", R + SS + "<b>Zeynep'in iki karedeki yöntem seçimleriyle ilgili en doğru yargı hangisidir?</b>",
  ["Okuma yöntemini ortama ve amaca göre değiştirmiştir.", "İki ortamda da aynı yöntemi kullanmıştır.", "Kütüphanede sesli okuması daha uygun olurdu.", "Sınıfta sessiz okuması daha uygun olurdu."], "A", "Yöntem ortama ve amaca göre seçilir.", "Sınıfta paylaşım için sesli, kütüphanede sessiz.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: yöntemler farklıdır.", "C": "Ters ilişki: kütüphane sessiz ortamdır.", "D": "Ters ilişki: arkadaşları dinliyor."}, beceri="yöntem karşılaştırma", mantik="K5 karşılaştırma", **V("V02")))
S.append(Q("K", ["görselli", "sesli-sessiz", "öncüllü"], "resim", R + SS + "I. 1. karedeki yöntem, metni başkalarıyla paylaşmak için uygundur.\nII. 2. karedeki yöntem, okuma hızını artırmaya elverişlidir.\nIII. 2. karede Zeynep'in okuduğunu arkadaşlarına aktardığı görülmektedir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "A", "Sessiz okuma hızlıdır, sesli okuma paylaşımlıdır.", "2. karede Zeynep yalnızdır.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: Zeynep yalnızdır.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, beceri="öncül değerlendirme", mantik="K1 öncül", sabit_sira=True, **V("V02")))
S.append(Q("O", ["görselli", "not alma"], "resim", R + NA + "<b>Can'ın kullandığı okuma stratejisinin en önemli yararı hangisidir?</b>",
  ["Önemli bilgileri ve anlamadığı yerleri belirleyerek okuduğunu kalıcı hâle getirmek", "Kitabı daha hızlı bitirmek", "Kitabın sayfalarını süslemek", "Okurken müzik dinlemek"], "A", "Not alma ve işaretleme anlamayı derinleştirir.", "Yıldız (önemli), soru işareti (anlaşılmayan), not.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yavaşlatır ama derinleştirir.", "C": "Doğru ama ilgisiz: amaç değildir.", "D": "Doğru ama ilgisiz: görselde yoktur."}, beceri="strateji yararı", mantik="K8 not alma", **V("V03")))
S.append(Q("Z", ["görselli", "not alma", "bağlam"], "resim", R + NA + "<b>Can'ın kitabın kenarına koyduğu soru işaretinin anlamı en olası hangisidir?</b>",
  ["O bölümde anlamadığı ya da araştırması gereken bir yer olduğu", "O bölümün en önemli bilgi olduğu", "O bölümü okumayı bitirdiği", "O bölümü ezberlediği"], "A", "Okurken kullanılan işaretlerin her biri bir anlam taşır.", "Soru işareti belirsizliktir; yıldız önemlidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: yıldızın anlamıdır.", "C": "Doğru ama ilgisiz: dayanaksızdır.", "D": "Doğru ama ilgisiz: dayanaksızdır."}, beceri="işaret yorumlama", mantik="K9 işaret", baglam=True, **V("V03")))
S.append(Q("K", ["görselli", "soru sorma"], "resim", R + SK + "<b>Defne'nin okurken henüz yanıtını bulduğu sorular hangileridir?</b>",
  ["Kim ve ne zaman", "Nerede ve neden", "Ne ve nasıl", "Kim ve nerede"], "A", "Tikli kartlar yanıtlanmış sorulardır.", "Kişi ve saat kartları tiklidir.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: tiksizdir.", "C": "Görsel yanlış okunmuş: tiksizdir.", "D": "Görsel yanlış okunmuş: nerede tiksizdir."}, beceri="kart okuma", mantik="K10 kart", sabit_sira=True, **V("V04")))
S.append(Q("O", ["görselli", "soru sorma", "uzun şıklı"], "resim", R + SK + "<b>Defne'nin kullandığı stratejiye uygun olarak okumaya devam ederken yapması gereken hangisidir?</b>",
  ["Olayın nerede, nasıl, neden yaşandığını ve ne olduğunu metinde arayarak kalan kartları yanıtlamak", "Yanıtladığı kartları bir kenara bırakıp kitabı kapatmak", "Kartlardaki soruları arkadaşlarına sorup okumayı bırakmak", "Kartlara bakmadan yalnızca resimlere göz atmak"], "A", "5N1K stratejisinde bütün sorular yanıtlanmalıdır.", "Dört kart tiksizdir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: dört soru yanıtsız.", "C": "Ters ilişki: okuma bırakılır.", "D": "Ters ilişki: strateji bırakılır."}, beceri="strateji sürdürme", mantik="K11 sürdürme", **V("V04")))
S.append(Q("Z", ["görselli", "eşli okuma"], "resim", R + "Görselde Ali ile Can sınıfta bir masada karşılıklı oturmaktadır. Aralarında açık bir kitap vardır; Ali sesli okumakta, Can onu dinlemektedir.\n\n<b>Bu yöntemin okuma gelişimine en önemli katkısı hangisidir?</b>",
  ["Okurların birbirinin okuyuşunu dinleyip akıcılık ve anlama konusunda birbirine destek olması", "Okumanın tek başına yapılmasını sağlaması", "Kitabın daha az sayfasının okunması", "Okurken resim çizilmesi"], "A", "Eşli okuma iş birliğine dayalı bir yöntemdir.", "Biri okur, diğeri dinler ve izler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: iki kişiyle yapılır.", "C": "Doğru ama ilgisiz: amaç değildir.", "D": "Doğru ama ilgisiz: görselde yoktur."}, beceri="yöntem katkısı", mantik="K13 eşli", **V("V05")))
S.append(Q("K", ["görselli", "kavram haritası"], "resim", R + KH + "<b>Emre'nin okurken kavram haritası çizmesi hangi okuma amacına en uygundur?</b>",
  ["Bilgilendirici bir metindeki ana düşünceyi ve bağlı alt bilgileri düzenlemek", "Bir şiirin ahengini hissetmek", "Bir mizah metnini eğlenerek okumak", "Bir tabeladaki yazıyı hızlıca okumak"], "A", "Grafik düzenleyiciler bilgiyi yapılandırır.", "Merkez ve dört dal.", "Doğru cevap A'dır.",
  {"B": "Amaca uymayan teknik: sesli okuma uygundur.", "C": "Amaca uymayan teknik: gerek yoktur.", "D": "Amaca uymayan teknik: tarama uygundur."}, beceri="teknik-amaç", mantik="K7 harita", **V("V06")))
S.append(Q("O", ["görselli", "göz hareketi"], "resim", R + EH + "<b>Şemaya göre iki okur hakkında hangisi söylenebilir?</b>",
  ["Üstteki okur sözcük gruplarını bir bakışta algılayarak akıcı okumakta, alttaki okur heceleyerek ve geri dönerek okumaktadır.", "İki okur da aynı hızda okumaktadır.", "Alttaki okur daha akıcı okumaktadır.", "Üstteki okur sürekli geri dönerek okumaktadır."], "A", "Durak sayısı ve geri dönüş akıcılığı gösterir.", "4 durak - 14 durak ve 2 geri dönüş.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: durak sayıları farklıdır.", "C": "Ters ilişki: üstteki akıcıdır.", "D": "Ters ilişki: geri dönüş alttadır."}, beceri="şema okuma", mantik="K15 şema", **V("V07")))
S.append(Q("Z", ["görselli", "göz hareketi", "bağlam"], "resim", R + EH + "<b>Alttaki satırı okuyan öğrenciye verilecek en uygun öneri hangisidir?</b>",
  ["Gözünü sözcük gruplarına odaklayarak ve geri dönmemeye çalışarak düzenli okuma alıştırmaları yapmak", "Her sözcüğü parmakla tek tek gösterip hecelemeye devam etmek", "Okurken sık sık başa dönerek her satırı iki kez okumak", "Okuma çalışmalarını tamamen bırakmak"], "A", "Akıcılık sözcük grubu algısıyla gelişir.", "Çok durak ve geri dönüş sorundur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorunu sürdürür.", "C": "Ters ilişki: geri dönüşü artırır.", "D": "Ters ilişki: gelişmeyi engeller."}, beceri="öneri", mantik="K16 öneri", **V("V07")))
S.append(Q("K", ["görselli", "ortam"], "resim", R + OR + "<b>İki kare karşılaştırıldığında 2. karedeki okuma ortamının sorunları hangisinde birlikte verilmiştir?</b>",
  ["Yetersiz ışık, kötü oturuş ve dikkat dağıtan telefon", "Lamba, masa ve dik oturuş", "Yalnızca kitabın kalınlığı", "Yalnızca odanın rengi"], "A", "Okuma ortamı ışık, duruş ve dikkat bakımından düzenlenir.", "Karanlık, yatarak, yakın kitap, açık telefon.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 1. karenin olumlu özellikleridir.", "C": "Doğru ama ilgisiz: görselde yoktur.", "D": "Doğru ama ilgisiz: ölçüt değildir."}, beceri="ortam karşılaştırma", mantik="K12 ortam", sabit_sira=True, **V("V08")))
S.append(Q("O", ["görselli", "ortam", "olumsuz"], "resim", R + OR + "<b>1. karedeki ortam için aşağıdakilerden hangisi söylenemez?</b>",
  ["Elif'in dikkatini dağıtacak bildirimler açıktır.", "Kitap yeterince aydınlatılmıştır.", "Elif dik bir oturuşla okumaktadır.", "Okuma için masa kullanılmaktadır."], "A", "1. karede telefon görünmez/kapalıdır.", "Lamba, masa, dik oturuş.", "Doğru cevap A'dır.",
  {"B": "Görsel yanlış okunmuş: doğrudur.", "C": "Görsel yanlış okunmuş: doğrudur.", "D": "Görsel yanlış okunmuş: doğrudur."}, beceri="olumsuz yargı", mantik="K4 olumsuz", **V("V08")))
T1 = "Merve, bir bilim dergisindeki uzun bir makaleyi okumadan önce başlığa, ara başlıklara, resim altı yazılarına ve kalın yazılmış sözcüklere göz atmış; böylece makalenin neyi anlattığı hakkında bir fikir edinmiştir."
S.append(Q("Z", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Merve'nin kullandığı okuma stratejisi hangisidir?</b>",
  ["Ön inceleme (gözden geçirme)", "Sesli okuma", "Eşli okuma", "Tekrarlı okuma"], "A", "Okumadan önce metnin genel yapısına bakmak ön incelemedir.", "Başlık, ara başlık, resim altı.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ses yoktur.", "C": "Karıştırılan kavram: tek başınadır.", "D": "Karıştırılan kavram: henüz okunmamıştır."}, beceri="strateji tanıma", mantik="K17 ön inceleme", sabit_sira=True, baglam=True))
T2 = "Okuma stratejileri, bir ustanın alet çantasındaki araçlar gibidir. Usta, vidayı çekiçle çakmaya çalışmaz; her işe uygun aleti seçer. İyi okur da metnin türüne ve okuma amacına göre stratejisini belirler."
S.append(Q("K", ["metin", "ana fikir"], "metin", T2 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Okuma stratejisi metnin türüne ve okuma amacına göre seçilmelidir.", "Ustalar her işi çekiçle yapar.", "Bütün metinler aynı stratejiyle okunmalıdır.", "Alet çantası okumada kullanılır."], "A", "Benzetme ana fikre hizmet eder.", "'Her işe uygun alet.'", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: metne aykırıdır.", "C": "Ters ilişki: metne aykırıdır.", "D": "Doğru ama ilgisiz: benzetmenin gerçek anlamıdır."}, beceri="ana fikir", mantik="K18 ana fikir"))
T3 = "(I) Sınavdan önce ders kitabındaki özet bölümlerini hızlıca gözden geçirdim. (II) Okuduğum romanın en heyecanlı bölümünü kardeşime sesli okudum. (III) Telefon rehberinde bir numarayı bulmak için bütün sayfaları baştan sona dikkatle okudum. (IV) Anlamadığım bir şiiri birkaç kez tekrar okudum."
S.append(Q("O", ["metin", "öncüllü"], "metin", T3 + "\n\n<b>Numaralanmış cümlelerin hangisinde amaca uygun olmayan bir okuma yöntemi seçilmiştir?</b>",
  ["III", "I", "II", "IV"], "A", "Belirli bilgi arayışında tarama yapılır.", "Rehberi baştan sona okumak gereksizdir.", "Doğru cevap A'dır.",
  {"B": "Amaca uygun: tekrar için gözden geçirme.", "C": "Amaca uygun: paylaşım için sesli okuma.", "D": "Amaca uygun: anlamak için tekrarlı okuma."}, beceri="uygunsuz yöntem", mantik="K19 uygunsuz"))
T4 = "Ece, \"Kuvayımilliye\" konulu bir bilgilendirici metni okuyacak ve ertesi gün sınıfta özetini anlatacaktır."
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", T4 + "\n\n<b>Ece'nin okuma stratejilerini en doğru biçimde yönettiği seçenek hangisidir?</b>",
  ["Önce başlık ve ara başlıklara göz atmak, sonra ayrıntılı okuyup önemli yerleri işaretlemek, ardından ana düşünceleri kavram haritasıyla düzenlemek", "Metni hiç okumadan yalnızca başlığa bakıp özet hazırlamak", "Metnin yalnızca ilk paragrafını okuyup kalanını tahmin etmek", "Metni hızla tarayıp hiçbir not almadan sınıfta anlatmaya çalışmak"], "A", "Amaca göre stratejiler birlikte ve sırayla kullanılır.", "Ön inceleme, ayrıntılı okuma, işaretleme, harita.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: okuma yoktur.", "C": "Eksik adım: metin bütün okunmamıştır.", "D": "Amaca uymayan teknik: özet için ayrıntı gerekir."}, beceri="strateji yönetimi", mantik="K20 yönetim", baglam=True))
T5 = "Bora, okuduğu bir hikâyenin bir paragrafını anlamakta zorlanmıştır."
S.append(Q("K", ["metin", "bağlam"], "metin", T5 + "\n\n<b>Bora'nın bu durumda başvurması en uygun strateji hangisidir?</b>",
  ["Paragrafı yavaşça yeniden okuyup bilmediği kelimelerin anlamlarını bağlamdan ya da sözlükten bulmak", "Paragrafı atlayıp hikâyenin sonuna geçmek", "Kitabı kapatıp başka bir kitaba başlamak", "Paragrafı daha hızlı okumak"], "A", "Anlama sorunu yeniden okuma ve sözcük çalışmasıyla giderilir.", "Tekrar okuma ve sözcük anlamı.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlam kopar.", "C": "Ters ilişki: sorun çözülmez.", "D": "Ters ilişki: anlama daha da zorlaşır."}, beceri="sorun-strateji", mantik="K3 sorun", baglam=True))
S.append(Q("O", ["görselli", "kavram haritası", "bağlam"], "resim", R + KH + "Emre'nin okuduğu bölüm \"Kurtuluş Savaşı'nın cepheleri\" başlığını taşımaktadır.\n\n<b>Haritanın ortasındaki daireye ve dallara yazılması en uygun olan hangisidir?</b>",
  ["Ortaya \"Kurtuluş Savaşı cepheleri\", dallara Doğu, Güney, Batı cepheleri ve savaşın sonuçları", "Ortaya \"Doğu Cephesi\", dallara bütün savaşın tarihleri", "Ortaya kitabın sayfa sayısı, dallara bölüm numaraları", "Ortaya yazarın adı, dallara yazarın diğer kitapları"], "A", "Kavram haritasında merkez ana konu, dallar alt başlıklardır.", "Ana konu ve ona bağlı dört alt başlık.", "Doğru cevap A'dır.",
  {"B": "Dar kapsam: alt başlık merkeze konmuş.", "C": "Doğru ama ilgisiz: içerik değildir.", "D": "Doğru ama ilgisiz: konu dışıdır."}, beceri="harita kurma", mantik="K14 harita kurma", baglam=True, **V("V06")))
O = []
O.append(M("K", "resim", R + SS.strip(),
  [("a", "İki karedeki okuma yöntemlerini adlandırınız ve her birinin uygun olduğu bir durum yazınız.", "1: sesli okuma - sınıfa şiir okumak · 2: sessiz okuma - kütüphanede bilgi edinmek", 6),
   ("b", "Yöntem seçerken dikkate alınan iki ölçüt yazınız.", "Ortam, amaç (ve dinleyici)", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her ölçüt 3.", "Yöntemler adlandırılmamış.", **W("V02")))
O.append(M("O", "resim", R + SK.strip(),
  [("a", "Defne'nin yanıtladığı ve yanıtlamadığı soruları yazınız.", "Yanıtladı: kim, ne zaman · Yanıtlamadı: nerede, ne, nasıl, neden", 6),
   ("b", "Bu stratejiyi hangi tür metinlerde kullanmanın uygun olduğunu nedeniyle yazınız.", "Haber, hikâye gibi olay anlatan metinler; olayın tüm yönlerini kavramak için", 6)],
  "a ve b doğru: 12 puan.", "a 6; b tür 3, neden 3.", "Kartlar okunamamış.", **W("V04")))
O.append(M("O", "resim", R + EH.strip(),
  [("a", "İki okurun göz hareketlerini durak ve geri dönüş sayısıyla karşılaştırınız.", "Üst: 4 durak, geri dönüş yok · Alt: 14 durak, 2 geri dönüş", 6),
   ("b", "Alttaki okura iki öneri yazınız.", "Sözcük grubu okuma; geri dönmeden okuma alıştırması; düzenli okuma", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her öneri 3.", "Şema okunamamış.", **W("V07")))
O.append(M("Z", "resim", R + OR.strip(),
  [("a", "İki ortamı ışık, duruş ve dikkat bakımından karşılaştırınız.", "1: yeterli ışık, dik oturuş, telefon uzak · 2: karanlık, yatarak, telefon açık", 5),
   ("b", "Kendi okuma ortamınızı iyileştirmek için iki karar yazınız.", "Somut iki karar", 6)],
  "a ve b doğru: 11 puan.", "a 5; b her karar 3.", "Karşılaştırma yapılmamış.", **W("V08")))
O.append(M("Z", "metin", "Bir hafta içinde okuyacağınız üç farklı metni düşününüz: bir ders kitabı bölümü, bir roman ve bir gazete haberi. Her metin için hangi okuma strateji ya da yöntemini (tarama, ön inceleme, not alma, soru sorarak okuma, sesli/sessiz okuma, kavram haritası vb.) seçeceğinizi ve nedenini açıklayan bir yazı yazınız. Yazınızın sonunda okurken bir sorunla karşılaştığınızda stratejinizi nasıl değiştireceğinizi belirtiniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç metin için strateji ve gerekçe (her biri 10) 30; strateji değiştirme planı 10; en az 8 cümle 3; düzen ve anlatım 4; yazım-noktalama 6.", "Yazı yazılmamış.",
  puan=53, beklenen="Üç metin türü için gerekçeli strateji seçimi ve sorun karşısında strateji değiştirme planı içeren en az 8 cümlelik yazı.", cevap_mm=120))
bitir(7, K, MET, H, "T7_O2", "Okuma Stratejisi Seçimi", S, O, kok)
