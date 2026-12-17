"""6 · T.O.6.12 · Metindeki unsurları sınıflandırabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.6.12"; MET = "Metindeki unsurları sınıflandırabilme"
H = "2. Tema Bağımsızlık Yolu · 6-12. hafta · sınıflandırma"
GK = "/mnt/project-files/gorseller/turkce/6/T.O.6.12/"
ETIKETLI = {}
TARIF = {
 "V01": "Sekiz kişi kartı: üst sıra soldan sağa nine, asker, çiftçi, doktor; alt sıra soldan sağa anne, dede, çocuk (Ali), baretli işçi.",
 "V02": "Kavram ağacı: en üstte bayrak; altında iki dal: solda kalp, sağda konum işareti; her dalın altında üçer boş kutu; altta yerleştirilecek altı simge: gözyaşı damlası, gülen yüz, öfkeli yüz, dağ, köy evi, siper.",
 "V03": "Üç kitap rafı; rafların başında simgeler: üstte nota, ortada at, altta harita; Ali'nin yanında yerde dağıtılacak bir kitap yığını.",
 "V04": "Tablo: sütun simgeleri soldan sağa kalp (canlı), tekerlek (araç), yıldız (simge/sembol); satırlarda yukarıdan aşağı at, kağnı, top, bayrak, kalpak, nine. Tikler: at canlı, kağnı araç, top araç, bayrak sembol, nine canlı; kalpak satırı boş.",
 "V05": "Pasta grafik: sınıf kitaplığındaki 40 vatan temalı metnin türlere göre dağılımı: şiir 14, hikâye 12, bilgilendirici 8, anı 6.",
 "V06": "Üstte kartlar: kağnı, telgraf makinesi, akıllı telefon, Türk bayrağı, at, radyo, tablet; ortada dede ile torun; altta üç kutu: kum saati (geçmiş), telefon (bugün), sonsuzluk işareti (her zaman).",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
G1 = "Grafikte bir sınıf kitaplığındaki 40 vatan temalı metnin türlere göre dağılımı verilmiştir."
TK = "Bir hikâyede geçen kişiler kartlarda gösterilmiştir. Kartlar üst sırada soldan sağa nine, asker, çiftçi, doktor; alt sırada soldan sağa anne, dede, Ali (çocuk), işçidir. Hikâyede yalnızca asker ve doktor cephededir; diğerleri köydedir.\n\n"
S = []
S.append(Q("K", ["görselli", "kartlar", "ölçüt"], "resim", R + TK + "<b>Kişiler \"cephede bulunanlar\" ve \"cephe gerisinde bulunanlar\" olarak sınıflandırılırsa cephe gerisindeki kişi sayısı kaç olur?</b>",
  ["6", "2", "4", "8"], "A", "Sınıflandırmada önce ölçüt belirlenir, sonra her unsur bir gruba yerleştirilir.", "Cephede 2 kişi (asker, doktor), cephe gerisinde 8 - 2 = 6 kişi vardır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: cephedekilerin sayısıdır.", "C": "Karıştırılan kavram: işlem hatasıdır.", "D": "Eksik adım: tüm kartların sayısıdır."}, beceri="ölçüte göre gruplama", mantik="K15 hesap", **V("V01")))
S.append(Q("O", ["görselli", "kartlar", "farklı ölçüt"], "resim", R + TK + "<b>Kartlardaki kişiler aşağıdaki ölçütlerden hangisine göre sınıflandırılırsa Ali tek başına bir grup oluşturur?</b>",
  ["Yetişkin / çocuk", "Cephede / cephe gerisinde", "Kadın / erkek", "Köyde yaşayan / şehirde yaşayan"], "A", "Ölçüt değişince gruplar da değişir.", "Ali kartlardaki tek çocuktur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: Ali köydeki diğer kişilerle aynı gruptadır.", "C": "Eksik adım: Ali başka erkeklerle aynı gruptadır.", "D": "Doğru ama ilgisiz: bu bilgi verilmemiştir."}, beceri="ölçüt belirleme", mantik="K2 belirleme", **V("V01")))
S.append(Q("K", ["görselli", "kavram ağacı", "yerleştirme"], "resim", R + "Kavram ağacında kalp dalı \"duygular\", konum dalı \"mekânlar\" için ayrılmıştır.\n\n<b>Alttaki simgelerden hangileri mekânlar dalına yerleştirilmelidir?</b>",
  ["Dağ, köy evi, siper", "Gözyaşı, gülen yüz, öfkeli yüz", "Dağ, gülen yüz, siper", "Gözyaşı, köy evi, öfkeli yüz"], "A", "Her unsur, ortak özelliğine göre ilgili kümeye yerleştirilir.", "Dağ, köy evi ve siper yer bildirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: duygular dalına aittir.", "C": "Karıştırılan kavram: gülen yüz duygudur.", "D": "Karıştırılan kavram: gözyaşı ve öfke duygudur."}, beceri="kavram ağacı", mantik="K12b şema", **V("V02")))
S.append(Q("Z", ["görselli", "kavram ağacı", "olumsuz"], "resim", R + "Kavram ağacında kalp dalı \"duygular\", konum dalı \"mekânlar\" için ayrılmıştır.\n\n<b>Aşağıdakilerden hangisi bu kavram ağacının duygular dalına <u>yerleştirilemez</u>?</b>",
  ["Cephane deposu", "Özlem", "Sevinç", "Korku"], "A", "Sınıflandırmada unsurun gruptaki ortak özelliği taşıması gerekir.", "Cephane deposu bir mekândır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: duygudur.", "C": "Ters ilişki: duygudur.", "D": "Ters ilişki: duygudur."}, beceri="kümeye uymayan unsur", mantik="K3 olumsuz", **V("V02")))
S.append(Q("O", ["görselli", "raf", "tür"], "resim", R + "Raflar türlere göre ayrılmıştır: nota simgeli raf şiir, at simgeli raf hikâye, harita simgeli raf bilgilendirici metin rafıdır.\n\n<b>Ali'nin yığından aldığı \"Çanakkale Savaşı'nda Kullanılan Silahlar ve Cepheler\" adlı kitabı koyması gereken raf hangisidir?</b>",
  ["Harita simgeli raf", "Nota simgeli raf", "At simgeli raf", "Hiçbiri; kitap rafa konamaz."], "A", "Unsurlar ortak özelliklerine göre sınıflandırılır.", "Başlık bilgi veren bir metni gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: şiir rafıdır.", "C": "Karıştırılan kavram: hikâye rafıdır.", "D": "Ters ilişki: uygun raf vardır."}, beceri="türe göre sınıflama", mantik="K7 uygulama", **V("V03")))
S.append(Q("K", ["görselli", "raf", "ölçüt"], "resim", R + "<b>Raflardaki kitapların hangi ölçüte göre sınıflandırıldığı söylenebilir?</b>",
  ["Metin türüne göre", "Kitapların rengine göre", "Kitapların kalınlığına göre", "Yazarların yaşına göre"], "A", "Sınıflandırma ölçütü, grupların ortak özelliğinden bulunur.", "Raf simgeleri (nota, at, harita) metin türlerini gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: renkler karışıktır.", "C": "Doğru ama ilgisiz: ölçüt bu değildir.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="ölçüt çıkarma", mantik="K4c görsel ipucu", **V("V03")))
S.append(Q("Z", ["görselli", "tablo", "yerleştirme"], "resim", R + "Tabloda sütunlar soldan sağa \"canlı\" (kalp), \"araç\" (tekerlek) ve \"simge\" (yıldız) kümelerini göstermektedir.\n\n<b>Tabloda boş bırakılan kalpak satırı için en uygun küme hangisidir ve neden?</b>",
  ["Simge; kalpak Kurtuluş Savaşı'nı ve millî mücadeleyi hatırlatan bir semboldür.", "Canlı; kalpak bir varlıktır.", "Araç; kalpak taşıma işinde kullanılır.", "Hiçbiri; kalpak sınıflandırılamaz."], "A", "Unsur, gruptaki ortak özelliğe göre yerleştirilir.", "Kalpak canlı ya da taşıt değildir; millî mücadeleyi simgeleyen bir giysidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: canlı değildir.", "C": "Karıştırılan kavram: taşıt değildir.", "D": "Ters ilişki: sınıflandırılabilir."}, beceri="tabloya yerleştirme", mantik="K5b gerekçe", **V("V04")))
S.append(Q("O", ["görselli", "tablo", "okuma"], "resim", R + "Tabloda sütunlar soldan sağa \"canlı\" (kalp), \"araç\" (tekerlek) ve \"simge\" (yıldız) kümelerini göstermektedir.\n\n<b>Tabloya göre \"araç\" kümesindeki unsurlar hangileridir?</b>",
  ["Kağnı ve top", "At ve nine", "Bayrak ve kalpak", "At ve kağnı"], "A", "Tablo sütun sütun okunur.", "Tekerlek sütununda kağnı ve top işaretlidir.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: canlı kümesidir.", "C": "Grafik okuma hatası: simge kümesidir.", "D": "Grafik okuma hatası: at canlı kümesindedir."}, beceri="tablo okuma", mantik="Tip2 yorum", **V("V04")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre kitaplıkta en az bulunan metin türü hangisidir?</b>",
  ["Anı", "Şiir", "Hikâye", "Bilgilendirici"], "A", "En küçük dilim en az değeri gösterir.", "Anı 6 metindir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: en çok bulunandır.", "C": "Grafik okuma hatası: 12'dir.", "D": "Grafik okuma hatası: 8'dir."}, beceri="grafik okuma", mantik="K12 grafik", **V("V05")))
S.append(Q("O", ["grafikli", "metin", "sınıflama"], "grafik", G1 + "\n\n<b>Metinler \"öyküleyici (hikâye, anı)\" ve \"öyküleyici olmayan (şiir, bilgilendirici)\" olarak iki gruba ayrılırsa grupların sayısı ne olur?</b>",
  ["Öyküleyici 18, öyküleyici olmayan 22", "Öyküleyici 22, öyküleyici olmayan 18", "Öyküleyici 20, öyküleyici olmayan 20", "Öyküleyici 26, öyküleyici olmayan 14"], "A", "Gruplar ölçüte göre toplanır.", "Hikâye 12 + anı 6 = 18; şiir 14 + bilgilendirici 8 = 22.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: gruplar yer değiştirmiştir.", "C": "Aşırı genelleme: eşit değildir.", "D": "Karıştırılan kavram: hikâye ve şiir toplanmıştır."}, beceri="grafikten sınıflama", mantik="K15b gruplama", **V("V05")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Şiirler, metinlerin üçte birinden fazladır.\nII. Bilgilendirici metinler, anılardan 2 fazladır.\nIII. Hikâyeler, metinlerin yarısını oluşturur.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "40'ın üçte biri yaklaşık 13,3; 14 fazladır (I doğru). 8 - 6 = 2 (II doğru). 40'ın yarısı 20; hikâye 12'dir (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("O", ["görselli", "zaman", "sınıflama"], "resim", R + "Kutular soldan sağa \"geçmiş\" (kum saati), \"bugün\" (telefon) ve \"her zaman\" (sonsuzluk işareti) kümelerini göstermektedir.\n\n<b>Kartların kutulara en uygun dağılımı hangisidir?</b>",
  ["Geçmiş: kağnı, telgraf, radyo, at · Bugün: akıllı telefon, tablet · Her zaman: bayrak, aile", "Geçmiş: akıllı telefon, tablet · Bugün: kağnı, telgraf · Her zaman: radyo, at", "Geçmiş: bayrak, aile · Bugün: kağnı, at · Her zaman: tablet, telefon", "Geçmiş: kağnı, tablet · Bugün: telgraf, telefon · Her zaman: radyo, bayrak"], "A", "Zamana göre sınıflamada unsurların ait olduğu dönem belirlenir.", "Eski ulaşım ve iletişim araçları geçmişe, yeni teknolojiler bugüne, bayrak ve aile değerleri her zamana aittir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: geçmiş ile bugün yer değiştirmiştir.", "C": "Ters ilişki: değerler geçmişe sıkıştırılmıştır.", "D": "Karıştırılan kavram: tablet ve telefon bugüne aittir."}, beceri="zamana göre sınıflama", mantik="Tip3k eşleştirme", sabit_sira=True, **V("V06")))
S.append(Q("K", ["görselli", "zaman", "gerekçe"], "resim", R + "Kutular soldan sağa \"geçmiş\", \"bugün\" ve \"her zaman\" kümelerini göstermektedir.\n\n<b>Dede ile torun kartının \"her zaman\" kutusuna konulmasının gerekçesi hangisidir?</b>",
  ["Aile bağları ve kuşaklar arası sevgi, her dönemde var olan bir değerdir.", "Dede geçmişte, torun bugün yaşamaktadır.", "Aile yalnızca bugüne aittir.", "Kartta bir araç vardır."], "A", "Sınıflandırmada gerekçe, unsurun gruptaki ortak özelliği taşımasıdır.", "Aile, zamana bağlı olmayan bir değerdir.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: bu iki kutuya bölmeyi gerektirir.", "C": "Ters ilişki: her dönemde vardır.", "D": "Grafik okuma hatası: kartta araç yoktur."}, beceri="sınıflama gerekçesi", mantik="K6 neden", **V("V06")))
S.append(Q("O", ["metin", "bağlam", "uzun şıklı"], "metin", "\"Sakarya'nın kıyısında, 1921 yazında, Mehmet Çavuş ile arkadaşları siperlerde bekliyordu. Köyden gelen Ayşe Ana, sırtındaki çuvalla ekmek getirmişti. Mehmet Çavuş, onu görünce hem sevindi hem de annesini özledi.\"\n\n<b>Metindeki unsurların türlerine göre sınıflandırılması en doğru biçimde hangisinde yapılmıştır?</b>",
  ["Kişiler: Mehmet Çavuş, Ayşe Ana · Yer: Sakarya kıyısı, siper · Zaman: 1921 yazı · Duygu: sevinç, özlem", "Kişiler: Sakarya, Ayşe Ana · Yer: Mehmet Çavuş, siper · Zaman: ekmek · Duygu: 1921", "Kişiler: Mehmet Çavuş, ekmek · Yer: 1921 yazı · Zaman: Sakarya · Duygu: çuval", "Kişiler: siper, çuval · Yer: sevinç · Zaman: özlem · Duygu: Ayşe Ana"], "A", "Metindeki unsurlar kişi, yer, zaman ve duygu gibi kümelere ayrılır.", "A'da her unsur doğru kümededir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Sakarya yerdir, Mehmet Çavuş kişidir.", "C": "Karıştırılan kavram: ekmek kişi değildir.", "D": "Karıştırılan kavram: kümeler tamamen karışmıştır."}, beceri="metin unsurlarını sınıflama", mantik="K5 seçme"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "Bir şiirde geçen \"top, tüfek, süngü, kağnı\" sözcükleri için dört öğrenci şu sınıflandırmaları yaptı:\n\nEge: \"Top, tüfek ve süngü silah kümesindedir.\"\nNil: \"Kağnı taşıt kümesindedir.\"\nBerk: \"Süngü ile kağnı aynı kümededir; çünkü ikisi de tekerleklidir.\"\nAda: \"Bu sözcükler savaşla ilgili sözcükler kümesinde toplanabilir.\"\n\n<b>Hangi öğrencinin sınıflandırması <u>yanlıştır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Sınıflandırmanın gerekçesi doğru olmalıdır.", "Süngü tekerlekli değildir; gerekçe yanlıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: doğrudur.", "C": "Ters ilişki: doğrudur.", "D": "Ters ilişki: doğrudur."}, beceri="yanlış sınıflama", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Cem şöyle diyor: \"Bir metindeki unsurları sınıflandırırken bir unsuru aynı anda birbirine zıt iki gruba koyabilirim.\"\n\n<b>Cem'in düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Aynı ölçüte göre yapılan sınıflandırmada her unsur yalnızca bir gruba girer.\"", "\"Sınıflandırmada ölçüte gerek yoktur.\"", "\"Her unsur her gruba konabilir.\"", "\"Sınıflandırma yalnızca sayılarla yapılır.\""], "A", "Bir ölçüte göre gruplar birbirini dışlar.", "A, tutarlı sınıflamayı anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ölçüt gereklidir.", "C": "Aşırı genelleme: gruplar anlamını yitirir.", "D": "Aşırı genelleme: her unsurla yapılabilir."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Sınıflandırma yapılırken önce bir ölçüt belirlenir.\nII. Aynı unsurlar farklı ölçütlere göre farklı biçimlerde gruplanabilir.\nIII. Sınıflandırmada her grupta eşit sayıda unsur bulunmak zorundadır.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Grupların unsur sayısı eşit olmak zorunda değildir.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="sınıflama bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "boşluk", "uymayan"], "metin", "\"Erzurum, Sivas, Ankara, ---- ve Samsun, Millî Mücadele'nin önemli şehirleridir.\"\n\n<b>Boşluğa aşağıdakilerden hangisi getirilirse cümledeki sınıflama <u>bozulur</u>?</b>",
  ["Mustafa Kemal", "Amasya", "İzmir", "Eskişehir"], "A", "Bir kümedeki unsurlar aynı türden olmalıdır.", "Küme şehirlerden oluşur; Mustafa Kemal bir kişidir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: şehirdir.", "C": "Ters ilişki: şehirdir.", "D": "Ters ilişki: şehirdir."}, beceri="kümeyi bozan unsur", mantik="K9 boşluk doldurma", baglam=False))
S.append(Q("O", ["metin", "ayırt etme", "ölçüt bulma"], "metin", "Bir öğrenci hikâyedeki sözcükleri şöyle gruplamıştır:\n1. grup: koştu, bekledi, taşıdı, yürüdü\n2. grup: yorgun, cesur, sabırlı, yaşlı\n\n<b>Öğrencinin gruplamada kullandığı ölçüt hangisidir?</b>",
  ["İş, oluş, hareket bildiren sözcükler ile niteleme bildiren sözcükler", "Kişi adları ile yer adları", "Somut ile soyut kavramlar", "Tekil ile çoğul sözcükler"], "A", "Ölçüt, grupların ortak özelliğinden bulunur.", "1. grup eylem, 2. grup nitelik bildirir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: özel ad yoktur.", "C": "Karıştırılan kavram: ölçüt bu değildir.", "D": "Karıştırılan kavram: hepsi tekildir."}, beceri="ölçüt bulma", mantik="K10 ayırt etme", baglam=False))
S.append(Q("Z", ["metin", "grup adı", "üretim"], "metin", "Bir öğrenci, okuduğu metindeki şu sözcükleri bir grupta toplamıştır: \"öküz, kağnı, cephane sandığı, kağnı yolu, kızak\"\n\n<b>Bu gruba verilebilecek en kapsayıcı ad hangisidir?</b>",
  ["Cepheye malzeme taşımacılığıyla ilgili unsurlar", "Canlı varlıklar", "Silahlar", "Savaşta kullanılan giysiler"], "A", "Grup adı, gruptaki bütün unsurları kapsamalıdır.", "Hepsi taşıma işiyle ilgilidir; yalnız öküz canlıdır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: yalnız öküzü kapsar.", "C": "Eksik adım: yalnız cephane sandığına yakındır.", "D": "Karıştırılan kavram: giysi yoktur."}, beceri="kapsayıcı grup adı", mantik="K13 içerik üretme", baglam=False))
O = []
O.append(M("K", "resim", R + TK.strip(),
  [("a", "Kişileri \"cephede\" ve \"cephe gerisinde\" olarak iki gruba ayırınız.", "Cephede: asker, doktor · Cephe gerisinde: nine, çiftçi, anne, dede, Ali, işçi", 6),
   ("b", "Aynı kişileri farklı bir ölçüte göre gruplayınız ve ölçütünüzü yazınız.", "Örnek: Yetişkin/çocuk · Yetişkin: Ali dışındaki herkes · Çocuk: Ali", 6)],
  "a ve b doğru: 12 puan.", "a'da her grup 3; b'de ölçüt 3, gruplar 3 puan.", "Gruplama yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + "Görselde bir kavram ağacı vardır: en üstte bayrak; altında \"duygular\" (kalp) ve \"mekânlar\" (konum işareti) dalları; altta yerleştirilecek simgeler: gözyaşı, gülen yüz, öfkeli yüz, dağ, köy evi, siper.",
  [("a", "Simgeleri dallara yerleştiriniz.", "Duygular: gözyaşı (üzüntü), gülen yüz (sevinç), öfkeli yüz (öfke) · Mekânlar: dağ, köy evi, siper", 6),
   ("b", "Her dala Millî Mücadele temalı bir metinden olabilecek birer yeni unsur ekleyiniz.", "Örnek: Duygular: özlem · Mekânlar: cephane deposu", 6)],
  "a ve b doğru: 12 puan.", "a'da her dal 3; b'de her unsur 3 puan.", "Yerleştirme yapılamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "Metinleri öyküleyici (hikâye, anı) ve öyküleyici olmayan (şiir, bilgilendirici) olarak gruplayıp her grubun sayısını yazınız.", "Öyküleyici: 12 + 6 = 18 · Öyküleyici olmayan: 14 + 8 = 22", 6),
   ("b", "Aynı metinleri başka bir ölçüte göre iki gruba ayırınız ve ölçütü yazınız.", "Örnek: Kurmaca (şiir, hikâye: 26) / gerçeğe dayanan (anı, bilgilendirici: 14)", 6)],
  "a ve b doğru: 12 puan.", "a'da her grup 3; b'de ölçüt 3, gruplar 3 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + "Görselde kağnı, telgraf makinesi, akıllı telefon, bayrak, at, radyo, tablet ve dede-torun kartları ile \"geçmiş\", \"bugün\" ve \"her zaman\" kutuları vardır.",
  [("a", "Kartları üç kutuya yerleştiriniz.", "Geçmiş: kağnı, telgraf, radyo, at · Bugün: akıllı telefon, tablet · Her zaman: bayrak, aile", 6),
   ("b", "\"Her zaman\" kutusundaki unsurların ortak özelliğini açıklayınız.", "Zamana bağlı olmayan, her dönemde değerini koruyan millî ve manevi değerlerdir.", 5)],
  "a ve b doğru: 11 puan.", "a'da her kutu 2; b 5 puan.", "Yerleştirme yapılamamış.", **W("V06")))
O.append(M("Z", "metin", "Kurtuluş Savaşı yıllarında geçen kısa bir hikâye yazınız (en az 6 cümle). Hikâyenizde en az üç kişi, iki mekân, bir zaman ifadesi ve iki duygu bulunsun. Ardından hikâyenizdeki unsurları bir tablo hâlinde \"kişiler, mekânlar, zaman, duygular\" olarak sınıflandırınız. Son olarak hikâyenizdeki kişileri sizin belirleyeceğiniz farklı bir ölçüte göre yeniden gruplayınız ve ölçütünüzü açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Hikâye (en az 6 cümle, konuya uygun) 12; gerekli unsurların bulunması 10; tablo ile doğru sınıflama 16; farklı ölçütle yeniden gruplama 10; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=53, beklenen="En az 6 cümlelik, üç kişi, iki mekân, bir zaman ve iki duygu içeren hikâye; unsurları doğru sınıflayan tablo; kişileri yeni bir ölçütle gruplayan açıklama.", cevap_mm=130))
bitir(6, K, MET, H, "T6_O12", "Sınıflandırma", S, O, kok)
