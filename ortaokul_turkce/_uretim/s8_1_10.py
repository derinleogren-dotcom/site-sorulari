"""8 · T.8.1.10 · Dinledikleriyle ilgili görüş bildirme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.10"; MET = "Dinledikleriyle/izledikleriyle ilgili görüşlerini bildirir."; H = "1. Tema · görüş bildirme"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Dinlediği/izlediği metinle ilgili görüş bildiren kişi; görüşünü açıkça ortaya koyar, gerekçe ve örnekle destekler, söz sırasına uyar ve farklı görüşlere saygı gösterir."
q, t = yapici(K, ILKE, "görüş bildirme", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["forum"], "V01", "", "<b>Öğrencilerin yanlarındaki yeşil ve kırmızı kartlar ne işe yaramaktadır?</b>",
  ["Konuşmacının görüşüne katılıp katılmadıklarını göstermeye", "Söz sırası almaya", "Ders saatini göstermeye", "Grup kurmaya"], "Tik/çarpı.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K1 görüş kartları"))
S.append(q("O", ["iki panel"], "V02", "", "<b>Ali ve Elif'in aynı haberi izledikten sonraki tutumları için hangisi söylenebilir?</b>",
  ["Aynı habere farklı görüşlerle yaklaşmışlardır.", "İkisi de habere katılmıştır.", "İkisi de haberi izlememiştir.", "Elif habere katılmış, Ali katılmamıştır."], "Tik/çarpı.",
  {"B": "Elif çarpı.", "C": "İzledi.", "D": "Ters."}, "K2 farklı görüş"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Grafiğe göre konuşmaya tamamen ya da kısmen katılan öğrencilerin oranı toplam yüzde kaçtır?</b>",
  ["85", "55", "30", "15"], "55+30.",
  {"B": "Yalnız tam.", "C": "Yalnız kısmen.", "D": "Katılmayan."}, "K3 sütun toplam", tur="grafikli"))
S.append(q("O", ["panel"], "V04", "Panelin konusu: \"Gençlerde sağlıklı yaşam\"\n\n", "<b>Paneli izleyen bir öğrencinin görüşünü en uygun biçimde bildirdiği cümle hangisidir?</b>",
  ["\"Konuşmacılardan birinin düzenli uykuyla ilgili söylediklerine katılıyorum; çünkü uykusuz geçen günlerde derse odaklanamıyorum.\"", "\"Panel uzundu.\"", "\"Konuşmacılar mikrofon kullandı.\"", "\"Ben zaten her şeyi biliyordum.\""], "Gerekçeli görüş.",
  {"B": "Yüzeysel.", "C": "Gözlem.", "D": "Gerekçesiz."}, "K4 panel görüşü"))
S.append(q("K", ["kart"], "V05", "", "<b>Sarı karttaki yatay çizgi hangi görüşü temsil eder?</b>",
  ["Kısmen katılıyorum / kararsızım", "Tamamen katılıyorum", "Hiç katılmıyorum", "Söz istiyorum"], "Orta.",
  {"B": "Yeşil.", "C": "Kırmızı.", "D": "Değil."}, "K5 sarı kart"))
S.append(q("Z", ["yorum"], "V06", "", "<b>Video altındaki yorumlarda görüş bildirilirken uyulması gereken en önemli kural hangisidir?</b>",
  ["Görüşü saygılı bir dille ve gerekçesiyle yazmak", "Yalnızca tik ya da çarpı koymak", "Başkalarının yorumlarıyla alay etmek", "Videoyu izlemeden yorum yapmak"], "Saygı + gerekçe.",
  {"B": "Eksik.", "C": "Saygısız.", "D": "Dayanaksız."}, "K6 yorum kuralı"))
S.append(q("O", ["pasta"], "V07", "", "<b>Grafiğe göre görüşünü gerekçeyle destekleyen öğrencilerin oranı toplam yüzde kaçtır?</b>",
  ["75", "35", "40", "25"], "35+40.",
  {"B": "Yalnız örnekli.", "C": "Yalnız gerekçe.", "D": "Gerekçesiz."}, "K7 pasta toplam", tur="grafikli"))
S.append(q("K", ["zincir"], "V08", "", "<b>Görseldeki zincir görüş bildirmenin hangi aşamalarını göstermektedir?</b>",
  ["Görüşü söyleme, düşünceyi açıklama ve bir kaynakla destekleme", "Yalnızca kitap okuma", "Konuşmayı yarıda kesme", "Görüş bildirmeden dinleme"], "Balon-ampul-kitap.",
  {"B": "Eksik.", "C": "Ters.", "D": "Ters."}, "K8 görüş zinciri"))
S.append(q("Z", ["terazi"], "V10", "", "<b>Terazi görseli görüş bildirmeden önce yapılması gereken hangi işlemi anlatır?</b>",
  ["Konunun olumlu ve olumsuz yönlerini tartıp karar vermeyi", "Yalnızca olumsuz yönleri görmeyi", "Herkesin görüşünü aynen benimsemeyi", "Kararı rastgele vermeyi"], "Artı-eksi.",
  {"B": "Eksik.", "C": "Değil.", "D": "Değil."}, "K9 artı-eksi tartma"))
S.append(q("O", ["gruplu sütun"], "V11", "", "<b>Grafiğe göre katılmayanların katılanlardan fazla olduğu sınıf hangisidir?</b>",
  ["8. sınıf", "5. sınıf", "6. sınıf", "7. sınıf"], "45/55.",
  {"B": "80/20.", "C": "70/30.", "D": "60/40."}, "K10 gruplu karşılaştırma", tur="grafikli"))
S.append(q("K", ["kural"], "V12", "", "<b>İkinci paneldeki kırmızı çarpı Emre'nin hangi davranışının yanlış olduğunu gösterir?</b>",
  ["Konuşan arkadaşının sözünü kesmesi", "Görüş bildirmek istemesi", "Ali'yi dinlemesi", "Sırasını beklemesi"], "Söz kesme.",
  {"B": "Hak.", "C": "Doğru.", "D": "Yapmadı."}, "K11 söz kesme"))
S.append(q("Z", ["çizgi"], "V13", "", "<b>Grafiğe göre söz alan öğrenci sayısındaki değişim için en doğru yorum hangisidir?</b>",
  ["Haftalar ilerledikçe görüş bildiren öğrenci sayısı sürekli artmıştır.", "Söz alan öğrenci sayısı her hafta aynı kalmıştır.", "3. haftadan sonra azalma olmuştur.", "En çok söz 1. haftada alınmıştır."], "3→12.",
  {"B": "Değişti.", "C": "Arttı.", "D": "En az."}, "K12 çizgi yorumu", tur="grafikli"))
S.append(q("O", ["söyleşi"], "V14", "", "<b>Can'ın söyleşi sonrasında görüşünü bildirirken yapması gereken en uygun davranış hangisidir?</b>",
  ["Kısa ve açık konuşup görüşünü söyleşiden bir örnekle desteklemek", "Mikrofonu uzun süre bırakmamak", "Konuşmacıyı eleştirmek için sesini yükseltmek", "Söyleşiyle ilgisiz bir konuya geçmek"], "Kısa, örnekli.",
  {"B": "Ters.", "C": "Saygısız.", "D": "İlgisiz."}, "K13 söyleşide görüş"))
S.append(t("K", ["tanım"], "<b>Aşağıdaki cümlelerin hangisinde dinlenen metinle ilgili bir görüş bildirilmiştir?</b>",
  ["\"Bence belgeselde verilen örnekler konuyu çok iyi açıklıyordu.\"", "\"Belgesel saat 20.00'de başladı.\"", "\"Belgeselde üç bilim insanı konuştu.\"", "\"Belgesel 45 dakika sürdü.\""], "Bence.",
  {"B": "Bilgi.", "C": "Bilgi.", "D": "Bilgi."}, "K14 görüş cümlesi"))
S.append(t("O", ["hatalı"], "\"Bir haberle ilgili görüşü sorulan Arda, 'Bu haber saçma, bunu söyleyen de saçma biridir.' dedi.\"\n\n<b>Arda'nın görüş bildirme biçimindeki yanlış hangisidir?</b>",
  ["Gerekçe göstermeden kişiyi aşağılaması", "Görüş bildirmesi", "Haberi izlemiş olması", "Kısa konuşması"], "Saygısız + gerekçesiz.",
  {"B": "Hak.", "C": "Değil.", "D": "Değil."}, "K15 saygısız görüş"))
S.append(t("Z", ["öncüllü"], "\"Dinlediği bir konuşmayla ilgili görüş bildiren Selin: (I) 'Konuşmacının ekran süresinin sınırlanması önerisine katılıyorum.' dedi. (II) Görüşünü kendi gözlemlediği bir örnekle destekledi. (III) Kendisine katılmayan arkadaşına 'Sen bir şey bilmiyorsun.' dedi.\"\n\n<b>Selin'in hangi davranışları görüş bildirme kurallarına uygundur?</b>",
  ["I ve II", "Yalnız III", "II ve III", "I, II ve III"], "III saygısız.",
  {"B": "Hatalı.", "C": "III.", "D": "III."}, "K16 öncüllü kurallar"))
S.append(t("O", ["katılmama"], "<b>Dinlediği bir görüşe katılmayan öğrencinin kullanabileceği en uygun ifade hangisidir?</b>",
  ["\"Bu görüşe saygı duyuyorum ama katılmıyorum; çünkü verilen örnek her durumu kapsamıyor.\"", "\"Bu çok yanlış, hiç dinlemedim bile.\"", "\"Siz anlamazsınız.\"", "\"Ne söylerseniz söyleyin, haklı olan benim.\""], "Saygılı + gerekçe.",
  {"B": "Dinlemedi.", "C": "Saygısız.", "D": "Gerekçesiz."}, "K17 saygılı katılmama"))
S.append(t("K", ["amaç"], "<b>Dinlediğiyle ilgili görüş bildirmenin dinleyiciye katkısı hangisidir?</b>",
  ["Konuyu eleştirel biçimde düşünmesini ve kendi bakış açısını geliştirmesini sağlaması", "Konuşmacıyı susturmasını sağlaması", "Dinlemeyi gereksiz kılması", "Herkesle aynı düşünmesini sağlaması"], "Katkı.",
  {"B": "Ters.", "C": "Ters.", "D": "Ters."}, "K18 görüş bildirmenin katkısı"))
S.append(t("Z", ["uzun şıklı"], "<b>Aşağıdaki öğrencilerden hangisi izlediği bir film hakkındaki görüşünü en etkili biçimde bildirmiştir?</b>",
  ["Deniz, filmin dostluk temasını çok başarılı bulduğunu söyledi; bu görüşünü iki kahramanın zor günlerde birbirine destek olduğu sahneyle örnekledi ve sonun biraz aceleye getirildiğini de ekledi.", "Kerem, 'Film güzeldi.' deyip sustu.", "Ece, filmi hiç izlemediği hâlde arkadaşlarının söylediklerini tekrar etti.", "Umut, filmi beğenmeyen arkadaşlarıyla alay etti."], "Görüş + örnek + denge.",
  {"B": "Gerekçesiz.", "C": "Dayanaksız.", "D": "Saygısız."}, "K19 etkili görüş"))
S.append(t("O", ["dönüşüm"], "\"Bence okulda telefon yasağı olmalı.\"\n\n<b>Bu görüşü gerekçeyle desteklemek için eklenebilecek en uygun cümle hangisidir?</b>",
  ["\"Çünkü derste telefonla ilgilenen öğrenciler konuyu kaçırıyor.\"", "\"Telefonlar pahalıdır.\"", "\"Benim telefonum yeni.\"", "\"Telefon icat edileli çok oldu.\""], "Gerekçe.",
  {"B": "İlgisiz.", "C": "Kişisel.", "D": "İlgisiz."}, "K20 gerekçe ekleme"))
O = []
O.append(om("K", "V05", [("a", "Üç kartın altındaki kutulara birer görüş ifadesi yazınız.", "Katılıyorum; kısmen; katılmıyorum", 6), ("b", "Bir konuşma hakkında hangi kartı neden kaldıracağınızı yazınız.", "Gerekçeli seçim", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V08", [("a", "Zincirdeki üç kutuyu 'Ekran süresi sınırlanmalı.' görüşü için doldurunuz.", "Görüş; açıklama; kaynak", 8), ("b", "Kaynak göstermenin görüşe katkısını yazınız.", "İnandırıcılık", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V09", [("a", "Emre'nin televizyondaki haber hakkında görüş bildirirken kullanabileceği iki kalıp ifade yazınız.", "Bence, bana göre, katılıyorum çünkü", 6), ("b", "Ailesinden farklı düşünürse nasıl davranması gerektiğini yazınız.", "Saygılı, gerekçeli", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V11", [("a", "Sınıflara göre katılanların oranındaki değişimi yazınız.", "80-70-60-45, azalıyor", 5), ("b", "Bu değişimin olası nedenine ilişkin görüşünüzü gerekçesiyle yazınız.", "Gerekçeli görüş", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okulunuzda \"Ödevler tamamen kaldırılmalı mı?\" konulu bir konuşma dinlediğinizi düşününüz. Bu konuşmayla ilgili görüşünüzü bildiren bir yazı yazınız. Yazınızda görüşünüzü açıkça belirtiniz, en az iki gerekçe ve bir örnek kullanınız, karşı görüşe saygılı bir cevap veriniz ve görüşünüzü bir sonuç cümlesiyle bağlayınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Açık görüş (8); iki gerekçe (14); örnek (10); karşı görüşe saygılı cevap (10); sonuç ve yazım (11).", "Metin yok.",
  puan=53, beklenen="Gerekçe ve örnekle desteklenmiş, karşı görüşe saygılı görüş yazısı.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_10", "Görüş bildirme", S, O, kok)
