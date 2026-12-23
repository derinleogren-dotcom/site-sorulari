# .gz: yanıt katmanı; öğrencide gizli, öğretmende cevap metnine konan AC stiliyle görünür
GZ = lambda s: f'<g class="gz" style="display:none">{s}</g>'
AC = "<style>.gz{display:inline!important}.gy{display:none}</style>"
KR = "#c0392b"
KH = [9, 8, 11, 9, 10, 7, 9, 10, 8, 9]; LH = [4, 12, 2, 18, 8, 4, 13, 10, 3, 16]
SA = ["07.00", "09.00", "11.00", "13.00", "15.00", "17.00", "19.00"]; OR = [8, 10, 6, 5, 7, 14, 11]
tek = lambda x, y: f'<circle cx="{x}" cy="{y}" r="15" fill="#1f2a33"/><circle cx="{x}" cy="{y}" r="6" fill="#cfd8e3"/>'
gor = K.svg(400, 226, K.dik(0, 196, 400, 30, "#dfe4ea") + K.dik(150, 70, 236, 116, "#2563eb", "#1e3a8a", 14, 2) + K.dik(164, 86, 208, 44, "#e8efff", "#1e3a8a", 5, 2) + "".join(K.cz(164 + 52 * i, 86, 164 + 52 * i, 130, "#1e3a8a", 3) for i in (1, 2, 3)) + K.dik(222, 140, 94, 28, "#1f2a33", rx=5) + K.yaz(269, 161, "EK SEFER", 18, "#fbbf24", w=700) + tek(200, 188) + tek(336, 188) + K.cz(52, 60, 52, 200, "#5b6b7a", 6) + K.dik(6, 18, 94, 44, "#f59e0b", "#8a5a00", 8, 2) + K.yaz(53, 48, "DURAK", 23, w=700) + K.dik(16, 70, 74, 40, "#fff", "#5b6b7a", 4, 1.6) + K.yaz(53, 98, "K · L", 23, w=700))
def nokta2():
    o = ""; X = lambda v: 66 + v * 28.6
    for y, ad, V in ((92, "K", KH), (196, "L", LH)):
        o += K.yaz(24, y + 5, ad, 20, K.K, w=700) + K.cz(52, y, 636, y, K.C, 2)
        for v in range(21): o += K.cz(X(v), y - 5, X(v), y + 5, K.C, 1.5) + K.yaz(X(v), y + 22, v, 15)
        for v in set(V): o += GZ("".join(f'<circle cx="{X(v):.1f}" cy="{y - 14 - 16 * t}" r="6.5" fill="{KR}"/>' for t in range(V.count(v))))
    return K.svg(650, 246, o + K.yaz(340, 240, "Bekleme süresi (dakika)", 15, K.K, w=700))
def gun():
    o = ""; X = lambda i: 70 + 82 * i; Y = lambda v: 196 - 11 * v
    for v in range(0, 17, 2): o += K.cz(48, Y(v), 590, Y(v), K.C if not v else "#c9d2de", 1.8 if not v else 1) + K.yaz(40, Y(v) + 5, v, 15, a="end")
    for i, s in enumerate(SA): o += K.cz(X(i), Y(16), X(i), Y(0), "#c9d2de", 1) + K.yaz(X(i), 216, s, 15)
    o += K.cz(48, Y(16), 48, Y(0), K.C, 1.8)
    o += GZ("".join(K.cz(X(i), Y(OR[i]), X(i+1), Y(OR[i+1]), KR, 2.6) for i in range(6)) + "".join(f'<circle cx="{X(i)}" cy="{Y(v)}" r="5.5" fill="{KR}"/>' for i, v in enumerate(OR)))
    return K.svg(600, 224, o)
yz = lambda L: ", ".join(map(str, L))
E = dict(kod="MAT.7.6.1", sinif=7, cikti="Kategorik veya nicel (sürekli) veri ile çalışabilme ve veriye dayalı karar verebilme", tur="Karar verme (konu sonu)", ad="Ek Sefer Hangi Hatta?", calisma="Grup çalışması (3-4 kişi)", sure="40 dakika",
 amac="Bir araştırmayı planlamak, bekleme sürelerini uygun grafik ve özetlerle inceleyip kanıta dayalı karar vermek.",
 giris="<p>Belediyenin tek bir ek otobüsü vardır. Otobüs K ya da L hattına, günün tek bir saatinde ek sefer yapacaktır.</p><p>Belediyenin hedefi şudur: <b>Her on yolcudan en az sekizi en çok 10 dakika beklesin.</b> Ek seferin hattına ve saatine sizin grubunuz karar verecektir.</p>",
 gorsel=gor, gorsel_mm=62, kes=3,
 gorevler=[
  ("ARAŞTIRMAYI PLANLA", "Bekleme sürelerini siz ölçseydiniz nasıl bir yol izlerdiniz? Planınızı tabloya yazınız.", [("tablo", ["Planın adımı", "Grubumuzun planı"], [
    ["Araştırma sorumuz", C("K ve L hatlarında yolcuların bekleme süreleri nasıl farklılaşıyor?")],
    ["Evren: Kimler hakkında karar vereceğiz?", C("K ve L hatlarını kullanan bütün yolcular")],
    ["Örneklem: Kimleri ölçeceğiz, nasıl seçeceğiz?", C("Her hattan, farklı gün ve saatlerde durağa gelenlerden rastgele seçilen yolcular")],
    ["Süreyi nasıl ölçüp kaydedeceğiz?", C("Yolcu durağa gelince süreölçer başlatılır, otobüse binince durdurulur; dakika olarak yazılır.")],
    ["İzin ve gizlilik için ne yapacağız?", C("Belediyeden ve yolculardan izin alınır, yolcuların adı yazılmaz.")]], [1.5, 3], 13)], "Yanıtlar örnektir. Araştırma sorusu ölçülebilir olmalı, iki hattı karşılaştırmalıdır."),
  ("VERİYİ GÖRÜNÜR YAP", "Belediye, bir salı sabahı her hatta 10 yolcunun bekleme süresini ölçmüştür. Verileri nokta grafiğiyle gösteriniz.", [("kart", [("K hattı (dakika)", yz(KH)), ("L hattı (dakika)", yz(LH))]), ("svg", nokta2(), 172)], AC + "Her ölçüm bir nokta: K'de noktalar 9'un çevresinde toplanır, L'de 2 ile 18 arasına yayılır."),
  ("VERİYİ ÖZETLE", "Tabloyu tamamlayınız. İki hattı birbirinden ayıran özetleri işaretleyiniz.", [("tablo", ["Hat", "Aritmetik ortalama", "Ortanca", "Tepe değer", "Açıklık", "Ortalama mutlak sapma", "10 dakikadan çok bekleyen"], [["K"] + [C(z) for z in ("9", "9", "9", "4")] + ["0,8", C("1")], ["L"] + [C(z) for z in ("9", "9", "4", "16")] + ["4,8", C("4")]], [.6, 1.3, 1.1, 1, 1, 1.5, 1.6], 10)], "Ortalama ve ortanca eşittir, hatları ayırmaz. Açıklık, ortalama mutlak sapma ve 10 dakikadan çok bekleyen sayısı ayırır: L hattında süreler çok daha dağınıktır. (Tepe değer de farklıdır ama hangi hatta çok beklendiğini göstermez.)"),
  ("GÜN BOYUNCA", "L hattındaki ortalama bekleme süresinin gün içindeki değişimini uygun bir grafikle gösteriniz. Seçtiğiniz grafiğin adını ve seçme nedeninizi yazınız.", [("tablo", ["Saat"] + SA, [["Süre (dk)"] + [str(v) for v in OR]], [1.4] + [1] * 7, 7), ("svg", gun(), 138), ("satir", 2)], "Çizgi grafiği uygundur: Zamana bağlı, sürekli bir değişimi gösterir; artış ve azalış bir bakışta görülür. En uzun bekleme 17.00'dedir."),
  ("KARAR RAPORU", "Grubunuzun kararını ve kanıtlarını yazınız.", [("tablo", ["Raporun bölümü", "Yazdıklarımız"], [
    ["Ek seferin hattı ve saati", C("L hattı, saat 17.00")],
    ["Birinci kanıtımız", C("L'de 10 yolcudan 4'ü 10 dakikadan çok bekliyor; hedefi ancak 6 yolcu sağlıyor. K'de 9 yolcu sağlıyor.")],
    ["İkinci kanıtımız", C("L'de ortalama bekleme 17.00'de 14 dakikaya çıkıyor; günün en uzun süresi.")],
    ["Araştırmada yeniden planlayacağımız adım", C("Yalnız bir salı sabahı ve 10 yolcu ölçülmüş. Başka günler, akşam saati ve daha çok yolcu eklenmeli.")]], [1.5, 3.6], 12)], None),
  ("ÇALIŞMAMI DEĞERLENDİRİYORUM", "Her satırda size uyan kutuyu işaretleyiniz.", [("tablo", ["", "Evet", "Kısmen", "Henüz değil"], [["Grafiğimi araştırma sorusuna göre seçtim.", "☐", "☐", "☐"], ["Yalnız ortalamaya bakmadan karar verdim.", "☐", "☐", "☐"]], [4, 1, 1, 1.3], 6)], None)],
 ogretmen=[("Süreç", "Araştırma sorusu ve plan (1. görev), görselleştirme ve özetleme araçlarını kullanma (2 ve 3), araç seçimini gerekçelendirme (4), sonuç, karar ve süreci yeniden planlama (5)."),
  ("Uygulama", ["8 dk: Plan yazılır, iki grubun planı karşılaştırılır.", "8 dk: Nokta grafikleri çizilir. Her grafikte 10 nokta olup olmadığı denetlenir.", "7 dk: Özet tablosu hesap makinesiyle doldurulur.", "7 dk: Gün içindeki değişim çizilir.", "10 dk: Rapor yazılır, iki grup kararını sunar, öz değerlendirme yapılır."]),
  ("Dikkat", "Ortalama mutlak sapma programa uygun olarak hazır verilmiştir. Anlamını sorunuz: Süreler ortalamadan ortalama kaç dakika uzakta?"),
  ("Olası yanılgılar ve sorulacak soru", ["\"Ortalamalar eşit, iki hat aynı.\" Sorunuz: L hattında 18 dakika bekleyen yolcu buna katılır mı?", "\"K hattında daha çok nokta üst üste, orada daha çok bekleniyor.\" Sorunuz: Üst üste noktalar süreyi mi, kişi sayısını mı gösterir?", "Gün içindeki değişimi nokta grafiğiyle çizmeye çalışır. Sorunuz: Saatlerin sırası bu grafikte görülüyor mu?"]),
  ("Kabul edilen farklı yanıtlar", ["4. görevde sütun grafiği çizen öğrenci gerekçesini yazarsa kabul edilir; değişimi hangisinin daha açık gösterdiği konuşulur.", "K hattını seçen grup, belediyenin hedefini verilerle karşılaştırmaya yönlendirilir."]),
  ("Destek", "Verileri çizmeden önce küçükten büyüğe sıralatınız. Çizilen her ölçümün üstünü çizdiriniz."),
  ("Zenginleştirme", "Gruplar kendi araştırmasını yürütsün: Evde bir hafta boyunca uyku süresini ölçüp aynı adımları izlesinler."),
  ("Dayanak", "Türkiye Yüzyılı Maarif Modeli MAT.7.6.1. Hatlar ve ölçümler kurgudur.")],
 puanlama=[["Plan", "Soru, evren, örneklem, ölçme ve izin adımlarının hepsi uygun", "Bir adım eksik ya da uygun değil", "İki ya da daha çok adım eksik"], ["Grafik ve özet", "İki grafik türü de doğru çizilmiş, seçim gerekçeli, özetler doğru", "Grafikler doğru; gerekçe eksik ya da bir özet yanlış", "Grafiklerden biri ya da birkaç özet yanlış"], ["Karar ve gerekçe", "Hat ve saati iki kanıtla savunur, araştırmanın eksiğini yazar", "Hat ve saati iki kanıtla savunur", "Kararını tek kanıtla ya da kanıtsız yazar"]])
