"""7 · T.O.7.6 · Görselle iletilen anlamı belirleyebilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.O.7.6"; MET = "Görselle iletilen anlamı belirleyebilme"
H = "1. Tema · 1-6. hafta · görselle iletilen anlam"
ETIKETLI = {}
TARIF = {
 "V01": "Gece yatakta yorgan altında yüzüne telefonun mavi ışığı vuran çocuk; saat 1.00; altta azalmış pil simgesi.",
 "V02": "İki kare sofra: 1'de herkesin önünde telefon, yemekten buhar çıkmıyor; 2'de telefon yok, yemek tütüyor, meyve sepeti var, aile birbirine dönük.",
 "V03": "İnfografik: damlayan musluk ve dolan bardak; ok; on bardaktan yedisi dolu; ok; takvim.",
 "V04": "Sütun grafik, yedi gün ekran süresi: 1,5; 2; 1,5; 2,5; 2; 4,5; 5 saat; 2 saatte kırmızı kesik çizgi.",
 "V05": "Dört piktogram kartı: üstü çizili telefon; dudakta parmak; üç oklu döngü; musluk altında köpüklü eller.",
 "V06": "Kırmızı-beyaz tribün, ortada dev Türk bayrağı; sahada yan yana dizilmiş iki takım.",
 "V07": "Sergi afişi: bayrağın önünde sırtında sandık taşıyan yaşlı kadın, arkasında kağnı; alt bant boş.",
 "V08": "Sırtında üst üste kutularla eğilmiş, terli Emre; arkadaşları ona yeni kutular uzatıyor; boş konuşma balonu.",
 "V09": "Şehrin üstünde kanatlı kitaplar uçuyor; aşağıda meydanda yukarı bakan çocuk ve yaşlı adam.",
 "V10": "Akış: telefondaki tek mesaj, bulut, dört ekrana çoğalan aynı mesaj, üzgün Elif.",
 "V11": "Aynı sokak iki kare: eskiden ahşap ev, taş yol, eskici arabası; bugün apartman, asfalt, kamyonet; iki karede aynı çınar.",
 "V12": "Daire grafik: ekran %40, spor %25, kitap %20, aile ziyareti %15.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + t[0].lower() + t[1:] + "\n\n" for k, t in {
"V01": "Bir kamu spotu afişi vardır: gece saat 1.00'de bir çocuk yatağında yorganın altında yüzüne mavi ışık vuran telefona bakmaktadır; afişin altında neredeyse bitmiş bir pil simgesi vardır.",
"V02": "İki karelik bir karikatür vardır: 1. karede ailenin her bireyinin önünde masada telefon durmakta, yemekten buhar çıkmamaktadır. 2. karede masada telefon yoktur, yemekten buhar çıkmakta, meyve sepeti bulunmakta ve aile bireyleri birbirine dönüp gülümsemektedir.",
"V03": "Bir infografik vardır: solda damlayan bir musluk ve altında dolan bir bardak; ok; ortada on bardaktan yedisinin dolu olduğu bir sıra; ok; sağda bir takvim yaprağı.",
"V04": "Bir öğrencinin bir haftalık günlük ekran süresini (saat) gösteren sütun grafik vardır. Sütunlar pazartesiden pazara sırasıyla 1,5; 2; 1,5; 2,5; 2; 4,5 ve 5 saattir. Grafikte 2 saat düzeyinde \"önerilen sınır\"ı gösteren kırmızı kesik bir çizgi vardır.",
"V05": "Dört bilgi işareti kartı vardır: 1 üstü çizili telefon, 2 parmağını dudağına koymuş yüz, 3 birbirini izleyen üç oktan oluşan döngü, 4 musluğun altında köpüklü eller.",
"V06": "Bir stadyum vardır: tribündeki herkes kırmızı-beyaz giyinmiştir ve ortada dev bir Türk bayrağı elden ele açılmıştır; sahada iki takım ortada yan yana dizilmiştir.",
"V07": "Bir sergi afişi vardır: şafak renkli gökyüzünde dalgalanan bayrağın önünde sırtında tahta sandık taşıyan yaşlı bir kadın ve arkasında kağnı vardır; altta karlı bir yol, afişin alt bandı boştur.",
"V08": "Tek karelik bir karikatür vardır: Emre sırtında üst üste yığılmış kutularla eğilmiş, terlemiş ve yorgun yürümektedir; arkadaşları ona gülerek yeni kutular uzatmaktadır. Emre'nin konuşma balonu boştur.",
"V09": "Bir okuma kampanyası afişi vardır: şehrin üstünde kanatlı kitaplar kuşlar gibi uçmaktadır; aşağıda meydanda bir çocuk ve yaşlı bir adam başlarını kaldırıp kitaplara bakmaktadır.",
"V10": "Bir akış infografiği vardır: solda bir telefondan çıkan tek mesaj balonu → bulut → dört ayrı ekrana çoğalan aynı mesaj → en sağda başını eğmiş, üzgün Elif.",
"V11": "Aynı sokağın iki farklı dönemi vardır: 1. karede (eski yıllar) ahşap ev, taş yol ve el arabalı eskici; 2. karede (bugün) apartman, asfalt yol ve kamyonet. İki karede de aynı köşede aynı çınar ağacı durmaktadır.",
"V12": "Bir sınıfın hafta sonu boş zaman etkinliklerini gösteren daire grafik vardır: ekran %40, spor %25, kitap okuma %20, aile ziyareti %15.",
}.items()}
def q(z, kal, v, kok_, o, veri, c, mantik, **k):
    U = "grafik" if v in ("V04", "V12") else "resim"
    return Q(z, (["grafikli"] if U == "grafik" else ["görselli"]) + kal, U, (R if U == "resim" else "") + D[v] + kok_, o, "A", "Görsel ögeler birlikte yorumlanarak ileti belirlenir.", veri, "Doğru cevap A'dır.", c, beceri="görsel iletiyi belirleme", mantik=mantik, **k, **V(v))
S = []
S.append(q("K", ["afiş"], "V01", "<b>Afişin iletmek istediği mesaj hangisidir?</b>",
  ["Gece geç saatlere kadar ekrana bakmak uykumuzu ve enerjimizi tüketir.", "Telefonların şarjı her gece doldurulmalıdır.", "Yorgan altında kitap okumak gözlere iyi gelir.", "Saatler gece daha yavaş ilerler."], "Saat 1.00, mavi ışık, bitmek üzere olan pil.",
  {"B": "Dar kapsam: pil mecazdır.", "C": "Görsel yanlış okunmuş: kitap yok.", "D": "Dayanaksız yorum."}, "K1 afiş"))
S.append(q("O", ["karikatür", "karşılaştırma"], "V02", "<b>Karikatürde iki kare arasındaki farkla verilmek istenen ileti hangisidir?</b>",
  ["Telefonlar bir kenara bırakıldığında aile içi iletişim ve paylaşım güçlenir.", "Akşam yemekleri sıcak yenmelidir.", "Meyve sağlıklı bir besindir.", "Aileler her akşam birlikte yemek yemelidir."], "1. karede telefonlar ve sessizlik, 2. karede sohbet.",
  {"B": "Dar kapsam: buhar ayrıntısıdır.", "C": "Dar kapsam: meyve ayrıntısıdır.", "D": "Dar kapsam: iki karede de birlikteler."}, "K5 karşılaştırma"))
S.append(q("Z", ["infografik"], "V03", "<b>İnfografiğin anlatmak istediği en doğru düşünce hangisidir?</b>",
  ["Damlatan küçük bir musluk zamanla büyük miktarda suyun boşa gitmesine yol açar.", "Bardaklar her gün yıkanmalıdır.", "Takvim tutmak düzenli olmayı sağlar.", "Su içmek sağlıklıdır."], "Damla → dolan bardaklar → takvim (zaman).",
  {"B": "Dayanaksız yorum.", "C": "Dar kapsam: takvim süreyi gösterir.", "D": "Dayanaksız yorum."}, "K2 infografik"))
S.append(q("K", ["grafik"], "V04", "\n\n<b>Grafiğe göre öğrencinin önerilen sınırı aştığı günler hangileridir?</b>",
  ["Perşembe, cumartesi ve pazar", "Yalnızca cumartesi ve pazar", "Pazartesi ve çarşamba", "Salı, cuma ve pazar"], "2,5; 4,5 ve 5 saat 2'nin üstündedir.",
  {"B": "Eksik adım: perşembe 2,5'tir.", "C": "Görsel yanlış okunmuş: 1,5 saattir.", "D": "Görsel yanlış okunmuş: salı ve cuma 2'dir."}, "K15 grafik", sabit_sira=True))
S.append(q("O", ["grafik", "öncüllü"], "V04", "\n\nI. Öğrencinin hafta sonu ekran süresi hafta içine göre belirgin biçimde artmaktadır.\nII. Pazar günkü ekran süresi önerilen sınırın iki buçuk katıdır.\nIII. Öğrenci hafta içinde hiçbir gün sınırı aşmamıştır.\n\n<b>Numaralanmış yargılardan hangileri grafikle desteklenir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "4,5-5 saat; 5 = 2 × 2,5; perşembe 2,5.",
  {"B": "Görsel yanlış okunmuş: perşembe aşılmıştır.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, "K16 öncül", sabit_sira=True))
S.append(q("Z", ["piktogram", "bağlam"], "V05", "<b>Bir kütüphane, okuyucuların konuşmadan çalışmasını istemektedir. Bu amaçla kapıya hangi kart asılmalıdır?</b>",
  ["2", "1", "3", "4"], "Dudakta parmak sessizlik ister.",
  {"B": "Bağlama uymayan işaret: telefon yasağıdır, öncelikli değil.", "C": "Bağlama uymayan işaret: geri dönüşümdür.", "D": "Bağlama uymayan işaret: el yıkamadır."}, "K6 piktogram", sabit_sira=True))
S.append(q("K", ["piktogram", "eşleştirme"], "V05", "<b>Kartlar ile anlamları arasındaki eşleştirmelerden hangisi doğrudur?</b>",
  ["3 - Atıkları ayrıştırarak yeniden kullanıma kazandıralım.", "1 - Telefonunuzu şarj ediniz.", "4 - Suyu boşa akıtınız.", "2 - Yüksek sesle konuşunuz."], "Üç oklu döngü geri dönüşümdür.",
  {"B": "Ters anlam: üstü çizili yasaktır.", "C": "Ters anlam: el yıkamadır.", "D": "Ters anlam: sessizliktir."}, "K10 eşleştirme"))
S.append(q("O", ["fotoğraf"], "V06", "<b>Görselin okura ilettiği duygu hangisidir?</b>",
  ["Millî birlik ve beraberlik coşkusu", "Yalnızlık ve hüzün", "Korku ve kaygı", "Öfke ve kırgınlık"], "Ortak renkler, elden ele bayrak.",
  {"B": "Ters anlam: kalabalık coşkudur.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum."}, "K7 duygu"))
S.append(q("Z", ["afiş", "bağlam"], "V07", "<b>Afişin boş alt bandına yazılabilecek en uygun sergi adı hangisidir?</b>",
  ["Cepheye Omuz Veren Anadolu", "Kış Manzaraları", "Geleneksel El Sanatları", "Dünya Bayrakları"], "Bayrak, sandık taşıyan kadın, kağnı.",
  {"B": "Dar kapsam: yalnız karlı yol.", "C": "Dayanaksız yorum.", "D": "Dar kapsam: tek bayrak vardır."}, "K8 sergi"))
S.append(q("K", ["karikatür", "bağlam"], "V08", "<b>Emre'nin boş konuşma balonuna yazılabilecek ve karikatürün iletisini en iyi yansıtan söz hangisidir?</b>",
  ["Her işe evet demek beni bu hâle getirdi; artık hayır demeyi öğrenmeliyim.", "Kutular çok renkli, çok beğendim.", "Spor yapmak çok sağlıklıdır.", "Bu kutularda ne olduğunu merak ediyorum."], "Ağır yük, terleme, yeni yük uzatan arkadaşlar.",
  {"B": "Ters anlam: yorgundur.", "C": "Dar kapsam: gerçek anlamda.", "D": "Dayanaksız yorum."}, "K9 karikatür"))
S.append(q("O", ["afiş", "simge"], "V09", "<b>Afişte kitapların kanatlı çizilmesiyle verilmek istenen anlam hangisidir?</b>",
  ["Okumak insanı özgürleştirir ve hayal dünyasını genişletir.", "Kitaplar çok hafiftir.", "Kuşlar kitap okumayı sever.", "Kitaplar pahalıdır."], "Kanatlı kitap simgesi özgürlük ve hayal gücüdür.",
  {"B": "Dar kapsam: gerçek anlamda.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum."}, "K11 simge"))
S.append(q("Z", ["infografik", "uzun şıklı"], "V10", "<b>Akış infografiğinin iletisi hangisidir?</b>",
  ["Dijital ortamda paylaşılan bir mesaj kısa sürede pek çok kişiye yayılabilir ve birinin incinmesine yol açabilir.", "Bulut bilişim sayesinde dosyalar güvenle saklanabilir.", "Elif'in telefonu bozulduğu için üzgündür.", "Tablet ve bilgisayarlar telefondan daha kullanışlıdır."], "Tek mesaj → dört ekran → üzgün Elif.",
  {"B": "Dar kapsam: bulut ara ögedir.", "C": "Dayanaksız yorum.", "D": "Dayanaksız yorum."}, "K12 akış"))
S.append(q("K", ["karşılaştırma", "öncüllü"], "V11", "I. Sokaktaki yapılar ve ulaşım araçları zamanla değişmiştir.\nII. Çınar ağacı, değişen sokakta varlığını sürdüren bir ögedir.\nIII. Eski sokakta motorlu taşıtlar yaygındı.\n\n<b>Numaralanmış yargılardan hangileri görselle desteklenir?</b>",
  ["I ve II", "Yalnız III", "I ve III", "I, II ve III"], "Ahşap→apartman, el arabası→kamyonet; aynı çınar.",
  {"B": "Görsel yanlış okunmuş: el arabası vardır.", "C": "Görsel yanlış okunmuş: III yanlıştır.", "D": "Görsel yanlış okunmuş: III yanlıştır."}, "K3 öncül", sabit_sira=True))
S.append(q("O", ["daire grafik"], "V12", "\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
  ["Öğrenciler hafta sonu en çok ekran başında vakit geçirmektedir.", "Kitap okuma en çok tercih edilen etkinliktir.", "Spor ve kitap okumanın toplamı ekran süresinden azdır.", "Aile ziyareti spordan daha çok tercih edilmektedir."], "%40 en büyük dilim; 25+20 = 45 > 40.",
  {"B": "Görsel yanlış okunmuş: %20'dir.", "C": "İşlem hatası: 45 > 40.", "D": "Görsel yanlış okunmuş: 15 < 25."}, "K14 daire"))
T1 = "Bir dergide \"Sessiz Çığlık\" başlıklı yazının yanında, okyanusun ortasında plastik şişelerle dolu bir ağa takılmış kaplumbağa fotoğrafı yer almaktadır."
S.append(Q("Z", ["metin", "bağlam"], "metin", T1 + "\n\n<b>Fotoğrafın yazıya kattığı anlam en çok hangisidir?</b>",
  ["Deniz kirliliğinin canlılara verdiği zararı okurun gözünde somutlaştırmak", "Kaplumbağaların nasıl yüzdüğünü göstermek", "Okyanusun büyüklüğünü anlatmak", "Plastik şişelerin nasıl üretildiğini açıklamak"], "A", "Görsel, metnin iletisini güçlendirir.", "Ağa takılmış kaplumbağa ve plastikler.", "Doğru cevap A'dır.",
  {"B": "Dar kapsam: ayrıntıdır.", "C": "Dar kapsam: ayrıntıdır.", "D": "Dayanaksız yorum."}, beceri="görsel-metin ilişkisi", mantik="K17 görsel-metin", baglam=True))
T2 = "Bir görsel, sözcüklerin uzun uzun anlatabileceği bir düşünceyi tek bakışta iletebilir. Ancak görseli doğru okumak için renklere, simgelere, kişilerin yüz ifadelerine ve ayrıntılara dikkat etmek gerekir."
S.append(Q("K", ["metin", "ana fikir"], "metin", T2 + "\n\n<b>Bu metnin ana fikri hangisidir?</b>",
  ["Görseller güçlü iletiler taşır; bu iletiyi anlamak için ögeleri dikkatle incelemek gerekir.", "Görseller sözcüklerden her zaman daha değerlidir.", "Renkler görselde önemsizdir.", "Görseller yalnızca süs amacıyla kullanılır."], "A", "Metin görselin gücünü ve okuma yolunu anlatır.", "'Tek bakışta iletebilir… dikkat etmek gerekir.'", "Doğru cevap A'dır.",
  {"B": "Aşırı genelleme: karşılaştırma yapılmaz.", "C": "Ters ilişki: renkler önemlidir.", "D": "Ters ilişki: ileti taşır."}, beceri="ana fikir", mantik="K18 ana fikir", sabit_sira=True))
T3 = "(I) Afişte kırmızı renk, tehlikeye dikkat çekmek için kullanılmıştır. (II) Karikatürdeki kişinin büyük çizilmiş gözleri onun şaşkınlığını gösterir. (III) Fotoğraftaki güneşli hava, çekim yapan fotoğrafçının adını gösterir. (IV) Haritadaki mavi alanlar suları gösterir."
S.append(Q("O", ["metin", "öncüllü"], "metin", T3 + "\n\n<b>Numaralanmış cümlelerin hangisinde görsel bir ögeye dayanaksız bir anlam yüklenmiştir?</b>",
  ["III", "I", "II", "IV"], "A", "Görsel ögelerin anlamı mantıklı ilişkiye dayanmalıdır.", "Hava durumu fotoğrafçının adını göstermez.", "Doğru cevap A'dır.",
  {"B": "Dayanaklı yorum.", "C": "Dayanaklı yorum.", "D": "Dayanaklı yorum."}, beceri="dayanaksız yorum", mantik="K19 dayanaksız"))
T4 = "Bir trafik güvenliği afişinde emniyet kemerini takan gülümseyen bir çocuk ve altında \"Kemerin, hayatın!\" yazısı yer almaktadır."
S.append(Q("Z", ["metin", "bağlam"], "metin", T4 + "\n\n<b>Afişteki görsel ile yazı arasındaki ilişki hangisidir?</b>",
  ["Görsel, yazıdaki iletiyi somut bir örnekle destekler.", "Görsel ve yazı birbiriyle çelişir.", "Yazı, görseldeki çocuğun adını verir.", "Görsel, yazıdan bağımsız bir konuyu anlatır."], "A", "Görsel ve yazı birlikte anlam oluşturur.", "Kemer takan çocuk - 'Kemerin, hayatın'.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: uyumludur.", "C": "Dayanaksız yorum.", "D": "Ters ilişki: aynı konudur."}, beceri="görsel-yazı ilişkisi", mantik="K20 ilişki", baglam=True))
T5 = "Öğretmen, sınıfa iki fotoğraf göstermiştir: Birincisinde kurumuş, çatlamış bir göl yatağında tek başına duran bir kayık; ikincisinde aynı gölün yıllar önceki hâli, suyla dolu ve üzerinde kayıklar."
S.append(Q("K", ["metin", "bağlam"], "metin", T5 + "\n\n<b>İki fotoğrafın birlikte iletmek istediği anlam hangisidir?</b>",
  ["Doğal kaynakların zamanla tükenebileceği ve korunması gerektiği", "Kayıkların ahşaptan yapıldığı", "Göllerin her zaman dolu olduğu", "Fotoğrafçılığın zor bir meslek olduğu"], "A", "Karşılaştırmalı görseller değişimi vurgular.", "Dolu göl → kurumuş göl.", "Doğru cevap A'dır.",
  {"B": "Dar kapsam: ayrıntıdır.", "C": "Ters ilişki: kurumuştur.", "D": "Dayanaksız yorum."}, beceri="karşılaştırmalı görsel", mantik="K4 iki fotoğraf", baglam=True))
S.append(q("O", ["afiş", "başlık"], "V09", "<b>Bu afişe aşağıdaki başlıklardan hangisi en uygun düşer?</b>",
  ["Okudukça hayal gücümüz kanatlanır", "Kuşlar şehirlerden göç ediyor", "Meydanlar yaşlıların buluşma yeridir", "Kitaplar raflarda tozlanmasın diye satılmalı"], "Kanatlı kitaplar, her yaştan insan bakıyor.",
  {"B": "Görsel yanlış okunmuş: kuş değil kitap.", "C": "Dar kapsam: meydan ayrıntıdır.", "D": "Dayanaksız yorum."}, "K21 başlık"))
O = []
O.append(M("K", "resim", R + D["V02"].strip(),
  [("a", "İki kare arasındaki üç farkı yazınız.", "Telefon var/yok; yemek soğuk/sıcak; aile birbirine dönük değil/dönük (meyve sepeti)", 6),
   ("b", "Karikatürün iletisini bir cümleyle yazınız ve ona bir başlık koyunuz.", "Telefonsuz sofra aileyi birleştirir; örnek başlık: Sofradaki Misafir", 6)],
  "a ve b doğru: 12 puan.", "a her fark 2; b ileti 3, başlık 3.", "Farklar belirlenmemiş.", **W("V02")))
O.append(M("O", "grafik", D["V04"].strip(),
  [("a", "Sınırın aşıldığı günleri ve haftalık toplam ekran süresini yazınız.", "Perşembe, cumartesi, pazar; 19 saat", 6),
   ("b", "Grafiğin iletisini yazıp öğrenciye bir öneri yazınız.", "Hafta sonu ekran süresi artıyor; hafta sonu açık hava etkinlikleri planlamalı", 6)],
  "a ve b doğru: 12 puan.", "a 6; b ileti 3, öneri 3.", "Grafik okunamamış.", **W("V04")))
O.append(M("O", "resim", R + D["V08"].strip(),
  [("a", "Karikatürdeki kutuların ve Emre'nin hâlinin neyi simgelediğini yazınız.", "Kutular: üstlenilen işler/sorumluluklar · Emre: her şeye evet demenin yükü", 6),
   ("b", "Emre'nin konuşma balonu için bir söz yazınız.", "İletiye uygun söz", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Simge yorumlanmamış.", **W("V08")))
O.append(M("Z", "resim", R + D["V11"].strip(),
  [("a", "İki kare arasındaki değişen ve değişmeyen ögeleri yazınız.", "Değişen: ev, yol, araç · Değişmeyen: çınar", 5),
   ("b", "Çınar ağacının bu görselde neyi simgeliyor olabileceğini yazınız.", "Örnek: Değişen zamana rağmen süren köklü değerleri/hatıraları", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Değişim belirlenmemiş.", **W("V11")))
O.append(M("Z", "metin", "Okulunuzda \"Ekran Süresini Azaltalım\" kampanyası için bir afiş tasarlayacağınızı düşününüz. Afişinizde kullanacağınız görseli (kişiler, nesneler, renkler, simgeler) ayrıntılı olarak betimleyiniz ve her ögenin hangi anlamı iletmek için seçildiğini açıklayınız. Afişe yazacağınız kısa sloganı da ekleyiniz ve slogan ile görsel arasındaki ilişkiyi belirtiniz. Yazınız en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Görselin ayrıntılı betimlenmesi 12; en az üç ögenin anlamının açıklanması (her biri 6) 18; slogan 6; slogan-görsel ilişkisi 6; en az 8 cümle 3; yazım-noktalama 8.", "Yazı yazılmamış.",
  puan=53, beklenen="Ögeleri ve anlamları açıklanmış bir afiş görseli, slogan ve ikisi arasındaki ilişki (en az 8 cümle).", cevap_mm=120))
bitir(7, K, MET, H, "T7_O6", "Görselle İletilen Anlam", S, O, kok)
