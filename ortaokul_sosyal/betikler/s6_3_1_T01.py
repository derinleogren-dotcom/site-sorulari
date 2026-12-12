from s6_3_1_ortak import *
G = {}; S = []; T = "T01"

G[f"{T}_01"] = vv("V01", isaret=N(3), bant={0: ""})
S.append(Q("Haritada Türklerin anayurdu Türkistan sarı renkle gösterilmiş, oklar Türklerin göç yönlerini, kırmızı nokta ise Orhun Vadisi'ni göstermektedir. Bazı yerler numaralandırılmıştır.\n\nTürklerin anayurtlarından göç ederek yeni yurt edindiği ve bugün Türkiye'nin bulunduğu yer hangisiyle gösterilmiştir?",
           ["2", "1", "3", "Kırmızı nokta"], "A", "kolay", "Tip2b", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "c",
           "Türkler anayurtları Türkistan'dan batıya doğru göç ederek Anadolu'yu yurt edinmiştir.", "Oklar Türkistan'dan batıya, turuncu renkli Anadolu'ya uzanır. 2 numara Anadolu'dur. Cevap A.",
           {"B": "1 numara Türkistan'ın içindedir; anayurttur.", "C": "3 numara da Türkistan'ın içindedir.", "D": "Kırmızı nokta Orhun Vadisi'dir; Kök Türk yazıtlarının bulunduğu yerdir."}, cizim=cz("harita", "Anayurt ve göç (V01)")))

G[f"{T}_02"] = v02_adlar(["Zeynep", "Ali"])
S.append(Q("Görselde Zeynep ve Ali, Kök Türklerden kalan yazıtlı bir taş anıtın önünde durmaktadır.\n\nBu anıta bakarak Kök Türklerle ilgili aşağıdaki çıkarımlardan hangisi yapılabilir?",
           ["Kök Türkler yazı kullanmıştır.", "Kök Türkler kâğıda kitap basmıştır.", "Kök Türkler yerleşik hayata geçen ilk Türk devletidir.", "Kök Türkler yazılarını yalnızca kâğıda yazmıştır."], "A", "kolay", "Tip3b", "görselli + çıkarım", "resim", f"gorseller/{T}_02.svg", "d",
           "Yazıtlar, onları diken toplumun yazı kullandığını gösterir.", "Taşın üzerindeki işaretler bir yazıdır; bu, Kök Türklerin yazı kullandığını gösterir. Cevap A.",
           {"B": "Kâğıda baskı yapan Uygurlardır; taş anıt bunu göstermez.", "C": "Yerleşik hayata geçen ilk Türk devleti Uygurlardır.", "D": "Görseldeki yazılar taşa kazınmıştır."}, cizim=cz("sahne", "Yazıtlı taş (V02)")))

G[f"{T}_03"] = vv("V04", bant={0: "1", 1: "10", 2: "100"})
S.append(Q("Asya Hun hükümdarı Mete Han, orduyu onlu sisteme göre düzenlemiştir. Görselde bu düzenin ilk basamakları gösterilmiştir: 1 komutana 10 birlik, her birliğe 10 asker bağlıdır. Sağdaki sayılar her basamaktaki toplam sayıyı gösterir; her basamakta sayı 10 katına çıkar.\n\nBu düzen aynı biçimde bir basamak daha sürdürülürse en alttaki boş kutuya yazılacak asker sayısı kaç olur?",
           ["1000", "110", "200", "10000"], "A", "orta", "Tip5c", "görselli + örüntü", "şema", f"gorseller/{T}_03.svg", "d",
           "Onlu sistemde her basamak bir öncekinin 10 katıdır.", "Basamaklar 1, 10, 100 biçiminde 10'ar kat artmaktadır. Bir sonraki basamak 100 × 10 = 1000'dir. Cevap A.",
           {"B": "100'e 10 eklenmiştir; basamaklar toplanarak değil, 10 ile çarpılarak artar.", "C": "100 iki katına çıkarılmıştır.", "D": "Bir basamak fazla ilerlenmiştir."}, cizim=cz("şema", "Onlu sistem (V04)")))

G[f"{T}_04"] = vv("V05", isaret={0: "K", 3: "L", 5: "M", 7: "N"})
S.append(Q("Görselde Türklerin kullandığı 12 hayvanlı takvim gösterilmiştir. Takvim en üstte sağdaki dilimden başlar ve saat yönünde ilerler. Hayvanların sırası şöyledir:\n\nsıçan, sığır, pars, tavşan, ejderha, yılan, at, koyun, maymun, tavuk, köpek, domuz\n\n\"At\" hangi harfle gösterilen dilime yazılmalıdır?",
           ["M", "K", "L", "N"], "A", "orta", "Tip2c", "görselli + sıralama", "çark", f"gorseller/{T}_04.svg", "c",
           "12 hayvanlı takvimde hayvanlar belirli bir sırayla yer alır.", "At sıradaki 7. hayvandır. Saat yönünde sayıldığında 7. dilim M harfiyle gösterilmiştir; hemen ardından koyun gelir. Cevap A.",
           {"B": "K ilk dilimdir; sıçan gelir.", "C": "L beşinci dilimdir; ejderha gelir.", "D": "N son dilimdir; domuz gelir."}, cizim=cz("takvim çarkı", "12 hayvanlı takvim (V05)")))

G[f"{T}_05"] = vv("V08", bant={0: "MÖ 220", 1: "Asya Hun", 2: "552", 3: "Kök Türk", 4: "744", 5: "Uygur"})
S.append(Q("Görseldeki zaman şeridinde Türkistan'da kurulan ilk Türk devletleri, kuruluş yılları ve her devleti temsil eden birer simgeyle gösterilmiştir.\n\nUygur Devleti için kitap simgesinin seçilmesinin nedeni aşağıdakilerden hangisidir?",
           ["Uygurların tahta baskıyla eser basması", "Uygurların otağlarda oturması", "Uygurların yazıtları taşlara kazıması", "Uygurların onlu ordu düzeni kurması"], "A", "orta", "Tip3j", "görselli + neden", "şema", f"gorseller/{T}_05.svg", "d",
           "Uygurlar matbaa (tahta baskı) kullanmış ve yazılı eserler üretmiştir.", "Uygurlar tahta baskı kalıplarıyla kâğıda baskı yapmış, kitaplar ve kütüphaneler oluşturmuştur. Kitap simgesi bu katkıyı temsil eder. Cevap A.",
           {"B": "Uygurlar yerleşik hayata geçmiştir; otağ Asya Hun simgesidir.", "C": "Orhun Yazıtları Kök Türklere aittir.", "D": "Onlu sistem Asya Hunlarına aittir."}, cizim=cz("zaman şeridi", "İlk Türk devletleri (V08)")))

G[f"{T}_06"] = tablo_svg(["No", "Devlet", "Selin'in yazdığı katkı"], [["1", "Asya Hun", "Orduyu onlu sisteme göre düzenlemiştir."], ["2", "Kök Türk", "Orhun Yazıtlarını dikmiştir."], ["3", "Uygur", "Tahta baskıyla kâğıda yazı basmıştır."], ["4", "Kök Türk", "Yerleşik hayata geçen ilk Türk devletidir."]], genis=[80, 220, 700], ust="Selin'in tablosu")
S.append(Q("Selin, Türkistan'da kurulan ilk Türk devletlerinin katkılarıyla ilgili bir tablo hazırlamıştır.\n\nSelin topladığı bilgilerin doğruluğunu değerlendirdiğinde hangi satırı düzeltmelidir?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_06.svg", "ç",
           "Yerleşik hayata geçen ilk Türk devleti Uygurlardır.", "Yerleşik hayata geçen ilk Türk devleti Kök Türkler değil Uygurlardır; 4. satır düzeltilmelidir. Cevap A.",
           {"B": "Onlu sistem Asya Hunlarına aittir; satır doğrudur.", "C": "Orhun Yazıtlarını Kök Türkler dikmiştir.", "D": "Uygurlar tahta baskı kullanmıştır."}, cizim=cz("tablo", "Katkılar", "kod (svg)")))

S.append(Q("Uygur Devleti ile ilgili şu ifadeler verilmiştir:\n\nI. Yerleşik hayata geçen ilk Türk devletidir.\nII. Tahta baskı tekniğiyle kâğıda yazı basmıştır.\nIII. \"Türk\" adını devlet adı olarak kullanan ilk Türk devletidir.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "Yalnız II", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "c",
           "Uygurlar yerleşik hayata geçmiş ve matbaayı kullanmıştır.", "Uygurlar yerleşik hayata geçen ilk Türk devletidir (I) ve tahta baskı kullanmıştır (II). \"Türk\" adını devlet adı olarak ilk kullanan Kök Türklerdir (III yanlış). Cevap C.",
           {"A": "II de doğrudur.", "B": "I de doğrudur.", "D": "III Kök Türklere aittir."}))

S.append(Q("Asya Hun Devleti, Türkistan'da kurulan ilk Türk devletlerindendir.\n\nAsya Hun Devleti ile ilgili aşağıdakilerden hangisi söylenemez?",
           ["Orhun Yazıtlarını diktirmiştir.", "Orduyu onlu sisteme göre düzenlemiştir.", "Mete Han döneminde güçlenmiştir.", "Devlet işlerini kurultayda görüşmüştür."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "ç",
           "Orhun Yazıtları Kök Türklere aittir.", "Orhun Yazıtlarını Kök Türkler diktirmiştir; Asya Hunlarıyla ilgili değildir. Cevap A.",
           {"B": "Onlu sistem Mete Han döneminde kurulmuştur.", "C": "Asya Hunları Mete Han döneminde en güçlü dönemini yaşamıştır.", "D": "Kurultay ilk Türk devletlerinin ortak meclisidir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Emre", "Orhun Yazıtları'nı çok merak ediyorum. Önce kaynaklara bakarak cevabını arayacağım bir soru yazacağım.", dict(kiz=False, giysi=PAL[2], sac=0))])
S.append(Q("Görselde Emre, merak ettiği konuyu araştırmaya başlamaktadır.\n\nEmre'nin kaynaklara dayanarak cevabını arayabileceği en uygun soru aşağıdakilerden hangisidir?",
           ["Orhun Yazıtları'nda hangi olaylar anlatılmaktadır?", "Uygurlar tahta baskıyı nasıl kullanmıştır?", "Kök Türkler yazıyı neden hiç kullanmamıştır?", "Orhun Yazıtları'nı görmek bana iyi gelir mi?"], "A", "orta", "Tip3k", "görselli + soru sorma", "konuşma", f"gorseller/{T}_09.svg", "b",
           "İyi bir araştırma sorusu merak edilen konuyla ilgilidir, kaynaklarla cevaplanabilir ve yanlış bir varsayım içermez.", "A, Emre'nin merak ettiği konuyla ilgilidir ve kaynaklardan cevaplanabilir. Cevap A.",
           {"B": "Soru Emre'nin merak ettiği konuyla ilgili değildir.", "C": "Soru yanlış bir varsayıma dayanır; Kök Türkler yazı kullanmıştır.", "D": "Soru kişisel bir duyguyu sorar; kaynaklardan cevaplanamaz."}, cizim=cz("konuşma balonu", "Merak", "kod (svg)")))

S.append(Q("Kök Türkler, devletlerinin tarihini ve önemli olayları taşlara kazınmış yazıtlarla anlatmıştır. Bu yazıtlar bugün Kök Türkler hakkındaki en önemli kaynaklardandır.\n\nKök Türkler bu yazıtları dikmeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Kök Türk dönemine ait bilgilerin daha çok başka milletlerin kaynaklarına dayanması", "Kök Türk Devleti'nin hiç kurulmamış olması", "Türkçenin günümüzde hiç konuşulmaması", "Uygurların tahta baskıyı daha önce kullanması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "d",
           "Bir toplumun kendi yazılı kaynakları, onun tarihini kendi bakış açısıyla öğrenmemizi sağlar.", "Yazıtlar olmasaydı Kök Türklerin kendi anlattıkları elimizde olmaz, bilgiler daha çok Çin kaynakları gibi başka kaynaklara dayanırdı. Cevap A.",
           {"B": "Yazıtlar devletin kurulmasının nedeni değildir.", "C": "Türkçe yalnızca yazıtlar sayesinde yaşamamıştır.", "D": "Yazıtların olmaması Uygur matbaasını etkilemez."}))

S.append(Q("İlk Türk devletlerinde devlet işleri kurultay adı verilen mecliste görüşülürdü.\n\nKurultayın medeniyetimize katkısını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Önemli kararların danışılarak alınması geleneği, günümüzde kararların mecliste görüşülerek alınmasına benzer bir anlayışın temellerindendir.", "Kurultayda alınan kararlar yazılı bir anayasaya dayanırdı; bu gelenek günümüz anayasalarının ilk örneği olarak kabul edilir.", "Kurultay daha çok bayram ve şölenlerin düzenlendiği bir toplantıydı; bu gelenek günümüzdeki halk festivallerinin temelini oluşturur.", "Kurultayda ordunun birlikleri belirlenirdi; bu gelenek günümüz ordusundaki kademeli birlik düzeninin temelini oluşturur."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "d",
           "Kurultay, ilk Türk devletlerinde danışma ve karar meclisidir.", "Kurultayda devlet işleri danışılarak görüşülürdü. Bu danışma geleneği, kararların mecliste görüşülerek alınması anlayışına benzer. Cevap A.",
           {"B": "İlk Türk devletlerinde yazısız hukuk (töre) vardı; yazılı anayasa yoktu.", "C": "Kurultayda şölenler de yapılırdı ama asıl işlevi devlet işlerinin görüşülmesidir.", "D": "Kademeli birlik düzeni onlu sistemin katkısıdır; kurultay bir meclistir."}))

S.append(Q("İlk Türk devletlerinde boy beylerinin katıldığı, savaş, barış ve hükümdarın belirlenmesi gibi önemli devlet işlerinin görüşüldüğü meclisin adı aşağıdakilerden hangisidir?",
           ["Kurultay", "Otağ", "Töre", "Balbal"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "c",
           "Kurultay, ilk Türk devletlerinde devlet meclisidir.", "Önemli devlet işlerinin görüşüldüğü meclise kurultay denir. Cevap A.",
           {"B": "Otağ hükümdar çadırıdır.", "C": "Töre yazısız hukuk kurallarıdır.", "D": "Balbal mezarlara dikilen taşlardır."}))

G[f"{T}_13"] = yatay_grafik("Öğrencilerin araştırmak istediği konular", ["Onlu sistem", "Orhun Yazıtları", "Uygur matbaası", "12 hayvanlı takvim"], [6, 9, 7, 4], eksen="Öğrenci sayısı", xmax=10, adim=2)
S.append(Q("Bir sınıftaki öğrenciler, ilk Türk devletleriyle ilgili en çok merak ettikleri konuyu seçmiştir. Grafikte sonuçlar verilmiştir.\n\nEn çok öğrencinin merak ettiği konu hangi devlete aittir?",
           ["Kök Türk", "Asya Hun", "Uygur", "Karahanlı"], "A", "orta", "Tip5a", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikteki en büyük değer bulunur ve konu ilgili devletle eşleştirilir.", "En çok öğrenci (9) Orhun Yazıtları'nı seçmiştir; Orhun Yazıtları Kök Türklere aittir. Cevap A.",
           {"B": "Onlu sistem (Asya Hun) 6 öğrenci tarafından seçilmiştir.", "C": "Uygur matbaası 7 öğrenci tarafından seçilmiştir.", "D": "Grafikte Karahanlılarla ilgili bir konu yoktur."}, cizim=cz("yatay çubuk grafik", "Merak edilen konular", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Merak ettiği konuyu belirler"), ("2", "Kaynaklara dayanarak soru sorar"), ("3", "?"), ("4", "Bilgilerin doğruluğunu değerlendirir")], yon='yatay')
S.append(Q("Görseldeki akışta bir öğrencinin ilk Türk devletlerini araştırırken izlediği adımlar gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Kaynaklardan bilgi toplar", "Çıkarım yapar", "Merak ettiği konuyu belirler", "Sonuçları sınıfa sunar"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "c",
           "Araştırma merak, soru, bilgi toplama ve değerlendirme adımlarıyla ilerler.", "Soru sorulduktan sonra kaynaklardan bilgi toplanır; ardından bu bilgilerin doğruluğu değerlendirilir. Cevap A.",
           {"B": "Çıkarım, bilgiler toplanıp değerlendirildikten sonra yapılır.", "C": "Konu ilk adımda belirlenmiştir.", "D": "Sonuçlar, bilgiler toplanıp değerlendirildikten sonra sunulur."}, cizim=cz("akış", "Araştırma adımları", "kod (svg)")))

anahtar_s(S, 3101, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 01", OC, S, G)
