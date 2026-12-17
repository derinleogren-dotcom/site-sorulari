"""T.O.5.3 · Okuma amacına ve materyale uygun strateji, yöntem ve teknik seçebilme · Test 01 (20) + Test 02 (20) + Test 03 (10).
Görselli sorularda kısa durum metni + bağlam görseli; doğru yöntem okuma amacından, ortamdan ve materyalin özelliğinden çıkarılır. Kullanım: python3 o3_testler.py [1 2 3]"""
import sys, json, os, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.O.5.3", "Okuma amacına ve materyalin özelliğine uygun okuma stratejisi, yöntemi ve tekniği seçebilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · okuma yöntem ve teknikleri"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.O.5.3/"
GK = "/mnt/project-files/gorseller/turkce/5/T.O.5.3/"
ETIKETLI = {"V11", "V14"}
TARIF = {
 "V01": "Sınıfta Ali kürsüdeki kitabı ayakta yüksek sesle okuyor (ses dalgaları); öğrenciler ve öğretmen dinliyor.",
 "V02": "Kütüphanede Emre, Defne ve Elif masalarda sessizce okuyor; duvarda üstü çizili hoparlör işareti.",
 "V03": "Parkta Zeynep ve Elif aynı kitabı paylaşıyor; biri okuyor (konuşma balonu).",
 "V04": "Can masada kitap ve defterle; büyütme dairesinde fosforlu kalemle çizilmiş satırlar.",
 "V05": "Otobüs durağında Defne sefer saatleri tablosunda tek kutucuğu buluyor; otobüs yaklaşıyor.",
 "V06": "Kütüphanede Emre okurken sözlüğü açmış; büyütme dairesinde kalın sözlük.",
 "V07": "Mutfakta Elif dört adımlı tarif kartıyla kek hamuru hazırlıyor.",
 "V08": "Şehirde aile haritayı açmış; Ali yolu gösteriyor.",
 "V09": "Kütüphanede Zeynep bilgisayar, ansiklopedi ve not kartlarıyla ödev hazırlıyor.",
 "V10": "Sınav: duvar saati sınavın bitmesine az kaldığını gösteriyor; Can'ın önünde uzun metin ve soru kâğıdı.",
 "V11": "İki resim: 1 büyük resimli ince kitap; 2 resimsiz, sık satırlı kalın kitap.",
 "V12": "Dede kahvaltıda gazete okuyor; büyütme dairesinde başlıklı gazete sayfası; nine.",
 "V13": "Trende Defne tabletinde e-kitap okuyor.",
 "V14": "Dört kare: 1 gazete, 2 sözlük, 3 tarif kartı, 4 harita.",
 "V15": "Öğretmen kitap kapağını gösteriyor; öğrencilerin başında soru işaretleri.",
 "G01": "Sütun grafik, ders çalışırken en çok kullanılan okuma yöntemi: sessiz okuma 10, not alarak okuma 7, sesli okuma 4, göz gezdirme 3, eşli okuma 2.",
 "G02": "Sütun grafik, okurken en çok zorlanılan durum: bilmediğim kelimeler 9, okuduğumu unutuyorum 7, dikkatim dağılıyor 6, yavaş okuyorum 4.",
}

def _bar(ad, e, d, baslik, ymax, renk):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=renk, edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel("Öğrenci sayısı"); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False); plt.xticks(fontsize=10)
    fig.tight_layout(); fig.savefig(GK + f"T5_O3_{ad}.png", facecolor="white"); plt.close(fig)

def grafikler():
    _bar("G01", ["Sessiz\nokuma", "Not alarak\nokuma", "Sesli\nokuma", "Göz\ngezdirme", "Eşli\nokuma"], [10, 7, 4, 3, 2], "Ders çalışırken en çok kullandığınız okuma yöntemi", 12, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8", "#D9644A"])
    _bar("G02", ["Bilmediğim\nkelimeler", "Okuduğumu\nunutuyorum", "Dikkatim\ndağılıyor", "Yavaş\nokuyorum"], [9, 7, 6, 4], "Okurken en çok zorlandığınız durum", 11, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8"])
grafikler()

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.O.5.3", v, TARIF[v])
        if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.O.5.3", v, SET, etiket=(v in ETIKETLI)), "cizim": c}
    return SET, V

D01 = "Türkçe dersinde şiir dinletisi yapılacak. Öğretmen, Ali'den şiiri bütün sınıfın duyabileceği biçimde, vurgu ve tonlamaya dikkat ederek okumasını istedi."
D02 = "Okul kütüphanesinde Elif, Emre ve Defne kitaplarını okuyor. Duvardaki işarete uyarak kimseyi rahatsız etmeden, dudaklarını kıpırdatmadan okuyorlar."
D03 = "Zeynep ile Elif parkta aynı hikâye kitabını okumaya karar verdi. Zeynep bir sayfayı yüksek sesle okuyor, Elif dinliyor; sonraki sayfayı Elif okuyacak. Okudukları bölümler hakkında birbirlerine sorular da soruyorlar."
D04 = "Can, yarın yapılacak fen bilimleri sınavına hazırlanıyor. Ders kitabındaki önemli cümlelerin altını fosforlu kalemle çiziyor ve bunları defterine kısa notlar olarak yazıyor."
D05 = "Defne, otobüs durağındaki sefer tablosunda yalnızca kendi hattının saatini arıyor. Tablonun tamamını okumadan gözlerini hızla gezdirip aradığı saati buluyor."
D06 = "Emre, okuduğu kitapta anlamını bilmediği \"vefa\" kelimesiyle karşılaştı. Cümleden anlamını çıkaramayınca masasındaki sözlüğü açıp kelimeyi alfabetik sıraya göre aradı."
D07 = "Elif, annesinin verdiği tarif kartına bakarak kek hamuru hazırlıyor. Kartta dört adım var. Elif her adımı okuyup uyguluyor, bitirince bir sonraki adıma geçiyor."
D08 = "Ali ve ailesi gezmeye gittikleri şehirde müzeyi bulmak için şehir haritasını açtı. Ali, haritadaki işaretleri ve yolları inceleyerek gidecekleri yolu gösterdi."
D09 = "Zeynep, \"Türkiye'nin göçmen kuşları\" konulu ödevi için kütüphanede ansiklopediyi ve bilgisayardaki güvenilir siteleri inceliyor. Önemli bilgileri not kartlarına yazıyor ve her bilginin hangi kaynaktan alındığını belirtiyor."
D10 = "Türkçe sınavının bitmesine beş dakika kaldı. Can'ın önünde uzun bir metin ve iki soru var. Can, önce sorulara göz atıp sonra metinde yalnızca bu soruların cevaplarını aramaya karar verdi."
D11 = "Resimde iki kitap görülmektedir: 1. kitap büyük resimli, az yazılı, ince bir masal kitabıdır. 2. kitap resimsiz, sık satırlı, kalın bir bilgi kitabıdır."
D12 = "Dede sabah kahvaltısında gazeteyi masaya, önüne açtı. Bütün haberleri okumaya vakti yoktu; önce sayfalardaki büyük başlıklara göz gezdirdi, ilgisini çeken haberi seçip onu dikkatle okudu."
D13 = "Defne tren yolculuğunda tabletindeki e-kitabı okuyor. Yazıları gözünü yormayacak büyüklüğe getirebiliyor, bilmediği kelimelerin üstüne dokunarak anlamlarını görebiliyor."
D14 = "Resimde dört farklı okuma materyali görülmektedir: 1. gazete, 2. sözlük, 3. tarif kartı, 4. harita."
D15 = "Öğretmen, yeni okuyacakları kitabın kapağını gösterdi. Öğrenciler okumaya başlamadan önce \"Kahraman kim olabilir?\", \"Kapaktaki daire neyi anlatıyor?\" gibi sorular sordular. Okurken de bu soruların cevaplarını aradılar."
G1 = "Türkçe öğretmeni 5-A sınıfındaki 26 öğrenciye \"Ders çalışırken en çok hangi okuma yöntemini kullanıyorsunuz?\" diye sordu. Her öğrenci bir yöntem seçti. Sonuçlar grafikte verilmiştir."
G2 = "Okul kütüphanecisi kitap kulübündeki 26 öğrenciye \"Okurken en çok hangi durumda zorlanıyorsunuz?\" diye sordu. Her öğrenci bir durum seçti. Sonuçlar grafikte verilmiştir."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D01 + "\n\n<b>Ali bu amaca uygun olarak hangi okuma yöntemini kullanmalıdır?</b>",
      ["Sesli okuma", "Sessiz okuma", "Göz gezdirerek okuma", "Not alarak okuma"], "A",
      "Okuma yöntemi okuma amacına göre seçilir; bir metni başkalarına dinletmek için sesli okuma yapılır.", "Ali şiiri bütün sınıfa dinletecek, vurgu ve tonlamaya dikkat edecektir; resimde de sesin sınıfa yayıldığı görülür.", "Uygun yöntem sesli okumadır.",
      {"B": "Ters ilişki: sessiz okumada kimse dinleyemez.", "C": "Karıştırılan kavram: göz gezdirme bir bilgiyi hızla bulmak içindir.", "D": "Karıştırılan kavram: not almak ders çalışırken kullanılır."}, beceri="yöntem seçme", mantik="K2 yöntem seçme", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D01 + "\n\n<b>Ali'nin bu okumada dikkat etmesi gereken durumlardan biri aşağıdakilerden hangisi <u>değildir</u>?</b>",
      ["Dudaklarını kıpırdatmadan okumak", "Sesini bütün sınıfa duyurmak", "Noktalama işaretlerine uygun durmak", "Vurgu ve tonlamaya dikkat etmek"], "A",
      "Her okuma yönteminin kendine özgü kuralları vardır; sesli okumada sesin, vurgunun ve duruşların doğru kullanılması gerekir.", "Sesli okumada ses duyurulur, vurgu-tonlama ve noktalamaya uyulur. Dudakları kıpırdatmadan okumak sessiz okumanın kuralıdır.", "Dikkat edilmesi gerekmeyen A'dır.",
      {"B": "Doğru görünen yanlış sanma: şiir bütün sınıfa dinletilecektir.", "C": "Doğru görünen yanlış sanma: noktalamaya uymak sesli okumanın kuralıdır.", "D": "Doğru görünen yanlış sanma: metinde açıkça istenir."}, beceri="yöntem kuralı", mantik="K3 olumsuz", **V("V01")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D02 + "\n\n<b>Öğrencilerin kullandığı okuma yöntemi aşağıdakilerden hangisidir?</b>",
      ["Sessiz okuma", "Sesli okuma", "Eşli okuma", "Tahmin ederek okuma"], "A",
      "Okuma yöntemi ortama da uygun olmalıdır; kütüphane gibi ortak alanlarda sessiz okuma yapılır.", "Öğrenciler kimseyi rahatsız etmeden, dudaklarını kıpırdatmadan okumaktadır; duvardaki işaret de ses çıkarılmamasını ister.", "Kullanılan yöntem sessiz okumadır.",
      {"B": "Ters ilişki: ses çıkarılmamaktadır.", "C": "Karıştırılan kavram: öğrenciler birbirine okumaz.", "D": "Doğru ama ilgisiz: metinde tahminden söz edilmez."}, beceri="yöntem belirleme", mantik="K2 yöntem belirleme", **V("V02")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", D02 + "\n\nÜç öğrenci sessiz okuma hakkında şunları söyledi:\nSelin: \"Kütüphanede sessiz okunması, başkalarının dikkatini dağıtmamak içindir.\"\nKerem: \"Sessiz okumada göz, satırlarda sesli okumaya göre daha hızlı ilerleyebilir.\"\nAda: \"Kütüphanede şiir dinletisi provası yapmak için en uygun yöntem sessiz okumadır.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Selin", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Sessiz okuma ortak alanlarda başkalarını rahatsız etmemek ve hızlı okumak için uygundur; dinletide ise sesli okuma gerekir.", "Selin ve Kerem sessiz okumanın amacını ve yararını doğru anlatır. Şiir dinletisi provası sesli okuma ister (Ada yanlış).", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"B": "Eksik adım: Kerem'in söylediği de doğrudur.", "C": "Karıştırılan kavram: dinleti sesli okuma gerektirir.", "D": "Karıştırılan kavram: Ada'nın sözü yanlıştır."}, beceri="yöntem değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V02")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", D03 + "\n\n<b>Zeynep ile Elif'in kullandığı yöntem ve bu yöntemin bir yararı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Yöntem: eşli okuma · Yararı: okunan bölüm üzerine konuşarak anlamayı güçlendirmek", "Yöntem: sessiz okuma · Yararı: okunan bölüm üzerine konuşarak anlamayı güçlendirmek", "Yöntem: eşli okuma · Yararı: bir bilgiyi hızla bulmak", "Yöntem: göz gezdirme · Yararı: kitabı kısa sürede bitirmek"], "A",
      "Eşli okumada iki kişi sırayla okur ve okuduklarını birlikte konuşur.", "Zeynep ile Elif aynı kitabı sırayla yüksek sesle okuyup birbirine sorular sormaktadır.", "Doğru eşleşme A'dadır.",
      {"B": "Ters ilişki: kızlar sesli ve sırayla okur.", "C": "Karıştırılan kavram: hızla bilgi bulmak göz gezdirmenin amacıdır.", "D": "Karıştırılan kavram: hikâye kitabı tarama ile okunmaz."}, beceri="yöntem ve yararı", mantik="K5 çok sütunlu", **V("V03")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D04 + "\n\n<b>Can'ın kullandığı okuma tekniği aşağıdakilerden hangisidir?</b>",
      ["İşaretleyerek ve not alarak okuma", "Sesli okuma", "Eşli okuma", "Göz gezdirerek okuma"], "A",
      "Ders çalışırken önemli bilgilerin altını çizmek ve not almak, işaretleyerek ve not alarak okuma tekniğidir.", "Can önemli cümlelerin altını fosforlu kalemle çizer ve defterine kısa notlar alır; resimde de çizilmiş satırlar görülür.", "Teknik, işaretleyerek ve not alarak okumadır.",
      {"B": "Doğru ama ilgisiz: Can sesli okumaz.", "C": "Karıştırılan kavram: Can tek başına çalışır.", "D": "Karıştırılan kavram: Can metni dikkatle okur, taramaz."}, beceri="teknik belirleme", mantik="K2 teknik belirleme", **V("V04")))
    S.append(Q("Z", ["görselli", "metin", "çıkarım", "uzun şıklı"], "resim", D04 + "\n\n<b>Can'ın önemli cümlelerin altını çizip defterine not almasının en önemli yararı aşağıdakilerden hangisidir?</b>",
      ["Sınavdan önce önemli bilgileri kısa sürede yeniden gözden geçirebilmek", "Ders kitabının bütün sayfalarını renkli hâle getirerek süslemek", "Kitabı arkadaşlarına ödünç verdiğinde onların okumasını kolaylaştırmak", "Kitaptaki bütün cümleleri defterine aynen yazarak ezberlemek"], "A",
      "Bir tekniğin seçilme nedeni, okuma amacına ne katkı sağladığıdır.", "Can sınava hazırlanmaktadır; işaretlediği ve not aldığı bilgiler, sınavdan önce tekrar etmesini kolaylaştırır. Kısa notlar alır, her cümleyi yazmaz.", "En önemli yarar A'dır.",
      {"B": "Doğru ama ilgisiz: amaç süslemek değildir.", "C": "Doğru ama ilgisiz: metinde ödünç vermekten söz edilmez.", "D": "Ters ilişki: Can kısa notlar alır, her cümleyi yazmaz."}, beceri="tekniğin amacı", mantik="Tip3c çıkarım", **V("V04")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D05 + "\n\n<b>Defne'nin kullandığı okuma yöntemi aşağıdakilerden hangisidir?</b>",
      ["Göz gezdirerek (tarayarak) okuma", "Not alarak okuma", "Eşli okuma", "Sesli okuma"], "A",
      "Belirli bir bilgiyi hızla bulmak için metnin tamamı okunmaz, gözler metinde gezdirilir.", "Defne tablonun tamamını okumadan gözlerini gezdirip yalnızca kendi hattının saatini bulur.", "Yöntem göz gezdirerek okumadır.",
      {"B": "Doğru ama ilgisiz: Defne not almaz.", "C": "Karıştırılan kavram: Defne tek başınadır.", "D": "Doğru ama ilgisiz: tablo sesli okunmaz."}, beceri="yöntem belirleme", mantik="K2 yöntem belirleme", **V("V05")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", D05 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Defne tablonun bütün satırlarını tek tek okumuştur.\n2. Göz gezdirme, belirli bir bilgiyi hızla bulmak için kullanılır.\n3. Defne'nin okuma amacı, otobüsünün saatini öğrenmektir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["Y – D – D", "D – D – D", "Y – D – Y", "D – Y – D"], "A",
      "Okuma yöntemi okuma amacıyla birlikte değerlendirilir.", "Defne tablonun tamamını okumaz (1 Y). Göz gezdirme hızla bilgi bulmak içindir (2 D). Amacı kendi hattının saatini bulmaktır (3 D).", "Doğru sıra Y – D – D'dir.",
      {"B": "Ters ilişki: Defne tablonun tamamını okumaz.", "C": "Veri okuma hatası: Defne'nin amacı saati bulmaktır.", "D": "Ters ilişki: 1 yanlış, 2 doğrudur."}, beceri="yöntem ve amaç", mantik="K9 D/Y", **V("V05")))
    S.append(Q("Z", ["görselli", "metin", "sıralama"], "resim", D06 + "\n\nEmre'nin bilmediği bir kelimenin anlamını bulurken izlediği adımlar karışık verilmiştir:\nI. Kelimenin ilk harfine göre sözlüğün ilgili bölümünü açar.\nII. Kelimenin anlamını önce cümleden tahmin etmeye çalışır.\nIII. Sözlükteki anlamlardan cümleye uygun olanı seçer.\nIV. İkinci ve üçüncü harflere bakarak kelimeyi bulur.\n\n<b>Metne göre doğru sıralama hangisidir?</b>",
      ["II – I – IV – III", "I – II – IV – III", "II – IV – I – III", "I – IV – III – II"], "A",
      "Sözlük kullanma, bağlamdan tahminin yetmediği durumda alfabetik sıraya göre yapılan adım adım bir tekniktir.", "Emre önce cümleden anlamı çıkarmaya çalışır (II); olmayınca ilk harfin bölümünü açar (I), sonraki harflerle kelimeyi bulur (IV) ve cümleye uygun anlamı seçer (III).", "Sıra II – I – IV – III'tür.",
      {"B": "Ters ilişki: Emre sözlüğe tahmin işe yaramayınca başvurur.", "C": "Ters ilişki: önce ilk harfin bölümü açılır.", "D": "Eksik adım: tahmin sözlükten önce yapılır."}, beceri="sözlük kullanma", mantik="K7 sıralama", **V("V06")))
    S.append(Q("Z", ["görselli", "metin", "sözlük"], "resim", D06 + " Emre aynı gün okuduğu bir başka cümlede \"göz\" kelimesini gördü: \"Dolabın üst gözüne kitaplarımı yerleştirdim.\" Sözlükte bu kelimenin şu anlamlarını buldu:\ngöz: 1. Görme organı. 2. Dolap, çekmece gibi eşyalarda bölme. 3. Su kaynağı, pınar.\n\n<b>Emre, bu cümledeki \"göz\" kelimesi için sözlükteki anlamlardan hangisini seçmelidir?</b>",
      ["1. anlamı", "2. anlamı", "3. anlamı", "Hiçbirini"], "B",
      "Sözlükte birden çok anlam varsa, okunan cümleye uygun olan anlam seçilir.", "Cümlede kitaplar \"dolabın üst gözüne\" yerleştirilir; bu, dolaptaki bölme demektir.", "Seçilmesi gereken 2. anlamdır.",
      {"A": "Karıştırılan kavram: dolabın görme organı olmaz.", "C": "Karıştırılan kavram: cümlede su kaynağından söz edilmez.", "D": "Doğru görünen yanlış sanma: 2. anlam cümleye uyar."}, beceri="sözlük kullanma", mantik="K11 sözlükten anlam seçme", sabit_sira=True, **V("V06")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D07 + "\n\nElif yaptığı işi şöyle anlattı:\n\"Tarif kartını ① okudum; her adımı okuduktan hemen sonra ② ve bir sonraki adıma geçtim.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["① adım adım · ② uyguladım", "① hızla · ② atladım", "① adım adım · ② ezberledim", "① sesli olarak · ② unuttum"], "A",
      "Yönerge ve tarif gibi metinler, her adım okunup uygulanarak, sırayla okunur.", "Elif her adımı okuyup uygular, bitirince bir sonrakine geçer.", "① adım adım, ② uyguladım.",
      {"B": "Ters ilişki: Elif adımları atlamaz.", "C": "Eksik adım: tarif ezberlenmez, uygulanır.", "D": "Ters ilişki: Elif adımları uygular."}, beceri="yönerge okuma", mantik="K8 boşluk doldurma", **V("V07")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre en az kullanılan okuma yöntemi hangisidir?</b>",
      ["Eşli okuma", "Göz gezdirme", "Sesli okuma", "Not alarak okuma"], "A",
      "Grafikte en kısa sütun en az seçilen yöntemi gösterir.", "Eşli okuma 2, göz gezdirme 3, sesli okuma 4, not alarak okuma 7, sessiz okuma 10 öğrenci tarafından seçilmiştir.", "En az kullanılan eşli okumadır.",
      {"B": "Veri okuma hatası: göz gezdirme 3'tür.", "C": "Veri okuma hatası: sesli okuma 4'tür.", "D": "Veri okuma hatası: not alarak okuma 7'dir."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("Z", ["grafikli", "metin", "karar"], "grafik", G1 + " Öğretmen, sınava hazırlıkta çok yararlı olan not alarak okuma yöntemini sınıfın en az yarısının kullanmasını istiyor.\n\n<b>Bu hedefe ulaşmak için en az kaç öğrencinin daha bu yöntemi kullanmaya başlaması gerekir?</b>",
      ["6", "3", "7", "13"], "A",
      "Karar verilirken önce hedef sayı hesaplanır, sonra grafikteki değerle karşılaştırılır.", "Sınıfın yarısı 26 ÷ 2 = 13 öğrencidir. Not alarak okuyan 7 öğrenci vardır. 13 − 7 = 6 öğrenci daha gerekir.", "En az 6 öğrenci gerekir.",
      {"B": "İşlem hatası: 10 − 7 farkı alınmıştır.", "C": "Veri okuma hatası: 7, şu anki sayıdır.", "D": "Eksik adım: 13 hedef sayıdır, fark hesaplanmamıştır."}, beceri="karar", mantik="Tip3k karar", **V("G01")))
    S.append(Q("O", ["görselli", "metin", "düzeltme"], "resim", D08 + "\n\nAli o günü şöyle anlattı: \"Haritayı bir hikâye kitabı gibi baştan sona sesli okudum ve yolu buldum.\"\n\n<b>Ali'nin anlattıklarının metne uygun olması için hangi düzeltme yapılmalıdır?</b>",
      ["\"bir hikâye kitabı gibi baştan sona sesli okudum\" yerine \"işaretleri ve yolları inceleyerek okudum\" denmelidir.", "\"yolu buldum\" yerine \"yolu bulamadım\" denmelidir.", "\"Haritayı\" yerine \"Gazeteyi\" denmelidir.", "Anlatım metne uygundur."], "A",
      "Her materyal kendi özelliğine uygun okunur; harita işaretleri ve yolları incelenerek okunur.", "Metinde Ali'nin haritadaki işaretleri ve yolları inceleyerek yolu gösterdiği söylenir.", "Düzeltme A'dadır.",
      {"B": "Ters ilişki: Ali yolu bulmuştur.", "C": "Karıştırılan kavram: Ali harita okumuştur.", "D": "Doğru görünen yanlış sanma: harita hikâye gibi okunmaz."}, beceri="materyale uygun okuma", mantik="Tip3d düzeltme", **V("V08")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D09 + "\n\nZeynep'in araştırma için okurken yaptıkları ile ilgili şu yargılar ileri sürülmüştür:\nI. Birden fazla kaynaktan yararlanmıştır.\nII. Önemli bilgileri not kartlarına yazmıştır.\nIII. Bilgilerin hangi kaynaktan alındığını belirtmiştir.\nIV. Yalnızca ilk bulduğu siteye güvenmiştir.\n\n<b>Hangileri metne göre doğrudur?</b>",
      ["I ve II", "I, II ve III", "II, III ve IV", "I, II, III ve IV"], "B",
      "Araştırma amaçlı okumada birden çok güvenilir kaynak kullanılır, notlar alınır ve kaynaklar belirtilir.", "Zeynep ansiklopedi ve güvenilir siteleri kullanır (I), not kartlarına yazar (II), kaynakları belirtir (III). Tek siteye güvenmek metinde yoktur (IV).", "Doğru olanlar I, II ve III'tür.",
      {"A": "Eksik adım: III de doğrudur.", "C": "Karıştırılan kavram: IV yanlış, I doğrudur.", "D": "Karıştırılan kavram: IV yanlıştır."}, beceri="araştırma amaçlı okuma", mantik="K1 öncüllü", sabit_sira=True, **V("V09")))
    S.append(Q("K", ["görselli", "metin", "çıkarım"], "resim", D10 + "\n\n<b>Can'ın önce sorulara göz atmasının nedeni aşağıdakilerden hangisidir?</b>",
      ["Süresi az olduğu için metinde yalnızca soruların cevaplarını aramak", "Metni ezberleyip arkadaşlarına anlatmak", "Metindeki bütün kelimelerin anlamını sözlükte bulmak", "Sınavı herkesten önce bitirip sınıftan çıkmak"], "A",
      "Okuma stratejisi, okuma süresine ve amaca göre değiştirilir.", "Sınavın bitmesine beş dakika vardır; Can bu yüzden önce soruları okuyup metinde yalnızca cevapları arar.", "Neden A'dadır.",
      {"B": "Doğru ama ilgisiz: ezberlemek amaç değildir.", "C": "Ters ilişki: süre buna yetmez.", "D": "Doğru ama ilgisiz: metinde böyle bir amaç yoktur."}, beceri="stratejinin nedeni", mantik="Tip3c çıkarım", **V("V10")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D14 + "\n\nKareler ile okuma yöntemleri eşleştirilecektir:\na) Yönergeyi adım adım okuma\nb) Başlıklara göz gezdirerek okuma\nc) İşaretleri ve yolları inceleyerek okuma\nd) Alfabetik sıraya göre arayarak okuma\n\n<b>Doğru eşleştirme hangisidir?</b>",
      ["1-b, 2-d, 3-a, 4-c", "1-d, 2-b, 3-a, 4-c", "1-b, 2-d, 3-c, 4-a", "1-a, 2-d, 3-b, 4-c"], "A",
      "Her materyalin özelliği, onu okumak için uygun yöntemi belirler.", "Gazetede başlıklara göz gezdirilir (1-b), sözlükte alfabetik sıraya göre aranır (2-d), tarif adım adım okunur (3-a), haritada işaret ve yollar incelenir (4-c).", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: gazete ile sözlük yer değiştirmiştir.", "C": "Karıştırılan kavram: tarif ile harita yer değiştirmiştir.", "D": "Karıştırılan kavram: gazete ile tarif yer değiştirmiştir."}, beceri="materyal–yöntem", mantik="K6 eşleştirme", **V("V14")))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "Okuma amaçları:\n1. Ödevim için bir konuda bilgi toplayacağım.\n2. Telefon rehberinde teyzemin numarasını bulacağım.\n3. Kardeşime yatmadan önce masal okuyacağım.\n\nOkuma yöntemleri:\na) Göz gezdirerek okuma\nb) Sesli okuma\nc) Araştırma amaçlı, not alarak okuma\n\n<b>Okuma amaçları ile yöntemler nasıl eşleştirilmelidir?</b>",
      ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"], "A",
      "Okuma yöntemi, okuma amacına göre seçilir.", "Bilgi toplamak için araştırarak ve not alarak (c), numara bulmak için göz gezdirerek (a), masal dinletmek için sesli (b) okunur.", "Doğru eşleştirme 1-c, 2-a, 3-b'dir.",
      {"B": "Karıştırılan kavram: 1 ile 2 yer değiştirmiştir.", "C": "Karıştırılan kavram: 2 ile 3 yer değiştirmiştir.", "D": "Karıştırılan kavram: 1 ile 3 yer değiştirmiştir."}, beceri="amaç–yöntem", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("O", ["metin", "tablo", "hata bulma"], "tablo", "Ece, farklı okuma amaçları için seçtiği yöntemleri tabloya yazdı.\n\n<b>Ece hangi satırda amaca uygun olmayan bir yöntem seçmiştir?</b>",
      ["1", "2", "3", "4"], "C",
      "Yöntem seçilirken okuma amacı ve okunan ortam birlikte düşünülür.", "Kütüphane gibi ortak bir alanda sesli okuma başkalarını rahatsız eder; burada sessiz okuma yapılmalıdır. Öbür seçimler amaca uygundur.", "Uygun olmayan seçim 3. satırdadır.",
      {"A": "Doğru görünen yanlış sanma: sınava hazırlıkta not alarak okumak uygundur.", "B": "Doğru görünen yanlış sanma: sözlükte alfabetik arama yapılır.", "D": "Doğru görünen yanlış sanma: tren saati göz gezdirerek bulunur."}, beceri="amaç–yöntem", mantik="K10 hata bulma", sabit_sira=True, baglam=False,
      tablo={"baslik": ["No", "Okuma amacı", "Seçilen yöntem"], "satirlar": [["1", "Sınava hazırlanmak", "Not alarak okuma"], ["2", "Sözlükte bir kelime bulmak", "Alfabetik sıraya göre arama"], ["3", "Kütüphanede kitap okumak", "Sesli okuma"], ["4", "Tren saatini öğrenmek", "Göz gezdirerek okuma"]]}))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D11 + "\n\n<b>Bu kitapları okumak için uygun yöntemler aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["1. kitap: resimlerden de yararlanarak akıcı okuma · 2. kitap: bölüm bölüm, not alarak okuma", "1. kitap: bölüm bölüm, not alarak okuma · 2. kitap: resimlerden de yararlanarak akıcı okuma", "1. kitap: sözlükle okuma · 2. kitap: yalnızca göz gezdirme", "1. kitap: not alarak okuma · 2. kitap: resimlere bakarak okuma"], "A",
      "Materyalin özelliği (resimli mi, kalın mı, bilgi mi veriyor) okuma yöntemini belirler.", "1. kitap resimli ve az yazılıdır; resimler anlatıma yardım eder. 2. kitap kalın ve bilgi yüklüdür; parça parça ve not alarak okunmalıdır.", "Doğru eşleşme A'dadır.",
      {"B": "Ters ilişki: yöntemler yer değiştirmiştir.", "C": "Eksik adım: bilgi kitabı yalnızca taranarak öğrenilmez.", "D": "Veri okuma hatası: 2. kitapta resim yoktur."}, beceri="materyale uygun yöntem", mantik="K5 çok sütunlu", **V("V11")))
    S.append(Q("Z", ["görselli", "metin", "karar", "uzun şıklı"], "resim", D11 + " Defne, 240 sayfalık 2. kitabı iki hafta içinde okuyup kitaptaki bilgileri sınıfta anlatacaktır.\n\n<b>Defne için en uygun okuma planı aşağıdakilerden hangisidir?</b>",
      ["Her gün yaklaşık 17-18 sayfa okumak ve her bölümün sonunda önemli bilgileri not almak", "Son iki güne kadar beklemek, sonra kitabın tamamını bir solukta okumak", "Kitabın yalnızca ilk ve son sayfalarını okuyup aradakileri tahmin etmek", "Her gün kitabın farklı bir yerinden rastgele birer sayfa okumak"], "A",
      "Uzun ve bilgi yüklü bir materyal, süreye bölünerek ve not alınarak okunur.", "240 ÷ 14 ≈ 17 sayfadır; her gün düzenli okumak ve not almak, bilgileri sınıfta anlatmayı kolaylaştırır.", "En uygun plan A'dır.",
      {"B": "Ters ilişki: kalın bilgi kitabı bir solukta okunursa bilgiler akılda kalmaz.", "C": "Eksik adım: bilgilerin çoğu okunmamış olur.", "D": "Karıştırılan kavram: rastgele okuma bilgileri birbirinden koparır."}, beceri="okuma planı", mantik="Tip3k karar", **V("V11")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D12 + "\n\n<b>Dedenin gazeteyi okurken kullandığı yöntem aşağıdakilerden hangisidir?</b>",
      ["Önce başlıklara göz gezdirip sonra seçtiği haberi dikkatle okuma", "Gazetenin bütün satırlarını baştan sona okuma", "Nineyle sırayla sesli okuma", "Bilmediği kelimeleri sözlükte arayarak okuma"], "A",
      "Gazete gibi çok bölümlü materyallerde önce başlıklara göz gezdirilir, sonra seçilen bölüm okunur.", "Dede bütün haberleri okumaya vakti olmadığı için önce başlıklara bakar, ilgisini çeken haberi dikkatle okur.", "Yöntem A'dadır.",
      {"B": "Ters ilişki: dedenin vakti yoktur.", "C": "Doğru ama ilgisiz: nine okumaya katılmaz.", "D": "Doğru ama ilgisiz: sözlükten söz edilmez."}, beceri="yöntem belirleme", mantik="K2 yöntem belirleme", **V("V12")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", D12 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Dede gazetenin her satırını okumuştur.\n2. Dede önce sayfalardaki başlıklara bakmıştır.\n3. Dede ilgisini çeken haberi dikkatle okumuştur.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["Y – D – D", "D – D – D", "Y – D – Y", "D – Y – D"], "A",
      "Okuma yöntemi metindeki eylemlerden belirlenir.", "Dede bütün haberleri okumaz (1 Y), önce başlıklara göz gezdirir (2 D), seçtiği haberi dikkatle okur (3 D).", "Doğru sıra Y – D – D'dir.",
      {"B": "Ters ilişki: dede her satırı okumaz.", "C": "Veri okuma hatası: seçtiği haberi dikkatle okur.", "D": "Ters ilişki: 1 yanlış, 2 doğrudur."}, beceri="yöntem", mantik="K9 D/Y", **V("V12")))
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", D13 + "\n\n<b>Metne göre aşağıdakilerden hangisi Defne'nin e-kitapta yararlandığı kolaylıklardan biri <u>değildir</u>?</b>",
      ["Sayfadaki resimleri boyayabilmek", "Yazıları gözünü yormayacak büyüklüğe getirebilmek", "Bilmediği kelimelerin anlamını görebilmek", "Kitabı tabletinden okuyabilmek"], "A",
      "Dijital okuma materyalinin özellikleri, okumayı kolaylaştıran araçlar sunar.", "Defne yazıları büyütüp küçültebilir, kelimelere dokunarak anlamlarını görebilir ve kitabı tabletinden okur. Resim boyamaktan söz edilmez.", "Kolaylıklardan biri olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: metinde geçer.", "C": "Doğru görünen yanlış sanma: metinde geçer.", "D": "Doğru görünen yanlış sanma: Defne tablette okur."}, beceri="dijital okuma", mantik="K3 olumsuz", **V("V13")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", D13 + "\n\nÜç öğrenci şunları söyledi:\nSelin: \"Defne bilmediği kelimelerin anlamını okumayı bırakmadan öğrenebiliyor.\"\nKerem: \"Defne yazıları gözüne uygun büyüklüğe getirebiliyor.\"\nAda: \"Defne trende e-kitabı yüksek sesle okuyarak yolcuları rahatsız ediyor.\"\n\n<b>Hangi öğrencilerin söyledikleri metne uygundur?</b>",
      ["Selin ve Kerem", "Yalnız Selin", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Okuma ortamı da yöntemi belirler; ortak alanlarda sessiz okunur.", "Kelimelere dokunarak anlam görmek (Selin) ve yazıları büyütmek (Kerem) metinde geçer. Defne'nin sesli okuduğu söylenmez (Ada).", "Uygun sözler Selin'in ve Kerem'indir.",
      {"B": "Eksik adım: Kerem'in sözü de uygundur.", "C": "Karıştırılan kavram: Ada'nın sözü metinde yoktur.", "D": "Karıştırılan kavram: Ada'nın sözü yanlıştır."}, beceri="dijital okuma", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V13")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D15 + "\n\n<b>Öğrencilerin kullandığı okuma tekniği aşağıdakilerden hangisidir?</b>",
      ["Soru sorarak okuma", "Göz gezdirerek okuma", "Not alarak okuma", "Eşli okuma"], "A",
      "Okumadan önce sorular sorup okurken cevaplarını aramak, soru sorarak okuma tekniğidir.", "Öğrenciler kapağa bakıp sorular sorar, okurken cevaplarını arar; resimde de başlarında soru işaretleri vardır.", "Teknik, soru sorarak okumadır.",
      {"B": "Karıştırılan kavram: belirli bir bilgi hızla aranmaz.", "C": "Doğru ama ilgisiz: not almaktan söz edilmez.", "D": "Karıştırılan kavram: öğrenciler sırayla okumaz."}, beceri="teknik belirleme", mantik="K2 teknik belirleme", **V("V15")))
    S.append(Q("Z", ["görselli", "metin", "sıralama"], "resim", D15 + "\n\nSoru sorarak okumanın adımları karışık verilmiştir:\nI. Okurken soruların cevaplarını arar.\nII. Kitabın kapağına ve başlığına bakar.\nIII. Kapak ve başlıktan yola çıkarak sorular sorar.\nIV. Okuma bitince cevaplarını kontrol eder.\n\n<b>Doğru sıralama hangisidir?</b>",
      ["II – III – I – IV", "III – II – I – IV", "II – I – III – IV", "I – II – III – IV"], "A",
      "Soru sorarak okumada sorular okumadan önce sorulur, cevaplar okurken aranır ve okuma sonunda kontrol edilir.", "Önce kapağa bakılır (II), sorular sorulur (III), okurken cevaplar aranır (I), sonunda kontrol edilir (IV).", "Sıra II – III – I – IV'tür.",
      {"B": "Ters ilişki: sorular kapağa bakıldıktan sonra sorulur.", "C": "Ters ilişki: cevaplar sorulardan sonra aranır.", "D": "Ters ilişki: cevap aramak ilk adım olamaz."}, beceri="teknik adımları", mantik="K7 sıralama", **V("V15")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D14 + "\n\nElif şöyle yazdı:\n\"1. karedeki ① okurken önce başlıklara göz gezdiririm. 4. karedeki ② okurken de işaretlere ve yollara dikkat ederim.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["① gazeteyi · ② haritayı", "① sözlüğü · ② haritayı", "① gazeteyi · ② tarif kartını", "① haritayı · ② gazeteyi"], "A",
      "Materyal ile ona uygun okuma yöntemi birlikte düşünülür.", "1. karede gazete, 4. karede harita vardır. Gazetede başlıklara göz gezdirilir, haritada işaretlere ve yollara bakılır.", "① gazeteyi, ② haritayı.",
      {"B": "Veri okuma hatası: sözlük 2. karededir.", "C": "Veri okuma hatası: tarif kartı 3. karededir.", "D": "Ters ilişki: materyaller yer değiştirmiştir."}, beceri="materyal–yöntem", mantik="K8 boşluk doldurma", **V("V14")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G2 + "\n\n<b>Grafiğe göre öğrencilerin okurken en çok zorlandığı durum hangisidir?</b>",
      ["Bilmediği kelimeler", "Okuduğunu unutmak", "Dikkatinin dağılması", "Yavaş okumak"], "A",
      "Grafikte en uzun sütun en çok seçilen durumu gösterir.", "Bilmediğim kelimeler 9, okuduğumu unutuyorum 7, dikkatim dağılıyor 6, yavaş okuyorum 4 öğrenci tarafından seçilmiştir.", "En çok zorlanılan durum bilinmeyen kelimelerdir.",
      {"B": "Veri okuma hatası: 7'dir.", "C": "Veri okuma hatası: 6'dır.", "D": "Veri okuma hatası: 4'tür."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G02")))
    S.append(Q("Z", ["grafikli", "metin", "karar", "uzun şıklı"], "grafik", G2 + " Kütüphaneci, grafikte en çok seçilen ikinci durum için öğrencilere bir okuma tekniği önerecektir.\n\n<b>Kütüphanecinin önermesi gereken teknik aşağıdakilerden hangisidir?</b>",
      ["Okurken önemli yerlerin altını çizip kısa notlar almak ve okuma bitince notlardan tekrar etmek", "Bilmediği kelimeleri sözlükten bulup anlamlarını kelimenin yanına yazmak", "Metni bütün sınıfın duyabileceği biçimde yüksek sesle okumak", "Metnin yalnızca başlıklarına göz gezdirip okumayı orada bırakmak"], "A",
      "Önce grafikten sorun belirlenir, sonra o soruna uygun teknik seçilir.", "En çok seçilen ikinci durum \"Okuduğumu unutuyorum\" (7) dur. Okunanı akılda tutmak için işaretleyerek ve not alarak okumak, ardından tekrar etmek uygundur.", "Önerilecek teknik A'dır.",
      {"B": "Karıştırılan kavram: sözlük, en çok seçilen birinci soruna (bilinmeyen kelimeler) yöneliktir.", "C": "Doğru ama ilgisiz: sesli okuma unutmayı önlemez.", "D": "Ters ilişki: yalnızca başlıklara bakmak unutmayı artırır."}, beceri="karar", mantik="Tip3k karar", **V("G02")))
    S.append(Q("O", ["görselli", "metin", "düzeltme"], "resim", D03 + "\n\nElif bu okumayı şöyle anlattı: \"Zeynep'le aynı kitabı, her birimiz kendi başımıza sessizce okuduk.\"\n\n<b>Elif'in anlatımının metne uygun olması için nasıl düzeltilmesi gerekir?</b>",
      ["\"her birimiz kendi başımıza sessizce okuduk\" yerine \"sırayla birbirimize yüksek sesle okuduk\" denmelidir.", "\"aynı kitabı\" yerine \"farklı kitapları\" denmelidir.", "\"Zeynep'le\" yerine \"Defne'yle\" denmelidir.", "Anlatım metne uygundur."], "A",
      "Okuma yöntemini anlatırken metinde nasıl okunduğu doğru aktarılmalıdır.", "Metinde Zeynep bir sayfayı yüksek sesle okur, Elif dinler, sonraki sayfayı Elif okur; bu eşli okumadır.", "Düzeltme A'dadır.",
      {"B": "Ters ilişki: aynı kitabı okumuşlardır.", "C": "Ters ilişki: Elif Zeynep'le okumuştur.", "D": "Doğru görünen yanlış sanma: kızlar sessiz okumamıştır."}, beceri="yöntem aktarımı", mantik="Tip3d düzeltme", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D07 + "\n\nElif'in tarif kartını okurken yaptıklarıyla ilgili şu yargılar ileri sürülmüştür:\nI. Her adımı okuyup hemen uygulamıştır.\nII. Kartı bir kez hızla okuyup kenara koymuştur.\nIII. Adımları karttaki sırayla izlemiştir.\n\n<b>Hangileri metne göre doğrudur?</b>",
      ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
      "Yönerge okumada her adım sırasıyla okunup uygulanır.", "Elif her adımı okuyup uygular (I), bitince sonrakine geçer, yani sırayı izler (III). Kartı kenara koyduğu söylenmez (II).", "Doğru yargılar I ve III'tür.",
      {"A": "Eksik adım: III de doğrudur.", "C": "Karıştırılan kavram: II yanlıştır.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="yönerge okuma", mantik="K1 öncüllü", sabit_sira=True, **V("V07")))
    S.append(Q("Z", ["görselli", "metin", "tablo", "hata bulma"], "resim", D09 + "\n\nZeynep'in not kartlarından dördü tabloda verilmiştir.\n\n<b>Hangi kart, Zeynep'in araştırma yaparken uyduğu kurala uygun değildir?</b>",
      ["1", "2", "3", "4"], "C",
      "Araştırma amaçlı okumada her bilginin kaynağı belirtilir.", "Metne göre Zeynep her bilginin hangi kaynaktan alındığını yazmaktadır. 3. kartta kaynak yazılmamıştır.", "Kurala uymayan kart 3'tür.",
      {"A": "Doğru görünen yanlış sanma: kaynak yazılmıştır.", "B": "Doğru görünen yanlış sanma: kaynak yazılmıştır.", "D": "Doğru görünen yanlış sanma: kaynak yazılmıştır."}, beceri="araştırma amaçlı okuma", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["Kart", "Bilgi", "Kaynak"], "satirlar": [["1", "Leylekler sonbaharda Afrika'ya göç eder.", "Çocuk Ansiklopedisi, 3. cilt"], ["2", "Kırlangıçlar baharda geri döner.", "Doğa Derneği internet sitesi"], ["3", "Göçmen kuşlar yönlerini güneşe bakarak bulabilir.", "—"], ["4", "Turnalar V biçiminde uçar.", "Kuşlar Kitabı, 45. sayfa"]]}, **V("V09")))
    S.append(Q("O", ["görselli", "metin", "bağlam"], "resim", D10 + "\n\n<b>Can'ın kullandığı strateji aşağıdakilerden hangisidir?</b>",
      ["Önce sorulara göz atıp metinde yalnızca cevapları arama", "Metni baştan sona sesli okuma", "Metni okumadan soruları tahminle cevaplama", "Metindeki bütün kelimeleri sözlükten kontrol etme"], "A",
      "Süre kısıtlı olduğunda soruları önce okuyup metinde cevapları aramak zamanı iyi kullanmayı sağlar.", "Sınavın bitmesine beş dakika vardır; Can önce sorulara göz atıp metinde yalnızca cevapları arar.", "Strateji A'dadır.",
      {"B": "Doğru ama ilgisiz: sınavda sesli okunmaz, süre de yetmez.", "C": "Ters ilişki: Can metinde cevap arar.", "D": "Ters ilişki: süre buna yetmez."}, beceri="strateji belirleme", mantik="K2 strateji belirleme", **V("V10")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D02 + "\n\n<b>Kütüphanenin duvarındaki işaretin amacı aşağıdakilerden hangisidir?</b>",
      ["Okuyanların dikkatinin dağılmaması için ses çıkarılmamasını sağlamak", "Kütüphanede kitapların nerede durduğunu göstermek", "Kütüphanenin açılış ve kapanış saatlerini bildirmek", "Öğrencilerin kitapları sesli okumasını istemek"], "A",
      "Ortamdaki işaretler ve kurallar, o ortamda kullanılacak okuma yöntemini belirler.", "Resimde üstü çizili hoparlör işareti vardır; metinde öğrenciler bu işarete uyarak kimseyi rahatsız etmeden okur.", "İşaretin amacı A'dadır.",
      {"B": "Doğru ama ilgisiz: işaret kitap yeri göstermez.", "C": "Doğru ama ilgisiz: saat bildirmez.", "D": "Ters ilişki: işaret sesi yasaklar."}, beceri="ortam–yöntem", mantik="Tip3c çıkarım", **V("V02")))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "Okuma amaçları:\n1. Bir yemek tarifine bakarak pasta yapacağım.\n2. Gazetede hava durumu bölümünü bulacağım.\n3. Arkadaşımla aynı kitabı sırayla okuyup konuşacağız.\n\nOkuma yöntemleri:\na) Eşli okuma\nb) Yönergeyi adım adım okuma\nc) Göz gezdirerek okuma\n\n<b>Okuma amaçları ile yöntemler nasıl eşleştirilmelidir?</b>",
      ["1-b, 2-c, 3-a", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b"], "A",
      "Okuma yöntemi, okuma amacına göre seçilir.", "Tarif adım adım okunur (b), gazetede bir bölüm göz gezdirerek bulunur (c), arkadaşla sırayla okumak eşli okumadır (a).", "Doğru eşleştirme 1-b, 2-c, 3-a'dır.",
      {"B": "Karıştırılan kavram: 1 ile 2 yer değiştirmiştir.", "C": "Karıştırılan kavram: 2 ile 3 yer değiştirmiştir.", "D": "Karıştırılan kavram: 1 ile 3 yer değiştirmiştir."}, beceri="amaç–yöntem", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("O", ["metin", "olumsuz", "uzun şıklı"], "metin", "<b>Aşağıdaki durumların hangisinde göz gezdirerek okuma yöntemi <u>uygun değildir</u>?</b>",
      ["Ezberlenecek bir şiiri, her dizesini anlayarak okumak", "Sözlükte \"kervan\" kelimesini bulmak", "Telefon rehberinde bir arkadaşın numarasını aramak", "Gazetede ilgi çekici bir haber seçmek için sayfalara bakmak"], "A",
      "Göz gezdirme, belirli bir bilgiyi hızla bulmak içindir; dikkatle anlamak ya da ezberlemek gereken metinler için uygun değildir.", "Sözlükte kelime, rehberde numara aramak ve gazetede haber seçmek hızlı tarama gerektirir. Şiiri ezberlemek için ise her dizeyi dikkatle okumak gerekir.", "Uygun olmayan durum A'dır.",
      {"B": "Doğru görünen yanlış sanma: sözlükte tarayarak aranır.", "C": "Doğru görünen yanlış sanma: rehberde tarayarak aranır.", "D": "Doğru görünen yanlış sanma: haber seçmek için başlıklar taranır."}, beceri="yöntem uygunluğu", mantik="K3 olumsuz", baglam=False))
    S.append(Q("K", ["metin", "çok sütunlu"], "metin", "<b>Aşağıdakilerin hangisinde okuma amacı ile seçilen yöntem uyumludur?</b>",
      ["Amaç: kardeşine masal dinletmek · Yöntem: sesli okuma", "Amaç: kütüphanede kitap okumak · Yöntem: sesli okuma", "Amaç: otobüs saatini bulmak · Yöntem: not alarak okuma", "Amaç: sınava hazırlanmak · Yöntem: yalnızca başlıklara göz gezdirme"], "A",
      "Okuma yöntemi amaca uygun seçilmelidir.", "Masal dinletmek için sesli okunur. Kütüphanede sessiz okunur, otobüs saati taranarak bulunur, sınava not alarak hazırlanılır.", "Uyumlu olan A'dır.",
      {"B": "Ters ilişki: kütüphanede sessiz okunur.", "C": "Karıştırılan kavram: saat göz gezdirerek bulunur.", "D": "Eksik adım: sınav için başlıklar yetmez."}, beceri="amaç–yöntem", mantik="K5 çok sütunlu", baglam=False))
    S.append(Q("Z", ["metin", "öncüllü"], "metin", "Ece, bilmediği kelimeler bulunan bir bilgi metnini okuyacak ve ertesi gün konuyu sınıfta arkadaşlarına anlatacaktır. Ece için şu yöntemler önerilmiştir:\nI. Bilmediği kelimeler için sözlük kullanmak\nII. Önemli bilgileri not almak\nIII. Yalnızca başlıklara göz gezdirip okumayı bırakmak\nIV. Konuyu anlatmadan önce notlarından tekrar etmek\n\n<b>Hangileri Ece'nin amacına uygundur?</b>",
      ["I ve II", "I, II ve IV", "II, III ve IV", "I, II, III ve IV"], "B",
      "Birden çok amaç varsa (anlamak, akılda tutmak, anlatmak) bunlara uygun yöntemler birlikte kullanılır.", "Bilinmeyen kelimeler için sözlük (I), bilgileri akılda tutmak için not (II) ve anlatmadan önce tekrar (IV) uygundur. Yalnızca başlıklara bakmak konuyu öğrenmeye yetmez (III).", "Uygun olanlar I, II ve IV'tür.",
      {"A": "Eksik adım: IV de amaca uygundur.", "C": "Karıştırılan kavram: III uygun değildir, I eksiktir.", "D": "Karıştırılan kavram: III uygun değildir."}, beceri="strateji seçme", mantik="K1 öncüllü", sabit_sira=True, baglam=False))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D01 + "\n\nÖğretmen dersin sonunda şunu söyledi:\n\"Ali şiiri ① okudu ve sesini bütün sınıfa ② .\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["① sesli olarak · ② duyurdu", "① sessizce · ② duyurdu", "① sesli olarak · ② kıstı", "① tarayarak · ② duyurmadı"], "A",
      "Sesli okumada ses dinleyicilerin duyacağı biçimde kullanılır.", "Ali şiiri bütün sınıfın duyabileceği biçimde okumuştur.", "① sesli olarak, ② duyurdu.",
      {"B": "Ters ilişki: sessiz okumada ses duyulmaz.", "C": "Ters ilişki: Ali sesini kısmamıştır.", "D": "Karıştırılan kavram: şiir taranarak okunmaz."}, beceri="sesli okuma", mantik="K8 boşluk doldurma", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "öncüllü"], "resim", D04 + "\n\nNot alarak okumanın yararlarıyla ilgili şu yargılar ileri sürülmüştür:\nI. Önemli bilgileri öbür bilgilerden ayırmayı sağlar.\nII. Okunanların sonradan tekrar edilmesini kolaylaştırır.\nIII. Her metni daha kısa sürede okumayı sağlar.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
      "Not alarak okuma okumayı yavaşlatabilir ama anlamayı ve akılda tutmayı güçlendirir.", "Can önemli cümleleri ayırır (I) ve sınavdan önce notlarından tekrar edebilir (II). Not almak okumayı hızlandırmaz, tersine biraz yavaşlatır (III).", "Doğru yargılar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: not almak okumayı hızlandırmaz.", "D": "Ters ilişki: III yanlıştır."}, beceri="tekniğin yararı", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
    S.append(Q("O", ["grafikli", "metin", "D/Y"], "grafik", G1 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Ders çalışırken en çok sessiz okuma kullanılmaktadır.\n2. Not alarak okuyan öğrenci sayısı, sesli okuyanların iki katından azdır.\n3. Eşli okumayı seçen öğrenci sayısı, göz gezdirmeyi seçenlerden fazladır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – D – Y", "D – Y – Y", "Y – D – D", "D – D – D"], "A",
      "Grafikteki değerler karşılaştırılırken gerekli hesaplar yapılır.", "Sessiz okuma 10 ile en yüksektir (1 D). Sesli okuyanların iki katı 8'dir; not alan 7 öğrenci 8'den azdır (2 D). Eşli okuma 2, göz gezdirme 3'tür (3 Y).", "Doğru sıra D – D – Y'dir.",
      {"B": "İşlem hatası: 7, 8'den azdır.", "C": "Veri okuma hatası: en yüksek sütun sessiz okumadır.", "D": "Veri okuma hatası: eşli okuma göz gezdirmeden azdır."}, beceri="grafik okuma", mantik="K9 D/Y", **V("G01")))
    S.append(Q("Z", ["görselli", "metin", "tablo", "hata bulma"], "resim", D05 + "\n\nDefne, göz gezdirerek okumayı kullanabileceği durumları tabloya yazdı.\n\n<b>Defne hangi satırda yanlış bir durum yazmıştır?</b>",
      ["1", "2", "3", "4"], "C",
      "Göz gezdirme, belirli bir bilgiyi hızla bulmak içindir; bir konuyu öğrenmek için dikkatli okuma gerekir.", "Otobüs saati, sözlükte kelime ve rehberde numara hızla bulunacak bilgilerdir. Ders kitabındaki bir konuyu öğrenmek için ise metin dikkatle, gerekirse not alarak okunmalıdır.", "Yanlış durum 3. satırdadır.",
      {"A": "Doğru görünen yanlış sanma: otobüs saati taranarak bulunur.", "B": "Doğru görünen yanlış sanma: sözlükte kelime taranarak bulunur.", "D": "Doğru görünen yanlış sanma: rehberde numara taranarak bulunur."}, beceri="yöntem uygunluğu", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["No", "Göz gezdirerek okuyacağım durum"], "satirlar": [["1", "Sefer tablosunda otobüsümün saatini bulmak"], ["2", "Sözlükte bir kelimeyi bulmak"], ["3", "Ders kitabındaki yeni bir konuyu öğrenmek"], ["4", "Telefon rehberinde bir numara bulmak"]]}, **V("V05")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D06 + "\n\n<b>Metne göre Emre sözlüğe hangi durumda başvurmuştur?</b>",
      ["Kelimenin anlamını cümleden çıkaramadığında", "Kitabın konusunu öğrenmek istediğinde", "Kitabı sesli okumaya başladığında", "Kitabın yazarını merak ettiğinde"], "A",
      "Sözlük, bilinmeyen bir kelimenin anlamı bağlamdan çıkarılamadığında kullanılır.", "Metinde \"Cümleden anlamını çıkaramayınca masasındaki sözlüğü açıp\" denir.", "Emre sözlüğe anlamı cümleden çıkaramayınca başvurmuştur.",
      {"B": "Doğru ama ilgisiz: sözlük konu öğretmez.", "C": "Doğru ama ilgisiz: sesli okumadan söz edilmez.", "D": "Doğru ama ilgisiz: yazar sözlükte aranmaz."}, beceri="sözlük kullanma", mantik="K2 stratejinin zamanı", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", D12 + "\n\n<b>Dedenin gazeteyi okurken önce ve sonra yaptıkları aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Önce: başlıklara göz gezdirdi · Sonra: seçtiği haberi dikkatle okudu", "Önce: seçtiği haberi dikkatle okudu · Sonra: başlıklara göz gezdirdi", "Önce: bütün haberleri okudu · Sonra: başlıklara baktı", "Önce: başlıklara göz gezdirdi · Sonra: gazeteyi kenara koydu"], "A",
      "Bazı materyallerde iki yöntem art arda kullanılır: önce tarama, sonra dikkatli okuma.", "Dede önce başlıklara göz gezdirir, sonra ilgisini çeken haberi seçip dikkatle okur.", "Doğru sıra A'dadır.",
      {"B": "Ters ilişki: sıra yer değiştirmiştir.", "C": "Ters ilişki: dedenin bütün haberleri okumaya vakti yoktur.", "D": "Eksik adım: dede bir haberi seçip okumuştur."}, beceri="yöntem sırası", mantik="K5 çok sütunlu", **V("V12")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", D08 + "\n\nÜç öğrenci harita okuma hakkında şunları söyledi:\nSelin: \"Harita okurken köşesindeki küçük kutuya bakıp renklerin ve işaretlerin ne anlama geldiğini öğrenmek gerekir.\"\nKerem: \"Harita da bir hikâye kitabı gibi baştan sona satır satır okunur.\"\nAda: \"Ali haritayı amacına uygun okuyarak müzenin yolunu bulmuştur.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Ada", "Yalnız Ada", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Her materyal kendine özgü biçimde okunur; harita işaretleri ve yolları incelenerek okunur.", "Haritada işaretlerin açıklamasına bakılır (Selin), Ali işaretleri ve yolları inceleyerek yolu gösterir (Ada). Harita satır satır okunmaz (Kerem).", "Doğru söyleyenler Selin ve Ada'dır.",
      {"B": "Eksik adım: Selin'in sözü de doğrudur.", "C": "Karıştırılan kavram: harita hikâye gibi okunmaz.", "D": "Karıştırılan kavram: Kerem'in sözü yanlıştır."}, beceri="harita okuma", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V08")))
    S.append(Q("O", ["görselli", "metin", "olumsuz", "uzun şıklı"], "resim", D13 + "\n\n<b>Aşağıdakilerden hangisi trende e-kitap okuyan Defne için uygun bir davranış <u>değildir</u>?</b>",
      ["E-kitabı yüksek sesle okuyarak öbür yolcuların dikkatini dağıtmak", "Yazıları gözünü yormayacak büyüklüğe getirerek okumak", "Bilmediği kelimelerin üzerine dokunarak anlamlarını öğrenmek", "Gözlerini dinlendirmek için arada bir pencereden dışarı bakmak"], "A",
      "Okuma yöntemi, ortamdaki öbür insanlar da düşünülerek seçilir.", "Trende ortak alanda sessiz okunmalıdır. B ve C metinde geçen kolaylıklardır; D göz sağlığı için uygundur.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: metinde geçen bir kolaylıktır.", "C": "Doğru görünen yanlış sanma: metinde geçen bir kolaylıktır.", "D": "Doğru görünen yanlış sanma: gözü dinlendirmek uygundur."}, beceri="ortam–yöntem", mantik="K3 olumsuz", **V("V13")))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "Okuma amaçları:\n1. Yeni aldığım oyuncağın kurulum kılavuzuna bakarak oyuncağı kuracağım.\n2. Ders kitabındaki konuyu sınav için öğreneceğim.\n3. Sınıfta bir masalı arkadaşlarıma dinleteceğim.\n\nOkuma yöntemleri:\na) Sesli okuma\nb) Yönergeyi adım adım okuma\nc) Not alarak okuma\n\n<b>Okuma amaçları ile yöntemler nasıl eşleştirilmelidir?</b>",
      ["1-b, 2-c, 3-a", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b"], "A",
      "Okuma yöntemi, okuma amacına göre seçilir.", "Kılavuz adım adım okunur (b), sınav için not alınarak okunur (c), masal dinletmek için sesli okunur (a).", "Doğru eşleştirme 1-b, 2-c, 3-a'dır.",
      {"B": "Karıştırılan kavram: 1 ile 2 yer değiştirmiştir.", "C": "Karıştırılan kavram: 2 ile 3 yer değiştirmiştir.", "D": "Karıştırılan kavram: 1 ile 3 yer değiştirmiştir."}, beceri="amaç–yöntem", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Sınıf, okul gazetesinin sekiz sayfalık yeni sayısında yalnızca okul futbol takımıyla ilgili haberi bulup okuyacaktır. Bunun için öğrencilerin yalnızca beş dakikası vardır.\n\n<b>Öğrenciler için en uygun okuma yöntemi aşağıdakilerden hangisidir?</b>",
      ["Sayfalardaki başlıklara göz gezdirip futbol haberini bulmak, sonra yalnızca o haberi dikkatle okumak", "Gazeteyi ilk sayfadan başlayarak her haberin her satırını dikkatle okumak", "Gazeteyi arkadaşıyla sırayla sesli okuyup her haber üzerine konuşmak", "Gazetede bilmediği bütün kelimeleri önce sözlükte arayıp sonra okumaya başlamak"], "A",
      "Süre kısa ve aranan bilgi belliyse önce taranır, bulunan bölüm dikkatle okunur.", "Beş dakikada sekiz sayfanın tamamı okunamaz. Başlıklara göz gezdirip futbol haberini bulmak ve yalnızca onu okumak amaca ve süreye uygundur.", "En uygun yöntem A'dır.",
      {"B": "Ters ilişki: süre buna yetmez.", "C": "Doğru ama ilgisiz: amaç tek bir haberi bulmaktır.", "D": "Eksik adım: önce haber bulunmalıdır; süre de yetmez."}, beceri="karar", mantik="Tip3k karar", baglam=False))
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
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_O3", baslik_konu="Okuma Yöntem ve Teknikleri")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
