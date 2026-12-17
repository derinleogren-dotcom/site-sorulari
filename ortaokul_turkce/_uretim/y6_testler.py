"""T.Y.5.6 · Yazılı üretim ve yazılı etkileşiminde tahminlerinden yararlanabilme · Test 01 (20) + Test 02 (20) + Test 03 (10).
Süreç bileşenleri: a) ele alınacak olay/bilgi/durumu ön bilgilerle ilişkilendirme, b) ipuçlarından mantıklı tahmin, c) yazıda tahmine yer verme (belki, galiba, olabilir, -mIş olmalı).
Görseller: gorseller/turkce/5/T.Y.5.6/sahneler_tahmin.py (V13-V24). Kullanım: python3 y6_testler.py [1 2 3]"""
import sys, json, os, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.Y.5.6", "Yazılı üretim ve yazılı etkileşiminde tahminlerinden yararlanabilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · yazıda tahmin"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.Y.5.6/"
GK = "/mnt/project-files/gorseller/turkce/5/T.Y.5.6/"
ETIKETLI = {"V17": None}
TARIF = {
 "V13": "Parkta gök kararmış, iki bulut yağmur yağdırmaya başlamış; sırt çantalı Ali şemsiyesiz yürüyor.",
 "V14": "Mutfak: Elif masanın yanında duruyor; masada yumurtalar, açık bir tarif kitabı, kase ve boş kek kalıbı.",
 "V15": "Evin bir camı çatlamış; camın altında çimenlerde futbol topu; Ali elini göğsüne koymuş, eve bakıyor.",
 "V16": "Salon: masada mumlu pasta, yanında hediye kutusu ve tabaklar; iki yanda balon demetleri.",
 "V17": "Üç resim, okul bahçesi: 1 Can eğilmiş, yerdeki atlama ipine bakıyor; 2 Can el sallıyor, Ece koşarak geliyor, ip yerde; 3 boş, ortasında soru işareti.",
 "V18": "Yazısız kitap kapağı: dağlar, harita rulosu, pusula, koşan bir çocuk ve yanında köpek.",
 "V19": "Pencere önünde saksıda boynu bükülmüş, yaprakları solmuş çiçek; toprağı çatlamış; yanında sulama kabı.",
 "V20": "Salon: açık kapı, dışarıda çamur birikintisi; kapıdan halıya kadar çamurlu pati izleri; halıda patileri çamurlu köpek.",
 "V21": "Karlı park, kar yağıyor: montlu, bereli Kerem'in elinde kartopu; yerde kardan adamın yalnız alt topu; yanında havuç ve atkı.",
 "V22": "Okul bahçesinde basket potası; Ali ile Ece potanın altında kolları havada zıplıyor; ortada top yok.",
 "V23": "Yatak odası: yerde açık bavul; içinde güneş şapkası, mayo ve deniz gözlüğü; yanında plaj topu.",
 "V24": "Parkta ağaç dalında içinde üç yumurta olan kuş yuvası; yuvanın üstünde iki kuş uçuyor; Defne yukarı bakıyor.",
 "G01": "Sütun grafik, hafta içi yağış olasılığı (%): Pazartesi 70, Salı 20, Çarşamba 90, Perşembe 10, Cuma 40.",
 "G02": "Sütun grafik, \"Topsuz Basketbol Oyunu\" başlığından yapılan tahminler (30 öğrenci): hayalî bir topla oynanır 12, top kaybolmuştur 8, oyun iptal edilmiştir 6, top yerine balon kullanılır 4.",
}

def _bar(ad, e, d, baslik, ymax, renk, ylab):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=renk, edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel(ylab); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False); plt.xticks(fontsize=10)
    fig.tight_layout(); fig.savefig(GK + f"T5_Y6_{ad}.png", facecolor="white"); plt.close(fig)

def grafikler():
    _bar("G01", ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"], [70, 20, 90, 10, 40], "Hafta içi yağış olasılığı", 100, ["#4A7FC1"] * 5, "Yağış olasılığı (%)")
    _bar("G02", ["Hayalî bir\ntopla oynanır", "Top\nkaybolmuştur", "Oyun iptal\nedilmiştir", "Top yerine\nbalon kullanılır"], [12, 8, 6, 4], "Başlıktan yapılan tahminler", 14, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8"], "Öğrenci sayısı")
grafikler()

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.Y.5.6", v, TARIF[v])
        if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.Y.5.6", v, SET, etiket=(v in ETIKETLI), adlar=ETIKETLI.get(v)), "cizim": c}
    return SET, V

D13 = "Ali, okuldan eve dönerken parkın içinden geçiyor. Resim, Ali'nin o anki durumunu göstermektedir."
D14 = "Elif'in annesi mutfağa girdiğinde resimdeki manzarayla karşılaştı."
D15 = "Selin, sokaktan geçerken resimdeki durumu gördü ve bu durumu anlatan bir yazı yazmaya karar verdi."
D16 = "Kaan akşam eve geldiğinde salonda resimdeki hazırlıkları gördü."
D17 = "Resimlerde okul bahçesinde yaşanan bir olay anlatılmaktadır. Son resim boş bırakılmıştır."
D18 = "Zeynep, kütüphanede kapağı resimdeki gibi olan bir kitap buldu. Kitabın adı kapakta görünmüyor. Zeynep kitabı okumadan önce kitap hakkında tahminlerini yazacak."
D19 = "Kerem, tatilden döndüğünde pencerenin önündeki çiçeği resimdeki gibi buldu."
D20 = "Defne, eve geldiğinde salonu resimdeki gibi buldu."
D21 = "Kerem karlı bir günde parka çıktı. Resim, Kerem'in parktaki durumunu göstermektedir."
D22 = "Türkçe ders kitabındaki \"Topsuz Basketbol Oyunu\" metninin yanında bu resim yer almaktadır. Resimde Ali ile Ece görülmektedir. Öğrenciler metni okumadan önce resme bakarak tahminde bulunacaktır."
D23 = "Ece, ağabeyinin odasında yerde duran bavulu resimdeki gibi gördü."
D24 = "Defne, parkta yürürken başını kaldırdı ve ağacın dalında resimdeki yuvayı gördü."
G1 = "Okulun gezi kulübü hafta içinde bir gün parkta piknik yapacak. Kulüp başkanı, hava durumu sitesindeki yağış olasılıklarını grafiğe aktardı."
G2 = "Türkçe öğretmeni, 5-B sınıfındaki 30 öğrenciden \"Topsuz Basketbol Oyunu\" metnini okumadan önce, yalnızca başlığa bakarak metin hakkında bir tahminde bulunmalarını istedi. Her öğrenci bir tahmin seçti. Sonuçlar grafikte verilmiştir."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D13 + "\n\n<b>Resimdeki ipuçlarına göre aşağıdaki tahminlerden hangisi en mantıklıdır?</b>",
      ["Ali eve varmadan yağmurda ıslanabilir.", "Ali parkta güneşlenmeye karar verebilir.", "Ali'nin çantasında dondurma vardır.", "Ali parkta kardan adam yapacaktır."], "A",
      "Mantıklı tahmin, resimdeki ipuçlarıyla ön bilgilerin ilişkilendirilmesiyle yapılır.", "Gök kararmış, bulutlardan yağmur damlaları düşüyor ve Ali'nin şemsiyesi yok. Yağmurda şemsiyesiz kalanın ıslandığını biliriz.", "En mantıklı tahmin A'dır.",
      {"B": "Ters ilişki: hava kapalıdır, güneş yoktur.", "C": "Doğru ama ilgisiz: resimde buna ait bir ipucu yoktur.", "D": "Veri okuma hatası: yerde kar yoktur."}, beceri="ipucundan tahmin", mantik="K2 tahmin belirleme", **V("V13")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D13 + "\n\nAli'nin günlüğünden: \"Gökyüzü birden karardı, bulutlardan damlalar düşmeye başladı. Yanımda şemsiyem yoktu. ________ eve sırılsıklam varacaktım.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilirse cümle bir tahmin bildirir?</b>",
      ["Galiba", "Dün", "Hiçbir zaman", "Geçen yıl"], "A",
      "Yazıda tahmin bildirmek için \"galiba, belki, sanırım, olasılıkla\" gibi ifadeler kullanılır.", "Ali o anda eve henüz varmamıştır; ıslanıp ıslanmayacağını kesin bilemez. \"Galiba\" tahmin bildirir.", "Doğru cevap \"Galiba\"dır.",
      {"B": "Karıştırılan kavram: geçmiş zamanı bildirir, tahmin bildirmez.", "C": "Ters ilişki: cümlenin anlamını bozar.", "D": "Karıştırılan kavram: zaman bildirir, tahmin bildirmez."}, beceri="tahmin ifadeleri", mantik="K8 boşluk doldurma", **V("V13")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D14 + "\n\n<b>Elif'in annesi resme bakarak aşağıdakilerden hangisini tahmin edebilir?</b>",
      ["Elif kek yapmaya hazırlanıyor olabilir.", "Elif bahçeyi sulamaya gidiyor olabilir.", "Elif odasını topluyor olabilir.", "Elif okula gitmek üzere olabilir."], "A",
      "Bir durumu tahmin ederken ipuçları ön bilgilerle ilişkilendirilir.", "Masada yumurtalar, kase, açık bir tarif kitabı ve boş kek kalıbı vardır; bunlar kek yapımında kullanılır.", "Tahmin A'dır.",
      {"B": "Doğru ama ilgisiz: resimde bahçeye ait ipucu yoktur.", "C": "Doğru ama ilgisiz: Elif mutfaktadır.", "D": "Doğru ama ilgisiz: okul çantası ya da üniforma ipucu yoktur."}, beceri="ipucundan tahmin", mantik="K2 tahmin belirleme", **V("V14")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D14 + "\n\nAnnesi \"Elif kek yapacak olmalı.\" diye düşündü. Bu tahmini destekleyen ipuçları olarak şunlar gösterilmiştir:\nI. Masadaki yumurtalar ve boş kek kalıbı\nII. Masadaki açık tarif kitabı\nIII. Mutfaktaki buzdolabının renginin açık mavi olması\n\n<b>Hangileri tahmini destekler?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Tahmini destekleyen ipucu, tahmin edilen olayla doğrudan ilgili olmalıdır.", "Yumurtalar, kek kalıbı (I) ve tarif kitabı (II) kek yapımıyla ilgilidir. Buzdolabının rengi kek yapılacağı hakkında bir şey söylemez (III).", "Destekleyenler I ve II'dir.",
      {"A": "Eksik adım: tarif kitabı da tahmini destekler.", "C": "Doğru ama ilgisiz: buzdolabının rengi ipucu değildir.", "D": "Doğru ama ilgisiz: III tahminle ilgisizdir."}, beceri="ipucu değerlendirme", mantik="K1 öncüllü", sabit_sira=True, **V("V14")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D15 + "\n\n<b>Selin yazısında olmuş olan olayı tahmin ederek anlatmak istiyor. Aşağıdakilerden hangisi resme en uygun tahmin cümlesidir?</b>",
      ["Ali'nin topu cama çarpıp camı çatlatmış olmalı.", "Camı şiddetli bir rüzgâr kırmış olmalı.", "Ev sahibi camı kendisi kırmış olmalı.", "Cam, evin yapıldığı günden beri kırık olmalı."], "A",
      "\"-mış olmalı\" yapısı, ipuçlarından hareketle olmuş bir olay hakkında tahmin bildirir.", "Çatlak camın hemen altında bir futbol topu vardır, Ali de elini göğsüne koymuş, eve bakmaktadır.", "En uygun tahmin A'dır.",
      {"B": "Veri okuma hatası: resimde rüzgâr ipucu yoktur, top vardır.", "C": "Doğru ama ilgisiz: ev sahibine ait bir ipucu yoktur.", "D": "Doğru ama ilgisiz: topun camın altında olması bununla açıklanmaz."}, beceri="olmuş olanı tahmin", mantik="Tip3c çıkarım", **V("V15")))
    S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", D15 + "\n\n<b>Selin'in yazısındaki cümlelerden hangisi resimdeki ipuçlarına dayanan bir tahmin <u>değildir</u>?</b>",
      ["Ali bu sabah kahvaltıda peynir yemiş olmalı.", "Ali, topunu almak için evin kapısını çalabilir.", "Ali, ev sahibinden özür dilemeyi düşünüyor olabilir.", "Top cama çarptıktan sonra çimlere düşmüş olmalı."], "A",
      "Yazıdaki tahminler ipuçlarına dayanmalıdır; ipucu olmadan söylenen tahmin mantıklı değildir.", "B, C ve D topla, çatlak camla ve Ali'nin eve bakan duruşuyla ilgilidir. Resimde Ali'nin kahvaltısına ait hiçbir ipucu yoktur.", "İpucuna dayanmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: top bahçede kalmıştır.", "C": "Doğru görünen yanlış sanma: Ali'nin elini göğsüne koyup eve bakması buna dayanak olur.", "D": "Doğru görünen yanlış sanma: top camın altında, çimlerdedir."}, beceri="ipucu değerlendirme", mantik="K3 olumsuz", **V("V15")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D16 + "\n\n<b>Kaan'ın yapabileceği tahmin ve bu tahminin ipucu aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Tahmin: bir doğum günü kutlanacak · İpucu: mumlu pasta ve hediye kutusu", "Tahmin: bir doğum günü kutlanacak · İpucu: duvardaki kitaplık", "Tahmin: evde boya yapılacak · İpucu: balon demetleri", "Tahmin: misafirler gitmiş · İpucu: pencerenin perdesi"], "A",
      "Tahmin, onu destekleyen ipucuyla birlikte yazılırsa okura daha inandırıcı gelir.", "Mumlu pasta, hediye kutusu ve balonlar doğum günü kutlamalarında bulunur.", "Doğru eşleşme A'dadır.",
      {"B": "Doğru ama ilgisiz: kitaplık tahmini desteklemez.", "C": "Ters ilişki: balonlar kutlama ipucudur.", "D": "Doğru ama ilgisiz: perde bir ipucu değildir."}, beceri="tahmin–ipucu", mantik="K5 çok sütunlu", **V("V16")))
    S.append(Q("O", ["görselli", "metin", "devam ettirme"], "resim", D17 + "\n\n<b>3. resimde olabilecek olay için en mantıklı tahmin aşağıdakilerden hangisidir?</b>",
      ["Can ile Ece buldukları iple ip atlayacak.", "Can ile Ece ipi çöpe atıp sınıfa dönecek.", "Ece, Can'a kızıp oradan uzaklaşacak.", "Can ipi alıp eve götürecek ve saklayacak."], "A",
      "Öykünün devamı tahmin edilirken önceki resimlerdeki olayların akışı dikkate alınır.", "Can bir atlama ipi bulmuş (1), arkadaşını el sallayarak çağırmış ve Ece koşarak gelmiştir (2). Bu akış birlikte oynayacaklarını düşündürür.", "En mantıklı tahmin A'dır.",
      {"B": "Ters ilişki: Ece'nin koşarak gelmesi oyuna katılacağını gösterir.", "C": "Ters ilişki: kızgınlık ipucu yoktur.", "D": "Ters ilişki: Can arkadaşını çağırmıştır."}, beceri="devamını tahmin", mantik="K14 devam ettirme", **V("V17")))
    S.append(Q("K", ["görselli", "metin", "başlık"], "resim", D18 + "\n\n<b>Kapaktaki ipuçlarına göre kitabın adı aşağıdakilerden hangisi olabilir?</b>",
      ["Kayıp Haritanın Peşinde", "Annemin Mutfağından Tarifler", "Denizin Altındaki Şehir", "Uzaya Yolculuk"], "A",
      "Kitap kapağındaki resimler, kitabın konusu ve adı hakkında tahmin yapmayı sağlar.", "Kapakta harita, pusula, dağlar ve bir köpekle koşan çocuk vardır; bunlar bir arama ya da macera yolculuğunu düşündürür.", "En uygun ad A'dır.",
      {"B": "Doğru ama ilgisiz: kapakta mutfak ipucu yoktur.", "C": "Veri okuma hatası: kapakta deniz yoktur.", "D": "Veri okuma hatası: kapakta uzay yoktur."}, beceri="kapaktan tahmin", mantik="K11 başlık bulma", **V("V18")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", D18 + "\n\nÜç arkadaşı Zeynep'e şunları söyledi:\nSelin: \"Kitapta bir hazineyi ya da bir yeri arama macerası anlatılıyor olabilir.\"\nKerem: \"Kahramanın yolculukta bir köpeği olabilir.\"\nEce: \"Bu kitap kesinlikle yemek tarifleri anlatıyor.\"\n\n<b>Hangi öğrencilerin söyledikleri kapaktaki ipuçlarına dayanan mantıklı tahminlerdir?</b>",
      ["Yalnız Selin", "Kerem ve Ece", "Selin, Kerem ve Ece", "Selin ve Kerem"], "D",
      "Mantıklı tahmin ipuçlarına dayanır ve kesinlik bildirmez.", "Harita ve pusula arama macerasını (Selin), çocuğun yanındaki köpek köpekli bir yolculuğu düşündürür (Kerem). Kapakta yemekle ilgili ipucu yoktur, \"kesinlikle\" de tahmin bildirmez (Ece).", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"A": "Eksik adım: Kerem'in tahmini de mantıklıdır.", "B": "Karıştırılan kavram: Ece'nin sözü ipucuna dayanmaz.", "C": "Karıştırılan kavram: Ece'nin sözü yanlıştır."}, beceri="tahmin değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V18")))
    S.append(Q("K", ["görselli", "metin", "D/Y"], "resim", D19 + "\n\nKerem'in çiçekle ilgili düşünceleri doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Çiçek uzun süre susuz kalmış olabilir.\n2. Resme bakarak çiçeğin az önce sulandığı söylenebilir.\n3. Toprağın çatlaması, çiçeğin susuz kaldığı tahminini destekler.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - D - Y", "Y - Y - D", "D - Y - D", "D - D - D"], "C",
      "Tahmin, resimdeki ipuçlarıyla uyumlu olmalıdır.", "Solmuş yapraklar ve çatlamış toprak susuz kalmayı düşündürür (1 D, 3 D). Az önce sulanan çiçeğin toprağı çatlamaz (2 Y).", "Doğru sıra D - Y - D'dir.",
      {"A": "Ters ilişki: 2 yanlış, 3 doğrudur.", "B": "Ters ilişki: 1 doğrudur.", "D": "Ters ilişki: 2 yanlıştır."}, beceri="ipucu değerlendirme", mantik="K9 D/Y", sabit_sira=True, **V("V19")))
    S.append(Q("Z", ["görselli", "metin", "hata bulma"], "resim", D20 + "\n\nDefne'nin yazdıkları:\n(1) Kapı açık kalmış olmalı. (2) Dışarıdaki çamur birikintisi, yağmur yağdığını gösteriyor olabilir. (3) Pati izleri, köpeğin dışarıdan içeri girdiğini düşündürüyor. (4) Köpek galiba bütün gün halının üstünde uyumuş.\n\n<b>Numaralı cümlelerden hangisi resimdeki ipuçlarıyla çelişen bir tahmindir?</b>",
      ["1", "2", "3", "4"], "D",
      "Yazıdaki tahminler ipuçlarıyla çelişmemelidir.", "Açık kapı (1), çamur birikintisi (2) ve kapıdan halıya uzanan izler (3) tahminleri destekler. Köpeğin patileri çamurludur ve izler dışarıdan gelir; bütün gün halıda uyumuş olamaz (4).", "Çelişen tahmin 4. cümledir.",
      {"A": "Doğru görünen yanlış sanma: kapı açıktır.", "B": "Doğru görünen yanlış sanma: çamur birikintisi yağmuru düşündürür.", "C": "Doğru görünen yanlış sanma: izler kapıdan içeri doğrudur."}, beceri="tahmin değerlendirme", mantik="K10 hata bulma", sabit_sira=True, **V("V20")))
    S.append(Q("O", ["görselli", "metin", "sıralama"], "resim", D20 + "\n\nDefne, olanları tahmin ederek sıraya koydu:\nI. Köpek çamurlu patileriyle halıya kadar yürüdü.\nII. Köpek dışarıdaki çamur birikintisine bastı.\nIII. Köpek açık kapıdan içeri girdi.\n\n<b>Olaylar büyük olasılıkla hangi sırayla gerçekleşmiştir?</b>",
      ["II - III - I", "III - II - I", "I - II - III", "II - I - III"], "A",
      "Olmuş olayları tahmin ederken ipuçları mantıklı bir sıraya konur.", "Patiler önce dışarıda çamurlanmış (II), köpek kapıdan girmiş (III), izler bırakarak halıya kadar yürümüştür (I).", "Doğru sıra II - III - I'dir.",
      {"B": "Ters ilişki: içeride çamur yoktur; patiler dışarıda çamurlanmıştır.", "C": "Ters ilişki: halıya varış en son olaydır.", "D": "Ters ilişki: köpek içeri girmeden halıya yürüyemez."}, beceri="olay sırası tahmini", mantik="K7 sıralama", **V("V20")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D21 + "\n\nKerem'in yazısından: \"Kardan adamın alt topunu bitirdim. Yerde havuç ve atkı beni bekliyor. ________ kardan adamımı tamamlayacağım.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilirse cümle bir tahmin bildirir?</b>",
      ["Büyük olasılıkla birazdan", "Geçen kış", "Dün akşam", "Hiçbir zaman"], "A",
      "\"Büyük olasılıkla, belki, galiba\" gibi ifadeler yazıda tahmin bildirir.", "Kerem kardan adamı henüz tamamlamamıştır; havuç ve atkı yerde beklemektedir. \"Büyük olasılıkla birazdan\" gelecekle ilgili bir tahmin bildirir.", "Doğru cevap A'dır.",
      {"B": "Karıştırılan kavram: geçmiş zaman bildirir.", "C": "Karıştırılan kavram: geçmiş zaman bildirir.", "D": "Ters ilişki: cümlenin anlamını bozar."}, beceri="tahmin ifadeleri", mantik="K8 boşluk doldurma", **V("V21")))
    S.append(Q("Z", ["görselli", "metin", "düzeltme"], "resim", D22 + "\n\nEce resme bakarak şu tahmini yazdı: \"Top olmadığı için çocuklar oyunu bırakıp üzgün üzgün evlerine gidecek.\"\n\n<b>Ece'nin tahmini resimdeki ipuçlarına uygun olacak biçimde nasıl düzeltilmelidir?</b>",
      ["Çocuklar top varmış gibi yaparak hayalî bir topla basketbol oynuyor olabilir.", "Çocuklar top olmadığı için kavga ediyor olabilir.", "Çocuklar potayı söküp götürmeye çalışıyor olabilir.", "Çocuklar ellerindeki topu potaya atmış olmalı."], "A",
      "Tahmin, resimdeki ipuçlarıyla ve metnin başlığıyla uyumlu olmalıdır.", "Çocuklar potanın altında sevinçle, kolları havada zıplıyor; ortada top yok. Başlık da \"Topsuz Basketbol\"dur.", "Doğru düzeltme A'dır.",
      {"B": "Veri okuma hatası: çocuklar neşelidir.", "C": "Doğru ama ilgisiz: buna ait bir ipucu yoktur.", "D": "Veri okuma hatası: resimde top yoktur."}, beceri="tahmini düzeltme", mantik="Tip3d düzeltme", **V("V22")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D23 + " Ece, bu hafta gördüğü başka durumları da hatırladı.\n\nİpuçları:\na) Bavuldaki güneş şapkası ve deniz gözlüğü\nb) Ağaç dalındaki yumurtalı yuva\nc) Kararmış gök ve yağmur bulutları\nd) Mumlu pasta ve hediye kutusu\nTahminler:\n1. Birkaç gün sonra yavru kuşlar çıkacak.\n2. Deniz kenarına tatile gidilecek.\n3. Bir doğum günü kutlanacak.\n4. Birazdan yağmur yağacak.\n\n<b>İpuçları tahminlerle nasıl eşleştirilmelidir?</b>",
      ["a-2, b-1, c-4, d-3", "a-3, b-1, c-4, d-2", "a-2, b-4, c-1, d-3", "a-1, b-2, c-4, d-3"], "A",
      "Her tahmin, kendisini en iyi destekleyen ipucuyla ilişkilendirilir.", "Şapka ve deniz gözlüğü deniz tatilini (a-2), yumurtalı yuva yavruları (b-1), kara bulutlar yağmuru (c-4), mumlu pasta doğum gününü (d-3) düşündürür.", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: tatil ile doğum günü yer değiştirmiştir.", "C": "Karıştırılan kavram: yuva ile bulut yer değiştirmiştir.", "D": "Karıştırılan kavram: bavul ile yuva yer değiştirmiştir."}, beceri="ipucu–tahmin", mantik="K6 eşleştirme", **V("V23")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre yağmur yağma olasılığı en yüksek gün hangisidir?</b>",
      ["Çarşamba", "Pazartesi", "Cuma", "Perşembe"], "A",
      "Grafikte en yüksek sütun en büyük değeri gösterir.", "Çarşamba %90 ile en yüksektir; pazartesi %70, cuma %40, perşembe %10'dur.", "Doğru cevap çarşambadır.",
      {"B": "Veri okuma hatası: pazartesi %70'tir.", "C": "Veri okuma hatası: cuma %40'tır.", "D": "Ters ilişki: perşembe en düşük olandır."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("Z", ["grafikli", "metin", "karar", "uzun şıklı"], "grafik", G1 + "\n\n<b>Kulüp başkanının pikniğin yapılacağı günü duyuran yazısına aşağıdakilerden hangisini yazması en uygundur?</b>",
      ["Perşembe günü yağış olasılığı en düşük olduğu için piknik perşembe yapılacak; yine de hava değişebileceği için yanınıza yağmurluk alabilirsiniz.", "Çarşamba günü kesinlikle hiç yağmur yağmayacağı için piknik çarşamba yapılacak.", "Pazartesi günü yağış olasılığı yüksek olduğu için piknik pazartesi yapılacak.", "Hava durumu hiçbir zaman doğru tahmin edilemediği için piknik gününü kura ile seçeceğiz."], "A",
      "Tahmine dayalı kararlar yazılırken veri gerekçe olarak gösterilir; tahmin kesin bilgi gibi sunulmaz.", "En düşük yağış olasılığı perşembedir (%10). A hem veriyi gerekçe gösterir hem de tahminin değişebileceğini belirtir.", "En uygun yazı A'dır.",
      {"B": "Veri okuma hatası: çarşamba %90 ile en yağışlı gündür; tahmin kesin bilgi gibi sunulmuştur.", "C": "Ters ilişki: yüksek yağış olasılığı pikniğe uygun değildir.", "D": "Doğru ama ilgisiz: veriler kullanılmamıştır."}, beceri="tahmine dayalı karar", mantik="Tip3k karar", **V("G01")))
    S.append(Q("O", ["görselli", "metin", "ön bilgi"], "resim", D24 + "\n\nDefne yazısında \"Birkaç hafta sonra bu yuvadan yavru kuşların sesleri gelebilir.\" diye bir tahmine yer verdi.\n\n<b>Defne bu tahmini yaparken en çok hangi ön bilgisinden yararlanmıştır?</b>",
      ["Kuşların yumurtadan çıktığını ve yavruların yuvada büyüdüğünü bilmesinden", "Ağaçların sonbaharda yapraklarını döktüğünü bilmesinden", "Parkta banklar ve çöp kutuları bulunduğunu bilmesinden", "Kuşların kışın sıcak ülkelere göç ettiğini bilmesinden"], "A",
      "Tahmin yaparken gözlenen durum, konuyla ilgili ön bilgilerle ilişkilendirilir.", "Defne yuvadaki yumurtaları görmüştür; yumurtalardan yavru çıkacağını önceden bildiği için yavru seslerini tahmin etmiştir.", "Yararlanılan ön bilgi A'dır.",
      {"B": "Doğru ama ilgisiz: yavru kuşlarla ilgili değildir.", "C": "Doğru ama ilgisiz: yuvayla ilgili değildir.", "D": "Doğru ama ilgisiz: tahmin göçle ilgili değildir."}, beceri="ön bilgiyle ilişkilendirme", mantik="K15 ön bilgi ilişkilendirme", **V("V24")))
    S.append(Q("Z", ["metin", "sınıflandırma"], "metin", "Kaan'ın \"Oyun Durdu!\" metnini dinlemeden önce yazdıkları:\n(I) Metnin adı \"Oyun Durdu!\".\n(II) Belki oyunu yağmur durdurmuştur.\n(III) Ben de sokakta saklambaç oynamayı çok severim.\n(IV) Galiba çocuklardan biri düşüp yaralanmıştır.\n\n<b>Kaan'ın numaralı cümlelerinden hangileri tahmin bildirmektedir?</b>",
      ["I ve III", "II ve IV", "I ve IV", "II ve III"], "B",
      "Tahmin cümleleri kesin olmayan, olasılık bildiren cümlelerdir; \"belki, galiba\" gibi ifadeler içerir.", "I bir bilgidir, III Kaan'ın deneyimidir. II (\"Belki\") ve IV (\"Galiba\") olasılık bildirir.", "Tahmin bildirenler II ve IV'tür.",
      {"A": "Karıştırılan kavram: I bilgi, III deneyim bildirir.", "C": "Karıştırılan kavram: I bir bilgidir.", "D": "Karıştırılan kavram: III bir deneyimdir."}, beceri="tahmin–bilgi ayırma", mantik="K12 sınıflandırma", sabit_sira=True, baglam=False))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D13 + "\n\n<b>Ali'nin durumu için yapılabilecek tahmin ve bu tahminin ipucu aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Tahmin: Ali ıslanabilir · İpucu: yağmur bulutları ve şemsiyesinin olmaması", "Tahmin: Ali ıslanabilir · İpucu: parktaki bank", "Tahmin: Ali üşüyüp mont giyecek · İpucu: yerdeki kar", "Tahmin: Ali parkta top oynayacak · İpucu: sırtındaki çanta"], "A",
      "Bir tahmin, onu destekleyen ipucuyla birlikte yazılır.", "Bulutlardan yağmur damlaları düşmektedir ve Ali'nin şemsiyesi yoktur.", "Doğru eşleşme A'dadır.",
      {"B": "Doğru ama ilgisiz: bank ıslanmanın ipucu değildir.", "C": "Veri okuma hatası: yerde kar yoktur.", "D": "Doğru ama ilgisiz: çanta top oynamanın ipucu değildir."}, beceri="tahmin–ipucu", mantik="K5 çok sütunlu", **V("V13")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D13 + "\n\n<b>Ali'nin durumunu anlatan aşağıdaki cümlelerden hangisi bir tahmin <u>değildir</u>?</b>",
      ["Ali'nin sırtında bir okul çantası var.", "Ali galiba eve koşarak gidecek.", "Annesi belki Ali'ye şemsiye getirir.", "Yağmur birazdan şiddetlenebilir."], "A",
      "Resimde açıkça görülen durumu anlatan cümleler bilgi bildirir; olasılık bildiren cümleler tahmindir.", "Çanta resimde açıkça görülür; bu bir bilgidir. Diğer cümleler \"galiba, belki, -abilir\" ile olasılık bildirir.", "Tahmin olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: \"galiba\" tahmin bildirir.", "C": "Doğru görünen yanlış sanma: \"belki\" tahmin bildirir.", "D": "Doğru görünen yanlış sanma: \"-abilir\" olasılık bildirir."}, beceri="tahmin–bilgi ayırma", mantik="K3 olumsuz", **V("V13")))
    S.append(Q("Z", ["görselli", "metin", "düzeltme"], "resim", D14 + "\n\nAnnesi günlüğüne şöyle yazdı: \"Elif kesinlikle çikolatalı bir pasta yapacak ve onu yarın kardeşine hediye edecek.\"\n\n<b>Bu cümle resimdeki ipuçlarına uygun bir tahmin olacak biçimde nasıl düzeltilmelidir?</b>",
      ["Masadaki malzemelere bakılırsa Elif kek yapmaya hazırlanıyor olabilir.", "Elif kesinlikle kek yapacak ve onu okula götürecek.", "Elif galiba mutfağı temizleyip odasına gidecek.", "Elif'in kardeşi yarın doğum gününü kutlayacak."], "A",
      "Tahmin ipuçlarına dayanmalı ve kesinlik bildirmemelidir.", "Resimde kek yapımına ait ipuçları vardır ama pastanın çeşidi ve kime verileceği görünmez. A ipucunu gösterir, \"olabilir\" ile tahmin bildirir.", "Doğru düzeltme A'dır.",
      {"B": "Ters ilişki: \"kesinlikle\" tahmin bildirmez; okul ipucu da yoktur.", "C": "Doğru ama ilgisiz: temizlik ipucu yoktur.", "D": "Doğru ama ilgisiz: resimde buna ait ipucu yoktur."}, beceri="tahmini düzeltme", mantik="Tip3d düzeltme", **V("V14")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D15 + "\n\nSelin'in yazısından: \"Camın hemen altında bir top duruyor. Ali de elini göğsüne koymuş, eve bakıyor. Ali'nin topu camı ________.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
      ["kırmış olmalı", "kıracak", "kırmayacak", "kırsın"], "A",
      "\"-mış olmalı\" yapısı, ipuçlarından hareketle olmuş bir olay hakkında tahmin bildirir.", "Cam zaten çatlamıştır; Selin olmuş bir olayı ipuçlarından tahmin etmektedir.", "Doğru cevap \"kırmış olmalı\"dır.",
      {"B": "Ters ilişki: olay henüz olmamış gibi anlatılır.", "C": "Ters ilişki: cam çatlamıştır.", "D": "Karıştırılan kavram: istek bildirir, tahmin bildirmez."}, beceri="tahmin ifadeleri", mantik="K8 boşluk doldurma", **V("V15")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", D15 + "\n\nÜç öğrenci Ali'nin bundan sonra ne yapacağını tahmin etti:\nSelin: \"Ali ev sahibine durumu anlatıp özür dileyebilir.\"\nKerem: \"Ali topunu almak için önce izin isteyebilir.\"\nEce: \"Ali'nin bu evde yaşadığı kesindir.\"\n\n<b>Hangi öğrencilerin söyledikleri ipuçlarına dayanan tahminlerdir?</b>",
      ["Yalnız Selin", "Kerem ve Ece", "Selin ve Kerem", "Selin, Kerem ve Ece"], "C",
      "Tahmin ipuçlarına dayanır ve kesinlik bildirmez.", "Çatlak cam ve Ali'nin elini göğsüne koyup eve bakması özür dilemeyi (Selin), bahçedeki top izin istemeyi (Kerem) düşündürür. Ali'nin evde yaşadığına dair ipucu yoktur ve \"kesindir\" tahmin bildirmez (Ece).", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"A": "Eksik adım: Kerem'in tahmini de ipucuna dayanır.", "B": "Karıştırılan kavram: Ece'nin sözü tahmin değildir.", "D": "Karıştırılan kavram: Ece'nin sözü yanlıştır."}, beceri="tahmin değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V15")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D16 + "\n\n<b>Kaan resimdeki hazırlıklara bakarak aşağıdakilerden hangisini tahmin edebilir?</b>",
      ["Evde bir doğum günü kutlanacak.", "Ev taşınmaya hazırlanıyor.", "Salonun duvarları boyanacak.", "Ailesi uzun bir yolculuğa çıkacak."], "A",
      "Tahminler ipuçlarıyla ön bilgiler ilişkilendirilerek yapılır.", "Mumlu pasta, hediye kutusu ve balonlar doğum günü kutlamalarında bulunur.", "Tahmin A'dır.",
      {"B": "Doğru ama ilgisiz: koli ya da eşya toplama ipucu yoktur.", "C": "Doğru ama ilgisiz: boya ipucu yoktur.", "D": "Doğru ama ilgisiz: bavul ipucu yoktur."}, beceri="ipucundan tahmin", mantik="K2 tahmin belirleme", **V("V16")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D16 + "\n\nKaan'ın tahminiyle ilgili şu yargılar ileri sürülmüştür:\nI. Pastanın üstündeki mumlar doğum günü tahminini destekler.\nII. Balon demetleri bir kutlama yapılacağı tahminini güçlendirir.\nIII. Kutlamanın kimin için yapılacağı resimden kesin olarak anlaşılır.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "İpuçları bir tahmini destekler ama tahmin edilen her ayrıntıyı kesinleştirmez.", "Mumlar (I) ve balonlar (II) kutlama tahminini destekler. Resimde kutlamanın kimin için yapılacağına ait bir ipucu yoktur (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlış, I doğrudur.", "D": "Ters ilişki: III yanlıştır."}, beceri="ipucu değerlendirme", mantik="K1 öncüllü", sabit_sira=True, **V("V16")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D17 + "\n\n<b>2. resimdeki hangi ipucu, 3. resimde çocukların birlikte oynayacağı tahminini en çok destekler?</b>",
      ["Can'ın el sallaması ve Ece'nin koşarak gelmesi", "Okul binasının çok pencereli olması", "Bahçede bayrak direğinin bulunması", "Zeminin gri renkte olması"], "A",
      "Tahmini destekleyen ipucu, tahmin edilen olayla doğrudan ilgili olmalıdır.", "Can arkadaşını çağırmaktadır, Ece de koşarak gelmektedir; bu, birlikte oyun oynayacaklarını düşündürür.", "En güçlü ipucu A'dır.",
      {"B": "Doğru ama ilgisiz: bina oyunla ilgili değildir.", "C": "Doğru ama ilgisiz: bayrak direği oyunla ilgili değildir.", "D": "Doğru ama ilgisiz: zeminin rengi ipucu değildir."}, beceri="ipucu değerlendirme", mantik="Tip3c çıkarım", **V("V17")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D19 + "\n\n<b>Kerem çiçeğin durumu hakkında aşağıdakilerden hangisini tahmin edebilir?</b>",
      ["Çiçek uzun süre susuz kalmış olmalı.", "Çiçek bu sabah sulanmış olmalı.", "Çiçek yeni dikilmiş olmalı.", "Çiçeğe fazla su verilmiş olmalı."], "A",
      "Olmuş olanı tahmin ederken ipuçları ön bilgilerle ilişkilendirilir.", "Yapraklar solmuş, toprak çatlamıştır; Kerem de tatilden yeni dönmüştür. Susuz kalan bitkilerin solduğunu biliriz.", "Tahmin A'dır.",
      {"B": "Ters ilişki: yeni sulanan toprak çatlamaz.", "C": "Doğru ama ilgisiz: yeni dikilmeye ait ipucu yoktur.", "D": "Ters ilişki: toprak kurumuştur."}, beceri="olmuş olanı tahmin", mantik="K2 tahmin belirleme", **V("V19")))
    S.append(Q("Z", ["görselli", "tablo", "hata bulma"], "tablo", D18 + "\n\nZeynep tahminlerini ve ipuçlarını tabloya yazdı.\n\n<b>Zeynep hangi satırda kapakta bulunmayan bir ipucuna dayanmıştır?</b>",
      ["1", "2", "3", "4"], "D",
      "Tahminler, gerçekten var olan ipuçlarına dayanmalıdır.", "Kapakta harita ve pusula (1), dağlar (2), çocukla koşan köpek (3) vardır. Kapakta gemi yoktur (4).", "Hatalı satır 4'tür.",
      {"A": "Doğru görünen yanlış sanma: harita ve pusula kapaktadır.", "B": "Doğru görünen yanlış sanma: dağlar kapaktadır.", "C": "Doğru görünen yanlış sanma: köpek kapaktadır."}, beceri="ipucu değerlendirme", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["No", "Tahmin", "İpucu"], "satirlar": [["1", "Kitapta bir yolculuk anlatılıyor olabilir.", "Harita ve pusula"], ["2", "Olaylar dağlarda geçiyor olabilir.", "Arkadaki dağlar"], ["3", "Kahramanın bir köpeği olabilir.", "Çocuğun yanında koşan köpek"], ["4", "Kahraman denizde yolculuk ediyor olabilir.", "Kapaktaki gemi"]]}, **V("V18")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", D20 + "\n\nDefne'nin düşünceleri doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Köpek dışarıda çamura basmış olmalı.\n2. Pati izleri köpeğin dışarıdan içeri girdiğini düşündürüyor.\n3. Köpeğin bugün evden hiç çıkmadığı söylenebilir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - D - Y", "D - Y - D", "Y - D - Y", "D - D - D"], "A",
      "Tahminler ipuçlarıyla uyumlu olmalıdır.", "Dışarıda çamur birikintisi ve köpeğin patilerinde çamur vardır (1 D); izler kapıdan içeri doğrudur (2 D). Köpek dışarı çıkmasa patileri çamurlanmazdı (3 Y).", "Doğru sıra D - D - Y'dir.",
      {"B": "Ters ilişki: 2 doğru, 3 yanlıştır.", "C": "Ters ilişki: 1 doğrudur.", "D": "Ters ilişki: 3 yanlıştır."}, beceri="ipucu değerlendirme", mantik="K9 D/Y", sabit_sira=True, **V("V20")))
    S.append(Q("K", ["görselli", "metin", "başlık"], "resim", D21 + "\n\nKerem, parkta yaşadıklarını ve sonrasında olacakları tahmin ederek bir yazı yazacak.\n\n<b>Kerem'in yazısı için en uygun başlık aşağıdakilerden hangisidir?</b>",
      ["Yarım Kalan Kardan Adam", "Yazın Denizde Bir Gün", "Kayıp Şemsiye", "Okulun İlk Günü"], "A",
      "Başlık, yazının konusunu yansıtmalıdır.", "Kerem kardan adamın yalnız alt topunu yapmıştır; havuç ve atkı yerde beklemektedir. Yazının konusu tamamlanmayı bekleyen kardan adamdır.", "En uygun başlık A'dır.",
      {"B": "Ters ilişki: mevsim kıştır.", "C": "Doğru ama ilgisiz: şemsiye ipucu yoktur.", "D": "Doğru ama ilgisiz: yazının konusu okul değildir."}, beceri="başlık seçme", mantik="K11 başlık bulma", **V("V21")))
    S.append(Q("O", ["görselli", "metin", "ön bilgi"], "resim", D21 + "\n\nKerem yazısına \"Havucu kardan adamın burnu, atkıyı da boynu için kullanacağım.\" diye bir tahmin ekledi.\n\n<b>Kerem bu tahmini yaparken hangi ön bilgisinden yararlanmıştır?</b>",
      ["Kardan adamların burnunun genellikle havuçtan yapıldığını ve boynuna atkı takıldığını bilmesinden", "Havucun sağlıklı bir sebze olduğunu bilmesinden", "Atkının yünden örüldüğünü bilmesinden", "Karın güneşte eridiğini bilmesinden"], "A",
      "Tahmin yaparken görülen ipuçları, daha önce öğrenilen ya da yaşanan bilgilerle ilişkilendirilir.", "Yerdeki havuç ve atkı, kardan adam yapımıyla ilgili ön bilgiyle birleşince Kerem'in ne yapacağı tahmin edilir.", "Yararlanılan ön bilgi A'dır.",
      {"B": "Doğru ama ilgisiz: havucun besin değeri tahminle ilgili değildir.", "C": "Doğru ama ilgisiz: atkının yapımı tahminle ilgili değildir.", "D": "Doğru ama ilgisiz: tahmin erimeyle ilgili değildir."}, beceri="ön bilgiyle ilişkilendirme", mantik="K15 ön bilgi ilişkilendirme", **V("V21")))
    S.append(Q("Z", ["görselli", "metin", "sınıflandırma"], "resim", D22 + "\n\nAli'nin resme bakarak yazdığı cümleler:\nI. Potanın altında iki çocuk zıplıyor.\nII. Galiba topu varmış gibi yaparak oynuyorlar.\nIII. Ece'nin kolları havada.\nIV. Belki de birazdan hayalî bir sayı atacaklar.\n\n<b>Ali'nin cümlelerinden hangileri tahmin bildirmektedir?</b>",
      ["I ve III", "II ve IV", "I ve IV", "II ve III"], "B",
      "Resimde açıkça görülenleri anlatan cümleler bilgi, olasılık bildiren cümleler tahmindir.", "Zıplayan çocuklar (I) ve Ece'nin havadaki kolları (III) resimde görülür. II \"galiba\", IV \"belki\" ile olasılık bildirir.", "Tahmin bildirenler II ve IV'tür.",
      {"A": "Karıştırılan kavram: I ve III resimde görülen bilgilerdir.", "C": "Karıştırılan kavram: I bir bilgidir.", "D": "Karıştırılan kavram: III bir bilgidir."}, beceri="tahmin–bilgi ayırma", mantik="K12 sınıflandırma", sabit_sira=True, **V("V22")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D23 + "\n\n<b>Ece'nin yapabileceği tahmin ve bu tahminin ipucu aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Tahmin: ağabeyi denize tatile gidecek · İpucu: bavuldaki güneş şapkası ve deniz gözlüğü", "Tahmin: ağabeyi kayak yapmaya gidecek · İpucu: bavuldaki güneş şapkası", "Tahmin: ağabeyi denize tatile gidecek · İpucu: odadaki yatak", "Tahmin: ağabeyi okula gidecek · İpucu: plaj topu"], "A",
      "Tahmin, onu destekleyen ipucuyla birlikte yazılır.", "Güneş şapkası, mayo, deniz gözlüğü ve plaj topu deniz tatilinde kullanılır.", "Doğru eşleşme A'dadır.",
      {"B": "Ters ilişki: güneş şapkası kayakla ilgili değildir.", "C": "Doğru ama ilgisiz: yatak tatil ipucu değildir.", "D": "Ters ilişki: plaj topu okulla ilgili değildir."}, beceri="tahmin–ipucu", mantik="K5 çok sütunlu", **V("V23")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D24 + "\n\nDefne'nin yazısından: \"Dalın üstünde içinde üç yumurta bulunan bir yuva var. Yuvanın üstünde iki kuş dolaşıyor. ________.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilirse yazı bir tahminle tamamlanır?</b>",
      ["Birkaç gün sonra yumurtalardan yavrular çıkabilir", "Yuva dalın ucuna kurulmuş", "Kuşların kanatları siyah renkte", "Ağacın gövdesi kahverengi"], "A",
      "Yazıda tahmine yer vermek için gelecekle ilgili olasılık bildiren cümleler kurulur.", "B, C ve D resimde görülenleri anlatır. A, yumurtalardan hareketle gelecekte olabilecek bir şeyi \"-abilir\" ile bildirir.", "Doğru cevap A'dır.",
      {"B": "Karıştırılan kavram: görülen bir bilgidir.", "C": "Karıştırılan kavram: görülen bir bilgidir.", "D": "Karıştırılan kavram: görülen bir bilgidir."}, beceri="yazıda tahmin", mantik="K8 boşluk doldurma", **V("V24")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G2 + "\n\n<b>Grafiğe göre \"hayalî bir topla oynanır\" tahmininde bulunan öğrenci sayısı kaçtır?</b>",
      ["12", "8", "6", "4"], "A",
      "Grafikte bir sütunun değeri, sütunun üstündeki sayıdan okunur.", "\"Hayalî bir topla oynanır\" sütununun üstünde 12 yazmaktadır.", "Doğru cevap 12'dir.",
      {"B": "Veri okuma hatası: 8 \"top kaybolmuştur\" tahminidir.", "C": "Veri okuma hatası: 6 \"oyun iptal edilmiştir\" tahminidir.", "D": "Veri okuma hatası: 4 \"top yerine balon kullanılır\" tahminidir."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G02")))
    S.append(Q("O", ["grafikli", "metin", "çıkarım"], "grafik", G2 + "\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
      ["Hayalî bir topla oynanacağını tahmin edenler, topun kaybolduğunu tahmin edenlerden 4 kişi fazladır.", "Öğrencilerin yarısından fazlası oyunun iptal edildiğini tahmin etmiştir.", "En az öğrenci \"top kaybolmuştur\" tahmininde bulunmuştur.", "Balon kullanılacağını tahmin edenler 6 kişidir."], "A",
      "Grafikteki değerler karşılaştırılarak sonuç çıkarılır.", "Hayalî top 12, top kayboldu 8'dir; 12 - 8 = 4. İptal 6'dır (30'un yarısı 15); en az olan balondur (4).", "Söylenebilecek olan A'dır.",
      {"B": "İşlem hatası: 6, 30'un yarısından azdır.", "C": "Veri okuma hatası: en az olan balon (4) tahminidir.", "D": "Veri okuma hatası: balon tahmini 4'tür."}, beceri="grafik yorumlama", mantik="Tip3c çıkarım", **V("G02")))
    S.append(Q("Z", ["görselli", "metin", "sıralama"], "resim", D24 + "\n\nDefne, yuvada bundan sonra olabilecekleri tahmin ederek yazdı:\nI. Yavrular uçmayı öğrenir.\nII. Yumurtalar çatlar.\nIII. Anne kuş yavrularını besler.\nIV. Yavruların tüyleri çıkar.\n\n<b>Defne'nin tahminleri en mantıklı biçimde hangi sırayla yazılmalıdır?</b>",
      ["II - III - IV - I", "II - I - III - IV", "III - II - IV - I", "II - IV - I - III"], "A",
      "Gelecekle ilgili tahminler, ön bilgilere dayanarak mantıklı bir sıraya konur.", "Önce yumurtalar çatlar (II), anne kuş yavruları besler (III), yavruların tüyleri çıkar (IV), en son yavrular uçmayı öğrenir (I).", "Doğru sıra II - III - IV - I'dir.",
      {"B": "Ters ilişki: tüyleri çıkmadan yavrular uçamaz.", "C": "Ters ilişki: yumurtalar çatlamadan yavrular beslenemez.", "D": "Ters ilişki: yavrular beslenmeden büyüyüp uçamaz."}, beceri="tahminleri sıralama", mantik="K7 sıralama", **V("V24")))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Selin, \"Oyun Durdu!\" metnini dinlemeden önce defterine metnin konusuyla ilgili bir tahmin yazacak.\n\n<b>Selin'in tahminini yazarken izleyebileceği en uygun yol aşağıdakilerden hangisidir?</b>",
      ["Başlığı, kendi oyun deneyimleriyle ilişkilendirip \"Oyun belki yağmur yüzünden durmuştur.\" gibi olasılık bildiren bir cümle yazmak", "Metni dinledikten sonra başa dönüp tahmin bölümüne metnin özetini yazmak", "Başlığa bakmadan aklına gelen herhangi bir konuda kesin bir cümle yazmak", "\"Oyun kesinlikle bir kavga yüzünden durmuştur.\" gibi kesinlik bildiren bir cümle yazmak"], "A",
      "Tahmin yazılırken ipuçları (başlık, görsel) ön bilgilerle ilişkilendirilir ve tahmin olasılık bildiren ifadelerle yazılır.", "A, başlığı ipucu olarak kullanır, Selin'in deneyimleriyle ilişkilendirir ve \"belki\" ile olasılık bildirir.", "En uygun yol A'dır.",
      {"B": "Ters ilişki: tahmin dinlemeden önce yapılır.", "C": "Eksik adım: ipucu kullanılmamıştır.", "D": "Karıştırılan kavram: kesinlik bildiren cümle tahmin değildir."}, beceri="tahmin yazma", mantik="Tip3k karar", baglam=False))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D22 + "\n\n<b>Resme bakan bir öğrenci, metinle ilgili aşağıdakilerden hangisini tahmin edebilir?</b>",
      ["Çocuklar top olmadan, hayalî bir topla basketbol oynuyor olabilir.", "Çocuklar futbol maçı izliyor olabilir.", "Çocuklar sınıfta ders çalışıyor olabilir.", "Çocuklar topu potaya sıkıştırmış olabilir."], "A",
      "Okumadan önce başlık ve görselden yararlanarak metnin içeriği tahmin edilir.", "Başlık \"Topsuz Basketbol Oyunu\"dur; resimde potanın altında zıplayan çocuklar var ama top yoktur.", "Tahmin A'dır.",
      {"B": "Doğru ama ilgisiz: futbol ipucu yoktur.", "C": "Veri okuma hatası: çocuklar bahçededir.", "D": "Veri okuma hatası: potada top yoktur."}, beceri="ipucundan tahmin", mantik="K2 tahmin belirleme", **V("V22")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D23 + "\n\n<b>Aşağıdaki tahminlerden hangisi resimdeki ipuçlarıyla <u>desteklenemez</u>?</b>",
      ["Ağabeyi kayak yapmak için karlı bir dağa gidecek.", "Ağabeyi denize girmeyi düşünüyor olabilir.", "Ağabeyi güneşli bir yere gidecek olabilir.", "Ağabeyi kumsalda top oynamayı planlıyor olabilir."], "A",
      "Tahmin, ipuçlarıyla desteklenmelidir.", "Güneş şapkası, mayo ve deniz gözlüğü denize; plaj topu kumsal oyunlarına işaret eder. Kayak ve karla ilgili hiçbir ipucu yoktur.", "Desteklenemeyen A'dır.",
      {"B": "Doğru görünen yanlış sanma: mayo ve deniz gözlüğü vardır.", "C": "Doğru görünen yanlış sanma: güneş şapkası vardır.", "D": "Doğru görünen yanlış sanma: plaj topu vardır."}, beceri="ipucu değerlendirme", mantik="K3 olumsuz", **V("V23")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D17 + "\n\nResimlerle ilgili şu yargılar ileri sürülmüştür:\nI. Can'ın bulduğu ip, 3. resimde ne olacağı hakkında bir ipucudur.\nII. Ece'nin koşarak gelmesi, birlikte oynayacakları tahminini güçlendirir.\nIII. 3. resimde ne olacağı kesin olarak bilinir.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "II ve III", "I ve II", "I, II ve III"], "C",
      "İpuçları tahmini destekler ama boş bırakılan olayı kesinleştirmez.", "İp (I) ve Ece'nin koşarak gelmesi (II) ip atlama tahminini destekler. 3. resim boştur; olacak olan yalnızca tahmin edilebilir, kesin bilinemez (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "B": "Ters ilişki: III yanlış, I doğrudur.", "D": "Ters ilişki: III yanlıştır."}, beceri="ipucu değerlendirme", mantik="K1 öncüllü", sabit_sira=True, **V("V17")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre yağış olasılığı %50'den az olan günler hangileridir?</b>",
      ["Salı, Perşembe ve Cuma", "Pazartesi ve Çarşamba", "Salı ve Perşembe", "Pazartesi, Salı ve Cuma"], "A",
      "Grafikte bir değerden küçük olanlar, sütunların o değerin altında kalıp kalmadığına bakılarak bulunur.", "Salı %20, perşembe %10, cuma %40'tır; pazartesi %70, çarşamba %90'dır.", "Doğru cevap A'dır.",
      {"B": "Ters ilişki: bu günler %50'den fazladır.", "C": "Eksik adım: cuma da %50'den azdır.", "D": "Veri okuma hatası: pazartesi %70'tir."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D19 + "\n\nKerem'in yazısından: \"Saksıdaki toprak çatlamış, yapraklar boynunu bükmüş. ________ biz tatildeyken çiçeğe kimse su vermedi.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilirse cümle bir tahmin bildirir?</b>",
      ["Anlaşılan", "Dün sabah", "Kesinlikle hiç", "Yarın"], "A",
      "\"Anlaşılan, galiba, belki\" gibi ifadeler ipuçlarından çıkarılan tahminleri bildirir.", "Kerem çiçeğin sulanıp sulanmadığını görmemiştir; çatlak toprak ve solmuş yapraklardan tahmin etmektedir.", "Doğru cevap \"Anlaşılan\"dır.",
      {"B": "Karıştırılan kavram: zaman bildirir, tahmin bildirmez.", "C": "Ters ilişki: kesinlik bildirir.", "D": "Ters ilişki: olay geçmişte olmuştur."}, beceri="tahmin ifadeleri", mantik="K8 boşluk doldurma", **V("V19")))
    S.append(Q("Z", ["görselli", "metin", "sıralama"], "resim", D15 + "\n\nSelin, olanları tahmin ederek sıraya koydu:\nI. Top cama çarptı.\nII. Ali bahçenin önünde top oynuyordu.\nIII. Cam çatladı.\nIV. Top çimlere düştü.\n\n<b>Olaylar büyük olasılıkla hangi sırayla gerçekleşmiştir?</b>",
      ["II - I - III - IV", "I - II - III - IV", "II - III - I - IV", "II - I - IV - III"], "A",
      "Olmuş olayları tahmin ederken sebep-sonuç ilişkisi gözetilerek mantıklı bir sıra kurulur.", "Ali top oynarken (II) top cama çarpmış (I), cam çatlamış (III), top da çimlere düşmüştür (IV).", "Doğru sıra II - I - III - IV'tür.",
      {"B": "Ters ilişki: top oynanmadan cama çarpamaz.", "C": "Ters ilişki: cam, top çarpmadan çatlamaz.", "D": "Ters ilişki: cam çarpma anında çatlar, top sonra düşer."}, beceri="olay sırası tahmini", mantik="K7 sıralama", **V("V15")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", D20 + "\n\nÜç öğrenci resimle ilgili şunları söyledi:\nSelin: \"Köpek, kapı açık kaldığı için içeri girmiş olabilir.\"\nKerem: \"Defne, köpeğin patilerini yıkayıp halıyı temizleyebilir.\"\nEce: \"Bu izler kesinlikle bir kedinin izleridir.\"\n\n<b>Hangi öğrencilerin söyledikleri ipuçlarına dayanan tahminlerdir?</b>",
      ["Yalnız Selin", "Kerem ve Ece", "Selin, Kerem ve Ece", "Selin ve Kerem"], "D",
      "Tahmin ipuçlarına dayanır ve kesinlik bildirmez.", "Açık kapı Selin'in tahminini, çamurlu patiler ve kirli halı Kerem'in tahminini destekler. Çamurlu patiler köpeğe aittir; Ece'nin sözü ipucuyla çelişir ve kesinlik bildirir.", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"A": "Eksik adım: Kerem'in tahmini de ipucuna dayanır.", "B": "Karıştırılan kavram: Ece'nin sözü yanlıştır.", "C": "Karıştırılan kavram: Ece'nin sözü yanlıştır."}, beceri="tahmin değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V20")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D18 + "\n\n<b>Zeynep'in kapaktan yaptığı tahmin ve bu tahminin ipucu aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Tahmin: kitapta bir arama yolculuğu anlatılıyor · İpucu: harita ve pusula", "Tahmin: kitapta bir arama yolculuğu anlatılıyor · İpucu: kapağın yeşil rengi", "Tahmin: kitap bir yemek kitabı · İpucu: köpek", "Tahmin: kitapta denizde geçen bir olay anlatılıyor · İpucu: dağlar"], "A",
      "Tahmin, onu destekleyen ipucuyla birlikte yazılır.", "Harita ve pusula yol bulmak ve bir yeri aramak için kullanılır.", "Doğru eşleşme A'dadır.",
      {"B": "Doğru ama ilgisiz: kapağın rengi ipucu değildir.", "C": "Ters ilişki: köpek yemek kitabını düşündürmez.", "D": "Ters ilişki: dağlar denizi düşündürmez."}, beceri="tahmin–ipucu", mantik="K5 çok sütunlu", **V("V18")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D24 + "\n\n<b>Kuşların yuvanın hemen üstünde dolaşmasından hareketle aşağıdakilerden hangisi tahmin edilebilir?</b>",
      ["Kuşlar yuvadaki yumurtaları koruyor olabilir.", "Kuşlar yuvayı terk etmiş olmalı.", "Yuva başka bir ağaçtan buraya taşınmış olmalı.", "Kuşlar kışın bu yuvaya hiç gelmeyecek."], "A",
      "Tahminler, görülen davranışlar ve ön bilgiler ilişkilendirilerek yapılır.", "Kuşlar yuvanın hemen yakınında dolaşmaktadır; kuşların yumurtalarını koruduğunu biliriz.", "Tahmin edilebilecek olan A'dır.",
      {"B": "Ters ilişki: kuşlar yuvanın yanındadır.", "C": "Doğru ama ilgisiz: buna ait ipucu yoktur.", "D": "Doğru ama ilgisiz: resimde mevsimle ilgili böyle bir ipucu yoktur."}, beceri="ipucundan tahmin", mantik="Tip3c çıkarım", **V("V24")))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Kaan, \"Bir İp Bul, Oyuna Başla!\" metnini okumadan önce, başlıktan hareketle metnin konusunu tahmin eden bir giriş cümlesi yazacak.\n\n<b>Kaan'ın yazabileceği en uygun cümle aşağıdakilerden hangisidir?</b>",
      ["Başlığa bakılırsa metinde, bir iple oynanabilecek ip atlama gibi oyunlar anlatılıyor olabilir.", "Bu metinde kesinlikle ipin nasıl üretildiği anlatılmaktadır.", "Metni okuduktan sonra ne anlattığını size söyleyeceğim.", "Ben ip atlamayı hiç sevmem, bu yüzden metni okumayacağım."], "A",
      "Okuma öncesi tahmin yazılırken başlıktaki ipuçları kullanılır ve olasılık bildiren ifadeler seçilir.", "Başlıktaki \"ip\" ve \"oyun\" sözcükleri iple oynanan oyunları düşündürür; \"olabilir\" tahmin bildirir.", "En uygun cümle A'dır.",
      {"B": "Karıştırılan kavram: \"kesinlikle\" tahmin bildirmez; başlıkta üretim ipucu yoktur.", "C": "Eksik adım: tahminde bulunulmamıştır.", "D": "Doğru ama ilgisiz: kişisel bir görüştür, tahmin değildir."}, beceri="tahmin yazma", mantik="Tip3k karar", baglam=False))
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
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_Y6", baslik_konu="Yazıda Tahmin")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
