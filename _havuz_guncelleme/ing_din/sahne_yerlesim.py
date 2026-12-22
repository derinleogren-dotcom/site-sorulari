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
