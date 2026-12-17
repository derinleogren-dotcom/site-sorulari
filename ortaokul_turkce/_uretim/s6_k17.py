"""6 · T.K.6.17 · Sözlü olarak tartışmaya katılabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.17"; MET = "Sözlü olarak tartışmaya katılabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · tartışmaya katılma"
ETIKETLI = {"V03": None}
TARIF = {
 "V01": "Sınıfta karşılıklı iki grup masası (solda iki öğrenci, sağda iki öğrenci); ortada kürsüde öğretmen, yanında kum saati.",
 "V02": "Altı kare: üst sıra söz isteyen el (tik), aynı anda konuşan iki kişi (çarpı), dinleyip not alan (tik); alt sıra parmakla gösteren (çarpı), grafik gösteren (tik), kum saati bitmiş ama konuşan (çarpı).",
 "V03": "İki numaralı panel: 1'de Ali'nin balonunda iglo ve yükselen termometre; 2'de Elif'in balonunda iglo, güneş ve eriyen su damlaları.",
 "V04": "Altı satırlı çizelge, mikrofon simgeleri: Ali 4, Zeynep 3, Can 6 ve 3 kırmızı çarpı, Elif 1, Emre 0, Defne 2.",
 "V05": "Daire grafik: 28 öğrencinin görüşü: kutupta yaşamak zor ama mümkün 12, ovada yaşamak daha kolay 10, her yerin kendine göre zorluğu var 6.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
DZ = "Görselde \"Kutupta mı yaşamak daha zordur, ovada mı?\" konulu bir sınıf tartışması vardır. Solda Ali ile Zeynep'in, sağda Can ile Elif'in oturduğu iki masa karşılıklı durmaktadır. Ortadaki kürsüde tartışmayı yöneten öğretmen vardır; yanında bir kum saati bulunur.\n\n"
KU = "Görselde tartışma kurallarını gösteren altı karelik bir afiş vardır. Üst sırada soldan sağa: söz almak için el kaldıran öğrenci (onay), aynı anda bağıran iki öğrenci (çarpı), karşısındakini dinleyip not alan öğrenci (onay). Alt sırada soldan sağa: arkadaşını parmakla gösterip suçlayan öğrenci (çarpı), elinde grafik gösteren öğrenci (onay), kum saati bittiği hâlde konuşmaya devam eden öğrenci (çarpı).\n\n"
GK = "Görselde tartışmadan iki an verilmiştir. 1. panelde Ali'nin konuşma balonunda bir iglo ve yükselen bir termometre vardır: \"İglonun içi dışarıdan çok daha sıcaktır.\" 2. panelde Elif'in balonunda bir iglo, güneş ve eriyen su damlaları vardır: \"Ama yazın güneş açınca iglolar erir.\"\n\n"
CZ = "Görselde tartışma boyunca öğrencilerin söz alma sayıları mikrofon simgeleriyle gösterilmiştir. Yukarıdan aşağıya: Ali 4, Zeynep 3, Can 6, Elif 1, Emre 0, Defne 2 kez söz almıştır. Can'ın satırında ayrıca arkadaşlarının sözünü kestiğini gösteren 3 kırmızı çarpı işareti vardır.\n\n"
G1 = "Daire grafikte, tartışmanın sonunda 28 öğrencinin vardığı görüşler verilmiştir."
S = []
S.append(Q("K", ["görselli", "tartışma düzeni", "rol"], "resim", R + DZ + "<b>Kürsüdeki öğretmenin tartışmadaki görevi en çok hangisidir?</b>",
  ["Söz sırasını ve süreyi düzenleyerek tartışmanın kurallara uygun yürümesini sağlamak", "Gruplardan birini desteklemek", "Tartışmanın konusunu tartışma sırasında değiştirmek", "Yalnızca kendi görüşünü anlatmak"], "A", "Tartışmayı yöneten kişi tarafsızdır ve düzeni sağlar.", "Kum saati süreyi, kürsü yönetimi gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: tarafsız olmalıdır.", "C": "Ters ilişki: konu bellidir.", "D": "Ters ilişki: görevi yönetmektir."}, beceri="yöneticinin rolü", mantik="K2 rol", **V("V01")))
S.append(Q("O", ["görselli", "tartışma düzeni", "çıkarım"], "resim", R + DZ + "<b>Masaların karşılıklı yerleştirilmesi tartışmayla ilgili neyi gösterir?</b>",
  ["Tartışmada farklı görüşleri savunan grupların olduğunu", "Herkesin aynı görüşte olduğunu", "Tartışmanın yazılı yapılacağını", "Öğrencilerin yalnızca dinleyici olduğunu"], "A", "Tartışma farklı görüşlerin karşılaştırılmasıdır.", "Karşılıklı masalar iki görüşü temsil eder.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: iki grup vardır.", "C": "Karıştırılan kavram: sözlü tartışmadır.", "D": "Ters ilişki: konuşmacıdırlar."}, beceri="düzeni yorumlama", mantik="K4 çıkarım", **V("V01")))
S.append(Q("Z", ["görselli", "kurallar", "sınıflama"], "resim", R + KU + "<b>Afişte onay işaretli kurallar hangileridir?</b>",
  ["Söz almak için el kaldırmak, karşısındakini dinleyip not almak, kanıt göstermek", "Aynı anda konuşmak, parmakla suçlamak, süreyi aşmak", "Söz almak için el kaldırmak, parmakla suçlamak, kanıt göstermek", "Dinleyip not almak, aynı anda konuşmak, süreyi aşmak"], "A", "Doğru ve yanlış tartışma davranışları ayrılır.", "Onaylı kareler el kaldırma, dinleme ve kanıttır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: çarpılı olanlardır.", "C": "Karıştırılan kavram: suçlamak çarpılıdır.", "D": "Karıştırılan kavram: iki öge çarpılıdır."}, beceri="kuralları sınıflama", mantik="K10 sınıflama", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "kurallar", "olumsuz"], "resim", R + KU + "<b>Alt sıranın en solundaki karede gösterilen davranışın tartışmaya zararı nedir?</b>",
  ["Görüşler yerine kişileri hedef alarak tartışmayı kırıcı bir kavgaya dönüştürmesi", "Tartışmanın daha kısa sürmesi", "Kanıtların daha anlaşılır olması", "Söz sırasının düzenli ilerlemesi"], "A", "Tartışmada fikirler eleştirilir, kişiler değil.", "Parmakla suçlamak kişiyi hedef alır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: süreyle ilgisizdir.", "C": "Ters ilişki: kanıtla ilgisizdir.", "D": "Ters ilişki: düzen bozulur."}, beceri="yanlış davranışın zararı", mantik="K3 olumsuz", **V("V02")))
S.append(Q("O", ["görselli", "karşı görüş", "karşılaştırma"], "resim", R + GK + "<b>Elif'in 2. paneldeki sözüyle ilgili en doğru değerlendirme hangisidir?</b>",
  ["Ali'nin görüşüne, doğaya dayalı bir kanıtla karşı görüş getirmiştir.", "Ali'nin görüşünü aynen tekrar etmiştir.", "Konuyla ilgisi olmayan bir şey söylemiştir.", "Ali'yi kişisel olarak eleştirmiştir."], "A", "Karşı görüş kanıtla ve saygıyla ifade edilir.", "Elif güneşte erime kanıtını kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: farklı görüştür.", "C": "Ters ilişki: iglo konuyla ilgilidir.", "D": "Ters ilişki: kişiyi değil fikri ele almıştır."}, beceri="karşı görüşü değerlendirme", mantik="K5 karşılaştırma", **V("V03")))
S.append(Q("Z", ["görselli", "karşı görüş", "uygulama"], "resim", R + GK + "<b>Ali'nin Elif'e kanıta dayalı ve saygılı bir biçimde cevap vermesi için en uygun cümle hangisidir?</b>",
  ["\"Haklısın, iglolar yazın erir; ama kutup halkı yazın çadırda yaşayıp kışın yeniden iglo yapar.\"", "\"Sen kutbu hiç görmedin ki!\"", "\"Benim söylediğim doğru, başka bir şey söylemeyeceğim.\"", "\"Yazın erimesi önemli değil, konuyu değiştirelim.\""], "A", "Karşı görüşe kanıtla ve saygıyla cevap verilir.", "A, karşı görüşü kabul edip yeni bilgi ekler.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kişiyi hedef alır.", "C": "Ters ilişki: tartışmayı kapatır.", "D": "Ters ilişki: konudan kaçar."}, beceri="kanıtla cevap verme", mantik="K7 uygulama", **V("V03")))
S.append(Q("K", ["görselli", "çizelge", "veri"], "resim", R + CZ + "<b>Çizelgeye göre tartışmaya hiç katılmayan öğrenci kimdir?</b>",
  ["Emre", "Elif", "Defne", "Zeynep"], "A", "Değeri 0 olan bulunur.", "Emre hiç söz almamıştır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: 1 kez almıştır.", "C": "Grafik okuma hatası: 2 kez almıştır.", "D": "Grafik okuma hatası: 3 kez almıştır."}, beceri="çizelge okuma", mantik="K11 okuma", sabit_sira=True, **V("V04")))
S.append(Q("O", ["görselli", "çizelge", "öncüllü"], "resim", R + CZ + "I. En çok söz alan öğrenci aynı zamanda arkadaşlarının sözünü kesmiştir.\nII. Ali ile Zeynep'in söz alma sayıları toplamı, Can'ınkinden fazladır.\nIII. Öğrencilerin hepsi en az bir kez söz almıştır.\n\n<b>Numaralanmış yargılardan hangileri çizelgeyle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar çizelgeyle sınanır.", "Can 6 ve 3 çarpı (I); 4 + 3 = 7 > 6 (II); Emre 0 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="çizelge yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
S.append(Q("Z", ["görselli", "çizelge", "değerlendirme"], "resim", R + CZ + "<b>Can'ın tartışmaya katılımıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Tartışmaya çok katılmıştır ancak arkadaşlarının sözünü kestiği için kurallara uymamıştır.", "Tartışmaya hiç katılmamıştır.", "En kurallı katılımı göstermiştir.", "Yalnızca bir kez söz almıştır."], "A", "Katılım hem sayı hem kurallara uyumla değerlendirilir.", "6 söz alma ama 3 söz kesme vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: 6 kez söz almıştır.", "C": "Ters ilişki: söz kesmiştir.", "D": "Grafik okuma hatası: Elif'in sayısıdır."}, beceri="katılımı değerlendirme", mantik="K13b değerlendirme", **V("V04")))
S.append(Q("K", ["grafikli", "sonuç", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre en çok benimsenen görüş ile en az benimsenen görüşü savunan öğrenci sayıları arasındaki fark kaçtır?</b>",
  ["6", "2", "4", "12"], "A", "En büyük ve en küçük değer çıkarılır.", "12 − 6 = 6", "Doğru cevap A'dır.",
  {"B": "İşlem hatası: 12 − 10 alınmıştır.", "C": "İşlem hatası: 10 − 6 alınmıştır.", "D": "Karıştırılan kavram: en büyük değerdir."}, beceri="grafik hesap", mantik="K15 hesap", sabit_sira=True, **V("V05")))
S.append(Q("O", ["grafikli", "sonuç", "yorum"], "grafik", G1 + "\n\n<b>Grafikten tartışmanın sonucuyla ilgili hangi yorum çıkarılabilir?</b>",
  ["Tartışma sonunda öğrenciler farklı görüşlere ulaşmış, hiçbir görüş sınıfın tamamını kapsamamıştır.", "Bütün öğrenciler aynı görüşte birleşmiştir.", "Hiçbir öğrenci görüş bildirmemiştir.", "Öğrencilerin çoğu ovada yaşamanın zor olduğunu düşünmüştür."], "A", "Tartışmalar her zaman tek görüşle sonuçlanmaz.", "Üç farklı görüş vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: üç görüş vardır.", "C": "Ters ilişki: 28 öğrenci görüş bildirmiştir.", "D": "Grafik okuma hatası: böyle bir görüş yoktur."}, beceri="sonucu yorumlama", mantik="K12 grafik", **V("V05")))
S.append(Q("Z", ["görselli", "kurallar", "uygulama"], "resim", R + KU + "Tartışmada Selin, \"Ovada yaşamak daha kolaydır.\" görüşünü savunacaktır.\n\n<b>Afişteki onaylı davranışlardan hangisini uygulaması görüşünü en çok güçlendirir?</b>",
  ["Görüşünü bir grafik ya da veriyle desteklemek", "Karşı grubu parmakla göstermek", "Herkesten yüksek sesle konuşmak", "Süresi bitse de konuşmaya devam etmek"], "A", "Kanıt, görüşü güçlendirir.", "Alt sıranın ortasındaki kare kanıt göstermektir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: çarpılı davranıştır.", "C": "Ters ilişki: çarpılı davranıştır.", "D": "Ters ilişki: çarpılı davranıştır."}, beceri="görüşü güçlendirme", mantik="K6 kanıt", **V("V02")))
S.append(Q("K", ["görselli", "tartışma düzeni", "hazırlık"], "resim", R + DZ + "<b>Ali ve Zeynep'in tartışmaya hazırlanırken yapması en uygun olan hangisidir?</b>",
  ["Kutupta yaşamla ilgili güvenilir bilgiler toplayıp karşı grubun söyleyebileceklerini önceden düşünmek", "Karşı grubun üyeleriyle ilgili kırıcı sözler hazırlamak", "Hiç hazırlanmadan tartışmaya katılmak", "Yalnızca kendi görüşlerini ezberlemek"], "A", "Tartışmaya kanıt toplanarak ve karşı görüşler öngörülerek hazırlanılır.", "Bilgi ve karşı görüş hazırlığı gerekir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kişiyi hedef alır.", "C": "Ters ilişki: hazırlık gerekir.", "D": "Aşırı daraltma: karşı görüş düşünülmez."}, beceri="tartışma hazırlığı", mantik="K7b hazırlık", **V("V01")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "\"Okulda cep telefonu kullanımı serbest olmalı mı?\" konulu sınıf tartışmasında Nisa söz alarak şöyle demiştir: \"Arkadaşım Tolga'nın, telefonların acil durumlarda gerekli olduğu düşüncesine katılıyorum. Ancak okulumuzda yapılan ankete göre öğrencilerin çoğu derste telefona baktığında dikkatinin dağıldığını söylemiş. Bu yüzden bence telefonlar okula getirilebilir ama derslerde kapalı tutulmalı.\" Nisa sözünü verilen sürede bitirmiş ve oturmuştur.\n\n<b>Nisa'nın tartışmaya katılımıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Karşı görüşün haklı yönünü kabul etmiş, görüşünü bir anket sonucuyla desteklemiş, orta yolu gösteren bir öneri sunmuş ve süreye uymuştur.", "Tolga'nın görüşünü küçümseyerek kendi görüşünü kanıt göstermeden tek doğru olarak sunmuştur.", "Tartışmanın konusundan uzaklaşmış ve sözünü verilen süreyi aşarak bitirmiştir.", "Hiçbir görüş bildirmeden yalnızca arkadaşlarının söylediklerini tekrar etmiştir."], "A", "İyi katılım; saygı, kanıt, öneri ve kurallara uyum içerir.", "Nisa bunların hepsini göstermiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: saygılı ve kanıtlıdır.", "C": "Ters ilişki: konuya bağlı ve süreye uygundur.", "D": "Ters ilişki: görüş bildirmiştir."}, beceri="katılımı değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Tartışmada karşımızdakinin görüşüne katılmasak da önce onu sonuna kadar ---- ; ardından kendi görüşümüzü kanıtlarla açıklarız.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["dikkatle dinleriz", "susturmaya çalışırız", "alaya alırız", "görmezden geliriz"], "A", "Tartışmada karşı görüş dinlenir.", "Dinleme, saygılı tartışmanın temelidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: saygısızdır.", "C": "Ters ilişki: saygısızdır.", "D": "Ters ilişki: tartışma kurallarına aykırıdır."}, beceri="tartışma kuralı", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "tartışma", "ayırt etme"], "metin", "I. \"Bu konuda farklı düşünüyorum; çünkü…\"\nII. \"Senin gibi birinden zaten bu beklenirdi.\"\nIII. \"Söylediğin noktaya katılıyorum ama bir ekleme yapmak istiyorum.\"\nIV. \"Bu bilginin kaynağını paylaşabilir misin?\"\n\n<b>Numaralanmış ifadelerden hangisi tartışmada kullanılmamalıdır?</b>",
  ["II", "I", "III", "IV"], "A", "Tartışmada kişisel saldırı yapılmaz.", "II kişiyi hedef alır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: saygılı karşı görüştür.", "C": "Ters ilişki: yapıcı eklemedir.", "D": "Ters ilişki: kanıt istemektir."}, beceri="uygunsuz ifadeyi ayırt etme", mantik="Tip3d ayırt etme", sabit_sira=True))
S.append(Q("O", ["metin", "tartışma", "kanıt"], "metin", "\"Teneffüsler uzatılmalıdır.\" görüşünü savunan bir öğrenci için en güçlü kanıt hangisidir?\n\n<b>Buna göre en uygun seçenek hangisidir?</b>",
  ["\"Okul doktorumuzun açıklamasına göre kısa molalar öğrencilerin dikkatini artırıyor.\"", "\"Ben teneffüsleri çok seviyorum.\"", "\"Arkadaşlarım da böyle düşünüyor.\"", "\"Teneffüslerde top oynamak eğlenceli.\""], "A", "Kanıt güvenilir bir kaynağa dayanmalıdır.", "Uzman görüşü güçlü bir kanıttır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: kişisel duygudur.", "C": "Aşırı genelleme: kanıt değildir.", "D": "Karıştırılan kavram: kişisel beğenidir."}, beceri="güçlü kanıt", mantik="K4b kanıt"))
S.append(Q("Z", ["metin", "tartışma", "sıralama"], "metin", "I. Söz alıp görüşünü kanıtlarla açıklamak\nII. Konuyla ilgili bilgi ve kanıt toplamak\nIII. Karşı görüşleri dinleyip not almak\nIV. Tartışmanın sonunda varılan sonucu değerlendirmek\n\n<b>Bir tartışmaya katılan öğrencinin adımları doğru sırayla hangisidir?</b>",
  ["II - III - I - IV", "I - II - III - IV", "III - II - IV - I", "II - I - IV - III"], "A", "Tartışmaya katılım planlı adımlarla olur.", "Hazırlık, dinleme, görüş, değerlendirme.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: hazırlık önce gelir.", "C": "Ters ilişki: değerlendirme sondadır.", "D": "Karıştırılan kavram: dinleme sona bırakılmaz."}, beceri="katılım süreci", mantik="K9 sıralama", sabit_sira=True))
S.append(Q("K", ["metin", "tartışma", "durum"], "metin", "Tartışmada Batu, karşı grubun öne sürdüğü bir kanıtın gerçekten doğru olduğunu fark etmiştir.\n\n<b>Batu'nun yapması en uygun olan hangisidir?</b>",
  ["Bu kanıtın doğru olduğunu kabul edip görüşünü buna göre gözden geçirmek", "Kanıtı duymamış gibi davranmak", "Kanıtı sunan kişiyle alay etmek", "Tartışmayı terk etmek"], "A", "Tartışmanın amacı doğruya ulaşmaktır.", "Doğru kanıt kabul edilmelidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dürüst değildir.", "C": "Ters ilişki: saygısızdır.", "D": "Ters ilişki: katılım sürmelidir."}, beceri="açık fikirlilik", mantik="K13 durum", baglam=True))
S.append(Q("O", ["metin", "tartışma", "amaç"], "metin", "<b>Bir sınıf tartışmasının asıl amacı aşağıdakilerden hangisidir?</b>",
  ["Farklı görüşleri kanıtlarıyla karşılaştırarak bir konuyu çok yönlü anlamak", "Karşı grubu ne olursa olsun yenmek", "En yüksek sesle konuşanın haklı sayılması", "Herkesin aynı görüşü savunması"], "A", "Tartışma ortak anlayışa ulaşmayı amaçlar.", "Görüşler kanıtla karşılaştırılır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: amaç yenmek değildir.", "C": "Ters ilişki: ses haklılık ölçütü değildir.", "D": "Ters ilişki: farklı görüşler gerekir."}, beceri="tartışmanın amacı", mantik="K2b amaç"))
O = []
O.append(M("K", "resim", R + KU.strip(),
  [("a", "Afişteki üç doğru ve üç yanlış davranışı yazınız.", "Doğru: el kaldırma, dinleyip not alma, kanıt gösterme · Yanlış: aynı anda konuşma, parmakla suçlama, süreyi aşma", 6),
   ("b", "Yanlış davranışlardan birinin tartışmaya zararını açıklayınız.", "Örnek: Aynı anda konuşulursa kimse anlaşılmaz ve tartışma kavgaya döner.", 6)],
  "a ve b doğru: 12 puan.", "a'da her davranış 1; b 6 puan.", "Kurallar belirlenememiş.", **W("V02")))
O.append(M("O", "resim", R + GK.strip(),
  [("a", "Ali ve Elif'in görüşlerini ve dayandıkları kanıtları yazınız.", "Ali: iglo içi sıcaktır (termometre) · Elif: iglolar yazın erir (güneş, eriyen su)", 6),
   ("b", "İki görüşü uzlaştıran bir cümle yazınız.", "Örnek: İglolar kışın sıcak bir barınaktır ama yazın eridiği için kutup halkı mevsime göre farklı barınaklar kullanır.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Görüşler belirlenememiş.", **W("V03")))
O.append(M("O", "resim", R + CZ.strip(),
  [("a", "En çok ve hiç söz almayan öğrencileri yazınız.", "En çok: Can (6) · Hiç: Emre (0)", 6),
   ("b", "Emre'nin tartışmaya katılmasını sağlamak için bir öneri yazınız.", "Örnek: Tartışmadan önce Emre'den bir kanıt hazırlaması istenebilir ya da söz sırası herkese eşit dağıtılabilir.", 6)],
  "a ve b doğru: 12 puan.", "a'da her bilgi 3; b 6 puan.", "Çizelge okunamamış.", **W("V04")))
O.append(M("Z", "grafik", G1,
  [("a", "En çok benimsenen görüşü ve öğrenci sayısını yazınız.", "Kutupta yaşamak zor ama mümkündür: 12", 5),
   ("b", "\"Her yerin kendine göre zorluğu vardır\" görüşünü bir örnekle destekleyiniz.", "Örnek: Kutupta soğuk, çölde sıcak ve susuzluk, şehirde kalabalık ve trafik vardır.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Farklı ülkelerin yemeklerini tanımak için o ülkeye gitmek gerekir mi?\" konulu bir sınıf tartışmasına katıldığınızı düşününüz. Tartışmada söyleyeceklerinizi yazınız. Yazınızda görüşünüzü açıkça belirtiniz, en az iki kanıtla destekleyiniz, karşı görüşteki bir arkadaşınızın söyleyebileceği bir düşünceyi saygılı bir dille ele alıp cevaplayınız ve sözünüzü bir öneriyle bitiriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Görüşün açıkça belirtilmesi 8; iki kanıt (her biri 7) 14; karşı görüşü saygıyla ele alma 12; öneri 8; tartışma diline uygunluk 3; en az 8 cümle 3; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="Görüş, iki kanıt, karşı görüşe saygılı cevap ve öneri içeren en az 8 cümlelik tartışma konuşması.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K17", "Tartışmaya Katılma", S, O, kok)
