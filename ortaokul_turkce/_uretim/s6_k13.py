"""6 · T.K.6.13 · Konuşmasında sınıflandırma yapabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.K.6.13"; MET = "Konuşmasında sınıflandırma yapabilme"
H = "3. Tema Farklı Dünyalar · 13-18. hafta · konuşmada sınıflandırma"
ETIKETLI = {"V04": None}
TARIF = {
 "V01": "Can sınıf panosunu gösteriyor: üstte güneş, güneş-bulut, kar tanesi başlıkları; altlarında piramit, yel değirmeni, iglo ve fiyort kartları (kar tanesi sütununda iki kart).",
 "V02": "On iki kart: servis, bisiklet, traktör, tren; gemi, köpek, kar ayakkabısı, kağnı; yelkenli, buharlı gemi, koyun, çadır.",
 "V03": "Ağaç şeması: tepede okul; altında dağ ve dalga dalları; dağ dalında yürüyen çocuk, boş kutu, servis; dalga dalında kayık, boş kutu.",
 "V04": "İki numaralı panel: 1'de Emre'nin kutuları: köpek-koyun / kurt-fok; 2'de Elif'in kutuları: köpek-fok / koyun-kurt.",
 "V05": "Daire grafik: 30 sunumda sınıflandırma ölçütü: iklim 11, yaşam biçimi 8, kıta 7, dil 4.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
PN = "Görselde Can, \"Farklı Dünyalar\" sunumunda ülkeleri bir ölçüte göre gruplayarak anlatmaktadır. Panonun üstünde üç başlık vardır: güneş (sıcak), güneş ve bulut (ılıman), kar tanesi (soğuk). Güneş sütununda piramit (Mısır), güneş-bulut sütununda yel değirmeni (Hollanda), kar tanesi sütununda iglo (Grönland) ve fiyort (Norveç) kartları vardır.\n\n"
KR = "Görselde on iki kart vardır. Üst sıra: okul servisi, bisiklet, traktör, tren. Orta sıra: yük gemisi, köpek, kar ayakkabısı, kağnı. Alt sıra: eski yelkenli, buharlı gemi, koyun, kamp çadırı.\n\n"
AG = "Görselde \"Dünyada çocukların okula gidiş yolları\" konuşması için hazırlanmış bir ağaç şeması vardır. Tepede okul simgesi, altında iki ana dal bulunur: dağ simgeli kara yolu ve dalga simgeli su yolu. Kara dalının altında soldan sağa yürüyen çocuk, boş bir kutu ve okul servisi; su dalının altında kayık ve boş bir kutu vardır.\n\n"
IK = "Görselde iki öğrenci aynı dört hayvanı (köpek, koyun, kurt, fok) ikişer gruba ayırmıştır. 1. panelde Emre'nin kutularında köpek-koyun ve kurt-fok; 2. panelde Elif'in kutularında köpek-fok ve koyun-kurt vardır. Elif'in köpeği kutupta kızak çeken bir kızak köpeğidir.\n\n"
G1 = "Daire grafikte, sınıfta yapılan 30 sunumda yapılan sınıflandırmalarda hangi ölçütün kaç sunumda kullanıldığı verilmiştir."
S = []
S.append(Q("K", ["görselli", "pano", "ölçüt"], "resim", R + PN + "<b>Can'ın ülkeleri gruplarken kullandığı ölçüt hangisidir?</b>",
  ["İklim", "Nüfus", "Kıta", "Konuşulan dil"], "A", "Sınıflandırma bir ölçüte göre yapılır.", "Güneş, bulut ve kar başlıkları iklimi gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: simge yoktur.", "C": "Karıştırılan kavram: başlıklar iklimdir.", "D": "Doğru ama ilgisiz: simge yoktur."}, beceri="ölçütü belirleme", mantik="K10 ölçüt", sabit_sira=True, **V("V01")))
S.append(Q("O", ["görselli", "pano", "yerleştirme"], "resim", R + PN + "Can, sunumuna sıcak ve kurak bir çölde yer alan Fas'ı da eklemek istemektedir.\n\n<b>Fas'ı temsil eden kart panoda hangi sütuna yerleştirilmelidir?</b>",
  ["Güneş (sıcak) sütununa", "Güneş-bulut (ılıman) sütununa", "Kar tanesi (soğuk) sütununa", "Yeni bir sütun açılmalıdır."], "A", "Yeni öge, ölçüte göre uygun gruba konur.", "Fas sıcak iklimdedir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ılıman değildir.", "C": "Ters ilişki: soğuk değildir.", "D": "Eksik adım: sıcak sütunu vardır."}, beceri="yeni ögeyi yerleştirme", mantik="K7 uygulama", sabit_sira=True, **V("V01")))
S.append(Q("Z", ["görselli", "pano", "cümle"], "resim", R + PN + "<b>Can'ın panoya dayanarak kurabileceği en uygun sınıflandırma cümlesi hangisidir?</b>",
  ["\"Tanıttığım ülkeleri iklimlerine göre üç gruba ayırabiliriz: Mısır sıcak, Hollanda ılıman, Grönland ve Norveç ise soğuk iklime sahiptir.\"", "\"Mısır'da piramitler vardır.\"", "\"Norveç, Hollanda'dan daha soğuktur.\"", "\"Grönland'da insanlar igloda yaşar.\""], "A", "Sınıflandırma cümlesi ölçütü ve grupları belirtir.", "A ölçütü ve üç grubu verir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: tek bilgi cümlesidir.", "C": "Karıştırılan kavram: karşılaştırmadır.", "D": "Eksik adım: tek bilgi cümlesidir."}, beceri="sınıflandırma cümlesi", mantik="K6 cümle", **V("V01")))
S.append(Q("K", ["görselli", "kartlar", "gruplama"], "resim", R + KR + "Kartlar \"karada kullanılan ulaşım araçları\" ve \"denizde kullanılan ulaşım araçları\" olarak sınıflandırılacaktır.\n\n<b>Hangi kart grubu bu iki gruptan hiçbirine girmez?</b>",
  ["Köpek, koyun, kamp çadırı, kar ayakkabısı", "Servis, bisiklet, tren", "Yük gemisi, yelkenli, buharlı gemi", "Traktör, kağnı, servis"], "A", "Ölçüt dışında kalan ögeler ayrılır.", "Hayvanlar ve eşyalar taşıt değildir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kara taşıtıdır.", "C": "Ters ilişki: deniz taşıtıdır.", "D": "Ters ilişki: kara taşıtıdır."}, beceri="ölçüt dışını ayırma", mantik="K3 ölçüt dışı", **V("V02")))
S.append(Q("O", ["görselli", "kartlar", "sayma"], "resim", R + KR + "<b>Kartlardaki denizde kullanılan ulaşım araçlarının sayısı kaçtır?</b>",
  ["3", "2", "4", "5"], "A", "Ölçüte uyan ögeler sayılır.", "Yük gemisi, yelkenli, buharlı gemi.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: biri sayılmamıştır.", "C": "İşlem hatası: kara aracı eklenmiştir.", "D": "İşlem hatası: fazla sayılmıştır."}, beceri="grup ögelerini sayma", mantik="K15 sayma", sabit_sira=True, **V("V02")))
S.append(Q("Z", ["görselli", "kartlar", "ölçüt bulma"], "resim", R + KR + "Bir öğrenci kartları şu iki gruba ayırmıştır: I. grup: kağnı, yelkenli, buharlı gemi. II. grup: servis, tren, yük gemisi.\n\n<b>Öğrencinin kullandığı ölçüt hangisidir?</b>",
  ["Aracın eski ya da günümüze ait olması", "Aracın karada ya da denizde kullanılması", "Aracın tekerlekli olup olmaması", "Aracın renkli olup olmaması"], "A", "Ölçüt, grupların ortak özelliğinden bulunur.", "I. grup eski, II. grup günümüz araçlarıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: iki grupta da kara ve deniz aracı vardır.", "C": "Ters ilişki: iki grupta da tekerleksiz vardır.", "D": "Doğru ama ilgisiz: ölçüt değildir."}, beceri="ölçütü çıkarma", mantik="K4 ölçüt bulma", **V("V02")))
S.append(Q("K", ["görselli", "ağaç şeması", "tamamlama"], "resim", R + AG + "<b>Ağaç şemasında kara dalındaki boş kutuya en uygun öge hangisidir?</b>",
  ["Köpekli kızakla", "Gemiyle", "Kayıkla", "Uçakla"], "A", "Alt gruplar ana grubun ölçütüne uymalıdır.", "Kızak kara yoludur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: su yoludur.", "C": "Karıştırılan kavram: su yoludur.", "D": "Doğru ama ilgisiz: şemada hava dalı yoktur."}, beceri="şemayı tamamlama", mantik="Tip2 şema", sabit_sira=True, **V("V03")))
S.append(Q("O", ["görselli", "ağaç şeması", "yapı"], "resim", R + AG + "<b>Bu ağaç şemasıyla ilgili hangisi söylenebilir?</b>",
  ["Önce ana gruplar, ardından her ana grubun alt grupları belirlenmiştir.", "Bütün ögeler tek bir grupta toplanmıştır.", "Ögeler alfabetik sıraya göre dizilmiştir.", "Şemada hiçbir ölçüt kullanılmamıştır."], "A", "Ağaç şeması basamaklı sınıflandırmadır.", "Kara-su ana grupları ve altlarında yollar vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: iki ana grup vardır.", "C": "Doğru ama ilgisiz: sıralama yoktur.", "D": "Ters ilişki: kara-su ölçütü vardır."}, beceri="şema yapısı", mantik="K11 yapı", **V("V03")))
S.append(Q("Z", ["görselli", "farklı ölçüt", "karşılaştırma"], "resim", R + IK + "<b>İki panel karşılaştırıldığında hangi sonuca ulaşılır?</b>",
  ["Aynı ögeler farklı ölçütlere göre farklı biçimlerde sınıflandırılabilir.", "Elif'in sınıflandırması yanlıştır.", "Emre ile Elif aynı ölçütü kullanmıştır.", "Hayvanlar yalnızca bir biçimde sınıflandırılabilir."], "A", "Sınıflandırma ölçüte bağlıdır.", "Emre evcil-yabani, Elif yaşadığı yer ölçütünü kullanmıştır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: ölçütüne göre doğrudur.", "C": "Ters ilişki: gruplar farklıdır.", "D": "Ters ilişki: iki biçim görülmektedir."}, beceri="ölçüt farkı", mantik="K5 karşılaştırma", **V("V04")))
S.append(Q("K", ["görselli", "farklı ölçüt", "ölçüt"], "resim", R + IK + "<b>Emre ve Elif'in kullandığı ölçütler sırasıyla hangisidir?</b>",
  ["Evcil-yabani olma / kutupta ya da ovada yaşama", "Büyük-küçük olma / evcil-yabani olma", "Kutupta ya da ovada yaşama / evcil-yabani olma", "Otçul-etçil olma / renk"], "A", "Ölçüt grupların ortak özelliğinden bulunur.", "Köpek-koyun evcil; köpek-fok kutupta yaşar.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: büyüklük ölçütü değildir.", "C": "Ters ilişki: sıra terstir.", "D": "Doğru ama ilgisiz: gruplarla uyuşmaz."}, beceri="ölçütleri belirleme", mantik="K10b ölçüt", sabit_sira=True, **V("V04")))
S.append(Q("O", ["grafikli", "ölçüt", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre iklim ölçütünü kullanan sunum sayısı, dil ölçütünü kullananlardan kaç fazladır?</b>",
  ["7", "4", "3", "11"], "A", "İki değer arasındaki fark bulunur.", "11 − 4 = 7", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: dil sayısıdır.", "C": "İşlem hatası: 11 − 8 alınmıştır.", "D": "Karıştırılan kavram: iklim sayısıdır."}, beceri="grafik hesap", mantik="K15b hesap", sabit_sira=True, **V("V05")))
S.append(Q("Z", ["grafikli", "ölçüt", "öncüllü"], "grafik", G1 + "\n\nI. En çok kullanılan sınıflandırma ölçütü iklimdir.\nII. Kıta ve dil ölçütlerini kullanan sunumların toplamı yaşam biçimi ölçütünü kullananlardan fazladır.\nIII. Sunumların yarısından fazlasında dil ölçütü kullanılmıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafikle sınanır.", "11 en büyük (I); 7 + 4 = 11 > 8 (II); dil 4 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("K", ["grafikli", "ölçüt", "öneri"], "grafik", G1 + "\n\n<b>Grafiğe göre öğretmenin sınıfa yapabileceği en uygun öneri hangisidir?</b>",
  ["\"Ülkeleri tanıtırken konuştukları dile göre sınıflandırma yapmayı da deneyin.\"", "\"Sınıflandırmalarda iklim ölçütünü hiç kullanmayın.\"", "\"Sunumlarınızda sınıflandırma yapmayın.\"", "\"Yalnızca kıta ölçütünü kullanın.\""], "A", "Öneri, az kullanılan ölçüte yöneliktir.", "Dil en az kullanılan ölçüttür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yararlı bir ölçüttür.", "C": "Ters ilişki: kazanımla çelişir.", "D": "Aşırı daraltma: çeşitlilik azalır."}, beceri="veriye dayalı öneri", mantik="K12 grafik", **V("V05")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "\"Dünya mutfakları\" konusunda sunum yapan Asya, yemekleri önce tatlı ve tuzlu olarak iki gruba ayırmış; ardından tuzlu yemekleri çorbalar, et yemekleri ve hamur işleri olarak alt gruplara bölmüştür. Her grup için farklı ülkelerden örnekler vermiş (Japonya'dan miso çorbası, İtalya'dan makarna gibi) ve konuşmasının sonunda bu gruplamayı bir şemayla özetlemiştir.\n\n<b>Asya'nın sınıflandırma yapmasıyla ilgili en kapsamlı değerlendirme hangisidir?</b>",
  ["Belirgin bir ölçütle ana grupları, ardından alt grupları oluşturmuş; her grubu örneklerle desteklemiş ve sınıflandırmasını şemayla özetlemiştir.", "Yemekleri hiçbir ölçüt kullanmadan rastgele sıralamış, örnek vermemiş ve şema kullanmamıştır.", "Yalnızca tatlıları anlatmış, tuzlu yemekleri hiçbir gruba yerleştirmeden konuşmasını bitirmiştir.", "Her yemeği ayrı bir grup olarak anlatmış, bu yüzden gruplar arasında hiçbir ortak özellik kalmamıştır."], "A", "İyi sınıflandırma ölçüt, alt grup, örnek ve özet içerir.", "Asya bunların hepsini yapmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ölçüt, örnek ve şema vardır.", "C": "Ters ilişki: tuzlular gruplanmıştır.", "D": "Ters ilişki: ortak özellikli gruplar vardır."}, beceri="sınıflandırmayı değerlendirme", mantik="K14 uzun şıklı", baglam=True))
S.append(Q("Z", ["metin", "bağlam", "boşluk"], "metin", "\"Sınıflandırma yaparken varlıkları ortak özelliklerine göre gruplarız; bu gruplamayı yaparken kullandığımız özelliğe ---- denir.\"\n\n<b>Bu cümlede boş bırakılan yere hangisi getirilmelidir?</b>",
  ["ölçüt", "örnek", "sonuç", "tanım"], "A", "Sınıflandırmanın dayanağı ölçüttür.", "Gruplamada kullanılan özellik ölçüttür.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gruba giren tek ögedir.", "C": "Karıştırılan kavram: varılan yargıdır.", "D": "Karıştırılan kavram: kavramın açıklamasıdır."}, beceri="kavram", mantik="K8b boşluk", baglam=True))
S.append(Q("K", ["metin", "sınıflandırma", "hata"], "metin", "Bir öğrenci sınıflandırmasında şöyle demiştir: \"Ülkeleri iki gruba ayırdım. Birinci grupta Asya ülkeleri var: Japonya, Çin, Hindistan. İkinci grupta kalabalık ülkeler var: Mısır, Brezilya.\"\n\n<b>Bu sınıflandırmanın en önemli hatası hangisidir?</b>",
  ["İki grubu farklı ölçütlere (kıta ve nüfus) göre oluşturması", "Çok fazla ülke örneği vermesi", "Ülkeleri gruplara ayırması", "Asya ülkelerini doğru göstermesi"], "A", "Bir sınıflandırmada tek ve tutarlı ölçüt kullanılır.", "Biri kıta, diğeri nüfus ölçütüdür.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: hata değildir.", "C": "Ters ilişki: amaç budur.", "D": "Ters ilişki: hata değildir."}, beceri="ölçüt tutarsızlığı", mantik="K9 hata"))
S.append(Q("O", ["metin", "sınıflandırma", "ayırt etme"], "metin", "<b>Aşağıdaki cümlelerden hangisinde sınıflandırma <u>yapılmamıştır</u>?</b>",
  ["\"Norveç'te kışlar uzun ve karanlık geçer.\"", "\"Halk oyunlarımızı halay, horon ve zeybek olarak gruplandırabiliriz.\"", "\"Dünyadaki dilleri, ait oldukları dil ailelerine göre ayırabiliriz.\"", "\"Çalgılar telli, vurmalı ve üflemeli olmak üzere üçe ayrılır.\""], "A", "Sınıflandırmada gruplama yapılır.", "A tek bir bilgi verir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gruplama vardır.", "C": "Ters ilişki: gruplama vardır.", "D": "Ters ilişki: gruplama vardır."}, beceri="sınıflandırma olmayanı ayırt etme", mantik="Tip3d ayırt etme"))
S.append(Q("Z", ["metin", "sınıflandırma", "sıralama"], "metin", "I. Her gruba uygun örnekleri yerleştirmek\nII. Sınıflandırılacak varlıkları belirlemek\nIII. Sınıflandırma ölçütünü seçmek\nIV. Grupları konuşmada sırayla tanıtıp sonuç çıkarmak\n\n<b>Konuşmada sınıflandırma yapmanın adımları doğru sırayla hangisidir?</b>",
  ["II - III - I - IV", "III - II - I - IV", "II - I - III - IV", "IV - II - III - I"], "A", "Sınıflandırma planlı yapılır.", "Varlıklar, ölçüt, gruplama, sunum.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: önce varlıklar belirlenir.", "C": "Karıştırılan kavram: ölçütsüz gruplama yapılamaz.", "D": "Ters ilişki: sunum sondadır."}, beceri="adım sıralama", mantik="K9b sıralama", sabit_sira=True))
S.append(Q("K", ["metin", "sınıflandırma", "uygulama"], "metin", "Melike, \"Türk el sanatları\" konusunda konuşacaktır: halı, çini, ebru, kilim, hat, seramik.\n\n<b>Melike'nin bu el sanatlarını sınıflandırması için en uygun gruplama hangisidir?</b>",
  ["Dokuma: halı, kilim · Toprak işi: çini, seramik · Kâğıt üzerine: ebru, hat", "Dokuma: halı, çini · Toprak işi: kilim, hat · Kâğıt üzerine: ebru, seramik", "Tek grup: halı, çini, ebru, kilim, hat, seramik", "Dokuma: ebru, hat · Toprak işi: halı, kilim · Kâğıt üzerine: çini, seramik"], "A", "Gruplar ölçüte uygun ögelerden oluşur.", "Malzemeye göre doğru gruplama A'dadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: çini dokuma değildir.", "C": "Ters ilişki: gruplama yapılmamıştır.", "D": "Karıştırılan kavram: gruplar karışmıştır."}, beceri="gruplama uygulaması", mantik="K7b gruplama", sabit_sira=True, baglam=True))
S.append(Q("O", ["metin", "sınıflandırma", "katkı"], "metin", "Öğretmen: \"Sunumlarınızda bilgileri gruplara ayırarak anlatırsanız dinleyiciler daha kolay hatırlar.\"\n\n<b>Öğretmenin bu sözünün en güçlü gerekçesi hangisidir?</b>",
  ["Gruplanmış bilgiler zihinde düzenli bir yapı oluşturduğu için kolay anlaşılır ve hatırlanır.", "Gruplama konuşmayı uzatır.", "Gruplanan bilgiler daha az önemlidir.", "Dinleyiciler gruplamayı hiç fark etmez."], "A", "Sınıflandırma bilgiyi düzenler.", "Düzenli bilgi hatırlamayı kolaylaştırır.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: gerekçe değildir.", "C": "Ters ilişki: önem azalmaz.", "D": "Ters ilişki: düzen fark edilir."}, beceri="sınıflandırmanın katkısı", mantik="K2 gerekçe"))
O = []
O.append(M("K", "resim", R + PN.strip(),
  [("a", "Can'ın kullandığı ölçütü ve grupları yazınız.", "Ölçüt: iklim · Gruplar: sıcak (Mısır), ılıman (Hollanda), soğuk (Grönland, Norveç)", 6),
   ("b", "Aynı ülkeleri sınıflandırmak için kullanılabilecek başka bir ölçüt yazınız.", "Örnek: kıta (Afrika, Avrupa, Kuzey Amerika) ya da konuşulan dil", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Ölçüt belirlenememiş.", **W("V01")))
O.append(M("O", "resim", R + AG.strip(),
  [("a", "Ağaç şemasındaki boş kutulara yazılabilecek birer öge yazınız.", "Kara: kızakla/bisikletle/at sırtında · Su: gemiyle/vapurla", 6),
   ("b", "Ağaç şemasının konuşmaya katkısını açıklayınız.", "Bilgileri ana ve alt gruplar hâlinde düzenler; dinleyicinin anlamasını ve hatırlamasını kolaylaştırır.", 6)],
  "a ve b doğru: 12 puan.", "a'da her öge 3; b 6 puan.", "Şema tamamlanamamış.", **W("V03")))
O.append(M("O", "resim", R + IK.strip(),
  [("a", "Emre ve Elif'in kullandığı ölçütleri yazınız.", "Emre: evcil-yabani · Elif: kutupta-ovada yaşama", 6),
   ("b", "Aynı hayvanları üçüncü bir ölçüte göre iki gruba ayırınız.", "Örnek: Otçul: koyun · Etçil: kurt, fok, köpek", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Ölçütler belirlenememiş.", **W("V04")))
O.append(M("Z", "grafik", G1,
  [("a", "En çok ve en az kullanılan ölçütleri sayılarıyla yazınız.", "En çok: iklim (11) · En az: dil (4)", 5),
   ("b", "Dil ölçütüyle ülkeleri sınıflandıran bir cümle kurunuz.", "Örnek: Türkiye ve Azerbaycan'da Türk dilleri, İspanya ve Meksika'da İspanyolca konuşulur.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "metin", "\"Farklı Dünyalar\" temasında dünyadaki geleneksel evleri (iglo, çadır, ahşap ev, kerpiç ev, taş ev, ağaç ev vb.) tanıtan bir konuşma metni yazınız. Metninizde bu evleri bir ölçüte göre (örneğin yapıldığı malzeme ya da bulunduğu iklim) en az üç gruba ayırınız; ölçütünüzü açıkça belirtiniz; her gruba en az bir örnek veriniz ve sınıflandırmanızdan bir sonuç çıkararak konuşmanızı bitiriniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Ölçütün açıkça belirtilmesi 10; üç grup (her biri 5) 15; örnekler 10; tutarlılık (tek ölçüt) 5; sonuç 5; en az 8 cümle 3; yazım-noktalama 5.", "Metin yazılmamış.",
  puan=53, beklenen="Geleneksel evleri tek ölçüte göre en az üç gruba ayıran, örnekli ve sonuçlu en az 8 cümlelik konuşma metni.", cevap_mm=120))
bitir(6, K, MET, H, "T6_K13", "Konuşmada Sınıflandırma", S, O, kok)
