"""6 · T.O.6.8 · Basit çıkarımlar yoluyla metnin derin anlamını belirleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.6.8"; MET = "Metnin derin anlamını belirlemeye yönelik basit çıkarımlar yapabilme"
H = "2. Tema Bağımsızlık Yolu · 6-12. hafta · basit çıkarım"
GK = "/mnt/project-files/gorseller/turkce/6/T.O.6.8/"
ETIKETLI = {"V01": None}
TARIF = {
 "V01": "Üç numaralı kare: 1. karede Elif tavan arasında eski bir kutuya eğiliyor; 2. karede Elif kutudan çıkan madalyayı ve sararmış kâğıdı dedesine gösteriyor; 3. karede oturan dedenin gözünden yaş süzülüyor, madalyayı Elif'e uzatıyor.",
 "V02": "Karlı dağ yolunda uzun bir kağnı kafilesi; kafilenin yanında yaşlı bir kadın yürüyor, arkada iki çocuk; kar yağıyor, ufukta güneş doğuyor.",
 "V03": "Okul koridorunda panoya altı Türk bayrağı resmi asılmış, üstte kırmızı süs şeridi; Can merdivende panoya bir bayrak yerleştiriyor, Zeynep aşağıdan bakıyor; duvarda yaprağı boş bir takvim.",
 "V04": "Yağmurlu bir akşam, loş odada Can masada başını eğmiş oturuyor; raftaki çerçevede asker üniformalı bir fotoğraf; pencerede yağmur damlaları.",
 "V05": "Sütun grafik: okul kütüphanesinden ödünç alınan tarih ve kahramanlık kitabı sayısı: Eylül 8, Ekim (müze gezisi) 21, Kasım 25.",
 "V06": "Askerî müzede Ali eğilip büyük eski bir topun tekerleğine bakıyor; Zeynep ortada duruyor; Emre camlı vitrindeki kalpaklı asker üniformasına bakıyor.",
 "V07": "Harita: kıyıdaki gemiden başlayan kesikli yol, kağnı simgeleriyle köyden ve dağ geçidinden geçerek iç bölgedeki bayraklı şehre ulaşıyor; yol üzerinde dört işaret.",
}
kok, SET, V, W = kur(6, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
G1 = "Bir okulun 6. sınıf öğrencileri Ekim ayında askerî müzeye gezi yaptı. Grafikte üç ayda okul kütüphanesinden ödünç alınan tarih ve kahramanlık kitabı sayıları verilmiştir."
M7 = "Kurtuluş Savaşı'nda cephane, kıyıdaki limanlardan iç bölgelere kağnılarla taşınmıştır.\n\n"
S = []
S.append(Q("K", ["görselli", "çizgi roman", "duygu"], "resim", R + "<b>3. karede dedenin gözünden yaş süzülmesinden hangi sonuç çıkarılabilir?</b>",
  ["Madalya, dedenin geçmişiyle ilgili duygusal bir değer taşımaktadır.", "Dede, Elif'in kutuyu açmasına çok kızmıştır.", "Madalya yeni satın alınmış bir süs eşyasıdır.", "Dedenin gözü ağrımaktadır."], "A", "Basit çıkarımda davranış ve ayrıntılardan söylenmeyen anlam bulunur.", "Eski kutu, sararmış kâğıt ve dedenin gözyaşı geçmişe ait değerli bir anıyı gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dede madalyayı Elif'e uzatmaktadır.", "C": "Ters ilişki: kutu eskidir.", "D": "Doğru ama ilgisiz: yüzeysel yorumdur."}, beceri="duygu çıkarımı", mantik="K6 neden", **V("V01")))
S.append(Q("O", ["görselli", "çizgi roman", "ipucu"], "resim", R + "<b>Madalyanın uzun süre saklandığını gösteren en güçlü ipuçları hangileridir?</b>",
  ["Kutunun tavan arasında bulunması ve kâğıdın sararmış olması", "Elif'in sarı kazak giymesi", "Dedenin sandalyede oturması", "Madalyanın kurdeleli olması"], "A", "Çıkarım, ilgili ayrıntılara dayanır.", "Tavan arası ve sararmış kâğıt zamanın geçtiğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: ilgisizdir.", "C": "Doğru ama ilgisiz: ilgisizdir.", "D": "Eksik adım: süreyi göstermez."}, beceri="ipucu seçme", mantik="K4b ipucu", **V("V01")))
S.append(Q("K", ["görselli", "metin resmi", "koşul"], "resim", R + "<b>Resimden kafilenin yolculuğuyla ilgili hangi çıkarım yapılabilir?</b>",
  ["Yolculuk; soğuk, karlı ve zorlu koşullarda yapılmaktadır.", "Kafile yaz tatiline gitmektedir.", "Yolculuk kısa ve rahattır.", "Kafilede yalnızca askerler vardır."], "A", "Görseldeki ortam ayrıntıları koşulları gösterir.", "Kar, dağ yolu ve uzun kafile zorluğu anlatır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kış mevsimidir.", "C": "Ters ilişki: kafile uzundur, yol zordur.", "D": "Grafik okuma hatası: yaşlı kadın ve çocuklar vardır."}, beceri="koşul çıkarımı", mantik="K4 çıkarım", **V("V02")))
S.append(Q("Z", ["görselli", "metin resmi", "sembol"], "resim", R + "<b>Resimde ufukta doğan güneşin derin anlamı en uygun biçimde hangisidir?</b>",
  ["Zorluklara rağmen yeni ve aydınlık günlere duyulan umut", "Havanın birazdan çok ısınacağı", "Kafilenin batıya gittiği", "Yolculuğun öğle saatinde yapıldığı"], "A", "Doğan güneş edebî anlatımda umudu ve yeni başlangıcı simgeler.", "Zor yolculuğun ufkunda güneş doğmaktadır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: gerçek anlamdır.", "C": "Doğru ama ilgisiz: yön çıkarımı yapılamaz.", "D": "Ters ilişki: güneş doğmaktadır, sabahtır."}, beceri="sembol çıkarımı", mantik="K7b mecaz", **V("V02")))
S.append(Q("O", ["görselli", "pano", "olay"], "resim", R + "<b>Resimdeki ipuçlarına göre okulda hangi hazırlığın yapıldığı çıkarılabilir?</b>",
  ["Millî bir bayram ya da anma töreni hazırlığı", "Okulun yılsonu spor şenliği", "Kütüphanenin kitap sayımı", "Okul bahçesinin temizliği"], "A", "Birden çok ipucu birleştirilerek olay çıkarılır.", "Bayrak resimleri, süs şeridi ve panoya eklenen bayrak millî bir kutlamayı gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: spor ipucu yoktur.", "C": "Doğru ama ilgisiz: kitap yoktur.", "D": "Doğru ama ilgisiz: bahçe yoktur."}, beceri="olay çıkarımı", mantik="K2 belirleme", **V("V03")))
S.append(Q("O", ["görselli", "metin resmi", "duygu"], "resim", R + "<b>Resimdeki ayrıntılara göre Can'ın o anki duygu durumu en çok hangisidir?</b>",
  ["Özlem ve hüzün", "Neşe ve coşku", "Öfke ve kızgınlık", "Merak ve heyecan"], "A", "Ortam ve beden dili duyguyu yansıtır.", "Loş ışık, yağmur, eğik baş ve asker fotoğrafı özlemi düşündürür.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ortam kasvetlidir.", "C": "Karıştırılan kavram: öfke ipucu yoktur.", "D": "Karıştırılan kavram: heyecan ipucu yoktur."}, beceri="ortamdan duygu", mantik="K11 duygu", **V("V04")))
S.append(Q("Z", ["görselli", "metin resmi", "olumsuz"], "resim", R + "<b>Bu resimle ilgili aşağıdaki çıkarımlardan hangisi <u>yapılamaz</u>?</b>",
  ["Fotoğraftaki kişinin Can'ın babası olduğu kesin olarak bellidir.", "Can'ın yalnız ve düşünceli olduğu söylenebilir.", "Hava yağmurludur.", "Raftaki fotoğrafta asker üniformalı biri vardır."], "A", "Çıkarım ipuçlarıyla sınırlıdır; kesin olmayan bilgi kesinmiş gibi söylenemez.", "Fotoğrafın kime ait olduğu resimde belirtilmemiştir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: yapılabilir.", "C": "Ters ilişki: yapılabilir.", "D": "Ters ilişki: yapılabilir."}, beceri="çıkarımın sınırı", mantik="K3 olumsuz", **V("V04")))
S.append(Q("K", ["grafikli", "metin", "veri"], "grafik", G1 + "\n\n<b>Grafiğe göre müze gezisinin öğrencilerin okuma ilgisine etkisi için hangisi söylenebilir?</b>",
  ["Gezinin ardından tarih ve kahramanlık kitaplarına ilgi artmıştır.", "Geziden sonra öğrenciler hiç kitap okumamıştır.", "Gezi, okuma ilgisini azaltmıştır.", "Üç ayda da aynı sayıda kitap alınmıştır."], "A", "Grafikteki değişim bir sonuca bağlanır.", "Eylül 8, Ekim 21, Kasım 25: sürekli artış vardır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: kitap alınmıştır.", "C": "Ters ilişki: artış vardır.", "D": "Grafik okuma hatası: sayılar farklıdır."}, beceri="grafikten çıkarım", mantik="K12 grafik", **V("V05")))
S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Kasım ayında ödünç alınan kitap sayısı, Eylül ayındakinden kaç fazladır?</b>",
  ["17", "13", "4", "25"], "A", "İki değerin farkı alınır.", "25 - 8 = 17", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: Ekim ile Eylül farkıdır.", "C": "Karıştırılan kavram: Kasım ile Ekim farkıdır.", "D": "Karıştırılan kavram: Kasım değeridir."}, beceri="grafik hesap", mantik="K15 hesap", **V("V05")))
S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G1 + "\n\nI. Gezi ayında alınan kitap sayısı, bir önceki ayın iki katından fazladır.\nII. Üç ayda toplam 54 kitap ödünç alınmıştır.\nIII. Kasım ayındaki artış, Ekim ayındaki artıştan fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Yargılar grafik değerleriyle sınanır.", "21 > 16 (I doğru). 8 + 21 + 25 = 54 (II doğru). Kasım artışı 4, Ekim artışı 13 (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Aşırı genelleme: III yanlıştır.", "D": "Aşırı genelleme: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
S.append(Q("K", ["görselli", "müze", "ilgi"], "resim", R + "Resimde turuncu tişörtlü çocuk Ali, ortadaki kız Zeynep, yeşil çizgili tişörtlü çocuk Emre'dir.\n\n<b>Resme göre öğrencilerin müzede ilgilendikleri şeyler için hangisi doğrudur?</b>",
  ["Ali topun tekerleğiyle, Emre vitrindeki asker üniformasıyla ilgilenmektedir.", "Ali üniformayla, Emre topla ilgilenmektedir.", "Üç öğrenci de yalnızca topa bakmaktadır.", "Emre müzeden çıkmak üzeredir."], "A", "Bakış yönü ve beden duruşu ilgiyi gösterir.", "Ali eğilip tekerleğe bakıyor; Emre vitrine dönük.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: ilgi alanları yer değiştirmiştir.", "C": "Aşırı genelleme: farklı yerlere bakmaktadırlar.", "D": "Doğru ama ilgisiz: ipucu yoktur."}, beceri="davranıştan çıkarım", mantik="K4c görsel ipucu", **V("V06")))
S.append(Q("O", ["görselli", "müze", "amaç"], "resim", R + "<b>Okulların öğrencileri askerî müzelere götürmesinin en önemli amacı hangisi olabilir?</b>",
  ["Öğrencilerin geçmişte verilen bağımsızlık mücadelesini somut eşyalarla tanıması", "Öğrencilerin eski topları onarmayı öğrenmesi", "Öğrencilerin üniforma satın alması", "Okulun ders saatlerini kısaltması"], "A", "Bir etkinliğin amacı, içeriğinden çıkarılır.", "Müzede savaşta kullanılan top ve üniforma sergilenmektedir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: amaç bu değildir.", "C": "Doğru ama ilgisiz: satış yoktur.", "D": "Doğru ama ilgisiz: amaçla ilgisi yoktur."}, beceri="amaç çıkarımı", mantik="K13 amaç", **V("V06")))
S.append(Q("Z", ["görselli", "harita", "çıkarım"], "resim", R + M7 + "<b>Haritadaki yol ve simgelerden hangi sonuca ulaşılabilir?</b>",
  ["Cephane, kıyıdan iç bölgedeki şehre köy ve dağ geçidinden geçilerek kağnılarla taşınmıştır.", "Cephane gemiyle doğrudan şehrin içine getirilmiştir.", "Kağnılar dağ geçidini kullanmadan düz bir ovadan geçmiştir.", "Yolculuk iç bölgeden kıyıya doğru yapılmıştır."], "A", "Harita simgeleri ve bilgi metni birleştirilerek çıkarım yapılır.", "Yol gemiden başlar, kağnılarla köy ve dağdan geçip bayraklı şehre ulaşır.", "Doğru cevap A'dır.",
  {"B": "Grafik okuma hatası: gemi kıyıda kalmıştır.", "C": "Grafik okuma hatası: yol dağdan geçer.", "D": "Ters ilişki: yön tersine çevrilmiştir."}, beceri="harita yorumu", mantik="K12b şema", **V("V07")))
S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "\"Şerife Bacı, kucağındaki bebeğini bir an bile yere bırakmadan, kağnıdaki cephane sandıklarının üstüne kendi yorganını örttü. Kar, sandıkları ıslatmamalıydı. O gece bebeğiyle birlikte soğuktan titrerken yüzünde yine de bir tebessüm vardı.\"\n\n<b>Bu metinden yapılabilecek en kapsamlı çıkarım hangisidir?</b>",
  ["Şerife Bacı, cephanenin cepheye sağlam ulaşmasını kendi rahatından üstün tutmuş; bu fedakârlığı ona üzüntü değil, görevini yapmanın huzurunu yaşatmıştır.", "Şerife Bacı'nın yorganı çok büyük olduğu için sandıkları kolayca örtmüştür.", "Şerife Bacı soğuktan hiç etkilenmemiş, o gece rahatça uyumuştur.", "Şerife Bacı, cephanenin ıslanmasının önemli olmadığını düşünmüştür."], "A", "Derin anlam; davranışların nedeni ve duygular birleştirilerek bulunur.", "Yorganını sandıklara örtmesi fedakârlık, titrerken gülümsemesi görev bilincinin huzurunu gösterir.", "Doğru cevap A'dır.",
  {"B": "Doğru ama ilgisiz: yüzeysel ayrıntıdır.", "C": "Ters ilişki: soğuktan titremiştir.", "D": "Ters ilişki: ıslanmasını önlemiştir."}, beceri="metinden derin anlam", mantik="K5b gerekçe"))
S.append(Q("O", ["metin", "olumsuz", "yanlış seçim"], "metin", "\"Kapı açıldığında Mehmet'in elindeki karnesi titriyordu. Annesinin yüzüne bakamadı; gözlerini yere dikti.\"\n\nDört öğrenci bu metinden şu çıkarımları yaptı:\n\nEge: \"Mehmet heyecanlı ya da tedirgindir.\"\nNil: \"Mehmet karnesinden emin değildir.\"\nBerk: \"Mehmet'in karnesindeki bütün notlar yüksektir ve çok mutludur.\"\nAda: \"Mehmet annesinin tepkisinden çekinmektedir.\"\n\n<b>Hangi öğrencinin çıkarımı metne <u>dayanmamaktadır</u>?</b>",
  ["Berk", "Ege", "Nil", "Ada"], "A", "Çıkarım metindeki ipuçlarıyla tutarlı olmalıdır.", "Titreyen el ve yere bakan gözler mutluluğu değil tedirginliği gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: dayanır.", "C": "Ters ilişki: dayanır.", "D": "Ters ilişki: dayanır."}, beceri="dayanaksız çıkarım", mantik="K3b yanlış seçim", baglam=False))
S.append(Q("K", ["metin", "boşluk", "çıkarım"], "metin", "\"Zeynep sınavdan çıkınca çantasını havaya fırlattı, koşarak arkadaşlarına sarıldı. Belli ki ----.\"\n\n<b>Boşluğa gelebilecek en uygun çıkarım hangisidir?</b>",
  ["sınavının iyi geçtiğini düşünüyordu", "sınavda çok zorlanmıştı", "arkadaşlarına küsmüştü", "çantası çok ağırdı"], "A", "Davranış ipuçlarından duruma dair çıkarım yapılır.", "Çantayı havaya atmak ve sarılmak sevinç gösterir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: sevinç vardır.", "C": "Ters ilişki: sarılmıştır.", "D": "Doğru ama ilgisiz: yüzeysel yorumdur."}, beceri="boşluğa çıkarım", mantik="K9 boşluk doldurma", baglam=False))
S.append(Q("K", ["metin", "düzeltme", "yanlış düşünce"], "metin", "Ozan şöyle diyor: \"Bir metinde yazmayan hiçbir şeyi düşünemeyiz; metin ne diyorsa yalnızca odur.\"\n\n<b>Ozan'ın düşüncesi hangi biçimde düzeltilirse doğru olur?</b>",
  ["\"Metindeki ipuçlarını birleştirerek açıkça yazılmayan anlamları da çıkarabiliriz.\"", "\"Metinde yazmayan her şeyi istediğimiz gibi uydurabiliriz.\"", "\"Metni anlamak için yalnızca başlığı okumak yeterlidir.\"", "\"Metinlerin derin anlamı yoktur.\""], "A", "Çıkarım, ipuçlarına dayalı akıl yürütmedir.", "A, ipucuna dayanan çıkarımı anlatır.", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: çıkarım uydurma değildir.", "C": "Eksik adım: metin okunmamıştır.", "D": "Ters ilişki: derin anlam vardır."}, beceri="yanlış düşünceyi düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("O", ["metin", "öncüllü", "kural"], "metin", "I. Basit çıkarım, metindeki ipuçlarına dayanır.\nII. Kişilerin davranışları, duygularıyla ilgili ipucu verebilir.\nIII. Çıkarım yaparken metindeki bilgilerle çelişen yorumlar da kabul edilir.\n\n<b>Hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "A", "Çıkarım metinle tutarlı olmalıdır.", "I ve II doğrudur; III yanlıştır.", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlıştır.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="çıkarım bilgisi", mantik="K1b öncüllü", sabit_sira=True, baglam=False))
S.append(Q("Z", ["metin", "eşleştirme", "ipucu-çıkarım"], "metin", "I. \"Dedem saatine bakıp kapıya doğru birkaç kez yürüdü.\"\nII. \"Ayşe tabağındaki yemeğe dokunmadan kalktı.\"\nIII. \"Çocuklar parmak uçlarında yürüyüp fısıldaşıyordu.\"\n\n<b>Cümleler ile yapılabilecek çıkarımların doğru eşleştirilmesi hangisidir?</b>",
  ["I: birini sabırsızlıkla bekliyor · II: iştahı yok ya da üzgün · III: birini uyandırmak istemiyorlar", "I: iştahı yok ya da üzgün · II: birini sabırsızlıkla bekliyor · III: birini uyandırmak istemiyorlar", "I: birini sabırsızlıkla bekliyor · II: birini uyandırmak istemiyorlar · III: iştahı yok ya da üzgün", "I: birini uyandırmak istemiyorlar · II: iştahı yok ya da üzgün · III: birini sabırsızlıkla bekliyor"], "A", "Her davranış kendi ipucuna göre yorumlanır.", "Saate bakıp kapıya yürümek bekleyişi, yemeğe dokunmamak iştahsızlığı, fısıldaşmak sessiz olma isteğini gösterir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: I ile II karışmıştır.", "C": "Karıştırılan kavram: II ile III karışmıştır.", "D": "Karıştırılan kavram: I ile III karışmıştır."}, beceri="ipucu-çıkarım eşleştirme", mantik="Tip3k eşleştirme", sabit_sira=True, baglam=False))
S.append(Q("O", ["metin", "ayırt etme", "açık-örtük"], "metin", "\"Bakkal amca, Ahmet'in uzattığı bozuk paraları saydı, sonra gülümseyerek eksik kalan kısmı kendi cebinden tamamladı.\"\n\n<b>Aşağıdakilerden hangisi metinde açıkça söylenmemiş, çıkarımla ulaşılan bir bilgidir?</b>",
  ["Bakkal amca yardımsever biridir.", "Ahmet bakkala bozuk para uzatmıştır.", "Bakkal amca paraları saymıştır.", "Bakkal amca gülümsemiştir."], "A", "Açık bilgi metinde yazar; örtük bilgi ipuçlarından çıkarılır.", "Yardımseverlik, eksik parayı tamamlamasından çıkarılır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: açık bilgidir.", "C": "Karıştırılan kavram: açık bilgidir.", "D": "Karıştırılan kavram: açık bilgidir."}, beceri="açık-örtük ayrımı", mantik="K10 ayırt etme", baglam=False))
O = []
O.append(M("K", "resim", R + "Görselde üç kare vardır: 1. karede Elif tavan arasında eski bir kutu buluyor; 2. karede kutudan çıkan madalyayı ve sararmış kâğıdı dedesine gösteriyor; 3. karede dedenin gözünden yaş süzülüyor ve madalyayı Elif'e uzatıyor.",
  [("a", "Madalyanın aile için önemiyle ilgili bir çıkarım yazınız ve iki ipucu gösteriniz.", "Madalya ailenin geçmişine ait değerli bir hatıradır · İpuçları: eski kutu, sararmış kâğıt, dedenin gözyaşı (herhangi ikisi)", 6),
   ("b", "Dedenin madalyayı Elif'e uzatmasının derin anlamını yazınız.", "Geçmişin değerlerini ve hatırasını yeni kuşağa emanet etmesi", 6)],
  "a ve b doğru: 12 puan.", "a'da çıkarım 2, her ipucu 2; b 6 puan.", "Çıkarım yapılamamış.", **W("V01")))
O.append(M("O", "resim", R + "Görselde karlı dağ yolunda uzun bir kağnı kafilesi, yanında yaşlı bir kadın ve arkada iki çocuk yürüyor; ufukta güneş doğuyor.",
  [("a", "Yolculuğun koşullarıyla ilgili iki çıkarım yazınız.", "Kış/soğuk havada yapılıyor; yol uzun ve zorludur; kadın ve çocuklar da yük taşımaya katılmıştır (herhangi ikisi)", 6),
   ("b", "Doğan güneşin resme kattığı anlamı yazınız.", "Zorluklara rağmen umut, kurtuluş ve aydınlık günlerin geleceği", 6)],
  "a ve b doğru: 12 puan.", "a'da her çıkarım 3; b 6 puan.", "Çıkarım yapılamamış.", **W("V02")))
O.append(M("O", "grafik", G1,
  [("a", "Eylül'den Kasım'a ödünç alınan kitap sayısındaki toplam artışı hesaplayınız.", "25 - 8 = 17", 6),
   ("b", "Grafiğe dayanarak müze gezisinin öğrenciler üzerindeki etkisini bir çıkarımla yazınız.", "Gezi öğrencilerin tarihe ilgisini artırmış, bu ilgi gezi sonrasında da sürmüştür.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6 puan.", "Grafik okunamamış.", **W("V05")))
O.append(M("Z", "resim", R + "Görselde yağmurlu bir akşam, loş odada Can masada başını eğmiş oturuyor; raftaki çerçevede asker üniformalı birinin fotoğrafı var.",
  [("a", "Can'ın duygu durumunu iki ipucuyla birlikte yazınız.", "Özlem/hüzün · İpuçları: yağmur, loş ışık, eğik baş, asker fotoğrafı (herhangi ikisi)", 5),
   ("b", "Resimdeki ayrıntılardan yola çıkarak Can'ın düşünceleri hakkında, kesinlik bildirmeyen bir tahmin cümlesi yazınız.", "Örnek: Can, belki de uzakta görev yapan bir yakınını özlüyor olabilir.", 6)],
  "a ve b doğru: 11 puan.", "a'da duygu 1, her ipucu 2; b 6 puan.", "Duygu belirlenememiş.", **W("V04")))
O.append(M("Z", "metin", "Kurtuluş Savaşı yıllarında kağnılarla cephane taşıyan bir köylü kadının bir gecesini anlatan kısa bir öykü yazınız. Öykünüz en az 8 cümleden oluşsun. Kahramanınızın duygularını ve kararlılığını doğrudan söylemeyiniz; bunları davranışları, konuşmaları ve çevresindeki ayrıntılar (hava, ışık, sesler) aracılığıyla okura sezdiriniz. Öykünüze bir başlık koyunuz. Öykünüzün altına, okurun hangi ipucundan hangi çıkarımı yapmasını istediğinizi iki örnekle açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Başlık 3; konuya uygun olay örgüsü 8; duygu ve kararlılığın davranışlarla sezdirilmesi 14; ortam ayrıntıları 8; iki ipucu-çıkarım açıklaması 10; en az 8 cümle 4; yazım-noktalama 3; tutarlılık 3.", "Yazı yazılmamış.",
  puan=53, beklenen="Başlıklı; duyguları doğrudan söylemeden davranış ve ortam ayrıntılarıyla sezdiren; en az 8 cümlelik öykü ve altında iki ipucu-çıkarım açıklaması.", cevap_mm=130))
bitir(6, K, MET, H, "T6_O8", "Basit Çıkarım", S, O, kok)
