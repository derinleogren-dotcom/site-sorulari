import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cizim import *
REPO = "/home/user/site-sorulari"
KL = f"{REPO}/ortaokul_sosyal/5/SB.5.1.1/ornek_v2/5_SB.5.1.1_T02v2"
KUY = "/mnt/project-files/gemini_kuyruk/sosyal"
GOR = f"{REPO}/gorseller/sosyal/5/SB.5.1.1/v2"
os.makedirs(KL + "/gorseller", exist_ok=True); os.makedirs(KUY, exist_ok=True); os.makedirs(GOR, exist_ok=True)
OC = "SB.5.1.1 Dâhil olduğu gruplar ve bu gruplardaki rolleri arasındaki ilişkileri çözümleyebilme"
ORAN = "Aspect ratio 16:9 (landscape). "
BANT = " Leave a plain white band about 9% of the image height along the whole bottom edge, empty, for numbers that will be added later."

ISTEM = {
"SB.5.1.1_N01": ORAN + """Four equal panels side by side in one horizontal row, separated by thin light-grey vertical gaps, for a 5th-grade Turkish social studies test. The same 11-year-old Turkish boy (short dark hair, same face and build in every panel) appears in all four panels.
Panel 1: at home in the morning, he pours tea for his grandfather at the family breakfast table; his mother and little sister also sit at the table.
Panel 2: in a classroom, he wears a plain red armband on his upper arm and wipes the blackboard while classmates sit at their desks.
Panel 3: on a school football pitch, he wears a plain yellow captain's armband and shakes hands with the opposing team's captain in front of a referee before kick-off; his teammates in matching jerseys stand behind him.
Panel 4: in a school music room, he sings in the second row of a choir of about ten children in matching blue shirts while a teacher conducts.""" + BANT,
"SB.5.1.1_N02": ORAN + """Three equal panels side by side in one horizontal row, separated by thin light-grey vertical gaps. The same Turkish man of about 40 (short dark hair, trimmed beard, glasses, same face in every panel) appears in all three panels.
Panel 1: he is a middle-school teacher standing at the front of a classroom, pointing to a physical map of Türkiye on the wall (no text on the map) while students listen.
Panel 2: at the kitchen table at home in the evening, he sits beside his 10-year-old daughter and helps her with her homework, pointing at her open notebook (only grey lines in the notebook).
Panel 3: he sits in a blood donation chair in a mobile donation bus, sleeve rolled up, a nurse beside him; two other adult volunteers wait on chairs.""" + BANT,
"SB.5.1.1_N03": ORAN + """Four separate objects lined up side by side on a pure white background, evenly spaced, same scale, seen from the front, each on its own with plenty of space between them, for a 5th-grade school test:
1) a pair of children's football boots with shin guards,
2) a folded scout neckerchief with a woven leather woggle ring,
3) a wooden chess board with chess pieces set up,
4) an open music folder showing sheet music with only musical notes on staves (no letters or numbers).""" + BANT,
"SB.5.1.1_N04": ORAN + """A neighbourhood park on a sunny Saturday morning in a Turkish town. Four volunteers stand from left to right, clearly separated, each doing a different task, all wearing identical plain green volunteer vests:
1) a woman kneeling and planting a young tree sapling into a freshly dug hole, a shovel beside her, two more saplings waiting;
2) a 12-year-old boy carrying two full watering cans, walking from a water tap toward the saplings on the left;
3) a man painting an old wooden park bench green with a brush;
4) a 10-year-old girl with gloves collecting litter into a large bag with a litter picker.
Keep the four people in one row across the image, roughly equally spaced.""" + BANT,
"SB.5.1.1_N05": ORAN + """Two equal panels side by side, separated by a thin light-grey vertical gap, showing the same school drama club in a Turkish middle school auditorium at two different times. The same 11-year-old girl (long dark ponytail, green cardigan) is in both panels.
LEFT panel: students rehearse a play on the stage; the girl sits among other students in the audience seats, watching quietly with her hands in her lap.
RIGHT panel: the girl stands at the front of the stage holding an open script binder (only grey lines on the pages), pointing and giving directions to five students who rehearse around her; the drama teacher watches from the side.""" + BANT,
}
for k, v in ISTEM.items():
    open(f"{KUY}/{k}.txt", "w").write(f"Soru: SB.5.1.1 örnek Test 02 v2. Dosya adı: {k}.png\nStil: SONUNA gemini_kuyruk/_relay/00_STIL_EKI.txt paragrafını aynen ekle.\n\n{v}\n")

def gem(kod, ad, etiketler):
    png = f"{KUY}/{kod}.png"
    if os.path.exists(png):
        import shutil; shutil.copy(png, f"{GOR}/{kod}.png"); png = f"{GOR}/{kod}.png"
    bindir(png, f"{KL}/gorseller/{ad}.svg", 1600, 900, etiketler, kod)
    return f"gorseller/{ad}.svg"
def yaz(ad, s): open(f"{KL}/gorseller/{ad}.svg", "w").write(s); return f"gorseller/{ad}.svg"
alt = lambda n: [((i+.5)*1600/n, 872, str(i+1)) for i in range(n)]

S = []
def Q(kalip, zorluk, kok, sec, cevap, cozum, celd, gorsel=None, mantik=""):
    S.append(dict(no=len(S)+1, ogrenme_ciktisi=OC, kalip=kalip, mantik=mantik, zorluk=zorluk, kok=kok, secenekler=sec, cevap=cevap,
                  ilke="", veri="", sonuc=cozum, celdiriciler=celd, gorsel=gorsel))

Q("görselli", "kolay",
  "Görselde Deniz'in bir gününden dört an yer almaktadır.\n\n<b>Deniz'in dâhil olduğu bir grubu, karşı grubun önünde temsil ettiği an kaçıncı karededir?</b>",
  ["1. kare", "2. kare", "3. kare", "4. kare"], "C",
  "3. karede Deniz kaptan pazubendi takmış, maç öncesi karşı takımın kaptanıyla tokalaşmaktadır; kaptan, takımını temsil eder.",
  {"A": "Ailede çay dökmek temsil değil, aile içindeki bir yardımlaşmadır.", "B": "Nöbetçilik sınıf içindeki bir görevdir, grubu başkalarına karşı temsil etmez.", "D": "Koroda diğer üyelerle birlikte şarkı söyler; grubu temsil etmez."},
  gem("SB.5.1.1_N01", "01", alt(4)), "temsil eden rolü görselden bulma")

Q("grafikli + öncüllü", "orta",
  "Grafikte Ayşe'nin eylül ve mart aylarında dâhil olduğu gruplarla bir haftada geçirdiği süreler verilmiştir.\n\nI. Ayşe, eylülden marta kadar bir gruptan ayrılmış ve yeni bir gruba katılmıştır.\nII. Ayşe'nin iki ayda dâhil olduğu grup sayısı aynıdır.\nIII. Ayşe'nin aile grubundaki rolleri mart ayında azalmıştır.\n\n<b>Ayşe ile ilgili bu ifadelerden hangileri grafikle desteklenebilir?</b>",
  ["I ve II", "Yalnız I", "Yalnız III", "II ve III"], "A",
  "İzci grubunda eylülde 4 saat, martta 0 saat; satranç kulübünde eylülde 0, martta 3 saat: I doğru. Eylülde de martta da 4 grup var: II doğru. Aile süresi değişmemiştir; rollerin azaldığına dair veri yok: III desteklenemez.",
  {"B": "II de grafikle desteklenir (4 grup = 4 grup).", "C": "Aile süresi her iki ayda 22 saattir; rol azalması çıkarılamaz.", "D": "III desteklenemez."},
  yaz("02", bar("Ayşe'nin gruplarıyla geçirdiği haftalık süre", ["Aile", "Sınıf", "İzci\ngrubu", "Satranç\nkulübü", "Voleybol\ntakımı"],
                [[22, 30, 4, 0, 3], [22, 30, 0, 3, 5]], "Süre (saat)", 30, 5, ["#e07a12", "#2f6f8f"], lejant=["Eylül", "Mart"])),
  "iki dönem karşılaştırma, grup giriş-çıkış")

Q("bağlam + uzun şıklı", "zor",
  "Sınıf başkanı seçilen Ece, cuma günü okul çıkışında arkadaşlarıyla bir saat sürecek sınıf panosu çalışmasını yönetmeyi üstlenmiştir. Aynı gün annesi, Ece'den okul çıkışında küçük kardeşini anaokulundan almasını rica etmiştir.\n\n<b>Ece'nin iki grubundaki sorumluluğunu da aksatmaması için yapabileceği en uygun davranış hangisidir?</b>",
  ["Pano çalışmasını arkadaşlarına haber vermeden bırakıp kardeşini almaya gitmek, çünkü aile sorumluluğu her zaman önce gelir.",
   "Pano işini teneffüslere ve öğle arasına bölen bir plan yapıp arkadaşlarıyla paylaşmak, okul çıkışında da kardeşini almaya gitmek.",
   "Annesine bir şey söylemeden pano çalışmasına katılmak, çünkü başkan olarak sınıfına örnek olması gerekir.",
   "Sınıf başkanlığından çekilmek, böylece yalnızca ailesindeki rolüyle ilgilenmek."], "B",
  "B'de Ece hem başkanlık rolünün gereği olan çalışmayı planlayıp yönetir hem de ailesindeki sorumluluğunu yerine getirir. Roller arasındaki çatışma, planlama ve iletişimle çözülür.",
  {"A": "Haber vermeden bırakmak başkanlık sorumluluğunu aksatır.", "C": "Aile sorumluluğu aksar, kardeş beklemede kalır.", "D": "Bir rolü tamamen bırakmak çözüm değil, sorumluluktan kaçıştır."},
  None, "rol çatışmasına çözüm")

Q("görselli", "orta",
  "Görselde Murat Bey'in bir haftasından üç an verilmiştir.\n\n<b>Görsellerden hareketle Murat Bey hakkında yapılabilecek en uygun yorum hangisidir?</b>",
  ["Bir gruptaki rolünden edindiği bilgi ve beceriyi başka bir gruptaki rolünde de kullanabilmektedir.",
   "Rollerinden yalnızca biri başkalarına karşı sorumluluk gerektirmektedir.",
   "Gönüllü olarak yaptığı işler, öğretmenlik rolünün zorunlu bir parçasıdır.",
   "Dâhil olduğu her grupta aynı kişilerle bir arada bulunmaktadır."], "A",
  "1. karede öğretmen, 2. karede kızına ödevde yardım eden baba, 3. karede kan bağışçısı gönüllüdür. Öğretmenlikteki bilgi ve deneyimini babalık rolünde kullanmaktadır.",
  {"B": "Üç rol de sorumluluk gerektirir (öğrencilere, kızına, hastalara).", "C": "Kan bağışı gönüllülüktür, öğretmenliğin parçası değildir.", "D": "Her karede farklı kişilerle birliktedir."},
  gem("SB.5.1.1_N02", "04", alt(3)), "roller arası aktarım")

Q("grafikli (çizelge)", "zor",
  "Zeynep, dâhil olduğu grupların bir haftalık programını renklerle çizelgeye işlemiştir. Zeynep koroda solist, yüzme takımında yedek oyuncu, kütüphane kolunda nöbetçidir.\n\n<b>Çizelgeye göre Zeynep'ten hangi gün iki farklı grubundaki rolünün gereği aynı saatte beklenmektedir?</b>",
  ["Pazartesi", "Salı", "Perşembe", "Cuma"], "B",
  "Salı 16.00-17.00 hücresinde hem yüzme antrenmanı hem kütüphane nöbeti vardır. Perşembe ve cuma günlerindeki etkinlikler art arda, ancak farklı saatlerdedir.",
  {"A": "Pazartesi yalnız koro provası vardır.", "C": "Perşembe gönüllü çalışması 16-17, koro 17-18; çakışma yok.", "D": "Cuma yüzme 16-17, kardeşine bakma 17-18; çakışma yok."},
  yaz("05", cizelge("Zeynep'in haftalık programı", ["Pazartesi", "Salı", "Çarşamba", "Perşembe", "Cuma"], ["15.00-16.00", "16.00-17.00", "17.00-18.00"],
      [(0, 1, "#e07a12", None), (1, 1, "#2f6f8f", "sol"), (1, 1, "#7a4fa3", "sag"), (2, 0, "#7a4fa3", None), (3, 1, "#3f8f4f", None), (3, 2, "#e07a12", None), (4, 1, "#2f6f8f", None), (4, 2, "#c0394b", None)],
      [("Okul korosu", "#e07a12"), ("Yüzme takımı", "#2f6f8f"), ("Kütüphane kolu", "#7a4fa3"), ("Mahalle gönüllüleri", "#3f8f4f"), ("Aile (kardeşine bakma)", "#c0394b")])),
  "çizelgeden rol çakışması bulma")

Q("görselli", "kolay",
  "Kerem'in çantasından çıkan eşyalar görselde verilmiştir. Kerem her eşyayı, dâhil olduğu farklı bir grubun etkinliğinde kullanmaktadır.\n\n<b>Eşyalara bakıldığında Kerem'in dâhil olduğu gruplar arasında aşağıdakilerden hangisinin bulunduğu söylenemez?</b>",
  ["Spor takımı", "İzci grubu", "Satranç kulübü", "Tiyatro kulübü"], "D",
  "1 krampon ve tekmelik (spor takımı), 2 izci boyunbağı (izci grubu), 3 satranç takımı (satranç kulübü), 4 nota dosyası (koro/müzik grubu). Tiyatroya ait bir eşya yoktur.",
  {"A": "Krampon spor takımını gösterir.", "B": "Boyunbağı izci grubunu gösterir.", "C": "Satranç takımı satranç kulübünü gösterir."},
  gem("SB.5.1.1_N03", "06", alt(4)), "nesneden grup çıkarımı")

Q("öncüllü", "orta",
  "Aşağıda bazı öğrencilerin dâhil olduğu gruplardaki durumları verilmiştir.\n\nI. Can, ailesinde ağabeydir.\nII. Elif, okul gazetesinde arkadaşlarının oylarıyla editör olmuştur.\nIII. Arda, sınıf listesinde 12 numaralı öğrencidir.\nIV. Mina, mahalle kütüphanesinde çocuklara masal okuyan bir gönüllüdür.\n\n<b>Bu durumların hangilerinde öğrencinin bir rolü ve bu rolün ona yüklediği görevler düşünülebilir?</b>",
  ["I ve III", "II ve IV", "II, III ve IV", "I, II ve IV"], "D",
  "Ağabeylik, editörlük ve gönüllü masal okuyuculuğu birer roldür ve görev getirir. Sınıf listesindeki numara bir rol değildir, görev yüklemez.",
  {"A": "III bir rol değildir.", "B": "Ağabeylik de bir roldür (I).", "C": "III bir rol değildir."},
  None, "rol olan / olmayan ayrımı")

Q("grafikli", "orta",
  "Daire grafiğinde 5-A sınıfındaki 28 öğrencinin okul dışında dâhil olduğu grup sayısı gösterilmiştir. Öğretmen, okul dışında en az iki gruba dâhil olan öğrencilerden bir \"deneyim paylaşım\" ekibi kuracaktır.\n\n<b>Bu ekipte kaç öğrenci yer alacaktır?</b>",
  ["6", "10", "16", "22"], "B",
  "En az iki grup: 2 grup (6 öğrenci) + 3 ya da daha fazla grup (4 öğrenci) = 10.",
  {"A": "Yalnız 2 gruba dâhil olanlar sayılmıştır.", "C": "1 gruba dâhil olanlar eklenmiş, 3+ dışarıda bırakılmıştır (12+4).", "D": "Hiç gruba dâhil olmayanlar çıkarılmıştır (28-6)."},
  yaz("08", pasta("5-A: okul dışında dâhil olunan grup sayısı (28 öğrenci)", [("Hiç grubu yok", 6), ("1 grup", 12), ("2 grup", 6), ("3 ya da daha fazla", 4)],
                  ["#9aa6ae", "#e07a12", "#2f6f8f", "#3f8f4f"])),
  "grafikten koşullu sayma")

Q("görselli + bağlam", "zor",
  "Mahalle gönüllü grubu, parkı yenilemek için görev paylaşımı yapmıştır. Görselde gönüllüler üstlendikleri görevleri yaparken görülmektedir.\n\n<b>2 numaralı gönüllü görevini yapmazsa hangi gönüllünün emeği en çok boşa gidebilir?</b>",
  ["1 numaralı gönüllünün", "3 numaralı gönüllünün", "4 numaralı gönüllünün", "Hiçbirinin, çünkü her görev ayrıdır"], "A",
  "2 numaralı gönüllü musluktan fidanlara su taşımaktadır. Su verilmezse 1 numaralı gönüllünün diktiği fidanlar kuruyabilir. Gruptaki roller birbirini tamamlar.",
  {"B": "Bank boyamak suya bağlı değildir.", "C": "Çöp toplamak suya bağlı değildir.", "D": "Görevler birbirine bağlıdır; fidan dikimi sulamaya bağlıdır."},
  gem("SB.5.1.1_N04", "09", [(200, 872, "1"), (600, 872, "2"), (1000, 872, "3"), (1400, 872, "4")]), "roller arası bağımlılık")

Q("bağlam", "orta",
  "Bir ay önce kardeşi doğan Selim, evde bebeğin uyku saatlerinde sessiz olmaya ve annesine bebek bezi getirmeye başlamıştır. Öğretmeni de Selim'in okuldaki \"okuma kardeşi\" etkinliğinde, 1. sınıftaki kardeşine eskisinden çok daha sabırlı davrandığını fark etmiştir.\n\n<b>Selim'deki bu değişimi en iyi açıklayan ifade hangisidir?</b>",
  ["Okuldaki rolü, ailesindeki rolünü ortadan kaldırmıştır.", "Yeni bir gruba katıldığı için eski gruplarından ayrılmıştır.", "Rolleri yalnızca bir grupta değişmiştir.", "Ailesinde üstlendiği yeni rol, okuldaki davranışlarını da etkilemiştir."], "D",
  "Ağabey olmak Selim'e yeni görevler getirmiş; bu rolde kazandığı sabır okuldaki okuma kardeşi rolüne yansımıştır.",
  {"A": "Ailedeki rolü devam etmektedir.", "B": "Hiçbir gruptan ayrılmamıştır.", "C": "Değişim iki grupta da görülmektedir."},
  None, "rolün diğer gruba etkisi")

Q("görselli", "orta",
  "Görselde Nehir'in okul tiyatro kulübünde eylül (solda) ve mayıs (sağda) aylarında çekilmiş iki fotoğrafı yer almaktadır.\n\n<b>İki fotoğraf karşılaştırıldığında Nehir ile ilgili hangi değişiklik görülmektedir?</b>",
  ["Farklı bir gruba geçmiş, rolü aynı kalmıştır.", "Gruptan ayrılmış, yalnızca izleyici olmuştur.", "Aynı gruptadır, ancak bu gruptaki rolü değişmiştir.", "Hem grubu hem de rolü aynı kalmıştır."], "C",
  "İki fotoğraf da aynı tiyatro kulübündedir. Eylülde izleyen bir üyeyken mayısta provayı yöneten kişidir: grup aynı, rol farklı.",
  {"A": "Grup değişmemiştir.", "B": "Mayısta sahnede provayı yönetmektedir.", "D": "Rolü değişmiştir."},
  gem("SB.5.1.1_N05", "11", [(400, 872, "Eylül"), (1200, 872, "Mayıs")]), "zaman içinde rol değişimi")

Q("uzun şıklı", "zor",
  "Okul futbol takımının kalecisi Barış, aynı zamanda sınıfın temizlik sorumlusudur. Turnuva haftasında antrenmanlar uzadığı için sınıf temizliğini iki gün aksatmış, arkadaşları da durumdan yakınmıştır.\n\n<b>Barış'ın yaşadığı sorunun kaynağı ve uygun çözümü birlikte aşağıdakilerin hangisinde verilmiştir?</b>",
  ["Kaynak: Bir gruptaki rolünün zaman alması diğer rolünü etkilemiştir. Çözüm: Turnuva haftası için temizlik görevini bir arkadaşıyla geçici olarak değiştirmek.",
   "Kaynak: Temizlik görevi takımdaki rolünden daha az önemlidir. Çözüm: Turnuva bitene kadar temizlik görevini yapmamak.",
   "Kaynak: Takım arkadaşları ona yardım etmemektedir. Çözüm: Takımdan ayrılıp yalnızca sınıftaki görevine odaklanmak.",
   "Kaynak: Sınıf arkadaşları futbolla ilgilenmemektedir. Çözüm: Arkadaşlarını maçları izlemeye davet etmek."], "A",
  "Sorun, iki rolün aynı zamana denk gelmesidir. Görev değişimi, iki gruptaki sorumluluğun da yerine gelmesini sağlar.",
  {"B": "Görevler arasında önem sıralaması yapıp birini bırakmak sorumluluğu aksatır.", "C": "Takımdan ayrılmak gerekmez; sorun planlamadır.", "D": "Sorunun kaynağı arkadaşların ilgisi değildir."},
  None, "sorun kaynağı + çözüm")

Q("bağlam (görüşler)", "orta",
  "Öğretmen, \"Bir grubun üyesi olmak, o gruba karşı sorumluluk taşımak demektir.\" sözüne örnek istemiştir.\nAli: \"Basketbol takımında kaptan olduğum için maçtan önce arkadaşlarımı toplarım.\"\nDuru: \"Ailemde en küçük benim, bu yüzden evde hiçbir sorumluluğum yok.\"\nKaan: \"İzci grubunda kamp malzemelerini taşımak benim görevim.\"\nEce: \"Sınıfta nöbetçi olduğum gün tahtayı silerim.\"\n\n<b>Hangi öğrencinin söylediği, öğretmenin sözüyle çelişmektedir?</b>",
  ["Ali", "Duru", "Kaan", "Ece"], "B",
  "Ailenin en küçüğü olmak sorumluluk taşımamak anlamına gelmez; Duru'nun sözü öğretmenin söylediğine aykırıdır.",
  {"A": "Kaptanlık sorumluluk getirir.", "C": "İzcilikte görev üstlenmiştir.", "D": "Nöbetçiliğin görevini yapar."},
  None, "ilkeye aykırı görüşü bulma")

kur = {"kademe": "ortaokul", "ders": "Sosyal Bilgiler", "ders_kod": "sosyal", "sinif": 5, "program": "maarif",
       "baslik": "Sosyal Bilgiler 5 · SB.5.1.1 Gruplar ve Roller · Test 02 (yeni örnek)", "sinav_profili": "okul", "set_no": "02",
       "surum_notu": "19.12.2026 yeni kurallar: her görsel tek soruda, veri taşıyan görsel, tekrarsız soru dili.", "sorular": S}
json.dump(kur, open(KL + "/sorular.json", "w"), ensure_ascii=False, indent=1)
print(KL, len(S), sum(1 for q in S if q["gorsel"]))
