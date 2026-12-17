import json, sys
OC = "İTA.8.1.1 Avrupa'daki gelişmelerin etkisiyle Osmanlı Devleti'nin 20. yüzyılın başlarındaki siyasi ve sosyal durumunu kavrar."
S = []
def q(**k):
    k.setdefault("ogrenme_ciktisi", OC); k.setdefault("baglam", False); k.setdefault("uyaranlar", []); k.setdefault("surum", 1)
    k["no"] = len(S) + 1; S.append(k)

q(beceri="kavram ilişkilendirme", zorluk="kolay", uyaran="metin", kok_tipi="olumlu",
  kok="1789'da Fransa'da başlayan ihtilal; eşitlik, özgürlük, adalet ve milliyetçilik gibi fikirleri bütün dünyaya yaydı. Bu fikirlerden etkilenen pek çok topluluk, kendi devletini kurmak için harekete geçti. Farklı milletleri bir arada yöneten imparatorluklar ise bu durumdan derinden sarsıldı.\n\nBuna göre Osmanlı Devleti'nin dağılma sürecine girmesinde en çok etkili olan fikir aşağıdakilerden hangisidir?",
  secenekler=["Hümanizm", "Mutlakiyet", "Merkantilizm", "Milliyetçilik"], cevap="D",
  ilke="Fransız İhtilali'nin yaydığı milliyetçilik fikri, çok uluslu devletlerde ayrılık hareketlerine yol açtı.",
  veri="Metinde toplulukların kendi devletlerini kurmak istediği ve çok uluslu imparatorlukların sarsıldığı söyleniyor.",
  sonuc="Toplulukları ayrı devlet kurmaya yönelten fikir milliyetçiliktir. Cevap D.",
  celdiriciler={"A": "Hümanizm Rönesans döneminde insanı merkeze alan düşüncedir; ayrılık hareketiyle ilgisi yoktur.",
                "B": "Mutlakiyet, hükümdarın sınırsız yetkisidir; ihtilal tam tersine bu yönetime karşı çıkmıştır.",
                "C": "Merkantilizm bir ekonomi anlayışıdır; toplulukların devlet kurma isteğini açıklamaz."})

q(beceri="neden-sonuç", zorluk="orta", uyaran="metin", kok_tipi="olumlu",
  kok="18. yüzyılın ikinci yarısında İngiltere'de buhar gücünün üretimde kullanılmasıyla Sanayi İnkılabı başladı. El tezgâhlarının yerini fabrikalar aldı ve mallar çok daha hızlı, ucuz ve bol üretilmeye başlandı. Seri üretim yapan Avrupa devletleri bu kez ucuz ham madde ve ürünlerini satabilecekleri yeni pazarlar aramaya yöneldi.\n\nBu gelişmenin Osmanlı Devleti'ne etkisi aşağıdakilerden hangisidir?",
  secenekler=["Osmanlı'da milliyetçilik fikrinin yayılması",
              "Osmanlı'da fabrika sayısının Avrupa'yı geçmesi",
              "Osmanlı'nın Avrupa malları için açık pazar hâline gelmesi",
              "Osmanlı ile Avrupa arasındaki ticaretin tamamen durması"], cevap="C",
  ilke="Sanayi İnkılabı ekonomik bir gelişmedir; Avrupa'nın ham madde ve pazar ihtiyacını artırmıştır.",
  veri="Metin: Avrupa devletleri ürünlerini satacak yeni pazarlar aramıştır.",
  sonuc="Sanayileşmemiş Osmanlı, Avrupa'nın ucuz mallarının satıldığı açık pazar olmuştur. Cevap C.",
  celdiriciler={"A": "Milliyetçiliği yayan Sanayi İnkılabı değil, Fransız İhtilali'dir.",
                "B": "Osmanlı sanayileşmede geride kalmıştır; metin de tersini düşündürür.",
                "D": "Pazar arayışı ticareti durdurmamış, artırmıştır."})

q(beceri="çıkarım", zorluk="orta", uyaran="metin", kok_tipi="öncüllü",
  kok="Osmanlı Devleti, 19. yüzyılda dağılmayı önlemek için bir dizi düzenleme yaptı. 1839'da ilan edilen Tanzimat Fermanı ile padişah, ilk kez kendi yetkilerini sınırlandırdı ve herkesin can ve mal güvenliğinin sağlanacağını duyurdu. 1856'daki Islahat Fermanı gayrimüslimlere yeni haklar tanıdı. 1876'da ilk anayasa olan Kanun-i Esasi ilan edildi ve halkın seçtiği temsilcilerden oluşan Meclis-i Mebusan açıldı.\n\nBu bilgilere göre,\nI. Osmanlı Devleti yaşadığı sorunlara çözüm aramıştır.\nII. Yapılan düzenlemeler azınlık isyanlarını tamamen sona erdirmiştir.\nIII. Kanun-i Esasi ile halk, temsilcileri aracılığıyla yönetime katılmıştır.\n\nyargılarından hangilerine ulaşılabilir?",
  secenekler=["Yalnız I", "Yalnız II", "I ve III", "II ve III"], cevap="C",
  ilke="Metinden ulaşılabilen yargı, metindeki bilgiye dayanmalıdır.",
  veri="Dağılmayı önlemek için düzenlemeler yapılmıştır (I). Halkın seçtiği temsilcilerden oluşan meclis açılmıştır (III). İsyanların sona erdiğine dair bilgi yoktur (II).",
  sonuc="I ve III'e ulaşılır. Cevap C.",
  celdiriciler={"A": "III de metindeki Meclis-i Mebusan bilgisinden çıkar.",
                "B": "II'ye metinden ulaşılamaz; isyanlar sonraki yıllarda da sürmüştür.",
                "D": "II'ye ulaşılamaz."})

q(beceri="eşleştirme", zorluk="orta", uyaran="tablo", kok_tipi="öncüllü",
  kok="Aşağıdaki tabloda Avrupa'da yaşanan bazı gelişmeler ve bunların Osmanlı Devleti'ne etkileri eşleştirilmiştir.\n\nTablodaki eşleştirmelerden hangileri doğrudur?",
  tablo={"baslik": ["", "Avrupa'daki gelişme", "Osmanlı Devleti'ne etkisi"],
         "satirlar": [["I", "Fransız İhtilali", "Milliyetçilik fikrinin etkisiyle azınlık isyanları başladı."],
                      ["II", "Sanayi İnkılabı", "Avrupa'nın ucuz ve bol ürünleri karşısında el sanatları geriledi."],
                      ["III", "Sanayi İnkılabı", "Osmanlı, Avrupa'ya fabrika ürünü satan bir ülke hâline geldi."]]},
  secenekler=["Yalnız I", "I ve II", "I ve III", "I, II ve III"], cevap="B",
  ilke="Fransız İhtilali siyasi, Sanayi İnkılabı ekonomik sonuçlar doğurmuştur.",
  veri="I: milliyetçilik → isyan, doğru. II: ucuz Avrupa malı → el sanatları geriledi, doğru. III: Osmanlı ham madde satan, hazır ürün alan ülke olmuştur; yanlış.",
  sonuc="I ve II doğrudur. Cevap B.",
  celdiriciler={"A": "II de doğru bir eşleştirmedir.",
                "C": "III yanlıştır; Osmanlı fabrika ürünü satan değil, alan ülke olmuştur.",
                "D": "III yanlış olduğu için hepsi doğru değildir."})

q(beceri="çıkarım", zorluk="kolay", uyaran="metin", kok_tipi="olumlu",
  kok="Kırım Savaşı sırasında ilk kez dış borç alan Osmanlı Devleti, sonraki yıllarda borçlarını ödeyemez duruma geldi. 1881'de kurulan Düyun-ı Umumiye İdaresi, Osmanlı'nın bazı vergi gelirlerini doğrudan toplamaya ve bu gelirleri alacaklı devletlere aktarmaya başladı.\n\nBu gelişme Osmanlı Devleti'nin en çok hangi alandaki bağımsızlığını zedelemiştir?",
  secenekler=["Ekonomik", "Askerî", "Hukuki", "Kültürel"], cevap="A",
  ilke="Bir devletin vergi gelirlerinin yabancılarca toplanması ekonomik bağımsızlığı zedeler.",
  veri="Düyun-ı Umumiye Osmanlı'nın vergi gelirlerini toplayıp alacaklılara aktarmıştır.",
  sonuc="Zarar gören alan ekonomidir. Cevap A.",
  celdiriciler={"B": "Metinde ordu ya da savaş gücüne dair bir kısıtlama yoktur.",
                "C": "Yargı ve kanunlarla ilgili bir bilgi verilmemiştir.",
                "D": "Dil, eğitim ya da sanatla ilgili bir etki söz konusu değildir."})

q(beceri="belge yorumlama", zorluk="orta", uyaran="metin", kok_tipi="olumlu",
  kok="1838'de Osmanlı Devleti ile İngiltere arasında imzalanan Balta Limanı Ticaret Antlaşması'nın bazı maddeleri şunlardır:\n\n• İngiliz tüccarlar Osmanlı ülkesinin her yerinde serbestçe ticaret yapabilecektir.\n• İngiltere'den gelen mallardan düşük gümrük vergisi alınacaktır.\n• Bazı malların alım satımını devlete bırakan tekel uygulaması kaldırılacaktır.\n\nBu maddelerin Osmanlı ekonomisine etkisi hakkında aşağıdakilerden hangisi söylenebilir?",
  secenekler=["Osmanlı'nın gümrük gelirleri artmıştır.",
              "Yerli üreticinin yabancı mallarla rekabet gücü azalmıştır.",
              "Osmanlı sanayisi İngiltere sanayisinin önüne geçmiştir.",
              "Osmanlı Devleti dış ticareti yabancılara kapatmıştır."], cevap="B",
  ilke="Düşük gümrük vergisi yabancı malları ucuzlatır; yerli üretim zor durumda kalır.",
  veri="İngiliz tüccar her yerde serbest, İngiliz mallarından düşük vergi alınacak, tekel kalkacak.",
  sonuc="Ucuz İngiliz malları karşısında yerli üretici rekabet edemez. Cevap B.",
  celdiriciler={"A": "Vergi oranı düşürüldüğü için gümrük gelirleri artmaz.",
                "C": "Antlaşma Osmanlı sanayisini zayıflatmıştır.",
                "D": "Antlaşma ticareti kapatmamış, yabancılara açmıştır."})

q(beceri="çıkarım", zorluk="zor", uyaran="metin", kok_tipi="olumsuz",
  kok="20. yüzyılın başında Osmanlı Devleti; Türk, Arap, Rum, Ermeni, Bulgar ve Arnavut gibi pek çok topluluğu bir arada yönetiyordu. Milliyetçilik akımının etkisiyle Balkanlardaki topluluklar ayrılık hareketlerine girişti. Avrupa devletleri ise azınlıkların haklarını koruma bahanesiyle Osmanlı'nın iç işlerine sık sık karıştı. Ekonomide dışa bağımlılık artarken devlet, toprak kayıplarını durdurmanın yollarını arıyordu.\n\nBu metne göre aşağıdakilerden hangisi <u>söylenemez</u>?",
  secenekler=["Osmanlı Devleti'nin nüfusu farklı milletlerden oluşmaktadır.",
              "Avrupa devletleri azınlık sorununu kendi çıkarları için kullanmıştır.",
              "Osmanlı Devleti Balkanlarda yeni topraklar kazanarak büyümüştür.",
              "Osmanlı Devleti ekonomik bağımsızlığını tam olarak koruyamamıştır."], cevap="C",
  ilke="Söylenemez kökünde metinle çelişen ya da metinde dayanağı olmayan seçenek aranır.",
  veri="Metin çok uluslu yapı (A), 'bahanesiyle' iç işlere karışma (B), dışa bağımlılık (D) ve toprak kayıpları bilgisini verir.",
  sonuc="Metin toprak kaybından söz eder; toprak kazanma bilgisiyle çelişir. Cevap C.",
  celdiriciler={"A": "Metinde sayılan topluluklar çok uluslu yapıyı gösterir.",
                "B": "'Bahanesiyle' sözü Avrupa'nın gerçek amacının kendi çıkarı olduğunu gösterir.",
                "D": "'Ekonomide dışa bağımlılık arttı' bilgisi bunu destekler."})

q(beceri="kronoloji", zorluk="zor", uyaran="şema", kok_tipi="öncüllü", gorsel="gorseller/8.svg",
  cizim={"tur": "zaman şeridi", "tarif": "Soldan sağa altı olay: 1789 Fransız İhtilali, 1804 Sırp İsyanı (ilk milliyetçi isyan), 1839 Tanzimat Fermanı, 1876 Kanun-i Esasi ve I. Meşrutiyet, 1881 Düyun-ı Umumiye kuruldu, 1908 II. Meşrutiyet.", "etiketler": [], "veri": {}, "sizdirma": "Yalnız yıl ve olay adı; yorum yok."},
  kok="Aşağıdaki zaman şeridinde Avrupa'da ve Osmanlı Devleti'nde yaşanan bazı gelişmeler gösterilmiştir.\n\nBuna göre,\nI. Osmanlı'daki ilk milliyetçi isyan, Fransız İhtilali'nden sonra çıkmıştır.\nII. Osmanlı Devleti ilk anayasasını Düyun-ı Umumiye kurulduktan sonra ilan etmiştir.\nIII. Osmanlı'da meşrutiyet yönetimine ilk kez 20. yüzyılda geçilmiştir.\n\nyargılarından hangileri doğrudur?",
  secenekler=["Yalnız I", "Yalnız II", "I ve III", "II ve III"], cevap="A",
  ilke="Kronolojide olayların sırası yıllarla, yüzyıl ise yılın ilk iki basamağına 1 eklenerek bulunur.",
  veri="1804 > 1789 (I doğru). Kanun-i Esasi 1876 < 1881 (II yanlış). I. Meşrutiyet 1876 yani 19. yüzyıl (III yanlış).",
  sonuc="Yalnız I doğrudur. Cevap A.",
  celdiriciler={"B": "Anayasa (1876), Düyun-ı Umumiye'den (1881) önce ilan edilmiştir.",
                "C": "İlk meşrutiyet 1876'dadır; 20. yüzyıl değil, 19. yüzyıldır. 1908 ikinci meşrutiyettir.",
                "D": "II ve III yanlıştır."})

q(beceri="çıkarım", zorluk="orta", uyaran="metin", kok_tipi="öncüllü",
  kok="19. yüzyılda Avrupa'daki gelişmelerin etkisiyle Osmanlı Devleti'nde Mekteb-i Tıbbiye ve Mekteb-i Harbiye gibi yeni okullar açıldı. Bu okullarda yetişen aydınlar, Avrupa'daki özgürlük ve meşrutiyet fikirlerini benimsedi ve padişahın yetkilerinin sınırlanmasını istedi. Gazete ve dergilerin artmasıyla bu fikirler halk arasında da konuşulmaya başlandı.\n\nBu metne göre,\nI. Eğitimdeki yenilikler yeni bir aydın kesimin yetişmesini sağlamıştır.\nII. Basın, fikirlerin yayılmasında etkili olmuştur.\nIII. Yeni okullarda yetişenler yönetim anlayışının değişmesini istemiştir.\n\nyargılarından hangilerine ulaşılabilir?",
  secenekler=["Yalnız I", "I ve II", "II ve III", "I, II ve III"], cevap="D",
  ilke="Her yargı metindeki bir cümleyle karşılanmalıdır.",
  veri="Yeni okullarda aydınlar yetişti (I). Gazete ve dergilerle fikirler halka yayıldı (II). Aydınlar padişahın yetkilerinin sınırlanmasını istedi (III).",
  sonuc="Üç yargıya da ulaşılır. Cevap D.",
  celdiriciler={"A": "II ve III de metinde karşılığı olan yargılardır.",
                "B": "III, 'padişahın yetkilerinin sınırlanmasını istedi' cümlesinden çıkar.",
                "C": "I, 'bu okullarda yetişen aydınlar' ifadesinden çıkar."})

q(beceri="kavram", zorluk="kolay", uyaran="metin", kok_tipi="olumlu",
  kok="19. yüzyılda toprak kaybeden, ekonomik sıkıntı yaşayan ve iç karışıklıklarla uğraşan Osmanlı Devleti için Avrupa'da \"hasta adam\" benzetmesi kullanılmaya başlandı. Büyük Avrupa devletleri, Osmanlı topraklarının nasıl paylaşılacağı konusunda kendi aralarında görüşmeler yaptı.\n\nAvrupa tarihinde bu durum aşağıdaki kavramlardan hangisiyle ifade edilir?",
  secenekler=["Doğu Sorunu (Şark Meselesi)", "Kapitülasyonlar", "Meşrutiyet", "Tanzimat"], cevap="A",
  ilke="Avrupa devletlerinin Osmanlı topraklarını paylaşma planlarına Doğu Sorunu denir.",
  veri="Metin: Avrupa devletleri Osmanlı topraklarının paylaşılmasını görüşmüştür.",
  sonuc="Bu durum Doğu Sorunu (Şark Meselesi) kavramıyla açıklanır. Cevap A.",
  celdiriciler={"B": "Kapitülasyonlar yabancılara verilen ticari ve hukuki ayrıcalıklardır.",
                "C": "Meşrutiyet, padişahın yanında halkın seçtiği meclisin bulunduğu yönetimdir.",
                "D": "Tanzimat, Osmanlı'nın kendi yaptığı yenilik dönemidir; paylaşım planı değildir."})

q(beceri="neden-sonuç", zorluk="kolay", uyaran="metin", kok_tipi="olumlu",
  kok="Sanayi İnkılabı'ndan sonra fabrikalarında üretim yapan Avrupa devletleri, ucuz ham madde bulmak ve ürünlerini satabilecekleri pazarlar edinmek için Asya ve Afrika'da yeni topraklar ele geçirmeye başladı. Bu yarışta Osmanlı toprakları da hedef hâline geldi.\n\nBuna göre Avrupa devletlerinin Osmanlı topraklarına yönelmesinin temel nedeni aşağıdakilerden hangisidir?",
  secenekler=["Dinî birliği sağlamak", "Ekonomik çıkar elde etmek", "Osmanlı'ya askerî yardım etmek", "Meşrutiyet yönetimini yaymak"], cevap="B",
  ilke="Sömürgecilik, sanayileşen devletlerin ham madde ve pazar ihtiyacından doğmuştur.",
  veri="Metin: amaç ucuz ham madde ve ürünlere pazar bulmaktır.",
  sonuc="Temel neden ekonomik çıkardır. Cevap B.",
  celdiriciler={"A": "Metinde din ile ilgili bir amaç yoktur.",
                "C": "Avrupa devletleri yardım için değil, toprak ele geçirmek için yönelmiştir.",
                "D": "Yönetim biçimi yaymakla ilgili bilgi verilmemiştir."})

q(beceri="karşılaştırma", zorluk="zor", uyaran="metin", kok_tipi="olumlu",
  kok="Avrupa'da yaşanan iki büyük gelişme Osmanlı Devleti'ni farklı yönlerden etkiledi. Bunlardan biri, toplulukların kendi devletlerini kurma isteğini güçlendirerek Osmanlı'nın siyasi birliğini sarstı. Diğeri ise Osmanlı'yı Avrupa'ya ham madde satan, Avrupa'dan ise hazır ürün alan bir ülke hâline getirdi.\n\nMetinde sözü edilen gelişmeler ve Osmanlı'yı etkiledikleri alanlar aşağıdakilerin hangisinde doğru verilmiştir?",
  secenekler=["Sanayi İnkılabı: siyasi · Fransız İhtilali: ekonomik",
              "Rönesans: siyasi · Reform: ekonomik",
              "Reform: siyasi · Sanayi İnkılabı: ekonomik",
              "Fransız İhtilali: siyasi · Sanayi İnkılabı: ekonomik"], cevap="D",
  ilke="Ayrılık hareketlerine yol açan milliyetçilik Fransız İhtilali'nin, ham madde ve pazar arayışı Sanayi İnkılabı'nın sonucudur.",
  veri="Birinci gelişme siyasi birliği sarsmıştır; ikinci gelişme ticaret ve üretim yapısını değiştirmiştir.",
  sonuc="Fransız İhtilali siyasi, Sanayi İnkılabı ekonomik alanda etkilidir. Cevap D.",
  celdiriciler={"A": "Gelişmelerin etki alanları ters eşleştirilmiştir.",
                "B": "Rönesans ve Reform metinde anlatılan etkileri doğurmamıştır.",
                "C": "Reform din alanında bir gelişmedir; ayrılık hareketlerini başlatmamıştır."})

d = {"kademe": "ortaokul", "ders": "T.C. İnkılap Tarihi ve Atatürkçülük", "ders_kod": "inkilap", "sinif": 8, "program": "2018",
     "baslik": "İTA.8.1.1 · Avrupa'daki Gelişmeler ve Osmanlı · LGS Kazanım Testi", "sinav_profili": "LGS", "sorular": S}
json.dump(d, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(S))
