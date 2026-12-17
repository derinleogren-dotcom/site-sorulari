"""8 · T.8.3.30 · Bilgi kaynaklarını kullanma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.3.30"; MET = "Bilgi kaynaklarını etkili bir şekilde kullanır."; H = "2. Tema · bilgi kaynakları"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Bilgi kaynakları basılı (sözlük, ansiklopedi, atlas, kitap, dergi, gazete), dijital (güvenilir internet siteleri, e-kitap) ve sözlü/canlı (uzman, tanık, müze) olabilir. Etkili kullanım: ihtiyaca uygun kaynağı seçmek, güvenilirliği sorgulamak, bilgiyi birden çok kaynaktan doğrulamak ve kaynakları (yazar, eser, yıl) belirtmektir."
q, t = yapici(K, ILKE, "bilgi kaynakları", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["raf"], "V01", "", "<b>Bir sözcüğün anlamını ve yazımını öğrenmek isteyen öğrenci raftaki kaynaklardan öncelikle hangisine başvurmalıdır?</b>",
  ["Sözlük", "Atlas", "Gazete", "Ansiklopedinin üçüncü cildi"], "Anlam/yazım.",
  {"B": "Harita.", "C": "Güncel haber.", "D": "Geniş bilgi."}, "K1 uygun kaynak"))
S.append(q("O", ["arama"], "V02", "", "<b>Emre'nin internette etkili bir arama yapması için en uygun davranış hangisidir?</b>",
  ["Konuyla ilgili anahtar sözcüklerle arama yapıp güvenilir sitelerden gelen sonuçları karşılaştırmak", "İlk çıkan sonucu sorgulamadan kopyalamak", "Arama çubuğuna rastgele harfler yazmak", "Yalnızca reklam bağlantılarına tıklamak"], "Anahtar sözcük.",
  {"B": "Eleştirisiz.", "C": "Yanlış.", "D": "Yanlış."}, "K2 etkili arama"))
S.append(q("Z", ["danışma"], "V03", "", "<b>Zeynep'in kütüphaneciye başvurmasının araştırmasına en önemli katkısı hangisidir?</b>",
  ["Aradığı bilgiye ulaşabileceği uygun kaynaklara yönlendirilmesi", "Ödevinin kütüphaneci tarafından yazılması", "Kütüphanenin kapanış saatini öğrenmesi", "Raflardaki kitapları saymasına yardım edilmesi"], "Yönlendirme.",
  {"B": "Yanlış.", "C": "İlgisiz.", "D": "İlgisiz."}, "K3 kütüphaneci"))
S.append(q("K", ["sütun"], "V04", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Öğrencilerin yarısından fazlası ilk olarak internete başvurmaktadır.", "Kitap, en çok tercih edilen ikinci kaynaktır.", "Dergi en az başvurulan kaynaktır.", "Kitap ve ansiklopediyi tercih edenlerin toplamı %35'tir."], "%45.",
  {"B": "25.", "C": "5.", "D": "35."}, "K4 grafik olumsuz", tur="grafikli"))
S.append(q("O", ["güvenilirlik"], "V05", "", "<b>İki tarayıcı ekranı karşılaştırıldığında hangisi doğrudur?</b>",
  ["Birinci site güvenilirlik belirtileri taşır; ikinci sitedeki bilgiler dikkatle sorgulanmalıdır.", "İkinci site daha güvenilirdir çünkü daha çok reklam içerir.", "İki site de aynı ölçüde güvenilirdir.", "Kilit simgesinin güvenilirlikle ilgisi yoktur."], "Kilit, reklam.",
  {"B": "Ters.", "C": "Değil.", "D": "Yanlış."}, "K5 site güvenilirliği"))
S.append(q("Z", ["röportaj"], "V06", "\"Defne, köyünün eski düğün geleneklerini araştırırken dedesiyle röportaj yaptı.\"", "<b>Defne'nin başvurduğu kaynak türü ve bu kaynağın üstünlüğü hangisidir?</b>",
  ["Sözlü kaynak; olayları yaşamış birinden birinci elden bilgi edinmek", "Basılı kaynak; sayfalarca bilgiye ulaşmak", "Dijital kaynak; hızlı arama yapmak", "Görsel kaynak; harita incelemek"], "Tanık.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K6 sözlü kaynak"))
S.append(q("K", ["atlas"], "V07", "", "<b>Can'ın kullandığı kaynaklarla aşağıdaki sorulardan hangisinin cevabını bulması en kolaydır?</b>",
  ["Mısır hangi kıtadadır?", "\"Müsamaha\" sözcüğünün anlamı nedir?", "Dün akşamki maçın sonucu nedir?", "Ninesinin çocukluğu nasıldı?"], "Konum.",
  {"B": "Sözlük.", "C": "Gazete.", "D": "Sözlü."}, "K7 atlas-küre"))
S.append(q("O", ["çizgi"], "V09", "", "<b>Grafiğe göre kütüphane ziyaretçi sayısıyla ilgili hangisi doğrudur?</b>",
  ["Kasım'a kadar artmış, sonra azalmıştır.", "Her ay sürekli artmıştır.", "En çok ziyaretçi Ocak'ta gelmiştir.", "Eylül ve Ocak'ta ziyaretçi sayısı eşittir."], "240 tepe.",
  {"B": "Azaldı.", "C": "150.", "D": "120/150."}, "K8 çizgi eğilim", tur="grafikli"))
S.append(q("Z", ["müze"], "V10", "\"Ali, Osmanlı çini sanatı ödevi için müzeye gitti; vitrindeki eserleri inceleyip notlar aldı.\"\n\nI. Müze, eserleri yerinde görerek bilgi edinmeyi sağlar.\nII. Ali bir bilgi kaynağından etkili biçimde yararlanmıştır.\nIII. Müzeler yalnızca eğlenme amacıyla ziyaret edilir.", "<b>Yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız I", "I ve III", "II ve III"], "III yanlış.",
  {"B": "II de.", "C": "III yanlış.", "D": "III yanlış."}, "K9 öncüllü müze"))
S.append(q("K", ["adımlar"], "V11", "", "<b>Akış şemasındaki araştırma adımlarının doğru sırası hangisidir?</b>",
  ["Soruyu belirleme – kaynak tarama – not alma – bilgileri karşılaştırma – paylaşma", "Paylaşma – not alma – soruyu belirleme – kaynak tarama – karşılaştırma", "Kaynak tarama – paylaşma – soruyu belirleme – not alma – karşılaştırma", "Not alma – karşılaştırma – paylaşma – kaynak tarama – soruyu belirleme"], "Sıra.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K10 araştırma süreci"))
S.append(q("O", ["bağlantı yok"], "V12", "", "<b>Elif'in iki paneldeki davranışından hangi sonuç çıkarılabilir?</b>",
  ["İnternet olmadığında basılı kaynaklar güvenilir bir seçenektir.", "Sözlükler artık kullanılmamaktadır.", "Telefon her zaman sözlükten iyidir.", "Elif araştırmayı bırakmıştır."], "Alternatif.",
  {"B": "Ters.", "C": "Değil.", "D": "Ters."}, "K11 alternatif kaynak"))
S.append(q("Z", ["pasta"], "V14", "", "<b>Grafiğe göre öğrencilere yapılması gereken en uygun öneri hangisidir?</b>",
  ["Öğrencilerin yarısı bilgiyi tek kaynaktan aldığı için bilgileri birden çok kaynaktan doğrulamaları önerilmelidir.", "Tek kaynağa bakmak en doğru yöntemdir.", "Üç kaynağa bakanlar çoğunluktadır.", "Kaynak sayısı önemsizdir."], "%50.",
  {"B": "Ters.", "C": "%20.", "D": "Ters."}, "K12 pasta öneri", tur="grafikli"))
S.append(q("K", ["uzman"], "V13", "\"Can, sağlıklı beslenme ödevi için bir doktora sorular sordu ve cevapları not aldı.\"", "<b>Can'ın başvurduğu kaynakla ilgili hangisi doğrudur?</b>",
  ["Konusunda uzman bir kişiden alınan bilgi güvenilirliği artırır.", "Doktorlar beslenme konusunda bilgi veremez.", "Bu bilgi yalnızca internetten doğrulanabilir.", "Can'ın not alması gereksizdir."], "Uzman.",
  {"B": "Ters.", "C": "Değil.", "D": "Ters."}, "K13 uzman kaynağı"))
S.append(t("O", ["kaynak gösterme"], "<b>Ödevde bir kitaptan alıntı yapan öğrencinin bunu doğru biçimde belirtmesi için hangisi gereklidir?</b>",
  ["Yazarın adını, eserin adını ve yayım yılını belirtmek", "Alıntıyı kendi düşüncesi gibi göstermek", "Yalnızca kitabın rengini yazmak", "Alıntının yarısını silmek"], "Kaynakça.",
  {"B": "İntihal.", "C": "Değil.", "D": "Değil."}, "K14 kaynak gösterme"))
S.append(t("Z", ["eşleme"], "\"(1) 1923'te yaşanan bir olayın ayrıntıları (2) Bir dağın yüksekliği ve konumu (3) Bugünkü döviz kurları (4) Bir sözcüğün eş anlamlısı\"\n\n<b>Bu bilgiler için en uygun kaynaklar sırasıyla hangisidir?</b>",
  ["ansiklopedi – atlas – güncel gazete/resmî site – sözlük", "sözlük – ansiklopedi – atlas – gazete", "atlas – sözlük – ansiklopedi – gazete", "gazete – atlas – sözlük – ansiklopedi"], "Uygunluk.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K15 bilgi-kaynak eşleme"))
S.append(t("K", ["olumsuz"], "<b>Bir internet sitesinin güvenilirliğini değerlendirirken aşağıdakilerden hangisi ölçüt <u>olamaz</u>?</b>",
  ["Sitenin renklerinin canlı olması", "Bilgilerin kaynağının belirtilmesi", "Yazarın ya da kurumun belli olması", "Bilgilerin güncel olması"], "Görünüş.",
  {"B": "Ölçüt.", "C": "Ölçüt.", "D": "Ölçüt."}, "K16 olumsuz ölçüt"))
S.append(t("O", ["çelişki"], "\"Bir sitede Ağrı Dağı'nın yüksekliği 5137 m, başka bir sitede 5165 m yazıyor.\"\n\n<b>Bu durumda öğrencinin yapması gereken en doğru davranış hangisidir?</b>",
  ["Atlas ya da resmî kurumların sitesi gibi güvenilir bir kaynaktan doğrulamak", "İki sayıdan birini rastgele seçmek", "İki sayının ortalamasını almak", "Bilgiyi ödevden çıkarıp hiç kullanmamak"], "Doğrulama.",
  {"B": "Rastgele.", "C": "Yanlış.", "D": "Kaçış."}, "K17 çelişkili bilgi"))
S.append(t("Z", ["intihal"], "\"Elif, internetteki bir yazıyı olduğu gibi kopyalayıp kendi ödeviymiş gibi teslim etti.\"\n\n<b>Elif'in davranışıyla ilgili hangisi doğrudur?</b>",
  ["Başkasının emeğini kaynak göstermeden kullandığı için etik değildir.", "Kaynakları etkili kullanmıştır.", "Bilgiyi doğrulamıştır.", "Ödevi özgündür."], "İntihal.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K18 etik kullanım"))
S.append(t("K", ["birincil"], "<b>Kurtuluş Savaşı'nı araştıran bir öğrenci için aşağıdakilerden hangisi birinci elden (olayı yaşayanlardan) bir kaynaktır?</b>",
  ["Savaşa katılmış bir askerin yazdığı anı kitabı", "Bir film eleştirisi", "Bir sosyal medya yorumu", "Bir ders kitabındaki özet"], "Tanık.",
  {"B": "İkinci el.", "C": "Güvenilmez.", "D": "İkinci el."}, "K19 birincil kaynak"))
S.append(t("O", ["uzun şıklı"], "<b>Bir araştırma ödevi hazırlayan öğrencinin bilgi kaynaklarını en etkili kullandığı yol hangisidir?</b>",
  ["Araştırma sorusunu belirleyip konuya uygun basılı, dijital ve sözlü kaynakları seçer; bilgilerin güvenilirliğini sorgular ve en az iki kaynaktan doğrular; aldığı bilgileri kendi cümleleriyle aktarır ve kullandığı kaynakları yazar, eser ve yıl bilgisiyle belirtir.", "Tek bir internet sitesindeki yazıyı kopyalar.", "Kaynak kullanmadan yalnızca tahminlerini yazar.", "Kaynakları belirtmeden birçok siteden parçalar birleştirir."], "Süreç.",
  {"B": "İntihal.", "C": "Kaynaksız.", "D": "Etik dışı."}, "K20 etkili kullanım"))
O = []
O.append(om("K", "V08", [("a", "Dört kaynak kartının ikisini, kullandığınız gerçek kaynaklarla (yazar, eser, yıl) doldurunuz.", "Uygun", 6), ("b", "Kaynak göstermenin neden önemli olduğunu açıklayınız.", "Emeğe saygı, doğrulanabilirlik", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V15", [("a", "Sözlükte bir sözcüğü hızlı bulmak için harf ayraçlarının nasıl kullanılacağını açıklayınız.", "Alfabetik sıra", 6), ("b", "Sözlükten öğrendiğiniz bir sözcüğü cümlede kullanınız.", "Uygun", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V05", [("a", "İki sitenin güvenilirliğini karşılaştıran iki ölçüt yazınız.", "Kilit, reklam yoğunluğu, kaynak", 6), ("b", "Güvenilir olmayan bir siteden aldığınız bilgiyi nasıl doğrulayacağınızı açıklayınız.", "Başka kaynak", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V04", [("a", "İnternet ile kitabı ilk kaynak olarak kullananlar arasındaki farkı yazınız.", "20 puan", 5), ("b", "Grafiğe dayanarak öğrencilere bir öneride bulununuz.", "Basılı kaynak, doğrulama", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Yaşadığım şehrin tarihi\" konulu bir araştırma yapacağınızı düşününüz. Bu araştırma için kullanacağınız en az üç farklı türde (basılı, dijital, sözlü) bilgi kaynağını belirleyiniz; her birinden hangi bilgiyi edineceğinizi ve güvenilirliğini nasıl sınayacağınızı açıklayan bir araştırma planı yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Üç tür kaynak (15); edinilecek bilgi (12); güvenilirlik sınaması (14); plan düzeni ve yazım (12).", "Metin yok.",
  puan=53, beklenen="Üç tür kaynağı gerekçeli kullanan araştırma planı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_3_30", "Bilgi kaynakları", S, O, kok)
