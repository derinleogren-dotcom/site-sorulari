"""T.O.5.1 · Okumada materyal seçimini yönetebilme · Test 01 (20) + OYSS 01 (5). Karar 17.12: 20 test + 5 OYSS.
a) Amaç, ilgi-ihtiyaç, materyal özelliği, süre, erişim olanağını analiz eder; b) metin ve yardımcı materyali (sözlük, genel ağ, çalışma kâğıdı, grafik düzenleyici) seçer.
Görseller: gorseller/turkce/5/T.O.5.1 (V01-V08) + G01, G02 (matplotlib)."""
import sys, json, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt
from oyss import M, yaz_oyss

K = "T.O.5.1"; KAZ = (K, "Okumada materyal seçimini yönetebilme")
H = "1. Tema Oyun Dünyası · 6. hafta (19-23 Ekim 2026) · okumada materyal seçimi"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.O.5.1/"
GK = "/mnt/project-files/gorseller/turkce/5/T.O.5.1/"
ETIKETLI = {"V01": None, "V03": None, "V04": None, "V07": None}
TARIF = {
 "V01": "Dört kare: 1 sözlük, 2 genel ağa bağlı bilgisayar, 3 atlas, 4 ansiklopedi takımı.",
 "V02": "Kütüphanede Ali; düşünce balonunda deprem çantası; masada çizgi roman, yemek kitabı, ansiklopedi ciltleri ve atlas.",
 "V03": "İki resim: 1 evde genel ağ bağlantısı yok (üstü çizili kablosuz işareti), rafta ansiklopedi; 2 kütüphanede genel ağa bağlı bilgisayar başında aynı kız.",
 "V04": "İki resim: 1 saat 14.50, öğrenci elinde kısa bilgi kartı; 2 saat 14.00, aynı öğrenci önünde kalın kitap.",
 "V05": "Kütüphanede Emre dergi rafına bakıyor: roket, futbol topu, kedi ve yemek kapaklı dergiler.",
 "V06": "Sınıfta Defne; masada üç çalışma kâğıdı: kesişen iki daire (Venn şeması), oklu kutular (akış şeması), satır-sütunlu tablo.",
 "V07": "İki tablet ekranı: 1 reklam kutularıyla dolu, karışık sayfa; 2 başlıklı, düzenli, resimli ve uzun metinli sayfa.",
 "V08": "Kütüphaneci, Elif'e raflar tarafını gösteriyor; arkada katalog bilgisayarı.",
 "G01": "Sütun grafik: 5-B öğrencilerinin ödevde ilk başvurduğu kaynak: genel ağ 14, ansiklopedi 7, sözlük 5, öğretmen-kütüphaneci 4.",
 "G02": "Sütun grafik: okuma etkinliğinde kullanılan grafik düzenleyiciler: Venn şeması 6, akış şeması 11, tablo 9, kavram haritası 4.",
}

def _bar(ad, e, d, baslik, ymax, ylab):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8"][:len(d)], edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel(ylab); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(GK + f"T5_O1_{ad}.png", facecolor="white"); plt.close(fig)
_bar("G01", ["Genel ağ", "Ansiklopedi", "Sözlük", "Öğretmen /\nkütüphaneci"], [14, 7, 5, 4], "Ödevde ilk başvurulan kaynak", 16, "Öğrenci sayısı")
_bar("G02", ["Venn şeması", "Akış şeması", "Tablo", "Kavram haritası"], [6, 11, 9, 4], "Okurken kullanılan grafik düzenleyici", 13, "Öğrenci sayısı")

SET = KOK + "test01"; OY = KOK + "OYSS"
def V(v):
    c = cizim(K, v, TARIF[v])
    if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
    return {"gorsel": bagla(K, v, SET, etiket=(v in ETIKETLI), adlar=ETIKETLI.get(v)), "cizim": c}

D01 = "Resimde okurken yararlanılabilecek dört materyal numaralandırılmıştır."
D02 = "Ali, \"Depreme hazırlık\" konulu ödevi için kütüphanede masaya dört kitap aldı. Ödevinde deprem çantasına neler konulması gerektiğini anlatacak."
D03 = "Zeynep, ödevi için Türkiye'deki göller hakkında güncel bilgi arıyor. Resimler, Zeynep'in bulunabileceği iki yeri göstermektedir."
D04 = "Kerem, Türkçe dersinde \"Yunus Emre\" hakkında bilgi verecek. Resimler, Kerem'in iki farklı gündeki çalışma durumunu göstermektedir. Ders saat 15.00'tedir."
D05 = "Emre boş zamanında okumak için kütüphaneden bir dergi alacak. Emre, uzay ve gökyüzü konularını çok seviyor."
D06 = "Defne okuduğu bir metindeki olayları, oluş sırasına göre not etmek istiyor."
D07 = "Can, \"Kelebeklerin yaşamı\" konusunda okuyacağı bir metin için genel ağda iki sayfa buldu."
D08 = "Elif kütüphanede, okul oyunları hakkında yazılmış kitapları bulamıyor."
G1 = "5-B sınıfındaki 30 öğrenciye \"Bir ödev için bilgi ararken ilk hangi kaynağa başvurursunuz?\" diye soruldu. Sonuçlar grafikte verilmiştir."
G2 = "Türkçe öğretmeni, okuduğu metni bir grafik düzenleyiciyle özetleyen 30 öğrencinin seçimlerini grafikte göstermiştir."

def test01():
    S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D01 + "\n\nEce okuduğu masalda geçen \"kervansaray\" sözcüğünün anlamını öğrenmek istiyor; evinde genel ağ bağlantısı yok.\n\n<b>Ece'nin bu amaçla kullanması gereken materyal kaçıncı resimdedir?</b>",
      ["1", "2", "3", "4"], "A", "Materyal; amaca ve erişim olanağına göre seçilir.", "Sözcük anlamı sözlükte bulunur (1). Bilgisayar genel ağ ister; atlas harita, ansiklopedi geniş bilgi verir.", "Doğru cevap 1'dir.",
      {"B": "Erişim hatası: Ece'nin genel ağ bağlantısı yoktur.", "C": "Karıştırılan kavram: atlas harita içerir.", "D": "Doğru ama ilgisiz: sözcük anlamı için sözlük daha uygundur."}, beceri="amaca göre materyal", mantik="K2 belirleme", sabit_sira=True, **V("V01")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D01 + "\n\nAmaçlar:\na) Ege Denizi'nin hangi ülkelerle komşu olduğunu haritada görmek\nb) \"Fidan\" sözcüğünün anlamını bulmak\nc) Kutup ayılarıyla ilgili ayrıntılı bilgi okumak\n\n<b>Amaçlar, numaralı materyallerle nasıl eşleştirilmelidir?</b>",
      ["a-3, b-1, c-4", "a-4, b-1, c-3", "a-3, b-4, c-1", "a-1, b-3, c-4"], "A", "Her materyalin özelliği farklı bir amaca hizmet eder.", "Harita atlasta (3), sözcük anlamı sözlükte (1), ayrıntılı bilgi ansiklopedide (4) bulunur.", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: atlas ile ansiklopedi yer değiştirmiştir.", "C": "Karıştırılan kavram: sözlük ile ansiklopedi yer değiştirmiştir.", "D": "Karıştırılan kavram: sözlükte harita yoktur."}, beceri="materyal-amaç", mantik="K6 eşleştirme", **V("V01")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D02 + "\n\n<b>Ali'nin ödevi için masadaki kitaplardan hangisini seçmesi en uygundur?</b>",
      ["Ansiklopedi", "Çizgi roman", "Yemek kitabı", "Atlas"], "A", "Materyal, okuma amacına uygun içeriği taşımalıdır.", "Deprem çantası ve depreme hazırlık gibi bilgiler ansiklopedide bulunur.", "En uygun seçim A'dır.",
      {"B": "Doğru ama ilgisiz: eğlence amaçlıdır.", "C": "Doğru ama ilgisiz: konu dışıdır.", "D": "Karıştırılan kavram: atlas harita verir, hazırlık bilgisi vermez."}, beceri="amaca göre materyal", mantik="K2 belirleme", **V("V02")))
    S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", D02 + "\n\n<b>Ali'nin materyal seçimiyle ilgili aşağıdaki düşüncelerinden hangisi <u>yanlıştır</u>?</b>",
      ["Çizgi roman resimli olduğu için ödevim için en iyi kaynaktır.", "Ödevimin konusunu önce belirlemeliyim, sonra kitabımı seçmeliyim.", "Kitabın içindekiler bölümüne bakarak konumun kitapta olup olmadığını anlayabilirim.", "Bulamadığım bilgiyi kütüphaneciye sorabilirim."], "A",
      "Materyal, görünüşüne göre değil içeriğinin amaca uygunluğuna göre seçilir.", "Çizgi roman resimlidir ama deprem hazırlığı bilgisi vermez. Diğerleri doğru seçim adımlarıdır.", "Yanlış düşünce A'dır.",
      {"B": "Doğru görünen yanlış sanma: amaç önce belirlenir.", "C": "Doğru görünen yanlış sanma: içindekiler materyali tanımaya yarar.", "D": "Doğru görünen yanlış sanma: yardım almak bir erişim yoludur."}, beceri="seçim ölçütü", mantik="K3 olumsuz", **V("V02")))
    S.append(Q("O", ["görselli", "metin", "karşılaştırma"], "resim", D03 + "\n\n<b>Resimlere göre aşağıdakilerden hangisi söylenebilir?</b>",
      ["Zeynep evdeyse ansiklopediyi, kütüphanedeyse genel ağı kullanabilir.", "Zeynep iki yerde de yalnızca genel ağı kullanabilir.", "Zeynep evde genel ağdan güncel bilgiye kolayca ulaşabilir.", "Kütüphanede bilgisayar olduğu için ansiklopedi kullanmak yasaktır."], "A",
      "Erişim olanakları materyal seçimini belirler.", "1. resimde genel ağ yoktur ama ansiklopedi vardır; 2. resimde kütüphanede genel ağa bağlı bilgisayar vardır.", "Söylenebilecek A'dır.",
      {"B": "Erişim hatası: evde genel ağ yoktur.", "C": "Ters ilişki: evde bağlantı yoktur.", "D": "Aşırı genelleme: böyle bir bilgi yoktur."}, beceri="erişim olanağı", mantik="K4 çıkarım", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D03 + "\n\nI. Evdeki ansiklopedi eski basımsa göllerle ilgili bazı bilgiler güncel olmayabilir.\nII. Kütüphanedeki bilgisayarla güvenilir sitelerden güncel bilgiye ulaşılabilir.\nIII. Erişim olanağı, materyal seçimini etkilemez.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "Materyal seçiminde güncellik ve erişim olanağı birlikte değerlendirilir.", "Basılı kaynak eskiyebilir (I); genel ağ güncel bilgi sağlar (II). Erişim olanağı seçimi doğrudan etkiler; III yanlıştır.", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlıştır.", "D": "Ters ilişki: III yanlıştır."}, beceri="güncellik-erişim", mantik="K1 öncüllü", sabit_sira=True, **V("V03")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D04 + "\n\n<b>Kerem'in 1. resimde kısa bilgi kartı, 2. resimde kalın kitap seçmesinin nedeni nedir?</b>",
      ["Derse kalan süreyi dikkate alması", "Resimli kitapları sevmesi", "Genel ağ bağlantısının olmaması", "Kalın kitapların güvenilir olmaması"], "A", "Faaliyetin süresi, materyalin uzunluğunu belirler.", "1. resimde derse 10 dakika, 2. resimde 1 saat vardır. Az zamanda kısa, çok zamanda kapsamlı materyal seçilmiştir.", "Neden A'dır.",
      {"B": "Doğru ama ilgisiz: resimlerde böyle bir ipucu yoktur.", "C": "Karıştırılan kavram: resimlerde genel ağ ipucu yoktur.", "D": "Aşırı genelleme: kalınlık güvenilirliği belirlemez."}, beceri="süreye göre", mantik="K4 çıkarım", **V("V04")))
    S.append(Q("O", ["görselli", "metin", "ilgi"], "resim", D05 + "\n\n<b>Emre'nin ilgisine göre seçmesi gereken dergi hangisidir?</b>",
      ["Roket resimli dergi", "Futbol topu resimli dergi", "Kedi resimli dergi", "Yemek resimli dergi"], "A", "Serbest okumada materyal, okurun ilgisine göre seçilir.", "Emre uzay ve gökyüzünü sevmektedir; roket kapaklı dergi bu ilgiye uygundur.", "Doğru cevap A'dır.",
      {"B": "Doğru ama ilgisiz: spor konusudur.", "C": "Doğru ama ilgisiz: hayvan konusudur.", "D": "Doğru ama ilgisiz: yemek konusudur."}, beceri="ilgiye göre", mantik="K2 belirleme", **V("V05")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D06 + "\n\n<b>Defne'nin bu amaçla masadaki çalışma kâğıtlarından hangisini kullanması en uygundur?</b>",
      ["Oklu kutulardan oluşan akış şeması", "Kesişen iki daireden oluşan Venn şeması", "Satır ve sütunlardan oluşan tablo", "Hiçbiri; not almak gereksizdir."], "A", "Grafik düzenleyici, okuma amacına uygun seçilir.", "Oluş sırası, oklarla birbirine bağlanan kutularda gösterilir.", "Doğru cevap A'dır.",
      {"B": "Karıştırılan kavram: Venn şeması benzerlik-farklılık gösterir.", "C": "Karıştırılan kavram: tablo bilgileri gruplar.", "D": "Ters ilişki: not almak anlamayı destekler."}, beceri="grafik düzenleyici", mantik="K2 belirleme", **V("V06")))
    S.append(Q("Z", ["görselli", "metin", "çok sütunlu"], "resim", "Resimde Defne'nin masasındaki çalışma kâğıtları görülmektedir.\n\n<b>Okuma amacı ile kullanılacak grafik düzenleyici aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["İki masal kahramanını karşılaştırmak · Venn şeması", "Olayları sıralamak · tablo", "İki hayvanın benzerliklerini bulmak · akış şeması", "Bir tarifin adımlarını izlemek · Venn şeması"], "A", "Her grafik düzenleyici belirli bir okuma amacına uygundur.", "Karşılaştırmada benzerlik ortak alana, farklılık ayrı alanlara yazılır; bu Venn şemasıdır.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: sıralama akış şemasıyla yapılır.", "C": "Karıştırılan kavram: benzerlik Venn şemasıyla gösterilir.", "D": "Karıştırılan kavram: adımlar akış şemasıyla izlenir."}, beceri="grafik düzenleyici", mantik="K5 çok sütunlu", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "güvenilirlik"], "resim", D07 + "\n\n<b>Can'ın hangi sayfayı seçmesi daha doğrudur?</b>",
      ["2. sayfa; başlığı, düzenli metni ve konuya uygun resmi olduğu için", "1. sayfa; renkli kutuları daha çok olduğu için", "1. sayfa; reklamlar bilgiyi zenginleştirdiği için", "İkisi de aynıdır; genel ağdaki her sayfa güvenilirdir."], "A", "Genel ağda düzenli, konuya odaklı ve kaynağı belli sayfalar tercih edilir.", "1. sayfa reklamlarla doludur; 2. sayfa başlıklı ve düzenlidir.", "Doğru seçim A'dır.",
      {"B": "Doğru görünen yanlış sanma: renk güvenilirlik göstermez.", "C": "Ters ilişki: reklamlar dikkati dağıtır.", "D": "Aşırı genelleme: her sayfa güvenilir değildir."}, beceri="güvenilir kaynak", mantik="K7 değerlendirme", **V("V07")))
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", D07 + "\n\n<b>Aşağıdakilerden hangisi 1. sayfanın okuma için uygun <u>olmadığını</u> gösteren bir özellik değildir?</b>",
      ["Sayfanın bir tablet ekranında açılmış olması", "Sayfada çok sayıda reklam kutusu bulunması", "Konuyla ilgili düzenli bir metnin görülmemesi", "Sayfanın başlığının kelebeklerle ilgili olmaması"], "A",
      "Sayfanın uygunluğu içeriğine bakılarak değerlendirilir; hangi cihazda açıldığı ölçüt değildir.", "İki sayfa da tablette açılmıştır; bu bir eksiklik değildir. B, C ve D içerikle ilgili sorunlardır.", "Doğru cevap A'dır.",
      {"B": "Doğru görünen yanlış sanma: reklam okumayı zorlaştırır.", "C": "Doğru görünen yanlış sanma: düzenli metin yoktur.", "D": "Doğru görünen yanlış sanma: başlık konuya uymalıdır."}, beceri="güvenilir kaynak", mantik="K3 olumsuz", **V("V07")))
    S.append(Q("O", ["görselli", "metin", "bağlam"], "resim", D08 + "\n\n<b>Resme göre Elif'in yaptığı doğru davranış hangisidir?</b>",
      ["Kitabı bulmak için kütüphaneciden yardım istemesi", "Aradığı kitap olmadığı için okumaktan vazgeçmesi", "Raftaki ilk kitabı konusuna bakmadan alması", "Kitap yerine yalnızca resim kartlarına bakması"], "A", "Materyale erişilemediğinde yardım istemek ya da katalog kullanmak bir çözümdür.", "Resimde kütüphaneci Elif'e raf göstermektedir; Elif yardım istemiştir.", "Doğru davranış A'dır.",
      {"B": "Ters ilişki: vazgeçmek çözüm değildir.", "C": "Ters ilişki: konu dikkate alınmalıdır.", "D": "Doğru ama ilgisiz: resimde yoktur."}, beceri="yardım alma", mantik="K4 çıkarım", **V("V08")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", D08 + "\n\nÖğrenciler resim hakkında konuştu:\nSelin: \"Elif kütüphane bilgisayarındaki katalogdan da kitabı arayabilir.\"\nKaan: \"Kütüphanede aradığını bulamayan biri genel ağı kullanamaz.\"\nEce: \"Elif, kitabın bulunduğu bölümü öğrenince içindekiler kısmına bakarak konunun kitapta olup olmadığını anlayabilir.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Ece", "Yalnız Selin", "Kaan ve Ece", "Selin, Kaan ve Ece"], "A", "Materyale ulaşmak için katalog, yardım ve içindekiler gibi yollar kullanılır.", "Arkada katalog bilgisayarı vardır (Selin). İçindekiler konuyu kontrol etmeye yarar (Ece). Kaan'ın söylediğinin dayanağı yoktur.", "Doğru söyleyenler Selin ve Ece'dir.",
      {"B": "Eksik adım: Ece de doğrudur.", "C": "Aşırı genelleme: Kaan yanlıştır.", "D": "Aşırı genelleme: Kaan yanlıştır."}, beceri="erişim yolları", mantik="K13 görüş", sabit_sira=True, **V("V08")))
    S.append(Q("O", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
      ["En çok başvurulan kaynak, diğer üç kaynağın toplamından azdır.", "Ansiklopediye başvuranlar, sözlüğe başvuranların iki katıdır.", "Öğretmen ya da kütüphaneciye başvuran öğrenci yoktur.", "Öğrencilerin yarısından fazlası ilk önce genel ağa başvurmaktadır."], "A",
      "Grafikteki sayılar dikkatle karşılaştırılmalıdır.", "Genel ağ 14, diğerlerinin toplamı 7 + 5 + 4 = 16'dır; 14 < 16. Ansiklopedi 7, sözlük 5'tir (iki kat değil). Yardım alan 4 öğrenci vardır. 30'un yarısı 15'tir; 14 yarıdan azdır.", "Doğru cevap A'dır.",
      {"B": "İşlem hatası: 5'in iki katı 10'dur.", "C": "Grafik okuma hatası: 4 öğrenci vardır.", "D": "İşlem hatası: 14, 30'un yarısından azdır."}, beceri="grafik okuma", mantik="K12 grafik", **V("G01")))
    S.append(Q("O", ["grafikli", "metin", "hesap"], "grafik", G1 + "\n\n<b>Grafiğe göre ilk önce basılı bir kaynağa (ansiklopedi ya da sözlük) başvuran öğrenci sayısı kaçtır?</b>",
      ["12", "7", "16", "26"], "A", "Grafikte istenen gruplar seçilip değerleri toplanır.", "Ansiklopedi 7, sözlük 5 öğrencidir; 7 + 5 = 12.", "Doğru cevap 12'dir.",
      {"B": "Eksik adım: yalnızca ansiklopedi sayılmıştır.", "C": "Karıştırılan kavram: genel ağ dışındaki tüm kaynaklar toplanmıştır.", "D": "Karıştırılan kavram: genel ağ basılı kaynak değildir."}, beceri="grafik okuma", mantik="K15 grafik hesap", **V("G01")))
    S.append(Q("K", ["grafikli", "metin", "yorum"], "grafik", G1 + "\n\nÖğretmen: \"Sözcüklerin anlamını bilmeden metni anlayamazsınız.\" dedi.\n\n<b>Öğretmenin bu sözünden ve grafikten hareketle öğrencilere hangi öneride bulunması beklenir?</b>",
      ["Okurken anlamını bilmediğiniz sözcükler için sözlüğü daha çok kullanın.", "Genel ağı hiç kullanmayın.", "Yalnızca ansiklopedi okuyun.", "Kütüphaneye gitmeyi bırakın."], "A", "Grafikteki az kullanılan materyal ile okuma ihtiyacı ilişkilendirilir.", "Sözlüğe yalnızca 5 öğrenci başvurmaktadır; öğretmen sözcük anlamının önemini vurgulamıştır.", "Beklenen öneri A'dır.",
      {"B": "Aşırı genelleme: genel ağ yararlı bir kaynaktır.", "C": "Aşırı genelleme: tek kaynak önerilmez.", "D": "Ters ilişki: kütüphane bir erişim olanağıdır."}, beceri="grafik yorumu", mantik="K12 grafik yorum", **V("G01")))
    S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G2 + "\n\nI. En çok seçilen düzenleyici, olayları sıralamaya yöneliktir.\nII. Venn şemasını seçenler, kavram haritasını seçenlerden fazladır.\nIII. Tabloyu seçenler, akış şemasını seçenlerden fazladır.\n\n<b>Hangileri grafikle desteklenir?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "Grafik verisi öncüllerle tek tek karşılaştırılır.", "En çok akış şeması (11) seçilmiştir; sıralama için kullanılır (I). Venn 6 > kavram haritası 4 (II). Tablo 9 < akış 11 (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Grafik okuma hatası: III yanlıştır.", "D": "Grafik okuma hatası: III yanlıştır."}, beceri="grafik okuma", mantik="K1 öncüllü grafik", sabit_sira=True, **V("G02")))
    S.append(Q("O", ["metin", "uzun şıklı", "senaryo"], "metin", "Kaan, hafta sonu okuyacağı kitabı seçecek. Kaan macera kitaplarını seviyor, okumak için iki günü var ve evde sözlük bulunuyor.\n\n<b>Kaan'ın materyal seçimiyle ilgili en doğru plan aşağıdakilerden hangisidir?</b>",
      ["İlgisine uygun bir macera kitabı seçer, iki günde bitirebileceği uzunlukta olmasına dikkat eder, bilmediği sözcükler için sözlüğü yanında tutar.", "Kütüphanedeki en kalın kitabı seçer, ilgisini çekip çekmediğine bakmaz, anlamadığı sözcükleri atlayarak hızla okumaya çalışır.", "Konusuna bakmadan arkadaşının önerdiği ilk kitabı alır, sözlüğü kullanmaz, kitabı bitiremezse başka kitaba geçer.", "Yalnızca resimli bir dergi seçer; iki günü olmasına rağmen kısa bir sayfayı okuyup sözlüğe hiç ihtiyaç duymaz."], "A",
      "Materyal; ilgi, süre ve erişim olanakları birlikte değerlendirilerek seçilir.", "A'da ilgi (macera), süre (iki gün) ve yardımcı materyal (sözlük) birlikte dikkate alınmıştır.", "En doğru plan A'dır.",
      {"B": "Eksik adım: ilgi ve süre dikkate alınmamıştır.", "C": "Eksik adım: ilgi ve yardımcı materyal dikkate alınmamıştır.", "D": "Eksik adım: süre ve ilgi yerinde kullanılmamıştır."}, beceri="çok ölçütlü seçim", mantik="Tip3k karar", baglam=False))
    S.append(Q("K", ["görselli", "metin", "sıralama"], "resim", D02 + "\n\nAli'nin yapacakları karışık verilmiştir:\n1. Seçtiği kitaptan deprem çantasıyla ilgili bölümü okur.\n2. Ödevinin konusunu ve amacını belirler.\n3. Masadaki kitapların konularına bakar.\n4. Okuduklarını kendi cümleleriyle not eder.\n\n<b>Doğru sıralama hangisidir?</b>",
      ["2 - 3 - 1 - 4", "3 - 2 - 1 - 4", "2 - 1 - 3 - 4", "1 - 2 - 3 - 4"], "A", "Materyal seçimi amacı belirlemekle başlar; seçim ve okuma bunu izler.", "Önce amaç belirlenir (2), sonra materyaller incelenir (3), seçilen okunur (1), notlar alınır (4).", "Doğru sıra 2 - 3 - 1 - 4'tür.",
      {"B": "Eksik adım: amaç önce belirlenmelidir.", "C": "Eksik adım: okumadan önce kitap seçilmelidir.", "D": "Eksik adım: okuma en başta yapılamaz."}, beceri="seçim süreci", mantik="K14 sıralama", sabit_sira=True, **V("V02")))
    return S

def oyss():
    OKU = "Metni okuyunuz ve resmi inceleyiniz.\n\n"
    def W(v):
        e = {"etiket": False} if v not in ETIKETLI else {}
        return {"_v": (K, v, e), "cizim": {"tur": "grafik" if v[0] == "G" else "resim", "tarif": TARIF[v], "durum": "cizildi", "cizen": "matplotlib" if v[0] == "G" else "vektorkit"}}
    S = []
    S.append(M("K", "resim", OKU + D01 + "\n\nBerk, \"Dünyanın en uzun nehirleri\" konulu bir sunum hazırlayacak; nehirlerin hangi ülkelerden geçtiğini de gösterecek.",
      [("a", "Berk'in kullanması gereken iki materyalin numarasını yazınız.", "3 (atlas) ve 4 (ansiklopedi) ya da 2 (genel ağ); haritayı gösteren atlas mutlaka olmalı", 4),
       ("b", "Seçtiğiniz materyallerin her birinin bu amaca nasıl hizmet edeceğini birer cümleyle açıklayınız.", "Atlas nehirlerin geçtiği ülkeleri haritada gösterir; ansiklopedi/genel ağ nehirlerin uzunluğu gibi ayrıntılı bilgileri verir.", 6)],
      "a ve b doğru: 10 puan.", "a'da her materyal 2; b'de her açıklama 3 puan.", "Amaca uygun materyal seçilememiş.", **W("V01")))
    S.append(M("O", "resim", OKU + D03,
      [("a", "Zeynep evdeyken hangi materyali kullanabilir? Nedenini yazınız.", "Ansiklopedi; evde genel ağ bağlantısı yoktur ama ansiklopedi vardır.", 4),
       ("b", "Zeynep güncel bilgiye ulaşmak istiyorsa ne yapmalıdır? Resimden yararlanarak açıklayınız.", "Kütüphaneye gidip genel ağa bağlı bilgisayardan güvenilir sitelerdeki güncel bilgiye ulaşmalıdır.", 6)],
      "a ve b doğru: 10 puan.", "a'da materyal 2, neden 2; b'de yer 3, gerekçe 3 puan.", "Erişim olanağı değerlendirilememiş.", **W("V03")))
    S.append(M("O", "resim", OKU + D07,
      [("a", "Can'ın okuyacağı sayfayı seçiniz.", "2. sayfa", 2),
       ("b", "Seçiminizi iki gerekçeyle açıklayınız.", "Düzenli ve başlıklıdır; reklam yoktur / konuya odaklıdır; metin ve resim konuyla uyumludur (herhangi ikisi)", 8)],
      "a ve b doğru: 10 puan.", "a 2; b'de her gerekçe 4 puan.", "Güvenilir sayfa ölçütü belirtilememiş.", **W("V07")))
    S.append(M("Z", "grafik", G2,
      [("a", "En çok ve en az seçilen grafik düzenleyiciyi yazınız.", "En çok: akış şeması (11) · En az: kavram haritası (4)", 4),
       ("b", "\"Kedi ile köpeğin özelliklerini karşılaştıran\" bir metni okuyan öğrenci hangi düzenleyiciyi seçmelidir? Nedenini yazınız.", "Venn şeması; iki varlığın benzer ve farklı özellikleri ortak ve ayrı alanlarda gösterilir.", 6)],
      "a ve b doğru: 10 puan.", "a'da her bilgi 2; b'de seçim 2, neden 4 puan.", "Grafik okunamamış.", **W("G02")))
    S.append(M("Z", "resim", OKU + D02 + "\n\nAli'nin yerine siz düşüneceksiniz. Ödevi için materyal seçimini anlatan, en az 6 cümlelik bir plan yazınız. Planınızda amacınızı, seçtiğiniz materyali ve seçme nedeninizi, seçmediğiniz bir materyali ve nedenini, ödevi bitirmek için ne kadar zamanınız olduğunu ve kullanacağınız bir yardımcı materyali (sözlük, genel ağ, çalışma kâğıdı vb.) belirtiniz.",
      [], "Ölçütlerin tamamı: 60 puan.", "Amaç 8; seçilen materyal ve gerekçesi 14; seçilmeyen materyal ve gerekçesi 10; süre değerlendirmesi 8; yardımcı materyal ve kullanım amacı 10; en az 6 cümle ve anlam bütünlüğü 5; yazım-noktalama 5.", "Plan yazılmamış.",
      puan=60, beklenen="Amacı deprem çantası bilgisi olarak belirleyen; ansiklopediyi içeriği nedeniyle seçen; çizgi roman ya da yemek kitabını konu dışı olduğu için eleyen; süreyi değerlendiren ve sözlük ya da genel ağ gibi bir yardımcı materyali amacıyla belirten, en az 6 cümlelik plan.", cevap_mm=120, **W("V02")))
    yaz_oyss(S, OY, 5, K, KAZ[1], "T5_O1", "Okumada Materyal Seçimi", H, bolumler=[(0, 5)])

if __name__ == "__main__":
    S = test01()
    for q in S:
        b = " ".join(re.findall(r"<b>(.*?)</b>", q["kok"], re.S))
        q["kok_tipi"] = "olumsuz" if (q["mantik"].startswith("K3") or "<u>" in b) else ("öncüllü" if q["mantik"].startswith("K1") else "olumlu")
    sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen6"); from q6 import dengele6; dengele6(S, K + "-1")
    yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=1, hafta=H, kod_onek="T5_O1", baslik_konu="Okumada Materyal Seçimi")
    p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = "01"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
    oyss()
