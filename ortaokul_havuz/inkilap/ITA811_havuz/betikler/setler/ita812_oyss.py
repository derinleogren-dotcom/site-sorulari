"""İTA.8.1.2 OYSS havuzu (15 madde, açık uçlu a/b/c)."""
import sys, os, json, shutil; sys.path.insert(0, "/home/claude/fw/standart/araclar"); sys.path.insert(0, "/mnt/project-files/gorseller/inkilap/8")
from hv import KOK, ciz, OC as OCS
import gkit as G
import ink_ortak as I
import importlib.util
spec = importlib.util.spec_from_file_location("v812", "/mnt/project-files/gorseller/inkilap/8/ITA.8.1.2/sahneler.py"); V = importlib.util.module_from_spec(spec); spec.loader.exec_module(V)
os.environ["VK_SVG"] = "0"
K = KOK / "8_ITA812_Yazili"; g = K / "gorseller"; g.mkdir(parents=True, exist_ok=True); P = K / "sorular.json"
OC = OCS["İTA.8.1.2"]
def kay(s, n): s.kaydet(str(g / str(n)), png_genislik=1600); return f"gorseller/{n}.png"

def M(no, zorluk, uyaran, kok, parts, ilke, sonuc, **ek):
    q = dict(zorluk=zorluk, uyaran=uyaran, kok_tipi="olumlu", kok=kok, parts=[dict(label=l, kok=k, puan=p, beklenen=b) for l, k, p, b in parts],
             ilke=ilke, sonuc=sonuc, ogrenme_ciktisi=OC, baglam=uyaran != "uyaransız", uyaranlar=[], surum=1, tur="açık uçlu", no=no)
    q["puan"] = sum(p["puan"] for p in q["parts"])
    q["beklenen"] = " ".join(f'{p["label"]}) {p["beklenen"]}' for p in q["parts"])
    q.update(ek); return q

Y = []
# 1 anne-baba balonları
s = V.V13(); I.doldur(s, ["Oğlum geleneksel usulde eğitim veren, ilahilerle başlanan okula gitsin.", "Oğlum yeni yöntemlerle eğitim veren, sıralı ve tahtalı okula gitsin."], fs=40)
Y.append(M(1, "kolay", "resim", "Mustafa Kemal okul çağına geldiğinde annesi Zübeyde Hanım ile babası Ali Rıza Efendi, onun hangi okula gideceği konusunda farklı düşünüyordu. Görselde anne ve babanın görüşleri konuşma balonlarıyla verilmiştir.\n\nGörsele ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Annesinin istediği okul türünün adını yazınız.", 5, "Mahalle mektebi."),
   ("b", "Babasının istediği okulun adını yazınız.", 5, "Şemsi Efendi Mektebi (yeni usul okul)."),
   ("c", "Bu anlaşmazlığın nasıl sonuçlandığını ve bunun Mustafa Kemal'in eğitimine katkısını açıklayınız.", 8, "Önce annesinin isteğiyle mahalle mektebine başladığı, kısa süre sonra babasının isteğiyle Şemsi Efendi Mektebine geçtiği (4 puan); böylece çağdaş eğitim yöntemleriyle erken yaşta tanıştığı doğrultusundaki yanıtlar (4 puan).")],
  "Mustafa Kemal mahalle mektebinden sonra babasının isteğiyle yeni usul Şemsi Efendi Mektebine geçerek çağdaş eğitimle tanışmıştır.", "a) Mahalle mektebi b) Şemsi Efendi Mektebi c) Şemsi Efendi'ye geçti; çağdaş eğitimle tanıştı",
  gorsel=kay(s, 1), cizim=ciz("sahne", "Anne ve baba figürü, üstlerinde konuşma balonları (okul adı yazılı değil).", "Claude (vektorkit karma)")))

# 2 harita (T04/2 ile aynı harita; 2. kullanım)
shutil.copy(KOK / "ITA812/T04/gorseller/2.png", g / "2.png")
Y.append(M(2, "kolay", "resim", "Yukarıdaki haritada Mustafa Kemal'in öğrenim hayatı boyunca bulunduğu üç şehir I, II ve III ile gösterilmiştir.\n\nHaritaya ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
  [("a", "I numaralı şehrin adını ve Mustafa Kemal'in bu şehirde okuduğu okulu yazınız.", 5, "Manastır; Askerî İdadi."),
   ("b", "III numaralı şehrin adını ve Mustafa Kemal'in bu şehirde okuduğu iki okulu yazınız.", 6, "İstanbul; Harbiye ve Harp Akademisi (şehir 2, her okul 2 puan)."),
   ("c", "Farklı şehirlerde öğrenim görmesinin Mustafa Kemal'in kişiliğine bir katkısını yazınız.", 5, "Farklı çevreleri, insanları ve sorunları tanıması; ufkunun genişlemesi; bağımsız yaşamayı öğrenmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
  "Mustafa Kemal Selanik, Manastır ve İstanbul'da okumuş; bu şehirler onun dünya görüşünü genişletmiştir.", "a) Manastır, Askerî İdadi b) İstanbul, Harbiye ve Harp Akademisi c) Farklı çevreleri tanıma",
  gorsel="gorseller/2.png", cizim=ciz("harita", "Balkanlar kara haritası, üç numaralı halka ve aralarında çizgiler (yer adı yazılı değil).", "Claude (vektorkit harita)")))

# 3 Kemal adı
Y.append(M(3, "orta", "metin", "Mustafa Kemal, Askerî Rüştiyede okurken matematik dersine büyük ilgi duydu. Problemleri çoğu zaman sınıf arkadaşlarından önce çözüyor, öğretmeninin derslerde ona görev verdiği oluyordu. "
  "Bir gün öğretmeni, “Oğlum, senin de adın Mustafa, benim de. Bu böyle olmayacak, arada bir fark bulunmalı. Bundan sonra senin adın Mustafa Kemal olsun.” dedi.\n\nMetne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Metinde sözü edilen Askerî Rüştiyenin bulunduğu şehri yazınız.", 4, "Selanik."),
   ("b", "Metinden hareketle Mustafa Kemal'in öğrenciliğiyle ilgili bir çıkarımda bulununuz.", 6, "Çalışkan, başarılı, öğretmenlerinin takdirini kazanan bir öğrenci olduğu doğrultusundaki yanıtlar doğru kabul edilir."),
   ("c", "Bir öğretmenin öğrencisine bu şekilde değer vermesinin öğrencinin kişiliği üzerindeki olası etkisini açıklayınız.", 6, "Özgüveninin artması, kendine güvenen ve başarıya yönelen bir kişilik geliştirmesi, derse ilgisinin artması doğrultusundaki yanıtlar doğru kabul edilir.")],
  "Askerî Rüştiyedeki başarısı öğretmeninin takdirini kazanmasını sağlamış; bu takdir onun özgüvenini güçlendirmiştir.", "a) Selanik b) Çalışkan, başarılı c) Özgüven"))

# 4 belge: askerî okula giriş
Y.append(M(4, "orta", "belge", "Aşağıda Mustafa Kemal'in askerî okula girişiyle ilgili anlattıklarından sadeleştirilerek alınmış bir bölüm verilmiştir.\n\n"
  "“Mahallemizde bir binbaşı vardı. Oğlu askerî rüştiyeye gidiyor ve okulun üniformasını giyiyordu. Onu böyle gördükçe ben de aynı elbiseyi giymek istiyordum. Sokakta gördüğüm subaylar da bana örnek oluyordu. "
  "Annem asker olmamı istemiyordu. Ben de annemden habersiz sınava girdim ve okulu kazandım.”\n\nBelgeye göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Mustafa Kemal'in askerî okula yönelmesinde etkili olan çevresel bir etkeni belgeden bularak yazınız.", 5, "Mahalledeki askerî öğrencinin üniforması ya da sokakta gördüğü subayların ona örnek olması."),
   ("b", "Annesinin bu konudaki tutumunu belgeden hareketle yazınız.", 4, "Asker olmasını istemiyordu."),
   ("c", "Mustafa Kemal'in sınava annesinden habersiz girmesi onun hangi kişilik özelliğini gösterir? Gerekçesiyle açıklayınız.", 8, "Kararlılık / hedefine bağlılık / kendi kararlarını verebilme (4 puan); karşı çıkılmasına rağmen istediği okulu kazanmak için harekete geçtiği gerekçesi (4 puan).")],
  "Mustafa Kemal çevresindeki örneklerden etkilenerek askerlik mesleğini seçmiş, bu kararını kararlılıkla uygulamıştır.", "a) Üniformalı öğrenci, subaylar b) İstemiyordu c) Kararlılık; gerekçe"))

# 5 tablo: okullar
Y.append(M(5, "kolay", "tablo", "Aşağıdaki tabloda Mustafa Kemal'in askerî öğrenim hayatına ait bilgiler verilmiş, bazı hücreler boş bırakılmıştır.\n\nTablodaki boşlukları dolduracak şekilde aşağıdaki soruları yanıtlayınız.",
  [("a", "Tablodaki a) boşluğuna okulun bulunduğu şehri yazınız.", 4, "Selanik."),
   ("b", "Tablodaki b) boşluğuna okulun adını yazınız.", 4, "Askerî İdadi."),
   ("c", "Tablodaki c) boşluğuna Mustafa Kemal'in Harp Akademisini bitirdiğinde aldığı rütbeyi yazınız.", 5, "Kurmay yüzbaşı.")],
  "Mustafa Kemal'in askerî öğrenimi Selanik, Manastır ve İstanbul'da tamamlanmıştır.", "a) Selanik b) Askerî İdadi c) Kurmay yüzbaşı",
  tablo=dict(baslik=["Okul", "Şehir", "Önemli bilgi"], satirlar=[["Askerî Rüştiye", "a) ……………", "“Kemal” adını aldı."], ["b) ……………", "Manastır", "Ömer Naci ile tanıştı."],
             ["Harbiye", "İstanbul", "1902'de teğmen olarak bitirdi."], ["Harp Akademisi", "İstanbul", "1905'te c) …………… rütbesiyle bitirdi."]])))

# 6 Manastır
Y.append(M(6, "orta", "metin", "Mustafa Kemal, Manastır Askerî İdadisinde okurken şiire meraklı bir arkadaşıyla birlikte şiir okudu, hitabet çalışmaları yaptı. Namık Kemal'in şiirleri onu derinden etkiledi. "
  "Tarih öğretmeni Mehmet Tevfik Bey'in derslerinden etkilendi. Ayrıca Fransızca öğrenmek için çaba gösterdi.\n\nMetne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Metinde sözü edilen, Mustafa Kemal'in edebiyata ve hitabete ilgi duymasında etkili olan arkadaşının adını yazınız.", 4, "Ömer Naci."),
   ("b", "Namık Kemal'in şiirlerinde işlediği ve Mustafa Kemal'i etkileyen iki temayı yazınız.", 6, "Vatan ve hürriyet (özgürlük); millet sevgisi de kabul edilir (her biri 3 puan)."),
   ("c", "Fransızca öğrenmesinin Mustafa Kemal'e sağladığı bir imkânı açıklayınız.", 6, "Avrupa'daki düşünce ve gelişmeleri, Fransız düşünürlerinin eserlerini ilk elden okuyup tanıyabilmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
  "Manastır yıllarında arkadaşları, öğretmenleri ve okudukları Mustafa Kemal'in düşünce dünyasını zenginleştirmiştir.", "a) Ömer Naci b) Vatan, hürriyet c) Avrupa'daki fikirleri tanıma"))

# 7 1897 savaşı
Y.append(M(7, "zor", "metin", "1897 yılında Osmanlı Devleti ile Yunanistan arasında savaş çıktı. Manastır Askerî İdadisinde okuyan Mustafa Kemal, birkaç arkadaşıyla birlikte cepheye gönüllü olarak gitmek istedi; ancak bu isteği kabul edilmedi.\n\n"
  "Metne ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Mustafa Kemal'in cepheye gitme isteğinin kabul edilmemesinin nedenini yazınız.", 4, "Yaşının küçük olması / henüz öğrenci olması."),
   ("b", "Bu davranışın Mustafa Kemal'in hangi kişilik özelliğini gösterdiğini yazınız.", 5, "Vatanseverlik; fedakârlık; cesaret yanıtlarından biri."),
   ("c", "Günümüzde bir öğrencinin aynı kişilik özelliğini savaş dışında nasıl gösterebileceğine bir örnek veriniz.", 7, "Ülkesinin kültürel mirasını korumak, doğayı korumak, ülkesini temsil eden bir yarışmada çalışmak, afet gönüllüsü olmak gibi ülkesine yararlı olma örnekleri doğru kabul edilir.")],
  "Mustafa Kemal genç yaşta vatanı için fedakârlık göstermeye hazır, vatansever bir kişiydi.", "a) Yaşı küçüktü b) Vatanseverlik c) Günümüzden uygun örnek"))

# 8 Gantt (T04/7 ile aynı grafik; 2. kullanım)
shutil.copy(KOK / "ITA812/T04/gorseller/7.png", g / "8.png")
Y.append(M(8, "kolay", "grafik", "Yukarıdaki grafikte Mustafa Kemal'in askerî öğrenim hayatında okuduğu okullar ve bu okullarda bulunduğu yıllar gösterilmiştir.\n\nGrafiğe ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Mustafa Kemal'in Harbiye'ye girdiği yılı grafikten bularak yazınız.", 4, "1899."),
   ("b", "Grafiğe göre Mustafa Kemal'in askerî öğreniminin toplam kaç yıl sürdüğünü işlemiyle birlikte yazınız.", 5, "1905 − 1893 = 12 yıl."),
   ("c", "Mustafa Kemal'in askerî okullarda uzun yıllar okumasının onun kişiliğine bir katkısını yazınız.", 6, "Disiplinli, düzenli, planlı çalışma; sorumluluk; liderlik özelliklerinin gelişmesi doğrultusundaki yanıtlar doğru kabul edilir.")],
  "Mustafa Kemal 1893-1905 arasında askerî okullarda okumuş; bu okullar disiplinli ve planlı bir kişilik kazanmasına katkı sağlamıştır.", "a) 1899 b) 12 yıl c) Disiplin, planlılık",
  gorsel="gorseller/8.png", cizim=ciz("yatay çubuk (zaman) grafiği", "Dört askerî okul, yıllara göre çubuklar.", "matplotlib")))

# 9 Rapla
Y.append(M(9, "orta", "metin", "Ali Rıza Efendi'nin ölümünden sonra Zübeyde Hanım, çocuklarıyla birlikte kardeşinin Rapla'daki çiftliğine taşındı. Mustafa Kemal burada çiftlik işlerine yardım etti; kız kardeşi Makbule ile birlikte tarlayı kargalardan korudu. "
  "Bir süre sonra Zübeyde Hanım, oğlunun okuldan uzak kalmasından endişe ederek onu Selanik'e teyzesinin yanına gönderdi.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Ailenin Rapla'ya taşınmasının nedenini yazınız.", 4, "Babasının ölümü ve ailenin geçim sıkıntısı yaşaması."),
   ("b", "Çiftlik hayatının Mustafa Kemal'e kazandırdığı bir özelliği yazınız.", 5, "Sorumluluk alma, çalışkanlık, doğayı ve köy hayatını tanıma, zorluklara dayanma yanıtlarından biri."),
   ("c", "Zübeyde Hanım'ın oğlunu Selanik'e göndermesinden hareketle onun eğitime bakışı hakkında bir çıkarımda bulununuz.", 6, "Eğitime önem verdiği, oğlunun öğreniminin yarıda kalmasını istemediği doğrultusundaki yanıtlar doğru kabul edilir.")],
  "Rapla dönemi Mustafa Kemal'e sorumluluk kazandırmış; annesi onun öğrenimine devam etmesini sağlamıştır.", "a) Babasının ölümü, geçim sıkıntısı b) Sorumluluk c) Eğitime önem verdi"))

# 10 görüş tartışması
Y.append(M(10, "zor", "metin", "Sınıfta “Kişilik nasıl oluşur?” konusu tartışılıyor.\n\nAli: “Bence insanın kişiliği doğuştan gelir; çevrenin bunda pek etkisi yoktur.”\nZeynep: “Bence kişilik; aile, okul, arkadaşlar ve yaşanılan çevreyle şekillenir.”\n\n"
  "Bu tartışmaya ve Mustafa Kemal'in çocukluk ve öğrenim hayatına göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Zeynep'in görüşünü Mustafa Kemal'in hayatından iki örnekle destekleyiniz.", 8, "Babasının onu yeni usul okula göndermesi; Selanik'in çok kültürlü ortamı; Ömer Naci'nin edebiyat ilgisine etkisi; matematik öğretmeninin takdiri; askerî okulların disiplini; Rapla'daki çiftlik hayatı gibi örneklerden herhangi ikisi (her biri 4 puan)."),
   ("b", "Ali'nin görüşüne karşı bir gerekçe yazınız.", 6, "Mustafa Kemal'in ilgi alanlarının ve düşüncelerinin okuduğu okullar, arkadaşları ve okudukları kitaplarla geliştiği; aynı kişinin farklı çevrelerde farklı özellikler kazandığı doğrultusundaki gerekçeler doğru kabul edilir."),
   ("c", "Siz hangi görüşe katılıyorsunuz? Bir gerekçeyle açıklayınız.", 6, "Öğrenci görüşünü gerekçelendirirse tam puan; hem doğuştan özelliklerin hem çevrenin etkili olduğunu gerekçesiyle yazarsa da tam puan; gerekçesiz seçimde 2 puan.")],
  "Mustafa Kemal'in kişiliği aile, okul, arkadaş ve şehir çevresinin etkisiyle şekillenmiştir.", "a) İki örnek b) Karşı gerekçe c) Gerekçeli görüş"))

# 11 Selanik
Y.append(M(11, "zor", "metin", "19. yüzyılın sonunda Selanik; Türkler, Rumlar, Yahudiler ve Bulgarlar gibi farklı toplulukların bir arada yaşadığı bir liman şehriydi. Limana gelen gemilerle Avrupa'dan mallar, gazeteler ve kitaplar geliyordu. "
  "Şehirde Batı tarzında eğitim veren okullar vardı ve demir yoluyla Avrupa'ya bağlanmıştı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Metinde adı geçen toplulukları dikkate alarak Selanik'in nüfus yapısının bir özelliğini yazınız.", 5, "Çok kültürlü / farklı dil, din ve milletlerden toplulukların bir arada yaşadığı bir yapı olması doğrultusundaki yanıtlar doğru kabul edilir."),
   ("b", "Böyle bir şehirde büyümenin Mustafa Kemal'in kişiliğine bir etkisini açıklayınız.", 7, "Farklı kültürlere karşı açık, hoşgörülü olması; farklı insanları tanıması; dünyayı tanıma merakı kazanması doğrultusundaki yanıtlar doğru kabul edilir."),
   ("c", "Selanik'te yaşayan bir gencin Avrupa'daki yeni düşünceleri, iç bölgelerdeki bir Osmanlı şehrinde yaşayan bir gence göre neden daha kolay tanıyabileceğini açıklayınız.", 7, "Selanik'in liman ve demir yoluyla Avrupa'ya doğrudan bağlı olması sayesinde gazete, kitap ve yeni fikirlerin şehre hızla ulaşması; Batı tarzı okulların ve farklı kültürlerden insanların bulunması doğrultusunda gerekçeli yanıtlar doğru kabul edilir.")],
  "Selanik'in çok kültürlü ve Avrupa'ya açık yapısı Mustafa Kemal'in yeni fikirleri erken tanımasını sağlamıştır.", "a) Çok kültürlü nüfus b) Farklı kültürlere açıklık c) Gazete-kitap, ulaşım bağlantısı"))

# 12 davranış → özellik tablosu
Y.append(M(12, "orta", "tablo", "Aşağıdaki tabloda Mustafa Kemal'in çocukluk ve öğrenim hayatından bazı davranışlar verilmiş, bu davranışların gösterdiği kişilik özellikleri boş bırakılmıştır.\n\nTablodaki her davranışın gösterdiği kişilik özelliğini yazınız.",
  [("a", "Birinci davranışın gösterdiği kişilik özelliğini yazınız.", 5, "Kararlılık / kendi kararını verebilme / hedefine bağlılık."),
   ("b", "İkinci davranışın gösterdiği kişilik özelliğini yazınız.", 5, "Sanatseverlik / edebiyata ilgi / güzel konuşma becerisi."),
   ("c", "Üçüncü davranışın gösterdiği kişilik özelliğini yazınız.", 5, "Yeniliğe ve farklı kültürlere açıklık / öğrenmeye meraklı olma / ileri görüşlülük.")],
  "Mustafa Kemal'in öğrencilik yıllarındaki davranışları kararlı, sanatsever ve yeniliğe açık bir kişiliğin göstergesidir.", "a) Kararlılık b) Sanatseverlik c) Yeniliğe açıklık",
  tablo=dict(baslik=["Davranış", "Kişilik özelliği"], satirlar=[["Askerî okul sınavına annesinden habersiz girip okulu kazanması", "a) ……………………"],
             ["Manastır'da arkadaşıyla şiir okuyup hitabet çalışmaları yapması", "b) ……………………"], ["Avrupa'daki fikirleri tanımak için Fransızca öğrenmeye çalışması", "c) ……………………"]])))

# 13 İstanbul yılları
Y.append(M(13, "zor", "metin", "Mustafa Kemal, İstanbul'da Harbiye ve Harp Akademisinde okuduğu yıllarda gazeteleri ve dönemin yasaklanmış bazı kitaplarını okudu. Ülkenin yönetimindeki aksaklıkları arkadaşlarıyla tartıştı. "
  "Öğrencilik yıllarında arkadaşlarıyla birlikte bu aksaklıkları eleştiren el yazısı bir gazete hazırladılar. Bu çalışmaları gizli yürütmek zorunda kaldılar.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Metinden hareketle Mustafa Kemal'in İstanbul yıllarında ilgilendiği konuları yazınız.", 5, "Ülkenin siyasi sorunları, yönetimdeki aksaklıklar, siyasi gelişmeler doğrultusundaki yanıtlar doğru kabul edilir."),
   ("b", "Öğrencilerin bu çalışmaları gizli yürütmek zorunda kalmasının nedenini açıklayınız.", 6, "Dönemin yönetiminin eleştiriye ve yeni fikirlere izin vermemesi, baskı ve yasaklar bulunması doğrultusundaki yanıtlar doğru kabul edilir."),
   ("c", "Bu yılların Mustafa Kemal'in kişiliğine katkısını iki özellikle açıklayınız.", 8, "Eleştirel düşünme, siyasi bilinç, ülke sorunlarına duyarlılık, cesaret, örgütleme/liderlik özelliklerinden herhangi ikisi açıklamasıyla (her biri 4 puan).")],
  "İstanbul yılları Mustafa Kemal'de siyasi bilinç ve ülke sorunlarına duyarlılık geliştirmiştir.", "a) Siyasi sorunlar b) Baskı, yasak c) Eleştirel düşünme, duyarlılık"))

# 14 askerî okul sahnesi (V08, 2. kullanım)
s = V.V08()
Y.append(M(14, "kolay", "resim", "Yukarıdaki görselde bir askerî okul binası canlandırılmıştır.\n\nGörsele ve bilgilerinize göre aşağıdaki soruları yanıtlayınız.",
  [("a", "Mustafa Kemal'in okuduğu askerî okullardan ikisinin adını yazınız.", 6, "Askerî Rüştiye, Askerî İdadi, Harbiye, Harp Akademisi okullarından herhangi ikisi (her biri 3 puan)."),
   ("b", "Askerî okullardaki yaşamın Mustafa Kemal'e kazandırdığı bir özelliği yazınız.", 5, "Disiplin, düzenli ve planlı çalışma, sorumluluk, liderlik yanıtlarından biri."),
   ("c", "Mustafa Kemal'in askerlik mesleğini seçmesinde etkili olan bir nedeni yazınız.", 5, "Çevresinde gördüğü askerî öğrencilerin ve subayların ona örnek olması, üniformadan etkilenmesi, vatanına hizmet etme isteği doğrultusundaki yanıtlar doğru kabul edilir.")],
  "Askerî okullar Mustafa Kemal'e disiplin ve planlı çalışma alışkanlığı kazandırmıştır.", "a) İki askerî okul b) Disiplin c) Çevresindeki örnekler",
  gorsel=kay(s, 14), cizim=ciz("sahne", "İki katlı taş okul binası, önünde dönem üniformalı askerler.", "Claude (vektorkit karma)")))

# 15 kavram haritası
b, hh = G.kavram("Mustafa Kemal'in kişiliğini etkileyen unsurlar", ["Ailesi", "a) ……………", "Selanik'in çok kültürlü yapısı", "b) ……………", "Okuduğu kitaplar", "c) ……………"])
G.save(g / "15.svg", b, hh)
Y.append(M(15, "zor", "resim", "Yukarıdaki kavram haritasında Mustafa Kemal'in kişiliğini etkileyen unsurlardan bazıları verilmiş, üç dal a), b) ve c) ile boş bırakılmıştır.\n\nKavram haritasına göre aşağıdaki soruları yanıtlayınız.",
  [("a", "a) dalına yazılabilecek bir unsuru yazınız ve Mustafa Kemal'in hayatından bir örnekle açıklayınız.", 6, "Öğretmenleri (Mustafa Bey'in Kemal adını vermesi, Mehmet Tevfik Bey'in tarih dersleri) ya da arkadaşları (Ömer Naci) gibi haritada olmayan uygun bir unsur ve örnek (unsur 3, örnek 3 puan)."),
   ("b", "b) dalına a) dalından farklı bir unsur yazınız ve bir örnekle açıklayınız.", 6, "Askerî okullar (disiplin), Rapla'daki çiftlik hayatı (sorumluluk), yaşadığı şehirler (Manastır, İstanbul), dönemin siyasi olayları (1897 savaşı) gibi uygun bir unsur ve örnek."),
   ("c", "c) dalına a) ve b) dallarından farklı bir unsur yazınız ve bu unsurun Mustafa Kemal'e kazandırdığı bir kişilik özelliğini belirtiniz.", 7, "Uygun ve farklı bir unsur (3 puan) ile ilişkili doğru kişilik özelliği (4 puan).")],
  "Mustafa Kemal'in kişiliği aile, öğretmenler, arkadaşlar, okullar, şehirler ve okumalarla şekillenmiştir.", "a) Öğretmenler b) Askerî okullar c) Arkadaşlar vb.",
  gorsel="gorseller/15.svg", cizim=ciz("kavram haritası", "Merkez ve altı dal; üç dal boş (a, b, c).")))

d = dict(kademe="ortaokul", ders="T.C. İnkılap Tarihi ve Atatürkçülük", ders_kod="inkilap", sinif=8, program="2018",
         baslik="İTA.8.1.2 · Mustafa Kemal'in Çocukluk ve Öğrenim Hayatı · OYSS havuzu (15 madde)", sinav_profili="ortak sınav", kazanim="İTA.8.1.2", sorular=Y)
if P.exists():  # sürüm koru
    eski = {q["no"]: q for q in json.load(open(P))["sorular"]}
    for q in Y:
        e = eski.get(q["no"])
        if e:
            same = all(e.get(k) == q.get(k) for k in ("kok", "parts", "tablo"))
            q["surum"] = e.get("surum", 1) if same else e.get("surum", 1) + 1
json.dump(d, open(P, "w"), ensure_ascii=False, indent=1)
from collections import Counter
print(len(Y), Counter(q["zorluk"] for q in Y), Counter(q["uyaran"] for q in Y), sum(1 for q in Y if q.get("gorsel")))
