"""T.O.5.7 · Görselle iletilen anlamı belirleyebilme · Test 01 (20) + Test 02 (20) + Test 03 (10).
Görseller: gorseller/turkce/5/T.O.5.7 (vektör PNG). Kullanım: python3 o7_testler.py [1 2 3]"""
import sys, json, os
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from harf_duzelt import duzelt

KAZ = ("T.O.5.7", "Görselle iletilen anlamı belirleyebilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · görselle iletilen anlam"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.O.5.7/"
V04K = dict(kareler=[(x - 70, 640, 140, 70) for x in (230, 610, 990, 1370)])
V12K = dict(kareler=[(360, 240, 80), (1210, 240, 80), (760, 320, 80), (230, 940, 80), (1290, 940, 80)], adlar=["1", "2", "3", "4", "5"])
TARIF = {
 "V01": "Yakan top: çizgilerle bölünmüş oyun alanı; top mor kapüşonlu çocuğun yüzüne çarpıyor; ortada kırmızı ceketli kız ve sarı kazaklı, çantalı yürüyen kız; kenarlarda üç oyuncu, çizgili tişörtlü çocuk bir yeri gösteriyor.",
 "V02": "Saklambaç: turuncu tişörtlü ebe ağaca dönük; sarı kazaklı kız bankın arkasında, çizgili tişörtlü çocuğun başı çalının üstünden görünüyor; mavi kazaklı kız sağdaki uzak ağacın arkasından bakıyor.",
 "V03": "4 panel karışık: 1 parkta uçurtma uçurma, 2 malzemeler (çubuk, kâğıt, ip makarası, kalem), 3 uçurtmaya ip bağlama, 4 çubuk iskelet ve kâğıt yapıştırma.",
 "V04": "Dört levha: 1 top oynamak yasak, 2 bisiklet yolu, 3 çöpü kutuya at, 4 çimlere basma.",
 "V05": "Park: kaydırağın tepesinde ayakta duran çizgili tişörtlü çocuk, oturmuş kaymaya hazırlanan kırmızı ceketli kız, merdiven dibinde sıra bekleyen iki çocuk, işaret ederek uyaran öğretmen.",
 "V06": "3 kare, boş balonlar: 1 Ali koşarken düşüp yerde yatar, 2 Zeynep ona eğilip seslenir, 3 ikisi gülerek birlikte yürür.",
 "V07": "4 panel: 1 kız ip atlıyor (havada, ip ayağının altından geçiyor), 2 uçurtma, 3 misket, 4 dede torununa topaç gösteriyor.",
 "V08": "Afiş: Okul Oyun Şenliği; 23 Ekim 2026 Cuma, 13.30-16.00, okul bahçesi, tüm 5. sınıflar; yağmur yağarsa spor salonu.",
 "V09": "İnfografik: Oyun oynamak neden önemli? Vücudumuz güçlenir, düşünmeyi öğreniriz, arkadaş ediniriz, mutlu oluruz; her gün en az 60 dakika hareketli oyun.",
 "V10": "Yazısız karikatür: çocuk içeride tablete bakıyor; pencerenin dışında arkadaşları top oynuyor.",
 "V11": "Önce/sonra: 1 dağınık oda, 2 toplanmış oda (kitaplar ve araba-lego rafta, bebek ve top kutunun üstünde, uçurtma yerde duvara dayalı).",
 "V12": "Kuşbakışı park krokisi: alttaki girişten kuzeye yol; kavşaktan batı ve doğu kolları; 1 kuzeybatı, 2 kuzeydoğu, 3 kuzey ortada, 4 güneybatı, 5 güneydoğu; pusula K yukarı.",
 "V13": "Sütun grafik, 5-A'nın en sevdiği oyunlar: saklambaç 9, yakan top 7, ip atlama 5, satranç 4, uçurtma 3.",
 "V14": "4 panel talimat: 1 tek zar atılır (3), 2 piyon zardaki sayı kadar ilerler, 3 desteden bir kart çekilir, 4 sıra diğer oyuncuya geçer.",
 "V15": "Okul maçı: hakem öğretmen sarı kart gösteriyor; çizgili tişörtlü Emre başı önde; yerde düşmüş bir oyuncu ve top.",
 "V16": "2 panel: 1 köyde iki çocuk açık havada topaç çeviriyor, 2 bugün salonda tek başına tabletle oynayan çocuk.",
}
EK = {"V04": V04K, "V12": V12K}


def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        return {"gorsel": bagla("T.O.5.7", v, SET, **EK.get(v, {})), "cizim": cizim("T.O.5.7", v, TARIF[v])}
    return SET, V


# ---------------------------------------------------------------- TEST 01
def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "bağlam", "eşleştirme"], "resim",
      "Can, parkın girişinde numaralandırılmış dört levha gördü. Levhaların ne anlattığını defterine yazmak istedi.\n\n<b>Levhalar ve anlamları aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
      ["1: Top oynamak yasaktır. · 2: Bisiklet yolu · 3: Çöpünü çöp kutusuna at. · 4: Çimlere basmayınız.",
       "1: Çimlere basmayınız. · 2: Bisiklet yolu · 3: Çöpünü çöp kutusuna at. · 4: Top oynamak yasaktır.",
       "1: Top oynamak yasaktır. · 2: Çöpünü çöp kutusuna at. · 3: Bisiklet yolu · 4: Çimlere basmayınız.",
       "1: Top oynama alanı · 2: Bisiklet yolu · 3: Çöpünü çöp kutusuna at. · 4: Çimlere basmayınız."], "A",
      "Levhalarda kırmızı çerçeve ve çapraz çizgi yasağı, mavi zemin izin ya da yönlendirmeyi anlatır; içteki simge konuyu gösterir.",
      "1'de üstü çizili top, 2'de mavi zeminde bisiklet, 3'te çöp kutusuna atılan çöp, 4'te üstü çizili çimdeki ayak izi vardır.",
      "Doğru eşleştirme A'dadır.",
      {"B": "Veri okuma hatası: 1 ile 4'ün simgeleri karıştırılmıştır.", "C": "Veri okuma hatası: 2 ile 3'ün simgeleri karıştırılmıştır.", "D": "Ters ilişki: 1'deki çapraz çizgi yasak bildirir; orası oyun alanı değildir."},
      beceri="levha okuma", mantik="K6 eşleştirme", **V("V04")))
    S.append(Q("O", ["görselli", "bağlam", "olumsuz"], "resim",
      "Park görevlisi, girişteki levhaları göstererek parka gelen çocuklara bazı uyarılarda bulundu.\n\n<b>Görevlinin aşağıdaki sözlerinden hangisi levhalarda <u>yer almaz</u>?</b>",
      ["\"Bu parkta top oynayamazsınız.\"", "\"Bisikletinizi bu yolda sürebilirsiniz.\"", "\"Çöplerinizi yere değil, kutuya atınız.\"", "\"Parkta yüksek sesle müzik dinlemeyiniz.\""], "D",
      "Görsel bir iletinin içeriği yalnızca görselde gösterilen simgelerden çıkarılır; görselde olmayan bir bilgi ona eklenemez.",
      "Levhalarda top yasağı, bisiklet yolu, çöp kutusu ve çimlere basma yasağı vardır; müzik ya da ses ile ilgili bir simge yoktur.",
      "Levhalarda yer almayan uyarı D'dedir.",
      {"A": "Doğru görünen yanlış sanma: 1. levha top oynama yasağıdır.", "B": "Doğru görünen yanlış sanma: 2. levha bisiklet yoludur.", "C": "Doğru görünen yanlış sanma: 3. levha çöp kutusunu kullanmayı anlatır."},
      beceri="levha okuma", mantik="K3 olumsuz", **V("V04")))
    S.append(Q("Z", ["görselli", "bağlam", "uzun şıklı"], "resim",
      "Hafta sonu parka gelen dört çocuk, girişteki levhaları gördükten sonra farklı şeyler yaptı.\n\n<b>Hangi çocuğun davranışı levhalardaki uyarıların hepsine uygundur?</b>",
      ["Ali, arkadaşlarıyla parkın ortasındaki boş alanda top oynadı.", "Elif, çiçekleri yakından görmek için çimlerin üzerinden yürüdü.", "Emre, içtiği suyun boş şişesini parktaki çöp kutusuna attı.", "Defne, kâğıt mendilini oturduğu bankın altına bıraktı."], "C",
      "Bir davranışın görsel uyarıya uygunluğu, her levhanın anlamıyla tek tek karşılaştırılarak belirlenir.",
      "1. levha top oynamayı, 4. levha çimlere basmayı yasaklar; 3. levha çöpü kutuya atmayı ister.",
      "Levhalara uygun davranan Emre'dir.",
      {"A": "Veri okuma hatası: 1. levha parkta top oynamayı yasaklar.", "B": "Veri okuma hatası: 4. levha çimlere basmayı yasaklar.", "D": "Ters ilişki: 3. levha çöpü kutuya atmayı ister; mendil yere bırakılmıştır."},
      beceri="levha okuma + uygulama", mantik="K2 uygulama", **V("V04")))
    S.append(Q("K", ["görselli", "bağlam"], "resim",
      "Teneffüste saklambaç oynayan çocukların resmi çizildi. Turuncu tişörtlü Ali ebedir.\n\n<b>Resme göre bir oturma yerinin arkasına saklanan çocuk hangisidir?</b>",
      ["Sarı kazaklı kız", "Çizgili tişörtlü çocuk", "Mavi kazaklı kız", "Turuncu tişörtlü çocuk"], "A",
      "Resimdeki kişinin yeri, çevresindeki nesnelere göre belirlenir.",
      "Sarı kazaklı kız bankın arkasında eğilmiştir; çizgili tişörtlü çocuk çalının, mavi kazaklı kız ağacın arkasındadır.",
      "Bankın arkasına saklanan sarı kazaklı kızdır.",
      {"B": "Veri okuma hatası: o, çalının arkasındadır.", "C": "Veri okuma hatası: o, sağdaki ağacın arkasındadır.", "D": "Karıştırılan kavram: turuncu tişörtlü çocuk ebedir, saklanmamıştır."},
      beceri="sahne okuma", mantik="K2 tek doğru", **V("V02")))
    S.append(Q("O", ["görselli", "öncüllü", "bağlam"], "resim",
      "Saklambaç resmini inceleyen Kerem, resimle ilgili şu cümleleri yazdı:\nI. Turuncu tişörtlü çocuk ebedir; yüzünü ağaca dönmüştür.\nII. Çizgili tişörtlü çocuğun başı çalının üstünden görünmektedir.\nIII. Mavi kazaklı kız, ebenin yüzünü döndüğü ağacın arkasına saklanmıştır.\n\n<b>Kerem'in cümlelerinden hangileri resme uygundur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Bir resmi anlatan cümle, resimdeki kişilerin yerine ve durumuna birebir uymalıdır.",
      "Ebe soldaki ağaca dönüktür; çizgili tişörtlü çocuğun başı çalının üstündedir; mavi kazaklı kız ise sağdaki öteki ağacın arkasındadır.",
      "Resme uygun cümleler I ve II'dir.",
      {"A": "Eksik adım: II de resimle uyuşur.", "C": "Veri okuma hatası: III'teki ağaç, ebenin döndüğü ağaç değildir.", "D": "Veri okuma hatası: III resimle çelişir."},
      beceri="sahne okuma", mantik="K1 öncüllü", sabit_sira=True, **V("V02")))
    S.append(Q("Z", ["görselli", "bağlam", "görüş"], "resim",
      "Öğretmen, saklambaç resmini gösterip \"Ebe sayıyı bitirip arkasını döndüğünde neler olabilir?\" diye sordu. Üç öğrenci şu yorumları yaptı:\nKerem: \"Çizgili tişörtlü çocuğun başı çalının üstünden göründüğü için ebe onu kolayca fark edebilir.\"\nAyşe: \"Sarı kazaklı kız bankın arkasında olduğu için ebe onu asla göremez.\"\nBurak: \"Mavi kazaklı kız, ebeden en uzaktaki ağacın yanında, gövdenin öbür tarafında duruyor.\"\n\n<b>Hangi öğrencilerin yorumu resimdeki bilgilerle desteklenebilir?</b>",
      ["Yalnız Kerem", "Kerem ve Burak", "Ayşe ve Burak", "Kerem, Ayşe ve Burak"], "B",
      "Bir görselden yapılan yorum, görseldeki ayrıntılarla desteklenmelidir; görselin söylemediği kesin yargılar kabul edilmez.",
      "Çizgili tişörtlü çocuğun başı açıkta kalmıştır. Bankın tahtaları arası boştur; sarı kazaklı kız aralardan görünmektedir. Mavi kazaklı kız en sağdaki, ebeye en uzak ağacın gövdesinin öbür yanındadır.",
      "Desteklenen yorumlar Kerem'in ve Burak'ındır.",
      {"A": "Eksik adım: Burak'ın yorumu da resimle uyuşur.", "C": "Aşırı genelleme: bank aralıklıdır; \"asla göremez\" denemez.", "D": "Aşırı genelleme: Ayşe'nin kesin yargısı resimle desteklenmez."},
      beceri="sahne okuma + çıkarım", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V02")))
    S.append(Q("K", ["görselli", "sıralama"], "resim",
      "Can, uçurtma yapımını anlatan resimleri karışık sırayla panoya astı.\n\n<b>Resimler yapılış sırasına göre dizildiğinde doğru sıra hangisi olur?</b>",
      ["2 – 4 – 3 – 1", "2 – 3 – 4 – 1", "4 – 2 – 3 – 1", "1 – 2 – 4 – 3"], "A",
      "Bir süreci anlatan resimler, her adımın bir öncekinin sonucunu göstermesine göre sıralanır.",
      "2'de malzemeler hazırlanır, 4'te çubuklar çapraz konup kâğıt yapıştırılır, 3'te uçurtmaya ip bağlanır, 1'de uçurtma uçurulur.",
      "Doğru sıra 2 – 4 – 3 – 1'dir.",
      {"B": "Eksik adım: iskelet kurulmadan ip bağlanamaz; 3 ile 4 yer değiştirmiştir.", "C": "Ters ilişki: malzemeler hazırlanmadan iskelet kurulamaz.", "D": "Ters ilişki: uçurma son iştir, başa konmuştur."},
      beceri="süreç görseli", mantik="K7 sıralama", **V("V03")))
    S.append(Q("O", ["görselli", "bağlam", "boşluk doldurma"], "resim",
      "Can, uçurtmasını nasıl yaptığını anlatırken bir resmi anlatmayı unuttu:\n\"Önce gerekli malzemeleri hazırladım. Sonra çubukları çapraz koyup üzerine kâğıdı yapıştırdım. ________ . En son uçurtmamı parkta uçurdum.\"\n\n<b>Boş bırakılan yere resimlere göre hangi cümle gelmelidir?</b>",
      ["Uçurtmanın ucuna ipi bağladım", "Kâğıdı makasla uçurtma biçiminde kestim", "Uçurtmamı boyalarla süsledim", "Rüzgârın esmesini sabırla bekledim"], "A",
      "Eksik adım, sıralı resimlerde anlatılmayan resim bulunarak belirlenir.",
      "Anlatılmayan resim 3. resimdir; burada uçurtmaya ip bağlanmaktadır.",
      "Boşluğa \"Uçurtmanın ucuna ipi bağladım\" gelir.",
      {"B": "Doğru ama ilgisiz: resimlerde makas ya da kesme işi yoktur.", "C": "Doğru ama ilgisiz: resimlerde boyama yapılmaz.", "D": "Doğru ama ilgisiz: resimlerde bekleme anı gösterilmez."},
      beceri="süreç görseli", mantik="K8 boşluk doldurma", **V("V03")))
    S.append(Q("O", ["görselli", "bağlam"], "resim",
      "Parkta kaydıraktaki çocukları gören öğretmen, eliyle göstererek onları uyardı.\n\n<b>Öğretmenin bu uyarıyla vermek istediği mesaj en çok hangisidir?</b>",
      ["Kaydırağın tepesinde ayakta durmak tehlikelidir; oturarak ve sırayla kaymalıyız.", "Parkta yüksek sesle konuşarak başkalarını rahatsız etmemeliyiz.", "Çöplerimizi parktaki çöp kutusuna atmalıyız.", "Kaydıraktan sonra salıncağa da binmeliyiz."], "A",
      "Bir resmin mesajı, resimdeki kişinin dikkat çektiği duruma bakılarak bulunur.",
      "Çizgili tişörtlü çocuk kaydırağın tepesinde ayakta durmaktadır; kız oturmuş kaymaya hazırlanır; iki çocuk aşağıda sıra beklemektedir. Öğretmen kaydırağın tepesini göstermektedir.",
      "Mesaj, kaydırakta güvenli ve sırayla davranmaktır.",
      {"B": "Doğru ama ilgisiz: resimde bağıran biri yoktur.", "C": "Doğru ama ilgisiz: çöp kutusu resimde vardır ama öğretmen onu göstermemektedir.", "D": "Doğru ama ilgisiz: resimde salıncak yoktur."},
      beceri="sahne mesajı", mantik="K2 ana mesaj", **V("V05")))
    S.append(Q("Z", ["görselli", "D/Y"], "resim",
      "Kaydırak resmiyle ilgili aşağıdaki cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Merdivenin dibinde iki çocuk sıra beklemektedir.\n2. Kaydırağın tepesinde iki çocuk vardır.\n3. Kırmızı ceketli kız kaydıraktan kayıp en alta inmiştir.\n4. Öğretmen kaydırağın merdivenine tırmanmaktadır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – D – Y – Y", "D – Y – D – Y", "D – D – D – Y", "Y – D – Y – D"], "A",
      "Her cümle resimdeki ayrıntıyla ayrı ayrı karşılaştırılır.",
      "Merdiven dibinde iki çocuk bekler (D). Tepede çizgili tişörtlü çocuk ve kırmızı ceketli kız vardır (D). Kız henüz kaymamış, tepede kaymaya hazırlanmaktadır (Y). Öğretmen uzakta ayakta durmaktadır (Y).",
      "Doğru sıra D – D – Y – Y'dir.",
      {"B": "Veri okuma hatası: tepede iki çocuk vardır; kız da kaymamaktadır.", "C": "Veri okuma hatası: kız hâlâ kaydırağın tepesindedir.", "D": "Veri okuma hatası: 1. cümle doğru, öğretmen ise merdivende değildir."},
      beceri="sahne okuma", mantik="K9 D/Y", sabit_sira=True, **V("V05")))
    S.append(Q("K", ["görselli", "bağlam", "boşluk doldurma"], "resim",
      "Sessiz bir resimli öyküde konuşma balonları boş bırakılmıştır.\n\n<b>2. resimdeki kızın balonuna aşağıdakilerden hangisinin yazılması en uygundur?</b>",
      ["\"İyi misin? Dur, kalkmana yardım edeyim!\"", "\"Topu hemen bana at!\"", "\"Önüne baksaydın düşmezdin!\"", "\"Oyunu ben kazandım!\""], "A",
      "Balona yazılacak söz, öykünün akışına ve sonraki resme uymalıdır.",
      "1. resimde Ali düşer; 2. resimde kız ona doğru eğilip seslenir; 3. resimde ikisi gülerek birlikte yürür. Bu akış yardımlaşmayı gösterir.",
      "En uygun söz A'dadır.",
      {"B": "Doğru ama ilgisiz: öykü topla değil, düşen arkadaşla ilgilidir.", "C": "Ters ilişki: suçlayan bir söz 3. resimdeki dostlukla çelişir.", "D": "Doğru ama ilgisiz: resimlerde bir yarışma sonucu yoktur."},
      beceri="resimli öykü", mantik="K8 boşluk doldurma", **V("V06")))
    S.append(Q("Z", ["görselli", "bağlam", "başlık"], "resim",
      "Okul panosuna asılacak bu resimli öyküye bir başlık konacaktır.\n\n<b>Resimli öykünün tamamını en iyi yansıtan başlık hangisidir?</b>",
      ["Düşen Arkadaşa Uzanan El", "Topun Peşinde", "Kim Daha Hızlı?", "Parkta Bir Kavga"], "A",
      "Başlık, yalnızca bir resmi değil, öykünün başından sonuna olan akışını ve iletisini yansıtmalıdır.",
      "Öykü düşme ile başlar, yardımla sürer, birlikte gülerek yürümeyle biter.",
      "En uygun başlık \"Düşen Arkadaşa Uzanan El\"dir.",
      {"B": "Eksik adım: yalnızca 1. resimdeki topa takılır.", "C": "Doğru ama ilgisiz: resimlerde bir yarış yoktur.", "D": "Ters ilişki: çocuklar kavga etmez, yardımlaşır."},
      beceri="resimli öykü", mantik="Tip3b başlık bulma", **V("V06")))
    S.append(Q("K", ["görselli", "eşleştirme"], "resim",
      "Dede, torunlarına çocukken oynadığı oyunları resimlerle gösterdi.\n\n<b>Resimler ve oyun adları aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
      ["1: ip atlama · 2: uçurtma · 3: misket · 4: topaç", "1: ip atlama · 2: uçurtma · 3: topaç · 4: misket", "1: uçurtma · 2: ip atlama · 3: misket · 4: topaç", "1: ip atlama · 2: misket · 3: uçurtma · 4: topaç"], "A",
      "Oyun, resimdeki araçtan (ip, uçurtma, bilye, topaç) tanınır.",
      "1'de kız ip atlar, 2'de çocuk uçurtma uçurur, 3'te yerde bilyeler vardır, 4'te dede yerdeki topacı gösterir.",
      "Doğru eşleştirme A'dadır.",
      {"B": "Veri okuma hatası: 3 ile 4 karıştırılmıştır.", "C": "Veri okuma hatası: 1 ile 2 karıştırılmıştır.", "D": "Veri okuma hatası: 2 ile 3 karıştırılmıştır."},
      beceri="görsel tanıma", mantik="K6 eşleştirme", **V("V07")))
    S.append(Q("O", ["görselli", "olumsuz", "uzun şıklı"], "resim",
      "Geleneksel oyunları gösteren dört resim sınıfta incelendi.\n\n<b>Bu resimlerden hareketle aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
      ["Oyunlardan biri, yaşça büyük biri tarafından bir çocuğa öğretilmektedir.", "Oyunlardan birinde rüzgârdan yararlanılmaktadır.", "Oyunlardan birinde yerdeki renkli bilyelerle oynanmaktadır.", "Resimdeki oyunların hepsi kalabalık takımlar hâlinde oynanmaktadır."], "D",
      "Görselden yapılan genelleme, görseldeki bütün ayrıntılarla uyuşmalıdır.",
      "4. resimde dede öğretir, 2. resimde uçurtma rüzgârla uçar, 3. resimde bilyeler vardır. Resimlerde her oyunu bir ya da iki kişi oynamaktadır; takım yoktur.",
      "Söylenemeyecek yargı D'dir.",
      {"A": "Doğru görünen yanlış sanma: 4. resimde dede topacı gösterir.", "B": "Doğru görünen yanlış sanma: uçurtma rüzgârla uçar.", "C": "Doğru görünen yanlış sanma: 3. resimde yerde bilyeler vardır."},
      beceri="görsel genelleme", mantik="K3 olumsuz", **V("V07")))
    S.append(Q("K", ["görselli", "belge", "bağlam"], "belge",
      "Elif, okul panosundaki afişi okudu. Şenlik günü yağmur yağacağını haber bültenlerinden öğrendi.\n\n<b>Afişe göre Elif şenlik günü nereye gitmelidir?</b>",
      ["Spor salonuna", "Okul bahçesine", "Okul kütüphanesine", "Sınıfına"], "A",
      "Afişlerde olağan dışı durumlar için ayrı bir not verilebilir; soru bu nota göre cevaplanır.",
      "Afişin altında \"Yağmur yağarsa şenlik spor salonunda yapılacaktır.\" notu vardır.",
      "Elif spor salonuna gitmelidir.",
      {"B": "Eksik adım: bahçe, yağmur olmayan günün yeridir.", "C": "Doğru ama ilgisiz: afişte kütüphane geçmez.", "D": "Doğru ama ilgisiz: afişte sınıf geçmez."},
      beceri="afiş okuma", mantik="K2 çıkarım", **V("V08")))
    S.append(Q("Z", ["görselli", "belge", "hata bulma"], "belge",
      "Elif, afişi okuduktan sonra arkadaşına şu mesajı gönderdi:\n(1) 23 Ekim Cuma günü okulumuzda oyun şenliği var.\n(2) Şenlik 13.30'da başlayıp 16.00'da bitecek.\n(3) Şenliğe yalnızca bizim sınıfımız, 5-A katılabilecek.\n(4) Hava yağmurlu olursa spor salonunda buluşacağız.\n\n<b>Elif'in mesajındaki numaralı cümlelerden hangisi afişteki bilgiyle çelişir?</b>",
      ["1", "2", "3", "4"], "C",
      "Bir görseldeki bilgi aktarılırken her ayrıntı görselle karşılaştırılmalıdır.",
      "Afişte \"Katılım: Tüm 5. sınıflar\" yazar; tarih, saat ve yağmur notu mesajla uyuşur.",
      "Çelişen cümle 3'tür.",
      {"A": "Doğru görünen yanlış sanma: tarih ve gün afişle aynıdır.", "B": "Doğru görünen yanlış sanma: saat aralığı afişle aynıdır.", "D": "Doğru görünen yanlış sanma: yağmur notu afişte vardır."},
      beceri="afiş okuma", mantik="K10 hata bulma", sabit_sira=True, **V("V08")))
    S.append(Q("O", ["grafikli", "bağlam", "karar"], "grafik",
      "Öğretmen, grafikteki oyunlardan birini \"Oyunu Tanıyalım\" etkinliğinde sınıfa tanıtacaktır. Tanıtacağı oyun, ip atlamadan daha az öğrencinin sevdiği oyunlardan biri olacak. Satrancı geçen hafta tanıttığı için onu seçmeyecektir.\n\n<b>Öğretmen hangi oyunu tanıtacaktır?</b>",
      ["Uçurtma", "Satranç", "Yakan top", "Saklambaç"], "A",
      "Karar, grafikten okunan değerler ve verilen koşullar birlikte uygulanarak verilir.",
      "İp atlama 5 öğrencidir; ondan az sevilenler satranç (4) ve uçurtmadır (3). Satranç dışarıda kalınca uçurtma kalır.",
      "Öğretmen uçurtmayı tanıtacaktır.",
      {"B": "Eksik adım: ikinci koşul (satranç geçen hafta tanıtıldı) atlanmıştır.", "C": "Ters ilişki: yakan top ip atlamadan çok sevilmektedir.", "D": "Ters ilişki: saklambaç en çok sevilen oyundur."},
      beceri="grafik okuma", mantik="Tip3k karar", **V("V13")))
    S.append(Q("Z", ["grafikli", "öncüllü"], "grafik",
      "Grafiği inceleyen Ayşe şu yargılara vardı:\nI. Saklambacı seçenler, satranç ve uçurtmayı seçenlerin toplamından fazladır.\nII. Yakan topu seçenlerin sayısı, ip atlamayı seçenlerin iki katıdır.\nIII. Ankete toplam 28 öğrenci katılmıştır.\n\n<b>Ayşe'nin yargılarından hangileri grafiğe göre doğrudur?</b>",
      ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
      "Grafik yargıları, sütunlardaki değerler okunup karşılaştırılarak sınanır.",
      "Saklambaç 9, satranç + uçurtma 4 + 3 = 7 (I doğru). Yakan top 7, ip atlama 5; 7, 5'in iki katı değildir (II yanlış). 9 + 7 + 5 + 4 + 3 = 28 (III doğru).",
      "Doğru yargılar I ve III'tür.",
      {"A": "Eksik adım: III'teki toplam hesaplanmamıştır.", "C": "Veri okuma hatası: II yanlıştır, I doğrudur.", "D": "Veri okuma hatası: 7, 5'in iki katı değildir."},
      beceri="grafik okuma", mantik="K1 öncüllü", sabit_sira=True, **V("V13")))
    S.append(Q("O", ["görselli", "bağlam", "çok sütunlu"], "resim",
      "Defne, yakan top resmindeki anı şöyle anlattı:\n\"Top, ① çocuğa çarpıyor; bu sırada ② kız da yürüyerek ona doğru geliyor.\"\n\n<b>① ve ② yerine sırasıyla hangileri getirilmelidir?</b>",
      ["① mor kapüşonlu · ② sarı kazaklı, çantalı", "① kırmızı ceketli · ② sarı kazaklı, çantalı", "① mor kapüşonlu · ② mavi kazaklı", "① çizgili tişörtlü · ② kırmızı ceketli"], "A",
      "Bir anı anlatan cümle, görseldeki kişileri giysi gibi ayırt edici ayrıntılarla doğru tanıtmalıdır.",
      "Top mor kapüşonlu çocuğun yüzüne çarpmaktadır. Yürüyen ve ona doğru gelen kız sarı kazaklı, sırt çantalı kızdır.",
      "① mor kapüşonlu, ② sarı kazaklı, çantalı.",
      {"B": "Veri okuma hatası: kırmızı ceketli kıza top çarpmaz.", "C": "Eksik adım: mavi kazaklı kız alanın kenarında durmaktadır, yürümez.", "D": "Veri okuma hatası: çizgili tişörtlü çocuk kenarda bir yeri gösterir."},
      beceri="sahne okuma", mantik="K5 çok sütunlu", **V("V01")))
    S.append(Q("K", ["görselli"], "resim",
      "Beden eğitimi dersinde oynanan bir oyunun resmi çizildi.\n\n<b>Resimde oynanan oyun hangisidir?</b>",
      ["Yakan top", "Saklambaç", "Körebe", "İp atlama"], "A",
      "Oyun, resimdeki araç ve oyuncuların durumundan tanınır.",
      "Çizgilerle bölünmüş alanın ortasındaki oyunculara top atılmakta, top bir oyuncuya çarpmaktadır.",
      "Oyun yakan toptur.",
      {"B": "Doğru ama ilgisiz: kimse saklanmamaktadır.", "C": "Doğru ama ilgisiz: gözü bağlı oyuncu yoktur.", "D": "Doğru ama ilgisiz: resimde ip yoktur."},
      beceri="görsel tanıma", mantik="K2 tek doğru", **V("V01")))
    return SET, S


# ---------------------------------------------------------------- TEST 02
def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "bağlam"], "şema",
      "Okul koridoruna \"Oyun Oynamak Neden Önemli?\" başlıklı bir infografik asıldı.\n\n<b>İnfografiğin vermek istediği ana mesaj hangisidir?</b>",
      ["Oyun oynamak bedenimize, düşünmemize, arkadaşlıklarımıza ve mutluluğumuza katkı sağlar.", "Oyun yalnızca vücudumuzu güçlendirmek için oynanır.", "Her gün en az 60 dakika ders çalışmalıyız.", "Arkadaş edinmenin tek yolu oyun oynamaktır."], "A",
      "İnfografiğin ana mesajı, başlık ve bütün kutular birlikte değerlendirilerek bulunur.",
      "Dört kutuda vücut, düşünme, arkadaşlık ve mutluluk faydaları; altta her gün en az 60 dakika hareketli oyun önerisi vardır.",
      "Ana mesaj A'dadır.",
      {"B": "Eksik adım: yalnızca bir kutuya dayanır.", "C": "Karıştırılan kavram: 60 dakika ders için değil, hareketli oyun için önerilir.", "D": "Aşırı genelleme: \"tek yol\" infografikte yoktur."},
      beceri="infografik okuma", mantik="K2 ana mesaj", **V("V09")))
    S.append(Q("O", ["görselli", "hata bulma", "bağlam"], "şema",
      "Can, infografiği okuyup sınıfa şu özeti sundu:\n(1) Oyun oynarken koşar, zıplarız; böylece vücudumuz güçlenir.\n(2) Oyunların kuralları ve planları sayesinde düşünmeyi öğreniriz.\n(3) Oyunda paylaşmayı ve sıra beklemeyi öğrenerek arkadaş ediniriz.\n(4) Her gün en az 60 dakika ekran başında oyun oynamalıyız.\n\n<b>Can'ın özetindeki numaralı cümlelerden hangisi infografikteki bilgiyle uyuşmaz?</b>",
      ["1", "2", "3", "4"], "D",
      "Özet, kaynağın bilgisini değiştirmeden aktarmalıdır.",
      "İnfografiğin altında \"Her gün en az 60 dakika hareketli oyun oynayalım!\" yazar; ekran başında oynamak önerilmez.",
      "Uyuşmayan cümle 4'tür.",
      {"A": "Doğru görünen yanlış sanma: kırmızı kutudaki bilgidir.", "B": "Doğru görünen yanlış sanma: mavi kutudaki bilgidir.", "C": "Doğru görünen yanlış sanma: yeşil kutudaki bilgidir."},
      beceri="infografik okuma", mantik="K10 hata bulma", sabit_sira=True, **V("V09")))
    S.append(Q("Z", ["görselli", "uzun şıklı", "bağlam"], "şema",
      "Öğretmen, infografikteki \"Düşünmeyi öğreniriz\" kutusuna sınıftan bir örnek eklemek istedi.\n\n<b>Bu kutuya en uygun örnek hangisidir?</b>",
      ["Satranç oynarken rakibinin hamlesini tahmin edip plan yapan Defne", "İp atlarken nefes nefese kalan ama durmadan zıplayan Ali", "Topunu oyuna yeni katılan arkadaşıyla paylaşan Emre", "Oyunda kahkahalarla gülerek eğlenen Zeynep"], "A",
      "Bir örnek, ait olduğu kutunun açıklamasıyla (\"Kurallar ve plan yaparız.\") birebir uyuşmalıdır.",
      "\"Düşünmeyi öğreniriz\" kutusunun açıklaması \"Kurallar ve plan yaparız.\"dır. Plan yapma yalnız A'da vardır.",
      "En uygun örnek A'dır.",
      {"B": "Karıştırılan kavram: \"Vücudumuz güçlenir\" kutusunun örneğidir.", "C": "Karıştırılan kavram: \"Arkadaş ediniriz\" kutusunun örneğidir.", "D": "Karıştırılan kavram: \"Mutlu oluruz\" kutusunun örneğidir."},
      beceri="infografik + uygulama", mantik="Tip3c uygulama", **V("V09")))
    S.append(Q("K", ["görselli", "karikatür"], "resim",
      "Okul gazetesinde yazısız bir karikatür yayımlandı.\n\n<b>Karikatürde verilmek istenen mesaj hangisidir?</b>",
      ["Ekran başında geçirilen zaman, arkadaşlarla oyun oynama fırsatını kaçırmamıza neden olabilir.", "Tabletler ders çalışmak için en iyi araçtır.", "Top oynamak tehlikeli bir oyundur.", "Evde oturmak dışarıda oynamaktan daha eğlencelidir."], "A",
      "Yazısız karikatürde mesaj, karşıt iki durumun (içerisi–dışarısı) karşılaştırılmasından çıkarılır.",
      "Çocuk içeride tablete gömülmüştür; pencerenin dışında arkadaşları top oynamaktadır.",
      "Mesaj A'dadır.",
      {"B": "Doğru ama ilgisiz: karikatürde ders çalışma yoktur.", "C": "Ters ilişki: dışarıdaki oyun olumlu gösterilmiştir.", "D": "Ters ilişki: karikatür bu düşünceyi eleştirir."},
      beceri="karikatür okuma", mantik="Tip3b ana mesaj", **V("V10")))
    S.append(Q("O", ["görselli", "görüş", "bağlam"], "resim",
      "Karikatür hakkında üç öğrenci şunları söyledi:\nSelin: \"Karikatürde içerisi ile dışarısı karşılaştırılarak bir mesaj verilmiş.\"\nKerem: \"Dışarıdaki çocuklar onu oyuna çağırıyor.\"\nAda: \"Çocuk, dışarıdaki oyuna katılmak için ayakkabılarını giyiyor.\"\n\n<b>Hangi öğrencinin söylediği karikatürle desteklenir?</b>",
      ["Yalnız Selin", "Yalnız Kerem", "Selin ve Kerem", "Kerem ve Ada"], "A",
      "Karikatür yorumu, çizimde gerçekten görülen ayrıntılara dayanmalıdır.",
      "Çizimde içeride tablete bakan çocuk ve dışarıda oynayan arkadaşlar karşılaştırılır. Dışarıdakiler pencereye bakmaz, seslenmez; içerideki çocuk da kalkmaz, tabletine bakar.",
      "Yalnız Selin'in söylediği desteklenir.",
      {"B": "Veri okuma hatası: dışarıdaki çocuklar onunla ilgilenmez.", "C": "Eksik adım: Kerem'in sözü çizimde yoktur.", "D": "Ters ilişki: çocuk yerinden kalkmamaktadır."},
      beceri="karikatür okuma", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V10")))
    S.append(Q("K", ["görselli", "çok sütunlu"], "resim",
      "Ece, odasını toplamadan önce (1) ve topladıktan sonra (2) fotoğrafladı.\n\n<b>Topun iki resimdeki yeri sırasıyla hangisidir?</b>",
      ["yerde · mavi kutunun üstünde", "rafta · yerde", "mavi kutunun üstünde · rafta", "yerde · rafta"], "A",
      "Önce–sonra görsellerinde aynı nesnenin yeri iki resimde ayrı ayrı bulunur.",
      "1. resimde top yerde, sağdadır; 2. resimde mavi kutunun üstünde, bebeğin yanındadır.",
      "Sıra \"yerde · mavi kutunun üstünde\"dir.",
      {"B": "Ters ilişki: iki resim karıştırılmıştır.", "C": "Veri okuma hatası: 1. resimde top yerdedir.", "D": "Veri okuma hatası: 2. resimde rafta kitap, lego ve araba vardır; top kutunun üstündedir."},
      beceri="önce–sonra karşılaştırma", mantik="K5 çok sütunlu", **V("V11")))
    S.append(Q("O", ["görselli", "düzeltme", "bağlam"], "resim",
      "Ece, toplanmış odasını anlatırken şu cümleyi yazdı:\n\"Toparladıktan sonra kitaplarımı kutuya, oyuncak arabamı da rafa koydum.\"\n\n<b>Ece'nin cümlesi 2. resme uygun olması için nasıl düzeltilmelidir?</b>",
      ["\"kitaplarımı kutuya\" yerine \"kitaplarımı rafa\" yazılmalıdır.", "\"arabamı rafa\" yerine \"arabamı kutuya\" yazılmalıdır.", "\"kitaplarımı\" yerine \"bebeğimi\" yazılmalıdır.", "Cümle resme uygundur; düzeltmeye gerek yoktur."], "A",
      "Bir anlatımı düzeltirken yalnızca görselle çelişen bölüm değiştirilir.",
      "2. resimde kitaplar üst raftadır; araba alt raftadır; bebek ve top mavi kutunun üstündedir.",
      "Cümlede yalnız \"kitaplarımı kutuya\" bölümü yanlıştır.",
      {"B": "Veri okuma hatası: araba gerçekten raftadır.", "C": "Karıştırılan kavram: bebek kutunun üstündedir ama bu değişiklik araba-raf bölümünü bozmaz, kitap hatasını da gidermez.", "D": "Doğru görünen yanlış sanma: kitaplar kutuda değildir."},
      beceri="önce–sonra karşılaştırma", mantik="Tip3d düzeltme", **V("V11")))
    S.append(Q("K", ["görselli", "kroki"], "şema",
      "Krokide bir oyun parkı kuşbakışı gösterilmiştir. Kırmızı çizgi parkın girişidir.\n\n<b>Girişten girip hiç dönmeden dümdüz yürüyen biri hangi numaralı alana ulaşır?</b>",
      ["2", "3", "4", "5"], "B",
      "Krokide yol, girişten başlanarak çizgiler izlenip bulunur.",
      "Girişten kuzeye çıkan yol, kavşaktan sonra da dümdüz devam ederek 3 numaralı alana ulaşır.",
      "Ulaşılan alan 3'tür.",
      {"A": "Veri okuma hatası: 2'ye gitmek için kavşakta doğuya dönmek gerekir.", "C": "Veri okuma hatası: 4'e gitmek için kavşakta batıya dönüp güneye inmek gerekir.", "D": "Veri okuma hatası: 5'e gitmek için doğuya dönüp güneye inmek gerekir."},
      beceri="kroki okuma", mantik="K2 yön bulma", sabit_sira=True, **V("V12")))
    S.append(Q("Z", ["görselli", "kroki", "bağlam"], "şema",
      "Park görevlisi, ziyaretçiye şu tarifi verdi:\n\"Girişten girin, ilk kavşakta batıya dönün. İkinci kavşağa geldiğinizde kuzeye dönmeyin, yola devam edin. Yol sizi bir oyun alanına götürecek.\"\n\n<b>Ziyaretçi hangi numaralı alana ulaşır?</b>",
      ["1", "2", "3", "4"], "D",
      "Yol tarifi, krokide adım adım izlenir; her dönüş pusulaya göre belirlenir.",
      "Pusulada K yukarıyı gösterir; batı soldur. İlk kavşaktan sola dönülür; ikinci kavşakta yukarı (1'e) çıkılmaz, sola devam edilir; yol aşağı kıvrılarak 4 numaralı alana ulaşır.",
      "Ziyaretçi 4 numaralı alana ulaşır.",
      {"A": "Eksik adım: ikinci kavşakta kuzeye dönülmüştür.", "B": "Ters ilişki: batı yerine doğuya dönülüp kuzeye çıkılmıştır.", "C": "Veri okuma hatası: ilk kavşakta dönülmemiştir."},
      beceri="kroki + yön", mantik="K12 yol bulma", sabit_sira=True, **V("V12")))
    S.append(Q("O", ["grafikli", "olumsuz", "bağlam"], "grafik",
      "Zeynep, 5-A'nın en sevdiği oyunları gösteren grafiği sınıfa sundu.\n\n<b>Zeynep'in sunumdaki cümlelerinden hangisi grafikle <u>çelişir</u>?</b>",
      ["\"Sınıfımızda en çok sevilen oyun saklambaçtır.\"", "\"İp atlamayı seçenler, uçurtmayı seçenlerden 2 kişi fazladır.\"", "\"Satranç, yakan toptan daha çok sevilmektedir.\"", "\"Yakan top, en çok sevilen ikinci oyundur.\""], "C",
      "Grafikle ilgili cümleler sütun değerleri karşılaştırılarak sınanır.",
      "Saklambaç 9, yakan top 7, ip atlama 5, satranç 4, uçurtma 3'tür. Satranç (4) yakan toptan (7) azdır.",
      "Grafikle çelişen cümle C'dir.",
      {"A": "Doğru görünen yanlış sanma: saklambaç 9 ile en yüksektir.", "B": "Doğru görünen yanlış sanma: 5 − 3 = 2'dir.", "D": "Doğru görünen yanlış sanma: yakan top 7 ile ikincidir."},
      beceri="grafik okuma", mantik="K3 olumsuz", **V("V13")))
    S.append(Q("O", ["görselli", "sıralama"], "resim",
      "Kutu oyununun kuralları resimlerle verilmiştir. Emre, kuralları yazıya geçirdi ama cümleleri karıştırdı:\nI. Desteden bir kart çekilir.\nII. Zar atılır.\nIII. Sıra diğer oyuncuya geçer.\nIV. Piyon, zarda gelen sayı kadar ilerletilir.\n\n<b>Resimlere göre cümlelerin doğru sırası hangisidir?</b>",
      ["II – IV – I – III", "II – I – IV – III", "IV – II – I – III", "II – IV – III – I"], "A",
      "Talimat cümleleri, resimlerdeki adım sırasına göre dizilir.",
      "1. resimde zar atılır, 2'de piyon zardaki sayı kadar ilerler, 3'te kart çekilir, 4'te sıra diğer oyuncuya geçer.",
      "Doğru sıra II – IV – I – III'tür.",
      {"B": "Veri okuma hatası: kart, piyon ilerledikten sonra çekilir.", "C": "Ters ilişki: zar atılmadan piyon ilerlemez.", "D": "Veri okuma hatası: sıra en son geçer."},
      beceri="talimat görseli", mantik="K7 sıralama", **V("V14")))
    S.append(Q("Z", ["görselli", "hata bulma"], "resim",
      "Ali, resimli kuralları arkadaşına yazıyla şöyle anlattı:\n(1) Zar atılır.\n(2) Piyon, zarda gelen sayı kadar ileri götürülür.\n(3) Desteden iki kart çekilir.\n(4) Sıra bir sonraki oyuncuya geçer.\n\n<b>Ali'nin yazdığı adımlardan hangisi resimlerle uyuşmaz?</b>",
      ["1", "2", "3", "4"], "C",
      "Yazılı talimat, resimli talimatla adım adım karşılaştırılır; sayı gibi küçük ayrıntılar da denetlenir.",
      "3. resimde desteden yalnız bir kart (beyaz kart) çekilmektedir.",
      "Uyuşmayan adım 3'tür.",
      {"A": "Doğru görünen yanlış sanma: 1. resimde zar atılır.", "B": "Doğru görünen yanlış sanma: 2. resimde piyon zardaki 3 kadar ilerler.", "D": "Doğru görünen yanlış sanma: 4. resimde sıra diğer oyuncuya geçer."},
      beceri="talimat görseli", mantik="K10 hata bulma", sabit_sira=True, **V("V14")))
    S.append(Q("K", ["görselli", "bağlam"], "resim",
      "Okul maçında hakemlik yapan öğretmen, oyunu durdurup çizgili tişörtlü Emre'ye sarı kart gösterdi.\n\n<b>Resme göre hakem Emre'ye neden sarı kart göstermiş olabilir?</b>",
      ["Emre, rakibini düşürdüğü için", "Emre, gol attığı için", "Emre, maçı kazandığı için", "Emre, topu kaleye geri götürdüğü için"], "A",
      "Bir resimdeki olayın nedeni, olayın hemen yanındaki ayrıntılardan çıkarılır.",
      "Hakem sarı kartı Emre'ye gösterir; Emre'nin yanında yerde düşmüş bir oyuncu vardır; Emre başı önde durmaktadır.",
      "Hakem, Emre rakibini düşürdüğü için kart göstermiş olabilir.",
      {"B": "Ters ilişki: gol atana ceza verilmez.", "C": "Ters ilişki: kazanmak ceza gerektirmez; maç da sürmektedir.", "D": "Doğru ama ilgisiz: resimde böyle bir hareket yoktur."},
      beceri="sahne çıkarımı", mantik="K2 neden bulma", **V("V15")))
    S.append(Q("Z", ["görselli", "öncüllü"], "resim",
      "Sarı kart resmiyle ilgili şu yargılar ileri sürüldü:\nI. Yerdeki oyuncu, Emre'nin bir hareketi sonucunda düşmüş olabilir.\nII. Hakem, oyunu durdurup Emre'yi uyarmıştır.\nIII. Hakem, Emre'yi maçtan çıkarmıştır.\n\n<b>Hangi yargılar resimle desteklenebilir?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Resimden yapılan çıkarım, resimdeki ayrıntılarla ve bilinen kurallarla uyuşmalıdır.",
      "Yerdeki oyuncu Emre'nin hemen yanındadır. Hakemin elindeki kart sarıdır; sarı kart uyarıdır, oyundan çıkarma kırmızı kartla olur.",
      "Desteklenen yargılar I ve II'dir.",
      {"A": "Eksik adım: sarı kart bir uyarıdır; II de doğrudur.", "C": "Karıştırılan kavram: sarı kart uyarıdır, oyundan çıkarma değildir.", "D": "Karıştırılan kavram: III, kırmızı kartın anlamıdır."},
      beceri="sahne çıkarımı", mantik="K1 öncüllü", sabit_sira=True, **V("V15")))
    S.append(Q("O", ["görselli", "çok sütunlu", "bağlam"], "resim",
      "Dede, çocukluğunu (1) ve torununun bugününü (2) karşılaştıran resimleri gösterdi.\n\n<b>İki resimdeki oyunun oynandığı yer ve oyun arkadaşı durumu aşağıdakilerin hangisinde doğru verilmiştir?</b>",
      ["1: köyde açık havada, arkadaşıyla · 2: evde salonda, tek başına", "1: evde salonda, arkadaşıyla · 2: köyde açık havada, tek başına", "1: köyde açık havada, tek başına · 2: evde salonda, arkadaşıyla", "1: okul bahçesinde, arkadaşıyla · 2: evde salonda, arkadaşıyla"], "A",
      "Karşılaştırma görsellerinde her ölçüt (yer, kişi sayısı) iki resimde ayrı ayrı okunur.",
      "1. resimde köy evlerinin önünde iki çocuk topaç çevirir. 2. resimde salonda koltuğun yanında bir çocuk tek başına tablete bakar.",
      "Doğru karşılaştırma A'dadır.",
      {"B": "Ters ilişki: iki resmin yerleri karıştırılmıştır.", "C": "Ters ilişki: arkadaş durumu karıştırılmıştır.", "D": "Veri okuma hatası: 1. resim köydedir; 2. resimde çocuk yalnızdır."},
      beceri="karşılaştırma görseli", mantik="K5 çok sütunlu", **V("V16")))
    S.append(Q("O", ["görselli", "olumsuz"], "resim",
      "Dedenin gösterdiği iki resim sınıfta tartışıldı.\n\n<b>Bu resimlerden hareketle aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
      ["Geçmişte çocuklar oyunlarını daha çok açık havada oynuyordu.", "Bugün bazı çocuklar oyunlarını ekran başında oynuyor.", "Geçmişte oyuncaklar daha çok basit araçlardan oluşuyordu.", "Bugünün çocukları, dedelerinin çocukluğundan daha mutludur."], "D",
      "Görselden çıkarım yapılırken görselin göstermediği duygusal değerlendirmeler kesin yargı gibi söylenemez.",
      "1. resimde köyde topaç, 2. resimde salonda tablet vardır; mutluluk karşılaştırması gösterilmez.",
      "Söylenemeyecek yargı D'dir.",
      {"A": "Doğru görünen yanlış sanma: 1. resim açık havadadır.", "B": "Doğru görünen yanlış sanma: 2. resimde tablet vardır.", "C": "Doğru görünen yanlış sanma: topaç basit bir oyuncaktır."},
      beceri="karşılaştırma görseli", mantik="K3 olumsuz", **V("V16")))
    S.append(Q("K", ["D/Y", "bağlam"], "metin",
      "Öğretmen, \"Bir görseli okurken nelere dikkat ederiz?\" diye sordu. Öğrenciler şu cümleleri söyledi:\n1. Görseldeki renkler ve simgeler de anlam taşır.\n2. Levhalardaki kırmızı çerçeve ve çapraz çizgi çoğunlukla yasak bildirir.\n3. Karikatürlerde mesaj her zaman yazıyla verilir.\n4. Sütun grafikte sütunun uzunluğu, değerin büyüklüğünü gösterir.\n\n<b>Cümleler doğru (D) ya da yanlış (Y) olarak sırasıyla nasıl işaretlenmelidir?</b>",
      ["D – D – Y – D", "D – Y – Y – D", "D – D – D – Y", "Y – D – Y – D"], "A",
      "Görsel okuma, renk, simge, çizim ve grafik ögelerinin her birinin anlam taşıdığını bilmeyi gerektirir.",
      "Renk ve simgeler anlam taşır (D); kırmızı çerçeve ve çapraz çizgi yasak bildirir (D); yazısız karikatürler de vardır (Y); sütun uzunluğu değeri gösterir (D).",
      "Doğru sıra D – D – Y – D'dir.",
      {"B": "Veri okuma hatası: 2. cümle doğrudur.", "C": "Aşırı genelleme: karikatürlerde mesaj her zaman yazıyla verilmez.", "D": "Veri okuma hatası: 1. cümle doğrudur."},
      beceri="görsel okuma stratejisi", mantik="K9 D/Y", sabit_sira=True, baglam=True))
    S.append(Q("K", ["bağlam", "başlık"], "metin",
      "Defne, okul gazetesi için çektiği fotoğrafı şöyle anlattı:\n\"Fotoğrafta bir dede, iki torununa topaç çevirmeyi gösteriyor. Arkada eski bir taş ev ve meraklı gözlerle onları izleyen bir kedi var.\"\n\n<b>Bu fotoğrafın altına yazılabilecek en uygun açıklama hangisidir?</b>",
      ["Geleneksel oyunlar kuşaktan kuşağa aktarılıyor", "Kedilerin oyun sevgisi", "Eski taş evlerin yapılışı", "Teknolojinin çocuklar üzerindeki etkisi"], "A",
      "Bir fotoğrafın alt yazısı, fotoğrafın asıl konusunu yansıtmalıdır; arka plandaki ayrıntılar asıl konu değildir.",
      "Fotoğrafın odağında dedenin torunlarına geleneksel bir oyunu öğretmesi vardır; ev ve kedi arka plandadır.",
      "En uygun alt yazı A'dır.",
      {"B": "Eksik adım: kedi arka plandaki bir ayrıntıdır.", "C": "Eksik adım: ev arka plandır.", "D": "Doğru ama ilgisiz: fotoğrafta teknoloji yoktur."},
      beceri="görsel–alt yazı", mantik="Tip3b başlık bulma"))
    S.append(Q("Z", ["tablolu", "eşleştirme"], "tablo",
      "Öğretmen, tabloda bazı görsel türlerini ve örneklerini verdi. Öğrencilerden her görsel türünü en çok hangi amaçla kullanıldığıyla eşleştirmelerini istedi.\nAmaçlar: a) bir etkinliği duyurmak · b) bilgiyi kısa ve düzenli sunmak · c) bir durumu eleştirmek ya da güldürmek · ç) kısa ve hızlı uyarıda bulunmak\n\n<b>Görsel türleri ve amaçları aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
      ["1-a · 2-b · 3-c · 4-ç", "1-b · 2-a · 3-c · 4-ç", "1-a · 2-c · 3-b · 4-ç", "1-ç · 2-b · 3-c · 4-a"], "A",
      "Her görsel türünün kendine özgü bir iletişim amacı vardır.",
      "Afiş bir etkinliği duyurur; infografik bilgiyi kısa ve düzenli sunar; karikatür eleştirir ya da güldürür; levha kısa ve hızlı uyarı verir.",
      "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: afiş ile infografiğin amaçları karıştırılmıştır.", "C": "Karıştırılan kavram: infografik ile karikatürün amaçları karıştırılmıştır.", "D": "Karıştırılan kavram: afiş ile levhanın amaçları karıştırılmıştır."},
      beceri="görsel türleri", mantik="K6 eşleştirme",
      tablo={"baslik": ["No", "Görsel türü", "Örnek"], "satirlar": [["1", "Afiş", "Okul Oyun Şenliği duyurusu"], ["2", "İnfografik", "Oyun oynamanın faydaları"], ["3", "Karikatür", "Tablete gömülmüş çocuk"], ["4", "Levha", "Çimlere basmayınız"]]}))
    S.append(Q("Z", ["görselli", "belge", "uzun şıklı", "karar"], "belge",
      "Okul panosundaki afişi dört öğrenci okudu.\n\n<b>Afişteki bilgilere göre hangi öğrenci şenliğe katılabilir?</b>",
      ["6. sınıftaki Kerem, şenliğe sınıf arkadaşlarıyla katılmak istiyor.", "4. sınıftaki Burak, ağabeyiyle birlikte şenliğe gelmek istiyor.", "5-C sınıfındaki Ada, 23 Ekim Cuma öğleden sonra okul bahçesinde olacak.", "5-A sınıfındaki Selin, şenliğin cumartesi olduğunu düşünüp o gün okula gelecek."], "C",
      "Karar, afişteki bütün koşullar (katılım, tarih, saat, yer) birlikte uygulanarak verilir.",
      "Afişe göre şenliğe tüm 5. sınıflar katılır; şenlik 23 Ekim Cuma 13.30-16.00 arasında okul bahçesindedir.",
      "Katılabilecek öğrenci Ada'dır.",
      {"A": "Eksik adım: katılım koşulu 5. sınıflardır.", "B": "Eksik adım: katılım koşulu 5. sınıflardır.", "D": "Veri okuma hatası: şenlik cuma günüdür."},
      beceri="afiş okuma + karar", mantik="Tip3k karar", sabit_sira=False, **V("V08")))
    return SET, S


# ---------------------------------------------------------------- TEST 03
def grafik_teneffus(SET):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    gun = ["Pazartesi", "Salı", "Çarşamba\n(yağmurlu)", "Perşembe", "Cuma"]; v = [120, 135, 30, 125, 140]
    ax.bar(gun, v, color=["#4A7FC1", "#4A7FC1", "#9AA5B1", "#4A7FC1", "#4A7FC1"], edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(v): ax.text(i, x + 3, str(x), ha="center", fontsize=11, fontweight="bold")
    ax.set_ylabel("Öğrenci sayısı"); ax.set_ylim(0, 160); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title("Teneffüste okul bahçesinde oynayan öğrenci sayısı", fontweight="bold"); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); os.makedirs(SET + "/gorseller", exist_ok=True); fig.savefig(SET + "/gorseller/T5_O7_G01.png", facecolor="white"); plt.close(fig)
    return {"gorsel": "gorseller/T5_O7_G01.png", "cizim": {"tur": "grafik", "tarif": "Sütun grafik: teneffüste bahçede oynayan öğrenci sayısı; Pzt 120, Salı 135, Çarşamba (yağmurlu) 30, Perşembe 125, Cuma 140.", "durum": "cizildi", "cizen": "matplotlib"}}


def test03():
    SET, V = kur(3); S = []
    G = grafik_teneffus(SET)
    S.append(Q("K", ["görselli", "D/Y"], "resim",
      "Geleneksel oyun resimleriyle ilgili aşağıdaki cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. 4. resimde dede, torununa topaç oyununu göstermektedir.\n2. 1. resimdeki kız tek başına ip atlamaktadır.\n3. 3. resimdeki çocuk ayakta dimdik durarak misket oynamaktadır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – D – Y", "D – Y – Y", "Y – D – D", "D – D – D"], "A",
      "Her cümle, ilgili resimdeki ayrıntıyla tek tek karşılaştırılır.",
      "4. resimde dede topacı gösterir (D); 1. resimde kız tek başına ip atlar (D); 3. resimdeki çocuk bilyelere doğru eğilmiştir (Y).",
      "Doğru sıra D – D – Y'dir.",
      {"B": "Veri okuma hatası: 1. resimde kız yalnızdır.", "C": "Veri okuma hatası: 1. cümle doğru, 3. cümle yanlıştır.", "D": "Eksik adım: 3. resimdeki çocuğun duruşu gözden kaçmıştır."},
      beceri="sahne okuma", mantik="K9 D/Y", sabit_sira=True, **V("V07")))
    S.append(Q("O", ["grafikli", "bağlam"], "grafik",
      "Okulun beden eğitimi öğretmeni, bir hafta boyunca teneffüslerde bahçede oynayan öğrencileri saydı ve sonuçları grafiğe döktü.\n\n<b>Grafikteki bilgilerden hareketle hangi çıkarım yapılabilir?</b>",
      ["Hava yağmurlu olduğunda bahçede oynayan öğrenci sayısı belirgin biçimde azalmıştır.", "Öğrenciler bahçede en çok pazartesi günü oynamıştır.", "Bahçede oynayan öğrenci sayısı her gün bir önceki güne göre artmıştır.", "Yağmurlu günde hiçbir öğrenci bahçeye çıkmamıştır."], "A",
      "Grafikten çıkarım yapılırken değerler karşılaştırılır ve grafikte verilen ek bilgiler (yağmurlu) dikkate alınır.",
      "Yağmurlu çarşamba günü 30, öteki günler 120-140 öğrencidir. En yüksek değer cuma (140) günüdür.",
      "Yapılabilecek çıkarım A'dır.",
      {"B": "Veri okuma hatası: en yüksek değer cumadır.", "C": "Veri okuma hatası: çarşamba günü sayı düşmüştür.", "D": "Aşırı genelleme: çarşamba günü de 30 öğrenci oynamıştır."},
      beceri="grafik okuma", mantik="Tip3c çıkarım", gorsel=G["gorsel"], cizim=G["cizim"]))
    S.append(Q("Z", ["grafikli", "karar", "uzun şıklı"], "grafik",
      "Okul müdürü grafiği inceledi. Bütün öğrencilerin her gün hareketli oyun oynayabilmesini istiyor.\n\n<b>Müdürün grafikte görülen sorunu çözmek için vereceği en uygun karar hangisidir?</b>",
      ["Yağmurlu günlerde teneffüslerde spor salonunu öğrencilerin oyununa açmak", "Cuma günleri bahçede oynayan çok olduğu için cuma teneffüslerini kısaltmak", "Bahçeye yeni oturma bankları yerleştirmek", "Pazartesi günleri okulda bir oyun şenliği düzenlemek"], "A",
      "Karar, grafikte görülen sorunun nedenine yönelik olmalıdır.",
      "Sorun, yağmurlu günde bahçede oynayan öğrenci sayısının 30'a düşmesidir. Bunun nedeni havadır; kapalı bir oyun alanı bu sorunu çözer.",
      "En uygun karar A'dır.",
      {"B": "Ters ilişki: sorun olmayan bir günü kısaltır.", "C": "Doğru ama ilgisiz: oturma hareketli oyunu artırmaz.", "D": "Doğru ama ilgisiz: pazartesi zaten sorun yoktur."},
      beceri="grafik + karar", mantik="Tip3k karar", gorsel=G["gorsel"], cizim=G["cizim"]))
    S.append(Q("K", ["görselli", "başlık"], "resim",
      "Okul sergisinde yan yana asılan iki resme bir başlık konacaktır.\n\n<b>Bu iki resim için en uygun başlık hangisidir?</b>",
      ["Dün ve Bugün: Oyunlar Nasıl Değişti?", "Köyde Bir Gün", "Tabletimle Oynuyorum", "Topaç Nasıl Yapılır?"], "A",
      "İki görselin ortak başlığı, ikisini birlikte kapsamalıdır.",
      "1. resimde geçmişte köyde topaç, 2. resimde bugün evde tablet gösterilmektedir; iki dönem karşılaştırılır.",
      "En uygun başlık A'dır.",
      {"B": "Eksik adım: yalnız 1. resmi kapsar.", "C": "Eksik adım: yalnız 2. resmi kapsar.", "D": "Doğru ama ilgisiz: resimlerde topacın yapılışı yoktur."},
      beceri="karşılaştırma görseli", mantik="Tip3b başlık bulma", **V("V16")))
    S.append(Q("O", ["görselli", "sıralama"], "resim",
      "Resimli öyküyü anlatmak için şu cümleler yazıldı:\nI. Zeynep, yerdeki arkadaşına doğru gelip ona seslendi.\nII. İki arkadaş gülerek birlikte yürüdü.\nIII. Ali, koşarken dengesini kaybedip yere düştü.\nIV. Ali'nin annesi onu arabayla parktan aldı.\n\n<b>Cümleler resimlere göre sıralandığında hangi sıra oluşur ve hangi cümle dışarıda kalır?</b>",
      ["III – I – II; IV dışarıda kalır.", "I – III – II; IV dışarıda kalır.", "III – I – IV; II dışarıda kalır.", "III – II – I; IV dışarıda kalır."], "A",
      "Resimli öyküde cümleler resimlerin sırasına göre dizilir; resimde karşılığı olmayan cümle dışarıda kalır.",
      "1. resimde Ali düşer (III), 2. resimde Zeynep gelip seslenir (I), 3. resimde ikisi birlikte yürür (II). Annenin geldiği bir resim yoktur.",
      "Sıra III – I – II'dir; IV dışarıda kalır.",
      {"B": "Ters ilişki: Zeynep, Ali düştükten sonra gelir.", "C": "Veri okuma hatası: anneyle ilgili resim yoktur; II ise 3. resimdir.", "D": "Ters ilişki: 2. ve 3. resimler yer değiştirmiştir."},
      beceri="resimli öykü", mantik="K7 sıralama", **V("V06")))
    S.append(Q("O", ["görselli", "kroki", "boşluk doldurma"], "şema",
      "Parka ilk kez gelen bir aileye görevli şu tarifi verdi:\n\"Girişten girince ilk kavşakta doğuya dönün. İkinci kavşaktan kuzeye dönerseniz ① numaralı alana, dönmeden devam ederseniz ② numaralı alana varırsınız.\"\n\n<b>① ve ② yerine sırasıyla hangi numaralar gelmelidir?</b>",
      ["2 · 5", "1 · 4", "5 · 2", "3 · 5"], "A",
      "Tarif krokide adım adım uygulanır; pusula yönleri doğru okunur.",
      "K yukarıdır, doğu sağdır. İlk kavşaktan sağa dönülür; ikinci kavşaktan yukarı çıkılırsa 2'ye, sağa devam edilip aşağı inilirse 5'e varılır.",
      "① 2, ② 5'tir.",
      {"B": "Ters ilişki: doğu yerine batıya dönülmüştür.", "C": "Ters ilişki: iki boşluk yer değiştirmiştir.", "D": "Veri okuma hatası: 3'e ilk kavşakta dönmeden gidilir."},
      beceri="kroki + yön", mantik="K8 boşluk doldurma", sabit_sira=True, **V("V12")))
    S.append(Q("Z", ["görselli", "görüş", "bağlam"], "resim",
      "Ece'nin odasının toplanmadan önceki (1) ve sonraki (2) resimleri hakkında üç öğrenci şunları söyledi:\nSelin: \"İkinci resimde bütün oyuncaklar rafa yerleştirilmiş.\"\nKerem: \"Kitaplar ilk resimde yerdeydi, ikinci resimde rafa kaldırılmış.\"\nAda: \"İkinci resimde bebek ile top, mavi kutunun üstüne konmuştur.\"\n\n<b>Hangi öğrencilerin söyledikleri resimlerle desteklenebilir?</b>",
      ["Yalnız Kerem", "Selin ve Kerem", "Kerem ve Ada", "Selin ve Ada"], "C",
      "Görselden yapılan yorumlar, görseldeki ayrıntılarla ya da görselden mantıkla çıkarılabilen sonuçlarla desteklenmelidir.",
      "İkinci resimde bebek ve top kutunun üstünde, uçurtma yerde durur; yani oyuncakların hepsi rafta değildir. Kitaplar ilk resimde yerde, ikincide raftadır. Bebek ile top ikinci resimde mavi kutunun üstündedir.",
      "Desteklenen yorumlar Kerem'in ve Ada'nındır.",
      {"A": "Eksik adım: Ada'nın söylediği de resimde görülür.", "B": "Aşırı genelleme: oyuncakların hepsi rafta değildir.", "D": "Aşırı genelleme: Selin'in \"bütün\" yargısı resimle çelişir."},
      beceri="önce–sonra karşılaştırma", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V11")))
    S.append(Q("K", ["görselli", "öncüllü"], "resim",
      "Yakan top resmiyle ilgili şu cümleler yazıldı:\nI. Topun çarptığı çocuk mor kapüşonludur.\nII. Oyun alanı çizgilerle bölümlere ayrılmıştır.\nIII. Oyunculardan biri topu eliyle tutmaktadır.\n\n<b>Hangileri resme uygundur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Resmi anlatan cümleler resimdeki ayrıntıyla birebir uymalıdır.",
      "Top havada, mor kapüşonlu çocuğa çarpmaktadır; alan çizgilerle üç bölüme ayrılmıştır; topu tutan kimse yoktur.",
      "Uygun cümleler I ve II'dir.",
      {"A": "Eksik adım: II de resimle uyuşur.", "C": "Veri okuma hatası: top kimsenin elinde değildir.", "D": "Veri okuma hatası: III resimle çelişir."},
      beceri="sahne okuma", mantik="K1 öncüllü", sabit_sira=True, **V("V01")))
    S.append(Q("O", ["bağlam", "düzeltme"], "metin",
      "Ece, sınıf panosu için bir resim çizecek. Çizmeden önce resmini şöyle tasarladı:\n(I) Resimde yağmurlu bir sonbahar günü görülüyor. (II) Ağaçların dalları neredeyse çıplak, yerde sarı yapraklar var. (III) Park bankları ıslak olduğu için kimse oturmuyor. (IV) Çocuklar güneşin altında terlemiş, şapkalarıyla yüzlerini yelpazeliyor.\n\n<b>Ece'nin tasarımında öteki cümlelerle çelişen ve resmin bütünlüğünü bozan cümle hangisidir?</b>",
      ["I", "II", "III", "IV"], "D",
      "Bir resmin tasarımındaki bütün ayrıntılar aynı ana (mevsim, hava) uymalıdır; çelişen ayrıntı resmin iletisini bozar.",
      "I, II ve III yağmurlu sonbahar gününe uyar. IV ise sıcak, güneşli bir günü anlatır.",
      "Çelişen cümle IV'tür.",
      {"A": "Doğru görünen yanlış sanma: anlatımın ana durumunu verir.", "B": "Doğru görünen yanlış sanma: sonbaharla uyuşur.", "C": "Doğru görünen yanlış sanma: yağmurlu günle uyuşur."},
      beceri="görsel anlatım tutarlılığı", mantik="Tip3d düzeltme", sabit_sira=True))
    S.append(Q("Z", ["görselli", "çok sütunlu", "uzun şıklı"], "şema",
      "Sınıf, infografikteki \"Mutlu oluruz\" ve \"Arkadaş ediniriz\" kutularına birer örnek davranış ekleyecektir.\n\n<b>Kutulara sırasıyla en uygun örnekler aşağıdakilerin hangisinde verilmiştir?</b>",
      ["Mutlu oluruz: oyunda kahkahalarla gülen Zeynep · Arkadaş ediniriz: misketlerini yeni gelen öğrenciyle paylaşan Emre",
       "Mutlu oluruz: misketlerini yeni gelen öğrenciyle paylaşan Emre · Arkadaş ediniriz: oyunda kahkahalarla gülen Zeynep",
       "Mutlu oluruz: satrançta plan yapan Defne · Arkadaş ediniriz: ip atlayarak bacaklarını güçlendiren Ali",
       "Mutlu oluruz: oyunda kahkahalarla gülen Zeynep · Arkadaş ediniriz: ip atlayarak bacaklarını güçlendiren Ali"], "A",
      "Her örnek, kutunun başlığı ve alt açıklamasıyla (\"Gülmek bize iyi gelir.\" · \"Paylaşır, sıra bekleriz.\") uyuşmalıdır.",
      "\"Mutlu oluruz\" kutusu gülmeyi, \"Arkadaş ediniriz\" kutusu paylaşmayı ve sıra beklemeyi anlatır.",
      "Doğru örnekler A'dadır.",
      {"B": "Ters ilişki: örnekler yer değiştirmiştir.", "C": "Karıştırılan kavram: plan yapma \"Düşünmeyi öğreniriz\", ip atlama \"Vücudumuz güçlenir\" kutusuna aittir.", "D": "Eksik adım: ikinci örnek \"Vücudumuz güçlenir\" kutusuna aittir."},
      beceri="infografik + uygulama", mantik="K5 çok sütunlu", **V("V09")))
    return SET, S


if __name__ == "__main__":
    sec = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
    for n, f in ((1, test01), (2, test02), (3, test03)):
        if n not in sec: continue
        SET, S = f()
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_O7", baslik_konu="Görsel Okuma")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
