"""8 · T.8.2.1 · Hazırlıklı konuşma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.2.1"; MET = "Hazırlıklı konuşma yapar."; H = "1. Tema · hazırlıklı konuşma"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Hazırlıklı konuşmada konu ve amaç belirlenir, kaynak taranır, giriş-gelişme-sonuç planlanır, not kartları hazırlanır, prova yapılır; konuşma sırasında süre, ses, beden dili ve görsel destek etkili kullanılır."
q, t = yapici(K, ILKE, "hazırlıklı konuşma", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["not kartı"], "V01", "", "<b>Elif'in konuşurken not kartları kullanmasının amacı hangisidir?</b>",
  ["Konuşmanın planını ve önemli noktaları unutmamak", "Konuşmayı kâğıttan okumak", "Dinleyicilerden saklanmak", "Konuşmayı uzatmak"], "Hatırlatıcı.",
  {"B": "Yanlış kullanım.", "C": "Değil.", "D": "Değil."}, "K1 not kartı"))
S.append(q("O", ["sıralama"], "V02", "", "<b>Hazırlıklı konuşmanın aşamaları doğru sırayla hangisinde verilmiştir?</b>",
  ["Kaynak tarama – not kartı hazırlama – prova – sunum", "Sunum – prova – kaynak tarama – not kartı", "Prova – kaynak tarama – sunum – not kartı", "Not kartı – sunum – kaynak tarama – prova"], "Mantıklı sıra.",
  {"B": "Ters.", "C": "Bozuk.", "D": "Bozuk."}, "K2 aşama sırası"))
S.append(q("K", ["prova"], "V03", "", "<b>Can'ın masasındaki kronometre provada hangi amaçla kullanılmaktadır?</b>",
  ["Konuşmanın verilen süreye uygunluğunu denetlemek", "Uyku saatini ayarlamak", "Aynayı temizlemek", "Not kartlarını sıralamak"], "Süre.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K3 kronometre"))
S.append(q("Z", ["sütun"], "V06", "", "<b>Grafiğe göre 5 dakikalık süreye en uygun konuşan ve süreyi en çok aşan öğrenciler sırasıyla hangisidir?</b>",
  ["Defne – Zeynep", "Ali – Emre", "Zeynep – Defne", "Emre – Zeynep"], "5,2 / 7.",
  {"B": "Değil.", "C": "Ters.", "D": "Emre en kısa."}, "K4 süre grafiği", tur="grafikli"))
S.append(q("O", ["form"], "V07", "", "<b>Konuşma değerlendirme formunun konuşmacıya en önemli yararı hangisidir?</b>",
  ["Güçlü ve geliştirilecek yönlerini görmesini sağlaması", "Konuşmayı ezberlemesini sağlaması", "Konuşmayı gereksiz kılması", "Dinleyicilerin sayısını göstermesi"], "Geri bildirim.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K5 değerlendirme formu"))
S.append(q("K", ["kötü örnek"], "V08", "", "<b>Emre'nin konuşmasında dinleyicilerin ilgisini kaybetmesinin temel nedeni hangisidir?</b>",
  ["Başını eğip kâğıttan okuyarak dinleyicilerle göz teması kurmaması", "Sınıfın önünde durması", "Konuşmayı hazırlamış olması", "Defne'nin onu dinlemesi"], "Okuma.",
  {"B": "Doğru.", "C": "Doğru.", "D": "Sonuç değil."}, "K6 kötü örnek"))
S.append(q("O", ["iyi örnek"], "V09", "", "<b>Zeynep'in konuşmasının etkili olduğunu gösteren ipuçları hangileridir?</b>",
  ["Dinleyicilere dönük durup görsel göstermesi ve dinleyicilerin ilgiyle soru sorması", "Kürsünün arkasına saklanması", "Kâğıttan okuması", "Arkasını dinleyicilere dönmesi"], "İlgi.",
  {"B": "Değil.", "C": "Değil.", "D": "Ters."}, "K7 iyi örnek"))
S.append(q("Z", ["mikrofon"], "V10", "", "<b>Görseldeki sorunu gidermek için Ali'ye verilebilecek en uygun öneri hangisidir?</b>",
  ["Mikrofonla ağzı arasında bir karış kadar mesafe bırakması", "Daha yüksek sesle bağırması", "Mikrofonu tamamen kapatması", "Mikrofona daha da yaklaşması"], "Cızırtı.",
  {"B": "Kötüleşir.", "C": "Duyulmaz.", "D": "Kötüleşir."}, "K8 mikrofon kullanımı"))
S.append(q("O", ["tören"], "V11", "", "<b>Defne'nin bayram töreninde yapacağı konuşma için en uygun hazırlık hangisidir?</b>",
  ["Günün anlam ve önemine uygun, kısa ve coşkulu bir metin hazırlayıp prova etmek", "Hiç hazırlanmadan aklına geleni söylemek", "Uzun bir bilimsel rapor okumak", "Kendi tatil anılarını anlatmak"], "Bağlama uygun.",
  {"B": "Hazırlıksız.", "C": "Uygunsuz.", "D": "İlgisiz."}, "K9 duruma uygun hazırlık"))
S.append(q("K", ["görsel destek"], "V12", "", "<b>Can'ın posterden yararlanması konuşmasına hangi katkıyı sağlar?</b>",
  ["Süreci dinleyicilerin gözünde canlandırarak anlamayı kolaylaştırır.", "Konuşmayı gereksiz uzatır.", "Dinleyicilerin dikkatini dağıtır.", "Konuşmacının hazırlık yapmasını gereksiz kılar."], "Görsel destek.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K10 görsel destek"))
S.append(q("Z", ["çizgi"], "V13", "", "<b>Grafikten çıkarılabilecek en doğru yargı hangisidir?</b>",
  ["Prova sayısı arttıkça duraksama azalmış, 4. provadan sonra değişmemiştir.", "Prova sayısı arttıkça duraksama artmıştır.", "Duraksama sayısı her provada aynıdır.", "En az duraksama 1. provada görülmüştür."], "12→3, 3.",
  {"B": "Ters.", "C": "Değişti.", "D": "En çok."}, "K11 prova grafiği", tur="grafikli"))
S.append(q("O", ["süre uyarısı"], "V14", "", "<b>Öğretmenin kırmızı kart kaldırması Ali'ye hangi mesajı vermektedir?</b>",
  ["Konuşma süresinin dolduğunu", "Konuşmaya yeni başlaması gerektiğini", "Sesini yükseltmesi gerektiğini", "Konuşmasının çok iyi olduğunu"], "Kum saati boş.",
  {"B": "Ters.", "C": "Değil.", "D": "Değil."}, "K12 süre uyarısı"))
S.append(q("K", ["pasta"], "V15", "", "<b>Grafiğe göre 7 dakikalık konuşmanın gelişme bölümü toplam sürenin yaklaşık ne kadarını oluşturur?</b>",
  ["Yaklaşık dörtte üçünü", "Yarısını", "Üçte birini", "Tamamını"], "5/7.",
  {"B": "Az.", "C": "Az.", "D": "Değil."}, "K13 pasta oran", tur="grafikli"))
S.append(t("Z", ["öncüllü"], "\"Hazırlıklı konuşma yapacak olan Selin: (I) Konusuyla ilgili güvenilir kaynaklardan bilgi topladı. (II) Konuşma metnini kelimesi kelimesine ezberledi ve kâğıttan okudu. (III) Giriş, gelişme ve sonuç bölümlerini planladı.\"\n\n<b>Selin'in hangi davranışları hazırlıklı konuşmaya uygundur?</b>",
  ["I ve III", "Yalnız II", "I ve II", "II ve III"], "II yanlış.",
  {"B": "Hatalı.", "C": "II.", "D": "II."}, "K14 öncüllü hazırlık"))
S.append(t("K", ["giriş"], "<b>Hazırlıklı bir konuşmanın giriş bölümünde aşağıdakilerden hangisinin yapılması en uygundur?</b>",
  ["Dinleyicinin dikkatini çekip konuyu tanıtmak", "Konuyu ayrıntılı örneklerle açıklamak", "Konuşmayı özetleyip bitirmek", "Dinleyicilere teşekkür edip ayrılmak"], "Giriş.",
  {"B": "Gelişme.", "C": "Sonuç.", "D": "Sonuç."}, "K15 giriş işlevi"))
S.append(t("O", ["hatalı"], "\"Kerem, 'Su tasarrufu' konulu konuşmasına hazırlanırken hiçbir kaynağa bakmadı, prova yapmadı ve sunum günü ne söyleyeceğini düşünerek sahneye çıktı.\"\n\n<b>Kerem'in yaptığı konuşma için hangisi söylenebilir?</b>",
  ["Hazırlıklı konuşmanın gerekliliklerini yerine getirmemiştir.", "Örnek bir hazırlıklı konuşma yapmıştır.", "Konuşmasını iyi planlamıştır.", "Kaynakları doğru kullanmıştır."], "Hazırlık yok.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K16 hazırlıksızlık"))
S.append(t("Z", ["sonuç"], "\"'Kitap okumanın önemi' konulu bir konuşmanın sonuç bölümü yazılacaktır.\"\n\n<b>Bu bölüm için en uygun cümle hangisidir?</b>",
  ["\"Kısacası kitaplar dünyamızı genişletir; her gün birkaç sayfa okumak bile bizi geleceğe hazırlar.\"", "\"Bugün size kitap okumanın önemini anlatacağım.\"", "\"Örneğin bir araştırmaya göre okuyan çocukların kelime dağarcığı daha geniştir.\"", "\"İlk olarak kitapların tarihine bakalım.\""], "Özet + çağrı.",
  {"B": "Giriş.", "C": "Gelişme.", "D": "Gelişme."}, "K17 sonuç cümlesi"))
S.append(t("O", ["kaynak"], "<b>Hazırlıklı konuşma için bilgi toplayan bir öğrencinin aşağıdaki kaynaklardan hangisini öncelikle tercih etmesi gerekir?</b>",
  ["Uzmanların yazdığı güvenilir kitap ve resmî kurum siteleri", "Kimliği belirsiz sosyal medya hesapları", "Arkadaşından duyduğu söylentiler", "Reklam broşürleri"], "Güvenilir.",
  {"B": "Güvenilmez.", "C": "Güvenilmez.", "D": "Taraflı."}, "K18 kaynak seçimi"))
S.append(t("K", ["amaç"], "<b>Hazırlıklı konuşmadan önce prova yapmanın en önemli yararı hangisidir?</b>",
  ["Akıcılığı artırıp süre ve heyecanı kontrol etmeyi sağlaması", "Konuşmayı gereksiz kılması", "Kaynak taramayı gereksiz kılması", "Dinleyici sayısını artırması"], "Prova.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K19 prova yararı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi hazırlıklı konuşma sürecini en eksiksiz yürütmüştür?</b>",
  ["Nehir, konusunu ve amacını belirledi; güvenilir kaynaklardan not aldı; konuşmasını giriş, gelişme ve sonuç olarak planladı; not kartları hazırlayıp süre tutarak prova yaptı ve sunumunda görsel destek kullandı.", "Umut, konusunu sunumdan bir saat önce seçti ve doğrudan konuştu.", "Ece, internetten bulduğu bir metni olduğu gibi kâğıttan okudu.", "Kaan, uzun bir metin ezberledi ancak hiç prova yapmadı."], "Tam süreç.",
  {"B": "Eksik.", "C": "Okuma.", "D": "Prova yok."}, "K20 eksiksiz süreç"))
O = []
O.append(om("K", "V04", [("a", "Dört not kartına 'Geri dönüşüm' konulu konuşma için bölüm başlıkları yazıp numaralandırınız.", "Giriş, iki gelişme, sonuç", 8), ("b", "Not kartlarının konuşmaya katkısını yazınız.", "Plan, hatırlatma", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V05", [("a", "Slayttaki simgelere göre sunumun konusunu yazınız.", "Kâğıdın üretimi/ağaçtan kitaba", 4), ("b", "Sağdaki üç madde bandına birer madde yazınız.", "Uygun maddeler", 8)], "a ve b doğru: 12 puan.", "a 4; b 8."))
O.append(om("O", "V08", [("a", "Emre'nin konuşmasındaki iki yanlışı yazınız.", "Kâğıttan okuma, göz teması yok", 6), ("b", "Emre'ye iki öneri yazınız.", "Not kartı, dinleyiciye bak", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V15", [("a", "Grafikteki bölümlerin sürelerini ve toplamdaki paylarını yazınız.", "Giriş 1, gelişme 5, sonuç 1 dk", 5), ("b", "Gelişme bölümüne neden en uzun sürenin ayrıldığını açıklayınız.", "Ana düşünce açıklanır", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okulunuzda \"Çevre dostu bir okul için neler yapabiliriz?\" konulu 5 dakikalık hazırlıklı bir konuşma yapacaksınız. Konuşmanızın metnini yazınız. Metninizde dikkat çekici bir giriş, en az iki öneriyi gerekçe ve örnekle açıklayan bir gelişme ve dinleyicileri harekete geçiren bir sonuç bulunsun; konuşmanızda kullanacağınız bir görsel desteği de belirtiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "Giriş (8); iki öneri, gerekçe ve örnek (20); sonuç (8); görsel destek (6); yazım (11).", "Metin yok.",
  puan=53, beklenen="Giriş-gelişme-sonuç düzeninde, görsel destekli hazırlıklı konuşma metni.", cevap_mm=140))
bitir(8, K, MET, H, "T8_2_1", "Hazırlıklı konuşma", S, O, kok)
