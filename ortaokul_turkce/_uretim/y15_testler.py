"""T.Y.5.15 · Uygun bağlantı ifadelerini kullanabilme · Test 01 (20) + OYSS 01 (5).
Sıralama, sebep-sonuç, zıtlık, ekleme, koşul, amaç, zaman ilişkisi kuran bağlantı ifadeleri."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.5.15"; MET = "Uygun bağlantı ifadelerini kullanabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · bağlantı ifadeleri"
ETIKETLI = {v: None for v in ["V01", "V02", "V03", "V04", "V05", "V07"]}
TARIF = {
 "V01": "Dört resim: 1 Emre saksıya tohum ekiyor; 2 suluyor; 3 filiz çıkmış; 4 çiçek açmış bitkinin yanında gülümsüyor.",
 "V02": "İki resim: 1 pencereden bakan Zeynep, dışarıda sağanak yağmur; 2 Zeynep şemsiyesini açmış, yağmurda yürüyor.",
 "V03": "İki resim: 1 Elif çantasıyla durağa koşuyor, otobüs durakta; 2 Elif durakta nefes nefese, otobüs uzaklaşmış.",
 "V04": "İki resim: 1 Defne gitar çalıyor; 2 Defne şövale önünde resim yapıyor.",
 "V05": "İki resim: 1 sulanan saksıdaki çiçek açmış, yanında sulama kabı ve yeşil onay işareti; 2 sulanmayan saksıdaki bitki solmuş, toprak çatlak, kırmızı çarpı.",
 "V06": "Ali odasında kumbarasına bozuk para atıyor; düşünce balonunda bisiklet.",
 "V07": "İki resim: 1 okul bahçesinde duvar saati 15.30'u gösteriyor, zil çalıyor; 2 Ali ve Zeynep okul kapısından koşarak çıkıyor.",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
RR = "Resimleri inceleyiniz.\n\n"; R = "Resmi inceleyiniz.\n\n"
def B(D, cumle, sec, cev, ilke, aciklama, celd, beceri, mantik, v, z="O"):
    return Q(z, ["görselli", "metin", "boşluk"], "resim", RR + D + "\n\n\"" + cumle + "\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>", sec, cev, ilke, aciklama, "Doğru cevap A'dır.", celd, beceri=beceri, mantik=mantik, **V(v))
S = []
S.append(Q("K", ["görselli", "metin", "sıralama"], "resim", RR + "Emre resimlerdeki olayları anlatan bir paragraf yazacak.\n\n<b>Emre'nin olayların sırasını göstermek için kullanacağı bağlantı ifadeleri hangi sırayla gelmelidir?</b>",
  ["Önce - Ardından - Bir hafta sonra - Sonunda", "Sonunda - Önce - Ardından - Bir hafta sonra", "Ama - Çünkü - Eğer - Bu yüzden", "Ardından - Sonunda - Önce - Bir hafta sonra"], "A", "Sıralama bildiren bağlantı ifadeleri olayların oluş sırasını gösterir.", "Ekme (önce), sulama (ardından), filiz (bir hafta sonra), çiçek (sonunda).", "Doğru cevap A'dır.",
  {"B": "Eksik adım: sıra bozulmuştur.", "C": "Karıştırılan kavram: sıralama bildirmez.", "D": "Eksik adım: sıra bozulmuştur."}, beceri="sıralama", mantik="K14 sıralama", **V("V01")))
S.append(B("Resimler Zeynep'in bir gününü göstermektedir.", "Dışarıda sağanak yağmur yağıyordu, ________ Zeynep şemsiyesini alıp öyle çıktı.", ["bu yüzden", "ama", "eğer", "önce"], "A", "Sebep-sonuç ilişkisi \"bu yüzden, bu nedenle\" gibi ifadelerle kurulur.", "Yağmur yağması, şemsiye almanın sebebidir.", {"B": "Karıştırılan kavram: zıtlık bildirir.", "C": "Karıştırılan kavram: koşul bildirir.", "D": "Karıştırılan kavram: sıralama bildirir."}, "sebep-sonuç", "K8 boşluk", "V02", "K"))
S.append(B("Resimler Elif'in sabahını göstermektedir.", "Elif durağa var gücüyle koştu ________ otobüse yetişemedi.", ["ama", "çünkü", "bu yüzden", "ve"], "A", "Beklenenin tersi bir sonuç zıtlık bildiren \"ama, fakat, ancak\" ile bağlanır.", "Koşmak yetişmeyi gerektirirdi; ama Elif yetişemedi.", {"B": "Karıştırılan kavram: sebep bildirir.", "C": "Karıştırılan kavram: sonuç bildirir.", "D": "Karıştırılan kavram: ekleme bildirir, zıtlığı yansıtmaz."}, "zıtlık", "K8 boşluk", "V03"))
S.append(Q("K", ["görselli", "metin", "ilişki adı"], "resim", RR + "\"Defne gitar çalmayı seviyor; üstelik resim yapmaktan da çok hoşlanıyor.\"\n\n<b>Bu cümledeki \"üstelik\" sözcüğünün kurduğu anlam ilişkisi ve bu ilişkiyi kuran başka bir ifade aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
  ["Ekleme · ayrıca", "Zıtlık · ama", "Sebep · çünkü", "Koşul · eğer"], "A", "Ekleme ilişkisi \"ayrıca, hem de, üstelik\" gibi ifadelerle kurulur.", "Defne iki etkinliği de yapmaktadır; ikinci bilgi birinciye eklenmiştir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: zıtlık yoktur.", "C": "Karıştırılan kavram: sebep yoktur.", "D": "Karıştırılan kavram: koşul yoktur."}, beceri="ekleme", mantik="K5b ilişki adı", **V("V04")))
S.append(B("Resimler iki saksıyı göstermektedir.", "Bitkiyi düzenli sularsan çiçek açar; ________ sulamazsan solar.", ["eğer", "çünkü", "ayrıca", "önce"], "A", "Koşul ilişkisi \"eğer, -sa/-se\" ile kurulur.", "Bitkinin solması sulanmama koşuluna bağlıdır.", {"B": "Karıştırılan kavram: sebep bildirir.", "C": "Karıştırılan kavram: ekleme bildirir.", "D": "Karıştırılan kavram: sıralama bildirir."}, "koşul", "K8 boşluk", "V05", "Z"))
S.append(Q("O", ["görselli", "metin", "amaç"], "resim", R + "<b>Resimdeki durumu amaç ilişkisiyle anlatan cümle hangisidir?</b>",
  ["Ali, bisiklet almak için kumbarasına para atıyor.", "Ali kumbarasına para attı, sonra uyudu.", "Ali para biriktiriyor ama bisikleti var.", "Ali kumbarasına para atarsa uyur."], "A", "Amaç ilişkisi \"için, -mak üzere\" gibi ifadelerle kurulur.", "Para biriktirmenin amacı bisiklet almaktır (düşünce balonu).", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sıralamadır.", "C": "Ters ilişki: resimle çelişir.", "D": "Karıştırılan kavram: koşul ilgisizdir."}, beceri="amaç", mantik="K2 belirleme", **V("V06")))
S.append(B("Resimler okulun bitiş saatini göstermektedir.", "Saat 15.30'da zil ________ Ali ile Zeynep okul kapısından koşarak çıktı.", ["çalar çalmaz", "çalsa da", "çalarsa", "çalmadan önce"], "A", "Zaman ilişkisi \"-ınca, -ır -maz, -dığında\" gibi ifadelerle kurulur.", "\"Çalar çalmaz\" iki olayın hemen ardı ardına olduğunu bildirir.", {"B": "Karıştırılan kavram: zıtlık bildirir.", "C": "Karıştırılan kavram: koşul bildirir; olay gerçekleşmiştir.", "D": "Ters ilişki: sıra tersine döner."}, "zaman", "K8 boşluk", "V07", "Z"))
S.append(Q("K", ["görselli", "metin", "eşleştirme"], "resim", RR + "Bağlantı ifadeleri:\na) bu yüzden  b) ama  c) ayrıca\n\nCümleler:\n1. Elif koştu ___ otobüsü kaçırdı.\n2. Yağmur yağıyordu ___ şemsiye aldı.\n3. Defne gitar çalıyor ___ resim de yapıyor.\n\n<b>Bağlantı ifadeleri cümlelerle nasıl eşleştirilmelidir?</b>",
  ["a-2, b-1, c-3", "a-1, b-2, c-3", "a-3, b-1, c-2", "a-2, b-3, c-1"], "A", "Her bağlantı ifadesi belirli bir anlam ilişkisi kurar.", "Sonuç \"bu yüzden\" (2), zıtlık \"ama\" (1), ekleme \"ayrıca\" (3).", "Doğru eşleştirme A'dadır.",
  {"B": "Karıştırılan kavram: sebep ile zıtlık yer değiştirmiştir.", "C": "Karıştırılan kavram: ekleme yanlış yerdedir.", "D": "Karıştırılan kavram: zıtlık ile ekleme yer değiştirmiştir."}, beceri="ilişki türleri", mantik="K6 eşleştirme", **V("V03")))
S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", RR + "<b>Resimlerdeki olayları anlatan aşağıdaki cümlelerden hangisinde bağlantı ifadesi <u>yanlış</u> kullanılmıştır?</b>",
  ["Emre tohumu ekti, çünkü çiçek açtı.", "Emre önce tohumu ekti, sonra suladı.", "Emre bitkisini her gün suladığı için çiçek açtı.", "Bir hafta sonra toprakta küçük bir filiz belirdi."], "A", "Bağlantı ifadesi cümleler arasındaki gerçek ilişkiye uygun olmalıdır.", "Çiçek açması ekmenin sebebi değil, sonucudur; \"çünkü\" yanlış kullanılmıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: sıralama doğrudur.", "C": "Doğru görünen yanlış sanma: sebep doğrudur.", "D": "Doğru görünen yanlış sanma: zaman doğrudur."}, beceri="ilişki denetimi", mantik="K3 olumsuz", **V("V01")))
S.append(Q("O", ["görselli", "metin", "birleştirme"], "resim", RR + "\"Bitkiyi suladım. Bitki çiçek açtı.\"\n\n<b>Bu iki cümle resimlere uygun bir bağlantı ifadesiyle nasıl birleştirilir?</b>",
  ["Bitkiyi suladığım için çiçek açtı.", "Bitkiyi suladım ama çiçek açtı.", "Bitki çiçek açtığı için onu suladım.", "Bitkiyi sulasam da çiçek açtı."], "A", "Cümleler birleştirilirken aralarındaki ilişki korunur.", "Sulamak çiçek açmanın sebebidir (1. resim).", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: zıtlık yoktur.", "C": "Ters ilişki: sebep-sonuç yer değiştirmiştir.", "D": "Karıştırılan kavram: karşıtlık bildirir."}, beceri="cümle birleştirme", mantik="Tip3d dönüştürme", **V("V05")))
S.append(Q("K", ["metin", "paragraf", "boşluk"], "metin", "\"Kaan sabah geç uyandı. ________ kahvaltı yapmadan okula koştu.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
  ["Bu nedenle", "Ayrıca", "Ama", "Eğer"], "A", "Sebep-sonuç ilişkisi kuran ifadeler cümleleri anlamca bağlar.", "Geç uyanması, kahvaltı yapmadan koşmasının sebebidir.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: ekleme bildirir.", "C": "Karıştırılan kavram: zıtlık bildirir.", "D": "Karıştırılan kavram: koşul bildirir."}, beceri="sebep-sonuç", mantik="K8b metin boşluk", baglam=False))
S.append(Q("O", ["metin", "paragraf", "öncüllü"], "metin", "\"Deniz çok dalgalıydı; (I) bu yüzden yüzmeye girmedik. (II) Ama kumdan kale yaptık. (III) Çünkü güneş batıyordu.\"\n\n<b>Numaralanmış bağlantı ifadelerinden hangileri doğru kullanılmıştır?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "Bağlantı ifadesi önceki cümleyle anlam ilişkisine uygun olmalıdır.", "Dalga yüzmemenin sebebidir (I doğru). Yüzmedik ama kale yaptık; zıtlık uygundur (II). Güneşin batması kale yapmanın sebebi değildir (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"B": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlıştır.", "D": "Ters ilişki: III yanlıştır."}, beceri="ilişki denetimi", mantik="K1 öncüllü", sabit_sira=True, baglam=False))
S.append(Q("Z", ["metin", "paragraf", "hata bulma"], "metin", "(1) Hafta sonu dedemlerin köyüne gittik. (2) Önce bahçedeki ağaçları suladık. (3) Ardından tavuklara yem verdik. (4) Ama akşam olunca eve döndük.\n\n<b>Numaralı cümlelerin hangisinde bağlantı ifadesi uygun değildir?</b>",
  ["1", "2", "3", "4"], "D", "Bağlantı ifadeleri olaylar arasındaki gerçek ilişkiyi yansıtmalıdır.", "Akşam eve dönmek önceki olaylarla zıtlık kurmaz; \"Ama\" yerine \"Sonunda\" ya da \"Akşam olunca\" denmelidir.", "Doğru cevap 4'tür.",
  {"A": "Doğru görünen yanlış sanma: bağlantı ifadesi yoktur.", "B": "Doğru görünen yanlış sanma: sıralama doğrudur.", "C": "Doğru görünen yanlış sanma: sıralama doğrudur."}, beceri="ilişki denetimi", mantik="K10 hata bulma", baglam=False))
S.append(Q("K", ["metin", "paragraf", "anlam"], "metin", "\"Ödevini bitirir bitirmez parka koştu.\"\n\n<b>Bu cümledeki \"-ir -mez\" yapısının kurduğu ilişki aşağıdakilerden hangisidir?</b>",
  ["Zaman: bir iş biter bitmez diğerinin hemen başlaması", "Koşul: ödevi bitirirse parka gideceği", "Zıtlık: ödevini bitirmesine rağmen parka gitmesi", "Amaç: ödevi parka gitmek için yapması"], "A", "\"-ır -maz\" yapısı iki eylemin hemen ardı ardına olduğunu bildirir.", "Ödev biter bitmez, hemen ardından parka koşmuştur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: koşul -sa ile kurulur.", "C": "Karıştırılan kavram: zıtlık yoktur.", "D": "Karıştırılan kavram: amaç \"için\" ile kurulur."}, beceri="zaman", mantik="K5 çok sütunlu", baglam=False))
S.append(Q("O", ["metin", "paragraf", "görüş"], "metin", "\"Kitabı çok sevdim. Kitap çok kalındı.\" cümleleri için öğrenciler şunları önerdi:\nSelin: \"'Kitap çok kalındı ama çok sevdim.' dersek zıtlık kurarız.\"\nBerk: \"'Kitabı çok sevdim, üstelik çok kalındı.' dersek ekleme yaparız.\"\nEce: \"'Kitap çok kalın olduğu için çok sevdim.' dersek anlam en doğru biçimde aktarılır.\"\n\n<b>Hangi öğrencilerin önerileri bağlantı ifadesini doğru kullanır?</b>",
  ["Selin ve Berk", "Yalnız Selin", "Berk ve Ece", "Selin, Berk ve Ece"], "A", "Bağlantı ifadesi, iki cümle arasındaki ilişkiyi doğru yansıtmalıdır.", "Selin zıtlık, Berk ekleme ilişkisini doğru kurmuştur. Ece kalınlığı sevmenin sebebi yaparak anlamı çarpıtmıştır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: Berk de doğrudur.", "C": "Ters ilişki: Ece'nin önerisi anlamı çarpıtır.", "D": "Ters ilişki: Ece'nin önerisi anlamı çarpıtır."}, beceri="ilişki seçimi", mantik="K13 görüş", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "uzun şıklı", "karar"], "metin", "Zeynep \"Okul Gezimiz\" paragrafını bağlantı ifadeleriyle daha akıcı hâle getirmek istiyor.\n\n<b>Aşağıdakilerden hangisi bu amaca en uygundur?</b>",
  ["Sabah erkenden okulda toplandık. Ardından otobüsle müzeye gittik. Müze çok kalabalıktı ama rehberimiz her şeyi sabırla anlattı. Ayrıca bize eski paraları gösterdi. Sonunda yorgun ama mutlu bir şekilde okula döndük.", "Sabah okulda toplandık. Otobüsle müzeye gittik. Müze kalabalıktı. Rehber anlattı. Eski paraları gösterdi. Okula döndük.", "Sabah erkenden okulda toplandık, çünkü müzeye gittik, ama otobüs vardı, eğer rehber anlattıysa, ayrıca okula döndük.", "Müze, tarihî eserlerin sergilendiği yerdir. Müzelerde eski paralar, silahlar ve giysiler bulunur. Müzeleri gezmek bilgimizi artırır."], "A",
  "Uygun bağlantı ifadeleri cümleleri anlamca bağlar ve metni akıcı kılar.", "A'da sıralama (ardından, sonunda), zıtlık (ama) ve ekleme (ayrıca) doğru kullanılmıştır. C'de ifadeler anlamı bozar.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: bağlantı ifadesi yoktur.", "C": "Ters ilişki: ifadeler yanlış kullanılmıştır.", "D": "Doğru ama ilgisiz: gezi anlatılmamıştır."}, beceri="akıcı paragraf", mantik="Tip3k karar", baglam=False))
S.append(Q("O", ["metin", "cümle", "zıtlık"], "metin", "<b>Aşağıdaki cümlelerin hangisinde zıtlık bildiren bir bağlantı ifadesi kullanılmıştır?</b>",
  ["Hava soğuktu, buna rağmen parka gittik.", "Hava soğuk olduğu için montumu giydim.", "Önce montumu giydim, sonra çıktım.", "Hava soğuksa montunu giy."], "A", "\"Buna rağmen, ama, fakat\" zıtlık bildirir.", "Soğuğa rağmen parka gitmek, beklenene ters bir durumdur.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: sebep-sonuçtur.", "C": "Karıştırılan kavram: sıralamadır.", "D": "Karıştırılan kavram: koşuldur."}, beceri="zıtlık", mantik="K2 belirleme", baglam=False))
S.append(Q("Z", ["metin", "paragraf", "dönüştürme"], "metin", "\"Can hasta olduğu için okula gelmedi.\"\n\n<b>Bu cümlenin anlamı değişmeden aşağıdakilerden hangisiyle ifade edilebilir?</b>",
  ["Can hastaydı, bu yüzden okula gelmedi.", "Can hastaydı ama okula geldi.", "Can okula gelmezse hasta olur.", "Can okula gelmek için hasta oldu."], "A", "Aynı ilişki farklı bağlantı ifadeleriyle kurulabilir.", "\"-dığı için\" ile \"bu yüzden\" aynı sebep-sonuç ilişkisini kurar.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: anlam tersine döner.", "C": "Karıştırılan kavram: koşul anlamı bozar.", "D": "Karıştırılan kavram: amaç anlamı bozar."}, beceri="eş ilişki", mantik="Tip3d2 eş anlatım", baglam=False))
S.append(Q("K", ["görselli", "metin", "sıralama hatası"], "resim", RR + "Emre'nin yazısı: \"Sonunda tohumu saksıya ektim. Ardından suladım. Önce bitki çiçek açtı.\"\n\n<b>Emre'nin yazısındaki sorun aşağıdakilerden hangisidir?</b>",
  ["Sıralama bildiren ifadeler olayların gerçek sırasıyla uyuşmuyor.", "Yazıda hiç bağlantı ifadesi yok.", "Yazıda zıtlık bildiren ifade gereğinden fazla.", "Yazı koşul cümleleriyle yazılmış."], "A", "Sıralama ifadeleri olayların sırasını doğru yansıtmalıdır.", "Ekme ilk olaydır ama \"sonunda\" ile; çiçek açma son olaydır ama \"önce\" ile anlatılmıştır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: bağlantı ifadeleri vardır.", "C": "Doğru ama ilgisiz: zıtlık ifadesi yoktur.", "D": "Doğru ama ilgisiz: koşul yoktur."}, beceri="sıralama denetimi", mantik="K4 çıkarım", **V("V01")))

S.append(Q("O", ["görselli", "metin", "üretim"], "resim", RR + "<b>Resimlerdeki iki olayı zaman ilişkisiyle doğru biçimde birleştiren cümle hangisidir?</b>",
  ["Zil çalınca Ali ile Zeynep okul kapısından koşarak çıktı.", "Zil çaldığı hâlde Ali ile Zeynep çıkmadı.", "Ali ile Zeynep çıkarsa zil çalar.", "Ali ile Zeynep çıkmak için zili çaldı."], "A", "\"-ınca, -dığında\" zaman ilişkisi kurar.", "1. resimde zil çalar, 2. resimde çocuklar çıkar; \"çalınca\" bu sırayı bildirir.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: resimle çelişir.", "C": "Karıştırılan kavram: koşul ve sıra yanlıştır.", "D": "Karıştırılan kavram: amaç resimle uyuşmaz."}, beceri="zaman", mantik="K7 üretim", **V("V07")))

O = []
O.append(M("K", "resim", RR,
  [("a", "Resimlerdeki olayları sıralama bildiren bağlantı ifadeleri kullanarak dört cümleyle anlatınız.", "Örnek: Önce Emre saksıya tohum ekti. Ardından tohumu suladı. Birkaç gün sonra filiz çıktı. Sonunda bitki çiçek açtı.", 8),
   ("b", "Kullandığınız bağlantı ifadelerini yazınız.", "önce, ardından, birkaç gün sonra, sonunda (uygun ifadeler)", 4)],
  "a ve b doğru: 12 puan.", "a'da her cümle 2; b 4 puan.", "Sıralama ifadesi kullanılamamış.", **W("V01")))
O.append(M("O", "resim", RR,
  [("a", "Resimleri zıtlık bildiren bir bağlantı ifadesiyle tek cümlede anlatınız.", "Örnek: Elif durağa koştu ama otobüse yetişemedi.", 5),
   ("b", "Aynı durumu sebep-sonuç ilişkisi kurarak yeniden yazınız.", "Örnek: Elif evden geç çıktığı için otobüsü kaçırdı.", 5)],
  "a ve b doğru: 10 puan.", "Her cümlede uygun ifade 3, anlam 2 puan.", "İlişki kurulamamış.", **W("V03")))
O.append(M("O", "resim", RR,
  [("a", "Resimleri koşul bildiren bir cümleyle anlatınız.", "Örnek: Bitkiyi düzenli sularsak çiçek açar.", 5),
   ("b", "2. resimdeki durumu sebep-sonuç ilişkisiyle anlatınız.", "Örnek: Bitki sulanmadığı için soldu.", 5)],
  "a ve b doğru: 10 puan.", "Her cümlede uygun ifade 3, anlam 2 puan.", "İlişki kurulamamış.", **W("V05")))
O.append(M("Z", "metin", "\"(1) Dün akşam çok yağmur yağdı. (2) Sabah sokaklar su içindeydi. (3) Çizmelerimi giydim. (4) Okula yürüyerek gittim. (5) Okulda arkadaşlarımla resim yaptım.\"",
  [("a", "Cümleleri uygun bağlantı ifadeleriyle birleştirerek akıcı bir paragraf hâline getiriniz.", "Örnek: Dün akşam çok yağmur yağdığı için sabah sokaklar su içindeydi. Bu yüzden çizmelerimi giyip okula yürüyerek gittim. Okulda ise arkadaşlarımla resim yaptım.", 9),
   ("b", "Kullandığınız iki bağlantı ifadesinin hangi ilişkiyi kurduğunu yazınız.", "Örnek: \"-dığı için\" sebep-sonuç, \"bu yüzden\" sonuç, \"ise\" geçiş/karşılaştırma", 4)],
  "a ve b doğru: 13 puan.", "a'da uygun ifadeler 6, anlam bütünlüğü 3; b 4 puan.", "Birleştirme yapılamamış."))
O.append(M("Z", "resim", R + "Resimdeki Ali'nin bisiklet alma hikâyesini anlatan, en az 8 cümlelik bir yazı yazınız. Yazınızda aşağıdaki ilişkilerin her birini kuran en az bir bağlantı ifadesi kullanınız: sıralama, sebep-sonuç, zıtlık, amaç ve koşul. Kullandığınız bağlantı ifadelerinin altını çizip yanına kurdukları ilişkiyi yazınız. Yazınıza bir başlık koyunuz.",
  [], "Ölçütlerin tamamı: 55 puan.", "Başlık 3; resme uygun içerik 7; beş ilişkinin her biri için doğru bağlantı ifadesi 30 (her biri 6); ilişkilerin doğru adlandırılması 6; en az 8 cümle ve akıcılık 4; yazım-noktalama 5.", "Yazı yazılmamış.",
  puan=55, beklenen="Örnek: Ali bisiklet almak için (amaç) para biriktirmeye başladı. Önce (sıralama) harçlıklarını kumbaraya attı. Arkadaşları dondurma alırken o almadı, çünkü (sebep) bisikleti çok istiyordu. Para azalınca üzüldü ama (zıtlık) vazgeçmedi. Eğer (koşul) böyle devam ederse yazın bisikletine kavuşacaktı.", cevap_mm=130, **W("V06")))

bitir(5, K, MET, H, "T5_Y15", "Bağlantı İfadeleri", S, O, kok)
