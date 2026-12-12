from s5_3_1_ortak import *
G = {}; S = []; T = "T03"

G[f"{T}_01"] = vv("V07", bant={0: "Nine", 1: "Elif"})
S.append(Q("Görselde ninesi, Elif'e ebru sanatını öğretmektedir.\n\nBu durumun ortak mirasın korunması açısından önemi aşağıdakilerden hangisidir?",
           ["Ebru kâğıtlarının müzede sergilenmesini sağlar.", "Ebru sanatına ait bilgi ve becerinin yeni kuşaklara aktarılmasını sağlar.", "Evin süslenmesi için yeni eşyalar üretilmesini sağlar.", "Ebru sanatının yalnızca yaşlılar tarafından yapılmasını sağlar."], "B", "kolay", "Tip3e", "görselli + neden", "resim", f"gorseller/{T}_01.svg", "a",
           "Somut olmayan miras, bilgi ve becerinin kuşaktan kuşağa aktarılmasıyla yaşar.", "Nine, ebru yapma becerisini torununa öğretmektedir. Böylece bu sanat unutulmaz, yeni kuşaklara aktarılır. Cevap B.",
           {"A": "Görselde müze yoktur.", "C": "Amaç eşya üretmek değil, sanatı aktarmaktır.", "D": "Sanat gençlere aktarılmaktadır."}, cizim=cz("sahne", "Nine ebru öğretiyor (V07)")))

G[f"{T}_02"] = vv("V14", bant={0: "Usta", 1: "Can"})
S.append(Q("Görselde Can, bir atölyede ustasından kamış kalem ve mürekkeple güzel yazı yazmayı öğrenmektedir. Duvarda süslü bir çerçeve asılıdır.\n\nCan'ın öğrendiği sanat ve bu sanatın kültürel miras türü aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Hat sanatı", "Somut olmayan kültürel miras"], ["Çini sanatı", "Somut kültürel miras"], ["Hat sanatı", "Somut kültürel miras"], ["Ebru sanatı", "Somut olmayan kültürel miras"]], "A", "orta", "Tip4b", "görselli + sınıflama + sütunlu", "resim", f"gorseller/{T}_02.svg", "a",
           "Hat, kamış kalemle yapılan güzel yazı sanatıdır; usta-çırak ilişkisiyle aktarılır.", "Kamış kalem ve mürekkeple güzel yazı yazmak hat sanatıdır. Bu sanatın bilgi ve becerisi ustadan çırağa aktarıldığı için somut olmayan kültürel mirastır. Cevap A.",
           {"B": "Çini sanatında kalem ve mürekkep değil boya ve kil kullanılır.", "C": "Sanat becerisi somut olmayan mirastır.", "D": "Ebru, su üzerine boyayla yapılır."}, sutun=["Sanat", "Miras türü"], cizim=cz("sahne", "Hat atölyesi (V14)")))

G[f"{T}_03"] = vv("V17", bant={0: "Dede", 1: "Nine", 2: "Ali", 3: "Zeynep"})
S.append(Q("Görselde bayramda dedesini ve ninesini ziyaret eden Ali ile Zeynep verilmiştir. Masada bayram şekerleri bulunmaktadır.\n\nGörseldeki bayramlaşma geleneğinin toplumda yaşattığı değerler aşağıdakilerden hangisidir?",
           ["Yarışma ve rekabet", "Tasarruf ve biriktirme", "Büyüklere saygı ve aile bağlarının güçlenmesi", "Bireysellik ve yalnızlık"], "C", "kolay", "Tip4c", "görselli + değer", "resim", f"gorseller/{T}_03.svg", "a",
           "Bayramlaşma gibi gelenekler aile ve toplum bağlarını güçlendirir.", "Bayramda büyükleri ziyaret etmek, büyüklere saygıyı ve aile içindeki sevgi bağlarını güçlendirir. Cevap C.",
           {"A": "Bayramlaşmada yarışma yoktur.", "B": "Bu gelenek tasarrufla ilgili değildir.", "D": "Bayramlaşma insanları bir araya getirir."}, cizim=cz("sahne", "Bayram ziyareti (V17)")))

G[f"{T}_04"] = vv("V18", bant={0: "Elif", 1: "Emre"})
S.append(Q("Görselde Elif ve Emre, ilindeki tarihî ahşap evlerin ve caminin fotoğraflarını çekmektedir.\n\nElif ve Emre'nin bu fotoğraflarla oluşturabileceği ürün aşağıdakilerden hangisidir?",
           ["Fotoğrafları telefonda saklayıp kimseye göstermemek", "Evlerin duvarlarına kendi adlarını yazmak", "Fotoğrafları yalnızca kendi odalarının duvarına asmak", "Tarihî yapıları tanıtan açıklamalı bir fotoğraf sergisi hazırlamak"], "D", "orta", "Tip3k", "görselli + ürün", "resim", f"gorseller/{T}_04.svg", "b",
           "Ürün, ortak mirasın önemini başkalarına anlatmak için hazırlanır.", "Açıklamalı bir fotoğraf sergisi, tarihî yapıları ve önemini başkalarına tanıtan bir üründür. Diğer seçenekler başkalarına bilgi aktarmaz ya da mirasa zarar verir. Cevap D.",
           {"A": "Saklanan fotoğraf başkalarına ulaşmaz.", "B": "Duvara yazı yazmak mirasa zarar verir.", "C": "Yalnızca kendi odasında başkalarına tanıtım yapılmaz."}, cizim=cz("sahne", "Tarihî sokak (V18)")))

G[f"{T}_05"] = vv("V19", bant={0: "Nine", 1: "Zeynep", 2: ["Nineciğim, bu desenleri", "ben de öğrenip", "arkadaşlarıma göstereceğim."]})
S.append(Q("Görselde Zeynep'in ninesi tezgâhta kilim dokumaktadır. Zeynep ninesini izlerken düşüncesini söylemektedir.\n\nZeynep'in düşüncesini gerçekleştirmesinin ortak mirasa en önemli katkısı aşağıdakilerden hangisidir?",
           ["Kilim dokuma geleneğinin yaşatılmasına ve tanıtılmasına katkı sağlar.", "Kilimlerin daha pahalıya satılmasını sağlar.", "Kilim dokumanın yalnızca bir ailede kalmasını sağlar.", "Tezgâhların müzeye kaldırılmasını sağlar."], "A", "orta", "Tip3j", "görselli + sonuç", "resim", f"gorseller/{T}_05.svg", "c",
           "Gelenekler öğrenilip paylaşıldıkça yaşar.", "Zeynep desenleri öğrenirse gelenek yeni kuşağa aktarılır; arkadaşlarına gösterirse daha çok kişi tarafından tanınır. Cevap A.",
           {"B": "Zeynep satıştan söz etmemektedir.", "C": "Zeynep arkadaşlarına göstermek istemektedir.", "D": "Zeynep dokumayı öğrenmek istemektedir."}, cizim=cz("sahne", "Kilim dokuma (V19)")))

G[f"{T}_06"] = vv("V20", isaret=N4, bant={0: "Geleneksel Sanatlarımız Sergisi"})
S.append(Q("Görselde okul panosunda hazırlanan bir sergi verilmiştir. Sergideki eserler numaralandırılmıştır.\n\nNumaralı eserlerin ilgili olduğu geleneksel sanatlar aşağıdakilerin hangisinde doğru sırayla verilmiştir?",
           ["Ebru, hat, halı dokuma, tezhip", "Halı dokuma, tezhip, ebru, hat", "Tezhip, halı dokuma, hat, ebru", "Halı dokuma, ebru, tezhip, hat"], "B", "orta", "Tip2a", "görselli + eşleştirme", "resim", f"gorseller/{T}_06.svg", "a",
           "Halı dokuma, tezhip, ebru ve hat geleneksel Türk sanatlarındandır.", "1 desenli bir halıdır (halı dokuma), 2 altın ve renkli süslemedir (tezhip), 3 su üzerine boyayla yapılmış desendir (ebru), 4 kamış kalem ve hokkadır (hat). Cevap B.",
           {"A": "1 halıdır, ebru değildir.", "C": "1 halı, 2 tezhiptir.", "D": "2 tezhip, 3 ebrudur."}, cizim=cz("pano", "Sanatlar sergisi (V20)")))

G[f"{T}_07"] = vv("V01", bant={0: "Rehber öğretmen", 1: "Zeynep", 2: "Emre", 3: "Can"})
S.append(Q("Görselde öğrencilerin müzede çini tabak, eski bir vazo ve el yazması bir kitabı incelediği an verilmiştir.\n\nÖğrencilerin bu eserlerden hareketle ortak mirasın önemiyle ilgili yapabileceği en doğru çıkarım aşağıdakilerden hangisidir?",
           ["Eski eserler yalnızca süs için yapılmıştır.", "Müzedeki eserler yakında yok olacaktır.", "Bu eserler geçmişte yaşayan insanların sanatı ve yaşamı hakkında bilgi verir.", "Eserlerin hepsi aynı yüzyılda yapılmıştır."], "C", "orta", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_07.svg", "a",
           "Somut miras ögeleri geçmişin izlerini bugüne taşır.", "Çini tabak, vazo ve el yazması kitap, geçmişteki insanların sanat anlayışını ve yaşamını gösterir. Bu, ortak mirasın geçmişi tanımamızı sağladığı çıkarımıdır. Cevap C.",
           {"A": "Bu eserlerin kullanım amaçları da vardır.", "B": "Müzeler eserleri korur.", "D": "Görselde böyle bir bilgi yoktur."}, cizim=cz("sahne", "Müze gezisi (V01)")))

G[f"{T}_08"] = tablo_svg(["İl", "Somut miras ögesi", "Somut olmayan miras ögesi"], [["Bursa", "Ulu Cami", "Karagöz gösterisi"], ["Edirne", "Selimiye Camii", "Kırkpınar güreşleri"], ["Konya", "Mevlana Müzesi", "Sema töreni"], ["Kütahya", "Çinili Camii", "Çini yapım geleneği"]], genis=[200, 380, 420], ust="Bazı illerimizin miras ögeleri")
S.append(Q("Tabloda bazı illerimize ait somut ve somut olmayan kültürel miras ögeleri verilmiştir.\n\nTabloya göre somut olmayan miras ögesi bir spor geleneği olan il aşağıdakilerden hangisidir?",
           ["Bursa", "Konya", "Kütahya", "Edirne"], "D", "kolay", "Tip5d", "tablolu + bilgi", "tablo", f"gorseller/{T}_08.svg", "a",
           "Kırkpınar yağlı güreşleri, yüzyıllardır süren bir spor geleneğidir.", "Edirne'nin somut olmayan miras ögesi Kırkpınar güreşleridir; bu bir spor geleneğidir. Karagöz bir gösteri, sema bir tören, çini yapımı bir el sanatıdır. Cevap D.",
           {"A": "Karagöz bir gölge oyunu gösterisidir.", "B": "Sema bir törendir.", "C": "Çini yapımı bir el sanatıdır."}, cizim=cz("tablo", "İller ve miras ögeleri", "kod (svg)")))

G[f"{T}_09"] = sutun_grafik("\"Ortak miras neden önemlidir?\" sorusunun cevapları", ["Geçmişi öğretir", "Birlik sağlar", "Turizm", "Fikrim yok"], [14, 10, 8, 4], eksen="Öğrenci sayısı", ymax=16, adim=2)
S.append(Q("Bir okulda ortak miras sergisinden sonra öğrencilere \"Ortak miras neden önemlidir?\" sorusu sorulmuş, her öğrenci bir cevap seçmiştir. Sonuçlar grafikte verilmiştir.\n\nGrafiğe göre geçmişi öğretme ve birlik sağlama cevaplarını verenlerin toplamı, turizm cevabını verenlerin kaç katıdır?",
           ["2", "3", "4", "6"], "B", "zor", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_09.svg", "a",
           "Grafikteki değerler toplanarak karşılaştırılır.", "Geçmişi öğretir (14) ve birlik sağlar (10) toplam 24'tür. Turizm 8'dir. 24 ÷ 8 = 3. Cevap B.",
           {"A": "Toplam yerine farklar karşılaştırılmıştır.", "C": "Toplam yanlış hesaplanmıştır.", "D": "24 ÷ 4 yapılmıştır; bu, fikrim yok diyenlerle karşılaştırmadır."}, cizim=cz("sütun grafiği", "14-10-8-4", "kod (svg)")))

S.append(Q("Bir öğretmen, öğrencilerine ortak mirasla ilgili ürünlerini paylaşırken dikkat etmeleri gerekenleri sormuştur. Öğrencilerin cevapları şunlardır:\n\nI. Ürünü, paylaşılacağı kişilerin anlayabileceği bir dille hazırlamak\nII. Kullanılan bilgilerin kaynaklarını belirtmek\nIII. Ürünü kimsenin görmeyeceği bir yerde saklamak\n\nBu cevaplardan hangileri doğrudur?",
           ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "A", "kolay", "Tip1", "öncüllü + bağlam", "metin", None, "c",
           "Ürün, anlaşılır olmalı ve kaynakları belirtilerek paylaşılmalıdır.", "Anlaşılır dil (I) ve kaynak gösterme (II) doğru paylaşım için gereklidir. Ürünü saklamak (III) paylaşmak değildir. Cevap A.",
           {"B": "II de doğrudur.", "C": "III paylaşım değildir.", "D": "III paylaşım değildir."}))

S.append(Q("Somut olmayan kültürel miras ögeleri, yaşatılmadığında zamanla unutulabilir.\n\nAşağıdakilerden hangisi somut olmayan kültürel mirasın yaşatılmasına örnektir?",
           ["Tarihî bir kalenin yıkılan duvarını aslına uygun malzemeyle yeniden onarmak", "Müzedeki eski bir vazonun kırılmaması için cam vitrine koymak", "Mahalledeki yaşlıların bildiği ninnileri kaydedip okul radyosunda yayımlamak", "Eski bir caminin çevresindeki çöpleri toplayıp temizlemek"], "C", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "b",
           "Ninni, masal, türkü gibi sözlü gelenekler kaydedilip paylaşılarak yaşatılır.", "Ninniler sözlü bir gelenektir; kaydedilip yayımlanması bu mirasın unutulmamasını sağlar. Diğer seçenekler somut miras ögelerinin korunmasına örnektir. Cevap C.",
           {"A": "Kale somut mirastır.", "B": "Vazo somut mirastır.", "D": "Cami somut mirastır."}))

S.append(Q("Ortak miras ögeleri korunarak gelecek kuşaklara aktarılmalıdır.\n\nAşağıdakilerden hangisi ortak mirası korumak için yapılması gerekenlerden biri DEĞİLDİR?",
           ["Tarihî yapıları gezerken kurallara uymak", "Ören yerlerinde çöpleri çöp kutusuna atmak", "Gelenekleri yaşlılardan öğrenip yaşatmak", "Tarihî yapıların taşlarını hatıra olarak eve götürmek"], "D", "kolay", "Tip3g", "olumsuz + bağlam", "metin", None, "a",
           "Tarihî yapılardan parça almak onlara zarar verir.", "Tarihî yapıların taşlarını almak yapıya zarar verir ve yasaktır. Diğer davranışlar mirası korumaya yöneliktir. Cevap D.",
           {"A": "Kurallara uymak mirası korur.", "B": "Çöpü kutuya atmak çevreyi korur.", "C": "Gelenekleri yaşatmak somut olmayan mirası korur."}, kok_tipi="olumsuz"))

G[f"{T}_13"] = kavram("Ortak miras", [("Somut", "Kale, köprü"), ("Somut olmayan", "Masal, ebru"), ("Neden önemli?", "Geçmişi tanıtır"), ("Nasıl korunur?", "Tanıtım ürünleri")])
S.append(Q("Görselde bir öğrencinin ortak mirasla ilgili hazırladığı kavram haritası verilmiştir. Öğrenci, haritasına \"Hıdrellez şenlikleri\" ifadesini de eklemek istemektedir.\n\nBu ifade kavram haritasının hangi dalına eklenmelidir?",
           ["Somut olmayan", "Somut", "Neden önemli?", "Nasıl korunur?"], "A", "orta", "Tip3f", "görselli + tamamlama", "şema", f"gorseller/{T}_13.svg", "a",
           "Şenlik ve kutlamalar somut olmayan kültürel mirastır.", "Hıdrellez, baharın gelişini kutlayan bir gelenektir. Gelenek ve şenlikler somut olmayan kültürel mirastır. Cevap A.",
           {"B": "Somut dalında yapılar vardır.", "C": "Bu dal önemle ilgili çıkarımları içerir.", "D": "Bu dal koruma yollarını içerir."}, cizim=cz("kavram haritası", "Ortak miras", "kod (svg)")))

S.append(Q("Kaan, ilindeki tarihî bir taş köprünün bazı taşlarının düştüğünü ve köprünün bakımsız kaldığını fark etmiştir.\n\nKaan'ın bu durumda yapması gereken en uygun davranış aşağıdakilerden hangisidir?",
           ["Düşen taşları alıp evinde saklamak", "Durumu belediyeye ya da ilgili kuruma bildirmek", "Köprüyü onarmak için kendi başına taş taşımak", "Köprüyü bir daha hiç ziyaret etmemek"], "B", "kolay", "Tip3h", "bağlam + karar", "metin", None, "a",
           "Tarihî yapıların onarımı uzman kurumlar tarafından yapılır.", "Tarihî köprünün aslına uygun onarılması için durumun ilgili kurumlara bildirilmesi gerekir. Taşları almak ya da kendi başına onarmaya çalışmak köprüye zarar verebilir. Cevap B.",
           {"A": "Taşları almak köprüye zarar verir.", "C": "Onarımı uzmanlar yapmalıdır.", "D": "Bu davranış mirası korumaz."}))

yaz_set(KAZ, T, BAS + "Test 03", OC, S, G)
