from arac import *
S = []
BIR = (["Haziran 1919", "Eylül 1919", "Aralık 1919", "Mart 1920"], [("Birlik sayısı", [5, 10, 20, 25], 0)])
CEP = ("gk", "tablo_svg", ["Cephe", "İşgalci", "Mücadele eden güç"],
       [["Batı", "Yunanlar", "Kuvâ-yı Millîye birlikleri ve efeler"], ["Güney", "Fransızlar", "Kuvâ-yı Millîye ve şehir halkı"],
        ["Doğu", "Ermeniler", "15. Kolordu (düzenli birlik)"]], [70, 96, 222])

# 1 K2 kadın kağnı · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde karlı bir yolda kağnıyla cepheye cephane taşıyan kadınlar canlandırılmıştır.\n\n<b>Görsel, Millî Mücadele'nin hangi özelliğini en açık biçimde yansıtır?</b>",
 ["Cephe gerisinde de halkın mücadeleye katılmasını", "Mücadelenin yalnızca düzenli askerlerce yürütülmesini",
  "İstanbul hükûmetinin cepheye yardım göndermesini", "Savaşın yalnızca yaz aylarında sürdürülmesini"],
 ["Ters bilgi: Halk da mücadeleye katılmıştır.", "Ters bilgi: İstanbul hükûmeti millî mücadeleye karşıydı.", "Görsel okuma hatası: Görselde kış koşulları vardır."],
 "Kadınlar kağnılarla cephane ve erzak taşıyarak cephe gerisinde mücadeleye katılmıştır.", "Kağnıyla cephane → cephe gerisi.", cevap="A",
 g=("ust", "V04", [], [], 40), beceri="görsel okuma"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Kuvâ-yı Millîye ile ilgili şu yargılar verilmiştir:\n\n"
 "I. Düşmanın ilerleyişini yavaşlatmıştır.\nII. Düzenli ordunun kurulması için zaman kazandırmıştır.\nIII. Düşmanı tek başına yurttan tamamen çıkarmıştır.\n\n"
 "<b>Bunlardan hangileri Kuvâ-yı Millîye'nin katkıları arasında gösterilebilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: Zaman kazandırması da bir katkıdır.", "Abartılı yargı: Kuvâ-yı Millîye düşmanı tek başına çıkaramamıştır.", "Abartılı yargı: III yanlıştır."],
 "Kuvâ-yı Millîye düşmanı yavaşlatıp düzenli ordu kurulana kadar zaman kazandırmıştır; ancak düşmanı tek başına yurttan çıkaracak güçte değildi.", "I ve II.", cevap="B",
 beceri="değerlendirme"))

# 3 K3 yakınsak neden-sonuç · orta
S.append(q("görselli", "orta", "K3",
 "Şemada Kuvâ-yı Millîye'nin kurulmasının bazı nedenleri verilmiş, bir neden boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılamaz?</b>",
 ["İstanbul hükûmetinin işgallere karşı tepkisiz kalması", "Halkın yurdunu koruma isteği",
  "TBMM'nin düzenli ordu kurma kararı", "Silahlara el konulması"],
 ["Gerçek neden: İstanbul hükûmeti işgallere karşı tepkisizdi.", "Gerçek neden: Halk yurdunu korumak istedi.", "Gerçek neden: Mondros'la silahlara el konulmuştu."],
 "TBMM'nin düzenli ordu kurma kararı Kuvâ-yı Millîye'den sonradır; onun nedeni değil, sonrasında yaşanan bir gelişmedir.", "Düzenli ordu → sonraki gelişme.", cevap="C",
 g=("ust", "V07", ["Mondros'un ağır maddeleri", "İşgallerin başlaması", "Ordunun terhis edilmesi", "?", "Kuvâ-yı Millîye kuruldu."], [], 34),
 kok_tipi="olumsuz", beceri="neden-sonuç"))

# 4 K4 çizgi · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Batı Anadolu'daki Kuvâ-yı Millîye birliklerinin sayısındaki değişim verilmiştir (temsilî).\n\n<b>Grafiğe göre Mart 1920'deki birlik sayısı, Haziran 1919'dakinin kaç katıdır?</b>",
 ["3", "4", "5", "6"],
 ["Hesap hatası: Aralık 1919 değeri alınmış.", "Hesap hatası: Bölme eksik yapılmış.", "Hesap hatası: Fark ile oran karıştırılmış."],
 "Yunan ilerleyişi sürdükçe halkın direnişe katılımı artmış, birlik sayısı yükselmiştir.", "25 ÷ 5 = 5.", cevap="C",
 g=("cizgi", "Batı'daki birlik sayısı", BIR[0], BIR[1], "birlik"), beceri="hesaplama"))

# 5 K5 tablo cepheler · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Millî Mücadele'nin ilk yıllarında üç cephede mücadele eden güçler verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bütün cephelerde yalnızca Yunanlarla savaşılmıştır.", "Güney'de düzenli bir kolordu savaşmıştır.",
  "Batı'da Fransızlara karşı direnilmiştir.", "Doğu'da düzenli bir birlik mücadele etmiştir."],
 ["Tablo okuma hatası: Güney'de Fransızlar, Doğu'da Ermeniler vardır.", "Tablo okuma hatası: Kolordu Doğu'dadır.", "Tablo okuma hatası: Batı'da Yunanlara karşı direnilmiştir."],
 "Doğu'da dağıtılmamış olan 15. Kolordu düzenli bir birlik olarak mücadele etmiştir; Batı ve Güney'de Kuvâ-yı Millîye öne çıkmıştır.", "Doğu → düzenli birlik.", cevap="D",
 g=CEP, beceri="tablo okuma"))

# 6 K6 eşleştirme 3+4 · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemanın sol sütununda bazı kişiler, sağ sütununda mücadele ettikleri yerler verilmiştir. Sağ sütundaki yerlerden biri fazladır.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["1-b, 2-a, 3-c", "1-b, 2-d, 3-c", "1-a, 2-b, 3-c", "1-c, 2-a, 3-b"],
 ["Karıştırılan yer: Sütçü İmam Maraş'ta mücadele etmiştir.", "Karıştırılan yer: Yörük Ali Efe ile Sütçü İmam yer değiştirmiş.", "Karıştırılan yer: Kâzım Karabekir Doğu'da savaşmıştır."],
 "Yörük Ali Efe Aydın yöresinde, Sütçü İmam Maraş'ta, Kâzım Karabekir Doğu Anadolu'da mücadele etmiştir.", "1-b, 2-a, 3-c.", cevap="A",
 g=("ust", "V34", ["Yörük Ali Efe", "Sütçü İmam", "Kâzım Karabekir", "Maraş", "Aydın yöresi", "Kars ve çevresi", "Antep"], [], 40, eslestir_ek(3, 4)),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 terazi fark · orta
S.append(q("görselli", "orta", "K7",
 "Terazinin kefelerine Batı'daki ve Güney'deki Kuvâ-yı Millîye direnişi yazılmıştır.\n\n<b>Bu iki direniş arasındaki temel fark aşağıdakilerden hangisidir?</b>",
 ["Halkın gönüllü olarak katılması", "Karşı konulan işgalci devlet",
  "Düzenli ordu kurulmadan önce başlaması", "Yurdu kurtarma amacı taşıması"],
 ["Ortak yön: İkisinde de halk gönüllü katılmıştır.", "Ortak yön: İkisi de düzenli ordudan önce başlamıştır.", "Ortak yön: İkisinin de amacı yurdu kurtarmaktır."],
 "Batı'da Yunanlara, Güney'de Fransızlara karşı direnilmiştir; diğer özellikler iki direnişte ortaktır.", "Fark → işgalci devlet.", cevap="B",
 g=("ust", "V29", ["Batı'daki direniş", "Güney'deki direniş"], [], 40), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 merdiven · kolay
S.append(q("görselli", "kolay", "K8",
 "Merdivenin basamaklarına bazı gelişmeler oluş sırasına göre yazılmış, bir basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Mondros Ateşkes Antlaşması imzalandı.", "Sakarya Meydan Muharebesi kazanıldı.", "Mudanya Ateşkesi imzalandı.", "TBMM açıldı."],
 ["Kronoloji: Mondros işgallerden öncedir.", "Kronoloji: Sakarya I. İnönü'den sonradır.", "Kronoloji: Mudanya 1922'dedir."],
 "Kuvâ-yı Millîye'nin kurulmasından sonra 23 Nisan 1920'de TBMM açılmış, ardından düzenli ordu kurulmuş ve I. İnönü kazanılmıştır.", "Kuvâ-yı Millîye → TBMM → düzenli ordu.", cevap="D",
 g=("ust", "V30", ["İşgaller başladı.", "Kuvâ-yı Millîye kuruldu.", "?", "Düzenli ordu kuruldu.", "I. İnönü kazanıldı."], [], 34), beceri="kronoloji"))

# 9 K9 D/Y Türkiye haritası · zor
S.append(q("görselli", "zor", "K9",
 "Haritada bazı yerler numaralarla gösterilmiştir (1 Ayvalık, 2 İzmir, 3 Adana, 4 Maraş, 5 Urfa, 6 Kars).\n\n"
 "I. 1 ve 2 numaralı yerler Yunan işgaline uğramıştır.\nII. 4 numaralı şehir Fransızlara karşı direnmiştir.\n"
 "III. 6 numaralı yerde Fransızlara karşı savaşılmıştır.\nIV. 5 numaralı şehir Yunanlarca işgal edilmiştir.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - Y", "D - Y - Y - Y", "D - D - D - Y", "Y - D - Y - Y"],
 ["Bilgi eksikliği: Maraş Fransızlara karşı direnmiştir.", "Karıştırılan düşman: Doğu'da Ermenilere karşı savaşılmıştır.", "Harita okuma: Ayvalık ve İzmir Yunanlarca işgal edilmiştir."],
 "Ayvalık ve İzmir Yunanlarca işgal edilmiş, Maraş Fransızlara karşı direnmiştir; Doğu'da (Kars) Ermenilere karşı savaşılmış, Urfa Fransız işgaline uğramıştır.", "D, D, Y, Y.", cevap="A",
 g=("ust", "V19", [], [str(i) for i in range(1, 7)], 44), beceri="harita okuma"))

# 10 K10 kartlar · orta
S.append(q("görselli", "orta", "K10",
 "Bir öğrenci Kuvâ-yı Millîye konusunu tekrar ederken numaralı altı kart hazırlamıştır.\n\n<b>Öğrenci hangi kartta bilgi hatası yapmıştır?</b>",
 ["2", "3", "4", "5"],
 ["Doğru kart: Efeler Batı'da direnişi örgütlemiştir.", "Doğru kart: Pozantı Kongresi Güney'deki direniş için toplanmıştır.", "Doğru kart: Birlikler sonradan düzenli orduya katılmıştır."],
 "İstanbul hükûmeti Kuvâ-yı Millîye'ye silah göndermemiş, tersine bu birliklere karşı çıkmıştır.", "5. kart yanlış.", cevap="D",
 g=("ust", "V32", ["Kuvâ-yı Millîye “millî kuvvetler” demektir.", "Efeler Batı Anadolu'da direniş örgütledi.", "Pozantı Kongresi Güney'deki direniş için toplandı.",
                   "Birlikler zamanla düzenli orduya katıldı.", "İstanbul hükûmeti birliklere silah gönderdi.", "Halk birliklere erzak sağladı."], [], 30, kart_ek(6)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K13 görüş · zor
S.append(q("bağlam", "zor", "K13",
 "Öğretmen “Kuvâ-yı Millîye neden düzenli orduya katıldı?” sorusunu sormuş, öğrenciler şu cevapları vermiştir:\n\n"
 "Elif: Kuvâ-yı Millîye düşmanı yurttan çıkardığı için artık gerek kalmamıştı.\n"
 "Mert: Büyük düşman ordularına karşı disiplinli ve merkezden yönetilen bir güç gerekiyordu.\n"
 "Selin: Halk Kuvâ-yı Millîye'yi desteklemeyi bırakmıştı.\n"
 "Kerem: İstanbul hükûmeti birliklerin dağıtılmasını istemişti.\n\n"
 "<b>Hangi öğrencinin cevabı doğrudur?</b>",
 ["Elif", "Mert", "Selin", "Kerem"],
 ["Ters bilgi: Düşman henüz yurttan çıkarılmamıştı.", "Ters bilgi: Halk desteği sürmüştü.", "Yanlış gerekçe: Karar TBMM'ye aittir."],
 "Düzenli ordulara karşı başarı için disiplinli, eğitimli ve merkezî komutaya bağlı bir ordu gerekiyordu; bu nedenle TBMM düzenli orduyu kurdu.", "Mert doğru.", cevap="B",
 kok_tipi="görüş", beceri="değerlendirme"))

# 12 Tip3d düzeltme · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3d",
 "Bir öğrenci defterine şu cümleyi yazmıştır: “Sivas Kongresi'nde Kuvâ-yı Millîye birliklerinin dağıtılmasına karar verilmiştir.”\n\n"
 "<b>Bu cümle aşağıdakilerden hangisi biçiminde düzeltilmelidir?</b>",
 ["Sivas Kongresi'nde Kuvâ-yı Millîye'nin İstanbul hükûmetine bağlanmasına karar verilmiştir.",
  "Sivas Kongresi'nde Kuvâ-yı Millîye'nin yalnızca Doğu'da savaşmasına karar verilmiştir.",
  "Sivas Kongresi'nde Kuvâ-yı Millîye'yi etken, millî iradeyi hâkim kılmanın esas olduğu kararlaştırılmıştır.",
  "Sivas Kongresi'nde Kuvâ-yı Millîye'nin yerine manda yönetiminin getirilmesine karar verilmiştir."],
 ["Yanlış düzeltme: Kongre İstanbul hükûmetinden bağımsız hareket etmiştir.", "Yanlış düzeltme: Kuvâ-yı Millîye bütün cephelerde etkiliydi.", "Yanlış düzeltme: Sivas'ta manda reddedilmiştir."],
 "Sivas Kongresi'nde “Kuvâ-yı Millîye'yi âmil, irade-i milliyeyi hâkim kılmak esastır.” kararı alınmıştır.", "Âmil = etken, irade-i milliye = millî irade.", cevap="C",
 kok_tipi="düzeltme", beceri="düzeltme"))

O = [
 oy("Görselde karlı bir yolda kağnıyla cepheye cephane taşıyan kadınlar canlandırılmıştır.",
    [("Görseldeki kadınların yaptığı işi yazınız.", 5, "Cepheye kağnıyla cephane taşıyor."),
     ("Cephe gerisindeki bu tür çalışmaların Kuvâ-yı Millîye için neden önemli olduğunu açıklayınız.", 10, "Kuvâ-yı Millîye'nin silah, cephane ve erzak ihtiyacı halkın desteğiyle karşılandı; cephe gerisi olmadan birlikler savaşamazdı.")],
    g=("ust", "V04", [], [], 40)),
 oy("Grafikte Batı Anadolu'daki Kuvâ-yı Millîye birliklerinin sayısındaki değişim verilmiştir (temsilî).",
    [("Grafiğe göre birlik sayısının en çok arttığı dönemi yazınız.", 5, "Eylül 1919 ile Aralık 1919 arası (10 birlik artış)."),
     ("Birlik sayısının artmasının nedenlerini açıklayınız.", 10, "Yunan ilerleyişi ve işgallerin yayılması, halkın tepkisi, kongrelerle birliklerin örgütlenmesi.")],
    g=("cizgi", "Batı'daki birlik sayısı", BIR[0], BIR[1], "birlik")),
 oy("Tabloda Millî Mücadele'nin ilk yıllarında üç cephede mücadele eden güçler verilmiştir.",
    [("Güney'de karşı konulan işgalci devleti yazınız.", 5, "Fransa."),
     ("Doğu'daki mücadelenin Batı ve Güney'den farkını açıklayınız.", 10, "Doğu'da dağıtılmamış 15. Kolordu düzenli bir birlik olarak savaştı; Batı ve Güney'de ise gönüllü Kuvâ-yı Millîye birlikleri öne çıktı.")],
    g=CEP),
 oy("Sivas Kongresi'nde “Kuvâ-yı Millîye'yi âmil, irade-i milliyeyi hâkim kılmak esastır.” kararı alınmıştır.",
    [("Bu karardaki “irade-i milliye” kavramının günümüz Türkçesindeki karşılığını yazınız.", 5, "Millî irade."),
     ("Bu kararın millî egemenlik anlayışıyla ilişkisini açıklayınız.", 10, "Mücadelenin halkın gücüne dayanacağı ve yönetimde milletin iradesinin esas alınacağı vurgulanmıştır; bu da millî egemenliğin temelidir.")]),
]
if __name__ == "__main__": set_kaydet("4", 8, S, O, tohum=3)
