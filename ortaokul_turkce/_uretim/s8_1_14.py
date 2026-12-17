"""8 · T.8.1.14 · Dinleme stratejileri."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.14"; MET = "Dinleme stratejilerini uygular."; H = "1. Tema · dinleme stratejileri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Dinleme stratejileri: seçici (gereken bilgiye odaklanma), yaratıcı (dinlediğini zihinde canlandırma), eleştirel (sorgulayarak dinleme), empati kurarak (konuşanın duygusunu anlama) ve not alarak dinlemedir; amaca uygun strateji seçilir."
q, t = yapici(K, ILKE, "dinleme stratejileri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(t("K", ["konferans"], "\"Bir konferansta Zeynep defterine not alıyor, Ali başını eğmiş uyukluyor, Can ise telefonuna bakıyor.\"\n\n<b>Konferansta dinleme stratejisini doğru uygulayan öğrenci hangisidir?</b>",
  ["Zeynep", "Ali", "Can", "Hiçbiri"], "Not alıyor.",
  {"B": "Uyukluyor.", "C": "Telefon.", "D": "Zeynep var."}, "K1 doğru dinleyen"))
S.append(q("O", ["anons"], "V02", "", "<b>Emre'nin garda uyguladığı dinleme stratejisi hangisidir?</b>",
  ["Seçici dinleme", "Yaratıcı dinleme", "Empati kurarak dinleme", "Eleştirel dinleme"], "Kendi treni.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K2 seçici dinleme"))
S.append(q("K", ["empati"], "V03", "", "<b>Elif'in Defne'yi dinlerken uyguladığı strateji hangisidir?</b>",
  ["Empati kurarak dinleme", "Seçici dinleme", "Not alarak dinleme", "Eleştirel dinleme"], "Omuz, onay.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 empatik dinleme"))
S.append(q("Z", ["eleştirel"], "V04", "", "<b>Can'ın reklamı izlerken takındığı tutum hangi dinleme stratejisine uygundur ve neden?</b>",
  ["Eleştirel dinleme; abartılı iddiaları sorguladığı için", "Yaratıcı dinleme; reklamı hayal ettiği için", "Empatik dinleme; reklamcının duygularını anladığı için", "Seçici dinleme; yalnızca fiyatı dinlediği için"], "Soru işareti.",
  {"B": "Değil.", "C": "Değil.", "D": "Bilgi yok."}, "K4 eleştirel dinleme"))
S.append(q("O", ["yaratıcı"], "V05", "", "<b>Can'ın düşünce bulutu hangi dinleme stratejisini uyguladığını gösterir?</b>",
  ["Yaratıcı dinleme", "Seçici dinleme", "Eleştirel dinleme", "Not alarak dinleme"], "Canlandırma.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K5 yaratıcı dinleme"))
S.append(q("Z", ["öncüllü"], "V06", "I. Birinci karede dinlenenler yazıya geçirilmektedir.\nII. Üçüncü karede yalnızca gerekli bilgiye odaklanılmaktadır.\nIII. Dördüncü karede dinlenen her şey sorgusuz kabul edilmektedir.\n\n", "<b>Görsele göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "III ters.",
  {"B": "Ters.", "C": "III.", "D": "III."}, "K6 öncüllü stratejiler"))
S.append(q("O", ["gürültü"], "V07", "", "<b>Görselde dinlemeyi olumsuz etkileyen etken hangisidir?</b>",
  ["Dışarıdan gelen gürültü", "Öğretmenin konuşması", "Öğrencilerin not alması", "Sınıfın aydınlık olması"], "İş makinesi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K7 dış engel"))
S.append(q("K", ["hazırlık"], "V08", "", "<b>Ali'nin masasındaki başlık kartı ve resmin dinleme öncesi işlevi hangisidir?</b>",
  ["Dinlenecek metnin konusunu tahmin etmeye yardımcı olmak", "Masayı süslemek", "Dinlemeyi gereksiz kılmak", "Kulaklığı çalıştırmak"], "Tahmin.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K8 dinleme öncesi"))
S.append(q("Z", ["sonuç"], "V09", "", "<b>Görseldeki durumun Emre için olası sonucu hangisidir?</b>",
  ["Annesinin uyarısını duymadığı için beslenme çantasını unutması", "Telefonunun şarjının bitmesi", "Annesinin söylediklerini not alması", "Mutfağı toplaması"], "Dinlememe.",
  {"B": "Bilgi yok.", "C": "Ters.", "D": "Yok."}, "K9 dinlememenin sonucu"))
S.append(q("O", ["gruplu sütun"], "V10", "", "<b>Grafiğe göre not alan ve almayan öğrenciler arasındaki farkın en büyük olduğu soru türü hangisidir?</b>",
  ["Neden", "Kim", "Ne", "Nasıl"], "4-1=3.",
  {"B": "1.", "C": "2.", "D": "2."}, "K10 gruplu fark", tur="grafikli"))
S.append(q("Z", ["çizgi"], "V11", "", "<b>Grafiğe göre 25. dakikadaki kısa yükselişin nedeni ve bundan çıkarılacak ders hangisidir?</b>",
  ["Kısa bir video gösterilmesi; dikkat düşünce dinlemeyi canlandıran etkinlikler yararlıdır.", "Konferansın bitmesi; uzun konuşmalar dikkati artırır.", "Dinleyicilerin uyuması; dikkat kendiliğinden artar.", "Konuşmacının susması; sessizlik dikkati artırır."], "Video.",
  {"B": "Ters.", "C": "Ters.", "D": "Bilgi yok."}, "K11 çizgi yorumu", tur="grafikli"))
S.append(q("K", ["müze"], "V12", "", "<b>Müzede dinleme fırsatını değerlendiren öğrenci ve kazancı hangisidir?</b>",
  ["Elif; heykel hakkında bilgi edinir.", "Can; zamandan kazanır ve her şeyi öğrenir.", "İkisi de aynı bilgiyi edinir.", "Hiçbiri bilgi edinmez."], "Sesli rehber.",
  {"B": "Dinlemedi.", "C": "Can dinlemedi.", "D": "Elif dinledi."}, "K12 sesli rehber"))
S.append(q("O", ["doğa"], "V13", "", "<b>Zeynep'in ormanda kıpırdamadan durması hangi dinleme davranışına örnektir?</b>",
  ["Dikkatini sese yöneltip çevresindeki sesleri ayırt etmeye çalışma", "Dinlemeyi bırakma", "Not alarak dinleme", "Sesi eleştirerek dinleme"], "Odaklanma.",
  {"B": "Ters.", "C": "Defter yok.", "D": "Değil."}, "K13 odaklanarak dinleme"))
S.append(t("K", ["durum"], "\"Radyoda uzun bir hava durumu bülteni yayımlanmaktadır; Selin yalnızca yaşadığı şehrin yarınki hava durumunu öğrenmek istiyor.\"\n\n<b>Selin'in uygulaması gereken dinleme stratejisi hangisidir?</b>",
  ["Seçici dinleme", "Yaratıcı dinleme", "Empati kurarak dinleme", "Eleştirel dinleme"], "Belirli bilgi.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K14 strateji seçimi"))
S.append(t("O", ["hatalı"], "\"Arkadaşı başından geçen üzücü bir olayı anlatırken Kerem sık sık sözünü kesip kendi başından geçenleri anlatmaya başladı.\"\n\n<b>Kerem'in uygulayamadığı dinleme stratejisi hangisidir?</b>",
  ["Empati kurarak dinleme", "Seçici dinleme", "Yaratıcı dinleme", "Not alarak dinleme"], "Duyguyu anlamadı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K15 empati eksikliği"))
S.append(t("Z", ["öncüllü"], "\"Bir konferansı dinleyen Nil: (I) Önemli bilgileri kısa notlarla kaydetti. (II) Konuşmacının verdiği istatistiklerin kaynağını sorguladı. (III) Konuşma boyunca arkadaşıyla fısıldaşarak sohbet etti.\"\n\n<b>Nil'in hangi davranışları etkili dinleme stratejisi örneğidir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "III engel.",
  {"B": "Engel.", "C": "III.", "D": "III."}, "K16 öncüllü davranış"))
S.append(t("O", ["masal"], "\"Dede masal anlatırken Elif gözlerini kapatıp masaldaki devi, sarayı ve uçan halıyı zihninde canlandırdı.\"\n\n<b>Elif'in uyguladığı dinleme stratejisi hangisidir?</b>",
  ["Yaratıcı dinleme", "Eleştirel dinleme", "Seçici dinleme", "Not alarak dinleme"], "Canlandırma.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K17 masalda yaratıcı dinleme"))
S.append(t("K", ["not"], "<b>Not alarak dinlemenin dinleyiciye sağladığı en önemli katkı hangisidir?</b>",
  ["Önemli bilgileri unutmamasını ve sonra kullanabilmesini sağlaması", "Konuşmacıyı dinlemesini gereksiz kılması", "Konuşmanın daha uzun sürmesini sağlaması", "Bütün sözcükleri yazmasını zorunlu kılması"], "Kalıcılık.",
  {"B": "Ters.", "C": "Değil.", "D": "Gereksiz."}, "K18 not almanın katkısı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi dinleme amacına uygun stratejiyi seçmiştir?</b>",
  ["Deniz, bir ürün tanıtımını dinlerken söylenenlerin doğru olup olmadığını sorguladı; bir arkadaşının sorununu dinlerken ise onun duygularını anlamaya çalıştı.", "Kerem, sınav konularının açıklandığı duyuruyu dinlerken hayal kurdu.", "Ece, öğretmeninin derste anlattığı önemli konuyu dinlerken not almayı gereksiz buldu.", "Umut, üzgün arkadaşını dinlerken onun söylediklerindeki mantık hatalarını aradı."], "Amaca uygun.",
  {"B": "Yanlış seçim.", "C": "Eksik.", "D": "Uygunsuz."}, "K19 amaca uygun strateji"))
S.append(t("O", ["engel"], "<b>Aşağıdakilerden hangisi etkili dinlemeyi <u>engelleyen</u> bir davranıştır?</b>",
  ["Konuşmacıyı dinlerken cevabını önceden hazırlamaya odaklanmak", "Konuşmacıya bakmak", "Önemli yerleri not almak", "Anlamadığı yeri konuşma bitince sormak"], "Engel.",
  {"B": "Yararlı.", "C": "Yararlı.", "D": "Yararlı."}, "K20 dinleme engeli"))
O = []
O.append(om("K", "V14", [("a", "Afişteki dört simgeye birer dinleme kuralı yazınız.", "Dikkatle dinle; konuşmacıya bak; söz iste; sözü kesme", 8), ("b", "Sizce en önemli kuralı gerekçesiyle belirtiniz.", "Gerekçe", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Not kartındaki soru simgelerinin hangi soruları temsil ettiğini yazınız.", "Kim, ne, nerede, ne zaman, niçin, nasıl", 6), ("b", "Bu kartın hangi dinleme stratejisine yardımcı olduğunu açıklayınız.", "Not alarak dinleme", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V06", [("a", "Dört karede gösterilen dinleme stratejilerini adlandırınız.", "Not alarak, empatik, seçici, eleştirel", 6), ("b", "Bu stratejilerden ikisinin hangi durumlarda kullanılacağını birer örnekle yazınız.", "Uygun örnekler", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V10", [("a", "Not alan ve almayan öğrencilerin toplam doğru sayılarını hesaplayınız.", "25 ve 13", 5), ("b", "Bu farkı not alarak dinleme stratejisiyle ilişkilendirerek yorumlayınız.", "Not alma başarıyı artırır", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Bir hafta boyunca karşılaştığınız dinleme durumlarını (ders, anons, arkadaş sohbeti, reklam, masal ya da müzik) düşününüz. Bu durumlardan en az üçünde hangi dinleme stratejisini kullandığınızı ya da kullanmanız gerektiğini açıklayan bir yazı yazınız. Her durum için stratejinin neden uygun olduğunu gerekçelendiriniz ve dinleme becerinizi geliştirmek için kendinize bir hedef belirleyiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç durum ve doğru strateji (24); gerekçeler (14); hedef (8); yazım (7).", "Metin yok.",
  puan=53, beklenen="Üç dinleme durumunda uygun stratejiyi gerekçelendiren yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_14", "Dinleme stratejileri", S, O, kok)
