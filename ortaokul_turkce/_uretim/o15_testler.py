"""T.O.5.15 · Metnin anahtar kelimelerini belirleyebilme · Test 01 (20) + Test 02 (20) + Test 03 (10).
Görselli sorularda kısa bilgilendirici metin + konu görseli; anahtar kelime metnin konusunu taşıyan, tekrar eden kelimedir. Kullanım: python3 o15_testler.py [1 2 3]"""
import sys, json, os, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.O.5.15", "Metnin anahtar kelimelerini belirleyebilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · anahtar kelimeler"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.O.5.15/"
GK = "/mnt/project-files/gorseller/turkce/5/T.O.5.15/"
ETIKETLI = {"V02", "V15"}
TARIF = {
 "V01": "Okul bahçesinde yeşil (cam), mavi (kâğıt), sarı (metal) geri dönüşüm kutuları; Zeynep ve Elif atık atıyor.",
 "V02": "İki resim: 1 diş fırçalarken musluk açık, su akıyor; 2 musluk kapalı, bardakla çalkalama.",
 "V03": "Mutfak: masada sebze, meyve, süt, ekmek; köşede yasak işaretli cips ve gazlı içecek; anne ve Defne.",
 "V04": "Orman yangını: alevler ve duman; itfaiyeci hortumla su sıkıyor; uzakta kaçan kuşlar.",
 "V05": "Sınıfta deprem tatbikatı: sıraların altına çökmüş öğrenciler, öğretmen, köşede deprem çantası.",
 "V06": "Akşam Elif masada kitap okuyor; lamba, kitap yığını, dolu kitaplık.",
 "V07": "Yaya geçidinde Defne ve Can bekliyor; kasklı Ali bisikletini yürütüyor; trafik ışığı.",
 "V08": "Bahçede çiçekler arasında arının kesik çizgili uçuş yolu; arı kovanları; arıcı dede.",
 "V09": "Ay yüzeyinde roket, astronot, teleskop; gökte uydu ve gezegen.",
 "V10": "Sonbahar: sahilde sararmış ağaç, denizin üstünde V düzeninde uçan kuşlar; Emre izliyor.",
 "V11": "Yazısız şema: ortada çatısında güneş paneli olan ev; dört kutuda güneş, rüzgâr gülü, ampul, priz.",
 "V12": "Yazısız kavram haritası: ortada boş daire; çevresinde yağmur bulutu, damla, musluk, dalga, bardak, kar tanesi.",
 "V13": "Bayram: salonda dedenin elini öpen çocuklar, masada bayram şekeri, misafirler.",
 "V14": "Atletizm pistinde kürsü: ortada madalyalı Defne, solda Can, sağda Emre.",
 "V15": "Dört kare: 1 tarlada traktör ve buğday, 2 un fabrikası, 3 fırın ve ekmek, 4 sofra.",
 "G01": "Sütun grafik, su tasarrufu yazısında kelimelerin geçme sayısı: ve 12, su 10, bir 9, tasarruf 7, musluk 6.",
 "G02": "Sütun grafik, arılar yazısında kelimelerin geçme sayısı: ile 9, arı 8, çiçek 7, çok 6, tozlaşma 5.",
}

def _bar(ad, e, d, baslik, ymax, renk):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=renk, edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel("Geçme sayısı"); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False); plt.xticks(fontsize=12)
    fig.tight_layout(); fig.savefig(GK + f"T5_O15_{ad}.png", facecolor="white"); plt.close(fig)

def grafikler():
    _bar("G01", ["ve", "su", "bir", "tasarruf", "musluk"], [12, 10, 9, 7, 6], "Su tasarrufu yazısında kelimelerin geçme sayısı", 14, ["#B0B5BA", "#4A7FC1", "#B0B5BA", "#6BAA5A", "#F29E4C"])
    _bar("G02", ["ile", "arı", "çiçek", "çok", "tozlaşma"], [9, 8, 7, 6, 5], "Arılar yazısında kelimelerin geçme sayısı", 11, ["#B0B5BA", "#F2C14E", "#D9644A", "#B0B5BA", "#6BAA5A"])
grafikler()

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.O.5.15", v, TARIF[v])
        if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.O.5.15", v, SET, etiket=(v in ETIKETLI)), "cizim": c}
    return SET, V

M_GD = "Okulumuzda geri dönüşüm haftası başladı. Bahçeye üç renkli geri dönüşüm kutusu kondu: yeşil kutuya cam, mavi kutuya kâğıt, sarı kutuya metal atıklar atılıyor. Zeynep ile Elif, teneffüste topladıkları atıkları doğru kutulara ayırdı. Öğretmenimiz, ayrı toplanan atıkların geri dönüşümle yeniden kullanıldığını ve böylece doğanın korunduğunu anlattı."
M_SU = "Dişlerimizi fırçalarken musluğu açık bırakırsak dakikada litrelerce su boşa akar. Bu, suyun israf edilmesidir. Oysa fırçalarken musluğu kapatıp ağzımızı bir bardak suyla çalkalarsak çok az su harcarız. Su tasarrufu, musluğu kapatmak gibi küçük alışkanlıklarla başlar."
M_BES = "Sağlıklı beslenmek için her gün sebze, meyve ve süt tüketmeliyiz. Cips, gazlı içecek gibi abur cuburlar ise vücudumuza yarar sağlamaz. Bu yüzden Defne'nin annesi kahvaltı masasına taze sebzeler, meyveler ve bir bardak süt koydu; abur cuburları ise evine hiç almadı."
M_YAN = "Yaz aylarında ormanlarda yangın çıkma tehlikesi artar. Ormana atılan bir cam şişe ya da söndürülmeden bırakılan bir ateş, büyük bir orman yangınına yol açabilir. Alevler ağaçları sararken itfaiyeciler hortumlarla yangını söndürmeye çalışır. Dumandan kaçan kuşlar ise yuvalarını kaybeder."
M_DEP = "Okulumuzda deprem tatbikatı yapıldı. Zil çalınca hepimiz sıralarımızın altına çöktük, başımızı kollarımızla kapattık ve sıranın ayağına tutunduk. Öğretmenimiz, deprem anında \"çök, kapan, tutun\" hareketini yapmamız gerektiğini hatırlattı. Sınıfın köşesindeki deprem çantasında su, düdük ve el feneri bulunduğunu da gösterdi."
M_OKU = "Elif her akşam yatmadan önce yarım saat kitap okur. Masasındaki lambayı yakar, kitaplığından seçtiği kitabı açar. Annesi, okuma alışkanlığının küçük yaşta kazanıldığını söyler. Elif'in kitaplığında artık yüzden fazla kitap var."
M_TRA = "Trafik kurallarına uymak hayat kurtarır. Defne ile Can, karşıdan karşıya geçmek için yaya geçidinde trafik ışığının yeşil yanmasını bekledi. Ali ise bisikletinden inmiş, kaskını çıkarmadan bisikletini elinde yürüterek yaya geçidini kullanmaya hazırlanıyordu."
M_ARI = "Arılar, bal yapacakları nektarı toplamak için çiçekten çiçeğe konar. Bu sırada bir çiçeğin tozlarını başka bir çiçeğe taşırlar. Buna tozlaşma denir. Tozlaşma sayesinde bitkiler meyve verir. Arıcı dede, kovanlarındaki arıların bahçedeki bütün çiçekleri dolaştığını anlattı."
M_UZY = "İnsanoğlu yüzyıllardır uzayı merak eder. Önce teleskopla gökyüzünü ve gezegenleri gözlemledi, sonra uzaya roketler gönderdi. Astronotlar Ay'a ayak bastı. Bugün Dünya'nın çevresinde dönen uydular sayesinde hava durumunu öğreniyor, telefonla konuşuyoruz."
M_GOC = "Sonbahar gelince havalar soğur, ağaçların yaprakları sararır. Leylekler, kırlangıçlar gibi pek çok kuş sıcak ülkelere göç eder. Göçmen kuşlar uzun yolculuklarında V biçiminde uçarak daha az yorulur. Emre, sahilde güneye doğru uçan kuş sürüsünü izledi."
M_ENJ = "Evimizde kullandığımız elektriği güneşten ve rüzgârdan da elde edebiliriz. Çatıya kurulan güneş panelleri ve rüzgâr gülleri, tükenmeyen yenilenebilir enerji üretir. Enerji tasarrufu için de kullanmadığımız ampulleri söndürmeli, şarj aletlerini prizden çıkarmalıyız."
M_BAY = "Bayram sabahı ailece dedemlere gittik. Kardeşimle birlikte dedemin elini öptük, bayramını kutladık. Dedem bize bayram şekeri ikram etti. Öğleden sonra eve misafirler geldi; herkes birbirinin bayramını kutladı."
M_SPO = "Okulumuzun atletizm yarışmasında Defne büyük bir başarı gösterip birinci oldu. Kürsünün en üst basamağına çıktı ve altın madalyasını boynuna taktı. Can ikinci, Emre üçüncü oldu. Beden eğitimi öğretmenimiz, başarının düzenli çalışmayla geldiğini söyledi."
M_EKM = "Sofradaki ekmeğin uzun bir yolculuğu vardır. Çiftçi tarlaya buğday eker ve buğdayı traktörle hasat eder. Buğday, un fabrikasında öğütülüp un olur. Fırıncı unu hamur yapıp fırında pişirir. Sonunda ekmek sofralarımıza gelir."
SAY1 = "Ayşe, su tasarrufu üzerine yazdığı bir yazıdaki bazı kelimelerin kaç kez geçtiğini saydı ve sonuçları grafikte gösterdi."
SAY2 = "Can, arılar üzerine yazdığı bir yazıdaki bazı kelimelerin kaç kez geçtiğini saydı ve sonuçları grafikte gösterdi."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_GD + "\n\n<b>Bu metnin anahtar kelimeleri aşağıdakilerin hangisinde verilmiştir?</b>",
      ["geri dönüşüm – atık – cam – kâğıt", "teneffüs – bahçe – öğretmen – hafta", "Zeynep – Elif – oyun – sınıf", "renk – yeşil – mavi – sarı"], "A",
      "Anahtar kelimeler metnin konusunu taşıyan, metinde tekrar eden ve çıkarıldığında metnin anlaşılmayacağı kelimelerdir.", "Metin geri dönüşümü anlatır; \"geri dönüşüm\", \"atık\", \"cam\", \"kâğıt\" konunun temel kavramlarıdır. Resimde de cam, kâğıt ve metal atık kutuları vardır.", "Anahtar kelimeler A'dadır.",
      {"B": "Doğru ama ilgisiz: bunlar olayın zamanı ve yeriyle ilgili ayrıntılardır.", "C": "Karıştırılan kavram: kişi adları anahtar kelime değildir.", "D": "Karıştırılan kavram: renkler kutuları ayırt etmek için verilmiş ayrıntılardır."}, beceri="anahtar kelime", mantik="K2 anahtar kelime seçme", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", M_GD + "\n\nElif, metnin anahtar kelimeleriyle bir kavram haritası hazırladı. Haritanın ortasına ① kelimesini, çevresine \"cam\", \"kâğıt\" ve ② kelimelerini yazdı.\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["① geri dönüşüm · ② metal", "① teneffüs · ② metal", "① geri dönüşüm · ② öğretmen", "① kutu · ② bahçe"], "A",
      "Kavram haritasının ortasına metnin konusunu taşıyan anahtar kelime, çevresine onu açıklayan anahtar kelimeler yazılır.", "Konu geri dönüşümdür; atık türleri cam, kâğıt ve metaldir.", "① geri dönüşüm, ② metal.",
      {"B": "Karıştırılan kavram: teneffüs zaman bildiren bir ayrıntıdır.", "C": "Karıştırılan kavram: öğretmen bir kişidir, atık türü değildir.", "D": "Doğru ama ilgisiz: kutu ve bahçe yardımcı ayrıntılardır."}, beceri="kavram haritası", mantik="K8 boşluk doldurma", **V("V01")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", M_SU + "\n\n<b>Resimdeki 1. ve 2. kareler metnin hangi anahtar kelimelerini göstermektedir?</b>",
      ["1. kare: israf · 2. kare: tasarruf", "1. kare: tasarruf · 2. kare: israf", "1. kare: tasarruf · 2. kare: temizlik", "1. kare: israf · 2. kare: hastalık"], "A",
      "Görseldeki durumlar, metindeki anahtar kelimelerle karşılaştırılarak eşleştirilir.", "1. karede fırçalarken musluk açıktır ve su boşa akar: israf. 2. karede musluk kapalıdır, bardak kullanılır: tasarruf.", "1. kare israfı, 2. kare tasarrufu gösterir.",
      {"B": "Ters ilişki: kareler yer değiştirmiştir.", "C": "Ters ilişki: 1. karede su boşa akmaktadır.", "D": "Doğru ama ilgisiz: metinde hastalıktan söz edilmez."}, beceri="görsel–anahtar kelime", mantik="K5 çok sütunlu", **V("V02")))
    S.append(Q("Z", ["görselli", "metin", "başlık"], "resim", M_SU + "\n\n<b>Metnin anahtar kelimeleri dikkate alındığında metne en uygun başlık aşağıdakilerden hangisidir?</b>",
      ["Musluğu Kapat, Suyu Koru", "Dişlerimizi Nasıl Fırçalarız?", "Banyomuzu Temiz Tutalım", "Su Kaynakları Nerelerdedir?"], "A",
      "Başlık, metnin anahtar kelimelerini ve ana konusunu yansıtmalıdır.", "Metnin anahtar kelimeleri su, musluk, israf ve tasarruftur. A, musluğu kapatarak suyu korumayı, yani su tasarrufunu anlatır.", "En uygun başlık A'dır.",
      {"B": "Karıştırılan kavram: diş fırçalama yalnızca örnek durumdur.", "C": "Doğru ama ilgisiz: temizlik metnin konusu değildir.", "D": "Doğru ama ilgisiz: metinde su kaynakları anlatılmaz."}, beceri="başlık", mantik="K12 anahtar kelimeden başlık", **V("V02")))
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", M_BES + "\n\n<b>Aşağıdakilerden hangisi bu metnin anahtar kelimelerinden biri <u>değildir</u>?</b>",
      ["masa", "sebze", "meyve", "süt"], "A",
      "Metinde geçse bile konuyu taşımayan kelimeler anahtar kelime sayılmaz.", "Metin sağlıklı beslenmeyi anlatır; sebze, meyve ve süt bu konunun temel kavramlarıdır. \"Masa\" yalnızca yiyeceklerin konduğu yeri bildirir.", "Anahtar kelime olmayan \"masa\"dır.",
      {"B": "Doğru görünen yanlış sanma: sebze sağlıklı beslenmenin anahtar kelimesidir.", "C": "Doğru görünen yanlış sanma: meyve anahtar kelimedir.", "D": "Doğru görünen yanlış sanma: süt anahtar kelimedir."}, beceri="anahtar kelime", mantik="K3 olumsuz", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", M_BES + "\n\nMetni okuyan üç öğrenci şunları söyledi:\nSelin: \"Anahtar kelimeler sağlıklı beslenme, sebze, meyve ve süttür.\"\nKerem: \"Anahtar kelimeler anne, Defne, masa ve bardaktır.\"\nAda: \"'Abur cubur' da anahtar kelime sayılabilir; çünkü metin, sağlıklı beslenmeyi sağlıksız yiyeceklerle karşılaştırarak anlatıyor.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Ada", "Yalnız Selin", "Selin ve Kerem", "Kerem ve Ada"], "A",
      "Konuyu anlatan, karşılaştırmada kullanılan ve tekrar eden kavramlar anahtar kelimedir; kişi ve eşya adları genellikle ayrıntıdır.", "Metin sağlıklı yiyecekleri (sebze, meyve, süt) abur cuburlarla karşılaştırır; resimde de abur cubur yasak işaretiyle gösterilmiştir. Kerem'in saydıkları ayrıntıdır.", "Doğru söyleyenler Selin ve Ada'dır.",
      {"B": "Eksik adım: Ada'nın gerekçesi de doğrudur.", "C": "Karıştırılan kavram: kişi ve eşya adları anahtar kelime değildir.", "D": "Karıştırılan kavram: Kerem'in görüşü yanlıştır."}, beceri="anahtar kelime değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V03")))
    S.append(Q("O", ["görselli", "metin", "öncüllü"], "resim", M_YAN + "\n\nMetinle ilgili şu yargılar ileri sürülmüştür:\nI. \"Orman\" ve \"yangın\" kelimeleri metinde birden çok kez geçer.\nII. \"Kuşlar\" kelimesi metnin ana konusunu anlatan kelimedir.\nIII. Resimde metnin ana konusu olan orman yangını gösterilmiştir.\n\n<b>Hangi yargılar doğrudur?</b>",
      ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
      "Anahtar kelimeler metinde tekrar eder ve konuyu taşır; görsel de anahtar kelimeleri destekleyebilir.", "\"Orman\" ve \"yangın\" birçok kez geçer (I doğru). Ana konu orman yangınıdır; kuşlar bir sonuç olarak anılır (II yanlış). Resimde alevler içindeki orman görülür (III doğru).", "Doğru yargılar I ve III'tür.",
      {"A": "Eksik adım: III de doğrudur.", "B": "Karıştırılan kavram: ana konu orman yangınıdır.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="anahtar kelime", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_YAN + "\n\n<b>Metne ve resme göre metnin en önemli anahtar kelimesi aşağıdakilerden hangisidir?</b>",
      ["orman yangını", "yaz tatili", "kuş yuvası", "cam şişe"], "A",
      "Metnin bütününü kapsayan ve başlık olabilecek kelime, en önemli anahtar kelimedir.", "Metnin her cümlesi orman yangınının nedenini, nasıl söndürüldüğünü ve sonucunu anlatır; resim de yanan ormanı gösterir.", "En önemli anahtar kelime \"orman yangını\"dır.",
      {"B": "Doğru ama ilgisiz: metinde tatil geçmez.", "C": "Karıştırılan kavram: kuş yuvası yangının bir sonucudur.", "D": "Karıştırılan kavram: cam şişe yangının nedenlerinden biridir."}, beceri="anahtar kelime", mantik="K2 en önemli anahtar kelime", **V("V04")))
    S.append(Q("O", ["görselli", "metin", "sıralama"], "resim", M_DEP + "\n\nKerem, metnin anahtar kelimelerini metinde anlatıldıkları sıraya göre dizecektir:\nI. deprem çantası\nII. tatbikat\nIII. çök-kapan-tutun\n\n<b>Doğru sıralama hangisidir?</b>",
      ["II – III – I", "I – II – III", "III – II – I", "II – I – III"], "A",
      "Anahtar kelimeler metindeki bilgi akışına göre sıralanabilir.", "Metin tatbikatla başlar (II), sonra \"çök, kapan, tutun\" anlatılır (III), en son deprem çantası gösterilir (I).", "Sıra II – III – I'dir.",
      {"B": "Ters ilişki: deprem çantası en son anlatılır.", "C": "Ters ilişki: metin tatbikatla başlar.", "D": "Ters ilişki: çanta, hareketten sonra anlatılır."}, beceri="anahtar kelime sırası", mantik="K7 sıralama", **V("V05")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", M_DEP + "\n\nMetinle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. \"Tatbikat\" metnin anahtar kelimelerinden biridir.\n2. \"Zil\" metnin anahtar kelimelerinden biridir.\n3. Resimdeki deprem çantası, metnin anahtar kelimelerinden birini gösterir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – Y – D", "D – D – D", "Y – Y – D", "D – Y – Y"], "A",
      "Her kelime için konuyu taşıyıp taşımadığına bakılır.", "Tatbikat metnin konusudur (1 D). Zil yalnızca başlama işaretidir (2 Y). Deprem çantası depreme hazırlığın anahtar kavramıdır ve resimde vardır (3 D).", "Doğru sıra D – Y – D'dir.",
      {"B": "Karıştırılan kavram: zil bir ayrıntıdır.", "C": "Ters ilişki: tatbikat anahtar kelimedir.", "D": "Veri okuma hatası: resimde deprem çantası vardır."}, beceri="anahtar kelime", mantik="K9 D/Y", **V("V05")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_OKU + "\n\n<b>Bu metnin anahtar kelimeleri aşağıdakilerin hangisinde verilmiştir?</b>",
      ["kitap – okuma alışkanlığı – kitaplık", "lamba – masa – akşam", "anne – yarım saat – yüz", "yatmak – uyku – gece"], "A",
      "Anahtar kelimeler metnin konusunu taşıyan ve tekrar eden kelimelerdir.", "Metin Elif'in okuma alışkanlığını anlatır; \"kitap\" ve \"kitaplık\" birçok kez geçer.", "Anahtar kelimeler A'dadır.",
      {"B": "Doğru ama ilgisiz: bunlar ortamı anlatan ayrıntılardır.", "C": "Doğru ama ilgisiz: süre ve sayı bildiren ayrıntılardır.", "D": "Karıştırılan kavram: uyku metnin konusu değildir."}, beceri="anahtar kelime", mantik="K2 anahtar kelime seçme", **V("V06")))
    S.append(Q("Z", ["görselli", "metin", "düzeltme"], "resim", M_TRA + "\n\nCan, metnin anahtar kelimelerini şöyle yazdı: \"trafik, trafik ışığı, kask, araba\"\n\n<b>Can'ın listesinin metne uygun olması için hangi düzeltme yapılmalıdır?</b>",
      ["\"araba\" çıkarılıp yerine \"yaya geçidi\" yazılmalıdır.", "\"trafik\" çıkarılıp yerine \"bisiklet\" yazılmalıdır.", "\"trafik ışığı\" çıkarılıp yerine \"sokak\" yazılmalıdır.", "Listede düzeltme gerekmez."], "A",
      "Anahtar kelime listesinde yalnızca metinde geçen ve konuyu taşıyan kelimeler bulunur.", "Metinde \"araba\" kelimesi geçmez. \"Yaya geçidi\" ise metinde iki kez geçen ve konuyu taşıyan bir kelimedir.", "Düzeltme A'dadır.",
      {"B": "Karıştırılan kavram: \"trafik\" metnin konusudur, çıkarılamaz.", "C": "Doğru ama ilgisiz: \"sokak\" metinde geçmez.", "D": "Doğru görünen yanlış sanma: \"araba\" metinde yoktur."}, beceri="anahtar kelime düzeltme", mantik="Tip3d düzeltme", **V("V07")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", M_ARI + "\n\n<b>\"Tozlaşma\" kelimesinin bu metnin anahtar kelimelerinden biri olmasının nedeni aşağıdakilerden hangisidir?</b>",
      ["Metinde açıklanan ve bitkilerin meyve vermesini sağlayan olayı anlatması", "Metnin ilk cümlesinde geçmesi", "Arıcı dedenin söylediği bir kelime olması", "Resimde yazılı olarak bulunması"], "A",
      "Bir kelimeyi anahtar kelime yapan, metnin ana düşüncesini taşımasıdır; yeri ya da kimin söylediği değildir.", "Metinde tozlaşma tanımlanır (\"Buna tozlaşma denir\") ve sonucu açıklanır (\"bitkiler meyve verir\").", "Neden A'dadır.",
      {"B": "Veri okuma hatası: tozlaşma ilk cümlede geçmez.", "C": "Karıştırılan kavram: kelimeyi arıcı dede söylemez.", "D": "Veri okuma hatası: resimde yazı yoktur."}, beceri="anahtar kelime gerekçesi", mantik="Tip3c çıkarım", **V("V08")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", SAY1 + "\n\n<b>Grafiğe göre yazıda en çok geçen kelime hangisidir?</b>",
      ["ve", "su", "bir", "tasarruf"], "A",
      "Grafikte en uzun sütun, en çok geçen kelimeyi gösterir.", "\"ve\" 12 kez, \"su\" 10 kez, \"bir\" 9 kez, \"tasarruf\" 7 kez geçmiştir.", "En çok geçen kelime \"ve\"dir.",
      {"B": "Veri okuma hatası: su 10 kez geçer.", "C": "Veri okuma hatası: bir 9 kez geçer.", "D": "Veri okuma hatası: tasarruf 7 kez geçer."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("Z", ["grafikli", "metin", "karar", "uzun şıklı"], "grafik", SAY1 + " Ayşe, yazısı için grafikteki kelimelerden üç anahtar kelime seçecektir.\n\n<b>Ayşe'nin yapacağı en doğru seçim aşağıdakilerden hangisidir?</b>",
      ["su, tasarruf ve musluk; çünkü bu kelimeler hem sık geçer hem de yazının konusunu anlatır", "ve, su ve bir; çünkü yazıda en çok geçen üç kelime bunlardır", "ve, bir ve tasarruf; çünkü bağlaçlar cümleleri birbirine bağlar", "su, bir ve musluk; çünkü bu kelimeler en kısa kelimelerdir"], "A",
      "Anahtar kelime seçerken yalnızca sayıya değil, kelimenin konuyu taşıyıp taşımadığına da bakılır.", "\"ve\" ve \"bir\" çok geçse de her metinde bulunan, konuyu anlatmayan kelimelerdir. Su tasarrufunu anlatan kelimeler su, tasarruf ve musluktur.", "En doğru seçim A'dır.",
      {"B": "Eksik adım: en çok geçen kelimeler her zaman anahtar kelime değildir.", "C": "Karıştırılan kavram: bağlaçlar konuyu taşımaz.", "D": "Doğru ama ilgisiz: kelime uzunluğu ölçüt değildir."}, beceri="karar", mantik="Tip3k karar", **V("G01")))
    S.append(Q("O", ["görselli", "metin", "tablo", "hata bulma"], "resim", M_UZY + "\n\nÖğrenciler bu metin için seçtikleri anahtar kelimeleri tabloya yazdı.\n\n<b>Hangi öğrencinin seçimi metnin anahtar kelimelerini yansıtmamaktadır?</b>",
      ["Ali", "Ece", "Kaan", "Ada"], "C",
      "Anahtar kelimeler metnin konusunu taşır; konuyu desteklemek için verilen örnekler anahtar kelime değildir.", "Metnin konusu uzaydır; uzay, roket, astronot, teleskop, uydu ve Ay konuyu taşır. Kaan'ın seçtiği \"hava durumu, telefon, yüzyıl\" yalnızca örnek ve ayrıntıdır.", "Yansıtmayan seçim Kaan'ındır.",
      {"A": "Doğru görünen yanlış sanma: uzay, roket, astronot anahtar kelimedir.", "B": "Doğru görünen yanlış sanma: teleskop, uydu, uzay anahtar kelimedir.", "D": "Doğru görünen yanlış sanma: Ay, astronot, roket anahtar kelimedir."}, beceri="anahtar kelime", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["Öğrenci", "Seçtiği anahtar kelimeler"], "satirlar": [["Ali", "uzay, roket, astronot"], ["Ece", "teleskop, uydu, uzay"], ["Kaan", "hava durumu, telefon, yüzyıl"], ["Ada", "Ay, astronot, roket"]]}, **V("V09")))
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", M_GOC + "\n\n<b>Aşağıdakilerden hangisi bu metnin anahtar kelimelerinden biri <u>değildir</u>?</b>",
      ["sahil", "göç", "sonbahar", "göçmen kuş"], "A",
      "Olayın geçtiği yeri bildiren ayrıntılar anahtar kelime değildir.", "Metin sonbaharda kuşların göçünü anlatır. \"Sahil\" yalnızca Emre'nin kuşları izlediği yerdir.", "Anahtar kelime olmayan \"sahil\"dir.",
      {"B": "Doğru görünen yanlış sanma: göç metnin konusudur.", "C": "Doğru görünen yanlış sanma: göç sonbaharda olur.", "D": "Doğru görünen yanlış sanma: göçmen kuşlar konunun öznesidir."}, beceri="anahtar kelime", mantik="K3 olumsuz", **V("V10")))
    S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", M_ENJ + "\n\nMetnin iki anahtar kavramı ile metindeki örnekler eşleştirilecektir:\n1. yenilenebilir enerji   2. enerji tasarrufu\na) güneş paneli   b) ampulü söndürmek   c) rüzgâr gülü   d) şarj aletini prizden çıkarmak\n\n<b>Doğru eşleştirme hangisidir?</b>",
      ["1: a ve c · 2: b ve d", "1: a ve b · 2: c ve d", "1: a, c ve d · 2: b", "1: b ve d · 2: a ve c"], "A",
      "Anahtar kavramlar, metinde onlara örnek olarak verilen kelimelerle birlikte düşünülür.", "Güneş paneli ve rüzgâr gülü tükenmeyen enerji üretir (1). Ampulü söndürmek ve şarj aletini prizden çıkarmak enerjiyi korur (2). Resimdeki dört kutu da bu dört örneği gösterir.", "Doğru eşleştirme A'dır.",
      {"B": "Karıştırılan kavram: ampulü söndürmek enerji üretmez, tasarruf sağlar.", "C": "Karıştırılan kavram: prizden çıkarmak tasarruftur.", "D": "Ters ilişki: gruplar yer değiştirmiştir."}, beceri="anahtar kavram–örnek", mantik="K6 eşleştirme", **V("V11")))
    S.append(Q("O", ["metin", "eşleştirme"], "metin", "1. Kış gelince ayılar mağaralarına çekilir ve bahara kadar uyur. Bu uzun uykuya kış uykusu denir.\n2. Çay, Rize'nin yamaçlarında yetişir. Çay yaprakları toplanıp kurutulur.\n3. Kurbağalar yumurtadan iribaş olarak çıkar; zamanla bacakları çıkar ve kurbağaya dönüşür.\n\nAnahtar kelime grupları:\na) çay – Rize – yaprak\nb) kurbağa – iribaş – dönüşmek\nc) ayı – kış uykusu – mağara\n\n<b>Metinler ve anahtar kelime grupları nasıl eşleştirilmelidir?</b>",
      ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"], "A",
      "Her metnin anahtar kelimeleri, o metnin konusunu taşıyan kelimelerdir.", "1. metin ayıların kış uykusunu (c), 2. metin Rize'de yetişen çayı (a), 3. metin kurbağanın dönüşümünü (b) anlatır.", "Doğru eşleştirme 1-c, 2-a, 3-b'dir.",
      {"B": "Karıştırılan kavram: 1 ile 2 yer değiştirmiştir.", "C": "Karıştırılan kavram: 2 ile 3 yer değiştirmiştir.", "D": "Karıştırılan kavram: 1 ile 3 yer değiştirmiştir."}, beceri="anahtar kelime", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("Z", ["metin", "uzun şıklı"], "metin", "\"Deniz kaplumbağaları yumurtalarını kumsala bırakır. Yumurtadan çıkan yavrular, ay ışığını izleyerek denize ulaşmaya çalışır. Ancak kumsaldaki otel ve sokak ışıkları yavruların yönünü şaşırtır. Bu yüzden yumurtlama döneminde kumsallarda ışık kullanımı sınırlandırılır.\"\n\n<b>Bu metnin anahtar kelimeleri aşağıdakilerin hangisinde verilmiştir?</b>",
      ["deniz kaplumbağası – kumsal – yavru – ışık", "ay – deniz – dönem – yön", "kumsal – otel – tatil – sokak", "kaplumbağa – balık – yüzmek – deniz"], "A",
      "Anahtar kelimeler metindeki sorunu ve konuyu birlikte anlatan kelimelerdir.", "Metin, deniz kaplumbağası yavrularının kumsaldaki ışıklar yüzünden yön şaşırmasını anlatır; bu nedenle kaplumbağa, kumsal, yavru ve ışık anahtar kelimedir.", "Anahtar kelimeler A'dadır.",
      {"B": "Eksik adım: bu kelimeler konuyu tek başına anlatmaz; kaplumbağa yoktur.", "C": "Doğru ama ilgisiz: tatil geçmez; otel ve sokak ayrıntıdır.", "D": "Doğru ama ilgisiz: balık ve yüzmek metinde geçmez."}, beceri="anahtar kelime", mantik="K2 anahtar kelime seçme", baglam=False))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "kavram haritası", "boşluk doldurma"], "resim", "Resimde bir kavram haritası verilmiştir. Haritanın çevresindeki resimler, ortadaki boş daireye yazılacak anahtar kelimeyle ilgilidir.\n\n<b>Ortadaki boş daireye hangi anahtar kelime yazılmalıdır?</b>",
      ["su", "bulut", "hava", "mutfak"], "A",
      "Kavram haritasının merkezine, çevredeki bütün kavramları kapsayan anahtar kelime yazılır.", "Yağmur bulutu, damla, musluk, dalga, bardak ve kar tanesinin hepsi suyla ilgilidir.", "Merkezdeki kelime \"su\"dur.",
      {"B": "Eksik adım: bulut yalnızca bir resimle ilgilidir.", "C": "Karıştırılan kavram: musluk ve bardak havayla ilgili değildir.", "D": "Doğru ama ilgisiz: dalga ve bulut mutfakla ilgili değildir."}, beceri="kavram haritası", mantik="K8 merkez kavram", **V("V12")))
    S.append(Q("O", ["görselli", "kavram haritası", "olumsuz"], "resim", "Resimdeki kavram haritasının ortasına \"su\" anahtar kelimesi yazılmıştır. Haritaya yeni dallar eklenecektir.\n\n<b>Aşağıdakilerden hangisi bu haritaya eklenmeye <u>uygun değildir</u>?</b>",
      ["kum", "buhar", "dere", "çeşme"], "A",
      "Kavram haritasına yalnızca merkezdeki anahtar kelimeyle ilgili kavramlar eklenir.", "Buhar, dere ve çeşme suyla doğrudan ilgilidir. Kum ise suyla ilgili bir kavram değildir.", "Uygun olmayan \"kum\"dur.",
      {"B": "Doğru görünen yanlış sanma: buhar suyun bir hâlidir.", "C": "Doğru görünen yanlış sanma: dere akan sudur.", "D": "Doğru görünen yanlış sanma: çeşmeden su akar."}, beceri="kavram haritası", mantik="K3 olumsuz", **V("V12")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_BAY + "\n\n<b>Bu metnin anahtar kelimeleri aşağıdakilerin hangisinde verilmiştir?</b>",
      ["bayram – el öpmek – bayram şekeri – misafir", "sabah – dede – kardeş – öğleden sonra", "aile – ev – gitmek – gelmek", "şeker – tatlı – çikolata – lokum"], "A",
      "Anahtar kelimeler metnin konusunu ve o konuya ait gelenekleri anlatan kelimelerdir.", "Metin bayram geleneklerini anlatır: el öpmek, bayram şekeri ikram etmek, misafir ağırlamak. Resim de el öpme anını gösterir.", "Anahtar kelimeler A'dadır.",
      {"B": "Doğru ama ilgisiz: zaman ve kişi bildiren ayrıntılardır.", "C": "Karıştırılan kavram: bu kelimeler konuyu anlatmaz.", "D": "Doğru ama ilgisiz: çikolata ve lokum metinde geçmez."}, beceri="anahtar kelime", mantik="K2 anahtar kelime seçme", **V("V13")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", M_BAY + "\n\nMetni okuyan üç öğrenci şunları söyledi:\nSelin: \"'Bayram' metnin en önemli anahtar kelimesidir.\"\nKerem: \"'Öğleden sonra' metnin anahtar kelimelerinden biridir.\"\nAda: \"Resimdeki el öpme sahnesi, metnin anahtar kelimelerinden birini gösterir.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Ada", "Yalnız Selin", "Selin ve Kerem", "Selin, Kerem ve Ada"], "A",
      "Zaman bildiren sözler genellikle ayrıntıdır; konuyu taşıyan kelimeler anahtar kelimedir.", "Metnin konusu bayramdır (Selin). \"Öğleden sonra\" yalnızca zamanı bildirir (Kerem yanlış). El öpme bayram geleneğidir ve resimde gösterilir (Ada).", "Doğru söyleyenler Selin ve Ada'dır.",
      {"B": "Eksik adım: Ada'nın sözü de doğrudur.", "C": "Karıştırılan kavram: zaman bildiren söz anahtar kelime değildir.", "D": "Karıştırılan kavram: Kerem'in sözü yanlıştır."}, beceri="anahtar kelime değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V13")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", M_SPO + "\n\n<b>Metnin konusu ve anahtar kelimeleri aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Konu: atletizm yarışmasındaki başarı · Anahtar kelimeler: kürsü, madalya, birinci", "Konu: beden eğitimi dersi · Anahtar kelimeler: öğretmen, ders, saha", "Konu: atletizm yarışmasındaki başarı · Anahtar kelimeler: Can, Emre, öğretmen", "Konu: okul gezisi · Anahtar kelimeler: kürsü, madalya, birinci"], "A",
      "Konu ile anahtar kelimeler birbiriyle uyumlu olmalıdır.", "Metin Defne'nin atletizm yarışmasındaki başarısını anlatır; kürsü, madalya ve birinci olmak bu konunun anahtar kelimeleridir.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: öğretmen yalnızca bir sözüyle anılır.", "C": "Karıştırılan kavram: kişi adları anahtar kelime değildir.", "D": "Veri okuma hatası: metin gezi anlatmaz."}, beceri="konu–anahtar kelime", mantik="K5 çok sütunlu", **V("V14")))
    S.append(Q("O", ["görselli", "metin", "düzeltme"], "resim", M_SPO + "\n\nAli metni şöyle özetledi: \"Okulumuzdaki yüzme yarışmasında Defne birinci olup altın madalya kazandı.\"\n\n<b>Ali'nin özetinin metne uygun olması için hangi anahtar kelime düzeltilmelidir?</b>",
      ["\"yüzme\" yerine \"atletizm\" yazılmalıdır.", "\"birinci\" yerine \"ikinci\" yazılmalıdır.", "\"altın\" yerine \"gümüş\" yazılmalıdır.", "Özet metne uygundur."], "A",
      "Özette metnin anahtar kelimeleri değiştirilmeden kullanılmalıdır.", "Metinde yarışmanın atletizm yarışması olduğu söylenir; resimde de koşu pisti görülür.", "Düzeltme A'dadır.",
      {"B": "Ters ilişki: Defne birinci olmuştur.", "C": "Ters ilişki: Defne altın madalya almıştır.", "D": "Doğru görünen yanlış sanma: yarışmanın türü yanlıştır."}, beceri="anahtar kelime düzeltme", mantik="Tip3d düzeltme", **V("V14")))
    S.append(Q("K", ["görselli", "metin", "sıralama"], "resim", M_EKM + "\n\n<b>Metnin anahtar kelimeleri, ekmeğin yolculuğundaki sıraya göre aşağıdakilerin hangisinde doğru dizilmiştir?</b>",
      ["buğday – un – hamur – ekmek", "un – buğday – ekmek – hamur", "hamur – un – buğday – ekmek", "buğday – hamur – un – ekmek"], "A",
      "Bir süreci anlatan metinde anahtar kelimeler sürecin sırasını da gösterir.", "Buğday ekilir ve hasat edilir, fabrikada un olur, unla hamur yapılır, hamur fırında ekmek olur.", "Sıra buğday – un – hamur – ekmektir.",
      {"B": "Ters ilişki: buğday undan önce gelir.", "C": "Ters ilişki: süreç buğdayla başlar.", "D": "Ters ilişki: hamur undan yapılır."}, beceri="süreç anahtar kelimeleri", mantik="K7 sıralama", **V("V15")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", M_EKM + "\n\nResimdeki numaralı kareler ile metnin anahtar kelimeleri eşleştirilecektir:\na) fırın   b) hasat   c) un fabrikası   d) sofra\n\n<b>Doğru eşleştirme hangisidir?</b>",
      ["1-b, 2-c, 3-a, 4-d", "1-c, 2-b, 3-a, 4-d", "1-b, 2-a, 3-c, 4-d", "1-b, 2-c, 3-d, 4-a"], "A",
      "Görseldeki her kare, metindeki bir anahtar kelimeyi gösterir.", "1. karede tarlada traktör buğdayı hasat eder, 2. karede un fabrikası, 3. karede fırın, 4. karede sofra vardır.", "Doğru eşleştirme 1-b, 2-c, 3-a, 4-d'dir.",
      {"B": "Veri okuma hatası: 1. karede tarla vardır.", "C": "Veri okuma hatası: 2. karede fabrika, 3. karede fırın vardır.", "D": "Veri okuma hatası: 3. karede fırın, 4. karede sofra vardır."}, beceri="görsel–anahtar kelime", mantik="K6 eşleştirme", **V("V15")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", M_ARI + "\n\nMetinle ilgili şu yargılar ileri sürülmüştür:\nI. \"Tozlaşma\" metinde açıklanan bir kavramdır ve anahtar kelimedir.\nII. \"Arıcı dede\" metnin anahtar kelimesidir.\nIII. \"Arı\" ve \"çiçek\" metnin konusunu anlatan kelimelerdir.\n\n<b>Hangi yargılar doğrudur?</b>",
      ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
      "Kavramı açıklanan ve konuyu taşıyan kelimeler anahtar kelimedir; bilgiyi aktaran kişi ayrıntıdır.", "Tozlaşma tanımlanmıştır (I doğru). Arıcı dede yalnızca bilgiyi aktaran kişidir (II yanlış). Metin arıların çiçekten çiçeğe konmasını anlatır (III doğru).", "Doğru yargılar I ve III'tür.",
      {"A": "Eksik adım: III de doğrudur.", "B": "Karıştırılan kavram: kişi adı anahtar kelime değildir.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="anahtar kelime", mantik="K1 öncüllü", sabit_sira=True, **V("V08")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", SAY2 + "\n\n<b>Grafiğe göre yazıda \"arı\" kelimesi kaç kez geçmiştir?</b>",
      ["8", "9", "7", "5"], "A",
      "Grafikte her sütunun üzerindeki sayı, o kelimenin kaç kez geçtiğini gösterir.", "\"arı\" sütununun değeri 8'dir.", "\"arı\" 8 kez geçmiştir.",
      {"B": "Veri okuma hatası: 9, \"ile\" kelimesine aittir.", "C": "Veri okuma hatası: 7, \"çiçek\" kelimesine aittir.", "D": "Veri okuma hatası: 5, \"tozlaşma\" kelimesine aittir."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G02")))
    S.append(Q("Z", ["grafikli", "metin", "karar", "uzun şıklı"], "grafik", SAY2 + " Can, yazısının sonuna grafikteki kelimelerden üç anahtar kelime yazacaktır.\n\n<b>Can'ın yapacağı en doğru seçim aşağıdakilerden hangisidir?</b>",
      ["arı, çiçek ve tozlaşma; çünkü yazının konusunu bu kelimeler anlatır", "ile, arı ve çiçek; çünkü yazıda en çok geçen üç kelime bunlardır", "ile, çok ve arı; çünkü bu kelimeler her cümlede kullanılabilir", "çok, çiçek ve tozlaşma; çünkü bu kelimeler grafiğin sonunda yer alır"], "A",
      "Anahtar kelime seçerken kelimenin kaç kez geçtiğiyle birlikte konuyu taşıyıp taşımadığına bakılır.", "\"ile\" ve \"çok\" sık geçse de her metinde bulunabilen, konuyu anlatmayan kelimelerdir. Arılar yazısının konusunu arı, çiçek ve tozlaşma anlatır.", "En doğru seçim A'dır.",
      {"B": "Eksik adım: \"ile\" konuyu taşımaz.", "C": "Karıştırılan kavram: her cümlede kullanılabilen kelime anahtar kelime olamaz.", "D": "Doğru ama ilgisiz: grafikteki yer ölçüt değildir."}, beceri="karar", mantik="Tip3k karar", **V("G02")))
    S.append(Q("O", ["görselli", "metin", "başlık"], "resim", M_OKU + "\n\n<b>Metnin anahtar kelimeleri dikkate alındığında metne en uygun başlık aşağıdakilerden hangisidir?</b>",
      ["Kitaplarla Geçen Akşamlar", "Elif'in Lambası", "Annemin Sözleri", "Yatma Saati"], "A",
      "Başlık, anahtar kelimeleri ve metnin ana konusunu yansıtmalıdır.", "Metnin anahtar kelimeleri kitap, okuma alışkanlığı ve kitaplıktır; Elif her akşam kitap okur.", "En uygun başlık A'dır.",
      {"B": "Karıştırılan kavram: lamba bir ayrıntıdır.", "C": "Karıştırılan kavram: annenin sözü yalnızca bir cümlede geçer.", "D": "Karıştırılan kavram: yatma saati zaman ayrıntısıdır."}, beceri="başlık", mantik="K12 anahtar kelimeden başlık", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", M_UZY + "\n\nMetinle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. \"Uydu\" metnin anahtar kelimelerinden biridir.\n2. \"Yüzyıl\" metnin anahtar kelimelerinden biridir.\n3. Resimde metnin anahtar kelimelerinden roket, astronot, teleskop ve uydu gösterilmiştir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – Y – D", "D – D – D", "Y – Y – D", "D – Y – Y"], "A",
      "Her kelime için metnin konusunu taşıyıp taşımadığına bakılır.", "Uydu uzayla ilgili temel kavramdır (1 D). \"Yüzyıl\" yalnızca zaman bildirir (2 Y). Resimde roket, astronot, teleskop ve uydu vardır (3 D).", "Doğru sıra D – Y – D'dir.",
      {"B": "Karıştırılan kavram: zaman bildiren kelime anahtar kelime değildir.", "C": "Ters ilişki: uydu anahtar kelimedir.", "D": "Veri okuma hatası: resimde dört nesne de vardır."}, beceri="anahtar kelime", mantik="K9 D/Y", **V("V09")))
    S.append(Q("Z", ["görselli", "metin", "konu"], "resim", M_GOC + "\n\n<b>Metnin anahtar kelimelerine göre metnin konusu aşağıdakilerden hangisidir?</b>",
      ["Bazı kuşların sonbaharda sıcak ülkelere göç etmesi", "Sonbaharda ağaçların yapraklarının sararması", "Kuşların V biçiminde uçmasının nedenleri", "Emre'nin sahilde kuşları izlemesi"], "A",
      "Konu, anahtar kelimelerin hepsini kapsayan cümledir; yalnızca bir ayrıntıyı anlatan seçenek konu olamaz.", "Anahtar kelimeler göç, göçmen kuş, sonbahar ve sıcak ülkelerdir. Yaprakların sararması, V biçiminde uçuş ve Emre'nin izlemesi konunun ayrıntılarıdır.", "Konu A'dadır.",
      {"B": "Eksik adım: yalnızca mevsimi anlatan ayrıntıdır.", "C": "Eksik adım: göçün bir ayrıntısıdır.", "D": "Karıştırılan kavram: Emre olayı izleyen kişidir."}, beceri="konu çıkarımı", mantik="Tip3c çıkarım", **V("V10")))
    S.append(Q("Z", ["görselli", "metin", "tablo", "hata bulma"], "resim", M_ENJ + "\n\nElif, metindeki bazı kelimelerin anahtar kelime olup olmadığını tabloya işaretledi.\n\n<b>Elif hangi satırda yanlış işaretleme yapmıştır?</b>",
      ["1", "2", "3", "4"], "C",
      "Metinde geçen her kelime anahtar kelime değildir; konuyu taşımayan kelimeler ayrıntıdır.", "Güneş paneli, rüzgâr gülü ve yenilenebilir enerji metnin konusunu taşır. \"Çatı\" ise yalnızca panellerin kurulduğu yeri bildirir; anahtar kelime değildir.", "Yanlış işaretleme 3. satırdadır.",
      {"A": "Doğru görünen yanlış sanma: güneş paneli anahtar kelimedir.", "B": "Doğru görünen yanlış sanma: rüzgâr gülü anahtar kelimedir.", "D": "Doğru görünen yanlış sanma: yenilenebilir enerji anahtar kelimedir."}, beceri="anahtar kelime", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["No", "Kelime", "Metinde geçiyor mu?", "Anahtar kelime mi?"], "satirlar": [["1", "güneş paneli", "Evet", "Evet"], ["2", "rüzgâr gülü", "Evet", "Evet"], ["3", "çatı", "Evet", "Evet"], ["4", "yenilenebilir enerji", "Evet", "Evet"]]}, **V("V11")))
    S.append(Q("O", ["görselli", "metin", "bağlam"], "resim", M_BES + "\n\n<b>Resimde üstü çizili yasak işaretiyle gösterilen yiyecekler, metnin hangi anahtar kelimesiyle ilgilidir?</b>",
      ["abur cubur", "süt", "kahvaltı", "sebze"], "A",
      "Görseldeki işaretler, metindeki anahtar kelimeleri destekler.", "Resimde yasak işaretli cips ve gazlı içecek vardır; metinde bunlar \"abur cubur\" olarak anılır ve vücuda yarar sağlamadığı söylenir.", "İlgili anahtar kelime \"abur cubur\"dur.",
      {"B": "Ters ilişki: süt sağlıklı yiyecektir, yasaklanmamıştır.", "C": "Karıştırılan kavram: kahvaltı öğünün adıdır.", "D": "Ters ilişki: sebze önerilen yiyecektir."}, beceri="görsel–anahtar kelime", mantik="K2 görselden anahtar kelime", **V("V03")))
    S.append(Q("K", ["metin", "olumsuz"], "metin", "\"Lale, ilkbaharda açan soğanlı bir çiçektir. Lale soğanları sonbaharda toprağa dikilir. İstanbul'da her nisan ayında lale festivali yapılır; parklar rengârenk lalelerle süslenir.\"\n\n<b>Aşağıdakilerden hangisi bu metnin anahtar kelimelerinden biri <u>değildir</u>?</b>",
      ["rengârenk", "lale", "soğan", "festival"], "A",
      "Bir şeyin görünüşünü süsleyen nitelik kelimeleri genellikle anahtar kelime değildir.", "Metin laleyi, soğanla yetiştirilmesini ve lale festivalini anlatır. \"Rengârenk\" yalnızca parkların görünüşünü niteler.", "Anahtar kelime olmayan \"rengârenk\"tir.",
      {"B": "Doğru görünen yanlış sanma: lale metnin konusudur.", "C": "Doğru görünen yanlış sanma: soğan, lalenin yetiştirilmesini anlatır.", "D": "Doğru görünen yanlış sanma: festival metnin önemli bilgisidir."}, beceri="anahtar kelime", mantik="K3 olumsuz", baglam=False))
    S.append(Q("O", ["metin", "öncüllü"], "metin", "\"Kapadokya, peri bacalarıyla ünlüdür. Peri bacaları, yumuşak kayaların rüzgâr ve yağmurla yıllarca aşınması sonucunda oluşmuştur; bu aşınma bugün de sürmektedir. Bölgeyi her yıl binlerce turist ziyaret eder; birçoğu sabah erkenden sıcak hava balonuyla peri bacalarını yukarıdan izler.\"\n\nBu metin için şu kelimeler önerilmiştir:\nI. peri bacası\nII. Kapadokya\nIII. sabah\nIV. aşınma\n\n<b>Hangileri metnin anahtar kelimeleridir?</b>",
      ["I ve II", "I, II ve IV", "II, III ve IV", "I, II, III ve IV"], "B",
      "Konuyu ve konunun nasıl oluştuğunu anlatan kelimeler anahtar kelimedir; zaman bildiren kelimeler ayrıntıdır.", "Metin Kapadokya'yı, peri bacalarını ve bunların aşınmayla oluşmasını anlatır. \"Sabah\" yalnızca balonla gezinin zamanını bildirir.", "Anahtar kelimeler I, II ve IV'tür.",
      {"A": "Eksik adım: aşınma, peri bacalarının oluşumunu anlatan anahtar kelimedir.", "C": "Karıştırılan kavram: sabah anahtar kelime değildir; peri bacası eksiktir.", "D": "Karıştırılan kavram: sabah bir ayrıntıdır."}, beceri="anahtar kelime", mantik="K1 öncüllü", sabit_sira=True, baglam=False))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "1. Zeytin ağacı yüzlerce yıl yaşayabilir. Toplanan zeytinler sıkılarak zeytinyağı elde edilir.\n2. Kutup ayıları kalın kürkleri sayesinde buzullardaki dondurucu soğuğa dayanır.\n3. İpek böcekleri dut yaprağıyla beslenip koza örer. Kozadan ipek ipliği elde edilir.\n\nAnahtar kelime grupları:\na) kutup ayısı – kürk – soğuk\nb) ipek böceği – koza – ipek\nc) zeytin – zeytinyağı – ağaç\n\n<b>Metinler ve anahtar kelime grupları nasıl eşleştirilmelidir?</b>",
      ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"], "A",
      "Her metnin anahtar kelimeleri, o metnin konusunu taşıyan kelimelerdir.", "1. metin zeytini (c), 2. metin kutup ayısını (a), 3. metin ipek böceğini (b) anlatır.", "Doğru eşleştirme 1-c, 2-a, 3-b'dir.",
      {"B": "Karıştırılan kavram: 1 ile 2 yer değiştirmiştir.", "C": "Karıştırılan kavram: 2 ile 3 yer değiştirmiştir.", "D": "Karıştırılan kavram: 1 ile 3 yer değiştirmiştir."}, beceri="anahtar kelime", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("Z", ["metin", "uzun şıklı"], "metin", "Bir öğrenci, anahtar kelimeleri \"İpek Yolu, kervansaray, tüccar, konaklama\" olan bir metin yazacaktır.\n\n<b>Bu metnin ilk cümlesi olmaya en uygun cümle aşağıdakilerden hangisidir?</b>",
      ["Eskiden İpek Yolu'nda yolculuk eden tüccarlar, geceyi yol üstündeki kervansaraylarda konaklayarak geçirirdi.", "Ülkemizin dört bir yanında yüzlerce tarihî cami, köprü ve çeşme bulunur.", "Tüccarlar pazarda mallarını yüksek sesle bağırarak satmaya çalışırdı.", "Uzun bir yolculuğa çıkarken yanımıza mutlaka su ve yiyecek almalıyız."], "A",
      "Anahtar kelimeleri verilen metnin cümleleri, bu kelimelerin anlattığı konuyu işlemelidir.", "A cümlesi dört anahtar kelimeyi de (İpek Yolu, tüccar, kervansaray, konaklama) bir arada kullanır. Öbür cümleler başka konuları anlatır ya da yalnız bir kelimeyi içerir.", "En uygun cümle A'dır.",
      {"B": "Doğru ama ilgisiz: tarihî yapılar genel olarak anlatılır, anahtar kelimeler yoktur.", "C": "Eksik adım: yalnızca \"tüccar\" kelimesi vardır.", "D": "Doğru ama ilgisiz: günümüzle ilgili bir öğüttür."}, beceri="anahtar kelimeden metne", mantik="K12 anahtar kelimeden metin", baglam=False))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", M_GD + "\n\n<b>Aşağıdakilerden hangisi resimde görülen ama metnin anahtar kelimelerinden biri <u>olmayan</u> bir kelimedir?</b>",
      ["okul binası", "cam", "kâğıt", "metal"], "A",
      "Görselde yer alan her nesne anahtar kelime değildir; anahtar kelime metnin konusunu taşır.", "Cam, kâğıt ve metal geri dönüşüm kutularındaki atık türleridir. Okul binası yalnızca olayın geçtiği yeri gösterir.", "Anahtar kelime olmayan \"okul binası\"dır.",
      {"B": "Doğru görünen yanlış sanma: cam bir atık türüdür.", "C": "Doğru görünen yanlış sanma: kâğıt bir atık türüdür.", "D": "Doğru görünen yanlış sanma: metal bir atık türüdür."}, beceri="görsel–anahtar kelime", mantik="K3 olumsuz", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "bağlam"], "resim", M_DEP + "\n\n<b>Bu metnin anahtar kelimeleri aşağıdakilerin hangisinde verilmiştir?</b>",
      ["deprem – tatbikat – çök-kapan-tutun – deprem çantası", "zil – sıra – kol – köşe", "öğretmen – sınıf – düdük – el feneri", "okul – ders – teneffüs – zil"], "A",
      "Anahtar kelimeler, metnin konusunu ve öğrettiği temel bilgileri taşır.", "Metin deprem tatbikatını, deprem anında yapılacak \"çök, kapan, tutun\" hareketini ve deprem çantasını anlatır.", "Anahtar kelimeler A'dadır.",
      {"B": "Doğru ama ilgisiz: bunlar hareketin ayrıntılarıdır.", "C": "Eksik adım: düdük ve el feneri çantanın içindekilerdir; konu eksik kalır.", "D": "Doğru ama ilgisiz: ders ve teneffüs metinde geçmez."}, beceri="anahtar kelime", mantik="K2 anahtar kelime seçme", **V("V05")))
    S.append(Q("O", ["grafikli", "metin", "D/Y"], "grafik", SAY1 + "\n\nGrafikle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. \"ve\" yazıda en çok geçen kelimedir.\n2. \"musluk\" kelimesi \"tasarruf\" kelimesinden daha çok geçmiştir.\n3. \"bir\" kelimesi sık geçse de yazının anahtar kelimesi değildir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – Y – D", "D – D – D", "Y – Y – D", "D – D – Y"], "A",
      "Grafik okunurken değerler karşılaştırılır; anahtar kelime kararında kelimenin konuyu taşıyıp taşımadığına bakılır.", "\"ve\" 12 ile en çok geçer (1 D). Musluk 6, tasarruf 7'dir (2 Y). \"bir\" su tasarrufunu anlatmaz (3 D).", "Doğru sıra D – Y – D'dir.",
      {"B": "Veri okuma hatası: musluk tasarruftan az geçmiştir.", "C": "Veri okuma hatası: en çok geçen kelime \"ve\"dir.", "D": "Karıştırılan kavram: sık geçmek tek başına anahtar kelime yapmaz."}, beceri="grafik okuma", mantik="K9 D/Y", **V("G01")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", M_TRA + "\n\nMetinle ilgili şu yargılar ileri sürülmüştür:\nI. Resimdeki trafik ışığı, metnin anahtar kelimelerinden birini gösterir.\nII. \"Defne\" ve \"Can\" metnin anahtar kelimeleridir.\nIII. \"Yaya geçidi\" metnin anahtar kelimelerinden biridir.\n\n<b>Hangi yargılar doğrudur?</b>",
      ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
      "Konuyu taşıyan kavramlar anahtar kelimedir; olaydaki kişilerin adları ayrıntıdır.", "Trafik ışığı metnin anahtar kavramıdır ve resimde vardır (I doğru). Kişi adları anahtar kelime değildir (II yanlış). Yaya geçidi, metinde iki kez geçen ve trafik konusunu taşıyan anahtar kelimedir (III doğru).", "Doğru yargılar I ve III'tür.",
      {"A": "Eksik adım: III de doğrudur.", "C": "Karıştırılan kavram: kişi adları anahtar kelime değildir.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="anahtar kelime", mantik="K1 öncüllü", sabit_sira=True, **V("V07")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", M_BAY + "\n\nDefne, metnin anahtar kelimeleriyle bir kavram haritası yaptı. Ortaya ① kelimesini, çevresine \"el öpmek\", ② ve \"misafir\" kelimelerini yazdı.\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["① bayram · ② bayram şekeri", "① dede · ② bayram şekeri", "① bayram · ② öğleden sonra", "① sabah · ② kardeş"], "A",
      "Kavram haritasının ortasına konu, çevresine konuyu açıklayan anahtar kelimeler yazılır.", "Konu bayramdır; el öpmek, bayram şekeri ve misafir bayram geleneklerini anlatır.", "① bayram, ② bayram şekeri.",
      {"B": "Karıştırılan kavram: dede bir kişidir, konu değildir.", "C": "Karıştırılan kavram: öğleden sonra zaman ayrıntısıdır.", "D": "Doğru ama ilgisiz: ikisi de ayrıntıdır."}, beceri="kavram haritası", mantik="K8 boşluk doldurma", **V("V13")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", M_ARI + "\n\n<b>Metindeki anahtar kelimelerden biri ve metinde açıklanan anlamı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Tozlaşma: bir çiçeğin tozlarının başka bir çiçeğe taşınması", "Tozlaşma: arıların kovanda bal yapması", "Nektar: arıların yaşadığı kovan", "Kovan: çiçeklerin meyve vermesi"], "A",
      "Metinde tanımı yapılan anahtar kelimenin anlamı, tanımı veren cümleden bulunur.", "\"Bir çiçeğin tozlarını başka bir çiçeğe taşırlar. Buna tozlaşma denir.\"", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: bal yapmak tozlaşma değildir.", "C": "Karıştırılan kavram: nektar çiçekten toplanan maddedir.", "D": "Karıştırılan kavram: meyve vermek tozlaşmanın sonucudur, kovan değildir."}, beceri="anahtar kelime anlamı", mantik="K5 çok sütunlu", **V("V08")))
    S.append(Q("Z", ["görselli", "metin", "tablo", "hata bulma"], "resim", M_EKM + "\n\nZeynep, resimdeki her kareye metnin bir anahtar kelimesini yazdı.\n\n<b>Zeynep hangi karede yanlış anahtar kelime yazmıştır?</b>",
      ["1", "2", "3", "4"], "D",
      "Görseldeki her kare, metinde o aşamayı anlatan anahtar kelimeyle eşleşmelidir.", "1. kare hasat, 2. kare un fabrikası, 3. kare fırındır. 4. karede ekmeğin geldiği sofra vardır; traktör 1. karedeki araçtır.", "Yanlış kare 4'tür.",
      {"A": "Doğru görünen yanlış sanma: 1. karede hasat yapılır.", "B": "Doğru görünen yanlış sanma: 2. karede un fabrikası vardır.", "C": "Doğru görünen yanlış sanma: 3. karede fırın vardır."}, beceri="görsel–anahtar kelime", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["Kare", "Zeynep'in yazdığı anahtar kelime"], "satirlar": [["1", "hasat"], ["2", "un fabrikası"], ["3", "fırın"], ["4", "traktör"]]}, **V("V15")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", M_SPO + "\n\nMetni okuyan üç öğrenci şunları söyledi:\nSelin: \"Madalya ve kürsü, resimde de görülen anahtar kelimelerdir.\"\nKerem: \"Can ve Emre metnin anahtar kelimeleridir.\"\nAda: \"Başarı, metnin anahtar kelimelerinden biridir.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Ada", "Yalnız Selin", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Konuyu taşıyan kavramlar anahtar kelimedir; kişi adları ayrıntıdır.", "Kürsü ve madalya resimde de görülür (Selin). Can ve Emre kişi adlarıdır (Kerem yanlış). Metin bir başarıyı anlatır ve öğretmen başarıdan söz eder (Ada).", "Doğru söyleyenler Selin ve Ada'dır.",
      {"B": "Eksik adım: Ada'nın sözü de doğrudur.", "C": "Karıştırılan kavram: kişi adları anahtar kelime değildir.", "D": "Karıştırılan kavram: Kerem'in sözü yanlıştır."}, beceri="anahtar kelime değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V14")))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "1. Güneş tutulmasında Ay, Dünya ile Güneş'in arasına girer ve Güneş'i örter.\n2. Ebru, su üzerine boyalar serpilerek yapılan bir süsleme sanatıdır.\n3. Lokum, şeker ve nişastayla yapılan geleneksel bir Türk tatlısıdır.\n\nAnahtar kelime grupları:\na) ebru – boya – sanat\nb) lokum – tatlı – şeker\nc) güneş tutulması – Ay – Güneş\n\n<b>Metinler ve anahtar kelime grupları nasıl eşleştirilmelidir?</b>",
      ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"], "A",
      "Her metnin anahtar kelimeleri, o metnin konusunu taşıyan kelimelerdir.", "1. metin güneş tutulmasını (c), 2. metin ebruyu (a), 3. metin lokumu (b) anlatır.", "Doğru eşleştirme 1-c, 2-a, 3-b'dir.",
      {"B": "Karıştırılan kavram: 1 ile 2 yer değiştirmiştir.", "C": "Karıştırılan kavram: 2 ile 3 yer değiştirmiştir.", "D": "Karıştırılan kavram: 1 ile 3 yer değiştirmiştir."}, beceri="anahtar kelime", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("Z", ["metin", "uzun şıklı"], "metin", "Okul kütüphanesi için anahtar kelimeleri \"kütüphane, ödünç, kitap, iade\" olan bir duyuru yazılacaktır.\n\n<b>Bu anahtar kelimelere en uygun duyuru aşağıdakilerden hangisidir?</b>",
      ["Kütüphanemizden ödünç aldığınız kitapları iki hafta içinde iade ediniz; iade edilmeyen kitaplar yeni öğrencilere verilemez.", "Kütüphanemiz yeni rafları ve rahat koltuklarıyla sizleri bekliyor; ders aralarında uğramayı unutmayın.", "Okulumuzda kitap okuma yarışması düzenlenecektir; en çok kitap okuyan öğrenciye ödül verilecektir.", "Kitaplarınızı temiz tutunuz; sayfalarını katlamayınız ve üzerine yazı yazmayınız."], "A",
      "Bir metin, verilen anahtar kelimelerin anlattığı konuyu işlemelidir.", "A, kütüphaneden ödünç alınan kitapların iade edilmesini anlatır; dört anahtar kelimeyi de kullanır. Öbür duyurularda ödünç ve iade kavramları yoktur.", "En uygun duyuru A'dır.",
      {"B": "Eksik adım: ödünç ve iade kavramları yoktur.", "C": "Doğru ama ilgisiz: yarışma duyurusudur.", "D": "Eksik adım: kütüphane, ödünç ve iade geçmez."}, beceri="anahtar kelimeden metne", mantik="K12 anahtar kelimeden metin", baglam=False))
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
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_O15", baslik_konu="Anahtar Kelimeler")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
