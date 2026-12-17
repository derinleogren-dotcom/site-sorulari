"""8 · T.8.3.7 · Söz sanatları."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.7"; MET = "Metindeki söz sanatlarını tespit eder."; H = "1. Tema · söz sanatları"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Benzetme (teşbih): bir varlığı bir özellik yönünden daha güçlü bir varlığa benzetmek. Kişileştirme (teşhis): insana ait özellikleri insan dışı varlıklara vermek. Konuşturma (intak): insan dışı varlıkları konuşturmak. Karşıtlık (tezat): karşıt kavramları bir arada kullanmak. Abartma (mübalağa): bir durumu olduğundan çok büyük ya da küçük göstermek."
q, t = yapici(K, ILKE, "söz sanatları", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
SS = ["Benzetme", "Kişileştirme", "Konuşturma", "Karşıtlık", "Abartma"]
def o4(dogru, *yan): return [dogru] + list(yan)
S = []
S.append(q("K", ["fabl"], "V01", "\"Fırtına başlayınca meşe, sazlara 'Ben hiç eğilmem, sizin gibi zayıf değilim!' dedi.\"", "<b>Bu cümlede hangi söz sanatı vardır?</b>",
  ["Konuşturma", "Abartma", "Karşıtlık", "Benzetme"], "Meşe konuşuyor.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K1 konuşturma"))
S.append(q("O", ["rüzgâr"], "V02", "\"Rüzgâr, parktaki ağaçların dallarını öfkeyle sarsıyor, Zeynep'in saçlarıyla inatla oynuyordu.\"", "<b>Bu cümlede ağırlıklı olarak kullanılan söz sanatı hangisidir?</b>",
  ["Kişileştirme", "Konuşturma", "Karşıtlık", "Abartma"], "Öfke, inat.",
  {"B": "Konuşma yok.", "C": "Yok.", "D": "Yok."}, "K2 kişileştirme"))
S.append(q("Z", ["mevsim"], "V03", "\"Kışın buz kesen bank, yazın sımsıcak bir dosttu; aynı ağaç bir gün çırılçıplak, bir gün yemyeşildi.\"", "<b>Görselle de desteklenen bu cümlede öne çıkan söz sanatı hangisidir?</b>",
  ["Karşıtlık", "Konuşturma", "Benzetme", "Abartma"], "Kış-yaz, çıplak-yeşil.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K3 karşıtlık"))
S.append(q("K", ["gözyaşı"], "V04", "\"Oyuncağı kırılınca Can öyle ağladı ki gözyaşları göl oldu, ördekler yüzmeye başladı.\"", "<b>Bu cümledeki söz sanatı hangisidir?</b>",
  ["Abartma", "Karşıtlık", "Konuşturma", "Kişileştirme"], "Göl.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K4 abartma"))
S.append(q("O", ["benzetme öğeleri"], "V05", "\"Fırından yeni çıkan pide, dolunay gibi yuvarlak ve parlaktı.\"", "<b>Bu benzetmede \"benzeyen\" ve \"kendisine benzetilen\" sırasıyla hangisidir?</b>",
  ["pide – dolunay", "dolunay – pide", "fırın – pide", "pide – fırın"], "Pide benzer.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K5 benzetme öğeleri"))
S.append(q("Z", ["benzetme yönü"], "V06", "\"Karlı sokakta Defne, kış ortasında yaprak gibi titriyordu.\"", "<b>Bu benzetmede benzetme yönü (ortak özellik) hangisidir?</b>",
  ["Titremek", "Kış", "Karlı sokak", "Yaprak"], "Ortak özellik.",
  {"B": "Zaman.", "C": "Yer.", "D": "Benzetilen."}, "K6 benzetme yönü"))
S.append(q("K", ["güneş"], "V07", "\"Güneş, bulutların arkasına saklanıp çocuklarla saklambaç oynuyordu.\"", "<b>Bu cümlede güneşe verilen insana özgü davranış hangisidir?</b>",
  ["Saklambaç oynamak", "Parlamak", "Doğmak", "Isıtmak"], "Kişileştirme.",
  {"B": "Doğal.", "C": "Doğal.", "D": "Doğal."}, "K7 kişileştirme ögesi"))
S.append(q("O", ["kitaplar"], "V08", "\"Raflarda unutulan kitaplar, tozların altında küsmüştü; Zeynep birini açınca hepsi gülümsedi.\"", "<b>Bu cümleyle ilgili hangisi doğrudur?</b>",
  ["Kitaplara küsmek ve gülümsemek gibi insana özgü özellikler verilerek kişileştirme yapılmıştır.", "Kitaplar konuşturulmuştur.", "Kitaplar bir başka varlığa benzetilmiştir.", "Sayı olarak abartma yapılmıştır."], "Küsmek, gülümsemek.",
  {"B": "Konuşma yok.", "C": "Yok.", "D": "Yok."}, "K8 kişileştirme gerekçe"))
S.append(q("Z", ["balon"], "V09", "", "<b>Görseldeki konuşma balonlarına hayvanların sözleri yazılırsa metinde hangi söz sanatları birlikte oluşur?</b>",
  ["Konuşturma ve kişileştirme", "Yalnız benzetme", "Abartma ve karşıtlık", "Yalnız karşıtlık"], "Konuşan hayvan.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K9 konuşturma-kişileştirme ilişkisi"))
S.append(q("K", ["tarla"], "V10", "\"Dün susuzluktan çatlayan toprak, bugün yağmurla yemyeşil bir halıya dönmüştü; çiftçinin hüznü sevince karışmıştı.\"\n\nI. Karşıtlık\nII. Benzetme\nIII. Konuşturma", "<b>Bu cümlede numaralı söz sanatlarından hangileri vardır?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "Hüzün-sevinç; halı.",
  {"B": "Halı benzetme.", "C": "Konuşma yok.", "D": "Konuşma yok."}, "K10 öncüllü çoklu"))
S.append(q("O", ["kuyruk"], "V11", "\"İmza kuyruğu öyle uzundu ki ucu dünyanın öbür ucuna varıyordu.\"", "<b>Bu cümlede abartmanın amacı hangisidir?</b>",
  ["Kuyruktaki insan sayısının çokluğunu etkili biçimde vurgulamak", "Kuyruğun gerçek uzunluğunu ölçmek", "Emre'yi bir varlığa benzetmek", "Kitabı konuşturmak"], "Etki.",
  {"B": "Gerçek değil.", "C": "Değil.", "D": "Değil."}, "K11 abartma amacı"))
S.append(q("Z", ["sütun"], "V12", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Konuşturma, kişileştirmeden daha sık kullanılmıştır.", "En çok benzetmeye yer verilmiştir.", "Karşıtlık, abartmadan bir fazla kullanılmıştır.", "Kitapta toplam 38 söz sanatı vardır."], "3<10.",
  {"B": "14.", "C": "6-5.", "D": "14+10+3+6+5=38."}, "K12 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["bayrak"], "V13", "\"Bayrağım, göklerde nazlı nazlı dalgalanıyor, kahramanların hikâyesini rüzgâra fısıldıyordu.\"", "<b>Bu cümledeki söz sanatı hangisidir?</b>",
  ["Kişileştirme", "Karşıtlık", "Abartma", "Benzetme"], "Fısıldamak.",
  {"B": "Yok.", "C": "Yok.", "D": "Gibi yok."}, "K13 bayrak kişileştirme"))
S.append(t("O", ["gibi tuzağı"], "<b>Aşağıdakilerin hangisinde benzetme <u>yoktur</u>?</b>",
  ["Söylediğin gibi sabah erkenden yola çıktık.", "Kardeşinin yanakları elma gibi kıpkırmızıydı.", "Aslan gibi bir delikanlıydı.", "Sesi bülbül gibi güzeldi."], "Eşitlik gibi.",
  {"B": "Var.", "C": "Var.", "D": "Var."}, "K14 olumsuz gibi tuzağı"))
S.append(t("Z", ["karşıtlık"], "<b>Aşağıdaki dizelerin hangisinde karşıtlık sanatı vardır?</b>",
  ["Gülerek girdim bu yola, ağlayarak çıktım.", "Dağlar başı dumanlı, yollar uzun.", "Ay, gece gökyüzünde bir fener.", "Rüzgâr kapımı çaldı bu sabah."], "Gülmek-ağlamak.",
  {"B": "Değil.", "C": "Benzetme.", "D": "Kişileştirme."}, "K15 dizede karşıtlık"))
S.append(t("K", ["abartma"], "<b>Aşağıdakilerin hangisinde abartma vardır?</b>",
  ["Seni bin kere aradım, bir kez olsun açmadın.", "Seni iki kez aradım.", "Telefonun kapalıydı.", "Akşam yeniden ararım."], "Bin kere.",
  {"B": "Gerçek.", "C": "Değil.", "D": "Değil."}, "K16 abartma ayırt"))
S.append(t("O", ["katkı"], "\"Çınar, yüzyılların bilgeliğiyle başını sallayıp 'Sabreden derviş muradına ermiş.' dedi.\"\n\n<b>Bu cümlede kullanılan söz sanatlarının metne katkısı hangisidir?</b>",
  ["Öğüdü bir doğa varlığının ağzından vererek anlatımı canlı ve etkileyici kılmak", "Çınarın boyunu ölçmek", "Metne bilimsel bilgi eklemek", "Karşıt kavramlarla çatışma yaratmak"], "Canlılık.",
  {"B": "Değil.", "C": "Değil.", "D": "Yok."}, "K17 sanatın katkısı"))
S.append(t("Z", ["eşleştirme"], "\"(1) Deniz, kıyıyı her sabah sevgiyle okşuyordu. (2) Kar, pamuk gibi yağıyordu. (3) Dağlar bana, 'Acele etme.' dedi. (4) Ağladım, ağladım; gözyaşlarımdan ırmaklar aktı.\"\n\n<b>Numaralı cümlelerdeki söz sanatları sırasıyla hangisidir?</b>",
  ["Kişileştirme – benzetme – konuşturma – abartma", "Benzetme – kişileştirme – konuşturma – abartma", "Kişileştirme – benzetme – abartma – konuşturma", "Konuşturma – benzetme – kişileştirme – abartma"], "Sıra.",
  {"B": "1-2 ters.", "C": "3-4 ters.", "D": "1 değil."}, "K18 dörtlü eşleştirme"))
S.append(t("K", ["dönüştürme"], "\"Gökyüzü griydi.\"\n\n<b>Bu cümle kişileştirme sanatı içerecek biçimde nasıl değiştirilebilir?</b>",
  ["Gökyüzü, kederli bir yüzle şehre bakıyordu.", "Gökyüzü kurşun gibi griydi.", "Gökyüzü bin bir renge boyanmıştı.", "Gökyüzü bir griydi bir maviydi."], "Kederli yüz.",
  {"B": "Benzetme.", "C": "Abartma.", "D": "Karşıtlık."}, "K19 cümle dönüştürme"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki açıklamalardan hangisi doğrudur?</b>",
  ["Konuşturma sanatının bulunduğu bir cümlede, konuşan varlığa insan özelliği verildiği için çoğunlukla kişileştirme de bulunur; ancak kişileştirmenin bulunduğu her cümlede konuşturma bulunmaz.", "Kişileştirme bulunan her cümlede mutlaka konuşturma da bulunur.", "\"Gibi\" kelimesi bulunan her cümlede benzetme vardır.", "Karşıtlık sanatı yalnızca şiirde kullanılır."], "İlişki.",
  {"B": "Ters.", "C": "Tuzak.", "D": "Yanlış."}, "K20 kavram ilişkisi"))
O = []
O.append(om("K", "V14", [("a", "İki paneldeki benzerlikten yararlanarak bir benzetme cümlesi yazınız.", "Örn. Dağın karlı zirvesi dondurma külahı gibiydi.", 6), ("b", "Cümlenizdeki benzeyen, benzetilen ve benzetme yönünü yazınız.", "Doğru öğeler", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Dört karenin her birinin hangi söz sanatını anlattığını yazınız.", "Konuşturma/fabl; kişileştirme; karşıtlık; abartma", 8), ("b", "Birini seçip o sanatla bir cümle kurunuz.", "Uygun cümle", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V09", [("a", "Kedi ile köpeğin konuşma balonlarına birer cümle yazınız.", "Uygun cümleler", 6), ("b", "Yazdıklarınızın hangi söz sanatlarını oluşturduğunu açıklayınız.", "Konuşturma ve kişileştirme", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V12", [("a", "En az kullanılan iki söz sanatını sayılarıyla yazınız.", "Konuşturma 3, abartma 5", 5), ("b", "Şairin benzetmeyi en çok kullanmasının şiire olası katkısını açıklayınız.", "Somutlaştırma, imge", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okulumun bahçesi\" konulu kısa bir paragraf yazınız. Paragrafınızda benzetme, kişileştirme, konuşturma, karşıtlık ve abartma sanatlarının her birine en az bir kez yer veriniz. Paragrafın altına hangi cümlede hangi söz sanatını kullandığınızı yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konuya uygun paragraf (13); beş sanat doğru (25); eşleştirme (8); yazım (7).", "Metin yok.",
  puan=53, beklenen="Beş söz sanatını içeren, eşleştirmeli paragraf.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_7", "Söz sanatları", S, O, kok)
