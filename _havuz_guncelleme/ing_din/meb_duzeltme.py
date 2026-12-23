# MEB ders kitaplarına göre düzeltilen 24 Din sorusu (mert'in onayı, 22.12.2026). Yamaların ve kor_duzeltme.py'nin üstüne işlenir.
# Dayanak: MEB Yayınları Din Kültürü ve Ahlak Bilgisi 5-8 ders kitapları; sayfa numaraları kitapta basılı olanlardır.
def parca(no, yeni, kok_=()):
    """OYSS maddesinin yalnız adı geçen parçalarını değiştirir: yeni = {0: dict(kok=, bek=, kismi=)}"""
    d = O[no]; p = [list(x) for x in d["parts"]]
    for i, k in yeni.items():
        kok, bek, puan, ks = p[i]
        p[i] = [k.get("kok", kok), k.get("bek", bek), puan, (ks[0], k["kismi"]) if "kismi" in k else ks]
    d["parts"] = [tuple(x) for x in p]
    if kok_:
        m = d.get("kok") or TABAN_KOK("O", no)
        for a, y in kok_:
            assert a in m, (no, a); m = m.replace(a, y)
        d["kok"] = m


if hat_birim == ("d5", "5.2.2"):                                     # 5. sınıf, s. 65, 67, 74, 75
    duzelt("d5", "5.2.2", 11, ilke="Namazda konuşmak, bir şey yiyip içmek ve kıble yönünden ayrılmak namazı bozar.",
           veri="Dayı, namaz içindeyken çocuğun sorusuna konuşarak yanıt vermiştir. Ötekilerin yaptıkları namaza aykırı değildir.",
           g=lambda y: svgyaz(y, Z.tablo(["Kişi", "Namaz kılarken ne yaptı?"], [["Dede", "Secdede uzunca kaldı."], ["Dayı", "Çocuğun sorusuna konuşarak yanıt verdi."], ["Hala", "Fâtiha'dan sonra Fil suresini okudu."], ["Nine", "Odasında tek başına kıldı."]], baslik="Gözlem formu", sol_w=90)))
    duzelt("d5", "5.2.2", 12, kok="Her hafta cuma namazına giden Efe, ilk kez bayram namazına gidecektir. Babası, “Cumadan farklı bir şey göreceksin.” der.\n\n**Efe'nin bayram namazında göreceği fark aşağıdakilerden hangisidir?**",
           sik={"A": ("Rükû ve secde yapılmadan ayakta kılınır.", "Cenaze namazının kılınışını bayram namazının kılınışı sanır."),
                "B": ("Kılmak için öğle vaktinin girmesi beklenir.", "Cuma namazının vaktini bayram namazına da uygular; bayram namazı sabah kılınır."),
                "C": ("Cemaat olmadan tek başına kılınır.", "Farkı cemaatte arar; bayram namazı da cuma gibi cemaatle kılınır."),
                "D": ("İmam, hutbeyi namaz kılındıktan sonra okur.",)},
           ilke="Cuma namazında hutbe farzdan önce, bayram namazında ise namazdan sonra okunur.",
           veri="Efe cumada hutbeyi namazdan önce dinlemeye alışıktır. Bayram namazında imam önce namazı kıldırır, sonra hutbe okur.", sonuc="Efe'nin göreceği fark, hutbenin namazdan sonra okunmasıdır.")
    duzelt("d5", "5.2.2", 33, ilke="Tuvalet ihtiyacını gidermek, yellenmek, ağız dolusu kusmak, bayılmak ve uyumak abdesti bozar.")

if hat_birim == ("d6", "6.2.2"):                                     # 6. sınıf, s. 57
    duzelt("d6", "6.2.2", 6, sik={"C": ("Can", "Ağza su alınmasını su içmek sayar; yutulmadıkça ağzı çalkalamak orucu bozmaz.")},
           ilke="Güneşin battığını sanarak iftar etmek orucu bozar; unutarak yemek, yıkanmak ve suyu yutmadan ağzı çalkalamak bozmaz. Bozulan oruç kaza edilir.",
           veri="Mina, akşam ezanı okunmadan yemeğe başlamıştır; öteki üç durumda oruç bozulmaz.",
           g=ciz(kart, [("Ali", "Unutup bir elmanın yarısını yedim, hatırlayınca bıraktım."), ("Nil", "Öğle sıcağında duş aldım, saçımı yıkadım."), ("Can", "Ağzımı suyla çalkaladım, suyu yutmadım."), ("Mina", "Güneş battı sanıp yemeğe başladım, ezan sonra okundu.")]))
    duzelt("d6", "6.2.2", 14, kok_=[("II. Göze damla damlatmak orucu bozmaz.", "II. Koku sürmek orucu bozmaz.")],
           sik={"C": ("7", "II. yargıyı yanlış sayar; güzel koku sürmeyi yiyip içmek gibi değerlendirir.")}, ilke="Unutarak yemek ve koku sürmek orucu bozmaz; yolcu tutamadığı orucu sonra kaza eder.")
    duzelt("d6", "6.2.2", 22, kok_=[("I. Oruca niyet kalpten yapılır.", "I. Oruca başlamadan önce niyet edilir."), ("II. Oruç tutmak amacıyla sahura kalkmak niyet yerine geçer.", "II. Kalbinden niyet eden kişinin, bunu diliyle söylemeyi unutsa da niyeti geçerlidir.")],
           sik={"A": ("Yalnız I", "Niyetin dille söylenmesini şart sanır, kalpten yapılan niyeti yeterli görmez."), "B": ("I ve III", "Orucun niyetle başladığını bilir ama niyet sözünün Arapça olmasını şart sanır."),
                "C": ("II ve III", "Kalpten niyetin yettiğini bilir ama niyetin oruca başlamadan edildiğini atlar.")},
           ilke="Oruca başlamadan önce niyet edilir. Niyet kalbin kararıdır; dille söylenmesi unutulsa da geçerlidir ve belli bir dille söylenmesi gerekmez.", veri="I ve II bu bilgiye uygundur; III, niyeti Arapça söze bağlıyor.")
    duzelt("d6", "6.2.2", 48, ilke="Niyet, oruç tutmaya kalbiyle karar vermektir; diliyle söylemeyi unutmak niyeti geçersiz kılmaz.",
           veri="Mert oruç tutmaya kalbiyle karar vermiş, sahur yemeğini de bunun için yemiştir. Yalnız niyet cümlesini diliyle söylememiştir.")
    parca(3, {0: dict(kok="Can'a ramazan orucunun neden henüz farz olmadığını bu bilgiye göre yazınız.", bek="Can sekiz yaşındadır, ergenlik çağına girmemiştir.", kismi="Yalnız “küçük olduğu için” yazıp ergenlik çağına değinmeyen cevap 1 puan alır."),
              1: dict(kok="Ablanın sözünün doğru olup olmadığını değerlendiriniz.", bek="Doğru değildir. Oruç Can'a farz olmadığı için kaza etmesi de farz olmaz.", kismi="Sözün yanlış olduğunu yazıp orucun Can'a farz olmadığını belirtmeyen cevap 1 puan alır.")},
          [("“Bu orucu bozduğun için kaza etmen farzdır.” demiştir.", "“Bu orucu bozduğun için kaza etmen farzdır.” demiştir. Ramazan orucu, akıllı olan ve ergenlik çağına girmiş Müslümanlara farzdır.")])
    parca(12, {0: dict(bek="Unutarak su içmek orucu bozmaz. Yolcu, tutamadığı orucu sonra kaza eder. Koku sürmek orucu bozmaz. (Her biri 1 puan.)")}, [("Göze damla damlatmak orucu bozar.", "Koku sürmek orucu bozar.")])

if hat_birim == ("d7", "7.2.1"):                                     # 7. sınıf, s. 51, 52, 58
    duzelt("d7", "7.2.1", 28, ilke="Arafat vakfesi haccın farzıdır. Arife günü öğle vaktinden bayramın ilk günü sabah namazına kadar yapılır; bu süre kaçırılırsa hac geçerli olmaz.",
           veri="Planda vakfe 11 Zilhicce'ye, yani bayramın ikinci gününe yazılmıştır; bu tarihte vakfenin süresi geçmiştir. Helalleşme, ihram ve ziyaret tavafı doğru yerdedir.")
    # Durağın adı yazılmaz: a maddesi adları soruyor.
    parca(6, {1: dict(kok="Bir hacı adayı 2 numaralı durağa bayramın birinci günü öğle vaktinde ulaşmıştır. Haccı için bunun sonucunu gerekçesiyle açıklayınız.",
                      bek="Haccı geçerli olmaz. Arafat'ta vakfe haccın farzıdır ve arife günü öğle vaktinden bayramın ilk günü sabah namazına kadar yapılır; bu süre geçmiştir.",
                      kismi="Haccın geçerli olmayacağını yazıp vakfenin farz olduğunu ya da süresinin geçtiğini belirtmeyen cevap 2 puan alır.")})
    parca(12, {0: dict(bek="Hac, gücü yetene ömürde bir kez farzdır ve Rıza Bey bunu yapmıştır. Umre ise sünnettir; üçüncü kez umre yapması farz değildir.")})

if hat_birim == ("d7", "7.2.2"):                                     # 7. sınıf, s. 62, 198
    duzelt("d7", "7.2.2", 14, kok_=[("Hanefî mezhebine göre yükümlülük şartlarını", "yükümlülük şartlarını")], sik={"C": ("Maddi durumu yeterli olmak",)},
           ilke="Müslüman, ergen, akıllı, hür, mukim ve maddi durumu yeterli olan kişi kurban kesmekle yükümlüdür.", veri="Şemada Müslüman olmak ile akıllı ve ergen olmak yazılı; maddi durumla ilgili şart eksik.", sonuc="Boş kutuya maddi durumu yeterli olmak yazılır.")
    duzelt("d7", "7.2.2", 22, kok_=[("Diyanet İşleri Başkanlığının Hanefî mezhebini esas alan açıklamasından kurbanın kimlere vacip olduğunu öğrenen Mina", "Kurban kesmekle yükümlü olmanın şartlarını ders kitabından öğrenen Mina")],
           sik={"A": ("Halil Bey", "Yaşına ve evde olmasına bakar, maddi durumunun yetmediğini atlar.")},
           ilke="Kurban kesmekle yükümlü olmak için akıllı ve ergen olmak, mukim olmak (yolcu olmamak) ve maddi durumu yeterli olmak gerekir.", veri="Halil Bey'in maddi durumu yetersiz, Umut 8 yaşında, Yasin Bey yolculukta; Sevda Hanım şartların hepsini taşıyor.",
           g=lambda y: svgyaz(y, C.kartlar([("Halil Bey", "41 yaşında, kendi evinde. Maddi durumu kurban kesmeye yetmiyor."), ("Sevda Hanım", "35 yaşında, kendi evinde. Maddi durumu yeterli."), ("Umut", "8 yaşında, kendi evinde. Miras kalan parası kurban almaya yeter."), ("Yasin Bey", "50 yaşında, uzak bir şehirde yolcu. Maddi durumu yeterli.")])))
    duzelt("d7", "7.2.2", 41, kok_=[("kurbanı Hanefî mezhebine göre karşılaştırmak", "kurbanı karşılaştırmak")], sik={"C": ("Maddi durumu yeterli olanı yükümlü kılar.",)},
           veri="Zekât malın belirli oranını vermektir, kurban bayramda hayvan kesmektir; ikisi de maddi durumu yeterli olan Müslümanlardan istenir.", sonuc="Ortak özellik, maddi durumun yeterli olması şartıdır.",
           g=lambda y: svgyaz(y, venn("Zekât", "Kurban", ["Farzdır.", "Yıl içinde verilebilir.", "Mal, para ya da ürün verilir."], ["Vaciptir.", "Udhiye bayramda kesilir.", "Hayvan kesilir."])))
    duzelt("d7", "7.2.2", 46, kok="Ders kitabından not alan Burak, defterine şunu yazmıştır: “Kurban; maddi durumu yeterli, akıllı ve ergenlik çağına girmiş Müslümanların yerine getirmesi istenen, farz seviyesinde olmayan ama sünnetten daha kuvvetli bir ibadettir.”\n\n**Burak'ın notuna göre kurbanın dinî hükmü aşağıdakilerden hangisidir?**",
           ilke="Yapılması farz seviyesinde olmayan fakat sünnetten daha kuvvetli olan dinî hükümlere vacip denir.", veri="Notta kurbanın farz seviyesinde olmadığı ama sünnetten daha kuvvetli olduğu yazılıdır.", sonuc="Kurbanın dinî hükmü vaciptir.")
    parca(6, {1: dict(bek="Zilhicce'nin 10. günü (bayramın birinci günü) başlar, 12. günü (üçüncü günü) biter.", kismi="Başlangıç ya da bitişten yalnız birini doğru yazan cevap 2 puan alır. Saat ayrıntısı yazılmaması puan düşürmez.")})
    parca(14, {0: dict(kok="Kurban kesmekle yükümlü olmanın dört şartını yazınız.", bek="Şunlardan dördü: Müslüman olmak, ergenlik çağına gelmiş olmak, akıl sağlığı yerinde olmak, hür olmak, mukim olmak (yolcu olmamak), maddi durumu yeterli olmak."),
               1: dict(bek="Uymaz. Ali Bey'in maddi durumu yeterli değildir; kurban ona vacip olmaz, borçlanması gerekmez.", kismi="“Uymaz” deyip maddi durum şartıyla bağ kurmayan cevap 2 puan alır.")})

if hat_birim == ("d8", "8.1.2"):                                     # 8. sınıf, s. 72
    duzelt("d8", "8.1.2", 10, kok_=[(" Örnek durumlar Kalem hadisi ve İsrâ suresinin 15. ayetinden yararlanılarak hazırlanmıştır.", "")],
           celdiriciler={"A": "Ergenlik ile bilgi şartının örneklerini birbirinin yerine koyar; 2 ile 4 yer değiştirmiştir.", "B": "Zorla iş yaptırılan kişiyi akıl şartına bağlar; 1 ile 3 yer değiştirmiştir.", "D": "Akıl hastası ile küçük çocuk örneklerini karıştırır; 1 ile 2 yer değiştirmiştir."},
           ilke="Sorumluluğun bir şartı eksikse kişi o davranıştan sorumlu tutulmaz.", veri="Akıl hastası akıl şartını (d), küçük çocuk ergenliği (c), zorla iş yaptırılan kişi iradeyi (a), peygamber gönderilmeyen toplum bilgi şartını (b) taşımaz.", sonuc="Doğru eşleştirme 1-d, 2-c, 3-a, 4-b'dir.",
           svg_=[("Uyuyan biri yaptığından", "Zorla iş yaptırılan kişi")])
    parca(4, {0: dict(bek="Akıl: akıl hastası ya da uyuyan kişi. Ergenlik: küçük çocuk. İrade: zorla bir iş yaptırılan kişi. Bilgi: dinin hükümlerini hiç duymamış kişi.")})

if hat_birim == ("d8", "8.2.2"):                                     # 8. sınıf, s. 44, 45
    duzelt("d8", "8.2.2", 1, sik={"B": ("Bu paranın ne kadarını kira gibi temel ihtiyaçlarına ayırdığı",)}, ilke="Temel ihtiyaçlardan zekât verilmez; kalan mal nisap miktarına ulaşıyor ve üzerinden bir yıl geçiyorsa zekât gerekir.",
           veri="Formda birikim, yılın nisap miktarı, süre, yaş ve akıl sağlığı var. Temel ihtiyaçlara ayrılan para yazılmamış.", sonuc="Karar için temel ihtiyaçlarına ne kadar ayırdığı sorulmalıdır.",
           g=lambda y: svgyaz(y, Z.not_kagidi("Danışma formu", ["Birikimi: 200.000 TL", "Bu yılki nisap: 150.000 TL", "Süre: on dört aydır nisabın üzerinde", "Yaşı ve sağlığı: 45 yaşında, akıl sağlığı yerinde"], yazar="Arayan: Nurcan Hanım")))
    parca(7, {0: dict(bek="Uygulama temel ihtiyaçlara ayrılan parayı düşmemiştir; 180.000 ÷ 40 = 4500 işlemini yapmıştır." + K, kismi="\"Sonuç yanlış\" ya da \"temel ihtiyaç var\" yazıp 4500'ün nereden geldiğini göstermeyen cevap 2 puan alır."),
              1: dict(bek="180.000 − 60.000 = 120.000 TL; nisap olan 100.000 TL aşılmıştır. 120.000 ÷ 40 = 3000 TL.", kismi="Temel ihtiyaçlara ayrılan parayı düşüp 120.000'i bulan ama kırkta bir almayan cevap 2 puan alır."),
              2: dict(kok="Temel ihtiyaçlara ayrılan para 100.000 TL olsaydı sonucun ne olacağını nedeniyle yazınız.", kismi="80.000 ÷ 40 = 2000 yazıp nisabı denetlemeyen cevap 1 puan; \"gerekmez\" yazıp nisapla karşılaştırmayan cevap 2 puan alır.")})
    O[7]["g"] = lambda y: svgyaz(y, Z.tablo(["Zekât Hesapla", "Değer"], [["Birikim", "180.000 TL"], ["Temel ihtiyaçlara ayrılan para", "60.000 TL"], ["Bu yılki nisap", "100.000 TL"], ["SONUÇ: Zekât", "4500 TL"]], baslik="Uygulama ekranı", vurgu={(3, 1)}))
    parca(10, {}, [("6. Eşi", "6. İhtiyaç sahibi dedesi")])
    parca(12, {}, [("Nuri Bey'in borcu yoktur; malların üzerinden bir yıl geçmiştir ve her biri nisabı aşmaktadır.", "Nuri Bey'in borcu yoktur; altın, para ve koyunlarının üzerinden bir yıl geçmiştir, çuvallar ise bu yılın hasadıdır. Her biri nisabı aşmaktadır.")])
