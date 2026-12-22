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
