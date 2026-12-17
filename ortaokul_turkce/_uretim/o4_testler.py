"""T.O.5.4 · Okuyacağı metnin içeriğine yönelik tahminde bulunabilme · Test 01 (20) + Test 02 (20) + Test 03 (10).
Görseller: gorseller/turkce/5/T.O.5.4 (vektör PNG) + iki grafik (G01, G02; matplotlib). Kullanım: python3 o4_testler.py [1 2 3]"""
import sys, json, os, shutil
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from harf_duzelt import duzelt
from dengele5 import dengele5

KAZ = ("T.O.5.4", "Okuyacağı metnin içeriğine yönelik tahminde bulunabilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · okuma öncesi tahmin"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.O.5.4/"
GK = "/mnt/project-files/gorseller/turkce/5/T.O.5.4/"
TARIF = {
 "V01": "Kitap kapağı \"Kayıp Uçurtma\" (Yazan: Elif Kaya): ağacın dalına takılmış uçurtma, ağacın yanında yukarı bakan kız.",
 "V02": "Kitap kapağı \"Mahallenin Şampiyonları\" (Yazan: Murat Demir): apartmanlar arasında sokakta top süren iki çocuk, yerde taşlardan kale.",
 "V03": "Kitap kapağı \"Dedemin Topacı\" (Yazan: Ayşe Yıldız): dede sandığın üstündeki topacı gösteriyor, torun eğilmiş merakla bakıyor.",
 "V04": "Kitap kapağı \"Gece Canlanan Oyuncaklar\" (Yazan: Can Aksoy): gece, pencerede ay; rafta oyuncaklar, yerde ışık içinde bebek ve top.",
 "V05": "Ali'nin vurduğu top hızla evin penceresine doğru gidiyor.",
 "V06": "Okul bahçesinde ip atlayan Defne; ayakkabısının bağcığı çözülmüş (daire içinde).",
 "V07": "Gökyüzünde kara bulutlar; Can uçurtma uçuruyor, Elif piknik örtüsünde meyve sepetinin yanında oturuyor.",
 "V08": "4 kare: 1 kumdan kale başlıyor, 2 kale büyüyor (tepede bayrak), 3 büyük dalga kaleye geliyor, 4 boş kare.",
 "V09": "Okul gazetesi: \"Satranç Turnuvasında Heyecan\"; ara başlık \"Final maçı üç saat sürdü, kazanan son hamlede belli oldu\"; satranç oynayan iki öğrencinin fotoğrafı.",
 "V10": "İçindekiler, Oyunların Kitabı: 1 Sokakta Oynanan Oyunlar 7 · 2 Dedemizin Ninemizin Oyunları 23 · 3 Evde Yağmurlu Gün Oyunları 41 · 4 Takımla Oynanan Spor Oyunları 58 · 5 Kendi Oyununu Tasarla 77.",
 "V11": "Tiyatro afişi \"Oyuncakçı Ustanın Sırrı\": usta ve iple oynatılan kukla; Çocuk Tiyatrosu, 17 Ekim Cumartesi 14.00, Kültür Merkezi Küçük Salon.",
 "V12": "4 küçük resim: 1 sahilde kum oyunu, 2 karda kardan adam, 3 sınıfta satranç, 4 bahçede saklambaç.",
 "V13": "Arka kapak: Ali ile Zeynep en büyük uçurtmayı yapmak için yazı çalışarak geçirir; yarışmadan bir gün önce uçurtma paramparça olur; \"İki arkadaş pes edecek mi, yoksa yeni bir yol mu bulacak?\"",
 "V14": "Seksek: Can'ın attığı taş havada, ilk kareye doğru gidiyor.",
 "V15": "KAYIP ilanı: futbol topu, cuma teneffüste bahçede kaybolmuş; üzerinde mavi kalemle E. Y.; 5-B sınıfına ya da nöbetçi öğretmene; Emre.",
}


def grafik(ad, baslik, etiket, deger, renk, ylab="Öğrenci sayısı", ymax=None):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(etiket, deger, color=renk, edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(deger): ax.text(i, x + 0.25, str(x), ha="center", fontsize=11, fontweight="bold")
    ax.set_ylabel(ylab); ax.set_ylim(0, ymax or max(deger) + 2); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(GK + f"T5_O4_{ad}.png", facecolor="white"); plt.close(fig)

grafik("G01", "Kitap seçerken ilk neye bakıyorsunuz? (5-A, 26 öğrenci)", ["Kapak resmi", "Başlık", "Arka kapak yazısı", "Yazarın adı"], [11, 8, 5, 2], ["#D9574F", "#4A7FC1", "#6BAA5A", "#F29E4C"], ymax=13)
grafik("G02", "\"Kayıp Uçurtma\" kitabının konusu ne olabilir? (Tahminler)", ["Uçurtma ağaçta\nkalır", "Rüzgâr uçurtmayı\nuzağa götürür", "Uçurtma\nyırtılır", "Uçurtma\nçalınır"], [12, 6, 4, 3], ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8"], ymax=14)
TARIF["G01"] = "Sütun grafik, kitap seçerken ilk bakılan öge (26 öğrenci): kapak resmi 11, başlık 8, arka kapak yazısı 5, yazarın adı 2."
TARIF["G02"] = "Sütun grafik, Kayıp Uçurtma konusuna dair tahminler (25 öğrenci): uçurtma ağaçta kalır 12, rüzgâr uzağa götürür 6, yırtılır 4, çalınır 3."
ETIKETSIZ = {"V01", "V02", "V03", "V04", "V05", "V06", "V07", "V09", "V10", "V11", "V13", "V14", "V15", "G01", "G02"}


def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        return {"gorsel": bagla("T.O.5.4", v, SET, etiket=v not in ETIKETSIZ), "cizim": dict(cizim("T.O.5.4", v, TARIF[v]), **({"tur": "grafik", "cizen": "matplotlib"} if v[0] == "G" else {}))}
    return SET, V


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "bağlam"], "resim",
      "Elif kütüphanede kapağı resimdeki gibi olan bir kitap gördü. Okumaya başlamadan önce kitabın konusunu tahmin etmek istedi.\n\n<b>Kapaktaki başlık ve resme göre kitabın konusu en çok hangisi olabilir?</b>",
      ["Ağaca takılan uçurtmasını kurtarmaya çalışan bir kızın başından geçenler", "Uçurtma yarışmasını kazanan bir çocuğun sevinci", "Okulda yapılan ağaç dikme kampanyası", "Uçurtmasını kendisi yapan bir dedenin anıları"], "A",
      "Okumadan önce başlık ve kapak resmi birlikte değerlendirilerek metnin konusu tahmin edilir.",
      "Başlık \"Kayıp Uçurtma\"dır; resimde uçurtma ağacın dalına takılmış, kız yukarıya, uçurtmaya bakmaktadır.",
      "En uygun tahmin A'dır.",
      {"B": "Doğru ama ilgisiz: kapakta yarışma ya da sevinç ipucu yoktur.", "C": "Eksik adım: yalnız ağaca bakılmış, başlık dikkate alınmamıştır.", "D": "Doğru ama ilgisiz: kapakta dede yoktur."},
      beceri="başlık + kapak", mantik="K2 konu tahmini", **V("V01")))
    S.append(Q("O", ["görselli", "olumsuz"], "resim",
      "\"Kayıp Uçurtma\" kitabını okumadan önce sınıfta kitabın içeriğiyle ilgili tahminler yapıldı.\n\n<b>Kapağa göre bu kitapta aşağıdakilerden hangisinin anlatılması <u>beklenmez</u>?</b>",
      ["Kızın, uçurtmasını ağaçtan indirmek için birinden yardım istemesi", "Uçurtmanın ipinin ağacın dallarına dolanması", "Kızın, uçurtmasını kurtarmak için farklı yollar denemesi", "Uçurtmaların tarihinin bilimsel bilgilerle anlatılması"], "D",
      "Tahmin, başlıktan ve kapak resminden çıkan ipuçlarıyla uyumlu olmalıdır.",
      "Başlık ve resim bir öykü ve bir sorun (ağaca takılan uçurtma) olduğunu düşündürür; bilgilendirici bir anlatım ipucu yoktur.",
      "Beklenmeyen içerik D'dir.",
      {"A": "Doğru görünen yanlış sanma: sorunun çözümü için yardım istemek beklenir.", "B": "Doğru görünen yanlış sanma: uçurtma dallara takılmıştır.", "C": "Doğru görünen yanlış sanma: kahramanın sorunu çözmeye çalışması beklenir."},
      beceri="başlık + kapak", mantik="K3 olumsuz", **V("V01")))
    S.append(Q("K", ["görselli", "bağlam"], "resim",
      "Kerem, kitapçıda kapağı resimdeki gibi olan bir kitap gördü.\n\n<b>Bu kitapta en çok neyin anlatılması beklenir?</b>",
      ["Mahallede top oynayan çocukların maceraları", "Büyük bir stadyumda oynanan dünya kupası finali", "Apartman yönetiminin toplantıları", "Bir şehrin tarihi yapıları"], "A",
      "Başlıktaki sözcükler ve kapaktaki ortam, metnin konusuna ipucu verir.",
      "Başlık \"Mahallenin Şampiyonları\"dır; resimde apartmanlar arasında sokakta top süren iki çocuk ve yerde taşlardan kale vardır.",
      "Beklenen konu A'dır.",
      {"B": "Aşırı genelleme: \"şampiyon\" sözcüğüne takılınmış; kapakta stadyum yoktur.", "C": "Doğru ama ilgisiz: apartmanlar yalnızca ortamdır.", "D": "Doğru ama ilgisiz: kapakta tarihî yapı yoktur."},
      beceri="başlık + kapak", mantik="K2 konu tahmini", **V("V02")))
    S.append(Q("K", ["görselli", "D/Y"], "resim",
      "\"Mahallenin Şampiyonları\" kitabının kapağıyla ilgili şu cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Kapakta apartmanlar vardır.\n2. Çocukların ayağının dibinde bir top vardır.\n3. Kapakta seyircilerle dolu bir stadyum vardır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – D – Y", "D – Y – Y", "Y – D – D", "D – D – D"], "A",
      "Kapaktaki ipuçları tek tek okunur; görselde olmayan bir ayrıntı ipucu sayılmaz.",
      "Kapakta apartmanlar (D) ve top (D) vardır; stadyum ve seyirci yoktur (Y).",
      "Doğru sıra D – D – Y'dir.",
      {"B": "Veri okuma hatası: top çocukların ayağının dibindedir.", "C": "Veri okuma hatası: apartmanlar vardır, stadyum yoktur.", "D": "Aşırı genelleme: \"şampiyon\" sözcüğü stadyum olduğunu göstermez."},
      beceri="kapak ipuçları", mantik="K9 D/Y", **V("V02")))
    S.append(Q("O", ["görselli", "görüş", "bağlam"], "resim",
      "Öğretmen, \"Dedemin Topacı\" kitabının kapağını gösterdi ve öğrencilerden kitabın içeriğini tahmin etmelerini istedi:\nSelin: \"Dede, torununa çocukken oynadığı topacı tanıtıyor olabilir.\"\nKerem: \"Kitap, topacın fabrikada nasıl üretildiğini anlatıyor olabilir.\"\nAda: \"Torun, dedesinden topaç çevirmeyi öğrenmeye çalışacak olabilir.\"\n\n<b>Hangi öğrencilerin tahmini kapaktaki ipuçlarıyla desteklenir?</b>",
      ["Yalnız Selin", "Selin ve Ada", "Kerem ve Ada", "Selin, Kerem ve Ada"], "B",
      "Tahmin, başlık ve resimdeki ipuçlarına dayanmalıdır; ipucu olmayan tahmin desteklenmez.",
      "Başlıkta \"dedem\" sözcüğü vardır; resimde dede topacı göstermekte, torun eğilip merakla bakmaktadır. Fabrika ya da üretimle ilgili ipucu yoktur.",
      "Desteklenen tahminler Selin'in ve Ada'nındır.",
      {"A": "Eksik adım: Ada'nın tahmini de torunun merakıyla desteklenir.", "C": "Doğru ama ilgisiz: Kerem'in tahminine ipucu yoktur.", "D": "Aşırı genelleme: Kerem'in tahmini desteklenmez."},
      beceri="başlık + kapak", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V03")))
    S.append(Q("K", ["görselli"], "resim",
      "Sınıf kitaplığındaki kitaplardan birinin kapağı resimde verilmiştir.\n\n<b>Bu kitabın ana kahramanları en çok kimler olabilir?</b>",
      ["Bir dede ile torunu", "İki sınıf arkadaşı", "Bir öğretmen ile öğrencisi", "Bir oyuncakçı ile müşterisi"], "A",
      "Kahramanlar, başlıktaki sözcüklerden ve kapaktaki kişilerden tahmin edilir.",
      "Başlıkta \"Dedemin\" sözcüğü vardır; resimde yaşlı bir adam ve bir çocuk vardır.",
      "Kahramanlar bir dede ile torunudur.",
      {"B": "Veri okuma hatası: kişilerden biri yaşlı bir adamdır.", "C": "Eksik adım: başlıktaki \"dedem\" sözcüğü dikkate alınmamıştır.", "D": "Doğru ama ilgisiz: kapakta dükkân ipucu yoktur."},
      beceri="kahraman tahmini", mantik="K2 kahraman tahmini", **V("V03")))
    S.append(Q("O", ["görselli", "bağlam"], "resim",
      "Defne, kütüphaneden kapağı resimdeki gibi olan bir kitap aldı.\n\n<b>Kapağa göre bu kitap en çok hangi türde bir metin olabilir?</b>",
      ["Olağanüstü olayların anlatıldığı hayalî bir öykü", "Oyuncakların nasıl üretildiğini anlatan bilgilendirici bir metin", "Bir oyuncakçının gerçek yaşam öyküsü", "Gece gökyüzündeki yıldızları tanıtan bir rehber"], "A",
      "Başlıkta ve resimde gerçekte olamayacak bir durum varsa metnin hayalî (olağanüstü) bir öykü olduğu tahmin edilir.",
      "Başlık \"Gece Canlanan Oyuncaklar\"dır; oyuncakların canlanması gerçekte olmaz. Resimde gece, raftan inmiş bebek ve top vardır.",
      "Kitap olağanüstü olayların anlatıldığı hayalî bir öykü olabilir.",
      {"B": "Karıştırılan kavram: kapakta üretim ya da bilgi ipucu yoktur.", "C": "Karıştırılan kavram: canlanan oyuncaklar gerçek yaşam öyküsüne uymaz.", "D": "Eksik adım: yalnız \"gece\" sözcüğüne ve aya bakılmıştır."},
      beceri="tür tahmini", mantik="K2 tür tahmini", **V("V04")))
    S.append(Q("Z", ["görselli", "öncüllü"], "resim",
      "\"Gece Canlanan Oyuncaklar\" kitabını okumadan önce şu tahminler yapıldı:\nI. Olaylar gece geçecektir.\nII. Kitapta oyuncaklar konuşup hareket edebilir.\nIII. Kitap, gazetede yayımlanmış gerçek bir haberi anlatmaktadır.\n\n<b>Hangi tahminler kapaktaki ipuçlarıyla desteklenir?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Tahmin, başlık ve resimdeki ipuçlarına dayanmalı; ipuçlarıyla çelişmemelidir.",
      "Başlıkta \"gece\" ve \"canlanan\" sözcükleri vardır; resimde karanlık oda ve ay vardır, oyuncaklar raftan yere inmiştir. Olağanüstü bir olay gerçek bir haber olamaz.",
      "Desteklenen tahminler I ve II'dir.",
      {"A": "Eksik adım: \"canlanan\" sözcüğü II'yi destekler.", "C": "Karıştırılan kavram: hayalî bir olay gerçek haber değildir.", "D": "Karıştırılan kavram: III kapakla çelişir."},
      beceri="tür + içerik tahmini", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
    S.append(Q("K", ["görselli", "tahmin"], "resim",
      "Bir öykü kitabının bir sayfasında resimdeki an gösterilmiştir.\n\n<b>Öykünün devamında en çok ne olması beklenir?</b>",
      ["Top evin penceresine çarpabilir.", "Ali topu havada yakalayabilir.", "Top kendiliğinden Ali'ye geri dönebilir.", "Ali eve girip ödevlerini yapabilir."], "A",
      "\"Sonra ne olacak?\" tahmini, resimdeki hareketin yönüne ve hızına bakılarak yapılır.",
      "Ali topa vurmuş, ondan uzaklaşmaktadır; hız çizgileri topun hızla evin penceresine doğru gittiğini gösterir.",
      "Beklenen olay A'dır.",
      {"B": "Ters ilişki: top Ali'den uzaklaşmaktadır.", "C": "Ters ilişki: topun yönüyle çelişir.", "D": "Doğru ama ilgisiz: resimde ödev ipucu yoktur."},
      beceri="sonra ne olacak", mantik="Tip3c tahmin", **V("V05")))
    S.append(Q("Z", ["görselli", "olumsuz", "uzun şıklı"], "resim",
      "Öğretmen, resimdeki anın ardından olabilecekleri tahmin etmelerini istedi.\n\n<b>Öğrencilerin tahminlerinden hangisi resimdeki ipuçlarına <u>dayanmaz</u>?</b>",
      ["Top evin penceresine çarpıp camı kırabilir.", "Ev sahibi gürültüyü duyup dışarı çıkabilir.", "Ali yaptığından dolayı ev sahibinden özür dilemek zorunda kalabilir.", "Top evin bacasından içeri düşerek şömineye yuvarlanacaktır."], "D",
      "Tahmin, görseldeki hareketin yönüne ve olayın doğal sonucuna dayanmalıdır.",
      "Top yerden biraz yüksekte, evin pencerelerinin olduğu yüksekliğe doğru gitmektedir; çatıya ve bacaya doğru gitmemektedir.",
      "İpuçlarına dayanmayan tahmin D'dir.",
      {"A": "Doğru görünen yanlış sanma: topun yönü pencereyi gösterir.", "B": "Doğru görünen yanlış sanma: cam kırılırsa ev sahibinin duyması olasıdır.", "C": "Doğru görünen yanlış sanma: zarar veren birinin özür dilemesi olayın doğal sonucudur."},
      beceri="sonra ne olacak", mantik="K3 olumsuz", **V("V05")))
    S.append(Q("K", ["görselli", "tahmin"], "resim",
      "Okul bahçesinde ip atlayan Defne'nin resmi çizildi. Resimde bir ayrıntı daire içine alınmıştır.\n\n<b>Daire içindeki ayrıntıya göre Defne'nin başına en çok ne gelebilir?</b>",
      ["Çözülen bağcığı ipe takılıp tökezleyebilir.", "İp atlama yarışmasını birincilikle bitirebilir.", "Okul zili çalınca sınıfına koşabilir.", "Arkadaşlarına yeni bir ip atlama oyunu öğretebilir."], "A",
      "Görselde özellikle dikkat çekilen ayrıntı, sonra olacaklar için ipucudur.",
      "Daire içinde Defne'nin ayakkabısının çözülmüş bağcığı vardır; bağcık ipin geçtiği yere sarkmaktadır.",
      "Defne bağcığı ipe takılıp tökezleyebilir.",
      {"B": "Doğru ama ilgisiz: daire içindeki ayrıntıyla ilgisi yoktur.", "C": "Doğru ama ilgisiz: zil ipucu yoktur.", "D": "Doğru ama ilgisiz: resimde başka çocuk yoktur."},
      beceri="ayrıntıdan tahmin", mantik="Tip3c tahmin", **V("V06")))
    S.append(Q("O", ["görselli", "bağlam", "boşluk doldurma"], "resim",
      "Defne'yi bahçeden gören nöbetçi öğretmen ona seslendi:\n\"Defne, ________ !\"\n\n<b>Öğretmenin söylediği sözün resme en uygun olması için boşluğa hangisi getirilmelidir?</b>",
      ["dur bir dakika, ayakkabının bağcığı çözülmüş; önce onu bağla", "harika atlıyorsun, biraz daha hızlan", "ipini arkadaşına da ver, birlikte oynayın", "yağmur başlamadan sınıfına gir"], "A",
      "Boşluğa gelecek söz, resimdeki sorunu fark eden birinin söyleyeceği söz olmalıdır.",
      "Resimde Defne'nin bağcığı çözülmüştür ve bu, ip atlarken tehlike oluşturabilir.",
      "Boşluğa A'daki söz gelir.",
      {"B": "Ters ilişki: tehlikeyi artırır.", "C": "Doğru ama ilgisiz: resimde başka çocuk yoktur.", "D": "Doğru ama ilgisiz: resimde yağmur ipucu yoktur."},
      beceri="ayrıntıdan tahmin", mantik="K8 boşluk doldurma", **V("V06")))
    S.append(Q("O", ["görselli", "çok sütunlu"], "resim",
      "Resme bakan Zeynep, gördüğü ipuçlarından tahminler yaptı.\n\n<b>Aşağıdakilerin hangisinde ipucu ve bu ipucundan yapılan tahmin doğru eşleşmiştir?</b>",
      ["İpucu: kara bulutlar · Tahmin: yakında yağmur yağabilir.", "İpucu: meyve sepeti · Tahmin: hava güneşli kalacak.", "İpucu: uçurtma · Tahmin: rüzgâr hiç esmeyecek.", "İpucu: piknik örtüsü · Tahmin: kar yağacak."], "A",
      "Tahmin, ipucuyla mantıklı bir bağ kurmalıdır.",
      "Gökyüzünü kara bulutlar kaplamaktadır; kara bulutlar çoğunlukla yağmur habercisidir.",
      "Doğru eşleşme A'dadır.",
      {"B": "Ters ilişki: sepet hava durumu hakkında ipucu vermez.", "C": "Ters ilişki: uçurtma uçuyorsa rüzgâr vardır.", "D": "Doğru ama ilgisiz: piknik örtüsü kar ipucu değildir."},
      beceri="ipucu–tahmin", mantik="K5 çok sütunlu", **V("V07")))
    S.append(Q("Z", ["görselli", "uzun şıklı", "karar"], "resim",
      "Elif'in annesi pikniğe gelmek üzereyken gökyüzünü görüp çocukları aradı.\n\n<b>Resimdeki duruma göre annenin vereceği en uygun karar hangisidir?</b>",
      ["\"Yağmur başlamadan uçurtmayı indirin, örtüyü toplayın; kapalı bir yere geçelim.\"", "\"Uçurtmayı daha yükseğe uçurun, rüzgâr güzel esiyor.\"", "\"Örtüyü serili bırakın, ben gelince meyveleri yeriz.\"", "\"Güneş kremi sürmeyi unutmayın, hava çok sıcak olacak.\""], "A",
      "Karar, görseldeki ipuçlarından yapılan tahmine (yağmur yağacak) göre verilir.",
      "Gökyüzü kara bulutlarla kaplanmıştır; yağmur yağabilir. Uçurtma ve piknik eşyaları ıslanabilir.",
      "En uygun karar A'dır.",
      {"B": "Ters ilişki: yağmur ve fırtına öncesi uçurtma uçurmak uygun değildir.", "C": "Eksik adım: yağmur tahmini kararda dikkate alınmamıştır.", "D": "Veri okuma hatası: gökyüzü bulutludur, güneş yoktur."},
      beceri="tahmin + karar", mantik="Tip3k karar", **V("V07")))
    S.append(Q("O", ["görselli", "boşluk doldurma", "bağlam"], "resim",
      "Resimli bir öykünün son karesi boş bırakılmıştır.\n\n<b>4. kareye en uygun resim hangisi olur?</b>",
      ["Dalga kaleyi yıkmış, kumda düzleşmiş bir yığın; çocuk şaşkınlıkla bakıyor.", "Kale daha da büyümüş, tepesine ikinci bayrak dikilmiş.", "Çocuklar kardan adam yapıyor.", "Çocuk denizde yüzüyor, kale hiç görünmüyor ama dalga yok."], "A",
      "Boş karenin tahmini, önceki karelerin akışına ve son karedeki olaya göre yapılır.",
      "1. ve 2. karede kale büyür; 3. karede büyük bir dalga kaleye gelmektedir.",
      "4. karede dalganın kaleyi yıkması beklenir.",
      {"B": "Eksik adım: 3. karedeki dalga dikkate alınmamıştır.", "C": "Doğru ama ilgisiz: ortam sahildir, kar yoktur.", "D": "Veri okuma hatası: dalga gelmektedir; kalenin yok olmasının nedeni açıklanmamıştır."},
      beceri="olay akışından tahmin", mantik="K8 boşluk doldurma", **V("V08")))
    S.append(Q("Z", ["görselli", "D/Y"], "resim",
      "Resimli öyküyle ilgili şu cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. 1. karede kale henüz küçüktür.\n2. 2. karede kalenin tepesine bir bayrak dikilmiştir.\n3. 3. karede çocuk dalgaya doğru koşmaktadır.\n4. 3. karede büyük bir dalga kaleye doğru gelmektedir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – D – Y – D", "D – Y – Y – D", "D – D – D – Y", "Y – D – Y – D"], "A",
      "Her cümle, ilgili karedeki ayrıntıyla karşılaştırılır.",
      "1. karede kale iki küçük kuleden oluşur (D). 2. karede tepede kırmızı bayrak vardır (D). 3. karede çocuk ayakta durup bakmaktadır, koşmamaktadır (Y). 3. karede dalga kaleye gelmektedir (D).",
      "Doğru sıra D – D – Y – D'dir.",
      {"B": "Veri okuma hatası: 2. karede bayrak vardır.", "C": "Veri okuma hatası: çocuk koşmamakta, dalga gelmektedir.", "D": "Veri okuma hatası: 1. karede kale küçüktür."},
      beceri="olay akışı", mantik="K9 D/Y", **V("V08")))
    S.append(Q("K", ["görselli", "eşleştirme"], "resim",
      "Sınıf kitaplığındaki dört kitabın başlıkları şunlardır: \"Kumdan Kalemiz\", \"Karlar Düşerken\", \"Şah Mat!\", \"Ebe Kim?\". Resimler bu kitapların kapaklarından alınmıştır.\n\n<b>Başlıklar ve resimler aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
      ["Kumdan Kalemiz: 1 · Karlar Düşerken: 2 · Şah Mat!: 3 · Ebe Kim?: 4", "Kumdan Kalemiz: 1 · Karlar Düşerken: 2 · Şah Mat!: 4 · Ebe Kim?: 3", "Kumdan Kalemiz: 2 · Karlar Düşerken: 1 · Şah Mat!: 3 · Ebe Kim?: 4", "Kumdan Kalemiz: 3 · Karlar Düşerken: 2 · Şah Mat!: 1 · Ebe Kim?: 4"], "A",
      "Başlıktaki anahtar sözcük (kum, kar, şah mat, ebe) resimdeki ortam ve oyunla eşleştirilir.",
      "1'de sahilde kum oyunu, 2'de kardan adam, 3'te satranç, 4'te ağaca dönük ebe ve saklanan çocuk vardır.",
      "Doğru eşleştirme A'dadır.",
      {"B": "Veri okuma hatası: satranç 3'te, saklambaç 4'tedir.", "C": "Veri okuma hatası: kum ile kar karıştırılmıştır.", "D": "Veri okuma hatası: kum ile satranç karıştırılmıştır."},
      beceri="başlık–resim", mantik="K6 eşleştirme", **V("V12")))
    S.append(Q("O", ["görselli", "başlık"], "resim",
      "Dört resim, oyunlarla ilgili bir öykü kitabının bölümlerinden alınmıştır.\n\n<b>Kitabın tamamına en uygun başlık hangisi olabilir?</b>",
      ["Her Yerde Bir Oyun Var", "Kardan Adamın Sırrı", "Satranç Öğreniyorum", "Deniz Kenarında Bir Gün"], "A",
      "Birden çok görselin ortak başlığı, hepsinin ortak noktasını kapsamalıdır.",
      "Resimlerde sahilde, karda, sınıfta ve bahçede farklı oyunlar oynanmaktadır; ortak nokta her yerde oyun oynanabilmesidir.",
      "En uygun başlık A'dır.",
      {"B": "Eksik adım: yalnız 2. resmi kapsar.", "C": "Eksik adım: yalnız 3. resmi kapsar.", "D": "Eksik adım: yalnız 1. resmi kapsar."},
      beceri="ortak başlık", mantik="Tip3b başlık bulma", **V("V12")))
    S.append(Q("Z", ["grafikli", "karar", "uzun şıklı"], "grafik",
      "Okul kütüphanecisi 5-A öğrencilerine \"Kitap seçerken ilk neye bakıyorsunuz?\" diye sordu ve sonuçları grafiğe döktü. Yeni gelen kitapları vitrine dizecek.\n\n<b>Grafiğe göre kütüphanecinin vereceği en uygun karar hangisidir?</b>",
      ["Kitapları kapakları ve başlıkları görünecek biçimde, önü dönük dizmek", "Kitapları yalnızca sırtları görünecek biçimde yan yana dizmek", "Kitapları arka kapakları görünecek biçimde ters çevirmek", "Kitapları yazarlarının adına göre kutulara koymak"], "A",
      "Karar, grafikte en yüksek değerleri alan seçeneklere göre verilir.",
      "Öğrencilerin 11'i kapak resmine, 8'i başlığa bakmaktadır; bu iki öge en çok bakılan ögelerdir.",
      "En uygun karar A'dır.",
      {"B": "Ters ilişki: kapak resmi görünmez olur.", "C": "Veri okuma hatası: arka kapak yazısına yalnız 5 öğrenci bakmaktadır.", "D": "Veri okuma hatası: yazarın adı en az bakılan ögedir (2)."},
      beceri="grafik + karar", mantik="Tip3k karar", **V("G01")))
    S.append(Q("Z", ["grafikli", "öncüllü"], "grafik",
      "Kütüphanecinin hazırladığı grafiği inceleyen Ayşe şu yargılara vardı:\nI. Öğrencilerin en çok baktığı öge bir görseldir.\nII. Başlığa bakanlar, arka kapak yazısına bakanlardan 3 kişi fazladır.\nIII. Yazarın adına bakanların sayısı, başlığa bakanların yarısıdır.\n\n<b>Ayşe'nin yargılarından hangileri grafiğe göre doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Grafik yargıları sütun değerleri okunup karşılaştırılarak sınanır.",
      "En çok bakılan öge kapak resmidir (11), yani bir görseldir (I doğru). 8 − 5 = 3 (II doğru). Yazarın adı 2'dir; 8'in yarısı 4'tür (III yanlış).",
      "Doğru yargılar I ve II'dir.",
      {"A": "Eksik adım: II'deki fark hesaplanmamıştır.", "C": "Veri okuma hatası: III yanlıştır.", "D": "Veri okuma hatası: 2, 8'in yarısı değildir."},
      beceri="grafik okuma", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "belge"], "belge",
      "Okul gazetesinin ekim sayısındaki bir haberin başlığı, ara başlığı ve fotoğrafı görülmektedir.\n\n<b>Bu haberde en çok ne anlatılması beklenir?</b>",
      ["Okulda yapılan satranç turnuvasının final maçı", "Satrancın tarihi ve kuralları", "Okul bahçesinde oynanan oyunlar", "Ekim ayında okulda yapılan gezi"], "A",
      "Haberin içeriği başlık, ara başlık ve fotoğraftan tahmin edilir.",
      "Başlık \"Satranç Turnuvasında Heyecan\", ara başlık \"Final maçı üç saat sürdü, kazanan son hamlede belli oldu\"dur; fotoğrafta satranç oynayan iki öğrenci vardır.",
      "Haberde turnuvanın final maçı anlatılacaktır.",
      {"B": "Doğru ama ilgisiz: başlık bir olayı haber verir, bilgi metni değildir.", "C": "Eksik adım: ara başlık dikkate alınmamıştır.", "D": "Doğru ama ilgisiz: haberde gezi ipucu yoktur."},
      beceri="haber başlığı", mantik="K2 içerik tahmini", **V("V09")))
    S.append(Q("O", ["görselli", "belge", "D/Y"], "belge",
      "Haberi okumadan önce sınıfta, haberde yer alabilecek bilgiler konuşuldu. Bu bilgilerin haberde beklenip beklenmediği doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Haberde final maçının ne kadar sürdüğü yer alır.\n2. Haberde turnuvayı kimin kazandığı yer alır.\n3. Haberde satrancın hangi ülkede, hangi yıl bulunduğu ayrıntılı olarak anlatılır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – D – Y", "D – Y – D", "Y – D – Y", "D – D – D"], "A",
      "Haberin içeriğine yönelik tahminler başlık ve ara başlıktaki bilgilere dayanır.",
      "Ara başlıkta finalin üç saat sürdüğü (1) ve kazananın son hamlede belli olduğu (2) söylenir; satrancın tarihine dair bir ipucu yoktur (3).",
      "Doğru sıra D – D – Y'dir.",
      {"B": "Veri okuma hatası: ara başlık kazanandan söz eder.", "C": "Veri okuma hatası: süre ara başlıkta vardır.", "D": "Aşırı genelleme: haber, satrancın tarihini anlatmaz."},
      beceri="haber başlığı", mantik="K9 D/Y", **V("V09")))
    S.append(Q("Z", ["görselli", "belge", "uzun şıklı"], "belge",
      "Haberin ara başlığı \"Final maçı üç saat sürdü, kazanan son hamlede belli oldu\" biçimindedir.\n\n<b>Bu ara başlıktan hareketle hangi tahmin yapılabilir?</b>",
      ["Final maçı iki oyuncu arasında çok çekişmeli geçmiştir.", "Final maçını kazanan oyuncu rakibini birkaç hamlede kolayca yenmiştir.", "Turnuva yağmur nedeniyle başka bir güne ertelenmiştir.", "Turnuvaya okuldan hiç öğrenci katılmamıştır."], "A",
      "Ara başlıktaki sözcükler, metnin ayrıntıları hakkında ipucu verir.",
      "Maçın üç saat sürmesi ve kazananın ancak son hamlede belli olması, iki oyuncunun da çok güçlü olduğunu ve maçın çekişmeli geçtiğini düşündürür.",
      "Yapılabilecek tahmin A'dır.",
      {"B": "Ters ilişki: \"üç saat\" ve \"son hamle\" kolay bir galibiyetle çelişir.", "C": "Doğru ama ilgisiz: erteleme ipucu yoktur.", "D": "Ters ilişki: fotoğrafta öğrenciler oynamaktadır."},
      beceri="ara başlıktan tahmin", mantik="Tip3c tahmin", **V("V09")))
    S.append(Q("K", ["görselli", "belge", "karar"], "belge",
      "Can, yağmurlu bir pazar günü evde kardeşiyle oynayabileceği bir oyun arıyor. Elindeki kitabın içindekiler sayfası görülmektedir.\n\n<b>Can okumaya kaçıncı sayfadan başlamalıdır?</b>",
      ["41", "7", "58", "77"], "A",
      "İçindekiler sayfasındaki bölüm adları, bölümlerin içeriğini tahmin etmeyi sağlar.",
      "3. bölümün adı \"Evde Yağmurlu Gün Oyunları\"dır ve 41. sayfada başlar.",
      "Can 41. sayfadan başlamalıdır.",
      {"B": "Doğru ama ilgisiz: sokakta oynanan oyunlar evde ve yağmurda oynanamaz.", "C": "Doğru ama ilgisiz: takım sporları evde iki kişiyle oynanmaz.", "D": "Karıştırılan kavram: bu bölüm yeni oyun tasarlamayı anlatır."},
      beceri="içindekiler", mantik="Tip3k karar", sabit_sira=True, **V("V10")))
    S.append(Q("Z", ["görselli", "belge", "eşleştirme"], "belge",
      "Üç öğrenci aynı kitabın farklı bölümlerini okuyacaktır:\n• Elif, dedesinin çocukken oynadığı oyunları merak ediyor.\n• Ali, mahallede bir futbol takımı kurmak istiyor.\n• Zeynep, kendine ait yeni bir oyun icat etmek istiyor.\n\n<b>Öğrencilerin okumaya başlayacakları sayfalar sırasıyla hangisidir?</b>",
      ["Elif: 23 · Ali: 58 · Zeynep: 77", "Elif: 7 · Ali: 58 · Zeynep: 77", "Elif: 23 · Ali: 7 · Zeynep: 41", "Elif: 41 · Ali: 23 · Zeynep: 77"], "A",
      "Her okurun amacı, bölüm adındaki anahtar sözcükle eşleştirilir.",
      "\"Dedemizin Ninemizin Oyunları\" 23'te, \"Takımla Oynanan Spor Oyunları\" 58'de, \"Kendi Oyununu Tasarla\" 77'de başlar.",
      "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: 7. sayfa sokak oyunlarıdır; eski oyunlar 23'tedir.", "C": "Karıştırılan kavram: Ali'ye takım oyunları, Zeynep'e tasarım bölümü uyar.", "D": "Karıştırılan kavram: Elif ile Ali'nin bölümleri karışmıştır."},
      beceri="içindekiler", mantik="K6 eşleştirme", **V("V10")))
    S.append(Q("O", ["görselli", "belge", "olumsuz"], "belge",
      "Ada, kitabın içindekiler sayfasına bakarak kitapta neler bulabileceğini tahmin etti.\n\n<b>İçindekiler sayfasına göre bu kitapta aşağıdakilerden hangisinin bulunması <u>beklenmez</u>?</b>",
      ["Mendil kapmaca, birdirbir gibi eski oyunlar", "Basketbol, voleybol gibi takım oyunları", "Evde oynanabilecek kelime ve kâğıt oyunları", "Oyuncak fabrikalarında çalışan işçilerin anıları"], "D",
      "İçindekiler sayfasındaki bölüm adları, kitabın kapsamını gösterir.",
      "Bölümler sokak oyunları, eski oyunlar, evde oynanan oyunlar, takım oyunları ve oyun tasarlama üzerinedir; fabrika ya da işçi anısı yoktur.",
      "Beklenmeyen içerik D'dir.",
      {"A": "Doğru görünen yanlış sanma: 2. bölüme uyar.", "B": "Doğru görünen yanlış sanma: 4. bölüme uyar.", "C": "Doğru görünen yanlış sanma: 3. bölüme uyar."},
      beceri="içindekiler", mantik="K3 olumsuz", **V("V10")))
    S.append(Q("K", ["görselli", "belge"], "belge",
      "Şehirdeki kültür merkezinin girişine resimdeki afiş asılmıştır.\n\n<b>Afişteki başlık ve resme göre oyunun konusu en çok hangisi olabilir?</b>",
      ["Bir oyuncakçı ustanın kuklalarıyla ilgili gizli bir yanının ortaya çıkması", "Bir futbol takımının şampiyonluk mücadelesi", "Bir ailenin deniz tatili", "Bir öğrencinin sınav hazırlığı"], "A",
      "Afişteki başlık ve resim, gösterinin konusunu tahmin etmeyi sağlar.",
      "Başlık \"Oyuncakçı Ustanın Sırrı\"dır; resimde usta ve iple oynatılan bir kukla vardır.",
      "Konu A'dır.",
      {"B": "Doğru ama ilgisiz: afişte spor ipucu yoktur.", "C": "Doğru ama ilgisiz: deniz ipucu yoktur.", "D": "Doğru ama ilgisiz: okul ipucu yoktur."},
      beceri="afiş", mantik="K2 içerik tahmini", **V("V11")))
    S.append(Q("O", ["görselli", "belge", "hata bulma"], "belge",
      "Ada afişi okuduktan sonra arkadaşına şu mesajı gönderdi:\n(1) 17 Ekim Cumartesi günü tiyatroya gidiyoruz.\n(2) Oyun saat 14.00'te başlayacak.\n(3) Oyun Kültür Merkezi Büyük Salon'da oynanacak.\n(4) Oyunun adı \"Oyuncakçı Ustanın Sırrı\".\n\n<b>Ada'nın mesajındaki numaralı cümlelerden hangisi afişle çelişir?</b>",
      ["1", "2", "3", "4"], "C",
      "Afişteki bilgi aktarılırken her ayrıntı afişle karşılaştırılmalıdır.",
      "Afişte yer olarak \"Kültür Merkezi Küçük Salon\" yazar.",
      "Çelişen cümle 3'tür.",
      {"A": "Doğru görünen yanlış sanma: tarih ve gün afişle aynıdır.", "B": "Doğru görünen yanlış sanma: saat afişle aynıdır.", "D": "Doğru görünen yanlış sanma: ad afişle aynıdır."},
      beceri="afiş", mantik="K10 hata bulma", sabit_sira=True, **V("V11")))
    S.append(Q("K", ["görselli", "belge"], "belge",
      "Resimde bir kitabın arka kapağı görülmektedir.\n\n<b>Arka kapaktaki tanıtım yazısında okurun merakını uyandırmak için hangisi yapılmıştır?</b>",
      ["Kitabın sonunu söylemeden okura bir soru sorulmuştur.", "Kitabın bütün olayları sonuna kadar özetlenmiştir.", "Yazarın hayatı ayrıntılı olarak anlatılmıştır.", "Uçurtma yapımının adımları sırayla verilmiştir."], "A",
      "Arka kapak yazıları, okura sorunu tanıtıp sonunu söylemeyerek merak uyandırır.",
      "Yazı \"İki arkadaş pes edecek mi, yoksa yeni bir yol mu bulacak?\" sorusuyla biter; sonuç söylenmez.",
      "Merak, sonu söylenmeyen bir soruyla uyandırılmıştır.",
      {"B": "Ters ilişki: kitabın sonu söylenmemiştir.", "C": "Doğru ama ilgisiz: yazar hakkında bilgi yoktur.", "D": "Doğru ama ilgisiz: yapım adımları verilmemiştir."},
      beceri="arka kapak", mantik="Tip3b amaç", **V("V13")))
    S.append(Q("Z", ["görselli", "belge", "öncüllü"], "belge",
      "Arka kapaktaki tanıtım yazısını okuyan öğrenciler kitapla ilgili şu tahminleri yaptı:\nI. Kitapta bir sorun ve bu sorunu çözmek için gösterilen çaba anlatılacaktır.\nII. Uçurtma yarışması kitaptaki olayların önemli bir parçasıdır.\nIII. Kitabın sonunda iki arkadaş yarışmayı kesinlikle kazanacaktır.\n\n<b>Hangi tahminler arka kapakla desteklenir?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Tahmin, metindeki ipuçlarına dayanmalı; metnin söylemediği bir sonucu kesin gibi sunmamalıdır.",
      "Yazıda uçurtmanın paramparça olması (sorun) ve \"yeni bir yol mu bulacak?\" sorusu (çaba) vardır; yarışmadan söz edilir. Sonuç ise söylenmez.",
      "Desteklenen tahminler I ve II'dir.",
      {"A": "Eksik adım: yarışma yazıda geçer.", "C": "Aşırı genelleme: sonuç söylenmemiştir; \"kesinlikle\" denemez.", "D": "Aşırı genelleme: III desteklenmez."},
      beceri="arka kapak", mantik="K1 öncüllü", sabit_sira=True, **V("V13")))
    S.append(Q("K", ["görselli", "tahmin"], "resim",
      "Bir öykü kitabındaki resim aşağıdadır.\n\n<b>Öykünün devamında en çok ne olması beklenir?</b>",
      ["Taş ilk kareye düşer, Can seksek oynamaya başlar.", "Taş havada kalır, hiç yere düşmez.", "Can taşı bırakıp eve gider.", "Taş kareleri aşıp bahçe duvarının ötesine uçar."], "A",
      "Tahmin, görseldeki hareketin yönüne ve oyunun bilinen kurallarına göre yapılır.",
      "Can sekseğin başında durmaktadır; attığı taş kesik çizgiyle gösterilen yolda ilk kareye doğru gitmektedir.",
      "Beklenen olay A'dır.",
      {"B": "Ters ilişki: havaya atılan taş yere düşer.", "C": "Doğru ama ilgisiz: oyun yeni başlamaktadır.", "D": "Veri okuma hatası: taşın yolu ilk kareye iner."},
      beceri="sonra ne olacak", mantik="Tip3c tahmin", **V("V14")))
    S.append(Q("O", ["görselli", "görüş"], "resim",
      "Seksek resmini inceleyen üç öğrenci şunları söyledi:\nSelin: \"Can, oyuna başlamak için taşını ilk kareye atmış.\"\nKerem: \"Taş kareye düşünce Can tek ayak üstünde sekmeye başlayabilir.\"\nAda: \"Can, taşı ağaçtaki bir meyveyi düşürmek için atmış.\"\n\n<b>Hangi öğrencilerin söyledikleri resimle desteklenir?</b>",
      ["Yalnız Selin", "Selin ve Kerem", "Kerem ve Ada", "Selin, Kerem ve Ada"], "B",
      "Görselden yapılan tahmin, görseldeki ipuçlarıyla ve olayın doğal akışıyla uyumlu olmalıdır.",
      "Resimde seksek kareleri ve ilk kareye giden taş vardır; ağaç ya da meyve yoktur.",
      "Desteklenen sözler Selin'in ve Kerem'indir.",
      {"A": "Eksik adım: Kerem'in tahmini oyunun doğal akışına uyar.", "C": "Veri okuma hatası: resimde ağaç yoktur.", "D": "Veri okuma hatası: Ada'nın sözü desteklenmez."},
      beceri="sonra ne olacak", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V14")))
    S.append(Q("K", ["görselli", "belge"], "belge",
      "Okul panosunda resimdeki ilan asılıdır.\n\n<b>İlanın yazılma amacı nedir?</b>",
      ["Kaybolan bir topu bulmak", "Yeni bir top satmak", "Futbol takımına oyuncu aramak", "Teneffüs saatlerini duyurmak"], "A",
      "İlanın amacı, başlığından ve içindeki bilgilerden çıkarılır.",
      "Başlık \"KAYIP!\"tır; topun kaybolduğu yer, ayırt edici işareti ve bulunca nereye götürüleceği yazılıdır.",
      "Amaç kaybolan topu bulmaktır.",
      {"B": "Doğru ama ilgisiz: satış bilgisi yoktur.", "C": "Doğru ama ilgisiz: takım ya da oyuncu bilgisi yoktur.", "D": "Doğru ama ilgisiz: saat bilgisi yoktur."},
      beceri="ilan", mantik="K2 amaç", **V("V15")))
    S.append(Q("Z", ["görselli", "belge", "çok sütunlu"], "belge",
      "Bahçede bir futbol topu bulan Defne, panodaki ilanı okudu.\n\n<b>Defne topun Emre'nin olup olmadığını nasıl anlar ve topu nereye götürmelidir?</b>",
      ["Nasıl anlar: üzerinde mavi kalemle yazılmış E. Y. harflerinden · Nereye: 5-B sınıfına ya da nöbetçi öğretmene", "Nasıl anlar: topun renginden · Nereye: 5-B sınıfına ya da nöbetçi öğretmene", "Nasıl anlar: üzerinde mavi kalemle yazılmış E. Y. harflerinden · Nereye: okul müdürüne", "Nasıl anlar: topun büyüklüğünden · Nereye: Emre'nin evine"], "A",
      "İlandaki bilgiler soruyla ilgili bölümlerine göre ayrı ayrı okunur.",
      "İlanda \"Topun üzerinde mavi kalemle adımın baş harfleri yazılı: E. Y.\" ve \"5-B sınıfına ya da nöbetçi öğretmene versin\" yazar.",
      "Doğru bilgiler A'dadır.",
      {"B": "Veri okuma hatası: ilanda renk değil baş harfler ayırt edicidir.", "C": "Eksik adım: ikinci bilgi ilanla uyuşmaz.", "D": "Veri okuma hatası: iki bilgi de ilanda yoktur."},
      beceri="ilan", mantik="K5 çok sütunlu", **V("V15")))
    S.append(Q("O", ["grafikli", "bağlam"], "grafik",
      "Öğretmen \"Kayıp Uçurtma\" kitabının kapağını gösterdi. Kapakta ağacın dalına takılmış bir uçurtma ve ağacın yanında uçurtmaya bakan bir kız vardır. Öğrencilerin kitabın konusuna dair tahminleri grafikte verilmiştir.\n\n<b>Kapaktaki resimle en uyumlu tahmini kaç öğrenci yapmıştır?</b>",
      ["12", "6", "4", "3"], "A",
      "Grafikteki tahminler, kapaktaki ipucuyla karşılaştırılır; ipucuyla en uyumlu olanın değeri okunur.",
      "Kapakta uçurtma ağaca takılıdır; bu, \"Uçurtma ağaçta kalır\" tahminiyle uyuşur ve bu tahmini 12 öğrenci yapmıştır.",
      "Cevap 12'dir.",
      {"B": "Karıştırılan kavram: rüzgârın uçurtmayı uzağa götürmesi kapakla uyuşmaz.", "C": "Karıştırılan kavram: kapakta yırtık ipucu yoktur.", "D": "Karıştırılan kavram: kapakta çalınma ipucu yoktur."},
      beceri="tahmin + grafik", mantik="K2 grafikten tahmin", sabit_sira=True, **V("G02")))
    S.append(Q("Z", ["grafikli", "hata bulma"], "grafik",
      "Selin, tahmin grafiği hakkında şu raporu yazdı:\n(1) Toplam 25 öğrenci tahminde bulundu.\n(2) En az yapılan tahmin \"Uçurtma çalınır\" tahminidir.\n(3) \"Rüzgâr uçurtmayı uzağa götürür\" tahmini, \"Uçurtma yırtılır\" tahmininin iki katıdır.\n(4) En çok yapılan tahmin, kapaktaki resimle en uyumlu tahmindir.\n\n<b>Selin'in raporundaki numaralı cümlelerden hangisi yanlıştır?</b>",
      ["1", "2", "3", "4"], "C",
      "Rapordaki her cümle grafikteki değerlerle tek tek karşılaştırılır.",
      "12 + 6 + 4 + 3 = 25 (1 doğru). En az 3'tür (2 doğru). 6, 4'ün iki katı değildir (3 yanlış). En çok yapılan tahmin (12) uçurtmanın ağaçta kalmasıdır ve kapakla uyuşur (4 doğru).",
      "Yanlış cümle 3'tür.",
      {"A": "Doğru görünen yanlış sanma: toplam 25'tir.", "B": "Doğru görünen yanlış sanma: en küçük değer 3'tür.", "D": "Doğru görünen yanlış sanma: kapakta uçurtma ağaca takılıdır."},
      beceri="grafik okuma", mantik="K10 hata bulma", sabit_sira=True, **V("G02")))
    S.append(Q("K", ["başlık", "bağlam"], "metin",
      "Kerem, okuma saatinde \"Ninemin Sandığındaki Mektup\" adlı bir öykü okuyacak.\n\n<b>Başlığa göre bu öyküde en çok ne anlatılması beklenir?</b>",
      ["Eski bir mektubun bulunmasıyla ortaya çıkan bir aile anısı", "Postanelerin nasıl çalıştığı", "Sandık yapımında kullanılan ağaçlar", "Bir futbol maçının heyecanı"], "A",
      "Başlıktaki sözcükler (nine, sandık, mektup) öykünün konusu için ipucudur.",
      "Başlık bir ninenin sandığında saklanan mektuptan söz eder; bu, geçmişe ait bir aile anısını düşündürür.",
      "Beklenen içerik A'dır.",
      {"B": "Eksik adım: yalnız \"mektup\" sözcüğüne bakılmış, öykü olduğu unutulmuştur.", "C": "Eksik adım: yalnız \"sandık\" sözcüğüne bakılmıştır.", "D": "Doğru ama ilgisiz: başlıkta spor ipucu yoktur."},
      beceri="başlıktan tahmin", mantik="Tip3b başlıktan tahmin"))
    S.append(Q("O", ["sıralama"], "metin",
      "Öğretmen, bir kitabı okumadan önce ve okurken tahmin yapmanın adımlarını tahtaya karışık yazdı:\nI. Başlığı ve kapak resmini incelerim.\nII. Okurken tahminlerimi kontrol eder, gerekirse değiştiririm.\nIII. Arka kapaktaki tanıtım yazısını okurum.\nIV. Kitabı bitirince tahminlerimi olanlarla karşılaştırırım.\n\n<b>Adımların doğru sırası hangisidir?</b>",
      ["I – III – II – IV", "III – I – IV – II", "I – II – III – IV", "II – I – III – IV"], "A",
      "Tahmin, okumadan önce (kapak, arka kapak), okurken (kontrol) ve okuduktan sonra (karşılaştırma) aşamalarında sürer.",
      "Önce ön kapak (I), sonra arka kapak (III) incelenir; okurken tahminler kontrol edilir (II); en sonda karşılaştırma yapılır (IV).",
      "Doğru sıra I – III – II – IV'tür.",
      {"B": "Ters ilişki: okurken yapılan kontrol, okuduktan sonraki karşılaştırmadan önce gelir.", "C": "Eksik adım: arka kapak okumadan önce incelenir.", "D": "Ters ilişki: okurken yapılan kontrol başa alınmıştır."},
      beceri="tahmin aşamaları", mantik="K7 sıralama"))
    S.append(Q("O", ["düzeltme", "uzun şıklı"], "metin",
      "Ali, okuyacağı \"Denizaltındaki Gizli Şehir\" adlı kitap için şu tahmini yazdı:\n\"Kitabın adına bakılırsa kitapta kesinlikle denizin altında bir şehir keşfeden kahramanların maceraları anlatılacak.\"\n\n<b>Öğretmen Ali'nin cümlesini nasıl düzeltmesini önermiş olabilir?</b>",
      ["\"kesinlikle\" yerine \"büyük olasılıkla\" yazmalısın; çünkü okumadan önce yapılan tahmin kesin değildir.", "\"denizin altında\" yerine \"dağların tepesinde\" yazmalısın; çünkü başlıkla daha uyumludur.", "\"kahramanların\" sözcüğünü çıkarmalısın; çünkü kitaplarda kahraman olmaz.", "Cümleyi hiç değiştirmemelisin; çünkü tahminler her zaman doğru çıkar."], "A",
      "Okuma öncesi tahmin bir olasılık bildirir; kesinlik bildiren sözcüklerle anlatılmaz.",
      "Ali'nin tahmini başlıkla uyumludur; yalnız \"kesinlikle\" sözcüğü tahmini kesin bir bilgi gibi sunmaktadır.",
      "Düzeltme A'dadır.",
      {"B": "Ters ilişki: başlıkla çelişen bir değişikliktir.", "C": "Doğru ama ilgisiz: hatanın kaynağı bu sözcük değildir.", "D": "Aşırı genelleme: tahminler yanlış çıkabilir."},
      beceri="tahminin dili", mantik="Tip3d düzeltme"))
    S.append(Q("Z", ["bağlam"], "metin",
      "Bir çocuk dergisindeki yazının yalnızca ara başlıkları okunabiliyor:\n• Bir Taş, Bir Tebeşir\n• Kareleri Nasıl Çizelim?\n• Taşı Atıp Tek Ayakla Sekelim\n• Çizgiye Basan Sırasını Kaybeder\n\n<b>Ara başlıklara göre bu yazının konusu en çok hangisidir?</b>",
      ["Sekseğin nasıl oynandığı", "Tebeşirin nasıl üretildiği", "Taşların doğada nasıl oluştuğu", "Okul bahçelerinin nasıl tasarlandığı"], "A",
      "Ara başlıklar birlikte değerlendirildiğinde yazının ana konusu tahmin edilir.",
      "Taş, tebeşir, kare çizme, tek ayakla sekme ve çizgiye basma kuralı sekseğin malzemelerini ve kurallarını anlatır.",
      "Yazının konusu sekseğin nasıl oynandığıdır.",
      {"B": "Eksik adım: yalnız ilk ara başlıktaki \"tebeşir\"e bakılmıştır.", "C": "Eksik adım: yalnız \"taş\" sözcüğüne bakılmıştır.", "D": "Eksik adım: yalnız kare çizme ara başlığına bakılmıştır."},
      beceri="ara başlıktan tahmin", mantik="K2 içerik tahmini"))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "D/Y"], "resim",
      "\"Kayıp Uçurtma\" kitabının kapağıyla ilgili şu cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Kapakta yağmur yağmaktadır.\n2. Kitabın yazarı Elif Kaya'dır.\n3. Kapakta uçurtma bir ağacın dalına takılmıştır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["Y – D – D", "D – D – Y", "Y – Y – D", "Y – D – Y"], "A",
      "Kapaktaki yazılı ve görsel bilgiler ayrı ayrı okunur.",
      "Kapakta gökyüzü açıktır, yağmur yoktur (Y); yazar Elif Kaya'dır (D); uçurtma ağaca takılıdır (D).",
      "Doğru sıra Y – D – D'dir.",
      {"B": "Veri okuma hatası: yağmur yoktur, uçurtma ağaca takılıdır.", "C": "Veri okuma hatası: yazar adı kapakta yazılıdır.", "D": "Veri okuma hatası: uçurtma ağaca takılıdır."},
      beceri="kapak okuma", mantik="K9 D/Y", **V("V01")))
    S.append(Q("O", ["görselli", "görüş"], "resim",
      "\"Gece Canlanan Oyuncaklar\" kitabının kapağına bakan üç öğrenci şunları söyledi:\nSelin: \"Penceredeki ay ve karanlık oda, olayların gece geçeceğini düşündürüyor.\"\nKerem: \"Yerdeki bebek ve top, oyuncakların raftan inip canlandığını düşündürüyor.\"\nAda: \"Bu kitap, oyuncakların nasıl temizleneceğini anlatan bir rehberdir.\"\n\n<b>Hangi öğrencilerin söyledikleri kapakla desteklenir?</b>",
      ["Yalnız Selin", "Selin ve Kerem", "Kerem ve Ada", "Selin, Kerem ve Ada"], "B",
      "Tahmin, başlık ve kapak resmindeki ipuçlarına dayanmalıdır.",
      "Kapakta ay, karanlık oda, raftaki oyuncaklar ve yere inmiş bebekle top vardır; başlıkta \"canlanan\" sözcüğü geçer. Temizlikle ilgili ipucu yoktur.",
      "Desteklenen sözler Selin'in ve Kerem'indir.",
      {"A": "Eksik adım: Kerem'in tahmini de başlık ve resimle desteklenir.", "C": "Karıştırılan kavram: kitap bir rehber değil, hayalî bir öyküdür.", "D": "Aşırı genelleme: Ada'nın tahmini desteklenmez."},
      beceri="kapak + tür", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V04")))
    S.append(Q("Z", ["grafikli", "karar", "uzun şıklı"], "grafik",
      "Okul kütüphanesi koridora bir \"Ayın Kitabı\" panosu hazırlayacak. Kütüphaneci, 5-A'dan topladığı sonuçları gösteren grafiği inceledi.\n\n<b>Grafiğe göre panoya hangisi konursa en çok öğrencinin dikkati çekilir?</b>",
      ["Kitabın büyük boyutta basılmış renkli kapak resmi", "Kitabın arka kapağındaki tanıtım yazısının tamamı", "Kitabın yazarının adı ve kısa yaşam öyküsü", "Kitabın kaç sayfa olduğunu gösteren bir not"], "A",
      "Karar, grafikte en yüksek değeri alan ögeye göre verilir.",
      "Öğrencilerin en çoğu (11) kitap seçerken ilk olarak kapak resmine bakmaktadır.",
      "En uygun seçim A'dır.",
      {"B": "Veri okuma hatası: arka kapak yazısına 5 öğrenci bakmaktadır.", "C": "Veri okuma hatası: yazarın adı en az bakılan ögedir (2).", "D": "Doğru ama ilgisiz: sayfa sayısı grafikte yoktur."},
      beceri="grafik + karar", mantik="Tip3k karar", **V("G01")))
    S.append(Q("K", ["görselli", "başlık"], "resim",
      "Bir öykünün ilk sayfasındaki resim aşağıdadır. Öykünün adı henüz konmamıştır.\n\n<b>Resme göre öykünün adı en çok hangisi olabilir?</b>",
      ["Cama Giden Top", "Ali'nin Yeni Bisikleti", "Kar Tatili", "Dedemin Bahçesi"], "A",
      "Öykünün adı, resimde dikkati çeken olaydan tahmin edilir.",
      "Resimde Ali'nin vurduğu top hızla evin penceresine doğru gitmektedir.",
      "En uygun ad A'dır.",
      {"B": "Doğru ama ilgisiz: bisiklet yoktur.", "C": "Doğru ama ilgisiz: kar yoktur.", "D": "Doğru ama ilgisiz: dede ve bahçe ipucu yoktur."},
      beceri="resimden başlık", mantik="K2 başlık tahmini", **V("V05")))
    S.append(Q("O", ["görselli", "belge", "çok sütunlu"], "belge",
      "Zeynep, tiyatro afişini görünce annesine oyunun ne zaman ve nerede olduğunu söyledi.\n\n<b>Zeynep'in söylediği bilgiler aşağıdakilerin hangisinde doğru verilmiştir?</b>",
      ["Ne zaman: 17 Ekim Cumartesi, 14.00 · Nerede: Kültür Merkezi Küçük Salon", "Ne zaman: 17 Ekim Cumartesi, 14.00 · Nerede: Kültür Merkezi Büyük Salon", "Ne zaman: 14 Ekim Cumartesi, 17.00 · Nerede: Kültür Merkezi Küçük Salon", "Ne zaman: 17 Ekim Pazar, 14.00 · Nerede: Okul Spor Salonu"], "A",
      "Afişteki zaman ve yer bilgileri ayrı ayrı okunur.",
      "Afişte \"17 Ekim Cumartesi · 14.00\" ve \"Kültür Merkezi Küçük Salon\" yazar.",
      "Doğru bilgiler A'dadır.",
      {"B": "Veri okuma hatası: salon küçük salondur.", "C": "Veri okuma hatası: gün ve saat yer değiştirmiştir.", "D": "Veri okuma hatası: gün ve yer yanlıştır."},
      beceri="afiş", mantik="K5 çok sütunlu", **V("V11")))
    S.append(Q("O", ["görselli", "belge", "boşluk doldurma"], "belge",
      "Bahçede bir futbol topu bulan Ali, topu teslim ederken yanına şu notu bıraktı:\n\"Emre, topunu ① buldum. Üzerindeki ② harflerinden senin olduğunu anladım.\"\n\n<b>① ve ② yerine ilana göre sırasıyla hangileri gelmelidir?</b>",
      ["① bahçede · ② E. Y.", "① sınıfta · ② E. Y.", "① bahçede · ② 5-B", "① spor salonunda · ② E. E."], "A",
      "Boşluklar, ilandaki bilgilerle tutarlı olmalıdır.",
      "İlanda top \"teneffüste bahçede\" kaybolmuştur ve üzerinde \"E. Y.\" baş harfleri vardır.",
      "① bahçede, ② E. Y.",
      {"B": "Veri okuma hatası: top bahçede kaybolmuştur.", "C": "Karıştırılan kavram: 5-B, topun götürüleceği sınıftır.", "D": "Veri okuma hatası: iki bilgi de ilanla uyuşmaz."},
      beceri="ilan", mantik="K8 boşluk doldurma", **V("V15")))
    S.append(Q("Z", ["görselli", "belge", "öncüllü"], "belge",
      "\"Oyunların Kitabı\"nın içindekiler sayfasını inceleyen Kerem şu yargılara vardı:\nI. Kitabın ilk bölümü sokakta oynanan oyunlarla ilgilidir.\nII. Takımla oynanan spor oyunları bölümü 58. sayfada başlar.\nIII. \"Kendi Oyununu Tasarla\" bölümü kitabın son bölümüdür.\n\n<b>Kerem'in yargılarından hangileri doğrudur?</b>",
      ["Yalnız II", "I ve III", "II ve III", "I, II ve III"], "D",
      "İçindekiler sayfasında bölüm sırası, adı ve başladığı sayfa birlikte okunur.",
      "1. bölüm \"Sokakta Oynanan Oyunlar\"dır (I doğru); 4. bölüm 58. sayfada başlar (II doğru); 5. bölüm, yani son bölüm \"Kendi Oyununu Tasarla\"dır (III doğru).",
      "Üç yargı da doğrudur.",
      {"A": "Eksik adım: I ve III de doğrudur.", "B": "Eksik adım: II de doğrudur.", "C": "Eksik adım: I de doğrudur."},
      beceri="içindekiler", mantik="K1 öncüllü", sabit_sira=True, **V("V10")))
    S.append(Q("K", ["olumsuz"], "metin",
      "Öğretmen, öğrencilerden okumaya başlamadan önce metnin içeriğini tahmin etmelerini istedi.\n\n<b>Okumadan önce tahmin yapmak için aşağıdakilerden hangisinden <u>yararlanılmaz</u>?</b>",
      ["Metnin son paragrafını okuyup olayın nasıl bittiğini öğrenmek", "Metnin başlığını incelemek", "Metindeki resimlere bakmak", "Metindeki ara başlıkları okumak"], "A",
      "Okuma öncesi tahmin; başlık, görsel ve ara başlık gibi ipuçlarıyla yapılır; metnin sonunu okumak tahmin değildir.",
      "Sonu okuyan kişi tahmin yapmaz; olanı öğrenir.",
      "Yararlanılmayan yol A'dır.",
      {"B": "Doğru görünen yanlış sanma: başlık en önemli ipucudur.", "C": "Doğru görünen yanlış sanma: resimler içerik hakkında ipucu verir.", "D": "Doğru görünen yanlış sanma: ara başlıklar bölümlerin içeriğini gösterir."},
      beceri="tahmin yolları", mantik="K3 olumsuz"))
    S.append(Q("O", ["görselli", "düzeltme"], "resim",
      "Ece, resme bakarak şu tahmini yaptı:\n\"Defne'nin ayakkabıları yeni olduğu için ip atlarken hiç zorlanmayacak.\"\n\n<b>Ece'nin tahmini, resimdeki ipucuna göre nasıl düzeltilmelidir?</b>",
      ["\"Defne'nin bağcığı çözüldüğü için ipe takılıp tökezleyebilir.\"", "\"Defne'nin ipi kısa olduğu için hiç atlayamayacak.\"", "\"Defne'nin ayakkabıları büyük olduğu için çıkıp gidecek.\"", "\"Defne yağmur başladığı için oyunu bırakacak.\""], "A",
      "Tahmin, görselde özellikle gösterilen ipucuna dayanmalıdır.",
      "Resimde Defne'nin çözülmüş bağcığı daire içine alınarak dikkat çekilmiştir.",
      "Düzeltilmiş tahmin A'dır.",
      {"B": "Veri okuma hatası: ip, Defne'nin boyuna uygundur.", "C": "Doğru ama ilgisiz: ayakkabının büyüklüğüne ipucu yoktur.", "D": "Doğru ama ilgisiz: yağmur yoktur."},
      beceri="ayrıntıdan tahmin", mantik="Tip3d düzeltme", **V("V06")))
    S.append(Q("Z", ["görselli", "hata bulma"], "resim",
      "Can, resimle ilgili şu paragrafı yazdı:\n(1) Gökyüzünü kara bulutlar kaplamış.\n(2) Ben uçurtmamı uçurmaya devam ediyorum.\n(3) Elif, meyve sepetinin yanında oturuyor.\n(4) Güneş pırıl pırıl parladığına göre piknik akşama kadar sürecek.\n\n<b>Can'ın paragrafındaki numaralı cümlelerden hangisi resimle çelişen bir tahmin içerir?</b>",
      ["1", "2", "3", "4"], "D",
      "Tahmin, görseldeki ipuçlarıyla uyumlu olmalıdır.",
      "Gökyüzünde kara bulutlar vardır, güneş görünmemektedir; bu durum yağmur yağabileceğini düşündürür.",
      "Çelişen cümle 4'tür.",
      {"A": "Doğru görünen yanlış sanma: bulutlar resimde vardır.", "B": "Doğru görünen yanlış sanma: Can uçurtma uçurmaktadır.", "C": "Doğru görünen yanlış sanma: Elif sepetin yanında oturmaktadır."},
      beceri="ipucu–tahmin", mantik="K10 hata bulma", sabit_sira=True, **V("V07")))
    return SET, S


if __name__ == "__main__":
    sec = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
    for n, f in ((1, test01), (2, test02), (3, test03)):
        if n not in sec: continue
        SET, S = f(); dengele5(S)
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_O4", baslik_konu="Okuma Öncesi Tahmin")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
