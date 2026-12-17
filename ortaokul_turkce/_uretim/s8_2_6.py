"""8 · T.8.2.6 · Yabancı kelimelerin Türkçelerini kullanma (konuşma)."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.2.6"; MET = "Konuşmalarında yabancı dillerden alınmış, dilimize henüz yerleşmemiş kelimelerin Türkçelerini kullanır."; H = "1. Tema · yabancı kelimelerin Türkçeleri"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K, {"V09": "muayene odasında oturan doktor, karşısındaki dedeye bir şey açıklamaktadır; dede şaşkın görünmektedir.", "V01": "Zeynep evde masada dizüstü bilgisayarın karşısındadır; ekranda öğretmen ve öğrencilerin kutucukları görülmektedir; Zeynep kulaklık takmıştır."})
ILKE = "Dilimize henüz yerleşmemiş yabancı kelimeler yerine Türkçe karşılıklarını kullanmak, iletişimi herkes için anlaşılır kılar ve Türkçenin korunmasına katkı sağlar (ör. online → çevrim içi, selfie → öz çekim, mouse → fare)."
q, t = yapici(K, ILKE, "Türkçe karşılık kullanma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["çevrim içi"], "V01", "", "<b>Zeynep'in katıldığı dersi anlatırken kullanması gereken Türkçe ifade hangisidir?</b>",
  ["Çevrim içi ders", "Online ders", "Live ders", "Web ders"], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K1 çevrim içi"))
S.append(q("O", ["öz çekim"], "V02", "", "<b>Defne'nin yaptığı şeyi anlatan Türkçe kelime hangisidir?</b>",
  ["Öz çekim", "Selfie", "Story", "Snap"], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K2 öz çekim"))
S.append(q("K", ["sunum"], "V03", "", "<b>Defne'nin konuşmasında kullanabileceği, yabancı kelime içermeyen cümle hangisidir?</b>",
  ["\"Şimdi size sunumumdaki grafiği açıklayacağım.\"", "\"Şimdi size prezantasyonumdaki chart'ı açıklayacağım.\"", "\"Slaytımdaki data'ya bakalım.\"", "\"Bu konuda feedback bekliyorum.\""], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K3 sunum dili"))
S.append(q("Z", ["anlaşılmama"], "V04", "Ali: \"Dede, sana link atacağım, mesajı check edip bana dönüş yap.\"\n\n", "<b>Dedenin Ali'yi anlamamasının nedeni ve çözümü hangisidir?</b>",
  ["Yabancı kelimeler; \"bağlantı\" ve \"kontrol et\" gibi Türkçe karşılıklar kullanmak", "Sesin kısık olması; bağırmak", "Telefonun bozuk olması; yenisini almak", "Dedenin uykulu olması; sonra aramak"], "Yabancı sözcük.",
  {"B": "Bilgi yok.", "C": "Bilgi yok.", "D": "Bilgi yok."}, "K4 anlaşılmama nedeni"))
S.append(q("O", ["spor"], "V05", "Yorumcu: \"Takım bu maçta çok iyi bir performans gösterdi; özellikle kalecinin save'leri maçı kurtardı.\"\n\n", "<b>Yorumcunun cümlesinde Türkçe karşılığı kullanılması gereken kelime ve karşılığı hangisidir?</b>",
  ["save → kurtarış", "takım → ekip", "maç → oyun", "kaleci → kale bekçisi"], "Yabancı.",
  {"B": "Türkçe zaten.", "C": "Yerleşik.", "D": "Türkçe zaten."}, "K5 spor dili"))
S.append(q("Z", ["röportaj"], "V06", "Muhabir: \"Okulunuzdaki yeni etkinlik hakkında ne düşünüyorsun?\"\n\n", "<b>Emre'nin vereceği cevaplardan hangisi Türkçe karşılık kullanma açısından en uygundur?</b>",
  ["\"Etkinlik çok eğlenceliydi; özellikle takım çalışması bölümünü çok sevdim.\"", "\"Event çok fun'dı; özellikle teamwork kısmını sevdim.\"", "\"Etkinlik süperdi, full eğlendik, organizasyon perfect'ti.\"", "\"Aktivite çok cool'du, herkes enjoy etti.\""], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K6 röportaj dili"))
S.append(q("O", ["video günlüğü"], "V07", "", "<b>Can'ın yaptığı çekim için \"vlog\" yerine kullanılması gereken Türkçe karşılık hangisidir?</b>",
  ["Video günlüğü", "Blog", "Podcast", "Story"], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K7 video günlüğü"))
S.append(q("K", ["mağaza"], "V08", "Esnaf: \"Bu telefonun ekranı touch, şarjı da wireless.\"\n\n", "<b>Ninenin esnafı anlayabilmesi için esnafın kullanması gereken ifadeler hangisidir?</b>",
  ["dokunmatik – kablosuz", "dokunmatik – kablolu", "tuşlu – kablosuz", "akıllı – hızlı"], "Karşılıklar.",
  {"B": "Wireless ≠.", "C": "Touch ≠.", "D": "Yanlış."}, "K8 mağaza karşılıkları"))
S.append(q("Z", ["doktor"], "V09", "Doktor: \"Check-up'ınızın sonuçlarına göre bir de scan yapalım.\"\n\n", "<b>Doktorun dedeye daha anlaşılır biçimde söyleyebileceği cümle hangisidir?</b>",
  ["\"Genel sağlık taramanızın sonuçlarına göre bir de görüntüleme yapalım.\"", "\"Check-up sonuçlarınıza göre scan yapalım.\"", "\"Kontrol sonuçlarına göre scan edelim.\"", "\"Check-up'a göre tarama yapalım.\""], "Tam Türkçe.",
  {"B": "Aynı.", "C": "Kısmen.", "D": "Kısmen."}, "K9 doktor dili"))
S.append(q("O", ["kafe"], "V10", "", "<b>Elif'in sipariş verirken kullanabileceği, yabancı kelime içermeyen cümle hangisidir?</b>",
  ["\"Bir fincan sütlü kahve ve bir dilim kek alabilir miyim?\"", "\"Bir latte ve bir cheesecake lütfen.\"", "\"Take away bir kahve istiyorum.\"", "\"Menüden bir combo alacağım.\""], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K10 sipariş dili"))
S.append(q("K", ["bilgisayar"], "V11", "", "<b>Zeynep'in ekrandaki uyarıyı anlatırken kullanabileceği en uygun Türkçe cümle hangisidir?</b>",
  ["\"Bilgisayarım bir uyarı verdi, güncelleme yapmam gerekiyor.\"", "\"Bilgisayarım error verdi, update yapmam gerekiyor.\"", "\"PC'm warning verdi.\"", "\"Sistem crash oldu.\""], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K11 bilgisayar dili"))
S.append(q("Z", ["sütun"], "V14", "", "<b>Grafiğe göre öğrencilerin en çok yabancı sözcük kullandığı ortam ve en az kullandığı ortam sırasıyla hangisidir?</b>",
  ["Çevrim içi oyun – sunum", "Teneffüs – ders", "Ders – sunum", "Sunum – çevrim içi oyun"], "41 / 6.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K12 sütun ortam", tur="grafikli"))
S.append(q("O", ["gruplu sütun"], "V15", "", "<b>Grafiğe göre Türkçe karşılık kullanma açısından daha başarılı olan sunucu ve gerekçesi hangisidir?</b>",
  ["B; 20 Türkçe karşılığa karşın yalnızca 4 yabancı sözcük kullandığı için", "A; 18 yabancı sözcük kullandığı için", "A; 6 Türkçe karşılık kullandığı için", "İkisi eşittir; toplam sözcük sayıları aynıdır."], "B.",
  {"B": "Ters.", "C": "Az.", "D": "Değil."}, "K13 gruplu karşılaştırma", tur="grafikli"))
S.append(t("K", ["eşleştirme"], "<b>Aşağıdaki yabancı kelime–Türkçe karşılık eşleştirmelerinden hangisi <u>yanlıştır</u>?</b>",
  ["hashtag → bağlantı", "online → çevrim içi", "mouse → fare", "e-mail → e-posta"], "Hashtag → etiket.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Doğru."}, "K14 yanlış eşleştirme"))
S.append(t("O", ["dönüşüm"], "\"Toplantıda yeni projeyi brief edip deadline'ı konuştuk.\"\n\n<b>Bu cümlenin Türkçe karşılıklarla söylenişi hangisidir?</b>",
  ["\"Toplantıda yeni tasarıyı kısaca anlatıp son teslim tarihini konuştuk.\"", "\"Toplantıda yeni projeyi brief edip son tarihi konuştuk.\"", "\"Toplantıda proje deadline'ını konuştuk.\"", "\"Toplantıda brief yaptık.\""], "Tam.",
  {"B": "Kısmen.", "C": "Yabancı.", "D": "Yabancı."}, "K15 cümle dönüşümü"))
S.append(t("Z", ["öncüllü"], "\"I. Ödevimi e-posta ile gönderdim.\nII. Bu akşam bir live yayın izleyeceğim.\nIII. Telefonumun ekran görüntüsünü aldım.\"\n\n<b>Numaralanmış cümlelerin hangilerinde Türkçe karşılık kullanılmıştır?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "Live yabancı.",
  {"B": "Yabancı.", "C": "II.", "D": "II."}, "K16 öncüllü karşılık"))
S.append(t("O", ["amaç"], "<b>Konuşmalarda yabancı kelimeler yerine Türkçe karşılıklarını kullanmanın en önemli yararı hangisidir?</b>",
  ["Her yaştan dinleyicinin konuşmayı anlamasını kolaylaştırması ve dilimizi koruması", "Konuşmayı daha uzun hâle getirmesi", "Konuşmacının yabancı dil bilmediğini göstermesi", "Dinleyicilerin ilgisini azaltması"], "Anlaşılırlık.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K17 Türkçe karşılığın yararı"))
S.append(t("K", ["boşluk"], "\"Ödevi ___ olarak yükledim; öğretmenimiz akşam kontrol edecek.\"\n\n<b>Boşluğa \"online\" yerine getirilmesi gereken Türkçe karşılık hangisidir?</b>",
  ["çevrim içi", "çevrim dışı", "dijital", "sanal medya"], "Online.",
  {"B": "Offline.", "C": "Yabancı kökenli.", "D": "Değil."}, "K18 boşluk karşılık"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi konuşmasında Türkçe karşılık kullanma bilincini en iyi göstermiştir?</b>",
  ["Nehir, sınıf arkadaşlarına çevrim içi oyunlardaki tehlikeleri anlatırken 'güncelleme', 'kullanıcı adı', 'parola' ve 'paylaşım' kelimelerini kullandı.", "Kaan, sunumunu 'Bugün size bir presentation yapacağım.' diye başlattı.", "Ece, video izlerken 'Bu content çok viral oldu.' dedi.", "Umut, arkadaşına 'Akşam sana call atarım, chat'te konuşuruz.' dedi."], "Türkçe.",
  {"B": "Yabancı.", "C": "Yabancı.", "D": "Yabancı."}, "K19 bilinçli kullanım"))
S.append(t("O", ["veli toplantısı"], "\"Öğretmen veli toplantısında 'Çocuklarınızın performansını takip etmek için size bir feedback formu göndereceğim.' dedi.\"\n\n<b>Bu cümlede Türkçe karşılığı kullanılması gereken kelime ve karşılığı hangisidir?</b>",
  ["feedback → geri bildirim", "takip → izleme", "form → çizelge", "toplantı → buluşma"], "Yabancı.",
  {"B": "Yerleşik.", "C": "Yerleşik.", "D": "Türkçe."}, "K20 toplantı dili"))
O = []
O.append(om("K", "V12", [("a", "Emre ile Can'ın tablette oyun oynarken kullanabilecekleri iki yabancı kelimenin Türkçe karşılığını yazınız.", "level → seviye, online → çevrim içi vb.", 8), ("b", "Bu karşılıkları kullanan bir cümle kurunuz.", "Uygun cümle", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V13", [("a", "Öğretmenin veli toplantısında yabancı kelime kullanmamasının nedenini yazınız.", "Herkes anlasın", 6), ("b", "'Performans ve feedback' içeren bir cümleyi Türkçe karşılıklarla yeniden yazınız.", "Başarı ve geri bildirim", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V08", [("a", "Esnafın ninenin anlayacağı biçimde telefonu tanıtan iki cümle yazınız.", "Türkçe cümleler", 8), ("b", "Kullandığınız Türkçe karşılıkları yazınız.", "Dokunmatik, kablosuz vb.", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V14", [("a", "Grafikteki ortamları yabancı sözcük kullanımına göre çoktan aza sıralayınız.", "Oyun, teneffüs, ders, sunum", 5), ("b", "Çevrim içi oyunlarda yabancı sözcük kullanımını azaltmak için bir öneri yazınız.", "Uygun öneri", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okul radyosunda \"Teknoloji ve biz\" konulu kısa bir konuşma yapacaksınız. Konuşmanızın metnini yazınız. Metninizde teknolojiyle ilgili en az beş kavramı (ör. online, mouse, update, selfie, link) Türkçe karşılıklarıyla kullanınız, kullandığınız karşılıkların altını çiziniz ve dinleyicilere Türkçe karşılık kullanmanın önemini bir cümleyle hatırlatınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Beş doğru karşılık (25); konu bütünlüğü (12); önemi vurgulama (8); yazım (8).", "Metin yok.",
  puan=53, beklenen="Teknoloji kavramlarını Türkçe karşılıklarıyla kullanan radyo konuşması.", cevap_mm=140))
bitir(8, K, MET, H, "T8_2_6", "Yabancı kelimelerin Türkçeleri", S, O, kok)
