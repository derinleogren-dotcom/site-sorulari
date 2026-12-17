"""7 · T.Y.7.22 · Yazma sürecine yönelik öz yansıtma · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.22"; MET = "Yazma sürecine yönelik öz yansıtma yapabilme/kendini uyarlayabilme"
H = "1. Tema · 1-6. hafta · yazmada öz yansıtma"
ETIKETLI = {}
TARIF = {
 "V01": "Dereceli puanlama anahtarı: başlık 4, paragraf 3, noktalama 2, kelime 3 yıldız.", "V02": "Çizgi grafik: dört taslakta hata sayısı ve farklı kelime sayısı.",
 "V03": "Zeynep yazısını sesli okuyarak kontrol ediyor.", "V04": "Ali ve Ayşe kâğıtlarını değiş tokuş ediyor.",
 "V05": "Gelecek yazı için hedef kartı.", "V06": "Kerem'in yazı dosyası: 1, 2, 2, 4 yıldız.",
 "G01": "Sütun grafik: öğrencilerin yazılarını gözden geçirirken kullandıkları yollar.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.22/"
bar(GK + "T7_Y22_G01.png", ["Sesli okuma", "Akran okuması", "Kontrol listesi", "Hiç okumama"], [12, 7, 9, 4], "Öğrencilerin yazılarını gözden geçirme yolları", 14, "Öğrenci sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir öğrencinin yazısı için doldurulmuş dereceli puanlama anahtarı vardır. Satırlar sırasıyla başlık, paragraf düzeni, noktalama ve kelime seçimi ölçütlerini; sütunlar bir yıldızdan dört yıldıza kadar puanları gösterir. İşaretli puanlar: başlık 4 yıldız, paragraf düzeni 3 yıldız, noktalama 2 yıldız, kelime seçimi 3 yıldız.",
"V02": "bir öğrencinin aynı yazının dört taslağına ait çizgi grafik vardır. Kırmızı çizgi yazım-noktalama hatası sayısını (12, 9, 5, 3), yeşil çizgi kullanılan farklı kelime sayısını (20, 26, 31, 38) göstermektedir; yatay eksen taslak numarasıdır (1-4).",
"V03": "Zeynep yazdığı kâğıdı yüksek sesle okumaktadır; elinde kırmızı kalem vardır. Kâğıtta bir yer daire içine alınmış, bir yere ekleme işareti konmuştur. Düşünce balonunda kulak simgesi vardır.",
"V04": "Ali ve Ayşe bir masada karşılıklı oturmakta, yazdıkları kâğıtları birbirleriyle değiş tokuş etmektedir; kâğıtlarda farklı renkte işaretler vardır.",
"V05": "panoya asılmış \"Gelecek yazım için hedeflerim\" kartı vardır. Kartta üç madde bulunur: dikkat çekici başlık, noktalama (noktalı virgül simgesi), yeni kelime kullanımı (kelime kartları simgesi); her maddenin yanında boş bir kutucuk vardır.",
"V06": "Kerem açık bir yazı dosyasına bakmaktadır. Dosyada tarih sırasına dizilmiş dört yazı vardır; yazıların köşesindeki yıldız sayıları sırasıyla 1, 2, 2 ve 4'tür.",
}.items()}
ILKE = "Öz yansıtma; yazarın yazma sürecini ve ürününü ölçütlere göre değerlendirmesi, güçlü ve gelişmeye açık yönlerini belirleyip sonraki yazılarına uyarlamasıdır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k, **V(v))
def gr(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D.get(v, "") + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="öz yansıtma", mantik=mantik, **k)
S = []
S.append(q("K", ["tablo okuma"], "V01", "", "<b>Bu öğrencinin yazısında en çok geliştirmesi gereken yön hangisidir?</b>",
  ["Noktalama", "Başlık", "Paragraf düzeni", "Kelime seçimi"], "En düşük puan noktalama (2).",
  {"B": "En yüksek puan.", "C": "3 yıldız.", "D": "3 yıldız."}, "K1 en zayıf ölçüt"))
S.append(q("O", ["öncüllü"], "V01", "I. Öğrencinin en güçlü yönü başlık yazmaktır.\nII. Paragraf düzeni ile kelime seçimi aynı düzeydedir.\nIII. Öğrenci hiçbir ölçütte dört yıldız alamamıştır.\n\n", "<b>Numaralanmış yargılardan hangileri görsele göre doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "Başlık 4; paragraf=kelime=3; III yanlış.",
  {"B": "II de doğru.", "C": "III yanlış.", "D": "III yanlış."}, "K2 öncüllü tablo"))
S.append(q("Z", ["uyarlama"], "V01", "", "<b>Bu öğrencinin bir sonraki yazısında yapacağı en uygun uyarlama hangisidir?</b>",
  ["Yazısını bitirince cümle sonlarını ve virgülleri tek tek kontrol etmek", "Başlığı daha da uzun yazmak", "Paragraf sayısını artırmak için konuyu değiştirmek", "Yazısını daha kısa tutarak bitirmek"], "Zayıf ölçüt noktalama.",
  {"B": "Güçlü yön.", "C": "Gereksiz.", "D": "Gelişimle ilgisiz."}, "K3 zayıflığa göre uyarlama"))
S.append(gr("K", ["çizgi"], "V02", "", "<b>Grafiğe göre taslaklar ilerledikçe ne olmuştur?</b>",
  ["Hata sayısı azalmış, farklı kelime sayısı artmıştır.", "Hata sayısı ve farklı kelime sayısı artmıştır.", "Hata sayısı artmış, farklı kelime sayısı azalmıştır.", "Her iki sayı da değişmemiştir."], "12→3, 20→38.",
  {"B": "Hata azalmış.", "C": "Ters.", "D": "Değişmiş."}, "K4 eğilim okuma"))
S.append(gr("O", ["hesaplama"], "V02", "", "<b>Hata sayısının en çok azaldığı taslak geçişi hangisidir?</b>",
  ["2. taslaktan 3. taslağa", "1. taslaktan 2. taslağa", "3. taslaktan 4. taslağa", "1. taslaktan 3. taslağa geçişte azalma yoktur"], "12-9=3, 9-5=4, 5-3=2.",
  {"B": "3 azalma.", "C": "2 azalma.", "D": "7 azalma vardır."}, "K5 en büyük değişim"))
S.append(gr("Z", ["çıkarım"], "V02", "", "<b>Grafikten bu öğrencinin yazma süreci hakkında çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Her taslağı gözden geçirip düzelterek hem doğruluğunu hem de kelime zenginliğini geliştirmiştir.", "İlk taslağı en iyi yazısıdır.", "Kelime sayısını artırdıkça daha çok hata yapmıştır.", "Taslakları gözden geçirmesi yazısına katkı sağlamamıştır."], "İki gelişme birlikte.",
  {"B": "İlk taslak en çok hatalı.", "C": "Hata azalmış.", "D": "Katkı açık."}, "K6 süreç yargısı"))
S.append(q("K", ["yöntem"], "V03", "", "<b>Zeynep yazısını gözden geçirirken hangi yolu kullanmaktadır?</b>",
  ["Yazısını yüksek sesle okuyarak kulağa aksayan yerleri bulma", "Yazısını arkadaşına okutma", "Yazısını hiç okumadan teslim etme", "Yazısını sözlükten kontrol etme"], "Ses dalgası, kulak.",
  {"B": "Akran yok.", "C": "Okuyor.", "D": "Sözlük yok."}, "K7 sesli okuma"))
S.append(q("O", ["işaret yorumu"], "V03", "", "<b>Kâğıttaki ekleme işaretiyle Zeynep'in fark ettiği durum aşağıdakilerden hangisi olabilir?</b>",
  ["Cümlede eksik kalmış bir sözcüğün bulunması", "Yazının başlığının çok uzun olması", "Kâğıdın yırtılmış olması", "Yazının tamamen yanlış konuda olması"], "Ekleme = eksik öge.",
  {"B": "Ekleme işaretiyle ilgisiz.", "C": "İlgisiz.", "D": "Tek işaretle düzeltilmez."}, "K8 düzeltme işareti"))
S.append(q("K", ["akran"], "V04", "", "<b>Görseldeki çalışmanın yazarlara en önemli katkısı hangisidir?</b>",
  ["Kendi gözden kaçırdıkları yanlışları başka bir okurun gözüyle görmeleri", "Yazılarını daha hızlı bitirmeleri", "Birbirlerinin yazılarını kopyalamaları", "Yazı yazmak zorunda kalmamaları"], "Akran geri bildirimi.",
  {"B": "Amaç hız değil.", "C": "Kopya değil.", "D": "Yazıyorlar."}, "K9 akran geri bildirimi"))
S.append(q("O", ["bağlam"], "V04", "Ayşe, Ali'nin kâğıdına \"Girişin çok güzel ama sonuç bölümü yarım kalmış.\" diye not yazmıştır.\n\n", "<b>Ali'nin bu geri bildirime göre yapması gereken en uygun davranış hangisidir?</b>",
  ["Yazısının sonuç bölümünü konuyu toparlayacak biçimde tamamlamak", "Giriş bölümünü silip yeniden yazmak", "Geri bildirimi dikkate almamak", "Yazısının başlığını değiştirmek"], "Eksik yön sonuç.",
  {"B": "Giriş güçlü yön.", "C": "Uyarlama yok.", "D": "İlgisiz."}, "K10 geri bildirime uyarlama"))
S.append(q("K", ["hedef"], "V05", "", "<b>Kartın hazırlanma amacı aşağıdakilerden hangisidir?</b>",
  ["Önceki yazılarından çıkardığı derslere göre yeni yazısı için hedef belirlemek", "Yazısını puanlamak", "Arkadaşlarının yazılarını değerlendirmek", "Okuyacağı kitapları sıralamak"], "Gelecek hedef.",
  {"B": "Puan yok.", "C": "Kendi hedefi.", "D": "İlgisiz."}, "K11 hedef kartı"))
S.append(q("Z", ["eşleştirme"], "V05", "Öğrencinin önceki yazısına öğretmeni şu notları yazmıştır:\nI. \"Başlığın okuru meraklandırmıyor.\"\nII. \"Hep aynı kelimeleri tekrar ediyorsun.\"\nIII. \"El yazın okunaklı.\"\n\n", "<b>Karttaki hedefler bu notlardan hangilerine dayanmaktadır?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III övgü, hedefe dönüşmez.",
  {"B": "II de var.", "C": "III hedef değil.", "D": "III hedef değil."}, "K12 hedef-not eşleme"))
S.append(q("K", ["gelişim"], "V06", "", "<b>Kerem'in yazı dosyasına bakarak varabileceği en doğru sonuç hangisidir?</b>",
  ["Yazıları zaman içinde gelişmiştir.", "Her yazısı aynı düzeydedir.", "İlk yazısı en başarılısıdır.", "Yazıları giderek kötüleşmiştir."], "1→4.",
  {"B": "Değişmiş.", "C": "1 yıldız.", "D": "Ters."}, "K13 dosya gelişimi"))
S.append(q("O", ["öncüllü"], "V06", "I. İkinci ve üçüncü yazılar aynı puanı almıştır.\nII. En büyük gelişme son iki yazı arasında olmuştur.\nIII. Kerem dört yazının hiçbirinde dört yıldız alamamıştır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "Yalnız III", "II ve III"], "2=2; 2→4 artış en büyük; III yanlış.",
  {"B": "II de doğru.", "C": "III yanlış.", "D": "III yanlış."}, "K14 öncüllü dosya"))
S.append(gr("O", ["sütun"], "G01", "Grafikte bir sınıftaki öğrencilerin yazılarını gözden geçirirken kullandıkları yollar verilmiştir.\n\n", "<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
  ["Öğrencilerin en çok kullandığı yol sesli okumadır.", "Öğrencilerin çoğu yazısını hiç okumamaktadır.", "Akran okuması en çok kullanılan yoldur.", "Kontrol listesi kullanan hiç öğrenci yoktur."], "12 en yüksek.",
  {"B": "4 öğrenci.", "C": "7.", "D": "9 öğrenci."}, "K15 grafik yorum"))
S.append(t("K", ["öz yansıtma sorusu"], "<b>Aşağıdakilerden hangisi bir öğrencinin yazısını bitirdikten sonra kendine sorduğu öz yansıtma sorusu değildir?</b>",
  ["Arkadaşım bu yazıyı benden önce bitirdi mi?", "Ana fikrimi açıkça anlatabildim mi?", "Paragraflarım birbirine bağlı mı?", "Bir dahaki yazımda neyi farklı yapmalıyım?"], "Kıyas, öz yansıtma değil.",
  {"B": "Öz yansıtma.", "C": "Öz yansıtma.", "D": "Öz yansıtma."}, "K16 öz yansıtma sorusu"))
S.append(t("O", ["uzun şıklı"], "\"Defne, hikâyesini yazdıktan sonra okudu ve 'Olaylar karışık sıralanmış; okur neyin önce olduğunu anlamıyor.' diye düşündü.\"\n\n<b>Defne'nin bu düşüncesinden sonra yapması gereken en uygun düzenleme hangisidir?</b>",
  ["Olayları oluş sırasına göre yeniden dizip geçişlerde \"önce, ardından, sonunda\" gibi sözcükler kullanmak", "Hikâyesine yeni kahramanlar ekleyerek olay sayısını artırmak", "Hikâyedeki betimlemeleri çıkarıp yalnızca diyaloglar bırakmak", "Hikâyenin başlığını değiştirip metne dokunmadan teslim etmek"], "Sorun sıralama.",
  {"B": "Karmaşayı artırır.", "C": "Sorunla ilgisiz.", "D": "Sorun çözülmez."}, "K17 sorun-çözüm"))
S.append(t("Z", ["bağlam"], "\"Emir'in son üç yazısına öğretmeni hep 'Fikirlerin güzel ama yazın çok kısa, örnek vermiyorsun.' notunu yazmıştır.\"\n\n<b>Emir'in kendini uyarlayabildiğini gösteren davranış hangisidir?</b>",
  ["Yeni yazısında her fikrini bir örnekle destekleyip açıklaması", "Yazısını yine aynı uzunlukta yazması", "Notu okuyup yazılarına hiçbir şey eklememesi", "Fikirlerini azaltıp yazısını kısaltması"], "Tekrarlanan geri bildirime uyum.",
  {"B": "Uyarlama yok.", "C": "Uyarlama yok.", "D": "Ters."}, "K18 kendini uyarlama"))
S.append(t("O", ["sıralama"], "I. Yazının güçlü ve zayıf yönlerini belirleme\nII. Yazıyı bitirme\nIII. Bir sonraki yazı için hedef koyma\nIV. Yazıyı ölçütlere göre okuma\n\n<b>Öz yansıtma sürecinin doğru sıralaması hangisidir?</b>",
  ["II – IV – I – III", "IV – II – I – III", "II – I – IV – III", "III – II – IV – I"], "Bitir, oku, belirle, hedef.",
  {"B": "Bitmeden okunmaz.", "C": "Okumadan belirlenmez.", "D": "Hedef sonda."}, "K19 süreç sırası"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrenci notlarından hangisi en nitelikli öz yansıtmayı içermektedir?</b>",
  ["\"Bu yazımda betimlemelerim güçlüydü ama paragraf geçişlerim kopuktu; bir sonraki yazımda bağlayıcı ifadeler kullanacağım.\"", "\"Yazımı çok beğendim, her şeyi çok güzel yazdım, hiç hatam yoktur bence.\"", "\"Yazım kötü oldu çünkü konu sıkıcıydı; öğretmen başka konu verseydi daha iyi yazardım.\"", "\"Yazımı zamanında bitirdim ve öğretmenime teslim ettim, başka bir şey yapmama gerek yok.\""], "Güçlü+zayıf+plan.",
  {"B": "Gerekçesiz övgü.", "C": "Dış neden.", "D": "Yansıtma yok."}, "K20 nitelikli yansıtma"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Öğrencinin en güçlü ve en zayıf yönünü yazınız.", "Güçlü: başlık; zayıf: noktalama", 6),
   ("b", "Zayıf yönünü geliştirmek için iki somut öneri yazınız.", "Cümle sonlarını kontrol, virgül kurallarını tekrar vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b her öneri 3.", "Tablo okunamamış.", **W("V01")))
O.append(M("O", "grafik", R + D["V02"].strip(),
  [("a", "Birinci ve dördüncü taslak arasında hata sayısı ve farklı kelime sayısı kaç değişmiştir?", "Hata 9 azalmış; kelime 18 artmış", 6),
   ("b", "Bu değişimi sağlamış olabilecek iki yazma davranışı yazınız.", "Taslağı gözden geçirme, sözlük kullanma vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Grafik okunamamış.", **W("V02")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Akran değerlendirmesinde geri bildirim verirken dikkat edilmesi gereken iki kuralı yazınız.", "Önce güçlü yön, somut ve kırıcı olmayan öneri vb.", 6),
   ("b", "Ali'nin yazısı için bu kurallara uygun bir geri bildirim cümlesi yazınız.", "Örnek: Girişin ilgi çekici; sonucu biraz daha açarsan yazın tamamlanır.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("Z", "resim", R + D["V06"].strip(),
  [("a", "Kerem'in yazılarındaki değişimi yıldız sayılarına dayanarak açıklayınız.", "1'den 4'e yükselmiş; 2. ve 3. yazı aynı, son yazıda büyük gelişme", 5),
   ("b", "Kerem'in yazı dosyası tutmasının ona sağladığı iki yararı yazınız.", "Gelişimini görme, eksiklerini fark edip hedef koyma", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Yanıt yok.", **W("V06")))
O.append(M("Z", "metin", "Son yazdığınız bir kompozisyonu ya da hikâyeyi düşününüz. Bu yazınız için bir öz yansıtma yazısı yazınız. Yazınızda yazının güçlü iki yönünü, gelişmeye açık iki yönünü örneklerle belirtiniz; yazma sürecinde (planlama, taslak, gözden geçirme) yaşadığınız bir zorluğu anlatınız ve bir sonraki yazınız için ölçülebilir üç hedef koyunuz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Güçlü yönler örnekli (10); gelişmeye açık yönler örnekli (10); süreç zorluğu (8); üç ölçülebilir hedef (15); düzen ve yazım-noktalama (10).", "Yazı yazılmamış.",
  puan=53, beklenen="Güçlü ve zayıf yönleri örnekleyen, süreci değerlendiren ve somut hedef koyan öz yansıtma yazısı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y22", "Yazmada Öz Yansıtma", S, O, kok)
