"""T.Y.5.1 · Yazma sürecini yönetebilme · Test 01 (20) + Test 02 (20) + Test 03 (10).
Yazma şekli ve türü, amaç ve hedef kitle, ortam ve araç seçimi, yazılı etkileşimi başlatma-sürdürme-sonlandırma, yazma sürecinin adımları. Kullanım: python3 y1_testler.py [1 2 3]"""
import sys, json, os, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.Y.5.1", "Yazma sürecini yönetebilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · yazma süreci"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.Y.5.1/"
GK = "/mnt/project-files/gorseller/turkce/5/T.Y.5.1/"
ETIKETLI = {"V01", "V03", "V04", "V05", "V06", "V12"}
TARIF = {
 "V01": "Dört resim: 1 mektup ve zarf, 2 balonlu davetiye, 3 kartpostal, 4 kilitli günlük.",
 "V02": "Zeynep sandalyede telefonla mesajlaşıyor; yanda büyütülmüş ekran: altı mesaj balonu (sağda Zeynep, solda Kaan).",
 "V03": "İki resim: 1 beş mesajlı yazışma ekranı; 2 yalnızca iki mesajlı yazışma ekranı.",
 "V04": "İki resim: 1 Ali masada kâğıda yazıyor, masada dedesinin fotoğrafı; 2 Ali sandalyede telefondan mesaj yazıyor, yanda mesaj ekranı.",
 "V05": "Dört resim: 1 kâğıt ve kalem, 2 bilgisayar, 3 tablet ve kalemi, 4 notların asılı olduğu pano.",
 "V06": "Dört resim: 1 fikir haritası, 2 taslak sayfa, 3 kırmızıyla düzeltilmiş sayfa, 4 panoya asılmış temiz sayfa.",
 "V07": "Okul önünde ayaklı panoda turuncu tekir kedi resimli kayıp duyurusu; Defne ve iki öğrenci bakıyor.",
 "V08": "Sokakta Emre uzattığı eliyle komşu dedeye kalpli kart ve çiçek veriyor.",
 "V09": "Mutfakta anne buzdolabındaki madde işaretli listeyi gösteriyor; Can elinde alışveriş sepetiyle.",
 "V10": "Gece odasında Elif masada mor günlüğüne yazıyor; masada gezi fotoğrafı, pencerede ay.",
 "V11": "Zeynep masadaki büyük bilgisayar ekranının önünde; ekranda e-posta: alıcı ve konu satırları, metin, ek dosya, yeşil gönder düğmesi.",
 "V12": "İki resim, dağda kamp: 1 ayakta Emre ve yanında üstü çarpılı bilgisayar; 2 Emre kamp masasında defterine yazıyor.",
 "G01": "Sütun grafik, arkadaşına en çok hangi yolla yazdığı (28 öğrenci): kısa mesaj 12, not kâğıdı 7, e-posta 4, mektup 3, kartpostal 2.",
 "G02": "Sütun grafik, yazmaya başlamadan önce ne yaptığı (28 öğrenci): fikirleri listelerim 9, hemen yazmaya başlarım 8, fikir haritası çizerim 6, konuyu araştırırım 5.",
}

def _bar(ad, e, d, baslik, ymax, renk):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=renk, edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel("Öğrenci sayısı"); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False); plt.xticks(fontsize=10)
    fig.tight_layout(); fig.savefig(GK + f"T5_Y1_{ad}.png", facecolor="white"); plt.close(fig)

def grafikler():
    _bar("G01", ["Kısa\nmesaj", "Not\nkâğıdı", "E-posta", "Mektup", "Kartpostal"], [12, 7, 4, 3, 2], "Arkadaşınıza en çok hangi yolla yazıyorsunuz?", 14, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8", "#D9644A"])
    _bar("G02", ["Fikirleri\nlistelerim", "Hemen yazmaya\nbaşlarım", "Fikir haritası\nçizerim", "Konuyu\naraştırırım"], [9, 8, 6, 5], "Yazmaya başlamadan önce ne yaparsınız?", 11, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8"])
grafikler()

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.Y.5.1", v, TARIF[v])
        if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.Y.5.1", v, SET, etiket=(v in ETIKETLI)), "cizim": c}
    return SET, V

D01 = "Resimde dört yazı görülmektedir: 1. mektup, 2. davetiye, 3. kartpostal, 4. günlük."
D02 = "Zeynep, sınıf arkadaşı Kaan'la telefondan yazıştı. Resimde sağdaki balonlar Zeynep'in, soldakiler Kaan'ın mesajlarıdır.\n(1) Zeynep: Merhaba Kaan, nasılsın?\n(2) Kaan: İyiyim, sen nasılsın?\n(3) Zeynep: Ben de iyiyim. Yarınki fen ödevinin konusu neydi? Not almayı unuttum.\n(4) Kaan: Bitkilerin büyümesi. Kitabın 40. sayfasına bakabilirsin.\n(5) Zeynep: Çok teşekkür ederim, yarın görüşürüz!\n(6) Kaan: Rica ederim, görüşürüz."
D03 = "Resimde iki yazışma görülmektedir.\n1. yazışma: Can: \"Merhaba Defne.\" · Defne: \"Merhaba Can.\" · Can: \"Matematik ödevinin hangi sayfada olduğunu söyleyebilir misin?\" · Defne: \"Tabii, 25. sayfada. Kolay gelsin.\" · Can: \"Teşekkürler, iyi akşamlar.\"\n2. yazışma: Can: \"Matematik ödevini hemen bana gönder, bakacağım, çabuk ol.\" · Defne: \"Daha bitirmedim. Hangi soruyu soruyorsun?\" (Can bu mesaja cevap vermemiştir.)"
D04 = "Ali iki farklı yazı yazdı. 1. resimde köyde yaşayan dedesine kâğıda mektup yazıyor. 2. resimde arkadaşı Emre'ye telefondan kısa mesaj yazıyor."
D05 = "Resimde yazı yazarken kullanılabilecek dört araç ve ortam görülmektedir: 1. kâğıt ve kalem, 2. bilgisayar, 3. tablet ve kalemi, 4. okul panosu."
D06 = "Defne, \"Okulumuzun Bahçesi\" başlıklı bir yazı yazdı. Resimler Defne'nin yazarken yaptığı çalışmaları sırasıyla göstermektedir."
D07 = "Defne'nin kedisi Pamuk kayboldu. Defne, kedisini bulmak için okulun önündeki panoya bir duyuru astı."
D08 = "Emre'nin bisikleti bozulunca komşusu Hasan Amca onu tamir etti. Emre de Hasan Amca'ya çiçekle birlikte kendi yazdığı bir kart verdi."
D09 = "Annesi Can'ı markete gönderirken alınacakları bir kâğıda alt alta, her birinin başına bir işaret koyarak yazdı ve kâğıdı buzdolabına astı."
D10 = "Elif, okul gezisinden döndüğü akşam o gün yaşadıklarını ve hissettiklerini kilitli defterine yazıyor."
D11 = "Zeynep, hazırladığı ödevi öğretmenine e-postayla gönderecek. Resimde bilgisayar ekranındaki e-posta sayfası görülmektedir."
D12 = "Emre ailesiyle dağda kamp yapıyor. Kampta elektrik yok. Emre o gün yaşadıklarını anı olarak yazmak istiyor."
G1 = "Türkçe öğretmeni 5-A sınıfındaki 28 öğrenciye \"Arkadaşınıza en çok hangi yolla yazıyorsunuz?\" diye sordu. Her öğrenci bir yol seçti. Sonuçlar grafikte verilmiştir."
G2 = "Türkçe öğretmeni 5-A sınıfındaki 28 öğrenciye \"Bir yazı yazmaya başlamadan önce ne yaparsınız?\" diye sordu. Her öğrenci bir seçenek işaretledi. Sonuçlar grafikte verilmiştir."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "eşleştirme"], "resim", D01 + "\n\nYazma amaçları:\na) Arkadaşlarını doğum günü partisine çağırmak\nb) Tatilde gezdiği yerden kısa bir selam göndermek\nc) Yaşadıklarını ve duygularını yalnızca kendisi için yazmak\nd) Uzaktaki bir yakınına ayrıntılı haber vermek\n\n<b>Resimlerdeki yazılar ile amaçlar nasıl eşleştirilmelidir?</b>",
      ["1-d, 2-a, 3-b, 4-c", "1-b, 2-a, 3-d, 4-c", "1-d, 2-c, 3-b, 4-a", "1-a, 2-d, 3-b, 4-c"], "A",
      "Yazı türü, yazma amacına göre seçilir.", "Mektupla uzaktaki birine ayrıntılı haber verilir (1-d), davetiyeyle bir etkinliğe çağrılır (2-a), kartpostalla gezilen yerden kısa selam gönderilir (3-b), günlüğe kişinin kendisi için yazılır (4-c).", "Doğru eşleştirme 1-d, 2-a, 3-b, 4-c'dir.",
      {"B": "Karıştırılan kavram: mektup ile kartpostal yer değiştirmiştir.", "C": "Karıştırılan kavram: davetiye ile günlük yer değiştirmiştir.", "D": "Karıştırılan kavram: mektup ile davetiye yer değiştirmiştir."}, beceri="tür–amaç", mantik="K6 eşleştirme", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", D02 + "\n\n<b>Bu yazışmada yazışmanın başlatıldığı ve sonlandırıldığı mesajlar aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Başlatma: (1) ve (2) · Sonlandırma: (5) ve (6)", "Başlatma: (1) ve (2) · Sonlandırma: (3) ve (4)", "Başlatma: (3) ve (4) · Sonlandırma: (5) ve (6)", "Başlatma: (5) ve (6) · Sonlandırma: (1) ve (2)"], "A",
      "Yazılı etkileşim selamlaşmayla başlatılır, asıl konu konuşularak sürdürülür, teşekkür ve vedalaşmayla sonlandırılır.", "(1) ve (2) selamlaşmadır; (3) ve (4) ödev konusunu konuşur; (5) ve (6) teşekkür ve vedalaşmadır.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: (3) ve (4) yazışmanın sürdürüldüğü mesajlardır.", "C": "Karıştırılan kavram: (3) ve (4) başlatma değildir.", "D": "Ters ilişki: başlatma ve sonlandırma yer değiştirmiştir."}, beceri="yazılı etkileşim", mantik="K5 çok sütunlu", **V("V02")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D02 + "\n\n<b>Zeynep'in bu yazışmayı başlatma amacı aşağıdakilerden hangisidir?</b>",
      ["Yarınki fen ödevinin konusunu öğrenmek", "Kaan'ı doğum gününe çağırmak", "Kaan'a ödevini göndermek", "Kaan'a bir kitap önermek"], "A",
      "Yazılı etkileşimin bir amacı vardır; bu amaç yazışmanın sürdürüldüğü bölümde ortaya çıkar.", "Zeynep (3). mesajda fen ödevinin konusunu sorar; not almayı unuttuğunu söyler.", "Amaç A'dadır.",
      {"B": "Doğru ama ilgisiz: davetten söz edilmez.", "C": "Ters ilişki: Zeynep ödev göndermez, ödevin konusunu sorar.", "D": "Veri okuma hatası: kitap sayfasını Kaan verir, öneri yapılmaz."}, beceri="yazışma amacı", mantik="K2 amaç belirleme", **V("V02")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D03 + "\n\n2. yazışmayla ilgili şu yargılar ileri sürülmüştür:\nI. Can yazışmayı selamlaşmadan başlatmıştır.\nII. Yazışma teşekkür ya da vedalaşmayla sonlandırılmamıştır.\nIII. Defne, Can'ın mesajına hiç cevap vermemiştir.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Yazılı etkileşimde başlatma, sürdürme ve sonlandırma aşamalarının hepsi bulunmalıdır.", "Can selam vermeden istekle başlamıştır (I). Can Defne'nin sorusuna cevap vermediği için yazışma vedalaşmadan kalmıştır (II). Defne cevap vermiştir; cevap vermeyen Can'dır (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: Defne cevap vermiştir.", "D": "Ters ilişki: III yanlıştır."}, beceri="yazılı etkileşim", mantik="K1 öncüllü", sabit_sira=True, **V("V03")))
    S.append(Q("O", ["görselli", "metin", "bağlam"], "resim", D04 + "\n\n<b>Ali'nin dedesine yazdığı mektuba başlamak için en uygun cümle aşağıdakilerden hangisidir?</b>",
      ["Sevgili dedeciğim, nasılsın? Seni çok özledim.", "Naber dede, ne var ne yok?", "Dede, hemen bana cevap yaz.", "Selam, hadi bye, görüşürüz."], "A",
      "Yazının dili, okuyacak kişiye (hedef kitleye) göre seçilir; büyüklere saygılı ve özenli bir dil kullanılır.", "Ali dedesine mektup yazmaktadır; saygılı bir hitap ve hâl hatır sormak mektubun başına uygundur.", "En uygun cümle A'dır.",
      {"B": "Karıştırılan kavram: bu dil arkadaşlar arasında kullanılır.", "C": "Ters ilişki: emir bildiren dil büyüklere uygun değildir.", "D": "Karıştırılan kavram: vedalaşma sözüyle mektuba başlanmaz."}, beceri="hedef kitle", mantik="K2 hedef kitleye uygun dil", **V("V04")))
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", D04 + "\n\n<b>Ali'nin dedesine yazdığı mektupta aşağıdakilerden hangisini yapması <u>uygun değildir</u>?</b>",
      ["Kısaltmalar ve ifade simgeleriyle yazmak", "Saygılı bir hitapla başlamak", "Okunaklı bir el yazısı kullanmak", "Dedesine sevgilerini iletmek"], "A",
      "Mektupta okuyucuya uygun, özenli ve anlaşılır bir dil kullanılır.", "Kısaltma ve simgeler kısa mesajlarda kullanılır; dedesine yazdığı mektupta anlaşılmayı zorlaştırır ve özensiz görünür.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: saygılı hitap uygundur.", "C": "Doğru görünen yanlış sanma: okunaklı yazmak gerekir.", "D": "Doğru görünen yanlış sanma: sevgi iletmek mektuba uygundur."}, beceri="hedef kitle", mantik="K3 olumsuz", **V("V04")))
    S.append(Q("Z", ["görselli", "metin", "karar", "uzun şıklı"], "resim", D05 + " 5-A sınıfı, okul bahçesini temiz tutmak için bütün okula bir çağrı yapmak istiyor.\n\n<b>Bu amaç için en uygun seçim aşağıdakilerden hangisidir?</b>",
      ["4. resimdeki panoya, herkesin görebileceği kısa ve okunaklı bir duyuru asmak", "1. resimdeki kâğıda uzun bir yazı yazıp sınıfın dolabında saklamak", "3. resimdeki tablete not alıp yalnızca sınıf başkanına göstermek", "2. resimdeki bilgisayarda bir günlük tutup kimseyle paylaşmamak"], "A",
      "Yazma ortamı ve aracı, yazının ulaşacağı kişilere göre seçilir.", "Çağrı bütün okula yapılacaktır; okul panosu herkesin görebileceği bir ortamdır.", "En uygun seçim A'dır.",
      {"B": "Ters ilişki: dolapta saklanan yazı okula ulaşmaz.", "C": "Eksik adım: yalnızca bir kişi görür.", "D": "Karıştırılan kavram: günlük kişiye özeldir."}, beceri="ortam ve araç", mantik="Tip3k karar", **V("V05")))
    S.append(Q("K", ["görselli", "metin", "sıralama"], "resim", D06 + "\n\nDefne'nin çalışmaları karışık olarak verilmiştir:\nI. Taslağını okuyup hatalarını düzeltti.\nII. Fikirlerini bir haritada topladı.\nIII. Yazısını temize çekip panoya astı.\nIV. Fikirlerinden yararlanarak ilk taslağı yazdı.\n\n<b>Doğru sıralama hangisidir?</b>",
      ["II - IV - I - III", "IV - II - I - III", "II - I - IV - III", "II - IV - III - I"], "A",
      "Yazma süreci planlama, taslak yazma, düzeltme ve paylaşma adımlarıyla ilerler.", "Önce fikirler haritada toplanır (II), sonra taslak yazılır (IV), taslak düzeltilir (I), en son temize çekilip paylaşılır (III).", "Doğru sıra II - IV - I - III'tür.",
      {"B": "Ters ilişki: plan taslaktan önce yapılır.", "C": "Ters ilişki: yazılmamış taslak düzeltilemez.", "D": "Ters ilişki: düzeltme paylaşmadan önce yapılır."}, beceri="yazma süreci", mantik="K7 sıralama", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D06 + "\n\nÖğretmen resimleri şöyle açıkladı:\n\"3. resimde Defne taslağını okuyup ① ; 4. resimde ise yazısını ② .\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["hatalarını düzeltiyor · temize çekip panoda paylaşıyor", "fikirlerini topluyor · ilk taslağını yazıyor", "temize çekiyor · hatalarını düzeltiyor", "ilk taslağını yazıyor · fikir haritası çiziyor"], "A",
      "Yazma sürecinde düzeltme ve paylaşma son adımlardır.", "3. resimde sayfada kırmızı düzeltmeler vardır; 4. resimde temiz sayfa panoya asılmıştır.", "Doğru sıra A'dadır.",
      {"B": "Karıştırılan kavram: bunlar 1. ve 2. resimlerdir.", "C": "Ters ilişki: iki adım yer değiştirmiştir.", "D": "Karıştırılan kavram: bunlar 2. ve 1. resimlerdir."}, beceri="yazma süreci", mantik="K8 boşluk doldurma", **V("V06")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D07 + "\n\n<b>Defne'nin bu yazıyı yazma amacı aşağıdakilerden hangisidir?</b>",
      ["Kedisinin kaybolduğunu duyurup bulunması için yardım istemek", "Kedisiyle ilgili bir hikâye yazıp ödül kazanmak", "Kedisi için günlük tutmak", "Arkadaşlarını kedisinin doğum gününe çağırmak"], "A",
      "Duyuru, bir bilgiyi çok kişiye ulaştırmak için yazılır.", "Defne kedisini bulmak için okulun önündeki panoya duyuru asmıştır; amaç kediyi görenlerin haber vermesidir.", "Amaç A'dadır.",
      {"B": "Doğru ama ilgisiz: yarışmadan söz edilmez.", "C": "Karıştırılan kavram: günlük panoya asılmaz.", "D": "Karıştırılan kavram: davetiyeden söz edilmez."}, beceri="yazma amacı", mantik="K2 amaç belirleme", **V("V07")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", D07 + "\n\nÜç öğrenci bu duyuruda bulunması gerekenler hakkında şunları söyledi:\nSelin: \"Kedinin resmi ve rengi gibi özellikleri olmalı.\"\nKerem: \"Kediyi görenlerin kime, nasıl haber vereceği yazmalı.\"\nAda: \"Defne'nin kediyle yaşadığı bütün anılar uzun uzun anlatılmalı.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Selin", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Duyuru kısa olur; amaca hizmet eden bilgileri içerir.", "Kedinin özellikleri ve haber verilecek kişi kediyi bulmaya yarar. Uzun anılar duyurunun amacına hizmet etmez; Ada yanlıştır.", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"B": "Eksik adım: Kerem'in sözü de doğrudur.", "C": "Karıştırılan kavram: Ada'nın sözü yanlıştır.", "D": "Karıştırılan kavram: Ada'nın sözü yanlıştır."}, beceri="duyuru", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V07")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D08 + "\n\n<b>Emre'nin kartına yazması en uygun olan cümle aşağıdakilerden hangisidir?</b>",
      ["Bisikletimi tamir ettiğiniz için çok teşekkür ederim, Hasan Amca.", "Yarın saat üçte doğum günü partime bekliyorum.", "Bisikletimi tamir edemediniz, çok üzüldüm.", "Kedim kayboldu, gören olursa haber versin."], "A",
      "Yazının içeriği, yazma amacına uygun olmalıdır.", "Emre, bisikletini tamir eden komşusuna teşekkür etmek için kart vermektedir.", "En uygun cümle A'dır.",
      {"B": "Karıştırılan kavram: bu bir davet cümlesidir.", "C": "Ters ilişki: bisiklet tamir edilmiştir.", "D": "Karıştırılan kavram: bu bir duyuru cümlesidir."}, beceri="yazma amacı", mantik="Tip3c çıkarım", **V("V08")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin arkadaşlarına en az kullandığı yazma yolu hangisidir?</b>",
      ["Kartpostal", "Mektup", "E-posta", "Not kâğıdı"], "A",
      "Sütun grafikte en kısa sütun en az seçilen seçeneği gösterir.", "Kartpostal 2, mektup 3, e-posta 4, not kâğıdı 7, kısa mesaj 12 öğrencidir.", "En az kullanılan kartpostaldır.",
      {"B": "Veri okuma hatası: mektup 3'tür.", "C": "Veri okuma hatası: e-posta 4'tür.", "D": "Veri okuma hatası: not kâğıdı 7'dir."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("O", ["görselli", "metin", "olumsuz", "uzun şıklı"], "resim", D10 + "\n\n<b>Elif'in yazdığı türle ilgili aşağıdakilerden hangisi <u>yanlıştır</u>?</b>",
      ["Bu tür yazılar, herkesin okuması için okul panosuna asılır.", "Yazının başına o günün tarihi yazılır.", "Yazar kendi yaşadıklarını ve duygularını anlatır.", "Kişinin kendisi için yazdığı, özel bir yazıdır."], "A",
      "Günlük, kişinin o gün yaşadıklarını ve duygularını kendisi için tarih atarak yazdığı yazıdır.", "Elif o gün yaşadıklarını ve hissettiklerini kilitli defterine yazmaktadır; günlük özeldir, panoya asılmaz.", "Yanlış olan A'dır.",
      {"B": "Doğru görünen yanlış sanma: günlükte tarih yazılır.", "C": "Doğru görünen yanlış sanma: yaşananlar ve duygular yazılır.", "D": "Doğru görünen yanlış sanma: günlük kişiye özeldir."}, beceri="yazı türü", mantik="K3 olumsuz", **V("V10")))
    S.append(Q("Z", ["görselli", "metin", "D/Y"], "resim", D11 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Konu satırına e-postanın konusu kısaca yazılır.\n2. Ödev dosyası e-postaya ek olarak eklenebilir.\n3. Öğretmene yazılan e-postada selamlaşmaya gerek yoktur.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - D - Y", "D - Y - Y", "Y - D - D", "D - D - D"], "A",
      "E-postada alıcı, konu, ileti ve gerekirse ek bulunur; okuyucuya uygun bir selamlaşma ve kapanış yapılır.", "Konu satırına konu kısaca yazılır (1 D). Ekranda ek dosya simgesi vardır; ödev ek olarak gönderilebilir (2 D). Öğretmene yazılan e-posta selamlaşmayla başlamalıdır (3 Y).", "Doğru sıra D - D - Y'dir.",
      {"B": "Veri okuma hatası: ekranda ek dosya bölümü vardır.", "C": "Ters ilişki: 1 doğru, 3 yanlıştır.", "D": "Ters ilişki: selamlaşma gerekir."}, beceri="e-posta", mantik="K9 D/Y", sabit_sira=True, **V("V11")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D12 + "\n\n<b>Hangi resimde Emre bu ortama uygun bir yazma aracı seçmiştir? Neden?</b>",
      ["2. resim; defter ve kalem elektrik olmadan da kullanılabilir.", "1. resim; bilgisayarla daha hızlı yazılır.", "1. resim; kampta bilgisayar her zaman çalışır.", "2. resim; defter bilgisayardan daha pahalıdır."], "A",
      "Yazma aracı, ortamın olanaklarına göre seçilir.", "Kampta elektrik yoktur; bilgisayar çarpıyla gösterilmiştir. 2. resimde Emre defterine yazmaktadır.", "Uygun seçim 2. resimdedir.",
      {"B": "Ters ilişki: elektrik olmadığı için bilgisayar kullanılamaz.", "C": "Ters ilişki: kampta elektrik yoktur.", "D": "Doğru ama ilgisiz: seçimin nedeni fiyat değildir."}, beceri="ortam ve araç", mantik="K2 araç seçme", **V("V12")))
    S.append(Q("O", ["metin", "tablo", "hata bulma"], "tablo", "Selin, farklı yazma durumları için seçtiklerini tabloya yazdı.\n\n<b>Selin hangi satırda yanlış bir seçim yapmıştır?</b>",
      ["1", "2", "3", "4"], "C",
      "Yazı türü ve aracı, amaç ve okuyucuya göre seçilir.", "Babaannesine bayram kutlaması için kartpostal (1), sınıf gezisini duyurmak için pano (2), yaşadıklarını kendisi için yazmak için günlük (4) uygundur. Müdüre yazılan resmî bir istekte arkadaşça kısa mesaj dili uygun değildir (3).", "Yanlış seçim 3. satırdadır.",
      {"A": "Doğru görünen yanlış sanma: kutlama için kartpostal uygundur.", "B": "Doğru görünen yanlış sanma: duyuru panoya asılır.", "D": "Doğru görünen yanlış sanma: günlük kişiye özeldir."}, beceri="tür ve araç", mantik="K10 hata bulma", sabit_sira=True, baglam=False,
      tablo={"baslik": ["No", "Durum", "Selin'in seçimi"], "satirlar": [["1", "Başka şehirdeki babaannesinin bayramını kutlamak", "Kartpostal"], ["2", "Sınıf gezisini bütün okula duyurmak", "Okul panosuna duyuru"], ["3", "Okul müdüründen kütüphane için kitap istemek", "\"Selam, kitap lazım :)\" diye kısa mesaj"], ["4", "Gün içinde yaşadıklarını kendisi için yazmak", "Günlük"]]}))
    S.append(Q("Z", ["metin", "düzeltme"], "metin", "Kaan, ödevle ilgili bir sorusunu öğretmenine şöyle bir mesajla sordu: \"slm hocam ödev ne\"\n\n<b>Kaan'ın mesajı, okuyucusuna uygun olacak biçimde nasıl düzeltilmelidir?</b>",
      ["Merhaba öğretmenim, bu haftaki Türkçe ödevimizin konusunu öğrenebilir miyim? Teşekkür ederim.", "Selam hocam, ödev ne, hemen yazar mısın?", "ÖDEV NE???", "Hocam ödevi sen söyle, ben yapamam."], "A",
      "Yazılı etkileşimde dil, okuyucuya göre seçilir; büyüklere saygılı bir selamlaşma, açık bir soru ve teşekkür kullanılır.", "Kaan'ın mesajında kısaltma vardır, selamlaşma ve teşekkür eksiktir, soru açık değildir. A'daki mesaj bu eksikleri giderir.", "Doğru düzeltme A'dır.",
      {"B": "Eksik adım: dil yine saygısızdır, teşekkür yoktur.", "C": "Ters ilişki: büyük harf ve soru işaretleri bağırma gibi algılanır.", "D": "Ters ilişki: emir bildiren, saygısız bir dildir."}, beceri="hedef kitle", mantik="Tip3d düzeltme", baglam=False))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Kaan, üç gün sonra evlerinde yapılacak doğum günü partisine bütün sınıfı çağırmak istiyor. Sınıfın, öğretmenin de bulunduğu bir mesaj grubu var.\n\n<b>Kaan için en uygun yazma biçimi aşağıdakilerden hangisidir?</b>",
      ["Sınıf mesaj grubuna tarih, saat ve adresi içeren, kibar ve kısa bir davet mesajı yazmak", "Her arkadaşına ayrı ayrı uzun mektuplar yazıp postayla göndermek", "Davetini günlüğüne yazıp kimseye göstermemek", "Mesaj grubuna yalnızca \"Partim var, gelin\" yazıp ayrıntı vermemek"], "A",
      "Yazma biçimi; amaç, okuyucu sayısı, süre ve olanaklara göre seçilir.", "Bütün sınıfa üç gün içinde ulaşmak için grup mesajı uygundur; davetin işe yaraması için tarih, saat ve adres yazılmalıdır.", "En uygun biçim A'dır.",
      {"B": "Ters ilişki: posta üç günde herkese ulaşmayabilir.", "C": "Karıştırılan kavram: günlük kişiye özeldir.", "D": "Eksik adım: davette gerekli bilgiler yoktur."}, beceri="amaç ve araç", mantik="Tip3k karar", baglam=False))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D05 + "\n\nDurumlar:\na) Okul gazetesine gönderilecek yazıyı düzenli bir sayfa olarak hazırlayıp yazdırmak\nb) Kütüphaneye yeni gelen kitapları bütün öğrencilere duyurmak\nc) Elektrik olmayan bir yerde anı yazmak\nd) Dokunmatik ekrana kalemle el yazısı not almak\n\n<b>Resimler ile durumlar nasıl eşleştirilmelidir?</b>",
      ["1-c, 2-a, 3-d, 4-b", "1-a, 2-c, 3-d, 4-b", "1-c, 2-a, 3-b, 4-d", "1-d, 2-a, 3-c, 4-b"], "A",
      "Yazma aracı ve ortamı, durumun gerektirdiğine göre seçilir.", "Elektriksiz yerde kâğıt kalem (1-c), sayfa hazırlayıp yazdırmak için bilgisayar (2-a), dokunmatik ekrana el yazısı için tablet kalemi (3-d), herkese duyurmak için pano (4-b) uygundur.", "Doğru eşleştirme 1-c, 2-a, 3-d, 4-b'dir.",
      {"B": "Karıştırılan kavram: kâğıt ile bilgisayar yer değiştirmiştir.", "C": "Karıştırılan kavram: tablet ile pano yer değiştirmiştir.", "D": "Karıştırılan kavram: kâğıt ile tablet yer değiştirmiştir."}, beceri="ortam ve araç", mantik="K6 eşleştirme", **V("V05")))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", D01 + "\n\n<b>4. resimdeki yazı türüyle ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
      ["Bir başkasına gönderilmek için yazılır.", "Kişinin kendisi için yazdığı özel bir yazıdır.", "Yaşananlar ve duygular anlatılır.", "Genellikle tarih atılarak yazılır."], "A",
      "Günlük, kişinin kendisi için yazdığı ve kimseye gönderilmeyen bir yazıdır.", "Resimdeki kilitli defter günlüktür; günlük özeldir, bir alıcıya gönderilmez.", "Söylenemeyecek olan A'dır.",
      {"B": "Doğru görünen yanlış sanma: günlük özeldir.", "C": "Doğru görünen yanlış sanma: günlükte yaşananlar anlatılır.", "D": "Doğru görünen yanlış sanma: günlüğe tarih atılır."}, beceri="yazı türü", mantik="K3 olumsuz", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", D01 + "\n\n<b>3. resimdeki yazının yazılma amacı ve üzerinde bulunması gereken bilgi aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Amaç: gezilen yerden kısa bir selam göndermek · Bilgi: alıcının adı ve adresi", "Amaç: bir etkinliğe çağırmak · Bilgi: etkinliğin saati ve yeri", "Amaç: gezilen yerden kısa bir selam göndermek · Bilgi: yazanın günlük duyguları", "Amaç: yaşadıklarını kendisi için yazmak · Bilgi: alıcının adı ve adresi"], "A",
      "Kartpostal, gezilen yerden kısa bir selam göndermek için yazılır; postayla gideceği için alıcının adı ve adresi yazılır.", "3. resimde adres satırları ve pul bulunan bir kartpostal vardır.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: bunlar davetiyenin özellikleridir.", "C": "Eksik adım: kartpostal postayla gider; adres gerekir.", "D": "Karıştırılan kavram: bu amaç günlüğe aittir."}, beceri="tür–amaç", mantik="K5 çok sütunlu", **V("V01")))
    S.append(Q("K", ["görselli", "metin", "D/Y"], "resim", D02 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Yazışmayı Zeynep başlatmıştır.\n2. Kaan, Zeynep'in sorusuna cevap vermemiştir.\n3. Yazışma vedalaşmayla sonlanmıştır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - D - Y", "D - Y - D", "Y - Y - D", "D - Y - Y"], "B",
      "Yazılı etkileşimin kim tarafından başlatıldığı, sürdürüldüğü ve nasıl bittiği mesajlardan anlaşılır.", "İlk mesajı Zeynep yazmıştır (1 D). Kaan (4). mesajda soruyu cevaplamıştır (2 Y). Son mesajlar vedalaşmadır (3 D).", "Doğru sıra D - Y - D'dir.",
      {"A": "Veri okuma hatası: Kaan soruyu cevaplamıştır.", "C": "Veri okuma hatası: yazışmayı Zeynep başlatmıştır.", "D": "Veri okuma hatası: yazışma vedalaşmayla biter."}, beceri="yazılı etkileşim", mantik="K9 D/Y", sabit_sira=True, **V("V02")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D02 + "\n\nZeynep'in mesajlarıyla ilgili şu yargılar ileri sürülmüştür:\nI. Yazışmayı selamlaşarak başlatmıştır.\nII. Sorusunu açık ve anlaşılır biçimde sormuştur.\nIII. Cevabı aldıktan sonra teşekkür etmeden yazışmayı bırakmıştır.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Yazılı etkileşimde selamlaşma, açık bir soru ve teşekkürle kapanış iletişimi güçlendirir.", "Zeynep \"Merhaba\" diyerek başlar (I), ödevin konusunu açıkça sorar (II). Cevabı alınca teşekkür eder ve vedalaşır (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: Zeynep teşekkür etmiştir.", "D": "Ters ilişki: III yanlıştır."}, beceri="yazılı etkileşim", mantik="K1 öncüllü", sabit_sira=True, **V("V02")))
    S.append(Q("O", ["görselli", "metin", "düzeltme"], "resim", D03 + "\n\n<b>Can'ın 2. yazışmadaki ilk mesajı nasıl yazılsaydı yazışma uygun biçimde başlatılmış olurdu?</b>",
      ["Merhaba Defne, matematik ödevinde takıldığım bir yer var. Bana yardım edebilir misin?", "Ödevi gönder, hemen.", "Matematik ödevini gönder yoksa küserim.", "Defne, ödev, şimdi, çabuk."], "A",
      "Yazılı etkileşim selamlaşma ile başlatılır; istekler kibar bir dille dile getirilir.", "2. yazışmada Can selam vermemiş, emir bildiren bir dille istekte bulunmuştur. A'daki mesaj selamlaşma ve rica içerir.", "Doğru düzeltme A'dır.",
      {"B": "Eksik adım: selamlaşma ve rica yoktur.", "C": "Ters ilişki: tehdit eden bir dil kullanılmıştır.", "D": "Eksik adım: selamlaşma yoktur, istek anlaşılmaz."}, beceri="yazılı etkileşim", mantik="Tip3d düzeltme", **V("V03")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D03 + "\n\nÖğretmen 1. yazışma için şöyle dedi: \"Bu yazışma ① ile başlıyor, ② ile bitiyor.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["selamlaşma · teşekkür ve iyi dilek", "teşekkür · selamlaşma", "bir istek · bir soru", "vedalaşma · selamlaşma"], "A",
      "Yazılı etkileşim selamlaşmayla başlatılır, teşekkür ve vedalaşmayla sonlandırılır.", "1. yazışma \"Merhaba Defne.\" ile başlar, \"Teşekkürler, iyi akşamlar.\" ile biter.", "Doğru sıra selamlaşma · teşekkür ve iyi dilek'tir.",
      {"B": "Ters ilişki: iki aşama yer değiştirmiştir.", "C": "Veri okuma hatası: yazışma istekle başlamaz.", "D": "Ters ilişki: iki aşama yer değiştirmiştir."}, beceri="yazılı etkileşim", mantik="K8 boşluk doldurma", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", D04 + "\n\nİfadeler:\na) Sevgili dedeciğim,\nb) Selam Emre!\nc) Ellerinden öperim.\nd) Görüşürüz kanka :)\n\n<b>Bu ifadeler Ali'nin yazdığı yazılara nasıl dağıtılmalıdır?</b>",
      ["1. resimdeki yazı: a ve c · 2. resimdeki yazı: b ve d", "1. resimdeki yazı: a ve d · 2. resimdeki yazı: b ve c", "1. resimdeki yazı: b ve c · 2. resimdeki yazı: a ve d", "1. resimdeki yazı: c ve d · 2. resimdeki yazı: a ve b"], "A",
      "Yazının dili okuyucuya göre değişir: büyüklere saygılı ve özenli, arkadaşlara samimi bir dil kullanılır.", "Dedesine yazılan mektupta saygılı hitap (a) ve saygılı kapanış (c), arkadaşına yazılan mesajda samimi selam (b) ve samimi veda (d) uygundur.", "Doğru dağılım A'dadır.",
      {"B": "Karıştırılan kavram: samimi veda dedeye uygun değildir.", "C": "Ters ilişki: \"Selam Emre!\" arkadaşa yazılır.", "D": "Karıştırılan kavram: \"Sevgili dedeciğim\" dedeye yazılır."}, beceri="hedef kitle", mantik="K6 eşleştirme", **V("V04")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D05 + "\n\n<b>2. resimdeki araçla yazmanın 1. resimdeki araca göre bir kolaylığı aşağıdakilerden hangisidir?</b>",
      ["Yazıyı silip düzeltmenin ve yeniden düzenlemenin kolay olması", "Elektrik olmadan da her yerde kullanılabilmesi", "Yazının hiçbir zaman düzeltilmesine gerek kalmaması", "Okul panosunda herkesin görebileceği bir yerde durması"], "A",
      "Her yazma aracının kendine göre kolaylıkları vardır.", "Bilgisayarda yazılan metin kolayca silinip düzeltilebilir, paragraflar yer değiştirebilir.", "Kolaylık A'dadır.",
      {"B": "Ters ilişki: bu kâğıt kalemin özelliğidir.", "C": "Ters ilişki: her yazı düzeltilmeye ihtiyaç duyabilir.", "D": "Karıştırılan kavram: bu panonun özelliğidir."}, beceri="ortam ve araç", mantik="Tip3c çıkarım", **V("V05")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D06 + "\n\n<b>1. resimde Defne'nin yaptığı çalışma aşağıdakilerden hangisidir?</b>",
      ["Yazmadan önce fikirlerini toplayıp düzenlemek", "Yazısının son hâlini paylaşmak", "Taslağındaki yazım hatalarını düzeltmek", "Yazısını temize çekmek"], "A",
      "Yazma süreci, yazmadan önce fikirlerin toplandığı planlama adımıyla başlar.", "1. resimde ortadaki konudan çıkan dallarla bir fikir haritası görülür.", "Yapılan çalışma A'dır.",
      {"B": "Karıştırılan kavram: paylaşma 4. resimdedir.", "C": "Karıştırılan kavram: düzeltme 3. resimdedir.", "D": "Karıştırılan kavram: temize çekme 4. resimdedir."}, beceri="yazma süreci", mantik="K2 süreç adımı belirleme", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", D06 + "\n\nÜç öğrenci Defne'nin çalışması hakkında şunları söyledi:\nSelin: \"Yazmadan önce plan yapmak yazıyı daha düzenli hâle getirir.\"\nKerem: \"Düzeltme aşamasında yazım ve noktalama hataları da kontrol edilir.\"\nAda: \"İlk taslak hiç değiştirilmeden panoya asılmalıdır.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Kerem", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Yazma süreci planlama, taslak, düzeltme ve paylaşma adımlarından oluşur.", "Plan yapmak yazıyı düzenler (Selin), düzeltmede yazım ve noktalama da denetlenir (Kerem). Defne taslağını düzeltip temize çekmiştir; Ada yanlıştır.", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"B": "Eksik adım: Selin'in sözü de doğrudur.", "C": "Karıştırılan kavram: Ada'nın sözü yanlıştır.", "D": "Karıştırılan kavram: Ada'nın sözü yanlıştır."}, beceri="yazma süreci", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V06")))
    S.append(Q("Z", ["grafikli", "metin", "karar", "uzun şıklı"], "grafik", G2 + "\n\n<b>Öğretmenin bu sonuca göre yapacağı en uygun çalışma aşağıdakilerden hangisidir?</b>",
      ["Hemen yazmaya başlayan öğrencilere, yazmadan önce fikirlerini listelemeyi ve fikir haritası çizmeyi göstermek", "Fikirlerini listeleyen öğrencilere bundan vazgeçip hemen yazmaya başlamalarını söylemek", "Konuyu araştıran öğrencilerden araştırmayı bırakmalarını istemek", "Bundan sonra derslerde hiç yazı çalışması yapmamak"], "A",
      "Grafikte sorunlu görünen durum, öğretmenin çalışmasını yönlendirir.", "8 öğrenci plan yapmadan hemen yazmaya başlamaktadır; bu öğrencilere planlama adımı öğretilmelidir.", "En uygun çalışma A'dır.",
      {"B": "Ters ilişki: fikirleri listelemek yararlı bir alışkanlıktır.", "C": "Ters ilişki: araştırmak yazıyı güçlendirir.", "D": "Doğru ama ilgisiz: sorun yazmayı bırakarak çözülmez."}, beceri="yazma süreci", mantik="Tip3k karar", **V("G02")))
    S.append(Q("K", ["grafikli", "metin", "işlem"], "grafik", G2 + "\n\n<b>Yazmaya başlamadan önce fikirlerini listeleyen ya da fikir haritası çizen toplam öğrenci sayısı kaçtır?</b>",
      ["15", "17", "14", "11"], "A",
      "İki seçeneği işaretleyenlerin toplamı sütunların değerleri toplanarak bulunur.", "Fikirlerini listeleyen 9, fikir haritası çizen 6 öğrencidir: 9 + 6 = 15.", "Toplam 15 öğrencidir.",
      {"B": "İşlem hatası: 9 + 8 toplanmıştır.", "C": "İşlem hatası: 8 + 6 toplanmıştır.", "D": "İşlem hatası: 6 + 5 toplanmıştır."}, beceri="grafikle işlem", mantik="K11 grafikle işlem", **V("G02")))
    S.append(Q("O", ["görselli", "metin", "hata bulma"], "resim", D07 + "\n\nDefne'nin duyurusundaki cümleler şunlardır:\n(1) Kedim Pamuk dün akşam kayboldu.\n(2) Pamuk turuncu renkli, çizgili tüyleri olan bir kedidir.\n(3) Geçen yaz Pamuk'la denize gittik ve çok eğlendik.\n(4) Pamuk'u görenler 5-B sınıfından Defne'ye haber verebilir.\n\n<b>Hangi cümle duyurunun amacına uygun değildir?</b>",
      ["(1)", "(2)", "(3)", "(4)"], "C",
      "Duyuruda yalnızca amaca hizmet eden bilgiler yer alır.", "Kaybolma zamanı (1), kedinin özellikleri (2) ve haber verilecek kişi (4) kediyi bulmaya yarar. Denize gitme anısı amaca hizmet etmez (3).", "Uygun olmayan cümle (3)'tür.",
      {"A": "Doğru görünen yanlış sanma: kaybolma zamanı önemlidir.", "B": "Doğru görünen yanlış sanma: kedinin özellikleri tanımayı sağlar.", "D": "Doğru görünen yanlış sanma: haber verilecek kişi gereklidir."}, beceri="duyuru", mantik="K10 hata bulma", sabit_sira=True, **V("V07")))
    S.append(Q("Z", ["görselli", "metin", "sıralama"], "resim", D08 + "\n\nEmre'nin kartındaki bölümler karışık olarak verilmiştir:\nI. Bisikletimi tamir ettiğiniz için çok teşekkür ederim.\nII. Sevgili Hasan Amca,\nIII. Emre\nIV. Size sağlıklı ve mutlu günler dilerim.\n\n<b>Kartın doğru sıralaması hangisidir?</b>",
      ["II - I - IV - III", "II - IV - I - III", "I - II - IV - III", "III - II - I - IV"], "A",
      "Kart ve mektupta sıra; hitap, asıl söz, iyi dilek ve imzadır.", "Önce hitap (II), sonra teşekkür (I), ardından iyi dilek (IV), en sonda yazanın adı (III) gelir.", "Doğru sıra II - I - IV - III'tür.",
      {"B": "Ters ilişki: teşekkür, iyi dilekten önce gelir.", "C": "Ters ilişki: hitap en başta yer alır.", "D": "Ters ilişki: imza en sonda yer alır."}, beceri="yazının yapısı", mantik="K7 sıralama", **V("V08")))
    S.append(Q("K", ["görselli", "metin", "çıkarım"], "resim", D09 + "\n\n<b>Annenin alınacakları alt alta ve başlarına işaret koyarak yazmasının nedeni aşağıdakilerden hangisidir?</b>",
      ["Listenin kısa ve kolay okunur olmasını sağlamak", "Listeyi bir hikâyeye dönüştürmek", "Can'ın yazım kurallarını öğrenmesini sağlamak", "Listeyi süslemek ve buzdolabını güzelleştirmek"], "A",
      "Liste, bilgileri kısa ve madde madde vermek için kullanılan bir yazma biçimidir.", "Alınacaklar alt alta ve işaretlerle yazıldığında Can markette kolayca okuyup bir şeyi unutmaz.", "Neden A'dadır.",
      {"B": "Karıştırılan kavram: liste hikâye değildir.", "C": "Doğru ama ilgisiz: amaç alışveriştir.", "D": "Doğru ama ilgisiz: amaç süslemek değildir."}, beceri="yazma biçimi", mantik="Tip3c çıkarım", **V("V09")))
    S.append(Q("Z", ["görselli", "metin", "olumsuz", "uzun şıklı"], "resim", D10 + "\n\n<b>Aşağıdakilerden hangisi Elif'in yazdığı yazının türüne uygun bir cümle <u>değildir</u>?</b>",
      ["Sayın Müdürüm, okulumuzun gezisi hakkında bilgi vermek isterim.", "Bugün okul gezisinde müzeyi gezdik, çok heyecanlandım.", "Arkadaşlarımla öğle yemeğini bahçede yedik, çok eğlendik.", "Eve dönerken otobüste biraz yorulsam da mutluydum."], "A",
      "Günlükte kişi, o gün yaşadıklarını ve duygularını kendisi için samimi bir dille yazar.", "B, C ve D Elif'in yaşadıklarını ve duygularını anlatır. A'daki cümle müdüre seslenen resmî bir yazıya aittir.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: yaşananlar ve duygular günlüğe yazılır.", "C": "Doğru görünen yanlış sanma: gün içindeki olaylar yazılır.", "D": "Doğru görünen yanlış sanma: duygular günlüğe yazılır."}, beceri="yazı türü", mantik="K3 olumsuz", **V("V10")))
    S.append(Q("O", ["görselli", "metin", "öncüllü"], "resim", D11 + "\n\nE-postayla ilgili şu yargılar ileri sürülmüştür:\nI. Alıcının e-posta adresi doğru yazılmalıdır.\nII. Konu satırı önemli olmadığı için boş bırakılmalıdır.\nIII. Ödev dosyası e-postaya ek olarak eklenebilir.\n\n<b>Hangileri doğrudur?</b>",
      ["I ve II", "I ve III", "II ve III", "I, II ve III"], "B",
      "E-postada alıcı adresi ve konu doğru yazılır; dosyalar ek olarak gönderilebilir.", "Adres yanlışsa e-posta öğretmene ulaşmaz (I). Ekranda ek dosya bölümü vardır (III). Konu satırı, e-postanın ne hakkında olduğunu gösterir; boş bırakılmamalıdır (II yanlış).", "Doğru olanlar I ve III'tür.",
      {"A": "Ters ilişki: II yanlıştır.", "C": "Ters ilişki: II yanlış, I doğrudur.", "D": "Ters ilişki: II yanlıştır."}, beceri="e-posta", mantik="K1 öncüllü", sabit_sira=True, **V("V11")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D12 + "\n\n<b>1. resimde Emre'nin kullanmayı düşündüğü araç bu ortam için neden uygun değildir?</b>",
      ["Kampta elektrik olmadığı için bilgisayar kullanılamaz.", "Bilgisayarla anı yazılamaz.", "Bilgisayar defterden daha yavaştır.", "Dağda yazı yazmak yasaktır."], "A",
      "Yazma aracı seçilirken ortamın olanakları göz önünde bulundurulur.", "Metne göre kampta elektrik yoktur; resimde bilgisayarın üzeri çarpıyla gösterilmiştir.", "Neden A'dadır.",
      {"B": "Ters ilişki: elektrik olan bir yerde bilgisayarla anı yazılabilir.", "C": "Doğru ama ilgisiz: sorun hız değildir.", "D": "Doğru ama ilgisiz: böyle bir yasak yoktur."}, beceri="ortam ve araç", mantik="K2 araç değerlendirme", **V("V12")))
    S.append(Q("O", ["metin", "boşluk doldurma"], "metin", "Öğretmen yazılı etkileşimi şöyle anlattı:\n\"Bir yazışmayı selamlaşarak ① , asıl konuyu soru ve cevaplarla ② , teşekkür edip vedalaşarak ③ .\"\n\n<b>①, ② ve ③ yerine sırasıyla hangileri gelmelidir?</b>",
      ["başlatırız · sürdürürüz · sonlandırırız", "sonlandırırız · sürdürürüz · başlatırız", "sürdürürüz · başlatırız · sonlandırırız", "başlatırız · sonlandırırız · sürdürürüz"], "A",
      "Yazılı etkileşim başlatma, sürdürme ve sonlandırma aşamalarından oluşur.", "Selamlaşma başlatma, soru-cevap sürdürme, teşekkür-veda sonlandırmadır.", "Doğru sıra başlatırız · sürdürürüz · sonlandırırız'dır.",
      {"B": "Ters ilişki: başlatma ile sonlandırma yer değiştirmiştir.", "C": "Ters ilişki: başlatma ile sürdürme yer değiştirmiştir.", "D": "Ters ilişki: sürdürme ile sonlandırma yer değiştirmiştir."}, beceri="yazılı etkileşim", mantik="K8 boşluk doldurma", baglam=False))
    S.append(Q("Z", ["metin", "görüş"], "metin", "Öğretmen, \"Bir yazının dilini neye göre seçeriz?\" diye sordu. Üç öğrenci şöyle cevap verdi:\nSelin: \"Büyükannemize mektup yazarken sevgi dolu ve saygılı bir dil kullanmalıyız.\"\nKerem: \"Okul müdürüne yazılan bir istek yazısında 'kanka' gibi sözcükler kullanılabilir.\"\nAda: \"Yazının dili, yazıyı okuyacak kişiye göre seçilmelidir.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Ada", "Selin ve Ada", "Selin, Kerem ve Ada"], "C",
      "Yazının dili ve biçimi okuyucuya göre seçilir; resmî yazılarda samimi sözcükler kullanılmaz.", "Selin ve Ada okuyucuya uygun yazmanın önemini doğru anlatır. Müdüre yazılan yazıda samimi sözcükler uygun değildir; Kerem yanlıştır.", "Doğru söyleyenler Selin ve Ada'dır.",
      {"A": "Karıştırılan kavram: Kerem'in sözü yanlıştır.", "B": "Eksik adım: Selin'in sözü de doğrudur.", "D": "Karıştırılan kavram: Kerem'in sözü yanlıştır."}, beceri="hedef kitle", mantik="K13 görüş değerlendirme", sabit_sira=True, baglam=False))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D08 + "\n\n<b>Emre'nin Hasan Amca'ya yazdığı yazı türü aşağıdakilerden hangisidir?</b>",
      ["Teşekkür kartı", "Davetiye", "Duyuru", "Günlük"], "A",
      "Yazı türü, yazma amacına göre belirlenir.", "Emre, bisikletini tamir eden komşusuna çiçekle birlikte kalpli bir kart vermektedir; amaç teşekkür etmektir.", "Yazı türü teşekkür kartıdır.",
      {"B": "Karıştırılan kavram: davetiye bir etkinliğe çağırır.", "C": "Karıştırılan kavram: duyuru çok kişiye bilgi verir.", "D": "Karıştırılan kavram: günlük kişiye özeldir."}, beceri="yazı türü", mantik="K2 tür belirleme", **V("V08")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D09 + "\n\n<b>Bu yazının markette Can'a sağlayacağı yarar aşağıdakilerden hangisidir?</b>",
      ["Alınacakları unutmadan, tek tek kontrol ederek almasını sağlar.", "Marketteki ürünlerin fiyatlarını öğrenmesini sağlar.", "Markete giden yolu bulmasını sağlar.", "Annesine kısa bir selam göndermesini sağlar."], "A",
      "Liste, yapılacak ya da alınacak şeyleri unutmamak için yazılır.", "Alınacaklar madde madde yazıldığı için Can her birini alıp işaretleyebilir.", "Yarar A'dadır.",
      {"B": "Doğru ama ilgisiz: listede fiyat yoktur.", "C": "Doğru ama ilgisiz: liste yol tarifi değildir.", "D": "Karıştırılan kavram: liste bir selam yazısı değildir."}, beceri="yazma amacı", mantik="Tip3c çıkarım", **V("V09")))
    S.append(Q("O", ["görselli", "metin", "sıralama"], "resim", D11 + "\n\nZeynep'in yapacakları karışık olarak verilmiştir:\nI. Gönder düğmesine basmak\nII. Öğretmeninin e-posta adresini alıcı satırına yazmak\nIII. Selamlaşarak kısa bir mesaj yazıp ödev dosyasını eklemek\nIV. Yeni bir e-posta sayfası açmak\n\n<b>Doğru sıralama hangisidir?</b>",
      ["IV - II - III - I", "II - IV - III - I", "I - IV - II - III", "III - IV - II - I"], "A",
      "E-posta yazarken önce alıcı ve konu belirlenir, sonra ileti yazılır, en son gönderilir.", "Önce yeni e-posta sayfası açılır (IV), alıcının adresi yazılır (II), mesaj yazılıp ödev eklenir (III), en son gönder düğmesine basılır (I).", "Doğru sıra IV - II - III - I'dir.",
      {"B": "Ters ilişki: sayfa açılmadan adres yazılamaz.", "C": "Ters ilişki: gönder düğmesine en son basılır.", "D": "Ters ilişki: sayfa açılmadan mesaj yazılamaz."}, beceri="e-posta", mantik="K7 sıralama", **V("V11")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D12 + "\n\nBu durumla ilgili şu yargılar ileri sürülmüştür:\nI. Ortamın olanakları, yazma aracının seçimini etkiler.\nII. 2. resimde Emre ortama uygun bir araç seçmiştir.\nIII. Anı yazmak için mutlaka bilgisayar gerekir.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Yazma aracı ortamın olanaklarına göre seçilir; aynı yazı farklı araçlarla yazılabilir.", "Elektrik olmadığı için bilgisayar kullanılamaz (I). Emre defterle yazmaktadır (II). Anı defterle de yazılabilir (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlış, I doğrudur.", "D": "Ters ilişki: III yanlıştır."}, beceri="ortam ve araç", mantik="K1 öncüllü", sabit_sira=True, **V("V12")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D05 + "\n\nÖğretmen şöyle dedi: \"Bir yazıyı okuldaki bütün öğrencilere ulaştırmak için ① ; yazıyı kolayca düzeltip çıktısını almak için ise ② kullanabiliriz.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["4. resimdeki panoyu · 2. resimdeki bilgisayarı", "2. resimdeki bilgisayarı · 4. resimdeki panoyu", "1. resimdeki kâğıt ve kalemi · 3. resimdeki tableti", "3. resimdeki tableti · 1. resimdeki kâğıt ve kalemi"], "A",
      "Yazma ortamı ve aracı amaca göre seçilir.", "Pano herkesin görebileceği bir yerdedir; bilgisayarda yazı kolayca düzeltilir ve yazdırılır.", "Doğru sıra A'dadır.",
      {"B": "Ters ilişki: iki araç yer değiştirmiştir.", "C": "Eksik adım: kâğıt bütün okula ulaşmaz.", "D": "Eksik adım: tabletteki not okula ulaşmaz."}, beceri="ortam ve araç", mantik="K8 boşluk doldurma", **V("V05")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", D04 + "\n\n<b>Ali'nin yazdığı iki yazının dili aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Dedesine yazdığı: saygılı ve özenli · Arkadaşına yazdığı: samimi ve kısa", "Dedesine yazdığı: samimi ve kısa · Arkadaşına yazdığı: saygılı ve özenli", "Dedesine yazdığı: kısaltmalı ve simgeli · Arkadaşına yazdığı: resmî", "Dedesine yazdığı: emir bildiren · Arkadaşına yazdığı: uzun ve ayrıntılı"], "A",
      "Yazının dili okuyucuya göre seçilir.", "Büyüklere yazılan mektupta saygılı ve özenli, arkadaşa yazılan kısa mesajda samimi ve kısa bir dil uygundur.", "Doğru eşleşme A'dadır.",
      {"B": "Ters ilişki: diller yer değiştirmiştir.", "C": "Karıştırılan kavram: kısaltma ve simge mektuba uygun değildir.", "D": "Ters ilişki: emir bildiren dil büyüklere uygun değildir."}, beceri="hedef kitle", mantik="K5 çok sütunlu", **V("V04")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin arkadaşlarına en çok kullandığı yazma yolu ve bunu seçen öğrenci sayısı hangisinde doğru verilmiştir?</b>",
      ["Kısa mesaj, 12", "Not kâğıdı, 7", "E-posta, 12", "Kısa mesaj, 7"], "A",
      "Sütun grafikte en uzun sütun en çok seçilen seçeneği gösterir.", "En uzun sütun kısa mesajdır; değeri 12'dir.", "Doğru cevap kısa mesaj, 12'dir.",
      {"B": "Veri okuma hatası: not kâğıdı ikinci sıradadır.", "C": "Veri okuma hatası: e-posta 4'tür.", "D": "Veri okuma hatası: kısa mesaj 12'dir."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Okulda kitap toplama kampanyası başlayacak. Okul yönetimi bu kampanyayı hem öğrencilere hem de velilere bir hafta içinde duyurmak istiyor. Okulun panosu ve velilerin e-posta adresleri kullanılabilir.\n\n<b>Okul yönetimi için en uygun seçim aşağıdakilerden hangisidir?</b>",
      ["Okul panosuna öğrenciler için bir duyuru asmak ve velilere aynı bilgileri içeren bir e-posta göndermek", "Yalnızca okul panosuna duyuru asıp velilere hiçbir şey göndermemek", "Kampanyayı müdürün günlüğüne yazmak", "Her veliye ayrı ayrı uzun mektuplar yazıp postayla göndermek"], "A",
      "Ortam ve araç, ulaşılmak istenen kişilere ve süreye göre seçilir; farklı okuyucular için farklı araçlar birlikte kullanılabilir.", "Öğrenciler panoyu görür; velilere e-postayla hızla ulaşılır. Böylece iki okuyucu grubuna da bir hafta içinde ulaşılır.", "En uygun seçim A'dır.",
      {"B": "Eksik adım: veliler panoyu göremez.", "C": "Karıştırılan kavram: günlük kişiye özeldir.", "D": "Ters ilişki: uzun mektuplar bir haftada hazırlanıp ulaşmayabilir."}, beceri="ortam ve araç", mantik="Tip3k karar", baglam=False))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D07 + "\n\n<b>Aşağıdakilerden hangisi Defne'nin duyurusunda yer alması <u>gerekmeyen</u> bir bilgidir?</b>",
      ["Defne'nin en sevdiği yemek", "Kedinin resmi", "Kedinin renginin ve tüylerinin nasıl olduğu", "Kediyi görenlerin Defne'ye nasıl ulaşacağı"], "A",
      "Duyuru, amacına hizmet eden kısa ve açık bilgilerden oluşur.", "Kedinin resmi, özellikleri ve ulaşılacak kişi kediyi bulmaya yarar. Defne'nin sevdiği yemek amaca hizmet etmez.", "Gerekmeyen bilgi A'dır.",
      {"B": "Doğru görünen yanlış sanma: resim kediyi tanımayı sağlar.", "C": "Doğru görünen yanlış sanma: özellikler kediyi ayırt etmeyi sağlar.", "D": "Doğru görünen yanlış sanma: haber verilecek kişi gereklidir."}, beceri="duyuru", mantik="K3 olumsuz", **V("V07")))
    S.append(Q("Z", ["metin", "hata bulma"], "metin", "Kaan, öğretmeniyle şöyle yazıştı:\n(1) Kaan: İyi akşamlar öğretmenim, yarınki gezi için yanımıza ne almamız gerekiyor?\n(2) Öğretmen: İyi akşamlar Kaan. Su, şapka ve küçük bir defter alabilirsin.\n(3) Kaan: Teşekkür ederim öğretmenim.\n(4) Kaan: Tamam, bye.\n\n<b>Kaan'ın hangi mesajı okuyucusuna uygun değildir?</b>",
      ["(1)", "(2)", "(3)", "(4)"], "D",
      "Yazılı etkileşimde dil, yazışılan kişiye göre seçilir; büyüklerle yazışırken saygılı ve özenli bir kapanış yapılır.", "(1) saygılı bir selamlaşma ve açık bir sorudur; (3) teşekkürdür. (2) öğretmenin mesajıdır. \"Tamam, bye.\" arkadaşlar arasında kullanılan bir kapanıştır; öğretmene uygun değildir (4).", "Uygun olmayan mesaj (4)'tür.",
      {"A": "Doğru görünen yanlış sanma: saygılı bir selamlaşmadır.", "B": "Veri okuma hatası: bu mesaj öğretmenindir.", "C": "Doğru görünen yanlış sanma: teşekkür uygundur."}, beceri="yazılı etkileşim", mantik="K10 hata bulma", sabit_sira=True, baglam=False))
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
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_Y1", baslik_konu="Yazma Süreci")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
