"""7 · T.D.7.23 · Dinlediğini değerlendirme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.D.7.23"; MET = "Dinlediğini/izlediğini değerlendirebilme"
H = "1. Tema · 5-6. hafta · dinlediğini değerlendirme"
ETIKETLI = {}
TARIF = {
 "V01": "Yıldızlı değerlendirme formu: ses 4, görsel 2, süre 5, fikir 3.", "V02": "Kerem iddiayı iki kaynaktan doğruluyor.", "V03": "Hava durumunda tutarsızlık.",
 "V04": "İki video: hedefe ulaşan ve ulaşamayan.", "V05": "Defne'nin sunumuna yüz kartlarıyla geri bildirim.", "V06": "Yatay sütun grafik: belgesele verilen puanlar.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "bir videoyu değerlendirmek için doldurulmuş yıldızlı bir form vardır: ses (hoparlör simgesi) 4 yıldız, görseller (göz simgesi) 2 yıldız, süre (saat simgesi) 5 yıldız, fikir (ampul simgesi) 3 yıldız; her satır en çok 5 yıldızdır.",
"V02": "solda televizyonda ay ve dünyayla ilgili bir iddia ve büyük bir soru işareti; sağda Kerem masada ansiklopedi ve atlas açmış, büyüteçle bakmaktadır; iki kaynağın üstünde yeşil tik vardır.",
"V03": "bir hava durumu sunucusunun arkasındaki ekranda parlak güneş ve yaz plajı vardır; sunucunun konuşma balonunda ise kar tanesi ve şemsiye bulunur. İzleyen Ayşe'nin düşünce balonunda soru işareti vardır.",
"V04": "aynı konuyu (kelebeğin yaşam döngüsü) anlatan iki video kartı ve altlarında hedef tahtaları vardır: 1. videonun simgeleri düzenli sıralanmıştır ve okları hedefin merkezindedir; 2. videonun simgeleri dağınıktır ve oku hedefin kenarındadır.",
"V05": "sunumunu bitiren Defne tahtanın önündedir; sıralarda oturan dört öğrenci yüz kartları kaldırmıştır: ikisi gülen, biri düşünceli, biri şaşkın yüz.",
"V06": "sınıfın izlediği bir belgesele verdiği puanların dağılımını gösteren yatay sütun grafik vardır: 1 yıldız 1, 2 yıldız 3, 3 yıldız 6, 4 yıldız 11, 5 yıldız 5 öğrenci.",
}.items()}
ILKE = "Dinleyici; dinlediğini içerik, doğruluk, tutarlılık, amaca uygunluk, sunum ve süre ölçütlerine göre değerlendirir, gerekçeli yargıya varır."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="değerlendirme", mantik=mantik, **k, **V(v))
def gr(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", R + D["V06"] + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="değerlendirme", mantik=mantik, **k, **V("V06"))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="değerlendirme", mantik=mantik, **k)
S = []
S.append(q("K", ["form"], "V01", "", "<b>Forma göre videonun en zayıf yönü hangisidir?</b>",
  ["Görseller", "Ses", "Süre", "Fikir"], "2 yıldız.", {"B": "4.", "C": "5.", "D": "3."}, "K1 en zayıf ölçüt"))
S.append(q("O", ["öneri"], "V01", "", "<b>Formu dolduran öğrencinin videonun hazırlayıcısına vereceği en yerinde öneri hangisidir?</b>",
  ["\"Konuyu destekleyen daha açık ve nitelikli görseller kullanabilirsin.\"", "\"Videonu daha kısa tutmalısın.\"", "\"Sesin çok kötüydü, yeniden kaydetmelisin.\"", "\"Videonun hiçbir eksiği yok.\""], "En zayıf görsel.",
  {"B": "Süre 5.", "C": "Ses 4.", "D": "Eksik var."}, "K2 forma göre öneri"))
S.append(q("K", ["doğrulama"], "V02", "", "<b>Kerem'in davranışı hangi değerlendirme ölçütüne yöneliktir?</b>",
  ["Dinlediği bilginin doğruluğunu farklı kaynaklardan kontrol etme", "Programın süresini ölçme", "Sunucunun ses tonunu değerlendirme", "Programın görsel tasarımını değerlendirme"], "İki kaynak.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K3 doğruluk"))
S.append(q("Z", ["öncüllü"], "V02", "I. Kerem, iddiayı hemen doğru kabul etmemiştir.\nII. Kerem güvenilir basılı kaynaklara başvurmuştur.\nIII. Kerem iddiayı yalnızca bir kaynaktan kontrol etmiştir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "İki kaynak.", {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K4 öncüllü doğrulama"))
S.append(q("O", ["tutarsızlık"], "V03", "", "<b>Ayşe'nin soru işaretiyle fark ettiği sorun hangisidir?</b>",
  ["Sunucunun sözleri ile ekrandaki görüntünün birbiriyle çelişmesi", "Sunucunun çok hızlı konuşması", "Programın çok uzun sürmesi", "Ekrandaki görüntünün renksiz olması"], "Kar vs güneş.",
  {"B": "Yok.", "C": "Yok.", "D": "Renkli."}, "K5 tutarsızlık"))
S.append(q("K", ["amaç"], "V04", "", "<b>Görsele göre hangi video amacına daha çok ulaşmıştır ve neden?</b>",
  ["1. video; bilgileri düzenli sunduğu için", "2. video; daha çok simge kullandığı için", "İkisi de eşit ölçüde; konu aynı olduğu için", "2. video; daha renkli olduğu için"], "Merkez.",
  {"B": "Dağınık.", "C": "Hedefler farklı.", "D": "Dayanaksız."}, "K6 amaca ulaşma"))
S.append(q("Z", ["ölçüt"], "V04", "", "<b>Görseldeki karşılaştırma, bir izleme metnini değerlendirirken hangi ölçütün önemini vurgulamaktadır?</b>",
  ["Bilgilerin düzenli ve mantıklı bir sırayla sunulması", "Videonun süresinin kısa olması", "Videoda müzik kullanılması", "Videonun izlenme sayısı"], "Düzen.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K7 düzen ölçütü"))
S.append(q("O", ["akran"], "V05", "", "<b>Defne'nin sunumu hakkında yüz kartlarından çıkarılabilecek en doğru değerlendirme hangisidir?</b>",
  ["Sunum genel olarak beğenilmiş; ancak bazı dinleyiciler bazı noktaları anlamakta zorlanmıştır.", "Sunumu hiç kimse beğenmemiştir.", "Sunum herkes tarafından eksiksiz anlaşılmıştır.", "Dinleyiciler sunumu dinlememiştir."], "2 gülen, düşünceli, şaşkın.",
  {"B": "Ters.", "C": "Şaşkın var.", "D": "Kart kaldırdılar."}, "K8 akran geri bildirimi"))
S.append(q("Z", ["sonraki adım"], "V05", "", "<b>Defne'nin bu geri bildirimden sonra yapması gereken en uygun davranış hangisidir?</b>",
  ["Düşünceli ve şaşkın yüz kartı kaldıran arkadaşlarına neyi anlamadıklarını sormak", "Yalnızca gülen yüzleri dikkate almak", "Sunumunu bir daha yapmamak", "Arkadaşlarının kartlarını görmezden gelmek"], "Gelişim.",
  {"B": "Eksik.", "C": "Kaçınma.", "D": "Kaçınma."}, "K9 geri bildirimi kullanma"))
S.append(gr("K", ["yatay sütun"], "<b>Grafiğe göre belgesele en çok verilen puan hangisidir?</b>",
  ["4 yıldız", "5 yıldız", "3 yıldız", "1 yıldız"], "11.", {"B": "5.", "C": "6.", "D": "1."}, "K10 grafik en çok"))
S.append(gr("O", ["hesaplama"], "<b>Belgesele 4 ya da 5 yıldız veren öğrenci sayısı kaçtır?</b>",
  ["16", "11", "26", "10"], "11+5.", {"B": "Tek.", "C": "Toplam.", "D": "Alt puanlar."}, "K11 grafik toplam"))
S.append(gr("Z", ["genel yargı"], "<b>Grafiğe göre sınıfın belgeseli genel değerlendirmesi ile ilgili en doğru yargı hangisidir?</b>",
  ["Sınıfın çoğunluğu belgeseli başarılı bulmuştur.", "Sınıfın çoğunluğu belgeseli başarısız bulmuştur.", "Sınıfın tamamı belgesele 5 yıldız vermiştir.", "Puanlar eşit dağılmıştır."], "16/26 yüksek.",
  {"B": "Ters.", "C": "5 kişi.", "D": "Eşit değil."}, "K12 grafik genel yargı"))
S.append(q("O", ["gerekçe"], "V06", "Belgesele 1 yıldız veren öğrenci \"Hiç beğenmedim.\" demiştir.\n\n", "<b>Bu öğrencinin değerlendirmesindeki eksiklik hangisidir?</b>",
  ["Yargısını gerekçelendirmemesi", "Puanının çok yüksek olması", "Belgeseli izlememesi", "Çoğunluğa uymuş olması"], "Gerekçe yok.",
  {"B": "Düşük.", "C": "Dayanaksız.", "D": "Ters."}, "K13 gerekçesiz yargı"))
S.append(t("K", ["ölçüt"], "<b>Aşağıdakilerden hangisi dinlenen bir bilgilendirici metni değerlendirmede kullanılacak bir ölçüt değildir?</b>",
  ["Konuşmacının giydiği kıyafetin rengi", "Bilgilerin doğruluğu", "Anlatımın açıklığı", "Konunun amaca uygun işlenmesi"], "İlgisiz.",
  {"B": "Ölçüt.", "C": "Ölçüt.", "D": "Ölçüt."}, "K14 ölçüt dışı"))
S.append(t("O", ["nesnellik"], "\"Can, bir belgesel hakkında şunları söylemiştir: 'Belgeseldeki bilgiler güncel kaynaklara dayanıyordu ve konu adım adım anlatılmıştı; ancak bazı bölümlerde müzik konuşmayı bastırıyordu.'\"\n\n<b>Can'ın değerlendirmesiyle ilgili en doğru yargı hangisidir?</b>",
  ["Güçlü ve zayıf yönleri gerekçeleriyle belirten dengeli bir değerlendirmedir.", "Yalnızca olumsuz yönlere odaklanmıştır.", "Gerekçesiz bir yargıdır.", "Yalnızca kişisel zevkine dayanmaktadır."], "Dengeli.",
  {"B": "Olumlu da var.", "C": "Gerekçeli.", "D": "Ölçütlü."}, "K15 dengeli değerlendirme"))
S.append(t("Z", ["öncüllü"], "\"Bir konuşmacı: 'Bu ilacı kullanan herkes bir günde iyileşiyor. Ben de kullandım. Bütün doktorlar bunu biliyor ama söylemiyor.'\"\n\nI. Konuşmacı iddiasını güvenilir bir kaynağa dayandırmamıştır.\nII. Konuşmacı aşırı genellemeler yapmıştır.\nIII. Konuşmacının bilgileri bilimsel araştırmalarla desteklenmiştir.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yok.", {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K16 öncüllü güvenilirlik"))
S.append(t("O", ["uzun şıklı"], "<b>Aşağıdaki öğrenci yorumlarından hangisi dinlediğini değerlendirmeye en iyi örnektir?</b>",
  ["\"Konuşmacı geri dönüşümün önemini istatistiklerle destekledi; ancak çözüm önerileri genel kaldı, okulda uygulanabilecek somut adımlar verilmedi.\"", "\"Konuşma çok güzeldi, herkesin dinlemesini isterim, gerçekten çok beğendim.\"", "\"Konuşmacının sesi çok hoşuma gitti, bence çok yetenekli biri.\"", "\"Konuşma uzundu, o yüzden sonunu tam dinleyemedim ama sanırım iyiydi.\""], "Ölçütlü, gerekçeli.",
  {"B": "Gerekçesiz.", "C": "Kişisel.", "D": "Dinlememiş."}, "K17 nitelikli değerlendirme"))
S.append(t("K", ["tutarlılık"], "\"Bir konuşmacı önce 'Şeker sağlığa çok zararlıdır.' demiş, konuşmanın sonunda ise 'Her gün bol şekerli tatlı yiyin, enerji verir.' diye öneride bulunmuştur.\"\n\n<b>Bu konuşmanın en önemli kusuru hangisidir?</b>",
  ["Konuşmacının kendi söyledikleriyle çelişmesi", "Konuşmanın kısa olması", "Konuşmacının örnek vermesi", "Konuşmanın sağlıkla ilgili olması"], "Tutarsızlık.",
  {"B": "Yok.", "C": "Kusur değil.", "D": "Kusur değil."}, "K18 iç tutarlılık"))
S.append(t("Z", ["sıralama"], "I. Ölçütlere göre güçlü ve zayıf yönleri belirleme\nII. Dinlemeden önce değerlendirme ölçütlerini belirleme\nIII. Gerekçeli bir genel yargıya varma\nIV. Dikkatle dinleyip not alma\n\n<b>Dinlediğini değerlendirme sürecinin doğru sıralaması hangisidir?</b>",
  ["II – IV – I – III", "IV – II – I – III", "II – I – IV – III", "IV – I – II – III"], "Ölçüt, dinleme, analiz, yargı.",
  {"B": "Ölçüt önce.", "C": "Dinleme önce.", "D": "Ölçüt önce."}, "K19 süreç sırası"))
S.append(t("O", ["amaç-ürün"], "\"Bir sunumun amacı 'Dinleyicileri su tasarrufu yapmaya ikna etmek' olarak belirtilmiştir. Sunumda suyun kimyasal yapısı ayrıntılı anlatılmış, tasarruf yollarından hiç söz edilmemiştir.\"\n\n<b>Bu sunumla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Sunum, belirtilen amaca ulaşamamıştır.", "Sunum, amacına tam olarak ulaşmıştır.", "Sunum çok kısa olduğu için başarısızdır.", "Sunumun amacı bilgilendirmektir, bu yüzden başarılıdır."], "Amaç-içerik uyumsuz.",
  {"B": "Ters.", "C": "Süre yok.", "D": "Amaç ikna."}, "K20 amaç-içerik uyumu"))
O = []
O.append(M("K", "resim", R + D["V01"].strip(),
  [("a", "Videonun en güçlü ve en zayıf yönlerini yazınız.", "Güçlü: süre (5); zayıf: görseller (2)", 6),
   ("b", "Videonun toplam puanını ve en zayıf yön için bir öneriyi yazınız.", "14/20; daha açık görseller", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V01")))
O.append(M("O", "resim", R + D["V03"].strip(),
  [("a", "Hava durumu yayınındaki tutarsızlığı açıklayınız.", "Ekranda güneş/yaz, sunucu kar/yağmur söylüyor", 6),
   ("b", "Ayşe'nin doğru bilgiye ulaşmak için yapabileceği iki şeyi yazınız.", "Resmî meteoroloji sitesine bakmak, başka kanala bakmak", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V03")))
O.append(M("O", "resim", R + D["V05"].strip(),
  [("a", "Yüz kartlarına göre sunumu değerlendiriniz.", "Genel beğenilmiş; anlaşılmayan noktalar var", 6),
   ("b", "Defne'nin sunumunu geliştirmek için iki öneri yazınız.", "Zor kısımlara örnek eklemek, soru almak", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V05")))
O.append(M("Z", "grafik", R + D["V06"].strip(),
  [("a", "Belgeseli kaç öğrenci değerlendirmiştir ve 3 yıldızın altında puan verenler kaç kişidir?", "26; 4", 5),
   ("b", "Grafiğe dayanarak belgesel hakkında gerekçeli bir genel yargı yazınız.", "Çoğunluk 4-5 yıldız verdi; başarılı bulunmuş", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("V06")))
O.append(M("Z", "metin", "Son zamanlarda izlediğiniz bir belgeseli, haberi ya da dinlediğiniz bir sunumu değerlendiren bir yazı yazınız. Yazınızda önce kullanacağınız en az dört değerlendirme ölçütünü belirtiniz (doğruluk, düzen, amaca uygunluk, sunum vb.); her ölçüte göre içeriğin güçlü ve zayıf yönlerini örneklerle açıklayınız ve gerekçeli bir genel yargıyla yazınızı bitiriniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Dört ölçüt (8); ölçüt bazında örnekli değerlendirme (24); gerekçeli genel yargı (12); düzen ve yazım (9).", "Yazı yok.",
  puan=53, beklenen="Ölçütleri belirleyip örneklerle değerlendiren ve gerekçeli yargıya varan yazı.", cevap_mm=140))
bitir(7, K, MET, H, "T7_D23", "Dinlediğini Değerlendirme", S, O, kok)
