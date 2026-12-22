# Gemini/ChatGPT'den gelen sahnelerin yerleşimi (yama.py, yama_yukle). Sahne sahne/<kod>.jpg dosyasındadır.
# YER["<kod>"] = çizim işlevi; soru metni sahneye göre değişecekse duzelt(...) ile aynı yerde düzeltilir.
def _p(kod, *yer, boy=60, **k): YER[kod] = lambda y: S(y, kod, *[etiket(a, b, r, boy, None) for (a, b), r in zip(yer, ("I", "II", "III", "IV"))], **k)
def _b(kod, *o, **k): YER[kod] = lambda y: S(y, kod, *o, **k)
def _4(sol, sag, ust, alt): return (sol, ust), (sag, ust), (sol, alt), (sag, alt)


# Parti 2, ara teslim 1 (22.12.2026)
_p("ING8_E81R1_T02", *_4(.262, .737, .457, .929))
_p("ING8_E81R1_T06", *_4(.293, .720, .498, .906), boy=80)
_p("ING8_E81R1_T07", (.174, .907), (.499, .907), (.825, .907), kirp=(0, .095, 1, .99))
_b("ING8_E81R1_O01")
_b("ING8_E81SI1_T01", balon(.02, .04, .47, .36, "I've got two tickets for the new film tonight. __________", uc=(.25, .5)), balon(.55, .04, .43, .3, "Sure, why not? What time does it start?", uc=(.78, .52)))
_p("ING8_E81SI1_T03", *_4(.258, .742, .466, .950))
duzelt("i8", "E8.1.SI1", 3, kok_=[("four short moments from Can's week. In picture III, Can is late for class.", "four short moments. In picture III, the boy is late for class.")],
       celdiriciler={"A": "Daveti kabul eden çocukla pizzayı istemeyen kızı karıştırır.", "B": "Kapıda bekleyen çocuğun bilgi sorduğunu, kütüphanedeki kızın özür dilediğini sanır.", "C": "Cümleleri sırasıyla eşler; resimlerdeki el hareketlerine ve yerlere bakmaz."},
       ilke="Resimdeki el hareketi ve yer, söylenecek sözü belirler: kabul, ret, özür ya da bilgi isteme.",
       veri="I. resimde çocuk kartı okuyup başparmağını kaldırıyor (kabul), II. resimde kız elini kaldırıp pizzayı istemiyor (ret), III. resimde çocuk derse geç kalmış, IV. resimde kız kütüphaneciye soru soruyor.")
_b("ING8_E81SI1_T06", balon(.04, .04, .3, .17, "?", uc=(.31, .42)), balon(.42, .03, .56, .22, "They're on the top shelf, next to the cereal.", uc=(.7, .39)), tavan=.25)
_b("ING8_E81SI1_T07", balon(.02, .03, .6, .32, "Oh no! I'm so sorry, Elif. I spilled my juice on your notebook.", uc=(.34, .43)), balon(.72, .08, .26, .2, "?", uc=(.72, .44)), tavan=.3)
_b("ING8_E81SI1_T14", balon(.03, .04, .38, .17, "?", uc=(.36, .35)), balon(.55, .04, .43, .15, "Hey! My books!", uc=(.65, .28)))
duzelt("i8", "E8.1.SI1", 14, kok_=[("In front of the school, Elif", "In the school corridor, Elif")])
_p("ING8_E81SP1_T02", *_4(.254, .745, .456, .948))
_p("ING8_E81SP1_T05", *_4(.260, .739, .461, .938))

GELEN = set(YER)                                                 # Gemini/ChatGPT sahneleri (kaynak bilgisi için)


# Kodla çizilenler (cizim/c78a-d.py, 22.12.2026). _e: eşit panellerin altındaki boş şeride etiket yazar (ölçüler arac.paneller ile aynı).
def _e(kod, w, h, sut, ad, ara=24, serit=80, boy=60):
    n = -(-len(ad) // sut); G, Y = 20 + sut * w + (sut - 1) * ara, 10 + n * (h + serit)
    _b(kod, *[etiket((10 + i % sut * (w + ara) + w / 2) / G, (10 + i // sut * (h + serit) + h + serit * .5) / Y, a, boy, None) for i, a in enumerate(ad)])
R3 = ("I", "II", "III", "IV")
_e("ING8_E83L1_T02", 560, 380, 2, "ABCD"); _e("ING8_E83L1_T03", 320, 300, 4, R3, 20); _e("ING8_E83R1_T01", 560, 380, 2, "ABCD"); _e("ING8_E83R2_T04", 320, 360, 4, "ABCD", 20)
_e("ING8_E83R2_T16", 640, 420, 2, R3[:2]); _b("ING8_E83W1_T15")
_b("DIN8_811_T47"); _e("DIN8_812_T16", 650, 510, 2, ("Cumartesi sabahı", "Pazar akşamı"), boy=54); _b("DIN8_821_T02")
_b("DIN8_821_T30", etiket(.232, .945, "Ayşe'nin evi", 54), etiket(.715, .945, "Yeni komşu", 54))
_e("DIN8_822_T30", 440, 420, 3, "123"); _e("DIN8_822_O06", 650, 460, 2, ("I. tarla", "II. tarla"))
_b("DIN8_823_T02"); _b("DIN8_823_O01", etiket(.2, .9, "Varlıklı kesim", 54), etiket(.81, .9, "İhtiyaç sahipleri", 54))
_e("DIN8_823_O05", 650, 500, 2, "12"); _b("DIN8_823_O06", etiket(.236, .39, "I", 60), etiket(.764, .39, "II", 60))
_b("DIN8_824_T28"); _e("DIN8_824_O05", 650, 500, 2, ("Kendine alırken", "Başkasına verirken"), boy=54)
_e("DIN8_825_O05", 650, 500, 2, R3[:2]); _e("DIN8_825_O10", 650, 500, 2, R3[:2]); _b("DIN8_831_T11"); _e("DIN8_831_O05", 650, 510, 2, R3[:2]); _e("DIN8_832_O06", 440, 480, 3, R3[:3])
_b("DIN7_711_T11"); _e("DIN7_711_T37", 430, 430, 3, R3[:3]); _e("DIN7_711_O08", 344, 400, 4, R3, 18)
_b("DIN7_712_T06"); _e("DIN7_712_T14", 440, 500, 3, R3[:3]); _e("DIN7_712_O05", 650, 510, 2, ("Ekim", "Hasat"))
_b("DIN7_713_T04"); _b("DIN7_713_T06", etiket(.3286, .209, "Kayıp Eşya", 76, None)); _b("DIN7_713_T07"); _b("DIN7_713_O01"); _b("DIN7_713_O12"); _b("DIN7_714_T23")
_b("DIN7_714_O11", *[etiket(x / 1400, y / 800, m, 46, None) for x, y, m in ((1010, 90, "Oyun"), (1230, 130, "Video"), (1010, 220, "Mesaj"), (1260, 262, "Reklam"))])
_b("DIN7_721_T01"); _b("DIN7_721_T11"); _b("DIN7_721_T13")
_e("DIN7_722_T43", 344, 338, 2, ("Haziran: etten konserve", "Ekim: yurda 400 kutu", "Ocak: deprem bölgesine 900", "Mart: aşevine 300 kutu"), 20, 62, 46)
_e("DIN7_722_O08", 430, 440, 3, R3[:3], 50); _b("DIN7_723_T15"); _b("DIN7_723_T32"); _b("DIN7_723_O01"); _b("DIN7_723_O07"); _b("DIN7_724_O11"); _b("DIN7_724_O12")
_e("DIN7_731_T01", 430, 440, 3, ("Kuzey köyü", "Güney köyü", "Doğu köyü"), boy=54)
duzelt("d7", "7.3.1", 1, kok_=[("gördüklerini bir tabloya yazmıştır", "gördüklerini çizmiştir"), ("Tablodaki durum", "Resimlerdeki durum")])
_b("DIN7_731_T26", etiket(.665, .13, "Pınar", 56, None), etiket(.143, .905, "1. köy", 56, None), etiket(.5, .96, "2. köy", 56, None), etiket(.857, .905, "3. köy", 56, None))
_e("DIN7_731_T48", 430, 440, 3, ("Önden", "Yandan", "Havadan"))
duzelt("d7", "7.3.1", 48, kok_=[("fotoğrafları kartlarda tanıtılmıştır. Öğretmen bu kartları", "fotoğrafları sergilenmiştir. Öğretmen bu fotoğrafları"), ("Kartlardaki bilgilerle", "Fotoğraflara göre")])
_b("DIN7_732_O07"); _b("DIN7_732_O11"); _b("DIN5_511_T20"); _e("DIN5_512_T31", 430, 380, 3, "123456")

_kod = set(YER)


# Son teslim: parti2_1-4 ve parti3_1-3, 129 sahne (22.12.2026)
def _l(kod, xs, y, ad, boy=60, **k): _b(kod, *[etiket(x, y, a, boy, None) for x, a in zip(xs, ad)], **k)
def _t(kod, a, ua, b, ub, h=.25): _b(kod, balon(.015, .02, .465, h, a, uc=ua), balon(.52, .02, .465, h, b, uc=ub))   # iki resimli telefon görüşmesi
BOS = "__________"; I2 = (.255, .745); I3 = (.183, .5, .816); I4 = (.134, .378, .622, .866)
for k in """DIN5_511_T21 DIN5_512_T36 DIN5_513_T18 DIN5_513_T44 DIN5_521_T36 DIN6_611_T22 DIN6_612_T03 DIN6_621_O12 DIN6_621_T16 DIN6_622_O14 DIN6_622_T11 DIN6_622_T16
DIN6_622_T25 DIN6_623_T11 DIN6_624_O13 DIN6_632_O02 DIN6_632_O04 DIN6_632_O13 DIN7_723_T31 DIN8_813_T10 DIN8_824_T29 ING5_5_T1_Dinleme_T04 ING5_5_T2_Dinleme_T17
ING5_5_T3_Konusma_T11 ING5_5_T4_Dinleme_T17 ING5_5_T4_Konusma_T07 ING6_ENG61_Dinleme_T05 ING6_ENG61_Sozcuk_T11 ING6_ENG63_DilBilgisi_Sesletim_T06 ING6_ENG63_Konusma_T08
ING6_ENG63_Okuma_T07 ING6_ENG63_Sozcuk_T04 ING6_ENG64_DilBilgisi_Sesletim_T03 ING6_ENG64_Dinleme_O03 ING6_ENG64_Dinleme_T07 ING6_ENG64_Dinleme_T16 ING6_ENG64_Konusma_O01
ING6_ENG64_Sozcuk_T07 ING6_ENG64_Sozcuk_T20 ING6_ENG64_Yazma_T13 ING6_ENG64_Yazma_T19 ING7_E7_1_L1_T13 ING7_E7_5_R1_T07 ING7_E7_5_SI1_T12 ING7_E7_5_SI2_T09 ING7_E7_5_SP1_T08
ING7_E7_5_W1_T18 ING8_E81SP1_T11 ING8_E82L1_T07 ING8_E82SP1_T05 ING8_E83SP1_T16""".split(): _b(k)

_l("DIN5_511_T26", I2, .914, ("1. panel", "2. panel")); _l("DIN5_511_T42", I2, .914, ("Kutup tilkisi", "Çöl tilkisi"))
duzelt("d5", "5.1.1", 42, kok_=[("türü tabloyla tanıtılıyor", "türü resimlerle tanıtılıyor"), ("Tablodaki bilgilere göre", "Resimlere göre")])
_l("DIN5_512_T25", (.142, .381, .62, .858), .917, "1234", 46, kirp=(0, .17, 1, .83)); duzelt("d5", "5.1.2", 25, kok_=[("kesikli çizgilerle birlikte ", "")])
_b("DIN5_522_T04", *[balon(x - .152, .015, .304, .215, m, boy=50) for x, m in zip(I3, ("Yaylada su bidonu boşaldı.", "Su bulunamadı, toprakla teyemmüm edildi.", "Dere kenarında çadır kuruldu."))],
   *[etiket(x, .874, m, 54, None) for x, m in zip(I3, ("Öğle", "İkindi", "Akşama doğru"))], tavan=.18)
_b("DIN5_523_T36", *[balon(x - .152, .015, .304, .165, m, boy=50) for x, m in zip(I3, ("Dalgalı denizde yol almak", "Limana girip durmak", "Dinlenip yeniden yola çıkmak"))],
   *[balon(x - .153, .777, .306, .211, m, boy=50) for x, m in zip(I3, ("Günün telaşı içinde olmak", "Namaza durmak", "?"))], tavan=.08)
duzelt("d5", "5.2.3", 36, kok_=[("benzetmesini bir tabloya yazar", "benzetmesini üç resimle anlatır. Resimlerin üstünde geminin, altında insanın durumu yazılıdır"), ("Tabloda soru işaretli yere", "Soru işaretli yere")])
_l("DIN6_612_T10", I2, .911, ("1. atıcı", "2. atıcı"))
_b("DIN6_613_O14", *[etiket(x, .872, m, 44, (228, 221, 205)) for x, m in zip((.115, .307, .5, .692, .884), ("Parşömen", "      Taş      ", "Hurma dalı", "    Kemik    ", "      Deri      "))], kirp=(0, .22, 1, .78))
duzelt("d6", "6.2.1", 16, kok_=[("davul ve zurna görülüyor", "bir davul ve tokmağı görülüyor")])
_l("DIN6_623_O05", (.26, .739), .883, ("1. sofra", "2. sofra")); _l("DIN6_623_O13", (.257, .742), .897, ("1. resim", "2. resim"))
_l("DIN6_624_O11", I2, .914, ("1. panel", "2. panel")); _l("DIN6_631_O11", I2, .892, ("1. kasa", "2. kasa")); _l("DIN7_722_O05", I2, .914, ("I", "II"))
_l("DIN8_822_O15", (.174, .5, .826), .9055, "123", kirp=(0, .14, 1, .86))

_b("ING5_5_T1_Dinleme_T01", balon(.04, .04, .42, .2, "Good morning,\nMs. Yılmaz!", uc=(.29, .43)), balon(.58, .04, .34, .16, "?", uc=(.66, .3)))
_l("ING5_5_T3_Dinleme_T08", I4, .908, R3, 46, kirp=(0, .13, 1, .87)); _l("ING5_5_T3_Okuma_T08", I3, .853, R3)
duzelt("i5", "5_T3_Konusma", 11, kok_=[("Ece draws a monster and writes a card about it. Then she practises her talk:", "Ece draws a monster. Then she practises her talk about it:"), ("looks at the card", "looks at the drawing")])
_b("ING6_ENG61_Konusma_T07", balon(.56, .17, .265, .14, BOS, uc=(.56, .36)))
_b("ING6_ENG62_Konusma_T14", balon(.46, .02, .3, .16, "?", uc=(.43, .47)), etiket(.24, .25, "30 °C"))
_l("ING6_ENG62_Okuma_T20", (.175, .5, .824), .945, "ABC", kirp=(0, .08, 1, 1))
_l("ING6_ENG63_Sozcuk_T15", (.15, .383, .617, .85), .866, ("scarf", "gloves", "glasses", "cap"), 50, kirp=(0, .24, 1, .8))
_l("ING6_ENG64_Dinleme_T06", I4, .929, "1234", kirp=(0, .07, 1, .93)); _l("ING6_ENG64_Sozcuk_O02", I3, .9025, "123", kirp=(0, .1, 1, .9))
_l("ING6_ENG64_Sozcuk_T03", I3, .916, ("(a) restaurant", "(b) library", "(c) animal clinic"), 48, kirp=(0, .07, 1, .93))
_l("ING7_E7_1_L1_T01", (.253, .418, .58, .746), .945, ("Ali", "Zeynep", "Emre", "Defne"), 56)
_b("ING7_E7_1_L1_T12", balon(.02, .02, .42, .17, "I can't find my daughter!", uc=(.26, .49)), balon(.56, .02, .42, .17, "What does she look like?", uc=(.74, .45)), tavan=.25)
_b("ING7_E7_1_R1_T05", *[etiket(x, y, m, 50, None) for (x, y), m in zip(_4(.086, .5625, .084, .561), R3)])
_b("ING7_E7_1_SI1_T01", balon(.03, .03, .42, .2, "What does your uncle look like?", uc=(.37, .29)), balon(.56, .03, .4, .18, BOS, uc=(.67, .32)))
_l("ING7_E7_1_SI1_T12", (.175, .5, .825), .901, R3, kirp=(0, .14, 1, .86))
_l("ING7_E7_1_SP1_T04", (.202, .35, .5, .655, .807), .953, ("Can", "Defne", "Ali", "Zeynep", "Emre"), 54); _l("ING7_E7_1_W1_T01", (.472, .66), .921, ("Emre", "Defne"))
_b("ING7_E7_2_SI1_T10", balon(.03, .03, .42, .2, "How often do you play football?", uc=(.38, .32)), balon(.56, .03, .4, .18, BOS, uc=(.68, .32)))
duzelt("i7", "E7_2_SI1", 10, kok_=[("are talking in the school garden", "are talking in their street")])
_b("ING7_E7_2_W1_T15", etiket(.3, .09, "Ali & Can: football after school", 50, (255, 226, 122)), etiket(.3, .19, "Mon · Tue · Thu · Fri", 50, (255, 226, 122)))
_b("ING7_E7_3_R1_T14", balon(.03, .02, .94, .2, "1958: Bozkurt Bakery opened\n1960: Emine was born\n1966: the last tram"), etiket(.8, .33, "Bozkurt Bakery", 46), etiket(.735, .955, "Emine", 46), tavan=.28)
_l("ING7_E7_3_SP1_T03", I3, .834, R3, 50, kirp=(0, .12, 1, .895))

_b("ING8_E81SP1_T08", balon(.02, .02, .56, .22, "I'm sorry, he isn't. He went to the library an hour ago.", uc=(.39, .375)), balon(.66, .04, .3, .16, "?", uc=(.68, .46)), tavan=.2)
_p("ING8_E81W1_T02", *_4(.261, .739, .454, .927)); _b("ING8_E82L1_T01", balon(.52, .06, .44, .16, "I usually ________ .", uc=(.37, .42))); _p("ING8_E82L1_T02", *_4(.27, .73, .458, .917))
_b("ING8_E82L1_T06", balon(.02, .02, .47, .22, "But Mum, I always sleep late at weekends!", uc=(.23, .61)), balon(.52, .02, .46, .19, "Emre, it's eleven o'clock! Wake up!", uc=(.75, .43)), tavan=.2)
_l("ING8_E82R1_O05", (.258, .742), .903, R3); _l("ING8_E82R1_T01", I4, .921, "ABCD", 50, kirp=(0, .14, 1, .86))
_l("ING8_E82SI1_O05", (.18, .5, .82), .866, ("morning", "afternoon", "night"), kirp=(0, .08, 1, .96))
_b("ING8_E82SI1_T01", balon(.06, .05, .32, .16, "?", uc=(.34, .38)), balon(.5, .03, .47, .2, "What do you do in your free time, Defne?", uc=(.7, .34)))
_b("ING8_E82SI1_T03", balon(.02, .02, .52, .19, "Twice a week, on Tuesdays and Fridays.", uc=(.36, .4)), balon(.62, .03, .32, .14, "?", uc=(.67, .32)), tavan=.2)
duzelt("i8", "E8.2.SI1", 3, kok_=[("Elif meets Emre in front of the school. Emre is holding his football, and his answer", "Elif talks to Emre next to the football pitch. Emre's answer")])
_l("ING8_E82SP1_O05", I2, .914, R3); _b("ING8_E82SP1_T01", balon(.03, .03, .45, .19, "Do you like rock concerts, Yusuf?", uc=(.39, .34)), balon(.58, .03, .32, .16, "?", uc=(.6, .32)))
_l("ING8_E82SP2_O02", (.259, .741), .889, ("weekday", "Sunday")); _l("ING8_E82SP2_T06", (.27, .73), .901, R3, kirp=(0, .05, 1, .95))
_b("ING8_E82SP2_T11", balon(.16, .05, .32, .2, "?", uc=(.545, .4))); _b("ING8_E82SP2_T12", balon(.03, .04, .5, .19, "At half past six, on weekdays.", uc=(.41, .52)), balon(.6, .04, .32, .16, "?", uc=(.67, .4)))
_b("ING8_E83L1_T12", balon(.03, .03, .42, .2, "How long do I boil the eggs, Mum?", uc=(.35, .38)), balon(.49, .03, .49, .27, "For about ten minutes if you want them hard. Then put them in cold water.", uc=(.75, .38)))
_b("ING8_E83L1_T19", balon(.02, .02, .67, .23, "OK, the cake is in the oven. It needs forty minutes. While we wait, let's wash the bowls and spoons.", uc=(.48, .4)), tavan=.25)
_l("ING8_E83R1_T11", (.1875, .5, .8125), .89, R3, 54, kirp=(0, .13, 1, .87))
_b("ING8_E83SI1_T07", balon(.55, .02, .43, .08, "Emre: (1) " + BOS), balon(.02, .11, .66, .12, "Mum: Two cups of rice and four cups of water."), balon(.55, .24, .43, .08, "Emre: (2) " + BOS, uc=(.75, .55)),
   balon(.02, .35, .5, .08, "Mum: About twenty minutes.", uc=(.26, .49)), tavan=.15)
_l("ING8_E83SP1_O04", I3, .89, R3, 48, kirp=(0, .1, 1, .92)); _l("ING8_E83SP1_T11", (.1875, .5, .8125), .887, R3, kirp=(0, .06, 1, .96))
_t("ING8_E84L1_T02", "Hello! Is that Pizza Planet? I'd like to order a large pizza.", (.25, .37), "Sorry, you have the wrong number. This is a house.", (.745, .36))
_t("ING8_E84L1_T10", "Grandpa, don't hang up! I have one more question.", (.22, .36), "OK, I'm still here. Go ahead.", (.84, .37))
_t("ING8_E84L2_T10", "Hello, can I talk to Can, please?", (.2, .47), "Emre, it's 11 p.m.! Can is sleeping. Call him tomorrow, please.", (.7, .41))
_t("ING8_E84SI1_T01", "Hello, this is Kerem. Can I speak to Elif, please?", (.24, .37), BOS, (.78, .34)); _t("ING8_E84SI1_T04", "Could you speak up, please? I can't hear you.", (.25, .38), BOS, (.64, .54))
_t("ING8_E84SI1_T07", "What time does the film start? And how much are the tickets?", (.21, .38), BOS, (.82, .4)); _t("ING8_E84SP1_O01", "It's raining a lot, and I don't have an umbrella!", (.26, .34), BOS, (.73, .42))
_t("ING8_E84SP1_T07", "Can, where are you? The film starts at 7, and it's 6.30 now!", (.15, .4), BOS, (.77, .36)); _t("ING8_E84SP1_T10", "Emre, my computer isn't working again!", (.19, .39), "Don't worry, Grandpa. I'll come and fix it tomorrow.", (.8, .36))
_t("ING8_E84SP1_T17", "I can't come to school today. I've got a terrible headache.", (.22, .46), BOS, (.79, .33)); _t("ING8_E84W1_T20", "Hello, is Can there?", (.23, .38), "Sorry, there's no Can here. This is 555 12 34.", (.77, .35))
_b("ING8_E85L1_T01", balon(.02, .02, .96, .3, "I use the Internet every day for my homework. I search for information, read articles and watch science videos for my projects.", uc=(.33, .4), boy=76), kirp=(0, .12, 1, .9))
_b("ING8_E85L1_T10", balon(.02, .02, .96, .27, "I'm 70, and last year my grandson taught me to use the Internet. Now I read the news and send e-mails every day!", uc=(.38, .43), boy=80), kirp=(0, .04, 1, .88))
_t("ING8_E85SI1_T10", "Emre, do you use social media?", (.24, .36), BOS, (.82, .42)); _b("ING8_E85SI1_T14", balon(.06, .08, .88, .2, "I don't use the Internet much. I only check my e-mails on Sundays, once a week.", uc=(.37, .43)))
_t("ING8_E85SI1_T20", "Can, how long were you online today?", (.21, .28), BOS, (.77, .35), .2); _t("ING8_E85SI2_T02", "Is it safe to download games from any website?", (.17, .37), BOS, (.81, .37))
_t("ING8_E85SI2_T14", "Did you hear? Our school has a new website!", (.2, .4), BOS, (.84, .4), .2); _b("ING8_E85SI2_T18", balon(.02, .02, .96, .24, "Can you recommend a good website for learning English? I want to improve my listening.", uc=(.4, .36), boy=80), kirp=(0, .1, 1, .96))
_t("ING8_E85SP1_T02", "Would you like to come to the cinema with me on Sunday?", (.18, .37), BOS, (.82, .41)); _b("ING8_E85SP1_T04", balon(.04, .06, .38, .14, "Dinner is ready!", uc=(.21, .42)), balon(.47, .04, .5, .25, "Just a minute, Mum! I'm sending my homework to my teacher.", uc=(.71, .49)))
_t("ING8_E85SP1_T10", "I'm ordering pizza. Do you want some too?", (.23, .31), "No, thanks. I've just had dinner. I'm full.", (.77, .3))
GELEN |= set(YER) - _kod
