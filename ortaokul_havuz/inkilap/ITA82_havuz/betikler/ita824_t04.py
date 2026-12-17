from arac import *
S = []
CEP = (["Ayvalık", "Soma", "Akhisar", "Salihli", "Aydın"], [3, 2, 4, 5, 6])
HAB = ["“Akhisar'da millî kuvvetler düşmana baskın yaptı. Köylüler birliklere erzak ve cephane gönderiyor.” (temsilî)"]

# 1 K2 karlı yolda kadınlar · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde karlı bir kış gününde kağnıyla cepheye cephane götüren kadınlar canlandırılmıştır.\n\n<b>Görsel aşağıdakilerden hangisini en iyi yansıtır?</b>",
 ["Halkın zor koşullara rağmen millî direnişe destek verdiğini", "Cephanenin düzenli ordu birlikleriyle taşındığını",
  "Kadınların Millî Mücadele'nin dışında kaldığını", "Kış aylarında cepheye malzeme gönderilmediğini"],
 ["Dayanaksız: Görselde asker birliği yoktur.", "Ters bilgi: Kadınlar mücadelenin içindedir.", "Ters bilgi: Kışın da malzeme taşınmaktadır."],
 "Halk, ağır doğa koşullarına rağmen cepheye cephane ve erzak taşıyarak Kuvâ-yı Millîye'yi desteklemiştir.", "Kar + kadınlar + cephane → zor koşullarda destek.",
 g=("ust", "V04", [], [], 40), beceri="görsel okuma"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Mustafa Kemal'in Kuvâ-yı Millîye ile ilgili çalışmaları hakkında şu bilgiler verilmiştir:\n\n"
 "I. Kongrelerde “Kuvâ-yı Millîye'yi etkin, millî iradeyi hâkim kılmak esastır.” kararının alınmasına öncülük etmiştir.\n"
 "II. İşgaller sürerken Kuvâ-yı Millîye birliklerinin hemen dağıtılmasını istemiştir.\n"
 "III. Dağınık birlikleri tek bir merkezden yönetmeye çalışmıştır.\n\n<b>Bunlardan hangileri doğrudur?</b>",
 ["I ve III", "Yalnız I", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: III de doğrudur.", "Ters bilgi: Mustafa Kemal Kuvâ-yı Millîye'yi dağıtmak istememiştir.", "Ters bilgi: II yanlıştır."],
 "Mustafa Kemal Kuvâ-yı Millîye'yi millî iradeye bağlayıp tek merkezden yönetmeye çalışmış, düzenli ordu kurulana kadar onu desteklemiştir.", "I ve III.", cevap="A", beceri="çıkarım"))

# 3 K3 olumsuz · kolay
S.append(q("bağlam", "kolay", "K3",
 "Kuvâ-yı Millîye, Mondros'tan sonra işgallere karşı halkın kurduğu silahlı direniş birlikleridir.\n\n<b>Aşağıdakilerden hangisi Kuvâ-yı Millîye'nin özelliklerinden biri değildir?</b>",
 ["İstanbul hükûmetinin emriyle kurulması", "Gönüllülük esasına dayanması", "Bölgesel nitelik taşıması", "Halkın desteğiyle ayakta durması"],
 ["Doğru özellik: Kuvâ-yı Millîye gönüllülerden oluşur.", "Doğru özellik: Birlikler bölgeseldir.", "Doğru özellik: Halk birlikleri desteklemiştir."],
 "Kuvâ-yı Millîye, İstanbul hükûmetinin emriyle değil halkın kendi girişimiyle kurulmuştur.", "Hükûmet emri → değil.", kok_tipi="olumsuz", beceri="bilgi değerlendirme"))

# 4 K4 bar · orta
S.append(q("grafikli", "orta", "K4",
 "Grafikte Batı Anadolu'daki bazı Kuvâ-yı Millîye cephelerinde bulunan gönüllü sayısı temsilî olarak verilmiştir.\n\n<b>Grafiğe göre gönüllülerin yüzde kaçı Aydın cephesindedir?</b>",
 ["%20", "%25", "%30", "%35"],
 ["Hesap hatası: Salihli değeri alınmış gibi hesaplanmış.", "Hesap hatası: Toplam 24 alınmış.", "Hesap hatası: Toplam yanlış hesaplanmış."],
 "Batı Anadolu'da Kuvâ-yı Millîye, Yunan ilerleyişine karşı birçok bölgede cephe oluşturmuştur.", "Toplam 20; 6 ÷ 20 = %30.", cevap="C",
 g=("bar", "Cephelerdeki gönüllüler (bin, temsilî)", CEP[0], CEP[1], "bin kişi"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Kuvâ-yı Millîye ile düzenli ordu bazı özellikler bakımından karşılaştırılmıştır.\n\n<b>Tabloya göre aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Düzenli ordu da yalnızca gönüllülerden oluşmuştur.", "Kuvâ-yı Millîye'de komuta bölgesel liderlerin elindedir.",
  "Düzenli ordu merkezî bir komutaya bağlıdır.", "Disiplin bakımından düzenli ordu daha güçlüdür."],
 ["Doğru çıkarım: Komuta bölgesel liderlerdedir.", "Doğru çıkarım: Düzenli ordu TBMM'ye bağlıdır.", "Doğru çıkarım: Tabloda düzenli ordunun disiplini güçlüdür."],
 "Kuvâ-yı Millîye gönüllülerden, düzenli ordu ise askerlik yükümlülüğüyle toplanan askerlerden oluşmuştur.", "Düzenli ordu → zorunlu askerlik.",
 g=("gk", "tablo_svg", ["Özellik", "Kuvâ-yı Millîye", "Düzenli ordu"],
    [["Katılım", "Gönüllü", "Askerlik yükümlülüğü"], ["Komuta", "Bölgesel liderler", "Merkezî (TBMM)"], ["Disiplin", "Zayıf", "Güçlü"]], [96, 146, 146]),
 kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 kavram eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada Kuvâ-yı Millîye dönemiyle ilgili bazı kavramlar ve açıklamaları verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-d, III-a, IV-c", "I-d, II-b, III-a, IV-c", "I-b, II-d, III-c, IV-a", "I-b, II-a, III-d, IV-c"],
 ["Karıştırılan kavram: Kuvâ-yı Millîye ile efe yer değiştirmiş.", "Karıştırılan kavram: Müfreze ile düzenli ordu yer değiştirmiş.", "Karıştırılan kavram: Efe ile müfreze yer değiştirmiş."],
 "Kuvâ-yı Millîye millî kuvvetler, efe halk arasında yiğitliğiyle tanınan önder, müfreze küçük askerî birlik, düzenli ordu merkezî komutaya bağlı disiplinli ordudur.", "I-b, II-d, III-a, IV-c.",
 g=("gk", "eslestir", [("I", "Kuvâ-yı Millîye"), ("II", "Efe"), ("III", "Müfreze"), ("IV", "Düzenli ordu")],
    [("a", "Küçük askerî birlik"), ("b", "Halkın kurduğu millî silahlı kuvvetler"), ("c", "Merkezî komutaya bağlı, disiplinli ordu"), ("d", "Batı Anadolu'da yiğitliğiyle tanınan halk önderi")], "Kavram", "Açıklama"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 terazi · orta
S.append(q("görselli", "orta", "K7",
 "Terazinin kefelerine Kuvâ-yı Millîye ve düzenli ordu yazılmıştır.\n\n<b>Bu iki yapının ortak amacı aşağıdakilerden hangisidir?</b>",
 ["Yurdu işgalden kurtarmak", "Gönüllülerden oluşmak", "Bölgesel liderlere bağlı kalmak", "İstanbul hükûmetinin emirlerini uygulamak"],
 ["Farklılık: Yalnız Kuvâ-yı Millîye gönüllüdür.", "Farklılık: Düzenli ordu merkezî komutaya bağlıdır.", "Ters bilgi: İkisi de İstanbul hükûmetinden bağımsızdır."],
 "Kuvâ-yı Millîye ve düzenli ordu, yapıları farklı olsa da yurdu işgalden kurtarmak amacını taşımıştır.", "Ortak amaç → kurtuluş.",
 g=("ust", "V29", ["Kuvâ-yı Millîye", "Düzenli ordu"], [], 40), kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 yakınsak · kolay
S.append(q("görselli", "kolay", "K8",
 "Şemada Kuvâ-yı Millîye'nin kurulmasına yol açan nedenler verilmiş, bir neden boş bırakılmıştır.\n\n<b>Boş bırakılan kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Halkın vatanını kendi gücüyle savunma isteği", "TBMM'nin açılması", "Düzenli ordunun kurulması", "Sevr Antlaşması'nın imzalanması"],
 ["Kronoloji: TBMM Kuvâ-yı Millîye'den sonra açılmıştır.", "Kronoloji: Düzenli ordu sonradır.", "Kronoloji: Sevr 1920'dedir."],
 "Ordunun terhisi, işgaller ve hükûmetin tepkisizliği karşısında halk vatanını kendi gücüyle savunmak istemiştir.", "Neden → halkın savunma isteği.",
 g=("ust", "V07", ["Ordunun terhis edilmesi", "İzmir'in işgali", "İstanbul hükûmetinin tepkisizliği", "?", "Kuvâ-yı Millîye kuruldu."], [], 34), beceri="neden-sonuç"))

# 9 K9 D/Y Batı haritası · orta
S.append(q("görselli", "orta", "K9",
 "Haritada Batı Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Ayvalık, 2 Soma, 3 Akhisar, 4 Salihli, 5 Ödemiş, 6 Aydın, 7 Nazilli, 8 İzmir).\n\n"
 "I. 1 numaralı yerde Yunanlara karşı ilk silahlı direnişlerden biri yapılmıştır.\nII. 8 numaralı şehir Mayıs 1919'dan itibaren Yunan işgali altındadır.\n"
 "III. 6 numaralı yer çevresinde Fransızlara karşı savaşılmıştır.\nIV. 4 numaralı yer çevresinde Yunanlara karşı bir Kuvâ-yı Millîye cephesi kurulmuştur.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - D - D - D", "D - Y - Y - D", "D - D - Y - Y"],
 ["Karıştırılan düşman: Aydın çevresinde Yunanlara karşı savaşılmıştır.", "Bilgi eksikliği: İzmir 15 Mayıs 1919'da işgal edilmiştir.", "Bilgi eksikliği: Salihli'de cephe kurulmuştur."],
 "Ayvalık'ta ilk direnişlerden biri yapılmış, İzmir işgal altında kalmış, Aydın ve Salihli çevresinde Yunanlara karşı savaşılmıştır.", "D, D, Y, D.", cevap="A",
 g=("ust", "V18", [], [str(i) for i in range(1, 9)], 40), beceri="harita okuma"))

# 10 K12 ağaç taban · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki ağaçta en üstteki kutudan başlanarak her kutudaki yargı doğru ise “D”, yanlış ise “Y” yolundan ilerlenecektir.\n\n<b>Bütün yargıları doğru değerlendiren öğrenci hangi çıkışa ulaşır?</b>",
 ["2", "4", "6", "8"],
 ["Kavram yanılgısı: Kuvâ-yı Millîye gönüllülüğe dayanır.", "Kavram yanılgısı: Kuvâ-yı Millîye zorunlu askerlikle kurulmamıştır.", "Kavram yanılgısı: Doğu'da düzenli birlikler savaşmıştır."],
 "Kuvâ-yı Millîye zorunlu askerlikle kurulmamıştır (Y). Doğu'da Ermenilere karşı düzenli birlikler savaşmıştır (D). Kuvâ-yı Millîye bütün yurtta tek merkezden yönetilmemiştir (Y).", "Y → D → Y = 6.", cevap="C",
 g=("ust", "V13", ["Kuvâ-yı Millîye zorunlu askerlikle kuruldu.", "Kâzım Karabekir Batı Cephesi'nde Kuvâ-yı Millîye'yi yönetti.", "Doğu'da Ermenilere karşı düzenli birlikler savaştı.",
                   "Batı'da Yunanlara karşı savaşıldı.", "Efeler Fransızlara karşı savaştı.", "Kuvâ-yı Millîye bütün yurtta tek merkezden yönetildi.", "Kuvâ-yı Millîye halkın desteğini aldı."], [], 30, agac_ek()),
 beceri="değerlendirme"))

# 11 H1 kahve haber · zor
S.append(q("uzun şıklı + görselli", "zor", "H1",
 "Görselde 1919'da bir köy kahvesinde okunan gazete haberi temsilî olarak verilmiştir.\n\n<b>Bu habere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Kuvâ-yı Millîye hem düşmana karşı mücadele etmiş hem de ihtiyaçlarını halkın desteğiyle karşılamıştır.",
  "Kuvâ-yı Millîye'nin bütün ihtiyaçları İstanbul hükûmetince karşılanmıştır.",
  "Köylüler millî kuvvetlere karşı tarafsız kalmayı seçmiştir.",
  "Baskın, düzenli ordu birlikleri tarafından gerçekleştirilmiştir."],
 ["Dayanaksız: Haberde hükûmet desteği yoktur.", "Ters bilgi: Köylüler erzak ve cephane göndermektedir.", "Ters bilgi: Baskını millî kuvvetler yapmıştır."],
 "Kuvâ-yı Millîye baskınlarla düşmanı yıpratmış, erzak ve cephane ihtiyacını halktan karşılamıştır.", "Baskın + köylü desteği.",
 g=("ust", "V25", HAB, [], 38), beceri="kaynak yorumlama"))

# 12 Tip3d düzeltme · zor
S.append(q("bağlam", "zor", "Tip3d",
 "Bir öğrencinin ödevinde şu cümle yer almaktadır: “Kuvâ-yı Millîye, TBMM açıldıktan sonra Meclisin kararıyla kurulmuştur.”\n\n<b>Bu cümle nasıl düzeltilmelidir?</b>",
 ["Kuvâ-yı Millîye, TBMM açılmadan önce halkın kendi girişimiyle kurulmuştur.", "Kuvâ-yı Millîye, TBMM açıldıktan sonra padişahın emriyle kurulmuştur.",
  "Kuvâ-yı Millîye, Mondros imzalanmadan önce İstanbul hükûmetince kurulmuştur.", "Kuvâ-yı Millîye, Sevr'den sonra İtilaf devletlerinin izniyle kurulmuştur."],
 ["Karıştırılan kişi: Padişah Kuvâ-yı Millîye'ye karşıdır.", "Kronoloji: Kuvâ-yı Millîye Mondros'tan sonra ortaya çıkmıştır.", "Kronoloji: Kuvâ-yı Millîye Sevr'den önce kurulmuştur."],
 "Kuvâ-yı Millîye 1919'da işgallere karşı halkın kendi girişimiyle kurulmuş; TBMM ise 1920'de açılmıştır.", "Önce Kuvâ-yı Millîye, sonra TBMM.", kok_tipi="düzeltme", beceri="düzeltme"))

O = [
 oy("Grafikte Batı Anadolu'daki bazı Kuvâ-yı Millîye cephelerinde bulunan gönüllü sayısı temsilî olarak verilmiştir.",
    [("Grafiğe göre toplam gönüllü sayısını yazınız.", 5, "20 bin."),
     ("Batı Anadolu'da çok sayıda cephe kurulmasının nedenini açıklayınız.", 10, "Yunanlar İzmir'den farklı yönlere ilerlediği için her bölgenin halkı kendi yöresini savunmak üzere ayrı cepheler kurdu.")],
    g=("bar", "Cephelerdeki gönüllüler (bin, temsilî)", CEP[0], CEP[1], "bin kişi")),
 oy("Haritada Batı Anadolu'daki bazı yerler numaralarla gösterilmiştir (1 Ayvalık, 2 Soma, 3 Akhisar, 4 Salihli, 5 Ödemiş, 6 Aydın, 7 Nazilli, 8 İzmir).",
    [("Haritadaki yerlerde Kuvâ-yı Millîye'nin hangi düşmana karşı savaştığını yazınız.", 5, "Yunanlara."),
     ("Kuvâ-yı Millîye'nin bu bölgede Yunan ilerleyişine etkisini açıklayınız.", 10, "Baskınlar ve cephelerle Yunan ilerleyişini yavaşlattı; düzenli ordunun kurulması için zaman kazandırdı.")],
    g=("ust", "V18", [], [str(i) for i in range(1, 9)], 40)),
 oy("Görselde 1919'da bir köy kahvesinde okunan bir gazete haberi temsilî olarak verilmiştir.",
    [("Haberde halkın Kuvâ-yı Millîye'ye nasıl destek verdiğini yazınız.", 5, "Erzak ve cephane göndererek."),
     ("Basının Millî Mücadele'deki rolünü açıklayınız.", 10, "Gelişmeleri halka duyurdu, millî bilinci güçlendirdi, halkı direnişe katılmaya ve destek vermeye özendirdi.")],
    g=("ust", "V25", HAB, [], 38)),
 oy("Sivas Kongresi'nde “Kuvâ-yı Millîye'yi âmil, irade-i milliyeyi hâkim kılmak esastır.” kararı alındı.",
    [("Kararda geçen “irade-i milliye” ifadesinin anlamını yazınız.", 5, "Millî irade, milletin iradesi."),
     ("Bu kararın Kuvâ-yı Millîye'ye bakışı nasıl yansıttığını açıklayınız.", 10, "Kuvâ-yı Millîye kurtuluşun etkin gücü olarak kabul edildi; ancak onun millî iradeye bağlı ve tek merkezden yönlendirilmesi gerektiği vurgulandı.")]),
]
if __name__ == "__main__": set_kaydet("4", 4, S, O, tohum=3)
