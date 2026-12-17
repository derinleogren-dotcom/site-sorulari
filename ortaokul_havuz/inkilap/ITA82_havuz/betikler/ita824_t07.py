from arac import *
S = []
GNL = (["A köyü", "B köyü", "C köyü", "D köyü"], [30, 20, 25, 25])
GZT = ["AYVALIK'TA DÜŞMANA İLK KARŞILIK", "Batı Anadolu, Haziran 1919 (temsilî)", ""]
KDN = ("gk", "eslestir", [("I", "Kara Fatma"), ("II", "Halime Çavuş"), ("III", "Tayyar Rahmiye")],
       [("a", "Maraş'ta Fransızlara karşı savaşırken şehit oldu."), ("b", "Bir milis birliği kurup komuta etti."), ("c", "Erkek kılığına girerek cepheye cephane taşıdı.")],
       "Kadın kahraman", "Katkısı")

# 1 K2 köy gönüllü · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde işgaller karşısında bir araya gelerek birlik oluşturan köylüler canlandırılmıştır.\n\n<b>Görseldeki durum Kuvâ-yı Millîye'nin hangi özelliğini yansıtır?</b>",
 ["Gönüllülük esasına dayanması", "Merkezî bir komutaya bağlı olması",
  "Düzenli askerî eğitim almış olması", "İstanbul hükûmetince kurulması"],
 ["Ters bilgi: Kuvâ-yı Millîye merkezî komutaya bağlı değildi.", "Ters bilgi: Gönüllüler düzenli eğitim almamıştı.", "Ters bilgi: İstanbul hükûmeti Kuvâ-yı Millîye'ye karşıydı."],
 "Kuvâ-yı Millîye, işgallere karşı halkın kendiliğinden ve gönüllü olarak silahlanmasıyla oluşmuştur.", "Köylülerin kendiliğinden toplanması → gönüllülük.",
 g=("ust", "V03", [], [], 40), beceri="görsel okuma"))

# 2 K11 hipotez-kanıt telgraf · zor
S.append(q("görselli", "zor", "K11",
 "Bir öğrenci “Kuvâ-yı Millîye birlikleri, hükûmetten bağımsız olarak kendi bölgelerinde harekete geçmiştir.” hipotezini kurmuştur.\n\n<b>Yukarıdaki telgraf metninde bu hipotezi destekleyen kanıt aşağıdakilerden hangisidir?</b>",
 ["“Hükûmetten emir beklemeden direneceğiz.”", "“Düşman askeri bölgemize çıkmıştır.”",
  "“Halk bize silah ve yiyecek getiriyor.”", "“Batı Anadolu, Mayıs 1919”"],
 ["İlgisiz kanıt: İşgali gösterir, bağımsız hareketi göstermez.", "İlgisiz kanıt: Halk desteğini gösterir.", "İlgisiz kanıt: Yalnızca yer ve zamanı bildirir."],
 "Hükûmetten emir beklemeden direnme kararı, birliklerin kendi bölgelerinde bağımsız hareket ettiğini gösterir.", "Emir beklemeden → bağımsız hareket.", cevap="A",
 g=("ust", "V14", ["KOMUTANLIĞA", "", "Düşman askeri bölgemize çıkmıştır.", "Hükûmetten emir beklemeden direneceğiz.",
                   "Halk bize silah ve yiyecek getiriyor.", "", "Batı Anadolu, Mayıs 1919 (temsilî)"], [], 34), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 3 K1 öncüllü harita · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Haritada Batı Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Ayvalık, 2 Ödemiş, 3 Aydın, 4 Balıkesir, 5 Alaşehir).\n\n"
 "I. 1 numaralı yerde Yunanlara karşı ilk silahlı direnişlerden biri yapılmıştır.\nII. 4 ve 5 numaralı yerlerde Kuvâ-yı Millîye'yi düzenlemek için kongreler toplanmıştır.\nIII. 3 numaralı yer Fransız işgaline uğramıştır.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Karıştırılan düşman: Aydın Yunanlarca işgal edilmiştir.", "Karıştırılan düşman: III yanlıştır."],
 "Ayvalık'ta Yüzbaşı Ali Bey ilk silahlı direnişlerden birini başlatmış; Balıkesir ve Alaşehir'de kongreler toplanmıştır. Aydın Yunanlarca işgal edilmiştir.", "I ve II.", cevap="B",
 g=("ust", "V01", [], ["1", "2", "3", "4", "5"], 44), beceri="harita okuma"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte bir kazanın köylerinden Kuvâ-yı Millîye'ye katılan gönüllü sayıları verilmiştir (temsilî).\n\n<b>Grafiğe göre gönüllülerin yüzde kaçı A ve C köylerinden katılmıştır?</b>",
 ["45", "50", "55", "60"],
 ["Hesap hatası: B ve D köyleri toplanmış.", "Hesap hatası: Toplam yanlış alınmış.", "Hesap hatası: A köyü iki kez sayılmış."],
 "Toplam gönüllü 30 + 20 + 25 + 25 = 100'dür; A ve C köylerinden 55 kişi katılmıştır. Gönüllüler köylerden kendiliğinden toplanmıştır.", "55 ÷ 100 = %55.", cevap="C",
 g=("bar", "Köylere göre gönüllüler", GNL[0], GNL[1], "kişi"), beceri="hesaplama"))

# 5 K3 tablo kongreler · orta
S.append(q("görselli", "orta", "K3",
 "Tabloda 1919'da Batı Anadolu'da toplanan bazı kongreler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Kongrelerde TBMM'nin açılmasına karar verildiğine", "Kongrelerin Yunan işgaline karşı toplandığına",
  "Kongrelerin Batı Anadolu'da yapıldığına", "Kongrelerde Kuvâ-yı Millîye'nin düzenlenmesinin amaçlandığına"],
 ["Ulaşılabilir: Amaç sütununda Yunan işgali yazılıdır.", "Ulaşılabilir: Bölge sütununda yazılıdır.", "Ulaşılabilir: Amaç sütununda yazılıdır."],
 "Balıkesir, Alaşehir ve Nazilli kongreleri bölgesel kongrelerdir; Yunan işgaline karşı Kuvâ-yı Millîye'yi düzenlemeyi amaçlamıştır. TBMM'nin açılması bu kongrelerin konusu değildir.", "TBMM kararı tabloda yok.", cevap="A",
 g=("gk", "tablo_svg", ["Kongre", "Bölge", "Amacı"],
    [["Balıkesir", "Batı Anadolu", "Yunan işgaline karşı direnmek"], ["Alaşehir", "Batı Anadolu", "Kuvâ-yı Millîye'yi güçlendirmek"],
     ["Nazilli", "Batı Anadolu", "Aydın yöresinde direnişi örgütlemek"]], [80, 96, 212]),
 kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 eşleştirme kadınlar · orta
S.append(q("görselli", "orta", "K6",
 "Şemada Kuvâ-yı Millîye döneminde öne çıkan bazı kadınlar ve katkıları karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-a, II-c, III-b", "I-b, II-a, III-c", "I-b, II-c, III-a", "I-c, II-b, III-a"],
 ["Karıştırılan kişi: Kara Fatma ile Tayyar Rahmiye yer değiştirmiş.", "Karıştırılan kişi: Halime Çavuş ile Tayyar Rahmiye yer değiştirmiş.", "Karıştırılan kişi: Kara Fatma ile Halime Çavuş yer değiştirmiş."],
 "Kara Fatma bir milis birliği kurup komuta etmiş, Halime Çavuş erkek kılığına girerek cephane taşımış, Tayyar Rahmiye Maraş'ta şehit olmuştur.", "I-b, II-c, III-a.", cevap="C",
 g=KDN, kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 iki panel · kolay
S.append(q("görselli", "kolay", "K7",
 "Görselde 1919'daki ve 1921'deki millî kuvvetler iki panelde canlandırılmıştır.\n\n<b>İki panel karşılaştırıldığında aşağıdakilerden hangisine ulaşılır?</b>",
 ["Millî kuvvetlerin zamanla dağıldığına", "Millî kuvvetlerin zamanla düzenli bir yapıya kavuştuğuna",
  "1919'da düzenli ordunun kurulmuş olduğuna", "1921'de halkın mücadeleden çekildiğine"],
 ["Ters çıkarım: Kuvvetler dağılmamış, düzenlenmiştir.", "Kronoloji: Düzenli ordu 1920 sonunda kurulmaya başlanmıştır.", "Ters çıkarım: Halk desteği sürmüştür."],
 "1919'da gönüllü ve düzensiz olan millî kuvvetler, 1921'de düzenli orduya dönüşmüştür.", "Gönüllü → düzenli.", cevap="B",
 g=("ust", "V06", ["I · 1919", "II · 1921"], [], 40), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 boşluk · kolay
S.append(q("bağlam", "kolay", "K8",
 "Güney'deki direnişle ilgili bazı gelişmeler tarih sırasıyla verilmiştir:\n\nAralık 1918: ……………\nŞubat 1920: Maraş kurtarıldı.\nNisan 1920: Urfa kurtarıldı.\nŞubat 1921: Antep'e “Gazi” unvanı verildi.\n\n<b>Boşluğa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Yunanlar İzmir'i işgal etti.", "TBMM açıldı.", "Urfa'ya “Şanlı” unvanı verildi.", "Fransızlar Adana'yı işgal etti."],
 ["Karıştırılan cephe: İzmir'in işgali Batı'dadır ve Mayıs 1919'dadır.", "Kronoloji: TBMM Nisan 1920'de açılmıştır.", "Kronoloji: Unvan kurtuluştan sonra verilmiştir."],
 "Fransızlar Aralık 1918'de Adana'yı işgal etmiş, ardından Güney'de direniş başlamıştır.", "Aralık 1918 → Adana'nın işgali.", cevap="D",
 beceri="kronoloji"))

# 9 K9 D/Y kale savunma · orta
S.append(q("görselli", "orta", "K9",
 "Görselde 1920'de Güney'de Fransızlara karşı savunulan bir şehir canlandırılmıştır. Öğretmen Antep savunmasıyla ilgili şu yargıları tahtaya yazmıştır:\n\n"
 "I. Savunma yaklaşık on ay sürmüştür.\nII. Savunmaya sivil halk da katılmıştır.\nIII. Antep halkı Yunanlara karşı direnmiştir.\nIV. Bu direniş nedeniyle şehre “Gazi” unvanı verilmiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - Y - Y - D", "D - D - Y - Y", "D - D - Y - D"],
 ["Karıştırılan düşman: Antep'te Fransızlara karşı direnilmiştir.", "Bilgi eksikliği: Halk savunmaya katılmıştır.", "Karıştırılan unvan: Antep'e Gazi unvanı verilmiştir."],
 "Antep yaklaşık on ay Fransızlara karşı savunulmuş, halk savunmaya katılmış ve şehre “Gazi” unvanı verilmiştir.", "D, D, Y, D.", cevap="D",
 g=("ust", "V23", ["Güney'de bir şehir, 1920 (temsilî)"], [], 40), beceri="değerlendirme"))

# 10 K12 ağaç (yatay) · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "3", "6", "7"],
 ["Kavram yanılgısı: Hasan Tahsin İzmir'de ilk kurşunu atmıştır.", "Kavram yanılgısı: Kuvâ-yı Millîye İstanbul hükûmetince kurulmamıştır.", "Kavram yanılgısı: Efeler Batı'da savaşmıştır."],
 "İzmir'de ilk kurşunu Hasan Tahsin atmıştır (D). Kuvâ-yı Millîye İstanbul hükûmetince kurulmamıştır (Y). Efeler Batı Anadolu'da Yunanlara karşı savaşmıştır (D).", "D → Y → D = 3.", cevap="B",
 g=("gk", "agac", ["İzmir'in işgali sırasında işgalcilere ilk kurşunu Hasan Tahsin attı.", "Kuvâ-yı Millîye, İstanbul hükûmetinin emriyle kuruldu.",
                   "Efeler, Batı Anadolu'da Yunanlara karşı savaştı."]), beceri="değerlendirme"))

# 11 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Mondros Ateşkes Antlaşması'ndan sonra Osmanlı ordusu terhis edilmiş, silahlarına el konulmuştu. İşgaller başladığında halk kendi imkânlarıyla Kuvâ-yı Millîye birliklerini oluşturdu.\n\n"
 "<b>Kuvâ-yı Millîye hiç kurulmasaydı aşağıdakilerden hangisinin gerçekleşmesi en olasıdır?</b>",
 ["Düşman ilerleyişi yavaşlatılamaz ve düzenli ordunun kurulması için gereken zaman kazanılamazdı.",
  "İtilaf devletleri işgal ettikleri yerlerden kendiliğinden çekilirdi.",
  "İstanbul hükûmeti hemen güçlü bir ordu kurarak işgalleri durdururdu.",
  "Yunanlar Batı Anadolu'ya hiç asker çıkarmazdı."],
 ["Dayanaksız varsayım: İşgalciler kendiliğinden çekilmezdi.", "Dayanaksız varsayım: İstanbul hükûmeti işgallere karşı çıkmadı.", "Kronoloji: Yunan çıkarması Kuvâ-yı Millîye'den önce olmuştur."],
 "Kuvâ-yı Millîye düşmanı yavaşlatarak düzenli ordu kurulana kadar zaman kazandırmıştır; olmasaydı bu zaman kazanılamazdı.", "Kuvâ-yı Millîye → zaman kazandırdı.",
 kok_tipi="varsayım", beceri="varsayım"))

# 12 H1 kaynak gazete · orta
S.append(q("görselli", "orta", "H1",
 "Görselde Haziran 1919'da yayımlanmış bir gazete sayfası canlandırılmıştır.\n\n<b>Bu gazete haberi aşağıdaki gelişmelerden hangisine kaynak olarak kullanılabilir?</b>",
 ["Güney'de Fransızlara karşı direniş başlamasına", "Düzenli ordunun kurulmasına",
  "Batı Anadolu'da Yunan işgaline karşı silahlı direnişin başlamasına", "TBMM'nin açılmasına"],
 ["Karıştırılan cephe: Ayvalık Batı'dadır, Fransızlarla ilgili değildir.", "Kronoloji: Düzenli ordu 1920 sonunda kurulmaya başlanmıştır.", "Kronoloji: TBMM Nisan 1920'de açılmıştır."],
 "Ayvalık'ta 29 Mayıs 1919'da Yüzbaşı Ali Bey Yunanlara karşı ilk silahlı direnişlerden birini başlatmıştır; haber bu gelişmeyi yansıtır.", "Ayvalık → Batı'da silahlı direniş.", cevap="C",
 g=("ust", "V35", GZT, [], 34), kok_tipi="kaynak", beceri="kaynak yorumlama"))

O = [
 oy("Görselde işgaller karşısında bir araya gelerek birlik oluşturan köylüler canlandırılmıştır.",
    [("Görseldeki köylülerin oluşturduğu birliklere verilen adı yazınız.", 5, "Kuvâ-yı Millîye (millî kuvvetler)."),
     ("Bu birliklerin halk arasından çıkmasının nedenlerini açıklayınız.", 10, "Ordu terhis edilmiş, silahlara el konulmuştu; İstanbul hükûmeti işgallere karşı tepkisizdi; halk yurdunu kendisi savunmak zorunda kaldı.")],
    g=("ust", "V03", [], [], 40)),
 oy("Grafikte bir kazanın köylerinden Kuvâ-yı Millîye'ye katılan gönüllü sayıları verilmiştir (temsilî).",
    [("Grafiğe göre toplam gönüllü sayısını yazınız.", 5, "100."),
     ("Kuvâ-yı Millîye'nin gönüllülük esasına dayanmasının hem güçlü hem zayıf bir yönünü açıklayınız.", 10, "Güçlü yön: Halkın yüksek moral ve vatan sevgisiyle savaşması. Zayıf yön: Disiplin ve eğitim eksikliği, birliklerin bölgesel kalması.")],
    g=("bar", "Köylere göre gönüllüler", GNL[0], GNL[1], "kişi")),
 oy("Şemada Kuvâ-yı Millîye döneminde öne çıkan bazı kadınlar ve katkıları verilmiştir.",
    [("Şemadaki kadınlardan birini ve katkısını yazınız.", 5, "Kara Fatma: milis birliği kurup komuta etti (ya da diğerleri)."),
     ("Kadınların Millî Mücadele'deki rolünün mücadelenin niteliği hakkında ne gösterdiğini açıklayınız.", 10, "Mücadele bütün milletin katıldığı bir halk savaşıydı; cephe ve cephe gerisinde kadın erkek herkes görev aldı.")],
    g=KDN),
 oy("Görselde Haziran 1919'da yayımlanmış bir gazete sayfası canlandırılmıştır.",
    [("Haberde sözü edilen yerde direnişe öncülük eden komutanı yazınız.", 5, "Yüzbaşı Ali Bey (Çetinkaya)."),
     ("Ayvalık direnişinin önemini açıklayınız.", 10, "Yunanlara karşı ilk düzenli silahlı direnişlerden biridir; Batı Cephesi'nin oluşmasına öncülük etmiş, halka direnme cesareti vermiştir.")],
    g=("ust", "V35", GZT, [], 34)),
]
if __name__ == "__main__": set_kaydet("4", 7, S, O, tohum=2)
