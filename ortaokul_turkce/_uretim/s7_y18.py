"""7 · T.Y.7.18 · Yazısını zenginleştirecek biçimde söz varlığını kullanabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.7.18"; MET = "Yazısını zenginleştirecek biçimde söz varlığını kullanabilme"
H = "1. Tema · 1-6. hafta · söz varlığını kullanma"
ETIKETLI = {}
TARIF = {
 "V01": "Tekrar eden kelime → eş anlamlılarla zenginleştirme.", "V02": "Kılı kırk yarmak.", "V03": "Ağaç yaşken eğilir.",
 "V04": "Koşa koşa çocuklar, yavaş yavaş kağnı.", "V05": "Taş kalp – yumuşak kalp.", "V06": "Kış kelime ağı.",
 "G01": "Sütun grafik: yazılarda tekrar eden sözcük sayısı.", "G02": "Sütun grafik: yazılarda kullanılan söz varlığı ögeleri.",
}
kok, SET, V, W = kur(7, K, TARIF, ETIKETLI)
GK = "/mnt/project-files/gorseller/turkce/7/T.Y.7.18/"
bar(GK + "T7_Y18_G01.png", ["1. taslak", "2. taslak", "Son metin"], [12, 5, 1], "Ece'nin yazısında \"güzel\" sözcüğünün sayısı", 14, "Sayı")
bar(GK + "T7_Y18_G02.png", ["Deyim", "Atasözü", "İkileme", "Eş anlamlı"], [6, 2, 5, 9], "Sınıf yazılarında kullanılan söz varlığı ögeleri", 10, "Sayı")
R = "Görseli inceleyiniz.\n\n"
D = {k: "Görselde " + v + "\n\n" for k, v in {
"V01": "iki sayfa vardır: birinci sayfada aynı kırmızı kelime dört kez tekrarlanmıştır; ikinci sayfada aynı yerlere dört farklı renkte (eş anlamlı) kelime konmuştur.",
"V02": "Defne büyüteçle tek bir saç teline çok dikkatli bakmaktadır; saç teli boydan boya onlarca ince parçaya ayrılmıştır.",
"V03": "solda desteğe bağlanarak kolayca eğilmiş genç bir fidan; sağda halatla çekilmesine rağmen hiç eğilmeyen kalın gövdeli yaşlı bir ağaç ve yorgun bir çocuk vardır.",
"V04": "okul zili çalarken üç çocuk okul bahçesine hızla koşmaktadır; arkada ağır ilerleyen bir kağnı vardır.",
"V05": "iki kalp vardır: solda gri, çatlaklı taş dokulu kalp ve yanında yalnız, üzgün oturan bir kedi yavrusu; sağda kırmızı yumuşak kalp ve yanında mutlu oturan bir kedi yavrusu.",
"V06": "ortası boş bir kelime ağı vardır; çevresinde kar tanesi, eldiven, kar ayakkabısı, düşük gösteren termometre, bulut ve kardan adam bulunmaktadır.",
}.items()}
ILKE = "Yazar; eş anlamlı sözcükler, deyimler, atasözleri, ikilemeler ve mecazlı anlatımlarla yazısını tekrardan kurtarır, canlı ve etkileyici kılar."
def q(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["görselli"] + kal, "resim", R + D[v] + metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığını kullanma", mantik=mantik, **k, **V(v))
def gr(z, kal, v, metin, kok_, o, veri, c, mantik, **k):
    return Q(z, ["grafikli"] + kal, "grafik", metin + kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığı-grafik", mantik=mantik, **k, **V(v))
def t(z, kal, kok_, o, veri, c, mantik, **k):
    return Q(z, ["metin"] + kal, "metin", kok_, o, "A", ILKE, veri, "Doğru cevap A'dır.", c, beceri="söz varlığını kullanma", mantik=mantik, **k)
S = []
S.append(q("O", ["tekrar"], "V01", "Birinci sayfadaki metin: \"Tatilde güzel bir köye gittik. Köyün güzel bir ırmağı vardı. Akşam güzel bir yemek yedik. Çok güzel bir gündü.\"\n\n", "<b>İkinci sayfadaki gibi düzeltilmiş en uygun metin hangisidir?</b>",
  ["\"Tatilde şirin bir köye gittik. Köyün berrak bir ırmağı vardı. Akşam leziz bir yemek yedik. Unutulmaz bir gündü.\"", "\"Tatilde güzel bir köye gittik. Köyün güzel bir ırmağı vardı.\"", "\"Tatilde köye gittik. Irmak vardı. Yemek yedik.\"", "\"Tatilde çok çok güzel, güzel mi güzel bir köye gittik.\""], "Farklı, bağlama uygun sözcükler.",
  {"B": "Tekrar sürüyor.", "C": "Yoksullaştırma.", "D": "Tekrar arttı."}, "K1 tekrar giderme"))
S.append(q("K", ["amaç"], "V01", "", "<b>İki sayfa arasındaki değişikliğin yazıya en önemli katkısı hangisidir?</b>",
  ["Sözcük tekrarını gidererek anlatımı zenginleştirmek", "Yazıyı uzatmak", "Konuyu değiştirmek", "Yazım yanlışlarını artırmak"], "Eş anlamlılar.",
  {"B": "İlgisiz.", "C": "Ters.", "D": "Ters."}, "K2 değişiklik amacı"))
S.append(q("O", ["deyim"], "V02", "", "<b>Görseldeki durumu anlatan deyimi doğru kullanan cümle hangisidir?</b>",
  ["\"Defne ödevini hazırlarken kılı kırk yardı, en küçük ayrıntıyı bile atlamadı.\"", "\"Defne saçını kestirdi.\"", "\"Defne kılı kırk yararak ödevini aceleyle bitirdi.\"", "\"Defne büyüteci kaybetti.\""], "Kılı kırk yarmak: titizlik.",
  {"B": "Gerçek anlam.", "C": "Anlamla çelişki.", "D": "İlgisiz."}, "K3 deyim kullanma"))
S.append(q("O", ["atasözü"], "V03", "Ali'nin yazısı: \"Kardeşim küçükken kitap okuma alışkanlığı kazandı ve şimdi kitapsız yapamıyor. ________\"\n\n", "<b>Boşluğa yazıyı en uygun biçimde zenginleştirecek atasözü hangisidir?</b>",
  ["\"Ağaç yaşken eğilir.\"", "\"Damlaya damlaya göl olur.\"", "\"Bir elin nesi var, iki elin sesi var.\"", "\"Ayağını yorganına göre uzat.\""], "Küçük yaşta alışkanlık.",
  {"B": "Birikim.", "C": "Dayanışma.", "D": "İmkâna göre davranma."}, "K4 atasözü yerleştirme"))
S.append(q("K", ["ikileme"], "V04", "", "<b>Görseli anlatan cümlelerde hangi ikilemeler kullanılabilir?</b>",
  ["Çocuklar için \"koşa koşa\", kağnı için \"yavaş yavaş\"", "Çocuklar için \"yavaş yavaş\", kağnı için \"koşa koşa\"", "Her ikisi için \"ağır ağır\"", "Her ikisi için \"hızlı hızlı\""], "Hız karşıtlığı.",
  {"B": "Ters.", "C": "Çocuklara uymaz.", "D": "Kağnıya uymaz."}, "K5 ikileme seçme"))
S.append(q("O", ["mecaz"], "V05", "", "<b>Görseldeki iki kalbi anlatmak için kullanılabilecek mecazlı sözler hangileridir?</b>",
  ["\"Taş kalpli\" ve \"yufka yürekli\"", "\"Kalp atışı\" ve \"kalp kası\"", "\"Kırmızı kalp\" ve \"gri kalp\"", "\"Büyük kalp\" ve \"küçük kalp\""], "Acımasız / merhametli.",
  {"B": "Gerçek anlam.", "C": "Gerçek anlam.", "D": "Uyumsuz."}, "K6 mecaz"))
S.append(q("Z", ["kelime ağı", "uzun şıklı"], "V06", "", "<b>Kelime ağına eklenmesi uygun OLMAYAN sözcük ve ağın merkezine yazılacak sözcük hangisinde doğru verilmiştir?</b>",
  ["Uygun olmayan: kumsal; merkez: kış", "Uygun olmayan: kar; merkez: yaz", "Uygun olmayan: soğuk; merkez: bahar", "Uygun olmayan: eldiven; merkez: kış"], "Kış ağı; kumsal yaz.",
  {"B": "Merkez yanlış.", "C": "Merkez yanlış.", "D": "Eldiven zaten ağda."}, "K7 kelime ağı"))
S.append(q("O", ["yazma"], "V06", "", "<b>Kelime ağından yararlanılarak yazılmış en zengin cümle hangisidir?</b>",
  ["\"Termometre sıfırın altını gösterirken eldivenlerimizi takıp kar tanelerinin altında kardan adam yaptık.\"", "\"Kış geldi.\"", "\"Hava soğuktu.\"", "\"Dışarı çıktık ve oynadık.\""], "Ağdaki sözcükler kullanılmış.",
  {"B": "Yoksul.", "C": "Yoksul.", "D": "Yoksul."}, "K8 ağdan cümle"))
S.append(q("Z", ["öncüllü"], "V02", "I. Görseldeki deyim, gereğinden fazla titiz davranmayı anlatır.\nII. Bu deyim olumsuz bir eleştiri için de kullanılabilir.\nIII. Deyim, gerçekten saç kesmeyi anlatır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Mecaz anlam.",
  {"B": "Gerçek anlam.", "C": "III yanlış.", "D": "III yanlış."}, "K9 deyim öncül", sabit_sira=True))
S.append(q("K", ["atasözü"], "V03", "", "<b>Görselin anlatmak istediği atasözü hangisidir?</b>",
  ["Ağaç yaşken eğilir.", "Üzüm üzüme baka baka kararır.", "Sakla samanı, gelir zamanı.", "Dost kara günde belli olur."], "Genç fidan eğilir.",
  {"B": "İlgisiz.", "C": "İlgisiz.", "D": "İlgisiz."}, "K10 atasözü tanıma"))
S.append(gr("O", ["bağlam"], "G01", "Grafikte Ece'nin yazısında \"güzel\" sözcüğünün kaç kez geçtiği verilmiştir: 1. taslak 12, 2. taslak 5, son metin 1.\n\n", "<b>Grafiğe göre Ece'nin yazısıyla ilgili en doğru yargı hangisidir?</b>",
  ["Ece taslaklar boyunca sözcük tekrarını azaltarak söz varlığını zenginleştirmiştir.", "Ece \"güzel\" sözcüğünü her taslakta daha çok kullanmıştır.", "Son metinde \"güzel\" sözcüğü hiç yoktur.", "Ece hiç düzeltme yapmamıştır."], "12→5→1.",
  {"B": "Ters.", "C": "1 kez var.", "D": "Ters."}, "K11 tekrar grafiği"))
S.append(gr("Z", ["öncüllü"], "G02", "Grafikte bir sınıfın yazılarında kullanılan söz varlığı ögelerinin sayısı verilmiştir: deyim 6, atasözü 2, ikileme 5, eş anlamlı sözcük 9.\n\nI. En çok eş anlamlı sözcük kullanılmıştır.\nII. Atasözü en az kullanılan ögedir.\nIII. Deyim ve ikilemelerin toplamı eş anlamlılardan azdır.\n\n", "<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "11 > 9.",
  {"B": "Hesap hatası.", "C": "III yanlış.", "D": "III yanlış."}, "K12 öge grafiği", sabit_sira=True))
S.append(t("K", ["eş anlam"], "\"Sınavı kazandığını öğrenince çok sevindi.\"\n\n<b>Cümledeki \"çok sevindi\" yerine anlatımı zenginleştirmek için hangisi kullanılabilir?</b>",
  ["\"sevinçten havalara uçtu\"", "\"üzüldü\"", "\"şaşırmadı\"", "\"yoruldu\""], "Deyimle zenginleştirme.",
  {"B": "Ters.", "C": "Anlam değişir.", "D": "Anlam değişir."}, "K13 deyimle zenginleştirme"))
S.append(t("O", ["yerinde kullanım"], "<b>Aşağıdaki cümlelerin hangisinde deyim yerinde kullanılmıştır?</b>",
  ["\"Kardeşim oyuncağını kaybedince gözyaşlarını tutamadı, yüreği yandı.\"", "\"Bayram sabahı herkesin yüreği yandı, çok eğlendik.\"", "\"Sınavdan yüz alınca yüreğim yandı, çok mutluydum.\"", "\"Yeni ayakkabılarımı giyince yüreğim yandı, çok rahattı.\""], "Yüreği yanmak: üzülmek.",
  {"B": "Bağlamla çelişki.", "C": "Bağlamla çelişki.", "D": "Bağlamla çelişki."}, "K14 deyim bağlamı"))
S.append(t("Z", ["uzun şıklı"], "\"Zeynep, köy anısını anlatan yazısına bir ikileme, bir deyim ve bir benzetme eklemek istiyor.\"\n\n<b>Bu üç ögenin hepsini içeren cümle hangisidir?</b>",
  ["\"Sabah erkenden kalkıp tarlaya koşa koşa gittik; dedemin kocaman elleri toprak gibi sıcaktı, onu görünce içim içime sığmadı.\"", "\"Sabah erkenden kalkıp tarlaya gittik; dedem bizi orada bekliyordu ve hepimiz çok mutlu olduk.\"", "\"Köyde tarlalar, bahçeler ve ağaçlar vardı; dedem de her sabah bu tarlalarda çalışırdı.\"", "\"Köy havası çok temizdi ve dedemle birlikte yürüyüşe çıkıp yeni yerler keşfettik.\""], "Koşa koşa; toprak gibi; içi içine sığmamak.",
  {"B": "Hiçbiri yok.", "C": "Hiçbiri yok.", "D": "Hiçbiri yok."}, "K15 üç öge"))
S.append(t("O", ["öncüllü"], "\"Can'ın yazısından cümleler: (I) 'Ağır ağır yürüyen yaşlı adam, yolun kenarındaki banka oturdu.' (II) 'Kapıdan içeri girince gözlerim fal taşı gibi açıldı.' (III) 'Okula gittim.'\"\n\n<b>Hangi cümlelerde söz varlığı yazıyı zenginleştirmek için kullanılmıştır?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "İkileme ve deyim; III yalın.",
  {"B": "Ters.", "C": "III yalın.", "D": "III yalın."}, "K16 zengin cümle", sabit_sira=True))
S.append(t("K", ["aşırılık"], "\"Ali'nin paragrafı: 'Kılı kırk yararak, gözümü dört açarak, ağzım kulaklarımda, ayaklarım geri geri giderek, etekleri zil çalarak sınava girdim.'\"\n\n<b>Ali'nin paragrafındaki sorun hangisidir?</b>",
  ["Deyimler gereğinden fazla ve birbiriyle çelişecek biçimde kullanılmıştır.", "Hiç deyim kullanılmamıştır.", "Paragraf çok yalın ve kısadır.", "Paragrafta yalnızca atasözü vardır."], "Aşırı ve çelişik deyimler.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K17 aşırı kullanım"))
S.append(t("Z", ["öncüllü"], "\"Elif'in yazısı: 'Yağmur başladı. Yağmur çok yağdı. Yağmurdan sonra gökkuşağı çıktı.'\"\n\nI. \"Yağmur\" sözcüğü gereksiz yere tekrarlanmıştır.\nII. İkinci cümle \"Bardaktan boşanırcasına yağdı.\" biçiminde zenginleştirilebilir.\nIII. Metinde söz varlığı ögesi bol miktarda vardır.\n\n<b>Numaralanmış yargılardan hangileri doğrudur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "Tekrar var; zenginleştirme önerisi; III yanlış.",
  {"B": "Ters.", "C": "III yanlış.", "D": "III yanlış."}, "K18 tekrar öncül", sabit_sira=True))
S.append(t("O", ["kelime seçimi"], "\"Gece gökyüzünde yıldızlar ________.\"\n\n<b>Boşluğa anlatımı en canlı kılacak sözcük grubu hangisidir?</b>",
  ["\"elmas tozu gibi ışıl ışıl parlıyordu\"", "\"vardı\"", "\"görünüyordu\"", "\"duruyordu\""], "Benzetme + ikileme.",
  {"B": "Yalın.", "C": "Yalın.", "D": "Yalın."}, "K19 canlı anlatım"))
S.append(t("K", ["eş anlam"], "<b>\"Eski\" sözcüğünün yerine eş anlamlısını kullanarak tekrarı önleyen cümle hangisidir?</b>",
  ["\"Dedemin köhne evi, eski bir sokağın sonundaydı.\"", "\"Dedemin yeni evi, eski bir sokağın sonundaydı.\"", "\"Dedemin eski evi, eski bir sokağın sonundaydı.\"", "\"Dedemin evi, sokağın sonundaydı.\""], "köhne = eski.",
  {"B": "Zıt anlam.", "C": "Tekrar.", "D": "Sözcük atılmış."}, "K20 eş anlam"))
O = []
O.append(M("K", "metin", "\"Tatilde güzel bir köye gittik. Köyün güzel bir ırmağı vardı. Akşam güzel bir yemek yedik. Çok güzel bir gündü.\"",
  [("a", "Metindeki sorunu yazınız.", "\"Güzel\" sözcüğü dört kez tekrarlanmış", 6),
   ("b", "Metni eş anlamlı ve uygun sözcüklerle yeniden yazınız.", "Şirin, berrak, leziz, unutulmaz vb.", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Sorun belirlenmemiş."))
O.append(M("O", "resim", R + D["V02"].strip(),
  [("a", "Görseldeki deyimi ve anlamını yazınız.", "Kılı kırk yarmak: aşırı titiz davranmak", 6),
   ("b", "Bu deyimi bir yazınızda kullanabileceğiniz bir cümle içinde yazınız.", "Bağlama uygun cümle", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Deyim yazılmamış.", **W("V02")))
O.append(M("O", "resim", R + D["V06"].strip(),
  [("a", "Kelime ağının merkezine yazılacak sözcüğü ve ağa eklenebilecek iki yeni sözcüğü yazınız.", "Kış; atkı, buz, kızak vb.", 6),
   ("b", "Ağdaki en az dört sözcüğü kullanarak bir kış betimlemesi yazınız.", "Zengin betimleme", 6)],
  "a ve b doğru: 12 puan.", "a 6; b 6.", "Ağ kullanılmamış.", **W("V06")))
O.append(M("Z", "resim", R + D["V05"].strip(),
  [("a", "İki kalbi anlatan mecazlı birer söz yazınız.", "Taş kalpli / yufka yürekli", 5),
   ("b", "Bu sözlerden birini kullanarak iki cümlelik bir paragraf yazınız.", "Bağlama uygun paragraf", 6)],
  "a ve b doğru: 11 puan.", "a 5; b 6.", "Söz yazılmamış.", **W("V05")))
O.append(M("Z", "metin", "\"Bir Kış Sabahı\" başlıklı bir öykü yazınız. Öykünüzde en az iki deyim, bir atasözü, iki ikileme, bir benzetme ve en az iki eş anlamlı sözcük kullanınız. Aynı sözcüğü gereksiz yere tekrarlamamaya dikkat ediniz. Öykünün altında kullandığınız söz varlığı ögelerini türleriyle listeleyiniz. Öykünüz en az 8 cümle olsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki deyim (her biri 5) 10; atasözü 6; iki ikileme (her biri 3) 6; benzetme 5; eş anlamlılar 6; tekrar yapılmaması 4; listeleme 4; en az 8 cümle 4; yazım-noktalama 8.", "Öykü yazılmamış.",
  puan=53, beklenen="İstenen söz varlığı ögelerinin yerinde kullanıldığı, tekrarsız en az 8 cümlelik öykü ve listesi.", cevap_mm=140))
bitir(7, K, MET, H, "T7_Y18", "Söz Varlığını Kullanma", S, O, kok)
