# İngilizce 5 · 5_T1_Sozcuk
BIRIM = "5_T1_Sozcuk"
import re as _re, yama as _Y
_B = {t: {q["no"]: q for q in _Y.taban(_Y.yollar("i5", BIRIM)[t])["sorular"]} for t in "TO"}
T, O, BT, BO = {}, {}, [], []
def on(no, kg, kok=None, ilke=None, veri=None, sonuc=None, sil=(), s=None, **cd):
    """onar: harfle verilen gerekçeler değişir, ötekiler kalır; sil: silinecek alanlar."""
    q = _B["T"][no]; ek = {k: cd.pop(k) for k in ("istem", "g", "gorsel", "gorsel_islev", "uyaran", "belge") if k in cd}
    d = dict(karar="onar", kurgu=kg, celdiriciler={**q["celdiriciler"], **cd}, **ek)
    for a, v in (("kok", kok), ("ilke", ilke), ("veri", veri), ("sonuc", sonuc), ("secenekler", s)):
        if v: d[a] = v
    for a in sil: d[a] = None
    T[no] = d
def ye(no, kg, alan, neden, kok, dogru, celd, coz, g=None, isl=None, uy="metin", **k):
    """yenile: cevap harfi tabandan alınır; celd = 3 (şık, gerekçe); coz = (ilke, veri, sonuç)."""
    q = _B["T"][no]
    d = dict(karar="yenile", kurgu=kg, baglam_alani=alan, beceri=alan, tip=("Görselli · " if g else "Bağlam · ") + alan, neden=neden, kok=kok,
             kok_tipi="olumsuz" if "NOT" in kok else "olumlu", uyaran=uy, **sec(q["cevap"], dogru, celd), ilke=coz[0], veri=coz[1], sonuc=coz[2])
    for a in ("belge", "tablo", "metin", "secenek_sutun"):
        if a in q: d[a] = None
    if g: d.update(g=g, gorsel_islev=isl)
    elif "gorsel" not in k: d["gorsel"] = None
    d.update(k); T[no] = d
def oy(no, kg, parts, karar="onar", **k):
    """parts: (görev|None, beklenen|None, puan|None, (puan, metin)|None|'='); None tabandaki değeri, '=' tabandaki kısmi puanı korur."""
    q = _B["O"][no]; out = []
    for i, (kok, bek, puan, ks) in enumerate(parts):
        b = q["parts"][i] if i < len(q["parts"]) else {}
        if ks == "=":
            m = _re.sub(r"^\S+ KISMİ PUAN:\s*", "", b["puanlama"]["kismi"]); ks = (max(int(x) for x in _re.findall(r"(\d+) puan", m)), m)
        out.append((f"**{kok}**" if kok else b["kok"], bek or b["beklenen"], puan or b["puan"], ks))
    d = dict(karar=karar, kurgu=kg, parts=out)
    if karar == "yenile":
        for a in ("belge", "tablo", "metin"):
            if a in q: d[a] = None
        if "g" not in k: d["gorsel"] = None
    d.update(k); O[no] = d
BT = [1, 2, 11, 15, 16, 19, 20]
ye(3, "KG15", "öğrenci işleri", "boya paleti havada duran, tek bakışta bulunan sahne",
  "Nil is a new student. She needs a student card, so she wants to see the school secretary. She reads the list at the school gate.\n\n**Who should Nil see?**",
  "Ms. Er", [("Mr. Tan", "Spor sahasında çalışan kişi antrenördür (coach); öğrenci kartı vermez."), ("Ms. Ak", "Laboratuvardaki kişi deneylere yardım eder; 'secretary' ile 'assistant' sözcüklerini karıştırır."), ("Mr. Uz", "Kütüphanede kitap kartı verildiğini düşünür, kütüphaneciyi sekreter sanır.")],
  ("'Secretary' okulun yazı ve kayıt işlerini yapan kişidir; çalıştığı yer yönetim bölümüdür.", "Listede yalnız Ms. Er 'administration department' bölümünde çalışıyor.", "Nil, Ms. Er'i görmelidir."),
  lambda y: F.tablo(y, "WHO WORKS WHERE?", ["Name", "Place"], [["Ms. Er", "administration department"], ["Mr. Tan", "sports field"], ["Ms. Ak", "lab"], ["Mr. Uz", "library"]], boy=44), "Kişilerin çalıştığı yer yalnız listededir.", "tablo")
ye(4, "KG7", "kulüp tanıtım notları", "1, 6 ve 9 ile aynı okul eşyası adlandırma işi",
  "Four school clubs write short notes for the notice board. The names of the clubs are not on the notes, and one club's note is missing.\n\n**Which club's note is <u>NOT</u> on the board?**",
  "the film club", [("the maths club", "'We solve problems with numbers' notunun matematik kulübünü anlattığını görmez."), ("the environment club", "Ağaç dikme ve kıyı temizleme işini çevre kulübüyle eşleştiremez."), ("the folk dance club", "Yöresel giysi ve dans ipuçlarını halk oyunları kulübüne bağlamaz.")],
  ("Kulübün adı, yaptığı işten bulunur: solve, plant, dance gibi eylemler ipucudur.", "Notlar: numbers → maths club; trees, beach → environment club; costumes, dance → folk dance club.", "Film izleyen bir kulübün notu panoda yoktur."),
  lambda y: F.kartlar(y, [dict(ad="Note 1", satirlar=["We solve problems with numbers."]), dict(ad="Note 2", satirlar=["We plant trees and clean the beach."]), dict(ad="Note 3", satirlar=["We wear old costumes from Trabzon and dance together."])], boy=40, ikon_boy=10), "Kulüplerin yaptığı işler yalnız panodaki notlardadır.", "duyuru panosu")
on(5, "KG14", A="Dördüncü gruptaki 'classroom' sözcüğünün kişi değil yer olduğunu kaçırır.", B="Üçüncü grubun hepsi ülkedir; ülke adlarını tanımaz, 'sandwich'i de atlar.", C="Ülkeler grubunda yabancı sözcük arar; oysa o grup tutarlıdır.")
ye(6, "KG15", "çocuk şenliği dans programı", "1 ve 4 ile aynı eşya adlandırma; harf saymak yetiyor",
  "Children from four countries dance at the festival on 23 April. Can's grandmother comes to the conference hall at 10.35.\n\n**Which dancers can she watch from the beginning?**",
  "French and Brazilian", [("Japanese and Spanish", "Saate bakmadan programın ilk iki sırasını seçer; bu gösteriler başlamıştır."), ("Spanish and French", "10.20'de başlayan İspanya gösterisini kaçırdığını hesaba katmaz."), ("Japanese and Brazilian", "Programın ilk ve son sırasını alır, geliş saatini kullanmaz.")],
  ("Ülke adı milliyet sıfatına çevrilir (France → French, Brazil → Brazilian) ve saat koşuluyla birlikte kullanılır.", "10.35'ten sonra başlayanlar: 10.40 France, 11.00 Brazil.", "Büyükanne Fransız ve Brezilyalı dansçıları baştan izler."),
  lambda y: F.tablo(y, "23 APRIL · DANCE SHOW", ["Time", "Country"], [["10.00", "Japan"], ["10.20", "Spain"], ["10.40", "France"], ["11.00", "Brazil"]], boy=46, renk="#D9574F"), "Ülkeler ve başlama saatleri yalnız programdadır.", "program")
on(7, "KG15", A="Pastanın satırındaki çarpı işaretini görmez, ikinci cümleyi sınamaz.", C="Hediyelerin satırında çarpı vardır; sayının 10 olmasını hazır olmak sanır.", D="Hediye sayısını doğru okur ama 'Ready?' sütununa bakmaz.")
ye(8, "KG8", "bulmaca ipuçları", "hafıza oyunu yalnız resim adı soruyor", 
  "Ece is doing a crossword in the school magazine. She reads the clues for word 3.\n\n**Which word is the answer?**",
  "coach", [("lunch", "Harf sayısı ve son harf tutar ama öğle yemeği bir kişi değildir."), ("match", "Takım sözcüğünden maçı düşünür; maç bir kişi değildir."), ("nurse", "Kişi bildirir ve beş harflidir ama H ile bitmez, takımla çalışmaz.")],
  ("Bulmaca yanıtı bütün ipuçlarını birlikte sağlamalıdır.", "a person + helps the school team + five letters + the last letter is H.", "Dört ipucuna da uyan tek sözcük 'coach'tur."),
  lambda y: F.belge(y, "CROSSWORD · Word 3", "- It is a person.\n- This person helps the school team.\n- It has five letters.\n- The last letter is H.", boy=48, renk="#8A6BB8"), "Dört ipucu yalnız bulmaca kutusundadır.", "belge")
ye(9, "KG3", "kulüp alışveriş listesi", "nesne kartından tek ad bulma; 1 ile aynı kart düzeni",
  "Mr. Şen finds a shopping list on the floor of the canteen. It belongs to one of the school clubs.\n\n**Which club does the list probably belong to?**",
  "the environment club", [("the art club", "'Green' sözcüğünü boya rengi sanır; listede boya ya da fırça yoktur."), ("the sports club", "Eldiveni kaleci eldiveni sanır, ağaç ve çöp torbasını açıklayamaz."), ("the science club", "Su şişelerini deney malzemesi sayar, öteki eşyalara bakmaz.")],
  ("Eşyaların hepsini birlikte kullanan etkinlik bulunur.", "Small trees, garden gloves, rubbish bags, water: ağaç dikme ve temizlik.", "Liste çevre kulübüne aittir."),
  lambda y: F.belge(y, "SHOPPING LIST", "- 10 small green trees\n- 20 garden gloves\n- 5 rubbish bags\n- 6 big bottles of water", boy=48, renk="#6BAA5A"), "Kulübü ele veren eşyalar yalnız listededir.", "belge")
on(10, "KG14", A="Silgiyi (eraser) yer adı sanır; silgi bir okul eşyasıdır.", C="Defteri (notebook) kişi sanır, 'principal' sözcüğünü listede bırakır.", D="Müdürü yer, kütüphaneyi kişi sayarak iki grubu karıştırır.")
ye(12, "KG8", "konferans salonu kapısı", "izin/yasak işareti beş birimde aynı biçimde var",
  "A writer is giving a talk in the conference hall. Some students are making a lot of noise near the door. Mr. Kaya has got four signs in his box, and he wants a quiet corridor.\n\n**Which sign should Mr. Kaya put on the door?**",
  "Sign I", [("Sign II", "'Shouting' ile 'running' sözcüklerini karıştırır; sorun koşmak değil gürültüdür."), ("Sign III", "Salonda yemek yenmesini sorun sanır; metinde yemek geçmez."), ("Sign IV", "Kavga (fight) sözcüğünü gürültü sanır; öğrenciler kavga etmiyor.")],
  ("Doğru uyarı, yaşanan sorunu anlatan sözcüğü taşır.", "Sorun: 'a lot of noise'. Tabelalar: shouting = bağırmak, running = koşmak, food = yiyecek, fighting = kavga.", "Gürültüyü önleyen tabela I. tabeladır."),
  lambda y: F.kartlar(y, [dict(ad="Sign I", satirlar=["NO SHOUTING"]), dict(ad="Sign II", satirlar=["NO RUNNING"]), dict(ad="Sign III", satirlar=["NO FOOD"]), dict(ad="Sign IV", satirlar=["NO FIGHTING"])], sutun=2, boy=54, ikon_boy=10, baslik="Mr. Kaya's box"), "Tabelalardaki sözcükler yalnız görseldedir.", "belge")
on(13, "KG7", A="Kütüphaneyi (6) en yüksek sütun sanır; en yüksek sütun spor sahasıdır (12).", B="En yükseği bulur ama en düşüğü laboratuvar (4) yerine kantin (8) sanır.", C="Kantini (8) en yüksek, kütüphaneyi (6) en düşük sütun sanır.")
on(14, "KG15", A="'You're' sözcüğünden sonra ülke adını yazar; orada milliyet gerekir.", B="Hans'ın İngilizce konuşmasından İngiliz olduğunu çıkarır.", D="Germany ile Japan'ın milliyet sıfatlarını birbirine karıştırır.", veri="Hans 'I'm from Germany' diyor; Germany → German.", sonuc="Boşluğa milliyet bildiren 'German' gelir.")
on(17, "KG18", B="Fotoğrafta olmayan mikroskobu görür sanır, Kerem ile Ayşe'yi atlar.", C="Masadaki küreyi görmez ve Yusuf'un cümlesini doğru kabul eder.", D="Üç cümleyi doğrular ama Yusuf'un mikroskop cümlesini resimde aramaz.")
on(18, "KG14", A="Ödünç kitap alınan ve sessizce okunan yer kütüphanedir (library).", C="Mikroskopla deney yapılan oda laboratuvardır (lab), kantin değildir.", D="Koşulan ve futbol oynanan yer spor sahasıdır (sports field).",
  veri="Canteen: okulda yiyecek ve içecek satın alınan yer (buy sandwiches, fruit juice).", sonuc="Yiyecek satın almaktan söz eden tanım doğrudur.")
oy(1, "KG3", [(None, None, None, "="), (None, None, None, "="),
  ("A student says, \"I can't eat my lunch now!\" Write the number of this student's lost thing and explain your choice.", "Thing 1. It is a lunch box. The student's food is in it.", 3, (1, "Yalnız 1 numarayı ya da 'lunch box' adını yazıp nedenini açıklamayan cevap 1 puan alır."))])
oy(2, "KG8", [(None, None, None, "="),
  ("Ayşe says, \"I want to do experiments, and then I want to eat a sandwich.\" Write the numbers of the two places she needs, in the correct order.", "First 3 (the lab), then 2 (the canteen).", 3, (1, "İki yeri doğru bulup sırasını ters yazan ya da yalnız birini bulan cevap 1 puan alır.")),
  ("Write one sentence about what students can do in place 4.", "You can sing songs. / Students can play the guitar in the music room.", 2, (1, "Müzikle ilgili sözcüğü (\"guitar\", \"songs\") yazıp cümle kurmayan cevap 1 puan alır."))])
oy(3, "KG14", [(None, None, None, "="), (None, None, None, "="),
  ("Azra is from Azerbaijan, and Luis is from Mexico. Write one sentence about the nationality of each student.", "Azra is Azerbaijani. Luis is Mexican.", 4, (2, "Yalnız bir öğrencinin milliyetini doğru yazan ya da iki milliyeti cümle kurmadan yazan cevap 2 puan alır."))])
oy(4, "KG8", [("Write the names of three things in the photos.", None, None, "="), (None, None, None, "="),
  ("The class has money for only one more thing. Choose one thing for the Republic Day party and write your reason in one sentence.", "I choose a big Turkish flag because it is Republic Day. (Bayrama uygun her eşya ve neden kabul edilir.)", 3, (1, "Uygun bir eşya yazıp nedenini açıklamayan cevap 1 puan alır."))],
  kok="The students of 5/B bring things to class for the Republic Day party. The photos show these six things.")
oy(5, "KG15", [("Write the jobs of person I and person III.", None, None, "="), ("Write one sentence about person IV. Use a word for his job.", None, None, "="),
  ("Hans feels ill in the Maths lesson. Write the number of the person he should see and explain why.", "Person III (Ms. Uz). She helps sick students. / She is in the health room.", 3, (1, "Yalnız III numarasını ya da Ms. Uz adını yazıp nedenini açıklamayan cevap 1 puan alır."))])
