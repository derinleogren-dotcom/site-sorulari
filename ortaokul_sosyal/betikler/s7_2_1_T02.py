from s7_2_1_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = v04()
S.append(Q("Görselde markette alışveriş yapan Zeynep ve annesi gösterilmiştir. Aralarında şu konuşma geçmiştir:\n\nZeynep: \"Anne, bu raftaki ürünlerin bazıları farklı ülkelerden gelmiş.\"\nAnnesi: \"Ben senin yaşındayken marketlerde bu kadar çeşit ürün yoktu.\"\n\nBu konuşmadan çıkarılabilecek değişim aşağıdakilerden hangisidir?",
           ["Ülkeler arasındaki ticaretin artmasıyla tüketicilerin ulaşabildiği ürün çeşidi artmıştır.", "Marketlerdeki ürünlerin hepsi yerli üretimdir.", "Geçmişte marketlerde günümüzden daha çok çeşit ürün vardı.", "Yabancı ülkelerden gelen ürünler yerli ürünlerden daha pahalıdır."], "A", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_01.svg", "a",
           "Küresel ticaret ürün çeşitliliğini artırır.", "Zeynep ürünlerin farklı ülkelerden geldiğini, annesi geçmişte bu kadar çeşit olmadığını söylemektedir. Ticaretin artmasıyla ürün çeşidi artmıştır. Cevap A.",
           {"B": "Zeynep bazı ürünlerin farklı ülkelerden geldiğini söylemektedir.", "C": "Annesi geçmişte daha az çeşit olduğunu söylemektedir.", "D": "Konuşmada fiyatlarla ilgili bilgi yoktur."}, cizim=cz("sahne", "Market (V04)")))

G[f"{T}_02"] = vv("V06")
S.append(Q("Görselde denizde ilerleyen yük dolu bir konteyner gemisi ve kıyıda bekleyen bir kamyon gösterilmiştir.\n\nBu görselle ilgili aşağıdakilerden hangisi söylenebilir?",
           ["Deniz yolu ve kara yolu birlikte kullanılarak ürünler uzak ülkelerden tüketicilere ulaştırılabilir.", "Konteyner gemileri yalnızca yolcu taşımak için kullanılır.", "Kamyonlar okyanuslar arasında yük taşır.", "Ticaret yalnızca aynı şehirdeki insanlar arasında yapılır."], "A", "kolay", "Tip5c", "görselli + yorum", "resim", f"gorseller/{T}_02.svg", "a",
           "Küresel ticarette farklı ulaşım yolları birbirini tamamlar.", "Gemi ürünleri denizden limana taşır, kamyon da kara yoluyla tüketicilere ulaştırır. Cevap A.",
           {"B": "Gemideki konteynerler yük taşındığını gösterir.", "C": "Okyanus aşırı taşımacılık gemilerle yapılır.", "D": "Konteyner gemileri ülkeler arası ticarette kullanılır."}, cizim=cz("sahne", "Konteyner gemisi (V06)")))

G[f"{T}_03"] = v07()
S.append(Q("Kartlardaki 1, 2 ve 3 numaralı yiyecekler (pizza, sandviç, külah dondurma) dünyanın birçok ülkesinde hazır yiyecek olarak yaygın biçimde tüketilen yiyecekleri; 4, 5 ve 6 numaralılar (ekmek, sebze yemeği, çay) Türk sofralarında geleneksel olarak sık yer alan yiyecek ve içecekleri temsil etmektedir.\n\nBu kartlarla anlatılmak istenen durum, anlamı bozulmadan en iyi hangi cümleyle ifade edilir?",
           ["Farklı ülkelerin yiyecekleri yaygınlaşırken yerel yemek kültürü de varlığını sürdürmektedir.", "Türk mutfağına ait yiyecekler tamamen ortadan kalkmıştır.", "İnsanlar artık yalnızca pizza ve sandviç yemektedir.", "Ekmek ve çay başka ülkelerden getirilmektedir."], "A", "orta", "Tip3h", "görselli + yeniden ifade", "kart", f"gorseller/{T}_03.svg", "c",
           "Küreselleşmeyle yerel ve küresel öğeler bir arada bulunabilir.", "Kartlarda hem dünyada yaygınlaşmış yiyecekler hem de geleneksel yiyecek ve içecekler yer almaktadır. İkisi bir arada var olmaktadır. Cevap A.",
           {"B": "Kartlarda geleneksel yiyecekler de yer almaktadır.", "C": "Bu bir abartmadır; kartlarda geleneksel yiyecekler de vardır.", "D": "Kartlarda ekmek ve çay geleneksel ögeler olarak verilmiştir."}, cizim=cz("kartlar", "Yiyecekler (V07)")))

G[f"{T}_04"] = v10()
S.append(Q("Görselde Can, evinde tabletten çevrim içi bir derse katılmaktadır.\n\nGörseldeki durum en çok hangi değişimi yansıtır?",
           ["Eğitimde dijital araçların kullanılmasıyla öğrenmenin yeri ve biçiminin değişmesi", "Öğretmenlere artık hiç ihtiyaç kalmaması", "Öğrencilerin hiç kitap kullanmaması", "Okulların tamamen kapanması"], "A", "kolay", "Tip2b", "görselli + değişim", "resim", f"gorseller/{T}_04.svg", "a",
           "Dijitalleşme eğitimin biçimini değiştirmiştir.", "Can, derse evden ve tabletle katılmaktadır. Bu, dijital araçların öğrenmenin yerini ve biçimini değiştirdiğini gösterir. Cevap A.",
           {"B": "Ekranda öğretmen de derse katılmaktadır.", "C": "Görselde kitaplık da vardır.", "D": "Görsel okulların kapandığını göstermez."}, cizim=cz("sahne", "Çevrim içi ders (V10)")))

G[f"{T}_05"] = tablo_svg(["Alan", "Örnek"], [["I. Ekonomi", "a) Başka ülkedeki akrabayla görüntülü konuşmak"], ["II. İletişim", "b) Bir ülkenin fabrika dumanının komşu ülkelerin havasını kirletmesi"], ["III. Çevre", "c) Bir şirketin ürünlerini on farklı ülkede satması"]], genis=[200, 680], ust="Alanlar ve örnekler")
S.append(Q("Tabloda küreselleşmenin etkilediği bazı alanlar ve örnekler karışık olarak verilmiştir.\n\nAlanlar ile örnekler aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["I-c, II-a, III-b", "I-a, II-b, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a"], "A", "orta", "Tip4c", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Her örnek, etkilediği alana göre sınıflandırılır.", "Ürünleri birçok ülkede satmak ekonomiyle (I-c), görüntülü konuşmak iletişimle (II-a), sınır aşan hava kirliliği çevreyle (III-b) ilgilidir. Cevap A.",
           {"B": "Görüntülü konuşma ekonomi değil iletişim örneğidir.", "C": "Hava kirliliği ekonomi değil çevre örneğidir.", "D": "Hava kirliliği çevre, görüntülü konuşma iletişim örneğidir."}, cizim=cz("tablo", "Alanlar", "kod (svg)")))

G[f"{T}_06"] = karsilastir(("1990'larda bir öğrenci", ["Ödev için kütüphaneye gider.", "Yurt dışındaki arkadaşına mektup yazar.", "Haberleri akşam televizyondan izler."]), ("Günümüzde bir öğrenci", ["Ödev için internette araştırma yapar.", "Yurt dışındaki arkadaşıyla görüntülü konuşur.", "Haberleri anında telefondan öğrenir."]))
S.append(Q("Görselde 1990'larda ve günümüzde yaşayan iki öğrencinin günlük hayatından örnekler verilmiştir.\n\nBu karşılaştırmadan çıkarılabilecek en doğru yargı aşağıdakilerden hangisidir?",
           ["İletişim kurma ve bilgiye ulaşma yolları hızlanmış ve çeşitlenmiştir.", "Günümüzde öğrenciler hiç kitap okumamaktadır.", "1990'larda öğrenciler hiç haber izlemiyordu.", "İletişim teknolojileri günlük hayatı etkilememiştir."], "A", "orta", "Tip3g", "görselli + karşılaştırma", "kart", f"gorseller/{T}_06.svg", "c",
           "Karşılaştırmadan çıkan yargı verilere dayanmalıdır.", "Kütüphane yerine internet, mektup yerine görüntülü konuşma, akşam haberleri yerine anında haber kullanılmaktadır. İletişim ve bilgiye ulaşma yolları hızlanmış ve çeşitlenmiştir. Cevap A.",
           {"B": "Karşılaştırmada kitap okumayla ilgili bir bilgi yoktur.", "C": "1990'larda öğrenci haberleri televizyondan izlemektedir.", "D": "Karşılaştırma günlük hayatın değiştiğini gösterir."}, cizim=cz("karşılaştırma", "İki dönem", "kod (svg)")))

S.append(Q("Aşağıdakilerden hangileri küreselleşmenin olumsuz etkileri arasında gösterilebilir?\n\nI. Bazı yerel kültürel öğelerin unutulma tehlikesiyle karşılaşması\nII. Çevre sorunlarının ülke sınırlarını aşarak yayılması\nIII. Bilgiye ulaşmanın kolaylaşması",
           ["I ve II", "Yalnız III", "I ve III", "II ve III"], "A", "orta", "Tip1", "öncüllü + sınıflama", "metin", None, "a",
           "Küreselleşmenin olumlu ve olumsuz etkileri ayırt edilmelidir.", "Yerel kültürün zayıflama tehlikesi (I) ve çevre sorunlarının yayılması (II) olumsuz etkilerdir. Bilgiye ulaşmanın kolaylaşması (III) olumlu bir etkidir. Cevap A.",
           {"B": "III olumlu bir etkidir.", "C": "III olumlu bir etkidir.", "D": "III olumlu bir etkidir; I ise olumsuz etkidir."}))

S.append(Q("Aşağıdakilerden hangisi küreselleşmenin olumsuz etkilerini azaltmaya yönelik bir davranış değildir?",
           ["Yerel ürünleri ve geleneksel el sanatlarını tamamen bırakmak", "Yerel kültürü tanıtan festivaller düzenlemek", "İnternetteki bilgileri güvenilir kaynaklardan doğrulamak", "Gereksiz tüketimden kaçınmak"], "A", "kolay", "Tip3a", "olumsuz + değerlendirme", "metin", None, "a",
           "Yerel kültürü korumak küreselleşmenin olumsuz etkilerini azaltır.", "Yerel ürünleri ve el sanatlarını bırakmak yerel kültürün kaybolmasına yol açar. Cevap A.",
           {"B": "Festivaller yerel kültürü yaşatır.", "C": "Bilgiyi doğrulamak yanlış bilginin yayılmasını önler.", "D": "Gereksiz tüketimden kaçınmak çevreyi korur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ece", "Dünyanın gerçek büyüklüğü azaldı.", dict(kiz=True, giysi=PAL[2], sac=1)), ("Kaan", "Ulaşım ve iletişim hızlandığı için uzak yerler birbirine daha yakın hissettiriyor.", dict(kiz=False, giysi=PAL[0], sac=0)), ("Nil", "Dünyadaki ülkelerin sayısı azaldı.", dict(kiz=True, giysi=PAL[4], sac=2))])
S.append(Q("Öğretmen \"Küreselleşmeyle dünya küçüldü.\" sözünü açıklamalarını istemiştir. Görselde üç öğrencinin cevabı verilmiştir.\n\nHangi öğrenci bu sözü anlamını değiştirmeden doğru yorumlamıştır?",
           ["Kaan", "Ece", "Nil", "Ece ve Nil"], "A", "orta", "Tip3k", "görselli + yorum", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Söz mecazdır; dünya gerçekte küçülmemiştir.", "Dünyanın küçülmesi mecazdır. Ulaşım ve iletişim hızlandığı için uzak yerler birbirine yakın hissettirir. Cevap A.",
           {"B": "Dünyanın gerçek büyüklüğü değişmemiştir.", "C": "Söz ülke sayısıyla ilgili değildir.", "D": "İki öğrencinin yorumu da sözün anlamını değiştirmiştir."}, cizim=cz("konuşma balonları", "Yorumlar", "kod (svg)")))

S.append(Q("Günümüzde bir ülkede oynanan futbol maçı, uydu yayınları sayesinde dünyanın pek çok ülkesinde aynı anda izlenebilmektedir.\n\nUydu yayınları hiç olmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Uzak ülkelerdeki insanlar maçı aynı anda izleyemezdi.", "Maç daha çok ülkede canlı izlenirdi.", "Maçın görüntüleri daha hızlı ulaşırdı.", "Maçı izleyen kişi sayısı artardı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Uydu, eş zamanlı yayını mümkün kılar.", "Uydu yayınları olmasaydı maçın görüntüleri uzak ülkelere anında ulaşamaz, insanlar maçı aynı anda izleyemezdi. Cevap A.",
           {"B": "Uydu olmasaydı canlı izleme azalırdı.", "C": "Görüntüler daha geç ulaşırdı.", "D": "İzleyen sayısı azalırdı."}))

S.append(Q("\"İnternetin yaygınlaşmasıyla 'e-mail' gibi yabancı kelimeler günlük dile girdi. Türk Dil Kurumu bu kelimeye 'e-posta' karşılığını önerdi ve bu karşılık zamanla yaygınlaştı.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Küreselleşme dili de etkileyebilmekte, bu etkiye karşı dili koruma çabaları da gösterilmektedir.", "Türkçede bugün hiçbir yabancı kelime kalmamış, bütün yabancı kelimelerin yerine Türkçe karşılıklar kullanılmaktadır.", "E-posta kelimesini en çok yaşlılar kullanıyor olabilir; çünkü bu karşılık zamanla yaygınlaşmıştır.", "İnternetin yaygınlaşması günlük dili hiç etkilememiş, yalnızca bilgisayar kullanımını değiştirmiştir."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "c",
           "Küreselleşme dili etkiler; dil bu etkiye karşı korunabilir.", "Metne göre internetle yabancı kelimeler dile girmiş, Türkçe karşılık önerilmiş ve bu karşılık yaygınlaşmıştır. Cevap A.",
           {"B": "Metin yalnızca bir kelimeden söz eder; genelleme yapılamaz.", "C": "Metinde kelimeyi kimlerin kullandığına dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metne göre yabancı kelimeler günlük dile girmiştir."}))

S.append(Q("Ülkeler arasındaki ekonomik, kültürel ve siyasi ilişkilerin artmasıyla dünyanın birbirine daha bağlı hâle gelmesi sürecine ne ad verilir?",
           ["Küreselleşme", "Kentleşme", "Sanayileşme", "Göç"], "A", "kolay", "Tip4a", "kavram", "metin", None, "a",
           "Küreselleşme dünyanın birbirine bağlanmasıdır.", "Ülkeler arasındaki ilişkilerin artarak dünyanın birbirine bağlanması küreselleşmedir. Cevap A.",
           {"B": "Kentleşme, kentlerin büyümesidir.", "C": "Sanayileşme, üretimde makinelerin yaygınlaşmasıdır.", "D": "Göç, insanların yer değiştirmesidir."}))

G[f"{T}_13"] = sutun_grafik("Bir havalimanındaki uluslararası uçuş sayısı (bin)", ["2021", "2022", "2023", "2024"], [40, 60, 75, 90], eksen="Uçuş sayısı (bin)", ymax=100, adim=20, deger_yaz=True)
S.append(Q("Grafikte bir havalimanındaki uluslararası uçuş sayısı yıllara göre bin olarak gösterilmiştir.\n\n2022'den 2024'e kadar uluslararası uçuş sayısı kaç bin artmıştır?",
           ["30", "50", "15", "90"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "b",
           "Artış, son değerden ilk değerin çıkarılmasıyla bulunur.", "2024'te 90 bin, 2022'de 60 bin uçuş vardır. 90 − 60 = 30 bin. Cevap A.",
           {"B": "2021'den 2024'e olan artıştır.", "C": "2023'ten 2024'e olan artıştır.", "D": "2024 yılının değeridir."}, cizim=cz("sütun grafik", "Uluslararası uçuşlar", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Sipariş verilir"), ("2", "Ürün paketlenir"), ("3", "?"), ("4", "Ürün eve teslim edilir")], yon='yatay')
S.append(Q("Görseldeki akışta, internetten başka bir ülkeden sipariş verilen bir ürünün eve ulaşma süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Ürün uçak ya da gemiyle ülkeye taşınır", "Sipariş iptal edilir", "Ürün fabrikaya geri gönderilir", "Ürünün üretimine başlanır"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "b",
           "Başka ülkeden gelen ürün önce ülkeye taşınır.", "Paketlenen ürün, başka bir ülkeden geldiği için önce uçak ya da gemiyle ülkeye taşınır, sonra eve teslim edilir. Cevap A.",
           {"B": "İptal edilen ürün teslim edilmez.", "C": "Geri gönderilen ürün eve ulaşmaz.", "D": "Ürün paketlendiğine göre zaten üretilmiştir."}, cizim=cz("akış", "Sipariş süreci", "kod (svg)")))

anahtar_s(S, 3722, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
