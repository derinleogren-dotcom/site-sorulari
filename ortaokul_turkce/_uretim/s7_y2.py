"""7 · T.Y.7.2 · Yazma strateji, yöntem ve teknikleri · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.2"; MET = "Yazma strateji, yöntem ve tekniklerine yönelik seçimlerini yönetebilme"
H = "1. Tema · 1-6. hafta · yazma strateji ve teknikleri"
ETIKETLI = {}
TARIF = {
 "V01": "Zihin haritası: okul merkezde, dört dal.", "V02": "Serbest yazma: 5 dakika, Defne durmadan yazıyor.",
 "V03": "Beyin fırtınası panosu: yapışkan notlar, üçü seçilmiş.", "V04": "5N1K yazma kâğıdı: üç satır dolu, üçü boş.",
 "V05": "Örnek mektup inceleme; Elif'in taslağı.", "V06": "Parkta gözlem notları alan Yusuf.",
 "V07": "Dört şema: balık kılçığı, Venn, zaman çizgisi, kavram haritası.",
 "G01": "Sütun grafik: kullanılan yazma tekniği.", "G02": "Sütun grafik: teknik başına yazılan fikir sayısı.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.2/"
bar(GK + "T7_Y2_G01.png", ["Zihin haritası", "Beyin fırtınası", "Serbest yazma", "5N1K"], [10, 8, 4, 8], "Sınıfın en çok kullandığı hazırlık tekniği", 12, "Öğrenci")
bar(GK + "T7_Y2_G02.png", ["Plansız", "Zihin haritası", "Beyin fırtınası"], [3, 9, 12], "10 dakikada üretilen fikir sayısı", 14, "Fikir")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir zihin haritası vardır: ortada okul simgesi; dört dalda kitap, futbol topu, iki arkadaş ve öğretmen resimleri bulunmaktadır.",
"V02": "masada beş dakikaya ayarlı bir kum saati ve kronometre vardır; Defne durmadan yazmaktadır; kâğıtta kesintisiz satırlar vardır ve silgi hiç kullanılmamıştır.",
"V03": "bir panoya gelişigüzel yapıştırılmış renkli yapışkan notlar vardır (ağaç, güneş paneli, bisiklet, çöp kutusu, su damlası, kuş); bunlardan üçü kalın daireyle seçilmiştir.",
"V04": "bir yazı kâğıdının sol kenarında alt alta altı soru simgesi (kim, nerede, ne zaman, ne, nasıl, neden) ve karşılarında satırlar vardır; üç satır doldurulmuş, üçü boştur.",
"V05": "masada iki sayfa açıktır: solda bölümleri renkli işaretlerle ayrılmış örnek bir mektup (hitap, paragraflar, imza), sağda Elif'in aynı bölümlere göre yazmaya başladığı taslak vardır.",
"V06": "parkta bankta oturan Yusuf çevresini izleyip not defterine kuş, ağaç, kedi ve çocuk gibi küçük çizimler ve notlar almaktadır.",
"V07": "dört şema vardır: 1 balık kılçığı (neden-sonuç), 2 iki daireli Venn (karşılaştırma), 3 zaman çizgisi (sıralama), 4 kavram haritası (betimleme/ilişkilendirme).",
}.items()}
ILKE = "Yazar; amaç, konu ve metin türüne göre zihin haritası, beyin fırtınası, serbest yazma, 5N1K, gözlem, örnek metin inceleme ve grafik düzenleyiciler gibi teknikleri seçip yönetir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazma tekniği", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazma tekniği-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazma tekniği", mantik=mantik, **k)
S = []
S.append(q("K", ["teknik"], "V01", "", "<b>Görselde hangi yazmaya hazırlık tekniği kullanılmıştır?</b>",
  ["Zihin haritası", "Serbest yazma", "Gözlem", "Zaman çizgisi"], "Merkez + dallar.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K1 zihin haritası"))
S.append(q("O", ["işlev"], "V01", "", "<b>Bu tekniğin yazara en önemli katkısı hangisidir?</b>",
  ["Konuyla ilgili alt başlıkları ve fikirleri ilişkili biçimde görmesini sağlar.", "Yazım yanlışlarını düzeltir.", "Yazıyı hızlıca yayımlar.", "Yazının sayfa düzenini belirler."], "Fikirleri düzenleme.",
  {"B": "Sonraki basamak.", "C": "İlgisiz.", "D": "İlgisiz."}, "K2 işlev"))
S.append(q("K", ["teknik"], "V02", "", "<b>Defne'nin kullandığı teknik ve temel kuralı hangisidir?</b>",
  ["Serbest yazma: belirli bir sürede durmadan, düzeltme yapmadan yazmak", "Zihin haritası: fikirleri dallara ayırmak", "Gözlem: çevreyi izleyip not almak", "5N1K: soruları yanıtlamak"], "Süre, kesintisiz satır, kullanılmayan silgi.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K3 serbest yazma"))
S.append(q("O", ["öncüllü"], "V03", "I. Panoda beyin fırtınası tekniği uygulanmıştır.\nII. Bu teknikte önce fikirler eleştirilmeden toplanır, sonra seçilir.\nIII. Daire içine alınan notlar yazıda kullanılmayacak fikirlerdir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Seçilen notlar kullanılacak.",
  {"B": "Ters yorum.", "C": "III yanlış.", "D": "III yanlış."}, "K4 beyin fırtınası", sabit_sira=True))
S.append(q("O", ["5N1K"], "V04", "Doldurulan satırlar: kim, nerede, ne zaman.\n\n", "<b>Yazarın olayı eksiksiz anlatabilmesi için hangi soruları da yanıtlaması gerekir?</b>",
  ["Ne, nasıl, neden", "Kim, nerede, ne zaman", "Yalnızca neden", "Hiçbiri; yazı tamamdır"], "Altı sorudan üçü eksik.",
  {"B": "Zaten yanıtlanmış.", "C": "Eksik.", "D": "Ters yorum."}, "K5 eksik 5N1K"))
S.append(q("Z", ["model metin", "uzun şıklı"], "V05", "", "<b>Elif'in kullandığı yöntemin yazısına en önemli katkısı hangisidir?</b>",
  ["Örnek metnin bölümlerini inceleyerek yazacağı türün yapısını doğru biçimde kurmasını sağlar.", "Örnek metni aynen kopyalayarak hızlıca ve hatasız bir yazı ortaya koymasını sağlar.", "Yazısını hiç planlamadan, yalnızca aklına gelenleri sırayla yazmasına olanak verir.", "Yazısına ait yazım yanlışlarını, örnek metindeki sözcüklerle karşılaştırarak bulmasını sağlar."], "Model metin → tür yapısı.",
  {"B": "Kopyalama değildir.", "C": "Ters yorum.", "D": "Dar kapsam."}, "K6 model metin"))
S.append(q("K", ["gözlem"], "V06", "", "<b>Yusuf'un bu çalışması en çok hangi tür yazıya hazırlık için uygundur?</b>",
  ["Parkı betimleyen bir yazı", "Bilimsel bir makale", "Bir dilekçe", "Bir haber başlığı"], "Gözlem → betimleme.",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Uyumsuz."}, "K7 gözlem-tür"))
S.append(q("O", ["eşleştirme"], "V07", "Kerem \"Okulumuzdaki çöp sorununun nedenleri ve sonuçları\" konulu bir yazı hazırlayacaktır.\n\n", "<b>Kerem'in yazısını planlarken hangi şemayı seçmesi en uygundur?</b>",
  ["1 (balık kılçığı)", "2 (Venn)", "3 (zaman çizgisi)", "4 (kavram haritası)"], "Neden-sonuç.",
  {"B": "Karşılaştırma şeması.", "C": "Sıralama şeması.", "D": "Betimleme şeması."}, "K8 şema seçimi"))
S.append(q("Z", ["öncüllü"], "V07", "I. Zeynep \"Atatürk'ün hayatı\" konulu yazısını planlarken 3. şemayı seçmiştir.\nII. Can \"Kedi ve köpek\" konulu karşılaştırma yazısında 2. şemayı seçmiştir.\nIII. Elif \"Okul bahçemiz\" konulu betimleme yazısında 1. şemayı seçmiştir.\n\n", "<b>Hangi öğrencilerin seçimi yazı türüne uygundur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Betimlemeye kavram haritası uyar.",
  {"B": "Ters eşleme.", "C": "III yanlış.", "D": "III yanlış."}, "K9 seçim öncül", sabit_sira=True))
S.append(g("O", ["öncüllü"], "G01", "Grafikte bir sınıftaki 30 öğrencinin yazmaya hazırlanırken en çok kullandığı teknik verilmiştir: zihin haritası 10, beyin fırtınası 8, serbest yazma 4, 5N1K 8.\n\nI. En çok tercih edilen teknik zihin haritasıdır.\nII. Beyin fırtınası ile 5N1K'yı tercih edenlerin sayısı eşittir.\nIII. Serbest yazmayı tercih edenler sınıfın yarısıdır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "4 ≠ 15.",
  {"B": "Hesap hatası.", "C": "III yanlış.", "D": "III yanlış."}, "K10 grafik-tercih", sabit_sira=True))
S.append(g("Z", ["bağlam"], "G02", "Bir deneyde öğrencilerin 10 dakikada ürettikleri fikir sayısı karşılaştırılmıştır: plansız 3, zihin haritası 9, beyin fırtınası 12.\n\n<b>Grafikten çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Hazırlık teknikleri kullanmak, yazı için üretilen fikir sayısını artırmaktadır.", "Plansız yazanlar en çok fikri üretmiştir.", "Zihin haritası, beyin fırtınasından daha çok fikir üretmiştir.", "Teknik kullanmak fikir sayısını etkilememektedir."], "3 < 9 < 12.",
  {"B": "Ters okuma.", "C": "9 < 12.", "D": "Ters yorum."}, "K11 grafik-fikir"))
S.append(t("K", ["teknik"], "\"Elif, yazacağı konu hakkında aklına gelen her şeyi beş dakika boyunca hiç durmadan ve düzeltmeden yazdı; sonra bu yazının içinden işine yarayacak fikirleri seçti.\"\n\n<b>Elif hangi tekniği kullanmıştır?</b>",
  ["Serbest yazma", "Gözlem", "5N1K", "Model metin inceleme"], "Süre + durmadan.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K12 tarif-teknik"))
S.append(t("O", ["seçim"], "\"Can, okulda yaşanan bir olayı haber metni olarak yazacaktır.\"\n\n<b>Can'ın hazırlık için seçmesi gereken en uygun teknik hangisidir?</b>",
  ["5N1K soruları", "Serbest yazma", "Venn şeması", "Kavram haritası"], "Haber = 5N1K.",
  {"B": "Uygun değil.", "C": "Karşılaştırma için.", "D": "Betimleme için."}, "K13 tür-teknik"))
S.append(t("Z", ["öncüllü"], "\"(I) Defne, ninesinin köyünü anlatacağı yazı için köydeki sesleri, kokuları ve renkleri not etti. (II) Ali, iki farklı spor dalını anlatacağı yazı için benzerlikleri ve farklılıkları iki sütuna yazdı. (III) Zeynep, bir bilim insanının hayatını anlatacağı yazı için önemli olayları yıllara göre sıraladı.\"\n\n<b>Numaralanmış cümlelerde sırasıyla hangi teknikler kullanılmıştır?</b>",
  ["Gözlem/duyu notları – karşılaştırma tablosu – zaman çizgisi", "Zaman çizgisi – gözlem – karşılaştırma tablosu", "Serbest yazma – 5N1K – beyin fırtınası", "Karşılaştırma – zaman çizgisi – gözlem"], "Duyular, iki sütun, yıllar.",
  {"B": "Sıra hatası.", "C": "Teknik karıştırma.", "D": "Sıra hatası."}, "K14 üç öğrenci"))
S.append(t("O", ["uzun şıklı"], "\"Ali beyin fırtınasıyla yirmi fikir buldu ama yazısına başlayamadı; fikirlerin hangisinin önemli olduğunu ve nasıl sıralanacağını bilmiyordu.\"\n\n<b>Ali'nin bu sorunu çözmek için izlemesi gereken en uygun yol hangisidir?</b>",
  ["Fikirleri konuya ve amaca göre eleyip seçerek bir zihin haritası ya da ana hat planıyla düzenlemek", "Yeniden beyin fırtınası yaparak yirmi fikre daha ulaşmaya çalışmak ve hepsini yazıya koymak", "Fikirlerin tamamını yazıya, aklına geldiği sırayla ve hiçbirini atlamadan aktarmak", "Bu konuyu bırakıp hiçbir hazırlık yapmadan başka bir konuda yazmaya başlamak"], "Seçme + düzenleme.",
  {"B": "Sorunu büyütme.", "C": "Düzensizlik.", "D": "Kaçınma."}, "K15 strateji değişimi"))
S.append(t("K", ["amaç"], "<b>Yazar, yazma tekniğini seçerken öncelikle neyi göz önünde bulundurmalıdır?</b>",
  ["Yazının amacını ve türünü", "Kâğıdın rengini", "Kalemin türünü", "Arkadaşlarının seçtiği tekniği"], "Amaç-tür uyumu.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "Bağımsız seçim."}, "K16 seçim ölçütü"))
S.append(t("Z", ["bağlam"], "\"Zeynep ilk kez bir dilekçe yazacaktır ve bu türün nasıl yazıldığını bilmemektedir.\"\n\n<b>Zeynep'in kullanması gereken en uygun yöntem hangisidir?</b>",
  ["Örnek dilekçeleri inceleyip bölümlerini belirlemek", "Serbest yazma yapmak", "Beyin fırtınasıyla fikir toplamak", "Parkta gözlem yapmak"], "Bilinmeyen tür → model metin.",
  {"B": "Tür bilgisi vermez.", "C": "Tür bilgisi vermez.", "D": "İlgisiz."}, "K17 model-dilekçe"))
S.append(t("O", ["yönetim"], "\"Can, zihin haritasıyla plan yaparken haritanın çok dağınık olduğunu fark etti ve ana fikirleri numaralandırarak bir sıralama listesine dönüştürdü.\"\n\n<b>Can'ın bu davranışı neyi gösterir?</b>",
  ["Tekniğin işe yaramadığını fark edince yöntemini uyarladığını", "Plan yapmayı bıraktığını", "Yazısını yayımladığını", "Konusunu değiştirdiğini"], "Uyarlama.",
  {"B": "Ters yorum.", "C": "İlgisiz.", "D": "Dayanaksız."}, "K18 uyarlama"))
S.append(q("K", ["teknik"], "V03", "Panodaki notlar, \"Çevreyi koruyalım\" konusu için sınıfça aklına gelen düşüncelerin eleştirilmeden yazılmasıyla oluşmuştur.\n\n", "<b>Bu çalışmada kullanılan teknik hangisidir?</b>",
  ["Beyin fırtınası", "Zaman çizgisi", "Model metin inceleme", "Venn şeması"], "Grup + eleştirmeden.",
  {"B": "Teknik karıştırma.", "C": "Teknik karıştırma.", "D": "Teknik karıştırma."}, "K19 grup tekniği"))
S.append(t("Z", ["uzun şıklı"], "\"Okul gazetesi için 'Teknolojinin hayatımıza etkileri' konulu bir yazı hazırlanacaktır.\"\n\n<b>Bu yazı için yapılan teknik seçimlerinden hangisi en uygun sıralamadır?</b>",
  ["Önce beyin fırtınasıyla etkileri toplamak, sonra olumlu-olumsuz olarak iki sütunlu tabloya ayırmak, ardından ana hat planı yapmak", "Önce yazıyı temize çekmek, ardından beyin fırtınası yapmak, en son konuyu belirlemek", "Hiç hazırlık yapmadan yazmaya başlamak, yazının sonunda zihin haritası çizmek", "Önce yazıyı yayımlamak, sonra örnek metin incelemek, en son plan yapmak"], "Fikir topla → sınıfla → planla.",
  {"B": "Ters sıra.", "C": "Plansızlık.", "D": "Ters sıra."}, "K20 teknik zinciri"))
O = []
O.append(M("K", "resim", R + D["V07"].strip(),
  [("a", "Her şemanın hangi yazı amacına uygun olduğunu yazınız.", "1 neden-sonuç, 2 karşılaştırma, 3 sıralama/olay, 4 betimleme", 6),
   ("b", "\"Okul servisi ile yürüyerek gelmek\" konusu için hangi şemayı seçeceğinizi gerekçesiyle yazınız.", "2 Venn; karşılaştırma", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Eşleştirme yapılmamış.", **W("V07")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Boş kalan üç soruyu yazınız.", "Ne, nasıl, neden", 6),
   ("b", "Okulunuzda geçen bir olay için altı soruyu yanıtlayan kısa notlar yazınız.", "Altı yanıt", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sorular yazılmamış.", **W("V04")))
O.append(M("O", "metin", "\"Ali beyin fırtınasıyla yirmi fikir buldu ama yazısına başlayamadı; fikirlerin hangisinin önemli olduğunu ve nasıl sıralanacağını bilmiyordu.\"",
  [("a", "Ali'nin sorununu yazınız.", "Fikirleri seçip düzenleyemedi", 6),
   ("b", "Ali'ye iki aşamalı bir çözüm önerisi yazınız.", "Eleme/seçme ve plan/zihin haritasıyla düzenleme", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sorun belirlenmemiş."))
O.append(M("Z", "grafik", "Bir deneyde öğrencilerin 10 dakikada ürettikleri fikir sayısı karşılaştırılmıştır: plansız 3, zihin haritası 9, beyin fırtınası 12.",
  [("a", "En verimli tekniği ve plansız yazmaya göre farkını yazınız.", "Beyin fırtınası; 9 fikir fazla", 5),
   ("b", "Grafiğe dayanarak arkadaşınıza bir öneri yazınız.", "Yazmadan önce teknik kullanma önerisi", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G02")))
O.append(M("Z", "metin", "\"Okulumuz Daha Yeşil Olabilir\" konulu bir yazı hazırlayacaksınız. Önce iki farklı hazırlık tekniği (ör. beyin fırtınası ve zihin haritası) uygulayıp çıktılarını gösteriniz. Ardından bu hazırlığa dayanarak en az 8 cümlelik yazınızı yazınız. Son olarak hangi tekniğin size daha çok yardımcı olduğunu ve nedenini açıklayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki tekniğin doğru uygulanması (her biri 8) 16; yazının hazırlığa dayanması 10; yazının niteliği (en az 8 cümle) 12; tekniğin değerlendirilmesi 7; yazım-noktalama 8.", "Hazırlık ve yazı yok.",
  puan=53, beklenen="İki hazırlık tekniğinin çıktısı, buna dayalı en az 8 cümlelik yazı ve teknik değerlendirmesi.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y2", "Yazma Strateji ve Teknikleri", S, O, kok)
