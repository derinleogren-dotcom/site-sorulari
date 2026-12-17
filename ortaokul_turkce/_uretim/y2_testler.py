"""T.Y.5.2 · Yazmada strateji, yöntem ve teknik seçimleri · Test 01 (20) + Test 02 (20) + Test 03 (10).
Planlama teknikleri (beyin fırtınası, kavram haritası, 5N1K, Venn, akış şeması) ve yazma yöntemleri (resimden hareketle, serbest yazma, görüşme, gözlem, ilk cümlesi verilen). Kullanım: python3 y2_testler.py [1 2 3]"""
import sys, json, os, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.Y.5.2", "Yazmada strateji, yöntem ve teknik seçimlerini yönetebilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · yazma teknikleri"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.Y.5.2/"
GK = "/mnt/project-files/gorseller/turkce/5/T.Y.5.2/"
ETIKETLI = {"V11", "V12"}
TARIF = {
 "V01": "Sınıfta masa üzerindeki panoda renkli yapışkan notlar; tavanda yanan ampuller; iki yanda Ali ve Zeynep.",
 "V02": "Ortada sonbahar ağacı resmi; çevresinde altı dal kutusu, sol alttaki kutu boş.",
 "V03": "Altı satırlı plan: kişi, kutu, konum, saat, dişli çark ve soru işareti simgeleri; dişli çark satırı boş.",
 "V04": "Kesişen iki daire: solda kedi, sağda köpek; iki yanda ve ortak alanda satırlar.",
 "V05": "Dört adımlı akış şeması: çukur ve kürek, çukura konmuş fidan, toprakla örtülmüş fidan, sulanan fidan; altlarında satır kutuları.",
 "V06": "Sınıfta Defne masada yazıyor; duvarda deniz feneri tablosu.",
 "V07": "Evde Can masada yazıyor; masada kum saati ve kalem; büyütmede satırlarla dolu bir sayfa.",
 "V08": "Okul bahçesinde Elif, önlüklü esnafa elindeki telefonu uzatarak soru soruyor; konuşma balonları.",
 "V09": "Emre masada fasulye fidesine bakıyor; duvarda fidenin dört günlük büyümesini gösteren dört çizim.",
 "V10": "Panoda yeşil şeritte tek satır ve üç nokta; altına iğnelenmiş üç sayfa, yazılar farklı uzunlukta; öğretmen gösteriyor.",
 "V11": "Dört resim: 1 Venn şeması, 2 akış şeması, 3 altı satırlı soru planı (5N1K), 4 kavram haritası.",
 "V12": "İki resim, köşede pasta: 1 Ali, Venn şeması ve soru işareti; 2 Ali, adım kutuları ve yanan ampul.",
 "G01": "Sütun grafik, yazmadan önce en çok kullanılan teknik (28 öğrenci): beyin fırtınası 8, kavram haritası 7, 5N1K 6, akış şeması 4, Venn şeması 3.",
 "G02": "Sütun grafik, yazarken en çok zorlanılan aşama (28 öğrenci): konu bulma 10, ilk cümleyi yazma 8, fikirleri sıralama 6, sonucu yazma 4.",
}

def _bar(ad, e, d, baslik, ymax, renk):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=renk, edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel("Öğrenci sayısı"); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False); plt.xticks(fontsize=10)
    fig.tight_layout(); fig.savefig(GK + f"T5_Y2_{ad}.png", facecolor="white"); plt.close(fig)

def grafikler():
    _bar("G01", ["Beyin\nfırtınası", "Kavram\nharitası", "5N1K", "Akış\nşeması", "Venn\nşeması"], [8, 7, 6, 4, 3], "Yazmadan önce en çok kullandığınız teknik", 10, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8", "#D9644A"])
    _bar("G02", ["Konu\nbulma", "İlk cümleyi\nyazma", "Fikirleri\nsıralama", "Sonucu\nyazma"], [10, 8, 6, 4], "Yazarken en çok zorlandığınız aşama", 12, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8"])
grafikler()

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.Y.5.2", v, TARIF[v])
        if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.Y.5.2", v, SET, etiket=(v in ETIKETLI)), "cizim": c}
    return SET, V

D01 = "Ali ile Zeynep, \"Okulumuzu nasıl daha güzel yapabiliriz?\" konulu yazıya başlamadan önce akıllarına gelen bütün fikirleri, iyi ya da kötü diye ayırmadan yapışkan notlara yazıp panoya yapıştırdılar."
D02 = "Defne, \"Ağaçların Yararları\" konulu yazısını planlamak için resimdeki çalışmayı yaptı. Dallardaki kutulara şunları yazdı: \"oksijen verir\", \"gölge yapar\", \"meyve verir\", \"hayvanlara yuva olur\", \"toprağı tutar\". Bir kutuyu henüz doldurmadı."
D03 = "Kaan, okul gezisini anlatan bir haber yazmadan önce resimdeki planı hazırladı. Plandaki simgeler sırasıyla \"Kim?\", \"Ne?\", \"Nerede?\", \"Ne zaman?\", \"Nasıl?\" ve \"Neden?\" sorularını göstermektedir. Kaan bir soruyu boş bırakmıştır."
D04 = "Selin, kedi ile köpeği karşılaştıran bir yazı yazmadan önce resimdeki şemayı hazırladı. Sol tarafa yalnız kediye, sağ tarafa yalnız köpeğe, ortadaki ortak alana ise ikisinde de bulunan özellikleri yazdı."
D05 = "Can, \"Fidan Nasıl Dikilir?\" başlıklı bir yazı yazmadan önce resimdeki şemayı hazırladı. Her kutunun altına o adımda yapılan işi yazacak."
D06 = "Türkçe öğretmeni sınıfın duvarına bir deniz feneri tablosu astı ve öğrencilerden bu tabloya bakarak bir yazı yazmalarını istedi. Defne tabloyu inceleyip yazmaya başladı."
D07 = "Can evde bir yazma çalışması yaptı. Öğretmeninin önerdiği gibi kum saatini çevirdi ve kum bitene kadar kalemini kâğıttan kaldırmadan, aklına gelen her şeyi yazdı. Yazım hatalarına da takılmadı. Süre bitince yazdıklarının içinden en beğendiği fikri seçip onu geliştirdi."
D08 = "Elif, okul gazetesi için okulun yanındaki fırının sahibi Hasan Bey'le konuştu. Önceden hazırladığı soruları sordu. İzin alarak cevapları telefonuna kaydetti, önemli yerleri de defterine not etti."
D09 = "Emre, evde ektiği fasulyenin büyümesini dört gün boyunca izledi. Her gün fidenin boyunu ve yapraklarını çizip duvara astı, gördüklerini de not etti. Sonra bu notlardan yararlanarak bir yazı yazdı."
D10 = "Öğretmen yeşil bir şeride \"Kapıyı açtığımda karşımda hiç beklemediğim biri duruyordu...\" cümlesini yazıp panoya astı. Öğrencilerden yazıyı bu cümleyle başlatıp sürdürmelerini istedi. Şeridin altına asılan üç sayfa, üç öğrencinin yazdıklarını göstermektedir."
D11 = "Resimde dört planlama tekniği görülmektedir: 1. Venn şeması, 2. akış şeması, 3. 5N1K planı, 4. kavram haritası."
D12 = "Ali, doğum günü pastasının nasıl yapıldığını anlatan bir tarif yazacak. 1. resimde ve 2. resimde Ali'nin düşündüğü iki farklı planlama tekniği görülmektedir."
G1 = "Türkçe öğretmeni 5-A sınıfındaki 28 öğrenciye \"Yazmaya başlamadan önce en çok hangi tekniği kullanıyorsunuz?\" diye sordu. Her öğrenci bir teknik seçti. Sonuçlar grafikte verilmiştir."
G2 = "Türkçe öğretmeni 5-A sınıfındaki 28 öğrenciye \"Yazarken en çok hangi aşamada zorlanıyorsunuz?\" diye sordu. Her öğrenci bir aşama seçti. Sonuçlar grafikte verilmiştir."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D01 + "\n\n<b>Ali ile Zeynep'in kullandığı planlama tekniği aşağıdakilerden hangisidir?</b>",
      ["Beyin fırtınası", "Venn şeması", "Akış şeması", "Görüşme"], "A",
      "Beyin fırtınasında bir konuda akla gelen bütün fikirler, değerlendirilmeden hızla not edilir.", "Ali ile Zeynep fikirleri ayırmadan yapışkan notlara yazıp panoya yapıştırmıştır; ampuller de fikir üretmeyi gösterir.", "Teknik beyin fırtınasıdır.",
      {"B": "Karıştırılan kavram: Venn şeması karşılaştırma içindir.", "C": "Karıştırılan kavram: akış şeması adımları sıralar.", "D": "Karıştırılan kavram: görüşmede bir kişiye soru sorulur."}, beceri="teknik belirleme", mantik="K2 teknik belirleme", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D02 + "\n\n<b>Defne boş kutuya aşağıdakilerden hangisini yazarsa planına uygun olur?</b>",
      ["kâğıt ve eşya yapımında kullanılır", "sonbaharda yaprakları sararır", "en uzun ağaç Amerika'dadır", "kışın dalları karla kaplanır"], "A",
      "Kavram haritasında dallara ana konuyla ilgili fikirler yazılır.", "Ana konu \"Ağaçların Yararları\"dır; diğer kutularda da yararlar vardır. Yalnız A bir yarar bildirir.", "Uygun olan A'dır.",
      {"B": "Doğru ama ilgisiz: bu bir yarar değildir.", "C": "Doğru ama ilgisiz: konu ağaçların yararlarıdır.", "D": "Doğru ama ilgisiz: bu bir yarar değildir."}, beceri="kavram haritası", mantik="K8 boşluk doldurma", **V("V02")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D03 + "\n\n<b>Kaan'ın planında boş bıraktığı soru aşağıdakilerden hangisidir?</b>",
      ["Nasıl?", "Kim?", "Nerede?", "Neden?"], "A",
      "5N1K planında Ne, Nerede, Ne zaman, Nasıl, Neden ve Kim sorularının her biri cevaplanır.", "Simgeler sırasıyla kim, ne, nerede, ne zaman, nasıl ve nedeni gösterir; boş satır dişli çark simgesinin, yani \"Nasıl?\" sorusunun satırıdır.", "Boş bırakılan soru \"Nasıl?\"dır.",
      {"B": "Veri okuma hatası: kişi simgesinin satırı doludur.", "C": "Veri okuma hatası: konum simgesinin satırı doludur.", "D": "Veri okuma hatası: soru işaretinin satırı doludur."}, beceri="5N1K", mantik="K2 eksik öğe belirleme", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", D03 + "\n\nKaan'ın plana yazacağı bilgiler:\na) 5-A sınıfı öğrencileri\nb) Etnografya Müzesi\nc) Cuma sabahı\nd) Tarih dersinde öğrendiklerini yerinde görmek için\n\n<b>Bu bilgiler plandaki sorularla nasıl eşleştirilmelidir?</b>",
      ["a-Kim?, b-Nerede?, c-Ne zaman?, d-Neden?", "a-Kim?, b-Ne zaman?, c-Nerede?, d-Neden?", "a-Ne?, b-Nerede?, c-Ne zaman?, d-Nasıl?", "a-Kim?, b-Nerede?, c-Neden?, d-Ne zaman?"], "A",
      "5N1K planında her bilgi, cevap verdiği soruya yazılır.", "Öğrenciler kişiyi (Kim?), müze yeri (Nerede?), cuma sabahı zamanı (Ne zaman?), son bilgi nedeni (Neden?) bildirir.", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: yer ile zaman yer değiştirmiştir.", "C": "Karıştırılan kavram: kişi \"Kim?\" sorusunun, neden \"Neden?\" sorusunun cevabıdır.", "D": "Karıştırılan kavram: zaman ile neden yer değiştirmiştir."}, beceri="5N1K", mantik="K6 eşleştirme", **V("V03")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", D04 + "\n\n<b>Selin'in şemada sol tarafa ve ortak alana yazacağı özellikler aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Sol taraf: miyavlar · Ortak alan: evde beslenebilir", "Sol taraf: havlar · Ortak alan: evde beslenebilir", "Sol taraf: miyavlar · Ortak alan: havlar", "Sol taraf: evde beslenebilir · Ortak alan: miyavlar"], "A",
      "Venn şemasında yalnız birine ait özellikler kendi tarafına, ikisinde de bulunanlar ortak alana yazılır.", "Miyavlamak yalnız kediye aittir (sol). Evde beslenebilmek ikisinde de vardır (ortak).", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: havlamak köpeğe aittir.", "C": "Karıştırılan kavram: havlamak ortak özellik değildir.", "D": "Ters ilişki: iki özellik yer değiştirmiştir."}, beceri="Venn şeması", mantik="K5 çok sütunlu", **V("V04")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D04 + "\n\n<b>Selin'in bu şemayı kullanma amacı aşağıdakilerden hangisidir?</b>",
      ["İki varlığın benzer ve farklı yönlerini göstermek", "Bir işin adımlarını sıralamak", "Bir olayın kim, ne, nerede sorularını cevaplamak", "Bir kişiyle görüşüp sorular sormak"], "A",
      "Venn şeması karşılaştırma yazılarında benzerlik ve farklılıkları göstermek için kullanılır.", "Selin kedi ile köpeği karşılaştıracaktır; şemada ayrı ve ortak alanlar vardır.", "Amaç A'dadır.",
      {"B": "Karıştırılan kavram: bu akış şemasının amacıdır.", "C": "Karıştırılan kavram: bu 5N1K planının amacıdır.", "D": "Karıştırılan kavram: bu görüşme yönteminin amacıdır."}, beceri="Venn şeması", mantik="K2 amaç belirleme", **V("V04")))
    S.append(Q("K", ["görselli", "metin", "sıralama"], "resim", D05 + "\n\nCan'ın kutulara yazacakları karışık olarak verilmiştir:\nI. Fidanın çevresini toprakla örtmek\nII. Toprağa bir çukur kazmak\nIII. Fidanı bol suyla sulamak\nIV. Fidanı çukura yerleştirmek\n\n<b>Kutulara soldan sağa doğru hangi sırayla yazılmalıdır?</b>",
      ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "II - IV - III - I"], "A",
      "Akış şemasında işler yapılış sırasına göre kutulara yazılır.", "1. kutuda çukur ve kürek (II), 2. kutuda çukura konmuş fidan (IV), 3. kutuda toprakla örtülmüş fidan (I), 4. kutuda sulama (III) vardır.", "Doğru sıra II - IV - I - III'tür.",
      {"B": "Ters ilişki: çukur kazılmadan fidan yerleştirilemez.", "C": "Ters ilişki: fidan konmadan örtülemez.", "D": "Ters ilişki: sulama en son yapılır."}, beceri="akış şeması", mantik="K7 sıralama", **V("V05")))
    S.append(Q("Z", ["görselli", "metin", "düzeltme"], "resim", D05 + "\n\nCan yazısına şöyle başladı: \"Fidan dikerken önce fidanı bol suyla sularız, sonra toprağa bir çukur kazarız.\"\n\n<b>Can'ın cümlesinin şemaya uygun olması için nasıl düzeltilmesi gerekir?</b>",
      ["Fidan dikerken önce toprağa bir çukur kazarız, sonra fidanı çukura yerleştiririz.", "Fidan dikerken önce fidanı toprakla örteriz, sonra çukur kazarız.", "Fidan dikerken önce fidanı sularız, sonra fidanı çukura yerleştiririz.", "Fidan dikerken önce çukur kazarız, sonra hemen sularız."], "A",
      "Süreç anlatan yazılarda adımlar akış şemasındaki sıraya göre yazılır.", "Şemada ilk adım çukur kazmak, ikinci adım fidanı yerleştirmektir; sulama en son yapılır.", "Doğru düzeltme A'dır.",
      {"B": "Ters ilişki: örtme, çukur kazmaktan sonra gelir.", "C": "Ters ilişki: sulama en son yapılır.", "D": "Eksik adım: yerleştirme ve örtme atlanmıştır."}, beceri="akış şeması", mantik="Tip3d düzeltme", **V("V05")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D06 + "\n\n<b>Defne'nin kullandığı yazma yöntemi aşağıdakilerden hangisidir?</b>",
      ["Resimden hareketle yazma", "Görüşme yaparak yazma", "İlk cümlesi verilen yazma", "Venn şemasıyla karşılaştırma"], "A",
      "Resimden hareketle yazmada bir resimdeki ayrıntılar incelenerek yazı oluşturulur.", "Defne öğretmenin gösterdiği deniz feneri tablosuna bakarak yazmaktadır.", "Yöntem resimden hareketle yazmadır.",
      {"B": "Karıştırılan kavram: kimseyle görüşülmemektedir.", "C": "Karıştırılan kavram: başlangıç cümlesi verilmemiştir.", "D": "Karıştırılan kavram: karşılaştırma yapılmamaktadır."}, beceri="yöntem belirleme", mantik="K2 yöntem belirleme", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", D06 + "\n\nÜç öğrenci Defne'nin yazısı hakkında şunları söyledi:\nSelin: \"Defne tablodaki deniz fenerini, denizi ve güneşi yazısında anlatabilir.\"\nKerem: \"Defne tablodan yola çıkarak deniz fenerinde geçen bir hikâye kurabilir.\"\nAda: \"Defne tabloya hiç bakmadan, aklına gelen herhangi bir konuda yazmalıdır.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Selin", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Resimden hareketle yazmada yazı, resimdeki ayrıntılara ve resmin uyandırdığı düşüncelere dayanır.", "Tablodaki ayrıntıları anlatmak (Selin) ve tablodan bir hikâye kurmak (Kerem) bu yönteme uygundur. Tabloya bakmadan yazmak yönteme aykırıdır (Ada).", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"B": "Eksik adım: Kerem'in sözü de doğrudur.", "C": "Karıştırılan kavram: Ada'nın sözü yanlıştır.", "D": "Karıştırılan kavram: Ada'nın sözü yanlıştır."}, beceri="resimden hareketle yazma", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V06")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", D07 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Bu teknikte belirli bir süre boyunca durmadan yazılır.\n2. Bu teknikte yazım hatalarını düzeltmek için sık sık durulur.\n3. Süre bitince yazılanlar arasından fikir seçilip geliştirilir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - Y - D", "D - D - Y", "Y - Y - D", "D - D - D"], "A",
      "Serbest yazmada belirli bir sürede durmadan yazılır; düzeltme sonraya bırakılır, sonra iyi fikirler seçilir.", "Can kum saati bitene kadar durmadan yazmıştır (1 D). Yazım hatalarına takılmamıştır (2 Y). Süre bitince bir fikri seçip geliştirmiştir (3 D).", "Doğru sıra D - Y - D'dir.",
      {"B": "Ters ilişki: hatalar için durulmaz, fikir seçilir.", "C": "Ters ilişki: 1 doğrudur.", "D": "Ters ilişki: 2 yanlıştır."}, beceri="serbest yazma", mantik="K9 D/Y", sabit_sira=True, **V("V07")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D08 + "\n\nGörüşme yaparak yazmayla ilgili şu yargılar ileri sürülmüştür:\nI. Sorular görüşmeden önce hazırlanır.\nII. Cevaplar izin alınarak kaydedilir ya da not edilir.\nIII. Görüşülen kişinin sözleri, yazıda istenildiği gibi değiştirilebilir.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Görüşmede sorular önceden hazırlanır, cevaplar doğru aktarılmak için kaydedilir; kişinin sözleri değiştirilmez.", "Elif soruları önceden hazırlamış (I), izin alarak kaydetmiş ve not almıştır (II). Sözleri değiştirmek görüşülen kişiye haksızlıktır (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlış, I doğrudur.", "D": "Ters ilişki: III yanlıştır."}, beceri="görüşme", mantik="K1 öncüllü", sabit_sira=True, **V("V08")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D09 + "\n\n<b>Aşağıdakilerden hangisi Emre'nin kullandığı yönteme <u>uygun değildir</u>?</b>",
      ["Fasulyenin nasıl büyüdüğünü görmeden, hayal ederek yazmak", "Fidenin boyundaki değişimi her gün not etmek", "Gördüklerini çizerek kaydetmek", "Notlarını gün sırasına göre yazıya aktarmak"], "A",
      "Gözlem yaparak yazmada yazı, doğrudan izlenen ve kaydedilen bilgilere dayanır.", "Emre fideyi dört gün izlemiş, çizmiş ve not almıştır. Görmeden hayal ederek yazmak gözleme dayanmaz.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: değişimi not etmek gözlemdir.", "C": "Doğru görünen yanlış sanma: Emre çizerek kaydetmiştir.", "D": "Doğru görünen yanlış sanma: notlar sırasıyla yazıya aktarılır."}, beceri="gözlem", mantik="K3 olumsuz", **V("V09")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D10 + "\n\n<b>Duvardaki üç sayfaya göre aşağıdakilerden hangisi söylenebilir?</b>",
      ["Aynı ilk cümleden yola çıkan öğrenciler farklı uzunlukta, farklı yazılar yazmıştır.", "Öğrencilerin hepsi aynı yazıyı yazmıştır.", "Öğrenciler ilk cümleyi kullanmadan yazmıştır.", "Öğretmen yazıların uzunluğunu önceden belirlemiştir."], "A",
      "İlk cümlesi verilen yazmada herkes aynı cümleyle başlar ama yazıyı kendi düşüncesiyle sürdürür.", "Sayfaların hepsi aynı yeşil satırla başlar; altlarındaki satır sayısı farklıdır.", "Söylenebilecek olan A'dır.",
      {"B": "Veri okuma hatası: sayfaların uzunluğu farklıdır.", "C": "Ters ilişki: her sayfa aynı satırla başlar.", "D": "Doğru ama ilgisiz: metinde böyle bir bilgi yoktur."}, beceri="ilk cümlesi verilen yazma", mantik="Tip3c çıkarım", **V("V10")))
    S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", D11 + "\n\nYazma amaçları:\na) Yaz ile kışı karşılaştırmak\nb) Bir deneyin adımlarını sırayla anlatmak\nc) Okulda yapılan bir etkinliği haber olarak yazmak\nd) \"Su\" konusundaki fikirleri bir merkezin çevresinde toplamak\n\n<b>Resimler ile amaçlar nasıl eşleştirilmelidir?</b>",
      ["1-a, 2-b, 3-c, 4-d", "1-b, 2-a, 3-c, 4-d", "1-a, 2-b, 3-d, 4-c", "1-c, 2-b, 3-a, 4-d"], "A",
      "Planlama tekniği yazma amacına göre seçilir.", "Karşılaştırma Venn şemasıyla (1-a), adımlar akış şemasıyla (2-b), haber 5N1K ile (3-c), bir konudaki fikirler kavram haritasıyla (4-d) planlanır.", "Doğru eşleştirme 1-a, 2-b, 3-c, 4-d'dir.",
      {"B": "Karıştırılan kavram: Venn ile akış şeması yer değiştirmiştir.", "C": "Karıştırılan kavram: 5N1K ile kavram haritası yer değiştirmiştir.", "D": "Karıştırılan kavram: Venn ile 5N1K yer değiştirmiştir."}, beceri="teknik–amaç", mantik="K6 eşleştirme", **V("V11")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D12 + "\n\n<b>Hangi resimdeki teknik Ali'nin yazısına uygundur? Neden?</b>",
      ["2. resim; tarifteki işler adım adım sıralanır.", "1. resim; tarifte iki pasta karşılaştırılır.", "1. resim; tarifte adımlar ortak alana yazılır.", "2. resim; tarifte hiç sıra gözetilmez."], "A",
      "Bir işin nasıl yapıldığını anlatan yazılar akış şemasıyla planlanır.", "Tarif, pastanın yapılış adımlarını sırayla anlatır; 2. resimdeki adım kutuları buna uygundur, ampul de doğru seçimi gösterir.", "Uygun teknik 2. resimdedir.",
      {"B": "Ters ilişki: tarif karşılaştırma yazısı değildir.", "C": "Karıştırılan kavram: Venn şemasında adım sıralanmaz.", "D": "Ters ilişki: tarifte sıra önemlidir."}, beceri="teknik seçme", mantik="K2 teknik seçme", **V("V12")))
    S.append(Q("O", ["metin", "tablo", "hata bulma"], "tablo", "Kerem, yazacağı yazılar için seçtiği planlama tekniklerini tabloya yazdı.\n\n<b>Kerem hangi satırda yazısına uygun olmayan bir teknik seçmiştir?</b>",
      ["1", "2", "3", "4"], "B",
      "Planlama tekniği yazının amacına uygun olmalıdır.", "Haber için 5N1K (1), karşılaştırma için Venn (3), bir konudaki fikirleri toplamak için kavram haritası (4) uygundur. Sabun yapımının adımları akış şemasıyla planlanmalıdır; Venn şeması uygun değildir (2).", "Uygun olmayan seçim 2. satırdadır.",
      {"A": "Doğru görünen yanlış sanma: haber 5N1K ile planlanır.", "C": "Doğru görünen yanlış sanma: karşılaştırma Venn ile yapılır.", "D": "Doğru görünen yanlış sanma: kavram haritası fikirleri toplar."}, beceri="teknik–amaç", mantik="K10 hata bulma", sabit_sira=True, baglam=False,
      tablo={"baslik": ["No", "Yazının konusu", "Seçilen teknik"], "satirlar": [["1", "Okulda yapılan bilim şenliği haberi", "5N1K planı"], ["2", "Evde sabun nasıl yapılır?", "Venn şeması"], ["3", "Köy ile şehir hayatı", "Venn şeması"], ["4", "Sağlıklı beslenme", "Kavram haritası"]]}))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Kaan, okul gazetesi için \"Okulumuzun Kütüphanesi Yenilendi\" başlıklı bir haber yazacak. Kütüphaneci Ayşe Hanım'la konuşma fırsatı var.\n\n<b>Kaan için en uygun yazma yolu aşağıdakilerden hangisidir?</b>",
      ["Kütüphaneciyle önceden hazırladığı sorularla görüşüp cevapları 5N1K planına yerleştirerek haberi yazmak", "Kütüphaneyi hiç görmeden hayal ettiği bir kütüphaneyi anlatmak", "Kütüphane ile parkı karşılaştıran bir Venn şeması hazırlamak", "Haberi yazmayı bırakıp yalnızca kütüphanenin resmini çizmek"], "A",
      "Yöntem ve teknik, yazının türüne ve elde olan olanaklara göre seçilir.", "Haber gerçek bilgilere dayanır; kütüphaneciyle görüşmek bilgi toplar, 5N1K da haberi düzenler.", "En uygun yol A'dır.",
      {"B": "Ters ilişki: haber gerçek bilgiye dayanır.", "C": "Doğru ama ilgisiz: haberin konusu karşılaştırma değildir.", "D": "Eksik adım: haber yazılmamış olur."}, beceri="yöntem seçme", mantik="Tip3k karar", baglam=False))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin en çok kullandığı teknik hangisidir?</b>",
      ["Beyin fırtınası", "Kavram haritası", "5N1K", "Venn şeması"], "A",
      "Sütun grafikte en uzun sütun en çok seçilen seçeneği gösterir.", "Beyin fırtınası 8, kavram haritası 7, 5N1K 6, akış şeması 4, Venn şeması 3 öğrencidir.", "En çok kullanılan beyin fırtınasıdır.",
      {"B": "Veri okuma hatası: kavram haritası 7'dir.", "C": "Veri okuma hatası: 5N1K 6'dır.", "D": "Veri okuma hatası: Venn şeması en az kullanılandır."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("Z", ["grafikli", "metin", "işlem"], "grafik", G1 + "\n\n<b>5N1K planını kullanan öğrenci sayısı, Venn şemasını kullanan öğrenci sayısının kaç katıdır?</b>",
      ["2", "3", "1", "6"], "A",
      "Bir sayının diğerinin kaç katı olduğu bölme ile bulunur.", "5N1K 6, Venn şeması 3 öğrencidir: 6 ÷ 3 = 2.", "5N1K kullananlar 2 katıdır.",
      {"B": "İşlem hatası: 6 − 3 = 3 farkı alınmıştır.", "C": "Veri okuma hatası: iki sayı eşit sanılmıştır.", "D": "Eksik adım: 5N1K sayısı yazılmıştır."}, beceri="grafikle işlem", mantik="K11 grafikle işlem", **V("G01")))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", D01 + "\n\n<b>Aşağıdakilerden hangisi bu teknik uygulanırken yapılmaması gereken bir davranıştır?</b>",
      ["Arkadaşının fikrini hemen eleştirip panodan kaldırmak", "Akla gelen her fikri not etmek", "Fikirleri kısa notlarla yazmak", "Arkadaşlarının fikirlerinden yeni fikirler türetmek"], "A",
      "Beyin fırtınasında fikirler ilk aşamada değerlendirilmez; bütün fikirler toplanır.", "Ali ile Zeynep fikirleri iyi ya da kötü diye ayırmadan yazmıştır. Fikirleri hemen eleştirmek yeni fikirlerin önünü keser.", "Yapılmaması gereken A'dır.",
      {"B": "Doğru görünen yanlış sanma: her fikir not edilir.", "C": "Doğru görünen yanlış sanma: kısa notlar kullanılır.", "D": "Doğru görünen yanlış sanma: fikirlerden yeni fikirler doğabilir."}, beceri="beyin fırtınası", mantik="K3 olumsuz", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "sıralama"], "resim", D01 + "\n\nAli ile Zeynep'in çalışmasının adımları karışık olarak verilmiştir:\nI. Benzer fikirleri bir araya topladılar.\nII. Yazının konusunu belirlediler.\nIII. Yazılarında kullanacakları en uygun fikirleri seçtiler.\nIV. Akıllarına gelen bütün fikirleri notlara yazdılar.\n\n<b>Doğru sıralama hangisidir?</b>",
      ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "II - IV - III - I"], "A",
      "Beyin fırtınasında önce konu belirlenir, fikirler toplanır, gruplanır ve en uygunları seçilir.", "Konu (II) belirlenmeden fikir üretilemez; fikirler yazılır (IV), benzerler gruplanır (I), en sonda en uygunları seçilir (III).", "Doğru sıra II - IV - I - III'tür.",
      {"B": "Ters ilişki: konu fikirlerden önce belirlenir.", "C": "Ters ilişki: yazılmamış fikirler gruplanamaz.", "D": "Ters ilişki: seçim, gruplamadan sonra yapılır."}, beceri="beyin fırtınası", mantik="K7 sıralama", **V("V01")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D02 + "\n\n<b>Defne'nin kullandığı planlama tekniği aşağıdakilerden hangisidir?</b>",
      ["Kavram haritası", "Akış şeması", "5N1K planı", "Serbest yazma"], "A",
      "Kavram haritasında ana konu ortaya yazılır, konuyla ilgili fikirler dallara yerleştirilir.", "Ortada ağaç resmi, çevresinde ana konuya bağlanan dal kutuları vardır.", "Teknik kavram haritasıdır.",
      {"B": "Karıştırılan kavram: akış şemasında kutular sırayla ilerler.", "C": "Karıştırılan kavram: 5N1K altı soru içerir.", "D": "Karıştırılan kavram: serbest yazmada şema kullanılmaz."}, beceri="teknik belirleme", mantik="K2 teknik belirleme", **V("V02")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D02 + "\n\nDefne'nin kullandığı teknikle ilgili şu yargılar ileri sürülmüştür:\nI. Ana konu ortaya yazılır.\nII. Konuyla ilgili fikirler ana konuya bağlanan kutulara yazılır.\nIII. Fikirler bir hikâyenin olay sırasına göre art arda dizilir.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Kavram haritasında ana konu merkezde, ilgili fikirler çevredeki dallardadır.", "Resimde merkezde ağaç (I), çevrede dallar (II) vardır. Fikirlerin olay sırasına göre dizilmesi akış şemasıdır (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III akış şemasıdır, I doğrudur.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="kavram haritası", mantik="K1 öncüllü", sabit_sira=True, **V("V02")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", D03 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Saat simgeli satıra gezinin nedeni yazılır.\n2. Konum simgeli satıra gezinin yapıldığı yer yazılır.\n3. Bu plan, bir olayı haber gibi anlatmak için uygundur.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["Y - D - D", "D - D - Y", "Y - Y - D", "D - Y - D"], "A",
      "5N1K planında her simge bir soruyu gösterir; plan haber yazılarında kullanılır.", "Saat simgesi \"Ne zaman?\" sorusudur, nedeni değil (1 Y). Konum simgesi \"Nerede?\" sorusudur (2 D). Plan haber yazmaya uygundur (3 D).", "Doğru sıra Y - D - D'dir.",
      {"B": "Ters ilişki: saat simgesi zamanı gösterir; plan habere uygundur.", "C": "Veri okuma hatası: konum simgesi yeri gösterir.", "D": "Ters ilişki: 1 yanlış, 2 doğrudur."}, beceri="5N1K", mantik="K9 D/Y", sabit_sira=True, **V("V03")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D03 + "\n\nÖğretmen şöyle açıkladı: \"Plandaki saat simgesi ① sorusunu, soru işareti simgesi ise ② sorusunu gösteriyor.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["Ne zaman? · Neden?", "Neden? · Ne zaman?", "Nerede? · Kim?", "Nasıl? · Ne?"], "A",
      "5N1K planında her simge bir soruyu temsil eder.", "Saat zamanı gösterir (Ne zaman?); soru işareti nedeni sorar (Neden?).", "Doğru sıra Ne zaman? · Neden?'dir.",
      {"B": "Ters ilişki: iki soru yer değiştirmiştir.", "C": "Karıştırılan kavram: konum ve kişi simgeleri başkadır.", "D": "Karıştırılan kavram: dişli çark ve kutu simgeleri başkadır."}, beceri="5N1K", mantik="K8 boşluk doldurma", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "hata bulma"], "resim", D04 + "\n\nSelin şemaya şunları yazdı:\n(1) Sol taraf: miyavlar\n(2) Sol taraf: ağaçlara kolayca tırmanır\n(3) Ortak alan: havlar\n(4) Sağ taraf: kuyruğunu sallayarak sevinir\n\n<b>Selin hangi bilgiyi yanlış yere yazmıştır?</b>",
      ["(1)", "(2)", "(3)", "(4)"], "C",
      "Venn şemasında ortak alana yalnızca ikisinde de bulunan özellikler yazılır.", "Miyavlamak ve tırmanmak kediye, kuyruk sallayarak sevinmek köpeğe aittir. Havlamak yalnız köpeğe aittir; ortak alana yazılamaz (3).", "Yanlış yere yazılan (3)'tür.",
      {"A": "Doğru görünen yanlış sanma: miyavlamak kediye aittir.", "B": "Doğru görünen yanlış sanma: tırmanmak kedinin özelliğidir.", "D": "Doğru görünen yanlış sanma: kuyruk sallamak köpeğe aittir."}, beceri="Venn şeması", mantik="K10 hata bulma", sabit_sira=True, **V("V04")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D05 + "\n\n<b>Can'ın bu yazı için resimdeki şemayı seçmesinin nedeni aşağıdakilerden hangisidir?</b>",
      ["Fidan dikmenin adımlarını yapılış sırasıyla gösterebilmek", "Fidan ile ağacı karşılaştırabilmek", "Fidan hakkındaki bütün fikirleri ortaya yazabilmek", "Fidan diken kişiyle görüşme yapabilmek"], "A",
      "Akış şeması, bir işin adımlarını sırayla göstermek için kullanılır.", "\"Fidan Nasıl Dikilir?\" bir işin adımlarını anlatır; kutular oklarla sırayla bağlanmıştır.", "Neden A'dadır.",
      {"B": "Karıştırılan kavram: karşılaştırma Venn şemasıyla yapılır.", "C": "Karıştırılan kavram: bu kavram haritasının işidir.", "D": "Karıştırılan kavram: bu görüşme yöntemidir."}, beceri="akış şeması", mantik="Tip3c çıkarım", **V("V05")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D06 + "\n\n<b>Defne'nin yazısına en uygun başlık aşağıdakilerden hangisidir?</b>",
      ["Mavi Denizdeki Deniz Feneri", "Ormanda Bir Gün", "Kardan Adam Yapalım", "Şehrin Kalabalık Sokakları"], "A",
      "Resimden hareketle yazılan yazının başlığı resimdeki konuyla ilgili olmalıdır.", "Tabloda deniz, güneş ve bir deniz feneri vardır.", "En uygun başlık A'dır.",
      {"B": "Doğru ama ilgisiz: tabloda orman yoktur.", "C": "Doğru ama ilgisiz: tabloda kar yoktur.", "D": "Doğru ama ilgisiz: tabloda şehir yoktur."}, beceri="resimden hareketle yazma", mantik="K2 başlık seçme", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "olumsuz", "uzun şıklı"], "resim", D07 + "\n\n<b>Aşağıdakilerden hangisi bu teknik uygulanırken yapılmaması gereken bir davranıştır?</b>",
      ["Her cümleden sonra durup yazım ve noktalama hatalarını tek tek düzeltmek", "Aklına gelen düşünceleri sırasına bakmadan kâğıda dökmek", "Süre boyunca kalemi kâğıttan kaldırmamaya çalışmak", "Süre bitince yazdıklarını okuyup en iyi fikri seçmek"], "A",
      "Serbest yazmada amaç düşünceleri akışı bozmadan kâğıda dökmektir; düzeltme sonraya bırakılır.", "Can hatalara takılmadan durmadan yazmıştır. Her cümlede durup düzeltmek akışı keser.", "Yapılmaması gereken A'dır.",
      {"B": "Doğru görünen yanlış sanma: düşünceler sırasız dökülebilir.", "C": "Doğru görünen yanlış sanma: kalem kaldırılmaz.", "D": "Doğru görünen yanlış sanma: süre bitince fikir seçilir."}, beceri="serbest yazma", mantik="K3 olumsuz", **V("V07")))
    S.append(Q("Z", ["görselli", "metin", "çok sütunlu"], "resim", D08 + "\n\n<b>Elif'in görüşmeden önce ve görüşme sırasında yaptıkları aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Önce: soruları hazırladı · Sırasında: cevapları izin alarak kaydedip not etti", "Önce: cevapları kaydetti · Sırasında: soruları hazırladı", "Önce: haberi yazdı · Sırasında: soruları hazırladı", "Önce: soruları hazırladı · Sırasında: haberi gazeteye gönderdi"], "A",
      "Görüşmeden önce sorular hazırlanır; görüşme sırasında cevaplar kaydedilir ve not alınır.", "Elif soruları önceden hazırlamış, görüşmede cevapları kaydedip not almıştır.", "Doğru eşleşme A'dadır.",
      {"B": "Ters ilişki: iki iş yer değiştirmiştir.", "C": "Ters ilişki: haber görüşmeden sonra yazılır.", "D": "Ters ilişki: haber görüşmeden sonra gönderilir."}, beceri="görüşme", mantik="K5 çok sütunlu", **V("V08")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D09 + "\n\n<b>Emre'nin kullandığı yazma yöntemi aşağıdakilerden hangisidir?</b>",
      ["Gözlem yaparak yazma", "Görüşme yaparak yazma", "Serbest yazma", "İlk cümlesi verilen yazma"], "A",
      "Gözlem yaparak yazmada bir olay ya da varlık izlenir, görülenler kaydedilip yazıya dönüştürülür.", "Emre fasulyeyi dört gün izlemiş, çizmiş ve not almıştır.", "Yöntem gözlem yaparak yazmadır.",
      {"B": "Karıştırılan kavram: kimseyle görüşülmemiştir.", "C": "Karıştırılan kavram: süreli yazma yapılmamıştır.", "D": "Karıştırılan kavram: ilk cümle verilmemiştir."}, beceri="yöntem belirleme", mantik="K2 yöntem belirleme", **V("V09")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", D10 + "\n\nÜç öğrenci bu çalışma hakkında şunları söyledi:\nSelin: \"Herkes aynı cümleyle başladığı hâlde farklı olaylar anlatılabilir.\"\nKerem: \"Yazının devamı, verilen ilk cümleyle uyumlu olmalıdır.\"\nAda: \"Verilen cümleyi beğenmeyen öğrenci, yazısına başka bir cümleyle başlayabilir.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Kerem", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "İlk cümlesi verilen yazmada yazı verilen cümleyle başlar; devamı o cümleyle uyumlu ve özgün olur.", "Aynı cümleden farklı yazılar çıkabilir (Selin) ve devam cümleyle uyumlu olmalıdır (Kerem). Verilen cümleyi değiştirmek bu yöntemin kuralına aykırıdır (Ada).", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"B": "Eksik adım: Selin'in sözü de doğrudur.", "C": "Karıştırılan kavram: Ada'nın sözü yanlıştır.", "D": "Karıştırılan kavram: Ada'nın sözü yanlıştır."}, beceri="ilk cümlesi verilen yazma", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V10")))
    S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", D11 + "\n\nYazılar:\na) \"Bir Bitkinin Hayatı: Tohumdan Meyveye\"\nb) \"Okulumuzda Kitap Fuarı Açıldı\"\nc) \"Kalem mi, Klavye mi?\"\nd) \"Doğayı Korumanın Yolları\"\n\n<b>Bu yazılar için resimdeki teknikler nasıl eşleştirilmelidir?</b>",
      ["a-2, b-3, c-1, d-4", "a-4, b-3, c-1, d-2", "a-2, b-1, c-3, d-4", "a-3, b-2, c-1, d-4"], "A",
      "Planlama tekniği yazının türüne ve amacına göre seçilir.", "Tohumdan meyveye geçen aşamalar akış şemasıyla (a-2), bir haber 5N1K ile (b-3), iki aracın karşılaştırması Venn ile (c-1), bir konunun yolları kavram haritasıyla (d-4) planlanır.", "Doğru eşleştirme a-2, b-3, c-1, d-4'tür.",
      {"B": "Karıştırılan kavram: akış şeması ile kavram haritası yer değiştirmiştir.", "C": "Karıştırılan kavram: Venn ile 5N1K yer değiştirmiştir.", "D": "Karıştırılan kavram: akış şeması ile 5N1K yer değiştirmiştir."}, beceri="teknik–amaç", mantik="K6 eşleştirme", **V("V11")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D12 + "\n\nÖğretmen Ali'ye şöyle dedi: \"Tarif gibi bir işin nasıl yapıldığını anlatan yazılar için ① uygundur. İki şeyi karşılaştırmak istediğinde ise ② kullanabilirsin.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["akış şeması · Venn şeması", "Venn şeması · akış şeması", "5N1K planı · kavram haritası", "kavram haritası · 5N1K planı"], "A",
      "Süreç yazıları akış şemasıyla, karşılaştırma yazıları Venn şemasıyla planlanır.", "2. resimdeki adım kutuları (akış şeması) tarife uygundur; 1. resimdeki Venn şeması karşılaştırma içindir.", "Doğru sıra akış şeması · Venn şeması'dır.",
      {"B": "Ters ilişki: iki teknik yer değiştirmiştir.", "C": "Karıştırılan kavram: 5N1K haber içindir.", "D": "Karıştırılan kavram: kavram haritası fikir toplamak içindir."}, beceri="teknik seçme", mantik="K8 boşluk doldurma", **V("V12")))
    S.append(Q("O", ["grafikli", "metin"], "grafik", G2 + "\n\n<b>Öğrencilerin en çok zorlandığı ikinci aşama aşağıdakilerden hangisidir?</b>",
      ["İlk cümleyi yazma", "Konu bulma", "Fikirleri sıralama", "Sonucu yazma"], "A",
      "Grafikte sütunlar büyükten küçüğe sıralanarak ikinci sıradaki bulunur.", "Konu bulma 10, ilk cümleyi yazma 8, fikirleri sıralama 6, sonucu yazma 4'tür; ikinci sırada ilk cümleyi yazma vardır.", "İkinci aşama ilk cümleyi yazmadır.",
      {"B": "Veri okuma hatası: konu bulma birinci sıradadır.", "C": "Veri okuma hatası: fikirleri sıralama üçüncü sıradadır.", "D": "Veri okuma hatası: sonucu yazma en az seçilendir."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G02")))
    S.append(Q("Z", ["grafikli", "metin", "karar", "uzun şıklı"], "grafik", G2 + "\n\n<b>Öğretmen en çok zorlanılan aşama için aşağıdaki çalışmalardan hangisini yaparsa en uygun seçimi yapmış olur?</b>",
      ["Sınıfça beyin fırtınası yapıp akla gelen konuları panoya yazmak", "Öğrencilere yazılarının son cümlesini nasıl yazacaklarını göstermek", "Öğrencilerden fikirlerini akış şemasına sıralamalarını istemek", "Öğrencilere yazım ve noktalama kurallarını tekrar ettirmek"], "A",
      "Planlama tekniği, giderilmek istenen soruna göre seçilir; beyin fırtınası konu ve fikir bulmaya yardım eder.", "En çok zorlanılan aşama konu bulmadır (10). Beyin fırtınası konu bulmaya yardım eder.", "En uygun seçim A'dır.",
      {"B": "Doğru ama ilgisiz: sonuç yazma en az zorlanılan aşamadır.", "C": "Doğru ama ilgisiz: fikir sıralama en çok zorlanılan aşama değildir.", "D": "Doğru ama ilgisiz: yazım kuralları grafikteki sorun değildir."}, beceri="teknik seçme", mantik="Tip3k karar", **V("G02")))
    S.append(Q("O", ["metin", "düzeltme"], "metin", "Ali, arkadaşlarına şöyle dedi: \"Kek yapımını adım adım anlatan bir yazı yazacağım. Bunun için Venn şeması kullanacağım, çünkü Venn şeması işleri yapılış sırasına göre gösterir.\"\n\n<b>Ali'nin sözünün doğru olması için nasıl düzeltilmesi gerekir?</b>",
      ["Akış şeması kullanacağım, çünkü akış şeması işleri yapılış sırasına göre gösterir.", "Venn şeması kullanacağım, çünkü Venn şeması iki şeyi karşılaştırır.", "Hiçbir teknik kullanmayacağım, çünkü kek yapımı kolaydır.", "Kavram haritası kullanacağım, çünkü kavram haritası iki şeyi karşılaştırır."], "A",
      "Bir işin adımlarını anlatan yazılar akış şemasıyla planlanır; Venn şeması karşılaştırma içindir.", "Ali'nin amacı adım adım anlatmaktır; buna akış şeması uygundur. Venn şeması sıralama yapmaz.", "Doğru düzeltme A'dır.",
      {"B": "Eksik adım: Venn'in tanımı doğru ama Ali'nin amacına uymaz.", "C": "Ters ilişki: plan yazıyı düzenler.", "D": "Karıştırılan kavram: kavram haritası karşılaştırma yapmaz."}, beceri="teknik–amaç", mantik="Tip3d düzeltme", baglam=False))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "Yazma amaçları:\n1. Bir arkadaşıyla konuşup onun hobisini anlatan bir yazı yazmak\n2. Bir hafta boyunca ayın şeklindeki değişimi izleyip yazmak\n3. On dakika içinde aklına gelen her şeyi yazıp sonra fikir seçmek\n\nYöntemler:\na) Gözlem yaparak yazma\nb) Serbest yazma\nc) Görüşme yaparak yazma\n\n<b>Amaçlar ile yöntemler nasıl eşleştirilmelidir?</b>",
      ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"], "A",
      "Yazma yöntemi, bilginin nereden ve nasıl toplanacağına göre seçilir.", "Bir kişiyle konuşmak görüşmedir (1-c), ayı izlemek gözlemdir (2-a), süreli ve durmadan yazmak serbest yazmadır (3-b).", "Doğru eşleştirme 1-c, 2-a, 3-b'dir.",
      {"B": "Karıştırılan kavram: görüşme ile gözlem yer değiştirmiştir.", "C": "Karıştırılan kavram: gözlem ile serbest yazma yer değiştirmiştir.", "D": "Karıştırılan kavram: görüşme ile serbest yazma yer değiştirmiştir."}, beceri="amaç–yöntem", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("Z", ["metin", "D/Y"], "metin", "Öğretmen, yazma teknikleriyle ilgili şu cümleleri tahtaya yazdı ve öğrencilerden doğru (D) ya da yanlış (Y) olarak işaretlemelerini istedi:\n1. Bir olayı haber gibi yazarken 5N1K planı kullanılabilir.\n2. Kavram haritası, iki varlığın benzerliklerini ve farklarını göstermek için kullanılır.\n3. Beyin fırtınası, bir konuda çok sayıda fikir bulmaya yardım eder.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - Y - D", "D - D - Y", "Y - Y - D", "D - D - D"], "A",
      "Her planlama tekniğinin belli bir amacı vardır.", "Haber 5N1K ile planlanır (1 D). Benzerlik ve farklılıklar Venn şemasıyla gösterilir, kavram haritasıyla değil (2 Y). Beyin fırtınası fikir bulmaya yarar (3 D).", "Doğru sıra D - Y - D'dir.",
      {"B": "Karıştırılan kavram: 2 Venn şemasını anlatır; 3 doğrudur.", "C": "Ters ilişki: 1 doğrudur.", "D": "Karıştırılan kavram: 2 yanlıştır."}, beceri="teknik–amaç", mantik="K9 D/Y", sabit_sira=True, baglam=False))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D09 + "\n\nÖğretmen Emre'nin çalışmasını şöyle anlattı: \"Emre dört gün boyunca fideyi ① ve gördüklerini ② ; yazısını da bu notlara dayanarak yazdı.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["dikkatle izledi · çizip not etti", "hayal etti · arkadaşlarına sordu", "sözlükte aradı · ezberledi", "sınıfa anlattı · sildi"], "A",
      "Gözlem yaparak yazmada önce izlenir, görülenler kaydedilir, sonra yazıya dönüştürülür.", "Emre fideyi her gün izlemiş, boyunu ve yapraklarını çizip not etmiştir.", "Doğru sıra A'dadır.",
      {"B": "Ters ilişki: gözlem hayale ya da başkasına dayanmaz.", "C": "Doğru ama ilgisiz: sözlük ve ezber söz konusu değildir.", "D": "Ters ilişki: notlar silinmemiş, kullanılmıştır."}, beceri="gözlem", mantik="K8 boşluk doldurma", **V("V09")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D05 + "\n\nCümleler:\na) Fidanı çukura dik olarak yerleştiririz.\nb) Fidanın dibine bol su dökeriz.\nc) Kürekle toprağı kazıp bir çukur açarız.\nd) Fidanın çevresini toprakla doldururuz.\n\n<b>Bu cümleler şemadaki kutulara soldan sağa doğru hangi sırayla yazılmalıdır?</b>",
      ["c, a, d, b", "a, c, d, b", "c, d, a, b", "c, a, b, d"], "A",
      "Akış şemasındaki her kutuya, resmindeki adımı anlatan cümle yazılır.", "1. kutuda çukur kazma (c), 2. kutuda fidanı yerleştirme (a), 3. kutuda toprakla örtme (d), 4. kutuda sulama (b) vardır.", "Doğru sıra c, a, d, b'dir.",
      {"B": "Ters ilişki: çukur kazılmadan fidan yerleştirilemez.", "C": "Ters ilişki: fidan yerleştirilmeden toprakla örtülemez.", "D": "Ters ilişki: sulama en son yapılır."}, beceri="akış şeması", mantik="K6 eşleştirme", **V("V05")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D08 + "\n\n<b>Elif'in görüşmede cevapları telefonuna kaydetmesinin en önemli yararı aşağıdakilerden hangisidir?</b>",
      ["Hasan Bey'in söylediklerini yazısına doğru ve eksiksiz aktarabilmek", "Görüşmeyi daha kısa sürede bitirebilmek", "Soruları önceden hazırlamaya gerek bırakmamak", "Hasan Bey'in sesini arkadaşlarına dinletmek"], "A",
      "Görüşmede kayıt almak, görüşülen kişinin sözlerinin doğru aktarılmasını sağlar.", "Elif hem kayıt almış hem not etmiştir; böylece söylenenleri yazısına doğru aktarabilir.", "Yarar A'dadır.",
      {"B": "Doğru ama ilgisiz: kayıt süreyi kısaltmaz.", "C": "Ters ilişki: Elif soruları önceden hazırlamıştır.", "D": "Doğru ama ilgisiz: amaç yazıyı doğru yazmaktır."}, beceri="görüşme", mantik="Tip3c çıkarım", **V("V08")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D12 + "\n\nBu durumla ilgili şu yargılar ileri sürülmüştür:\nI. Planlama tekniği yazının amacına göre seçilmelidir.\nII. Tarif yazmak için 2. resimdeki teknik uygundur.\nIII. 1. resimdeki teknik, bir işin adımlarını sıralamak için kullanılır.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Teknik amaca göre seçilir; adımlar akış şemasıyla, karşılaştırmalar Venn şemasıyla planlanır.", "Teknik amaca göre seçilir (I); tarif için adım kutuları uygundur (II). 1. resimdeki Venn şeması adım sıralamaz, karşılaştırma yapar (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlış, I doğrudur.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="teknik seçme", mantik="K1 öncüllü", sabit_sira=True, **V("V12")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D11 + "\n\nZeynep, \"Okulumuzda Bilim Şenliği Yapıldı\" başlıklı bir haber yazacak.\n\n<b>Zeynep yazısını planlamak için hangi resimdeki tekniği kullanmalıdır?</b>",
      ["3. resim", "1. resim", "2. resim", "4. resim"], "A",
      "Haber yazılarında olayın kim, ne, nerede, ne zaman, nasıl ve neden sorularına cevap verilir.", "Bilim şenliği bir haber konusudur; 3. resimdeki 5N1K planı habere uygundur.", "Uygun teknik 3. resimdedir.",
      {"B": "Karıştırılan kavram: Venn şeması karşılaştırma içindir.", "C": "Karıştırılan kavram: akış şeması adımları sıralar.", "D": "Karıştırılan kavram: kavram haritası fikir toplamak içindir."}, beceri="teknik seçme", mantik="K2 teknik seçme", sabit_sira=True, **V("V11")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D04 + "\n\n<b>Aşağıdakilerden hangisi şemanın ortak alanına <u>yazılamaz</u>?</b>",
      ["Havlar.", "Dört ayaklıdır.", "Evde beslenebilir.", "Tüyleri vardır."], "A",
      "Venn şemasının ortak alanına iki varlıkta da bulunan özellikler yazılır.", "Dört ayaklı olmak, evde beslenebilmek ve tüylü olmak ikisinde de vardır. Havlamak yalnız köpeğe aittir.", "Ortak alana yazılamayacak olan A'dır.",
      {"B": "Doğru görünen yanlış sanma: ikisi de dört ayaklıdır.", "C": "Doğru görünen yanlış sanma: ikisi de evde beslenebilir.", "D": "Doğru görünen yanlış sanma: ikisinin de tüyü vardır."}, beceri="Venn şeması", mantik="K3 olumsuz", **V("V04")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D07 + "\n\n<b>Can'ın kullandığı teknik ve masadaki kum saatinin görevi aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Teknik: serbest yazma · Kum saati: yazma süresini belirlemek", "Teknik: görüşme · Kum saati: yazma süresini belirlemek", "Teknik: serbest yazma · Kum saati: hataları göstermek", "Teknik: akış şeması · Kum saati: adımları sıralamak"], "A",
      "Serbest yazma belirli bir süre içinde durmadan yazmaktır.", "Can kum saati bitene kadar durmadan yazmıştır; kum saati süreyi gösterir.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: kimseyle görüşülmemiştir.", "C": "Doğru ama ilgisiz: kum saati hata göstermez.", "D": "Karıştırılan kavram: akış şeması kullanılmamıştır."}, beceri="serbest yazma", mantik="K5 çok sütunlu", **V("V07")))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Selin, Türkçe dersi için \"Şehirde mi, Köyde mi Yaşamak?\" başlıklı bir yazı yazacak. Yazısında iki yerin benzer ve farklı yönlerini anlatmak istiyor.\n\n<b>Selin için en uygun planlama yolu aşağıdakilerden hangisidir?</b>",
      ["Venn şeması çizip iki yerin yalnız kendine ait ve ortak özelliklerini yazmak", "Akış şeması çizip köyden şehre gitmenin adımlarını sıralamak", "5N1K planıyla şehirde olan bir olayın haberini planlamak", "Hiç plan yapmadan aklına gelen ilk cümleyle yazmaya başlamak"], "A",
      "Karşılaştırma yazıları Venn şemasıyla planlanır.", "Selin iki yeri karşılaştıracaktır; Venn şeması benzerlik ve farklılıkları düzenler.", "En uygun yol A'dır.",
      {"B": "Doğru ama ilgisiz: yazı bir yolculuğun adımlarını anlatmaz.", "C": "Karıştırılan kavram: yazı bir haber değildir.", "D": "Eksik adım: plan yapmamak yazıyı dağınık bırakır."}, beceri="teknik seçme", mantik="Tip3k karar", baglam=False))
    S.append(Q("O", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Kullanan öğrenci sayısı akış şemasından fazla, kavram haritasından az olan teknik hangisidir?</b>",
      ["5N1K", "Beyin fırtınası", "Venn şeması", "Akış şeması"], "A",
      "Grafikte iki değer arasında kalan değer, sütun boyları karşılaştırılarak bulunur.", "Akış şeması 4, kavram haritası 7'dir. Bu ikisinin arasında 5N1K (6) vardır.", "Doğru cevap 5N1K'dir.",
      {"B": "Veri okuma hatası: beyin fırtınası 8'dir, kavram haritasından fazladır.", "C": "Veri okuma hatası: Venn şeması 3'tür, akış şemasından azdır.", "D": "Ters ilişki: akış şeması kendisinden fazla olamaz."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("Z", ["metin", "görüş"], "metin", "Öğretmen, \"Yazmadan önce plan yapmak neden önemlidir?\" diye sordu. Üç öğrenci şöyle cevap verdi:\nSelin: \"Plan, düşüncelerimizi sıraya koymamıza yardım eder.\"\nKerem: \"Plan yapınca yazarken konunun dışına çıkmayız.\"\nAda: \"Plan yapan kişi yazdıktan sonra yazısını kontrol etmek zorunda kalmaz.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Selin", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Plan yazıyı düzenler ve konu bütünlüğünü korur; ama plan yapılsa da yazı sonunda kontrol edilir.", "Selin ve Kerem planın yararlarını doğru anlatır. Plan yapılsa da düzeltme adımı atlanmaz; Ada yanlıştır.", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"B": "Eksik adım: Kerem'in sözü de doğrudur.", "C": "Karıştırılan kavram: Ada'nın sözü yanlıştır.", "D": "Karıştırılan kavram: Ada'nın sözü yanlıştır."}, beceri="planlama", mantik="K13 görüş değerlendirme", sabit_sira=True, baglam=False))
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
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_Y2", baslik_konu="Yazma Teknikleri")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
