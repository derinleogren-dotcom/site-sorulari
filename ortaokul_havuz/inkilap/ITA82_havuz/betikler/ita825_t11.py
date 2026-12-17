from arac import *
S = []
KON = [("Bağımsızlık", 40), ("Vatanın bütünlüğü", 35), ("Yönetim", 25)]
SBE = (["Eylül 1919", "Ekim 1919", "Kasım 1919", "Aralık 1919"], [("Şube sayısı", [40, 70, 90, 100], 0)])
KRT = ("gk", "tablo_svg", ["Çalışma", "Kararlarından biri"],
       [["Havza Genelgesi", "İşgaller mitinglerle protesto edilecek."], ["Amasya Genelgesi", "Sivas'ta millî bir kongre toplanacak."],
        ["Erzurum Kongresi", "Manda ve himaye kabul edilemez."], ["Sivas Kongresi", "Bütün cemiyetler birleştirilecek."]], [140, 248])

# 1 K2 · kolay
S.append(q("bağlam", "kolay", "K2",
 "Erzurum Kongresi'nde seçilen, Sivas Kongresi'nden sonra bütün yurdu temsil eden ve Aralık 1919'da Ankara'ya gelen kurul, hazırlık döneminde Millî Mücadele'yi yönetmiştir.\n\n<b>Sözü edilen kurul aşağıdakilerden hangisidir?</b>",
 ["Temsil Heyeti", "Mebusan Meclisi", "Ayan Meclisi", "Bakanlar Kurulu"],
 ["Karıştırılan kurum: Mebusan Meclisi İstanbul'da toplanmıştır.", "Karıştırılan kurum: Ayan Meclisi padişahın atadığı meclistir.", "Karıştırılan kurum: Bakanlar Kurulu TBMM'den sonra kurulmuştur."],
 "Temsil Heyeti (Heyet-i Temsiliye), Erzurum'da seçilmiş, Sivas'ta genişletilmiş ve Ankara'ya gelerek Millî Mücadele'yi yönetmiştir.", "Kurul → Temsil Heyeti.", cevap="A",
 beceri="kavram bilgisi"))

# 2 K1 öncüllü · orta
S.append(q("öncüllü", "orta", "K1",
 "Sivas Kongresi ile ilgili şu bilgiler verilmiştir:\n\n"
 "I. Ali Fuat Paşa Batı Anadolu Kuvâ-yı Millîye Komutanlığına getirilmiştir.\nII. İrade-i Milliye gazetesi çıkarılmıştır.\nIII. Mustafa Kemal ilk kez bir kongreye başkan seçilmiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II de doğrudur.", "Kavram yanılgısı: Mustafa Kemal Erzurum'da da başkandı.", "Kavram yanılgısı: III yanlıştır."],
 "Sivas'ta Ali Fuat Paşa komutan yapılmış ve İrade-i Milliye çıkarılmıştır. Mustafa Kemal daha önce Erzurum Kongresi'nde de başkan seçilmişti.", "I ve II.", cevap="B",
 beceri="değerlendirme"))

# 3 K3 zaman şeridi olumsuz · orta
S.append(q("görselli", "orta", "K3",
 "Zaman şeridinde hazırlık dönemine ait bazı gelişmeler verilmiş, kesik çizgili kutu boş bırakılmıştır.\n\n<b>Aşağıdakilerden hangisi boş kutuya yazılamaz?</b>",
 ["Amasya Görüşmeleri", "Temsil Heyeti'nin Ankara'ya gelişi", "Mustafa Kemal'in askerlikten istifası", "Damat Ferit hükûmetinin istifası"],
 ["Yazılabilir: Amasya Görüşmeleri Ekim 1919'dadır.", "Yazılabilir: Ankara'ya geliş Aralık 1919'dadır.", "Yazılabilir: Damat Ferit Ekim 1919'da istifa etmiştir."],
 "Boş kutu Eylül 1919 ile Ocak 1920 arasındadır. Mustafa Kemal Temmuz 1919'da istifa ettiği için bu kutuya yazılamaz.", "Temmuz → aralığın dışında.", cevap="C",
 g=("ust", "V32", ["Mayıs 1919 · Samsun'a çıkış", "Haziran 1919 · Amasya Genelgesi", "Temmuz 1919 · Erzurum Kongresi", "Eylül 1919 · Sivas Kongresi",
                   "?", "Ocak 1920 · Hâkimiyet-i Milliye"], [], 28), kok_tipi="olumsuz", beceri="kronoloji"))

# 4 K4 pasta · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte Erzurum Kongresi'nde alınan kararların konularına göre dağılımı verilmiştir (temsilî).\n\n<b>Toplam 20 karar alındığına göre yönetimle ilgili karar sayısı kaçtır?</b>",
 ["4", "5", "6", "7"],
 ["Hesap hatası: Oran %20 alınmış.", "Hesap hatası: Oran %30 alınmış.", "Hesap hatası: Oran %35 alınmış."],
 "Erzurum Kongresi'nde bağımsızlık, vatanın bütünlüğü ve yönetimle ilgili kararlar alınmıştır.", "20 × %25 = 5.", cevap="B",
 g=("pasta", "Erzurum kararları", KON), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda hazırlık dönemindeki bazı çalışmaların kararlarından birer örnek verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisi söylenebilir?</b>",
 ["Bütün kararlar İstanbul hükûmetince alınmıştır.", "Kongrelerde saltanat kaldırılmıştır.",
  "Manda ve himaye Havza Genelgesi'nde kabul edilmiştir.", "Hazırlık döneminde hem protesto hem örgütlenme kararları alınmıştır."],
 ["Tablo okuma hatası: Kararları millî hareket almıştır.", "Tablo okuma hatası: Tabloda saltanattan söz edilmez.", "Tablo okuma hatası: Manda Erzurum'da reddedilmiştir."],
 "Havza'da protesto, Amasya ve Sivas'ta örgütlenme, Erzurum'da bağımsızlık kararları alınmıştır.", "Protesto + örgütlenme.", cevap="D",
 g=KRT, beceri="tablo okuma"))

# 6 K6 eşleştirme · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada hazırlık döneminde adı geçen bazı kişiler ve o dönemdeki görevleri karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-b, II-c, III-a", "I-c, II-b, III-a", "I-b, II-a, III-c", "I-a, II-c, III-b"],
 ["Karıştırılan görev: Mustafa Kemal ile Kâzım Karabekir yer değiştirmiş.", "Karıştırılan görev: Kâzım Karabekir ile Ali Galip yer değiştirmiş.", "Karıştırılan görev: Mustafa Kemal ile Ali Galip yer değiştirmiş."],
 "Mustafa Kemal 9. Ordu Müfettişi, Kâzım Karabekir 15. Kolordu Komutanı, Ali Galip Elazığ Valisi olarak görev yapmıştır.", "I-b, II-c, III-a.", cevap="A",
 g=("gk", "eslestir", [("I", "Mustafa Kemal"), ("II", "Kâzım Karabekir"), ("III", "Ali Galip")],
    [("a", "Elazığ Valisi"), ("b", "9. Ordu Müfettişi"), ("c", "15. Kolordu Komutanı")], "Kişi", "Görev"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 venn · orta
S.append(q("görselli", "orta", "K7",
 "Venn şemasında Amasya Genelgesi ile Erzurum Kongresi'ne ait bazı özellikler verilmiş, ortak alan boş bırakılmıştır.\n\n<b>Ortak alana aşağıdakilerden hangisi yazılabilir?</b>",
 ["Temsil Heyeti'nin seçilmesi", "Sivas'ta kongre çağrısı yapılması", "Millî iradenin esas alınması", "Cemiyetlerin birleştirilmesi"],
 ["Yalnız Erzurum: Temsil Heyeti Erzurum'da seçilmiştir.", "Yalnız Amasya: Kongre çağrısı genelgededir.", "İkisinde de yok: Cemiyetler Sivas'ta birleştirilmiştir."],
 "Amasya Genelgesi'nde milletin azim ve kararı, Erzurum'da millî iradenin hâkim kılınması vurgulanmıştır.", "Ortak → millî irade.", cevap="C",
 g=("gk", "venn", "Amasya Genelgesi", "Erzurum Kongresi", ["Sivas'ta kongre çağrısı", "Gizli delegeler"], ["?"], ["Temsil Heyeti", "Manda reddi"]),
 kok_tipi="karşılaştırma", beceri="karşılaştırma"))

# 8 K8 merdiven · kolay
S.append(q("görselli", "kolay", "K8",
 "Merdivenin basamaklarına hazırlık dönemine ait gelişmeler oluş sırasına göre yazılmış, en üst basamak boş bırakılmıştır.\n\n<b>Boş basamağa aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Havza Genelgesi", "Samsun'a çıkış", "Erzurum Kongresi'nin açılışı", "Temsil Heyeti'nin Ankara'ya gelişi"],
 ["Kronoloji: Havza Genelgesi Amasya'dan öncedir.", "Kronoloji: Samsun'a çıkış en baştadır.", "Kronoloji: Erzurum Kongresi Sivas'tan öncedir."],
 "Amasya Görüşmeleri'nden (Ekim 1919) sonra Temsil Heyeti Aralık 1919'da Ankara'ya gelmiştir.", "En son → Ankara'ya geliş.", cevap="D",
 g=("ust", "V10", ["Amasya Genelgesi", "Erzurum Kongresi", "Sivas Kongresi", "Amasya Görüşmeleri", "?"], [], 32), beceri="kronoloji"))

# 9 K9 D/Y grafik · zor
S.append(q("grafikli", "zor", "K9",
 "Grafikte Sivas Kongresi'nden sonra Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti'ne bağlanan şube sayısı verilmiştir (temsilî).\n\n"
 "I. Şube sayısı her ay artmıştır.\nII. En büyük artış Eylül ile Ekim arasında olmuştur.\n"
 "III. Aralık'taki şube sayısı Eylül'dekinin 3 katıdır.\nIV. Artış, cemiyetlerin birleştirilmesinden sonra yaşanmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - Y - D", "D - D - D - D", "D - Y - Y - D", "D - D - Y - Y"],
 ["Hesap hatası: 100 ÷ 40 = 2,5'tir.", "Grafik okuma: En büyük artış 30 ile Eylül-Ekim arasıdır.", "Bilgi eksikliği: Cemiyetler Eylül'de birleştirilmiştir."],
 "Şubeler 40, 70, 90, 100 olarak her ay artmış; en büyük artış Eylül-Ekim arasındadır (30). 100 sayısı 40'ın 2,5 katıdır. Artış cemiyetlerin Sivas'ta birleştirilmesinden sonradır.", "D, D, Y, D.", cevap="A",
 g=("cizgi", "Bağlanan şubeler", SBE[0], SBE[1], "şube"), beceri="grafik okuma"))

# 10 K10 paragraf hata · orta
S.append(q("bağlam", "orta", "K10",
 "Bir öğrenci Temsil Heyeti hakkında şu paragrafı yazmıştır:\n\n"
 "(I) Temsil Heyeti Erzurum Kongresi'nde seçildi. (II) Heyetin başkanı Mustafa Kemal'di. (III) Sivas Kongresi'nde Temsil Heyeti dağıtıldı. (IV) Heyet Aralık 1919'da Ankara'ya geldi.\n\n"
 "<b>Paragraftaki numaralı cümlelerden hangisi yanlıştır?</b>",
 ["I", "II", "III", "IV"],
 ["Doğru cümle: Heyet Erzurum'da seçilmiştir.", "Doğru cümle: Başkan Mustafa Kemal'dir.", "Doğru cümle: Heyet Aralık 1919'da Ankara'ya gelmiştir."],
 "Temsil Heyeti Sivas Kongresi'nde dağıtılmamış, genişletilerek bütün yurdu temsil eder hâle getirilmiştir.", "III yanlış.", cevap="C",
 kok_tipi="hata", beceri="hata bulma"))

# 11 K12 ağaç yatay · zor
S.append(q("görselli", "zor", "K12",
 "Yukarıdaki etkinlikte Y1'den başlanarak her yargı doğru (D) ya da yanlış (Y) olarak değerlendirilip ilerlenecektir.\n\n<b>Bütün değerlendirmeleri doğru yapan öğrenci hangi çıkışa ulaşır?</b>",
 ["1", "2", "3", "4"],
 ["Kavram yanılgısı: Mustafa Kemal Erzurum'a sivil olarak katılmış, Amasya Görüşmeleri Erzurum'dan sonradır.", "Kavram yanılgısı: Mustafa Kemal Erzurum'a sivil olarak katılmıştır.", "Kavram yanılgısı: Amasya Görüşmeleri Erzurum'dan sonradır."],
 "Erzurum Kongresi bölgesel toplanmıştır (D). Mustafa Kemal kongreye askerlikten istifa etmiş bir sivil olarak katılmıştır (Y). Amasya Görüşmeleri Ekim 1919'da, Erzurum'dan sonra yapılmıştır (Y).", "D → Y → Y = 4.", cevap="D",
 g=("gk", "agac", ["Erzurum Kongresi toplanış bakımından bölgeseldir.", "Mustafa Kemal Erzurum Kongresi'ne 9. Ordu Müfettişi sıfatıyla katıldı.",
                   "Amasya Görüşmeleri Erzurum Kongresi'nden önce yapıldı."]), beceri="değerlendirme"))

# 12 Tip3c varsayım · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3c",
 "Sivas Kongresi'nde bazı delegeler bir büyük devletin mandasını savunmuş, ancak uzun tartışmalardan sonra manda ve himaye kesin olarak reddedilmiştir.\n\n"
 "<b>Sivas Kongresi'nde manda kabul edilseydi aşağıdakilerden hangisinin gerçekleşmesi en olasıdır?</b>",
 ["Temsil Heyeti'nin yetkileri kendiliğinden artmış olurdu.",
  "Tam bağımsızlık ilkesinden vazgeçilmiş ve ülke bir büyük devletin denetimine girmiş olurdu.",
  "İtilaf devletleri bütün işgalleri hemen sona erdirirdi.",
  "Millî egemenlik ilkesi daha güçlü biçimde uygulanırdı."],
 ["Dayanaksız varsayım: Manda yetkiyi büyük devlete bırakır.", "Dayanaksız varsayım: Manda işgalleri sona erdirmeyi garanti etmez.", "Ters sonuç: Manda millî egemenliği zayıflatır."],
 "Manda, bir devletin yönetiminin büyük bir devletin denetimine bırakılması demektir; kabul edilseydi tam bağımsızlıktan vazgeçilmiş olurdu.", "Manda → bağımsızlık kaybı.", cevap="B",
 kok_tipi="varsayım", beceri="varsayım"))

O = [
 oy("Grafikte Erzurum Kongresi'nde alınan kararların konularına göre dağılımı verilmiştir (temsilî).",
    [("Grafiğe göre en çok kararın alındığı konuyu yazınız.", 5, "Bağımsızlık."),
     ("Erzurum Kongresi kararlarının ulusal nitelikte sayılmasının nedenini açıklayınız.", 10, "Vatanın bütünlüğü ve bağımsızlık gibi kararlar yalnız Doğu'yu değil bütün yurdu ilgilendirmiştir.")],
    g=("pasta", "Erzurum kararları", KON)),
 oy("Grafikte Sivas Kongresi'nden sonra Anadolu ve Rumeli Müdafaa-i Hukuk Cemiyeti'ne bağlanan şube sayısı verilmiştir (temsilî).",
    [("Grafiğe göre Aralık 1919'daki şube sayısını yazınız.", 5, "100."),
     ("Şubelerin tek cemiyete bağlanmasının Temsil Heyeti'nin yönetimine katkısını açıklayınız.", 10, "Temsil Heyeti kararlarını yurdun her yerine aynı örgüt üzerinden ulaştırdı; millî hareket tek merkezden ve uyum içinde yönetildi.")],
    g=("cizgi", "Bağlanan şubeler", SBE[0], SBE[1], "şube")),
 oy("Tabloda hazırlık dönemindeki bazı çalışmaların kararlarından birer örnek verilmiştir.",
    [("Tablodaki kararlardan tam bağımsızlıkla ilgili olanı yazınız.", 5, "Manda ve himaye kabul edilemez."),
     ("Hazırlık döneminde alınan kararların Misakımillî'ye nasıl temel oluşturduğunu açıklayınız.", 10, "Vatanın bütünlüğü ve tam bağımsızlık kararları daha sonra Misakımillî'de millî sınırlar ve bağımsızlık ilkeleri olarak benimsendi.")],
    g=KRT),
]
if __name__ == "__main__": set_kaydet("5", 11, S, O, tohum=11)
