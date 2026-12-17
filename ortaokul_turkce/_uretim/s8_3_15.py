"""8 · T.8.3.15 · Metinle ilgili soru sorma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.15"; MET = "Metinle ilgili sorular sorar."; H = "2. Tema · metinle ilgili soru sorma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Okur metni anlamak ve derinleştirmek için soru sorar: cevabı metinde açıkça bulunan bilgi soruları (5N1K), ipuçlarından çıkarım gerektiren sorular ve okurun kendi bilgi ve yaşantısıyla değerlendirme yaptığı metin dışı sorular. İyi bir soru açık, metinle ilgili ve amaca uygundur."
q, t = yapici(K, ILKE, "metinle ilgili soru sorma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["sınıf"], "V01", "", "<b>Görseldeki öğrencilerin okudukları metne soru sormalarının en önemli yararı hangisidir?</b>",
  ["Metni daha derin anlamalarını ve anlamadıkları noktaları fark etmelerini sağlar.", "Dersin daha kısa sürmesini sağlar.", "Öğretmenin konuşmasını engeller.", "Kitabı daha hızlı bitirmelerini sağlar."], "Anlama.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 soru sormanın yararı"))
S.append(q("O", ["kartlar"], "V02", "\"Kerem, ormanda kaybolan köpeğini akşama doğru eski değirmenin yanında buldu.\"", "<b>Görseldeki saat simgeli kartla bu cümleye sorulacak sorunun cevabı hangisidir?</b>",
  ["Akşama doğru", "Kerem", "Eski değirmenin yanında", "Köpeğini"], "Ne zaman.",
  {"B": "Kim.", "C": "Nerede.", "D": "Ne."}, "K2 simge-soru-cevap"))
S.append(q("Z", ["yapışkan not"], "V03", "\"Ömer Seyfettin'in 'Kaşağı' öyküsünde Hasan, kardeşi Ahmet'e haksızlık eder ve yıllarca vicdan azabı çeker.\"", "<b>Elif'in yapışkan notlarına yazacağı aşağıdaki sorulardan hangisi çıkarım gerektiren bir sorudur?</b>",
  ["Hasan neden yıllarca vicdan azabı çekmiş olabilir?", "Öykünün yazarı kimdir?", "Hasan'ın kardeşinin adı nedir?", "Öykünün adı nedir?"], "Çıkarım.",
  {"B": "Açık bilgi.", "C": "Açık bilgi.", "D": "Açık bilgi."}, "K3 çıkarım sorusu"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre öğrencilerin en az sorduğu soru türü ve bunun gösterdiği eksiklik hangisidir?</b>",
  ["Niçin; neden-sonuç ilişkilerini sorgulamada eksiklik", "Ne; olayları belirlemede eksiklik", "Kim; kişileri tanımada eksiklik", "Nerede; mekânı belirlemede eksiklik"], "6.",
  {"B": "22 en çok.", "C": "18.", "D": "10."}, "K4 grafik en az", tur="grafikli"))
S.append(q("O", ["söyleşi"], "V05", "", "<b>Defne'nin yazara sorduğu sorulardan hangisi yazarın eserini daha iyi anlamaya yönelik en uygun sorudur?</b>",
  ["Romanınızdaki ana karakteri yaratırken nelerden esinlendiniz?", "Hangi takımı tutuyorsunuz?", "Kaç yaşındasınız?", "En sevdiğiniz yemek nedir?"], "Eserle ilgili.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K5 söyleşide soru"))
S.append(q("Z", ["çark"], "V06", "\"Yağmur başlayınca öğrenciler okulun kapalı spor salonuna koştu.\"", "<b>Emre'nin çevirdiği çark ampul simgesinde durursa bu cümle için hangi soru sorulmalıdır?</b>",
  ["Öğrenciler neden spor salonuna koştu?", "Öğrenciler nereye koştu?", "Kimler koştu?", "Öğrenciler ne zaman koştu?"], "Niçin.",
  {"B": "Nerede.", "C": "Kim.", "D": "Ne zaman."}, "K6 çark niçin"))
S.append(q("K", ["pasta"], "V07", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Öğrencilerin sorularının çoğu okurun kendi bilgisini gerektirmektedir.", "Soruların yarısından fazlasının cevabı metinde açıkça bulunmaktadır.", "Çıkarım soruları, metin dışı sorulardan fazladır.", "Metin dışı sorular en az orandadır."], "%15.",
  {"B": "%55.", "C": "30>15.", "D": "Doğru."}, "K7 pasta olumsuz", tur="grafikli"))
S.append(q("O", ["tahmin"], "V08", "", "<b>Ali'nin kitabın kapağına bakarak okumadan önce sorabileceği en uygun soru hangisidir?</b>",
  ["Bu masalda kurt kime ya da neye tehlike oluşturacak?", "Kitabın kaç sayfa olduğunu kim saydı?", "Kitabın fiyatı ne kadar?", "Matbaa ne zaman icat edildi?"], "Tahmin sorusu.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K8 okuma öncesi soru"))
S.append(q("Z", ["gezi"], "V09", "\"Kaçkar Dağları'ndaki kamp yerimize ulaşmak için sabah erkenden yola çıktık. Akşam ateşin başında dağların ardında batan güneşi izledik.\"\n\nI. Kamp yeri nerededir?\nII. Yola ne zaman çıkılmıştır?\nIII. Kampa kaç kişi katılmıştır?", "<b>Zeynep'in bu metne sorduğu sorulardan hangilerinin cevabı metinde vardır?</b>",
  ["I ve II", "Yalnız I", "I ve III", "I, II ve III"], "III yok.",
  {"B": "II de var.", "C": "III yok.", "D": "III yok."}, "K9 öncüllü cevaplanabilirlik"))
S.append(q("K", ["gruplu"], "V11", "", "<b>Grafiğe göre okuma etkinliğinden sonra en büyük artış hangi soru düzeyinde olmuştur?</b>",
  ["Çıkarım sorusu", "Bilgi sorusu", "Değerlendirme sorusu", "Hiçbirinde artış olmamıştır"], "8→18 (+10).",
  {"B": "Azaldı.", "C": "+8.", "D": "Yanlış."}, "K10 gruplu artış", tur="grafikli"))
S.append(q("O", ["ev"], "V12", "\"Can, okuduğu Dede Korkut hikâyesinde Deli Dumrul'un Azrail'e meydan okumasını babasına anlatıyordu.\"", "<b>Can'ın babasına soracağı aşağıdaki sorulardan hangisi metin dışı (değerlendirme) sorusudur?</b>",
  ["Sence bir insanın ölüme meydan okuması doğru bir davranış mıdır?", "Hikâyedeki kahramanın adı nedir?", "Deli Dumrul kime meydan okudu?", "Hikâye hangi kitapta geçiyor?"], "Görüş.",
  {"B": "Bilgi.", "C": "Bilgi.", "D": "Bilgi."}, "K11 değerlendirme sorusu"))
S.append(q("Z", ["haber"], "V13", "\"Dün öğle saatlerinde Muğla'da çıkan orman yangını, itfaiye ekiplerinin altı saatlik çalışmasıyla söndürüldü. Yangının sıcak hava ve rüzgâr nedeniyle hızla yayıldığı belirtildi.\"", "<b>Defne'nin bu habere sorduğu aşağıdaki sorulardan hangisinin cevabı haberde <u>yoktur</u>?</b>",
  ["Yangında kaç hektar alan zarar görmüştür?", "Yangın nerede çıkmıştır?", "Yangın ne zaman çıkmıştır?", "Yangın neden hızla yayılmıştır?"], "Hektar yok.",
  {"B": "Muğla.", "C": "Dün öğle.", "D": "Hava, rüzgâr."}, "K12 olumsuz cevap yok"))
S.append(q("K", ["çizgi"], "V14", "", "<b>Grafiğe göre öğrencinin sorduğu soru sayısı ile ilgili hangisi doğrudur?</b>",
  ["4. oturum dışında her oturumda bir öncekinden fazla soru sormuştur.", "Her oturumda aynı sayıda soru sormuştur.", "En çok soruyu ilk oturumda sormuştur.", "Toplam 20 soru sormuştur."], "5→4 tek düşüş.",
  {"B": "Değil.", "C": "2.", "D": "29."}, "K13 çizgi eğilim", tur="grafikli"))
S.append(t("O", ["açık soru"], "<b>Aşağıdaki sorulardan hangisi açık ve metne yönelik iyi bir soru <u>değildir</u>?</b>",
  ["Bu şey neydi ki?", "Öyküde kahraman neden köyünden ayrıldı?", "Yazar bu şiirde hangi duyguyu öne çıkarmıştır?", "Metinde geçen 'umut' kelimesi hangi anlamda kullanılmıştır?"], "Belirsiz.",
  {"B": "İyi.", "C": "İyi.", "D": "İyi."}, "K14 belirsiz soru"))
S.append(t("Z", ["soru üretme"], "\"Mimar Sinan, Edirne'deki Selimiye Camii'ni seksen yaşlarındayken tamamlamış ve bu eseri 'ustalık eserim' olarak nitelendirmiştir.\"\n\n<b>Bu metne \"Nerede?\" sorusu sorulursa cevabı hangisi olur?</b>",
  ["Edirne", "Mimar Sinan", "Seksen yaşlarında", "Ustalık eseri"], "Yer.",
  {"B": "Kim.", "C": "Ne zaman.", "D": "Ne."}, "K15 soru-cevap eşleme"))
S.append(t("K", ["cevaptan soru"], "\"Cevap: Çünkü arılar çiçeklerin tozlaşmasını sağlar.\"\n\n<b>Bu cevaba uygun soru hangisidir?</b>",
  ["Arılar neden doğa için önemlidir?", "Arılar nerede yaşar?", "Arılar ne zaman bal yapar?", "Arıları kim yetiştirir?"], "Neden.",
  {"B": "Nerede.", "C": "Ne zaman.", "D": "Kim."}, "K16 cevaptan soru"))
S.append(t("O", ["sıralama"], "<b>Okuma sürecinde sorulan soruların doğru eşleştirmesi hangisidir?</b>",
  ["Okumadan önce: Başlık bana ne düşündürüyor? / Okurken: Kahraman bundan sonra ne yapacak? / Okuduktan sonra: Metnin bana kattığı ders ne?", "Okumadan önce: Metnin bana kattığı ders ne? / Okurken: Başlık ne düşündürüyor?", "Okurken: Metnin bana kattığı ders ne? / Okuduktan sonra: Başlık ne düşündürüyor?", "Okumadan önce: Kahraman sonunda ne yaptı?"], "Süreç.",
  {"B": "Sıra yanlış.", "C": "Ters.", "D": "Bilinemez."}, "K17 aşamaya göre soru"))
S.append(t("Z", ["öncüllü"], "\"Fatih Sultan Mehmet, İstanbul'u 1453 yılında fethetti.\"\n\nI. İstanbul'u kim fethetti?\nII. İstanbul hangi yıl fethedildi?\nIII. Fetih sırasında hava nasıldı?\n\n<b>Bu cümleye dayanarak cevaplanabilecek sorular hangileridir?</b>",
  ["I ve II", "Yalnız II", "II ve III", "I, II ve III"], "III yok.",
  {"B": "I de.", "C": "III yok.", "D": "III yok."}, "K18 öncüllü cümle"))
S.append(t("K", ["amaç"], "<b>Bir bilgilendirici metni okuyan öğrencinin \"Bu bilgiye nereden ulaşılmış, kaynak güvenilir mi?\" diye sorması hangi amaca hizmet eder?</b>",
  ["Metni eleştirel bir gözle değerlendirmeye", "Metni ezberlemeye", "Metnin uzunluğunu ölçmeye", "Metni süslemeye"], "Eleştirel.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 eleştirel soru"))
S.append(t("O", ["uzun şıklı"], "<b>Bir öyküyü okuduktan sonra arkadaşlarına soru hazırlayacak öğrenci için en uygun plan hangisidir?</b>",
  ["Önce kim, ne, nerede, ne zaman gibi cevabı metinde bulunan sorular; ardından kahramanların davranışlarının nedenlerini sorgulayan çıkarım soruları; en sonda da okurun öyküyü kendi hayatıyla ilişkilendirmesini sağlayan değerlendirme soruları hazırlamak", "Yalnızca yazarın doğum tarihini sormak", "Öyküyle ilgisi olmayan genel kültür soruları hazırlamak", "Cevabı yalnızca evet ya da hayır olan tek bir soru sormak"], "Düzeyli soru.",
  {"B": "Dar.", "C": "İlgisiz.", "D": "Yetersiz."}, "K20 soru planı"))
O = []
O.append(om("K", "V10", [("a", "Tablonun ilk iki satırına bir metinle ilgili iki bilgi sorusu yazınız.", "Uygun", 6), ("b", "Üçüncü satıra bir çıkarım sorusu yazınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Soru kutusuna atılacak, okunan bir kitapla ilgili iki soru yazınız.", "Uygun", 6), ("b", "Sorularınızın türünü (bilgi/çıkarım/değerlendirme) belirtiniz.", "Doğru", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V02", [("a", "\"Ali, bayram sabahı köydeki dedesini ziyaret etti.\" cümlesine üç farklı kartla soru sorunuz.", "Kim/ne zaman/nerede", 9), ("b", "Bu cümleye 'niçin' sorusu sorulabilir mi? Açıklayınız.", "Cevap metinde yok", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V11", [("a", "Etkinlikten sonra azalan soru türünü ve azalma miktarını yazınız.", "Bilgi sorusu, 8", 5), ("b", "Bu değişimin öğrencilerin okuma becerisi hakkında ne gösterdiğini açıklayınız.", "Üst düzey sorulara yönelme", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Küçük bir kasabada yaşayan Ayşe, okulunun kütüphanesinin kapatılacağını öğrenince arkadaşlarıyla bir imza kampanyası başlattı. Kasaba halkı da kampanyaya destek verdi ve kütüphane açık kaldı.\"\n\nBu metinle ilgili ikisi bilgi, ikisi çıkarım, ikisi değerlendirme olmak üzere altı soru yazınız. Her sorunun türünü belirtiniz ve bilgi sorularının cevaplarını yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Altı uygun soru (30); türlerin doğru belirtilmesi (10); bilgi cevapları (6); yazım (7).", "Metin yok.",
  puan=53, beklenen="Üç düzeyde altı soru ve türleri.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_15", "Metinle ilgili soru sorma", S, O, kok)
