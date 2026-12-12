from s6_2_3_ortak import *
G = {}; S = []; T = "T04"

G[f"{T}_01"] = vv("V01", isaret=N(6), bant={0: ""}, isaret_ok=V01_OK)
S.append(Q("Haritada Türkiye (1) ve bazı Türk devletleri numaralarla gösterilmiştir.\n\nTürkiye'ye Nahçıvan bölgesi üzerinden kara sınırı olan Türk devletinin numarası ve bu yakınlığın kolaylaştırdığı iş birliği aşağıdakilerin hangisinde birlikte verilmiştir?",
           ["2 · Kara yoluyla karşılıklı ziyaretler", "2 · Ortak para birimi kullanılması", "3 · Kara yoluyla karşılıklı ziyaretler", "6 · Ortak para birimi kullanılması"], "A", "orta", "Tip4b", "görselli + yorum", "harita", f"gorseller/{T}_01.svg", "b",
           "Coğrafi yakınlık karşılıklı ziyaretleri ve kültürel iş birliğini kolaylaştırır.", "2 numaralı ülke Azerbaycan'dır ve Türkiye ile kara sınırı vardır. Bu yakınlık kara yoluyla ziyaretleri kolaylaştırır. Cevap A.",
           {"B": "Numara doğrudur; ancak komşuluk ortak para birimi getirmez.", "C": "3 numara Kazakistan'dır; Türkiye ile kara sınırı yoktur.", "D": "6 numara Türkmenistan'dır; kara sınırı yoktur ve ortak para birimi de kullanılmaz."}, cizim=cz("harita", "Türk devletleri (V01)")))

G[f"{T}_02"] = vv("V04", isaret=N(6), bant={i: "" for i in range(6)})
S.append(Q("Görseldeki kartlarda Türk dünyasında ortak olan bazı kültür unsurları gösterilmiştir.\n\nKart numarası ve unsurun ilgili olduğu alan aşağıdakilerin hangisinde doğru eşleştirilmiştir?",
           ["4 · Edebiyat", "3 · El sanatı", "6 · Müzik", "5 · Konut"], "A", "orta", "Tip2c", "görselli + eşleştirme", "kart", f"gorseller/{T}_02.svg", "a",
           "Ortak kültür unsurları edebiyat, müzik, el sanatları ve yaşam biçimi gibi alanlara ayrılır.", "4 numaralı kartta eski bir kitap vardır; Dede Korkut hikâyeleri gibi ortak edebî eserleri temsil eder. Cevap A.",
           {"B": "3 numaralı kartta davul ve zurna vardır; müzikle ilgilidir.", "C": "6 numaralı kartta otağ vardır; konut ve yaşam biçimiyle ilgilidir.", "D": "5 numaralı kartta çay takımı vardır; konuk ağırlama geleneğiyle ilgilidir."}, cizim=cz("kartlar", "Ortak kültür unsurları (V04)")))

G[f"{T}_03"] = vv("V12", bant={0: "Fikir", 1: "Ortak kurul", 2: "Ortak ürün", 3: "Paylaşım"})
S.append(Q("Şemada bir kültürel iş birliğinin aşamaları gösterilmiştir. Türk devletlerinden uzmanlar, ortak bir \"Türk Dünyası Masalları\" kitabı hazırlayıp masalları radyoda okutmak istemektedir.\n\nBu çalışma şemaya uyarlanırsa 3. kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Masallar kitabının hazırlanıp basılması", "Ortak kitap fikrinin ortaya çıkması", "Masalların radyoda okunması", "Uzmanların bir kurulda toplanması"], "A", "orta", "Tip3e", "görselli + dönüştürme", "şema", f"gorseller/{T}_03.svg", "b",
           "Bir süreç, bağlamı korunarak yeni bir örneğe uyarlanabilir.", "3. kutu ortak ürün aşamasıdır; bu çalışmada ortak ürün masallar kitabıdır. Cevap A.",
           {"B": "Fikir 1. kutudur.", "C": "Paylaşım 4. kutudur.", "D": "Ortak kurul 2. kutudur."}, cizim=cz("akış", "İş birliği aşamaları (V12)")))

G[f"{T}_04"] = v03_adlar(["Dede", "Ali", "Elif", "Anne"])
S.append(Q("Görselde bir aile parkta Nevruz'u kutlamaktadır. Dede, torunlarına Nevruz'un Türk dünyasının ortak bir bayramı olduğunu anlatmaktadır.\n\nDedenin bu bilgisini destekleyen kanıt aşağıdakilerden hangisidir?",
           ["Nevruz'un Azerbaycan, Kazakistan ve Kırgızistan'da da kutlanması", "Kutlamada ateş yakılıp davul ve zurna çalınması", "Ailenin kutlamaya hep birlikte katılması", "Kutlamanın hafta sonu yapılması"], "A", "orta", "Tip4d", "görselli + değerlendirme", "resim", f"gorseller/{T}_04.svg", "a",
           "Bir bilginin doğruluğu ilgili kanıtlarla desteklenir.", "Bir bayramın ortak olduğunu göstermek için başka Türk devletlerinde de kutlandığını göstermek gerekir. Cevap A.",
           {"B": "Bu, Nevruz'un nasıl kutlandığını gösterir; başka ülkelerde de kutlandığını göstermez.", "C": "Ailenin katılması bayramın başka ülkelerde kutlandığını göstermez.", "D": "Kutlama günü ortaklığı kanıtlamaz."}, cizim=cz("sahne", "Nevruz (V03)")))

G[f"{T}_05"] = tablo_svg(["No", "Öğrenci", "Yaptığı çalışma", "İş birliği alanı"], [["1", "Ada", "Kazak arkadaşıyla şiir dinletisi", "Sanat"], ["2", "Burak", "Türk dünyası haber bülteni", "Yayın"], ["3", "Nil", "Özbek arkadaşıyla dil kulübü", "Eğitim"], ["4", "Ege", "Azerbaycanlı arkadaşıyla halk dansı gösterisi", "Ekonomi"]], genis=[70, 160, 500, 270], ust="Kulüp çalışmaları")
S.append(Q("Tabloda Türk Dünyası Kulübü'ndeki öğrencilerin yaptığı çalışmalar ve bu çalışmaların ilgili olduğu iş birliği alanları verilmiştir.\n\nTablonun hangi satırında iş birliği alanı yanlış yazılmıştır?",
           ["4", "1", "2", "3"], "A", "orta", "Tip5b", "tablolu + hata bulma", "tablo", f"gorseller/{T}_05.svg", "a",
           "Halk dansı gösterisi sanat ve kültür alanındadır.", "Halk dansı gösterisi kültür ve sanat alanında bir çalışmadır; ekonomiyle ilgili değildir. Cevap A.",
           {"B": "Şiir dinletisi sanat alanındadır.", "C": "Haber bülteni yayın alanındadır.", "D": "Dil kulübü eğitim alanındadır."}, cizim=cz("tablo", "Kulüp çalışmaları", "kod (svg)")))

G[f"{T}_06"] = kartlar([("1", "Ortak film festivali", {}), ("2", "Petrol boru hattı", {}), ("3", "Öğrenci değişimi", {}), ("4", "Gümrük anlaşması", {}), ("5", "Ortak tiyatro gösterisi", {}), ("6", "Ticaret fuarı", {})], sutun=3, numara=False, baslik="İş birliği örnekleri")
S.append(Q("Görseldeki kartlarda Türkiye'nin Türk devletleriyle yaptığı farklı iş birliklerinden örnekler verilmiştir.\n\nKartlardan hangileri kültürel iş birliğine örnektir?",
           ["1, 3 ve 5", "2, 4 ve 6", "1, 2 ve 3", "3, 4 ve 5"], "A", "kolay", "Tip3g", "görselli + sınıflama", "kart", f"gorseller/{T}_06.svg", "a",
           "Kültürel iş birlikleri sanat, eğitim ve yayın gibi alanlardadır.", "Film festivali (1), öğrenci değişimi (3) ve tiyatro gösterisi (5) kültürel iş birliğidir. Boru hattı, gümrük ve ticaret fuarı ekonomik iş birliğidir. Cevap A.",
           {"B": "Bunlar ekonomik iş birlikleridir.", "C": "2 ekonomik iş birliğidir.", "D": "4 ekonomik iş birliğidir."}, cizim=cz("kartlar", "İş birliği türleri", "kod (svg)")))

S.append(Q("Bir öğrenci Türk dünyasıyla ilgili şu notları almıştır:\n\nI. Türk devletlerinde konuşulan dillerde pek çok ortak kelime vardır.\nII. Türk devletlerinin birçoğunda Nevruz kutlanır.\nIII. Türk devletlerinin yüzölçümleri birbirine eşittir.\n\nBu notlardan hangileri Türk dünyasında ortak bir kültür olduğunu gösteren kanıtlardır?",
           ["Yalnız I", "Yalnız III", "I ve II", "II ve III"], "C", "orta", "Tip1", "öncüllü + kanıt", "metin", None, "a",
           "Ortak dil ve ortak gelenekler ortak kültürün kanıtlarıdır.", "Ortak kelimeler (I) ve ortak bayram (II) ortak kültürü gösterir. Yüzölçümü kültürle ilgili değildir ve Türk devletlerinin yüzölçümleri eşit değildir (III). Cevap C.",
           {"A": "II de ortak kültürün kanıtıdır.", "B": "III hem yanlıştır hem de kültürle ilgili değildir.", "D": "III kültürle ilgili değildir."}))

S.append(Q("Türkiye'nin Türk dünyasıyla kültürel iş birlikleri çeşitli sonuçlar doğurmaktadır.\n\nAşağıdakilerden hangisi bu iş birliklerinin sonuçlarından biri DEĞİLDİR?",
           ["Ülkelerin sınırlarının birleşmesi", "Halkların birbirini daha iyi tanıması", "Ortak kültürel mirasın korunması", "Dostluk bağlarının güçlenmesi"], "A", "kolay", "Tip3a", "olumsuz + ilişki", "metin", None, "b",
           "Kültürel iş birlikleri tanışmayı, dostluğu ve ortak mirasın korunmasını sağlar.", "Kültürel iş birlikleri ülkelerin sınırlarını değiştirmez. Cevap A.",
           {"B": "İş birlikleri halkların birbirini tanımasını sağlar.", "C": "Ortak çalışmalar ortak mirasın korunmasını sağlar.", "D": "İş birlikleri dostluğu güçlendirir."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Burak", "2013 yılında Eskişehir Türkiye'nin başkenti oldu ve şehirde konserler verildi.", dict(giysi=PAL[0], sac=1))])
S.append(Q("Bir dergide şu bilgi yer almıştır: \"2013 yılında Eskişehir, Türk Dünyası Kültür Başkenti seçildi. Bu yıl boyunca şehirde Türk dünyasından gelen sanatçılar konserler verdi.\"\n\nGörselde Burak bu bilgiyi arkadaşlarına aktarmaktadır. Burak'ın aktarımındaki hata aşağıdakilerden hangisidir?",
           ["Kültür başkenti unvanını, ülkenin başkenti olarak değiştirmesi", "Bilginin ait olduğu yılı yanlış söylemesi", "Kültür başkenti seçilen şehrin adını yanlış söylemesi", "Şehirde verilen konserlerden söz etmesi"], "A", "orta", "Tip3h", "görselli + hata bulma", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Bir bilgi aktarılırken kavramlar değiştirilmemelidir.", "Eskişehir Türk Dünyası Kültür Başkenti seçilmiştir; Türkiye'nin başkenti Ankara'dır. Burak kavramı değiştirerek anlamı bozmuştur. Cevap A.",
           {"B": "Burak yılı doğru söylemiştir.", "C": "Burak şehrin adını doğru söylemiştir.", "D": "Konserler dergide de geçmektedir."}, cizim=cz("konuşma balonu", "Burak'ın aktarımı", "kod (svg)")))

S.append(Q("Dede Korkut hikâyeleri yüzyıllardır Türk dünyasında anlatılmakta ve ortak kültürün bir parçası olarak yaşatılmaktadır.\n\nBu hikâyeler unutulsaydı aşağıdakilerden hangisi beklenirdi?",
           ["Ortak kültürel mirasın zayıflaması", "Türk devletlerinin bütün ortak bayramlarının hemen ortadan kalkması", "Türk dünyasında ortak destan sayısının artması", "Türk devletleri arasındaki eğitim iş birliklerinin tamamen sona ermesi"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "b",
           "Ortak eserler kültürel mirası yaşatır.", "Dede Korkut hikâyeleri ortak mirasın parçasıdır; unutulsaydı ortak kültürel miras zayıflardı. Cevap A.",
           {"B": "Bayramlar hikâyelerden bağımsız olarak yaşayabilir; hepsi hemen ortadan kalkmaz.", "C": "Bir destan unutulursa ortak destan sayısı artmaz, azalır.", "D": "Eğitim iş birlikleri hikâyelere bağlı değildir."}))

S.append(Q("Azerbaycan, Kazakistan ve Türkiye, Dede Korkut mirasının UNESCO'nun İnsanlığın Somut Olmayan Kültürel Mirası Temsilî Listesi'ne alınması için birlikte başvurmuş ve bu miras 2018 yılında listeye alınmıştır.\n\nBu ortak başvurunun anlamını en iyi açıklayan ifade aşağıdakilerden hangisidir?",
           ["Üç ülke ortak kültürel miraslarını birlikte koruma ve dünyaya tanıtma konusunda iş birliği yapmıştır.", "Üç ülke Dede Korkut hikâyelerinin yalnızca kendi ülkelerinde anlatılmasını sağlamak için bir anlaşma yapmıştır.", "Üç ülke Dede Korkut hikâyelerini aynı dilde ve tek bir kitapta yeniden yazma kararı almıştır.", "Üç ülke Dede Korkut hikâyelerini yalnızca turist çekmek amacıyla ekonomik bir ürün olarak tanıtmıştır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Ortak başvurular ortak mirası birlikte koruma iradesini gösterir.", "Üç ülke ortak miraslarını birlikte koruma ve tanıtma amacıyla başvurmuştur; bu bir kültürel iş birliğidir. Cevap A.",
           {"B": "Başvurunun amacı mirası dünyaya tanıtmaktır; başka ülkelerde anlatılmasını engellemek değildir.", "C": "Başvuru mirası korumak içindir; hikâyeleri yeniden yazma kararı değildir.", "D": "Başvurunun amacı ekonomik değil kültüreldir."}))

S.append(Q("Eski Türklerde hükümdarların ve beylerin kullandığı, kolayca kurulup sökülebilen büyük ve süslü çadır bir adla anılır.\n\nBu çadırın adı aşağıdakilerden hangisidir?",
           ["Otağ", "Konak", "Kervansaray", "Han"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Otağ, hükümdar ve beylerin kullandığı büyük çadırdır.", "Hükümdarların ve beylerin kullandığı büyük ve süslü çadıra otağ denir. Cevap A.",
           {"B": "Konak kalıcı ve büyük bir evdir.", "C": "Kervansaray yolcuların konakladığı yapıdır.", "D": "Han ticaret ve konaklama yapısıdır."}))

G[f"{T}_13"] = sutun_grafik("Türk Dili Kulübüne katılan öğrenciler", ["2021", "2022", "2023", "2024"], [12, 20, 28, 36], eksen="Öğrenci sayısı", ymax=40, adim=10, deger_yaz=True)
S.append(Q("Grafikte bir okulun Türk Dili Kulübüne yıllara göre katılan öğrenci sayıları verilmiştir. Kulüpte Türk devletlerinin dilleri ve edebiyatları tanıtılmaktadır.\n\nGrafiğe göre aşağıdakilerden hangisi söylenebilir?",
           ["Katılan öğrenci sayısı her yıl 8 artmıştır.", "Katılan öğrenci sayısı her yıl azalmıştır.", "Katılım en çok 2022 yılında olmuştur.", "Katılan öğrenci sayısı hiç değişmemiştir."], "A", "kolay", "Tip5d", "grafikli + yorum", "grafik", f"gorseller/{T}_13.svg", "a",
           "Grafikte yıllar arasındaki değişim karşılaştırılır.", "12, 20, 28 ve 36 değerleri her yıl 8 artmıştır. Cevap A.",
           {"B": "Sayılar her yıl artmıştır.", "C": "En yüksek değer 2024'tedir.", "D": "Sayılar değişmiştir."}, cizim=cz("sütun grafiği", "Kulüp katılımı", "kod (svg)")))

G[f"{T}_14"] = kavram("TÜRKSOY", [("Kuruluş yılı", "1993"), ("Alanı", "Kültür ve sanat"), ("Etkinliği", "?"), ("Üyeleri", "Türk devletleri")])
S.append(Q("Görseldeki kavram haritasında TÜRKSOY ile ilgili bilgiler verilmiştir. \"Etkinliği\" dalı boş bırakılmıştır.\n\nBu dala aşağıdakilerden hangisi yazılmalıdır?",
           ["Kültür başkenti seçimi", "Ortak ordu kurulması", "Petrol boru hattı yapımı", "Gümrük vergisi belirleme"], "A", "kolay", "Tip3i", "görselli + tamamlama", "şema", f"gorseller/{T}_14.svg", "a",
           "TÜRKSOY her yıl Türk Dünyası Kültür Başkenti seçer.", "TÜRKSOY'un kültür ve sanat alanındaki etkinliklerinden biri Türk Dünyası Kültür Başkenti seçimidir. Cevap A.",
           {"B": "TÜRKSOY askerî bir kuruluş değildir.", "C": "Boru hattı ekonomik bir projedir.", "D": "Gümrük vergisi ekonomik bir konudur."}, cizim=cz("kavram haritası", "TÜRKSOY", "kod (svg)")))

anahtar_s(S, 2304, {6: "C"})
yaz_set(KAZ, T, BAS + "Test 04", OC, S, G)
