"""T.O.5.2 · Akıcı okuyabilme · Test 01 (20) + Test 02 (20) + Test 03 (10).
Dar kazanım: duruş ve ortam, tonlama, vurgu, duraklama, okuma hataları, hız ve hata takibi (grafik), tekrarlı okuma, kendini kaydetme, rol okuma, geri bildirim. Kullanım: python3 o2_testler.py [1 2 3]"""
import sys, json, os, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.O.5.2", "Akıcı okuyabilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · akıcı okuma"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.O.5.2/"
ETIKETLI = {"V01", "V02", "V03"}
GRAF = {"V09", "V10", "V11"}
TARIF = {
 "V01": "İki resim: 1 Can sandalyede dik oturmuş, kitap masada uygun uzaklıkta; 2 Can masaya eğilmiş, yüzü kitaba çok yakın.",
 "V02": "İki resim: 1 aydınlık odada lambalı masada okuyan Elif; 2 karanlık odada televizyon açıkken okuyan Elif.",
 "V03": "Üç resim: Zeynep aynı cümleyi okuyor; 1 sonda yükselen ses oku, 2 inişli çıkışlı sıçrayan ses oku, 3 sonda alçalan ses oku.",
 "V04": "Kitap sayfası; okuma izini gösteren kesikli ok 3. satırın sonundan 5. satıra geçiyor, 4. satır soluk.",
 "V05": "Kitap sayfası; satırların üstünde mavi tek çizgiler (4 yer) ve kırmızı çift çizgiler (4 yer); ilk satırda bir mavi, bir kırmızı işaret.",
 "V06": "Elif masada kitabını sesli okuyup tablete kaydediyor (ekranda ses dalgası); masada defter; ok, sonraki adımı gösteren kulaklık resmine gidiyor.",
 "V07": "Okul sahnesinde Ali, Defne ve Emre ellerinde metin kâğıtlarıyla okuyor; önde seyirciler.",
 "V08": "Salonda Ali küçük masadaki kitaptan dedesine okuyor; duvarda geri bildirim kartı: yeşil tik ve sarı ünlem.",
 "V09": "Çizgi grafik, Ali'nin dakikadaki sözcük sayısı: 1. hafta 70, 2. hafta 78, 3. hafta 86, 4. hafta 74, 5. hafta 92, 6. hafta 100.",
 "V10": "Gruplanmış sütun grafik, okuma hatası sayısı: Ali 9, 7, 6, 3; Zeynep 5, 5, 4, 4 (1-4. hafta).",
 "V11": "Gruplanmış sütun grafik, aynı metni okuma süresi (saniye): Can 120, 100, 85; Defne 95, 90, 88; Emre 140, 110, 90 (1., 2., 3. okuma).",
 "V12": "Yukarıdan aşağı Can, Elif ve Ali; her birinin yanında beş sözcüklük cümle şeridi; şeritlerde sözcükler yazılı (Kaan / bugün / kütüphaneden / kitap / aldı.); vurgulanan sözcük kırmızı: Can'da \"Kaan\", Elif'te \"kütüphaneden\", Ali'de \"aldı\".",
}

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.O.5.2", v, TARIF[v])
        if v in GRAF: c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.O.5.2", v, SET, etiket=(v in ETIKETLI)), "cizim": c}
    return SET, V

D01 = "Can iki farklı akşam kitap okurken resimlerdeki gibi durdu."
D02 = "Elif iki farklı akşam kitap okurken resimlerdeki ortamlarda bulundu."
D03 = "Zeynep, \"Yarın pikniğe gidiyoruz\" sözünü üç kez okudu. Her seferinde cümlenin sonuna farklı bir noktalama işareti koyuldu. Resimlerdeki oklar Zeynep'in sesinin nasıl değiştiğini göstermektedir."
D04 = "Öğretmen, Emre sesli okurken gözünün satırlarda izlediği yolu resimdeki gibi çizdi. Okuma izi kesikli okla gösterilmiştir."
D05 = "Öğretmen bir metnin üstüne okurken durulacak yerleri işaretledi. Mavi tek çizgi kısa duraklamayı, kırmızı çift çizgi uzun duraklamayı göstermektedir."
D06 = "Elif, okuma ödevini önce sesli okuyup tabletine kaydetti. Sonra kulaklığını takıp kaydını dinledi ve takıldığı yerleri defterine yazdı. Ertesi gün metni yeniden okudu."
D07 = "Ali, Defne ve Emre okul gösterisinde bir oyunun konuşmalarını okuyor. Her öğrenci yalnızca kendi canlandırdığı kişinin sözlerini, o kişinin duygusuna uygun bir sesle okuyor."
D08 = "Ali bir hikâyeyi dedesine sesli okudu. Dedesi ona şunları söyledi; duvardaki kartta bu sözler işaretlerle gösterilmiştir: \"Yeşil işaret: Sesin gür ve anlaşılırdı. Sarı ünlem: Virgüllerde hiç durmadan okudun.\""
G09 = "Ali'nin altı hafta boyunca bir dakikada okuduğu sözcük sayısı grafikte gösterilmiştir."
G10 = "Ali ile Zeynep'in dört hafta boyunca sesli okurken yaptıkları hata sayıları grafikte gösterilmiştir."
G11 = "Can, Defne ve Emre aynı metni art arda üç kez okudu. Her okumanın kaç saniye sürdüğü grafikte gösterilmiştir."
D12 = "Can, Elif ve Ali \"Kaan bugün kütüphaneden kitap aldı\" cümlesini okudu. Resimde yukarıdan aşağı sırasıyla Can, Elif ve Ali görülmektedir. Her öğrencinin vurguladığı sözcük, şeritte kırmızı ve kalın yazılmıştır."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D01 + "\n\n<b>Hangi resimde Can doğru okuma duruşundadır? Bunun nedeni nedir?</b>",
      ["1. resim; sırtı dik, kitap gözünden uygun uzaklıktadır.", "2. resim; kitaba yakından bakmak sözcükleri daha iyi gösterir.", "1. resim; masası 2. resimdekinden daha geniştir.", "2. resim; ayakta okumak uykusunu kaçırır."], "A",
      "Akıcı okumak için sırt dik tutulur, kitap gözden yaklaşık 30-40 cm uzakta olur.", "1. resimde Can sandalyede dik oturmuş, kitap önünde uygun uzaklıktadır. 2. resimde masaya eğilmiş, yüzünü kitaba çok yaklaştırmıştır.", "Doğru duruş 1. resimdedir.",
      {"B": "Ters ilişki: kitaba çok yaklaşmak gözü yorar.", "C": "Veri okuma hatası: iki resimdeki masa aynıdır.", "D": "Doğru ama ilgisiz: 2. resimde Can kambur duruşla okumaktadır."}, beceri="okuma duruşu", mantik="K2 duruş belirleme", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D02 + "\n\n<b>2. resimdeki ortamda okuyan Elif için aşağıdakilerden hangisi söylenebilir?</b>",
      ["Televizyonun sesi dikkatini dağıtır, karanlık da gözünü yorar; akıcı okuyamaz.", "Odanın karanlık olması okurken satırları daha kolay görmesini sağlar.", "Televizyon açık olduğu için okuduğu hikâyeyi daha iyi anlar.", "Masa lambasının ışığı gözlerini kamaştırır."], "A",
      "Akıcı okuma için ortam yeterince aydınlık ve sessiz olmalıdır.", "2. resimde oda karanlıktır ve televizyon açıktır; gürültü dikkati dağıtır, az ışık gözü yorar.", "Söylenebilecek olan A'dır.",
      {"B": "Ters ilişki: karanlık satırları görmeyi zorlaştırır.", "C": "Ters ilişki: televizyon sesi dikkati dağıtır.", "D": "Veri okuma hatası: 2. resimde masa lambası yoktur."}, beceri="okuma ortamı", mantik="Tip3c çıkarım", **V("V02")))
    S.append(Q("K", ["görselli", "metin", "eşleştirme"], "resim", D03 + "\n\nCümleler:\na) Yarın pikniğe gidiyoruz.\nb) Yarın pikniğe gidiyoruz?\nc) Yarın pikniğe gidiyoruz!\n\n<b>Resimler ile cümleler nasıl eşleştirilmelidir?</b>",
      ["1-b, 2-c, 3-a", "1-a, 2-c, 3-b", "1-c, 2-b, 3-a", "1-b, 2-a, 3-c"], "A",
      "Tonlama noktalama işaretine göre değişir: soruda ses sonda yükselir, ünlemde coşkulu ve inişli çıkışlıdır, bildirmede sonda alçalır.", "1. resimde ses sonda yükselir (soru), 2. resimde sıçrayarak inip çıkar (ünlem), 3. resimde sonda alçalır (nokta).", "Doğru eşleştirme 1-b, 2-c, 3-a'dır.",
      {"B": "Karıştırılan kavram: soru ile bildirme yer değiştirmiştir.", "C": "Karıştırılan kavram: soru ile ünlem yer değiştirmiştir.", "D": "Karıştırılan kavram: ünlem ile bildirme yer değiştirmiştir."}, beceri="tonlama", mantik="K6 eşleştirme", **V("V03")))
    S.append(Q("O", ["görselli", "metin", "bağlam"], "resim", D04 + "\n\n<b>Emre'nin yaptığı okuma hatası aşağıdakilerden hangisidir?</b>",
      ["Satır atlama", "Metinde olmayan sözcük ekleme", "Aynı satırı iki kez okuma", "Sözcükleri heceleyerek okuma"], "A",
      "Okuma hataları göz izinden anlaşılabilir: gözün bir satırı okumadan geçmesi satır atlamadır.", "Okuma izi 3. satırdan doğrudan 5. satıra geçmiştir; soluk görünen 4. satır hiç okunmamıştır.", "Emre satır atlamıştır.",
      {"B": "Doğru ama ilgisiz: resimde ekleme gösterilmez.", "C": "Ters ilişki: Emre bir satırı tekrar okumamış, atlamıştır.", "D": "Doğru ama ilgisiz: resimde heceleme gösterilmez."}, beceri="okuma hatası", mantik="K2 hata türü belirleme", **V("V04")))
    S.append(Q("Z", ["görselli", "metin", "karar", "uzun şıklı"], "resim", D04 + "\n\n<b>Emre'nin bu hatayı bir daha yapmaması için en uygun öneri aşağıdakilerden hangisidir?</b>",
      ["Okurken parmağıyla ya da satırın altına koyduğu bir cetvelle satırları sırayla izlemesi", "Satırlarda daha hızlı ilerleyip metni kısa sürede bitirmeye çalışması", "Metni sesli okumak yerine yalnızca resimlerine bakarak anlamaya çalışması", "Bundan sonra yalnızca satırları uzun olan kitapları seçip okuması"], "A",
      "Satır atlayan okuyucu, bir süre parmak ya da cetvelle satırları izleyerek gözünü alıştırır.", "Emre'nin sorunu gözünün bir satırı kaçırmasıdır; satırı parmak ya da cetvelle izlemek bunu önler.", "En uygun öneri A'dır.",
      {"B": "Ters ilişki: aceleyle okumak satır atlamayı artırır.", "C": "Doğru ama ilgisiz: okumadan kaçmak hatayı düzeltmez.", "D": "Ters ilişki: uzun satırlar izlemeyi zorlaştırır."}, beceri="hatayı giderme", mantik="Tip3k karar", **V("V04")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D05 + "\n\nÖğretmen işaretleri şöyle açıkladı:\n\"Mavi tek çizgiler ① işaretinin olduğu yerleri, kırmızı çift çizgiler ise ② işaretinin olduğu yerleri gösteriyor.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["virgül · nokta", "nokta · virgül", "soru işareti · virgül", "virgül · kesme işareti"], "A",
      "Sesli okumada virgülde kısa, cümle sonundaki noktada daha uzun durulur.", "Mavi tek çizgi kısa duraklamayı, kırmızı çift çizgi uzun duraklamayı gösterir; kısa duraklama virgülde, uzun duraklama noktada yapılır.", "Doğru sıra virgül · nokta'dır.",
      {"B": "Ters ilişki: kısa ve uzun duraklama yer değiştirmiştir.", "C": "Karıştırılan kavram: virgülde kısa durulur, mavi çizgi kısadır.", "D": "Karıştırılan kavram: kesme işaretinde durulmaz."}, beceri="duraklama", mantik="K8 boşluk doldurma", **V("V05")))
    S.append(Q("Z", ["görselli", "metin", "D/Y"], "resim", D05 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Metinde dört yerde kısa duraklama yapılır.\n2. Uzun duraklama yapılan yerler, kısa duraklama yapılan yerlerden fazladır.\n3. İlk satırda hem kısa hem uzun duraklama yapılır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - Y - D", "D - D - Y", "Y - Y - D", "D - Y - Y"], "A",
      "Duraklama işaretleri okunurken renk ve çizgi sayısı birlikte değerlendirilir.", "Mavi tek çizgi dört yerdedir (1 D). Kırmızı çift çizgi de dört yerdedir; sayılar eşittir (2 Y). İlk satırda bir mavi, bir kırmızı işaret vardır (3 D).", "Doğru sıra D - Y - D'dir.",
      {"B": "Veri okuma hatası: iki işaretin sayısı eşittir, ilk satırda ikisi de vardır.", "C": "Veri okuma hatası: kısa duraklama dört yerdedir.", "D": "Veri okuma hatası: ilk satırda iki tür işaret vardır."}, beceri="duraklama", mantik="K9 D/Y", **V("V05")))
    S.append(Q("K", ["görselli", "metin", "sıralama"], "resim", D06 + "\n\nElif'in yaptıkları karışık olarak verilmiştir:\nI. Kaydını kulaklıkla dinledi.\nII. Metni sesli okuyup kaydetti.\nIII. Metni yeniden okudu.\nIV. Takıldığı yerleri defterine yazdı.\n\n<b>Elif'in yaptıklarının doğru sıralaması hangisidir?</b>",
      ["II - I - IV - III", "I - II - IV - III", "II - IV - I - III", "III - II - I - IV"], "A",
      "Kendini kaydederek çalışmada önce okunur ve kaydedilir, sonra dinlenip hatalar belirlenir, en son yeniden okunur.", "Metinde sıra şöyledir: sesli okuyup kaydetti (II), dinledi (I), takıldığı yerleri yazdı (IV), ertesi gün yeniden okudu (III).", "Doğru sıra II - I - IV - III'tür.",
      {"B": "Ters ilişki: kayıt yapılmadan dinlenemez.", "C": "Ters ilişki: hatalar dinledikten sonra yazılır.", "D": "Ters ilişki: yeniden okuma en son yapılır."}, beceri="kendini kaydetme", mantik="K7 sıralama", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "görüş"], "resim", D06 + "\n\nÜç öğrenci Elif'in çalışması hakkında şunları söyledi:\nSelin: \"Kendi okumasını dinleyen kişi, okurken fark etmediği hataları duyabilir.\"\nKerem: \"Elif'in takıldığı yerleri yazması, yeniden okurken o yerlere dikkat etmesini sağlar.\"\nAda: \"Kaydı dinlemek yeterlidir; metni yeniden okumaya gerek yoktur.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Selin", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Kendini kaydetme, hataları fark edip tekrarlı okumayla düzeltmek için yapılır.", "Selin ve Kerem kaydetmenin yararını doğru anlatır. Hatalar ancak yeniden okuyarak düzeltilir; Ada'nın sözü yanlıştır.", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"B": "Eksik adım: Kerem'in sözü de doğrudur.", "C": "Karıştırılan kavram: Ada'nın sözü yanlıştır.", "D": "Karıştırılan kavram: Ada'nın sözü yanlıştır."}, beceri="kendini kaydetme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V06")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D07 + "\n\n<b>Öğrencilerin yaptığı okuma çalışması aşağıdakilerden hangisidir?</b>",
      ["Rol alarak (canlandırarak) okuma", "Sessiz okuma", "Göz gezdirerek okuma", "Not alarak okuma"], "A",
      "Rol alarak okumada her okuyucu bir kişinin sözlerini, o kişinin duygusunu sesine yansıtarak okur.", "Öğrenciler oyundaki kişilerin sözlerini paylaşmış, her biri kendi kişisinin sözlerini duygusuna uygun bir sesle okumaktadır.", "Yapılan çalışma rol alarak okumadır.",
      {"B": "Ters ilişki: öğrenciler seyircilere sesli okumaktadır.", "C": "Karıştırılan kavram: göz gezdirme bilgi aramak içindir.", "D": "Doğru ama ilgisiz: not alınmamaktadır."}, beceri="rol okuma", mantik="K2 çalışma belirleme", **V("V07")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D07 + "\n\nBu çalışmayla ilgili şu yargılar ileri sürülmüştür:\nI. Her öğrenci yalnızca kendi kişisinin sözlerini okur.\nII. Kişinin sevincini, şaşkınlığını ya da öfkesini sese yansıtmak gerekir.\nIII. Öğrencilerin hepsi bütün sözleri aynı anda bir ağızdan okur.\n\n<b>Hangileri metne göre doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Rol okumada okuyucular sırayla, kendi kişilerinin sözlerini duyguya uygun tonlamayla okur.", "Her öğrenci kendi kişisinin sözlerini okur (I) ve duyguya uygun ses kullanır (II). Bir ağızdan okuma metinde yoktur (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "Karıştırılan kavram: III yanlış, I doğrudur.", "D": "Karıştırılan kavram: III yanlıştır."}, beceri="rol okuma", mantik="K1 öncüllü", sabit_sira=True, **V("V07")))
    S.append(Q("O", ["görselli", "metin", "bağlam"], "resim", D08 + "\n\n<b>Ali bir sonraki okumasında özellikle neye dikkat etmelidir?</b>",
      ["Virgüllerde kısa süre durmaya", "Sesini daha da yükseltmeye", "Metni daha hızlı bitirmeye", "Dedesine bakmadan okumaya"], "A",
      "Geri bildirimde geliştirilmesi gereken yön, bir sonraki okumada üzerinde çalışılacak yönü gösterir.", "Yeşil işaret Ali'nin sesinin gür ve anlaşılır olduğunu, sarı ünlem ise virgüllerde durmadığını söyler. Geliştirmesi gereken duraklamadır.", "Dikkat etmesi gereken A'dır.",
      {"B": "Ters ilişki: sesi zaten gür bulunmuştur.", "C": "Ters ilişki: durmadan okumak sorunu büyütür.", "D": "Doğru ama ilgisiz: geri bildirimde böyle bir şey yoktur."}, beceri="geri bildirim", mantik="K2 geri bildirimden öneri", **V("V08")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G09 + "\n\n<b>Ali'nin okuma hızı hangi haftada bir önceki haftaya göre düşmüştür?</b>",
      ["4. hafta", "2. hafta", "5. hafta", "6. hafta"], "A",
      "Çizgi grafikte bir önceki noktaya göre aşağı inen çizgi düşüşü gösterir.", "3. haftada 86 olan hız 4. haftada 74'e inmiştir. Diğer haftalarda hız artmıştır.", "Düşüş 4. haftadadır.",
      {"B": "Veri okuma hatası: 2. haftada hız 70'ten 78'e çıkmıştır.", "C": "Veri okuma hatası: 5. haftada hız 92'ye çıkmıştır.", "D": "Veri okuma hatası: 6. haftada hız 100'e çıkmıştır."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("V09")))
    S.append(Q("Z", ["grafikli", "metin", "işlem"], "grafik", G09 + "\n\n<b>Ali'nin 6. haftadaki okuma hızı, 1. haftadakinden kaç sözcük fazladır?</b>",
      ["30", "22", "26", "100"], "A",
      "İki haftanın hızı arasındaki fark, büyük değerden küçük değer çıkarılarak bulunur.", "6. haftada 100, 1. haftada 70 sözcüktür: 100 − 70 = 30.", "Fark 30 sözcüktür.",
      {"B": "İşlem hatası: 100 − 78 yapılmış, 2. hafta alınmıştır.", "C": "İşlem hatası: 100 − 74 yapılmış, 4. hafta alınmıştır.", "D": "Eksik adım: 6. haftanın değeri fark sanılmıştır."}, beceri="grafikle işlem", mantik="K11 grafikle işlem", **V("V09")))
    S.append(Q("O", ["grafikli", "metin", "çok sütunlu"], "grafik", G10 + "\n\n<b>Grafikte en çok hata yapan öğrenci ve bu hatanın yapıldığı hafta aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Öğrenci: Ali · Hafta: 1. hafta", "Öğrenci: Zeynep · Hafta: 1. hafta", "Öğrenci: Ali · Hafta: 4. hafta", "Öğrenci: Zeynep · Hafta: 4. hafta"], "A",
      "Gruplanmış sütun grafikte en uzun sütunun hem rengi hem bulunduğu hafta okunur.", "En uzun sütun mavi renkte (Ali) ve 1. haftadadır; değeri 9'dur.", "Doğru cevap Ali · 1. hafta'dır.",
      {"B": "Veri okuma hatası: Zeynep 1. haftada 5 hata yapmıştır.", "C": "Veri okuma hatası: Ali 4. haftada en az hatayı (3) yapmıştır.", "D": "Veri okuma hatası: Zeynep 4. haftada 4 hata yapmıştır."}, beceri="grafik okuma", mantik="K5 çok sütunlu", **V("V10")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D12 + "\n\n<b>Kitabın nereden alındığını öne çıkaran öğrenci aşağıdakilerden hangisidir?</b>",
      ["Elif", "Can", "Ali", "Hiçbiri"], "A",
      "Vurgu, cümlede önemli olan sözcüğün daha güçlü söylenmesidir; vurgulanan sözcük cümlenin hangi soruya cevap verdiğini değiştirir.", "\"Nereden?\" sorusunun cevabı \"kütüphaneden\" sözcüğüdür. Bu sözcük cümlenin 3. sözcüğüdür; şeritte 3. sözcüğü vurgulayan Elif'tir.", "Doğru cevap Elif'tir.",
      {"B": "Veri okuma hatası: Can 1. sözcüğü (Kaan) vurgulamıştır.", "C": "Veri okuma hatası: Ali 5. sözcüğü (aldı) vurgulamıştır.", "D": "Ters ilişki: Elif bu sözcüğü vurgulamıştır."}, beceri="vurgu", mantik="K2 vurgu belirleme", **V("V12")))
    S.append(Q("O", ["metin", "tablo", "hata bulma"], "tablo", "Öğretmen, Kaan'ın sesli okumasında yaptığı hataları tabloya yazdı ve her hatanın türünü belirtti.\n\n<b>Öğretmen hangi satırda hatanın türünü yanlış belirtmiştir?</b>",
      ["1", "2", "3", "4"], "D",
      "Okuma hataları türlerine göre ayrılır: sözcüğü okumamak atlama, metinde olmayan sözcüğü okumak ekleme, sözcüğü başka sözcükle okumak değiştirme, aynı sözcüğü yeniden okumak tekrarlamadır.", "1. satırda \"büyük\" okunmamıştır (atlama), 2. satırda \"mışıl mışıl\" eklenmiştir (ekleme), 3. satırda \"döndü\" yerine \"gitti\" okunmuştur (değiştirme). 4. satırda \"kuşlar\" iki kez okunmuştur; bu atlama değil tekrarlamadır.", "Yanlış belirtilen 4. satırdır.",
      {"A": "Doğru görünen yanlış sanma: okunmayan sözcük atlamadır.", "B": "Doğru görünen yanlış sanma: fazladan okunan sözcük eklemedir.", "C": "Doğru görünen yanlış sanma: başka sözcük okumak değiştirmedir."}, beceri="okuma hataları", mantik="K10 hata bulma", sabit_sira=True, baglam=False,
      tablo={"baslik": ["No", "Metinde yazan", "Kaan'ın okuduğu", "Hata türü"], "satirlar": [["1", "Bahçede büyük bir ağaç var.", "Bahçede bir ağaç var.", "Atlama"], ["2", "Kedi uyuyor.", "Kedi mışıl mışıl uyuyor.", "Ekleme"], ["3", "Akşam evine döndü.", "Akşam evine gitti.", "Değiştirme"], ["4", "Kuşlar uçtu.", "Kuşlar kuşlar uçtu.", "Atlama"]]}))
    S.append(Q("Z", ["metin", "olumsuz", "uzun şıklı"], "metin", "Akıcı okuyan biri metni doğru, anlamlı ve uygun hızda okur; vurgu, tonlama ve duraklamalara dikkat eder.\n\n<b>Aşağıdakilerden hangisi akıcı okumaya yardımcı olan bir davranış <u>değildir</u>?</b>",
      ["Her sözcükte durup sözcükleri heceleyerek, tek tek okumak", "Okumadan önce metne göz gezdirip zor sözcükleri birkaç kez söylemek", "Noktalama işaretlerine uygun yerlerde kısa ya da uzun durmak", "Aynı metni birkaç kez okuyarak alıştırma yapmak"], "A",
      "Akıcı okumada sözcükler anlamlı gruplar hâlinde, heceleme yapılmadan okunur.", "Zor sözcükleri önceden çalışmak, noktalamaya uymak ve tekrarlı okumak akıcılığı artırır. Heceleyerek, sözcük sözcük okumak ise akıcılığı bozar.", "Yardımcı olmayan davranış A'dır.",
      {"B": "Doğru görünen yanlış sanma: zor sözcükleri önceden çalışmak akıcılığı artırır.", "C": "Doğru görünen yanlış sanma: noktalamaya uymak akıcı okumanın gereğidir.", "D": "Doğru görünen yanlış sanma: tekrarlı okuma akıcılığı geliştirir."}, beceri="akıcı okuma davranışı", mantik="K3 olumsuz", baglam=False))
    S.append(Q("Z", ["metin", "düzeltme"], "metin", "Defne, akıcı okumayı arkadaşlarına şöyle anlattı: \"Akıcı okumak, bir metni olabildiğince hızlı okuyup bitirmek demektir.\"\n\n<b>Defne'nin sözünün doğru olması için nasıl düzeltilmesi gerekir?</b>",
      ["Akıcı okumak, metni doğru, anlamlı ve uygun hızda; vurgu, tonlama ve duraklamalara dikkat ederek okumak demektir.", "Akıcı okumak, metni olabildiğince yavaş, her sözcüğü heceleyerek okumak demektir.", "Akıcı okumak, metni hiç durmadan, tek solukta okumak demektir.", "Akıcı okumak, metni sessizce ve göz gezdirerek okumak demektir."], "A",
      "Akıcılık yalnızca hız değildir; doğruluk, uygun hız ve vurgu-tonlama-duraklama birlikte akıcılığı oluşturur.", "Defne akıcılığı yalnızca hıza bağlamıştır. Çok hızlı okumak hatalara ve anlamın kaybolmasına yol açar; doğru tanım A'dadır.", "Doğru düzeltme A'dır.",
      {"B": "Ters ilişki: heceleyerek okumak akıcı değildir.", "C": "Ters ilişki: duraklamalar akıcı okumanın parçasıdır.", "D": "Karıştırılan kavram: göz gezdirme bir okuma tekniğidir, akıcılığın tanımı değildir."}, beceri="akıcı okuma kavramı", mantik="Tip3d düzeltme", baglam=False))
    S.append(Q("O", ["grafikli", "metin", "çıkarım"], "grafik", G11 + "\n\n<b>Grafiğe göre tekrarlı okumadan en çok yararlanan, yani 1. okumadan 3. okumaya süresi en çok kısalan öğrenci kimdir?</b>",
      ["Emre", "Can", "Defne", "Üçü eşit yararlanmıştır."], "A",
      "Tekrarlı okumanın etkisi, ilk ve son okuma süreleri arasındaki farkla ölçülür.", "Can 120 − 85 = 35 sn, Defne 95 − 88 = 7 sn, Emre 140 − 90 = 50 sn kısaltmıştır. En çok kısalan Emre'dir.", "En çok yararlanan Emre'dir.",
      {"B": "Veri okuma hatası: Can 3. okumada en hızlıdır ama süresi 35 sn kısalmıştır.", "C": "İşlem hatası: Defne'nin süresi yalnızca 7 sn kısalmıştır.", "D": "İşlem hatası: farklar 35, 7 ve 50 sn'dir; eşit değildir."}, beceri="grafik yorumu", mantik="Tip3c çıkarım", **V("V11")))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", D01 + "\n\n<b>2. resimdeki duruşla ilgili aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
      ["Kitap gözden uygun uzaklıktadır.", "Can'ın sırtı kambur durmaktadır.", "Bu duruş uzun sürede gözleri yorar.", "Can'ın yüzü kitaba çok yakındır."], "A",
      "Doğru okuma duruşunda sırt dik, kitap gözden yaklaşık 30-40 cm uzaktadır.", "2. resimde Can masaya eğilmiş, yüzünü kitaba çok yaklaştırmıştır. Bu duruş gözü ve sırtı yorar; kitabın uygun uzaklıkta olduğu söylenemez.", "Söylenemeyecek olan A'dır.",
      {"B": "Doğru görünen yanlış sanma: Can öne eğilmiştir.", "C": "Doğru görünen yanlış sanma: kitaba çok yakın okumak gözü yorar.", "D": "Doğru görünen yanlış sanma: resimde yüzü kitaba yakındır."}, beceri="okuma duruşu", mantik="K3 olumsuz", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "öncüllü"], "resim", D01 + "\n\nCan'ın öğretmeni ona şu önerilerde bulundu:\nI. Sandalyede sırtını dik tutarak otur.\nII. Kitabı gözünden yaklaşık 30-40 cm uzakta tut.\nIII. Sözcükleri iyi görmek için başını kitaba iyice eğ.\n\n<b>Hangileri doğru okuma duruşu için uygun önerilerdir?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Doğru okuma duruşu dik oturmayı ve kitabı gözden uygun uzaklıkta tutmayı gerektirir.", "I ve II, 1. resimdeki doğru duruşu anlatır. III ise 2. resimdeki yanlış duruşa yol açar.", "Uygun öneriler I ve II'dir.",
      {"A": "Eksik adım: II de uygundur.", "C": "Karıştırılan kavram: III yanlış duruştur.", "D": "Karıştırılan kavram: III yanlış duruştur."}, beceri="okuma duruşu", mantik="K1 öncüllü", sabit_sira=True, **V("V01")))
    S.append(Q("K", ["görselli", "metin", "D/Y"], "resim", D02 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. 2. resimde Elif'in okuması televizyonun sesinden etkilenmez.\n2. 1. resimdeki masa lambası okuma için yeterli ışık sağlar.\n3. 2. resimde oda karanlıktır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["Y - D - D", "D - D - Y", "Y - Y - D", "D - Y - D"], "A",
      "Okuma ortamı aydınlık ve sessiz olmalıdır; gürültü ve az ışık akıcılığı bozar.", "Televizyon sesi dikkati dağıtır (1 Y). 1. resimde lamba masayı aydınlatır (2 D). 2. resimde oda karanlıktır (3 D).", "Doğru sıra Y - D - D'dir.",
      {"B": "Ters ilişki: televizyon sesi okumayı etkiler.", "C": "Veri okuma hatası: lamba yeterli ışık sağlar.", "D": "Ters ilişki: 1 yanlış, 2 doğrudur."}, beceri="okuma ortamı", mantik="K9 D/Y", sabit_sira=True, **V("V02")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D03 + "\n\nÖğretmen resimleri şöyle açıkladı:\n\"Soru cümlesini okuyan 1. resimde ses cümlenin sonunda ① ; bildirme cümlesini okuyan 3. resimde ise ses cümlenin sonunda ② .\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["yükselir · alçalır", "alçalır · yükselir", "hiç değişmez · yükselir", "yükselir · hiç değişmez"], "A",
      "Soru cümlelerinde ses sonda yükselir, bildirme cümlelerinde sonda alçalır.", "1. resimdeki ok sonda yukarı kıvrılır; 3. resimdeki ok sonda aşağı iner.", "Doğru sıra yükselir · alçalır'dır.",
      {"B": "Ters ilişki: iki ses akışı yer değiştirmiştir.", "C": "Veri okuma hatası: 1. resimde ses sonda yükselir.", "D": "Veri okuma hatası: 3. resimde ses sonda alçalır."}, beceri="tonlama", mantik="K8 boşluk doldurma", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "eşleştirme"], "resim", D03 + "\n\nZeynep bu kez şu cümleleri okuyacaktır:\na) Bayram geldi!\nb) Okulumuz saat dokuzda başlar.\nc) Kitabımı gördün mü?\n\n<b>Zeynep bu cümleleri okurken sesi sırasıyla hangi resimlerdeki gibi olmalıdır?</b>",
      ["a-2, b-3, c-1", "a-1, b-3, c-2", "a-2, b-1, c-3", "a-3, b-2, c-1"], "A",
      "Tonlama cümlenin türüne göre seçilir: ünlemde coşkulu ve inişli çıkışlı, bildirmede sonda alçalan, soruda sonda yükselen ses kullanılır.", "\"Bayram geldi!\" ünlemdir (2), \"Okulumuz saat dokuzda başlar.\" bildirmedir (3), \"Kitabımı gördün mü?\" sorudur (1).", "Doğru eşleştirme a-2, b-3, c-1'dir.",
      {"B": "Karıştırılan kavram: ünlem ile soru yer değiştirmiştir.", "C": "Karıştırılan kavram: bildirme ile soru yer değiştirmiştir.", "D": "Karıştırılan kavram: ünlem ile bildirme yer değiştirmiştir."}, beceri="tonlama", mantik="K6 eşleştirme", **V("V03")))
    S.append(Q("K", ["görselli", "metin", "görüş"], "resim", D04 + "\n\nÜç öğrenci resim hakkında şunları söyledi:\nSelin: \"Emre 4. satırı hiç okumamış.\"\nKerem: \"Emre 3. satırı iki kez okumuş.\"\nAda: \"Bu hata yüzünden Emre metnin bir bölümünü anlamamış olabilir.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Selin", "Selin ve Ada", "Selin, Kerem ve Ada"], "C",
      "Satır atlamada bir satır okunmaz; bu da metnin anlamında boşluk bırakır.", "Okuma izi 3. satırdan 5. satıra geçmiştir; 4. satır okunmamıştır (Selin doğru). 3. satırın tekrar okunduğu görülmez (Kerem yanlış). Okunmayan satır anlamayı bozar (Ada doğru).", "Doğru söyleyenler Selin ve Ada'dır.",
      {"A": "Veri okuma hatası: 3. satır tekrar okunmamıştır.", "B": "Eksik adım: Ada'nın sözü de doğrudur.", "D": "Veri okuma hatası: Kerem'in sözü yanlıştır."}, beceri="okuma hatası", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V04")))
    S.append(Q("O", ["görselli", "metin", "düzeltme"], "resim", D05 + "\n\nKaan metni okuduktan sonra şöyle dedi: \"Mavi tek çizgilerde uzun, kırmızı çift çizgilerde kısa durdum.\"\n\n<b>Kaan'ın okumasının doğru olması için ne yapması gerekirdi?</b>",
      ["Mavi tek çizgilerde kısa, kırmızı çift çizgilerde uzun durması", "Bütün çizgilerde aynı süre durması", "Hiçbir çizgide durmadan okuması", "Yalnızca mavi çizgilerde durması"], "A",
      "Duraklama işaretlerinde kısa ve uzun duraklama doğru yerde yapılmalıdır.", "Öğretmenin açıklamasına göre mavi tek çizgi kısa, kırmızı çift çizgi uzun duraklamadır; Kaan bunları ters yapmıştır.", "Doğru düzeltme A'dır.",
      {"B": "Eksik adım: kısa ve uzun duraklama ayrılmalıdır.", "C": "Ters ilişki: duraklamasız okuma anlamı bozar.", "D": "Eksik adım: kırmızı çizgilerde de durulur."}, beceri="duraklama", mantik="Tip3d düzeltme", **V("V05")))
    S.append(Q("Z", ["görselli", "metin", "çok sütunlu"], "resim", D05 + "\n\n<b>Kısa ve uzun duraklama ile bu duraklamaların yapıldığı noktalama işaretleri aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Kısa duraklama: mavi tek çizgi, virgül · Uzun duraklama: kırmızı çift çizgi, nokta", "Kısa duraklama: kırmızı çift çizgi, virgül · Uzun duraklama: mavi tek çizgi, nokta", "Kısa duraklama: mavi tek çizgi, nokta · Uzun duraklama: kırmızı çift çizgi, virgül", "Kısa duraklama: kırmızı çift çizgi, nokta · Uzun duraklama: mavi tek çizgi, virgül"], "A",
      "Virgülde kısa, cümle sonundaki noktada uzun durulur.", "Mavi tek çizgi kısa duraklamayı, kırmızı çift çizgi uzun duraklamayı gösterir. Kısa duraklama virgülde, uzun duraklama noktada yapılır.", "Doğru eşleşme A'dadır.",
      {"B": "Veri okuma hatası: çizgilerin anlamı yer değiştirmiştir.", "C": "Karıştırılan kavram: noktalama işaretleri yer değiştirmiştir.", "D": "Ters ilişki: hem çizgiler hem işaretler yer değiştirmiştir."}, beceri="duraklama", mantik="K5 çok sütunlu", **V("V05")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D06 + "\n\n<b>Elif'in kendi kaydını dinlemesinin amacı aşağıdakilerden hangisidir?</b>",
      ["Okurken yaptığı hataları ve takıldığı yerleri fark etmek", "Kaydı arkadaşlarına göndermek", "Tabletin sesini denemek", "Metni ezberleyip okumadan anlatmak"], "A",
      "Kendini kaydedip dinlemek, okuyucunun kendi hatalarını fark etmesini sağlar.", "Elif kaydını dinledikten sonra takıldığı yerleri yazmış ve metni yeniden okumuştur.", "Amaç A'dadır.",
      {"B": "Doğru ama ilgisiz: metinde göndermekten söz edilmez.", "C": "Doğru ama ilgisiz: amaç tableti denemek değildir.", "D": "Doğru ama ilgisiz: ezberlemek amaç değildir."}, beceri="kendini kaydetme", mantik="K2 amaç belirleme", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "olumsuz", "uzun şıklı"], "resim", D07 + "\n\n<b>Aşağıdakilerden hangisi bu çalışmada yapılmaması gereken bir davranıştır?</b>",
      ["Bütün kişilerin sözlerini aynı, düz ve duygusuz bir sesle okumak", "Sırası gelince kendi kişisinin sözlerini zamanında okumak", "Sesini seyircilerin duyabileceği gürlükte ayarlamak", "Kişinin sevincini ya da şaşkınlığını tonlamayla göstermek"], "A",
      "Rol okumada her kişinin duygusu sese yansıtılır; düz ve duygusuz okumak bu çalışmanın amacına aykırıdır.", "Öğrenciler kişilerin duygusuna uygun bir sesle okumaktadır. Duygusuz, tekdüze okumak yapılmamalıdır.", "Yapılmaması gereken A'dır.",
      {"B": "Doğru görünen yanlış sanma: sırayla okumak gerekir.", "C": "Doğru görünen yanlış sanma: seyirciler duymalıdır.", "D": "Doğru görünen yanlış sanma: duyguyu sese yansıtmak gerekir."}, beceri="rol okuma", mantik="K3 olumsuz", **V("V07")))
    S.append(Q("Z", ["görselli", "metin", "karar", "uzun şıklı"], "resim", D08 + "\n\n<b>Ali'nin dedesinin geri bildirimine göre yapacağı en uygun çalışma aşağıdakilerden hangisidir?</b>",
      ["Metindeki virgülleri önceden işaretleyip bu yerlerde kısa durarak hikâyeyi yeniden okumak", "Sesini daha da yükselterek hikâyeyi bir kez daha, durmadan okumak", "Hikâyeyi sesli okumayı bırakıp yalnızca sessiz okumaya geçmek", "Daha kısa bir hikâye seçip onu olabildiğince hızlı okuyup bitirmek"], "A",
      "Geri bildirimdeki eksik yön, hedefe yönelik bir çalışmayla giderilir.", "Dede Ali'nin sesini beğenmiş, virgüllerde durmadığını söylemiştir. Virgülleri işaretleyip durarak yeniden okumak bu eksiği giderir.", "En uygun çalışma A'dır.",
      {"B": "Ters ilişki: durmadan okumak eksiği artırır; sesi zaten yeterlidir.", "C": "Doğru ama ilgisiz: sessiz okumada duraklama çalışılamaz.", "D": "Ters ilişki: hızlı okumak duraklamayı bozar."}, beceri="geri bildirim", mantik="Tip3k karar", **V("V08")))
    S.append(Q("K", ["grafikli", "metin", "D/Y"], "grafik", G09 + "\n\nCümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. Ali 1. haftada dakikada 70 sözcük okumuştur.\n2. Ali'nin okuma hızı 3. haftada 4. haftadakinden fazladır.\n3. Ali'nin okuma hızı altı hafta boyunca her hafta artmıştır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["Y - D - Y", "D - D - Y", "D - Y - Y", "D - D - D"], "B",
      "Çizgi grafikte her nokta bir haftanın değerini gösterir; çizginin inişi düşüşü gösterir.", "1. haftada 70'tir (1 D). 3. haftada 86, 4. haftada 74'tür (2 D). 4. haftada düşüş olduğu için hız her hafta artmamıştır (3 Y).", "Doğru sıra D - D - Y'dir.",
      {"A": "Veri okuma hatası: 1. haftada değer 70'tir.", "C": "Veri okuma hatası: 86, 74'ten büyüktür.", "D": "Veri okuma hatası: 4. haftada düşüş vardır."}, beceri="grafik okuma", mantik="K9 D/Y", sabit_sira=True, **V("V09")))
    S.append(Q("O", ["grafikli", "metin", "sıralama"], "grafik", G09 + "\n\n<b>Ali'nin okuma hızına göre haftaların çoktan aza doğru sıralanışı aşağıdakilerden hangisidir?</b>",
      ["6 - 5 - 3 - 2 - 4 - 1", "6 - 5 - 4 - 3 - 2 - 1", "6 - 3 - 5 - 2 - 4 - 1", "1 - 4 - 2 - 3 - 5 - 6"], "A",
      "Sıralama yapılırken her haftanın değeri grafikten okunur ve büyükten küçüğe dizilir.", "Değerler: 6. hafta 100, 5. hafta 92, 3. hafta 86, 2. hafta 78, 4. hafta 74, 1. hafta 70.", "Doğru sıralama 6 - 5 - 3 - 2 - 4 - 1'dir.",
      {"B": "Eksik adım: haftalar yalnızca tersten yazılmış, 4. haftadaki düşüş görülmemiştir.", "C": "Veri okuma hatası: 5. hafta (92), 3. haftadan (86) fazladır.", "D": "Ters ilişki: azdan çoğa sıralanmıştır."}, beceri="grafik okuma", mantik="K7 sıralama", **V("V09")))
    S.append(Q("Z", ["grafikli", "metin", "çıkarım", "uzun şıklı"], "grafik", G10 + "\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
      ["Ali'nin hata sayısı her hafta azalmış ve 4. haftada Zeynep'inkinin altına inmiştir.", "Zeynep'in hata sayısı her hafta azalmış ve 4. haftada Ali'ninkinin altına inmiştir.", "İki öğrencinin hata sayısı her hafta birbirine eşit kalmıştır.", "Ali'nin hata sayısı 3. haftada 2. haftadakinden fazla olmuştur."], "A",
      "Gruplanmış grafikte iki öğrencinin değerleri hafta hafta karşılaştırılır.", "Ali: 9, 7, 6, 3 (her hafta azalır); 4. haftada 3, Zeynep'inki 4'tür. Zeynep'in hataları 5, 5, 4, 4'tür; her hafta azalmamıştır.", "Söylenebilecek olan A'dır.",
      {"B": "Veri okuma hatası: Zeynep'in hataları bazı haftalarda aynı kalmıştır; 4. haftada Ali'den fazladır.", "C": "Veri okuma hatası: değerler birbirinden farklıdır.", "D": "Veri okuma hatası: 3. haftada 6, 2. haftada 7'dir."}, beceri="grafik yorumu", mantik="Tip3c çıkarım", **V("V10")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G10 + "\n\n<b>Ali ile Zeynep'in hata sayıları arasındaki fark en çok hangi haftadadır?</b>",
      ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], "A",
      "İki sütun arasındaki farkın en büyük olduğu yer, boyları en çok ayrışan sütunlardır.", "Farklar: 1. hafta 9 − 5 = 4, 2. hafta 7 − 5 = 2, 3. hafta 6 − 4 = 2, 4. hafta 4 − 3 = 1.", "En büyük fark 1. haftadadır.",
      {"B": "İşlem hatası: 2. haftada fark 2'dir.", "C": "İşlem hatası: 3. haftada fark 2'dir.", "D": "İşlem hatası: 4. haftada fark 1'dir."}, beceri="grafik okuma", mantik="K4 grafik okuma", sabit_sira=True, **V("V10")))
    S.append(Q("O", ["grafikli", "metin", "işlem"], "grafik", G11 + "\n\n<b>Can'ın 3. okuması, 1. okumasından kaç saniye kısa sürmüştür?</b>",
      ["35", "20", "15", "85"], "A",
      "İki okuma arasındaki süre farkı büyük değerden küçük değer çıkarılarak bulunur.", "Can'ın 1. okuması 120, 3. okuması 85 saniyedir: 120 − 85 = 35.", "Fark 35 saniyedir.",
      {"B": "İşlem hatası: 120 − 100 yapılmış, 2. okuma alınmıştır.", "C": "İşlem hatası: 100 − 85 yapılmıştır.", "D": "Eksik adım: 3. okuma süresi fark sanılmıştır."}, beceri="grafikle işlem", mantik="K11 grafikle işlem", **V("V11")))
    S.append(Q("Z", ["grafikli", "metin", "görüş"], "grafik", G11 + "\n\nÜç öğrenci grafik hakkında şunları söyledi:\nSelin: \"Üç öğrencinin de okuma süresi her okumada kısalmıştır.\"\nKerem: \"3. okumada en kısa sürede okuyan Can'dır.\"\nAda: \"1. okumada en uzun sürede okuyan Defne'dir.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Kerem", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Grafikte her öğrencinin üç sütunu hem kendi içinde hem diğerleriyle karşılaştırılır.", "Can 120-100-85, Defne 95-90-88, Emre 140-110-90; hepsinin süresi kısalır (Selin doğru). 3. okumada en kısa Can'dır (85, Kerem doğru). 1. okumada en uzun Emre'dir (140, Ada yanlış).", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"B": "Eksik adım: Selin'in sözü de doğrudur.", "C": "Veri okuma hatası: 1. okumada en uzun süre Emre'nindir.", "D": "Veri okuma hatası: Ada'nın sözü yanlıştır."}, beceri="grafik yorumu", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V11")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", D12 + "\n\n<b>Ali'nin vurguladığı sözcük ve bu vurguyla cümlenin cevap verdiği soru aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Sözcük: aldı · Soru: Kaan bugün kütüphaneden kitap aldı mı?", "Sözcük: Kaan · Soru: Kütüphaneden kitabı kim aldı?", "Sözcük: kütüphaneden · Soru: Kaan kitabı nereden aldı?", "Sözcük: aldı · Soru: Kaan kitabı ne zaman aldı?"], "A",
      "Vurgulanan sözcük, cümlenin hangi soruya cevap verdiğini belirler.", "Ali şeritteki 5. sözcüğü, yani \"aldı\"yı vurgulamıştır. Bu vurgu, kitabın alınıp alınmadığını öne çıkarır.", "Doğru eşleşme A'dadır.",
      {"B": "Veri okuma hatası: 1. sözcüğü Can vurgulamıştır.", "C": "Veri okuma hatası: 3. sözcüğü Elif vurgulamıştır.", "D": "Karıştırılan kavram: \"ne zaman\" sorusunun cevabı \"bugün\"dür."}, beceri="vurgu", mantik="K5 çok sütunlu", **V("V12")))
    S.append(Q("K", ["metin", "hata bulma"], "metin", "Kaan, akıcı okuma için yaptıklarını şöyle yazdı:\n(1) Okurken noktalama işaretlerine uygun yerlerde dururum.\n(2) Soru cümlelerinin sonunda sesimi alçaltırım.\n(3) Okumadan önce zor sözcükleri belirleyip birkaç kez söylerim.\n(4) Aynı metni yeniden okuyarak alıştırma yaparım.\n\n<b>Kaan'ın yazdıklarından hangisi yanlıştır?</b>",
      ["(1)", "(2)", "(3)", "(4)"], "B",
      "Soru cümlelerinde ses sonda yükselir; noktalamaya uymak, zor sözcükleri önceden çalışmak ve tekrarlı okuma akıcılığı artırır.", "(1), (3) ve (4) akıcı okumaya uygundur. Soru cümlesinin sonunda ses alçalmaz, yükselir; (2) yanlıştır.", "Yanlış olan (2)'dir.",
      {"A": "Doğru görünen yanlış sanma: noktalamaya uymak doğrudur.", "C": "Doğru görünen yanlış sanma: zor sözcükleri önceden çalışmak doğrudur.", "D": "Doğru görünen yanlış sanma: tekrarlı okuma doğrudur."}, beceri="akıcı okuma davranışı", mantik="K10 hata bulma", sabit_sira=True, baglam=False))
    S.append(Q("Z", ["metin", "işlem"], "metin", "Okuma hızı, bir dakikada doğru okunan sözcük sayısıyla ölçülür. Selin bir metni 2 dakikada sesli okudu. Metinde 180 sözcük vardı ve Selin bunlardan 10 tanesini yanlış okudu.\n\n<b>Selin'in bir dakikada doğru okuduğu sözcük sayısı kaçtır?</b>",
      ["85", "90", "80", "170"], "A",
      "Doğru okunan sözcük sayısı, toplam sözcükten yanlış okunanlar çıkarılarak bulunur; sonra süreye bölünür.", "Doğru okunan sözcük: 180 − 10 = 170. Bir dakikada: 170 ÷ 2 = 85.", "Selin dakikada 85 sözcüğü doğru okumuştur.",
      {"B": "Eksik adım: yanlış okunan sözcükler çıkarılmamıştır (180 ÷ 2).", "C": "İşlem hatası: yanlışlar iki kez çıkarılmıştır ((180 − 20) ÷ 2).", "D": "Eksik adım: süreye bölünmemiştir."}, beceri="okuma hızı", mantik="K11 işlem", baglam=False))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D03 + "\n\nZeynep şimdi \"Yarın pikniğe gidiyor muyuz?\" cümlesini okuyacaktır.\n\n<b>Zeynep'in sesi hangi resimdeki gibi olmalıdır?</b>",
      ["1. resim", "2. resim", "3. resim", "Üçünden herhangi biri"], "A",
      "Soru cümlelerinde ses cümlenin sonunda yükselir.", "Cümle bir soru cümlesidir; 1. resimdeki ok sonda yukarı doğru yükselir.", "Doğru cevap 1. resimdir.",
      {"B": "Karıştırılan kavram: 2. resim ünlem cümlesinin tonlamasıdır.", "C": "Karıştırılan kavram: 3. resim bildirme cümlesinin tonlamasıdır.", "D": "Ters ilişki: tonlama cümlenin türüne göre değişir."}, beceri="tonlama", mantik="K2 tonlama seçme", sabit_sira=True, **V("V03")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D07 + "\n\n<b>Bu çalışmanın öğrencilerin akıcı okumasına katkısı aşağıdakilerden hangisidir?</b>",
      ["Kişilerin duygusunu sese yansıtırken tonlama ve vurgu becerilerini geliştirmek", "Metni sessizce ve hızla okuyup bitirmeyi öğrenmek", "Bilmedikleri sözcüklerin anlamını sözlükte bulmayı öğrenmek", "Metindeki önemli bilgileri not almayı öğrenmek"], "A",
      "Rol okuma, duyguyu sese yansıtmayı gerektirdiği için tonlama ve vurguyu geliştirir.", "Öğrenciler kişilerin sözlerini duygularına uygun bir sesle okumaktadır; bu, tonlama ve vurguyu çalıştırır.", "Katkı A'dadır.",
      {"B": "Ters ilişki: rol okuma sesli yapılır.", "C": "Doğru ama ilgisiz: sözlükten söz edilmez.", "D": "Doğru ama ilgisiz: not almaktan söz edilmez."}, beceri="rol okuma", mantik="Tip3c çıkarım", **V("V07")))
    S.append(Q("O", ["grafikli", "metin", "çok sütunlu"], "grafik", G09 + "\n\n<b>Ali'nin en hızlı okuduğu hafta ile hızının en çok arttığı iki hafta arası aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["En hızlı: 6. hafta · En çok artış: 4. ile 5. hafta arası", "En hızlı: 6. hafta · En çok artış: 5. ile 6. hafta arası", "En hızlı: 5. hafta · En çok artış: 4. ile 5. hafta arası", "En hızlı: 3. hafta · En çok artış: 1. ile 2. hafta arası"], "A",
      "Grafikte en yüksek nokta en hızlı haftayı, en dik yükselen çizgi en büyük artışı gösterir.", "En yüksek değer 6. haftadadır (100). Artışlar: 8, 8, −12, 18, 8; en büyük artış 4. haftadan 5. haftaya (74 → 92) olmuştur.", "Doğru eşleşme A'dadır.",
      {"B": "İşlem hatası: 5. ile 6. hafta arası artış 8'dir.", "C": "Veri okuma hatası: 5. haftada hız 92'dir, en yüksek değildir.", "D": "Veri okuma hatası: 3. hafta en yüksek değildir; 1-2 arası artış 8'dir."}, beceri="grafik yorumu", mantik="K5 çok sütunlu", **V("V09")))
    S.append(Q("Z", ["grafikli", "metin", "öncüllü"], "grafik", G11 + "\n\nGrafikle ilgili şu yargılar ileri sürülmüştür:\nI. Her öğrencinin 2. okuması, 1. okumasından kısa sürmüştür.\nII. 2. okumada en kısa sürede okuyan Defne'dir.\nIII. Emre'nin 3. okuması, Can'ın 1. okumasından uzun sürmüştür.\n\n<b>Hangileri grafiğe göre doğrudur?</b>",
      ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B",
      "Tekrarlı okumanın etkisi grafikte her öğrencinin sütunlarının kısalmasıyla görülür.", "2. okumalar 1. okumalardan kısadır: Can 100 < 120, Defne 90 < 95, Emre 110 < 140 (I). 2. okumada en kısa süre Defne'nindir: 90 (II). Emre'nin 3. okuması 90, Can'ın 1. okuması 120 saniyedir; 90, 120'den kısadır (III yanlış).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "C": "İşlem hatası: III yanlış, I doğrudur.", "D": "İşlem hatası: III yanlıştır."}, beceri="grafik yorumu", mantik="K1 öncüllü", sabit_sira=True, **V("V11")))
    S.append(Q("K", ["görselli", "metin", "boşluk doldurma"], "resim", D08 + "\n\nAli dedesinin kartını şöyle açıkladı:\n\"Yeşil işaret okumamın ① yönünü, sarı ünlem ise ② yönünü gösteriyor.\"\n\n<b>① ve ② yerine sırasıyla hangileri gelmelidir?</b>",
      ["iyi olan · geliştirilmesi gereken", "geliştirilmesi gereken · iyi olan", "hızlı olan · yavaş olan", "sessiz olan · sesli olan"], "A",
      "Geri bildirim, okumanın iyi yönlerini ve geliştirilmesi gereken yönlerini birlikte gösterir.", "Yeşil işaret \"Sesin gür ve anlaşılırdı.\" diyerek iyi yönü, sarı ünlem \"Virgüllerde hiç durmadan okudun.\" diyerek geliştirilecek yönü gösterir.", "Doğru sıra iyi olan · geliştirilmesi gereken'dir.",
      {"B": "Ters ilişki: iki işaretin anlamı yer değiştirmiştir.", "C": "Doğru ama ilgisiz: kart hızdan söz etmez.", "D": "Doğru ama ilgisiz: Ali sesli okumuştur."}, beceri="geri bildirim", mantik="K8 boşluk doldurma", **V("V08")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D12 + "\n\nSorular:\na) Kütüphaneden kitabı kim aldı?\nb) Kaan kitabı nereden aldı?\nc) Kaan kütüphaneden kitabı aldı mı?\n\n<b>Öğrencilerin okuyuşları bu sorularla nasıl eşleştirilmelidir?</b>",
      ["Can-a, Elif-b, Ali-c", "Can-b, Elif-a, Ali-c", "Can-c, Elif-b, Ali-a", "Can-a, Elif-c, Ali-b"], "A",
      "Vurgulanan sözcük, cümlenin hangi soruya cevap verdiğini gösterir.", "Can 1. sözcüğü (Kaan) vurgular: kim? Elif 3. sözcüğü (kütüphaneden) vurgular: nereden? Ali 5. sözcüğü (aldı) vurgular: aldı mı?", "Doğru eşleştirme Can-a, Elif-b, Ali-c'dir.",
      {"B": "Karıştırılan kavram: Can ile Elif'in vurgusu yer değiştirmiştir.", "C": "Karıştırılan kavram: Can ile Ali'nin vurgusu yer değiştirmiştir.", "D": "Karıştırılan kavram: Elif ile Ali'nin vurgusu yer değiştirmiştir."}, beceri="vurgu", mantik="K6 eşleştirme", **V("V12")))
    S.append(Q("K", ["görselli", "metin", "olumsuz"], "resim", D02 + "\n\n<b>Aşağıdakilerden hangisi akıcı okuma için uygun bir ortamın özelliği <u>değildir</u>?</b>",
      ["Televizyonun açık olması", "Masanın iyi aydınlatılmış olması", "Ortamın sessiz olması", "Kitabın rahatça konabileceği bir masa olması"], "A",
      "Akıcı okuma için ortam aydınlık, sessiz ve düzenli olmalıdır.", "1. resimdeki ortam lambalı ve sessizdir. 2. resimdeki açık televizyon dikkati dağıtır.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: aydınlık ortam uygundur.", "C": "Doğru görünen yanlış sanma: sessiz ortam uygundur.", "D": "Doğru görünen yanlış sanma: masa okumayı kolaylaştırır."}, beceri="okuma ortamı", mantik="K3 olumsuz", **V("V02")))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Kaan, cuma günü sınıfa bir şiir okuyacak. Prova için okumasını kaydedip dinledi ve iki sorun fark etti: Şiiri çok hızlı okuyordu ve dizelerin sonunda hiç durmuyordu.\n\n<b>Kaan için en uygun çalışma planı aşağıdakilerden hangisidir?</b>",
      ["Dizelerin sonunu işaretleyip buralarda durarak, daha yavaş ve her gün birkaç kez yeniden okumak", "Şiiri ezberleyip cuma gününe kadar hiç okumadan beklemek", "Şiiri daha da hızlı okuyarak kısa sürede bitirmeye çalışmak", "Şiiri yalnızca sessiz okuyup sınıfta da sessiz okumak"], "A",
      "Fark edilen okuma sorunları, hedefe yönelik tekrarlı okumayla giderilir.", "Kaan'ın sorunları hız ve duraklamadır. Durulacak yerleri işaretlemek, yavaşlamak ve her gün tekrar okumak iki sorunu da çözer.", "En uygun plan A'dır.",
      {"B": "Eksik adım: okumadan beklemek sorunları gidermez.", "C": "Ters ilişki: hızlı okumak sorunu büyütür.", "D": "Ters ilişki: şiir sınıfa sesli okunacaktır."}, beceri="okuma planı", mantik="Tip3k karar", baglam=False))
    S.append(Q("O", ["grafikli", "metin"], "grafik", G10 + "\n\n<b>Ali hangi haftada Zeynep'ten daha az hata yapmıştır?</b>",
      ["4. hafta", "1. hafta", "2. hafta", "3. hafta"], "A",
      "Gruplanmış sütun grafikte iki öğrencinin sütunları her haftada karşılaştırılır.", "Ali'nin hataları 9, 7, 6, 3; Zeynep'inkiler 5, 5, 4, 4'tür. Yalnız 4. haftada Ali (3), Zeynep'ten (4) az hata yapmıştır.", "Doğru cevap 4. haftadır.",
      {"B": "Veri okuma hatası: 1. haftada Ali 9, Zeynep 5 hata yapmıştır.", "C": "Veri okuma hatası: 2. haftada Ali 7, Zeynep 5 hata yapmıştır.", "D": "Veri okuma hatası: 3. haftada Ali 6, Zeynep 4 hata yapmıştır."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("V10")))
    S.append(Q("Z", ["metin", "görüş"], "metin", "Öğretmen, \"Akıcı okuyan biri nasıl okur?\" diye sordu. Üç öğrenci şöyle cevap verdi:\nSelin: \"Sözcükleri tek tek değil, anlamlı gruplar hâlinde okur.\"\nKerem: \"Metni anlamı bozmayacak bir hızda okur; ne çok yavaş ne çok hızlı okur.\"\nAda: \"Hiç hata yapmamak için her sözcüğü hecelerine ayırarak okur.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Kerem", "Yalnız Kerem", "Kerem ve Ada", "Selin, Kerem ve Ada"], "A",
      "Akıcı okumada sözcükler anlamlı gruplar hâlinde, uygun hızda ve heceleme yapılmadan okunur.", "Selin ve Kerem akıcı okumayı doğru anlatır. Heceleyerek okumak akıcılığı bozar; Ada'nın sözü yanlıştır.", "Doğru söyleyenler Selin ve Kerem'dir.",
      {"B": "Eksik adım: Selin'in sözü de doğrudur.", "C": "Karıştırılan kavram: heceleyerek okumak akıcı değildir.", "D": "Karıştırılan kavram: Ada'nın sözü yanlıştır."}, beceri="akıcı okuma kavramı", mantik="K13 görüş değerlendirme", sabit_sira=True, baglam=False))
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
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_O2", baslik_konu="Akıcı Okuma")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
