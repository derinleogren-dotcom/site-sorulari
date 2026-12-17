"""8 · T.8.2.4 · Konuşmada beden dili."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.2.4"; MET = "Konuşmalarında beden dilini etkili bir şekilde kullanır."; H = "1. Tema · konuşmada beden dili"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Konuşmada beden dili; dinleyicilerle göz teması, dik ve dönük duruş, söze uygun yüz ifadesi, anlatılanı destekleyen el-kol hareketleri ve ses tonuyla iletiyi güçlendirir; prova ve geri bildirimle geliştirilir."
q, t = yapici(K, ILKE, "beden dili", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["ayna"], "V01", "", "<b>Defne'nin ayna karşısında prova yapmasının amacı hangisidir?</b>",
  ["Beden dilini görüp düzeltebilmek", "Saçını düzeltmek", "Kartları ezberlemek", "Odayı süslemek"], "Prova.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 ayna provası"))
S.append(q("O", ["video"], "V02", "", "<b>Emre'nin konuşmasını kameraya kaydetmesinin ayna provasına göre üstünlüğü hangisidir?</b>",
  ["Konuşmayı sonradan tekrar izleyip başkalarından da görüş alabilmesi", "Daha kısa sürmesi", "Hiç prova gerektirmemesi", "Sesi kaydetmemesi"], "Tekrar izleme.",
  {"B": "Değil.", "C": "Ters.", "D": "Ters."}, "K2 video provası"))
S.append(q("K", ["dört kare"], "V03", "", "<b>Can'ın hangi karelerdeki duruşu konuşma sırasında olumlu bir beden dili örneğidir?</b>",
  ["1 ve 4", "2 ve 3", "1 ve 3", "2 ve 4"], "Dik, gösteren.",
  {"B": "Olumsuz.", "C": "3 olumsuz.", "D": "2 olumsuz."}, "K3 olumlu duruş"))
S.append(q("Z", ["sütun"], "V04", "", "<b>Grafiğe göre Elif'in öncelikle geliştirmesi gereken beden dili ögesi ve puanı hangisidir?</b>",
  ["Göz teması – 2", "El-kol hareketleri – 3", "Duruş – 5", "Yüz ifadesi – 4"], "En düşük.",
  {"B": "İkinci.", "C": "En yüksek.", "D": "İyi."}, "K4 sütun en düşük", tur="grafikli"))
S.append(q("O", ["el hareketi"], "V06", "", "<b>Dedenin iki paneldeki el hareketleri anlatımına hangi katkıyı sağlar?</b>",
  ["Anlattığı şeyin büyüklüğünü ve yerini somutlaştırır.", "Dinleyicinin dikkatini dağıtır.", "Anlatımı gereksiz uzatır.", "Sözleriyle çelişir."], "Destekleyen jest.",
  {"B": "Ters.", "C": "Değil.", "D": "Ters."}, "K5 destekleyen jest"))
S.append(q("Z", ["pasta"], "V07", "", "<b>Grafiğe göre dinleyicilerin en çok olumsuz bulduğu davranış ve bunu düzeltmek için öneri hangisidir?</b>",
  ["Yere/kâğıda bakmak; dinleyicilerle göz teması kurmak", "Ellerini cebine koymak; elleri sabit tutmak", "Sürekli sallanmak; hızlı konuşmak", "Kollarını kavuşturmak; kâğıttan okumak"], "%40.",
  {"B": "%25.", "C": "%20.", "D": "%15."}, "K6 pasta ve öneri", tur="grafikli"))
S.append(q("O", ["çizgi"], "V08", "", "<b>Grafiğe göre Ali'nin beden dili puanı 1. provadan 5. provaya kaç puan artmıştır?</b>",
  ["12", "22", "10", "9"], "22-10.",
  {"B": "Son.", "C": "İlk.", "D": "Yanlış."}, "K7 çizgi artış", tur="grafikli"))
S.append(q("K", ["sunum"], "V09", "", "<b>Zeynep'in perdedeki grafiği eliyle göstermesinin dinleyiciler üzerindeki etkisi hangisidir?</b>",
  ["Dinleyicilerin dikkatini anlatılan veriye yöneltmesi", "Dinleyicilerin sıkılması", "Dinleyicilerin sahneyi terk etmesi", "Dinleyicilerin Zeynep'i duymaması"], "Yönlendirme.",
  {"B": "Ters.", "C": "Ters.", "D": "İlgisiz."}, "K8 gösterme jesti"))
S.append(q("Z", ["iki panel"], "V11", "", "<b>Elif'in iki paneldeki konuşması karşılaştırıldığında dinleyici ilgisindeki değişimin nedeni hangisidir?</b>",
  ["Kürsüden çıkıp dinleyicilere dönmesi ve jestlerle anlatması", "Konuşmanın konusunu değiştirmesi", "Daha uzun konuşması", "Kâğıttan okumaya başlaması"], "Beden dili.",
  {"B": "Bilgi yok.", "C": "Bilgi yok.", "D": "Ters."}, "K9 iki panel karşılaştırma"))
S.append(q("O", ["gruplu sütun"], "V12", "", "<b>Grafiğe göre sınıf ortalamasında en çok gelişme gösteren beden dili ögesi hangisidir?</b>",
  ["Göz teması", "El-kol hareketi", "Duruş", "Yüz ifadesi"], "2,1→3,8 (+1,7).",
  {"B": "+0,8.", "C": "+0,9.", "D": "+0,5."}, "K10 gruplu gelişme", tur="grafikli"))
S.append(q("K", ["hikâye"], "V13", "", "<b>Ninenin hikâye anlatırken eliyle göstermesi ve yüz ifadesini değiştirmesi hangi amaca hizmet eder?</b>",
  ["Hikâyeyi canlı ve ilgi çekici kılmak", "Dinleyicileri korkutup uzaklaştırmak", "Hikâyeyi kısaltmak", "Kitabı okumayı bırakmak"], "Canlandırma.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K11 hikâye anlatımında beden dili"))
S.append(q("Z", ["video konferans"], "V15", "", "<b>Elif'in video konferansta el işareti yapmasının anlamı ve uygunluğu için hangisi doğrudur?</b>",
  ["Söz istediğini sözsüz biçimde bildirmektedir; görüşmeyi bölmediği için uygundur.", "Görüşmeden ayrılmak istediğini bildirmektedir.", "Öğretmene kızdığını göstermektedir.", "Kamerasının bozuk olduğunu göstermektedir."], "Söz isteme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K12 çevrim içi beden dili"))
S.append(t("O", ["ipucu"], "<b>Aşağıdaki beden dili davranışlarından hangisi konuşmacının dinleyicilere içtenlik ve açıklık mesajı vermesiyle en çok ilgilidir?</b>",
  ["Avuçlarını açık tutarak konuşmak", "Ellerini arkasında kenetlemek", "Gözlerini kâğıda dikmek", "Kollarını kavuşturmak"], "Açık avuç.",
  {"B": "Kapalı.", "C": "Temas yok.", "D": "Kapalı."}, "K13 ipucu kartı"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi konuşmada beden dilini etkili kullanmaya örnek <u>değildir</u>?</b>",
  ["Konuşma boyunca kollarını göğsünde kavuşturup durmak", "Dinleyicilerle göz teması kurmak", "Söze uygun yüz ifadesi takınmak", "Önemli noktaları el hareketiyle vurgulamak"], "Kapalı duruş.",
  {"B": "Örnek.", "C": "Örnek.", "D": "Örnek."}, "K14 olumsuz davranış"))
S.append(t("O", ["uyum"], "\"Konuşmacı 'Bu, hayatımın en mutlu günüydü.' derken kaşlarını çatmış ve sesini alçaltmıştı.\"\n\n<b>Bu durumda dinleyicinin yaşayacağı sorun hangisidir?</b>",
  ["Sözlerle beden dili çeliştiği için iletiyi doğru anlayamaması", "Konuşmacıyı duyamaması", "Konuşmayı çok uzun bulması", "Konuşmacının adını öğrenememesi"], "Çelişki.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K15 söz-beden çelişkisi"))
S.append(t("Z", ["öncüllü"], "\"Sunum yapan Selin: (I) Konuşmasının başında dinleyicileri gülümseyerek selamladı. (II) Konuşma boyunca sürekli ileri geri yürüyüp sallandı. (III) Sayıları söylerken parmaklarıyla gösterdi.\"\n\n<b>Selin'in hangi davranışları beden dilini etkili kullandığını gösterir?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II dikkat dağıtır.",
  {"B": "Olumsuz.", "C": "II.", "D": "II."}, "K16 öncüllü davranış"))
S.append(t("O", ["ortam"], "<b>Telefonda yapılan bir konuşmada beden dilinin yerini en çok hangisi alır?</b>",
  ["Ses tonu ve vurgu", "Jestler", "Göz teması", "Duruş"], "Görülmez.",
  {"B": "Görülmez.", "C": "Görülmez.", "D": "Görülmez."}, "K17 telefonda ses tonu"))
S.append(t("K", ["katkı"], "<b>Konuşmada beden dilini etkili kullanmanın konuşmacıya en önemli katkısı hangisidir?</b>",
  ["İletisini daha inandırıcı ve etkili kılması", "Konuşmasını gereksiz kılması", "Hazırlık yapmasını gereksiz kılması", "Dinleyicileri susturması"], "Etki.",
  {"B": "Ters.", "C": "Ters.", "D": "Değil."}, "K18 beden dilinin katkısı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi konuşmasında beden dilini en etkili biçimde kullanmıştır?</b>",
  ["Nehir, dik durarak salonun her yanındaki dinleyicilerle göz teması kurdu; önemli noktalarda sesini yükseltip eliyle vurgu yaptı, hüzünlü bir anıyı anlatırken yüz ifadesini buna uydurdu.", "Kaan, konuşmasını kürsüye eğilerek, başını kaldırmadan kâğıttan okudu.", "Ece, konuşma boyunca ellerini cebinden hiç çıkarmadı.", "Umut, ciddi bir konuyu anlatırken sürekli gülerek konuştu."], "Bütün ögeler.",
  {"B": "Temas yok.", "C": "Kapalı.", "D": "Uyumsuz."}, "K19 en etkili kullanım"))
S.append(t("O", ["öz değerlendirme"], "\"Video kaydını izleyen Arda, konuşma boyunca sürekli tavana baktığını fark etti.\"\n\n<b>Arda'nın bir sonraki konuşması için koyması gereken hedef hangisidir?</b>",
  ["Dinleyicilerle göz teması kurmak", "Daha hızlı konuşmak", "Konuşmayı kısaltmak", "Sesini alçaltmak"], "Göz teması.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K20 hedef belirleme"))
O = []
O.append(om("K", "V05", [("a", "Formdaki dört simgenin hangi beden dili ögelerini temsil ettiğini yazınız.", "Göz teması, yüz ifadesi, jest, duruş", 8), ("b", "Kendinizi bu ölçütlerden birinde değerlendirip gerekçesini yazınız.", "Uygun öz değerlendirme", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V14", [("a", "Tablonun sütun başlıklarını 'Ortam' ve 'Uygun beden dili' olarak düşünüp dört satırı doldurunuz.", "Uygun eşleştirmeler", 8), ("b", "Telefonda beden dilinin yerini neyin aldığını yazınız.", "Ses tonu", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V11", [("a", "Elif'in iki paneldeki beden dilini karşılaştırınız.", "Sol olumsuz, sağ olumlu", 6), ("b", "Dinleyici tepkisindeki farkı açıklayınız.", "İlgi arttı", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V04", [("a", "Elif'in en yüksek ve en düşük puan aldığı ögeleri yazınız.", "Duruş 5; göz teması 2", 5), ("b", "En düşük puanlı ögeyi geliştirmesi için iki öneri yazınız.", "Dinleyicilere bak, prova", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okul konferans salonunda \"Sağlıklı beslenme\" konulu bir sunum yapacaksınız. Sunumunuzun giriş, gelişme ve sonuç bölümlerinde beden dilinizi nasıl kullanacağınızı anlatan bir hazırlık planı yazınız. Planınızda göz teması, duruş, yüz ifadesi, el-kol hareketleri ve ses tonuna ilişkin en az dört davranışı bölümlerle ilişkilendirerek açıklayınız ve provada kendinizi nasıl değerlendireceğinizi belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört davranış (24); bölümlerle ilişki (12); prova ve öz değerlendirme (8); yazım (9).", "Metin yok.",
  puan=53, beklenen="Beden dili kullanımını bölümlerle ilişkilendiren hazırlık planı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_2_4", "Konuşmada beden dili", S, O, kok)
