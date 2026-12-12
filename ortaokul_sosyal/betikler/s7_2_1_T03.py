from s7_2_1_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = v08()
S.append(Q("Görselde 1 numaralı yerde oynanan bir maçın görüntülerinin uydu aracılığıyla dünyanın başka yerlerindeki televizyon ve telefonlara iletildiği gösterilmiştir.\n\nBu durum aşağıdaki değişimlerden hangisini gösterir?",
           ["Dünyanın farklı yerlerindeki insanların aynı olayı aynı anda izleyebilmesi", "Maçın yalnızca stadyumdaki seyirciler tarafından izlenebilmesi", "Haberlerin uzak yerlere günler sonra ulaşması", "Uyduların yalnızca hava durumunu izlemek için kullanılması"], "A", "kolay", "Tip2a", "görselli + değişim", "resim", f"gorseller/{T}_01.svg", "a",
           "Uydu iletişimi eş zamanlı yayını mümkün kılar.", "Görüntüler uydu ile başka bir kıtadaki ekranlara anında ulaşmaktadır. İnsanlar aynı olayı aynı anda izleyebilir. Cevap A.",
           {"B": "Görüntüler uzaktaki ekranlara da ulaşmaktadır.", "C": "Uydu ile görüntüler anında ulaşır.", "D": "Görselde uydu yayın için kullanılmaktadır."}, cizim=cz("uzay sahnesi", "Uydu yayını (V08)")))

G[f"{T}_02"] = vv("V09", bant={0: "Bir fabrikadan çıkan dumanın rüzgârla taşınması"})
S.append(Q("Haritada bir fabrikadan çıkan dumanın rüzgârla doğuya doğru birkaç ülkenin üzerinden taşındığı gösterilmiştir.\n\nBu görselden çıkarılabilecek en doğru yargı aşağıdakilerden hangisidir?",
           ["Çevre sorunları ülke sınırlarıyla sınırlı kalmaz; çözümü için ülkeler arasında iş birliği gerekir.", "Hava kirliliği yalnızca fabrikanın bulunduğu ülkeyi etkiler.", "Rüzgâr kirliliği tamamen ortadan kaldırır.", "Fabrikalar yalnızca doğudaki ülkelere zarar verir."], "A", "orta", "Tip2b", "harita + çıkarım", "harita", f"gorseller/{T}_02.svg", "a",
           "Küresel çevre sorunları ortak çözüm gerektirir.", "Duman birkaç ülkenin üzerinden geçmektedir; kirlilik sınır tanımaz. Bu nedenle çözüm için ülkelerin birlikte çalışması gerekir. Cevap A.",
           {"B": "Duman başka ülkelere de ulaşmaktadır.", "C": "Rüzgâr kirliliği yok etmez, taşır.", "D": "Haritada rüzgârın yönü doğuya doğrudur; bu durum genelleme yapmaya izin vermez."}, cizim=cz("harita", "Hava kirliliği (V09)")))

G[f"{T}_03"] = v11()
S.append(Q("Kavram haritasında ortadaki dünya küreselleşmeyi, çevredeki simgeler küreselleşmenin etkilediği alanları göstermektedir. Simgelerin yanındaki boş kutulara alan adları yazılacaktır.\n\nSimgeler ile alan adları aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["Gemi: Ekonomi · Telefon: İletişim · Pizza: Kültür · Fabrika: Çevre", "Gemi: Kültür · Telefon: Ekonomi · Pizza: İletişim · Fabrika: Çevre", "Gemi: İletişim · Telefon: Kültür · Pizza: Ekonomi · Fabrika: Çevre", "Gemi: Ekonomi · Telefon: Kültür · Pizza: İletişim · Fabrika: Çevre"], "A", "orta", "Tip5c", "görselli + eşleştirme", "şema", f"gorseller/{T}_03.svg", "b",
           "Simgeler, temsil ettikleri alanla eşleştirilir.", "Konteyner gemisi ticareti (ekonomi), telefon iletişimi, pizza yemek kültürünü, fabrika dumanı çevreyi temsil eder. Cevap A.",
           {"B": "Gemi ticareti, telefon iletişimi, pizza kültürü temsil eder.", "C": "Gemi ticareti, telefon iletişimi temsil eder.", "D": "Telefon iletişimi, pizza kültürü temsil eder."}, cizim=cz("kavram haritası", "Alanlar (V11)")))

G[f"{T}_04"] = v12()
S.append(Q("Ayşe, kartlardaki simgeleri küreselleşmenin olumlu (yeşil kutu) ve olumsuz (kırmızı kutu) etkilerine göre sınıflandıracaktır. Ayşe'nin sınıflandırmasında fabrika simgesi hava kirliliğini, abur cubur simgesi sağlıksız beslenme alışkanlıklarının yaygınlaşmasını temsil etmektedir.\n\nBuna göre kırmızı kutuya hangi kartlar konmalıdır?",
           ["3 ve 4", "1 ve 6", "2 ve 5", "4 ve 5"], "A", "orta", "Tip2c", "görselli + sınıflama", "kart", f"gorseller/{T}_04.svg", "b",
           "Sınıflama, kökte verilen bağlama göre yapılır.", "Kökte fabrika (3) hava kirliliğini, abur cubur (4) sağlıksız beslenmeyi temsil eder; bunlar olumsuz etkilerdir. Cevap A.",
           {"B": "Uçak ve gemi ulaşım ve ticareti kolaylaştırır.", "C": "Telefon ve e-kitap iletişimi ve bilgiye ulaşmayı kolaylaştırır.", "D": "E-kitap (5) bilgiye ulaşmayı kolaylaştıran olumlu bir örnektir."}, cizim=cz("sınıflama", "Olumlu ve olumsuz (V12)")))

G[f"{T}_05"] = tablo_svg(["Haber kaynağı", "Öğrenci sayısı"], [["Telefon", "18"], ["Televizyon", "9"], ["Gazete", "6"]], genis=[400, 300], ust="Kaan'ın tablosu")
S.append(Q("Bir sınıfta yapılan ankette öğrencilerin 18'i haberleri telefondan, 9'u televizyondan, 3'ü gazeteden öğrendiğini söylemiştir. Kaan bu bilgileri tabloya aktarmıştır.\n\nKaan'ın tablosunda hangi satır ankete uygun değildir?",
           ["Gazete", "Telefon", "Televizyon", "Hiçbiri"], "A", "kolay", "Tip5d", "tablolu + dönüştürme", "tablo", f"gorseller/{T}_05.svg", "b",
           "Bilgi tabloya aktarılırken değiştirilmemelidir.", "Ankette gazeteden haber alan öğrenci sayısı 3'tür; tabloda 6 yazılmıştır. Cevap A.",
           {"B": "Telefon satırı doğrudur (18).", "C": "Televizyon satırı doğrudur (9).", "D": "Gazete satırı hatalıdır."}, cizim=cz("tablo", "Kaan'ın tablosu", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1. cümle", "Küreselleşmenin kültüre hem zenginleştirici hem de yerel kültürü zayıflatıcı etkileri olabilir.", {}), ("2. cümle", "Küreselleşme bütün yerel kültürleri yok etmiştir.", {}), ("3. cümle", "Küreselleşmenin kültürle hiçbir ilgisi yoktur.", {})], sutun=1, baslik="Öğrencilerin cümleleri")
S.append(Q("Öğretmen şu cümleyi kendi sözcükleriyle yeniden yazmalarını istemiştir: \"Küreselleşme kültürel çeşitliliği artırabildiği gibi yerel kültürlerin zayıflamasına da yol açabilir.\" Kartlarda öğrencilerin yazdığı cümleler verilmiştir.\n\nHangi cümle öğretmenin cümlesinin anlamını değiştirmeden ifade etmektedir?",
           ["1. cümle", "2. cümle", "3. cümle", "2. ve 3. cümle"], "A", "orta", "Tip3k", "görselli + yeniden ifade", "kart", f"gorseller/{T}_06.svg", "c",
           "Yeniden ifade ederken anlam daraltılmamalı ve abartılmamalıdır.", "1. cümle hem zenginleştirici hem zayıflatıcı etkiyi \"olabilir\" diyerek doğru aktarmaktadır. Cevap A.",
           {"B": "\"Bütün yerel kültürleri yok etmiştir\" bir abartmadır.", "C": "Bu cümle öğretmenin cümlesiyle çelişir.", "D": "İki cümle de anlamı değiştirmiştir."}, cizim=cz("kartlar", "Cümleler", "kod (svg)")))

S.append(Q("İnternet üzerinden alışverişle ilgili şu ifadeler verilmiştir:\n\nI. Başka ülkelerdeki ürünlere ulaşmayı kolaylaştırır.\nII. Alışverişin mağazaya gitmeden yapılmasını sağlar.\nIII. Bütün yerel dükkânların kapanmasını zorunlu kılar.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + değerlendirme", "metin", None, "a",
           "Değişim yorumlanırken abartılı genellemelerden kaçınılmalıdır.", "İnternet alışverişi başka ülkelerin ürünlerine ulaşmayı (I) ve mağazaya gitmeden alışverişi (II) kolaylaştırır. Ancak bütün yerel dükkânların kapanmasını zorunlu kılmaz (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "III bir abartmadır.", "D": "III bir abartmadır."}))

S.append(Q("Aşağıdakilerden hangisi küresel çevre sorunlarına karşı alınabilecek önlemlerden biri değildir?",
           ["Her ülkenin yalnızca kendi sınırları içindeki kirliliği düşünmesi", "Ülkelerin ortak çevre anlaşmaları imzalaması", "Yenilenebilir enerji kaynaklarının kullanılması", "Atıkların geri dönüştürülmesi"], "A", "kolay", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Küresel sorunlar ortak çözüm gerektirir.", "Çevre sorunları sınır tanımadığı için her ülkenin yalnızca kendini düşünmesi sorunu çözmez. Cevap A.",
           {"B": "Ortak anlaşmalar küresel sorunlara karşı etkili bir yoldur.", "C": "Yenilenebilir enerji kirliliği azaltır.", "D": "Geri dönüşüm kaynakları korur."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Mina", "İnternette gördüğüm her bilgi doğrudur; farklı kaynaklardan kontrol etmeme gerek yok.", dict(kiz=True, giysi=PAL[3], sac=0))])
S.append(Q("Görselde Mina'nın internetteki bilgilerle ilgili düşüncesi verilmiştir. Mina'nın düşüncesi yanlıştır.\n\nMina'nın düşüncesini düzeltmek için aşağıdakilerden hangisi söylenmelidir?",
           ["İnternette yanlış bilgiler de yayılabilir; bu yüzden bilgileri güvenilir kaynaklardan doğrulamak gerekir.", "İnternetteki bilgilerin hepsi yanlıştır.", "Bilgi yalnızca televizyondan öğrenilmelidir.", "İnternette bilgi aramak gereksizdir."], "A", "orta", "Tip3d", "görselli + düzeltme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Bilgiye kolay ulaşmak, bilgiyi doğrulama sorumluluğunu da getirir.", "İnternette doğru bilgilerin yanında yanlış bilgiler de bulunabilir. Bilgileri güvenilir kaynaklardan doğrulamak gerekir. Cevap A.",
           {"B": "Bu da bir genellemedir; internette doğru bilgiler de vardır.", "C": "Bilgi farklı kaynaklardan öğrenilebilir.", "D": "İnternet önemli bir bilgi kaynağıdır."}, cizim=cz("konuşma balonu", "Mina'nın düşüncesi", "kod (svg)")))

S.append(Q("Bir ülkenin marketlerinde hem o ülkede üretilen hem de başka ülkelerden getirilen ürünler satılmaktadır.\n\nBu ülke başka ülkelerle hiç ticaret yapmasaydı marketlerdeki ürünlerle ilgili hangisi beklenirdi?",
           ["Yalnızca ülkede üretilen ürünler bulunur, ürün çeşidi azalırdı.", "Ürün çeşidi artardı.", "Başka ülkelerin ürünleri daha kolay bulunurdu.", "Marketlerde hiçbir ürün bulunmazdı."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Dış ticaret ürün çeşitliliğini artırır.", "Ticaret olmasaydı marketlerde yalnızca ülkede üretilen ürünler bulunur, çeşit azalırdı. Cevap A.",
           {"B": "Ticaret olmasaydı çeşit azalırdı.", "C": "Başka ülkelerin ürünleri bulunmazdı.", "D": "Ülkede üretilen ürünler yine bulunurdu."}))

S.append(Q("\"Salgın döneminde pek çok öğrenci dersleri internet üzerinden evden izledi. Bu dönemde internet bağlantısı ya da bilgisayarı olmayan bazı öğrenciler derslere katılmakta zorlandı. Okullar bu öğrencilere tablet ve internet desteği sağlamaya çalıştı.\"\n\nBu metinden çıkarılabilecek en uygun sonuç aşağıdakilerden hangisidir?",
           ["Dijital teknolojiler eğitime yeni imkânlar sunarken bu imkânlara herkesin eşit ulaşamaması bir sorun olarak ortaya çıkabilir.", "Salgın döneminde bütün öğrenciler, evlerinde internet olup olmadığına bakılmaksızın derslere hiç zorlanmadan katılmıştır; metin bunu açıkça göstermektedir.", "Tablet desteği alan öğrencilerin çoğu dersleri sevmemiş olabilir; çünkü dersler okulda değil evden izlenmiştir.", "Okullar derslerin internetten yapılmasına baştan sona karşı çıkmış ve zorlanan öğrencilere tablet ya da internet gibi hiçbir destek sağlamamıştır."], "A", "zor", "Tip3f", "uzun şıklı + çıkarım", "metin", None, "a",
           "Teknolojik değişimin olumlu ve olumsuz yönleri birlikte değerlendirilir.", "Metin, derslerin internetten yapılabildiğini ama bağlantısı ya da bilgisayarı olmayanların zorlandığını anlatır. Yeni imkânlara herkes eşit ulaşamamıştır. Cevap A.",
           {"B": "Metne göre bazı öğrenciler zorlanmıştır.", "C": "Metinde öğrencilerin dersleri sevip sevmediğine dair bilgi yoktur; bu ihtimal metne dayanmaz.", "D": "Metne göre okullar destek sağlamaya çalışmıştır."}))

S.append(Q("Merkezi tek bir ülkede bulunan ancak birçok ülkede fabrika ya da mağaza açarak faaliyet gösteren şirketlere ne ad verilir?",
           ["Çok uluslu şirket", "Kooperatif", "Belediye", "Sivil toplum kuruluşu"], "A", "orta", "Tip4a", "kavram", "metin", None, "a",
           "Çok uluslu şirketler küreselleşmenin ekonomik aktörlerindendir.", "Birçok ülkede faaliyet gösteren şirketler çok uluslu şirketlerdir. Cevap A.",
           {"B": "Kooperatif, ortakların birlikte üretim ya da satış yaptığı kuruluştur.", "C": "Belediye, şehirlerin yerel yönetimidir.", "D": "Sivil toplum kuruluşu, kâr amacı gütmeyen gönüllü kuruluştur."}))

G[f"{T}_13"] = sutun_grafik("Bir şehre gelen yabancı turist sayısı (bin)", ["2021", "2022", "2023", "2024"], [200, 350, 500, 650], eksen="Turist sayısı (bin)", ymax=700, adim=100, deger_yaz=True)
S.append(Q("Grafikte bir şehre gelen yabancı turist sayısı yıllara göre bin olarak gösterilmiştir. Turist sayısı her yıl bir önceki yıla göre aynı miktarda artmıştır.\n\nBu artış 2025 yılında da aynı biçimde sürerse şehre kaç bin yabancı turist gelir?",
           ["800", "650", "750", "950"], "A", "orta", "Tip5a", "grafikli + tahmin", "grafik", f"gorseller/{T}_13.svg", "b",
           "Düzenli artış, sonraki değeri tahmin etmeyi sağlar.", "Turist sayısı her yıl 150 bin artmıştır. 650 + 150 = 800 bin. Cevap A.",
           {"B": "2024 yılının değeridir.", "C": "Artış 100 bin olarak alınmıştır.", "D": "Artış 300 bin olarak alınmıştır."}, cizim=cz("sütun grafik", "Turistler", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Yemek bir ülkede doğar"), ("2", "Göçle başka ülkelere taşınır"), ("3", "?"), ("4", "Birçok ülkede yaygınlaşır")], yon='yatay')
S.append(Q("Görseldeki akışta, bir yemeğin dünyaya yayılma süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Restoranlar ve internetteki tarifler yemeği tanıtır", "Yemeğin yapımı yasaklanır", "Tarif herkesten gizlenir", "Yemeğin adı unutulur"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "a",
           "Kültürel öğeler tanıtıldıkça yaygınlaşır.", "Yemek göçle başka ülkelere taşındıktan sonra restoranlar ve internet aracılığıyla tanıtılır, böylece yaygınlaşır. Cevap A.",
           {"B": "Yasaklanan yemek yaygınlaşamaz.", "C": "Gizlenen tarif yayılamaz.", "D": "Adı unutulan yemek yaygınlaşamaz."}, cizim=cz("akış", "Yemeğin yayılması", "kod (svg)")))

anahtar_s(S, 3723, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
