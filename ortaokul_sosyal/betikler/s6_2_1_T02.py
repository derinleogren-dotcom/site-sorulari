from s6_2_1_ortak import *
G = {}; S = []; T = "T02"

G[f"{T}_01"] = vv("V03", bant={0: "?", 1: "Başlangıç meridyeni", 2: ""})
S.append(Q("Görseldeki kürede Türkiye turuncu renkle gösterilmiştir. Mavi çizgi Başlangıç meridyenidir. Sağdaki okla gösterilen kırmızı çizginin adı soru işaretiyle bırakılmıştır.\n\nKırmızı çizginin adı ve Türkiye'nin bu çizgiye göre konumu aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Ekvator · Türkiye bu çizginin kuzeyindedir.", "Ekvator · Türkiye bu çizginin güneyindedir.", "Başlangıç meridyeni · Türkiye bu çizginin batısındadır.", "Yengeç Dönencesi · Türkiye bu çizginin güneyindedir."], "A", "kolay", "Tip4b", "görselli + yorum", "küre", f"gorseller/{T}_01.svg", "a",
           "Ekvator Dünya'yı kuzey ve güney yarım kürelere ayıran en büyük paraleldir.", "Kürenin ortasından yatay olarak geçen kırmızı çizgi Ekvator'dur. Türkiye bu çizginin üst tarafında, yani kuzeyindedir. Cevap A.",
           {"B": "Türkiye çizginin üstündedir, yani kuzeyindedir.", "C": "Başlangıç meridyeni mavi çizgidir ve Türkiye onun doğusundadır.", "D": "Kürenin tam ortasından geçen en büyük paralel Ekvator'dur; Türkiye bu çizginin kuzeyindedir."}, cizim=cz("küre", "Ekvator ve Başlangıç meridyeni (V03)")))

G[f"{T}_02"] = vv("V04", isaret={i: str(i + 1) for i in range(6)})
S.append(Q("Haritada Türkiye turuncu renkle gösterilmiş, çevresindeki kıtalar ve denizler numaralandırılmıştır. Mavi renk Avrupa, sarı renk Asya, açık kahverengi renk Afrika kıtasını göstermektedir.\n\nTürkiye'nin kuzeyindeki deniz ile batısındaki kıta hangi numaralarla gösterilmiştir?",
           ["5 ve 1", "4 ve 1", "6 ve 3", "5 ve 2"], "A", "orta", "Tip2a", "görselli + kodlama", "harita", f"gorseller/{T}_02.svg", "a",
           "Göreceli konum çevredeki kara ve denizlere göre belirtilir.", "Türkiye'nin hemen kuzeyindeki 5 numara Karadeniz'dir. Batısındaki mavi renkli 1 numara Avrupa kıtasıdır. Cevap A.",
           {"B": "4 numara Akdeniz'dir; Türkiye'nin güneybatısındadır.", "C": "6 numara Hazar Denizi, 3 numara Afrika'dır.", "D": "2 numara Asya'dır; Türkiye'nin doğusundadır."}, cizim=cz("harita", "Üç kıta arasında Türkiye (V04)")))

G[f"{T}_03"] = vv("V07", isaret={i: str(i + 1) for i in range(6)}, bant={i: "" for i in range(6)})
S.append(Q("Görseldeki kartlarda Antarktika dışındaki altı kıtanın biçimi numaralarla verilmiştir.\n\nTürkiye topraklarının bulunduğu kıtalar hangi kartlarda gösterilmiştir?",
           ["1 ve 5", "1 ve 2", "2 ve 5", "3 ve 4"], "A", "orta", "Tip3g", "görselli + tanıma", "harita", f"gorseller/{T}_03.svg", "a",
           "Türkiye topraklarının büyük bölümü Asya'da (Anadolu), küçük bölümü Avrupa'da (Trakya) bulunur.", "1. kart Asya, 5. kart Avrupa kıtasıdır. Türkiye'nin toprakları bu iki kıtadadır. Cevap A.",
           {"B": "2. kart Afrika'dır; Türkiye'nin toprağı yoktur.", "C": "2. kart Afrika'dır.", "D": "3 ve 4 Amerika kıtalarıdır."}, cizim=cz("kartlar", "Kıta biçimleri (V07)")))

G[f"{T}_04"] = vv("V09", isaret={i: str(i + 1) for i in range(6)}, bant={0: ""})
S.append(Q("Haritada Türkiye'yi çevreleyen denizler ve boğazlar numaralandırılmıştır.\n\nKaradeniz'i Marmara Denizi'ne bağlayan boğaz hangi numarayla gösterilmiştir?",
           ["6", "5", "4", "3"], "A", "orta", "Tip4c", "görselli + harita", "harita", f"gorseller/{T}_04.svg", "a",
           "İstanbul Boğazı Karadeniz'i Marmara'ya, Çanakkale Boğazı Marmara'yı Ege Denizi'ne bağlar.", "6 numara Marmara Denizi'nin kuzeydoğusunda, Karadeniz'e açılan İstanbul Boğazı'dır. Cevap A.",
           {"B": "5 numara Çanakkale Boğazı'dır; Marmara'yı Ege'ye bağlar.", "C": "4 numara Marmara Denizi'dir.", "D": "3 numara Ege Denizi'dir."}, cizim=cz("harita", "Denizler ve boğazlar (V09)")))

G[f"{T}_05"] = vv("V12", bant={0: "1", 1: "2", 2: "3", 3: "4"})
S.append(Q("Görselde dört harita soldan sağa sıralanmıştır: 1. Dünya, 2. Türkiye ve çevresi, 3. Türkiye, 4. Ankara ili.\n\nBu görsel dizisi aşağıdakilerden hangisini göstermek amacıyla hazırlanmıştır?",
           ["Ankara'nın konumunu genelden özele doğru göstermeyi", "Ankara'nın mutlak konumunu derece değerleriyle göstermeyi", "Türkiye'nin güney yarım kürede bulunduğunu", "Türkiye'nin komşularını kuzeyden güneye sıralamayı"], "A", "orta", "Tip3l", "görselli + genelleme", "dizi", f"gorseller/{T}_05.svg", "b",
           "Bir yerin konumu büyük alandan küçük alana doğru haritalarla görselleştirilebilir.", "Dizi Dünya'dan başlar, Türkiye'nin çevresine, Türkiye'ye ve Ankara iline yaklaşır. Ankara'nın konumu genelden özele gösterilmiştir. Cevap A.",
           {"B": "Haritalarda paralel ve meridyen değerleri verilmemiştir.", "C": "Türkiye kuzey yarım kürededir.", "D": "Haritalarda komşu ülkeler sıralanmamıştır; Ankara'ya doğru yaklaşılmaktadır."}, cizim=cz("dizi", "Yakınlaştırma (V12)")))

G[f"{T}_06"] = kavram("Türkiye'nin göreceli konumu", [("Kıtalar", "Asya ile Avrupa arası"), ("Denizler", "Üç yanı denizle çevrili"), ("Boğazlar", "İstanbul ve Çanakkale"), ("Komşular", "?")])
S.append(Q("Görseldeki kavram haritasında Türkiye'nin göreceli konum özellikleri verilmiştir. \"Komşular\" dalı boş bırakılmıştır.\n\nBu dala aşağıdakilerden hangisi yazılmalıdır?",
           ["Yunanistan, Gürcistan, İran", "Mısır, İtalya, Romanya", "Yunanistan, Mısır, Rusya", "İtalya, İran, Ukrayna"], "A", "orta", "Tip3e", "görselli + tamamlama", "şema", f"gorseller/{T}_06.svg", "c",
           "Türkiye'nin kara komşuları Yunanistan, Bulgaristan, Gürcistan, Ermenistan, Azerbaycan (Nahçıvan), İran, Irak ve Suriye'dir.", "Yunanistan, Gürcistan ve İran Türkiye'nin kara sınırı olan komşularıdır. Cevap A.",
           {"B": "Mısır, İtalya ve Romanya ile kara sınırı yoktur.", "C": "Mısır ve Rusya ile kara sınırı yoktur.", "D": "İtalya ve Ukrayna ile kara sınırı yoktur."}, cizim=cz("kavram haritası", "Göreceli konum", "kod (svg)")))

S.append(Q("Türkiye'nin konumuyla ilgili bazı bilgiler şunlardır:\n\nI. 36°–42° kuzey paralelleri arasındadır.\nII. Asya ile Avrupa kıtaları arasında yer alır.\nIII. Ekvator'un kuzeyindedir.\n\nBu bilgilerden hangileri Türkiye'nin mutlak konumuyla ilgilidir?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C", "orta", "Tip1", "öncüllü + konum", "metin", None, "a",
           "Mutlak konum paralel ve meridyenlere göre belirtilir.", "Paralel değerleri ve Ekvator'a göre konum, paralel-meridyen sistemine göre verilen mutlak konum bilgileridir. Asya ile Avrupa arasında olmak göreceli konumdur. Cevap C.",
           {"A": "III de mutlak konumla ilgilidir.", "B": "II göreceli konumdur.", "D": "II göreceli konumdur."}))

S.append(Q("Dünya'da yedi kıta bulunur.\n\nAşağıdakilerden hangisi bir kıta DEĞİLDİR?",
           ["Grönland", "Antarktika", "Okyanusya", "Avrupa"], "A", "kolay", "Tip3a", "olumsuz + kavram", "metin", None, "a",
           "Kıtalar: Asya, Afrika, Kuzey Amerika, Güney Amerika, Antarktika, Avrupa ve Okyanusya'dır.", "Grönland bir kıta değil, Kuzey Amerika'nın kuzeydoğusundaki büyük bir adadır. Cevap A.",
           {"B": "Antarktika güney kutbundaki kıtadır.", "C": "Okyanusya, Avustralya ve çevresindeki adalardan oluşan kıtadır.", "D": "Avrupa bir kıtadır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Ali", "Türkiye güney yarım kürede, Afrika'nın güneyinde yer alır.", dict(giysi=PAL[0], sac=1)),
                         ("Ece", "Türkiye'nin hem Asya'da hem Avrupa'da toprakları vardır.", dict(kiz=True, giysi=PAL[1], sac=2))])
S.append(Q("Görselde iki öğrencinin Türkiye'nin konumunu özetleyen cümleleri verilmiştir.\n\nHangi öğrencinin özeti doğrudur?",
           ["Yalnız Ece", "Yalnız Ali", "Ali ve Ece", "Hiçbiri"], "A", "kolay", "Tip4d", "görselli + değerlendirme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Türkiye kuzey yarım kürededir ve Asya ile Avrupa'da toprakları vardır.", "Türkiye kuzey yarım kürede ve Afrika'nın kuzeyindedir; Ali'nin özeti yanlıştır. Anadolu Asya'da, Trakya Avrupa'dadır; Ece'nin özeti doğrudur. Cevap A.",
           {"B": "Türkiye kuzey yarım kürededir.", "C": "Ali'nin özeti yanlıştır.", "D": "Ece'nin özeti doğrudur."}, cizim=cz("konuşma balonları", "Ali ve Ece", "kod (svg)")))

S.append(Q("Türkiye'nin Anadolu toprakları Asya'da, Trakya toprakları ise Avrupa'dadır. Bu nedenle Türkiye, iki kıta arasında bir köprü gibidir.\n\nTürkiye'nin bütün toprakları yalnızca Asya kıtasında olsaydı aşağıdakilerden hangisi beklenirdi?",
           ["Türkiye'nin iki kıta arasında köprü olma özelliğini yitirmesi", "Türkiye'nin güney yarım küreye geçmesi", "Türkiye'nin Ekvator'a komşu olması", "Türkiye'nin bütün denizlerden uzaklaşması"], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "a",
           "Türkiye'nin iki kıtada toprakları olması önemli bir göreceli konum özelliğidir.", "Topraklar yalnızca Asya'da olsaydı Türkiye'nin Avrupa'da toprağı kalmaz ve iki kıta arasında köprü olma özelliğini yitirirdi. Cevap A.",
           {"B": "Yarım küre Ekvator'a göre belirlenir; değişmezdi.", "C": "Ekvator'a uzaklık değişmezdi.", "D": "Anadolu'nun kıyıları yine denizlerle çevrili olurdu."}))

S.append(Q("Antarktika, Güney Kutbu'nun çevresinde yer alan bir kıtadır. Yüzeyinin neredeyse tamamı kalın buzullarla kaplıdır. Bu kıtada kalıcı olarak yaşayan bir halk yoktur; yalnızca farklı ülkelerin bilim insanları araştırma istasyonlarında bir süre kalır. Antarktika'nın çevresini Güney Okyanusu kuşatır.\n\nBu bilgilere göre aşağıdakilerden hangisi söylenebilir?",
           ["Antarktika'nın Güney Kutbu çevresindeki konumu, burada kalıcı yerleşmeyi zorlaştırmaktadır.", "Antarktika, Ekvator'a en yakın kıta olduğu için çok kalabalık bir nüfusa sahiptir.", "Antarktika, Kuzey Kutbu çevresinde yer alır ve çevresini Atlas Okyanusu kuşatır.", "Antarktika'da yalnızca tek bir ülkenin bilim insanları araştırma yapmaktadır."], "A", "zor", "Tip3f", "uzun şıklı + bağlam", "metin", None, "c",
           "Kıtaların konumu, oradaki doğal koşulları ve yaşamı etkiler.", "Metne göre Antarktika Güney Kutbu çevresindedir, buzullarla kaplıdır ve kalıcı yaşayanı yoktur. Konumu kalıcı yerleşmeyi zorlaştırır. Cevap A.",
           {"B": "Antarktika Ekvator'dan en uzak kıtadır; kalıcı nüfusu yoktur.", "C": "Güney Kutbu çevresindedir; Güney Okyanusu kuşatır.", "D": "Farklı ülkelerin bilim insanları vardır."}))

S.append(Q("Bir yerin konumunun, çevresindeki kara, deniz, ülke ya da önemli yerlere göre belirtilmesine ne ad verilir?",
           ["Göreceli konum", "Mutlak konum", "Paralel", "Meridyen"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Göreceli konum çevredeki yerlere göre belirtilir.", "Bir yerin konumunun çevresindeki yerlere göre anlatılması göreceli konumdur. Cevap A.",
           {"B": "Mutlak konum paralel ve meridyenlerle belirtilir.", "C": "Paralel, Ekvator'a paralel olarak çizilen hayalî çemberdir.", "D": "Meridyen, kutupları birleştiren hayalî yarım çemberdir."}))

G[f"{T}_13"] = yatay_grafik("Kıtaların yaklaşık yüzölçümü", ["Asya", "Afrika", "Kuzey Amerika", "Güney Amerika", "Antarktika", "Avrupa", "Okyanusya"], [45, 30, 25, 18, 14, 10, 9], eksen="Milyon km²", xmax=50, adim=10)
S.append(Q("Grafikte kıtaların yaklaşık yüzölçümleri milyon km² olarak verilmiştir.\n\nTürkiye'nin topraklarının bulunduğu iki kıtanın yüzölçümleri toplamı yaklaşık kaç milyon km²'dir?",
           ["55", "40", "75", "54"], "A", "orta", "Tip5c", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Türkiye'nin toprakları Asya ve Avrupa kıtalarındadır.", "Asya 45, Avrupa 10 milyon km²'dir. 45 + 10 = 55 milyon km². Cevap A.",
           {"B": "Avrupa ile Afrika toplanmıştır.", "C": "Asya ile Afrika toplanmıştır.", "D": "Asya ile Okyanusya toplanmıştır."}, cizim=cz("sütun grafiği", "Kıta yüzölçümleri", "kod (svg)")))

G[f"{T}_14"] = karsilastir(("Mutlak konum", ["40° kuzey paraleline yakındır.", "Türkiye'nin ortalarındadır.", "33° doğu meridyenine yakındır."]), ("Göreceli konum", ["İç Anadolu Bölgesi'ndedir.", "Kızılırmak'a yakındır."]))
S.append(Q("Görselde bir öğrencinin Ankara'nın konumuyla ilgili bilgileri iki gruba ayırdığı tablo verilmiştir. Öğrenci bir bilgiyi yanlış gruba yazmıştır.\n\nYanlış gruba yazılan bilgi aşağıdakilerden hangisidir?",
           ["Türkiye'nin ortalarındadır.", "40° kuzey paraleline yakındır.", "33° doğu meridyenine yakındır.", "İç Anadolu Bölgesi'ndedir."], "A", "orta", "Tip3h", "görselli + hata bulma", "kart", f"gorseller/{T}_14.svg", "a",
           "Mutlak konum paralel-meridyenle, göreceli konum çevreye göre belirtilir.", "\"Türkiye'nin ortalarındadır\" bilgisi Ankara'nın konumunu çevresine göre anlatır; göreceli konum grubuna yazılmalıdır. Cevap A.",
           {"B": "Paralel değeri mutlak konumdur.", "C": "Meridyen değeri mutlak konumdur.", "D": "Bölgesine göre konum göreceli konumdur; doğru gruptadır."}, cizim=cz("karşılaştırma", "Ankara'nın konumu", "kod (svg)")))

anahtar(S, "DACBADCBACDBCA")
yaz_set(KAZ, T, BAS + "Test 02", OC, S, G)
