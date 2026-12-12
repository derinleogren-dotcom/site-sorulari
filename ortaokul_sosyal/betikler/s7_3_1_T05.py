from s7_3_1_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = v02()
S.append(Q("İstanbul kuşatması sırasında Bizans, Haliç'in girişini büyük bir zincirle kapatmıştı. Görselde Osmanlı gemilerinin kütükler ve kızaklar üzerinde karadan yürütülmesi temsilî olarak gösterilmiştir.\n\nOsmanlıların gemileri karadan yürütmesinin nedeni aşağıdakilerden hangisidir?",
           ["Girişi zincirle kapatılan Haliç'e gemileri sokabilmek", "Gemileri tamir etmek", "Gemileri başka bir şehre satmak", "Gemileri kışın karada saklamak"], "A", "orta", "Tip2c", "görselli + neden", "resim", f"gorseller/{T}_01.svg", "d",
           "Olaylar arasındaki neden-sonuç ilişkisi kaynaklardaki bilgilerden çıkarılır.", "Haliç'in girişi zincirle kapatıldığı için gemiler denizden Haliç'e giremiyordu. Osmanlılar gemileri karadan yürüterek Haliç'e indirmiştir. Cevap A.",
           {"B": "Gemilerin karadan yürütülmesi tamirle ilgili değildir.", "C": "Gemiler kuşatmada kullanılmıştır.", "D": "Olay kuşatma sırasında yaşanmıştır."}, cizim=cz("sahne", "Gemilerin karadan yürütülmesi (V02)")))

G[f"{T}_02"] = v04()
S.append(Q("Görseldeki döngüde kale devleti, tarla toprağı, köylü toprağı işleyip vergi veren halkı, asker ise sipahiyi temsil etmektedir.\n\nBu döngüyü en iyi özetleyen başlık aşağıdakilerden hangisidir?",
           ["Tımar sisteminde devlet, toprak, köylü ve asker ilişkisi", "Osmanlı'da deniz ticareti", "Loncalarda meslek eğitimi", "İstanbul'un fethi için yapılan hazırlıklar"], "A", "kolay", "Tip3g", "görselli + özetleme", "şema", f"gorseller/{T}_02.svg", "c",
           "Başlık, kaynağın ana konusunu yansıtmalıdır.", "Döngü devlet, toprak, köylü ve asker arasındaki ilişkiyi, yani tımar sistemini anlatmaktadır. Cevap A.",
           {"B": "Döngüde deniz ve gemi yoktur.", "C": "Döngüde meslek eğitimi basamakları yoktur.", "D": "Döngüde fetih hazırlığı anlatılmamaktadır."}, cizim=cz("döngü", "Tımar (V04)")))

G[f"{T}_03"] = v09()
S.append(Q("Görseldeki zaman şeridinde Osmanlı tarihine ait bazı olayların yılları ve simgeleri verilmiş, olayların adları ise boş bırakılmıştır. 1453 yılının üzerinde top gülleleri gösterilmiştir.\n\n1453 yılının altındaki boş yere hangi olay yazılmalıdır?",
           ["İstanbul'un fethi", "Bursa'nın fethi", "Preveze Deniz Savaşı", "Mısır seferi"], "A", "kolay", "Tip2b", "görselli + bilgi toplama", "şema", f"gorseller/{T}_03.svg", "c",
           "Olaylar yıllarıyla eşleştirilerek zaman şeridine yerleştirilir.", "İstanbul 1453'te fethedilmiştir; kuşatmada büyük toplar kullanılmıştır. Cevap A.",
           {"B": "Bursa 1326'da alınmıştır.", "C": "Preveze 1538'de yapılmıştır.", "D": "Mısır seferi 1516-1517'de yapılmıştır."}, cizim=cz("zaman şeridi", "Olaylar (V09)")))

G[f"{T}_04"] = v11(("Askerî", "Ekonomik", "Toplumsal ve siyasi"))
S.append(Q("Görseldeki kartlarda Osmanlı Devleti'nin politikalarını temsil eden simgeler verilmiştir: 1 donanma, 2 top gülleleri, 3 kervansaray, 4 sikke, 5 Rumeli'de kurulan köy, 6 halka tanınan haklara ilişkin belge, 7 kale, 8 tarımsal üretim yapılan tarla. Ali kartları şöyle yerleştirmiştir:\n\nAskerî: 1, 2, 4, 7 · Ekonomik: 3, 8 · Toplumsal ve siyasi: 5, 6\n\nAli hangi kartı yanlış kutuya yerleştirmiştir?",
           ["4", "1", "5", "8"], "A", "orta", "Tip5b", "görselli + hata bulma", "kart", f"gorseller/{T}_04.svg", "ç",
           "Sınıflama yapılırken her öğenin hangi alana ait olduğu değerlendirilir.", "Sikke (4) parayı temsil eder ve ekonomik kutusunda olmalıdır. Cevap A.",
           {"B": "Donanma askerîdir.", "C": "Rumeli'de kurulan köy iskân politikasıdır; toplumsaldır.", "D": "Tarla tarımsal üretimi temsil eder; ekonomiktir."}, cizim=cz("sınıflama", "Kartlar (V11)")))

G[f"{T}_05"] = tablo_svg(["Olay", "Politika"], [["I. Preveze Deniz Savaşı'nın kazanılması", "a) Ticaret politikası"], ["II. Bursa'da bedesten ve hanlar yapılması", "b) İskân politikası"], ["III. Rumeli'de yeni Türk köyleri kurulması", "c) Deniz politikası"]], genis=[480, 380], ust="Olaylar ve politikalar")
S.append(Q("Tabloda Osmanlı tarihinden bazı olaylar ve politikalar karışık olarak verilmiştir.\n\nOlaylar ile politikalar aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["I-c, II-a, III-b", "I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "c",
           "Her olay, ilgili olduğu politikayla eşleştirilir.", "Preveze bir deniz zaferidir (I-c). Bedesten ve hanlar ticaretle ilgilidir (II-a). Rumeli'de Türk köyleri kurulması iskândır (III-b). Cevap A.",
           {"B": "Preveze ticaret değil deniz politikasıdır.", "C": "Preveze iskân politikası değildir.", "D": "Bedesten iskân değil ticaretle ilgilidir."}, cizim=cz("tablo", "Olaylar", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. kart", "Mohaç Meydan Muharebesi 1526 yılında yapılmıştır.", {}), ("2. kart", "Mohaç zaferinden sonra Osmanlı'nın Orta Avrupa'daki gücü artmıştır.", {}), ("3. kart", "Mohaç Meydan Muharebesi bir deniz savaşıdır.", {})], sutun=1, baslik="Bilgi kartları")
S.append(Q("Bir öğrenci Mohaç Meydan Muharebesi hakkında topladığı bilgileri kartlara yazmıştır. Öğrenci, bilgilerin doğruluğunu kontrol ettiğinde kartlardan birinde yanlış bilgi bulmuştur.\n\nHangi kartta yanlış bilgi vardır?",
           ["3. kart", "1. kart", "2. kart", "1. ve 2. kart"], "A", "orta", "Tip3k", "görselli + doğruluk değerlendirme", "kart", f"gorseller/{T}_06.svg", "ç",
           "\"Meydan muharebesi\" karada yapılan büyük savaştır.", "Mohaç, Macaristan'da karada yapılmış bir meydan muharebesidir; deniz savaşı değildir. Cevap A.",
           {"B": "Mohaç 1526'da yapılmıştır.", "C": "Zaferden sonra Osmanlı'nın Orta Avrupa'daki gücü artmıştır.", "D": "Bu iki kartta doğru bilgi vardır."}, cizim=cz("kartlar", "Bilgi kartları", "kod (svg)")))

S.append(Q("Osmanlı Devleti'nin ekonomik ve toplumsal düzeniyle ilgili şu bilgiler verilmiştir:\n\nI. Kervansaraylar ticaret yolları üzerine yapılmıştır.\nII. Loncalarda çıraklıktan ustalığa uzanan basamaklar vardır.\nIII. Osmanlı, Baharat yolunun önemli bölümlerini Mısır seferinden sonra denetimine almıştır.\n\nBu bilgilerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "I, II ve III"], "D", "orta", "Tip1", "öncüllü + doğruluk değerlendirme", "metin", None, "ç",
           "Osmanlı'nın güçlenmesinde ekonomik ve toplumsal düzen de etkilidir.", "Kervansaraylar ticaret yollarına yapılmıştır (I). Loncalarda çırak, kalfa, usta basamakları vardır (II). Mısır seferiyle Baharat yolunun önemli bölümleri Osmanlı denetimine girmiştir (III). Üçü de doğrudur. Cevap D.",
           {"A": "II ve III de doğrudur.", "B": "I ve II de doğrudur.", "C": "III de doğrudur."}))

S.append(Q("Aşağıdakilerden hangisi Osmanlı Devleti'nin İstanbul'u fethetmek için yaptığı hazırlıklardan biri değildir?",
           ["Preveze'de Haçlı donanmasını yenmek", "Boğaza Rumeli Hisarı'nı yaptırmak", "Büyük toplar döktürmek", "Donanmayı güçlendirmek"], "A", "orta", "Tip3a", "olumsuz + kronoloji", "metin", None, "ç",
           "Bir olayın hazırlıkları o olaydan önce yapılır.", "Preveze Deniz Savaşı 1538'de, yani İstanbul'un fethinden (1453) 85 yıl sonra yapılmıştır. Cevap A.",
           {"B": "Rumeli Hisarı fetihten önce yaptırılmıştır.", "C": "Büyük toplar fetih için döktürülmüştür.", "D": "Donanma fetih için güçlendirilmiştir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Zeynep", "Osmanlı Devleti fethettiği yerlerdeki halkın bütün ibadethanelerini yıktırmıştır.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Görselde Zeynep'in düşüncesi verilmiştir. Zeynep'in düşüncesi yanlıştır.\n\nZeynep'in düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Osmanlı Devleti istimalet politikasıyla fethettiği yerlerdeki halkın ibadet özgürlüğüne saygı göstermiştir.", "Osmanlı Devleti hiçbir yeri fethetmemiştir.", "Osmanlı Devleti'nde hiç ibadethane yoktu.", "Osmanlı Devleti fethettiği yerlerde yaşayan herkesi göç ettirmiştir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "ç",
           "İstimalet politikası halkın inancına saygıya dayanır.", "Osmanlı fethettiği yerlerde farklı inançtan toplulukların ibadet etmesine izin vermiştir. Cevap A.",
           {"B": "Osmanlı birçok yeri fethetmiştir.", "C": "Osmanlı'da cami, kilise ve sinagoglar vardı.", "D": "Halk göç ettirilmemiş, gönlü kazanılmaya çalışılmıştır."}, cizim=cz("konuşma balonu", "Zeynep'in düşüncesi", "kod (svg)")))

S.append(Q("Osmanlı Devleti'nde loncalar, esnafın ürettiği malların kalitesini ve satış fiyatlarını denetlemiştir. Kurallara uymayan esnaf cezalandırılmıştır.\n\nLoncalar olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Malların kalitesi ve fiyatı denetlenemez, halk zarar görebilirdi.", "Malların kalitesi kendiliğinden yükselirdi.", "Esnaf arasında haksız rekabet tamamen ortadan kalkardı.", "Fiyatlar her yerde aynı olurdu."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Loncalar üretici ile tüketici arasında dengeyi korumuştur.", "Denetim olmasaydı kalitesiz ve pahalı mal satılabilir, halk zarar görebilirdi. Cevap A.",
           {"B": "Denetim olmadan kalitenin yükselmesi beklenmez.", "C": "Denetim olmadan haksız rekabet artar.", "D": "Denetim olmadan fiyatlar dengesizleşir."}))

S.append(Q("\"1526'daki Mohaç Meydan Muharebesi kısa sürede Osmanlı ordusunun kesin zaferiyle sonuçlandı. Bu zaferle Macaristan'ın büyük bölümü Osmanlı etkisine girdi ve Osmanlı'nın Orta Avrupa'daki gücü arttı.\"\n\nBu metinden yapılabilecek en uygun çıkarım aşağıdakilerden hangisidir?",
           ["Mohaç zaferi, Osmanlı Devleti'nin Avrupa'da güçlü bir devlet hâline gelmesine katkı sağlamıştır.", "Mohaç zaferinden sonra Avrupa'daki bütün devletler Osmanlı'ya katılmış ve Avrupa'da başka devlet kalmamıştır.", "Savaşın kısa sürmesinin nedeni havanın çok yağmurlu olması olabilir; çünkü yağmur savaşları etkiler.", "Mohaç Meydan Muharebesi'ni Osmanlı ordusu kaybetmiş, Macaristan'dan çekilmek zorunda kalmıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "d",
           "Büyük meydan muharebeleri devletlerin güç dengesini değiştirebilir.", "Metinde zaferle Macaristan'ın Osmanlı etkisine girdiği ve Osmanlı'nın Orta Avrupa'daki gücünün arttığı belirtilir. Cevap A.",
           {"B": "\"Bütün devletler\" ifadesi metne dayanmayan bir abartıdır.", "C": "Metinde havayla ilgili bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metne göre Osmanlı kesin zafer kazanmıştır."}))

S.append(Q("Farklı kıtalarda geniş topraklara sahip olan ve çok sayıda farklı topluluğu yöneten güçlü devlete ne ad verilir?",
           ["Cihan devleti", "Şehir devleti", "Beylik", "Köy"], "A", "kolay", "Tip4a", "kavram", "metin", None, "c",
           "Osmanlı Devleti üç kıtaya yayılarak cihan devleti olmuştur.", "Farklı kıtalarda geniş topraklara sahip güçlü devlete cihan devleti denir. Cevap A.",
           {"B": "Şehir devleti tek bir şehir ve çevresinden oluşur.", "C": "Beylik küçük bir siyasi birliktir.", "D": "Köy küçük bir yerleşim yeridir."}))

G[f"{T}_13"] = sutun_grafik("Öğrencilerin araştırmak istediği konular", ["İskân", "Tımar", "Ticaret", "Donanma"], [6, 8, 10, 4], eksen="Öğrenci sayısı", ymax=12, adim=2, deger_yaz=True)
S.append(Q("Bir sınıfta öğrencilere, Osmanlı Devleti'nin politikalarından en çok hangisini merak ettikleri sorulmuştur. Grafikte öğrencilerin seçtiği konular gösterilmiştir.\n\nEn çok öğrencinin merak ettiği konu ile en az öğrencinin merak ettiği konu arasındaki fark kaçtır?",
           ["6", "10", "4", "2"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Fark, en büyük değerden en küçük değerin çıkarılmasıyla bulunur.", "En çok ticaret (10), en az donanma (4) seçilmiştir. 10 − 4 = 6. Cevap A.",
           {"B": "Ticareti seçenlerin sayısıdır.", "C": "Donanmayı seçenlerin sayısıdır.", "D": "Ticaret ile tımar arasındaki farktır."}, cizim=cz("sütun grafik", "Merak edilen konular", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Mercidabık Savaşı (1516)"), ("2", "?"), ("3", "Mısır Osmanlı topraklarına katılır"), ("4", "Halifelik Osmanlı'ya geçer")], yon='yatay')
S.append(Q("Görseldeki akışta Osmanlı Devleti'nin Mısır seferiyle ilgili olaylar sırasıyla gösterilmiştir. İkinci kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ridaniye Savaşı (1517)", "Preveze Deniz Savaşı (1538)", "Mohaç Meydan Muharebesi (1526)", "İstanbul'un fethi (1453)"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Olaylar kronolojik sıraya göre dizilir.", "Mercidabık'tan (1516) sonra Ridaniye Savaşı (1517) kazanılmış, Mısır Osmanlı'ya katılmış ve halifelik Osmanlı'ya geçmiştir. Cevap A.",
           {"B": "Preveze 1538'de, Mısır seferinden sonradır.", "C": "Mohaç 1526'da, Mısır seferinden sonradır.", "D": "İstanbul'un fethi 1453'te, Mısır seferinden öncedir."}, cizim=cz("akış", "Mısır seferi", "kod (svg)")))

anahtar_s(S, 3745, {6: "D"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
