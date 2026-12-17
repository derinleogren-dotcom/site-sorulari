"""8 · T.8.1.11 · Medya metinlerini değerlendirme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.11"; MET = "Dinledikleri/izledikleri medya metinlerini değerlendirir. Medya metinlerinin amacını ve kaynağını sorgulamaları sağlanır."; H = "1. Tema · medya metinlerini değerlendirme"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K, {"V06": "masadaki radyodan ses dalgaları yayılmaktadır; yanında dede dinlemektedir; radyonun üstündeki balonda kırmızı bir sağlık (ilk yardım) haçı ve ünlem vardır."})
ILKE = "Medya metinlerini değerlendirmek; metni kimin hazırladığını, amacının (bilgilendirme, eğlendirme, ikna etme, kültür aktarma) ne olduğunu, kaynağının güvenilirliğini ve hedef kitlesini sorgulamaktır."
q, t = yapici(K, ILKE, "medya okuryazarlığı", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["reklam"], "V01", "", "<b>Anne ile Can'ın izlediği medya metninin temel amacı hangisidir?</b>",
  ["İzleyiciyi ürünü satın almaya ikna etmek", "Haber vermek", "Kültür aktarmak", "Bilimsel bilgi vermek"], "Reklam.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 reklam amacı"))
S.append(q("O", ["iki ekran"], "V02", "", "<b>İki ekrandaki medya metinlerinin amaçları sırasıyla hangisidir?</b>",
  ["Bilgilendirme – ikna etme", "İkna etme – bilgilendirme", "Eğlendirme – kültür aktarma", "Bilgilendirme – bilgilendirme"], "Haber/tanıtım.",
  {"B": "Ters.", "C": "Değil.", "D": "İkinci reklam."}, "K2 amaç karşılaştırma"))
S.append(q("Z", ["video platformu"], "V03", "", "<b>Defne'nin izlediği videoyu değerlendirirken sorması gereken en önemli soru hangisidir?</b>",
  ["\"Bu kişi telefonu tanıtmak için bir firmadan destek almış olabilir mi?\"", "\"Videodaki kalpler kaç tane?\"", "\"Kadının saçı ne renk?\"", "\"Video hangi gün çekilmiş?\""], "Gizli reklam.",
  {"B": "Yüzeysel.", "C": "İlgisiz.", "D": "İkincil."}, "K3 gizli reklam sorusu"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre öğrencilerin en çok zaman ayırdığı medya türü ve süresi hangisidir?</b>",
  ["Video platformu – 120 dakika", "Sosyal medya – 90 dakika", "Televizyon – 60 dakika", "Radyo/podcast – 10 dakika"], "En çok.",
  {"B": "İkinci.", "C": "Üçüncü.", "D": "En az."}, "K4 sütun en çok", tur="grafikli"))
S.append(q("O", ["kaynak"], "V05", "", "<b>Kaynak kartlarından hangisi bilginin güvenilirliği açısından en çok sorgulanmalıdır?</b>",
  ["2. kart: kimliği belirsiz hesap", "1. kart: resmî kurum", "3. kart: bilim insanı", "Hepsi eşit güvenilirdir"], "Belirsiz kaynak.",
  {"B": "Güvenilir.", "C": "Güvenilir.", "D": "Değil."}, "K5 kaynak güvenilirliği"))
S.append(q("Z", ["radyo reklamı"], "V06", "Reklam: \"Bu ilacı kullanan herkes bir günde iyileşiyor!\"\n\n", "<b>Dedenin bu reklama karşı takınması gereken en doğru tutum hangisidir?</b>",
  ["İddiayı sorgulayıp ilaç kullanmadan önce doktora danışmak", "Hemen ilacı satın almak", "Reklamı herkese önermek", "Reklamın doğru olduğunu kabul etmek"], "Sorgulama.",
  {"B": "Sorgusuz.", "C": "Sorgusuz.", "D": "Sorgusuz."}, "K6 abartılı iddia"))
S.append(q("O", ["pasta"], "V07", "", "<b>Grafiğe göre izlenen videolarda bilgilendirme ve kültür aktarma amaçlı olanların toplam oranı yüzde kaçtır?</b>",
  ["35", "45", "25", "20"], "25+10.",
  {"B": "Eğlendirme.", "C": "Yalnız bilgi.", "D": "İkna."}, "K7 pasta toplam", tur="grafikli"))
S.append(q("K", ["kamu spotu"], "V08", "", "<b>Ailenin izlediği kamu spotunun amacı hangisidir?</b>",
  ["Toplumu ağaç dikmeye ve doğayı korumaya özendirmek", "Fidan satışı yapmak", "Eğlenceli bir yarışma sunmak", "Hava durumunu bildirmek"], "Kamu yararı.",
  {"B": "Ticari değil.", "C": "Değil.", "D": "Değil."}, "K8 kamu spotu"))
S.append(q("Z", ["iki ekran"], "V09", "", "<b>İki ekrandaki programların amaçları ile ilgili hangisi doğrudur?</b>",
  ["Birincisi bilgilendirmeyi, ikincisi eğlendirmeyi amaçlar.", "İkisi de ikna etmeyi amaçlar.", "Birincisi eğlendirmeyi, ikincisi bilgilendirmeyi amaçlar.", "İkisi de haber vermeyi amaçlar."], "Belgesel/eğlence.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K9 program amaçları"))
S.append(q("O", ["sorular"], "V10", "", "<b>Dört karttaki sorular medya metinleri için hangi işlevi görür?</b>",
  ["Metni hazırlayanı, amacını, kaynağını ve hedef kitlesini sorgulamayı", "Metni ezberlemeyi", "Metni daha hızlı izlemeyi", "Metni yalnızca beğenmeyi"], "Medya soruları.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K10 sorgulama soruları"))
S.append(q("K", ["çizgi"], "V11", "", "<b>Grafiğe göre Can'ın ekran süresinin en yüksek olduğu gün ve süre hangisidir?</b>",
  ["Cumartesi – 5 saat", "Cuma – 4 saat", "Pazar – 4,5 saat", "Çarşamba – 3 saat"], "En yüksek.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K11 çizgi en yüksek", tur="grafikli"))
S.append(q("Z", ["gruplu sütun"], "V13", "", "<b>Grafikten çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Reklamın oyuncağı isteme üzerindeki etkisi en çok küçük yaş grubunda görülmektedir.", "Reklam hiçbir yaş grubunu etkilememiştir.", "Yaş arttıkça reklamın etkisi artmaktadır.", "Reklamı izlemeyenler oyuncağı daha çok istemiştir."], "75-30=45 en büyük.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K12 gruplu yorum", tur="grafikli"))
S.append(q("O", ["pano"], "V12", "", "<b>Ali ve Zeynep'in reklam panosunu değerlendirirken öncelikle sorgulaması gereken nokta hangisidir?</b>",
  ["Panonun hangi ürünü kime satmak için hazırlandığı", "Panonun kaç metre yüksekliğinde olduğu", "Yıldızların rengi", "Panonun hangi sokakta olduğu"], "Amaç + hedef.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K13 pano sorgulama"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi medya metinlerinin amaçlarından biri <u>değildir</u>?</b>",
  ["Okuyucunun yazım kurallarını ezberlemesini sağlamak", "Bilgilendirmek", "Eğlendirmek", "İkna etmek"], "Değil.",
  {"B": "Amaç.", "C": "Amaç.", "D": "Amaç."}, "K14 amaç olmayan"))
S.append(t("O", ["haber"], "\"Sosyal medyada paylaşılan bir gönderi: 'Yarından itibaren okullar bir ay tatil! Hemen paylaş!' Gönderinin altında kaynak belirtilmemiştir.\"\n\n<b>Bu gönderiyi değerlendiren bir öğrencinin yapması gereken en doğru davranış hangisidir?</b>",
  ["Bilgiyi resmî kurumun sitesinden doğrulamadan paylaşmamak", "Gönderiyi hemen paylaşmak", "Tatil planı yapmaya başlamak", "Gönderiyi yazanı tebrik etmek"], "Doğrulama.",
  {"B": "Sorgusuz.", "C": "Sorgusuz.", "D": "İlgisiz."}, "K15 kaynaksız gönderi"))
S.append(t("Z", ["öncüllü"], "\"Bir videoyu değerlendiren Emre şu soruları sordu: (I) 'Bu videoyu kim hazırladı?' (II) 'Video hangi amaçla yapılmış?' (III) 'Videoda kullanılan müzik kaç saniye sürdü?'\"\n\n<b>Emre'nin hangi soruları medya metnini değerlendirmeye yöneliktir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "III ilgisiz.",
  {"B": "İlgisiz.", "C": "III.", "D": "III."}, "K16 öncüllü sorgulama"))
S.append(t("O", ["hedef kitle"], "\"Bir reklam çizgi film karakterleri, parlak renkler ve şarkılarla hazırlanmış; hafta sonu sabahları yayımlanıyor.\"\n\n<b>Bu reklamın hedef kitlesi en çok hangisidir?</b>",
  ["Çocuklar", "Emekliler", "İş insanları", "Üniversite öğrencileri"], "İpuçları.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K17 hedef kitle"))
S.append(t("K", ["yarar"], "<b>Medya metinlerinin amacını ve kaynağını sorgulamanın bireye en önemli katkısı hangisidir?</b>",
  ["Yanıltıcı bilgi ve reklamlara karşı bilinçli bir izleyici olmasını sağlaması", "Daha çok ekran başında kalmasını sağlaması", "Her reklama güvenmesini sağlaması", "Medya kullanmayı bırakmasını sağlaması"], "Bilinç.",
  {"B": "Ters.", "C": "Ters.", "D": "Aşırı."}, "K18 sorgulama katkısı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi izlediği bir medya metnini en doğru biçimde değerlendirmiştir?</b>",
  ["Nehir, izlediği sağlık videosunu kimin hazırladığını araştırdı, videonun bir ürün satmayı amaçlayıp amaçlamadığını düşündü ve verilen bilgileri Sağlık Bakanlığının sitesiyle karşılaştırdı.", "Kaan, videoda çok beğeni olduğu için bilgilerin doğru olduğuna karar verdi.", "Ece, videodaki kişi ünlü olduğu için her söylediğine inandı.", "Umut, videonun yalnızca başlığına bakarak paylaştı."], "Çok yönlü.",
  {"B": "Popülerlik.", "C": "Ünlü etkisi.", "D": "Yüzeysel."}, "K19 doğru değerlendirme"))
S.append(t("O", ["tür"], "\"Bir televizyon kanalında, geleneksel el sanatlarımızı tanıtan ve ustaların çalışmalarını gösteren bir program yayımlanmaktadır.\"\n\n<b>Bu programın amacı en çok hangisidir?</b>",
  ["Kültür aktarma", "İkna etme", "Reklam yapma", "Eğlendirme"], "Gelenek.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K20 kültür aktarma"))
O = []
O.append(om("K", "V10", [("a", "Son izlediğiniz bir reklamı dört karttaki sorulara göre değerlendiriniz.", "Dört soruya uygun cevap", 8), ("b", "Bu değerlendirmenin size yararını yazınız.", "Bilinçli izleyici", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V05", [("a", "Üç kaynağı güvenilirlik açısından sıralayınız.", "Resmî kurum, bilim insanı, belirsiz hesap (ilk ikisi güvenilir)", 6), ("b", "Kimliği belirsiz hesaptan gelen bilgiyi nasıl doğrulayacağınızı yazınız.", "Resmî kaynakla karşılaştırma", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V03", [("a", "Videonun amacını belirtiniz.", "İkna/tanıtım", 4), ("b", "Defne'nin bu videoyu izlerken sorması gereken iki soru yazınız.", "Kim hazırladı, destek aldı mı", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("Z", "V11", [("a", "Can'ın hafta içi (Pzt-Cuma) toplam ekran süresini hesaplayınız.", "13,5 saat", 5), ("b", "Can'a ekran süresini dengelemesi için bir öneri yazınız.", "Uygun öneri", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Son izlediğiniz bir reklamı, haberi ya da videoyu seçiniz. Bu medya metnini değerlendiren bir yazı yazınız. Yazınızda metni kimin hazırladığını, amacını, kaynağının güvenilirliğini ve hedef kitlesini sorgulayınız; metne güvenip güvenmediğinizi gerekçeleriyle belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Hazırlayan (8); amaç (10); kaynak güvenilirliği (10); hedef kitle (8); gerekçeli sonuç (10); yazım (7).", "Metin yok.",
  puan=53, beklenen="Bir medya metnini amaç, kaynak ve hedef kitle yönünden değerlendiren yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_11", "Medya metinlerini değerlendirme", S, O, kok)
