"""8 · T.8.4.8 · Mizahi ögeler."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.8"; MET = "Yazılarında mizahi ögeler kullanır."; H = "Yazma · mizahi ögeler"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Mizah, olay ve durumların gülünç yönlerini göstererek okuru güldürür ve düşündürür. Başlıca mizah yolları: abartı (bir özelliği olduğundan çok büyük ya da küçük gösterme), tezat (karşıtlıkları yan yana getirme), beklenmedik son (okurun beklentisini ters çeviren sonuç), kelime oyunu (çok anlamlılık, sesteşlik) ve taklit. Mizah, kimseyi incitmeden ve konuya uygun kullanılmalıdır."
q, t = yapici(K, ILKE, "mizahi ögeler", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["beş dakika"], "V01", "", "<b>Karikatürdeki mizah hangi karşıtlıktan doğmaktadır?</b>",
  ["\"Beş dakika\" sözü ile saatlerce süren tablet kullanımı arasındaki çelişkiden", "Emre'nin farklı yerlerde oturmasından", "Pencerede güneşin doğmasından", "Emre'nin tableti kapatmasından"], "8→12.",
  {"B": "Aynı yer.", "C": "Gece.", "D": "Kapatmıyor."}, "K1 söz-eylem çelişkisi"))
S.append(q("O", ["poşetler"], "V02", "", "<b>Görselde mizah yaratmak için kullanılan yol hangisidir?</b>",
  ["Babanın taşıdığı poşetlerin abartılı biçimde çok gösterilmesi", "Can'ın gizlice ekmek yemesi", "Babanın market çalışanını taklit etmesi", "Can'ın kelime oyunu yapması"], "Abartı.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K2 abartı tanıma"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre aşağıdakilerden hangisi <u>söylenemez</u>?</b>",
  ["Kelime oyunu, tezattan daha sık kullanılmıştır.", "En sık kullanılan mizah yolu abartıdır.", "Taklit/benzetme en az kullanılan yoldur.", "Beklenmedik son, kelime oyununun yaklaşık iki katı kullanılmıştır."], "8<10.",
  {"B": "22.", "C": "5.", "D": "15≈16."}, "K3 grafik olumsuz", tur="grafikli"))
S.append(q("K", ["buzdolabı"], "V04", "", "<b>Karelerdeki öyküde güldürü en çok hangi unsurla sağlanmıştır?</b>",
  ["Ali'nin beklediği kekin yerine gülen yüzlü bir not bulması", "Ali'nin buzdolabına yaklaşması", "Buzdolabının ışığının yanması", "Mutfağın düzenli olması"], "Beklenmedik son.",
  {"B": "Hazırlık.", "C": "Ayrıntı.", "D": "Yok."}, "K4 beklenmedik son"))
S.append(q("O", ["pasta"], "V05", "", "<b>Grafiğe göre hangisi doğrudur?</b>",
  ["Fıkra ve mizahi öykü birlikte yazıların yarısından fazlasını oluşturur.", "En az gönderilen tür karikatürdür.", "Mizahi şiir, karikatürden fazla gönderilmiştir.", "Mizahi öykü en çok gönderilen türdür."], "%65.",
  {"B": "%15 şiir.", "C": "15<20.", "D": "Fıkra."}, "K5 pasta", tur="grafikli"))
S.append(q("Z", ["şemsiye"], "V06", "", "<b>Görseli anlatan mizahi bir metinde hangi mizah yolu öne çıkar?</b>",
  ["Sırılsıklam dede ile kuru Defne'nin tezadı", "Defne'nin söylediği bir kelime oyunu", "Dedenin boyunun abartılması", "Yağmurun hiç yağmaması"], "Tezat.",
  {"B": "Yok.", "C": "Yok.", "D": "Ters."}, "K6 tezat"))
S.append(q("K", ["kartlar"], "V07", "", "<b>Kartlardaki örneklerden hangisi \"Elma o kadar büyüktü ki bahçede gölgesinde piknik yaptık.\" cümlesindeki mizah yoluyla eşleşir?</b>",
  ["1. kart", "2. kart", "3. kart", "4. kart"], "Abartı.",
  {"B": "Tezat.", "C": "Sürpriz.", "D": "Kelime."}, "K7 kart eşleme"))
S.append(q("O", ["çizgi"], "V08", "", "<b>Grafiğe göre derginin okunma sayısı hangi sayıda bir önceki sayıya göre azalmıştır?</b>",
  ["4. sayı", "2. sayı", "3. sayı", "5. sayı"], "200→190.",
  {"B": "Artış.", "C": "Artış.", "D": "Artış."}, "K8 çizgi düşüş", tur="grafikli"))
S.append(q("Z", ["okuma"], "V09", "", "<b>Görseldeki okuma etkinliğine bakılarak Zeynep'in öyküsü için hangisi söylenebilir?</b>",
  ["Mizahi ögeler dinleyicileri güldürerek etkili olmuştur.", "Öykü dinleyicileri hüzünlendirmiştir.", "Kimse öyküyü dinlememiştir.", "Öğretmen okumayı yarıda kesmiştir."], "Gülen yüzler.",
  {"B": "Ters.", "C": "Ters.", "D": "Kanıt yok."}, "K9 etki"))
S.append(q("K", ["tablo"], "V10", "\"Komşumuz o kadar yavaş konuşuyordu ki cümlesini bitirdiğinde mevsim değişmişti.\"", "<b>Bu cümle tablodaki hangi simgenin sütununa yazılmalıdır?</b>",
  ["Büyüyen ok", "Siyah-beyaz yarım daire", "Hediye kutusu", "İki anlamlı ok"], "Abartı.",
  {"B": "Tezat.", "C": "Sürpriz.", "D": "Kelime."}, "K10 tabloya yerleştirme"))
S.append(q("O", ["çanta"], "V11", "", "<b>Karikatürün okura iletmek istediği eleştiri hangisidir?</b>",
  ["Öğrencilerin çantalarının gereğinden ağır olduğu", "Elif'in ders çalışmadığı", "Kitapların renkli olması gerektiği", "Okulların çok uzak olduğu"], "Abartıyla eleştiri.",
  {"B": "Kanıt yok.", "C": "Değil.", "D": "Değil."}, "K11 mizahla eleştiri"))
S.append(q("Z", ["gruplu"], "V12", "", "<b>Grafikten çıkarılabilecek en uygun yargı hangisidir?</b>",
  ["Mizahi anlatım, öykünün hem beğenilmesini hem de hatırlanmasını artırmıştır.", "Ciddi biçim daha çok hatırlanmıştır.", "İki biçim eşit beğenilmiştir.", "Mizahi biçim beğenilmiş ama unutulmuştur."], "85/75>55/50.",
  {"B": "50<75.", "C": "Değil.", "D": "75."}, "K12 gruplu yargı", tur="grafikli"))
S.append(q("K", ["piknik"], "V13", "", "<b>Görseldeki durumu anlatan mizahi bir öyküye en uygun başlık hangisidir?</b>",
  ["Davetsiz Misafir", "Piknikte Beslenme Kuralları", "Kedilerin Yaşam Alanları", "Güneşli Bir Gün"], "Kedi.",
  {"B": "Bilgi.", "C": "Bilgi.", "D": "Genel."}, "K13 mizahi başlık"))
S.append(t("O", ["kelime oyunu"], "<b>Hangisinde kelime oyunuyla mizah yapılmıştır?</b>",
  ["Öğretmen \"Yüz yüze görüşelim.\" deyince Ali yüzünü yıkamaya koştu.", "Çantası o kadar ağırdı ki kapıdan sığmadı.", "Uzun boylu Hasan, kısa boylu kardeşiyle yürüyordu.", "Kapıyı açtı, karşısında ayı duruyordu; meğer kostümlü kardeşiymiş."], "Yüz çok anlamlı.",
  {"B": "Abartı.", "C": "Tezat.", "D": "Sürpriz."}, "K14 kelime oyunu"))
S.append(t("Z", ["öncüllü"], "\"I. Okuru güldürüp düşündürmek\nII. Kişileri aşağılamak\nIII. Anlatımı canlı ve akılda kalıcı kılmak\"\n\n<b>Mizahi ögelerin yazıya katkıları bunlardan hangileridir?</b>",
  ["I ve III", "Yalnız I", "I ve II", "II ve III"], "II olumsuz.",
  {"B": "III de.", "C": "II.", "D": "II."}, "K15 öncüllü katkı"))
S.append(t("K", ["olumsuz"], "<b>Mizahi yazı yazarken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Bir kişinin fiziksel özelliğiyle alay ederek onu incitmek", "Abartıdan yararlanmak", "Beklenmedik bir sonla okuru şaşırtmak", "Günlük olaylardaki gülünç yönleri göstermek"], "İncitme.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["sonu tamamla"], "\"Nasreddin Hoca'ya komşusu, 'Hocam, eşeğini ödünç verir misin?' demiş. Hoca 'Eşek evde yok.' derken ahırdan eşek anırmış. Komşu 'Ama eşek anırıyor!' deyince Hoca ............\"\n\n<b>Fıkranın mizahi sonunu sağlayan ifade hangisidir?</b>",
  ["\"Sen benim sözüme mi inanırsın, eşeğin sözüne mi?\" demiş.", "\"Haklısın, al götür.\" demiş.", "eşeği satmış.", "\"Eşek hastadır.\" demiş."], "Beklenmedik söz.",
  {"B": "Sıradan.", "C": "Kopuk.", "D": "Sıradan."}, "K17 fıkra sonu"))
S.append(t("Z", ["dönüştürme"], "\"Sabah geç uyandım ve okula geç kaldım.\"\n\n<b>Bu cümlenin abartı kullanılarak mizahi hâle getirilmiş biçimi hangisidir?</b>",
  ["O kadar geç uyandım ki okula vardığımda karne dağıtılıyordu.", "Sabah biraz geç uyandığım için okula geç kaldım.", "Geç uyanmak sağlığa zararlıdır.", "Okula her gün erken giderim."], "Abartı.",
  {"B": "Yalın.", "C": "Bilgi.", "D": "Ters."}, "K18 abartıya dönüştürme"))
S.append(t("K", ["tür"], "<b>Mizahi ögelerin en yoğun kullanıldığı metin türü hangisidir?</b>",
  ["Fıkra", "Ansiklopedi maddesi", "Dilekçe", "Kullanım kılavuzu"], "Fıkra.",
  {"B": "Bilgi.", "C": "Resmî.", "D": "Talimat."}, "K19 mizahi tür"))
S.append(t("O", ["uzun şıklı"], "<b>Yazısında mizahi ögeler kullanmak isteyen öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Günlük hayattan bir olay seçer; abartı, tezat, kelime oyunu ya da beklenmedik son gibi yollardan konuya uygun olanı belirler; kimseyi incitmeden güldürürken düşündürmeyi amaçlar ve mizahi ögeyi metnin akışına doğal biçimde yerleştirir.", "Her cümleye şaka ekler.", "Arkadaşlarının kusurlarıyla alay eder.", "Konuyla ilgisiz fıkraları art arda sıralar."], "Süreç.",
  {"B": "Aşırı.", "C": "İncitici.", "D": "Kopuk."}, "K20 mizah yazma süreci"))
O = []
O.append(om("K", "V14", [("a", "Plandaki dört kutuya uygun bir mizahi öykünün olaylarını birer cümleyle yazınız.", "Uygun", 8), ("b", "Öykünüzde kullandığınız mizah yolunu belirtiniz.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Dergi adı bandına mizahi bir ad yazınız.", "Uygun", 3), ("b", "Kapaktaki karikatürü abartı kullanarak üç cümleyle anlatınız.", "Uygun", 9)], "a ve b doğru: 12 puan.", "a 3; b 9."))
O.append(om("O", "V13", [("a", "Görseldeki durumu beklenmedik bir sonla biten kısa bir mizahi öyküye dönüştürünüz.", "Uygun", 9), ("b", "Öykünüze başlık veriniz.", "Uygun", 3)], "a ve b doğru: 12 puan.", "a 9; b 3."))
O.append(om("Z", "V03", [("a", "En sık ve en az kullanılan mizah yollarını sayılarıyla yazınız.", "Abartı 22, taklit 5", 5), ("b", "Tezattan yararlanan bir mizahi cümle yazınız.", "Uygun", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "\"Okulda tuhaf bir gün\" başlıklı mizahi bir öykü yazınız. Öykünüzde en az iki farklı mizah yolu (abartı, tezat, kelime oyunu, beklenmedik son) kullanınız; kimseyi incitmeyen bir dil seçiniz.",
  [], "Ölçütlerin tamamı: 53 puan.", "İki mizah yolu (18); kurgu (12); incitmeyen dil (8); yazım ve akıcılık (15).", "Metin yok.",
  puan=53, beklenen="İki mizah yolu içeren mizahi öykü.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_8", "Mizahi ögeler", S, O, kok)
