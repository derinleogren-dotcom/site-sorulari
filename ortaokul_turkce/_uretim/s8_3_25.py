"""8 · T.8.3.25 · Çıkarım (anlam ilişkileri)."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.25"; MET = "Okudukları ile ilgili çıkarımlarda bulunur."; H = "2. Tema · cümlede anlam ilişkileri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Neden-sonuç: eylemin nedeni verilir (-dığı için, -den, çünkü). Amaç-sonuç: eylem bir amaca yöneliktir (için, -mek üzere, diye). Koşul: bir eylem başka bir eyleme bağlanır (-se, -dıkça, -mezse). Karşılaştırma: iki varlık ölçülür (daha, en, -den). Benzetme: gibi, sanki, kadar. Örneklendirme: örneğin, mesela. Abartma: bir durumu aşırı büyütme/küçültme. Nesnel yargı kanıtlanabilir, öznel yargı kişiseldir; duygu belirten ifade bir duyguyu yansıtır."
q, t = yapici(K, ILKE, "cümlede anlam ilişkileri", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["neden-sonuç"], "V01", "\"Dağlara sağanak yağmur yağdığı için dere taştı ve köy yolu sular altında kaldı.\"", "<b>Görselle de desteklenen bu cümlede hangi anlam ilişkisi vardır?</b>",
  ["Neden-sonuç", "Amaç-sonuç", "Koşul", "Karşılaştırma"], "Yağdığı için.",
  {"B": "Amaç yok.", "C": "-se yok.", "D": "Yok."}, "K1 neden-sonuç"))
S.append(q("O", ["amaç"], "V02", "\"Zeynep, yarışmada birinci olmak için gece geç saatlere kadar çalıştı.\"", "<b>Bu cümleyle ilgili hangisi doğrudur?</b>",
  ["Çalışma eylemi, birinci olma amacına yönelik yapılmıştır.", "Çalışmanın nedeni yorgunluktur.", "Birincilik bir koşula bağlanmıştır.", "İki kişi karşılaştırılmıştır."], "Amaç.",
  {"B": "Yok.", "C": "-se yok.", "D": "Yok."}, "K2 amaç-sonuç"))
S.append(q("Z", ["koşul"], "V03", "\"Işık yeşile dönmezse karşıya geçemeyiz.\"", "<b>Bu cümlede karşıya geçmek hangi koşula bağlanmıştır?</b>",
  ["Işığın yeşile dönmesine", "Otobüsün gelmesine", "Ali'nin beklemesine", "Elif'in izin vermesine"], "-mezse.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 koşul"))
S.append(q("K", ["karşılaştırma"], "V04", "", "<b>Görseldeki iki paneli anlatan aşağıdaki cümlelerden hangisinde karşılaştırma vardır?</b>",
  ["Köydeki ev, şehirdeki apartmandan daha sakin bir yaşam sunar.", "Köy evinin bahçesinde ağaçlar var.", "Şehirde yüksek binalar bulunur.", "Apartman on katlıdır."], "Daha.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K4 karşılaştırma bul"))
S.append(q("O", ["benzetme"], "V05", "\"Dedem, köy meydanındaki çınar gibi yıllara meydan okuyarak dimdik ayakta duruyordu.\"", "<b>Bu cümlede dede, çınara hangi yönden benzetilmiştir?</b>",
  ["Yıllara rağmen güçlü ve dimdik durması", "Yeşil yapraklı olması", "Köy meydanında yaşaması", "Gölge vermesi"], "Benzetme yönü.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K5 benzetme yönü"))
S.append(q("Z", ["abartma"], "V06", "\"Can, kütüphaneden öyle çok kitap aldı ki yığının tepesi bulutlara değiyordu.\"", "<b>Bu cümlede hangi anlatım özelliği vardır?</b>",
  ["Abartma", "Koşul", "Amaç-sonuç", "Nesnel yargı"], "Bulutlara.",
  {"B": "Yok.", "C": "Yok.", "D": "Değil."}, "K6 abartma"))
S.append(q("K", ["nesnel-öznel"], "V07", "\"Termometre bugün 3 derece gösteriyor. Bence bu, yılın en dondurucu günü.\"", "<b>Bu cümlelerle ilgili hangisi doğrudur?</b>",
  ["Birinci cümle nesnel, ikinci cümle özneldir.", "İki cümle de nesneldir.", "Birinci öznel, ikinci nesneldir.", "İki cümle de özneldir."], "Ölçüm/görüş.",
  {"B": "İkinci öznel.", "C": "Ters.", "D": "Birinci nesnel."}, "K7 nesnel-öznel"))
S.append(q("O", ["duygu"], "V08", "\"Mektubu okuyunca Defne'nin yüreği sevinçle doldu; yıllardır görmediği teyzesi geliyordu!\"", "<b>Bu cümlede hangi duygu belirtilmektedir?</b>",
  ["Sevinç", "Kızgınlık", "Korku", "Pişmanlık"], "Sevinç.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K8 duygu"))
S.append(q("Z", ["örnek"], "V09", "\"Yazılı iletişim araçları çeşitlidir; örneğin mektup, gazete, kitap ve günlük bunlardan bazılarıdır.\"", "<b>Bu cümlede \"örneğin\" sözcüğünden sonra gelen bölümün görevi hangisidir?</b>",
  ["Genel bir yargıyı somut örneklerle açıklamak", "Bir koşul bildirmek", "Bir amacı belirtmek", "İki şeyi karşılaştırmak"], "Örneklendirme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K9 örneklendirme"))
S.append(q("K", ["yatay"], "V10", "", "<b>Grafiğe göre aşağıdaki çıkarımlardan hangisi <u>yapılamaz</u>?</b>",
  ["Öğrencilerin çoğunluğu kitabı yalnızca ödev için okumaktadır.", "Bilgi edinmek, en sık belirtilen okuma amacıdır.", "Eğlenmek için okuyanlar, ödev için okuyanlardan fazladır.", "Alışkanlık en az belirtilen nedendir."], "%20.",
  {"B": "40.", "C": "30>20.", "D": "10."}, "K10 grafik çıkarım olumsuz", tur="grafikli"))
S.append(q("O", ["gruplu"], "V11", "\"Emre ekran süresini azalttıkça kitap okumaya daha çok zaman ayırdı.\"", "<b>Grafikle desteklenen bu cümlede hangi anlam ilişkisi vardır ve hangi gün iki süre eşittir?</b>",
  ["Koşul; Çarşamba", "Amaç-sonuç; Salı", "Karşılaştırma; Cuma", "Koşul; Perşembe"], "-dıkça; 60/60.",
  {"B": "Yanlış.", "C": "Yanlış.", "D": "40/80."}, "K11 grafik-koşul", tur="grafikli"))
S.append(q("Z", ["pasta"], "V12", "", "<b>Grafiğe göre köşe yazısıyla ilgili hangisi söylenebilir?</b>",
  ["Kişisel görüş ve duygu bildiren cümleler, kanıtlanabilir cümlelerden fazladır.", "Yazıdaki cümlelerin çoğu nesneldir.", "Yazıda duygu belirten cümle yoktur.", "Öznel cümleler en az orandadır."], "60>40.",
  {"B": "%40.", "C": "%25.", "D": "Duygu en az."}, "K12 pasta çıkarım", tur="grafikli"))
S.append(q("K", ["zincir"], "V13", "\"Ormanlar kesildi; toprak tutunamayınca heyelan oldu, binalar çatladı ve halk toplanma alanına sığındı.\"\n\nI. Ormanların kesilmesi heyelanın nedenidir.\nII. Binaların çatlaması heyelanın sonucudur.\nIII. Toplanma alanına sığınmak ormanların kesilmesinin amacıdır.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K13 öncüllü zincir"))
S.append(t("O", ["ayırt"], "<b>Aşağıdaki cümlelerin hangisinde amaç-sonuç ilişkisi vardır?</b>",
  ["Sınavı kazanmak için her gün düzenli çalışıyor.", "Yağmur yağdığı için maç ertelendi.", "Erken yatarsan sabah dinç kalkarsın.", "Kardeşim benden daha uzundur."], "İçin+amaç.",
  {"B": "Neden.", "C": "Koşul.", "D": "Karşılaştırma."}, "K14 amaç ayırt"))
S.append(t("Z", ["için tuzağı"], "\"Hasta olduğu için okula gelmedi.\" ve \"Hasta kardeşine bakmak için okula gelmedi.\"\n\n<b>Bu iki cümle için hangisi doğrudur?</b>",
  ["Birincide neden-sonuç, ikincide amaç-sonuç ilişkisi vardır.", "İkisinde de neden-sonuç vardır.", "İkisinde de amaç-sonuç vardır.", "Birincide amaç, ikincide neden vardır."], "-dığı için / -mek için.",
  {"B": "İkinci amaç.", "C": "Birinci neden.", "D": "Ters."}, "K15 için tuzağı"))
S.append(t("K", ["olumsuz"], "<b>Aşağıdaki cümlelerin hangisinde benzetme <u>yoktur</u>?</b>",
  ["Bu yol, öteki yoldan daha kısadır.", "Gözleri deniz gibi maviydi.", "Sesi bülbül kadar güzeldi.", "Sanki bir masal kahramanı gibi konuşuyordu."], "Karşılaştırma.",
  {"B": "Gibi.", "C": "Kadar.", "D": "Sanki."}, "K16 olumsuz benzetme"))
S.append(t("O", ["koşul ayırt"], "<b>Aşağıdaki cümlelerden hangisinde koşul anlamı vardır?</b>",
  ["Kitap okudukça kelime dağarcığın gelişir.", "Kitap okumak için kütüphaneye gitti.", "Kitabı bitirdiği için mutluydu.", "Bu kitap, ötekinden daha kalındır."], "-dıkça.",
  {"B": "Amaç.", "C": "Neden.", "D": "Karşılaştırma."}, "K17 koşul ayırt"))
S.append(t("Z", ["dönüştürme"], "\"Otobüsü kaçırdı. Okula geç kaldı.\"\n\n<b>Bu iki cümle neden-sonuç ilişkisi kurularak nasıl birleştirilir?</b>",
  ["Otobüsü kaçırdığı için okula geç kaldı.", "Okula geç kalmak için otobüsü kaçırdı.", "Otobüsü kaçırırsa okula geç kalır.", "Otobüs okuldan daha hızlıdır."], "Neden.",
  {"B": "Amaç tuhaf.", "C": "Koşul.", "D": "Anlamsız."}, "K18 birleştirme"))
S.append(t("K", ["çıkarım"], "\"Ayşe, karnesini alınca odasına koştu; kapıyı kapatıp saatlerce dışarı çıkmadı.\"\n\n<b>Bu cümleden yapılabilecek en uygun çıkarım hangisidir?</b>",
  ["Ayşe karnesinden memnun kalmamış olabilir.", "Ayşe'nin karnesi pekiyidir.", "Ayşe'nin odası çok büyüktür.", "Ayşe karnesini kaybetmiştir."], "Davranış ipucu.",
  {"B": "Kanıt yok.", "C": "Yok.", "D": "Aldı."}, "K19 davranıştan çıkarım"))
S.append(t("O", ["uzun şıklı"], "<b>Okuduğu bir metindeki anlam ilişkilerini belirleyen öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Cümledeki eylemler arasındaki bağı sorgular; \"neden?\" sorusunun cevabı varsa neden-sonuç, \"ne amaçla?\" ise amaç-sonuç, bir şarta bağlıysa koşul olduğunu belirler; 'için' gibi sözcüklerin her iki ilişkide de kullanılabileceğini unutmadan anlamı esas alır.", "Yalnızca 'için' sözcüğü geçen her cümleyi amaç-sonuç sayar.", "Cümlenin uzunluğuna göre karar verir.", "Anlam ilişkisini rastgele seçer."], "Süreç.",
  {"B": "Tuzak.", "C": "Yanlış.", "D": "Rastgele."}, "K20 belirleme yolu"))
O = []
O.append(om("K", "V14", [("a", "İki saksıyı anlatan bir koşul cümlesi yazınız.", "Düzenli sularsan çiçek açar", 6), ("b", "Aynı durumu neden-sonuç cümlesiyle yazınız.", "Sulanmadığı için kurudu", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Kil tablet ile e-kitap okuyucuyu karşılaştıran bir cümle yazınız.", "Uygun", 6), ("b", "Terazinin dengede olmasından hangi yargıyı çıkarabileceğinizi yazınız.", "İkisi de kendi çağında önemli", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V05", [("a", "Görseldeki iki paneli kullanarak bir benzetme cümlesi kurunuz.", "Uygun", 6), ("b", "Benzetmenizde benzeyen, benzetilen ve benzetme yönünü belirtiniz.", "Dede, çınar, güç", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V11", [("a", "Pazartesi ile Cuma arasındaki ekran süresi ve kitap süresi değişimini yazınız.", "-90 / +70", 5), ("b", "Grafiğe dayanarak bir neden-sonuç cümlesi yazınız.", "Uygun", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okul gezisi\" konulu bir paragraf yazınız. Paragrafınızda neden-sonuç, amaç-sonuç, koşul, karşılaştırma ve benzetme ilişkilerinin her birine en az bir kez yer veriniz; ayrıca bir nesnel ve bir öznel cümle kullanınız. Paragrafın altına hangi cümlede hangi ilişkiyi kullandığınızı yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Beş anlam ilişkisi (25); nesnel-öznel (8); eşleştirme (10); yazım (10).", "Metin yok.",
  puan=53, beklenen="Beş anlam ilişkisi ve nesnel/öznel cümleli paragraf.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_25", "Cümlede anlam ilişkileri", S, O, kok)
