from s7_1_1_ortak import *
G = {}; S = []; T = "T06"

G[f"{T}_01"] = vv("V05", isaret=N(4), bant={0: "Can", 1: "Defne", 2: "Emre", 3: "Zeynep"})
S.append(Q("Görselde dört öğrencinin, bir arkadaşlarıyla konuşurken takındığı duruşlar verilmiştir.\n\nHangi iki öğrencinin duruşu, konuşan arkadaşını dinlemediği izlenimini verir?",
           ["Defne ve Zeynep", "Can ve Emre", "Can ve Defne", "Emre ve Zeynep"], "A", "kolay", "Tip2b", "görselli + yargı", "resim", f"gorseller/{T}_01.svg", "d",
           "Sırt dönmek ve başka yere bakmak ilgisizlik gösterir.", "Defne arkadaşına sırtını dönmüş, Zeynep ise başını kaldırıp başka bir yere bakmaktadır. Bu duruşlar dinlemediği izlenimini verir. Cevap A.",
           {"B": "Can ve Emre yüzünü karşıya dönmüştür.", "C": "Can karşısındakine dönük ve sakin durmaktadır.", "D": "Emre yüzünü karşıya dönmüştür; başka yere bakan yalnızca Zeynep'tir."}, cizim=cz("kartlar", "Beden dili (V05)")))

G[f"{T}_02"] = v07("Ne dedin? Duyamadım!")
S.append(Q("Görselde Ali ile Can, yanlarından geçen bir kamyonun yanında konuşmaya çalışmaktadır.\n\nAli ile Can'ın iletişimini kolaylaştırmak için yapabilecekleri en uygun davranış aşağıdakilerden hangisidir?",
           ["Daha sessiz bir yere geçip konuşmaya devam etmek", "Daha hızlı konuşarak konuşmayı bir an önce bitirmek", "Birbirine sırtını dönüp konuşmak", "Konuşmayı yarıda bırakıp birbirine küsmek"], "A", "kolay", "Tip3b", "görselli + çözüm", "resim", f"gorseller/{T}_02.svg", "d",
           "Fiziksel engel ortadan kaldırılarak iletişim kolaylaştırılır.", "İletişimi engelleyen şey kamyonun gürültüsüdür. Daha sessiz bir yere geçmek bu engeli ortadan kaldırır. Cevap A.",
           {"B": "Hızlı konuşmak anlaşılmayı daha da zorlaştırır.", "C": "Sırt dönmek iletişimi bozar.", "D": "Küsmek sorunu çözmez."}, cizim=cz("sahne", "Gürültülü sokak (V07)")))

G[f"{T}_03"] = v10({0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görseldeki simgeler, bir anlaşmazlığı çözmenin adımlarını sırasıyla göstermektedir.\n\nAmpul simgesiyle gösterilen 3. adım aşağıdakilerden hangisidir?",
           ["Birlikte çözüm önerileri geliştirmek", "Biraz bekleyip sakinleşmek", "Birbirini dinleyip duygularını anlatmak", "Ortak bir çözümde uzlaşmak"], "A", "orta", "Tip2a", "görselli + simge yorumlama", "şema", f"gorseller/{T}_03.svg", "d",
           "Ampul simgesi genellikle fikir ve çözümü temsil eder.", "Kum saati sakinleşmeyi, konuşma balonu dinleyip anlatmayı, ampul çözüm önerisi geliştirmeyi, onay işareti uzlaşmayı gösterir. Cevap A.",
           {"B": "Sakinleşmek kum saatiyle gösterilen 1. adımdır.", "C": "Dinleyip anlatmak konuşma balonuyla gösterilen 2. adımdır.", "D": "Uzlaşmak onay işaretiyle gösterilen 4. adımdır."}, cizim=cz("akış", "Anlaşmazlık çözme (V10)")))

G[f"{T}_04"] = v12("Hafta sonu nereye gidelim?", "Herkes bir öneri söylesin, sonra birlikte seçelim.")
S.append(Q("Görselde bir ailenin akşam yemeğindeki konuşmasının bir bölümü verilmiştir.\n\nElif'in önerisi aşağıdakilerden hangisine örnektir?",
           ["Aile içinde kararların herkesin görüşü alınarak ortak verilmesine", "Kararların yalnızca en küçük aile bireyi tarafından verilmesine", "Aile bireylerinin birbirinin görüşlerine önem vermemesine", "Hafta sonu planının hiç yapılmamasına"], "A", "orta", "Tip2c", "görselli + çıkarım", "konuşma", f"gorseller/{T}_04.svg", "d",
           "Ortak kararlar aile içi iletişimi güçlendirir.", "Elif herkesin öneri sunmasını ve kararın birlikte verilmesini istemektedir. Bu, ortak karar almaya örnektir. Cevap A.",
           {"B": "Elif kararı tek başına vermek istememektedir.", "C": "Elif herkesin görüşünü almayı önermektedir.", "D": "Elif plan yapılmasını desteklemektedir."}, cizim=cz("sahne + balonlar", "Aile sofrası (V12)")))

G[f"{T}_05"] = tablo_svg(["Durum", "Uygun iletişim yolu"], [["Uzaktaki dedeye bayram tebriki göndermek", "Kartpostal ya da mektup"], ["Ülke gündemindeki haberleri öğrenmek", "Gazete ya da televizyon haberleri"], ["Evin yakınında görülen bir yangını bildirmek", "?"]], genis=[470, 400], ust="Durumlar ve iletişim yolları")
S.append(Q("Tabloda bazı durumlar ve bu durumlarda kullanılabilecek iletişim yolları verilmiştir. Bir yer soru işaretiyle gösterilmiştir.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Telefonla 112 Acil Çağrı Merkezini aramak", "Bir mektup yazıp postaya vermek", "Ertesi gün gazeteye ilan vermek", "Sosyal medyada bir fotoğraf paylaşmak"], "A", "kolay", "Tip5d", "tablolu + tamamlama", "tablo", f"gorseller/{T}_05.svg", "c",
           "Acil durumlarda en hızlı ve doğrudan iletişim yolu seçilir.", "Yangın acil bir durumdur; yetkililere en hızlı biçimde telefonla 112 aranarak haber verilmelidir. Cevap A.",
           {"B": "Mektup çok geç ulaşır.", "C": "Gazete ilanı acil durum için çok yavaştır.", "D": "Sosyal medya paylaşımı yetkililere doğrudan ulaşmaz."}, cizim=cz("tablo", "Durum ve iletişim yolu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("", "Okulumuzda 12 Aralık'ta kitap fuarı açıldı.", {}), ("", "Fuara 450 öğrenci katıldı.", {}), ("", "Bu fuar, okulumuzda düzenlenen en güzel etkinlikti.", {}), ("", "Fuarda 30 yayınevi yer aldı.", {})], sutun=2, baslik="Okul gazetesindeki bir haber")
S.append(Q("Kartlarda okul gazetesinde yayımlanan bir haberin cümleleri numaralandırılarak verilmiştir.\n\nHangi numaralı cümle, doğruluğu kanıtlanabilecek bir bilgi değil, kişisel bir görüş içermektedir?",
           ["3", "1", "2", "4"], "A", "orta", "Tip4c", "görselli + bilgi-görüş ayırma", "kart", f"gorseller/{T}_06.svg", "ç",
           "Kişisel görüşler kişiden kişiye değişir; kanıtlanamaz.", "\"En güzel etkinlik\" ifadesi kişiden kişiye değişen bir değerlendirmedir; görüş bildirir. Diğer cümleler kontrol edilebilecek bilgilerdir. Cevap A.",
           {"B": "Tarih bilgisi kontrol edilebilir.", "C": "Katılımcı sayısı kontrol edilebilir.", "D": "Yayınevi sayısı kontrol edilebilir."}, cizim=cz("kartlar", "Bilgi ve görüş", "kod (svg)")))

S.append(Q("Bir öğrenci, internetteki bir eğitim videosunun altına yazılan şu yorumları okumuştur:\n\nI. \"Bu video çok faydalı, emeğine sağlık!\"\nII. \"Bu videoyu hazırlayan kişi hiçbir şey bilmiyor, çok saçma!\"\nIII. \"Bilgi için teşekkürler, kaynaklarını da paylaşır mısın?\"\n\nBu yorumlardan hangileri sanal ortamda saygılı iletişim kurallarına aykırıdır?",
           ["Yalnız I", "Yalnız II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + kural", "metin", None, "d",
           "Sanal ortamda da saygılı ve kırıcı olmayan bir dil kullanılır.", "I ve III saygılı yorumlardır. II ise kırıcı ve aşağılayıcı bir dil içerdiği için saygılı iletişim kurallarına aykırıdır. Cevap B.",
           {"A": "I saygılı bir yorumdur.", "C": "I ve III saygılı yorumlardır.", "D": "III saygılı bir yorumdur."}))

S.append(Q("Aşağıdakilerden hangisi iyi bir araştırma sorusunun özelliklerinden biri değildir?",
           ["Cevabının herkes tarafından zaten biliniyor olması", "Merak edilen konuyla ilgili olması", "Açık ve anlaşılır biçimde sorulması", "Cevabının araştırılarak bulunabilir olması"], "A", "orta", "Tip3a", "olumsuz + ölçüt", "metin", None, "b",
           "Araştırma soruları yeni bilgi edinmeye yöneliktir.", "Cevabı zaten bilinen bir soru araştırmayı gerektirmez. İyi bir araştırma sorusu konuyla ilgili, açık ve araştırılabilir olmalıdır. Cevap A.",
           {"B": "Konuyla ilgili olmak iyi bir sorunun özelliğidir.", "C": "Açık olmak iyi bir sorunun özelliğidir.", "D": "Araştırılabilir olmak iyi bir sorunun özelliğidir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Melis", "Grup çalışmasında en iyi fikir her zaman en yüksek sesle konuşanın fikridir.", dict(kiz=True, giysi=PAL[2], sac=1))])
S.append(Q("Görselde Melis'in grup çalışmasıyla ilgili düşüncesi verilmiştir. Melis'in düşüncesi yanlıştır.\n\nMelis'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Bir fikrin değeri ses tonuna değil içeriğine bağlıdır; herkesin görüşü dinlenip değerlendirilmelidir.", "Grup çalışmasında yalnızca grup başkanı konuşmalıdır.", "En iyi fikir en kısa konuşanın fikridir.", "Grup çalışmasında fikir söylemek gereksizdir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Grup çalışmasında fikirler içeriğine göre değerlendirilir.", "Yüksek sesle konuşmak bir fikri daha doğru yapmaz. Herkesin görüşü dinlenmeli ve fikirler içeriğine göre değerlendirilmelidir. Cevap A.",
           {"B": "Grup çalışmasında herkes görüş bildirebilir.", "C": "Konuşma süresi bir fikrin değerini belirlemez.", "D": "Fikir paylaşmak grup çalışmasının temelidir."}, cizim=cz("konuşma balonu", "Melis'in düşüncesi", "kod (svg)")))

S.append(Q("Bir öğretmen, ders sırasında öğrencilerin sorduğu sorulardan konunun anlaşılıp anlaşılmadığını anlamaktadır.\n\nÖğrenciler anlamadıkları konularda öğretmenlerine hiç soru sormasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Öğretmen, konunun anlaşılıp anlaşılmadığını fark etmekte zorlanırdı.", "Öğrencilerin hepsi konuyu tam olarak öğrenirdi.", "Ders daha anlaşılır hâle gelirdi.", "Öğretmen konuyu tekrar anlatmak zorunda kalırdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Sorular öğretmene geri bildirim sağlar.", "Öğretmen öğrencilerin sorularından konunun anlaşılıp anlaşılmadığını anlamaktadır. Soru sorulmasaydı bunu fark etmekte zorlanırdı. Cevap A.",
           {"B": "Soru sormamak öğrenmeyi garanti etmez.", "C": "Sorular olmadan anlaşılmayan noktalar açıklanamaz.", "D": "Öğretmen anlaşılmadığını fark etmeyeceği için tekrar anlatma gereği duymayabilir."}))

S.append(Q("Bir okulun öğrencileri \"Kuşaktan Kuşağa\" projesi kapsamında mahallelerindeki yaşlılarla görüşmeler yapmıştır. Öğrenciler, yaşlıların çocukluk anılarını dinlemiş ve onlara akıllı telefon kullanmayı öğretmiştir. Proje sonunda yaşlılar kendilerini daha az yalnız hissettiklerini, öğrenciler de geçmişi daha iyi anladıklarını söylemiştir.\n\nBu bilgilerden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Farklı kuşaklar arasındaki iletişim, insanların birbirini daha iyi anlamasına ve aralarındaki bağların güçlenmesine katkı sağlayabilir.", "Yaşlıların yalnızlık hissinin azalmasının tek nedeni akıllı telefon öğrenmeleridir; öğrencilerle konuşmanın bunda hiçbir etkisi olmamıştır.", "Öğrencilerin tarih dersindeki notları da yükselmiş olabilir; çünkü yaşlılar onlara tarih kitaplarından bölümler okumuştur.", "Yaşlılar ile gençlerin ilgi alanları çok farklı olduğu için bu iki kuşağın birbiriyle iletişim kurması mümkün değildir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Kuşaklar arası iletişim toplumsal bağları güçlendirir.", "Görüşmeler sayesinde yaşlılar daha az yalnız hissetmiş, öğrenciler geçmişi daha iyi anlamıştır. Bu, kuşaklar arası iletişimin bağları güçlendirdiğini gösterir. Cevap A.",
           {"B": "Telefon öğrenmenin etkisi olabilir; ancak tek neden olduğu söylenemez, görüşmeler de etkilidir.", "C": "Metinde yaşlıların kitap okuduğuna ya da notlara dair bir bilgi yoktur.", "D": "Metindeki proje iki kuşağın iletişim kurabildiğini göstermektedir."}))

S.append(Q("Bir mesajın göndericiden alıcıya ulaşmasını engelleyen ya da zorlaştıran her türlü etkene ne ad verilir?",
           ["İletişim engeli", "Geri bildirim", "Kanal", "Empati"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "d",
           "Gürültü, önyargı ve dikkatsizlik iletişim engellerine örnektir.", "Mesajın alıcıya ulaşmasını engelleyen ya da zorlaştıran etkenlere iletişim engeli denir. Cevap A.",
           {"B": "Geri bildirim alıcının mesaja verdiği tepkidir.", "C": "Kanal mesajın iletildiği yoldur.", "D": "Empati karşısındakini anlamaya çalışmaktır."}))

G[f"{T}_13"] = sutun_grafik("Bir köyde internet kullanan hane sayısı", ["2010", "2015", "2020", "2025"], [15, 40, 75, 90], eksen="Hane sayısı", ymax=100, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir köyde internet kullanan hane sayısının yıllara göre değişimi gösterilmiştir.\n\n2010 yılından 2025 yılına kadar internet kullanan hane sayısı kaç artmıştır?",
           ["75", "90", "50", "35"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Artış miktarı, son değerden ilk değerin çıkarılmasıyla bulunur.", "2025'te 90, 2010'da 15 hane vardır; 90 − 15 = 75. Cevap A.",
           {"B": "2025 yılındaki hane sayısıdır.", "C": "2015'ten 2025'e olan artıştır.", "D": "2015'ten 2020'ye olan artıştır."}, cizim=cz("sütun grafik", "İnternet kullanımı", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Bilginin doğru olduğundan emin olmak"), ("2", "Başkalarına etkisini düşünmek"), ("3", "?"), ("4", "Paylaşmak")], yon='yatay')
S.append(Q("Görseldeki akışta sanal ortamda bir paylaşım yapmadan önce izlenmesi gereken adımlar gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kişisel bilgi içermediğini kontrol etmek", "Paylaşımı olabildiğince çok kişiye zorla göndermek", "Paylaşımın kaynağını silmek", "Başkalarının fotoğraflarını izinsiz eklemek"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "ç",
           "Sanal ortamda kişisel bilgiler korunmalıdır.", "Paylaşım yapmadan önce bilginin doğruluğu, başkalarına etkisi ve kişisel bilgi içerip içermediği kontrol edilir. Cevap A.",
           {"B": "Zorla göndermek başkalarını rahatsız eder.", "C": "Kaynağı silmek bilginin doğrulanmasını zorlaştırır.", "D": "İzinsiz fotoğraf eklemek başkalarının haklarını çiğner."}, cizim=cz("akış", "Paylaşım öncesi", "kod (svg)")))

anahtar_s(S, 3506, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 06", OC, S, G)
