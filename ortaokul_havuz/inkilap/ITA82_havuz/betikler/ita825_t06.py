from arac import *
S = []
MIT = (["1. hafta", "2. hafta", "3. hafta", "4. hafta"], [("Miting sayısı", [10, 25, 40, 30], 0)])
CAL = ("gk", "tablo_svg", ["Çalışma", "Yeri", "Niteliği"],
       [["Havza Genelgesi", "Havza", "Protesto çağrısı"], ["Amasya Genelgesi", "Amasya", "Mücadelenin yol haritası"],
        ["Erzurum Kongresi", "Erzurum", "Bölgesel toplanış"], ["Sivas Kongresi", "Sivas", "Ulusal toplanış"]], [130, 90, 168])
ALG = ["“İstanbul hükûmetinin görevlendirdiği Ali Galip'in kongreyi basmak için hazırlandığı öğrenilmiştir. Girişim önlenmiştir.” (temsilî)"]

# 1 K2 gece masa · kolay
S.append(q("görselli", "kolay", "K2",
 "Görselde Haziran 1919'da Amasya'da bir gece kaleme alınan genelge kâğıtları canlandırılmıştır.\n\n<b>Bu genelgeye “ihtilal beyannamesi” denmesinin nedeni aşağıdakilerden hangisidir?</b>",
 ["İstanbul hükûmetini tanımayarak millet adına yeni bir yol çizmesi", "Padişaha bağlılığın yeniden ilan edilmesi",
  "İtilaf devletlerinden yardım istenmesi", "Ordunun terhis edilmesinin kabul edilmesi"],
 ["Ters yorum: Genelge padişaha bağlılık ilanı değildir.", "Ters yorum: Genelge işgalcilere karşıdır.", "Ters yorum: Genelge direnişi örgütler."],
 "Amasya Genelgesi'nde İstanbul hükûmetinin görevini yapamadığı belirtilmiş ve kurtuluşun milletin azim ve kararıyla olacağı ilan edilmiştir; bu nedenle ihtilal beyannamesi sayılır.", "İstanbul tanınmadı → ihtilal.", cevap="A",
 g=("ust", "V07", [], [], 40), beceri="yorumlama"))

# 2 K1 öncüllü · kolay
S.append(q("öncüllü", "kolay", "K1",
 "Temsil Heyeti ile ilgili şu bilgiler verilmiştir:\n\n"
 "I. İlk kez Erzurum Kongresi'nde seçilmiştir.\nII. Sivas Kongresi'nden sonra bütün yurdu temsil eder hâle gelmiştir.\nIII. Aralık 1919'da Ankara'ya gelmiştir.\n\n"
 "<b>Bunlardan hangileri doğrudur?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 ["Eksik değerlendirme: II ve III de doğrudur.", "Eksik değerlendirme: III de doğrudur.", "Eksik değerlendirme: I de doğrudur."],
 "Temsil Heyeti Erzurum'da seçilmiş, Sivas'ta genişletilerek bütün yurdu temsil etmiş, 27 Aralık 1919'da Ankara'ya gelmiştir.", "I, II ve III.", cevap="D",
 beceri="değerlendirme"))

# 3 K3 miting · orta
S.append(q("görselli", "orta", "K3",
 "Görselde Havza Genelgesi'nden sonra yapılan bir miting canlandırılmıştır.\n\n<b>Aşağıdakilerden hangisi Havza Genelgesi'nde istenenlerden biri değildir?</b>",
 ["İşgallerin mitinglerle protesto edilmesi", "Protesto telgraflarının çekilmesi", "Sivas'ta millî bir kongre toplanması", "Azınlıklara kötü davranılmaması"],
 ["Havza'da istenmiştir: Mitingler.", "Havza'da istenmiştir: Telgraflar.", "Havza'da istenmiştir: Yabancılara müdahale fırsatı verilmemesi için azınlıklara dokunulmaması."],
 "Sivas'ta millî kongre toplanması Amasya Genelgesi'nde duyurulmuştur.", "Sivas kongresi → Amasya.", cevap="C",
 g=("ust", "V30", ["Havza Genelgesi'nden sonra bir miting, 1919 (temsilî)"], [], 40), kok_tipi="olumsuz", beceri="ayırt etme"))

# 4 K4 çizgi toplam · kolay
S.append(q("grafikli", "kolay", "K4",
 "Grafikte Havza Genelgesi'nden sonraki dört haftada yurt genelinde yapılan miting sayıları verilmiştir (temsilî).\n\n<b>Grafiğe göre dört haftada toplam kaç miting yapılmıştır?</b>",
 ["95", "100", "105", "110"],
 ["Hesap hatası: Bir hafta 10 eksik alınmış.", "Hesap hatası: 3. hafta 35 alınmış.", "Hesap hatası: 4. hafta 35 alınmış."],
 "Havza Genelgesi'nden sonra mitingler hızla yayılmış, halkın millî bilinci güçlenmiştir.", "10 + 25 + 40 + 30 = 105.", cevap="C",
 g=("cizgi", "Miting sayısı", MIT[0], MIT[1], "miting"), beceri="hesaplama"))

# 5 K5 tablo · orta
S.append(q("görselli", "orta", "K5",
 "Tabloda Mustafa Kemal'in hazırlık dönemindeki bazı çalışmaları verilmiştir.\n\n<b>Tablodaki bilgilere göre aşağıdakilerden hangisine ulaşılamaz?</b>",
 ["Çalışmaların Anadolu'nun farklı şehirlerinde yapıldığına", "Kongrelerin İstanbul hükûmetinin izniyle toplandığına",
  "Sivas Kongresi'nin ulusal nitelikte toplandığına", "Havza Genelgesi'nin bir protesto çağrısı olduğuna"],
 ["Ulaşılabilir: Yeri sütununda farklı şehirler vardır.", "Ulaşılabilir: Niteliği sütununda yazılıdır.", "Ulaşılabilir: Niteliği sütununda yazılıdır."],
 "Tabloda kongrelerin izinle toplandığına dair bilgi yoktur; üstelik İstanbul hükûmeti kongreleri engellemeye çalışmıştır.", "İzin bilgisi yok.", cevap="B",
 g=CAL, kok_tipi="olumsuz", beceri="tablo okuma"))

# 6 K6 eşleştirme kişiler · kolay
S.append(q("görselli", "kolay", "K6",
 "Şemada hazırlık döneminde adı geçen bazı kişiler ve ilgili oldukları gelişmeler karışık olarak verilmiştir.\n\n<b>Doğru eşleştirme aşağıdakilerden hangisidir?</b>",
 ["I-c, II-a, III-b", "I-a, II-c, III-b", "I-b, II-a, III-c", "I-c, II-b, III-a"],
 ["Karıştırılan kişi: Ali Galip ile Damat Ferit yer değiştirmiş.", "Karıştırılan kişi: Ali Galip ile Salih Paşa yer değiştirmiş.", "Karıştırılan kişi: Damat Ferit ile Salih Paşa yer değiştirmiş."],
 "Ali Galip Sivas Kongresi'ni engellemeye çalışmış, Damat Ferit haberleşmenin kesilmesiyle istifa etmiş, Salih Paşa Amasya Görüşmeleri'ne katılmıştır.", "I-c, II-a, III-b.", cevap="A",
 g=("gk", "eslestir", [("I", "Ali Galip"), ("II", "Damat Ferit"), ("III", "Salih Paşa")],
    [("a", "Haberleşmenin kesilmesiyle istifa eden sadrazam"), ("b", "Amasya Görüşmeleri'nde İstanbul hükûmetinin temsilcisi"), ("c", "Sivas Kongresi'ni engelleme girişimi")], "Kişi", "Gelişme"),
 kok_tipi="eşleştirme", beceri="kavram bilgisi"))

# 7 K7 kartlar sıralama · orta
S.append(q("görselli", "orta", "K7",
 "Numaralı kartlarda hazırlık dönemine ait gelişmeler karışık olarak verilmiştir.\n\n<b>Gelişmeler oluş sırasına göre dizildiğinde dördüncü sırada hangi numaralı kart yer alır?</b>",
 ["1", "3", "5", "6"],
 ["Kronoloji: Sivas Kongresi beşinci sıradadır.", "Kronoloji: Amasya Görüşmeleri en sondadır.", "Kronoloji: Amasya Genelgesi üçüncü sıradadır."],
 "Doğru sıra: Samsun'a çıkış (2), Havza Genelgesi (4), Amasya Genelgesi (6), Erzurum Kongresi (5), Sivas Kongresi (1), Amasya Görüşmeleri (3).", "Dördüncü → 5.", cevap="C",
 g=("ust", "V12", ["Sivas Kongresi", "Samsun'a çıkış", "Amasya Görüşmeleri", "Havza Genelgesi", "Erzurum Kongresi", "Amasya Genelgesi"], [], 32, kart_ek(6)),
 kok_tipi="sıralama", beceri="kronoloji"))

# 8 K8 ıraksak · orta
S.append(q("görselli", "orta", "K8",
 "Şemada Amasya Görüşmeleri'nin bazı sonuçları verilmiş, bir kutu boş bırakılmıştır.\n\n<b>Boş kutuya aşağıdakilerden hangisi yazılabilir?</b>",
 ["Saltanat kaldırıldı.", "Millî hareketin meşruluğu güçlendi.", "TBMM açıldı.", "Manda yönetimi kabul edildi."],
 ["Kronoloji: Saltanat 1922'de kaldırılmıştır.", "Kronoloji: TBMM Nisan 1920'de açılmıştır.", "Ters bilgi: Manda reddedilmiştir."],
 "İstanbul hükûmetinin Temsil Heyeti'ni tanıması millî hareketin meşruluğunu güçlendirmiştir.", "Tanınma → meşruluk.", cevap="B",
 g=("ust", "V18", ["Amasya Görüşmeleri (Ekim 1919)", "İstanbul hükûmeti Temsil Heyeti'ni tanıdı.", "Sivas kararları kabul edilmiş oldu.", "Mebusan Meclisi seçimlerine gidildi.", "?"], [], 32),
 beceri="neden-sonuç"))

# 9 K9 D/Y Ankara yolu · zor
S.append(q("görselli", "zor", "K9",
 "Haritada dört yer numaralarla gösterilmiş ve oklarla birleştirilmiştir (1 Sivas, 2 Kayseri, 3 Kırşehir, 4 Ankara).\n\n"
 "I. Oklar Temsil Heyeti'nin Ankara'ya gidişini gösterir.\nII. 4 numaralı şehir, demiryolu bağlantısı gibi özellikleri nedeniyle tercih edilmiştir.\n"
 "III. 1 numaralı şehirde Erzurum Kongresi toplanmıştır.\nIV. Bu yolculuk 1919 yılının sonunda yapılmıştır.\n\n"
 "<b>Yargıların doğru (D) ya da yanlış (Y) olarak işaretlenmesi aşağıdakilerden hangisidir?</b>",
 ["D - D - D - D", "D - D - Y - D", "D - Y - Y - D", "D - D - Y - Y"],
 ["Kavram yanılgısı: Sivas'ta Sivas Kongresi toplanmıştır.", "Bilgi eksikliği: Ankara demiryolu nedeniyle de seçilmiştir.", "Kronoloji: Yolculuk Aralık 1919'dadır."],
 "Temsil Heyeti Aralık 1919'da Sivas'tan Ankara'ya gelmiştir; Ankara demiryolu, güvenlik ve cepheye yakınlık nedeniyle seçilmiştir. Sivas'ta Sivas Kongresi toplanmıştır.", "D, D, Y, D.", cevap="B",
 g=("ust", "V24", [], ["1", "2", "3", "4"], 44), beceri="harita okuma"))

# 10 K10 kartlar4 · orta
S.append(q("görselli", "orta", "K10",
 "Numaralı kartlara Sivas Kongresi ile ilgili bilgiler yazılmıştır.\n\n<b>Hangi numaralı karttaki bilgi yanlıştır?</b>",
 ["1", "2", "3", "4"],
 ["Doğru kart: Kongre Eylül 1919'da toplanmıştır.", "Doğru kart: Manda kesin olarak reddedilmiştir.", "Doğru kart: Cemiyetler birleştirilmiştir."],
 "Temsil Heyeti ilk kez Erzurum Kongresi'nde seçilmiş, Sivas'ta genişletilmiştir.", "4. kart yanlış.", cevap="D",
 g=("ust", "V33", ["Eylül 1919'da toplandı.", "Manda kesin olarak reddedildi.", "Cemiyetler birleştirildi.", "Temsil Heyeti ilk kez seçildi."], [], 32, kart_ek(4)),
 kok_tipi="hata", beceri="hata bulma"))

# 11 K11 hipotez telgraf · zor
S.append(q("görselli", "zor", "K11",
 "Görselde Sivas Kongresi sırasında bir telgrafhaneye ulaşan mesaj canlandırılmıştır. Bir öğrenci “İstanbul hükûmeti Sivas Kongresi'nin toplanmasını istememiştir.” hipotezini kurmuştur.\n\n<b>Mesajdaki hangi ifade bu hipotezi en güçlü biçimde destekler?</b>",
 ["“Girişim önlenmiştir.”", "“öğrenilmiştir”", "“(temsilî)”", "“İstanbul hükûmetinin görevlendirdiği Ali Galip'in kongreyi basmak için hazırlandığı”"],
 ["Zayıf kanıt: Sonucu gösterir, hükûmetin tutumunu göstermez.", "İlgisiz kanıt: Haberin alındığını gösterir.", "İlgisiz kanıt: Canlandırma olduğunu belirtir."],
 "Hükûmetin görevlendirdiği birinin kongreyi basmaya hazırlanması, İstanbul hükûmetinin kongreye karşı olduğunu gösterir.", "Hükûmet görevlendirdi → karşıydı.", cevap="D",
 g=("ust", "V26", ALG, [], 36), kok_tipi="hipotez", beceri="kanıt değerlendirme"))

# 12 Tip3k karar · zor
S.append(q("bağlam + uzun şıklı", "zor", "Tip3k",
 "Haziran 1919'da Amasya Genelgesi'ni okuyan bir şehrin temsilcisi, Sivas'taki kongreye katılmak üzere seçilmiştir. Yolda İstanbul hükûmetinin ve işgalcilerin delegeleri engelleyebileceğini bilmektedir. Kongreye ulaşmayı en önemli görevi saymaktadır.\n\n"
 "<b>Bu temsilcinin alacağı karar aşağıdakilerden hangisi olur?</b>",
 ["Kimliğini gizleyerek yola çıkmak ve kongreye ulaşmaya çalışmak", "Yola çıkmadan önce İstanbul hükûmetinden izin istemek",
  "Kongreye katılmaktan vazgeçip şehrinde beklemek", "İşgal kuvvetlerine bilgi vererek güvenli geçiş istemek"],
 ["Ters tutum: Hükûmet kongreyi engellemek istiyordu.", "Ters tutum: Görevden vazgeçmektir.", "Ters tutum: Kongreyi tehlikeye atar."],
 "Amasya Genelgesi'nde delegelerin kimliklerini gizleyerek yola çıkmaları istenmiştir.", "Gizli yolculuk → Amasya Genelgesi.", cevap="A",
 kok_tipi="karar", beceri="karar verme"))

O = [
 oy("Görselde Haziran 1919'da Amasya'da bir gece kaleme alınan genelge kâğıtları canlandırılmıştır.",
    [("Amasya Genelgesi'nde Millî Mücadele'nin yöntemi olarak belirtilen ifadeyi yazınız.", 5, "Milletin bağımsızlığını yine milletin azim ve kararı kurtaracaktır."),
     ("Amasya Genelgesi'nin millî egemenlik düşüncesiyle ilişkisini açıklayınız.", 10, "Kurtuluş padişaha veya hükûmete değil milletin iradesine bağlandı; bu, egemenliğin millete ait olduğu düşüncesinin ilk açık ifadesidir.")],
    g=("ust", "V07", [], [], 40)),
 oy("Grafikte Havza Genelgesi'nden sonraki dört haftada yapılan miting sayıları verilmiştir (temsilî).",
    [("Grafiğe göre en çok mitingin yapıldığı haftayı yazınız.", 5, "3. hafta (40 miting)."),
     ("Mitinglerin Millî Mücadele'ye katkısını açıklayınız.", 10, "Halk işgallere karşı birleşti, millî bilinç güçlendi; dünya kamuoyuna Türk milletinin işgalleri kabul etmediği gösterildi.")],
    g=("cizgi", "Miting sayısı", MIT[0], MIT[1], "miting")),
 oy("Tabloda Mustafa Kemal'in hazırlık dönemindeki bazı çalışmaları verilmiştir.",
    [("Tablodaki çalışmalardan ulusal nitelikte toplananı yazınız.", 5, "Sivas Kongresi."),
     ("Genelgelerden kongrelere geçişin Millî Mücadele'nin örgütlenmesindeki anlamını açıklayınız.", 10, "Önce halka çağrı yapıldı ve tepki örgütlendi; ardından seçilmiş temsilcilerle kararlar alındı ve Temsil Heyeti gibi bir yönetim kuruldu.")],
    g=CAL),
 oy("Haritada Temsil Heyeti'nin 1919 sonunda izlediği yol gösterilmiştir (1 Sivas, 2 Kayseri, 3 Kırşehir, 4 Ankara).",
    [("Temsil Heyeti'nin yola çıktığı şehri yazınız.", 5, "Sivas."),
     ("Temsil Heyeti'nin Ankara'ya gelmesinin sonraki gelişmelere etkisini açıklayınız.", 10, "Ankara millî hareketin merkezi oldu; İstanbul'un işgalinden sonra TBMM Ankara'da açıldı.")],
    g=("ust", "V24", [], ["1", "2", "3", "4"], 44)),
]
if __name__ == "__main__": set_kaydet("5", 6, S, O, tohum=6)
