"""8 · T.8.3.22 · Sorunlara farklı çözümler üretme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.22"; MET = "Metinde ele alınan sorunlara farklı çözümler üretir."; H = "2. Tema · sorun ve çözüm"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Metindeki sorun önce doğru belirlenir; sonra soruna yönelik, uygulanabilir, gerçekçi ve farklı çözümler üretilir. Çözümler maliyet, süre ve etki bakımından karşılaştırılır; uygulamanın sonuçları verilerle değerlendirilir."
q, t = yapici(K, ILKE, "sorun ve çözüm", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["musluk"], "V01", "", "<b>Görselde ele alınan sorun ve bu soruna yönelik en uygun çözüm hangisidir?</b>",
  ["Su israfı – lavabolara musluğu kapatmayı hatırlatan uyarılar asmak", "Hava kirliliği – ağaç dikmek", "Gürültü – müzik yayını yapmak", "Trafik – servis kullanmak"], "Açık musluk.",
  {"B": "Sorun değil.", "C": "Sorun değil.", "D": "Sorun değil."}, "K1 sorun-çözüm"))
S.append(q("O", ["kartlar"], "V02", "", "<b>Görseldeki çözüm kartlarından hangisi teknolojiden yararlanan bir çözümdür?</b>",
  ["Sensörlü musluk", "Uyarı afişi", "Tasarruf ödülü kumbarası", "Sınıfta sunum"], "Sensör.",
  {"B": "Bilinçlendirme.", "C": "Ödül.", "D": "Eğitim."}, "K2 çözüm türü"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Çözümler uygulanmadan önce su tüketimi hızla artmıştır.", "Sensörlü musluktan sonra tüketim azalmıştır.", "Afiş kampanyası tüketimi daha da düşürmüştür.", "Eylül'den Ocak'a tüketim yaklaşık yarıya inmiştir."], "60→58 az düşüş.",
  {"B": "58→45.", "C": "40→32.", "D": "60→32."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["trafik"], "V04", "\"Her sabah okulun önü servis, otobüs ve özel araçlarla tıkanıyor; öğrenciler karşıya geçmekte zorlanıyor.\"", "<b>Bu soruna yönelik çözümlerden hangisi <u>uygulanabilir değildir</u>?</b>",
  ["Okulu şehir dışına taşımak", "Okul önüne trafik görevlisi koymak", "Sınıfların giriş saatlerini kaydırmak", "Yakında oturan öğrencileri yürüyerek gelmeye teşvik etmek"], "Gerçekçi değil.",
  {"B": "Uygun.", "C": "Uygun.", "D": "Uygun."}, "K4 uygulanamaz çözüm"))
S.append(q("O", ["pasta"], "V05", "", "<b>Grafiğe göre öğrencilerin en çok önerdiği çözüm ve bunun bir yararı hangisidir?</b>",
  ["Yürüyerek okula gelme; hem trafiği azaltır hem sağlığa yararlıdır.", "Servis kullanımı; araç sayısını artırır.", "Trafik görevlisi; en çok önerilen çözümdür.", "Giriş saatlerini kaydırma; öğrencilerin yarısının önerisidir."], "%35.",
  {"B": "%25.", "C": "%20.", "D": "%20."}, "K5 pasta en çok", tur="grafikli"))
S.append(q("Z", ["şema"], "V06", "\"Okul bahçesinde her teneffüsten sonra çöp yığınları oluşuyor.\"", "<b>Şemadaki üç çözümle ilgili hangisi doğrudur?</b>",
  ["Çözümler; altyapı, gönüllü çalışma ve bilinçlendirme gibi farklı yönlerden soruna yaklaşmaktadır.", "Üç çözüm de aynı yöntemi tekrar etmektedir.", "Çözümler sorunla ilgisizdir.", "Çözümler yalnızca öğretmenlere görev vermektedir."], "Farklı yönler.",
  {"B": "Farklı.", "C": "İlgili.", "D": "Öğrenci."}, "K6 çözüm çeşitliliği"))
S.append(q("K", ["hayvanlar"], "V07", "\"Kış geldiğinde mahallemizdeki sokak hayvanları soğuk ve açlıkla mücadele ediyor.\"", "<b>Görseldeki çocukların bu soruna getirdiği çözüm hangisidir?</b>",
  ["Hayvanlar için kulübe yapıp su kabı bırakmak", "Hayvanları mahalleden uzaklaştırmak", "Belediyeye şikâyet etmek", "Hayvanları görmezden gelmek"], "Kulübe.",
  {"B": "Değil.", "C": "Görselde yok.", "D": "Değil."}, "K7 görselden çözüm"))
S.append(q("O", ["çizgi"], "V09", "", "<b>Grafiğe göre koridor gürültüsünü azaltmada en etkisiz kalan çözüm hangisidir?</b>",
  ["Afiş", "Müzik yayını", "Oyun alanı", "Hepsi eşit etkilidir"], "85→84.",
  {"B": "-12.", "C": "-5.", "D": "Değil."}, "K8 çizgi etkisiz çözüm", tur="grafikli"))
S.append(q("Z", ["beyin fırtınası"], "V10", "", "<b>Görseldeki sınıfta uygulanan yöntemin sorun çözmeye en önemli katkısı hangisidir?</b>",
  ["Kısa sürede birçok farklı çözüm önerisinin ortaya çıkmasını sağlar.", "Sorunun hiç konuşulmamasını sağlar.", "Yalnızca tek bir kişinin fikrini öne çıkarır.", "Sorunu daha da büyütür."], "Çoklu fikir.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K9 beyin fırtınası"))
S.append(q("K", ["kantin"], "V11", "\"Teneffüslerde öğrencilerin çoğu kantinden abur cubur alıyor. Okul yönetimi kantine meyve ve süt koydurdu; tezgâhın yanına da sağlıklı beslenme afişi astı.\"\n\nI. Sağlıklı seçenekler sunulmuştur.\nII. Bilinçlendirme çalışması yapılmıştır.\nIII. Kantin tamamen kapatılmıştır.", "<b>Metne göre soruna getirilen çözümler hangileridir?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yok.",
  {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K10 öncüllü çözümler"))
S.append(q("O", ["gruplu"], "V12", "", "<b>Grafiğe göre ekran bağımlılığı sorununa yönelik çözümlerle ilgili hangisi doğrudur?</b>",
  ["Spor kulübü, kitap kulübünden daha etkili olmuştur.", "İki çözüm de etkisiz kalmıştır.", "Kitap kulübü ekran süresini en çok azaltmıştır.", "Çözüm uygulanmayan sınıfta ekran süresi azalmıştır."], "5→3 / 5→4.",
  {"B": "Azaldı.", "C": "Ters.", "D": "5→5."}, "K11 gruplu karşılaştırma", tur="grafikli"))
S.append(q("Z", ["kuraklık"], "V13", "\"Okul bahçesindeki çiçekler yaz tatilinde kimse sulamadığı için kurudu.\"", "<b>Bu sorunun yeniden yaşanmaması için en kalıcı çözüm hangisidir?</b>",
  ["Damla sulama sistemi kurmak ya da tatilde nöbetçi sulama ekibi oluşturmak", "Kuruyan çiçekleri hemen atmak", "Bahçeye hiç çiçek dikmemek", "Çiçekleri plastik çiçeklerle değiştirmek"], "Kalıcı.",
  {"B": "Geçici.", "C": "Kaçış.", "D": "Kaçış."}, "K12 kalıcı çözüm"))
S.append(q("K", ["merdiven"], "V14", "", "<b>Merdivendeki basamakların sırası, sorun çözme sürecinin hangi aşamalarını gösterir?</b>",
  ["Sorunu anlama – çözüm üretme – çözümleri karşılaştırma – uygulama", "Uygulama – sorunu anlama – karşılaştırma – çözüm üretme", "Çözüm üretme – uygulama – sorunu anlama – karşılaştırma", "Karşılaştırma – uygulama – çözüm üretme – sorunu anlama"], "Sıra.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K13 süreç basamakları"))
S.append(t("O", ["metin"], "\"Kütüphanemizde kitap çok ama okuyan az. Öğrenciler kitapların yerini bilmiyor, kütüphane de yalnızca öğle arasında açık.\"\n\n<b>Bu metinde sözü edilen nedenlere yönelik en uygun çözüm önerisi hangisidir?</b>",
  ["Kütüphane saatlerini uzatmak ve kitapların yerini gösteren bir düzenleme yapmak", "Kütüphaneyi kapatmak", "Yeni kitap almamak", "Öğrencileri kütüphaneye zorla göndermek"], "Nedene yönelik.",
  {"B": "Kaçış.", "C": "İlgisiz.", "D": "Zorlama."}, "K14 nedene yönelik çözüm"))
S.append(t("Z", ["sorunu bul"], "\"Sınıfımızda grup çalışmalarında herkes aynı anda konuşuyor, kimse kimseyi dinlemiyor ve sonunda ortaya bir ürün çıkmıyor.\"\n\n<b>Bu metinde ele alınan temel sorun hangisidir?</b>",
  ["Grup çalışmalarında iletişim ve düzen eksikliği", "Sınıfın küçük olması", "Ders kitaplarının eski olması", "Öğrencilerin hasta olması"], "Dinlememe.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K15 sorunu belirleme"))
S.append(t("K", ["farklı çözüm"], "\"Mahallemizdeki parkta akşamları aydınlatma olmadığı için kimse parka gidemiyor.\"\n\n<b>Aşağıdakilerden hangisi bu soruna yönelik diğerlerinden <u>farklı türde</u> bir çözümdür?</b>",
  ["Parkı akşamları kullanmamak için bir yasak getirmek", "Güneş enerjili lambalar yerleştirmek", "Belediyeye aydınlatma için dilekçe vermek", "Mahalle halkıyla aydınlatma için kampanya düzenlemek"], "Kaçış.",
  {"B": "Işık.", "C": "Işık.", "D": "Işık."}, "K16 farklı tür çözüm"))
S.append(t("O", ["olumsuz"], "<b>İyi bir çözüm önerisinde aşağıdaki özelliklerden hangisinin bulunması <u>beklenmez</u>?</b>",
  ["Soruna değil, yalnızca sorunun sonuçlarını gizlemeye yönelik olması", "Uygulanabilir olması", "Sorunun nedenine yönelik olması", "Maliyet ve süre bakımından gerçekçi olması"], "Gizleme.",
  {"B": "Beklenir.", "C": "Beklenir.", "D": "Beklenir."}, "K17 olumsuz özellik"))
S.append(t("Z", ["sınama"], "\"Okulda kâğıt israfını azaltmak için iki sınıfta iki farklı çözüm uygulandı: A sınıfında ödevler dijital teslim edildi, B sınıfında kâğıtların iki yüzü kullanıldı.\"\n\n<b>Hangi çözümün daha etkili olduğunu anlamak için ne yapılmalıdır?</b>",
  ["Uygulama öncesi ve sonrası iki sınıfın kâğıt tüketimi ölçülüp karşılaştırılmalıdır.", "Öğrencilere hangi çözümü sevdikleri sorulmalıdır.", "Çözümlerden biri rastgele seçilmelidir.", "Hiçbir ölçüm yapılmamalıdır."], "Veri.",
  {"B": "Öznel.", "C": "Rastgele.", "D": "Ölçüm şart."}, "K18 çözümü sınama"))
S.append(t("K", ["kısa-uzun"], "\"Köy yolu her yağmurda çamura dönüyor ve okul servisi köye giremiyor.\"\n\n<b>Bu soruna yönelik kısa vadeli ve uzun vadeli çözümler sırasıyla hangisidir?</b>",
  ["Yağışlı günlerde servisin köy girişinde beklemesi – yolun asfaltlanması", "Yolun asfaltlanması – servisin köy girişinde beklemesi", "Okulun kapatılması – köyün taşınması", "Yağmurun durmasını beklemek – hiçbir şey yapmamak"], "Kısa/uzun.",
  {"B": "Ters.", "C": "Gerçekçi değil.", "D": "Çözüm değil."}, "K19 kısa-uzun vade"))
S.append(t("O", ["uzun şıklı"], "<b>Okuduğu bir metindeki soruna çözüm üretecek öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Önce metindeki sorunu ve nedenlerini belirler; bu nedenlere yönelik birden çok, farklı ve uygulanabilir çözüm üretir; çözümleri maliyet, süre ve etki bakımından karşılaştırıp en uygununu seçer ve sonuçlarını değerlendirmeyi planlar.", "Sorunu okumadan aklına ilk gelen çözümü yazar.", "Sorunu görmezden gelip başka bir konuya geçer.", "Yalnızca sorunun ne kadar kötü olduğunu anlatır."], "Süreç.",
  {"B": "Plansız.", "C": "Kaçış.", "D": "Çözümsüz."}, "K20 çözüm üretme yolu"))
O = []
O.append(om("K", "V08", [("a", "\"Okulda kâğıt israfı\" sorunu için tabloya dört çözüm yazınız.", "Uygun", 6), ("b", "Çözümleri maliyet, süre ve etki bakımından değerlendirip en uygununu seçiniz.", "Gerekçeli seçim", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Haberdeki sorunu bir cümleyle yazınız.", "Köy yolunun kapanması", 4), ("b", "Öneri bantlarına üç farklı çözüm yazınız.", "Uygun", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V04", [("a", "Okul önü trafiğine yönelik iki farklı çözüm yazınız.", "Uygun", 6), ("b", "Bu çözümlerden birinin olası bir dezavantajını belirtiniz.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V03", [("a", "Eylül ile Ocak arasındaki tüketim farkını yazınız.", "28 ton", 5), ("b", "Grafiğe dayanarak iki çözümden hangisinin daha etkili olduğunu yorumlayınız.", "Sensör: -13; afiş: -8", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okulumuzda teneffüslerde kantin önünde uzun kuyruklar oluşuyor; birçok öğrenci teneffüs bitmeden alışverişini yapamıyor ve derse geç kalıyor.\"\n\nBu soruna yönelik üç farklı çözüm öneren bir yazı yazınız. Her çözümün nasıl uygulanacağını, olası yararını ve zorluğunu belirtiniz. Yazınızın sonunda en uygun gördüğünüz çözümü gerekçesiyle seçiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç farklı uygulanabilir çözüm (21); yarar-zorluk (12); gerekçeli seçim (10); yazım (10).", "Metin yok.",
  puan=53, beklenen="Kantin kuyruğu için karşılaştırmalı üç çözüm.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_22", "Sorun ve çözüm", S, O, kok)
