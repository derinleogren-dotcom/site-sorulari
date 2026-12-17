"""7 · T.D.7.5 · Dinlediğinin yüzey anlamı · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.5"; MET = "Dinlediğinin/izlediğinin yüzey anlamını belirleyebilme"
H = "1. Tema · 1-2. hafta · yüzey anlam (5N1K)"
ETIKETLI = {}
TARIF = {
 "V01": "Orman yangını haberi.", "V02": "Zeynep'in kupa töreni.", "V03": "Kurbağanın yaşam döngüsü.", "V04": "Elif ve dedesi fidan dikiyor: sabah, öğle, akşam.",
 "V05": "Dede kağnı hikâyesi anlatıyor.", "V06": "Kış tatili tren istasyonu haberi.", "G01": "Sütun grafik: tatil yolcusu sayıları.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.D.7.5/"
bar(GK + "T7_D5_G01.png", ["Cuma", "Cumartesi", "Pazar", "Pazartesi"], [1200, 1800, 900, 600], "İstasyondan yolculuk eden kişi sayısı", 2000, "Yolcu sayısı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir haber karesi vardır: ormanda duman yükselen bir alan, önde eliyle orayı gösteren bir itfaiyeci ve arkada bir su tankı görülmektedir; ekranın köşesindeki saat öğleden sonra üçü göstermektedir.",
"V02": "bir okul spor haberi vardır: çim sahada kupa töreni yapılmaktadır; ortada Zeynep kupayı başının üstüne kaldırmıştır, iki yanında madalyalı takım arkadaşları vardır, havada konfetiler uçuşmaktadır.",
"V03": "bir belgesel karesi vardır: göl kenarında kurbağanın yaşam döngüsü soldan sağa sırayla gösterilmiştir: yumurta, iribaş, ayaklı iribaş, kurbağa. Ekranın altındaki ilerleme çubuğu yarıdadır.",
"V04": "üç sahnelik bir video vardır: 1. sahnede sabah (güneş doğuyor) Elif ve dedesi bahçede fidan dikmektedir; 2. sahnede öğle vakti (güneş tepede) fidanı sulamaktadırlar; 3. sahnede akşam (ay ve yıldızlar) fidanın yanında oturmuş dinlenmektedirler.",
"V05": "salonda koltukta oturan bir dede bir şey anlatmaktadır; halıda oturan iki çocuk onu dinlemektedir. Çocukların hayal balonunda karda yol alan bir kağnı ve yanında yürüyen bir kadın vardır.",
"V06": "bir haber karesi vardır: tren istasyonunda bavullu yolcular ve perona yanaşan bir tren görülmektedir; köşedeki saat sekizi göstermektedir; takvim yaprağında kar tanesi vardır (kış tatili).",
}.items()}
ILKE = "Yüzey anlam; dinlenen/izlenen metinde açıkça verilen kim, ne, nerede, ne zaman, nasıl, niçin sorularının cevaplarıyla olayların sırasıdır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yüzey anlam", mantik=mantik, **k, **V(v))
def gr(z, kal, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yüzey anlam", mantik=mantik, **k, **V("G01"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yüzey anlam", mantik=mantik, **k)
GT = "Radyoda dinlenen bir haberde şöyle denmektedir: \"Kış tatili nedeniyle istasyonda yoğunluk yaşandı. Grafikte istasyondan dört günde yolculuk eden kişi sayıları verilmiştir.\"\n\n"
S = []
S.append(q("K", ["ne"], "V01", "", "<b>Haberde anlatılan olay hangisidir?</b>",
  ["Ormanda çıkan bir yangın", "Bir trafik kazası", "Bir su baskını", "Bir ağaçlandırma etkinliği"], "Duman, itfaiyeci.", {"B": "Yok.", "C": "Su tankı söndürme.", "D": "Ters."}, "K1 ne"))
S.append(q("O", ["ne zaman"], "V01", "", "<b>Görsele göre haberdeki görüntüler ne zaman kaydedilmiştir?</b>",
  ["Öğleden sonra", "Sabah erken saatte", "Gece yarısı", "Akşamüstü güneş batarken"], "Saat 15.", {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K2 ne zaman"))
S.append(q("K", ["kim"], "V02", "", "<b>Haberin ana kahramanı kimdir?</b>",
  ["Zeynep", "Takımın antrenörü", "Okul müdürü", "Karşı takımın kaptanı"], "Kupayı tutan.", {"B": "Görselde yok.", "C": "Yok.", "D": "Yok."}, "K3 kim"))
S.append(q("O", ["öncüllü"], "V02", "I. Tören bir spor sahasında yapılmıştır.\nII. Zeynep'in takımı bir kupa kazanmıştır.\nIII. Zeynep'in takımı finalde 3-1 kazanmıştır.\n\n", "<b>Numaralanmış bilgilerden hangileri görselden doğrudan çıkarılabilir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "Skor yok.", {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K4 öncüllü açık bilgi"))
S.append(q("K", ["sıra"], "V03", "", "<b>Belgeselde gösterilen gelişim sırası hangisidir?</b>",
  ["Yumurta – iribaş – ayaklı iribaş – kurbağa", "İribaş – yumurta – kurbağa – ayaklı iribaş", "Kurbağa – yumurta – ayaklı iribaş – iribaş", "Yumurta – ayaklı iribaş – iribaş – kurbağa"], "Görsel sıra.", {"B": "Sıra yanlış.", "C": "Sıra yanlış.", "D": "İki aşama ters."}, "K5 olay sırası"))
S.append(q("O", ["nerede"], "V03", "", "<b>Belgeselde anlatılan yaşam döngüsü nerede geçmektedir?</b>",
  ["Göl kenarında", "Çölde", "Bir akvaryumda", "Dağın zirvesinde"], "Görsel.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K6 nerede"))
S.append(q("K", ["eşleştirme"], "V04", "", "<b>Videodaki zaman–eylem eşleştirmelerinden hangisi doğrudur?</b>",
  ["Öğle – fidanı sulama", "Sabah – dinlenme", "Akşam – fidan dikme", "Sabah – fidanı sulama"], "Görsel.", {"B": "Akşam.", "C": "Sabah.", "D": "Öğle."}, "K7 zaman-eylem"))
S.append(q("Z", ["kimle"], "V04", "", "<b>Videoya göre aşağıdaki sorulardan hangisinin cevabı verilmemiştir?</b>",
  ["Fidan hangi ağacın fidanıdır?", "Fidanı kimler dikmiştir?", "Fidan nereye dikilmiştir?", "Fidan günün hangi vaktinde dikilmiştir?"], "Tür yok.", {"B": "Elif-dede.", "C": "Bahçe.", "D": "Sabah."}, "K8 cevapsız soru"))
S.append(q("O", ["anlatı"], "V05", "Dede şöyle anlatmaktadır: \"Annem, kış ortasında kağnısıyla cepheye cephane taşıdı. Yol karlıydı, üç gün yürüdü.\"\n\n", "<b>Dedenin anlattıklarına göre yolculuk ne kadar sürmüştür?</b>",
  ["Üç gün", "Bir gün", "Bir hafta", "Bir ay"], "Açık bilgi.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K9 ne kadar"))
S.append(q("Z", ["niçin"], "V05", "Dede şöyle anlatmaktadır: \"Annem, kış ortasında kağnısıyla cepheye cephane taşıdı. Yol karlıydı, üç gün yürüdü.\"\n\n", "<b>Anlatılan kişinin yolculuğa çıkma amacı hangisidir?</b>",
  ["Cepheye cephane ulaştırmak", "Pazara ürün götürmek", "Akrabalarını ziyaret etmek", "Kışı başka bir köyde geçirmek"], "Açık bilgi.", {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K10 niçin"))
S.append(q("K", ["haber"], "V06", "", "<b>Haber görüntüsüne göre istasyondaki kalabalığın nedeni hangisidir?</b>",
  ["Kış tatiline çıkan yolcular", "Trenin arızalanması", "Yeni açılan istasyon töreni", "Yaz tatilinin başlaması"], "Takvim.", {"B": "Görselde yok.", "C": "Yok.", "D": "Kar tanesi."}, "K11 neden"))
S.append(gr("K", ["sütun"], GT, "<b>Habere göre en çok yolcunun yolculuk ettiği gün hangisidir?</b>",
  ["Cumartesi", "Cuma", "Pazar", "Pazartesi"], "1800.", {"B": "1200.", "C": "900.", "D": "600."}, "K12 grafik en çok"))
S.append(gr("O", ["hesaplama"], GT, "<b>Cuma ve cumartesi günleri toplam kaç kişi yolculuk etmiştir?</b>",
  ["3000", "2400", "2700", "1800"], "1200+1800.", {"B": "Yanlış.", "C": "Yanlış.", "D": "Tek gün."}, "K13 grafik toplam"))
S.append(gr("Z", ["karşılaştırma"], GT, "<b>Grafiğe göre aşağıdakilerden hangisi doğrudur?</b>",
  ["Cumartesiden sonra yolcu sayısı her gün azalmıştır.", "Pazar günü cumadan daha çok yolcu vardır.", "Dört günde yolcu sayısı hep artmıştır.", "Pazartesi en yoğun gündür."], "1800→900→600.", {"B": "900<1200.", "C": "Azalmış.", "D": "En az."}, "K14 grafik eğilim"))
S.append(t("K", ["5N1K"], "\"Radyoda dinlenen haber: 'Dün sabah Trabzon'da düzenlenen bilgi yarışmasında Gülsüm Hanım Ortaokulu öğrencileri birinci oldu.'\"\n\n<b>Bu haberde aşağıdaki sorulardan hangisinin cevabı yoktur?</b>",
  ["Öğrenciler yarışmaya nasıl hazırlanmıştır?", "Yarışma nerede düzenlenmiştir?", "Yarışma ne zaman düzenlenmiştir?", "Yarışmada kimler birinci olmuştur?"], "Nasıl yok.", {"B": "Trabzon.", "C": "Dün sabah.", "D": "Öğrenciler."}, "K15 5N1K eksik"))
S.append(t("O", ["sıralama"], "\"Dinlenen hikâye: 'Ali, sabah kahvaltısını yaptıktan sonra çantasını hazırladı. Otobüse binmeden önce markete uğrayıp su aldı. Okula vardığında zil çalmıştı.'\"\n\n<b>Hikâyedeki olayların oluş sırası hangisidir?</b>",
  ["Kahvaltı – çanta – market – otobüs – okul", "Çanta – kahvaltı – otobüs – market – okul", "Kahvaltı – market – çanta – otobüs – okul", "Market – kahvaltı – çanta – okul – otobüs"], "Sıra ifadeleri.",
  {"B": "Kahvaltı önce.", "C": "Çanta önce.", "D": "Yanlış."}, "K16 metinde sıra"))
S.append(t("Z", ["öncüllü"], "\"Bir belgeselde: 'Anadolu parsı, 1974 yılından sonra uzun süre görülmedi. 2013'te Diyarbakır'da bir çoban tarafından fark edildi. Uzmanlar, parsın yaşadığı alanların korunması gerektiğini vurguluyor.'\"\n\nI. Pars 2013'te Diyarbakır'da görülmüştür.\nII. Parsın soyu kesin olarak tükenmiştir.\nIII. Uzmanlar parsın yaşam alanlarının korunmasını istemektedir.\n\n<b>Numaralanmış yargılardan hangileri belgeselde açıkça verilmiştir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "I, II ve III"], "II yanlış.", {"B": "III de.", "C": "II yanlış.", "D": "II yanlış."}, "K17 öncüllü belgesel"))
S.append(t("O", ["uzun şıklı"], "\"Okul anonsu: 'Değerli öğrenciler, kitap fuarı 16 Ekim Cuma günü saat 10.00'da spor salonunda açılacaktır. Fuara katılmak isteyenler kütüphaneden ücretsiz bilet alabilir.'\"\n\n<b>Anonsta verilen bilgilere göre aşağıdakilerden hangisi doğrudur?</b>",
  ["Fuar cuma sabahı spor salonunda açılacak; bilet kütüphaneden ücretsiz alınabilecektir.", "Fuar cumartesi günü kütüphanede açılacak; biletler ücretlidir.", "Fuar 14 Ekim'de spor salonunda açılacak; bilet gerekmemektedir.", "Fuar cuma akşamı bahçede açılacak; biletler kantinden alınacaktır."], "Açık bilgi.",
  {"B": "Gün, yer, ücret yanlış.", "C": "Tarih, bilet yanlış.", "D": "Saat, yer yanlış."}, "K18 anons ayrıntısı"))
S.append(t("K", ["kim"], "\"Röportaj: 'Ben Hasan Usta. Kırk yıldır bu çarşıda bakır işliyorum. Mesleği babamdan öğrendim; şimdi de oğluma öğretiyorum.'\"\n\n<b>Hasan Usta mesleğini kimden öğrenmiştir?</b>",
  ["Babasından", "Oğlundan", "Çarşıdaki komşusundan", "Bir okuldan"], "Açık.", {"B": "Öğretiyor.", "C": "Yok.", "D": "Yok."}, "K20 röportaj bilgisi"))
S.append(t("Z", ["nasıl"], "\"Bir tarif programı: 'Önce unu ve suyu karıştırıp hamur yoğuruyoruz. Hamuru yarım saat dinlendirdikten sonra açıp tepsiye koyuyoruz. Fırında 20 dakika pişiriyoruz.'\"\n\n<b>Programa göre hamur fırına girmeden önce kaç dakika dinlendirilmektedir?</b>",
  ["30", "20", "50", "10"], "Yarım saat.", {"B": "Pişirme.", "C": "Toplam.", "D": "Yok."}, "K19 süre ayrıntısı"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Haber için ne, nerede, ne zaman sorularını cevaplayınız.", "Yangın; orman; öğleden sonra", 6),
   ("b", "Ekranın altındaki boş bant için bir haber başlığı yazınız.", "Ormanda yangın: ekipler müdahale ediyor", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Videodaki olayları zaman sırasıyla yazınız.", "Sabah dikim, öğle sulama, akşam dinlenme", 6),
   ("b", "Videoda cevabı verilmeyen bir soru yazınız.", "Fidan hangi ağaçtır? vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Belgeselde gösterilen aşamaları sırasıyla yazınız.", "Yumurta, iribaş, ayaklı iribaş, kurbağa", 6),
   ("b", "Bu aşamalardan birini kendi cümlenizle anlatınız.", "Doğru anlatım", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("Z", "grafik", GT + "Değerler: cuma 1200, cumartesi 1800, pazar 900, pazartesi 600.",
  [("a", "Dört günde toplam kaç kişi yolculuk etmiştir?", "4500", 5),
   ("b", "Grafiğe dayanarak haber için iki açık bilgi cümlesi yazınız.", "Örn. En yoğun gün cumartesi oldu.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G01")))
O.append(M("Z", "metin", "Aşağıdaki haber metninin dinlendiğini düşününüz:\n\"Geçen cumartesi Bursa'da düzenlenen Gençlik Bilim Şenliği'nde 7. sınıf öğrencisi Elif Kaya, plastik atıklardan yaptığı güneş enerjili su arıtma düzeneğiyle birinci oldu. Elif, projesini altı ayda tamamladığını ve köyündeki temiz su sorununu çözmek istediğini söyledi. Ödülünü il millî eğitim müdürü verdi.\"\nBu haberin yüzey anlamını belirleyen bir özet yazınız. Özetinizde kim, ne, nerede, ne zaman, nasıl, niçin sorularının cevaplarını haberdeki bilgilere sadık kalarak veriniz ve haberde cevabı bulunmayan iki soru yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Altı sorunun doğru cevabı (her biri 5) 30; iki cevapsız soru (10); bilgiye sadakat (8); düzen ve yazım (5).", "Özet yok.",
  puan=53, beklenen="5N1K cevaplarını doğru veren, cevapsız iki soru içeren özet.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D5", "Yüzey Anlam", S, O, kok)
