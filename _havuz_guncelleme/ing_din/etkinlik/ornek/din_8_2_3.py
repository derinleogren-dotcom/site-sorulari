from bas import ust, resim
TEMA, KOD, AD = "din", "8.2.3_E1", "Sandıktaki Para Nereye?"
BAKARA = "“Sadakaları açıktan verirseniz ne güzel! Fakat onları gizleyerek fakirlere verirseniz bu, sizin için daha hayırlıdır…” <i>(Bakara suresi, 271. ayet)</i>"
MUSLIM = "“İnsan ölünce şu üç şey dışında ameli kesilir: sadaka-i câriye, faydalanılan ilim ve kendisine dua eden hayırlı evlat.” <i>(Müslim, Vasiyyet, 14)</i>"
HASR = "“…(Bu mallar) içinizden yalnız zenginler arasında dolaşan bir servet (ve güç) hâline gelmesin diye…” <i>(Haşr suresi, 7. ayet)</i>"
KART = [("A · Erzak kolisi", "Kırk aileye birer koli", "60.000 TL", "Her koli bir aileye yaklaşık bir ay yeter.", "Meydanda dağıtılır. Alanların fotoğrafı sandığın sayfasında paylaşılır.", "Dört öneri içinde aynı anda en çok aileye ulaşan budur."),
        ("B · Dikiş atölyesi", "Beş makine ve ilk kumaşlar", "56.000 TL", "Üç ayda bir 10 kişi meslek öğrenir. Ürünler satılır, yeni kumaş alınır; makineler yıllarca çalışır.", "Öncelik işsizlerindir. Kurs herkese açıktır; kimin yardım aldığı belli olmaz.", "İlk üç ayda yalnız 10 kişiye ulaşır."),
        ("C · Süslü çeşme", "Meydana mermer çeşme", "58.000 TL", "Bakımı yapılırsa yıllarca akar.", "Gelen geçen herkes su içer. Kimseye adı sorulmaz.", "Mahallede çalışan üç çeşme var. Susuz ev yok."),
        ("D · Askıda ekmek", "Tanesi 15 TL’den 4.000 ekmek", "60.000 TL", "Fırından her gün 50 ekmek alınır.", "İhtiyacı olan, askıdan ekmeği alıp çıkar. Kimse adını sormaz.", "Fırıncı, askıya her gün en çok 50 ekmek koyabiliyor.")]
AY = [("Ocak", 38), ("Şubat", 40), ("Mart", 12), ("Nisan", 34), ("Mayıs", 39), ("Haziran", 41)]

def grafik():
    s = '<svg viewBox="0 0 420 176" style="width:100%"><text x="6" y="12" font-size="11" fill="#333">Yardım isteyen aile sayısı</text>'
    for v in range(0, 51, 10):
        y = 150 - v * 2.5; s += f'<line x1="30" x2="414" y1="{y}" y2="{y}" stroke="{"#444" if not v else "#d5dede"}"/><text x="25" y="{y+4}" font-size="10.5" text-anchor="end">{v}</text>'
    for i, (a, v) in enumerate(AY):
        x = 44 + i * 63; s += f'<rect x="{x}" y="{150-v*2.5}" width="38" height="{v*2.5}" fill="#0f8b8d"/><text x="{x+19}" y="{145-v*2.5}" font-size="11.5" font-weight="700" text-anchor="middle">{v}</text><text x="{x+19}" y="166" font-size="11.5" text-anchor="middle">{a}</text>'
    return s + "</svg>"

def sayfalar(k):
    c = k.c
    bant = ust("8. SINIF", "DİN KÜLTÜRÜ", "Etkinlik · Karar verme · Grup çalışması (3-4 kişi) · 40 dakika", AD, None if k.o else ("Ad Soyad", "Sınıf / Tarih"))
    s1 = ('<div class="amac"><b>Amaç:</b> Bir yardımın kişiye ve topluma ne kazandırdığını ayet, hadis ve verilerle değerlendirip gerekçeli karar vermek.</div>'
      '<div><p>Çınaraltı Mahallesi’nin yardımlaşma sandığında 60.000 TL sadaka birikti. Bu para tek bir öneriye harcanacak. Mahalleli dört öneri getirdi. Kararı sizin grubunuz verecek.</p>'
      '<p style="margin:0"><b>Çalışma sırası:</b> Kartları tek başınıza okuyunuz. 1 ve 2. görevi tek başınıza, 3 ve 4. görevi grupça, 5-7. görevleri yine tek başınıza yapınız.</p></div>'
      '<div class="kr">' + "".join(f'<div class="kart"><h4>{a}</h4>{resim("DIN8_823_E1_" + a[0], 26)}<div><b>Ne yapılır:</b> {n}<br><b>Tutar:</b> {t}<br><b>Etkisi:</b> {e}<br><b>Nasıl ulaşır:</b> {u}<br><b>Not:</b> {x}</div></div>' for a, n, t, e, u, x in KART) + '</div>')
    s1 += k.g(1, "METİNLERİ YORUMLA", "Her metinden, iyi bir yardımda aranacak bir ölçüt çıkarınız. İlk satır örnektir.", k.t(["Metin", "Yardımda aranacak ölçüt"], [
        [BAKARA, "<i>Yardım alan kişi herkese gösterilmez.</i>"],
        [MUSLIM, c("Yardımın yararı bir kerede bitmez, uzun süre devam eder.")],
        [HASR, c("Yardım gerçekten ihtiyacı olana ulaşır; mal ihtiyaç sahipleriyle paylaşılır.")]], [58, 42], 15, (0,)))
    s2 = k.g(2, "GRAFİĞİ OKU", "Sandık geçen yıl mart ayında bir kez erzak dağıttı. Grafik, her ay sandıktan yardım isteyen aile sayısını gösteriyor.",
        '<div class="f"><div>' + grafik() + '</div><div><p><b>a)</b> Marttan sonra ne değişti?</p>' + k.y("Yardım isteyen aile martta 12’ye indi, nisanda 34’e çıktı, haziranda 41 oldu; dağıtımdan önceki sayıyı geçti.", 3, 7.5) +
        '<p style="margin-top:2mm"><b>b)</b> Bundan bir kerelik yardım için ne sonuç çıkar?</p>' + k.y("İhtiyacı kısa süre hafifletir, yoksulluğun nedenini ortadan kaldırmaz.", 3, 7.5) + "</div></div>")
    s2 += k.g(3, "ÖNERİLERİ SINA", "Her öneriyi üç ölçüte göre sınayınız. Uyuyorsa ✓, uymuyorsa ✗ koyunuz ve karttan kanıt yazınız.", k.t(
        ["Öneri", "Yardım alan kişi ortaya çıkarılmıyor", "Yararı en az bir yıl sürüyor", "İhtiyacı olana ulaşıyor"], [
        ["A", c("✗ Fotoğraflar paylaşılıyor"), c("✗ Bir ay yeter"), c("✓ Kırk aileye koli")],
        ["B", c("✓ Kurs herkese açık"), c("✓ Makineler yıllarca çalışır"), c("✓ Öncelik işsizlerin")],
        ["C", c("✓ Kimseye ad sorulmuyor"), c("✓ Yıllarca akar"), c("✗ Üç çeşme var, susuz ev yok")],
        ["D", c("✓ Ad sorulmuyor"), c("✗ 4.000 ÷ 50 = 80 gün"), c("✓ İhtiyacı olan alıyor")]], [10, 30, 30, 30], 18))
    s2 += k.g(4, "KARARINI SAVUN", "Grubunuzun seçtiği öneriyi yazınız. Kararınızı bir kart bilgisi ve bir ayet ya da hadisle destekleyiniz.", k.t(["Kararımız", "Karttan kanıt", "Ayet ya da hadisle bağı"], [[
        c("B, dikiş atölyesi"), c("Üç ölçütün hepsine uyar: Yardım alan belli olmaz, makineler yıllarca çalışır, öncelik işsizlerindir."), c("Müslim hadisindeki sadaka-i câriye gibi yararı sürer. Haşr 7’deki gibi mal ihtiyaç sahibine ulaşır.")]], [22, 39, 39], 48))
    s3 = k.g(5, "KİME NE KAZANDIRIR?", "Seçtiğiniz öneri uygulansa neler değişir? Her kutuya bir kazanç yazınız.", k.t(["Yardım eden kişi", "Yardım alan kişi", "Mahalle"], [[
        c("Paylaşma alışkanlığı kazanır, bencillikten uzaklaşır, sevap umar."), c("Meslek öğrenir, kendi kazancını sağlar, kendine güveni artar."), c("Yoksulluk azalır; güven ve kardeşlik güçlenir.")]], [33.3] * 3, 45))
    s3 += k.g(6, "KARARININ SINIRI", "Karar gecesi mahalleyi sel bastı. Yirmi ailenin evinde yiyecek kalmadı. Kararınız değişir miydi? Nedenini yazınız.", k.y(
        "Örnek: Evet. Acil durumda açlığı hemen gidermek öne geçer, erzak kolisi gerekir. Yine de koliler evlere sessizce götürülmeli, fotoğraf paylaşılmamalıdır.<br>“Hayır” diyen öğrenci, ailelerin yiyeceğe nasıl ulaşacağını da açıklıyorsa kabul edilir.", 6, 10))
    s3 += k.g(7, "HATAYI DÜZELT", "Bora “Sandığa verecek param yok, demek ki sadaka veremem.” diyor. Bora’nın yanıldığı noktayı yazınız ve atölye için yapabileceği bir iyilik öneriniz.", k.y(
        "Sadaka yalnız para değildir: “Her iyilik sadakadır.” (Buhârî, Edeb, 33) Örnek: Atölyenin boyanmasına yardım eder, kullanılmayan kumaşları toplar, kursiyerlerin küçük çocuklarıyla ilgilenir.", 6, 10))
    if not k.o: s3 += '<div class="amac"><b>Kendimi değerlendiriyorum:</b> Kararımı kanıtla savundum ☐ &nbsp; Arkadaşımın görüşünü dinledim ☐ &nbsp; Bir düşüncemi değiştirdim ☐</div>'
    L = [(bant, s1), (None, s2), (None, s3)]
    if k.o:
        h = lambda b, i: f"<section><h3>{b}</h3>{i}</section>"; li = lambda *x: "<ul>" + "".join(f"<li>{i}</li>" for i in x) + "</ul>"
        L.append((ust("8. SINIF", "ÖĞRETMEN SAYFASI", "8.2.3 · E5 Karar (konu sonu)", AD, None),
          '<div class="amac"><b>8.2.3</b> Zekât, infak ve sadakanın bireysel ve toplumsal önemini fark eder.</div><div class="iki">' +
          h("Uygulama", li("10 dk: Kartlar, 1 ve 2. görev. Ölçütler sınıfta karşılaştırılır.", "15 dk: 3 ve 4. görev, grupça.", "10 dk: 5 ve 6. görev, bireysel.", "5 dk: 7. görev, çıkış yanıtı.")) +
          h("Kararın dayanağı", "<p>Üç ölçüte birden uyan tek öneri B’dir. A en çok aileye ulaştığı için çekicidir ama yararı bir ayda biter ve alanları ortaya çıkarır. Bu, erzak yardımının değersiz olduğu anlamına gelmez; 6. görev bunu gösterir.</p>") +
          h("Kabul edilen farklı yanıtlar", li("1. görev: “Mahremiyet”, “kalıcılık”, “adalet” gibi tek sözcük, açıklanırsa kabul edilir.", "4. görev: Başka bir öneriyi seçen grup, uymadığı ölçütü nasıl gidereceğini yazarsa kısmen yeterli sayılır. Örnek: Askıda ekmeğe düzenli bağışçı bulmak.")) +
          h("Olası yanılgılar ve sorulacak soru", li("“En çok kişiye ulaşan yardım en iyisidir.” Sorunuz: Mart ayından sonra grafikte ne oldu?", "“Yardımı göstermek her zaman yanlıştır.” Sorunuz: Ayetin ilk cümlesi ne diyor? Sorun açıktan vermek mi, alanı ortaya çıkarmak mı?", "“Sadaka yalnız paradır.” 7. görev bunu düzeltir.")) +
          h("Bilgi notu", "<p>Sandıktaki para sadakadır. Zekâtın kimlere verileceği Tevbe suresinin 60. ayetinde ayrıca belirtilir. Etkinlik zekât parasının nereye harcanacağını tartışmaz; öğrenci sorarsa bu ayrımı belirtiniz.</p>") +
          h("Destek", "<p>3. görevde A satırını birlikte doldurunuz; öğrenciye kartta kanıtın geçtiği satırı işaretletiniz.</p>") +
          h("Zenginleştirme", "<p>Gruplar 60.000 TL’yi iki öneri arasında bölüştürüp yeni bir plan hazırlasın ve üç ölçüte göre savunsun.</p>") +
          h("Dayanak", "<p>Program 8.2.3. Mahalle, sandık, tutarlar ve grafik verisi kurgudur.</p>") + "</div>" +
          "<div>" + k.t(["Ölçüt", "Yeterli (3)", "Kısmen yeterli (2)", "Geliştirilmeli (1)"], [
            ["Metinden ölçüt çıkarma", "İki metinden de doğru ölçüt çıkarır", "Birinden doğru ölçüt çıkarır", "Metni yalnız tekrar eder"],
            ["Veriyi kullanma", "Grafiği ve kartları doğru okur, 80 günü bulur", "Okur, bir ya da iki veride yanılır", "Kanıt yazmaz"],
            ["Karar ve gerekçe", "Kararı kanıt ve metinle destekler", "Yalnız biriyle destekler", "Gerekçe yazmaz"],
            ["Kararın sınırı", "Yeni durumda ölçütleri yeniden tartar", "Değiştiğini söyler, nedeni eksiktir", "Değerlendirme yapmaz"]], [19, 27, 27, 27]) + "<p style='margin:1.5mm 0 0'>En yüksek puan 12’dir.</p></div>"))
    return L
