"""6 · T.K.6.25 · Konuşmasında beden dilini ve mekânı etkili kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.25"; MET = "Konuşmasında beden dilini ve mekânı etkili kullanabilme"
H = "2. Tema Millî Kültürümüz · 7-12. hafta · beden dili ve mekân"
ETIKETLI = {"V01": None}
TARIF = {
 "V01": "Dört numaralı kare: 1 dinleyiciye dönük, eli açık kız (tik); 2 sırtı dönük erkek (çarpı); 3 kolları kavuşturmuş, yere bakan erkek (çarpı); 4 haritayı eliyle gösteren kız (tik).",
 "V02": "Kuşbakışı iki sınıf planı: solda konuşmacı (kırmızı daire) köşede, sıralar dağınık ve farklı yönlere dönük; sağda konuşmacı ortada, sıralar yarım daire biçiminde.",
 "V03": "Sahnede ortada, bayrağın önünde dik duran Defne; üstünde ışık; yanlarda kullanılmayan iki kürsü; dinleyiciye doğru göz çizgileri.",
 "V04": "Solda yukarıdan aşağıya dört el kartı: açık avuç, yukarı kalkmış işaret parmağı, iki yana açılmış oklar, göğse konmuş el; sağda karışık sırada dört anlam kartı: ünlem, soru işareti, iki yana oklar, kalp.",
 "V05": "Sütun grafik: sunumda göz teması süresi yüzdesi: Ali %30, Elif %80, Can %55, Defne %70.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
BD = "Görselde dört öğrencinin sunum sırasındaki duruşları numaralandırılmıştır: 1. karede Zeynep dinleyicilere dönük, dik duruyor ve elini açık tutuyor (onay). 2. karede Emre sırtını dinleyicilere dönüp tahtaya doğru konuşuyor (çarpı). 3. karede Can kollarını kavuşturmuş, yere bakıyor (çarpı). 4. karede Elif dinleyicilere dönük, eliyle haritadaki yeri gösteriyor (onay).\n\n"
MK = "Görselde aynı sınıfın kuşbakışı iki yerleşim planı vardır. Soldaki planda konuşmacı (kırmızı daire) köşede durmakta, sıralar dağınık yerleştirilmiş ve bazı öğrenciler konuşmacıya sırtı dönük oturmaktadır. Sağdaki planda konuşmacı tam ortada, perdenin önünde durmakta; sıralar konuşmacıya dönük yarım daire biçiminde dizilmiştir.\n\n"
SH = "Görselde Defne, okul töreninde İstiklal Marşı'nın kabulünü anlatan bir konuşma yapmaktadır. Sahnenin ortasında, bayrağın önünde dik durmaktadır; ışık onun üzerindedir. Sahnenin iki yanındaki kürsüleri kullanmamış, dinleyicilerle arasına engel koymamıştır. Gözleri dinleyicilere yönelmiştir.\n\n"
JS = "Görselde solda yukarıdan aşağıya dört el hareketi kartı vardır: açık avuç, yukarı kalkmış işaret parmağı, iki yana açılan kollar (oklar), göğse konmuş el. Sağda karışık sırada dört anlam kartı vardır: ünlem (önemli), soru işareti (soru sorma), iki yana oklar (genişlik, büyüklük), kalp (samimiyet, içtenlik).\n\n"
G1 = "Grafikte, dört öğrencinin sınıf sunumları sırasında dinleyicilerle göz teması kurdukları sürenin, toplam sunum süresine oranı (yüzde) verilmiştir."
S = []
S.append(Q("K", ["görselli", "beden dili", "sınıflama"], "resim", R + BD + "<b>Onay işaretli karelerdeki öğrencilerin ortak özelliği nedir?</b>",
  ["Dinleyicilere dönük durup beden dillerini konuşmalarını destekleyecek biçimde kullanmaları", "Kollarını kavuşturmaları", "Tahtaya bakarak konuşmaları", "Hiç hareket etmemeleri"], "A", "Etkili beden dili dinleyiciye yönelir ve konuşmayı destekler.", "Zeynep açık el, Elif harita gösterme kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: 3. karenin hatasıdır.", "C": "Karıştırılan kavram: 2. karenin hatasıdır.", "D": "Ters ilişki: el hareketleri vardır."}, beceri="doğru beden dili", mantik="K10 sınıflama", **V("V01")))
S.append(Q("O", ["görselli", "beden dili", "olumsuz"], "resim", R + BD + "<b>3. karedeki Can'ın duruşunun dinleyicilere verdiği mesaj en çok hangisidir?</b>",
  ["Kendine güvenmediği ya da konuşmaya isteksiz olduğu", "Konuşmaya çok istekli olduğu", "Dinleyicilere içtenlikle yaklaştığı", "Önemli bir yeri gösterdiği"], "A", "Kapalı duruş olumsuz mesaj verir.", "Kavuşturulmuş kollar ve yere bakmak kapalılıktır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: isteksizlik görünür.", "C": "Ters ilişki: kapalı duruştur.", "D": "Karıştırılan kavram: 4. karedir."}, beceri="olumsuz beden dili", mantik="K3 olumsuz", **V("V01")))
S.append(Q("Z", ["görselli", "beden dili", "öneri"], "resim", R + BD + "<b>2. karedeki Emre'ye verilebilecek en uygun öneri hangisidir?</b>",
  ["Tahtadaki bilgiyi gösterdikten sonra yüzünü yeniden dinleyicilere dönerek konuşmak", "Sırtını dönmeye devam edip daha yüksek sesle konuşmak", "Gözlerini kapatarak konuşmak", "Konuşmasını tahtaya yazıp bitirmek"], "A", "Konuşmacı dinleyiciyle bağını korur.", "Sırtı dönük konuşmak iletişimi koparır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorun sürer.", "C": "Ters ilişki: göz teması kaybolur.", "D": "Ters ilişki: sözlü konuşma biter."}, beceri="duruşu düzeltme", mantik="K7b öneri", **V("V01")))
S.append(Q("K", ["görselli", "mekân", "karşılaştırma"], "resim", R + MK + "<b>İki plan karşılaştırıldığında sağdaki planın daha etkili olmasının nedeni nedir?</b>",
  ["Bütün dinleyicilerin konuşmacıyı ve perdeyi rahatça görebilmesi, konuşmacının da herkesle göz teması kurabilmesi", "Sıraların daha dağınık olması", "Konuşmacının köşede durması", "Bazı öğrencilerin konuşmacıya sırtı dönük oturması"], "A", "Mekân, görme ve iletişimi kolaylaştıracak biçimde düzenlenir.", "Yarım daire ve ortadaki konuşmacı bunu sağlar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: soldaki planın özelliğidir.", "C": "Karıştırılan kavram: soldaki planın özelliğidir.", "D": "Karıştırılan kavram: soldaki planın sorunudur."}, beceri="mekân karşılaştırması", mantik="K5 karşılaştırma", **V("V02")))
S.append(Q("O", ["görselli", "mekân", "sonuç"], "resim", R + MK + "<b>Soldaki planla yapılan bir sunumda en olası sorun hangisidir?</b>",
  ["Bazı dinleyicilerin konuşmacıyı göremeyip konuşmadan kopması", "Herkesin konuşmacıyı çok iyi görmesi", "Konuşmacının herkesle göz teması kurması", "Sunumun daha kısa sürmesi"], "A", "Yanlış yerleşim iletişimi bozar.", "Sırtı dönük ve dağınık sıralar vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: göremez.", "C": "Ters ilişki: kuramaz.", "D": "Doğru ama ilgisiz: süreyle ilgisizdir."}, beceri="yanlış mekânın sonucu", mantik="K4 sonuç", **V("V02")))
S.append(Q("Z", ["görselli", "sahne", "çıkarım"], "resim", R + SH + "<b>Defne'nin kürsüleri kullanmadan sahnenin ortasında durmasının konuşmasına katkısı en çok nedir?</b>",
  ["Dinleyicilerle arasına engel koymadan, bütün bedeniyle onlara yönelerek etkili bir iletişim kurması", "Notlarını daha rahat okuması", "Dinleyicilerden saklanması", "Konuşmayı kısa tutması"], "A", "Mekân, konuşmacıyı dinleyiciye yakınlaştıracak biçimde kullanılır.", "Kürsü engel olabilir; ortada durmak görünürlüğü artırır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kürsü kullanmamıştır.", "C": "Ters ilişki: görünür durmaktadır.", "D": "Doğru ama ilgisiz: süreyle ilgisizdir."}, beceri="sahne kullanımı", mantik="K6 sahne", **V("V03")))
S.append(Q("K", ["görselli", "sahne", "uygunluk"], "resim", R + SH + "<b>Defne'nin bu konuşmada beden dilini kullanırken dikkat etmesi en uygun olan hangisidir?</b>",
  ["Konunun ciddiyetine uygun olarak dik, saygılı bir duruş ve ölçülü el hareketleri kullanmak", "Sahne boyunca koşarak dolaşmak", "Ellerini sürekli ceplerinde tutmak", "Abartılı ve komik yüz ifadeleri yapmak"], "A", "Beden dili konunun ve ortamın ciddiyetine uygun olmalıdır.", "İstiklal Marşı ciddi ve saygıdeğer bir konudur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dikkati dağıtır.", "C": "Ters ilişki: özensiz görünür.", "D": "Ters ilişki: konuya uymaz."}, beceri="konuya uygun beden dili", mantik="K7 uygunluk", **V("V03")))
S.append(Q("O", ["görselli", "jest", "eşleştirme"], "resim", R + JS + "<b>El hareketleri anlamlarıyla doğru eşleştirildiğinde hangisi elde edilir?</b>",
  ["İşaret parmağı yukarı-önemli, iki yana açılan kollar-genişlik, göğse konan el-samimiyet", "İşaret parmağı yukarı-samimiyet, iki yana açılan kollar-önemli, göğse konan el-genişlik", "İşaret parmağı yukarı-genişlik, iki yana açılan kollar-samimiyet, göğse konan el-önemli", "İşaret parmağı yukarı-önemli, iki yana açılan kollar-samimiyet, göğse konan el-genişlik"], "A", "Jestler anlamla uyumlu kullanılır.", "Yukarı parmak dikkat, açılan kollar büyüklük, göğüsteki el içtenlik anlatır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: hepsi karışmıştır.", "C": "Karıştırılan kavram: hepsi karışmıştır.", "D": "Karıştırılan kavram: iki eşleşme yer değiştirmiştir."}, beceri="jest-anlam", mantik="Tip2 eşleştirme", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["görselli", "jest", "uygulama"], "resim", R + JS + "\"Kurtuluş Savaşı'nda Anadolu'nun dört bir yanından insanlar cepheye koştu.\"\n\n<b>Konuşmacının bu cümlede \"dört bir yanından\" derken kullanması en uygun el hareketi hangisidir?</b>",
  ["İki yana açılan kollar", "Yukarı kalkmış işaret parmağı", "Göğse konmuş el", "Kavuşturulmuş kollar"], "A", "Jest, sözün anlamını desteklemelidir.", "\"Dört bir yan\" genişliği anlatır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: önemi vurgular.", "C": "Karıştırılan kavram: içtenliği anlatır.", "D": "Ters ilişki: kapalı duruştur."}, beceri="söze uygun jest", mantik="K11 jest seçimi", sabit_sira=True, **V("V04")))
S.append(Q("K", ["grafikli", "göz teması", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre göz teması süresi en çok olan öğrenci ile en az olan öğrenci arasındaki fark kaç puandır?</b>",
  ["50", "25", "10", "40"], "A", "En büyük ve en küçük değer çıkarılır.", "80 − 30 = 50", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 55 − 30 alınmıştır.", "C": "İşlem hatası: 80 − 70 alınmıştır.", "D": "İşlem hatası: 70 − 30 alınmıştır."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "göz teması", "öncüllü"], "grafik", G1 + "\n\nI. Elif sunum süresinin büyük bölümünde dinleyicilerle göz teması kurmuştur.\nII. Ali sunum süresinin çoğunda dinleyicilerle göz teması kurmamıştır.\nIII. Can'ın göz teması süresi Defne'ninkinden fazladır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "%80 (I); %30, yani %70 kurmamış (II); 55 < 70 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["grafikli", "göz teması", "öneri"], "grafik", G1 + "\n\n<b>Grafiğe göre Ali'ye verilebilecek en uygun öneri hangisidir?</b>",
  ["Notlarına daha az bakarak konuşma sırasında bakışlarını salondaki farklı dinleyicilere çevirmesi", "Sunum boyunca yalnızca perdeye bakması", "Gözlerini kapatarak konuşması", "Sunumunu daha hızlı bitirmesi"], "A", "Öneri, verideki eksikliğe yönelmelidir.", "Ali'nin göz teması en düşüktür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sorunu artırır.", "C": "Ters ilişki: göz teması kaybolur.", "D": "Doğru ama ilgisiz: süreyle ilgisizdir."}, beceri="veriye dayalı öneri", mantik="K12 grafik", **V("V05")))
S.append(Q("K", ["görselli", "beden dili", "işlev"], "resim", R + BD + "<b>4. karedeki Elif'in haritayı eliyle göstermesinin konuşmaya katkısı nedir?</b>",
  ["Dinleyicilerin dikkatini anlatılan yere yönelterek sözü görsel olarak desteklemesi", "Dinleyicilerin dikkatini dağıtması", "Konuşmanın konusunu değiştirmesi", "Haritayı dinleyicilerden saklaması"], "A", "El hareketleri dikkati yönlendirir.", "Gösterme hareketi dikkati haritaya çeker.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dikkati toplar.", "C": "Ters ilişki: konuyu destekler.", "D": "Ters ilişki: göstermektedir."}, beceri="jestin işlevi", mantik="K2 işlev", **V("V01")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "\"Millî Kültürümüz\" temasında Ebru sanatını tanıtan Melis, konuşmasına sınıfın önünde dik durarak ve dinleyicilere gülümseyerek başlamıştır. Ebru teknesini gösterirken sınıfın ortasına yürümüş, boyaların suya nasıl serpildiğini eliyle canlandırmış, \"İşte bu, ebrunun en önemli anıdır!\" derken işaret parmağını kaldırmıştır. Konuşması boyunca bakışlarını farklı sıralardaki arkadaşlarına çevirmiş ve sonunda hafifçe eğilerek teşekkür etmiştir.\n\n<b>Melis'in beden dilini ve mekânı kullanmasıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Duruş, yüz ifadesi, jest ve göz temasını konuşmasının içeriğine uygun kullanmış; mekânda hareket ederek anlattıklarını görünür kılmış ve konuşmasını saygılı bir hareketle bitirmiştir.", "Konuşması boyunca yere bakmış, kollarını kavuşturmuş ve sınıfın köşesinden hiç ayrılmamıştır.", "Mekânı kullanmamış, yalnızca kürsünün arkasında durup notlarını okumuştur.", "El hareketlerini konuyla ilgisiz biçimde kullanmış ve dinleyicilerle hiç göz teması kurmamıştır."], "A", "Etkili konuşmada beden dili ve mekân içeriği destekler.", "Melis bunların hepsini uygulamıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dik ve açık duruştadır.", "C": "Ters ilişki: sınıfın ortasına yürümüştür.", "D": "Ters ilişki: jestler konuyla uyumludur."}, beceri="beden dili ve mekânı değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Konuşurken yüzümüzdeki ifadeler, el ve kol hareketlerimiz, duruşumuz ve bakışlarımız sözlerimize eşlik eder; bunların hepsine ---- denir.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["beden dili", "söz varlığı", "tonlama", "boğumlama"], "A", "Sözsüz iletişim ögeleri beden dilini oluşturur.", "Yüz, el, duruş ve bakış beden dilidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sözcük birikimidir.", "C": "Karıştırılan kavram: sesin inip çıkmasıdır.", "D": "Karıştırılan kavram: seslerin çıkarılmasıdır."}, beceri="kavram", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "beden dili", "ayırt etme"], "metin", "I. Konuşurken dinleyicilerle göz teması kurmak\nII. Elleri sürekli ceplerde tutmak\nIII. Anlatılan duyguya uygun yüz ifadesi kullanmak\nIV. Önemli bir noktayı vurgularken ölçülü bir el hareketi yapmak\n\n<b>Numaralanmış davranışlardan hangisi etkili beden dili kullanımına aykırıdır?</b>",
  ["II", "I", "III", "IV"], "A", "Etkili beden dili açık ve destekleyicidir.", "Eller cepte özensiz ve kapalı görünür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: etkilidir.", "C": "Ters ilişki: etkilidir.", "D": "Ters ilişki: etkilidir."}, beceri="aykırı davranışı ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "beden dili", "uyum"], "metin", "Kaan, \"Size bu konuyu anlatmaktan büyük mutluluk duyuyorum.\" derken yüzü asık, sesi isteksiz ve gözleri yerdedir.\n\n<b>Kaan'ın konuşmasındaki en önemli sorun hangisidir?</b>",
  ["Söyledikleri ile beden dilinin birbiriyle çelişmesi", "Çok uzun konuşması", "Söz varlığının çok zengin olması", "Konuyu çok iyi bilmesi"], "A", "Beden dili sözle uyumlu olmalıdır.", "Mutluluk sözü asık yüzle çelişir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süre bilgisi yoktur.", "C": "Doğru ama ilgisiz: sorun değildir.", "D": "Doğru ama ilgisiz: sorun değildir."}, beceri="söz-beden uyumu", mantik="K9 uyum"))
S.append(Q("Z", ["metin", "mekân", "durum"], "metin", "Okulun konferans salonunda konuşma yapacak olan Arda, salonun çok büyük olduğunu ve arka sıraların kendisini zor göreceğini fark etmiştir.\n\n<b>Arda'nın mekânı etkili kullanmak için yapması en uygun olan hangisidir?</b>",
  ["Sahnenin önüne yaklaşıp zaman zaman salonun farklı bölümlerine yönelerek konuşmak", "Sahnenin en arkasında, perdenin önünde durmak", "Kürsünün arkasına saklanıp yalnızca notlarına bakmak", "Konuşmasını salonun bir köşesinden yapmak"], "A", "Mekân dinleyiciye ulaşacak biçimde kullanılır.", "Öne çıkıp yönelmek görünürlüğü artırır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: daha da uzaklaşır.", "C": "Ters ilişki: görünürlük azalır.", "D": "Ters ilişki: herkes göremez."}, beceri="büyük mekânda konuşma", mantik="K13 durum", baglam=True))
S.append(Q("K", ["metin", "beden dili", "kültür"], "metin", "Bir öğrenci, sınıfta \"Bayramlarda büyüklerimizin elini öperiz.\" derken eğilip el öpme hareketini canlandırmıştır.\n\n<b>Öğrencinin bu hareketi en çok hangi amaca hizmet eder?</b>",
  ["Anlattığı kültürel geleneği dinleyicilerin gözünde canlandırmak", "Dinleyicileri güldürmek için konu dışı bir hareket yapmak", "Konuşmasını kısaltmak", "Dinleyicilerden saklanmak"], "A", "Beden dili anlatılanı somutlaştırır.", "Gelenek hareketle canlandırılmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: konuyla ilgilidir.", "C": "Doğru ama ilgisiz: süreyle ilgisizdir.", "D": "Ters ilişki: görünürdür."}, beceri="canlandırmanın amacı", mantik="K4b amaç"))
S.append(Q("O", ["metin", "beden dili", "sıralama"], "metin", "I. Konuşmaya başlamadan önce dik durup dinleyicileri gözle selamlamak\nII. Konuşma boyunca jest ve mimikleri içeriğe uygun kullanmak\nIII. Konuşmanın yapılacağı mekânı önceden görüp nerede duracağına karar vermek\nIV. Konuşmayı hafifçe eğilerek teşekkürle bitirmek\n\n<b>Beden dilini ve mekânı etkili kullanan bir konuşmacının adımları doğru sırayla hangisidir?</b>",
  ["III - I - II - IV", "I - III - II - IV", "III - II - I - IV", "IV - III - I - II"], "A", "Mekân önce incelenir, beden dili konuşma boyunca kullanılır.", "Mekân, başlangıç, konuşma, kapanış.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: mekân önceden görülür.", "C": "Karıştırılan kavram: selamlama başta yapılır.", "D": "Ters ilişki: teşekkür sondadır."}, beceri="adım sıralama", mantik="K10b sıralama", sabit_sira=True))
O = []
O.append(M("K", "resim", R + BD.strip(),
  [("a", "Çarpı işaretli karelerdeki beden dili hatalarını yazınız.", "2: sırtını dinleyicilere dönmek · 3: kolları kavuşturup yere bakmak", 6),
   ("b", "Bu hataların her biri için birer düzeltme önerisi yazınız.", "2: yüzünü dinleyicilere dönmeli · 3: kollarını açıp dinleyicilere bakmalı", 6)],
  "a ve b doğru: 12 puan.", "a'da her hata 3; b'de her öneri 3.", "Hatalar belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + MK.strip(),
  [("a", "İki planın farklarını yazınız.", "Sol: konuşmacı köşede, sıralar dağınık, bazıları sırtı dönük · Sağ: konuşmacı ortada, sıralar yarım daire, herkes konuşmacıya dönük", 6),
   ("b", "Sağdaki planın konuşmaya katkısını açıklayınız.", "Herkes konuşmacıyı ve perdeyi görür; konuşmacı herkesle göz teması kurabilir.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Planlar karşılaştırılamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "Göz teması süresi en yüksek ve en düşük öğrencileri yüzdeleriyle yazınız.", "En yüksek: Elif (%80) · En düşük: Ali (%30)", 6),
   ("b", "Göz temasının konuşmaya iki katkısını yazınız.", "Dinleyicinin ilgisini canlı tutar · konuşmacıya güven ve içtenlik katar · dinleyici tepkilerini görmeyi sağlar", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b'de her katkı 3.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + JS.strip(),
  [("a", "Dört el hareketini anlamlarıyla eşleştiriniz.", "Açık avuç: soru/açıklık · yukarı parmak: önemli · iki yana açılan kollar: genişlik · göğse konan el: samimiyet", 5),
   ("b", "Bu jestlerden birini kullanacağınız bir konuşma cümlesi yazınız.", "Örnek: \"Bu sözümü lütfen unutmayın!\" derken işaret parmağını kaldırmak.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Eşleştirme yapılamamış.", **W("V04")))
O.append(M("Z", "metin", "Okulunuzun konferans salonunda \"Geleneksel el sanatlarımız\" konulu bir konuşma yapacağınızı düşününüz. Bu konuşmada beden dilinizi ve mekânı nasıl kullanacağınızı anlatan bir plan yazınız. Planınızda nerede duracağınızı ve neden; duruşunuzu ve göz temasınızı; en az iki jestinizi hangi sözlerle birlikte kullanacağınızı; konuşmayı nasıl başlatıp bitireceğinizi açıklayınız. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Mekân kullanımı ve gerekçe 10; duruş ve göz teması 10; iki jest ve uygun söz (her biri 6) 12; başlangıç ve kapanış 8; konuya uygunluk 5; en az 8 cümle 3; yazım-noktalama 5.", "Plan yazılmamış.",
  puan=53, beklenen="Mekân, duruş, göz teması, en az iki jest ve başlangıç-kapanışı içeren en az 8 cümlelik beden dili ve mekân planı.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K25", "Beden Dili ve Mekân", S, O, kok)
