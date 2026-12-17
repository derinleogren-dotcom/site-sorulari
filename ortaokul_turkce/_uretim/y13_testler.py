"""T.Y.5.13 · Yazısını zenginleştirecek biçimde söz varlığını kullanabilme · Test 01 (20) + Test 02 (20) + Test 03 (10).
Süreç bileşenleri: a) kullanacağı söz varlığı unsurlarını belirler, b) bağlama uygun şekilde yazısında kullanır (deyim, ikileme, atasözü, duyu sözcükleri, eş/yakın anlamlı sözcükler).
Görseller: gorseller/turkce/5/T.Y.5.13/sahneler.py. Kullanım: python3 y13_testler.py [1 2 3]"""
import sys, json, os, re
sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen"); sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from havuz import Q, yaz
from gorsel_bag import bagla, cizim
from dengele5 import dengele5
from harf_duzelt import duzelt

KAZ = ("T.Y.5.13", "Yazısını zenginleştirecek biçimde söz varlığını kullanabilme")
H = "1. Tema Oyun Dünyası · 1-6. hafta (14 Eylül-23 Ekim 2026) · yazıda söz varlığı"
KOK = "/mnt/project-files/ortaokul_turkce/5_sinif/T.Y.5.13/"
GK = "/mnt/project-files/gorseller/turkce/5/T.Y.5.13/"
ETIKETLI = {"V07": None, "V11": None, "V12": None}
TARIF = {
 "V01": "Okul bahçesinde konfeti; Can kürsüde gülerek kupayı havaya kaldırmış; Zeynep ve Emre izliyor.",
 "V02": "Salonda yerde kırılmış vazo ve dökülen su; Ali olduğu yerde kalakalmış; masanın yanında annesi.",
 "V03": "Yatak odası: çalar saat; Defne sırt çantasıyla hızla odadan çıkıyor, hız çizgileri.",
 "V04": "Elif masada büyüteçle yapboz parçalarını inceliyor; köşedeki yuvarlak büyütmede tek bir yapboz parçası.",
 "V05": "Koşu pistinde bitiş çizgisinde iki büklüm, ter içinde, soluk soluğa Can; elinde kronometre tutan öğretmen.",
 "V06": "Balkon: kara bulutlar, yağmur başlıyor; ipte dört çamaşır; Zeynep yukarı, çamaşırlara bakıyor; yerde sepet.",
 "V07": "İki resim, park: 1 Emre komşunun köpeğinin mama kabının başında eğilmiş; 2 Emre sulama kabıyla çiçek saksılarını suluyor.",
 "V08": "Ormanda taşların arasından akan dere; Ali eğilmiş, suya bakıyor.",
 "V09": "Gece: duvar saati geç saati gösteriyor; Emre masada kitap yığını ve kâğıtlarla çalışıyor; masa lambası yanıyor.",
 "V10": "Kış akşamı: sobanın üstünde kestaneler, buhar; sandalyede dede; Defne ve Can sobanın yanında ısınıyor.",
 "V11": "İki resim: 1 dede, sopalara bağlanmış dimdik ince fidanı gösteriyor; 2 Ali, eğri büyümüş yaşlı ağacın önünde eğilmiş, yorgun.",
 "V12": "İki resim: 1 Ali tek başına iple ağır kütüğü çekemiyor; 2 beş arkadaş ipi birlikte çekiyor, kütük kımıldıyor.",
 "V13": "Pazar yeri: kırmızı, turuncu ve yeşil meyve tezgâhları; satıcı bağırıyor (ses dalgaları); dumanı tüten simit tablası; Elif ve annesi.",
 "G01": "Sütun grafik, 5-A sınıfındaki öğrenci yazılarında kullanılan söz varlığı unsurları: deyim 24, ikileme 18, pekiştirme 10, atasözü 6.",
 "G02": "Sütun grafik, \"Pazar Yeri\" yazılarında kullanılan duyu sözcükleri: görme 15, işitme 9, koklama 6, tatma 4, dokunma 2.",
}

def _bar(ad, e, d, baslik, ymax, renk, ylab):
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    plt.rcParams["font.family"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(8, 4.5), dpi=300)
    ax.bar(e, d, color=renk, edgecolor="#3A3A3A", linewidth=1.5)
    for i, x in enumerate(d): ax.text(i, x + ymax * 0.015, str(x), ha="center", fontsize=12, fontweight="bold")
    ax.set_ylabel(ylab); ax.set_ylim(0, ymax); ax.grid(axis="y", color="#E6E8EB"); ax.set_axisbelow(True)
    ax.set_title(baslik, fontweight="bold"); ax.spines[["top", "right"]].set_visible(False); plt.xticks(fontsize=10)
    fig.tight_layout(); fig.savefig(GK + f"T5_Y13_{ad}.png", facecolor="white"); plt.close(fig)

def grafikler():
    _bar("G01", ["Deyim", "İkileme", "Pekiştirme", "Atasözü"], [24, 18, 10, 6], "Yazılarda kullanılan söz varlığı unsurları", 28, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8"], "Kullanım sayısı")
    _bar("G02", ["Görme", "İşitme", "Koklama", "Tatma", "Dokunma"], [15, 9, 6, 4, 2], "\"Pazar Yeri\" yazılarındaki duyu sözcükleri", 18, ["#4A7FC1", "#6BAA5A", "#F29E4C", "#8A6BB8", "#D9644A"], "Kullanım sayısı")
grafikler()

def kur(set_no):
    SET = KOK + f"test{set_no:02d}"
    def V(v):
        c = cizim("T.Y.5.13", v, TARIF[v])
        if v[0] == "G": c.update(tur="grafik", cizen="matplotlib")
        return {"gorsel": bagla("T.Y.5.13", v, SET, etiket=(v in ETIKETLI), adlar=ETIKETLI.get(v)), "cizim": c}
    return SET, V

D01 = "Okulda yapılan bilgi yarışmasının sonunda birinci olarak Can'ın adı okundu. Resim, o anı göstermektedir. Zeynep bu anı anlatan bir yazı yazacak."
D02 = "Ali salonda top oynarken resimdeki durum yaşandı. Kaan, bu olayı anlatan bir öykü yazıyor."
D03 = "Defne sabah alarmı duymamış, uyandığında okul servisinin kalkmasına çok az zaman kalmıştı. Resim, Defne'nin o anını göstermektedir."
D04 = "Elif, bin parçalık yapbozunu tamamlamak için her parçayı büyüteçle tek tek inceliyor. Elif'in arkadaşı Selin bu durumu anlatan bir yazı yazacak."
D05 = "Can, okulun koşu yarışını yeni bitirmiş. Resim, bitiş çizgisindeki anı göstermektedir."
D06 = "Zeynep balkondayken gökyüzünü kara bulutlar kapladı ve ilk damlalar düşmeye başladı. İpte asılı çamaşırlar henüz kurumamıştı."
D07 = "Emre'nin komşusu bir haftalığına tatile gitti ve köpeğini, çiçeklerini Emre'ye emanet etti. Resimler, Emre'nin o hafta yaptıklarını göstermektedir."
D08 = "Ali, ailesiyle gittiği ormanda resimdeki dereyi gördü ve bu yeri anlatan bir yazı yazacak."
D09 = "Emre, ertesi gün yapılacak sınava hazırlanıyor. Resim, Emre'nin o geceki durumunu göstermektedir."
D10 = "Defne, kış tatilinde dedesinin evinde geçirdiği bir akşamı anlatan bir yazı yazacak. Resim, o akşamı göstermektedir."
D11 = "Ali, dedesinin bahçesinde iki ağaç gördü. Resimler, bu iki ağacı göstermektedir."
D12 = "Resimler, okul bahçesindeki ağır bir kütüğün taşınmasını göstermektedir."
D13 = "Elif, annesiyle cumartesi günü gittiği pazar yerini anlatan bir yazı yazacak. Resim, pazar yerini göstermektedir."
G1 = "Türkçe öğretmeni, 5-A sınıfındaki öğrencilerin yazdığı \"Oyun Dünyam\" konulu yazıları inceledi ve yazılarda kullanılan söz varlığı unsurlarını saydı. Sonuçlar grafikte verilmiştir."
G2 = "Türkçe öğretmeni, öğrencilerin yazdığı \"Pazar Yeri\" konulu yazılarda kullanılan duyu sözcüklerini, seslendikleri duyuya göre saydı. Sonuçlar grafikte verilmiştir."


def test01():
    SET, V = kur(1); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D01 + "\n\n<b>Zeynep, Can'ın o anki duygusunu anlatmak için aşağıdaki deyimlerden hangisini kullanmalıdır?</b>",
      ["Ağzı kulaklarına varmak", "Taş kesilmek", "Etekleri tutuşmak", "Burnundan solumak"], "A",
      "Yazıda duyguyu güçlü anlatmak için duruma uygun deyim seçilir.", "Can birinci olmuş, kupayı gülerek havaya kaldırmıştır; \"ağzı kulaklarına varmak\" çok sevinmek demektir.", "Uygun deyim A'dır.",
      {"B": "Karıştırılan kavram: şaşkınlıktan donup kalmayı anlatır.", "C": "Karıştırılan kavram: çok telaşlanmayı anlatır.", "D": "Karıştırılan kavram: çok yorulmayı ya da öfkelenmeyi anlatır."}, beceri="deyim seçme", mantik="K2 söz belirleme", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D01 + "\n\nZeynep'in yazısından: \"Müdürümüz birincinin adını açıkladığında Can bir an inanamadı. Sonra kupayı alıp havaya kaldırdı; ________.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilirse yazı en çok zenginleşir?</b>",
      ["ağzı kulaklarına vardı", "çok mutlu oldu", "kupayı tuttu", "yüzü bembeyaz kesildi"], "A",
      "Deyimler, düz anlatımı daha canlı ve etkili kılar.", "\"Çok mutlu oldu\" düz bir anlatımdır; \"ağzı kulaklarına vardı\" aynı duyguyu canlı bir deyimle anlatır. \"Yüzü bembeyaz kesildi\" korkuyu anlatır, resimle uyuşmaz.", "Doğru cevap A'dır.",
      {"B": "Doğru ama ilgisiz: anlamı uygun ama yazıyı zenginleştirmez.", "C": "Doğru ama ilgisiz: duyguyu anlatmaz.", "D": "Ters ilişki: korku ya da şaşkınlık anlatır."}, beceri="deyim kullanma", mantik="K8 boşluk doldurma", **V("V01")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D02 + "\n\n<b>Kaan, vazo kırıldığı andaki Ali'yi anlatmak için aşağıdaki deyimlerden hangisini kullanmalıdır?</b>",
      ["Taş kesilmek", "Ağzı kulaklarına varmak", "Elini çabuk tutmak", "Göz kulak olmak"], "A",
      "Deyim, anlatılan durumla anlam bakımından uyumlu olmalıdır.", "Vazo kırılmış, Ali olduğu yerde hareketsiz kalakalmıştır; \"taş kesilmek\" şaşkınlıktan donup kalmaktır.", "Uygun deyim A'dır.",
      {"B": "Ters ilişki: sevinci anlatır.", "C": "Karıştırılan kavram: acele etmeyi anlatır.", "D": "Karıştırılan kavram: bir şeyi korumayı anlatır."}, beceri="deyim seçme", mantik="K2 söz belirleme", **V("V02")))
    S.append(Q("Z", ["görselli", "metin", "olumsuz"], "resim", D02 + "\n\n<b>Kaan'ın öyküsündeki cümlelerden hangisinde söz varlığı unsuru resimdeki duruma <u>uygun kullanılmamıştır</u>?</b>",
      ["Vazonun paramparça olduğunu görünce Ali'nin ağzı kulaklarına vardı.", "Vazo yere düşünce Ali olduğu yerde taş kesildi.", "Annesini kapıda görünce Ali'nin yüreği ağzına geldi.", "Yerdeki su damla damla halıya yayılıyordu."], "A",
      "Söz varlığı unsurları bağlama uygun kullanılırsa yazıyı zenginleştirir; bağlama uymayan kullanım anlamı bozar.", "Vazonun kırılması sevinilecek bir durum değildir; \"ağzı kulaklarına varmak\" çok sevinmek demektir. Taş kesilmek, yüreği ağzına gelmek ve \"damla damla\" duruma uygundur.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: şaşkınlığı doğru anlatır.", "C": "Doğru görünen yanlış sanma: korkuyu doğru anlatır.", "D": "Doğru görünen yanlış sanma: ikileme suyun yayılışını anlatır."}, beceri="bağlama uygunluk", mantik="K3 olumsuz", **V("V02")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", D03 + "\n\n<b>Defne'nin durumunu anlatan deyim ve bu deyimin anlamı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Etekleri tutuşmak · çok telaşlanmak", "Etekleri tutuşmak · çok sevinmek", "Kılı kırk yarmak · çok acele etmek", "Taş kesilmek · çok telaşlanmak"], "A",
      "Deyim seçilirken hem durum hem deyimin anlamı dikkate alınır.", "Defne geç kalmıştır, çantasını kapıp hızla çıkmaktadır; \"etekleri tutuşmak\" çok telaşlanmak demektir.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: deyim doğru, anlamı yanlıştır.", "C": "Karıştırılan kavram: kılı kırk yarmak çok titiz davranmaktır.", "D": "Karıştırılan kavram: taş kesilmek donup kalmaktır."}, beceri="deyim–anlam", mantik="K5 çok sütunlu", **V("V03")))
    S.append(Q("K", ["görselli", "metin", "D/Y"], "resim", D04 + "\n\nSelin'in yazısıyla ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. \"Elif yapbozu tamamlarken kılı kırk yarıyor.\" cümlesi resme uygundur.\n2. \"Kılı kırk yarmak\" deyimi çok titiz, dikkatli davranmayı anlatır.\n3. Bu deyim bir işi aceleyle, özensiz yapmayı anlatır.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - Y - D", "D - D - Y", "Y - D - Y", "D - D - D"], "B",
      "Deyim, anlamına uygun bir bağlamda kullanılmalıdır.", "Elif her parçayı büyüteçle incelemektedir; bu titizliktir (1 D). Deyim çok titiz davranmak demektir (2 D); acele ve özensizlik anlatmaz (3 Y).", "Doğru sıra D - D - Y'dir.",
      {"A": "Ters ilişki: 2 doğru, 3 yanlıştır.", "C": "Ters ilişki: 1 doğrudur.", "D": "Ters ilişki: 3 yanlıştır."}, beceri="deyim–anlam", mantik="K9 D/Y", sabit_sira=True, **V("V04")))
    S.append(Q("O", ["görselli", "metin", "düzeltme"], "resim", D05 + "\n\nKaan yazısına şu cümleyi yazdı: \"Can yarışı bitirince çok yoruldu.\"\n\n<b>Bu cümle resme uygun olarak ve söz varlığı bakımından zenginleştirilerek nasıl yazılmalıdır?</b>",
      ["Can bitiş çizgisini geçince iki büklüm oldu; ter içinde kalmış, soluk soluğaydı.", "Can yarışı bitirince yoruldu ve çok yoruldu.", "Can yarışı bitirince ağzı kulaklarına vardı, hiç yorulmadı.", "Can yarışı bitirdi."], "A",
      "Yazıyı zenginleştirmek için düz anlatım yerine duruma uygun deyim, ikileme ve ayrıntılar kullanılır.", "Resimde Can iki büklümdür, ter damlaları ve soluma çizgileri vardır. A \"iki büklüm, ter içinde, soluk soluğa\" ifadeleriyle bu durumu canlı anlatır.", "Doğru düzeltme A'dır.",
      {"B": "Eksik adım: tekrar yapılmış, yazı zenginleşmemiştir.", "C": "Ters ilişki: resimde Can çok yorgundur.", "D": "Eksik adım: cümle daha da yalınlaşmıştır."}, beceri="yazıyı zenginleştirme", mantik="Tip3d düzeltme", **V("V05")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D06 + "\n\nZeynep'in yazısı için şu öneriler yapılmıştır:\nI. \"Elimi çabuk tutup çamaşırları topladım.\" cümlesi duruma uygundur.\n II. \"Kara bulutlar gökyüzünü kapkara etmişti.\" cümlesindeki pekiştirme anlatımı güçlendirir.\nIII. \"Çamaşırları ağır ağır, keyifle topladım.\" cümlesi duruma uygundur.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "II ve III", "I ve II", "I, II ve III"], "C",
      "Söz varlığı unsurları (deyim, pekiştirme, ikileme) anlatılan duruma uygun seçilmelidir.", "Yağmur başlamak üzeredir; acele etmek gerekir (I uygun). \"Kapkara\" pekiştirmesi bulutları canlı anlatır (II uygun). \"Ağır ağır, keyifle\" acele gerektiren duruma uymaz (III).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "B": "Ters ilişki: III duruma uymaz.", "D": "Ters ilişki: III duruma uymaz."}, beceri="bağlama uygunluk", mantik="K1 öncüllü", sabit_sira=True, **V("V06")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D07 + "\n\n<b>Emre'nin o hafta yaptıklarını tek bir deyimle anlatmak için aşağıdakilerden hangisi kullanılmalıdır?</b>",
      ["Göz kulak olmak", "Kılı kırk yarmak", "Taş kesilmek", "Ağzı kulaklarına varmak"], "A",
      "Deyim, yapılan işin anlamını kısa ve etkili biçimde anlatmalıdır.", "Emre komşunun köpeğini beslemiş, çiçeklerini sulamıştır; yani onlara bakıp korumuştur. \"Göz kulak olmak\" bir şeyi gözetip korumaktır.", "Uygun deyim A'dır.",
      {"B": "Karıştırılan kavram: titiz davranmayı anlatır.", "C": "Karıştırılan kavram: şaşkınlıkla donup kalmayı anlatır.", "D": "Karıştırılan kavram: çok sevinmeyi anlatır."}, beceri="deyim seçme", mantik="K2 söz belirleme", **V("V07")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D08 + "\n\nAli'nin yazısından: \"Ağaçların arasından, taşların üstünden atlaya atlaya akan dere ________ sesler çıkarıyordu.\"\n\n<b>Boş bırakılan yere aşağıdaki ikilemelerden hangisi getirilmelidir?</b>",
      ["şırıl şırıl", "harıl harıl", "çıtır çıtır", "pırıl pırıl"], "A",
      "Ses yansımalı ikilemeler, yazıda sesi okura duyurur.", "Akan suyun sesi \"şırıl şırıl\" ikilemesiyle anlatılır.", "Doğru cevap A'dır.",
      {"B": "Karıştırılan kavram: durmadan çalışmayı anlatır.", "C": "Karıştırılan kavram: kızaran, kırılan şeylerin sesini anlatır.", "D": "Karıştırılan kavram: parlaklık bildirir, ses bildirmez."}, beceri="ikileme kullanma", mantik="K8 boşluk doldurma", **V("V08")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D09 + "\n\n<b>Emre'nin durumunu anlatmaya uygun ikileme ve anlamı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Harıl harıl · durmadan, var gücüyle", "Harıl harıl · yavaş yavaş, isteksizce", "Şırıl şırıl · durmadan, var gücüyle", "Çıtır çıtır · uykulu uykulu"], "A",
      "İkilemeler anlamı pekiştirir; anlamına uygun yerde kullanılmalıdır.", "Emre gece geç saatte kitap yığınıyla çalışmaktadır; \"harıl harıl çalışmak\" durmadan, var gücüyle çalışmaktır.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: ikileme doğru, anlamı yanlıştır.", "C": "Karıştırılan kavram: şırıl şırıl su sesidir.", "D": "Karıştırılan kavram: çıtır çıtır kırılma sesidir."}, beceri="ikileme–anlam", mantik="K5 çok sütunlu", **V("V09")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D10 + "\n\nDefne'nin yazısındaki sözcükler:\na) çıtır çıtır (kestaneler)\nb) mis gibi (koku)\nc) sıcacık (soba)\nd) kıpkırmızı (ateş)\n\n<b>Bu sözcükler seslendikleri duyularla nasıl eşleştirilmelidir?</b>",
      ["a-işitme, b-koklama, c-dokunma, d-görme", "a-görme, b-koklama, c-dokunma, d-işitme", "a-işitme, b-tatma, c-dokunma, d-görme", "a-işitme, b-koklama, c-görme, d-dokunma"], "A",
      "Duyu sözcükleri, okurun yazıdaki yeri görmesini, duymasını, koklamasını sağlar.", "Kestanelerin \"çıtır çıtır\" sesi işitmeye, \"mis gibi\" koku koklamaya, \"sıcacık\" dokunmaya, \"kıpkırmızı\" görmeye seslenir.", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: işitme ile görme yer değiştirmiştir.", "C": "Karıştırılan kavram: koku koklama duyusudur.", "D": "Karıştırılan kavram: dokunma ile görme yer değiştirmiştir."}, beceri="duyu sözcükleri", mantik="K6 eşleştirme", **V("V10")))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", D11 + "\n\nÜç öğrenci, bu resimleri anlatan bir yazıda kullanılabilecek atasözü hakkında şunları söyledi:\nSelin: \"Yazının sonuna 'Ağaç yaşken eğilir.' atasözünü yazmak uygun olur.\"\nKerem: \"'Damlaya damlaya göl olur.' atasözü bu resimleri en iyi özetler.\"\nEce: \"Bu atasözü, insanların da iyi alışkanlıkları küçük yaşta kazanması gerektiğini anlatır.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
      ["Selin ve Ece", "Yalnız Selin", "Kerem ve Ece", "Selin, Kerem ve Ece"], "A",
      "Atasözü, yazının ana düşüncesini özetleyecek biçimde seçilir.", "Fidan yaşken düzeltilmiş, yaşlı ağaç düzeltilememiştir; bu \"Ağaç yaşken eğilir.\" atasözünü anlatır (Selin). Atasözünün insanlar için anlamı Ece'nin söylediğidir. \"Damlaya damlaya göl olur.\" azar azar biriktirmeyi anlatır (Kerem yanlış).", "Doğru söyleyenler Selin ve Ece'dir.",
      {"B": "Eksik adım: Ece'nin sözü de doğrudur.", "C": "Karıştırılan kavram: Kerem'in atasözü duruma uymaz.", "D": "Karıştırılan kavram: Kerem'in sözü yanlıştır."}, beceri="atasözü seçme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V11")))
    S.append(Q("K", ["görselli", "metin", "başlık"], "resim", D12 + "\n\n<b>Bu resimleri anlatan bir öyküye başlık olarak en uygun atasözü aşağıdakilerden hangisidir?</b>",
      ["Birlik kuvvettir.", "Ağaç yaşken eğilir.", "Damlaya damlaya göl olur.", "Sakla samanı, gelir zamanı."], "A",
      "Başlık olarak seçilen atasözü, yazının ana düşüncesini yansıtmalıdır.", "Ali kütüğü tek başına çekememiş, beş arkadaş birlikte çekince kütük kımıldamıştır.", "En uygun başlık A'dır.",
      {"B": "Karıştırılan kavram: eğitimin küçük yaşta verilmesini anlatır.", "C": "Karıştırılan kavram: azar azar biriktirmeyi anlatır.", "D": "Karıştırılan kavram: tutumlu olmayı anlatır."}, beceri="atasözü seçme", mantik="K11 başlık bulma", **V("V12")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D13 + "\n\n<b>Elif'in yazısındaki cümlelerden hangisinde duyu sözcüğü <u>yoktur</u>?</b>",
      ["Pazar yeri her cumartesi okulumuzun yanındaki meydanda kurulur.", "Tezgâhlardaki kıpkırmızı elmalar göz alıyordu.", "Satıcının gür sesi bütün pazarda yankılanıyordu.", "Sıcak simitlerin mis gibi kokusu burnuma geldi."], "A",
      "Duyu sözcükleri renk, ses, koku, tat ya da dokunma bildirir ve yazıyı canlandırır.", "B görme (kıpkırmızı), C işitme (gür ses), D koklama (mis gibi koku) bildirir. A yalnızca bilgi verir.", "Duyu sözcüğü olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: \"kıpkırmızı\" görme bildirir.", "C": "Doğru görünen yanlış sanma: \"gür ses\" işitme bildirir.", "D": "Doğru görünen yanlış sanma: \"mis gibi\" koklama bildirir."}, beceri="duyu sözcükleri", mantik="K3 olumsuz", **V("V13")))
    S.append(Q("Z", ["görselli", "metin", "hata bulma"], "resim", D13 + "\n\nElif'in yazısından bir paragraf:\n(1) Kıpkırmızı domatesler, tezgâhta göz kamaştırıyordu. (2) Satıcının gür sesi kulaklarımda çınlıyordu. (3) Taze simitlerin mis gibi kokusu her yeri sarmıştı. (4) Turuncu portakalların sesini dinlemeye doyamadım.\n\n<b>Numaralı cümlelerden hangisinde duyu sözcüğü bağlama uygun kullanılmamıştır?</b>",
      ["1", "2", "3", "4"], "D",
      "Duyu sözcükleri, anlattıkları varlığa uygun duyuyla kullanılmalıdır.", "Domates görme (1), satıcının sesi işitme (2), simit koklama (3) ile doğru anlatılmıştır. Portakalın sesi olmaz; turuncu renk görmeye seslenir (4).", "Uygun olmayan 4. cümledir.",
      {"A": "Doğru görünen yanlış sanma: renk görmeye seslenir.", "B": "Doğru görünen yanlış sanma: ses işitmeye seslenir.", "C": "Doğru görünen yanlış sanma: koku koklamaya seslenir."}, beceri="duyu sözcükleri", mantik="K10 hata bulma", sabit_sira=True, **V("V13")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrencilerin yazılarında en çok kullandığı söz varlığı unsuru hangisidir?</b>",
      ["Deyim", "İkileme", "Pekiştirme", "Atasözü"], "A",
      "Grafikte en yüksek sütun en büyük değeri gösterir.", "Deyim 24 ile en yüksektir; ikileme 18, pekiştirme 10, atasözü 6'dır.", "Doğru cevap deyimdir.",
      {"B": "Veri okuma hatası: ikileme 18'dir.", "C": "Veri okuma hatası: pekiştirme 10'dur.", "D": "Ters ilişki: atasözü en az kullanılandır."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("O", ["grafikli", "metin", "çıkarım"], "grafik", G1 + "\n\n<b>Grafiğe göre aşağıdakilerden hangisi söylenebilir?</b>",
      ["Deyim kullanımı, atasözü kullanımının 4 katıdır.", "İkileme, deyimden daha çok kullanılmıştır.", "Pekiştirme ile atasözü kullanımlarının toplamı ikilemeden fazladır.", "En az kullanılan unsur pekiştirmedir."], "A",
      "Grafikteki değerler karşılaştırılarak sonuç çıkarılır.", "Deyim 24, atasözü 6'dır; 24 = 6 x 4. İkileme (18) deyimden azdır; pekiştirme ile atasözü toplamı 16'dır, 18'den azdır; en az olan atasözüdür.", "Söylenebilecek olan A'dır.",
      {"B": "Veri okuma hatası: 18, 24'ten azdır.", "C": "İşlem hatası: 10 + 6 = 16, 18'den azdır.", "D": "Veri okuma hatası: en az olan atasözüdür."}, beceri="grafik yorumlama", mantik="Tip3c çıkarım", **V("G01")))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Kaan'ın yazısından bir bölüm: \"Bahçe çok güzeldi. Kuşlar ötüyordu. Ben çok mutluydum.\"\n\nÖğretmeni Kaan'dan bu bölümü söz varlığı bakımından zenginleştirmesini istedi.\n\n<b>Aşağıdakilerden hangisi bu isteği en iyi karşılar?</b>",
      ["Bahçe rengârenk çiçeklerle donanmıştı. Kuşlar cıvıl cıvıl ötüşüyordu. Ben de bu güzelliği görünce sevinçten havalara uçtum.", "Bahçe çok çok güzeldi. Kuşlar ötüyordu ve ötüyordu. Ben çok ama çok mutluydum.", "Bahçe güzel bir bahçeydi. Bahçede kuşlar vardı. Kuşlar bahçede ötüyordu.", "Bahçe güzeldi. Kuşlar ötüyordu. Mutluydum."], "A",
      "Yazıyı zenginleştirmek için sözcük tekrarı yerine renk, ses gibi duyu sözcükleri, ikilemeler ve deyimler kullanılır.", "A'da \"rengârenk\" (görme), \"cıvıl cıvıl\" (ikileme, işitme) ve \"sevinçten havalara uçmak\" (deyim) vardır.", "En iyi karşılayan A'dır.",
      {"B": "Eksik adım: yalnızca tekrar yapılmıştır.", "C": "Eksik adım: gereksiz tekrar vardır, yazı zenginleşmemiştir.", "D": "Eksik adım: yazı daha da yalınlaşmıştır."}, beceri="yazıyı zenginleştirme", mantik="Tip3k karar", baglam=False))
    S.append(Q("Z", ["görselli", "metin", "devam ettirme", "uzun şıklı"], "resim", D09 + "\n\n<b>Emre'nin günlüğünü sürdüren aşağıdaki cümlelerden hangisinde hem ikileme hem deyim vardır?</b>",
      ["Gece yarısına kadar harıl harıl çalıştım; ertesi gün sınavdan yüz alınca ağzım kulaklarıma vardı.", "Gece yarısına kadar harıl harıl çalıştım; sabah olunca okula gittim.", "Sınavdan yüz alınca ağzım kulaklarıma vardı.", "Gece geç saate kadar ders çalıştım ve sınavı kazandım."], "A",
      "Yazıyı zenginleştirmek için ikileme ve deyim birlikte, bağlama uygun biçimde kullanılabilir.", "A'da \"harıl harıl\" ikilemesi ve \"ağzı kulaklarına varmak\" deyimi vardır. B'de yalnız ikileme, C'de yalnız deyim vardır; D'de ikisi de yoktur.", "Doğru cevap A'dır.",
      {"B": "Eksik adım: yalnız ikileme vardır.", "C": "Eksik adım: yalnız deyim vardır.", "D": "Eksik adım: ikileme de deyim de yoktur."}, beceri="ikileme ve deyim", mantik="K14 devam ettirme", **V("V09")))
    return SET, S


def test02():
    SET, V = kur(2); S = []
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D01 + "\n\n<b>Zeynep'in kullanabileceği deyim ve bu deyimin anlamı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Ağzı kulaklarına varmak · çok sevinmek", "Ağzı kulaklarına varmak · çok şaşırmak", "Göz kulak olmak · çok sevinmek", "Etekleri tutuşmak · çok sevinmek"], "A",
      "Deyim seçilirken anlamı ve anlatılan durum birlikte düşünülür.", "Can birinci olmuş, gülerek kupayı kaldırmıştır; \"ağzı kulaklarına varmak\" çok sevinmektir.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: deyim doğru, anlamı yanlıştır.", "C": "Karıştırılan kavram: göz kulak olmak korumaktır.", "D": "Karıştırılan kavram: etekleri tutuşmak telaşlanmaktır."}, beceri="deyim–anlam", mantik="K5 çok sütunlu", **V("V01")))
    S.append(Q("Z", ["görselli", "metin", "düzeltme"], "resim", D01 + "\n\nZeynep şu cümleyi yazdı: \"Can kupayı alınca ağzı kulaklarına vardı, sonra da üzüntüden yerlere kadar eğildi.\"\n\n<b>Bu cümle anlam bütünlüğünü bozmadan ve resme uygun olarak nasıl düzeltilmelidir?</b>",
      ["Can kupayı alınca ağzı kulaklarına vardı, sevinçten havalara uçtu.", "Can kupayı alınca üzüldü, ağzı kulaklarına vardı.", "Can kupayı alınca taş kesildi, üzüntüden ağladı.", "Can kupayı alınca etekleri tutuştu, eve kaçtı."], "A",
      "Bir cümlede kullanılan deyimler birbiriyle ve anlatılan durumla çelişmemelidir.", "\"Ağzı kulaklarına varmak\" sevinçtir; \"üzüntüden eğilmek\" bununla çelişir. A'daki \"sevinçten havalara uçmak\" aynı duyguyu sürdürür ve resimle uyuşur.", "Doğru düzeltme A'dır.",
      {"B": "Ters ilişki: üzülmek ile sevinmek çelişir.", "C": "Ters ilişki: resimde Can sevinçlidir.", "D": "Ters ilişki: resimde telaş ya da kaçma yoktur."}, beceri="bağlama uygunluk", mantik="Tip3d düzeltme", **V("V01")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D02 + "\n\nKaan'ın öyküsünden: \"Top vazoya çarptı, vazo yere düşüp paramparça oldu. Ali ne yapacağını bilemedi, olduğu yerde ________.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
      ["taş kesildi", "harıl harıl çalıştı", "elini çabuk tuttu", "göz kulak oldu"], "A",
      "Boşluğa gelecek söz, cümlenin anlamını tamamlamalı ve duruma uymalıdır.", "\"Ne yapacağını bilemedi, olduğu yerde\" ifadeleri donup kalmayı anlatır; bu da \"taş kesilmek\"tir.", "Doğru cevap A'dır.",
      {"B": "Doğru ama ilgisiz: çalışmayı anlatır.", "C": "Ters ilişki: Ali hareket etmeyip kalakalmıştır.", "D": "Karıştırılan kavram: korumayı anlatır."}, beceri="deyim kullanma", mantik="K8 boşluk doldurma", **V("V02")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D03 + "\n\n<b>Defne'nin o anki durumunu anlatan deyim aşağıdakilerden hangisidir?</b>",
      ["Etekleri tutuşmak", "Kılı kırk yarmak", "Göz kulak olmak", "Ağzı kulaklarına varmak"], "A",
      "Deyim, anlatılan durumla anlamca uyumlu olmalıdır.", "Defne geç kalmıştır, servis kalkmak üzeredir; çantasını kapıp koşmaktadır. Bu çok telaşlanmaktır.", "Uygun deyim A'dır.",
      {"B": "Karıştırılan kavram: titizliği anlatır.", "C": "Karıştırılan kavram: korumayı anlatır.", "D": "Karıştırılan kavram: sevinci anlatır."}, beceri="deyim seçme", mantik="K2 söz belirleme", **V("V03")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D03 + "\n\n<b>Aşağıdaki ifadelerden hangisi Defne'nin o sabahki durumunu anlatan bir yazıda kullanılmaya <u>uygun değildir</u>?</b>",
      ["ağır ağır", "koşa koşa", "apar topar", "hızlı hızlı"], "A",
      "İkilemeler ve kalıp sözler anlatılan durumun özelliğine uygun seçilmelidir.", "Defne geç kalmış, acele etmektedir. \"Koşa koşa, apar topar, hızlı hızlı\" aceleyi; \"ağır ağır\" yavaşlığı anlatır.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: aceleyi anlatır.", "C": "Doğru görünen yanlış sanma: aceleyle, telaşla anlamındadır.", "D": "Doğru görünen yanlış sanma: hızı anlatır."}, beceri="ikileme seçme", mantik="K3 olumsuz", **V("V03")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D04 + "\n\nSelin'in yazısıyla ilgili şu yargılar ileri sürülmüştür:\nI. \"Kılı kırk yarmak\" deyimi Elif'in titizliğini anlatmaya uygundur.\nII. \"Elif parçaları tek tek inceledi.\" cümlesinde ikileme vardır.\nIII. \"Elini çabuk tutmak\" deyimi resimdeki durumu en iyi anlatan deyimdir.\n\n<b>Hangileri doğrudur?</b>",
      ["Yalnız I", "II ve III", "I, II ve III", "I ve II"], "D",
      "Deyim ve ikilemeler anlatılan duruma uygun seçilir.", "Elif her parçayı büyüteçle incelemektedir; bu titizliktir (I). \"Tek tek\" bir ikilemedir (II). Elif acele etmemektedir; \"elini çabuk tutmak\" duruma uymaz (III).", "Doğru olanlar I ve II'dir.",
      {"A": "Eksik adım: II de doğrudur.", "B": "Ters ilişki: III yanlış, I doğrudur.", "C": "Ters ilişki: III yanlıştır."}, beceri="deyim ve ikileme", mantik="K1 öncüllü", sabit_sira=True, **V("V04")))
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D05 + "\n\n<b>Can'ın bitiş çizgisindeki durumunu anlatan deyim aşağıdakilerden hangisidir?</b>",
      ["Burnundan solumak", "Ağzı kulaklarına varmak", "Kılı kırk yarmak", "Göz kulak olmak"], "A",
      "Deyim, anlatılan durumla anlamca uyumlu olmalıdır.", "Can iki büklümdür, ter içindedir ve soluk soluğadır; \"burnundan solumak\" çok yorulup hızlı hızlı soluk almaktır.", "Uygun deyim A'dır.",
      {"B": "Karıştırılan kavram: sevinci anlatır.", "C": "Karıştırılan kavram: titizliği anlatır.", "D": "Karıştırılan kavram: korumayı anlatır."}, beceri="deyim seçme", mantik="K2 söz belirleme", **V("V05")))
    S.append(Q("O", ["görselli", "metin", "çıkarım"], "resim", D06 + "\n\nZeynep yazısında \"Elimi çabuk tuttum ve çamaşırları topladım.\" cümlesini kullandı.\n\n<b>Zeynep'in bu deyimi seçmesinin nedeni aşağıdakilerden hangisidir?</b>",
      ["Yağmur yağmadan çamaşırları toplamak için acele ettiğini anlatmak", "Çamaşırları çok dikkatli katladığını anlatmak", "Yağmuru görünce çok sevindiğini anlatmak", "Komşusunun çamaşırlarını koruduğunu anlatmak"], "A",
      "Deyim, yazarın anlatmak istediği duruma göre seçilir.", "Kara bulutlar gelmiş, ilk damlalar düşmüştür; çamaşırlar ıslanmadan toplanmalıdır. \"Elini çabuk tutmak\" acele etmektir.", "Neden A'dır.",
      {"B": "Karıştırılan kavram: dikkat ve titizlik bu deyimle anlatılmaz.", "C": "Doğru ama ilgisiz: sevinç bildirmez.", "D": "Karıştırılan kavram: korumak göz kulak olmaktır."}, beceri="deyim–amaç", mantik="Tip3c çıkarım", **V("V06")))
    S.append(Q("K", ["görselli", "metin", "başlık"], "resim", D07 + "\n\n<b>Emre'nin bu haftayı anlatan yazısına en uygun başlık aşağıdakilerden hangisidir?</b>",
      ["Komşumuzun Evine Göz Kulak Oldum", "Etekleri Tutuşan Bir Sabah", "Ağzım Kulaklarıma Vardı", "Taş Kesildiğim An"], "A",
      "Başlıkta kullanılan deyim, yazının konusunu yansıtmalıdır.", "Emre komşunun köpeğine ve çiçeklerine bakmıştır; bu \"göz kulak olmak\"tır.", "En uygun başlık A'dır.",
      {"B": "Doğru ama ilgisiz: telaşlı bir sabah anlatılmıyor.", "C": "Doğru ama ilgisiz: resimlerde bir sevinç anı anlatılmıyor.", "D": "Doğru ama ilgisiz: şaşkınlık anı anlatılmıyor."}, beceri="başlıkta deyim", mantik="K11 başlık bulma", **V("V07")))
    S.append(Q("Z", ["görselli", "tablo", "hata bulma"], "tablo", D08 + "\n\nAli, yazısında kullanacağı sözcükleri ve bu sözcüklerin seslendiği duyuları tabloya yazdı.\n\n<b>Ali hangi satırda yanlış bir eşleştirme yapmıştır?</b>",
      ["1", "2", "3", "4"], "C",
      "Duyu sözcükleri, seslendikleri duyuya göre sınıflandırılır.", "\"Şırıl şırıl\" işitme (1), \"yemyeşil\" görme (2), \"buz gibi\" su dokunma (4) ile doğru eşleşmiştir. \"Mis gibi\" çam kokusu koklamaya seslenir, tatmaya değil (3).", "Hatalı satır 3'tür.",
      {"A": "Doğru görünen yanlış sanma: su sesi işitmedir.", "B": "Doğru görünen yanlış sanma: renk görmedir.", "D": "Doğru görünen yanlış sanma: soğukluk dokunmadır."}, beceri="duyu sözcükleri", mantik="K10 hata bulma", sabit_sira=True,
      tablo={"baslik": ["No", "Sözcük", "Duyu"], "satirlar": [["1", "şırıl şırıl (dere)", "İşitme"], ["2", "yemyeşil (ağaçlar)", "Görme"], ["3", "mis gibi (çam kokusu)", "Tatma"], ["4", "buz gibi (su)", "Dokunma"]]}, **V("V08")))
    S.append(Q("O", ["görselli", "metin", "D/Y"], "resim", D09 + "\n\nEmre'nin yazısıyla ilgili cümleler doğru (D) ya da yanlış (Y) olarak işaretlenecektir:\n1. \"Harıl harıl çalıştım.\" cümlesi durmadan, var gücüyle çalışmayı anlatır.\n2. \"Gece yarısına kadar ders çalıştım.\" cümlesinde bir ikileme vardır.\n3. \"Gözüme uyku girmedi.\" deyimi Emre'nin durumunu anlatmaya uygundur.\n\n<b>Doğru işaretleme sırasıyla hangisidir?</b>",
      ["D - Y - D", "D - D - Y", "Y - Y - D", "D - D - D"], "A",
      "İkilemeler aynı ya da benzer sözcüklerin tekrarıyla oluşur; deyimler duruma uygun kullanılmalıdır.", "\"Harıl harıl\" durmadan çalışmaktır (1 D). 2. cümlede tekrar eden sözcük yoktur (2 Y). Emre gece geç saatte uyumadan çalışmaktadır (3 D).", "Doğru sıra D - Y - D'dir.",
      {"B": "Ters ilişki: 2 yanlış, 3 doğrudur.", "C": "Ters ilişki: 1 doğrudur.", "D": "Ters ilişki: 2 yanlıştır."}, beceri="ikileme ve deyim", mantik="K9 D/Y", sabit_sira=True, **V("V09")))
    S.append(Q("K", ["görselli", "metin", "sınıflandırma"], "resim", D10 + "\n\nDefne'nin yazısından: \"Sobanın üstündeki kestaneler çıtır çıtır patlıyordu.\"\n\n<b>Bu cümledeki \"çıtır çıtır\" ikilemesi okurun hangi duyusuna seslenir?</b>",
      ["İşitme", "Görme", "Koklama", "Tatma"], "A",
      "Ses bildiren sözcükler işitme duyusuna seslenir.", "\"Çıtır çıtır\", kestanelerin patlarken çıkardığı sesi anlatır.", "Doğru cevap işitmedir.",
      {"B": "Karıştırılan kavram: renk ya da biçim bildirmez.", "C": "Karıştırılan kavram: koku bildirmez.", "D": "Karıştırılan kavram: bu cümlede tat bildirmez."}, beceri="duyu sözcükleri", mantik="K12 sınıflandırma", **V("V10")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D10 + "\n\nDefne'nin yazısından: \"Kestaneler piştikçe bütün oda ________ kokmaya başladı.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
      ["mis gibi", "şırıl şırıl", "kıpkırmızı", "harıl harıl"], "A",
      "Koku bildiren söz, \"kokmak\" eylemiyle uyumlu olmalıdır.", "Kestanelerin güzel kokusu \"mis gibi\" ile anlatılır.", "Doğru cevap A'dır.",
      {"B": "Karıştırılan kavram: su sesini anlatır.", "C": "Karıştırılan kavram: renk bildirir.", "D": "Karıştırılan kavram: çalışmayı anlatır."}, beceri="duyu sözcükleri", mantik="K8 boşluk doldurma", **V("V10")))
    S.append(Q("Z", ["görselli", "metin", "karar", "uzun şıklı"], "resim", D11 + "\n\nDede, Ali'ye iki ağacı göstererek bir şey anlatmak istiyor.\n\n<b>Dedenin Ali'ye söyleyebileceği en uygun söz aşağıdakilerden hangisidir?</b>",
      ["\"Ağaç yaşken eğilir, oğlum; fidanı küçükken düzeltirsen dimdik büyür, ama yaşlı ağacı artık düzeltemezsin.\"", "\"Birlik kuvvettir, oğlum; ağacı arkadaşlarınla birlikte iterseniz düzelir.\"", "\"Damlaya damlaya göl olur, oğlum; ağacı her gün biraz sularsan düzelir.\"", "\"Sakla samanı, gelir zamanı, oğlum; yaşlı ağacın dallarını sakla.\""], "A",
      "Atasözü, anlatılmak istenen durumu özetleyecek biçimde ve açıklamasıyla kullanılırsa söz zenginleşir.", "İnce fidan sopaya bağlanıp düzeltilmiştir; yaşlı eğri ağaç ise düzeltilememektedir. Bu, \"Ağaç yaşken eğilir.\" atasözünün anlamıdır.", "En uygun söz A'dır.",
      {"B": "Karıştırılan kavram: yaşlı ağaç birlikte itilerek düzelmez.", "C": "Karıştırılan kavram: azar azar biriktirmeyi anlatır.", "D": "Karıştırılan kavram: tutumluluğu anlatır."}, beceri="atasözü kullanma", mantik="Tip3k karar", **V("V11")))
    S.append(Q("K", ["görselli", "metin", "çok sütunlu"], "resim", D12 + "\n\n<b>Resimleri anlatan atasözü ve anlamı aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["Birlik kuvvettir · Birlikte çalışanlar zor işleri başarır.", "Birlik kuvvettir · Her işi tek başına yapmak gerekir.", "Ağaç yaşken eğilir · Birlikte çalışanlar zor işleri başarır.", "Damlaya damlaya göl olur · Her işi tek başına yapmak gerekir."], "A",
      "Atasözü seçilirken hem durum hem atasözünün anlamı dikkate alınır.", "Ali tek başına kütüğü çekememiş, beş arkadaş birlikte başarmıştır.", "Doğru eşleşme A'dadır.",
      {"B": "Ters ilişki: atasözü doğru, anlamı ters verilmiştir.", "C": "Karıştırılan kavram: ağaç yaşken eğilir eğitimle ilgilidir.", "D": "Karıştırılan kavram: atasözü de anlamı da yanlıştır."}, beceri="atasözü–anlam", mantik="K5 çok sütunlu", **V("V12")))
    S.append(Q("O", ["görselli", "metin", "eşleştirme"], "resim", D13 + "\n\nElif'in yazısındaki sözcükler:\na) kıpkırmızı (elmalar)\nb) gür (satıcının sesi)\nc) mis gibi (simit kokusu)\nd) sıcacık (simit)\n\n<b>Sözcükler seslendikleri duyularla nasıl eşleştirilmelidir?</b>",
      ["a-görme, b-işitme, c-koklama, d-dokunma", "a-görme, b-koklama, c-işitme, d-dokunma", "a-dokunma, b-işitme, c-koklama, d-görme", "a-görme, b-işitme, c-tatma, d-dokunma"], "A",
      "Duyu sözcükleri okurun yazıdaki yeri görmesini, duymasını, koklamasını, dokunmasını sağlar.", "Renk görmeye (a), ses işitmeye (b), koku koklamaya (c), sıcaklık dokunmaya (d) seslenir.", "Doğru eşleştirme A'dadır.",
      {"B": "Karıştırılan kavram: işitme ile koklama yer değiştirmiştir.", "C": "Karıştırılan kavram: görme ile dokunma yer değiştirmiştir.", "D": "Karıştırılan kavram: koku koklama duyusudur."}, beceri="duyu sözcükleri", mantik="K6 eşleştirme", **V("V13")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G2 + "\n\n<b>Grafiğe göre öğrencilerin yazılarında en az kullanılan duyu sözcüğü türü hangisidir?</b>",
      ["Dokunma", "Tatma", "Koklama", "Görme"], "A",
      "Grafikte en kısa sütun en küçük değeri gösterir.", "Dokunma 2 ile en düşüktür; tatma 4, koklama 6, görme 15'tir.", "Doğru cevap dokunmadır.",
      {"B": "Veri okuma hatası: tatma 4'tür.", "C": "Veri okuma hatası: koklama 6'dır.", "D": "Ters ilişki: görme en çok kullanılandır."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G02")))
    S.append(Q("O", ["grafikli", "metin", "çıkarım"], "grafik", G2 + "\n\n<b>Grafiğe göre öğretmenin öğrencilere vereceği en uygun öneri aşağıdakilerden hangisidir?</b>",
      ["Yazılarınızda görmenin yanında dokunma ve tatma duyularına seslenen sözcüklere de yer verin.", "Yazılarınızda yalnızca görmeye seslenen sözcükler kullanın.", "Yazılarınızda işitme sözcüklerini hiç kullanmayın.", "Yazılarınızdan duyu sözcüklerini tamamen çıkarın."], "A",
      "Zengin bir betimleme, farklı duyulara seslenen sözcüklerle yapılır; az kullanılan duyular güçlendirilmelidir.", "Görme 15 ile çok kullanılmış, dokunma (2) ve tatma (4) çok az kullanılmıştır.", "En uygun öneri A'dır.",
      {"B": "Ters ilişki: tek duyuya yönelmek yazıyı tekdüze yapar.", "C": "Doğru ama ilgisiz: işitme sözcükleri yazıyı zenginleştirir.", "D": "Ters ilişki: duyu sözcükleri yazıyı zenginleştirir."}, beceri="grafik yorumlama", mantik="Tip3c çıkarım", **V("G02")))
    S.append(Q("Z", ["metin", "eş anlam", "uzun şıklı"], "metin", "Kaan'ın yazısından: \"Tatilde çok güzel bir köye gittik. Köyün güzel bir deresi vardı. Akşamları güzel yemekler yedik.\"\n\nÖğretmeni, Kaan'dan \"güzel\" sözcüğünün tekrarını gidermesini ve her cümlede bağlama uygun bir söz kullanmasını istedi.\n\n<b>Aşağıdakilerden hangisi bu isteği en iyi karşılar?</b>",
      ["Tatilde şirin bir köye gittik. Köyün şırıl şırıl akan bir deresi vardı. Akşamları parmaklarımızı yedirten yemekler yedik.", "Tatilde güzel mi güzel bir köye gittik. Köyün güzel bir deresi vardı. Akşamları güzel yemekler yedik.", "Tatilde bir köye gittik. Köyün bir deresi vardı. Akşamları yemek yedik.", "Tatilde kötü bir köye gittik. Köyün kirli bir deresi vardı. Akşamları tatsız yemekler yedik."], "A",
      "Sözcük tekrarını gidermek için bağlama uygun eş ve yakın anlamlı sözcükler, ikilemeler ve deyimler kullanılır.", "A'da köy için \"şirin\", dere için \"şırıl şırıl akan\", yemek için \"parmaklarımızı yedirten\" kullanılmıştır; anlam korunmuş, yazı zenginleşmiştir.", "En iyi karşılayan A'dır.",
      {"B": "Eksik adım: tekrar giderilmemiştir.", "C": "Eksik adım: tekrar giderilmiş ama yazı yoksullaşmıştır.", "D": "Ters ilişki: anlam tersine dönmüştür."}, beceri="tekrar giderme", mantik="K15 eş anlam seçme", baglam=False))
    S.append(Q("Z", ["görselli", "metin", "görüş"], "resim", D05 + "\n\nÜç öğrenci Can'ın durumunu anlatan bir yazı için şunları önerdi:\nSelin: \"'Burnundan soluyordu.' deyimi Can'ın yorgunluğunu iyi anlatır.\"\nKerem: \"'Ter içinde kalmıştı.' ifadesi de resimdeki duruma uyar.\"\nEce: \"'Can'ın etekleri zil çalıyordu.' demek en uygunudur.\"\n\n<b>Hangi öğrencilerin önerileri doğrudur?</b>",
      ["Yalnız Selin", "Selin ve Kerem", "Kerem ve Ece", "Selin, Kerem ve Ece"], "B",
      "Deyimler, anlatılan duruma ve duyguya uygun seçilmelidir.", "Can iki büklüm, ter içinde, soluk soluğadır; Selin'in ve Kerem'in önerileri buna uyar. \"Etekleri zil çalmak\" çok sevinmek demektir, yorgunluğu anlatmaz (Ece).", "Doğru öneriler Selin ve Kerem'indir.",
      {"A": "Eksik adım: Kerem'in önerisi de doğrudur.", "C": "Karıştırılan kavram: Ece'nin önerisi yanlıştır.", "D": "Karıştırılan kavram: Ece'nin önerisi yanlıştır."}, beceri="deyim seçme", mantik="K13 görüş değerlendirme", sabit_sira=True, **V("V05")))
    return SET, S


def test03():
    SET, V = kur(3); S = []
    S.append(Q("K", ["görselli", "metin", "bağlam"], "resim", D06 + "\n\n<b>Zeynep'in bu durumda yapması gerekeni anlatan deyim aşağıdakilerden hangisidir?</b>",
      ["Elini çabuk tutmak", "Kılı kırk yarmak", "Taş kesilmek", "Ağzı kulaklarına varmak"], "A",
      "Deyim, anlatılan durumla anlamca uyumlu olmalıdır.", "Yağmur başlamak üzeredir; çamaşırlar ıslanmadan toplanmalıdır. \"Elini çabuk tutmak\" acele etmektir.", "Uygun deyim A'dır.",
      {"B": "Karıştırılan kavram: titizliği anlatır.", "C": "Karıştırılan kavram: donup kalmayı anlatır.", "D": "Karıştırılan kavram: sevinci anlatır."}, beceri="deyim seçme", mantik="K2 söz belirleme", **V("V06")))
    S.append(Q("O", ["görselli", "metin", "olumsuz"], "resim", D08 + "\n\n<b>Ali'nin yazısındaki cümlelerden hangisi resimdeki dereyi anlatmaya <u>uygun değildir</u>?</b>",
      ["Dere, kupkuru yatağında sessizce bekliyordu.", "Dere, taşların arasından şırıl şırıl akıyordu.", "Suyun buz gibi serinliği elime değdi.", "Ağaçların yemyeşil dalları dereye gölge yapıyordu."], "A",
      "Söz varlığı unsurları yazıyı zenginleştirir ama anlatılan duruma uygun olmalıdır.", "Resimde dere coşkuyla akmaktadır; \"kupkuru\" ve \"sessizce\" bu duruma uymaz. Diğer cümleler resme uygundur.", "Uygun olmayan A'dır.",
      {"B": "Doğru görünen yanlış sanma: dere akmaktadır.", "C": "Doğru görünen yanlış sanma: Ali suya eğilmiştir.", "D": "Doğru görünen yanlış sanma: dere ağaçların arasındadır."}, beceri="bağlama uygunluk", mantik="K3 olumsuz", **V("V08")))
    S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", D09 + "\n\nEmre'nin yazısından:\nI. \"Sınava harıl harıl çalıştım.\"\nII. \"Gece yarısına kadar masamdaydım.\"\nIII. \"Heyecandan gözüme uyku girmedi.\"\n\n<b>Hangi cümlelerde yazıyı zenginleştiren bir ikileme ya da deyim kullanılmıştır?</b>",
      ["Yalnız I", "I ve II", "I ve III", "II ve III"], "C",
      "İkileme ve deyimler anlatımı canlı ve etkili kılar.", "I'de \"harıl harıl\" ikilemesi, III'te \"gözüne uyku girmemek\" deyimi vardır. II'de ikileme ya da deyim yoktur.", "Doğru cevap I ve III'tür.",
      {"A": "Eksik adım: III'te de deyim vardır.", "B": "Karıştırılan kavram: II'de ikileme ya da deyim yoktur.", "D": "Karıştırılan kavram: I'de ikileme vardır, II'de yoktur."}, beceri="ikileme ve deyim", mantik="K1 öncüllü", sabit_sira=True, **V("V09")))
    S.append(Q("K", ["grafikli", "metin"], "grafik", G1 + "\n\n<b>Grafiğe göre öğrenci yazılarında ikileme kaç kez kullanılmıştır?</b>",
      ["18", "24", "10", "6"], "A",
      "Grafikte bir sütunun değeri, sütunun üstündeki sayıdan okunur.", "İkileme sütununun üstünde 18 yazmaktadır.", "Doğru cevap 18'dir.",
      {"B": "Veri okuma hatası: 24 deyimdir.", "C": "Veri okuma hatası: 10 pekiştirmedir.", "D": "Veri okuma hatası: 6 atasözüdür."}, beceri="grafik okuma", mantik="K4 grafik okuma", **V("G01")))
    S.append(Q("O", ["görselli", "metin", "boşluk doldurma"], "resim", D07 + "\n\nEmre'nin yazısından: \"Komşumuz tatile giderken bana güvendi. Ben de bir hafta boyunca köpeğine ve çiçeklerine ________.\"\n\n<b>Boş bırakılan yere aşağıdakilerden hangisi getirilmelidir?</b>",
      ["göz kulak oldum", "taş kesildim", "elimi çabuk tuttum", "burnumdan soludum"], "A",
      "Boşluğa gelecek deyim, cümlenin anlamını tamamlamalıdır.", "Emre köpeği beslemiş, çiçekleri sulamıştır; yani onlara bakmış, onları korumuştur.", "Doğru cevap A'dır.",
      {"B": "Karıştırılan kavram: donup kalmayı anlatır.", "C": "Karıştırılan kavram: acele etmeyi anlatır.", "D": "Karıştırılan kavram: yorgunluğu anlatır."}, beceri="deyim kullanma", mantik="K8 boşluk doldurma", **V("V07")))
    S.append(Q("Z", ["görselli", "metin", "hata bulma"], "resim", D12 + "\n\nKaan'ın yazısından:\n(1) Ali kütüğü tek başına çekmeye çalıştı ama kütük yerinden kıpırdamadı. (2) Arkadaşları bunu görünce koşa koşa yardımına geldi. (3) Hep birlikte çekince kütük yavaş yavaş yerinden oynadı. (4) Bu olay bana \"Damlaya damlaya göl olur.\" atasözünü hatırlattı.\n\n<b>Numaralı cümlelerden hangisinde söz varlığı unsuru bağlama uygun kullanılmamıştır?</b>",
      ["1", "2", "3", "4"], "D",
      "Atasözü, yazının ana düşüncesini özetleyecek biçimde seçilmelidir.", "Olay, birlikte çalışmanın gücünü anlatır; uygun atasözü \"Birlik kuvvettir.\"dir. \"Damlaya damlaya göl olur.\" azar azar biriktirmeyi anlatır. \"Koşa koşa\" ve \"yavaş yavaş\" ikilemeleri bağlama uygundur.", "Uygun olmayan 4. cümledir.",
      {"A": "Doğru görünen yanlış sanma: 1. resme uygundur.", "B": "Doğru görünen yanlış sanma: \"koşa koşa\" uygundur.", "C": "Doğru görünen yanlış sanma: \"yavaş yavaş\" uygundur."}, beceri="atasözü seçme", mantik="K10 hata bulma", sabit_sira=True, **V("V12")))
    S.append(Q("O", ["görselli", "metin", "çok sütunlu"], "resim", D13 + "\n\n<b>Elif'in simitleri anlatmak için kullanabileceği duyu sözcüğü ve bu sözcüğün seslendiği duyu aşağıdakilerin hangisinde birlikte doğru verilmiştir?</b>",
      ["mis gibi · koklama", "mis gibi · işitme", "gür · koklama", "kıpkırmızı · dokunma"], "A",
      "Duyu sözcüğü, anlattığı özelliğe uygun duyuya seslenir.", "Simit tablasından dumanlar yükselmektedir; taze simidin kokusu \"mis gibi\" ile anlatılır, bu koklamaya seslenir.", "Doğru eşleşme A'dadır.",
      {"B": "Karıştırılan kavram: koku işitme duyusuna seslenmez.", "C": "Karıştırılan kavram: \"gür\" ses bildirir.", "D": "Karıştırılan kavram: renk görmeye seslenir."}, beceri="duyu sözcükleri", mantik="K5 çok sütunlu", **V("V13")))
    S.append(Q("K", ["görselli", "metin", "başlık"], "resim", D04 + "\n\n<b>Selin'in yazısına en uygun başlık aşağıdakilerden hangisidir?</b>",
      ["Kılı Kırk Yaran Yapbozcu", "Etekleri Tutuşan Kız", "Taş Kesilen Elif", "Ağzı Kulaklarına Varan Kazanan"], "A",
      "Başlıktaki deyim, yazının konusunu ve kahramanın özelliğini yansıtmalıdır.", "Elif her parçayı büyüteçle incelemektedir; bu titizlik \"kılı kırk yarmak\" deyimiyle anlatılır.", "En uygun başlık A'dır.",
      {"B": "Doğru ama ilgisiz: Elif telaşlı değildir.", "C": "Doğru ama ilgisiz: Elif donup kalmamıştır.", "D": "Doğru ama ilgisiz: bir yarışma kazanılmamıştır."}, beceri="başlıkta deyim", mantik="K11 başlık bulma", **V("V04")))
    S.append(Q("O", ["görselli", "metin", "düzeltme"], "resim", D03 + "\n\nDefne'nin günlüğünden: \"Saate bakınca geç kaldığımı anladım ve yavaş yavaş giyindim.\"\n\n<b>Bu cümle duruma uygun olacak ve yazıyı zenginleştirecek biçimde nasıl düzeltilmelidir?</b>",
      ["Saate bakınca geç kaldığımı anladım, etekleri tutuşmuş gibi apar topar giyinip çıktım.", "Saate bakınca geç kaldığımı anladım ve ağır ağır giyindim.", "Saate bakınca ağzım kulaklarıma vardı ve yavaş yavaş giyindim.", "Saate bakınca geç kaldığımı anladım ve giyindim."], "A",
      "Söz varlığı unsurları duruma uygun seçilir; zıt anlamlı ifadeler cümlenin anlamını bozar.", "Geç kalan biri acele eder; \"yavaş yavaş\" bununla çelişir. A'da \"etekleri tutuşmak\" ve \"apar topar\" telaşı canlı anlatır.", "Doğru düzeltme A'dır.",
      {"B": "Ters ilişki: \"ağır ağır\" yine yavaşlık bildirir.", "C": "Ters ilişki: geç kalmak sevindirmez.", "D": "Eksik adım: çelişki giderilmiş ama yazı zenginleşmemiştir."}, beceri="yazıyı zenginleştirme", mantik="Tip3d düzeltme", **V("V03")))
    S.append(Q("Z", ["metin", "karar", "uzun şıklı"], "metin", "Ece, \"Teneffüs\" başlıklı yazısına şöyle başladı: \"Zil çaldı. Bahçeye çıktık. Oyun oynadık.\" Öğretmeni bu girişi söz varlığı bakımından zenginleştirmesini istedi.\n\n<b>Aşağıdakilerden hangisi bu isteği en iyi karşılar?</b>",
      ["Zil çalar çalmaz sınıftan koşa koşa çıktık. Bahçe bir anda cıvıl cıvıl oldu. Ağzımız kulaklarımızda, saklambaç oynamaya başladık.", "Zil çaldı ve çaldı. Bahçeye çıktık ve çıktık. Oyun oynadık ve oynadık.", "Zil çaldığında bahçeye çıkmak için sınıftan çıktık ve bahçede oyun oynadık.", "Zil çalmadı. Bahçeye çıkmadık. Oyun oynamadık."], "A",
      "Yazı; ikilemeler, deyimler ve duyu sözcükleriyle zenginleşir.", "A'da \"koşa koşa\", \"cıvıl cıvıl\" ikilemeleri ve \"ağzı kulaklarına varmak\" deyimi vardır.", "En iyi karşılayan A'dır.",
      {"B": "Eksik adım: yalnızca tekrar yapılmıştır.", "C": "Eksik adım: cümleler birleştirilmiş ama zenginleşmemiştir.", "D": "Ters ilişki: anlam değişmiştir."}, beceri="yazıyı zenginleştirme", mantik="Tip3k karar", baglam=False))
    return SET, S


if __name__ == "__main__":
    sec = [int(a) for a in sys.argv[1:]] or [1, 2, 3]
    for n, f in ((1, test01), (2, test02), (3, test03)):
        if n not in sec: continue
        SET, S = f()
        for q in S:
            b = " ".join(re.findall(r"<b>(.*?)</b>", q["kok"], re.S))
            q["kok_tipi"] = "olumsuz" if (q["mantik"].startswith("K3") or "<u>" in b) else ("öncüllü" if q["mantik"].startswith("K1") else "olumlu")
        dengele5(S)
        yaz(S, SET + "/sorular.json", 5, *KAZ, set_no=n, hafta=H, kod_onek="T5_Y13", baslik_konu="Yazıda Söz Varlığı")
        p = SET + "/sorular.json"; d = json.load(open(p)); [duzelt(q) for q in d["sorular"]]; d["set_no"] = f"{n:02d}"; json.dump(d, open(p, "w"), ensure_ascii=False, indent=1)
