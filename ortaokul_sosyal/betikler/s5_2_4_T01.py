from s5_2_4_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = harita("V01", bant={0: "Türkiye ve kara sınırı komşuları"})
S.append(Q("Haritada Türkiye ve Türkiye'ye kara sınırı olan komşu devletler renkli olarak gösterilmiştir.\n\nHaritaya göre Türkiye'nin kuzeydoğusunda yer alan ve Karadeniz'e kıyısı olan kara komşumuz hangisidir?",
           ["Bulgaristan", "Gürcistan", "Ermenistan", "İran"], "B", "kolay", "Tip4a", "görselli + yön", "harita", f"gorseller/{T}_01.svg", "b",
           "Komşu devletlerin konumu yön kavramlarıyla ifade edilir.", "Pusulaya göre kuzeydoğuda pembe ve mor renkli iki komşu vardır. Bunlardan Karadeniz'e kıyısı olan pembe renkli Gürcistan'dır. Cevap B.",
           {"A": "Bulgaristan Karadeniz kıyısındadır ama kuzeybatıdadır.", "C": "Ermenistan'ın denize kıyısı yoktur.", "D": "İran doğudadır ve Karadeniz'e kıyısı yoktur."}, cizim=cz("harita", "Türkiye ve 8 kara komşusu (V01)")))

G[f"{T}_02"] = vv("V04", bant={0: "Zeynep", 1: "Emre", 2: "Öğretmen"})
S.append(Q("Görselde Zeynep ve Emre, okul kütüphanesinde Türkiye'nin kara sınırı komşularını araştırmaktadır. Emre'nin masasında bir küre bulunmaktadır.\n\nEmre, aşağıdaki bilgilerden hangisini bulmak için küreden yararlanabilir?",
           ["Gürcistan'ın Türkiye'ye göre hangi yönde olduğu", "Bulgaristan'da hangi dilin konuşulduğu", "İran'ın başkentinde kaç kişinin yaşadığı", "Irak'ta en çok hangi ürünlerin yetiştirildiği"], "A", "kolay", "Tip3k", "görselli + kaynak seçimi", "resim", f"gorseller/{T}_02.svg", "a",
           "Küre ve haritalar ülkelerin yerini, yönünü ve komşuluklarını gösterir.", "Küre üzerinde ülkelerin yerleri ve birbirlerine göre konumları görülür. Dil, nüfus ve tarım ürünleri ise ansiklopedi veya güvenilir internet sitelerinden öğrenilir. Cevap A.",
           {"B": "Dil bilgisi kürede yer almaz.", "C": "Nüfus bilgisi kürede yer almaz.", "D": "Tarım ürünleri kürede gösterilmez."}, cizim=cz("sahne", "Kütüphanede araştırma (V04)")))

G[f"{T}_03"] = vv("V05", isaret=N05)
S.append(Q("Görselde bilgi toplamak için kullanılabilecek bazı kaynaklar numaralandırılmıştır.\n\nSelin, Türkiye ile İran arasındaki bir sınır kapısında geçen hafta yaşanan yoğunlukla ilgili haberleri okumak istemektedir. Selin için en uygun kaynaklar hangileridir?",
           ["1 ve 6", "2 ve 5", "3 ve 4", "5 ve 6"], "C", "orta", "Tip4c", "görselli + bağlam", "resim", f"gorseller/{T}_03.svg", "a",
           "Güncel olaylarla ilgili bilgiler gazete ve haber sitelerinde bulunur.", "Geçen haftaki bir olay güncel bir bilgidir. Güncel haberler tablet ile girilen haber sitelerinde (3) ve gazetede (4) yer alır. Küre, harita, ansiklopedi ve eski kitap güncel olayları içermez. Cevap C.",
           {"A": "Küre ve harita konum gösterir, haber içermez.", "B": "Ansiklopedi ve eski kitap güncel olayları içermez.", "D": "Eski kitap ve harita rulosu güncel değildir."}, cizim=cz("6 kart", "Kaynak türleri (V05)")))

G[f"{T}_04"] = vv("V08", isaret=N08)
S.append(Q("Görselin üst kısmında Türkiye'nin dört kara sınırı komşusunun şekilleri numaralandırılmış, haritada ise bu ülkelerin yerleri harflerle gösterilmiştir.\n\nNumaralı şekiller ile haritadaki harflerin eşleştirilmesi aşağıdakilerin hangisinde doğru verilmiştir?",
           ["1-L, 2-M, 3-N, 4-K", "1-N, 2-K, 3-L, 4-M", "1-K, 2-L, 3-M, 4-N", "1-N, 2-M, 3-L, 4-K"], "D", "orta", "Tip2a", "görselli + eşleştirme", "harita", f"gorseller/{T}_04.svg", "b",
           "Ülkelerin haritadaki şekilleri, yerlerini bulmada ipucu verir.", "1 Gürcistan'dır, kuzeydoğudaki N'dedir. 2 Suriye'dir, güneydeki M'dedir. 3 Bulgaristan'dır, kuzeybatıdaki L'dedir. 4 İran'dır, güneydoğudaki K'dedir. Cevap D.",
           {"A": "Gürcistan kuzeydoğudadır, L değildir.", "B": "Suriye güneydedir, K değildir.", "C": "Hiçbir eşleşme doğru değildir."}, cizim=cz("eşleştirme", "Silüet ve harita (V08)")))

G[f"{T}_05"] = vv("V12")
S.append(Q("Görselde bir öğrencinin komşu ülkeler hakkında bilgi toplarken izlediği adımlar simgelerle sırasıyla gösterilmiştir.\n\nBuna göre onay işaretiyle gösterilen 3. adımda yapılan iş aşağıdakilerden hangisidir?",
           ["Bulduğu bilgiyi başka bir kaynakla karşılaştırmak", "Hangi kaynaklara bakacağına karar vermek", "Bilgileri defterine tablo hâlinde yazmak", "Kütüphanede ülkelerle ilgili kitapları aramak"], "A", "kolay", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_05.svg", "c",
           "Bilgi toplama; kaynak belirleme, bilgiyi bulma, doğrulama ve kaydetme adımlarıyla yapılır.", "1. adımda kitaplar (kaynak belirleme), 2. adımda büyüteç (bilgiyi bulma), 3. adımda onay işareti (doğrulama), 4. adımda defter (kaydetme) vardır. Doğrulama, bilgiyi başka kaynakla karşılaştırmaktır. Cevap A.",
           {"B": "Bu iş 1. adımdır.", "C": "Bu iş 4. adımdır.", "D": "Bu iş 2. adımdır."}, cizim=cz("akış", "Bilgi toplama adımları (V12)")))

G[f"{T}_06"] = harita("V15", isaret=N5, bant={0: "Bazı sınır illerimiz"})
S.append(Q("Haritada Türkiye'nin sınır illerinden bazıları numaralandırılmıştır.\n\nBir öğrenci, aynı anda üç farklı devlete kara sınırı olan ilimizi araştırmaktadır. Bu il haritada hangi numarayla gösterilmiştir?",
           ["1", "2", "3", "4"], "C", "orta", "Tip4b", "görselli + harita okuma", "harita", f"gorseller/{T}_06.svg", "b",
           "Bazı sınır illerimiz birden fazla komşu devlete sınırdır.", "3 numaralı il Iğdır'dır. Iğdır; Ermenistan, Azerbaycan'a bağlı Nahçıvan ve İran ile sınırdır. Edirne (1) iki devlete, Artvin (2) bir devlete, Hakkari (4) iki devlete sınırdır. Cevap C.",
           {"A": "Edirne yalnızca Yunanistan ve Bulgaristan ile sınırdır.", "B": "Artvin yalnızca Gürcistan ile sınırdır.", "D": "Hakkari yalnızca İran ve Irak ile sınırdır."}, cizim=cz("harita", "Sınır illeri (V15)")))

G[f"{T}_07"] = vv("V17", bant={0: ["Başkenti: Atina", "Kıyısı: Ege Denizi"], 1: ["Başkenti: Sofya", "Kıyısı: Karadeniz"], 2: ["Başkenti: Bakü", "Kıyısı: Karadeniz"]}, zemin={0, 1, 2})
S.append(Q("Görselde Arda'nın üç komşu ülke hakkında defterine aldığı notlar verilmiştir. Arda notlarını bir atlasla karşılaştırınca bir bilginin yanlış olduğunu fark etmiştir.\n\nYanlış bilginin hangi ülkeyle ilgili olduğu ve bu bilginin doğrusu aşağıdakilerin hangisinde birlikte verilmiştir?",
           [["Yunanistan", "Başkenti Selanik'tir."], ["Gürcistan", "Başkenti Tiflis'tir."], ["Bulgaristan", "Kıyısı Ege Denizi'dir."], ["Gürcistan", "Kıyısı Hazar Denizi'dir."]], "B", "zor", "Tip3d", "görselli + düzeltme + sütunlu", "belge", f"gorseller/{T}_07.svg", "c",
           "Kaydedilen bilgiler güvenilir bir kaynakla karşılaştırılarak doğrulanır.", "Şekillerden ilki Yunanistan, ikincisi Bulgaristan, üçüncüsü Gürcistan'dır. Gürcistan'ın başkenti Bakü değil Tiflis'tir; Bakü, Azerbaycan'ın başkentidir. Cevap B.",
           {"A": "Yunanistan'ın başkenti Atina'dır, not doğrudur.", "C": "Bulgaristan Karadeniz kıyısındadır, not doğrudur.", "D": "Gürcistan Karadeniz kıyısındadır, not doğrudur."}, sutun=["Ülke", "Doğrusu"], cizim=cz("defter", "Ülke notları (V17)")))

G[f"{T}_08"] = tablo_svg(["Kaynak", "Yazan / yayımlayan", "Tarih"], [["Bir sosyal medya paylaşımı", "Belli değil", "Belli değil"], ["Eski bir ansiklopedi", "Bir yayınevi", "1995"], ["Bir forum yorumu", "Takma adlı bir kişi", "2025"], ["Bir bakanlığın internet sitesi", "Resmî kurum", "2026"]], genis=[400, 330, 220], ust="Duru'nun bulduğu kaynaklar")
S.append(Q("Tabloda Duru'nun komşu ülkelerin güncel nüfusunu araştırırken bulduğu kaynaklar verilmiştir.\n\nDuru'nun araştırması için en güvenilir kaynak aşağıdakilerden hangisidir?",
           ["Sosyal medya paylaşımı", "Eski ansiklopedi", "Forum yorumu", "Bakanlığın internet sitesi"], "D", "kolay", "Tip5d", "tablolu + bağlam", "tablo", f"gorseller/{T}_08.svg", "a",
           "Güvenilir kaynağın yazarı belli ve bilgileri günceldir.", "Bakanlığın internet sitesi resmî bir kurum tarafından yayımlanmıştır ve günceldir. Sosyal medya ve forum yorumlarında yazan kişi belli değildir; ansiklopedi ise eskidir ve nüfus bilgisi değişmiş olabilir. Cevap D.",
           {"A": "Yazanı ve tarihi belli değildir.", "B": "Nüfus değişir; 1995 bilgisi güncel değildir.", "C": "Takma adlı bir kişinin yorumu güvenilir değildir."}, cizim=cz("tablo", "Kaynak güvenilirliği", "kod (svg)")))

G[f"{T}_09"] = sutun_grafik("5-A sınıfının bilgi topladığı kaynaklar", ["Ansiklopedi", "İnternet sitesi", "Atlas", "Aile büyükleri"], [6, 10, 4, 5], eksen="Öğrenci sayısı", ymax=12, adim=2)
S.append(Q("Grafikte 5-A sınıfındaki öğrencilerin komşu ülkeler hakkında bilgi toplarken kullandıkları kaynaklar verilmiştir. Her öğrenci yalnızca bir kaynak kullanmıştır.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Basılı kaynak (ansiklopedi ve atlas) kullanan öğrenci sayısı, aile büyüklerinden bilgi alanların iki katıdır.", "İnternet sitesi kullanan öğrenci sayısı, diğer kaynakları kullananların toplamından fazladır.", "Atlas kullanan öğrenci sayısı, ansiklopedi kullananların yarısından azdır.", "Sınıfta toplam 30 öğrenci vardır."], "A", "zor", "Tip5c", "grafikli + çözüm", "grafik", f"gorseller/{T}_09.svg", "b",
           "Grafikteki değerler karşılaştırılarak sonuç çıkarılır.", "Ansiklopedi (6) ve atlas (4) toplam 10 öğrencidir; aile büyükleri 5 öğrencidir. 10, 5'in iki katıdır. İnternet (10), diğerlerinin toplamından (15) azdır. Atlas (4), ansiklopedinin yarısından (3) fazladır. Sınıf 25 kişidir. Cevap A.",
           {"B": "10 < 6 + 4 + 5 = 15.", "C": "4, 3'ten fazladır.", "D": "6 + 10 + 4 + 5 = 25."}, cizim=cz("sütun grafiği", "6-10-4-5", "kod (svg)")))

S.append(Q("Duru, Bulgaristan'ın başkentinin Sofya olduğunu bir internet sitesinde okumuştur. Duru bu bilgiyi doğrulamak için aşağıdakileri düşünmüştür:\n\nI. Bir atlasta Bulgaristan'ın başkentine bakmak\nII. Aynı internet sitesini bir kez daha okumak\nIII. Okul kütüphanesindeki ansiklopedide Bulgaristan maddesini incelemek\n\nDuru'nun bu düşüncelerinden hangileri bilgiyi doğrulamaya yöneliktir?",
           ["Yalnız I", "Yalnız II", "I ve III", "I, II ve III"], "C", "orta", "Tip1", "öncüllü + bağlam", "metin", None, "c",
           "Bir bilgi, farklı ve güvenilir kaynaklarla karşılaştırılarak doğrulanır.", "Atlas (I) ve ansiklopedi (III) farklı kaynaklardır; bilgiyi karşılaştırmayı sağlar. Aynı siteyi tekrar okumak (II) yeni bir kaynak değildir, bilgiyi doğrulamaz. Cevap C.",
           {"A": "III de farklı bir kaynaktır.", "B": "Aynı kaynağı tekrar okumak doğrulama değildir.", "D": "II doğrulama sağlamaz."}))

S.append(Q("Bir öğrenci grubu, komşu ülkeler hakkında topladıkları bilgileri kaydetmek istemektedir.\n\nAşağıdakilerden hangisi bilgilerin kaydedilmesine örnektir?",
           ["Komşu ülkeleri araştırmak için hangi kitaplara ve internet sitelerine bakılacağını öğretmene sorup öğrenmek", "Ülkelerin başkent ve dillerini bir tabloya yazıp altına kaynaklarının adını not etmek", "Kütüphanedeki atlasta Ermenistan'ın denize kıyısı olup olmadığını aramak", "İnternetten öğrenilen başkent bilgisini okul kütüphanesindeki ansiklopedide yazan bilgiyle karşılaştırmak"], "B", "orta", "Tip3c", "uzun şıklı + bağlam", "metin", None, "ç",
           "Toplanan bilgiler düzenli olarak yazılır ve kaynakları belirtilir.", "Bilgileri tabloya yazıp kaynakların adını not etmek kaydetmedir. Diğer seçenekler sırasıyla kaynak belirleme, bilgiyi bulma ve doğrulama aşamalarıdır. Cevap B.",
           {"A": "Bu, kaynak belirleme aşamasıdır.", "C": "Bu, bilgiyi bulma aşamasıdır.", "D": "Bu, doğrulama aşamasıdır."}))

S.append(Q("Ceren, komşu ülkeler hakkında bir araştırma ödevi hazırlamaktadır.\n\nCeren'in bilgileri kaydederken aşağıdakilerden hangisini yapması YANLIŞ olur?",
           ["Bilgileri ülke ülke ayrı başlıklar altında yazmak", "Her bilginin hangi kaynaktan alındığını not etmek", "Kısa ve anlaşılır cümlelerle yazmak", "Bir internet sitesindeki yazıyı kaynağını belirtmeden aynen kopyalamak"], "D", "kolay", "Tip3g", "olumsuz + bağlam", "metin", None, "ç",
           "Başkasına ait bilgiler kaynağı belirtilerek kullanılır.", "Bir yazıyı kaynağını belirtmeden kopyalamak, emeğe saygısızlıktır ve doğru değildir. Diğer davranışlar kaydetmeyi düzenli ve güvenilir kılar. Cevap D.",
           {"A": "Bilgileri düzenli yazmak doğrudur.", "B": "Kaynağı not etmek doğrudur.", "C": "Anlaşılır yazmak doğrudur."}, kok_tipi="olumsuz"))

G[f"{T}_13"] = balonlar([("Elif", "Ermenistan'ın denize kıyısı olmadığını atlasta gördüm, sonra bir haritada da kontrol ettim.", dict(kiz=True)), ("Can", "Komşularımızı araştırmak için kütüphaneden üç kitap seçtim.", dict(kiz=False)), ("Defne", "Bulduğum bilgileri ülke ülke bir tabloya yazdım.", dict(kiz=True))])
S.append(Q("Görselde üç öğrencinin komşu ülkeler hakkında bilgi toplarken yaptıklarını anlattığı konuşmalar verilmiştir.\n\nÖğrencilerin yaptıkları işler ile bilgi toplama aşamalarının eşleştirilmesi aşağıdakilerin hangisinde doğru verilmiştir?",
           [["Doğrulama", "Kaynak belirleme", "Kaydetme"], ["Kaydetme", "Bilgiyi bulma", "Doğrulama"], ["Kaynak belirleme", "Doğrulama", "Kaydetme"], ["Doğrulama", "Kaydetme", "Kaynak belirleme"]], "A", "orta", "Tip2c", "görselli + eşleştirme + sütunlu", "konuşma", f"gorseller/{T}_13.svg", "c",
           "Bilgi toplama; kaynak belirleme, bulma, doğrulama ve kaydetme aşamalarından oluşur.", "Elif bilgiyi ikinci bir kaynakla kontrol etmiştir (doğrulama). Can hangi kitaplara bakacağını seçmiştir (kaynak belirleme). Defne bilgileri tabloya yazmıştır (kaydetme). Cevap A.",
           {"B": "Elif'in yaptığı kontrol etmektir, kaydetme değildir.", "C": "Can kaynak seçmiştir, doğrulama yapmamıştır.", "D": "Can kaydetme yapmamıştır."}, sutun=["Elif", "Can", "Defne"], cizim=cz("konuşma balonları", "Üç öğrenci", "kod (svg)")))

S.append(Q("Kaan, \"Azerbaycan ile kara sınırımız var mı?\" sorusunu araştırmıştır. Bir kaynakta \"yok\", başka bir kaynakta \"var\" yazdığını görmüştür. Bunun üzerine bir atlas incelemiş ve Türkiye'nin Azerbaycan'a bağlı Nahçıvan ile kısa bir kara sınırı olduğunu öğrenmiştir.\n\nKaan'ın yaşadığı bu durumdan çıkarılabilecek en doğru sonuç aşağıdakilerden hangisidir?",
           ["Atlaslar her zaman yalnızca eski bilgileri içerir.", "Bir bilgi tek kaynaktan alınmamalı, farklı kaynaklarla karşılaştırılmalıdır.", "Kısa sınırları olan ülkeler komşu sayılmaz.", "İki kaynak farklı bilgi verirse araştırmadan vazgeçilmelidir."], "B", "orta", "Tip3j", "bağlam + sonuç çıkarma", "metin", None, "c",
           "Kaynaklar arasında çelişki olduğunda üçüncü bir güvenilir kaynağa başvurulur.", "Kaan iki kaynağın farklı bilgi verdiğini görünce üçüncü bir kaynağa bakmış ve doğru bilgiye ulaşmıştır. Bu, bilgilerin farklı kaynaklarla doğrulanması gerektiğini gösterir. Cevap B.",
           {"A": "Kaan doğru bilgiyi atlastan öğrenmiştir.", "C": "Sınırın kısa olması komşuluğu değiştirmez.", "D": "Kaan vazgeçmemiş, doğru bilgiye ulaşmıştır."}))

yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
