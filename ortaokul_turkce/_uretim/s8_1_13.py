"""8 · T.8.1.13 · Konuşmacının sözlü olmayan mesajları."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.13"; MET = "Konuşmacının sözlü olmayan mesajlarını kavrar."; H = "1. Tema · sözlü olmayan mesajlar"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K, {"V14": "sahnede Zeynep konuşmadan eliyle bir şey anlatmaktadır (pandomim); izleyici sırasında arkadan görülen iki çocuktan soldaki Can'ın başının üstünde soru işareti, sağdaki Emre'nin başının üstünde ampul vardır."})
ILKE = "Sözlü olmayan mesajlar (yüz ifadesi, jest, el-kol hareketleri, göz teması, duruş, ses tonu) konuşmacının duygu ve düşüncelerini sözcüklerle birlikte ya da onların yerine iletir; dinleyici bunları sözlerle birlikte yorumlar."
q, t = yapici(K, ILKE, "sözlü olmayan iletişim", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["mimik"], "V01", "Konuşmacı: \"Sınavı kazandığımı öğrendiğimde...\"\n\n", "<b>Bu sözlere en uygun yüz ifadesi hangi karttadır?</b>",
  ["1. kart", "2. kart", "3. kart", "4. kart"], "Sevinç.",
  {"B": "Üzgün.", "C": "Şaşkın.", "D": "Kızgın."}, "K1 söz-mimik uyumu"))
S.append(q("O", ["jest"], "V02", "", "<b>Öğretmenin haritayı eliyle göstermesinin öğrenciler üzerindeki etkisi hangisidir?</b>",
  ["Öğrencilerin dikkatini anlatılan yere yöneltmesi", "Öğrencilerin dikkatini dağıtması", "Dersi gereksiz uzatması", "Öğrencilerin sınıftan çıkmasını sağlaması"], "Başlar haritada.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K2 yönlendiren jest"))
S.append(q("K", ["el işareti"], "V03", "", "<b>Konuşan arkadaşına \"Söylediğine katılıyorum.\" mesajını sözsüz iletmek isteyen öğrenci hangi karttaki işareti kullanmalıdır?</b>",
  ["2. kart", "1. kart", "3. kart", "Hiçbiri"], "Başparmak.",
  {"B": "Dur.", "C": "Söz.", "D": "Var."}, "K3 el işareti"))
S.append(q("Z", ["ses"], "V04", "", "<b>İki panel karşılaştırıldığında Can'ın sağdaki konuşmasında dinleyicilerin karşılaşabileceği sorun hangisidir?</b>",
  ["Sesinin cılız olması nedeniyle konuşmanın duyulmaması", "Çok yüksek sesle bağırması", "Kürsüyü kullanmaması", "Konuşmasının çok hızlı olması"], "Küçük dalga.",
  {"B": "Sol.", "C": "Kullanıyor.", "D": "Bilgi yok."}, "K4 ses yüksekliği"))
S.append(q("O", ["sütun"], "V05", "", "<b>Grafiğe göre öğrencilerin konuşmacıyı anlarken en az dikkat ettiği öge ve kişi sayısı hangisidir?</b>",
  ["Duruş – 2", "Göz teması – 6", "Ses tonu – 8", "Yüz ifadesi – 14"], "En az.",
  {"B": "Değil.", "C": "Değil.", "D": "En çok."}, "K5 sütun en az", tur="grafikli"))
S.append(q("Z", ["göz teması"], "V06", "", "<b>Sağdaki panelde dinleyicilerin başka yöne dönmesinin en olası nedeni hangisidir?</b>",
  ["Emre'nin göz temasını kesip kâğıdına bakması", "Emre'nin dinleyicilere dönük durması", "Sunumun çok kısa olması", "Dinleyicilerin konuyu bilmesi"], "Temas yok.",
  {"B": "Sol.", "C": "Bilgi yok.", "D": "Bilgi yok."}, "K6 göz teması etkisi"))
S.append(q("K", ["pasta"], "V07", "", "<b>Grafiğe göre konuşmacının el hareketlerinin yüzde kaçı konuşmaya katkı sağlamamaktadır?</b>",
  ["25", "30", "45", "75"], "Anlamsız.",
  {"B": "Vurgu.", "C": "Gösteren.", "D": "Katkılı toplam."}, "K7 pasta anlamsız", tur="grafikli"))
S.append(q("O", ["duruş"], "V08", "", "<b>Defne'nin soldaki duruşu dinleyicilere hangi mesajı verir?</b>",
  ["Kendine güvendiğini ve dinleyicilerle iletişim kurmak istediğini", "Çok yorgun olduğunu", "Konuşmak istemediğini", "Utandığını"], "Dik, dönük.",
  {"B": "Değil.", "C": "Ters.", "D": "Sağ."}, "K8 duruş mesajı"))
S.append(q("Z", ["kütüphane"], "V09", "", "<b>Kütüphanecinin avucunu öne açması Ali'ye hangi mesajı iletmektedir?</b>",
  ["\"Dur, burada yüksek sesle konuşma.\"", "\"Gel, yanıma otur.\"", "\"Kitabını bana ver.\"", "\"Aferin, çok güzel.\""], "Dur + levha.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K9 dur işareti"))
S.append(q("O", ["çizgi"], "V11", "", "<b>Grafiğe göre Zeynep'in göz teması süresi 1. provadan 5. provaya kaç dakika artmıştır?</b>",
  ["3", "3,5", "2,5", "2"], "3,5-0,5.",
  {"B": "Son değer.", "C": "Yanlış.", "D": "Yanlış."}, "K10 çizgi artış", tur="grafikli"))
S.append(q("K", ["görüntülü"], "V12", "", "<b>Ali'nin soldaki görüşmede sağdakine göre daha fazla yararlanabildiği ileti türü hangisidir?</b>",
  ["Dedesinin yüz ifadesi", "Dedesinin ses tonu", "Dedesinin söylediği sözcükler", "Dedesinin konuşma hızı"], "Görüntü.",
  {"B": "İkisinde var.", "C": "İkisinde var.", "D": "İkisinde var."}, "K11 görüntülü görüşme"))
S.append(q("Z", ["pandomim"], "V14", "", "<b>Can ve Emre'nin başlarının üstündeki simgeler pandomim için neyi gösterir?</b>",
  ["Aynı sözsüz mesajı Emre'nin anladığını, Can'ın anlamadığını", "İkisinin de mesajı anlamadığını", "İkisinin de mesajı anladığını", "Can'ın anladığını, Emre'nin anlamadığını"], "Ampul/soru.",
  {"B": "Ampul var.", "C": "Soru işareti var.", "D": "Ters."}, "K12 pandomim yorumu"))
S.append(q("O", ["ses tonu"], "V15", "", "<b>Grafiğe göre dinleyicinin dikkatini daha iyi çekmesi beklenen konuşmacı ve nedeni hangisidir?</b>",
  ["B; ses yüksekliğini vurgulara göre değiştirdiği için", "A; sesi tekdüze olduğu için", "A; sesini hiç yükseltmediği için", "B; sürekli aynı yükseklikte konuştuğu için"], "Vurgulu ton.",
  {"B": "Tekdüze kötü.", "C": "Tekdüze.", "D": "B değişken."}, "K13 ses tonu grafiği", tur="grafikli"))
S.append(t("K", ["tanım"], "<b>Aşağıdakilerden hangisi sözlü olmayan bir mesaj <u>değildir</u>?</b>",
  ["Konuşmacının kullandığı sözcükler", "Yüz ifadesi", "El-kol hareketleri", "Göz teması"], "Sözlü.",
  {"B": "Sözsüz.", "C": "Sözsüz.", "D": "Sözsüz."}, "K14 sözlü olmayan değil"))
S.append(t("O", ["uyumsuzluk"], "\"Konuşmacı gülümseyerek ve neşeli bir ses tonuyla 'Bugün çok üzücü bir haber vereceğim.' dedi.\"\n\n<b>Bu durumda dinleyicinin yaşayabileceği sorun hangisidir?</b>",
  ["Sözlerle sözsüz mesajlar çeliştiği için mesajı doğru yorumlayamaması", "Konuşmacıyı hiç duyamaması", "Konuşmayı çok uzun bulması", "Konuşmacının adını öğrenememesi"], "Çelişki.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K15 söz-mimik çelişkisi"))
S.append(t("Z", ["öncüllü"], "\"Sunum yapan Elif: (I) Önemli bir bilgiyi söylerken sesini yükseltti. (II) Konuşma boyunca kollarını göğsünde kavuşturdu. (III) Dinleyicilerin hepsiyle sırayla göz teması kurdu.\"\n\n<b>Elif'in hangi davranışları dinleyicilere olumlu sözsüz mesajlar verir?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II kapalı duruş.",
  {"B": "Olumsuz.", "C": "II.", "D": "II."}, "K16 öncüllü sözsüz mesaj"))
S.append(t("O", ["yorum"], "\"Öğretmen sınıfa girdiğinde kaşlarını çatmış, kollarını kavuşturmuş ve sessizce sınıfa bakıyordu.\"\n\n<b>Öğrencilerin öğretmenin sözsüz mesajından çıkarabileceği en olası anlam hangisidir?</b>",
  ["Öğretmenin bir duruma kızgın ya da üzgün olduğu", "Öğretmenin çok neşeli olduğu", "Öğretmenin ders anlatmaya hazır ve heyecanlı olduğu", "Öğretmenin öğrencileri tebrik edeceği"], "Kızgınlık.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K17 sözsüz mesaj yorumu"))
S.append(t("K", ["önem"], "<b>Dinleyicinin konuşmacının sözlü olmayan mesajlarına dikkat etmesinin en önemli yararı hangisidir?</b>",
  ["Konuşmacının duygu ve niyetini daha doğru anlaması", "Konuşmayı dinlemek zorunda kalmaması", "Konuşmacının sözlerini önemsememesi", "Konuşmanın daha kısa sürmesi"], "Tam anlama.",
  {"B": "Ters.", "C": "Ters.", "D": "Değil."}, "K18 sözsüz mesajın yararı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki dinleyicilerden hangisi konuşmacının sözlü olmayan mesajlarını en doğru biçimde değerlendirmiştir?</b>",
  ["Ece, konuşmacının sesinin titrediğini ve ellerinin hafifçe sallandığını fark edince onun heyecanlı olduğunu düşündü ve sözlerini bu duyguyla birlikte yorumladı.", "Kaan, konuşmacının yalnızca kıyafetine dikkat etti.", "Nehir, konuşmacının yüzüne hiç bakmadan yalnızca not aldı.", "Umut, konuşmacının gülümsemesini her zaman alay ettiği biçiminde yorumladı."], "Sözlerle birlikte.",
  {"B": "Yüzeysel.", "C": "Eksik.", "D": "Önyargı."}, "K19 doğru değerlendirme"))
S.append(t("O", ["dönüşüm"], "\"Konuşmacı 'Bu konu çok önemli!' derken...\"\n\n<b>Bu sözü desteklemek için konuşmacının yapabileceği en uygun sözsüz davranış hangisidir?</b>",
  ["Sesini biraz yükseltip dinleyicilere bakarak eliyle vurgu yapmak", "Gözlerini yere indirmek", "Esneyerek konuşmak", "Arkasını dinleyicilere dönmek"], "Vurgu.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K20 sözü destekleyen davranış"))
O = []
O.append(om("K", "V10", [("a", "Tablonun iki sütun başlığını 'Öge' ve 'Dinleyiciye verdiği mesaj' olarak düşünüp her satırı doldurunuz.", "Dört uygun mesaj", 8), ("b", "Bu ögelerden sizce en etkili olanı gerekçesiyle belirtiniz.", "Gerekçe", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V13", [("a", "Mesajlaşmada yüz simgelerinin hangi sözsüz ögenin yerini tuttuğunu yazınız.", "Yüz ifadesi/mimik", 4), ("b", "Yüz yüze konuşma ile mesajlaşma arasındaki farkı sözsüz mesajlar açısından açıklayınız.", "Yüz yüzede doğal; mesajda simgeyle sınırlı", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V08", [("a", "Defne'nin iki duruşunun dinleyiciye verdiği mesajları karşılaştırınız.", "Güven / çekingenlik", 6), ("b", "Sağdaki Defne'ye iki öneri yazınız.", "Dik dur, dinleyiciye bak", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V05", [("a", "Grafikteki ögeleri en çoktan en aza sıralayınız.", "Yüz, el-kol, ses, göz, duruş", 5), ("b", "Duruşun az fark edilmesinin nedenini yorumlayınız.", "Uygun yorum", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Son izlediğiniz bir konuşmayı, sunumu ya da haber programını düşününüz. Konuşmacının yüz ifadesi, el-kol hareketleri, göz teması, duruş ve ses tonu gibi sözlü olmayan mesajlarından en az üçünü gözlemlediğiniz örneklerle açıklayınız; bu mesajların konuşmacının sözleriyle uyumlu olup olmadığını değerlendiren bir yazı yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç öge ve örnekleri (24); uyum değerlendirmesi (14); sonuç (6); yazım (9).", "Metin yok.",
  puan=53, beklenen="Konuşmacının sözsüz mesajlarını örnekleyip sözlerle uyumunu değerlendiren yazı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_13", "Sözlü olmayan mesajlar", S, O, kok)
