"""T.Y.5.3 · Yazısında içerik ve yapıya yönelik seçimler · Test 01 (20) + Test 02 (20) + Test 03 (10).
Paragraf türü (öyküleyici, betimleyici, bilgilendirici, karşılaştırma, sebep-sonuç, problem-çözüm), giriş-gelişme-sonuç, mektup ve haber yapısı, zaman sırası, başlık ve sonuç seçimi. Kullanım: python3 y3_testler.py [1 2 3]"""
import sys, json, os, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.Y.5.3", "Yazısında içerik ve yapıya yönelik seçimlerini yönetebilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · içerik ve yapı seçimleri"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.Y.5.3/"
GK = "/mnt/project-files/gorseller/turkce/5/T.Y.5.3/"
ETIKETLI = {"V02": ["3", "1", "4", "2"], "V06": None, "V07": None, "V11": None, "V12": None}
TARIF = {
 "V01": "Bir yazı sayfası: dört paragraf; yanlarında renkli köşeli ayraçlar: 1. paragraf mavi, 2. ve 3. paragraf yeşil, 4. paragraf kırmızı.",
 "V02": "Dört resim, numaralar karışık: 3 Ali'nin topu çitin üstünden komşu bahçesine uçuyor; 1 Ali kırmızı çatılı evin kapısını çalıyor; 4 dede Ali'ye topu veriyor, top Ali'nin ayağının dibinde; 2 Ali dedeye bir tabak kurabiye uzatıyor.",
 "V03": "Köy evinin bahçesi: asmanın altında masada sebze tabağının önünde oturan gümüş saçlı, gözlüklü nine; üzüm salkımları; iki tavuk; sepet dolusu domates; pembe, sarı ve mor çiçekli üç saksı; turuncu tekir kedi; arkada taş evler ve çeşme.",
 "V04": "Yazısız bilgi şeması: ortada çiçeğe konmuş bal arısı; dört kutuda sol üstte petek, sağ üstte arı kovanı, sol altta çiçek tozu, sağ altta bal kavanozu.",
 "V05": "Okla bağlı dört kutu: güneş ve çatlamış toprak; kurumuş ekinler; üzerinde boş sepet olan pazar tezgâhı; sandalyede başı önünde oturan çiftçi.",
 "V06": "İki resim: 1 yere çöpler atılmış park; 2 çocuklar parkı temizlemiş, parka yeni yeşil çöp kutusu konmuş.",
 "V07": "İki resim: 1 köy: taş evler, tarlada traktör, inek; 2 şehir: çok katlı apartmanlar, cami, yolda otobüs.",
 "V08": "Karışık dizilmiş dört kart, her kartın başında boş daire ve bir simge, yanında satırlar: yukarıdan aşağı 1. kart top, 2. kart doğan güneş, 3. kart ay, 4. kart ev.",
 "V09": "Mektup sayfası, renkli ayraçlar: sağ üstte mor (kısa satır), solda turuncu (kısa satır), mavi paragraf, yeşil paragraf, kırmızı paragraf, sağ altta camgöbeği (kısa satır).",
 "V10": "Gazete sayfası: en üstte kırmızı çerçeveli kalın şerit; solda mavi çerçeveli fotoğraf; sağda turuncu çerçeveli kalın satırlar; altta yeşil çerçeveli uzun metin.",
 "V11": "Üç resim, köşede saat: 1 saat 7, Ali mutfakta kahvaltı ediyor; 2 saat 12, Ali okul bahçesinde yürüyor; 3 saat 8, akşam Ali salonda masada ödev yapıyor.",
 "V12": "Dört resim: 1 Defne fidan dikiyor; 2 Defne fidanı sulama kabıyla suluyor; 3 fırtına, şimşek, fidan yana eğilmiş; 4 boş, ortasında soru işareti.",
 "G01": "Sütun grafik, 5-B sınıfındaki 30 öğrencinin okul dergisine yazdığı yazının türü: öyküleyici 9, betimleyici 7, bilgilendirici 6, karşılaştırma 5, mektup 3.",
 "G02": "Sütun grafik, öğretmenin incelediği 32 yazıda eksik ya da zayıf bulunan bölüm: başlık 4, giriş 8, gelişme 6, sonuç 14.",
}

def _bar(ad, e, d, baslik, ymax, renk, ylab):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=renk, edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel(ylab); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False); plt.xticks(fontsize=10)
    fig.tight_layout(); fig.savefig(GK + f"T5_Y3_{ad}.png", facecolor="white"); plt.close(fig)

def grafikler():
    _bar("G01", ["Öyküleyici", "Betimleyici", "Bilgilendirici", "Karşılaştırma", "Mektup"], [9, 7, 6, 5, 3], "Okul dergisine yazdığınız yazının türü", 11, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8", "#D9644A"], "Öğrenci sayısı")
    _bar("G02", ["Başlık", "Giriş", "Gelişme", "Sonuç"], [4, 8, 6, 14], "Yazılarda eksik ya da zayıf bulunan bölüm", 16, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#D9644A"], "Yazı sayısı")
grafikler()

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.Y.5.3", v, TARIF[v])
        if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.Y.5.3", v, SET, etiket=(v in ETIKETLI), adlar=ETIKETLI.get(v)), "cizim": c}
    return SET, V

D01 = "Defne'nin \"Kitap Okumanın Yararları\" başlıklı yazısının sayfası görülmektedir. Defne, yazısının bölümlerini paragrafların yanına koyduğu renkli ayraçlarla göstermiştir."
D02 = "Ali'nin yaşadığı bir olayı anlatan dört resim, karışık sırayla numaralandırılmıştır. Ali bu olayı öyküleyici bir yazıyla anlatacaktır."
D03 = "Ada, yaz tatilinde gittiği anneannesinin köyündeki bahçeyi, okuyanın gözünde canlanacak biçimde anlatmak istiyor. Resim, Ada'nın anlatacağı bahçeyi göstermektedir."
D04 = "Zeynep, \"Bal Arıları\" konulu bir yazı yazmadan önce resimdeki yazısız şemayı hazırladı. Yazısında okuyucuya bal arıları hakkında bilgi verecek."
D05 = "Kaan, kurak geçen bir yılda köylerinde yaşananları dört kutuda resimledi. Son kutuya, ürünü olmadığı için üzülen çiftçi dedesini çizdi. Kutular oklarla birbirine bağlanmıştır."
D06 = "Selin, mahallesindeki parkla ilgili okul gazetesine bir yazı yazacak. 1. resim parkın önceki hâlini, 2. resim öğrencilerin yaptığı çalışmadan sonraki hâlini göstermektedir."
D07 = "Kerem, \"Köyde ve Şehirde Hayat\" başlıklı bir yazı yazacak. Yazısını planlamak için resimdeki iki görüntüyü kullanıyor."
D08 = "Kerem, bir cumartesi gününü anlatan yazısının dört paragrafını kartlara yazdı. Her kartın başına paragrafı hatırlatan bir simge çizdi ama kartları karışık dizdi. Kartlar yukarıdan aşağıya 1, 2, 3 ve 4. karttır."
D09 = "Elif'in köydeki dedesine yazdığı mektubun bölümleri, resimde renkli ayraçlarla gösterilmiştir."
D10 = "Okul gazetesinde yayımlanacak bir haberin sayfa düzeni görülmektedir. Haberin bölümleri farklı renkli çerçevelerle gösterilmiştir; iki yeşil çerçeve aynı bölümün parçalarıdır."
D11 = "Ali, \"Bir Günüm\" başlıklı yazısını üç resimden yararlanarak yazacak. Resimlerin köşesindeki saatler olayların ne zaman gerçekleştiğini göstermektedir."
D12 = "Defne'nin yaşadıklarını anlatan dört resim görülmektedir. Öykünün son resmi boş bırakılmıştır."
G1 = "Türkçe öğretmeni, 5-B sınıfındaki 30 öğrencinin okul dergisine yazdığı yazıları türlerine göre ayırdı. Her öğrenci bir yazı yazdı. Sonuçlar grafikte verilmiştir."
G2 = "Türkçe öğretmeni, öğrencilerin yazdığı 32 yazıyı inceledi. Her yazıda en çok eksik ya da zayıf bulduğu bir bölümü belirledi. Sonuçlar grafikte verilmiştir."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D01 + "\n\n<b>Mavi ayraçla gösterilen bölüm yazının hangi bölümüdür?</b>",
      ["Giriş", "Gelişme", "Sonuç", "Başlık"], "A",
      "Yazılar genellikle giriş, gelişme ve sonuç bölümlerinden oluşur; giriş ilk paragraftır, konuyu tanıtır.", "Mavi ayraç en üstteki ilk paragrafın yanındadır; ardından iki yeşil, en sonda kırmızı paragraf gelir.", "Mavi bölüm giriştir.",
      {"B": "Veri okuma hatası: gelişme yeşil ayraçlı iki paragraftır.", "C": "Veri okuma hatası: sonuç en alttaki kırmızı paragraftır.", "D": "Karıştırılan kavram: başlık bir paragraf değildir."}, beceri="yazının bölümleri", mantik="K2 yapı belirleme", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D01 + "\n\n<b>Defne'nin kırmızı ayraçlı bölüme yazacağı cümle aşağıdakilerden hangisi olursa yazının yapısına en uygun olur?</b>",
      ["Kısacası kitaplar hem bilgimizi artırır hem de hayal gücümüzü geliştirir; her gün biraz okumalıyız.", "Bu yazımda size kitap okumanın yararlarından söz edeceğim.", "Kitap okumak, ilk olarak kelime hazinemizi zenginleştirir.", "Geçen hafta okul kütüphanesine yeni kitaplar geldi."], "A",
      "Sonuç bölümünde yazı toparlanır, ana düşünce özetlenir ya da bir öneriyle bitirilir.", "Kırmızı ayraç en son paragrafı, yani sonucu gösterir. A, söylenenleri özetleyip bir öneriyle yazıyı bitirir.", "Uygun cümle A'dır.",
      {"B": "Karıştırılan kavram: konuyu tanıtan bu cümle giriş bölümüne uygundur.", "C": "Karıştırılan kavram: tek bir yararı açıklayan bu cümle gelişmeye uygundur.", "D": "Doğru ama ilgisiz: bu cümle konunun dışındadır."}, beceri="sonuç bölümü", mantik="K8 boşluk doldurma", **V("V01")))
    S.append(Q("K", ["görselli", "metin", "sıralama"], "resim", D02 + "\n\n<b>Olayların oluş sırasına göre resimler hangi sırayla dizilmelidir?</b>",
      ["3 - 1 - 4 - 2", "1 - 3 - 4 - 2", "3 - 4 - 1 - 2", "3 - 1 - 2 - 4"], "A",
      "Öyküleyici yazılarda olaylar oluş sırasına göre anlatılır.", "Önce top komşu bahçesine kaçar (3), Ali kapıyı çalar (1), dede topu verir (4), Ali teşekkür için kurabiye götürür (2).", "Doğru sıra 3 - 1 - 4 - 2'dir.",
      {"B": "Ters ilişki: top kaçmadan kapı çalınmaz.", "C": "Ters ilişki: kapı çalınmadan dede topu vermez.", "D": "Ters ilişki: kurabiye, top geri alındıktan sonra götürülür."}, beceri="olay sırası", mantik="K7 sıralama", **V("V02")))
    S.append(Q("Z", ["görselli", "metin", "çok sütunlu"], "resim", D02 + "\n\n<b>Ali'nin yazısında giriş ve sonuç bölümlerinde anlatacağı olaylar aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Giriş: topun komşu bahçesine kaçması · Sonuç: dedeye kurabiye götürülmesi", "Giriş: komşunun kapısının çalınması · Sonuç: dedenin topu vermesi", "Giriş: dedeye kurabiye götürülmesi · Sonuç: topun komşu bahçesine kaçması", "Giriş: topun komşu bahçesine kaçması · Sonuç: dedenin topu vermesi"], "A",
      "Öyküleyici yazıda giriş olayı başlatır, gelişme olayı ilerletir, sonuç olayı bağlar.", "Olay topun kaçmasıyla başlar (3. resim) ve Ali'nin teşekkür için kurabiye götürmesiyle biter (2. resim). Kapı çalma ile topu verme gelişmededir.", "Doğru eşleşme A'dadır.",
      {"B": "Eksik adım: kapı çalma olayı başlatmaz; olay top kaçınca başlar.", "C": "Ters ilişki: giriş ile sonuç yer değiştirmiştir.", "D": "Eksik adım: olay topun verilmesiyle bitmez, ardından kurabiye götürülür."}, beceri="öyküleyici yapı", mantik="K5 çok sütunlu", **V("V02")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D03 + "\n\n<b>Ada'nın amacına en uygun paragraf türü aşağıdakilerden hangisidir?</b>",
      ["Betimleyici paragraf", "Bilgilendirici paragraf", "Karşılaştırma paragrafı", "Sebep-sonuç paragrafı"], "A",
      "Bir varlığı ya da yeri okuyanın gözünde canlanacak biçimde, ayrıntılarıyla anlatan paragraf betimleyicidir.", "Ada bahçeyi \"okuyanın gözünde canlanacak biçimde\" anlatmak istiyor; resimde de anlatılacak pek çok ayrıntı (asma, nine, tavuklar, saksılar) vardır.", "Uygun tür betimleyici paragraftır.",
      {"B": "Karıştırılan kavram: Ada bilgi öğretmeyi değil, yeri canlandırmayı amaçlıyor.", "C": "Karıştırılan kavram: iki şey karşılaştırılmıyor.", "D": "Karıştırılan kavram: bir olayın sebebi anlatılmıyor."}, beceri="paragraf türü", mantik="K2 tür belirleme", **V("V03")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D03 + "\n\n<b>Aşağıdaki cümlelerden hangisi resme bakılarak yazılan bir betimlemede <u>yer alamaz</u>?</b>",
      ["Bahçenin ortasındaki küçük havuzda kırmızı balıklar yüzüyordu.", "Asmanın dallarından mor üzüm salkımları sarkıyordu.", "Turuncu tekir bir kedi, çiçek saksılarının yanında uslu uslu oturuyordu.", "Hasır sepet, kıpkırmızı domateslerle ağzına kadar doluydu."], "A",
      "Bir resimden hareketle yapılan betimlemede resimdeki ayrıntılar kullanılır.", "Resimde üzüm salkımları, turuncu kedi ve saksılar, domates dolu sepet vardır; havuz ve balık yoktur.", "Yer alamayacak olan A'dır.",
      {"B": "Doğru görünen yanlış sanma: asmada mor üzümler vardır.", "C": "Doğru görünen yanlış sanma: kedi saksıların yanındadır.", "D": "Doğru görünen yanlış sanma: sepet domates doludur."}, beceri="betimleme", mantik="K3 olumsuz", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "hata bulma"], "resim", D04 + "\n\nZeynep'in yazısından bir paragraf:\n(1) Bal arıları, balı peteklerdeki altıgen gözlere depolar. (2) Bir kovanda binlerce arı birlikte yaşar. (3) Bence arılar dünyanın en sevimli canlılarıdır. (4) Arılar çiçekten çiçeğe taşıdıkları çiçek tozuyla bitkilerin çoğalmasına yardım eder.\n\n<b>Numaralı cümlelerden hangisi bilgilendirici paragrafın yapısına uymamaktadır?</b>",
      ["1", "2", "3", "4"], "C",
      "Bilgilendirici paragrafta kanıtlanabilir bilgiler verilir; kişisel görüş ve duygu bildiren cümleler bu yapıya uymaz.", "1, 2 ve 4. cümleler şemadaki petek, kovan ve çiçek tozu hakkında bilgi verir. 3. cümle \"Bence\" diye başlayan kişisel bir görüştür.", "Yapıya uymayan 3. cümledir.",
      {"A": "Doğru görünen yanlış sanma: petek hakkında bilgi verir.", "B": "Doğru görünen yanlış sanma: kovan hakkında bilgi verir.", "D": "Doğru görünen yanlış sanma: çiçek tozu hakkında bilgi verir."}, beceri="bilgilendirici yapı", mantik="K10 hata bulma", sabit_sira=True, **V("V04")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D04 + "\n\nZeynep'in yazacağı bilgiler:\na) Arılar balı altıgen gözlerde saklar.\nb) Arıcılar arıları tahta kutularda besler.\nc) Arılar bitkilerin tozlaşmasına yardım eder.\nd) Bal, kavanozlarda uzun süre bozulmadan saklanabilir.\n\n<b>Bu bilgiler şemadaki kutularla nasıl eşleştirilmelidir?</b>",
      ["a-sol üst, b-sağ üst, c-sol alt, d-sağ alt", "a-sağ üst, b-sol üst, c-sol alt, d-sağ alt", "a-sol üst, b-sağ üst, c-sağ alt, d-sol alt", "a-sol alt, b-sağ üst, c-sol üst, d-sağ alt"], "A",
      "Bilgilendirici yazıyı planlarken her bilgi ilgili olduğu alt başlığa yerleştirilir.", "Sol üstte petek (a), sağ üstte kovan (b), sol altta çiçek tozu (c), sağ altta bal kavanozu (d) vardır.", "Doğru eşleştirme A'dadır.",
      {"B": "Veri okuma hatası: petek ile kovanın yeri karışmıştır.", "C": "Veri okuma hatası: çiçek tozu ile kavanozun yeri karışmıştır.", "D": "Veri okuma hatası: petek ile çiçek tozunun yeri karışmıştır."}, beceri="bilgilendirici plan", mantik="K6 eşleştirme", **V("V04")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D05 + "\n\n<b>Kaan bu kutulardan yararlanarak hangi yapıda bir paragraf yazmalıdır?</b>",
      ["Sebep-sonuç", "Karşılaştırma", "Betimleme", "Mektup"], "A",
      "Sebep-sonuç paragrafında bir olayın sonucunda başka olayların nasıl ortaya çıktığı anlatılır.", "Kuraklık ekinleri kurutmuş, ekinler olmayınca tezgâh boş kalmış, bu da çiftçiyi üzmüştür; oklar her kutunun bir sonrakine yol açtığını gösterir.", "Uygun yapı sebep-sonuçtur.",
      {"B": "Karıştırılan kavram: iki şey karşılaştırılmıyor.", "C": "Karıştırılan kavram: bir yerin görünüşü anlatılmıyor.", "D": "Karıştırılan kavram: kimseye mektup yazılmıyor."}, beceri="sebep-sonuç", mantik="K2 yapı belirleme", **V("V05")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D05 + "\n\nKaan'ın paragrafı: \"Bu yıl köyümüze aylarca yağmur yağmadı, toprak kurudu ve çatladı. ________. Pazara götürecek ürün olmayınca tezgâhlar boş kaldı. Bu durum dedem gibi çiftçileri çok üzdü.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilirse sebep-sonuç zinciri tamamlanır?</b>",
      ["Susuz kalan ekinler büyüyemeden kurudu", "Köyümüzün evleri taştan yapılmıştır", "Pazar yeri köyün meydanındadır", "Dedem her sabah erkenden kalkar"], "A",
      "Sebep-sonuç paragrafında her cümle bir öncekinin sonucu, bir sonrakinin sebebi olacak biçimde sıralanır.", "Toprağın kuruması ile tezgâhların boş kalması arasında ekinlerin kuruması gerekir; 2. kutuda da kurumuş ekinler vardır.", "Doğru cevap A'dır.",
      {"B": "Doğru ama ilgisiz: zincirle bağlantısı yoktur.", "C": "Doğru ama ilgisiz: ürünün neden olmadığını açıklamaz.", "D": "Doğru ama ilgisiz: kuraklıkla ilgili değildir."}, beceri="sebep-sonuç", mantik="K8 boşluk doldurma", **V("V05")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D06 + "\n\nSelin'in yazısının yapısıyla ilgili şu yargılar ileri sürülmüştür:\nI. Yazı, önce bir sorunu ortaya koyup sonra çözümünü anlatan bir yapıda olmalıdır.\nII. 1. resimdeki durum yazının sorun bölümünde anlatılmalıdır.\nIII. Çöp kutusunun konması yazının giriş bölümünde anlatılmalıdır.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"], "C",
      "Problem-çözüm yapısında önce sorun tanıtılır, sonra çözüm ve sonucu anlatılır.", "Parktaki çöpler sorundur (1. resim), temizlik ve yeni çöp kutusu çözümdür (2. resim). Çözüm yazının sonunda yer alır; girişte anlatılmaz (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "B": "Ters ilişki: III yanlıştır, çözüm girişte anlatılmaz.", "D": "Ters ilişki: III yanlıştır."}, beceri="problem-çözüm", mantik="K1 öncüllü", sabit_sira=True, **V("V06")))
    S.append(Q("K", ["görselli", "metin", "başlık"], "resim", D07 + "\n\nKerem yazısının başlığını değiştirmek istiyor.\n\n<b>Aşağıdakilerden hangisi yazının içeriğine en uygun başlıktır?</b>",
      ["İki Ayrı Dünya: Köy ve Şehir", "Traktör Nasıl Çalışır?", "İneklerin Yararları", "Şehirde Bir Otobüs Yolculuğu"], "A",
      "Başlık, yazının bütününü kapsamalıdır.", "Kerem köy ile şehir hayatını karşılaştıracaktır; A iki yeri birlikte kapsar.", "En uygun başlık A'dır.",
      {"B": "Eksik adım: yalnız resimdeki bir ayrıntıyı kapsar.", "C": "Eksik adım: yalnız köydeki bir ayrıntıyı kapsar.", "D": "Eksik adım: yalnız şehirdeki bir olayı kapsar."}, beceri="başlık seçme", mantik="K11 başlık bulma", **V("V07")))
    S.append(Q("O", ["görselli", "metin", "düzeltme"], "resim", D07 + "\n\nKerem yazısına şu cümleyi yazdı: \"Köyde insanlar tarlaya traktörle gider, şehirde de insanlar tarlaya traktörle gider.\"\n\n<b>Bu cümle resme ve karşılaştırma yapısına uygun olacak biçimde nasıl düzeltilmelidir?</b>",
      ["Köyde tarlaya traktörle gidilirken şehirde insanlar işlerine otobüsle gider.", "Köyde de şehirde de insanlar her yere yürüyerek gider.", "Şehirde insanlar tarlaya otobüsle, köyde ise traktörle gider.", "Köyde inekler otlar, şehirde de inekler otlar."], "A",
      "Karşılaştırma paragrafında iki varlığın farklı ya da benzer yönleri, resimdeki bilgilere uygun olarak karşılıklı anlatılır.", "Köy resminde tarlada traktör, şehir resminde yolda otobüs vardır; A bu farkı \"-irken\" ile karşılaştırır.", "Doğru düzeltme A'dır.",
      {"B": "Veri okuma hatası: resimlerde traktör ve otobüs vardır.", "C": "Veri okuma hatası: şehir resminde tarla yoktur.", "D": "Veri okuma hatası: şehir resminde inek yoktur."}, beceri="karşılaştırma", mantik="Tip3d düzeltme", **V("V07")))
    S.append(Q("K", ["görselli", "metin", "sıralama"], "resim", D08 + "\n\nKerem'in paragrafları sabah uyanmasıyla başlıyor; öğleden sonra parkta top oynaması, akşam eve dönüp ailesiyle yemek yemesi ve gece gökyüzünü izlemesiyle sürüyor.\n\n<b>Kartlar yazıdaki sıraya göre hangi sırayla dizilmelidir?</b>",
      ["2 - 1 - 4 - 3", "1 - 2 - 4 - 3", "2 - 1 - 3 - 4", "2 - 4 - 1 - 3"], "A",
      "Bir günü anlatan yazıda paragraflar zaman sırasına göre dizilir.", "Sabah: doğan güneş (2. kart); öğleden sonra: top (1. kart); akşam: ev (4. kart); gece: ay (3. kart).", "Doğru sıra 2 - 1 - 4 - 3'tür.",
      {"B": "Ters ilişki: sabah, öğleden sonradan önce gelir.", "C": "Ters ilişki: akşam, geceden önce gelir.", "D": "Ters ilişki: öğleden sonra, akşamdan önce gelir."}, beceri="zaman sırası", mantik="K7 sıralama", **V("V08")))
    S.append(Q("Z", ["görselli", "metin", "D/Y"], "resim", D09 + "\n\nMektubun bölümleriyle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Sağ üstteki mor ayraçlı satıra mektubun yazıldığı tarih yazılır.\n2. Sağ alttaki camgöbeği ayraçlı satıra hitap yazılır.\n3. Turuncu ayraçlı satıra \"Sevgili Dedeciğim,\" yazılır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - D - Y", "D - Y - D", "Y - Y - D", "D - D - D"], "B",
      "Mektupta tarih sağ üste, hitap sol üste, imza sağ alta yazılır.", "Mor satır sağ üsttedir, tarihtir (1 D). Sağ alttaki satır imzadır, hitap değildir (2 Y). Turuncu satır sol üstteki hitaptır (3 D).", "Doğru sıra D - Y - D'dir.",
      {"A": "Karıştırılan kavram: sağ alt imzadır, 3 doğrudur.", "C": "Ters ilişki: 1 doğrudur.", "D": "Karıştırılan kavram: 2 yanlıştır."}, beceri="mektup yapısı", mantik="K9 D/Y", sabit_sira=True, **V("V09")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D10 + "\n\n<b>Kırmızı ve mavi çerçeveli bölümlerin haberdeki adları aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Kırmızı: başlık · Mavi: fotoğraf", "Kırmızı: spot · Mavi: fotoğraf", "Kırmızı: başlık · Mavi: haber metni", "Kırmızı: fotoğraf · Mavi: başlık"], "A",
      "Haberde en üstte başlık, yanında olayı gösteren fotoğraf, ardından özet (spot) ve haber metni yer alır.", "Kırmızı çerçeve en üstteki kalın şerittir (başlık); mavi çerçevede bir resim vardır (fotoğraf).", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: spot turuncu çerçevededir.", "C": "Karıştırılan kavram: haber metni yeşil çerçevededir.", "D": "Ters ilişki: iki bölüm yer değiştirmiştir."}, beceri="haber yapısı", mantik="K5 çok sütunlu", **V("V10")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D11 + "\n\n<b>Ali yazısındaki paragrafları hangi ölçüte göre sıralamalıdır?</b>",
      ["Olayların gün içinde gerçekleştiği saate göre", "Olayların gerçekleştiği yerlerin büyüklüğüne göre", "En sevdiği olaydan en az sevdiğine göre", "Paragrafların uzunluğuna göre"], "A",
      "Bir günü anlatan yazılarda paragraflar zaman sırasına göre dizilir.", "Saatler 7 (kahvaltı), 12 (okul) ve 8'dir (akşam ödev); olaylar sabahtan akşama doğru ilerler.", "Ölçüt zaman sırasıdır.",
      {"B": "Doğru ama ilgisiz: yerin büyüklüğü sıralamayı belirlemez.", "C": "Doğru ama ilgisiz: resimlerde böyle bir bilgi yoktur.", "D": "Doğru ama ilgisiz: uzunluk sıra ölçütü değildir."}, beceri="zaman sırası", mantik="Tip3c çıkarım", **V("V11")))
    S.append(Q("Z", ["görselli", "metin", "uzun şıklı", "bağlam"], "resim", D12 + "\n\n<b>Defne'nin öyküsü için aşağıdakilerden hangisi, olayları bağlayan en uygun sonuç paragrafıdır?</b>",
      ["Fırtına dinince Defne bahçeye koştu. Eğilen fidanı bir sopaya bağlayıp doğrulttu, dibini toprakla bastırdı. Birkaç hafta sonra fidan yeni yapraklar verdi.", "Ertesi gün Defne okula gitti ve arkadaşlarıyla bahçede saklambaç oynadı. Akşam annesiyle birlikte kek yaptılar.", "Fidanlar, havadaki karbondioksiti alarak oksijen üretir. Bu nedenle her yıl binlerce fidan dikilir.", "Defne fidanı dikmek için bahçede bir çukur kazdı. Sonra fidanı çukura yerleştirip suladı."], "A",
      "Sonuç paragrafı, öyküdeki olayı (fidanın eğilmesini) çözüme bağlar ve öyküyü bitirir.", "Öykü fidanın dikilmesi, sulanması ve fırtınada eğilmesiyle ilerler; A fırtınanın etkisini gidererek olayı bağlar.", "En uygun sonuç A'dır.",
      {"B": "Doğru ama ilgisiz: fidanla ilgili olayı bağlamaz.", "C": "Karıştırılan kavram: bilgilendirici bir paragraftır, öyküyü bitirmez.", "D": "Ters ilişki: öykünün başını tekrar eder."}, beceri="sonuç bölümü", mantik="K14 devam ettirme", **V("V12")))
    S.append(Q("O", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
      ["Bir olayı anlatan yazı yazan öğrenci sayısı, mektup yazanların üç katıdır.", "Bilgi veren yazı yazanlar, betimleyici yazı yazanlardan fazladır.", "En az tercih edilen yazı türü karşılaştırmadır.", "Betimleyici ve karşılaştırma yazısı yazanların toplamı 10'dur."], "A",
      "Grafik okunurken sütunlardaki değerler birbiriyle karşılaştırılır; olay anlatan yazı öyküleyicidir.", "Öyküleyici 9, mektup 3'tür; 9 = 3 x 3. Bilgilendirici 6, betimleyici 7'dir; en az olan mektuptur (3); betimleyici ve karşılaştırma toplamı 12'dir.", "Söylenebilecek olan A'dır.",
      {"B": "Veri okuma hatası: 6, 7'den azdır.", "C": "Veri okuma hatası: en az olan mektuptur.", "D": "İşlem hatası: 7 + 5 = 12'dir."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Kaan, okul gazetesinde okul kütüphanesini tanıtacak. Yazısında önce kütüphanenin yerini ve görünüşünü, sonra kütüphanede neler yapılabileceğini anlatmak, en sonda da arkadaşlarını kütüphaneye çağırmak istiyor.\n\n<b>Kaan'ın yazısı için en uygun plan aşağıdakilerden hangisidir?</b>",
      ["Giriş: kütüphanenin yeri ve görünüşü · Gelişme: kitap okuma, ödev yapma gibi etkinlikler · Sonuç: arkadaşlarını kütüphaneye davet", "Giriş: arkadaşlarını kütüphaneye davet · Gelişme: kütüphanenin yeri · Sonuç: kitap okuma etkinlikleri", "Giriş: kütüphanede yaşadığı komik bir olay · Gelişme: evdeki kitaplığı · Sonuç: kütüphanenin yeri", "Giriş: kütüphaneyle okul bahçesinin karşılaştırılması · Gelişme: bahçedeki oyunlar · Sonuç: kütüphanenin görünüşü"], "A",
      "Yazının içeriği, yazarın amacına uygun olarak giriş, gelişme ve sonuç bölümlerine dağıtılır.", "Kaan'ın istediği sıra yer ve görünüş, yapılabilecekler ve davettir; A bu sırayı bölümlere doğru yerleştirir.", "En uygun plan A'dır.",
      {"B": "Ters ilişki: davet en sona bırakılmalıdır.", "C": "Doğru ama ilgisiz: amaç kütüphaneyi tanıtmaktır.", "D": "Karıştırılan kavram: Kaan karşılaştırma yapmayacaktır."}, beceri="plan seçme", mantik="Tip3k karar", baglam=False))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D01 + "\n\n<b>Defne'nin yazısında gelişme bölümünün paragraf sayısı ve ayraç rengi aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["2 paragraf · yeşil", "1 paragraf · mavi", "2 paragraf · kırmızı", "3 paragraf · yeşil"], "A",
      "Gelişme bölümü, giriş ile sonuç arasında kalan ve konunun açıklandığı bölümdür; birden çok paragraftan oluşabilir.", "Mavi (giriş) ile kırmızı (sonuç) arasında yeşil ayraçlı iki paragraf vardır.", "Doğru cevap 2 paragraf · yeşildir.",
      {"B": "Karıştırılan kavram: mavi giriştir.", "C": "Karıştırılan kavram: kırmızı sonuçtur.", "D": "Veri okuma hatası: yeşil ayraçlı paragraf sayısı ikidir."}, beceri="yazının bölümleri", mantik="K5 çok sütunlu", **V("V01")))
    S.append(Q("Z", ["görselli", "metin", "düzeltme"], "resim", D01 + "\n\nDefne mavi ayraçlı paragrafa şu cümleyi yazdı: \"Sonuç olarak hepimiz her gün kitap okumalıyız.\"\n\n<b>Defne yazısının yapısını düzeltmek için ne yapmalıdır?</b>",
      ["Bu cümleyi kırmızı ayraçlı paragrafa taşıyıp mavi paragrafa konuyu tanıtan bir cümle yazmalıdır.", "Bu cümleyi yeşil ayraçlı paragraflardan birine taşımalıdır.", "Bu cümleyi yazıdan çıkarıp yazıyı gelişme bölümüyle başlatmalıdır.", "Bu cümleyi yerinde bırakıp kırmızı paragrafı da aynı cümleyle bitirmelidir."], "A",
      "Toparlayan, öneri bildiren cümleler sonuç bölümünde; konuyu tanıtan cümleler giriş bölümünde yer alır.", "Mavi ayraç girişi, kırmızı ayraç sonucu gösterir. \"Sonuç olarak\" ile başlayan öneri cümlesi sonuca aittir.", "Doğru düzeltme A'dır.",
      {"B": "Karıştırılan kavram: gelişmede konu açıklanır, yazı toparlanmaz.", "C": "Eksik adım: yazının giriş bölümü olmalıdır.", "D": "Eksik adım: giriş yine yanlış kalır."}, beceri="giriş-sonuç", mantik="Tip3d düzeltme", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D02 + "\n\n<b>Resimler, Ali'nin yazısının bölümleriyle nasıl eşleştirilmelidir?</b>",
      ["Giriş: 3 · Gelişme: 1 ve 4 · Sonuç: 2", "Giriş: 1 · Gelişme: 2 ve 3 · Sonuç: 4", "Giriş: 3 · Gelişme: 4 ve 2 · Sonuç: 1", "Giriş: 2 · Gelişme: 1 ve 4 · Sonuç: 3"], "A",
      "Öyküleyici yazıda olayın başlangıcı girişte, gelişimi gelişmede, bitişi sonuçta anlatılır.", "Olay topun kaçmasıyla (3) başlar; kapıyı çalma (1) ve topun verilmesi (4) olayı geliştirir; kurabiye götürme (2) olayı bitirir.", "Doğru eşleştirme A'dadır.",
      {"B": "Veri okuma hatası: resim numaraları karışık verilmiştir; olay 3. resimle başlar.", "C": "Ters ilişki: 1 ile 2 yer değiştirmiştir.", "D": "Ters ilişki: giriş ile sonuç yer değiştirmiştir."}, beceri="öyküleyici yapı", mantik="K6 eşleştirme", **V("V02")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D03 + "\n\nAda'nın betimlemesinden bir cümle: \"Asmanın gölgesinde, ________ anneannem oturuyordu.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilirse cümle resme uygun bir betimleme olur?</b>",
      ["gümüş saçlı, gözlüklü", "kara saçlı, şapkalı", "kırmızı elbiseli, gözlüksüz", "ayakta duran, sepet taşıyan"], "A",
      "Betimlemede varlığın görünüşü, resimdeki özelliklerine uygun sıfatlarla anlatılır.", "Resimdeki nine gümüş (beyaz) saçlı ve gözlüklüdür, sandalyede oturmaktadır.", "Uygun ifade A'dır.",
      {"B": "Veri okuma hatası: ninenin saçları beyazdır, şapkası yoktur.", "C": "Veri okuma hatası: nine gözlüklüdür, mor hırka giymiştir.", "D": "Veri okuma hatası: nine oturmaktadır."}, beceri="betimleme", mantik="K8 boşluk doldurma", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", D03 + "\n\nÜç öğrenci Ada'nın yazısıyla ilgili şunları söyledi:\nSelin: \"Ada bahçedeki ayrıntıları bir düzen içinde, örneğin yakından uzağa doğru anlatmalı.\"\nKerem: \"Ada renkleri, sesleri ve kokuları da anlatırsa bahçe okuyanın gözünde canlanır.\"\nEce: \"Ada betimleme yaparken bal arılarının nasıl yaşadığını bilgi vererek açıklamalı.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Yalnız Selin", "Selin ve Kerem", "Kerem ve Ece", "Selin, Kerem ve Ece"], "B",
      "Betimlemede ayrıntılar bir düzen içinde verilir; renk, ses, koku gibi duyulara seslenen ifadeler kullanılır.", "Selin düzenli anlatmayı, Kerem duyulara seslenmeyi önerir; ikisi de doğrudur. Ece'nin önerisi bilgilendirici bir yazıya uygundur ve resimde arı yoktur.", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"A": "Eksik adım: Kerem'in sözü de doğrudur.", "C": "Karıştırılan kavram: Ece'nin sözü yanlıştır.", "D": "Karıştırılan kavram: Ece'nin sözü yanlıştır."}, beceri="betimleme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V03")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D04 + "\n\n<b>Zeynep'in yazacağı paragrafın türü aşağıdakilerden hangisidir?</b>",
      ["Bilgilendirici", "Öyküleyici", "Betimleyici", "Mektup"], "A",
      "Bir konu hakkında okuyucuya bilgi veren paragraf bilgilendiricidir.", "Zeynep okuyucuya bal arıları hakkında bilgi verecektir; şemadaki petek, kovan, çiçek tozu ve bal bu bilgilerin konusudur.", "Tür bilgilendiricidir.",
      {"B": "Karıştırılan kavram: bir olay anlatılmayacaktır.", "C": "Karıştırılan kavram: amaç görünüşü canlandırmak değil, bilgi vermektir.", "D": "Karıştırılan kavram: bir kişiye seslenilmeyecektir."}, beceri="paragraf türü", mantik="K2 tür belirleme", **V("V04")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D04 + "\n\n<b>Aşağıdaki cümlelerden hangisi Zeynep'in yazısına <u>uygun değildir</u>?</b>",
      ["Bir sabah küçük arı Vız, kovandan gizlice kaçıp maceraya atıldı.", "Arılar, peteklerdeki altıgen gözlere bal ve polen depolar.", "Arıcılar, arıları kovan denilen tahta kutularda besler.", "Bal, kapalı kavanozlarda uzun süre bozulmadan saklanabilir."], "A",
      "Bilgilendirici paragrafta gerçek bilgiler verilir; hayalî kahramanlı olay anlatımı bu türe uymaz.", "B, C ve D şemadaki petek, kovan ve bal kavanozu hakkında bilgi verir. A, adı olan hayalî bir arının macerasını anlatan öyküleyici bir cümledir.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: petek hakkında bilgi verir.", "C": "Doğru görünen yanlış sanma: kovan hakkında bilgi verir.", "D": "Doğru görünen yanlış sanma: bal kavanozu hakkında bilgi verir."}, beceri="bilgilendirici yapı", mantik="K3 olumsuz", **V("V04")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D05 + "\n\nKaan'ın yazısıyla ilgili şu yargılar ileri sürülmüştür:\nI. Kutulardaki olaylar birbirinin sebebi ve sonucudur.\nII. Paragrafta \"bu yüzden, bu nedenle\" gibi ifadeler kullanılabilir.\nIII. Çiftçinin üzülmesi, olaylar zincirinin son halkasıdır.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D",
      "Sebep-sonuç paragrafında olaylar zincir gibi birbirine bağlanır; \"bu yüzden, bu nedenle, -dığı için\" gibi ifadeler kullanılır.", "Kuraklık ekinleri, kuruyan ekinler boş tezgâhı, boş tezgâh üzüntüyü doğurur (I). Bu bağlar \"bu yüzden\" gibi ifadelerle kurulur (II). Son kutu üzgün çiftçidir (III).", "Üçü de doğrudur.",
      {"A": "Eksik adım: II ve III de doğrudur.", "B": "Eksik adım: III de doğrudur.", "C": "Eksik adım: I de doğrudur."}, beceri="sebep-sonuç", mantik="K1 öncüllü", sabit_sira=True, **V("V05")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D05 + "\n\n<b>Kaan'ın paragrafında \"Ekinler kurudu.\" cümlesinin sebebi ve sonucu aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Sebep: yağmurun yağmaması · Sonuç: tezgâhların boş kalması", "Sebep: tezgâhların boş kalması · Sonuç: yağmurun yağmaması", "Sebep: çiftçinin üzülmesi · Sonuç: tezgâhların boş kalması", "Sebep: yağmurun yağmaması · Sonuç: toprağın çatlaması"], "A",
      "Sebep-sonuç zincirinde bir olayın sebebi kendinden önceki, sonucu kendinden sonraki halkadır.", "Ekinlerin kurumasından önce kuraklık (yağmur yağmaması), sonra boş tezgâh gelir.", "Doğru eşleşme A'dadır.",
      {"B": "Ters ilişki: sebep ile sonuç yer değiştirmiştir.", "C": "Ters ilişki: çiftçinin üzülmesi en son olaydır.", "D": "Eksik adım: toprağın çatlaması ekinlerin kurumasının sonucu değildir."}, beceri="sebep-sonuç", mantik="K5 çok sütunlu", **V("V05")))
    S.append(Q("O", ["görselli", "metin", "başlık"], "resim", D06 + "\n\n<b>Selin'in yazısına en uygun başlık aşağıdakilerden hangisidir?</b>",
      ["Parkımızı Birlikte Temizledik", "Parkta Oynanan Oyunlar", "Ağaçların Yararları", "Parktaki Bankların Rengi"], "A",
      "Başlık, yazıdaki sorunu ve çözümü kapsayacak biçimde seçilir.", "Yazı parktaki çöp sorununu ve öğrencilerin temizlik çalışmasını anlatır; A bu bütünü kapsar.", "En uygun başlık A'dır.",
      {"B": "Doğru ama ilgisiz: yazı oyunları anlatmaz.", "C": "Doğru ama ilgisiz: yazı ağaçların yararlarını anlatmaz.", "D": "Eksik adım: küçük bir ayrıntıyı kapsar."}, beceri="başlık seçme", mantik="K11 başlık bulma", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", D06 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. 1. resim yazının sorun bölümünü gösterir.\n2. 2. resim yazının çözüm bölümünü gösterir.\n3. Yazıda çözüm, sorundan önce anlatılmalıdır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - Y - D", "Y - D - Y", "D - D - Y", "D - D - D"], "C",
      "Problem-çözüm yapısında önce sorun, sonra çözüm anlatılır.", "Çöplü park sorundur (1 D); temizlenen park ve yeni çöp kutusu çözümdür (2 D). Çözüm sorundan sonra gelir (3 Y).", "Doğru sıra D - D - Y'dir.",
      {"A": "Ters ilişki: 2 doğru, 3 yanlıştır.", "B": "Ters ilişki: 1 doğrudur.", "D": "Ters ilişki: 3 yanlıştır."}, beceri="problem-çözüm", mantik="K9 D/Y", sabit_sira=True, **V("V06")))
    S.append(Q("O", ["görselli", "tablo", "hata bulma"], "tablo", D07 + "\n\nKerem resimlere bakarak bir karşılaştırma tablosu hazırladı.\n\n<b>Kerem tablonun hangi satırında resimlere uymayan bir bilgi yazmıştır?</b>",
      ["1", "2", "3", "4"], "C",
      "Karşılaştırma tablosuna her iki yerin özellikleri, resimdeki bilgilere uygun olarak karşılıklı yazılır.", "Köyde traktör, şehirde otobüs vardır (1); köyde inek vardır (2); ikisinde de cami vardır (4). Köyde tek katlı taş evler, şehirde çok katlı apartmanlar vardır; 3. satırda bu bilgiler yer değiştirmiştir.", "Hatalı satır 3'tür.",
      {"A": "Doğru görünen yanlış sanma: taşıtlar resme uygundur.", "B": "Doğru görünen yanlış sanma: inek köy resmindedir.", "D": "Doğru görünen yanlış sanma: iki resimde de minare vardır."}, beceri="karşılaştırma", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["No", "Özellik", "Köy", "Şehir"], "satirlar": [["1", "Taşıt", "Traktör", "Otobüs"], ["2", "Hayvan", "İnek", "Yok"], ["3", "Evler", "Çok katlı apartmanlar", "Tek katlı taş evler"], ["4", "İbadet yeri", "Cami", "Cami"]]}, **V("V07")))
    S.append(Q("Z", ["görselli", "metin", "sıralama"], "resim", D08 + "\n\nKerem'in paragraflarının ilk cümleleri:\nI. Akşam eve döndüğümde annem sofrayı kurmuştu.\nII. Güneş doğarken penceremden içeri süzülen ışıkla uyandım.\nIII. Gece balkona çıkıp ayın ışığını izledim.\nIV. Öğleden sonra arkadaşlarımla parkta top oynadık.\n\n<b>Paragraflar hangi sırayla yazılmalıdır?</b>",
      ["II - IV - I - III", "II - I - IV - III", "IV - II - I - III", "II - IV - III - I"], "A",
      "Zaman sırasına göre yazılan metinlerde \"sabah, öğleden sonra, akşam, gece\" gibi ifadeler paragrafların sırasını gösterir.", "Gün doğumu (II), öğleden sonra (IV), akşam (I), gece (III).", "Doğru sıra II - IV - I - III'tür.",
      {"B": "Ters ilişki: öğleden sonra akşamdan önce gelir.", "C": "Ters ilişki: sabah öğleden sonradan önce gelir.", "D": "Ters ilişki: akşam geceden önce gelir."}, beceri="zaman sırası", mantik="K7 sıralama", **V("V08")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D09 + "\n\n<b>Sağ alttaki camgöbeği ayraçla gösterilen satıra aşağıdakilerden hangisi yazılır?</b>",
      ["Torunun Elif", "Sevgili Dedeciğim,", "12 Ekim 2026", "Seni çok özledim, köye ne zaman gelsem diye gün sayıyorum."], "A",
      "Mektubun sonunda, sağ altta yazanın adı ve imzası yer alır.", "Camgöbeği ayraç sayfanın en sonunda, sağ alttaki kısa satırdadır; bu yer imzanın yeridir.", "Yazılacak olan A'dır.",
      {"B": "Karıştırılan kavram: hitap sol üste, turuncu satıra yazılır.", "C": "Karıştırılan kavram: tarih sağ üste, mor satıra yazılır.", "D": "Karıştırılan kavram: bu cümle bir paragraf içinde yer alır."}, beceri="mektup yapısı", mantik="K2 yapı belirleme", **V("V09")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D09 + "\n\nElif'in mektubunun kırmızı ayraçlı paragrafı: \"Sana anlatacaklarım şimdilik bu kadar. ________. Kendine çok iyi bak.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilirse paragraf mektubun bu bölümüne en uygun olur?</b>",
      ["Yaz tatilinde yanına gelmeyi sabırsızlıkla bekliyorum, ellerinden öperim", "Bu hafta okulda bir bilim şenliği düzenlendi", "Sevgili Dedeciğim", "Bugün 12 Ekim 2026, hava çok güzel"], "A",
      "Mektubun sonuç bölümünde dilek, selam ve vedalaşma ifadeleri yer alır.", "Kırmızı ayraç mektubun son paragrafıdır; \"şimdilik bu kadar\" ve \"kendine iyi bak\" vedalaşmayı gösterir.", "Uygun cümle A'dır.",
      {"B": "Karıştırılan kavram: yeni bir olay anlatmak gelişme bölümüne uygundur.", "C": "Karıştırılan kavram: hitap mektubun başına yazılır.", "D": "Karıştırılan kavram: tarih sağ üste yazılır."}, beceri="mektup yapısı", mantik="K8 boşluk doldurma", **V("V09")))
    S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", D10 + "\n\nHaberin bölümlerine yazılacaklar:\na) Okulumuzda Kitap Şenliği\nb) Şenlikte kitap okuyan öğrencilerin resmi\nc) 5-A sınıfı öğrencileri dün okul bahçesinde kitap şenliği düzenledi.\nd) Şenlikte hangi etkinliklerin yapıldığını, kimlerin katıldığını ayrıntılarıyla anlatan paragraflar\n\n<b>Bu öğeler çerçevelerle nasıl eşleştirilmelidir?</b>",
      ["a-kırmızı, b-mavi, c-turuncu, d-yeşil", "a-kırmızı, b-mavi, c-yeşil, d-turuncu", "a-turuncu, b-mavi, c-kırmızı, d-yeşil", "a-kırmızı, b-turuncu, c-mavi, d-yeşil"], "A",
      "Haberde başlık en üstte, fotoğraf görsel alanda, spot (haberin kısa özeti) başlığın altında, ayrıntılar haber metninde yer alır.", "Kırmızı başlık (a), mavi fotoğraf (b), turuncu kısa kalın satırlar spot (c), yeşil uzun metin ayrıntılardır (d).", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: spot ile haber metni yer değiştirmiştir.", "C": "Karıştırılan kavram: başlık ile spot yer değiştirmiştir.", "D": "Karıştırılan kavram: fotoğraf ile spot yer değiştirmiştir."}, beceri="haber yapısı", mantik="K6 eşleştirme", **V("V10")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G2 + "\n\n<b>Grafiğe göre öğrencilerin yazılarında en çok eksik ya da zayıf bulunan bölüm hangisidir?</b>",
      ["Sonuç", "Giriş", "Gelişme", "Başlık"], "A",
      "Grafikte en yüksek sütun en büyük değeri gösterir.", "Sonuç sütunu 14 ile en yüksektir; giriş 8, gelişme 6, başlık 4'tür.", "En çok eksik bulunan bölüm sonuçtur.",
      {"B": "Veri okuma hatası: giriş 8'dir.", "C": "Veri okuma hatası: gelişme 6'dır.", "D": "Ters ilişki: başlık en az olandır."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G02")))
    S.append(Q("O", ["grafikli", "metin", "karar", "uzun şıklı"], "grafik", G2 + "\n\n<b>Öğretmen bu sonuçlara göre bir sonraki derste öncelikle hangi çalışmayı yaptırmalıdır?</b>",
      ["Yazıyı toparlayan, ana düşünceyi vurgulayan bir son paragraf yazma çalışması", "Yazıya uygun ve dikkat çekici bir başlık bulma çalışması", "Konuyu tanıtarak yazıya ilgi çekici bir girişle başlama çalışması", "Gelişme bölümünde düşünceleri örneklerle açıklama çalışması"], "A",
      "Bir sorunu gidermek için öncelik, sorunun en sık görüldüğü noktaya verilir.", "Yazıların 14'ünde sonuç bölümü eksik ya da zayıftır; bu en yüksek değerdir. Sonuç bölümü yazıyı toparlar.", "Öncelikli çalışma A'dır.",
      {"B": "Veri okuma hatası: başlık en az sorunlu bölümdür (4).", "C": "Veri okuma hatası: giriş (8) sonuçtan azdır.", "D": "Veri okuma hatası: gelişme (6) sonuçtan azdır."}, beceri="karar verme", mantik="Tip3k karar", **V("G02")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D12 + "\n\n<b>Boş bırakılan 4. resim, öykünün hangi bölümünü göstermelidir?</b>",
      ["Sonuç", "Giriş", "Gelişme", "Başlık"], "A",
      "Öykü giriş, gelişme ve sonuç bölümlerinden oluşur; olayın nasıl bittiği sonuçta anlatılır.", "Fidanın dikilmesi olayı başlatır, sulama ve fırtına olayı geliştirir. Fidanın başına ne geldiği henüz anlatılmamıştır; eksik olan sonuçtur.", "Eksik bölüm sonuçtur.",
      {"B": "Ters ilişki: giriş 1. resimdedir.", "C": "Veri okuma hatası: gelişme 2 ve 3. resimdedir.", "D": "Karıştırılan kavram: başlık resimle gösterilmez."}, beceri="öyküleyici yapı", mantik="K2 yapı belirleme", **V("V12")))
    S.append(Q("Z", ["metin", "çıkarım", "uzun şıklı"], "metin", "Kaan'ın okul gazetesi için yazdığı paragraf:\n\"Okulumuzun kantininde teneffüslerde uzun kuyruklar oluşuyor. Pek çok öğrenci sırası gelmeden zil çaldığı için hiçbir şey alamadan sınıfına dönüyor. Bu sorunu çözmek için kantine ikinci bir satış masası konabilir. Ayrıca her sınıfın kantine farklı teneffüslerde gitmesi de kuyrukları kısaltabilir.\"\n\n<b>Bu paragrafın yapısıyla ilgili aşağıdakilerden hangisi söylenebilir?</b>",
      ["Önce bir sorun ortaya konmuş, ardından bu soruna çözüm önerileri sıralanmıştır.", "Kantinin görünüşü renkleri ve kokularıyla ayrıntılı olarak betimlenmiştir.", "Kantin ile okul kütüphanesinin benzer ve farklı yönleri karşılaştırılmıştır.", "Kaan'ın kantinde başından geçen bir olay, oluş sırasına göre anlatılmıştır."], "A",
      "Problem-çözüm paragrafında önce sorun ve sorunun etkisi anlatılır, sonra çözüm önerileri sunulur.", "İlk iki cümle sorunu (kuyruk) ve etkisini, son iki cümle \"Bu sorunu çözmek için\" ve \"Ayrıca\" ile çözüm önerilerini verir.", "Söylenebilecek olan A'dır.",
      {"B": "Karıştırılan kavram: paragrafta betimleme yoktur.", "C": "Karıştırılan kavram: kütüphaneden söz edilmez.", "D": "Karıştırılan kavram: belirli bir olay anlatılmaz."}, beceri="problem-çözüm", mantik="Tip3c çıkarım", baglam=False))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D07 + "\n\n<b>Kerem'in yazısının paragraf türü aşağıdakilerden hangisidir?</b>",
      ["Karşılaştırma", "Sebep-sonuç", "Öyküleyici", "Mektup"], "A",
      "İki varlığın ya da yerin benzer ve farklı yönlerini anlatan paragraf karşılaştırma paragrafıdır.", "Kerem köy ile şehir hayatını yan yana koyarak anlatacaktır; resimde de iki yer yan yana verilmiştir.", "Tür karşılaştırmadır.",
      {"B": "Karıştırılan kavram: olaylar arasında sebep-sonuç bağı kurulmuyor.", "C": "Karıştırılan kavram: bir olay anlatılmıyor.", "D": "Karıştırılan kavram: kimseye seslenilmiyor."}, beceri="paragraf türü", mantik="K2 tür belirleme", **V("V07")))
    S.append(Q("O", ["görselli", "metin", "sıralama"], "resim", D11 + "\n\nAli'nin paragraflarının ilk cümleleri:\nI. Akşam yemeğinden sonra masama oturup ödevlerimi yaptım.\nII. Sabah erkenden kalkıp mutfakta kahvaltımı ettim.\nIII. Öğle saatinde sırt çantamla okulun bahçesinden geçtim.\n\n<b>Ali paragrafları hangi sırayla yazmalıdır?</b>",
      ["II - III - I", "I - II - III", "II - I - III", "III - II - I"], "A",
      "Bir günü anlatan yazılarda paragraflar zaman sırasına göre dizilir.", "Saat 7'de kahvaltı (II), saat 12'de okul (III), saat 8'de akşam ödev (I).", "Doğru sıra II - III - I'dir.",
      {"B": "Ters ilişki: akşam en sona gelir.", "C": "Ters ilişki: öğle, akşamdan önce gelir.", "D": "Ters ilişki: sabah öğleden önce gelir."}, beceri="zaman sırası", mantik="K7 sıralama", **V("V11")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D09 + "\n\nMektup yazmayla ilgili şu yargılar ileri sürülmüştür:\nI. Mektubun giriş bölümünde hal hatır sorulur.\nII. Mektubun gelişme bölümünde asıl anlatılmak istenenler yazılır.\nIII. Mektubun sonunda tarih ve hitap yer alır.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Mektupta tarih sağ üstte, hitap solda yer alır; giriş hal hatır sormaya, gelişme asıl konuya, sonuç selam ve dileklere ayrılır.", "Mavi giriş paragrafında hal hatır sorulur (I), yeşil gelişmede asıl konu anlatılır (II). Tarih ve hitap mektubun başındadır; sonda imza vardır (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlıştır, I doğrudur.", "D": "Ters ilişki: III yanlıştır."}, beceri="mektup yapısı", mantik="K1 öncüllü", sabit_sira=True, **V("V09")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre okul dergisine betimleyici yazı yazan öğrenci sayısı kaçtır?</b>",
      ["7", "9", "6", "5"], "A",
      "Grafikte bir sütunun değeri, sütunun üstündeki sayıdan okunur.", "Betimleyici sütununun üstünde 7 yazmaktadır.", "Betimleyici yazı yazan 7 öğrencidir.",
      {"B": "Veri okuma hatası: 9 öyküleyicidir.", "C": "Veri okuma hatası: 6 bilgilendiricidir.", "D": "Veri okuma hatası: 5 karşılaştırmadır."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D12 + "\n\n<b>Aşağıdakilerden hangisi öykünün sonuç bölümüne <u>uygun değildir</u>?</b>",
      ["Defne fidanı hiç sulamadığı için fidan kurudu.", "Fırtınadan sonra Defne eğilen fidanı bir sopaya bağlayıp doğrulttu.", "Defne, babasıyla birlikte devrilen fidanın yerine yenisini dikti.", "Defne fidanın dibine toprak doldurup fidanı yeniden sağlamlaştırdı."], "A",
      "Sonuç bölümü, öyküde daha önce anlatılan olaylarla çelişmemelidir.", "2. resimde Defne fidanı sulama kabıyla sulamaktadır; \"hiç sulamadığı için\" ifadesi bununla çelişir. Diğerleri fırtınanın etkisini gidererek öyküyü bağlar.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: eğilen fidanı doğrultmak olayı bağlar.", "C": "Doğru görünen yanlış sanma: yeni fidan dikmek de olayı bağlar.", "D": "Doğru görünen yanlış sanma: fidanı sağlamlaştırmak olayı bağlar."}, beceri="sonuç bölümü", mantik="K3 olumsuz", **V("V12")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", D10 + "\n\nÜç öğrenci bu haberle ilgili şunları söyledi:\nSelin: \"Turuncu çerçeveli bölüme haberin en önemli bilgilerini özetleyen kısa bir giriş yazılır.\"\nKerem: \"Kırmızı çerçeveli bölüm, okuru habere çeken kısa ve dikkat çekici bir başlık olmalıdır.\"\nEce: \"Yeşil çerçeveli bölüme yazarın olayla ilgili hayallerini anlatan bir şiir yazılır.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Yalnız Selin", "Selin ve Ece", "Kerem ve Ece", "Selin ve Kerem"], "D",
      "Haberde başlık kısa ve dikkat çekici olur; spot haberin özetidir; haber metninde olay gerçeğe uygun biçimde ayrıntılarıyla anlatılır.", "Turuncu bölüm spottur (Selin doğru), kırmızı bölüm başlıktır (Kerem doğru). Yeşil bölüm olayın ayrıntılarını veren haber metnidir; hayal ve şiir habere uymaz (Ece yanlış).", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"A": "Eksik adım: Kerem'in sözü de doğrudur.", "B": "Karıştırılan kavram: Ece'nin sözü yanlıştır.", "C": "Karıştırılan kavram: Ece'nin sözü yanlıştır."}, beceri="haber yapısı", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V10")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D06 + "\n\nSelin'in yazısından: \"Parkımızdaki çöpler hem kötü görünüyor hem de hayvanlara zarar veriyordu. ________. Artık parkımız tertemiz.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilirse sorun ile sonuç arasındaki çözüm anlatılmış olur?</b>",
      ["Sınıfça bir cumartesi günü parkı temizledik ve belediyeden yeni bir çöp kutusu istedik", "Parkımızda salıncaklar ve kaydıraklar vardır", "Bazı insanlar çöplerini yere atmaya devam ediyordu", "Parkın yanındaki fırından her sabah sıcak ekmek kokusu gelir"], "A",
      "Problem-çözüm yapısında sorundan sonra, sorunu gidermek için yapılanlar anlatılır.", "Sorun çöplerdir, sonuç temiz parktır; arada 2. resimdeki temizlik ve yeni çöp kutusu anlatılmalıdır.", "Doğru cevap A'dır.",
      {"B": "Doğru ama ilgisiz: çözüm bildirmez.", "C": "Ters ilişki: sorunu sürdürür, çözmez.", "D": "Doğru ama ilgisiz: konuyla bağlantısı yoktur."}, beceri="problem-çözüm", mantik="K8 boşluk doldurma", **V("V06")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D02 + "\n\n<b>1 ve 2 numaralı resimler, Ali'nin yazısında hangi bölümlerde anlatılmalıdır?</b>",
      ["1: gelişme · 2: sonuç", "1: giriş · 2: gelişme", "1: sonuç · 2: giriş", "1: gelişme · 2: giriş"], "A",
      "Öyküde olayı başlatan durum girişte, olayın ilerleyişi gelişmede, bitişi sonuçta anlatılır.", "Olay 3. resimde başlar. 1. resimde Ali kapıyı çalarak olayı ilerletir (gelişme); 2. resimde kurabiye götürerek olayı bitirir (sonuç).", "Doğru eşleşme A'dadır.",
      {"B": "Veri okuma hatası: numaralar karışıktır; olay 3. resimle başlar.", "C": "Ters ilişki: 2. resim olayı bitirir.", "D": "Ters ilişki: 2. resim girişi değil, sonucu gösterir."}, beceri="öyküleyici yapı", mantik="K5 çok sütunlu", **V("V02")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D05 + "\n\n<b>Kutuların oklarla birbirine bağlanmasından aşağıdakilerden hangisi çıkarılabilir?</b>",
      ["Her kutudaki durum, bir sonraki kutudaki durumun sebebidir.", "Kutulardaki olaylar birbirinden bağımsızdır.", "Olaylar en sondan en başa doğru gerçekleşmiştir.", "Kutularda iki farklı köy karşılaştırılmaktadır."], "A",
      "Sebep-sonuç zincirinde oklar, bir olayın başka bir olaya yol açtığını gösterir.", "Kuraklık ekinleri kurutur, ekinler olmayınca tezgâh boşalır, bu da çiftçiyi üzer; oklar bu bağı gösterir.", "Çıkarılabilecek olan A'dır.",
      {"B": "Ters ilişki: oklar olayları birbirine bağlar.", "C": "Ters ilişki: oklar baştan sona doğrudur.", "D": "Karıştırılan kavram: karşılaştırma yapılmıyor."}, beceri="sebep-sonuç", mantik="Tip3c çıkarım", **V("V05")))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Ada, okul dergisinde anneannesinin köyünü tanıtacak. Önce köyün nerede olduğunu söyleyecek, sonra köyün evlerini, bahçelerini, renklerini ve seslerini anlatacak, en sonda da köyün kendisi için ne anlama geldiğini yazacak.\n\n<b>Ada'nın yazısının yapısıyla ilgili aşağıdakilerden hangisi doğrudur?</b>",
      ["Gelişme bölümü betimleyici olmalı; sonuç bölümünde Ada'nın duyguları yer almalıdır.", "Yazı baştan sona bir sebep-sonuç zinciri biçiminde yazılmalıdır.", "Giriş bölümünde köyün renkleri ve sesleri ayrıntılı olarak anlatılmalıdır.", "Yazının sonunda köyün nerede olduğu açıklanmalıdır."], "A",
      "Yazının yapısı amaca göre seçilir; bir yerin görünüşünü, renklerini ve seslerini anlatan bölüm betimleyicidir.", "Ada köyün yerini girişte, evlerini ve renklerini gelişmede (betimleme), kendisi için anlamını sonuçta anlatacaktır.", "Doğru olan A'dır.",
      {"B": "Karıştırılan kavram: olaylar arasında sebep-sonuç bağı kurulmuyor.", "C": "Ters ilişki: ayrıntılar gelişmede anlatılır.", "D": "Ters ilişki: köyün yeri girişte söylenir."}, beceri="yapı seçme", mantik="Tip3k karar", baglam=False))
    return SET, S


if __name__ == "__main__":
    sec = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
    for n, f in ((1, test01), (2, test02), (3, test03)):
        if n not in sec: continue
        SET, S = f()
        for q in S:
            b = " ".join(re.findall(r"<b>(.*?)</b>", q["kok"], re.S))
            q["kok_tipi"] = "olumsuz" if (q["mantik"].startswith("K3") or "<u>" in b) else ("öncüllü" if q["mantik"].startswith("K1") else "olumlu")
        dengele5(S)
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_Y3", baslik_konu="İçerik ve Yapı Seçimleri")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
