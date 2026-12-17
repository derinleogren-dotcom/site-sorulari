"""8 · T.8.1.7 · Dinlediğine farklı başlıklar önerme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.7"; MET = "Dinlediklerine/izlediklerine yönelik farklı başlıklar önerir."; H = "1. Tema · başlık önerme"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "İyi bir başlık; metnin konusunu ya da ana fikrini yansıtır, metnin bütününü kapsar, kısa ve dikkat çekicidir. Aynı metne bakış açısına göre farklı ama uygun başlıklar önerilebilir."
q, t = yapici(K, ILKE, "başlık önerme", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["video"], "V01", "", "<b>İzlenen videoya önerilebilecek en uygun başlık hangisidir?</b>",
  ["Karlı Dağların Kurdu", "Deniz Altında Bir Gün", "Çölde Yaşam", "Şehirde Trafik"], "Kar + kurt.",
  {"B": "Uymaz.", "C": "Uymaz.", "D": "Uymaz."}, "K1 video başlığı"))
S.append(q("O", ["hikâye"], "V03", "", "<b>Üç karelik hikâyenin üstündeki boş banda yazılabilecek, hikâyenin bütününü kapsayan başlık hangisidir?</b>",
  ["Köyümüze Dönen Leylek", "Uzak Ülkeler", "Bacalar", "Can ile Elif"], "Kapsayıcı.",
  {"B": "Dar.", "C": "Ayrıntı.", "D": "Kişi."}, "K2 kapsayıcı başlık"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre sınıfın seçtiği başlık hangi öneri olur ve kaç oy almıştır?</b>",
  ["1. öneri – 12 oy", "2. öneri – 7 oy", "3. öneri – 5 oy", "4. öneri – 4 oy"], "En çok.",
  {"B": "İkinci.", "C": "Az.", "D": "En az."}, "K3 oylama sütun", tur="grafikli"))
S.append(q("Z", ["konferans"], "V06", "", "<b>Konferans perdesinin üstündeki boş banda yazılabilecek en uygun başlık hangisidir?</b>",
  ["Denizlerdeki Atıklar Canlıları Tehdit Ediyor", "Balıkların Renkleri", "Şişe Çeşitleri", "Konferans Salonları"], "Konu yansıtıyor.",
  {"B": "Ayrıntı.", "C": "Ayrıntı.", "D": "İlgisiz."}, "K4 konferans başlığı"))
S.append(q("O", ["pasta"], "V07", "", "<b>Grafiğe göre öğrencilerin başlık önerirken en çok neye dayandığı ve oranı hangisidir?</b>",
  ["Ana fikir – %40", "Kahramanın adı – %25", "Merak uyandıran soru – %20", "Olayın geçtiği yer – %15"], "En büyük dilim.",
  {"B": "İkinci.", "C": "Üçüncü.", "D": "En az."}, "K5 pasta dayanak", tur="grafikli"))
S.append(q("K", ["masal"], "V08", "", "<b>Ninenin anlattığı masal için kahramanlara dayanan bir başlık hangisidir?</b>",
  ["Kurt ile Koyun", "Ninemin Koltuğu", "Bir Kış Gecesi", "Masal Dinleyen Çocuklar"], "Kahramanlar.",
  {"B": "Ayrıntı.", "C": "Kahraman değil.", "D": "Dinleyenler."}, "K6 kahraman başlığı"))
S.append(q("Z", ["kapsam"], "V09", "", "<b>Arılar belgeseli için kapsam bakımından en uygun başlık hangi karta yazılmalıdır?</b>",
  ["2. kart", "1. kart", "3. kart", "Hiçbiri"], "Tamamı.",
  {"B": "Dar.", "C": "Geniş.", "D": "Var."}, "K7 başlık kapsamı"))
S.append(q("O", ["maç"], "V10", "Spiker: \"Son dakikada gelen golle takımımız şampiyonluğu garantiledi!\"\n\n", "<b>Bu maç anlatımına önerilebilecek en dikkat çekici başlık hangisidir?</b>",
  ["Son Dakikada Gelen Şampiyonluk", "Bir Futbol Topu", "Radyo Dinlemek", "Stadyumun Duvarları"], "Ana olay + ilgi.",
  {"B": "Ayrıntı.", "C": "İlgisiz.", "D": "Ayrıntı."}, "K8 dikkat çekici başlık"))
S.append(q("K", ["iki bakış"], "V11", "", "<b>Emre ve Defne'nin aynı videoya farklı başlıklar önermesi neyi gösterir?</b>",
  ["Aynı metne bakış açısına göre farklı ve uygun başlıklar önerilebileceğini", "Birinin videoyu izlemediğini", "Başlıkların rastgele bulunduğunu", "Videonun başlığının olamayacağını"], "Bakış açısı.",
  {"B": "Dayanaksız.", "C": "Ters.", "D": "Ters."}, "K9 farklı bakış"))
S.append(q("Z", ["gruplu sütun"], "V12", "", "<b>Grafiğe göre strateji çalışmasından sonra önerdiği başlık sayısı en çok artan öğrenci hangisidir?</b>",
  ["Defne", "Ali", "Zeynep", "Can"], "2→6 (+4).",
  {"B": "+3.", "C": "+3.", "D": "+2."}, "K10 gruplu artış", tur="grafikli"))
S.append(q("O", ["tiyatro"], "V13", "Oyunda dede, Can'a köyün eski günlerini ve geleneklerini anlatmaktadır.\n\n", "<b>Afiş bandına yazılabilecek en uygun oyun adı hangisidir?</b>",
  ["Dedemin Anlattığı Eski Günler", "Sahnenin Işıkları", "Seyirciler", "Modern Şehir Hayatı"], "Konu.",
  {"B": "Ayrıntı.", "C": "İlgisiz.", "D": "Ters."}, "K11 oyun adı"))
S.append(q("K", ["öncüllü"], "V14", "I. Başlık, dinleme bitmeden önerilmiştir.\nII. Başlık önerirken ana fikirden yararlanılmıştır.\nIII. Anahtar sözcükler başlığı oluşturmaya yardım etmiştir.\n\n", "<b>Görseldeki adımlara göre numaralanmış yargılardan hangileri doğrudur?</b>",
  ["II ve III", "Yalnız I", "I ve II", "I, II ve III"], "I yanlış.",
  {"B": "Yanlış.", "C": "I yanlış.", "D": "I yanlış."}, "K12 öncüllü adımlar"))
S.append(q("Z", ["oylama"], "V15", "Sınıfta dinlenen \"Göç eden kuşlar\" metnine önerilen başlıklar oylanmaktadır.\n\n", "<b>Can'ın oy vermesi için en uygun başlık hangisidir?</b>",
  ["Binlerce Kilometrelik Yolculuk", "Kanatlar", "Oy Kutusu", "Bir Kuş"], "Kapsar + dikkat.",
  {"B": "Dar.", "C": "İlgisiz.", "D": "Dar."}, "K13 oylanan başlık"))
S.append(t("K", ["ölçüt"], "<b>Aşağıdakilerden hangisi iyi bir başlığın özelliklerinden biri <u>değildir</u>?</b>",
  ["Metindeki bütün olayları tek tek sıralaması", "Metnin konusunu yansıtması", "Kısa ve dikkat çekici olması", "Metnin bütününü kapsaması"], "Uzun olmaz.",
  {"B": "Özellik.", "C": "Özellik.", "D": "Özellik."}, "K14 başlık ölçütü"))
S.append(t("O", ["metin"], "\"Dinlenen metin: 'Ali her gün okul bahçesindeki kediyi besledi. Bir gün kedi kayboldu; Ali günlerce aradı. Sonunda kediyi bahçenin arkasında yavrularıyla buldu.'\"\n\n<b>Bu metne önerilebilecek en uygun başlık hangisidir?</b>",
  ["Kaybolan Kedinin Sürprizi", "Okul Bahçesi", "Ali'nin Kahvaltısı", "Yavru Kediler Nasıl Beslenir?"], "Merak + kapsam.",
  {"B": "Mekân, dar.", "C": "İlgisiz.", "D": "Bilgilendirici değil."}, "K15 öykü başlığı"))
S.append(t("Z", ["öncüllü"], "\"Dinlenen metin: 'Okul bahçemize diktiğimiz fidanlar üç yılda büyüdü. Artık teneffüslerde gölgesinde oturuyor, kuşların sesini dinliyoruz. Küçük bir emek, büyük bir güzelliğe dönüştü.'\"\nI. Küçük Emek, Büyük Güzellik\nII. Bahçemizin Fidanları\nIII. Kuş Türleri\n\n<b>Numaralanmış başlıklardan hangileri bu metne uygundur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "III ayrıntı.",
  {"B": "Uygunsuz.", "C": "III.", "D": "III."}, "K16 öncüllü başlık"))
S.append(t("O", ["tür"], "\"Dinlenen metin: 'Su, canlılar için vazgeçilmezdir; ancak dünyadaki tatlı su kaynakları hızla azalıyor.'\"\n\n<b>Bu metne merak uyandıran soru biçiminde önerilebilecek başlık hangisidir?</b>",
  ["Suyumuz Tükenirse Ne Olacak?", "Su", "Tatlı Su Kaynakları", "Su Vazgeçilmezdir"], "Soru.",
  {"B": "Soru değil.", "C": "Soru değil.", "D": "Yargı."}, "K17 soru başlığı"))
S.append(t("K", ["hatalı"], "\"Depremden korunma yollarını anlatan bir videoya Arda, 'Video' başlığını önerdi.\"\n\n<b>Arda'nın önerisindeki temel sorun hangisidir?</b>",
  ["Başlığın metnin konusu hakkında hiçbir şey söylememesi", "Başlığın çok uzun olması", "Başlığın soru biçiminde olması", "Başlığın ana fikri vermesi"], "Bilgisiz.",
  {"B": "Kısa.", "C": "Değil.", "D": "Değil."}, "K18 bilgisiz başlık"))
S.append(t("Z", ["uzun şıklı"], "\"Dinlenen metin: 'Çanakkale'de bir asker, yaralı düşman askerini sırtında taşıyarak siperine götürdü. Savaşın ortasında gösterilen bu insanlık, yıllarca anlatıldı.'\"\n\n<b>Aşağıdaki başlık önerilerinden hangisi hem konuyu hem ana fikri en iyi yansıtır?</b>",
  ["Savaşın Ortasında Bir İnsanlık Örneği", "Çanakkale", "Siperler", "Bir Asker"], "Konu + ana fikir.",
  {"B": "Yalnız yer.", "C": "Ayrıntı.", "D": "Dar."}, "K19 konu ve ana fikir başlığı"))
S.append(t("O", ["farklı başlık"], "\"Dinlenen metin: 'Defne, ilk kez sahneye çıkacağı için çok heyecanlıydı. Elleri titriyordu ama şiirini okumaya başladığında korkusu geçti ve büyük bir alkış aldı.'\"\n\n<b>Bu metne önerilen aşağıdaki başlıklardan hangisi diğerlerinden farklı olarak duyguya odaklanmıştır?</b>",
  ["Heyecandan Cesarete", "Defne'nin Şiiri", "Okul Sahnesi", "Bir Şiir Gösterisi"], "Duygu.",
  {"B": "Kişi.", "C": "Mekân.", "D": "Olay."}, "K20 duygu odaklı başlık"))
O = []
O.append(om("K", "V01", [("a", "Videoya üç farklı başlık öneriniz.", "Uygun üç başlık", 8), ("b", "En beğendiğiniz başlığı gerekçesiyle belirtiniz.", "Gerekçe", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V02", [("a", "Radyoda dinlenen bir doğa programı için üç öğrencinin balonlarına birer farklı başlık yazınız.", "Üç uygun başlık", 6), ("b", "Bu başlıkların hangi bakış açısını (bilgi, duygu, merak) yansıttığını belirtiniz.", "Doğru sınıflama", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V05", [("a", "Tahtadaki oylamada başlık seçerken dikkat edilmesi gereken iki ölçüt yazınız.", "Kapsam, ilgi çekicilik", 6), ("b", "Çetele çizgilerinin beşli gruplar hâlinde çizilmesinin yararını açıklayınız.", "Kolay sayım", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V12", [("a", "Dört öğrencinin önce ve sonra önerdiği başlık sayılarını yazınız.", "Ali 1/4, Zeynep 2/5, Can 1/3, Defne 2/6", 5), ("b", "Strateji çalışmasının etkisini grafikten yararlanarak açıklayınız.", "Herkeste artış", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Son izlediğiniz bir belgeseli, filmi ya da dinlediğiniz bir hikâyeyi düşününüz. Bu esere biri konuyu, biri ana fikri, biri duyguyu yansıtan ve biri merak uyandıran soru biçiminde olmak üzere dört farklı başlık öneriniz. Her başlığın eserin hangi yönünü yansıttığını açıklayınız ve en uygun bulduğunuz başlığı gerekçesiyle seçiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört uygun başlık (24); açıklamalar (12); seçim ve gerekçe (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Dört farklı bakış açısıyla başlık önerisi ve gerekçeli seçim.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_7", "Başlık önerme", S, O, kok)
