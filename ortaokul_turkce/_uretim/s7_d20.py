"""7 · T.D.7.20 · Dinlediğinden söz varlığını geliştirme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.20"; MET = "Dinlediğinden/izlediğinden hareketle söz varlığını geliştirmeye yönelik çözümleme yapabilme"
H = "1. Tema · 3-4. hafta · söz varlığı"
ETIKETLI = {}
TARIF = {
 "V01": "Elif sesli sözlükte \"pusula\"yı dinliyor.", "V02": "Can'ın kocaman kulağı: kulak kesilmek.", "V03": "Dürbün, pusula, harita, teleskop kelime kartları.",
 "V04": "Eş anlamlı (okul) ve zıt anlamlı (dolu-boş) resimler.", "V05": "Deniz kelime ağı.", "V06": "Kerem'in kocaman gülümsemesi: ağzı kulaklarına varmak.",
 "G01": "Sütun grafik: haftalık öğrenilen yeni kelime sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.20/"
bar(GK + "T7_D20_G01.png", ["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [5, 8, 8, 13], "Elif'in dinlediklerinden öğrendiği yeni kelime sayısı", 14, "Kelime sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "Elif kulaklıkla telefondaki bir sesli sözlük uygulamasını dinlemektedir; ekranda arama çubuğu, altında hoparlör simgesi ve ses dalgası, örnek resim kutusunda bir pusula vardır.",
"V02": "Can radyodan gelen sese doğru dönmüştür; kulağı kocaman çizilmiştir, gözleri radyodadır.",
"V03": "bir belgeselden öğrenilen yeni kelimeler için hazırlanmış dört kart vardır; kartlardaki resimler dürbün, pusula, harita rulosu ve teleskoptur; kartların alt yarısı boş satırlıdır.",
"V04": "solda yan yana iki aynı okul binası resmi ve aralarında eşittir işareti vardır; sağda ayrı bir kutuda dolu ve boş iki bardak ile aralarında zıt yönlü oklar bulunur.",
"V05": "ortada boş bir oval ve çevresinde gemi, balık, kıyı, buharlı gemi, kum ve dürbün resimlerinden oluşan bir kelime ağı vardır.",
"V06": "Kerem'in başının yanında kulaktan kulağa uzanan kocaman bir gülümseme çizilmiştir; boynunda madalya vardır.",
}.items()}
ILKE = "Dinleyici; dinlediklerinde geçen yeni kelime, deyim ve kavramları belirleyip anlamlarını öğrenir, eş ve zıt anlamlılarını, ilişkili kelimeleri bularak söz varlığını geliştirir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığı", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", GT + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığı", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığı", mantik=mantik, **k)
GT = "Grafikte Elif'in dört hafta boyunca dinlediği podcast ve belgesellerden öğrendiği yeni kelime sayıları verilmiştir. Elif, 3. haftadan sonra yeni kelimeleri kartlara yazıp cümlede kullanmaya başlamıştır.\n\n"
S = []
S.append(q("K", ["araç"], "V01", "", "<b>Elif'in kullandığı uygulamanın söz varlığını geliştirmeye en önemli katkısı hangisidir?</b>",
  ["Kelimenin anlamını, söylenişini ve örnek resmini bir arada sunması", "Müzik dinlemeyi kolaylaştırması", "Kelimeleri saymayı sağlaması", "Telefonun şarjını korumak"], "Sesli sözlük.",
  {"B": "Yok.", "C": "Yok.", "D": "İlgisiz."}, "K1 sesli sözlük"))
S.append(q("O", ["söyleniş"], "V01", "", "<b>Hoparlör simgesi Elif'e hangi konuda yardımcı olur?</b>",
  ["Kelimenin doğru telaffuzunu öğrenme", "Kelimenin yazımını değiştirme", "Kelimenin eş anlamlısını bulma", "Kelimenin kökenini öğrenme"], "Ses.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K2 telaffuz"))
S.append(q("K", ["deyim"], "V02", "", "<b>Görselde anlatılan deyim hangisidir?</b>",
  ["Kulak kesilmek", "Kulak asmamak", "Kulağına küpe olmak", "Kulaktan dolma"], "Dikkatle dinleme.",
  {"B": "Ters.", "C": "Ders almak.", "D": "Duyma bilgisi."}, "K3 deyim tanıma"))
S.append(q("Z", ["kullanım"], "V02", "", "<b>Bu deyim aşağıdaki cümlelerin hangisinde doğru anlamda kullanılmıştır?</b>",
  ["\"Maçın son dakikasında herkes radyonun başında kulak kesildi.\"", "\"Arkadaşının uyarılarına kulak kesildi, hiç dinlemedi.\"", "\"Soğuktan kulakları kesildi.\"", "\"Kulak kesilince doktora gitti.\""], "Pür dikkat.",
  {"B": "Ters anlam.", "C": "Gerçek.", "D": "Gerçek."}, "K4 deyim kullanımı"))
S.append(q("O", ["kavram alanı"], "V03", "", "<b>Kartlardaki kelimelerin ortak kavram alanı hangisidir?</b>",
  ["Yön bulma ve gözlem araçları", "Mutfak eşyaları", "Spor malzemeleri", "Müzik aletleri"], "Dürbün, pusula, harita, teleskop.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K5 kavram alanı"))
S.append(q("Z", ["öncüllü"], "V03", "I. Kartların boş satırlarına kelimenin anlamı yazılabilir.\nII. Boş satırlara kelimenin geçtiği bir örnek cümle yazılabilir.\nIII. Kartlar, kelimelerin unutulmasını kolaylaştırır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III ters.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K6 öncüllü kelime kartı"))
S.append(q("K", ["eş-zıt"], "V04", "", "<b>Görseldeki iki kutu sırasıyla hangi anlam ilişkilerini göstermektedir?</b>",
  ["Eş anlamlılık – Zıt anlamlılık", "Zıt anlamlılık – Eş anlamlılık", "Eş seslilik – Eş anlamlılık", "Zıt anlamlılık – Eş seslilik"], "= ve ⇄.",
  {"B": "Ters.", "C": "Yanlış.", "D": "Yanlış."}, "K7 anlam ilişkisi"))
S.append(q("O", ["örnek"], "V04", "", "<b>Görseldeki kutulara uygun kelime çiftleri hangisinde birlikte verilmiştir?</b>",
  ["okul–mektep / dolu–boş", "okul–öğrenci / dolu–taşkın", "mektep–sınıf / boş–bardak", "okul–ev / dolu–ağır"], "Eş + zıt.",
  {"B": "İlişki yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K8 çift örnek"))
S.append(q("K", ["kelime ağı"], "V05", "", "<b>Kelime ağının ortasındaki boş ovale yazılması gereken kelime hangisidir?</b>",
  ["Deniz", "Orman", "Şehir", "Dağ"], "Gemi, balık, kıyı, kum.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K9 ağ merkezi"))
S.append(q("Z", ["genişletme"], "V05", "", "<b>Bu kelime ağına eklenebilecek en uygun yeni kelime grubu hangisidir?</b>",
  ["Dalga, martı, deniz feneri", "Çam, ayı, çadır", "Kar, kayak, zirve", "Trafik, otobüs, kaldırım"], "Aynı alan.",
  {"B": "Orman.", "C": "Dağ.", "D": "Şehir."}, "K10 ağı genişletme"))
S.append(q("O", ["deyim anlamı"], "V06", "", "<b>Görselde anlatılan deyim ve anlamı hangisidir?</b>",
  ["Ağzı kulaklarına varmak: çok sevinmek", "Ağzı açık kalmak: çok şaşırmak", "Ağzına bakmak: birinin sözünü dikkatle dinlemek", "Ağzı kulaklarına varmak: çok yorulmak"], "Kocaman gülümseme, madalya.",
  {"B": "Görsel gülümseme.", "C": "Yok.", "D": "Anlam yanlış."}, "K11 deyim-anlam"))
S.append(gr("K", ["sütun"], "<b>Grafiğe göre Elif'in en çok yeni kelime öğrendiği hafta hangisidir?</b>",
  ["4. hafta", "1. hafta", "2. hafta", "3. hafta"], "13.", {"B": "5.", "C": "8.", "D": "8."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Elif dört haftada toplam kaç yeni kelime öğrenmiştir?</b>",
  ["34", "26", "21", "13"], "5+8+8+13.", {"B": "Yanlış.", "C": "İlk üç.", "D": "Tek hafta."}, "K13 grafik toplam"))
S.append(gr("Z", ["neden"], "<b>Grafik ve verilen bilgi birlikte düşünüldüğünde hangi çıkarım yapılabilir?</b>",
  ["Kelimeleri kartlara yazıp cümlede kullanmak, öğrenilen kelime sayısını artırmıştır.", "2. ve 3. haftalarda Elif hiç kelime öğrenmemiştir.", "Elif'in kelime öğrenme hızı giderek azalmıştır.", "Kelime kartları öğrenmeyi yavaşlatmıştır."], "8→13.",
  {"B": "8 öğrendi.", "C": "Ters.", "D": "Ters."}, "K14 grafik + bilgi"))
S.append(t("K", ["bağlamdan"], "\"Belgeselden: 'Bu küçük kuşlar, kış gelmeden binlerce kilometre öteye <u>göç eder</u>; ilkbaharda yuvalarına döner.'\"\n\n<b>Altı çizili ifadenin eş anlamlısı olarak kullanılabilecek söz hangisidir?</b>",
  ["Yurt değiştirmek", "Yuva yapmak", "Kış uykusuna yatmak", "Avlanmak"], "Anlam.", {"B": "Yanlış.", "C": "Yanlış.", "D": "Yanlış."}, "K15 eş anlamlı ifade"))
S.append(t("O", ["deyim"], "\"Röportajdan: 'Yarışmayı kazandığımızı duyunca <u>havalara uçtum</u>.'\"\n\n<b>Altı çizili deyimin anlamına en yakın ifade hangisidir?</b>",
  ["Çok sevinmek", "Uçağa binmek", "Çok korkmak", "Yorulmak"], "Deyim.", {"B": "Gerçek.", "C": "Ters.", "D": "Yanlış."}, "K16 deyim anlamı"))
S.append(t("Z", ["öncüllü"], "\"Dinlenen metin: 'Yaşlı balıkçı, <u>engin</u> denize bakarak <u>sükûnet</u> içinde ağlarını onardı.'\"\n\nI. \"engin\" kelimesi \"geniş, uçsuz bucaksız\" anlamındadır.\nII. \"sükûnet\" kelimesinin eş anlamlısı \"sessizlik, huzur\"dur.\nIII. \"engin\" kelimesinin zıt anlamlısı \"derin\"dir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yanlış (dar).", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K17 öncüllü anlam"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi dinlediklerinden yararlanarak söz varlığını geliştirmek için en etkili yolu izlemiştir?</b>",
  ["Ayşe, belgeselde duyduğu yeni kelimeleri not aldı, anlamlarını sözlükten kontrol etti ve her birini kendi cümlelerinde kullandı.", "Can, belgeseli izlerken bilmediği kelimeleri atlayıp yalnızca görüntülere odaklandı.", "Ali, duyduğu yeni kelimeleri ezberlemeye çalıştı ama anlamlarına bakmadı.", "Defne, yeni kelimeleri yalnızca bir kez duymakla yetindi."], "Not-anlam-kullanım.",
  {"B": "Atlıyor.", "C": "Anlam yok.", "D": "Pekiştirme yok."}, "K18 etkili yol"))
S.append(t("K", ["ikileme"], "\"Bir radyo hikâyesinden: 'Çocuklar bahçede <u>koşa koşa</u> oynuyor, <u>ara sıra</u> çeşmeden su içiyordu.'\"\n\n<b>Altı çizili söz gruplarının ortak özelliği hangisidir?</b>",
  ["İkileme olmaları", "Deyim olmaları", "Atasözü olmaları", "Zıt anlamlı olmaları"], "İkileme.", {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 ikileme"))
S.append(t("Z", ["terim"], "\"Bir bilim programından: 'Yanardağdan çıkan erimiş kayaya magma denir; magma yeryüzüne çıktığında lav adını alır.'\"\n\n<b>Programı dinleyen bir öğrencinin bu bilgiden yararlanarak kuracağı doğru cümle hangisidir?</b>",
  ["\"Yanardağdan dışarı akan lavlar köyün yakınına kadar ulaştı.\"", "\"Yerin derinliklerindeki lavlar henüz yüzeye çıkmadı.\"", "\"Magma, yeryüzünde soğuyarak akan sıvıdır.\"", "\"Lav, yer altındaki erimiş kayaya verilen addır.\""], "Terimin doğru kullanımı.",
  {"B": "Yer altında magma.", "C": "Yüzeyde lav.", "D": "Ters."}, "K20 terim kullanımı"))
O = []
O.append(M("K", "resim", R + D["V02"].strip(),
  [("a", "Görselde anlatılan deyimi ve anlamını yazınız.", "Kulak kesilmek: dikkatle dinlemek", 6),
   ("b", "Bu deyimi kendi kurduğunuz bir cümlede kullanınız.", "Öğretmen sonucu açıklarken hepimiz kulak kesildik.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V02")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Kartlardaki dört kelimeyi yazıp ortak kavram alanını belirtiniz.", "Dürbün, pusula, harita, teleskop; gözlem/yön bulma araçları", 6),
   ("b", "\"pusula\" kartı için bir tanım ve örnek cümle yazınız.", "Yön gösteren alet; Kaşifler pusulayla yollarını buldu.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Kelime ağının merkezine gelecek kelimeyi yazınız.", "Deniz", 6),
   ("b", "Ağa eklenebilecek üç yeni kelime yazınız.", "Dalga, martı, liman", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", GT + "Değerler: 1. hafta 5, 2. hafta 8, 3. hafta 8, 4. hafta 13.",
  [("a", "Kartlarla çalışmaya başlamadan önceki ve sonraki haftalık değişimi yazınız.", "3. haftadan 4. haftaya 5 artış; öncesinde 2. ve 3. hafta aynı", 5),
   ("b", "Elif'in yöntemini geliştirmek için bir öneri yazınız.", "Kelimeleri tekrar etmek, kelime ağı kurmak vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Son zamanlarda dinlediğiniz ya da izlediğiniz bir belgesel, podcast veya haberi düşününüz. Bu içerikten öğrendiğiniz yeni kelimelerle bir \"kelime defteri sayfası\" hazırlayınız. Sayfanızda en az dört yeni kelime ya da deyimi; anlamı, eş ya da zıt anlamlısı ve kendi kurduğunuz bir örnek cümleyle birlikte yazınız. Sonra bu kelimelerden en az üçünü kullanarak beş-altı cümlelik kısa bir paragraf oluşturunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört kelime/deyim: anlam (12), eş/zıt anlamlı (8), örnek cümle (12); paragrafta üç kelimenin doğru kullanımı (15); yazım (6).", "Sayfa yok.",
  puan=53, beklenen="Yeni kelimeleri anlam, ilişki ve örnekle kaydeden ve paragrafta kullanan çalışma.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D20", "Söz Varlığı", S, O, kok)
