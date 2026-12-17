"""T.O.5.5 · Bilinmeyen sözcüğün anlamını bağlamdan tahmin edebilme · Test 01 (20) + Test 02 (20) + Test 03 (10).
Görselli sorularda kısa metin + bağlam görseli; sözcüğün anlamı metindeki ipuçlarından ve görselden çıkarılır. Kullanım: python3 o5_testler.py [1 2 3]"""
import sys, json, os, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.O.5.5", "Okuduğu metindeki bilinmeyen sözcüklerin anlamını bağlamdan yararlanarak tahmin edebilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · bilinmeyen sözcüğün anlamını tahmin"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.O.5.5/"
GK = "/mnt/project-files/gorseller/turkce/5/T.O.5.5/"
TARIF = {
 "V01": "Köy yolunda iki öküzün çektiği, sandık yüklü tahta kağnı; dede ve Ali.",
 "V02": "Parkta piknik masasında sarı semaver ve çay bardakları; nine ayakta, Elif oturuyor.",
 "V03": "Dere kenarında su değirmeni, tahta çark suda; değirmenci ve un çuvalları.",
 "V04": "Akşamüstü köyde çoban; çitle çevrili ağılın içinde koyunlar, iki koyun kapıya doğru geliyor.",
 "V05": "Harman yeri: buğday yığını, dede yabayla savuruyor, saplar havada; Zeynep çuvalın yanında.",
 "V06": "Odada nine kilim tezgâhında dokuyor; Defne yerdeki ip yumaklarına eğilmiş.",
 "V07": "Köy çeşmesi: Elif musluğun altındaki toprak testiyi dolduruyor; yanında nine ve bir testi daha.",
 "V08": "Taş fırın, fırına dayalı uzun saplı tahta kürek; fırıncı, tezgâhta ekmekler, Can.",
 "V09": "Köyde çatılı kuyu, kollu çıkrıktan sarkan kova; dede, Ali ve yerde testi.",
 "V10": "Köy evinin önünde ateşin üstünde kubbe biçimli sac; nine oturuyor, yerde üst üste yufkalar, Defne.",
 "V11": "Omzunda iki gözlü heybe olan dede yola çıkıyor; nine uğurluyor.",
 "V12": "Ormanda Emre yönü gösteriyor; elindeki pusula büyütme dairesinde; yanında Zeynep.",
 "V13": "Sahilde Can dürbünle bakıyor; uzaktaki küçük gemi büyütme dairesinde büyük ve konteynerli.",
 "V14": "Sınıfta bilgi yarışması: masada kum saati, öğretmen, Defne ve Ali.",
 "V15": "Odada dede masada kamış kalemle yazı yazıyor; Elif izliyor; duvarda çerçeve.",
 "G01": "Sütun grafik, 'Bilmediğiniz bir sözcükle karşılaşınca ilk ne yaparsınız?': sözlüğe bakarım 9, cümlenin gelişinden tahmin ederim 6, birine sorarım 5, görsele bakarım 4, hiçbir şey yapmam 2.",
 "G02": "Sütun grafik, 24 öğrencinin sözcük anlamı tahmininde doğru cevap sayısı: kağnı 20, semaver 15, ağıl 8, harman 11, sac 17.",
}

def _bar(ad, e, d, baslik, ylab, ymax, renk):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=renk, edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel(ylab); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False)
    plt.xticks(fontsize=10)
    fig.tight_layout(); fig.savefig(GK + f"T5_O5_{ad}.png", facecolor="white"); plt.close(fig)

def grafikler():
    _bar("G01", ["Sözlüğe\nbakarım", "Cümlenin\ngelişinden\ntahmin ederim", "Birine\nsorarım", "Görsele\nbakarım", "Hiçbir şey\nyapmam"], [9, 6, 5, 4, 2],
         "Bilmediğiniz bir sözcükle karşılaşınca ilk ne yaparsınız?", "Öğrenci sayısı", 11, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8", "#B0B5BA"])
    _bar("G02", ["kağnı", "semaver", "ağıl", "harman", "sac"], [20, 15, 8, 11, 17],
         "Sözcüğün anlamını doğru tahmin eden öğrenci sayısı", "Öğrenci sayısı", 24, ["#6BAA5A", "#4A7FC1", "#F29E4C", "#8A6BB8", "#D9644A"])
grafikler()

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.O.5.5", v, TARIF[v])
        if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.O.5.5", v, SET, etiket=False), "cizim": c}
    return SET, V

OL = {"kok_tipi": "olumlu"}
def u(s): return f"<u>{s}</u>"

M_KAG = f"Dedem, gençliğinde köyden kasabaya yükleri {u('kağnı')}yla taşıdıklarını anlatırdı. İki öküzün çektiği bu tahta arabanın tekerlekleri, toprak yolda gıcır gıcır öterdi. Ali, dedesinin anlattığı kağnıyı köyün girişinde görünce çok heyecanlandı."
M_SEM = f"Ninem ile Elif parkta piknik yapıyordu. Ninem masaya parlak, sarı bir {u('semaver')} koydu. Semaverin içindeki su kaynayınca tepesindeki demlikten bardaklara çay doldurdu. Elif, ilk kez gördüğü bu kabın nasıl çalıştığını merak etti."
M_DEG = f"Köydeki eski {u('değirmen')}e buğday öğütmeye gittik. Derenin suyu büyük tahta çarkı döndürüyor, çark da içerideki iki büyük taşı çeviriyordu. Değirmenci buğdayları taşların arasına döktü; biraz sonra çuvallar unla doldu."
M_AGL = f"Akşam olunca çoban, otlaktaki koyunları {u('ağıl')}a götürdü. Çitlerle çevrili bu yerde koyunlar geceyi kurtlardan korunarak geçirirdi. Son koyun da içeri girince çoban çitin kapısını kapattı."
M_HRM = f"Yaz sonunda köyde {u('harman')} zamanı gelir. Biçilen buğdaylar düz bir alana yığılır. Dedem yabayla buğdayları havaya savurur; rüzgâr hafif sapları uçurur, ağır taneler yere düşer. Zeynep de temizlenen taneleri çuvala doldurur."
M_TEZ = f"Ninem her kış odasındaki {u('tezgâh')}ın başına oturup kilim dokur. Tezgâha gerdiği iplerin arasından renkli yünleri geçirip sıkıştırır. Defne de yerdeki ip yumaklarından ninesinin istediği rengi seçer."
M_TES = f"Elif, köy çeşmesinden su almak için ninesinin verdiği {u('testi')}yi doldurdu. Topraktan yapılmış testideki su, sıcak yaz gününde bile serin kalıyordu."
M_KUR = f"Fırıncı, uzun saplı tahta {u('kürek')}le hamurları taş fırının içine sürdü. Ekmekler pişince aynı kürekle onları fırından çıkarıp tezgâha dizdi. Can, sıcak ekmeklerden birini aldı."
M_MAK = f"Dedem kuyudan su çekmek için {u('çıkrık')}ın kolunu çevirdi. Çıkrık döndükçe ip üzerine sarıldı ve dolu kova kolayca yukarı çıktı. Ali de yanında getirdiği testiyi kovadaki suyla doldurdu."
M_SAC = f"Ninem evin önünde ateş yaktı ve üstüne {u('sac')}ı yerleştirdi. Kubbe gibi kabarık olan bu ince demir levha ısınınca açtığı yufkaları üzerine serdi. Yufkalar birkaç saniyede pişti; Defne de pişen yufkaları üst üste dizdi."
M_HEY = f"Dedem yaylaya gitmeden önce {u('heybe')}sini hazırladı. İki gözlü bu çantanın bir gözüne ekmek ve peynir, öbür gözüne su matarasını koydu. Heybeyi omzuna atınca gözlerden biri önüne, biri arkasına sarktı. Ninem onu kapıda uğurladı."
M_PUS = f"Emre ile Zeynep ormanda yürüyüşe çıktı. Yolu şaşırdıklarında Emre cebinden {u('pusula')}yı çıkardı. İğnesi her zaman kuzeyi gösteren pusulaya bakarak kampın yönünü buldular."
M_DUR = f"Can, sahilde {u('dürbün')}üyle denize baktı. Uzaktaki gemi, çıplak gözle küçücük bir nokta gibi görünüyordu. Dürbünle bakınca geminin üzerindeki renkli konteynerleri bile seçebildi."
M_KUM = f"Sınıfta bilgi yarışması yapıyorduk. Öğretmenimiz soruyu okuduktan sonra masadaki {u('kum saati')}ni ters çevirdi. Üstteki kum alt bölmeye tamamen akana kadar cevabımızı söylememiz gerekiyordu."
M_HAT = f"Dedem bir {u('hattat')}tır. Kamış kalemini mürekkebe batırıp kâğıda harfleri özenle çizer. Elif, dedesinin bir harfi bazen dakikalarca yazdığını görür ve onun sabrına hayran kalır."
SOR = "Türkçe öğretmeni 5-A sınıfındaki öğrencilere \"Okurken bilmediğiniz bir sözcükle karşılaşınca ilk ne yaparsınız?\" diye sordu. Her öğrenci bir cevap seçti. Sonuçlar grafikte gösterilmiştir."
TAH = "Türkçe öğretmeni 24 öğrenciye köy hayatını anlatan bir metin okuttu. Ardından metindeki beş sözcüğün anlamını, sözlüğe bakmadan metinden tahmin etmelerini istedi. Her sözcüğün anlamını doğru tahmin eden öğrenci sayısı grafikte verilmiştir."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_KAG + "\n\n<b>Metne ve resme göre altı çizili \"kağnı\" sözcüğünün anlamı nedir?</b>",
      ["İki öküzün çektiği, tahta tekerlekli yük arabası", "Köylerde tarla süren küçük traktör", "Tekerlekli bir çocuk oyuncağı", "Sırtında yük taşıyan at"], "A",
      "Bilinmeyen bir sözcüğün anlamı, metinde o sözcüğü açıklayan sözlerden ve görselden tahmin edilir.", "Metinde kağnı için \"İki öküzün çektiği bu tahta araba\" denir; resimde de öküzlerin çektiği tahta araba görülür.", "Kağnı, öküzlerin çektiği tahta yük arabasıdır.",
      {"B": "Karıştırılan kavram: kağnıyı motor değil öküz çeker.", "C": "Doğru ama ilgisiz: kağnı oyuncak değil, yük taşır.", "D": "Veri okuma hatası: kağnı bir araba, çeken de öküzdür."}, beceri="sözcük anlamı", mantik="K2 bağlamdan anlam", **OL, **V("V01")))
    S.append(Q("O", ["görselli", "metin", "öncüllü"], "resim", M_KAG + "\n\nAli, \"kağnı\" sözcüğünü ilk kez duymuştur. Metindeki şu ifadelerden hangileri onun sözcüğün anlamını tahmin etmesine yardımcı olur?\nI. \"İki öküzün çektiği\"\nII. \"tahta arabanın tekerlekleri\"\nIII. \"köyün girişinde görünce\"\n\n<b>Hangileri ipucudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Sözcüğün ne olduğunu, neye benzediğini ya da ne işe yaradığını anlatan ifadeler anlamın ipucudur.", "I ve II kağnının ne olduğunu anlatır. III yalnızca kağnının nerede görüldüğünü söyler, anlamı açıklamaz.", "İpuçları I ve II'dir.",
      {"A": "Eksik adım: II de kağnının tahta bir araba olduğunu gösterir.", "C": "Karıştırılan kavram: III bir yer bilgisidir, anlam ipucu değildir.", "D": "Karıştırılan kavram: III anlamı açıklamaz."}, beceri="ipucu belirleme", mantik="K1 öncüllü", sabit_sira=True, **OL, **V("V01")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_SEM + "\n\n<b>Metne ve resme göre semaver ne işe yarar?</b>",
      ["Çay için suyu kaynatmaya", "Bahçedeki çiçekleri sulamaya", "Sütü soğuk saklamaya", "Yemek pişirmeye"], "A",
      "Bir nesnenin ne işe yaradığı, metinde onunla yapılan işten anlaşılır.", "\"Semaverin içindeki su kaynayınca tepesindeki demlikten bardaklara çay doldurdu.\"", "Semaver, çay için su kaynatılan kaptır.",
      {"B": "Doğru ama ilgisiz: metinde çiçek sulanmaz.", "C": "Ters ilişki: semaverde su ısıtılır, soğutulmaz.", "D": "Doğru ama ilgisiz: semaverde yemek pişirilmez."}, beceri="sözcük anlamı", mantik="K2 işlevden anlam", **OL, **V("V02")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", M_SEM + "\n\n<b>Metne göre semaverle ilgili aşağıdakilerden hangisi <u>bilinemez</u>?</b>",
      ["Kaç bardak çay alabildiği", "İçinde su kaynatıldığı", "Tepesinde demlik durduğu", "Parlak, sarı bir kap olduğu"], "A",
      "Sözcüğün anlamı için metindeki ipuçları kullanılır; metinde verilmeyen bir bilgi sözcük hakkında söylenemez.", "Metin semaverin parlak ve sarı olduğunu, içinde su kaynadığını, tepesinde demlik bulunduğunu söyler; kaç bardak çay aldığından söz etmez.", "Bilinemeyen A'dır.",
      {"B": "Doğru görünen yanlış sanma: suyun kaynadığı söylenir.", "C": "Doğru görünen yanlış sanma: \"tepesindeki demlik\" denir.", "D": "Doğru görünen yanlış sanma: \"parlak, sarı bir semaver\" denir."}, beceri="ipucu", mantik="K3 olumsuz", **V("V02")))
    S.append(Q("Z", ["görselli", "metin", "sıralama"], "resim", M_DEG + "\n\nElif, \"değirmen\" sözcüğünün anlamını metindeki işleyişten çıkarmak için olanları sıraladı:\nI. Çark, içerideki taşları çevirir.\nII. Buğday, taşların arasına dökülür.\nIII. Derenin suyu tahta çarkı döndürür.\nIV. Çuvallar unla dolar.\n\n<b>Metne göre doğru sıralama hangisidir?</b>",
      ["III – I – II – IV", "II – III – I – IV", "I – III – II – IV", "III – II – IV – I"], "A",
      "Bir sözcüğün anlamı, metinde anlatılan işleyiş adım adım izlenerek kavranabilir.", "Önce su çarkı döndürür (III), çark taşları çevirir (I), değirmenci buğdayı taşların arasına döker (II), sonunda çuvallar unla dolar (IV).", "Sıra III – I – II – IV'tür.",
      {"B": "Ters ilişki: taşlar buğday dökülmeden önce dönmektedir.", "C": "Ters ilişki: çarkı döndüren sudur; su önce gelir.", "D": "Eksik adım: çuvallar en son dolar."}, beceri="işleyişten anlam", mantik="K7 sıralama", **OL, **V("V03")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", M_DEG + "\n\n<b>Metne göre \"çark\" ve \"öğütmek\" sözcüklerinin anlamları aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Çark: suyun döndürdüğü büyük tekerlek · Öğütmek: taneyi ezip un hâline getirmek", "Çark: un konan büyük çuval · Öğütmek: taneyi ezip un hâline getirmek", "Çark: suyun döndürdüğü büyük tekerlek · Öğütmek: taneyi suyla yıkamak", "Çark: değirmenin kapısı · Öğütmek: buğdayı tarlaya ekmek"], "A",
      "Birden çok bilinmeyen sözcükte her sözcüğün ipucu metinde ayrı ayrı aranır.", "\"Derenin suyu büyük tahta çarkı döndürüyor\" ve buğdayın taşlar arasında una dönüştüğü anlatılır; resimde de suyun içinde dönen tekerlek görülür.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: çuval, unun konduğu kaptır; çark değildir.", "C": "Eksik adım: buğday yıkanmaz, una dönüştürülür.", "D": "Veri okuma hatası: iki anlam da metinle uyuşmaz."}, beceri="sözcük anlamı", mantik="K5 çok sütunlu", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "düzeltme"], "resim", M_AGL + "\n\nSelin, sözlük defterine \"ağıl\" sözcüğünün anlamını şöyle yazdı:\n\"Ağıl: Koyunların gündüz otladığı geniş çayır.\"\n\n<b>Selin'in yazdığı anlam metne göre nasıl düzeltilmelidir?</b>",
      ["\"gündüz otladığı geniş çayır\" yerine \"geceyi geçirdiği, çitle çevrili yer\" yazılmalıdır.", "\"Koyunların\" yerine \"İneklerin\" yazılmalıdır.", "\"geniş\" yerine \"küçük\" yazılmalıdır.", "Yazılan anlam metne uygundur."], "A",
      "Tahmin edilen anlam, metindeki ipuçlarıyla karşılaştırılarak doğrulanır.", "Metinde koyunların otlaktan ağıla götürüldüğü, ağılın çitlerle çevrili olduğu ve koyunların geceyi orada geçirdiği söylenir. Otlak ile ağıl ayrı yerlerdir.", "Düzeltme A'dadır.",
      {"B": "Ters ilişki: metinde koyunlar geçer.", "C": "Doğru ama ilgisiz: büyüklükten söz edilmez; asıl yanlış yerin işlevidir.", "D": "Karıştırılan kavram: Selin otlak ile ağılı karıştırmıştır."}, beceri="anlam doğrulama", mantik="Tip3d düzeltme", **V("V04")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_HRM + "\n\n<b>Metinde geçen \"savurmak\" sözcüğü hangi anlamda kullanılmıştır?</b>",
      ["Havaya atarak dağıtmak", "Toprağa gömmek", "Suyla yıkamak", "Çuvala doldurmak"], "A",
      "Sözcüğün anlamı, cümlede ardından gelen açıklamadan tahmin edilir.", "\"Buğdayları havaya savurur; rüzgâr hafif sapları uçurur\" denir; resimde de saplar havada uçuşmaktadır.", "Savurmak, havaya atarak dağıtmaktır.",
      {"B": "Doğru ama ilgisiz: metinde toprağa gömme yoktur.", "C": "Doğru ama ilgisiz: su kullanılmaz.", "D": "Karıştırılan kavram: çuvala dolduran Zeynep'tir, bu ayrı bir iştir."}, beceri="sözcük anlamı", mantik="K2 bağlamdan anlam", **V("V05")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", M_HRM + "\n\nMetni okuyan üç öğrenci \"harman\" sözcüğü için şunları söyledi:\nKerem: \"Harman, buğdayın biçildiği tarladır.\"\nAyşe: \"Harman, biçilmiş buğdayın tanesinin sapından ayrıldığı iştir.\"\nBurak: \"Metindeki 'ağır taneler yere düşer' sözü, işe yarayan kısmın tane olduğunu gösterir.\"\n\n<b>Hangi öğrencilerin söyledikleri metinle uyumludur?</b>",
      ["Yalnız Ayşe", "Ayşe ve Burak", "Kerem ve Burak", "Kerem ve Ayşe"], "B",
      "Tahmin edilen anlam, metindeki bütün ipuçlarıyla tutarlı olmalıdır.", "Buğday harmandan önce biçilmiştir; harmanda biçilen buğdayın tanesi sapından ayrılır. Temizlenen taneler çuvala doldurulur.", "Uyumlu sözler Ayşe'nin ve Burak'ındır.",
      {"A": "Eksik adım: Burak'ın sözü de metinle uyumludur.", "C": "Karıştırılan kavram: buğday harmana gelmeden önce biçilmiştir.", "D": "Karıştırılan kavram: Kerem tarla ile harmanı karıştırmıştır."}, beceri="anlam değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V05")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", M_TEZ + "\n\nMetindeki sözcükler ve anlamları eşleştirilecektir:\n1. tezgâh   2. dokumak   3. yumak\na) Sarılarak top hâline getirilmiş ip\nb) İpleri birbirinin arasından geçirerek kilim, kumaş yapmak\nc) Üzerinde dokuma yapılan çerçeveli araç\n\n<b>Doğru eşleştirme hangisidir?</b>",
      ["1-c, 2-b, 3-a", "1-a, 2-b, 3-c", "1-b, 2-c, 3-a", "1-c, 2-a, 3-b"], "A",
      "Her sözcüğün anlamı, metinde onunla birlikte anlatılan işten ve görselden çıkarılır.", "Ninem tezgâhın başına oturur ve ipleri ona gerer (c); iplerin arasından yün geçirerek kilim yapar (b); Defne yerdeki ip toplarından renk seçer (a).", "Doğru eşleştirme 1-c, 2-b, 3-a'dır.",
      {"B": "Karıştırılan kavram: tezgâh ile yumak yer değiştirmiştir.", "C": "Karıştırılan kavram: tezgâh bir iş değil, araçtır.", "D": "Karıştırılan kavram: dokumak ile yumak yer değiştirmiştir."}, beceri="sözcük anlamı", mantik="K6 eşleştirme", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", M_TES + "\n\n<b>Metne göre testideki suyun sıcak günde bile serin kalması neyle açıklanabilir?</b>",
      ["Testinin topraktan yapılmış olmasıyla", "Testinin içine buz konmasıyla", "Çeşme suyunun sıcak olmasıyla", "Testinin güneşte bekletilmesiyle"], "A",
      "Bir sözcüğü niteleyen sözler (\"topraktan yapılmış\") o sözcüğün anlamını ve özelliğini anlamaya yardım eder.", "Metinde \"Topraktan yapılmış testideki su, sıcak yaz gününde bile serin kalıyordu\" denir; serinliği testinin toprak olmasıyla birlikte anlatılır.", "Açıklama A'dadır.",
      {"B": "Doğru ama ilgisiz: metinde buz geçmez.", "C": "Ters ilişki: su serindir.", "D": "Ters ilişki: güneşte bekletmek suyu ısıtır."}, beceri="ipucundan çıkarım", mantik="Tip3c çıkarım", **OL, **V("V07")))
    S.append(Q("K", ["görselli", "metin", "D/Y"], "resim", M_TES + "\n\n\"Testi\" sözcüğüyle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Testi, su taşımakta kullanılan bir kaptır.\n2. Testi, metalden yapılmış bir kaptır.\n3. Testi, çeşmenin bir parçasıdır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – Y – Y", "D – D – Y", "Y – Y – D", "D – Y – D"], "A",
      "Tahmin edilen anlamla ilgili her yargı metindeki ipucuyla karşılaştırılır.", "Elif testiye çeşmeden su doldurur (1 D). Testi topraktan yapılmıştır (2 Y). Testiyi ninesi vermiştir; çeşmenin parçası değildir (3 Y).", "Doğru sıra D – Y – Y'dir.",
      {"B": "Veri okuma hatası: testi topraktandır.", "C": "Ters ilişki: 1 doğru, 3 yanlıştır.", "D": "Karıştırılan kavram: testi çeşmeden ayrı, taşınan bir kaptır."}, beceri="sözcük anlamı", mantik="K9 D/Y", **OL, **V("V07")))
    S.append(Q("O", ["grafikli", "metin"], "grafik", SOR + "\n\n<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
      ["Bilmediği sözcüğün anlamını cümlenin gelişinden tahmin eden öğrenci sayısı, birine soranlardan 1 fazladır.", "Öğrencilerin en çok yaptığı şey, sözcüğün anlamını birine sormaktır.", "Görsele bakan öğrenci sayısı, sözlüğe bakanların yarısından fazladır.", "Ankete toplam 30 öğrenci katılmıştır."], "A",
      "Grafik okunurken her sütunun değeri yargıdaki bilgiyle tek tek karşılaştırılır.", "Cümlenin gelişinden tahmin eden 6, birine soran 5 öğrencidir (6 − 5 = 1). En çok sözlüğe bakılır (9). Görsele bakan 4, sözlüğe bakanların yarısı 4,5'tir. Toplam 9 + 6 + 5 + 4 + 2 = 26'dır.", "Doğru yargı A'dır.",
      {"B": "Veri okuma hatası: en yüksek sütun sözlüktür.", "C": "İşlem hatası: 4, 4,5'ten azdır.", "D": "İşlem hatası: toplam 26'dır."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("Z", ["grafikli", "metin", "karar", "uzun şıklı"], "grafik", SOR + " Öğretmen, sözcüğün anlamını cümlenin gelişinden tahmin eden öğrenci sayısını artırmak istiyor.\n\n<b>Buna göre öğretmenin yapacağı en uygun etkinlik aşağıdakilerden hangisidir?</b>",
      ["Bilinmeyen sözcükler içeren kısa metinler verip anlamları çevredeki cümlelerden bulmalarını istemek", "Her öğrenciye bir cep sözlüğü dağıtıp sözcükleri hemen sözlükten bulmalarını söylemek", "Bilinmeyen sözcükleri tahtaya yazıp anlamlarını kendisi açıklamak", "Öğrencilerden bilmedikleri sözcükleri ailelerine sormalarını istemek"], "A",
      "Bir amaca uygun karar verilirken seçeneğin o amaca doğrudan hizmet edip etmediğine bakılır.", "Amaç, cümlenin gelişinden tahmin edenleri artırmaktır. Bunu yalnızca bağlamdan tahmin alıştırması sağlar; sözlük, öğretmenin anlatması ve aileye sormak tahmin becerisini geliştirmez.", "En uygun etkinlik A'dır.",
      {"B": "Karıştırılan kavram: grafikteki en çok seçilen yolu artırır, amacı karşılamaz.", "C": "Karıştırılan kavram: öğrenci tahmin etmez, hazır anlamı öğrenir.", "D": "Karıştırılan kavram: bu da \"birine sormak\" yoludur."}, beceri="karar", mantik="Tip3k karar", **V("G01")))
    S.append(Q("K", ["görselli", "metin", "sözlük"], "resim", M_KUR + "\n\nSözlükte \"kürek\" sözcüğü şöyle açıklanmıştır:\nkürek: 1. Toprak, kar gibi şeyleri kaldırıp atmaya yarayan uzun saplı araç. 2. Kayığı yürütmeye yarayan, ucu yassı uzun sopa. 3. Fırıncıların ekmekleri fırına sürüp çıkardığı uzun saplı, yassı tahta araç.\n\n<b>Metinde \"kürek\" sözcüğü sözlükteki hangi anlamıyla kullanılmıştır?</b>",
      ["1. anlamıyla", "2. anlamıyla", "3. anlamıyla", "Sözlükteki anlamların hiçbiriyle"], "C",
      "Birden çok anlamı olan sözcüğün metindeki anlamı, sözcüğün geçtiği cümlenin bağlamına göre belirlenir.", "Metinde fırıncı, uzun saplı tahta kürekle hamurları fırına sürüp ekmekleri çıkarır; resimde de fırına dayalı yassı uçlu kürek vardır.", "Sözcük 3. anlamıyla kullanılmıştır.",
      {"A": "Karıştırılan kavram: metinde toprak ya da kar kaldırılmaz.", "B": "Karıştırılan kavram: metinde kayık yoktur.", "D": "Doğru görünen yanlış sanma: 3. anlam metne uyar."}, beceri="çok anlamlılık", mantik="K11 sözlük maddesi", sabit_sira=True, **OL, **V("V08")))
    S.append(Q("O", ["görselli", "metin", "olumsuz", "uzun şıklı"], "resim", M_KUR + "\n\n<b>Aşağıdaki cümlelerin hangisinde \"kürek\" sözcüğü metindeki anlamıyla kullanılmamıştır?</b>",
      ["Balıkçı, kayığını iki kürekle kıyıya doğru yavaşça yürüttü.", "Fırıncı küreği fırına uzatıp pideleri tek tek dışarı çıkardı.", "Pişen simitler, uzun saplı tahta kürekle fırından alındı.", "Ustanın küreği, fırının en dibindeki ekmeklere kadar uzanıyordu."], "A",
      "Bir sözcüğün farklı cümlelerdeki anlamı, o cümledeki ipuçlarına (kayık, fırın vb.) göre belirlenir.", "B, C ve D'de kürek fırında ekmek, pide, simit sürüp çıkarmaya yarar. A'da ise \"kayığını yürüttü\" sözü, küreğin kayık küreği olduğunu gösterir.", "Farklı anlam A'dadır.",
      {"B": "Doğru görünen yanlış sanma: fırın küreğidir.", "C": "Doğru görünen yanlış sanma: fırın küreğidir.", "D": "Doğru görünen yanlış sanma: fırın küreğidir."}, beceri="çok anlamlılık", mantik="K3 olumsuz", kok_tipi="olumsuz", **V("V08")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_MAK + "\n\n<b>Metne ve resme göre \"çıkrık\" nedir?</b>",
      ["Kolu çevrildikçe dönen, ipi üzerine sararak kovayı yukarı çeken silindir", "Kuyunun ağzını kapatan kapak", "Suyu taşımaya yarayan kova", "Kuyunun çevresindeki taş duvar"], "A",
      "Bilinmeyen sözcüğün anlamı, metinde onun nasıl çalıştığını anlatan cümlelerden tahmin edilir.", "\"Çıkrığın kolunu çevirdi. Çıkrık döndükçe ip üzerine sarıldı ve dolu kova kolayca yukarı çıktı.\" Resimde de kuyunun çatısının altında kollu, ipin sarıldığı silindir görülür.", "Çıkrık, ipi sararak kovayı çeken silindirdir.",
      {"B": "Doğru ama ilgisiz: metinde kapak geçmez.", "C": "Karıştırılan kavram: kova, çıkrıkla çekilen kaptır.", "D": "Karıştırılan kavram: taş duvar kuyunun kenarıdır."}, beceri="sözcük anlamı", mantik="K2 işleyişten anlam", **OL, **V("V09")))
    S.append(Q("Z", ["görselli", "metin", "boşluk doldurma"], "resim", M_MAK + "\n\nAli, gördüklerini defterine şöyle yazdı:\n\"Dedem ① kolunu çevirdi. İp sarıldıkça dolu ② yukarı çıktı. Ben de getirdiğim ③ kovadaki suyla doldurdum.\"\n\n<b>①, ② ve ③ yerine sırasıyla hangileri gelmelidir?</b>",
      ["① çıkrığın · ② kova · ③ testiyi", "① kovanın · ② çıkrık · ③ testiyi", "① çıkrığın · ② testi · ③ kovayı", "① testinin · ② kova · ③ çıkrığı"], "A",
      "Boşluklar, her sözcüğün metindeki görevi ve anlamı düşünülerek doldurulur.", "Kolu çevrilen çıkrıktır, yukarı çıkan dolu kovadır, Ali'nin doldurduğu da getirdiği testidir.", "① çıkrığın, ② kova, ③ testiyi.",
      {"B": "Karıştırılan kavram: kolu çevrilen çıkrıktır; yukarı çıkan kovadır.", "C": "Karıştırılan kavram: kuyudan çıkan kovadır, testi değildir.", "D": "Karıştırılan kavram: testinin kolu çevrilmez."}, beceri="sözcük anlamı", mantik="K8 boşluk doldurma", **V("V09")))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "1. Kardeşim çok haylazdır; yerinde hiç durmaz, sürekli yaramazlık yapar.\n2. Dedem hastalanınca kasabadaki hekime gitti; hekim onu muayene edip ilaç yazdı.\n3. Pencereleri açınca oda ferahladı; içerisi aydınlık ve havadar oldu.\n\nCümlelerde geçen \"haylaz\", \"hekim\" ve \"ferah\" sözcüklerinin anlamları:\na) Doktor\nb) Havadar, aydınlık ve rahat\nc) Yaramaz, söz dinlemeyen\n\n<b>Doğru eşleştirme hangisidir?</b>",
      ["1-c, 2-a, 3-b", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"], "A",
      "Cümledeki açıklayıcı sözler, bilinmeyen sözcüğün anlamını verir.", "Haylaz \"sürekli yaramazlık yapar\" sözüyle, hekim \"muayene edip ilaç yazdı\" sözüyle, ferah da \"aydınlık ve havadar\" sözüyle açıklanmıştır.", "Doğru eşleştirme 1-c, 2-a, 3-b'dir.",
      {"B": "Karıştırılan kavram: haylaz ile hekim yer değiştirmiştir.", "C": "Karıştırılan kavram: hekim ile ferah yer değiştirmiştir.", "D": "Karıştırılan kavram: haylaz ile ferah yer değiştirmiştir."}, beceri="sözcük anlamı", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("Z", ["metin", "tablo", "hata bulma"], "tablo", "Elif, okuduğu kitaplarda karşılaştığı bilinmeyen sözcükleri ve cümlelerden tahmin ettiği anlamları tabloya yazdı.\n\n<b>Elif'in tablodaki hangi tahmini cümleye uygun değildir?</b>",
      ["1", "2", "3", "4"], "C",
      "Tahmin edilen anlam, sözcüğün geçtiği cümledeki ipuçlarıyla uyuşmalıdır.", "\"Telaşla evden çıktı\" cümlesinde otobüsü kaçırmamak için acele etme anlatılır; telaş \"sakinlik\" değil \"acele, heyecan\" demektir. Öbür tahminler cümlelerle uyumludur.", "Uygun olmayan tahmin 3'tür.",
      {"A": "Doğru görünen yanlış sanma: \"herkes bir işin ucundan tuttu\" el birliğini gösterir.", "B": "Doğru görünen yanlış sanma: \"dar\" ve \"yürüyerek\" sözleri tahmini destekler.", "D": "Doğru görünen yanlış sanma: develer ve yolculuk tahmini destekler."}, beceri="anlam doğrulama", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["No", "Sözcük", "Cümle", "Tahmin edilen anlam"], "satirlar": [
        ["1", "imece", "Köylüler imeceyle okulun çatısını onardı; herkes bir işin ucundan tuttu.", "El birliğiyle yapılan iş"],
        ["2", "patika", "Ormandaki dar patikadan yürüyerek şelaleye ulaştık.", "Yürünerek oluşmuş dar yol"],
        ["3", "telaş", "Otobüsü kaçırmamak için telaşla evden çıktı.", "Sakinlik, dinginlik"],
        ["4", "kervan", "Develerden oluşan kervan, çölde yavaşça ilerliyordu.", "Birlikte yolculuk eden hayvan ve insan topluluğu"]]}))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam", "uzun şıklı"], "resim", M_SAC + "\n\n<b>Metne ve resme göre altı çizili \"sac\" sözcüğünün anlamı nedir?</b>",
      ["Ateşin üstüne konan, yufka pişirilen kubbe biçimli ince demir levha", "Yufkayı açmaya yarayan ince, uzun tahta oklava", "Pişen yufkaların saklandığı hasır sepet", "Ateşi yakmak için kullanılan kuru odun parçası"], "A",
      "Bilinmeyen sözcüğün anlamı, metinde onu tanımlayan sözlerden ve görselden tahmin edilir.", "Metinde sac için \"Kubbe gibi kabarık olan bu ince demir levha\" denir; ateşin üstüne konur, yufka üzerinde pişer. Resimde de ateşin üstünde kubbe biçimli levha görülür.", "Sac, yufka pişirilen kubbe biçimli demir levhadır.",
      {"B": "Doğru ama ilgisiz: metinde oklava geçmez.", "C": "Karıştırılan kavram: yufkalar üst üste dizilir, sac sepet değildir.", "D": "Karıştırılan kavram: sac ateşin üstüne konur, yakılmaz."}, beceri="sözcük anlamı", mantik="K2 bağlamdan anlam", **OL, **V("V10")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", M_SAC + "\n\nDefne o günü günlüğüne şöyle yazdı:\n\"Ninem ateşin üstüne ① yerleştirdi. Açtığı ② ısınan sacın üzerine serdi. Ben de pişenleri üst üste ③.\"\n\n<b>①, ② ve ③ yerine sırasıyla hangileri gelmelidir?</b>",
      ["① sacı · ② yufkaları · ③ dizdim", "① yufkayı · ② sacları · ③ dizdim", "① sacı · ② yufkaları · ③ yaktım", "① odunu · ② yufkaları · ③ serdim"], "A",
      "Boşluklar, sözcüklerin metindeki anlamına ve görevine göre doldurulur.", "Ateşin üstüne sac konur; sacın üzerine yufkalar serilir; Defne pişen yufkaları üst üste dizer.", "① sacı, ② yufkaları, ③ dizdim.",
      {"B": "Karıştırılan kavram: ateşin üstüne sac konur, yufka sacın üstüne serilir.", "C": "Doğru ama ilgisiz: Defne yufkaları yakmaz, dizer.", "D": "Veri okuma hatası: ateşin üstüne konan sactır."}, beceri="sözcük anlamı", mantik="K8 boşluk doldurma", **V("V10")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", M_SAC + "\n\nDefne \"sac\" sözcüğünü ilk kez duymuştur. Metindeki şu bilgilerden hangileri sözcüğün anlamını tahmin etmesine yardım eder?\nI. Sacın ateşin üstüne yerleştirilmesi\nII. Sacın kubbe gibi kabarık, ince demir bir levha olması\nIII. Yufkaların sacın üzerinde pişmesi\nIV. Ninenin ateşi evin önünde yakması\n\n<b>Hangileri ipucudur?</b>",
      ["I ve II", "II ve III", "I, II ve III", "I, II, III ve IV"], "C",
      "Sözcüğün nerede kullanıldığını, neye benzediğini ve ne işe yaradığını anlatan bilgiler anlam ipucudur.", "I sacın kullanıldığı yeri, II biçimini ve neden yapıldığını, III işlevini anlatır. IV ise ateşin yerini söyler; sacın ne olduğu hakkında bilgi vermez.", "İpuçları I, II ve III'tür.",
      {"A": "Eksik adım: III, sacın işlevini gösterir.", "B": "Eksik adım: I de sacın nasıl kullanıldığını gösterir.", "D": "Karıştırılan kavram: IV yalnızca bir yer bilgisidir."}, beceri="ipucu belirleme", mantik="K1 öncüllü", sabit_sira=True, **OL, **V("V10")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_HEY + "\n\n<b>Metne ve resme göre \"heybe\" nedir?</b>",
      ["Omuza ya da hayvan sırtına atılan iki gözlü çanta", "Su taşımaya yarayan metal kap", "Yaylada kurulan küçük çadır", "Yolculukta giyilen kalın palto"], "A",
      "Bilinmeyen sözcüğün anlamı, metinde onu açıklayan sözlerden tahmin edilir.", "Metinde heybe için \"İki gözlü bu çanta\" denir; dede onu omzuna atar. Resimde de dedenin omzundan önüne ve arkasına sarkan iki bölmeli çanta görülür.", "Heybe, iki gözlü çantadır.",
      {"B": "Karıştırılan kavram: su matarası heybenin içine konan kaptır.", "C": "Doğru ama ilgisiz: metinde çadır geçmez.", "D": "Doğru ama ilgisiz: heybe giysi değildir."}, beceri="sözcük anlamı", mantik="K2 bağlamdan anlam", **OL, **V("V11")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", M_HEY + "\n\n\"Heybe\" sözcüğüyle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Heybenin iki gözü vardır.\n2. Heybe, sırtta taşınan tek gözlü bir çantadır.\n3. Dede heybeye yiyecek ve su koymuştur.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – Y – D", "D – D – D", "Y – Y – D", "D – Y – Y"], "A",
      "Tahmin edilen anlamla ilgili her yargı metindeki ipucuyla karşılaştırılır.", "Heybe iki gözlüdür (1 D, 2 Y). Bir gözüne ekmek ve peynir, öbürüne su matarası konmuştur (3 D).", "Doğru sıra D – Y – D'dir.",
      {"B": "Ters ilişki: heybe tek gözlü değildir.", "C": "Veri okuma hatası: 1. cümle metinde aynen geçer.", "D": "Veri okuma hatası: heybeye yiyecek ve su konmuştur."}, beceri="sözcük anlamı", mantik="K9 D/Y", **OL, **V("V11")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_PUS + "\n\n<b>Metne göre pusula ne işe yarar?</b>",
      ["Yön bulmaya", "Saati öğrenmeye", "Uzaktakini yakından görmeye", "Havanın sıcaklığını ölçmeye"], "A",
      "Bir aracın ne işe yaradığı, metinde onunla yapılan işten anlaşılır.", "İğnesi her zaman kuzeyi gösteren pusulaya bakarak kampın yönünü bulmuşlardır.", "Pusula yön bulmaya yarar.",
      {"B": "Karıştırılan kavram: zamanı saat gösterir.", "C": "Karıştırılan kavram: uzağı yakın gösteren dürbündür.", "D": "Karıştırılan kavram: sıcaklığı termometre ölçer."}, beceri="sözcük anlamı", mantik="K2 işlevden anlam", **OL, **V("V12")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", M_PUS + "\n\n<b>Metne göre Emre ile Zeynep'in pusulayla kampın yönünü bulabilmesi hangi bilgiye dayanır?</b>",
      ["Pusulanın iğnesinin her zaman kuzeyi göstermesine", "Güneşin her akşam batıda batmasına", "Ağaçların yosunlu yüzlerinin kuzeye bakmasına", "Emre'nin kampın yerini önceden bilmesine"], "A",
      "Bir aracın nasıl çalıştığını anlatan söz, o aracın adının anlamını da açıklar.", "Metinde \"İğnesi her zaman kuzeyi gösteren pusulaya bakarak kampın yönünü buldular.\" denir. Kuzey bilinince öbür yönler de bulunur.", "Dayanılan bilgi A'dır.",
      {"B": "Doğru ama ilgisiz: metinde güneşten söz edilmez.", "C": "Doğru ama ilgisiz: metinde yosun geçmez.", "D": "Ters ilişki: yolu şaşırmışlardır."}, beceri="ipucundan çıkarım", mantik="Tip3c çıkarım", **V("V12")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", M_DUR + "\n\n<b>Metne göre dürbünün işlevi ve Can'ın dürbünle görebildiği ayrıntı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["İşlevi: uzaktakini yakın ve büyük göstermek · Ayrıntı: geminin üzerindeki renkli konteynerler", "İşlevi: denizin derinliğini ölçmek · Ayrıntı: geminin üzerindeki renkli konteynerler", "İşlevi: uzaktakini yakın ve büyük göstermek · Ayrıntı: kumdaki küçük deniz kabukları", "İşlevi: fotoğraf çekmek · Ayrıntı: denizdeki küçük nokta"], "A",
      "Bir aracın işlevi, onunla bakmadan önceki ve sonraki durum karşılaştırılarak tahmin edilir.", "Gemi çıplak gözle küçük bir nokta gibidir; dürbünle bakınca üzerindeki konteynerler bile seçilir. Resimdeki büyütme dairesi de bunu gösterir.", "Doğru eşleşme A'dadır.",
      {"B": "Doğru ama ilgisiz: metinde derinlik ölçülmez.", "C": "Veri okuma hatası: Can dürbünle gemiye bakar.", "D": "Karıştırılan kavram: dürbün fotoğraf çekmez; nokta, çıplak gözle görülendir."}, beceri="sözcük anlamı", mantik="K5 çok sütunlu", **V("V13")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", M_DUR + "\n\nMetni okuyan üç öğrenci şunları söyledi:\nSelin: \"Dürbün, uzaktaki şeyleri büyüterek gösteren bir araçtır.\"\nKerem: \"Metindeki 'çıplak gözle' sözü, hiçbir araç kullanmadan bakmak demektir.\"\nAda: \"Can dürbünü geminin fotoğrafını çekmek için kullanmıştır.\"\n\n<b>Hangi öğrencilerin söyledikleri metinle uyumludur?</b>",
      ["Yalnız Selin", "Selin ve Kerem", "Kerem ve Ada", "Selin, Kerem ve Ada"], "B",
      "Bilinmeyen sözcük ve sözcük gruplarının anlamı, metindeki karşılaştırmalardan çıkarılır.", "Gemi çıplak gözle küçük, dürbünle ayrıntılı görünür: dürbün büyütür (Selin), çıplak göz araçsız bakmaktır (Kerem). Fotoğraf çekmekten söz edilmez (Ada).", "Uyumlu sözler Selin'in ve Kerem'indir.",
      {"A": "Eksik adım: Kerem'in açıklaması da metinle uyumludur.", "C": "Karıştırılan kavram: Ada'nın sözü metinde yoktur.", "D": "Karıştırılan kavram: Ada'nın sözü metinle uyuşmaz."}, beceri="anlam değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V13")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_KUM + "\n\n<b>Metne göre kum saati ne işe yarar?</b>",
      ["Kumun akmasıyla belli bir sürenin geçtiğini göstermeye", "Sınıftaki kum oyunlarında oyuncak olarak kullanılmaya", "Yarışmada soruları sıraya koymaya", "Günün hangi saat olduğunu göstermeye"], "A",
      "Bir aracın işlevi, metinde onunla ilgili anlatılan kuraldan çıkarılır.", "Öğretmen kum saatini çevirir; kum alt bölmeye akana kadar cevap verilmelidir. Yani kum saati süreyi ölçer.", "Kum saati süreyi gösterir.",
      {"B": "Doğru ama ilgisiz: metinde kum oyunu yoktur.", "C": "Doğru ama ilgisiz: soruları öğretmen okur.", "D": "Karıştırılan kavram: kum saati günün saatini göstermez, süre ölçer."}, beceri="sözcük anlamı", mantik="K2 işlevden anlam", **OL, **V("V14")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", M_KUM + "\n\n<b>Metne ve resme göre kum saatiyle ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
      ["Pille çalışır.", "İçinde kum vardır.", "Üst ve alt olmak üzere iki bölmesi vardır.", "Ters çevrilince kum akmaya başlar."], "A",
      "Metinde ve görselde ipucu bulunmayan bir özellik sözcüğün anlamına eklenmez.", "Metinde kumun üst bölmeden alt bölmeye aktığı ve saatin ters çevrildiği anlatılır; resimde de iki bölmeli cam görülür. Pilden söz edilmez.", "Söylenemeyen A'dır.",
      {"B": "Doğru görünen yanlış sanma: kum vardır.", "C": "Doğru görünen yanlış sanma: üst ve alt bölme vardır.", "D": "Doğru görünen yanlış sanma: ters çevrilince kum akar."}, beceri="ipucu", mantik="K3 olumsuz", **V("V14")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", M_HAT + "\n\nMetindeki sözcükler ve anlamları eşleştirilecektir:\n1. hattat   2. kamış kalem   3. sabır\na) Acele etmeden, bıkmadan bekleyebilme\nb) Güzel yazı sanatıyla uğraşan kişi\nc) Kamıştan yontularak yapılan yazı kalemi\n\n<b>Doğru eşleştirme hangisidir?</b>",
      ["1-b, 2-c, 3-a", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c", "1-a, 2-c, 3-b"], "A",
      "Sözcüklerin anlamı, metinde anlatılan iş ve davranışlardan çıkarılır.", "Dede kamış kalemiyle harfleri özenle çizen kişidir (1-b); kalem kamıştandır (2-c); bir harfi dakikalarca yazması sabrını gösterir (3-a).", "Doğru eşleştirme 1-b, 2-c, 3-a'dır.",
      {"B": "Karıştırılan kavram: hattat kişi, kamış kalem araçtır.", "C": "Karıştırılan kavram: kamış kalem ile sabır yer değiştirmiştir.", "D": "Karıştırılan kavram: hattat ile sabır yer değiştirmiştir."}, beceri="sözcük anlamı", mantik="K6 eşleştirme", **V("V15")))
    S.append(Q("Z", ["görselli", "metin", "düzeltme"], "resim", M_HAT + "\n\nElif sözlük defterine şunu yazdı: \"Hattat: Kitapları basıp satan kişi.\"\n\n<b>Elif'in yazdığı anlam metne göre nasıl düzeltilmelidir?</b>",
      ["\"Kitapları basıp satan\" yerine \"Kamış kalemle güzel yazı yazan\" yazılmalıdır.", "\"kişi\" yerine \"araç\" yazılmalıdır.", "\"basıp satan\" yerine \"okuyup anlatan\" yazılmalıdır.", "Yazılan anlam metne uygundur."], "A",
      "Tahmin edilen anlam, metindeki ipuçlarıyla karşılaştırılarak düzeltilir.", "Metinde dedenin kamış kalemini mürekkebe batırıp harfleri özenle çizdiği anlatılır; kitap basmak ya da satmaktan söz edilmez.", "Düzeltme A'dadır.",
      {"B": "Karıştırılan kavram: hattat bir kişidir; araç kamış kalemdir.", "C": "Doğru ama ilgisiz: metinde okuyup anlatmak geçmez.", "D": "Karıştırılan kavram: hattatlık kitap basmak değildir."}, beceri="anlam doğrulama", mantik="Tip3d düzeltme", **V("V15")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", TAH + "\n\n<b>Grafiğe göre anlamı en az öğrencinin doğru tahmin ettiği sözcük hangisidir?</b>",
      ["ağıl", "harman", "semaver", "kağnı"], "A",
      "Grafikte en kısa sütun, en az değeri gösterir.", "Doğru tahmin sayıları: kağnı 20, semaver 15, ağıl 8, harman 11, sac 17. En az değer 8'dir.", "En az doğru tahmin edilen sözcük \"ağıl\"dır.",
      {"B": "Veri okuma hatası: harman 11'dir, ağıldan fazladır.", "C": "Veri okuma hatası: semaver 15'tir.", "D": "Ters ilişki: kağnı en çok doğru tahmin edilen sözcüktür."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G02")))
    S.append(Q("Z", ["grafikli", "metin", "karar"], "grafik", TAH + " Öğretmen, anlamını doğru tahmin eden öğrenci sayısı sınıfın yarısından az olan sözcükleri derste yeniden işleyecektir.\n\n<b>Buna göre öğretmen hangi sözcükleri yeniden işleyecektir?</b>",
      ["Ağıl ve harman", "Yalnız ağıl", "Ağıl, harman ve semaver", "Semaver ve sac"], "A",
      "Karar verilirken önce ölçüt hesaplanır, sonra grafikteki değerler bu ölçütle karşılaştırılır.", "Sınıfın yarısı 24 ÷ 2 = 12'dir. 12'den az olanlar ağıl (8) ve harman (11)'dır.", "Yeniden işlenecek sözcükler ağıl ve harmandır.",
      {"B": "Eksik adım: harman (11) de 12'den azdır.", "C": "İşlem hatası: semaver (15) 12'den fazladır.", "D": "Ters ilişki: bunlar en çok doğru tahmin edilenler arasındadır."}, beceri="karar", mantik="Tip3k karar", **V("G02")))
    S.append(Q("Z", ["metin", "sözlük"], "metin", "Sözlükte \"ağıl\" sözcüğü şöyle açıklanmıştır:\nağıl: 1. Koyun, keçi gibi hayvanların geceyi geçirdiği, çevresi çitle çevrili yer. 2. Ayın ya da güneşin çevresinde bazen görülen ışık halkası.\n\n<b>Aşağıdaki cümlelerin hangisinde \"ağıl\" sözcüğü sözlükteki 2. anlamıyla kullanılmıştır?</b>",
      ["Dün gece dolunayın çevresinde parlak bir ağıl vardı.", "Çoban, kuzuları akşam olunca ağıla kapattı.", "Köylüler ağılın yıkılan çitlerini yeniden çaktı.", "Keçiler sabah erkenden ağıldan çıkarıldı."], "A",
      "Çok anlamlı bir sözcüğün hangi anlamda kullanıldığı, cümledeki öteki sözcüklerden anlaşılır.", "A'daki \"dolunayın çevresinde parlak\" sözü, ağılın ayın çevresindeki ışık halkası olduğunu gösterir. Öbür cümlelerde kuzu, çit, keçi sözcükleri hayvan barınağı anlamına işaret eder.", "2. anlam A'dadır.",
      {"B": "Karıştırılan kavram: kuzu ve çoban 1. anlamı gösterir.", "C": "Karıştırılan kavram: çit 1. anlamı gösterir.", "D": "Karıştırılan kavram: keçi 1. anlamı gösterir."}, beceri="çok anlamlılık", mantik="K11 sözlük maddesi", baglam=False))
    S.append(Q("K", ["metin", "tablo", "hata bulma"], "tablo", M_TEZ + "\n\nDefne, metindeki sözcüklerin anlamlarını tahmin edip tabloya yazdı.\n\n<b>Defne'nin hangi tahmini metne uygun değildir?</b>",
      ["1", "2", "3", "4"], "D",
      "Tahmin edilen her anlam, metindeki ipucuyla karşılaştırılır.", "Metinde kilim, tezgâhta renkli yünlerden dokunan bir örtüdür; duvara asılan resim değildir. Öbür tahminler metne uygundur.", "Uygun olmayan tahmin 4'tür.",
      {"A": "Doğru görünen yanlış sanma: ninem tezgâhın başına oturup dokur.", "B": "Doğru görünen yanlış sanma: iplerin arasından yün geçirilir.", "C": "Doğru görünen yanlış sanma: Defne yumaklardan renk seçer."}, beceri="anlam doğrulama", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["No", "Sözcük", "Tahmin ettiğim anlam"], "satirlar": [["1", "tezgâh", "Üzerinde dokuma yapılan çerçeveli araç"], ["2", "dokumak", "İpleri birbirinin arasından geçirerek örtü yapmak"], ["3", "yumak", "Sarılarak top hâline getirilmiş ip"], ["4", "kilim", "Duvara asılan yağlı boya resim"]]}))
    S.append(Q("O", ["metin", "sıralama"], "metin", "\"Sabah hafif bir esinti vardı; ağaçların yaprakları ancak kıpırdıyordu. Öğlene doğru rüzgâr çıktı, iplerdeki çamaşırlar uçuşmaya başladı. Akşam ise fırtına koptu; ağaçların dalları kırıldı, çatıdan kiremitler uçtu.\"\n\n<b>Metne göre \"esinti\", \"rüzgâr\" ve \"fırtına\" sözcüklerinin hafiften güçlüye doğru sıralanışı hangisidir?</b>",
      ["esinti – rüzgâr – fırtına", "rüzgâr – esinti – fırtına", "fırtına – rüzgâr – esinti", "esinti – fırtına – rüzgâr"], "A",
      "Yakın anlamlı sözcüklerin anlam derecesi, her birinin metinde yol açtığı sonuçlar karşılaştırılarak tahmin edilir.", "Esinti yaprakları yalnızca kıpırdatır, rüzgâr çamaşırları uçurur, fırtına dalları kırar ve kiremitleri uçurur.", "Sıra esinti – rüzgâr – fırtınadır.",
      {"B": "Ters ilişki: esinti rüzgârdan hafiftir.", "C": "Ters ilişki: sıra güçlüden hafife verilmiştir.", "D": "Ters ilişki: fırtına rüzgârdan güçlüdür."}, beceri="anlam derecesi", mantik="K7 sıralama", baglam=False))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "1. Dedem çok tutumludur; parasını boşa harcamaz, her ay biraz biriktirir.\n2. Köyün ortasındaki ulu çınarın gövdesini beş kişi el ele tutuşsa ancak sarabiliyor.\n3. Kardeşim misafirlerin önünde düşünce mahcup oldu; yanakları kızardı, başını öne eğdi.\n\nCümlelerde geçen \"tutumlu\", \"ulu\" ve \"mahcup\" sözcüklerinin anlamları:\na) Utanmış\nb) Çok büyük ve yaşlı\nc) Parasını ve eşyasını gereksiz yere harcamayan\n\n<b>Doğru eşleştirme hangisidir?</b>",
      ["1-c, 2-b, 3-a", "1-b, 2-c, 3-a", "1-c, 2-a, 3-b", "1-a, 2-b, 3-c"], "A",
      "Cümledeki açıklayıcı sözler, bilinmeyen sözcüğün anlamını verir.", "Tutumlu \"boşa harcamaz, biriktirir\", ulu \"gövdesini beş kişi ancak sarar\", mahcup \"yanakları kızardı, başını öne eğdi\" sözleriyle açıklanmıştır.", "Doğru eşleştirme 1-c, 2-b, 3-a'dır.",
      {"B": "Karıştırılan kavram: tutumlu ile ulu yer değiştirmiştir.", "C": "Karıştırılan kavram: ulu ile mahcup yer değiştirmiştir.", "D": "Karıştırılan kavram: tutumlu ile mahcup yer değiştirmiştir."}, beceri="sözcük anlamı", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("Z", ["metin", "olumsuz", "uzun şıklı"], "metin", "<b>Aşağıdaki cümlelerin hangisinde tırnak içindeki sözcüğün anlamını tahmin etmeye yardım eden bir ipucu <u>yoktur</u>?</b>",
      ["Dün akşam radyoda çok güzel bir \"kaside\" dinledik.", "Dedem çok \"cömert\"tir; kimseyi eli boş göndermez, elindekini herkesle paylaşır.", "Yol o kadar \"engebeli\"ydi ki araba inişli çıkışlı yolda durmadan sallandı.", "Kardeşim çok \"meraklı\"dır; her şeyi sorar, her şeyi öğrenmek ister."], "A",
      "Bağlamdan anlam tahmini için cümlede sözcüğü açıklayan, örnekleyen ya da sonucunu anlatan bir söz bulunmalıdır.", "B'de cömert \"elindekini paylaşır\", C'de engebeli \"inişli çıkışlı\", D'de meraklı \"her şeyi sorar\" sözleriyle açıklanır. A'da yalnızca kasidenin radyoda dinlenen güzel bir şey olduğu söylenir; ne olduğu anlaşılmaz.", "İpucu olmayan cümle A'dır.",
      {"B": "Doğru görünen yanlış sanma: \"elindekini paylaşır\" ipucudur.", "C": "Doğru görünen yanlış sanma: \"inişli çıkışlı\" ipucudur.", "D": "Doğru görünen yanlış sanma: \"her şeyi sorar\" ipucudur."}, beceri="ipucu", mantik="K3 olumsuz", baglam=False))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", M_KAG + "\n\n<b>Metinde kağnının tekerlekleri için kullanılan \"gıcır gıcır ötmek\" sözü ne anlatmaktadır?</b>",
      ["Tekerleklerin dönerken sürtünüp ince, keskin ses çıkarması", "Tekerleklerin yolda hiç ses çıkarmadan dönmesi", "Kağnıyı çeken öküzlerin böğürmesi", "Tekerleklerin çok hızlı dönmesi"], "A",
      "Ses bildiren sözcüklerin anlamı, sözün kullanıldığı durumdan tahmin edilir.", "Tahta tekerlekler toprak yolda dönerken sürtünür ve ses çıkarır; \"gıcır gıcır\" bu sesi anlatır.", "Anlatılan, tekerleklerin ince ve keskin ses çıkarmasıdır.",
      {"B": "Ters ilişki: \"öterdi\" ses çıktığını gösterir.", "C": "Karıştırılan kavram: söz tekerlekler için kullanılmıştır.", "D": "Doğru ama ilgisiz: hızdan söz edilmez."}, beceri="sözcük grubu anlamı", mantik="K2 bağlamdan anlam", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "öncüllü"], "resim", M_DEG + "\n\n\"Değirmen\" sözcüğüyle ilgili metne göre şu yargılar ileri sürülmüştür:\nI. Buğdayın una dönüştürüldüğü yerdir.\nII. Suyun gücüyle çalışabilir.\nIII. Ekmeğin pişirildiği yerdir.\n\n<b>Hangileri metinden çıkarılabilir?</b>",
      ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B",
      "Sözcük hakkındaki her yargı, metindeki ipuçlarına dayanmalıdır.", "Değirmende buğday öğütülür ve çuvallar unla dolar (I). Derenin suyu çarkı döndürür (II). Ekmek pişirmekten söz edilmez (III).", "Çıkarılabilenler I ve II'dir.",
      {"A": "Eksik adım: suyun çarkı döndürdüğü de söylenir.", "C": "Karıştırılan kavram: ekmek fırında pişer.", "D": "Karıştırılan kavram: III metinde yoktur."}, beceri="ipucundan çıkarım", mantik="K1 öncüllü", sabit_sira=True, **OL, **V("V03")))
    S.append(Q("O", ["grafikli", "metin", "D/Y"], "grafik", SOR + "\n\nGrafikle ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. En çok öğrenci, bilmediği sözcüğün anlamına sözlükten bakar.\n2. Sözcüğü cümlenin gelişinden tahmin eden öğrenci sayısı, görsele bakanlardan fazladır.\n3. Ankete 30 öğrenci katılmıştır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D – D – Y", "D – Y – Y", "Y – D – D", "D – D – D"], "A",
      "Grafikteki değerler her cümle için ayrı ayrı okunur ve gerekirse toplanır.", "Sözlük 9 ile en yüksektir (1 D). Cümleden tahmin 6, görsel 4'tür (2 D). Toplam 9 + 6 + 5 + 4 + 2 = 26'dır (3 Y).", "Doğru sıra D – D – Y'dir.",
      {"B": "Veri okuma hatası: 6, 4'ten fazladır.", "C": "Veri okuma hatası: en yüksek sütun sözlüktür; toplam 26'dır.", "D": "İşlem hatası: toplam 30 değildir."}, beceri="grafik okuma", mantik="K9 D/Y", **V("G01")))
    S.append(Q("Z", ["görselli", "metin", "tablo", "hata bulma"], "resim", M_HRM + "\n\nZeynep metindeki sözcükler için tahminlerini tabloya yazdı.\n\n<b>Zeynep'in hangi tahmini metne uygun değildir?</b>",
      ["1", "2", "3", "4"], "D",
      "Tahmin edilen her anlam, metindeki ipucuyla tek tek karşılaştırılır.", "Metinde rüzgâr hafif sapları uçurur, ağır taneler yere düşer ve çuvala doldurulur. Yani tane, buğdayın sapı değil, sapından ayrılan işe yarar kısmıdır.", "Uygun olmayan tahmin 4'tür.",
      {"A": "Doğru görünen yanlış sanma: harmanda tane saptan ayrılır.", "B": "Doğru görünen yanlış sanma: dede yabayla buğdayı savurur; resimde çatal uçlu araç görülür.", "C": "Doğru görünen yanlış sanma: savurmak, havaya atıp dağıtmaktır."}, beceri="anlam doğrulama", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["No", "Sözcük", "Tahmin ettiğim anlam"], "satirlar": [["1", "harman", "Biçilen buğdayın tanesinin sapından ayrıldığı iş"], ["2", "yaba", "Çatal uçlu, uzun saplı tarım aracı"], ["3", "savurmak", "Havaya atarak dağıtmak"], ["4", "tane", "Buğdayın uzun, kuru sapı"]]}, **V("V05")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", M_TES + "\n\nElif o günü şöyle anlattı:\n\"Ninemin verdiği ① çeşmeden doldurdum. Topraktan yapılan bu kaptaki su, sıcakta bile ② kaldı.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["① testiyi · ② serin", "① kovayı · ② serin", "① testiyi · ② sıcak", "① bardağı · ② soğuk"], "A",
      "Boşluklar, sözcüklerin metindeki anlamına uygun doldurulur.", "Elif ninesinin verdiği testiyi doldurur; testideki su sıcakta bile serin kalır.", "① testiyi, ② serin.",
      {"B": "Doğru ama ilgisiz: metinde kova geçmez.", "C": "Ters ilişki: su serin kalır.", "D": "Veri okuma hatası: doldurulan kap testidir."}, beceri="sözcük anlamı", mantik="K8 boşluk doldurma", **V("V07")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", M_MAK + "\n\n<b>Metne ve resme göre çıkrığın işlevi ve resimdeki yeri aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["İşlevi: ipi sararak dolu kovayı yukarı çekmek · Yeri: kuyunun üstündeki çatının altında", "İşlevi: kuyudaki suyu soğutmak · Yeri: kuyunun dibinde", "İşlevi: ipi sararak dolu kovayı yukarı çekmek · Yeri: Ali'nin yanında", "İşlevi: suyu temizlemek · Yeri: kuyunun üstündeki çatının altında"], "A",
      "Bir aracın işlevi metinden, yeri görselden bulunur; ikisi birlikte değerlendirilir.", "\"Çıkrık döndükçe ip üzerine sarıldı ve dolu kova kolayca yukarı çıktı.\" Resimde ipin sarıldığı kollu silindir, kuyunun çatısının altındadır.", "Doğru eşleşme A'dadır.",
      {"B": "Doğru ama ilgisiz: su soğutulmaz; çıkrık dipte değildir.", "C": "Veri okuma hatası: Ali'nin yanında testi vardır, çıkrık değil.", "D": "Doğru ama ilgisiz: suyu temizlemekten söz edilmez."}, beceri="sözcük anlamı", mantik="K5 çok sütunlu", **V("V09")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", M_PUS + "\n\nMetni okuyan üç öğrenci \"pusula\" sözcüğü için şunları söyledi:\nSelin: \"Pusula, harita gibi yolları ve kampın yerini gösterir.\"\nKerem: \"Pusula yön bulmaya yarayan bir araçtır.\"\nAda: \"Pusulanın iğnesi hep kuzeyi gösterdiği için öbür yönler de bulunabilir.\"\n\n<b>Hangi öğrencilerin söyledikleri metinle uyumludur?</b>",
      ["Yalnız Kerem", "Kerem ve Ada", "Selin ve Ada", "Selin, Kerem ve Ada"], "B",
      "Tahmin edilen anlam, metindeki ipucunu aşmamalıdır.", "Pusula yalnızca kuzeyi gösterir; kampın yönü buradan çıkarılır (Kerem, Ada). Pusula yolları ya da kampın yerini göstermez (Selin).", "Uyumlu sözler Kerem'in ve Ada'nındır.",
      {"A": "Eksik adım: Ada'nın sözü de metinle uyumludur.", "C": "Karıştırılan kavram: pusula harita değildir.", "D": "Karıştırılan kavram: Selin'in sözü metni aşar."}, beceri="anlam değerlendirme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V12")))
    S.append(Q("O", ["görselli", "metin", "olumsuz", "uzun şıklı"], "resim", M_KUM + "\n\n<b>Aşağıdakilerin hangisinde kum saati, metindeki işlevine uygun olarak <u>kullanılmamıştır</u>?</b>",
      ["Dedem, kum saatine bakarak bugünün ayın kaçı olduğunu öğrendi.", "Öğretmenimiz her soruya, kum saatindeki kum bitene kadar süre verdi.", "Dişlerimi, kum saatindeki kum alt bölmeye akana kadar fırçalıyorum.", "Oyunda her oyuncu, kum saati akarken hamlesini yapmak zorundaydı."], "A",
      "Bir aracın işlevi kavrandığında, o işleve uymayan kullanım ayırt edilebilir.", "Kum saati belli bir sürenin geçtiğini gösterir. B, C ve D'de süre ölçülür; A'da ise tarih öğrenilmeye çalışılır. Kum saati tarih göstermez.", "Uygun olmayan kullanım A'dadır.",
      {"B": "Doğru görünen yanlış sanma: süre ölçülmektedir.", "C": "Doğru görünen yanlış sanma: fırçalama süresi ölçülmektedir.", "D": "Doğru görünen yanlış sanma: hamle süresi ölçülmektedir."}, beceri="işlev", mantik="K3 olumsuz", **V("V14")))
    S.append(Q("K", ["metin", "eşleştirme"], "metin", "1. Evimiz okulun bitişiğindedir; iki bina arasında hiç boşluk yoktur.\n2. Maçtan sonra yorgun argın eve döndük; yatağa girer girmez uyuyakaldım.\n3. Kardeşim ödevini çarçabuk bitirdi; on dakika bile sürmedi.\n\nCümlelerdeki \"bitişik\", \"yorgun argın\" ve \"çarçabuk\" sözlerinin anlamları:\na) Çok hızlı\nb) Hemen yanında, ona yapışık\nc) Çok yorgun\n\n<b>Doğru eşleştirme hangisidir?</b>",
      ["1-b, 2-c, 3-a", "1-a, 2-c, 3-b", "1-b, 2-a, 3-c", "1-c, 2-b, 3-a"], "A",
      "Cümledeki açıklayıcı sözler, bilinmeyen sözcük ve sözcük gruplarının anlamını verir.", "Bitişik \"arada hiç boşluk yoktur\", yorgun argın \"yatağa girer girmez uyuyakaldım\", çarçabuk \"on dakika bile sürmedi\" sözleriyle açıklanmıştır.", "Doğru eşleştirme 1-b, 2-c, 3-a'dır.",
      {"B": "Karıştırılan kavram: bitişik ile çarçabuk yer değiştirmiştir.", "C": "Karıştırılan kavram: yorgun argın ile çarçabuk yer değiştirmiştir.", "D": "Karıştırılan kavram: bitişik ile yorgun argın yer değiştirmiştir."}, beceri="sözcük anlamı", mantik="K6 eşleştirme", baglam=False))
    S.append(Q("Z", ["metin", "sıralama"], "metin", "Bir öğrenci, okurken bilmediği bir sözcüğün anlamını bulmak için şu adımları uyguladı:\nI. Sözcüğün geçtiği cümleyi ve çevresindeki cümleleri yeniden okudu.\nII. Tahmininin doğru olup olmadığını sözlükten kontrol etti.\nIII. Okurken anlamını bilmediği sözcüğü fark edip işaretledi.\nIV. Cümlelerdeki ipuçlarına dayanarak sözcüğün anlamını tahmin etti.\n\n<b>Bu adımların doğru sıralanışı hangisidir?</b>",
      ["III – I – IV – II", "I – III – IV – II", "III – IV – I – II", "III – I – II – IV"], "A",
      "Bağlamdan anlam tahmininde önce sözcük fark edilir, sonra ipuçları aranır, tahmin yapılır ve tahmin en son doğrulanır.", "Sözcük fark edilmeden aranamaz (III); ipuçları çevredeki cümlelerde aranır (I); ipuçlarına göre tahmin yapılır (IV); tahmin sözlükten kontrol edilir (II).", "Sıra III – I – IV – II'dir.",
      {"B": "Ters ilişki: sözcük fark edilmeden cümleler ona göre okunamaz.", "C": "Eksik adım: tahmin, ipuçları okunduktan sonra yapılır.", "D": "Ters ilişki: kontrol tahminden sonra yapılır."}, beceri="strateji", mantik="K7 sıralama", baglam=False))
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
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_O5", baslik_konu="Sözcük Anlamını Tahmin")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
