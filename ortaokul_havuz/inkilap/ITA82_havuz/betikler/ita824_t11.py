from arac import *
S = []
AS = (["Haziran 1920", "Eylül 1920", "Aralık 1920", "Mart 1921"], [("Kuvâ-yı Millîye", [20, 15, 10, 5], 0), ("Düzenli ordu", [5, 10, 20, 30], 1)])
KIS = ("gk", "tablo_svg", ["Yer", "İşgalci", "Öne çıkan kişi"],
       [["Ayvalık", "Yunanlar", "Yüzbaşı Ali Bey"], ["Maraş", "Fransızlar", "Sütçü İmam"], ["Antep", "Fransızlar", "Şahin Bey"], ["Aydın yöresi", "Yunanlar", "Yörük Ali Efe"]],
       [110, 110, 168])

# 1 K2 Güney haritası · kolay
S.append(q("görselli", "kolay", "K2",
 "Haritada Güney Anadolu'daki bazı şehirler numaralarla gösterilmiştir.\n\n<b>Haritadaki şehirlerde Kuvâ-yı Millîye birlikleri hangi devletin işgaline karşı mücadele etmiştir?</b>",
 ["Yunanistan", "Fransa", "İtalya", "Ermenistan"],
 ["Karıştırılan cephe: Yunanlara karşı Batı'da savaşılmıştır.", "Karıştırılan cephe: İtalyanlar Antalya-Konya yöresine çıkmış, çatışma olmamıştır.", "Karıştırılan cephe: Ermenilere karşı Doğu'da savaşılmıştır."],
 "Adana, Antep, Maraş, Urfa ve Mersin Fransız işgaline uğramış; bu şehirlerde Kuvâ-yı Millîye Fransızlara karşı mücadele etmiştir.", "Güney → Fransa.", cevap="B",
 g=("ust", "V02", [], ["1", "2", "3", "4", "5"], 44), beceri="harita okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Kuvâ-yı Millîye'nin oluşumuyla ilgili şu yargılar verilmiştir:\n\n"
 "I. İzmir'in işgali Kuvâ-yı Millîye'nin oluşumunu hızlandırmıştır.\nII. Kuvâ-yı Millîye'nin ilk örnekleri Batı Anadolu'da görülmüştür.\nIII. Kuvâ-yı Millîye birlikleri İtilaf devletlerinin izniyle kurulmuştur.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["I ve II", "Yalnız I", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Ters bilgi: Birlikler İtilaf devletlerine karşı kurulmuştur.", "Ters bilgi: III yanlıştır."],
 "İzmir'in işgali direnişi hızlandırmış, ilk birlikler Batı Anadolu'da kurulmuştur; birlikler işgalcilere karşı kurulduğundan onların izniyle kurulamazdı.", "I ve II.", cevap="A",
 beceri="değerlendirme"))

# 3 K3 karargâh karar · orta
S.append(q("görselli", "orta", "K3",
 "Görselde bir karargâh çadırında okunan bir karar metni canlandırılmıştır.\n\n<b>Bu karara göre aşağıdakilerden hangisi söylenemez?</b>",
 ["Birlikler merkezî bir komutaya bağlanacaktır.", "Kuvâ-yı Millîye düzenli ordunun içinde yer alacaktır.",
  "Bölgesel önderlerin bağımsız hareket etmesi sona erecektir.", "Kuvâ-yı Millîye birlikleri dağıtılıp askerler evlerine gönderilecektir."],
 ["Söylenebilir: Birlikler cephe komutanlığının emrine girecektir.", "Söylenebilir: Birlikler düzenli ordu içine alınacaktır.", "Söylenebilir: Bütün birlikler komutanlığa bağlanacaktır."],
 "Karar, Kuvâ-yı Millîye birliklerinin dağıtılmasını değil, düzenli ordu içine alınarak cephe komutanlığına bağlanmasını öngörür.", "Dağıtma yok → katılma var.", cevap="D",
 g=("ust", "V26", ["KARAR: Kuvâ-yı Millîye birlikleri düzenli ordu içine alınacak, bütün birlikler cephe komutanlığının emrine girecektir. (temsilî)"], [], 36),
 kok_tipi="olumsuz", beceri="kaynak yorumlama"))

# 4 K4 çift çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Batı Cephesi'ndeki Kuvâ-yı Millîye birlikleri ile düzenli ordudaki asker sayılarının değişimi bin kişi olarak verilmiştir (temsilî).\n\n<b>Grafiğe göre Mart 1921'de iki yapıdaki toplam asker sayısı kaç bin kişidir?</b>",
 ["25", "30", "35", "40"],
 ["Hesap hatası: Aralık 1920 toplamı alınmış.", "Hesap hatası: Yalnızca düzenli ordu alınmış.", "Hesap hatası: Fazladan 5 bin eklenmiş."],
 "Düzenli orduya geçişle Kuvâ-yı Millîye birlikleri azalmış, düzenli ordu büyümüştür.", "30 + 5 = 35.", cevap="C",
 g=("cizgi", "Batı Cephesi'nde asker sayısı", AS[0], AS[1], "bin kişi"), beceri="hesaplama"))

# 5 K5 tablo kişiler · kolay
S.append(q("görselli", "kolay", "K5",
 "Tabloda Kuvâ-yı Millîye döneminde bazı yerlerde öne çıkan kişiler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Tablodaki kişilerin ikisi Yunanlara, ikisi Fransızlara karşı mücadele etmiştir.", "Tablodaki kişilerin tamamı aynı devlete karşı savaşmıştır.",
  "Sütçü İmam Yunanlara karşı mücadele etmiştir.", "Şahin Bey Ayvalık'ta direniş başlatmıştır."],
 ["Tablo okuma hatası: İki farklı işgalci vardır.", "Tablo okuma hatası: Maraş'ta işgalci Fransızlardır.", "Tablo okuma hatası: Şahin Bey Antep'tedir."],
 "Yüzbaşı Ali Bey ve Yörük Ali Efe Yunanlara, Sütçü İmam ve Şahin Bey Fransızlara karşı mücadele etmiştir.", "2 Yunan, 2 Fransız.", cevap="A",
 g=KIS, beceri="tablo okuma"))

# 6 K6 kartlar sınıflama · kolay
S.append(q("görselli", "kolay", "K6",
 "Numaralı kartlara Kuvâ-yı Millîye döneminde öne çıkan bazı kişilerin adları yazılmıştır.\n\n<b>Güney'de Fransızlara karşı mücadelede öne çıkan kişiler hangi kartlarda verilmiştir?</b>",
 ["1, 2 ve 3", "1, 3 ve 5", "2, 4 ve 6", "3, 5 ve 6"],
 ["Karıştırılan cephe: Yörük Ali Efe Batı'dadır.", "Karıştırılan cephe: Bu kişiler Batı'da Yunanlara karşı mücadele etmiştir.", "Karıştırılan cephe: Yüzbaşı Ali Bey Ayvalık'tadır."],
 "Sütçü İmam (Maraş), Şahin Bey (Antep) ve Tayyar Rahmiye (Maraş) Güney'de Fransızlara karşı mücadele etmiştir.", "1, 3, 5.", cevap="B",
 g=("ust", "V32", ["Sütçü İmam", "Yörük Ali Efe", "Şahin Bey", "Hasan Tahsin", "Tayyar Rahmiye", "Yüzbaşı Ali Bey"], [], 36, kart_ek(6)),
 kok_tipi="sınıflama", beceri="sınıflama"))

# 7 K7 venn · orta
S.append(q("görselli", "orta", "K7",
 "Venn şemasında Hasan Tahsin ile Sütçü İmam'a ait bazı bilgiler verilmiş, ortak alan boş bırakılmıştır.\n\n<b>Ortak alana aşağıdakilerden hangisi yazılabilir?</b>",
 ["Gazeteci olması", "Fransızlara karşı direnmesi", "İşgalcilere ilk kurşunu atan kişi olarak anılması", "Düzenli ordu komutanı olması"],
 ["Yalnız Hasan Tahsin: Gazetecidir.", "Yalnız Sütçü İmam: Fransızlara karşı direnmiştir.", "İkisinde de yok: İkisi de düzenli ordu komutanı değildir."],
 "Hasan Tahsin İzmir'de Yunanlara, Sütçü İmam Maraş'ta Fransızlara ilk kurşunu atan kişi olarak anılır.", "Ortak → ilk kurşun.", cevap="C",
 g=("gk", "venn", "Hasan Tahsin", "Sütçü İmam", ["İzmir", "Gazeteci"], ["?"], ["Maraş", "Fransızlar"]),
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 boşluk harita · kolay
S.append(q("görselli", "kolay", "K8",
 "Haritada İzmir (1) ve çevresindeki bazı yerler ile kesik oklar gösterilmiştir.\n\n“Haritadaki kesik oklar ……………… gösterir.”\n\n<b>Cümledeki boşluğa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Fransızların Güney'e ilerleyişini", "Kuvâ-yı Millîye'nin İzmir'e taarruzunu", "Mustafa Kemal'in Samsun'a gidişini", "Yunan ordusunun iç bölgelere ilerleyişini"],
 ["Karıştırılan cephe: Fransızlar Güney'dedir.", "Harita okuma: Oklar İzmir'den dışarı doğrudur.", "Karıştırılan olay: Samsun Karadeniz'dedir."],
 "İzmir'i işgal eden Yunan ordusu Manisa, Ayvalık ve Aydın yönünde iç bölgelere ilerlemiştir.", "Oklar → Yunan ilerleyişi.", cevap="D",
 g=("ust", "V20", [], ["1", "2", "3", "4", "5"], 44), beceri="harita okuma"))

# 9 K9 D/Y siper · zor
S.append(q("görselli", "zor", "K9",
 "Görselde 1920'de bir cephedeki siper canlandırılmıştır. Kuvâ-yı Millîye'nin savaş yöntemiyle ilgili şu yargılar verilmiştir:\n\n"
 "I. Baskın ve vur-kaç yöntemi kullanılmıştır.\nII. Birlikler araziyi iyi tanımanın avantajından yararlanmıştır.\n"
 "III. Birlikler büyük meydan muharebeleriyle düşmanı kesin olarak yenmiştir.\nIV. Birlikler cephane ihtiyacını yalnızca İstanbul hükûmetinden karşılamıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - D - D - Y", "D - Y - Y - Y", "D - D - Y - D"],
 ["Abartılı yargı: Büyük meydan muharebeleri düzenli orduyla kazanılmıştır.", "Bilgi eksikliği: Birlikler araziyi iyi tanıyordu.", "Ters bilgi: İstanbul hükûmeti birliklere karşıydı."],
 "Kuvâ-yı Millîye baskın ve vur-kaç yöntemini kullanmış, araziyi iyi tanımıştır; büyük meydan muharebeleri düzenli orduyla kazanılmış, cephane halktan ve düşmandan sağlanmıştır.", "D, D, Y, Y.", cevap="A",
 g=("ust", "V28", ["Cephe, 1920 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 K13 görüş-bilgi · orta
S.append(q("görselli", "orta", "K13",
 "Görselde bir kahvehanede Kuvâ-yı Millîye hakkında konuşan kişiler canlandırılmıştır. Konuşmada aşağıdaki cümleler geçmektedir.\n\n<b>Bu cümlelerden hangisi kanıtlanabilir bir bilgi değil, kişisel bir görüştür?</b>",
 ["Antep'e direnişi nedeniyle “Gazi” unvanı verildi.", "Ayvalık'ta Yüzbaşı Ali Bey direniş başlattı.",
  "Kuvâ-yı Millîye'nin en büyük kahramanları efelerdir.", "Maraş Şubat 1920'de Fransızlardan kurtarıldı."],
 ["Bilgi: Kanıtlanabilir bir olgudur.", "Bilgi: Kanıtlanabilir bir olgudur.", "Bilgi: Kanıtlanabilir bir olgudur."],
 "“En büyük kahramanlar” ifadesi kişisel bir değerlendirmedir; diğerleri belgelerle kanıtlanabilir bilgilerdir.", "“En büyük” → görüş.", cevap="C",
 g=("ust", "V25", ["Kahvehanede Kuvâ-yı Millîye konuşuluyor. (temsilî)"], [], 38), kok_tipi="görüş", beceri="bilgi-görüş ayırt etme"))

# 11 K11 hipotez telgraf · zor
S.append(q("görselli", "zor", "K11",
 "Bir öğrenci “Güney'de direniş, halkın kendi imkânlarıyla yürütülmüştür.” hipotezini kurmuştur.\n\n<b>Yukarıdaki telgraf metninde bu hipotezi en güçlü biçimde destekleyen ifade aşağıdakilerden hangisidir?</b>",
 ["“Maraş'ta çarpışmalar sürüyor.”", "“Halk kendi silahlarıyla savaşıyor.”", "“Fransız kuvvetleri şehirden çekiliyor.”", "“Maraş, Şubat 1920”"],
 ["Zayıf kanıt: Çarpışmayı gösterir, kimin imkânıyla yapıldığını göstermez.", "İlgisiz kanıt: Sonucu gösterir.", "İlgisiz kanıt: Yer ve zamanı bildirir."],
 "Halkın kendi silahlarıyla savaşması, Güney'deki direnişin halkın kendi imkânlarıyla yürütüldüğünü doğrudan gösterir.", "Kendi silahlarıyla → kendi imkânı.", cevap="B",
 g=("ust", "V14", ["KOMUTANLIĞA", "", "Maraş'ta çarpışmalar sürüyor.", "Halk kendi silahlarıyla savaşıyor.",
                   "Fransız kuvvetleri şehirden çekiliyor.", "", "Maraş, Şubat 1920 (temsilî)"], [], 34), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "Mayıs 1919'da Batı Anadolu kıyısında görevli bir subay, İzmir'in işgal edildiğini ve düşmanın bölgesine yaklaştığını öğrenmiştir. İstanbul'dan direnilmemesi yönünde emir gelmiştir. Subay, vatanı savunmayı en önemli görevi saymaktadır.\n\n"
 "<b>Bu subayın alacağı karar aşağıdakilerden hangisi olur?</b>",
 ["Birliğini dağıtıp İstanbul'a dönmek", "Düşmanla anlaşıp bölgeyi teslim etmek",
  "İstanbul'dan yeni bir emir gelene kadar beklemek", "Emre rağmen gönüllüleri de toplayarak düşmana karşı direniş başlatmak"],
 ["Ters tutum: Vatanı savunma görevine aykırıdır.", "Ters tutum: Teslimiyettir.", "Ters tutum: Beklemek işgali kolaylaştırır."],
 "Yüzbaşı Ali Bey gibi subaylar, İstanbul'un emrine rağmen halkla birlikte direniş başlatarak Kuvâ-yı Millîye'nin ilk örneklerini oluşturmuştur.", "Vatan savunması → direniş.", cevap="D",
 kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Güney Anadolu'da Maraş, Antep ve Urfa halkı Fransız işgaline karşı direnmiştir.",
    [("Bu şehirlerden birini ve direnişi nedeniyle verilen unvanını yazınız.", 5, "Maraş: Kahraman; Antep: Gazi; Urfa: Şanlı (biri)."),
     ("Güney'deki direnişin Fransızların tutumuna etkisini açıklayınız.", 10, "Fransızlar ağır kayıplar verdi ve bölgede tutunamadı; TBMM ile görüşmeye yöneldi, sonunda Ankara Antlaşması'yla bölgeden çekildi.")]),
 oy("Grafikte Batı Cephesi'ndeki Kuvâ-yı Millîye birlikleri ile düzenli ordudaki asker sayılarının değişimi bin kişi olarak verilmiştir (temsilî).",
    [("Grafiğe göre düzenli ordunun asker sayısının Kuvâ-yı Millîye'yi ilk kez geçtiği dönemi yazınız.", 5, "Aralık 1920."),
     ("Grafikteki değişimin nedenini açıklayınız.", 10, "TBMM düzenli orduya geçiş kararı aldı; Kuvâ-yı Millîye birlikleri düzenli orduya katıldı, bu nedenle Kuvâ-yı Millîye azalırken düzenli ordu büyüdü.")],
    g=("cizgi", "Batı Cephesi'nde asker sayısı", AS[0], AS[1], "bin kişi")),
 oy("Terazinin kefelerine Kuvâ-yı Millîye ve düzenli ordu yazılmıştır.",
    [("İki yapının ortak amacını yazınız.", 5, "Yurdu işgalden kurtarmak."),
     ("Kuvâ-yı Millîye'nin yerini düzenli orduya bırakmasının gerekli olduğunu bir gerekçeyle açıklayınız.", 10, "Düzenli Yunan ordusunu yenmek için disiplinli, eğitimli ve merkezî komutaya bağlı bir ordu gerekiyordu.")],
    g=("ust", "V29", ["Kuvâ-yı Millîye", "Düzenli ordu"], [], 40)),
]
if __name__ == "__main__": set_kaydet("4", 11, S, O, tohum=6)
