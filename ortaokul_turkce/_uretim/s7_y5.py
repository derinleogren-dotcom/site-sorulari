"""7 · T.Y.7.5 · Yazılı etkileşimde uygun tepki · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.5"; MET = "Yazılı etkileşiminde uygun tepki verebilme"
H = "1. Tema · 1-6. hafta · yazılı etkileşim"
ETIKETLI = {}
TARIF = {
 "V01": "Sınıf grubu mesajlaşması; üzgün mesaj ve yanıt.", "V02": "Video altında üç yorum; kızgın yorum şikâyet edilmiş.",
 "V03": "E-posta yanıtı: hitap, satırlar, imza.", "V04": "Davetiye ve iki yanıt kartı.",
 "V05": "Dolaba yapıştırılmış teşekkür notu.", "V06": "Kızgın ve sakin grup sohbeti.",
 "G01": "Sütun grafik: mesajlara verilen yanıt türleri.", "G02": "Sütun grafik: yazışmada kırıcı ifadeler.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.5/"
bar(GK + "T7_Y5_G01.png", ["Destekleyici", "Bilgi veren", "Yanıtsız", "Kırıcı"], [13, 8, 6, 3], "Sınıf grubunda bir soruya verilen yanıtlar", 14, "Mesaj")
bar(GK + "T7_Y5_G02.png", ["Eylül", "Ekim", "Kasım"], [15, 9, 4], "Sınıf grubunda bildirilen kırıcı mesaj sayısı", 16, "Mesaj")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "telefonda bir sınıf grubu sohbeti vardır: soldan iki mesaj (biri üzgün yüz simgeli) ve sağdan kalp simgeli bir yanıt balonu bulunmaktadır.",
"V02": "bir videonun altında üç yorum vardır: 1. yorum kalp ve yıldız simgeli, 2. yorum kızgın yüz ve kırmızı ünlem simgeli, 3. yorum soru işareti simgelidir; 2. yorumun yanında şikâyet bayrağı vardır.",
"V03": "bilgisayar ekranında açılmış bir e-posta ve altında vurgulanmış \"yanıtla\" oku vardır; yanıt penceresinde hitap bölümü, satırlar ve imza bölümü bulunmaktadır.",
"V04": "masada balon ve kek resimli bir doğum günü davetiyesi ve iki yanıt kartı vardır: biri tik ve kalp simgeli, diğeri üzgün yüz ve kalp simgelidir.",
"V05": "koridorda bir dolabın kapağına kalpli ve el sallayan figürlü sarı bir not yapıştırılmıştır; Yusuf notu okuyup gülümsemektedir; Elif arkadan uzaklaşmaktadır.",
"V06": "iki telefon ekranı vardır: 1. ekranda kırmızı kızgın yüzlü, ünlemli ve büyük harfli mesajlar; 2. ekranda aynı konuda sakin mesajlar, gülen yüz ve kalp simgeleri bulunmaktadır.",
}.items()}
ILKE = "Yazılı etkileşimde (mesaj, yorum, e-posta, not) bağlama, kişiye ve amaca uygun; saygılı, açık ve yapıcı tepki verilir."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazılı etkileşim", mantik=mantik, **k, **V(v))
def g(z, kal, v, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazılı etkileşim-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="yazılı etkileşim", mantik=mantik, **k)
S = []
S.append(q("O", ["empati"], "V01", "Üzgün yüz simgeli mesaj: \"Bugünkü maçta penaltıyı kaçırdım, takımı ben yaktım.\"\n\n", "<b>Bu mesaja verilebilecek en uygun yanıt hangisidir?</b>",
  ["\"Herkes kaçırabilir, bugün sahada çok iyi koştun. Bir dahakine birlikte penaltı çalışalım mı?\"", "\"Evet, gerçekten senin yüzünden kaybettik.\"", "\"Haha!\"", "\"Benim maçım daha iyiydi.\""], "Destekleyici, yapıcı.",
  {"B": "Kırıcı.", "C": "Alaycı.", "D": "Konuyu kendine çekme."}, "K1 destek yanıtı"))
S.append(q("K", ["yorum"], "V02", "", "<b>Şikâyet bayrağı konan ikinci yorumun en olası özelliği hangisidir?</b>",
  ["Kaba ya da kırıcı bir dil içermesi", "Videoyu övmesi", "Bilgi istemesi", "Teşekkür etmesi"], "Kızgın yüz + ünlem + şikâyet.",
  {"B": "1. yorum.", "C": "3. yorum.", "D": "Uyumsuz."}, "K2 kırıcı yorum"))
S.append(q("O", ["soru"], "V02", "Üçüncü yorum: \"Videodaki deneyde kullanılan malzemeleri nereden bulabiliriz?\"\n\n", "<b>Video sahibinin bu yoruma vereceği en uygun yanıt hangisidir?</b>",
  ["\"İlgin için teşekkürler! Malzemelerin hepsini kırtasiye ve marketlerde bulabilirsin; listeyi açıklamaya ekledim.\"", "\"Kendin bul.\"", "\"Soru sorma.\"", "\"Bu videoyu izlemesen de olur.\""], "Nazik, bilgilendirici.",
  {"B": "Kaba.", "C": "Kaba.", "D": "Kaba."}, "K3 soruya yanıt"))
S.append(q("K", ["e-posta"], "V03", "", "<b>Yanıt penceresindeki bölümler bir e-postada hangi sırayla yer almalıdır?</b>",
  ["Hitap – ileti – imza", "İmza – hitap – ileti", "İleti – imza – hitap", "Hitap – imza – ileti"], "Görseldeki düzen.",
  {"B": "Sıra hatası.", "C": "Sıra hatası.", "D": "Sıra hatası."}, "K4 e-posta düzeni"))
S.append(q("Z", ["resmî dil", "uzun şıklı"], "V03", "Gelen ileti, okul müdürü Ayşe Hanım'dan gelmiştir: \"Bilim fuarına katılacak öğrencilerin projelerini cuma gününe kadar göndermesi gerekmektedir.\"\n\n", "<b>Öğrencinin bu iletiye yazacağı en uygun yanıt hangisidir?</b>",
  ["\"Sayın Ayşe Hanım, bilgilendirmeniz için teşekkür ederim. Projemi ekte gönderiyorum. Saygılarımla, Can Demir, 7/B\"", "\"Tamam hocam, yollarım sonra ;)\"", "\"Kanka cumaya yetiştiremem herhalde, bakarız artık.\"", "\"Proje ekte, okuyunuz.\""], "Resmî hitap, teşekkür, imza.",
  {"B": "Senli benli, resmî değil.", "C": "Uygunsuz dil.", "D": "Hitap ve nezaket eksik."}, "K5 resmî yanıt"))
S.append(q("O", ["öncüllü"], "V04", "I. Tik ve kalp simgeli kart, davete katılacağını bildirir.\nII. Üzgün yüz ve kalp simgeli kart, katılamasa da teşekkür eder.\nIII. Katılamayacak biri davetiyeye hiç yanıt vermemelidir.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Yanıt vermemek kaba.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K6 davetiye", sabit_sira=True))
S.append(q("K", ["teşekkür"], "V05", "", "<b>Elif'in bıraktığı notun en olası amacı hangisidir?</b>",
  ["Yusuf'a teşekkür ya da sevgisini iletmek", "Yusuf'u uyarmak", "Yusuf'tan borç istemek", "Yusuf'u şikâyet etmek"], "Kalp, el sallama, gülümseme.",
  {"B": "Uyumsuz.", "C": "Uyumsuz.", "D": "Uyumsuz."}, "K7 not amacı"))
S.append(q("O", ["yanıt"], "V05", "Notta şu yazmaktadır: \"Dün matematik ödevinde bana yardım ettiğin için çok teşekkürler!\"\n\n", "<b>Yusuf'un Elif'e yazabileceği en uygun yanıt notu hangisidir?</b>",
  ["\"Rica ederim, ne zaman istersen birlikte çalışabiliriz!\"", "\"Bir daha yardım etmem.\"", "\"Notu çöpe attım.\"", "\"Ödev zaten çok kolaydı, sen anlamadın.\""], "Nazik karşılık.",
  {"B": "Kaba.", "C": "Kaba.", "D": "Küçümseyici."}, "K8 teşekküre yanıt"))
S.append(q("Z", ["karşılaştırma"], "V06", "", "<b>İki sohbet ekranı karşılaştırıldığında ulaşılabilecek en doğru sonuç hangisidir?</b>",
  ["Anlaşmazlıklarda sakin ve saygılı yazmak, sorunun çözülmesini kolaylaştırır.", "Büyük harf ve ünlem kullanmak görüşü daha inandırıcı yapar.", "Anlaşmazlık olduğunda gruptan çıkmak gerekir.", "İki sohbetin sonucu aynıdır."], "Kızgın vs sakin + kalp.",
  {"B": "Ters.", "C": "Kaçınma.", "D": "Görsel yanlış okunmuş."}, "K9 sakin-kızgın"))
S.append(q("O", ["düzeltme"], "V06", "Birinci ekrandaki mesajlardan biri: \"SEN HİÇ BİR ŞEY BİLMİYORSUN!!! PROJEYİ MAHVETTİN!!!\"\n\n", "<b>Bu mesajın daha uygun biçimde yazılmış hâli hangisidir?</b>",
  ["\"Projede bazı noktalarda anlaşamadık; yarın buluşup birlikte düzeltelim mi?\"", "\"Sen hiçbir şey bilmiyorsun.\"", "\"PROJEYİ MAHVETTİN.\"", "\"Bir daha seninle çalışmam.\""], "Suçlamadan, çözüm öneren.",
  {"B": "Kırıcı.", "C": "Bağırma.", "D": "Kırıcı."}, "K10 mesaj düzeltme"))
S.append(g("O", ["öncüllü"], "G01", "Grafikte sınıf grubunda bir arkadaşın ödevle ilgili sorusuna verilen yanıtlar gösterilmiştir: destekleyici 13, bilgi veren 8, yanıtsız 6, kırıcı 3.\n\nI. En çok destekleyici yanıt verilmiştir.\nII. Kırıcı yanıtlar en azdır.\nIII. Yanıtsız kalanlar, bilgi verenlerden fazladır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "6 < 8.",
  {"B": "Grafik yanlış okunmuş.", "C": "III yanlış.", "D": "III yanlış."}, "K11 grafik-yanıt", sabit_sira=True))
S.append(g("Z", ["bağlam"], "G02", "Grafikte bir sınıf grubunda bildirilen kırıcı mesaj sayısı verilmiştir: eylül 15, ekim 9, kasım 4. Sınıf, ekim ayında \"Saygılı Yazışma Kuralları\" belirlemiştir.\n\n<b>Grafik ve bilgi birlikte değerlendirildiğinde hangisi söylenebilir?</b>",
  ["Kuralların belirlenmesinden sonra kırıcı mesajlar azalmaya devam etmiştir.", "Kırıcı mesajlar her ay artmıştır.", "Kurallar hiçbir etki yapmamıştır.", "Kasımda kırıcı mesaj hiç kalmamıştır."], "15 → 9 → 4.",
  {"B": "Ters.", "C": "Ters.", "D": "4 kaldı."}, "K12 grafik-kural"))
S.append(t("K", ["selam"], "\"Ece, öğretmenine e-posta ile ödevini gönderecektir.\"\n\n<b>Ece'nin e-postasına en uygun başlangıç hangisidir?</b>",
  ["\"Sayın Öğretmenim,\"", "\"Selam kanka,\"", "\"Hey!\"", "\"Napıyon?\""], "Resmî hitap.",
  {"B": "Senli benli.", "C": "Uygunsuz.", "D": "Uygunsuz."}, "K13 hitap"))
S.append(t("O", ["öncüllü"], "\"Ali sınıf grubuna şu mesajı yazdı: 'Yarınki gezide yanımıza ne almalıyız?' Gelen yanıtlar: (I) 'Su, şapka ve atıştırmalık al.' (II) 'Ne bileyim ben!' (III) 'Öğretmenin listesini paylaşıyorum: su, şapka, defter.'\"\n\n<b>Numaralanmış yanıtlardan hangileri soruya uygun tepkidir?</b>",
  ["I ve III", "Yalnız II", "II ve III", "I, II ve III"], "II kaba, bilgi yok.",
  {"B": "Ters.", "C": "II uygunsuz.", "D": "II uygunsuz."}, "K14 yanıt değerlendirme", sabit_sira=True))
S.append(t("Z", ["uzun şıklı"], "\"Okulun internet sitesinde, kantindeki yiyeceklerle ilgili bir yazının altına yorum yazılacaktır.\"\n\n<b>Aşağıdaki yorumlardan hangisi eleştiriyi yapıcı ve saygılı biçimde dile getirir?</b>",
  ["\"Kantinde meyve çeşitlerinin artırılması öğrencilerin sağlıklı beslenmesine katkı sağlar; bu konuda bir anket yapılabilir.\"", "\"Kantin berbat, hiçbir şey yenmiyor, kim seçiyor bu yiyecekleri, inanılmaz!!!\"", "\"Kantinciyi beğenmiyorum, başka biri getirilsin, bu iş böyle olmaz bence herkes de aynı fikirde.\"", "\"Yazı çok uzun olmuş, okumadım ama kantin bence kapatılsın, gerek yok.\""], "Öneri + gerekçe + saygı.",
  {"B": "Kaba.", "C": "Kişiyi hedef alma.", "D": "Okumadan yorum."}, "K15 yapıcı yorum"))
S.append(t("O", ["bağlam"], "\"Can, arkadaşı Defne'den 'Doğum günün kutlu olsun!' mesajı aldı ama üç gün boyunca yanıt vermedi.\"\n\n<b>Can'ın bu davranışıyla ilgili en doğru değerlendirme hangisidir?</b>",
  ["Zamanında teşekkür etmemek karşı tarafı kırabilir; kısa da olsa yanıt verilmelidir.", "Doğum günü mesajlarına yanıt verilmez.", "Üç gün beklemek en kibar davranıştır.", "Mesajı silmek en doğru tepkidir."], "Zamanında yanıt.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K16 zamanında yanıt"))
S.append(t("K", ["dil"], "<b>Yazılı etkileşimde aşağıdakilerden hangisi uygun bir davranıştır?</b>",
  ["Mesajı göndermeden önce yanlış anlaşılabilecek ifadeleri kontrol etmek", "Bütün mesajları büyük harfle yazmak", "Kızgınken hemen yanıt vermek", "Başkasının mesajını izinsiz paylaşmak"], "Gözden geçirme.",
  {"B": "Bağırma algısı.", "C": "Uygunsuz.", "D": "Mahremiyet ihlali."}, "K17 iyi davranış"))
S.append(t("Z", ["öncüllü"], "\"Zeynep'in bir mesajı yanlış anlaşıldı ve arkadaşı Elif ona kırıldığını yazdı.\"\n\nI. Zeynep ne demek istediğini açıklayan bir mesaj yazmalıdır.\nII. Zeynep, Elif'i kırdığı için özür dilemelidir.\nIII. Zeynep, Elif'i gruptan çıkarmalıdır.\n\n<b>Hangileri uygun tepkilerdir?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Açıklama + özür.",
  {"B": "Uygunsuz.", "C": "III uygunsuz.", "D": "III uygunsuz."}, "K18 yanlış anlaşılma", sabit_sira=True))
S.append(t("O", ["bağlam"], "\"Öğretmen dijital panoya 'Bu hafta okuduğunuz kitabı bir cümleyle önerir misiniz?' diye yazdı.\"\n\n<b>Bu soruya verilen yanıtlardan hangisi isteğe en uygundur?</b>",
  ["\"'Küçük Prens'i öneririm; çünkü dostluğun değerini çok sade bir dille anlatıyor.\"", "\"Kitap okumadım.\"", "\"Bilmem.\"", "\"Bence kitaplar sıkıcı, herkes oyun oynasın.\""], "Bir cümle + öneri + gerekçe.",
  {"B": "İstek karşılanmadı.", "C": "İstek karşılanmadı.", "D": "Uygunsuz."}, "K19 istek-yanıt"))
S.append(t("K", ["kapanış"], "\"Defne, mektup arkadaşına yazdığı mektubu bitirmek üzeredir.\"\n\n<b>Mektup için en uygun kapanış hangisidir?</b>",
  ["\"Yanıtını sabırsızlıkla bekliyorum. Sevgiyle, Defne\"", "\"Tamam bitti.\"", "\"Bye.\"", "\"Bir daha yazma.\""], "Sıcak kapanış + imza.",
  {"B": "Özensiz.", "C": "Özensiz.", "D": "Kaba."}, "K20 kapanış"))
O = []
O.append(M("K", "resim", R + D["V01"].strip() + "\n\nÜzgün yüz simgeli mesaj: \"Bugünkü maçta penaltıyı kaçırdım, takımı ben yaktım.\"",
  [("a", "Bu mesaja uygun bir yanıt yazınız.", "Destekleyici, yapıcı yanıt", 6),
   ("b", "Yanıtınızın neden uygun olduğunu açıklayınız.", "Empati, cesaretlendirme, saygı", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yazılmamış.", **W("V01")))
O.append(M("O", "resim", R + D["V06"].strip() + "\n\nBirinci ekrandaki mesaj: \"SEN HİÇ BİR ŞEY BİLMİYORSUN!!! PROJEYİ MAHVETTİN!!!\"",
  [("a", "Mesajdaki üç uygunsuz özelliği yazınız.", "Büyük harf (bağırma), çok ünlem, suçlayıcı/kırıcı dil", 6),
   ("b", "Mesajı yapıcı biçimde yeniden yazınız.", "Saygılı, çözüm öneren mesaj", 6)],
  "a ve b doğru: 12 puan.", "a her özellik 2; b 6.", "Değerlendirme yok.", **W("V06")))
O.append(M("O", "resim", R + D["V04"].strip(),
  [("a", "Davete katılacağınızı bildiren kısa bir yanıt yazınız.", "Teşekkür + katılım", 6),
   ("b", "Katılamayacağınızı bildiren nazik bir yanıt yazınız.", "Teşekkür + özür + iyi dilek", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Yanıt yok.", **W("V04")))
O.append(M("Z", "grafik", "Grafikte bir sınıf grubunda bildirilen kırıcı mesaj sayısı verilmiştir: eylül 15, ekim 9, kasım 4. Sınıf, ekim ayında \"Saygılı Yazışma Kuralları\" belirlemiştir.",
  [("a", "Eylülden kasıma kırıcı mesaj sayısındaki azalmayı yazınız.", "11 azalma", 5),
   ("b", "Sınıf için iki saygılı yazışma kuralı yazınız.", "Büyük harfle yazmamak, kişiyi hedef almamak vb.", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Grafik okunamamış.", **W("G02")))
O.append(M("Z", "metin", "Okul müdürünüze e-posta yazarak okul bahçesine bir kitap okuma köşesi yapılmasını önereceksiniz. E-postanızda uygun bir konu satırı, resmî bir hitap, önerinizi ve gerekçelerinizi açıklayan en az iki paragraf, nazik bir kapanış ve imza bulunsun. Ardından müdürün \"Öneriniz için teşekkürler, ancak bütçemiz bu yıl yetersiz.\" diye yanıt verdiğini düşünerek ona uygun bir karşılık yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Konu satırı 4; resmî hitap 4; öneri ve gerekçeler (iki paragraf) 15; kapanış-imza 5; karşılık iletisinin uygunluğu (anlayış, alternatif öneri, nezaket) 12; dil düzeyi 5; yazım-noktalama 8.", "E-posta yazılmamış.",
  puan=53, beklenen="Resmî biçimde yazılmış öneri e-postası ve olumsuz yanıta saygılı, yapıcı karşılık.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y5", "Yazılı Etkileşim", S, O, kok)
