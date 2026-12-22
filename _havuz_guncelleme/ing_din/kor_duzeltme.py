# Kör çözümde (22.12.2026) yazılan kusurların düzeltmesi. Her satır ilgili yamanın üstüne işlenir (yama.py, yama_yukle).
# duzelt(hat, birim, no, kok_=[(eski, yeni)], sik={"A": (şık, gerekçe)}, svg_=[(eski, yeni)], **alanlar)
import io as _io
from PIL import Image as _I, ImageDraw as _D, ImageFont as _F
_AL = lambda bas, kol, sat, gen=None: (lambda y: svgyaz(y, _tablo(bas, kol, sat, gen)))


def _tablo(bas, kol, sat, gen=None, fs=12.5, W=420):
    g = gen or [1] * len(kol); w = [x * (W - 16) / sum(g) for x in g]; y = 8
    o = C.kutu(8, y, W - 16, 28, bas, 13.5, C.KOYU, C.KOYU, True, "#fff", 4, 60); y += 32
    for r, s in enumerate([kol] + sat):
        h = 14 + 15 * max(C.satir_say(m, a - 12, fs) for m, a in zip(s, w)); x = 8
        for m, a in zip(s, w):
            o += C.kutu(x, y, a, h, m, fs, C.ANA if r == 0 else ("#fff" if r % 2 else "#f3f9f9"), "#b9c9cd", r == 0 or x == 8, "#fff" if r == 0 else C.MET, 0); x += a
        y += h
    return C.svg(W, y + 8, o)


def _gunes_sistemi(y):
    """Sekiz gezegen, sekiz ayrı yörünge (uzaklıklar ölçeksiz)."""
    o = ""; G = [("#9a9a9a", 3.5, 200), ("#e0b565", 5, 330), ("#3f8fd0", 5.5, 60), ("#c9583a", 4.5, 150), ("#d9a066", 11, 290), ("#e3c77f", 9.5, 20), ("#8fd0d6", 7, 235), ("#3d63b8", 7, 125)]
    for i, (renk, r, ac) in enumerate(G):
        a = 38 + i * 21.5; b = a * .56; x = 210 + a * _mt.cos(_mt.radians(ac)); yy = 118 + b * _mt.sin(_mt.radians(ac))
        o += f'<ellipse cx="210" cy="118" rx="{a}" ry="{b:.1f}" fill="none" stroke="#9fb0b8" stroke-width="1"/>'
        if i == 5: o += f'<ellipse cx="{x:.1f}" cy="{yy:.1f}" rx="{r * 1.9}" ry="{r * .55}" fill="none" stroke="#a88a45" stroke-width="2"/>'
        o += f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="{r}" fill="{renk}" stroke="{C.MET}" stroke-width=".8"/>'
    svgyaz(y, C.svg(420, 240, o + '<circle cx="210" cy="118" r="15" fill="#f6b73c" stroke="#c98412" stroke-width="1.2"/>'))


def _mushaf(y):
    """Sure başlığı, besmele satırı ve ayet satırları olan sayfa; soru işareti besmeleyi gösterir."""
    o = '<rect x="120" y="8" width="180" height="224" fill="#fdf6e0" stroke="#8a7a4d" stroke-width="1.6"/><rect x="132" y="18" width="156" height="22" rx="8" fill="#e4f4f4" stroke="#0f8b8d" stroke-width="1.4"/>'
    o += '<path d="M172 58h76" stroke="#5b6a70" stroke-width="4"/>'
    for i in range(10): o += f'<path d="M134 {80 + i * 15}h152" stroke="#b9bfae" stroke-width="2.4"/>'
    for x, yy in ((210, 95), (165, 125), (245, 155), (190, 185)): o += f'<circle cx="{x}" cy="{yy}" r="5" fill="#fff" stroke="#b08a2e" stroke-width="1.8"/>'
    o += C.kutu(6, 16, 88, 26, "Sure başlığı", 12, "#fff", C.ANA) + C.ok(96, 29, 130, 29) + C.kutu(6, 48, 88, 26, "?", 16, C.KIRA, C.KIR, True, C.KIR) + C.ok(96, 60, 168, 58)
    o += C.kutu(326, 97, 88, 26, "Ayet", 12, "#fff", C.ANA) + C.ok(324, 110, 290, 110)
    svgyaz(y, C.svg(420, 240, o))


import math as _mt
_KART = [("I · leke sumtü", "Orucumu sen hoşnut olasın diye tuttum."), ("II · bike âmentü", "Var ve bir olduğunu kalpten kabul ettim."), ("III · alâ rızkıke eftartü", "Orucumu senin ikram ettiğin nimetle açtım.")]

# ---- Din 5
duzelt("d5", "5.1.1", 7, svg_=[('viewBox="0 0 420 262"', 'viewBox="0 -2 420 268"'), ('<rect width="420" height="262" fill="#fff"/>', '<rect y="-2" width="420" height="268" fill="#fff"/>'), ("</svg>", '<path d="M10 262.4H410" stroke="#1d2a33" stroke-width=".9"/></svg>')])
duzelt("d5", "5.1.1", 10, g=_AL("Zeynep'in mikroskop gözlemleri", ["Kristal", "Deseni", "Toplandığı gün", "Kol sayısı"], [["1. kristal", "İnce, çok dallı", "3 Ocak", "6"], ["2. kristal", "Geniş, düz kollu", "9 Ocak", "6"], ["3. kristal", "Kısa, sivri kollu", "15 Ocak", "6"]], [1.1, 1.5, 1.3, 1]), gorsel_islev="Kristallerin deseni ve kol sayısı yalnız tablodadır.")
duzelt("d5", "5.1.1", 20, istem="The Earth in space seen from the side with a visible light blue layer of atmosphere around it. Three small grey space rocks come from the dark sky; the rocks are plain and dark while they are outside the atmosphere, and each one has a bright orange glowing trail only inside the blue atmosphere layer, where it breaks into tiny pieces high above the ground. Nothing reaches the surface.")
duzelt("d5", "5.1.1", 21, istem="Four equal circles arranged in a ring with curved arrows between them going clockwise. Top circle: tiny white eggs on a green leaf. Right circle: one complete striped caterpillar, whole body visible from head to tail, on a leaf. Bottom circle: completely empty, white, with a dashed outline. Left circle: an orange and black butterfly with open wings on a flower. Do not draw a cocoon or a chrysalis.")
duzelt("d5", "5.1.1", 31, g=_gunes_sistemi, gorsel_islev="Gezegenlerin ayrı yörüngeleri modelde görülür.")
duzelt("d5", "5.1.1", 39, sik={"A": ("Ay'ın kendisi ay boyunca küçülüp büyür.", "Aydınlık kısmın değişmesini Ay'ın kendisinin değişmesi sanır.")})
duzelt("d5", "5.1.1", 47, kok_=[("saksıya ektiği tohumun", "saksıya ektiği fasulyenin")], g=_AL("Melis'in saksı günlüğü", ["Gün", "Saksıda görülen"], [["0. gün", "Tohum ekildi."], ["7. gün", "Filiz topraktan çıktı."], ["27. gün", "Yapraklı bitki oldu."], ["57. gün", "İlk fasulyeler göründü."]], [1, 2.4]))
duzelt("d5", "5.1.2", 25, istem="Four equal panels in a row with thin borders. Panel 1: a butterfly seen exactly from above with open wings, body perfectly vertical in the centre, left and right wings exact mirror images. Panel 2: one oval green leaf standing vertically with a central vein, left and right halves equal. Panel 3: an apple cut across its middle, seen from above, a round slice with a five-pointed star of seed pockets. Panel 4: one six-armed snow crystal. Leave an empty white strip under each panel. No dashed lines.")
duzelt("d5", "5.1.2", 31, istem="Six different green tree leaves in a 3 by 2 grid of equal panels, seen flat from above: an oval leaf, a long narrow leaf, a heart-shaped leaf, a five-pointed maple leaf, a lobed oak leaf and a compound leaf with seven small leaflets. Every leaf and every leaflet clearly shows one central vein and thin side veins that stay inside the leaf outline.")
duzelt("d5", "5.1.2", 48, g=_AL("Simetri gözlem tablosu", ["Varlık", "Nasıl bakıldı?", "Simetri ekseni"], [["Kelebek", "Kanatları açıkken, üstten", "1"], ["Yaprak", "Düz bir yüzeyde, üstten", "1"], ["Deniz yıldızı", "Üstten", "5"], ["Kar kristali", "Mikroskopla", "6"], ["Elma", "Enine kesilince, çekirdek yuvası", "5"]], [1.1, 1.9, 1]))
duzelt("d5", "5.1.3", 20, g=_AL("Kim, neyi, ne kadar görebilir?", ["Gören", "Görmesinin sınırı"], [["İnsan gözü", "Zifirî karanlıkta göremez."], ["Gece kamerası", "Karanlıkta en çok 50 metreye kadar görür."], ["Teleskop", "Uzak yıldızları görür ama duvarın arkasını göremez."], ["Basîr", "Her şeyi gören: Allah'ın görmesinin hiçbir sınırı yoktur."]], [1, 2.6]))
duzelt("d5", "5.1.4", 9, g=_gunes_sistemi, gorsel_islev="Gezegenlerin tek Güneş çevresindeki düzeni modelde görülür.")
duzelt("d5", "5.2.1", 12, kok="Bir caminin girişindeki takvimde üç yaprak yan yana asılmıştır. Her yaprakta, o gün beş vakit namaza ek olarak kılınacak bir namazın ne zaman kılındığı yazmaktadır.\n\n**Bayram namazını anlatan yaprak ve bunu gösteren ipucu aşağıdakilerin hangisinde verilmiştir?**",
  sik={"A": ("1. yaprak; öğle vaktinde hutbeyle kılınması", "Hutbeyi görünce bayram sanır; öğle vaktinde kılınan cuma namazıdır."), "B": ("2. yaprak; güneş doğduktan sonra kılınması",), "C": ("3. yaprak; yatsı namazından sonra kılınması", "Ramazan'a özgü namazı bayram namazı sanır; bu teravihtir."), "D": ("1. yaprak; her hafta aynı günde kılınması", "Haftalık cumayı bayram gibi düşünür; bayram yılda iki kez gelir.")},
  ilke="Bayram namazı Ramazan ve Kurban bayramlarının ilk günü, güneş doğduktan bir süre sonra cemaatle kılınır.", veri="1. yaprak her hafta öğle vaktini, 2. yaprak yılda iki kez güneş doğduktan sonrasını, 3. yaprak Ramazan gecelerini anlatır.", sonuc="Bayram namazını 2. yaprak anlatır.",
  g=_AL("Takvim yaprakları", ["Yaprak", "Ne sıklıkta?", "Ne zaman?"], [["1. yaprak", "Her hafta bir kez", "Öğle vaktinde, hutbe okunarak"], ["2. yaprak", "Yılda iki kez", "Güneş doğduktan bir süre sonra, cemaatle"], ["3. yaprak", "Ramazan'da her gece", "Yatsı namazından sonra"]], [1, 1.4, 2]), uyaran="tablo", gorsel_islev="Namazların zamanı yalnız takvim yapraklarındadır.")
duzelt("d5", "5.2.2", 4, sik={"C": ("İkindide aldığı teyemmümle kılmalıdır.", "Su bulununca teyemmümün geçerliliğini yitirdiğini bilmez.")})
duzelt("d5", "5.2.2", 29, sik={"D": ("Namazların beş vaktine de devam etmek",)})
duzelt("d5", "5.2.3", 40, kok_=[("Bir sınıf tartışmasında namaz vakitlerinin iki farklı düzende toplandığı düşünülüyor. Zaman çizgilerinde iki düzen gösterilmiştir.", "Bir sınıf, beş vakit namazın gün boyuna yayılmasının sebebini tartışıyor. Öğretmen, bugünkü düzeni ve bütün namazların tek saatte kılındığı hayalî bir düzeni iki zaman çizgisinde gösteriyor.")])
duzelt("d5", "5.2.4", 8, kok_=[("Tahiyyat'ın okunduğu oturuşu rozetle işaretlemiş; son oturuşu kesikli boş daireyle bırakmıştır.", "ikinci rekâttan sonraki oturuşu rozetle işaretlemiş, üçüncü rekâttan sonraki bölümü ise kesikli boş daireyle göstermiştir.")], sik={"D": ("Oturularak Tahiyyat okunur.",)})
duzelt("d5", "5.2.4", 19, sik={"D": ("Selamın yalnız okul yolunda verildiğini", "Olayın geçtiği yere takılır, sözün anlamını düşünmez.")})
duzelt("d5", "5.3.1", 8, g=_mushaf)
# ---- Din 6
duzelt("d6", "6.1.1", 29, g=lambda y: svgyaz(y, C.kartlar([("Hz. Zekeriya", "Marangozluk yaptı."), ("Hz. Davud", "Demiri işleyip zırh yaptı."), ("Hz. Musa", "Medyen'de yıllarca koyun güttü."), ("Hz. Muhammed (sav)", "Gençliğinde ticaretle uğraştı.")])), veri="Kartlarda marangozluk, demircilik, çobanlık ve ticaret vardır. Bunların hepsi halkın içinde yapılan işlerdir.")
duzelt("d6", "6.1.1", 33, sik={"A": ("Melekler Allah'a itaat etmeyi sürdürürdü.", "Meleklerin Allah'a bağlılığını peygamberin varlığına bağlı sanır.")})
duzelt("d6", "6.1.2", 4, svg_=[('viewBox="0 0 420 200"', 'viewBox="0 0 420 206"'), ('height="200" fill="#fff"', 'height="206" fill="#fff"'), ('y="122.0"', 'y="172.0"'), ("M160.0 190H260.0", "M165.0 190H255.0")])
duzelt("d6", "6.1.2", 7, sik={"A": ("Daha çok ayet ezberlemek", "Bilgiyi artırmanın tek başına toplumu değiştireceğini düşünür."), "B": ("Öğrendiklerini davranışa dönüştürmek",)}, sonuc="Eksik adım, öğrenilenleri davranışa dönüştürmektir.",
  g=lambda y: svgyaz(y, C.akis(["1. Kişi vahyi okur.", "2. Okuduğunu düşünür, anlar.", "?", "4. Toplum huzura kavuşur."], fs=11.5)))
duzelt("d6", "6.1.2", 31, kok_=[("sağlayan halka hangisidir", "sağlayan etken hangisidir")])
duzelt("d6", "6.1.2", 32, kok_=[("ilişkisinde neyi değiştirmiştir", "ilişkisinde neyi sağlamıştır")])
duzelt("d6", "6.1.3", 39, sik={"A": ("Bu malzemelere daha hızlı yazılabilmesi", "Sayfada yazma hızından söz edilmediğine bakmaz, kendi tahminini yazar.")})
duzelt("d6", "6.1.4", 44, kok_=[("düğümlü bir ip hediye ediyor", "düğümlü bir ip ve nazar boncuğu hediye ediyor")])
duzelt("d6", "6.1.4", 46, kok_=[("kendisinin de sahip olmayı dilemeye", "kendisinin de sahip olmasını dilemeye")])
duzelt("d6", "6.2.1", 23, svg_=[("Komşularının durumunu", "Komşularını çağırmayı"), ("önemsemez.", "başka bir güne bırakır.")], sik={"B": ("2. seçenek; komşunun özeline saygı", "Ertelemeyi saygı sanır; komşu bu akşam yalnız kalacaktır.")}, veri="1. seçenekte aile yalnız komşuyu iftara davet eder. 2. seçenekte davet ertelenir, komşu o akşam yalnız kalır.")
duzelt("d6", "6.2.1", 27, kok_=[("soru işaretli yere", "boş bırakılan yere")])
duzelt("d6", "6.2.1", 31, kok_=[("şeritteki soru işaretli yerde", "şeritte boş bırakılan yerde")])
duzelt("d6", "6.2.2", 24, svg_=[("</svg>", '<rect x="239.9" y="224.0" width="55.7" height="38" rx="4" fill="#f7fafb" stroke="#c4d3d6"/><text x="244.9" y="238.0" text-anchor="start" font-size="11.5" fill="#1d2a33" font-weight="bold">29</text></svg>')])
for _b, _n in (("6.2.3", 31), ("6.2.4", 31)): duzelt("d6", _b, _n, kok_=[("duyurmuştu: “Andolsun", "duyurmuştu: ‘Andolsun"), ("artırırım…”", "artırırım…’”")])
duzelt("d6", "6.2.3", 36, svg_=[('viewBox="0 0 420 280"', 'viewBox="0 180 420 100"')])
duzelt("d6", "6.2.4", 7, g=lambda y: svgyaz(y, C.kartlar(_KART, cols=1)))
duzelt("d6", "6.2.4", 9, kok_=[("yan dairedeki", "karşı dairedeki")])
duzelt("d6", "6.2.4", 11, svg_=[('<path d="M5 2h10l4 4v16H5z" fill="#fff"/><path d="M8 9h8M8 12h8M8 15h6" fill="none"/>', '<ellipse cx="12" cy="12" rx="10.5" ry="6.5" fill="#e8b765"/><path d="M6 9l9 7M10 7l9 6M5 13l5 4M8 16l9-8M5 13l7-6M13 18l6-5" fill="none" stroke-width="1"/>')])
duzelt("d6", "6.3.1", 3, kok_=[("Muhtar, cüzdanı içindeki kimlikte yazan adrese götürüp sahibine vermiştir.", "Muhtar, cüzdanın içindeki kimlikte bir ad ve adres bulmuştur.")], veri="Cüzdan bulunmuş, muhtarlığa verilmiştir. Kimlikteki ad ve adres, cüzdanın kime ait olduğunu gösterir.",
  sik={"A": ("Muhtarlıkta saklanma", "Teslim aşamasını son durum sanır; oysa sahibinin adresi bellidir.")})
duzelt("d6", "6.3.2", 3, kok_=[("Fidan nisan fırtınasında kırılmış, Yusuf da onu kazığa bağlayarak desteklemiştir.", "Nisan fırtınasında gövdesi eğilip çatlayan fidanın kökü sağlam kalmıştır. Yusuf elinde bir kazık ve yumuşak bir iple bahçeye dönmüştür.")], veri="Fidan martta dikilmiş, nisanda zarar görmüş ama kökü sağlam kalmıştır. Yusuf'un getirdiği kazık ve ip, gövdeyi bağlayıp desteklemeye yarar.",
  sik={"B": ("Yeniden dikilen başka fidan", "Kökün sağlam kaldığını okumaz, yeni fidan dikildiğini sanır.")})
# ---- Din 8
duzelt("d8", "8.1.3", 6, sik={"A": ("Başarısızlık kaderde yazılıdır; bu yüzden sonucu sabırla beklemek gerekir.", "Kaderi çabasızlığa gerekçe yapar; fotoğraflarda destek sonucu değiştirmiştir."), "B": ("Bir başarısızlık, o işin sana uygun olmadığını gösterir; başka bir yol seçmelisin.", "Yalnız ilk fotoğrafa bakar, fidanın yeniden doğrulduğunu görmez."), "C": ("Başarısızlık bir son değildir; destek alıp eksiklerini gidererek toparlanabilirsin.",), "D": ("Gerçek başarı yalnız kendi çabanla gelir; kimseden destek almadan denemelisin.", "Destek çubuğunun yardım almayı simgelediğini fark etmez.")})
if hat_birim == ("d8", "8.1.1"):
    def _halka18(y):
        o = '<ellipse cx="210" cy="146" rx="142" ry="138" fill="#7a5230" stroke="#4d3118" stroke-width="2"/>'; d = 132 / 18.6
        for i in range(18): o += f'<circle cx="210" cy="146" r="{132 - i * d:.1f}" fill="{"#f6e6c4" if i % 2 else "#d9b06c"}" stroke="#6b4420" stroke-width="1.2"/>'
        for i in (0, 4, 9, 14): o += f'<path d="M{210 + 132 - (i + .5) * d:.1f} 146L372 {40 + i * 13}" stroke="#1d2a33" stroke-width=".9"/>' + C.t(376, 44 + i * 13, f"{i + 1}. halka", 11.5, "start", True)
        svgyaz(y, C.svg(440, 292, o))
    duzelt("d8", "8.1.1", 26, kok_=[("Kesitte en dıştaki halka 2024 yılına aittir.", "Kesitte halkalar dıştan içe doğru numaralanmıştır; en dıştaki 1. halka 2024 yılına aittir.")], g=_halka18)
# ---- İngilizce 5
if hat_birim == ("i5", "5_T1_DilBilgisi_Sesletim"):
    def _bantsiz(y): im = _I.open(_io.BytesIO(TABAN_GORSEL(8))).convert("RGB"); im.crop((0, 0, im.width, 512)).save(y)
    duzelt("i5", "5_T1_DilBilgisi_Sesletim", 8, uyaran="resim"); T[8]["g"] = _bantsiz
duzelt("i5", "5_T1_Okuma", 3, g=lambda y: F.belge(y, "STUDENT CARD", "Name: Zeynep Kaya\nSchool: Atatürk Secondary School\nClass: 5/C\nClub: Science club\nNationality: Turkish", avatar_ad="zeynep"))
duzelt("i5", "5_T2_Konusma", 15, kok_=[("Ece", "Defne")], g=lambda y: F.sohbet(y, "Defne", [("yusuf", "sag", "Where is the Art lesson today, and what time?"), ("defne", "sol", "____________"), ("yusuf", "sag", "Great! I'll bring my paints.")], avatar_ad="defne"))
duzelt("i5", "5_T4_DilBilgisi_Sesletim", 19, g=lambda y: K8.tablo(y, "Mina's steps", ["Step", "Sentence"], [["Step 1 (+)", "My uncle drives a taxi."], ["Step 2 (–)", "My uncle doesn't drive a taxi."], ["Step 3 (question)", "Does my uncle drives a taxi?"], ["Step 4 (answer)", "Yes, he does."]], ilk_gen=.32, renk="mor", H=760))
# ---- İngilizce 6
duzelt("i6", "ENG.6.1_Konusma", 7, istem="A school stage on Republic Day. A 12-year-old girl with long light brown hair and a yellow jumper stands in the middle behind a microphone, her whole head clearly visible. One Turkish flag hangs on the left side of the stage and one on the right side, far from her head. Red curtains, small red and white paper decorations. In front of the stage the backs of six students. Leave the area above the girl empty for a speech bubble.")
duzelt("i6", "ENG.6.1_Yazma", 7, g=lambda y: F.belge(y, "Can's draft", "my sister go to school at eight\n\nClean copy:\n______________________________"))
duzelt("i6", "ENG.6.2_DilBilgisi_Sesletim", 5, g=lambda y: F.sohbet(y, "Ece", [("ece", "sol", "Can we go into the classroom now?"), ("can", "sag", "No, wait. Ms Kaya is marking our tests now, ________?"), ("ece", "sol", "Yes, she is. I can see her through the window.")], avatar_ad="ece"))
duzelt("i6", "ENG.6.2_Dinleme", 16, kok_=[("We had a quiz today.", "We had our English quiz on Friday."), ("I studied every evening last week, so", "I studied every evening that week, so")])
duzelt("i6", "ENG.6.2_Okuma", 9, sik={"B": ("The project is about plants.", "'Plants around us' başlığını okumaz; konu notta yazılıdır.")})
duzelt("i6", "ENG.6.2_Sozcuk", 14, g=lambda y: F.sohbet(y, "Ayşe", [("ece", "sag", "I've got seventy-five stickers for you! They're a present."), ("ayse", "sol", "Thank you! There are one hundred and twenty-five stickers in my album. I'll put your stickers in it, too."), ("ece", "sag", "Great! Count them all again tonight!")], avatar_ad="ayse"))
duzelt("i6", "ENG.6.3_DilBilgisi_Sesletim", 9, g=lambda y: F.cubuk(y, "Colours we are wearing today", ["blue", "red", "black", "green"], [11, 7, 5, 3], renkler=["#3F7FC4", "#C94F3D", "#333333", "#3E9B57"], ymax=12, adim=2))
duzelt("i6", "ENG.6.3_Dinleme", 1, kok_=[(" in their clothes in the school garden.", " in different clothes.")])
duzelt("i6", "ENG.6.3_Dinleme", 20, g=lambda y: F.belge(y, "School Play – What to Wear", "shirt: ____________\nshoes: black\ncap: red"))
duzelt("i6", "ENG.6.3_Konusma", 8, sik={"B": ("In this picture, a girl is closing her umbrella at the school gate.", "Şemsiyeyi görür ama kızın ne yaptığını ve yeri yanlış söyler."), "C": ("In this picture, a girl is crossing the street with an umbrella.",), "D": ("In this picture, a girl is buying an umbrella from a shop.", "Resimde dükkân olmadığına bakmaz, yalnız şemsiyeyi arar.")}, veri="Kız sokakta, açık şemsiyesiyle yaya geçidinden karşıya geçiyor.")
duzelt("i6", "ENG.6.3_Konusma", 10, sik={"D": ("More students chose honest than kind.",)})
duzelt("i6", "ENG.6.3_Konusma", 14, kok_=[("Defne fills in a feelings chart every day this week.", "Defne filled in a feelings chart on three days this week.")])
duzelt("i6", "ENG.6.3_Okuma", 1, g=lambda y: F.belge(y, "Ece's Profile", "Hi! I'm Ece. I'm eleven years old. I'm not very tall and I've got long curly hair and brown eyes. My friends say I'm cheerful and talkative. I love wearing colourful clothes, especially my yellow raincoat! I'm a bit messy, but I'm always on time."))
duzelt("i6", "ENG.6.3_Yazma", 1, g=lambda y: F.belge(y, "My Grandfather · Hasan", "Age: 72\nHeight: short\nHair: grey\nWears: glasses\nPersonality: kind"))
duzelt("i6", "ENG.6.3_Yazma", 11, sik={"D": ("More students need help with personality than clothes.",)})
duzelt("i6", "ENG.6.4_Konusma", 14, kok_=[("Can asked his family about three jobs and wrote their opinions in a table.", "Can is going to talk about three jobs in class. He writes his opinions in a table.")])
duzelt("i6", "ENG.6.4_Konusma", 17, g=lambda y: F.belge(y, "New Flat for Rent", "10th floor\ngreat view of the whole city\n3 bedrooms and a lift\nnear the park"))
duzelt("i6", "ENG.6.4_Okuma", 20, kok_=[("Parents get a notice from the school about a special day.", "Students bring home a notice from the school about a special day.")])
if hat_birim == ("i6", "ENG.6.4_Sozcuk"):
    def _katlar(y):
        im = _I.open(_io.BytesIO(TABAN_GORSEL(5))).convert("RGB"); d = _D.Draw(im); f = _F.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf", 30)
        for i, m in enumerate(("4th floor", "3rd floor", "2nd floor", "1st floor")):
            cy = 282 + i * 195; d.rectangle((88, cy - 30, 262, cy + 30), fill="white"); d.text((172, cy), m, font=f, fill=(29, 42, 51), anchor="mm")
        im.save(y)
    duzelt("i6", "ENG.6.4_Sozcuk", 5, uyaran="resim"); T[5]["g"] = _katlar
duzelt("i6", "ENG.6.4_Sozcuk", 7, istem="A hospital examination room. A female doctor aged about 40 with dark hair in a bun and a white coat listens to the back of a 12-year-old boy with a stethoscope; the boy sits on the examination bed and breathes in. The doctor holds nothing else, no medicine, no pen, no paper. A window and a medical cabinet in the background.")
# ---- İngilizce 8
duzelt("i8", "E8.1.L1", 4, kok_=[("and the pictures I–IV show what they are doing instead.", "and the pictures I–IV show the reasons in their replies.")])
