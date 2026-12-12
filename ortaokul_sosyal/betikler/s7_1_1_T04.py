from s7_1_1_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V01", isaret=N(2), bant={0: "", 1: ""})
S.append(Q("Görselin 1. panelinde Zeynep ile Ali yüz yüze konuşmaktadır. 2. panelde Zeynep konuşmaya devam ederken Ali başını eğmiş, telefonuna bakmaktadır.\n\n2. paneldeki durum sık sık yaşanırsa aşağıdakilerden hangisinin olması beklenir?",
           ["Zeynep dinlenmediğini düşünerek Ali'yle konuşmaya isteksiz olabilir.", "Zeynep ile Ali'nin arkadaşlığı daha da güçlenir.", "Ali, Zeynep'in anlattıklarını daha iyi anlar.", "Zeynep, Ali'nin onu dikkatle dinlediğini düşünür."], "A", "orta", "Tip3b", "görselli + yorum", "resim", f"gorseller/{T}_01.svg", "d",
           "Dinlenmediğini hisseden kişi iletişimden uzaklaşır.", "Ali telefonla ilgilendiği için Zeynep dinlenmediğini düşünür; bu durum sürerse Zeynep Ali'yle konuşmak istemeyebilir. Cevap A.",
           {"B": "Dinlememek arkadaşlığı zayıflatır.", "C": "Telefona bakan kişi anlatılanları kaçırır.", "D": "Ali'nin davranışı dinlemediğini gösterir."}, cizim=cz("iki panel", "Dinleme (V01)")))

G[f"{T}_02"] = vv("V03", isaret=N(6), bant={0: "Mektup", 1: "Akıllı telefon", 2: "Radyo", 3: "Gazete", 4: "Televizyon", 5: "Telgraf"})
S.append(Q("Görselde bazı iletişim araçları numaralı kartlarda verilmiştir.\n\nHangi iki karttaki araçların her ikisi de hem görüntü hem ses iletebilir?",
           ["2 ve 5", "3 ve 4", "1 ve 6", "4 ve 5"], "A", "orta", "Tip2d", "görselli + sınıflama", "kart", f"gorseller/{T}_02.svg", "a",
           "Görsel-işitsel araçlar hem göze hem kulağa hitap eder.", "Akıllı telefon (2) ve televizyon (5) hem görüntü hem ses iletir. Cevap A.",
           {"B": "Radyo yalnızca ses, gazete yalnızca yazı ve resim iletir.", "C": "Mektup ve telgraf yazılı mesaj iletir.", "D": "Gazete ses iletmez."}, cizim=cz("kartlar", "İletişim araçları (V03)")))

G[f"{T}_03"] = vv("V06", bant={0: "0", 1: "2", 2: "4", 3: "6", 4: "8", 5: "10", 6: "12", 7: "Öğretmene sormak", 8: "Ansiklopedi", 9: "Resmî siteler", 10: "Ailesine sormak", 11: "Sosyal medya"})
S.append(Q("Grafikte bir sınıftaki öğrencilerin bir bilginin doğruluğunu kontrol etmek için en çok başvurduğu yollar gösterilmiştir. Her öğrenci yalnızca bir seçenek işaretlemiştir.\n\nGrafiğe göre aşağıdakilerden hangisi doğrudur?",
           ["Öğretmene soranların sayısı, sosyal medyaya başvuranların sayısının iki katından fazladır.", "Resmî siteleri kullananların sayısı, ansiklopediye başvuranlardan fazladır.", "En az başvurulan yol ailesine sormaktır.", "Ankete toplam 30 öğrenci katılmıştır."], "A", "orta", "Tip5c", "grafikli + yorum", "grafik", f"gorseller/{T}_03.svg", "ç",
           "Grafik okunurken sütun değerleri karşılaştırılır.", "Öğretmene soranlar 11, sosyal medyaya başvuranlar 4 kişidir. 4'ün iki katı 8'dir; 11 bundan fazladır. Cevap A.",
           {"B": "Resmî siteler 8, ansiklopedi 9 kişidir.", "C": "En az başvurulan yol 4 kişiyle sosyal medyadır.", "D": "Toplam 11 + 9 + 8 + 6 + 4 = 38 öğrencidir."}, cizim=cz("sütun grafik", "Bilgi doğrulama yolları (V06)")))

G[f"{T}_04"] = v08("Merhaba Zeynep, nasılsın?", "Sen yine kitabımı kaybettin!", isaret=N(2))
S.append(Q("Görselin 2. panelinde Emre, arkadaşı Can'a balondaki sözü söylemiştir.\n\nEmre'nin aynı durumu ben diliyle anlatması için aşağıdakilerden hangisini söylemesi gerekir?",
           ["Kitabım kaybolunca çok üzülüyorum, birlikte arayabilir miyiz?", "Sen hiçbir şeye dikkat etmiyorsun!", "Bir daha sana hiçbir şey vermeyeceğim!", "Kitabımı her zaman sen kaybediyorsun!"], "A", "orta", "Tip3l", "görselli + yeniden yazma", "konuşma", f"gorseller/{T}_04.svg", "d",
           "Ben dili duyguyu anlatır ve çözüm arar.", "Emre suçlamak yerine kendi duygusunu (üzüntü) anlatmalı ve birlikte çözüm önermelidir. Cevap A.",
           {"B": "Bu ifade suçlayıcı bir sen dilidir.", "C": "Bu ifade tehdit içerir; duyguyu anlatmaz.", "D": "Bu ifade suçlayıcı bir sen dilidir."}, cizim=cz("iki panel + balonlar", "Ben dili (V08)")))

G[f"{T}_05"] = tablo_svg(["Kavram", "Tanım"], [["I. Empati", "a. Mesajın iletildiği yol ya da araç"], ["II. Geri bildirim", "b. Kendini karşısındakinin yerine koyarak onu anlamaya çalışma"], ["III. Kanal", "c. Alıcının mesaja verdiği tepki"]], genis=[230, 640], ust="Kavramlar ve tanımlar")
S.append(Q("Tabloda bazı iletişim kavramları ve tanımları karışık olarak verilmiştir.\n\nKavramlar tanımlarıyla doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?",
           ["I-b, II-c, III-a", "I-a, II-b, III-c", "I-c, II-a, III-b", "I-b, II-a, III-c"], "A", "orta", "Tip4b", "tablolu + eşleştirme", "tablo", f"gorseller/{T}_05.svg", "c",
           "Her kavram kendi tanımıyla eşleştirilir.", "Empati: kendini karşısındakinin yerine koyma (b). Geri bildirim: alıcının tepkisi (c). Kanal: mesajın iletildiği yol (a). Cevap A.",
           {"B": "Empati mesajın yolu değildir.", "C": "Empati alıcının tepkisi değildir.", "D": "Geri bildirim mesajın yolu değildir."}, cizim=cz("tablo", "Kavram eşleştirme", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Ayşe", "Her şey", {}), ("Berk", "İletişim", {}), ("Cem", "Büyükannemlerin köyünde 1960'larda insanlar nasıl haberleşiyordu?", {}), ("Deniz", "Henüz bir konu seçmedim.", {})], sutun=2, baslik="Merak ettiğim ve araştırmak istediğim konu")
S.append(Q("Öğretmen, öğrencilerden merak ettikleri ve araştırmak istedikleri bir konuyu yazmalarını istemiştir. Dört öğrencinin yazdıkları kartlarda verilmiştir.\n\nHangi öğrenci araştırma konusunu en açık ve sınırlı biçimde tanımlamıştır?",
           ["Cem", "Ayşe", "Berk", "Deniz"], "A", "kolay", "Tip3k", "görselli + değerlendirme", "kart", f"gorseller/{T}_06.svg", "a",
           "Araştırma konusu açık, sınırlı ve araştırılabilir olmalıdır.", "Cem konusunu yer (büyükannesinin köyü), zaman (1960'lar) ve konu (haberleşme) bakımından sınırlamıştır. Cevap A.",
           {"B": "\"Her şey\" araştırılabilecek bir konu değildir.", "C": "\"İletişim\" çok geniş bir konudur.", "D": "Deniz bir konu belirlememiştir."}, cizim=cz("kartlar", "Araştırma konuları", "kod (svg)")))

S.append(Q("Bir öğrenci, internette bulduğu bir bilginin doğru olup olmadığını anlamak istemektedir. Öğrencinin aklına şu yollar gelmiştir:\n\nI. Aynı bilgiyi farklı güvenilir kaynaklarda aramak\nII. Bilginin altına yazılan yorumların sayısına bakmak\nIII. Bilgiyi en çok paylaşan kişiye inanmak\n\nBu yollardan hangileri bilginin doğruluğunu değerlendirmek için uygundur?",
           ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "A", "orta", "Tip1", "öncüllü + değerlendirme", "metin", None, "ç",
           "Bilgi, güvenilir kaynaklarla karşılaştırılarak doğrulanır.", "Bilgiyi farklı güvenilir kaynaklarla karşılaştırmak (I) uygun bir yoldur. Yorum sayısı (II) ve paylaşım sayısı (III) doğruluğu göstermez. Cevap A.",
           {"B": "Yorum sayısı doğruluk ölçütü değildir.", "C": "II uygun değildir.", "D": "II ve III uygun değildir."}))

S.append(Q("Aşağıdakilerden hangisi etkili iletişimi engelleyen bir davranış değildir?",
           ["Konuşurken karşısındakiyle göz teması kurmak", "Karşısındakiyle alay etmek", "Konuşanın sözünü kesmek", "Sesini yükselterek bağırmak"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "d",
           "Göz teması ilgiyi ve saygıyı gösterir.", "Alay etmek, söz kesmek ve bağırmak iletişimi engeller. Göz teması kurmak ise iletişimi güçlendirir. Cevap A.",
           {"B": "Alay etmek karşıdakini kırar ve iletişimi bozar.", "C": "Söz kesmek iletişimi bozar.", "D": "Bağırmak iletişimi bozar."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Sude", "Sınıfımıza yeni gelen arkadaş başka bir şehirden geldiği için bizimle anlaşamaz.", dict(kiz=True, giysi=PAL[4], sac=0))])
S.append(Q("Görselde Sude'nin sınıfa yeni gelen bir öğrenciyle ilgili düşüncesi verilmiştir. Sude'nin düşüncesi yanlıştır.\n\nSude'nin düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["Bir kişiyi tanımadan, nereden geldiğine bakarak hüküm vermek doğru değildir; onu tanımak için iletişim kurmalıyız.", "Yeni gelen arkadaşla konuşmadan önce onun bizim gibi olmasını beklemeliyiz.", "Yeni gelen arkadaş sınıfa alışana kadar onunla hiç konuşmamalıyız.", "Yalnızca aynı şehirden gelen kişilerle arkadaşlık kurulabilir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "d",
           "Önyargılar iletişimi engeller.", "Sude, arkadaşını tanımadan önceden bir yargıya varmıştır. Bu yanlış düşünce, arkadaşıyla iletişim kurularak düzeltilebilir. Cevap A.",
           {"B": "Farklılıklara saygı gösterilmelidir; herkesin aynı olması beklenmez.", "C": "Konuşmamak yeni arkadaşın yalnız kalmasına yol açar.", "D": "Farklı yerlerden gelen kişiler de arkadaş olabilir."}, cizim=cz("konuşma balonu", "Sude'nin düşüncesi", "kod (svg)")))

S.append(Q("Bir futbol maçında oyuncular sahada sürekli birbirine seslenerek ve işaretlerle haberleşerek oynamaktadır.\n\nOyuncular sahada birbiriyle hiç iletişim kurmasaydı aşağıdakilerden hangisi beklenirdi?",
           ["Takım içinde uyum bozulur, oyuncuların birlikte hareket etmesi zorlaşırdı.", "Takım her maçı kesinlikle kazanırdı.", "Oyuncular birbirini daha iyi anlardı.", "Maçlarda hiç gol atılmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "İletişim birlikte hareket etmeyi sağlar.", "Oyuncular iletişim sayesinde birlikte hareket eder. İletişim olmasaydı takım içindeki uyum bozulurdu. Cevap A.",
           {"B": "İletişimsizlik başarıyı artırmaz.", "C": "İletişim olmadan birbirini anlamak zorlaşır.", "D": "Bu aşırı bir genellemedir."}))

S.append(Q("Elif, sınıfındaki kitap okuma alışkanlığını araştırmak için arkadaşlarına \"Kitap okumak çok güzel, sen de seviyorsun değil mi?\" diye sormuştur. Arkadaşlarının neredeyse hepsi \"Evet\" demiştir. Öğretmeni, sorunun soruluş biçiminin cevapları etkilemiş olabileceğini söylemiştir.\n\nBu durumdan çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Araştırma soruları, cevap verenleri belli bir cevaba yönlendirmeyecek biçimde sorulmalıdır.", "Elif'in arkadaşlarının hepsi kitap okumayı çok sever; bu nedenle öğretmenin yaptığı uyarı tamamen gereksizdir.", "Elif'in sınıfında kitap okuma alışkanlığı son yıllarda azalmış olabilir; çünkü öğretmen sorunun cevapları etkilediğini söylemiştir.", "Bir araştırmada \"Evet\" cevabı ne kadar çok çıkarsa araştırmanın sonucu da o kadar doğru ve güvenilir olur."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "b",
           "Yönlendirici sorular araştırma sonucunu etkiler.", "Elif'in sorusu \"Evet\" cevabını telkin etmektedir. Bu nedenle sorular yönlendirici olmamalıdır. Cevap A.",
           {"B": "Soru yönlendirici olduğu için sonuç kesin değildir; uyarı yerindedir.", "C": "Öğretmenin uyarısı sorunun biçimiyle ilgilidir; okuma alışkanlığının azaldığını göstermez.", "D": "Cevapların aynı olması sonucun doğru olduğunu göstermez."}))

S.append(Q("Farklı düşünce, inanç ve davranışlara saygıyla yaklaşmaya ne ad verilir?",
           ["Hoşgörü", "Önyargı", "Geri bildirim", "Sen dili"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "d",
           "Hoşgörü olumlu iletişimin temelidir.", "Farklılıklara saygıyla yaklaşmaya hoşgörü denir. Cevap A.",
           {"B": "Önyargı, önceden olumsuz yargıya varmaktır.", "C": "Geri bildirim, alıcının mesaja verdiği tepkidir.", "D": "Sen dili, karşıdakini suçlayan anlatımdır."}))

G[f"{T}_13"] = sutun_grafik("Sınıf mesaj grubuna gönderilen mesaj sayısı", ["Pazartesi", "Salı", "Çarşamba", "Perşembe"], [20, 15, 30, 10], eksen="Mesaj sayısı", ymax=35, adim=5, deger_yaz=True)
S.append(Q("Grafikte bir sınıfın mesaj grubuna dört günde gönderilen mesaj sayıları gösterilmiştir.\n\nÇarşamba günü gönderilen mesaj sayısı, Perşembe günü gönderilen mesaj sayısının kaç katıdır?",
           ["3", "2", "20", "40"], "A", "orta", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "c",
           "Kaç katı olduğu bölme işlemiyle bulunur.", "Çarşamba 30, Perşembe 10 mesaj; 30 : 10 = 3. Cevap A.",
           {"B": "Pazartesi ile Perşembe karşılaştırılmıştır.", "C": "İki değerin farkıdır.", "D": "İki değerin toplamıdır."}, cizim=cz("sütun grafik", "Mesaj grubu", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Kendini tanıtmak"), ("2", "Arama nedenini açıkça söylemek"), ("3", "?"), ("4", "Teşekkür edip vedalaşmak")], yon='yatay')
S.append(Q("Görseldeki akışta bir kuruma telefonla bilgi almak için arama yapan bir kişinin izlemesi gereken adımlar gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Karşı tarafın cevabını dikkatle dinlemek", "Cevabı beklemeden telefonu kapatmak", "Sesini yükselterek isteğini tekrarlamak", "Konuyla ilgisi olmayan sorular sormak"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "d",
           "Telefonda da etkin dinleme önemlidir.", "Arama nedeni söylendikten sonra karşı tarafın verdiği bilgi dikkatle dinlenir; ardından teşekkür edilerek vedalaşılır. Cevap A.",
           {"B": "Cevabı beklemeden kapatmak bilgi almayı engeller.", "C": "Ses yükseltmek kaba bir davranıştır.", "D": "İlgisiz sorular iletişimi dağıtır."}, cizim=cz("akış", "Telefon görgüsü", "kod (svg)")))

anahtar_s(S, 3504, {6: "A"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
