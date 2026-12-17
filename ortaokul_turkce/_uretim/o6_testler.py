"""T.O.5.6 · Metnin yüzey anlamını belirleyebilme (5N1K) · Test 01 (20) + Test 02 (20) + Test 03 (10).
Her görselli soruda kısa bir metin + bağlam görseli; cevap metindedir (görsel destekler). Kullanım: python3 o6_testler.py [1 2 3]"""
import sys, json, os
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.O.5.6", "Metnin yüzey anlamını belirleyebilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · metnin yüzey anlamı (5N1K)"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.O.5.6/"
GK = "/mnt/project-files/gorseller/turkce/5/T.O.5.6/"
TARIF = {
 "V01": "Mutfakta Elif ve annesi; masada un, yumurta, kek kalıbı; duvar saati 9.00.",
 "V02": "Kütüphane: Can raflara bakıyor, Zeynep masada kitap okuyor.",
 "V03": "Muayene odası: doktor ve sandalyede oturan Emre; dizinde bant, yerde bisiklet kaskı.",
 "V04": "Buğday tarlası: çiftçi ve dede konuşuyor, yerde demetler, arkada traktör.",
 "V05": "Market: elinde alışveriş sepeti olan baba ve Defne.",
 "V06": "4 kare: 1 Ali uyuyor (saat 7.30), 2 aceleyle evden çıkıyor, 3 servise yetişiyor, 4 sınıfta oturuyor (8.30).",
 "V07": "Sahilde gün batımı; Can ve babası kırmızı örtü üzerindeki sandalyelerde; uzakta gemi.",
 "V08": "Karlı sabah, otobüs durağında Elif ve Emre; otobüs geliyor; saat 7.45.",
 "V09": "İtfaiyeci merdivenle ağaca çıkmış, daldaki kediyi alıyor; aşağıda Defne ve ninesi.",
 "V10": "Köyde bir evin kapısında nine; kapının önünde bayramlık giymiş Ali ve Zeynep.",
 "V11": "Sınıfta öğretmen tahtadaki Türkiye haritasını gösteriyor; öğrenciler sıralarda.",
 "V12": "Köy meydanı: yerde davul ve zurna; yan yana dede, anne, baba, Elif ve Can.",
 "V13": "Okul bahçesinde fidan dikimi: Emre fidanı tutuyor, öğretmen kürekle, Elif sulama kabıyla geliyor.",
 "V14": "Müze: görevli heykeli tanıtıyor; öğrenciler dinliyor.",
 "V15": "Akşam salonda dede radyo dinliyor, yanında Ali; saat 8.00, dışarısı karanlık.",
 "G01": "Sütun grafik, fidan dikme etkinliğinde sınıfların diktiği fidan: 5-A 12, 5-B 9, 5-C 15, 5-D 6.",
}

def grafik_g01():
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    e, d = ["5-A", "5-B", "5-C", "5-D"], [12, 9, 15, 6]
    ax.bar(e, d, color=["#6BAA5A", "#4A7FC1", "#F29E4C", "#8A6BB8"], edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + 0.3, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel("Fidan sayısı"); ax.set_ylim(0, 18); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title("Orman Haftası fidan dikme etkinliği", fontweight="bold"); ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout(); fig.savefig(GK + "T5_O6_G01.png", facecolor="white"); plt.close(fig)
grafik_g01()

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.O.5.6", v, TARIF[v])
        if v == "G01": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.O.5.6", v, SET, etiket=(v == "V06")), "cizim": c}
    return SET, V

M_KEK = "Cumartesi sabahı saat dokuzda Elif mutfağa girdi. Annesi masaya unu, yumurtaları ve kek kalıbını dizmişti. \"Babaannen öğleden sonra bize gelecek. Ona sürpriz bir kek yapalım.\" dedi. Elif hemen ellerini yıkayıp önlüğünü taktı. Annesi yumurtaları kırarken Elif de unu dikkatlice eledi."
M_KUT = "Can, fen bilimleri ödevi için kuşlarla ilgili bir kitap arıyordu. Okul kütüphanesinde raflar arasında dolaşırken başını kaldırıp en üst rafa baktı. Zeynep ise pencerenin yanındaki masada oturmuş, sessizce bir masal kitabı okuyordu. Kütüphaneci, Can'a aradığı kitabın \"Hayvanlar\" rafında olduğunu söyledi."
M_HAS = "Emre, pazar öğleden sonra mahalledeki parkta bisiklet sürerken taşa çarpıp düştü. Annesi onu hemen hastaneye götürdü. Doktor, Emre'nin dizindeki sıyrığı temizleyip bantladı. \"Dizinde yalnızca küçük bir sıyrık var. İyi ki kask takmışsın, yoksa başın da yaralanabilirdi.\" dedi."
M_TAR = "Ağustosun sıcak bir sabahında Mehmet Amca, buğday tarlasında hasada başladı. Traktör ekinleri biçerken dedesi yanına geldi. Dede, gençliğinde buğdayı orakla, elle biçtiklerini ve hasadın günlerce sürdüğünü anlattı. Mehmet Amca, \"Şimdi traktörle bir günde bitiyor.\" diyerek gülümsedi."
M_MAR = "Defne, okul çıkışı babasıyla mahalledeki markete gitti. Annesinin yazdığı listede süt, ekmek, elma ve makarna vardı. Babası alışveriş sepetini taşırken Defne listeyi okuyup ürünleri raflardan seçti. Kasaya gitmeden önce listeyi bir kez daha kontrol ettiler."
M_SER = "Ali'nin çalar saati o sabah çalmadı. Gözünü açtığında saat yedi buçuktu. Hemen giyindi, kahvaltısını ayakta yapıp kapıdan fırladı. Servis tam kalkmak üzereyken yetişti. Okula vardığında saat sekiz buçuktu ve ilk derse zamanında girdi."
M_SAH = "Yaz tatilinin son akşamında Can ve babası sahile indi. Güneş denizin üstünde yavaş yavaş batıyordu. Kumun üstüne kırmızı bir örtü serip katlanır sandalyelerini üzerine kurdular. Sandalyelerinde oturup uzaktan geçen gemileri izlediler. Babası, Can'a eski bir denizci şarkısı söyledi."
M_FID = "21 Mart Orman Haftası'nda okulumuzun bahçesinde fidan dikme etkinliği yapıldı. Etkinliğe dört 5. sınıf katıldı. Her sınıfın diktiği fidan sayısı grafikte gösterilmiştir. Okul müdürü, en çok fidan diken sınıfa bir kitap seti hediye edeceğini söyledi."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_KEK + "\n\n<b>Metne göre olaylar ne zaman geçmektedir?</b>",
      ["Cumartesi sabahı saat dokuzda", "Pazar öğleden sonra", "Cumartesi akşamı", "Bir okul gününün sabahında"], "A",
      "Metnin yüzey anlamında \"Ne zaman?\" sorusunun cevabı, zaman bildiren sözlerdir.", "Metin \"Cumartesi sabahı saat dokuzda\" diye başlar; resimdeki saat de dokuzu gösterir.", "Cevap A'dır.",
      {"B": "Karıştırılan kavram: öğleden sonra babaannenin geleceği zamandır.", "C": "Veri okuma hatası: olay sabah geçer.", "D": "Doğru ama ilgisiz: metinde okul günü geçmez."}, beceri="ne zaman", mantik="K2 ne zaman", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "bağlam"], "resim", M_KEK + "\n\n<b>Elif ile annesinin kek yapmasının nedeni nedir?</b>",
      ["Öğleden sonra gelecek babaanneye sürpriz yapmak", "Elif'in doğum gününü kutlamak", "Okula götürmek", "Komşulara dağıtmak"], "A",
      "\"Neden?\" sorusunun cevabı, metinde bir eylemin gerekçesini bildiren bölümdür.", "Anne \"Babaannen öğleden sonra bize gelecek. Ona sürpriz bir kek yapalım.\" der.", "Neden, babaanneye sürpriz yapmaktır.",
      {"B": "Doğru ama ilgisiz: doğum günü geçmez.", "C": "Doğru ama ilgisiz: metinde okul yoktur.", "D": "Doğru ama ilgisiz: komşulardan söz edilmez."}, beceri="neden", mantik="K2 neden", **V("V01")))
    S.append(Q("Z", ["görselli", "metin", "D/Y"], "resim", M_KEK + "\n\nMetinle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Masada un, yumurta ve kek kalıbı vardır.\n2. Yumurtaları Elif kırmıştır.\n3. Elif önlüğünü takmadan önce ellerini yıkamıştır.\n4. Babaanne sabah gelmiştir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – Y – D – Y", "D – D – D – Y", "D – Y – Y – Y", "Y – Y – D – D"], "A",
      "Her cümle, metindeki ilgili bilgiyle tek tek karşılaştırılır; kimin ne yaptığına dikkat edilir.", "Masada un, yumurta, kalıp vardır (D). Yumurtaları annesi kırar, Elif unu eler (Y). Elif ellerini yıkayıp önlüğünü takar (D). Babaanne öğleden sonra gelecektir (Y).", "Doğru sıra D – Y – D – Y'dir.",
      {"B": "Karıştırılan kavram: yumurtayı kıran annedir.", "C": "Veri okuma hatası: 3. cümle metindeki sırayla uyuşur.", "D": "Veri okuma hatası: 1. cümle doğru, 4. cümle yanlıştır."}, beceri="kim ne yaptı", mantik="K9 D/Y", **V("V01")))
    S.append(Q("K", ["görselli", "metin", "eşleştirme"], "resim", M_KUT + "\n\n<b>Metindeki kişiler ve yaptıkları işler aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
      ["Can: kuşlarla ilgili kitap arıyor · Zeynep: masal kitabı okuyor · Kütüphaneci: kitabın yerini söylüyor", "Can: masal kitabı okuyor · Zeynep: kuşlarla ilgili kitap arıyor · Kütüphaneci: kitabın yerini söylüyor", "Can: kuşlarla ilgili kitap arıyor · Zeynep: kitabın yerini söylüyor · Kütüphaneci: masal kitabı okuyor", "Can: kitabın yerini söylüyor · Zeynep: masal kitabı okuyor · Kütüphaneci: kuşlarla ilgili kitap arıyor"], "A",
      "\"Kim?\" ve \"Ne yapıyor?\" sorularının cevapları metinde birlikte bulunur.", "Can kuş kitabı arar, Zeynep masal okur, kütüphaneci kitabın \"Hayvanlar\" rafında olduğunu söyler.", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: Can ile Zeynep'in işleri yer değiştirmiştir.", "C": "Karıştırılan kavram: Zeynep ile kütüphanecinin işleri yer değiştirmiştir.", "D": "Karıştırılan kavram: Can ile kütüphanecinin işleri yer değiştirmiştir."}, beceri="kim ne yapıyor", mantik="K6 eşleştirme", **V("V02")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", M_KUT + "\n\nKütüphaneci şöyle anlattı:\n\"Can ödevi için ① ilgili bir kitap arıyordu. Ben de aradığı kitabın ② rafında olduğunu söyledim.\"\n\n<b>① ve ② yerine metne göre sırasıyla hangileri gelmelidir?</b>",
      ["① kuşlarla · ② Hayvanlar", "① masallarla · ② Hayvanlar", "① kuşlarla · ② Fen Bilimleri", "① ağaçlarla · ② Bitkiler"], "A",
      "Boşluklar metindeki bilgilere birebir uyacak biçimde doldurulur.", "Can kuşlarla ilgili kitap aramaktadır; kitap \"Hayvanlar\" rafındadır.", "① kuşlarla, ② Hayvanlar.",
      {"B": "Karıştırılan kavram: masal kitabını okuyan Zeynep'tir.", "C": "Karıştırılan kavram: fen bilimleri ödevin dersidir, rafın adı değildir.", "D": "Doğru ama ilgisiz: ağaç ve bitki geçmez."}, beceri="ne", mantik="K8 boşluk doldurma", **V("V02")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", M_HAS + "\n\n<b>Metne göre Emre'nin yaralanmasının nedeni ve yaralandığı yer aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Neden: bisiklet sürerken taşa çarpıp düşmesi · Yer: mahalledeki park", "Neden: arkadaşıyla top oynarken düşmesi · Yer: okul bahçesi", "Neden: bisiklet sürerken taşa çarpıp düşmesi · Yer: hastane", "Neden: merdivenden düşmesi · Yer: mahalledeki park"], "A",
      "\"Neden?\" ve \"Nerede?\" soruları metinde ayrı bilgilerle cevaplanır; olayın geçtiği yer ile sonradan gidilen yer karıştırılmamalıdır.", "Emre \"mahalledeki parkta bisiklet sürerken taşa çarpıp düş\"müştür; hastane, sonradan götürüldüğü yerdir.", "Doğru cevap A'dır.",
      {"B": "Doğru ama ilgisiz: top ve okul geçmez.", "C": "Karıştırılan kavram: hastane yaralandığı yer değil, tedavi edildiği yerdir.", "D": "Veri okuma hatası: merdiven geçmez."}, beceri="neden + nerede", mantik="K5 çok sütunlu", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", M_HAS + "\n\nMetni okuyan üç öğrenci şunları söyledi:\nKerem: \"Emre kask taktığı için başı yaralanmamış.\"\nAyşe: \"Emre arkadaşıyla kavga ederken yaralanmış.\"\nBurak: \"Emre'nin bacağı kırılmış, alçıya alınmış.\"\n\n<b>Hangi öğrencinin söylediği metinle uyumludur?</b>",
      ["Yalnız Kerem", "Kerem ve Ayşe", "Kerem ve Burak", "Ayşe ve Burak"], "A",
      "Yüzey anlamı, metinde açıkça söylenen bilgilere dayanır; metinde olmayan bilgi eklenemez.", "Doktor \"İyi ki kask takmışsın, yoksa başın da yaralanabilirdi.\" der; dizdeki yara yalnızca küçük bir sıyrıktır; kavga geçmez.", "Uyumlu olan yalnız Kerem'in sözüdür.",
      {"B": "Doğru ama ilgisiz: metinde kavga yoktur.", "C": "Veri okuma hatası: kırık yoktur, dizde küçük bir sıyrık vardır.", "D": "Veri okuma hatası: iki söz de metinle çelişir."}, beceri="ayrıntı", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V03")))
    S.append(Q("K", ["görselli", "metin"], "resim", M_TAR + "\n\n<b>Metne göre olay nerede geçmektedir?</b>",
      ["Buğday tarlasında", "Köy meydanında", "Bir bahçede", "Bir değirmende"], "A",
      "\"Nerede?\" sorusunun cevabı, metindeki yer bildiren sözdür.", "Metinde \"Mehmet Amca, buğday tarlasında hasada başladı\" denir.", "Olay buğday tarlasında geçer.",
      {"B": "Doğru ama ilgisiz: meydan geçmez.", "C": "Yakın anlam tuzağı: bahçe ile tarla aynı değildir.", "D": "Doğru ama ilgisiz: değirmen geçmez."}, beceri="nerede", mantik="K2 nerede", **V("V04")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", M_TAR + "\n\nMetinle ilgili şu yargılar ileri sürülmüştür:\nI. Hasat ağustos ayında yapılmaktadır.\nII. Dede, Mehmet Amca'ya traktör kullanmayı öğretmektedir.\nIII. Eskiden buğday orakla, elle biçilirdi.\n\n<b>Hangi yargılar metne göre doğrudur?</b>",
      ["Yalnız I", "I ve III", "II ve III", "I, II ve III"], "B",
      "Yargılar, metinde açıkça söylenenlerle karşılaştırılır.", "\"Ağustosun sıcak bir sabahında\" (I doğru). Dede traktör kullanmayı değil, eskiden orakla biçtiklerini anlatır (II yanlış, III doğru).", "Doğru yargılar I ve III'tür.",
      {"A": "Eksik adım: III de metinde vardır.", "C": "Karıştırılan kavram: traktörü kullanan Mehmet Amca'dır; dede bir şey öğretmez.", "D": "Karıştırılan kavram: II yanlıştır."}, beceri="ayrıntı", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", M_MAR + "\n\n<b>Metne göre aşağıdakilerden hangisi annenin yazdığı listede <u>yoktur</u>?</b>",
      ["Peynir", "Süt", "Elma", "Makarna"], "A",
      "Bir listede olmayanı bulmak için metindeki liste seçeneklerle karşılaştırılır.", "Listede süt, ekmek, elma ve makarna vardır.", "Listede olmayan peynirdir.",
      {"B": "Doğru görünen yanlış sanma: listededir.", "C": "Doğru görünen yanlış sanma: listededir.", "D": "Doğru görünen yanlış sanma: listededir."}, beceri="ne", mantik="K3 olumsuz", **V("V05")))
    S.append(Q("O", ["görselli", "metin", "düzeltme"], "resim", M_MAR + "\n\nDefne'nin kardeşi, markette olanları şöyle anlattı:\n\"Defne alışveriş sepetini taşıdı, babam da listeyi okuyup ürünleri raflardan seçti.\"\n\n<b>Bu cümlenin metne uygun olması için nasıl düzeltilmesi gerekir?</b>",
      ["\"Babam alışveriş sepetini taşıdı, Defne de listeyi okuyup ürünleri raflardan seçti.\"", "\"Defne alışveriş sepetini taşıdı, annem de ürünleri seçti.\"", "\"Defne ile babam markete gitmedi, listeyi annem okudu.\"", "Cümle metne uygundur; düzeltmeye gerek yoktur."], "A",
      "\"Kim ne yaptı?\" bilgisi aktarılırken kişiler ve eylemler karıştırılmamalıdır.", "Metinde \"Babası alışveriş sepetini taşırken Defne listeyi okuyup ürünleri raflardan seçti.\" denir.", "Düzeltilmiş cümle A'dır.",
      {"B": "Karıştırılan kavram: anne markete gitmemiştir.", "C": "Ters ilişki: metne aykırıdır.", "D": "Doğru görünen yanlış sanma: kişiler yer değiştirmiştir."}, beceri="kim ne yaptı", mantik="Tip3d düzeltme", **V("V05")))
    S.append(Q("O", ["görselli", "metin", "sıralama"], "resim", M_SER + "\n\nAşağıdaki cümleler metindeki olay sırasına göre dizilecektir:\nI. Ali servise son anda yetişti.\nII. Ali saatin yedi buçuk olduğunu gördü.\nIII. Ali ilk derse zamanında girdi.\nIV. Ali kahvaltısını ayakta yaptı.\n\n<b>Doğru sıra hangisidir?</b>",
      ["II – IV – I – III", "IV – II – I – III", "II – I – IV – III", "II – IV – III – I"], "A",
      "Olay sırası metindeki zaman akışına göre belirlenir.", "Ali önce saate bakar (II), kahvaltısını ayakta yapar (IV), servise yetişir (I), derse girer (III).", "Doğru sıra II – IV – I – III'tür.",
      {"B": "Ters ilişki: kahvaltı uyandıktan sonradır.", "C": "Ters ilişki: kahvaltı servisten öncedir.", "D": "Ters ilişki: derse servisten sonra girer."}, beceri="olay sırası", mantik="K7 sıralama", **V("V06")))
    S.append(Q("Z", ["görselli", "metin", "hata bulma"], "resim", M_SER + "\n\nAli'nin arkadaşı Emre, metni okuyup şu özeti yazdı:\n(1) Ali'nin çalar saati o sabah çalmadı.\n(2) Ali uyandığında saat yedi buçuktu.\n(3) Ali servise son anda yetişti.\n(4) Ali okula saat dokuzda vardığı için ilk derse geç kaldı.\n\n<b>Emre'nin özetindeki numaralı cümlelerden hangisi metinle çelişir?</b>",
      ["1", "2", "3", "4"], "D",
      "Özet, metindeki zaman ve sonuç bilgilerini değiştirmemelidir.", "Metinde Ali okula saat sekiz buçukta varır ve ilk derse zamanında girer.", "Çelişen cümle 4'tür.",
      {"A": "Doğru görünen yanlış sanma: metnin ilk cümlesidir.", "B": "Doğru görünen yanlış sanma: metinde aynen geçer.", "C": "Doğru görünen yanlış sanma: \"tam kalkmak üzereyken yetişti\" denir."}, beceri="ne zaman + sonuç", mantik="K10 hata bulma", sabit_sira=True, **V("V06")))
    S.append(Q("K", ["görselli", "metin"], "resim", M_SAH + "\n\n<b>Metne göre Can ve babası sahile ne zaman inmiştir?</b>",
      ["Yaz tatilinin son akşamında", "Yaz tatilinin ilk sabahında", "Okulların açıldığı gün öğlen", "Bir kış akşamında"], "A",
      "\"Ne zaman?\" sorusunun cevabı metindeki zaman ifadesidir.", "Metin \"Yaz tatilinin son akşamında\" diye başlar; resimde de güneş batmaktadır.", "Cevap A'dır.",
      {"B": "Ters ilişki: son akşamdır, ilk sabah değildir.", "C": "Doğru ama ilgisiz: okul açılışı geçmez.", "D": "Karıştırılan kavram: mevsim yazdır."}, beceri="ne zaman", mantik="K2 ne zaman", **V("V07")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", M_SAH + "\n\n<b>Aşağıdaki sorulardan hangisinin cevabı metinde <u>yoktur</u>?</b>",
      ["Can'ın babası hangi işte çalışmaktadır?", "Can ve babası nereye inmiştir?", "Can ve babası sandalyelerinde otururken neyi izlemiştir?", "Babası Can'a ne söylemiştir?"], "A",
      "Bir sorunun cevabı metinde açıkça yer almıyorsa o soru metinden cevaplanamaz.", "Metinde sahile indikleri, gemileri izledikleri ve babanın denizci şarkısı söylediği vardır; babanın mesleği yoktur.", "Cevabı olmayan soru A'dır.",
      {"B": "Doğru görünen yanlış sanma: sahile inmişlerdir.", "C": "Doğru görünen yanlış sanma: gemileri izlemişlerdir.", "D": "Doğru görünen yanlış sanma: denizci şarkısı söylemiştir."}, beceri="5N1K", mantik="K3 olumsuz", **V("V07")))
    S.append(Q("Z", ["grafikli", "metin", "karar"], "grafik", M_FID + " Ancak etkinlik günü 5-C sınıfı, etkinliğe bir saat geç başladığı için yarışma dışında tutuldu; dikilen fidanları yine de sayıldı.\n\n<b>Metne ve grafiğe göre kitap setini hangi sınıf kazanmıştır?</b>",
      ["5-A", "5-B", "5-C", "5-D"], "A",
      "Karar, metindeki koşul ile grafikteki değerler birlikte değerlendirilerek verilir.", "En çok fidanı 5-C (15) dikmiştir ama yarışma dışındadır. Geriye kalanlardan en çok fidanı 5-A (12) dikmiştir.", "Kitap setini 5-A kazanmıştır.",
      {"B": "Veri okuma hatası: 5-B 9 fidan dikmiştir.", "C": "Eksik adım: metindeki koşul dikkate alınmamıştır.", "D": "Ters ilişki: 5-D en az fidan dikmiştir."}, beceri="metin + grafik", mantik="Tip3k karar", sabit_sira=True, **V("G01")))
    S.append(Q("O", ["grafikli", "metin", "D/Y"], "grafik", M_FID + "\n\nMetinle ve grafikle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Etkinlik okulun bahçesinde yapılmıştır.\n2. Etkinlik 21 Mart'ta, Orman Haftası'nda yapılmıştır.\n3. 5-B, 5-D'den daha az fidan dikmiştir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – D – Y", "D – Y – Y", "Y – D – D", "D – D – D"], "A",
      "Metindeki bilgiler (nerede, ne zaman) ile grafikteki değerler ayrı ayrı denetlenir.", "Etkinlik okul bahçesinde (D), 21 Mart Orman Haftası'nda (D) yapılmıştır. 5-B 9, 5-D 6 fidan dikmiştir; 5-B daha çok dikmiştir (Y).", "Doğru sıra D – D – Y'dir.",
      {"B": "Veri okuma hatası: tarih metinde vardır.", "C": "Veri okuma hatası: yer metinde vardır; 5-B daha çok dikmiştir.", "D": "Ters ilişki: 9, 6'dan büyüktür."}, beceri="metin + grafik", mantik="K9 D/Y", **V("G01")))
    S.append(Q("K", ["metin", "boşluk doldurma"], "metin", "Yerel gazetede şu haber çıktı:\n\"Dün sabah, Gül Sokak'ta yaşayan 10 yaşındaki Berk, okula giderken yolda bir cüzdan buldu. Berk, cüzdanı hemen en yakın karakola teslim etti. Cüzdanın sahibi, Berk'e teşekkür etmek için okuluna gitti.\"\n\nBir öğrenci haberin bilgilerini şöyle yazdı:\nKim? ①\nNe zaman? ②\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["① Berk · ② Dün sabah", "① Cüzdanın sahibi · ② Dün sabah", "① Berk · ② Okula giderken", "① Gül Sokak · ② Dün sabah"], "A",
      "Haberde \"Kim?\" sorusu olayı yapan kişiyi, \"Ne zaman?\" sorusu zamanı sorar.", "Cüzdanı bulan ve teslim eden Berk'tir; olay dün sabah olmuştur.", "① Berk, ② Dün sabah.",
      {"B": "Karıştırılan kavram: cüzdanın sahibi olayı yapan kişi değildir.", "C": "Yakın anlam tuzağı: \"okula giderken\" nasıl/ne sırada sorusunun cevabıdır; zamanı tam bildiren \"dün sabah\"tır.", "D": "Karıştırılan kavram: Gül Sokak bir yerdir."}, beceri="5N1K", mantik="K8 boşluk doldurma", baglam=True))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "\"Pazar günü Ayşe, parkta kaybolan kedisini sevinçle buldu.\"\n\n<b>Bu cümleye sorulan sorular ve cevapları aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
      ["Kim? Ayşe · Ne zaman? Pazar günü · Nerede? parkta · Nasıl? sevinçle", "Kim? Ayşe · Ne zaman? sevinçle · Nerede? parkta · Nasıl? Pazar günü", "Kim? kedisi · Ne zaman? Pazar günü · Nerede? parkta · Nasıl? sevinçle", "Kim? Ayşe · Ne zaman? Pazar günü · Nerede? sevinçle · Nasıl? parkta"], "A",
      "Her soru sözcüğü cümlenin ilgili bölümüyle cevaplanır.", "Ayşe (kim), Pazar günü (ne zaman), parkta (nerede), sevinçle (nasıl).", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: zaman ile durum karışmıştır.", "C": "Karıştırılan kavram: işi yapan kedi değil Ayşe'dir.", "D": "Karıştırılan kavram: yer ile durum karışmıştır."}, beceri="5N1K", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("Z", ["metin", "bağlam", "uzun şıklı"], "metin", "\"Selin o sabah her zamankinden geç kalktı, çünkü gece geç saate kadar kitap okumuştu. Aceleyle giyinirken kardeşi de banyoyu uzun süre meşgul etti. Selin durağa koşarak geldiğinde otobüs yeni kalkmıştı. Bir sonraki otobüsü beklemek zorunda kaldı.\"\n\n<b>Metne göre Selin'in otobüsü kaçırmasına yol açan olaylar aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
      ["Gece geç saate kadar kitap okuduğu için geç kalkması ve kardeşinin banyoyu uzun süre meşgul etmesi", "Otobüsün o gün durağa erken gelmesi ve şoförün onu beklememesi", "Durağın evinden çok uzakta olması ve yağmur yağması", "Çalar saatinin bozulması ve kahvaltıyı uzun tutması"], "A",
      "\"Neden?\" sorusunun cevabı metinde birden çok bilgi olarak verilebilir; hepsi birlikte bulunmalıdır.", "Selin gece geç saate kadar okuduğu için geç kalkmış, kardeşi de banyoyu meşgul etmiştir; bu yüzden durağa geç kalmıştır.", "Nedenler A'da birlikte verilmiştir.",
      {"B": "Doğru ama ilgisiz: metinde otobüsün erken geldiği söylenmez.", "C": "Doğru ama ilgisiz: uzaklık ve yağmur geçmez.", "D": "Doğru ama ilgisiz: saat ve kahvaltı geçmez."}, beceri="neden", mantik="Tip3c neden bulma", baglam=True))
    return SET, S


M_DUR = "Ocak ayının karlı bir sabahıydı. Elif ile Emre, saat yediyi kırk beş geçe durağa geldiler. Okula giden belediye otobüsü, karlı yolda yavaşça ilerleyerek durağa yaklaştı. Emre, \"Otobüs bugün beş dakika gecikti.\" dedi."
M_ITF = "Dün öğleden sonra Defne'nin kedisi Pamuk, bahçedeki çınar ağacının en yüksek dalına çıktı ve inemedi. Defne'nin ninesi, itfaiyeyi aradı. On dakika sonra gelen itfaiyeci, uzun bir merdivenle ağaca tırmanıp Pamuk'u kucağına aldı. Defne, itfaiyeciye teşekkür etmek için ona bir resim çizdi."
M_BAY = "Bayramın ilk sabahı Ali ile Zeynep, bayramlıklarını giyip köydeki ninelerini ziyarete gittiler. Nine, kapıyı açınca torunlarını görüp çok sevindi. Çocuklar ninelerinin elini öptü, bayramını kutladı. Nine de onlara bayram şekeri ikram etti."
M_HAR = "Bir salı günü, sosyal bilgiler dersinde öğretmen tahtaya büyük bir Türkiye haritası astı. Öğrencilere Türkiye'nin yedi coğrafi bölgesini anlatacağını söyledi. Önce yaşadıkları bölgeyi haritada gösterdi, sonra her öğrenciden doğduğu şehri bulmasını istedi."
M_SEN = "Her yıl eylül ayında köyümüzde bir hasat şenliği yapılır. Bu yıl da köy meydanında davul ve zurna çalındı, herkes halay çekti. Dedem, annem, babam, ablam Elif ve ben şenliğe birlikte katıldık. Şenliğin sonunda köylüler, ürettikleri ürünleri sergiledi."
M_AGA = "Okulumuzun bahçesinde 21 Mart'ta fidan dikimi yapıldı. Önce öğretmenimiz kürekle bir çukur kazdı. Sonra Emre fidanı çukura dik olarak yerleştirip tuttu. Öğretmenimiz çukuru toprakla doldurdu. En son Elif, sulama kabıyla fidanı suladı."
M_MUZ = "Perşembe günü 5-A sınıfı olarak şehrimizin arkeoloji müzesine gittik. Müze görevlisi bize, iki bin yıl önce mermerden yapılmış bir heykeli tanıttı. Heykelin ne zaman yapıldığını, hangi kazıda ve nasıl bulunduğunu anlattı. Can, görevlinin anlattıklarını defterine not aldı; çünkü öğretmenimiz geziyle ilgili bir yazı yazmamızı istemişti."
M_RAD = "Akşam saat sekizde dedem radyonun sesini açtı. O gece şehrimizin takımı önemli bir maç oynuyordu. Televizyon bozulduğu için maçı radyodan dinlemeye karar vermişti. Ben de dedemin yanına oturdum. Spiker \"Gol!\" diye bağırınca dedem sevinçle ayağa kalktı."


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "metin"], "resim", M_DUR + "\n\n<b>Metne göre olay hangi mevsimde ve günün hangi vaktinde geçmektedir?</b>",
      ["Kışın, sabah", "Kışın, akşam", "Sonbaharda, sabah", "İlkbaharda, öğlen"], "A",
      "Zaman bilgisi metindeki ay, mevsim ve saat ifadelerinden bulunur.", "\"Ocak ayının karlı bir sabahı\" ve \"saat yediyi kırk beş geçe\" denir.", "Olay kışın sabah geçer.",
      {"B": "Veri okuma hatası: olay sabahtır.", "C": "Karıştırılan kavram: ocak ayı kıştır.", "D": "Veri okuma hatası: mevsim ve vakit metinle uyuşmaz."}, beceri="ne zaman", mantik="K2 ne zaman", **V("V08")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", M_DUR + "\n\nMetinle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Elif ile Emre durağa saat yediyi kırk beş geçe gelmiştir.\n2. Otobüs o gün beş dakika erken gelmiştir.\n3. Çocuklar okula belediye otobüsüyle gitmektedir.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – Y – D", "D – D – D", "Y – Y – D", "D – Y – Y"], "A",
      "Metindeki saat, araç ve durum bilgileri dikkatle okunur.", "Durağa 7.45'te gelmişlerdir (D). Otobüs gecikmiştir, erken gelmemiştir (Y). Okula belediye otobüsüyle giderler (D).", "Doğru sıra D – Y – D'dir.",
      {"B": "Ters ilişki: otobüs gecikmiştir.", "C": "Veri okuma hatası: saat metinde aynen geçer.", "D": "Veri okuma hatası: araç belediye otobüsüdür."}, beceri="ayrıntı", mantik="K9 D/Y", **V("V08")))
    S.append(Q("K", ["görselli", "metin"], "resim", M_ITF + "\n\n<b>Metne göre ağaçta mahsur kalan kediyi kim kurtarmıştır?</b>",
      ["İtfaiyeci", "Defne", "Defne'nin ninesi", "Komşular"], "A",
      "\"Kim?\" sorusu, metinde eylemi yapan kişiyle cevaplanır.", "İtfaiyeci merdivenle ağaca tırmanıp Pamuk'u kucağına almıştır.", "Kediyi itfaiyeci kurtarmıştır.",
      {"B": "Karıştırılan kavram: Defne kedinin sahibidir.", "C": "Karıştırılan kavram: nine itfaiyeyi arayan kişidir.", "D": "Doğru ama ilgisiz: komşulardan söz edilmez."}, beceri="kim", mantik="K2 kim", **V("V09")))
    S.append(Q("Z", ["görselli", "metin", "hata bulma"], "resim", M_ITF + "\n\nDefne, okul gazetesi için olayı şöyle yazdı:\n(1) Dün öğleden sonra kedim Pamuk, çınar ağacının en yüksek dalına çıktı.\n(2) Ninem hemen itfaiyeyi aradı.\n(3) Yarım saat sonra gelen itfaiyeci, merdivenle ağaca tırmandı.\n(4) Teşekkür etmek için itfaiyeciye bir resim çizdim.\n\n<b>Defne'nin yazısındaki numaralı cümlelerden hangisi metinle çelişir?</b>",
      ["1", "2", "3", "4"], "C",
      "Bir olay aktarılırken zaman bilgileri değiştirilmemelidir.", "Metinde itfaiyeci \"on dakika sonra\" gelmiştir.", "Çelişen cümle 3'tür.",
      {"A": "Doğru görünen yanlış sanma: zaman ve yer metinle aynıdır.", "B": "Doğru görünen yanlış sanma: itfaiyeyi arayan ninedir.", "D": "Doğru görünen yanlış sanma: Defne resim çizmiştir."}, beceri="ne zaman", mantik="K10 hata bulma", sabit_sira=True, **V("V09")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", M_BAY + "\n\nMetni okuyan üç öğrenci şunları söyledi:\nSelin: \"Ali ile Zeynep, ninelerini bayramın ilk sabahı ziyaret etmiş.\"\nKerem: \"Çocuklar ninelerine bayram şekeri götürmüş.\"\nAda: \"Nine, çocuklara bayram şekeri ikram etmiş.\"\n\n<b>Hangi öğrencilerin söyledikleri metinle uyumludur?</b>",
      ["Selin ve Ada", "Yalnız Selin", "Selin ve Kerem", "Kerem ve Ada"], "A",
      "Metindeki \"kim, ne yaptı\" bilgileri kişiler karıştırılmadan aktarılmalıdır.", "Ziyaret bayramın ilk sabahıdır; şekeri ikram eden ninedir, çocuklar şeker götürmemiştir.", "Uyumlu sözler Selin'in ve Ada'nındır.",
      {"B": "Eksik adım: Ada'nın sözü de metinle uyumludur.", "C": "Karıştırılan kavram: şekeri ikram eden ninedir.", "D": "Karıştırılan kavram: Kerem'in sözü metinle çelişir."}, beceri="kim ne yaptı", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V10")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", M_BAY + "\n\nZeynep günlüğüne şunu yazdı:\n\"Bayramın ilk sabahı Ali ile birlikte ① ninemizi ziyaret ettik. Ninemizin ② öpüp bayramını kutladık.\"\n\n<b>① ve ② yerine metne göre sırasıyla hangileri gelmelidir?</b>",
      ["① köydeki · ② elini", "① şehirdeki · ② elini", "① köydeki · ② yanağını", "① komşumuz · ② elini"], "A",
      "Boşluklar metindeki bilgilerle birebir uyumlu doldurulur.", "Metinde \"köydeki ninelerini\" ve \"ninelerinin elini öptü\" denir.", "① köydeki, ② elini.",
      {"B": "Veri okuma hatası: nine köydedir.", "C": "Veri okuma hatası: metinde el öpülür.", "D": "Karıştırılan kavram: ziyaret edilen ninedir, komşu değildir."}, beceri="nerede + ne", mantik="K8 boşluk doldurma", **V("V10")))
    S.append(Q("O", ["görselli", "metin"], "resim", M_HAR + "\n\n<b>Metne göre olay hangi derste geçmektedir?</b>",
      ["Sosyal bilgiler", "Fen bilimleri", "Türkçe", "Matematik"], "A",
      "Metindeki yer ve durum bilgisi açıkça verilir.", "Metinde \"sosyal bilgiler dersinde\" denir.", "Olay sosyal bilgiler dersinde geçer.",
      {"B": "Doğru ama ilgisiz: metinde geçmez.", "C": "Doğru ama ilgisiz: metinde geçmez.", "D": "Doğru ama ilgisiz: metinde geçmez."}, beceri="nerede", mantik="K2 nerede", **V("V11")))
    S.append(Q("Z", ["görselli", "metin", "uzun şıklı"], "resim", M_HAR + "\n\n<b>Metne göre öğretmenin tahtaya harita asmasının amacı nedir?</b>",
      ["Öğrencilere Türkiye'nin yedi coğrafi bölgesini anlatmak", "Öğrencilere haritanın nasıl çizildiğini öğretmek", "Sınıf panosundaki boşluğu doldurmak", "Öğrencilerin yaz tatilinde gidecekleri şehirleri seçmek"], "A",
      "\"Niçin?\" sorusunun cevabı, metinde bir eylemin amacını bildiren bölümdür.", "Öğretmen haritayı astıktan sonra \"Türkiye'nin yedi coğrafi bölgesini anlatacağını\" söylemiştir.", "Amaç A'dadır.",
      {"B": "Doğru ama ilgisiz: metinde harita çizmekten söz edilmez.", "C": "Doğru ama ilgisiz: metinde pano geçmez.", "D": "Karıştırılan kavram: öğrenciler doğdukları şehri bulur, tatil şehri seçmez."}, beceri="niçin", mantik="Tip3c amaç bulma", **V("V11")))
    S.append(Q("O", ["görselli", "metin", "öncüllü"], "resim", M_SEN + "\n\nMetinle ilgili şu yargılar ileri sürülmüştür:\nI. Şenlik köy meydanında yapılmıştır.\nII. Şenlik her yıl eylül ayında yapılır.\nIII. Şenliğe anlatıcının ailesinden beş kişi katılmıştır.\n\n<b>Hangi yargılar metne göre doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "D",
      "Yargılar metinde açıkça söylenenlerle karşılaştırılır; sayma gerektiren bilgiler dikkatle sayılır.", "Şenlik köy meydanındadır (I); her yıl eylülde yapılır (II); dede, anne, baba, Elif ve anlatıcı beş kişidir (III).", "Üç yargı da doğrudur.",
      {"A": "Eksik adım: II ve III de metinde vardır.", "B": "Eksik adım: anlatıcı \"ben\" diye kendini de saymıştır.", "C": "Eksik adım: I de doğrudur."}, beceri="ayrıntı", mantik="K1 öncüllü", sabit_sira=True, **V("V12")))
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", M_SEN + "\n\n<b>Metne göre şenlikte aşağıdakilerden hangisi <u>yapılmamıştır</u>?</b>",
      ["Güreş yapılmıştır.", "Davul ve zurna çalınmıştır.", "Halay çekilmiştir.", "Ürünler sergilenmiştir."], "A",
      "Metinde yapılanlar tek tek bulunur; metinde olmayan eylem seçilir.", "Metinde davul-zurna, halay ve ürün sergisi vardır; güreş yoktur.", "Yapılmayan güreştir.",
      {"B": "Doğru görünen yanlış sanma: metinde vardır.", "C": "Doğru görünen yanlış sanma: metinde vardır.", "D": "Doğru görünen yanlış sanma: şenliğin sonunda yapılmıştır."}, beceri="ne", mantik="K3 olumsuz", **V("V12")))
    S.append(Q("K", ["görselli", "metin", "eşleştirme"], "resim", M_AGA + "\n\n<b>Metindeki kişiler ve fidan dikimindeki görevleri aşağıdakilerin hangisinde doğru eşleştirilmiştir?</b>",
      ["Öğretmen: çukur kazıp toprakla doldurdu · Emre: fidanı tuttu · Elif: fidanı suladı", "Öğretmen: fidanı suladı · Emre: çukur kazdı · Elif: fidanı tuttu", "Öğretmen: çukur kazıp toprakla doldurdu · Emre: fidanı suladı · Elif: fidanı tuttu", "Öğretmen: fidanı tuttu · Emre: çukur kazdı · Elif: fidanı suladı"], "A",
      "\"Kim ne yaptı?\" bilgisi metinden kişiler karıştırılmadan bulunur.", "Öğretmen çukuru kazar ve doldurur, Emre fidanı tutar, Elif sular.", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: görevlerin hepsi karışmıştır.", "C": "Karıştırılan kavram: Emre ile Elif'in görevleri yer değiştirmiştir.", "D": "Karıştırılan kavram: öğretmen ile Emre'nin görevleri yer değiştirmiştir."}, beceri="kim ne yaptı", mantik="K6 eşleştirme", **V("V13")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", M_AGA + "\n\n<b>Fidanı sulayan kişi ve kullandığı araç aşağıdakilerin hangisinde doğru verilmiştir?</b>",
      ["Kim: Elif · Ne ile: sulama kabı", "Kim: Emre · Ne ile: sulama kabı", "Kim: Elif · Ne ile: kürek", "Kim: öğretmen · Ne ile: hortum"], "A",
      "\"Kim?\" ve \"Ne ile?\" soruları metindeki ilgili cümleden birlikte cevaplanır.", "\"En son Elif, sulama kabıyla fidanı suladı.\"", "Elif, sulama kabıyla.",
      {"B": "Karıştırılan kavram: Emre fidanı tutmuştur.", "C": "Karıştırılan kavram: kürek çukur kazmak için kullanılmıştır.", "D": "Doğru ama ilgisiz: hortum geçmez."}, beceri="kim + ne ile", mantik="K5 çok sütunlu", **V("V13")))
    S.append(Q("Z", ["görselli", "metin", "sıralama"], "resim", M_AGA + "\n\nFidan dikiminin adımları karışık verilmiştir:\nI. Çukur toprakla dolduruldu.\nII. Fidan sulandı.\nIII. Kürekle çukur kazıldı.\nIV. Fidan çukura dik olarak yerleştirildi.\n\n<b>Metne göre adımların doğru sırası hangisidir?</b>",
      ["III – IV – I – II", "III – I – IV – II", "IV – III – I – II", "III – IV – II – I"], "A",
      "Sıralama metindeki \"önce, sonra, en son\" gibi sözcüklere göre yapılır.", "Önce çukur kazılır (III), sonra fidan yerleştirilir (IV), çukur doldurulur (I), en son fidan sulanır (II).", "Doğru sıra III – IV – I – II'dir.",
      {"B": "Ters ilişki: fidan yerleştirilmeden çukur doldurulmaz.", "C": "Ters ilişki: çukur kazılmadan fidan yerleştirilmez.", "D": "Ters ilişki: sulama en son yapılır."}, beceri="olay sırası", mantik="K7 sıralama", **V("V13")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", M_MUZ + "\n\n<b>Metne göre müze görevlisi heykelle ilgili aşağıdakilerden hangisini <u>anlatmamıştır</u>?</b>",
      ["Heykelin bugün kaç lira değerinde olduğunu", "Heykelin hangi kazıda bulunduğunu", "Heykelin nasıl bulunduğunu", "Heykelin ne zaman yapıldığını"], "A",
      "Metinde anlatılanlar bulunur; metinde geçmeyen bilgi seçilir.", "Görevli heykelin iki bin yıl önce yapıldığını, hangi kazıda ve nasıl bulunduğunu anlatmıştır; değerinden söz etmez.", "Anlatılmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: metinde vardır.", "C": "Doğru görünen yanlış sanma: metinde vardır.", "D": "Doğru görünen yanlış sanma: iki bin yıl önce yapıldığı söylenir."}, beceri="ne", mantik="K3 olumsuz", **V("V14")))
    S.append(Q("Z", ["görselli", "metin", "düzeltme"], "resim", M_MUZ + "\n\nCan'ın defterine aldığı not şöyledir:\n\"Salı günü sınıfça şehrimizin resim müzesine gittik. Görevli, iki bin yıl önce yapılmış mermer bir heykeli gösterdi.\"\n\n<b>Can'ın notunun metne uygun olması için hangi düzeltmeler yapılmalıdır?</b>",
      ["\"Salı\" yerine \"Perşembe\", \"resim müzesine\" yerine \"arkeoloji müzesine\" yazılmalıdır.", "Yalnızca \"Salı\" yerine \"Perşembe\" yazılmalıdır.", "\"mermer\" yerine \"tunç\", \"iki bin\" yerine \"bin\" yazılmalıdır.", "Yalnızca \"resim müzesine\" yerine \"arkeoloji müzesine\" yazılmalıdır."], "A",
      "Bir notun metne uygunluğu, zaman ve yer bilgilerinin tek tek denetlenmesiyle anlaşılır.", "Gezi perşembe günü, arkeoloji müzesine yapılmıştır; heykel bilgisi doğrudur.", "İki düzeltme gerekir.",
      {"B": "Eksik adım: yer bilgisi de yanlıştır.", "C": "Doğru görünen yanlış sanma: heykel bilgisi doğrudur.", "D": "Eksik adım: gün de yanlıştır."}, beceri="ne zaman + nerede", mantik="Tip3d düzeltme", **V("V14")))
    S.append(Q("K", ["görselli", "metin", "D/Y"], "resim", M_RAD + "\n\nMetinle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Dede maçı akşam saat sekizde dinlemeye başlamıştır.\n2. Maç şehrin takımının maçıdır.\n3. Spiker gol diye bağırınca dede üzülmüştür.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – D – Y", "D – Y – Y", "Y – D – D", "D – D – D"], "A",
      "Metindeki zaman, kişi ve duygu bilgileri tek tek denetlenir.", "Saat sekizde radyoyu açar (D); şehrin takımı oynamaktadır (D); dede sevinçle ayağa kalkar (Y).", "Doğru sıra D – D – Y'dir.",
      {"B": "Veri okuma hatası: maç şehrin takımının maçıdır.", "C": "Veri okuma hatası: saat metinde vardır; dede sevinmiştir.", "D": "Ters ilişki: dede sevinmiştir."}, beceri="ayrıntı", mantik="K9 D/Y", **V("V15")))
    S.append(Q("O", ["görselli", "metin"], "resim", M_RAD + "\n\n<b>Metne göre dede maçı neden radyodan dinlemiştir?</b>",
      ["Televizyon bozulduğu için", "Radyoyu televizyondan çok sevdiği için", "Maç televizyonda yayınlanmadığı için", "Torunu radyo dinlemek istediği için"], "A",
      "\"Neden?\" sorusunun cevabı, metinde \"…için\", \"…dığı için\" gibi neden bildiren bölümdedir.", "\"Televizyon bozulduğu için maçı radyodan dinlemeye karar vermişti.\"", "Neden, televizyonun bozulmasıdır.",
      {"B": "Doğru ama ilgisiz: metinde böyle bir tercih geçmez.", "C": "Doğru ama ilgisiz: yayın bilgisi verilmemiştir.", "D": "Karıştırılan kavram: torun yalnızca dedenin yanına oturmuştur."}, beceri="neden", mantik="Tip3c neden bulma", **V("V15")))
    S.append(Q("K", ["metin", "başlık"], "metin", "\"Mahallemizdeki eski çeşme yıllardır akmıyordu. Komşular bir araya gelip çeşmeyi onarmaya karar verdi. Kimi taş taşıdı, kimi boru getirdi. Bir hafta sonra çeşmeden yeniden pırıl pırıl su akmaya başladı.\"\n\n<b>Bu metne en uygun başlık hangisidir?</b>",
      ["Komşuların Onardığı Çeşme", "Su Nasıl Arıtılır?", "Mahallemizin Yeni Parkı", "Taşların Sırrı"], "A",
      "Başlık, metnin \"ne oldu?\" sorusunun cevabını özetlemelidir.", "Metinde komşuların birlikte eski çeşmeyi onarması anlatılır.", "En uygun başlık A'dır.",
      {"B": "Doğru ama ilgisiz: arıtma anlatılmaz.", "C": "Doğru ama ilgisiz: park geçmez.", "D": "Eksik adım: taş yalnızca bir ayrıntıdır."}, beceri="ana olay", mantik="Tip3b başlık bulma", baglam=False))
    S.append(Q("Z", ["metin", "belge", "karar", "uzun şıklı"], "belge", "Okul panosunda şu duyuru vardır:\n\"SATRANÇ KURSU · Kurs salı ve perşembe günleri saat 15.00'te kütüphanede yapılacaktır. Kursa yalnızca 5. sınıf öğrencileri katılabilir. Kayıtlar 10 Ekim cuma gününe kadar sınıf öğretmenlerine yapılacaktır.\"\n\n<b>Duyuruya göre aşağıdaki öğrencilerden hangisi kursa katılabilir?</b>",
      ["5-B'den Ada, 8 Ekim'de öğretmenine kaydını yaptırdı; salı ve perşembe öğleden sonraları okulda kalabiliyor.", "6-A'dan Kerem, 9 Ekim'de kaydını yaptırdı; salı günleri okulda kalabiliyor.", "5-C'den Burak, 12 Ekim'de kaydını yaptırmak istiyor.", "5-A'dan Selin, kaydını yaptırdı ama yalnızca pazartesi günleri okulda kalabiliyor."], "A",
      "Karar, duyurudaki bütün koşullar (sınıf, kayıt tarihi, gün ve saat) birlikte uygulanarak verilir.", "Kurs 5. sınıflar içindir, kayıt 10 Ekim'e kadardır, kurs salı ve perşembe günleridir.", "Koşulların hepsini karşılayan Ada'dır.",
      {"B": "Eksik adım: Kerem 6. sınıftadır.", "C": "Eksik adım: kayıt tarihi geçmiştir.", "D": "Eksik adım: kurs pazartesi yapılmaz."}, beceri="duyuru", mantik="Tip3k karar", baglam=True))
    S.append(Q("Z", ["metin", "bağlam"], "metin", "\"Kardeşim Kaan, geçen yaz köyde dedemle birlikte arıcılık yaptı. Sabahları erkenden kalkıp kovanların kapaklarını açıyorlardı. Dedem, arıların sinirlenmemesi için yavaş hareket etmek gerektiğini söylüyordu. Ağustos sonunda kovanlardan aldıkları balı kavanozlara doldurup komşulara dağıttılar.\"\n\n<b>Metne göre aşağıdakilerden hangisi doğrudur?</b>",
      ["Dede, arılar sinirlenmesin diye yavaş hareket etmek gerektiğini söylemiştir.", "Kaan, arıcılığı tek başına yapmıştır.", "Bal, haziran başında kovanlardan alınmıştır.", "Kaan ve dedesi balı pazarda satmıştır."], "A",
      "Yüzey anlamı sorularında seçenekler metindeki ilgili cümleyle tek tek karşılaştırılır.", "Metinde dede \"arıların sinirlenmemesi için yavaş hareket etmek gerektiğini\" söyler; Kaan dedesiyle çalışır; bal ağustos sonunda alınır ve komşulara dağıtılır.", "Doğru yargı A'dır.",
      {"B": "Veri okuma hatası: Kaan dedesiyle birlikte yapmıştır.", "C": "Veri okuma hatası: bal ağustos sonunda alınmıştır.", "D": "Karıştırılan kavram: bal satılmamış, dağıtılmıştır."}, beceri="ayrıntı", mantik="K2 ayrıntı", baglam=True))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["metin", "olumsuz"], "metin", "\"Geçen cumartesi Kuşadası'nda yapılan yüzme yarışmasında 11 yaşındaki Deniz, birinci oldu. Deniz, yarışmaya iki yıldır her sabah düzenli antrenman yaparak hazırlanmıştı.\"\n\n<b>Bu haberde aşağıdaki sorulardan hangisinin cevabı <u>yoktur</u>?</b>",
      ["Deniz'in antrenörü kimdir?", "Yarışma nerede yapılmıştır?", "Yarışma ne zaman yapılmıştır?", "Deniz yarışmaya nasıl hazırlanmıştır?"], "A",
      "Haberde 5N1K sorularından cevabı verilmeyen soru bulunur.", "Yer (Kuşadası), zaman (geçen cumartesi) ve hazırlanma biçimi (her sabah düzenli antrenman) vardır; antrenörden söz edilmez.", "Cevabı olmayan soru A'dır.",
      {"B": "Doğru görünen yanlış sanma: Kuşadası'dır.", "C": "Doğru görünen yanlış sanma: geçen cumartesidir.", "D": "Doğru görünen yanlış sanma: düzenli antrenmanla."}, beceri="5N1K", mantik="K3 olumsuz", baglam=False))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", M_ITF + "\n\nOkul gazetesi için haberin bilgileri tabloya yazılıyor:\nNe oldu? Kedi ağaçta mahsur kaldı.\nKim kurtardı? ①\nNasıl kurtardı? ②\n\n<b>① ve ② yerine metne göre sırasıyla hangileri gelmelidir?</b>",
      ["① İtfaiyeci · ② Uzun bir merdivenle ağaca tırmanıp", "① Defne'nin ninesi · ② İtfaiyeyi arayarak", "① İtfaiyeci · ② Kediyi yemekle aşağı çağırıp", "① Defne · ② Ağacı sallayıp"], "A",
      "\"Kim?\" ve \"Nasıl?\" soruları metinde eylemi yapan kişi ve eylemin yapılış biçimiyle cevaplanır.", "İtfaiyeci uzun bir merdivenle ağaca tırmanıp kediyi kucağına almıştır.", "① İtfaiyeci, ② uzun bir merdivenle ağaca tırmanıp.",
      {"B": "Karıştırılan kavram: nine yardım çağırmıştır, kurtarmamıştır.", "C": "Doğru ama ilgisiz: yemek geçmez.", "D": "Karıştırılan kavram: Defne kedinin sahibidir."}, beceri="kim + nasıl", mantik="K8 boşluk doldurma", **V("V09")))
    S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", M_FID + "\n\nMetin ve grafikle ilgili şu yargılar ileri sürülmüştür:\nI. Etkinlikte toplam 42 fidan dikilmiştir.\nII. Etkinliğe 5. sınıflardan başka sınıflar da katılmıştır.\nIII. En çok fidan diken sınıf, 5-D'nin iki katından fazla fidan dikmiştir.\n\n<b>Hangi yargılar doğrudur?</b>",
      ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
      "Metin ve grafik birlikte okunur; sayısal bilgiler hesaplanır.", "12 + 9 + 15 + 6 = 42 (I doğru). Metinde \"dört 5. sınıf katıldı\" denir (II yanlış). En çok fidanı 5-C (15) dikmiştir; 15, 6'nın iki katından (12) fazladır (III doğru).", "Doğru yargılar I ve III'tür.",
      {"A": "Eksik adım: III de doğrudur.", "B": "Veri okuma hatası: yalnız 5. sınıflar katılmıştır.", "D": "Veri okuma hatası: II yanlıştır."}, beceri="metin + grafik", mantik="K1 öncüllü", sabit_sira=True, **V("G01")))
    S.append(Q("K", ["görselli", "metin"], "resim", M_AGA + "\n\n<b>Metne göre fidan nereye dikilmiştir?</b>",
      ["Okulun bahçesine", "Köydeki tarlaya", "Parkın girişine", "Evin önüne"], "A",
      "\"Nerede?\" sorusu metindeki yer bilgisiyle cevaplanır.", "Metin \"Okulumuzun bahçesinde 21 Mart'ta fidan dikimi yapıldı\" diye başlar; resimde de okul binasının önündeki bahçe görülür.", "Fidan okulun bahçesine dikilmiştir.",
      {"B": "Doğru ama ilgisiz: tarla geçmez.", "C": "Doğru ama ilgisiz: park geçmez.", "D": "Doğru ama ilgisiz: ev geçmez."}, beceri="nerede", mantik="K2 nerede", **V("V13")))
    S.append(Q("O", ["metin", "sıralama"], "metin", "\"Zeynep, okul çıkışında kütüphaneye uğrayıp iki kitap aldı. Eve gelince önce ödevlerini bitirdi. Akşam yemeğinden sonra kitaplardan birini okumaya başladı. Yatmadan önce de okuduğu bölümü günlüğüne özetledi.\"\n\nOlaylar karışık verilmiştir:\nI. Kitap okumaya başladı.\nII. Ödevlerini bitirdi.\nIII. Okuduğu bölümü günlüğüne özetledi.\nIV. Kütüphaneden kitap aldı.\n\n<b>Metne göre doğru sıra hangisidir?</b>",
      ["IV – II – I – III", "IV – I – II – III", "II – IV – I – III", "IV – II – III – I"], "A",
      "Olay sırası metindeki zaman sözlerine (okul çıkışında, önce, akşam yemeğinden sonra, yatmadan önce) göre belirlenir.", "Kitap alınır (IV), ödev biter (II), okuma başlar (I), özet yazılır (III).", "Doğru sıra IV – II – I – III'tür.",
      {"B": "Ters ilişki: ödev okumadan öncedir.", "C": "Ters ilişki: kitap okul çıkışında alınmıştır.", "D": "Ters ilişki: özet, okumadan sonradır."}, beceri="olay sırası", mantik="K7 sıralama", baglam=True))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", M_RAD + "\n\n<b>Metne göre dede maçı ne zaman ve ne ile dinlemiştir?</b>",
      ["Ne zaman: akşam saat sekizde · Ne ile: radyo", "Ne zaman: öğlen saat birde · Ne ile: radyo", "Ne zaman: akşam saat sekizde · Ne ile: televizyon", "Ne zaman: sabah saat sekizde · Ne ile: telefon"], "A",
      "Zaman ve araç bilgileri metinde ayrı cümlelerde verilmiş olabilir; ikisi birlikte bulunur.", "\"Akşam saat sekizde dedem radyonun sesini açtı.\" Televizyon bozuktur.", "Akşam saat sekizde, radyoyla.",
      {"B": "Veri okuma hatası: zaman akşamdır.", "C": "Karıştırılan kavram: televizyon bozuktur.", "D": "Veri okuma hatası: zaman ve araç yanlıştır."}, beceri="ne zaman + ne ile", mantik="K5 çok sütunlu", **V("V15")))
    S.append(Q("Z", ["metin", "tablolu", "hata bulma"], "tablo", "\"Geçen salı Emre ile Can, okulun spor salonunda masa tenisi turnuvasına katıldı. Emre heyecanından ilk maçı kaybetti ama sonraki maçları sakin oynayarak kazandı. Turnuvanın sonunda Emre ikinci oldu.\"\n\nBir öğrenci metnin bilgilerini tabloya yazdı ancak bir satırda yanlış yaptı.\n\n<b>Hangi satırdaki bilgi metne uymaz?</b>",
      ["1", "2", "3", "4"], "C",
      "Tablodaki her bilgi metindeki ilgili cümleyle karşılaştırılır.", "Turnuva spor salonunda yapılmıştır; tabloda \"okul bahçesi\" yazılmıştır.", "Yanlış satır 3'tür.",
      {"A": "Doğru görünen yanlış sanma: Emre ile Can katılmıştır.", "B": "Doğru görünen yanlış sanma: geçen salıdır.", "D": "Doğru görünen yanlış sanma: Emre ikinci olmuştur."}, beceri="5N1K", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["No", "Soru", "Cevap"], "satirlar": [["1", "Kim?", "Emre ile Can"], ["2", "Ne zaman?", "Geçen salı"], ["3", "Nerede?", "Okul bahçesinde"], ["4", "Sonuç ne oldu?", "Emre ikinci oldu."]]}))
    S.append(Q("K", ["metin", "düzeltme"], "metin", "\"Defne, yaz tatilinde Antalya'daki teyzesinin yanına gitti. Teyzesiyle her sabah denize girdiler.\"\n\nAyşe bu metni arkadaşına şöyle anlattı: \"Defne yaz tatilinde İzmir'deki teyzesinin yanına gitmiş.\"\n\n<b>Ayşe'nin anlatımının metne uygun olması için nasıl düzeltilmelidir?</b>",
      ["\"İzmir'deki\" yerine \"Antalya'daki\" denmelidir.", "\"teyzesinin\" yerine \"halasının\" denmelidir.", "\"yaz tatilinde\" yerine \"kış tatilinde\" denmelidir.", "Anlatım metne uygundur."], "A",
      "Aktarılan bilgide \"nerede\" sorusunun cevabı değiştirilmemelidir.", "Metinde teyzenin Antalya'da olduğu söylenir.", "Düzeltme A'dır.",
      {"B": "Ters ilişki: metinde teyze geçer.", "C": "Ters ilişki: metinde yaz tatili geçer.", "D": "Doğru görünen yanlış sanma: şehir yanlıştır."}, beceri="nerede", mantik="Tip3d düzeltme", baglam=False))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", M_MAR + "\n\nMetni okuyan üç öğrenci şunları söyledi:\nSelin: \"Defne listeyi okuyup ürünleri seçmiş.\"\nKerem: \"Defne ve babası markete okul çıkışı gitmiş.\"\nAda: \"Alışveriş listesini babası yazmış.\"\n\n<b>Hangi öğrencilerin söyledikleri metinle uyumludur?</b>",
      ["Selin ve Kerem", "Yalnız Selin", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Kişilerin yaptıkları ve zaman bilgisi metinden karıştırılmadan aktarılmalıdır.", "Defne listeyi okuyup ürünleri seçmiştir; markete okul çıkışı gitmişlerdir; listeyi annesi yazmıştır.", "Uyumlu sözler Selin'in ve Kerem'indir.",
      {"B": "Eksik adım: Kerem'in sözü de metinle uyumludur.", "C": "Karıştırılan kavram: listeyi anne yazmıştır.", "D": "Karıştırılan kavram: Ada'nın sözü metinle çelişir."}, beceri="kim ne yaptı", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V05")))
    S.append(Q("Z", ["görselli", "metin", "karar", "uzun şıklı"], "resim", M_BAY + " Ali ile Zeynep, ninelerinden sonra aynı gün komşuları Hasan Dede'yi de ziyaret etmek istiyor. Hasan Dede'nin oğlu, babasının bayramın ilk günü öğleden sonra şehre gideceğini ve ikinci gün akşam döneceğini söyledi.\n\n<b>Metne göre Ali ile Zeynep, Hasan Dede'yi en uygun hangi zamanda ziyaret etmelidir?</b>",
      ["Bayramın ilk günü, ninelerinin yanından ayrıldıktan sonra öğleden önce", "Bayramın ilk günü akşam", "Bayramın ikinci günü öğleden önce", "Bayramın ikinci günü öğlen"], "A",
      "Karar, metindeki zaman bilgileri birlikte değerlendirilerek verilir.", "Çocuklar aynı gün ziyaret etmek istiyor; Hasan Dede ilk gün öğleden sonra şehre gidecek ve ikinci gün akşam dönecektir. Ziyaret ancak ilk gün öğleden önce yapılabilir.", "En uygun zaman A'dır.",
      {"B": "Eksik adım: Hasan Dede ilk gün öğleden sonra şehre gitmiştir.", "C": "Eksik adım: çocuklar aynı gün ziyaret etmek istiyor; ayrıca Hasan Dede ikinci gün şehirdedir.", "D": "Eksik adım: Hasan Dede ikinci gün akşama kadar şehirdedir."}, beceri="ne zaman + karar", mantik="Tip3k karar", **V("V10")))
    return SET, S


if __name__ == "__main__":
    sec = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
    for n, f in ((1, test01), (2, test02), (3, test03)):
        if n not in sec: continue
        SET, S = f(); dengele5(S)
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_O6", baslik_konu="Yüzey Anlam (5N1K)")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
