import sys, os; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import *
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v814", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.4/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
KL = "ITA814/T02"; g = KOK / KL / "gorseller"; g.mkdir(parents=True, exist_ok=True)
os.environ["VK_SVG"] = "0"
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"
S = []
KZ = ("İTA.8.1.4", "Mustafa Kemal'in Askerlik Hayatı ve Kişilik Özellikleri")
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt


# 1 K2 çıkarma sahnesi V10 · kolay
s = V.V10()
S.append(Q(1, "görselli", "kolay", "resim",
 "Yukarıdaki görselde 25 Nisan 1915'te düşman kuvvetlerinin Gelibolu Yarımadası'na çıkarma yapması canlandırılmıştır. 19. Tümen Komutanı Mustafa Kemal, düşmanın Arıburnu'na çıktığını öğrenince üst komutanlıktan emir beklemeden birliklerinin bir bölümüyle hızla bölgeye gitti ve düşmanın ilerleyişini durdurdu.\n\n"
 "<b>Bu davranış Mustafa Kemal'in hangi kişilik özelliğini en açık biçimde gösterir?</b>",
 ["Kritik anlarda sorumluluk alıp hızlı ve isabetli kararlar verebilmesi", "Her konuda üstlerinden emir gelmesini beklemesi",
  "Savaş alanından uzak durmayı tercih etmesi", "Kararlarını uzun süre erteleyip başkalarına bırakması"],
 "A", "Emir beklemeden doğru zamanda harekete geçmek inisiyatif ve sorumluluk almaktır.", "Emir beklemeden hızla bölgeye gitti → inisiyatif.", "Cevap: sorumluluk alıp hızlı karar verme.",
 {"B": "Emir beklememiştir.", "C": "Bizzat bölgeye gitmiştir.", "D": "Hemen karar vermiştir."},
 beceri="ilişkilendirme", mantik="K2", gorsel=kay(s, 1), cizim=ciz("sahne", "Kıyıda top ve asker, denizde savaş gemileri ve çıkarma kayıkları.", "Claude (vektorkit)")))

# 2 Tip3d belge V18 · orta
s = V.V18(); r0, r1 = s.etiket_alanlari[0], s.etiket_alanlari[1]
s.ekle(I.yazi(*r0, "Yıldırım Orduları Grubu Komutanlığından (Kasım 1918)", 34, kalin=True))
s.ekle(I.yazi(*r1, "İskenderun'un İngilizlere teslim edilmesi ateşkes şartlarına uygun değildir. Bu şehri teslim etmek için emir veremem. Bu konuda gereken önlemleri alacağım.\n\nMustafa Kemal\n(Sadeleştirilmiş özet)", 52))
S.append(Q(2, "görselli", "orta", "resim",
 "Mondros Ateşkes Antlaşması'ndan sonra İngilizler, Osmanlı Devleti'nden İskenderun'u kendilerine teslim etmesini istedi. Yukarıda Yıldırım Orduları Grubu Komutanı Mustafa Kemal'in bu konuda İstanbul hükûmetine gönderdiği telgrafın sadeleştirilmiş bir özeti verilmiştir.\n\n"
 "<b>Bu belge, Mustafa Kemal ile ilgili aşağıdaki yargılardan hangisini destekleyen bir kanıttır?</b>",
 ["Vatan topraklarının korunması konusunda hassas ve kararlı davrandığı", "İtilaf Devletleri'nin bütün isteklerini kabul ettiği",
  "Ateşkes şartlarını hiç incelemediği", "Askerlik görevini bırakmayı düşündüğü"],
 "A", "Şehri teslim etmeyi reddetmesi vatan topraklarını koruma kararlılığıdır.", "Teslim etmeyeceğim + önlem alacağım → kararlılık.", "Cevap: vatan topraklarını korumada kararlı.",
 {"B": "Teslimi reddetmiştir.", "C": "Ateşkes şartlarına dayanarak itiraz etmiştir.", "D": "Görevinin başındadır."},
 beceri="kanıt değerlendirme", mantik="Tip3d", gorsel=kay(s, 2), cizim=ciz("belge", "Telgraf kâğıdı; başlıkta komutanlık, gövdede sadeleştirilmiş metin.", "Claude (vektorkit)")))

# 3 K8 zaman şeridi ? · kolay
b, hh = G.zaman([("1909", "Hareket Ordusu'nun kurmay başkanı oldu."), ("1911", "Trablusgarp'ta İtalyanlara karşı savaştı."), ("1913", "Sofya'ya askerî ataşe olarak atandı."),
                 ("1915", "?"), ("1916", "Kafkas Cephesi'ne atandı."), ("1917", "Suriye'de 7. Ordu komutanı oldu.")])
G.save(g / "3.svg", b, hh)
S.append(Q(3, "görselli", "kolay", "şema",
 "Yukarıdaki zaman şeridinde Mustafa Kemal'in askerlik hayatına ait bazı gelişmeler verilmiş, 1915 yılındaki gelişme “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılmalıdır?</b>",
 ["Çanakkale Cephesi'nde düşmanın ilerleyişini durdurdu.", "Muş ve Bitlis'i Ruslardan geri aldı.", "Balkan Savaşları'nda Gelibolu'da görev aldı.", "Yıldırım Orduları Grubu Komutanı oldu."],
 "A", "1915 Çanakkale Savaşları'nın yılıdır.", "1915 → Çanakkale.", "Cevap: Çanakkale.",
 {"B": "1916.", "C": "1912-1913.", "D": "1918."},
 beceri="kronoloji", mantik="K8", gorsel="gorseller/3.svg", cizim=ciz("zaman şeridi", "Altı yıl, biri '?'.")))

# 4 K1 öncüllü Falkenhayn · orta
S.append(Q(4, "öncüllü", "orta", "metin",
 "Mustafa Kemal, 1917'de Suriye'de 7. Ordu komutanı iken Alman komutan Falkenhayn'ın Türk kuvvetlerini Almanya'nın çıkarlarına göre yönetmek istemesine karşı çıktı. "
 "Durumu ve yapılması gerekenleri açıkça anlatan raporlar yazdı. Görüşleri dikkate alınmayınca görevinden istifa etti.\n\n"
 "Bu metne göre Mustafa Kemal ile ilgili\nI. Açık sözlüdür.\nII. Vatanın çıkarlarını her şeyin üstünde tutmuştur.\nIII. Askerî konulardaki görüşlerini dile getirmekten çekinmemiştir.\n\n<b>yargılarından hangilerine ulaşılabilir?</b>",
 ["Yalnız I", "I ve II", "II ve III", "I, II ve III"],
 "D", "Açık raporlar, Türk kuvvetlerini koruma çabası ve istifa üç yargıyı da destekler.", "I ✓ (açıkça anlatan raporlar), II ✓ (Alman çıkarına karşı çıkma), III ✓.", "Cevap I, II ve III.",
 {"A": "II ve III de metinde vardır.", "B": "III de metinde vardır.", "C": "I de metinde vardır."},
 beceri="çıkarım", mantik="K1", kok_tipi="öncüllü"))

# 5 S1 görev yerleri zaman çubukları · orta
fig, ax = plt.subplots(figsize=(5.8, 3.2), dpi=280)
sat = [("Trablusgarp", 1911.8, 1912.8), ("Balkan Savaşları", 1912.8, 1913.7), ("Sofya (ataşe)", 1913.8, 1915.05), ("Çanakkale", 1915.1, 1915.95),
       ("Kafkas", 1916.1, 1917.1), ("Suriye-Filistin", 1917.4, 1918.9)]
for i, (ad, a, e) in enumerate(sat): ax.barh(len(sat) - 1 - i, e - a, left=a, color="#b5523b" if ad != "Sofya (ataşe)" else "#5b7db1", height=0.55)
ax.set_yticks(range(len(sat))); ax.set_yticklabels([s_[0] for s_ in sat][::-1], fontsize=10)
ax.set_xticks(range(1911, 1920)); ax.tick_params(axis="x", labelsize=9); ax.set_xlim(1910.8, 1919.2); ax.grid(axis="x", color="#ddd"); ax.set_axisbelow(True)
ax.set_title("Mustafa Kemal'in görev yerleri (1911-1918)", fontsize=11); [ax.spines[k].set_visible(False) for k in ("top", "right")]
fig.savefig(g / "5.png", bbox_inches="tight"); plt.close(fig)
S.append(Q(5, "grafikli", "orta", "grafik",
 "Yukarıdaki grafikte Mustafa Kemal'in 1911-1918 yılları arasında görev yaptığı yerler ve bu görevlerin yaklaşık süreleri gösterilmiştir.\n\n<b>Grafiğe göre Mustafa Kemal ile ilgili aşağıdakilerden hangisi söylenebilir?</b>",
 ["Farklı bölgelerdeki cephelerde görev alarak geniş bir savaş tecrübesi kazanmıştır.", "Askerlik hayatı boyunca yalnızca tek bir cephede görev yapmıştır.",
  "Çanakkale'deki görevinden önce Kafkas Cephesi'nde bulunmuştur.", "Sofya'daki görevi Trablusgarp Savaşı'ndan önce başlamıştır."],
 "A", "Grafikte Afrika'dan Balkanlara, Çanakkale'den Kafkasya'ya ve Suriye'ye uzanan farklı görev yerleri vardır.", "Altı farklı görev yeri → geniş tecrübe.", "Cevap: geniş savaş tecrübesi.",
 {"B": "Altı farklı görev yeri vardır.", "C": "Kafkas, Çanakkale'den sonradır.", "D": "Sofya, Trablusgarp'tan sonradır."},
 beceri="grafik yorumlama", mantik="S1", gorsel="gorseller/5.png", cizim=ciz("yatay çubuk grafik", "Görev yerleri ve yaklaşık süreleri.", "matplotlib")))

# 6 K13 öğrenci balonları V11 · orta
b, hh = G.kartlar([("Emre", "Mustafa Kemal, Kafkas Cephesi'nde İtalyanlara karşı savaştı.", 2), ("Elif", "Mustafa Kemal, Kafkas Cephesi'nde Muş ve Bitlis'i geri aldı.", 1),
                   ("Can", "Mustafa Kemal, Kafkas Cephesi'nde ağır kış şartlarında görev yaptı.", 0)])
G.save(g / "6.svg", b, hh)
S.append(Q(6, "görselli", "orta", "şema",
 "Emre, Elif ve Can, Mustafa Kemal'in Kafkas Cephesi'ndeki görevi ile ilgili yukarıdaki görüşleri dile getirmiştir.\n\n<b>Hangi öğrencilerin görüşü doğrudur?</b>",
 ["Yalnız Emre", "Emre ve Elif", "Elif ve Can", "Emre, Elif ve Can"],
 "C", "Kafkas Cephesi'nde Ruslara karşı savaşılmış, Muş ve Bitlis geri alınmıştır; cephede ağır kış şartları vardı.", "Emre ✗ (Ruslar), Elif ✓, Can ✓.", "Cevap Elif ve Can.",
 {"A": "Emre'nin görüşü yanlıştır.", "B": "Emre'nin görüşü yanlıştır.", "D": "Emre'nin görüşü yanlıştır."},
 beceri="görüş değerlendirme", mantik="K13", gorsel="gorseller/6.svg", cizim=ciz("öğrenci kartları", "Üç öğrenci görüşü.")))

# 7 Tip3c Hareket Ordusu · orta
S.append(Q(7, "bağlam", "orta", "metin",
 "1909'da İstanbul'da meşrutiyet yönetimine karşı 31 Mart Olayı çıktı. Ayaklanmayı bastırmak için Selanik'ten yola çıkan orduya “Hareket Ordusu” adını veren kişi, bu ordunun kurmay başkanı Mustafa Kemal'di. Ordu İstanbul'a girerek ayaklanmayı bastırdı.\n\n"
 "<b>Mustafa Kemal'in bu orduda görev almasının temel nedeni aşağıdakilerden hangisidir?</b>",
 ["Meşrutiyet yönetimini ve hürriyet ortamını korumaya önem vermesi", "Padişahın yetkilerinin artırılmasını istemesi",
  "Askerliği bırakıp siyasete atılmak istemesi", "İstanbul'daki ayaklanmayı desteklemesi"],
 "A", "Ayaklanma meşrutiyete karşıdır; onu bastıran orduda görev almak meşrutiyeti korumaktır.", "Meşrutiyete karşı ayaklanma → bastırma → meşrutiyeti koruma.", "Cevap: meşrutiyeti koruma.",
 {"B": "Meşrutiyet padişahın yetkilerini sınırlar.", "C": "Askerliğe devam etmiştir.", "D": "Ayaklanmayı bastırmıştır."},
 beceri="neden-sonuç", mantik="Tip3c", baglam=True))

# 8 K12 ağaç Y-D-D · kolay
b, hh = G.agac(["Mustafa Kemal, Çanakkale Savaşları sırasında Sofya'da görev yapmaktaydı.", "Mustafa Kemal, Çanakkale'de Anafartalar Grubu Komutanı olarak görev yapmıştır.",
                "Mustafa Kemal, Trablusgarp'a gazeteci kimliğiyle gitmiştir."])
G.save(g / "8.svg", b, hh)
S.append(Q(8, "görselli", "kolay", "şema",
 "Yukarıdaki etkinlikte her ifade doğru (D) ya da yanlış (Y) olarak değerlendirilip oklar izlenerek bir çıkışa ulaşılmaktadır.\n\n<b>Bütün ifadeleri doğru değerlendiren bir öğrenci hangi çıkışa ulaşır?</b>",
 ["3", "5", "6", "7"], "B", "Mustafa Kemal Çanakkale'de cephedeydi; Anafartalar Grubu Komutanı olmuştur; Trablusgarp'a gazeteci kimliğiyle gitmiştir.", "Y → D → D.", "Cevap 5. çıkış.",
 {"A": "Y1 doğru, Y2 yanlış sanılmış.", "C": "Y3 yanlış sanılmış.", "D": "Y2 yanlış sanılmış."},
 beceri="bilgi değerlendirme", mantik="K12", gorsel="gorseller/8.svg", cizim=ciz("D/Y ağacı", "Üç yargı, sekiz çıkış.")))

# 9 K9 D/Y dizisi · zor
b, hh = G.numarali("Zeynep'in notları: 1918 yılı", ["Mondros Ateşkesi'nden sonra Yıldırım Orduları Grubu Komutanı oldu.", "Halep'in kuzeyinde bir savunma hattı kurdu.",
                   "Ateşkesten sonra Trablusgarp'a giderek yeni bir cephe açtı.", "13 Kasım 1918'de İstanbul'a döndüğünde limanda İtilaf donanmasını gördü."])
G.save(g / "9.svg", b, hh)
S.append(Q(9, "görselli", "zor", "şema",
 "Zeynep, Mustafa Kemal'in 1918 yılındaki görevleriyle ilgili yukarıdaki notları almıştır.\n\n<b>Notları sırasıyla doğru (D) ya da yanlış (Y) olarak değerlendiren bir öğrenci aşağıdakilerden hangisine ulaşır?</b>",
 ["D, D, Y, D", "D, Y, D, D", "Y, D, Y, D", "D, D, D, Y"],
 "A", "Mustafa Kemal Yıldırım Orduları komutanı olmuş, Halep'in kuzeyinde savunma hattı kurmuş ve İstanbul'a dönmüştür; Trablusgarp 1912'de kaybedilmişti.", "1 D, 2 D, 3 Y, 4 D.", "Cevap D, D, Y, D.",
 {"B": "2 ve 3 ters değerlendirilmiş.", "C": "1 yanlış sanılmış.", "D": "3 ve 4 ters değerlendirilmiş."},
 beceri="bilgi değerlendirme", mantik="K9", gorsel="gorseller/9.svg", cizim=ciz("numaralı not kartı", "1–4 not.")))

# 10 K4 olumsuz uzun şıklı · kolay
S.append(Q(10, "uzun şıklı", "kolay", "metin",
 "Mustafa Kemal, askerlik hayatı boyunca mesleğinde kendini sürekli geliştirmeye önem vermiştir.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in mesleğinde kendini geliştirmeye önem verdiğini gösteren faaliyetler arasında gösterilemez?</b>",
 ["Askerlikle ilgili yabancı kitapları Türkçeye çevirerek subayların eğitimine katkı sağlaması",
  "1910'da Fransa'daki Pikardi manevralarına katılarak Avrupa ordularını yerinde gözlemlemesi",
  "Gittiği cephelerde edindiği tecrübeleri değerlendirerek sonraki görevlerinde bunlardan yararlanması",
  "Görev yaptığı cephelerde savaş planlarını hazırlama işini tamamen başkalarına bırakması"],
 "D", "Plan işini başkalarına bırakmak kendini geliştirmeyle çelişir; Mustafa Kemal planları bizzat hazırlamıştır.", "D kendini geliştirmeye aykırıdır.", "Cevap: planları başkalarına bırakması.",
 {"A": "Çeviriler kendini geliştirmedir.", "B": "Manevraları gözlemlemek kendini geliştirmedir.", "C": "Tecrübeden yararlanmak kendini geliştirmedir."},
 beceri="bilgi değerlendirme", mantik="K4", kok_tipi="olumsuz"))

# 11 H1 numaralı cümleler · kolay
S.append(Q(11, "bağlam", "kolay", "metin",
 "Ali'nin Kafkas Cephesi ile ilgili hazırladığı yazı şöyledir:\n"
 "(I) Mustafa Kemal 1916'da Kafkas Cephesi'ne atandı. (II) Muş ve Bitlis Ruslardan geri alındı. (III) Bu başarı, Türk tarihinin en parlak zaferidir. "
 "(IV) Cephedeki askerler soğuk ve salgın hastalıklarla da mücadele etti.\n\n<b>Bu yazıdaki numaralanmış cümlelerden hangisi kişisel yorum içermektedir?</b>",
 ["I", "II", "III", "IV"],
 "C", "“En parlak zafer” değerlendirme bildirir.", "III yorum; diğerleri kanıtlanabilir bilgi.", "Cevap III.",
 {"A": "Atama belgelenebilir.", "B": "Olay belgelenebilir.", "D": "Cephe koşulları belgelenebilir."},
 beceri="bilgi-yorum ayırt etme", mantik="H1", baglam=True))

# 12 Tip3k analoji Conkbayırı · zor
S.append(Q(12, "uzun şıklı", "zor", "metin",
 "Mustafa Kemal, 10 Ağustos 1915'te Conkbayırı'nda yapılan saldırıyı askerlerinin en önünde bizzat yönetti. Bu sırada göğsüne isabet eden şarapnel parçası cebindeki saate çarptı. Askerler, komutanlarını aralarında görünce daha büyük bir azimle savaştı.\n\n"
 "<b>Aşağıdakilerden hangisi Mustafa Kemal'in bu tutumuna en çok benzemektedir?</b>",
 ["Bir takım kaptanının, zor bir maçta sahada en çok mücadele eden oyuncu olarak arkadaşlarına örnek olması",
  "Bir takım kaptanının, maçın zorlaştığını görünce oyundan çıkıp maçı kenardan izlemeyi tercih etmesi",
  "Bir öğrencinin, sınıf projesinde arkadaşlarına görev verip kendisinin hiçbir işe katılmaması",
  "Bir kulüp başkanının, etkinlik günü kulübe gelmeyip yalnızca sonuçları telefonla öğrenmesi"],
 "A", "Liderin zor anda en önde olarak örnek olması.", "En önde bizzat yönetme = örnek olan kaptan.", "Cevap: örnek olan kaptan.",
 {"B": "Zor anda geri çekilme.", "C": "Kendisi katılmıyor.", "D": "Sahada yok."},
 beceri="benzerlik kurma", mantik="Tip3k"))

# 13 K5 Venn Arıburnu – Anafartalar · zor
b, hh = G.venn("Arıburnu", "Anafartalar", ["25 Nisan 1915", "19. Tümen komutanı"], ["?"], ["Ağustos 1915", "Anafartalar Grubu Komutanı"])
G.save(g / "13.svg", b, hh)
S.append(Q(13, "görselli", "zor", "şema",
 "Yukarıdaki şemada Mustafa Kemal'in görev aldığı iki muharebeye ait bazı bilgiler verilmiş, iki muharebenin ortak özelliği “?” ile boş bırakılmıştır.\n\n<b>“?” yerine aşağıdakilerden hangisi yazılabilir?</b>",
 ["Çanakkale Cephesi'nde Mustafa Kemal'in komutasında kazanılan başarılar olması", "Ruslara karşı yapılan muharebeler olması",
  "Mustafa Kemal'in general rütbesindeyken yönettiği muharebeler olması", "Osmanlı Devleti'nin yenilgisiyle sonuçlanan muharebeler olması"],
 "A", "İki muharebe de Çanakkale'de Mustafa Kemal'in komutasında kazanılmıştır.", "Ortak: Çanakkale + Mustafa Kemal'in başarıları.", "Cevap: Çanakkale başarıları.",
 {"B": "İtilaf Devletleri'ne karşıdır.", "C": "Generallik 1916'dadır.", "D": "İki muharebede de düşman durdurulmuştur."},
 beceri="karşılaştırma", mantik="K5", gorsel="gorseller/13.svg", cizim=ciz("Venn şeması", "İki küme, ortak alan '?'.")))

# 14 K6 kişilik-olay eşleştirme · zor
b, hh = G.eslestir([("I", "Kararlılık"), ("II", "İleri görüşlülük"), ("III", "Teşkilatçılık"), ("IV", "Açık sözlülük")],
                   [("a", "Almanya'nın savaşı kaybedeceğini önceden görmesi"), ("b", "Trablusgarp'ta yerel halkı örgütlemesi"),
                    ("c", "Arıburnu'nda “ölmeyi emrediyorum” demesi"), ("d", "Alman komutanın yanlış kararlarını raporlarında eleştirmesi")], "Kişilik özelliği", "Olay")
G.save(g / "14.svg", b, hh)
S.append(Q(14, "görselli", "zor", "şema",
 "Yukarıda Mustafa Kemal'in bazı kişilik özellikleri ile askerlik hayatından bazı olaylar karışık olarak verilmiştir.\n\n<b>Kişilik özellikleri ile olaylar doğru eşleştirildiğinde aşağıdakilerden hangisi elde edilir?</b>",
 ["I-c, II-a, III-b, IV-d", "I-a, II-c, III-b, IV-d", "I-c, II-a, III-d, IV-b", "I-b, II-a, III-c, IV-d"],
 "A", "Ölmeyi emretmek kararlılık, Almanya'nın yenilgisini öngörmek ileri görüşlülük, halkı örgütlemek teşkilatçılık, eleştirileri açıkça yazmak açık sözlülüktür.", "I-c, II-a, III-b, IV-d.", "Cevap I-c, II-a, III-b, IV-d.",
 {"B": "Kararlılık ile ileri görüşlülük karıştırılmış.", "C": "Teşkilatçılık ile açık sözlülük karıştırılmış.", "D": "Kararlılık ile teşkilatçılık karıştırılmış."},
 beceri="ilişkilendirme", mantik="K6", gorsel="gorseller/14.svg", cizim=ciz("eşleştirme tablosu", "Dört kişilik özelliği, dört olay.")))

for n, hd in [(2, "B"), (9, "B"), (5, "C"), (12, "C"), (7, "D"), (14, "D")]: tasi(S[n - 1], hd)
set_yaz(KL, KZ[0], KZ[1], 2, S, eski=True)
