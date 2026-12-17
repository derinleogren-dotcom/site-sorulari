"""T.Y.5.16 · Yazım ve noktalama işaretleriyle ilgili kuralları uygulayabilme · Test 01 (20) + OYSS 01 (5)."""
import sys; sys.path.insert(0, "/mnt/project-files/ortaokul_turkce/_calisma/gen5")
from ortak5 import *
K = "T.Y.5.16"; MET = "Yazım ve noktalama işaretleriyle ilgili kuralları uygulayabilme"
H = "1. Tema Oyun Dünyası · 1-6. hafta · yazım ve noktalama"
ETIKETLI = {}
TARIF = {
 "V01": "Okul kermesi duyurusu: \"Kermesimiz 15 Kasım Cuma günü okul bahçesinde yapılacaktır. Elde edilen gelir kütüphanemiz için kullanılacak. Siz de gelirmisiniz? Tüm velilerimizi bekliyoruz\" · Okul Aile Birliği.",
 "V02": "Telefonda mesajlaşma: \"Yarın ankaraya gidiyoruz.\" / \"Ne güzel! Bende gelmek istiyorum.\" / \"Annemle konuşurum, belki gelebilirsin.\" / \"Teşekkür ederim Zeynep\"",
 "V03": "Ahmet Usta'nın Fırını tabelası: \"Pazartesi Kapalıdır.\" yazısı; \"Taze ekmek: 15 TL\", \"Simit: 10 tl\" fiyat kartları.",
 "V04": "Davetiye: \"Sevgili Arkadaşım Can, Doğum günü partime seni de davet ediyorum. Seni aramızda görmek bizi çok mutlu eder. Tarih: 20 aralık 2026 Saat: 14.00 Adres: Gül sokak No: 5\" · Defne.",
 "V05": "Kartpostal: \"Merhaba Dedeciğim, İzmirde çok güzel vakit geçiriyoruz Denize girdik, kumdan kale yaptık. Seni çok özledim\" Torunun Ali; adres: Hasan Yılmaz, Lale Sok. No: 12, Bursa.",
 "V06": "Kütüphane Kuralları levhası: 1. Kütüphanede sessiz olalım. 2. Kitapları yerine koyalım. 3. Kitaplara not yazmayalım 4. Ödünç süresi 15 gündür. 5. Kitaplarımızı Pazartesi günleri teslim edelim. Teşekkür ederiz!",
 "V07": "Okul gazetesi: \"Okulumuz Türkiye birincisi oldu!\" başlığı; \"Atatürk ilkokulu öğrencileri, 23 Nisan'da yapılan resim yarışmasında birinci oldu. Öğrencilerimizi tebrik ediyoruz.\"",
 "V08": "Anı defteri, 12 Ekim 2026: \"Dün akşam babam la parka gittik. Orda arkadaşım Emre'yi gördüm. Emre de bisikletini getirmişti. Birlikte bisiklet sürdük, top oynadık. Çok eğlendik\"",
 "V09": "Sokak levhaları: \"Atatürk Cad.\", \"Çiçek sok.\", \"İstanbul 120 km\", \"Hastane 2 Km\".",
}
kok, SET, V, W = kur(5, K, TARIF, ETIKETLI)
R = "Resmi inceleyiniz.\n\n"
S = []
S.append(Q("K", ["görselli", "metin", "yazım"], "resim", R + "<b>Duyurudaki yazım yanlışı aşağıdakilerin hangisinde doğru biçimde düzeltilmiştir?</b>",
  ["gelirmisiniz → gelir misiniz", "Kasım → kasım", "Okul Aile Birliği → okul aile birliği", "Siz de → Sizde"], "A", "Soru eki \"mi\" kendinden önceki sözcükten ayrı yazılır.", "\"gelirmisiniz\" yanlıştır, \"gelir misiniz\" yazılmalıdır. Belirli bir tarih bildiren ay ve gün adları büyük harfle başlar; \"Siz de\" doğrudur.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: belirli tarihte ay adı büyük yazılır.", "C": "Doğru görünen yanlış sanma: kurum adları büyük harfle başlar.", "D": "Karıştırılan kavram: \"de\" bağlacı ayrı yazılır."}, beceri="mi ekinin yazımı", mantik="K2 belirleme", **V("V01")))
S.append(Q("O", ["görselli", "metin", "noktalama"], "resim", R + "<b>Duyurunun son cümlesinin sonuna hangi noktalama işareti konmalıdır?</b>",
  ["Nokta (.)", "Soru işareti (?)", "Virgül (,)", "İki nokta (:)"], "A", "Tamamlanmış cümlelerin sonuna nokta konur.", "\"Tüm velilerimizi bekliyoruz\" tamamlanmış bir bildirme cümlesidir; sonuna nokta konmalıdır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: soru cümlesi değildir.", "C": "Karıştırılan kavram: cümle bitmiştir.", "D": "Karıştırılan kavram: açıklama yapılmamaktadır."}, beceri="nokta", mantik="K2b noktalama", **V("V01")))
S.append(Q("Z", ["görselli", "metin", "öncüllü"], "resim", R + "Mesajlarla ilgili şu düzeltmeler önerilmiştir:\nI. \"ankaraya\" sözcüğü \"Ankara'ya\" biçiminde yazılmalıdır.\nII. \"Bende gelmek istiyorum.\" cümlesindeki \"Bende\" sözcüğü \"Ben de\" biçiminde yazılmalıdır.\nIII. \"Annemle konuşurum,\" ifadesindeki virgül kaldırılmalıdır.\n\n<b>Hangileri doğru bir düzeltmedir?</b>",
  ["Yalnız I", "I ve II", "II ve III", "I, II ve III"], "B", "Özel adlara gelen ekler kesme işaretiyle ayrılır; \"de\" bağlacı ayrı yazılır.", "I ve II doğrudur. Virgül, sıralı cümleleri ayırmak için doğru kullanılmıştır (III yanlış).", "Doğru olanlar I ve II'dir.",
  {"A": "Eksik adım: II de doğrudur.", "C": "Ters ilişki: III yanlıştır.", "D": "Ters ilişki: III yanlıştır."}, beceri="kesme, de bağlacı", mantik="K1 öncüllü", sabit_sira=True, **V("V02")))
S.append(Q("K", ["görselli", "metin", "tabela"], "resim", R + "<b>Tabeladaki yazım yanlışları aşağıdakilerin hangisinde doğru verilmiştir?</b>",
  ["\"Pazartesi Kapalıdır.\" ve \"10 tl\"", "\"Ahmet Usta'nın\" ve \"15 TL\"", "\"Taze ekmek\" ve \"Simit\"", "\"Fırını\" ve \"Ahmet\""], "A", "Para birimi kısaltması büyük harfle (TL) yazılır; belirli tarih bildirmeyen gün adları küçük harfle başlar.", "\"Pazartesi kapalıdır.\" (belirli tarih yok, cümle içindeki \"kapalıdır\" küçük) ve \"10 TL\" yazılmalıdır.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: ikisi de doğrudur.", "C": "Doğru görünen yanlış sanma: ikisi de doğrudur.", "D": "Doğru görünen yanlış sanma: ikisi de doğrudur."}, beceri="kısaltma, gün adı", mantik="K10 hata bulma", **V("V03")))
S.append(Q("O", ["görselli", "metin", "davetiye"], "resim", R + "<b>Davetiyedeki bilgilerin doğru yazılışı aşağıdakilerin hangisinde birlikte verilmiştir?</b>",
  ["Tarih: 20 Aralık 2026 · Adres: Gül Sokak No: 5", "Tarih: 20 aralık 2026 · Adres: Gül Sokak No: 5", "Tarih: 20 Aralık 2026 · Adres: gül sokak no: 5", "Tarih: 20 aralık 2026 · Adres: Gül sokak No: 5"], "A", "Belirli bir tarih bildiren ay adları ve sokak adlarının her sözcüğü büyük harfle başlar.", "\"Aralık\" belirli bir tarih bildirdiği için, \"Gül Sokak\" bir sokak adı olduğu için büyük harfle yazılır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: ay adı büyük yazılmalıdır.", "C": "Ters ilişki: sokak adı küçük yazılmıştır.", "D": "Eksik adım: davetiyedeki yanlışlar düzeltilmemiştir."}, beceri="büyük harf", mantik="K5 çok sütunlu", **V("V04")))
S.append(Q("K", ["görselli", "metin", "kartpostal"], "resim", R + "<b>Kartpostaldaki yanlışlardan hangisinin düzeltmesi <u>yanlış</u> verilmiştir?</b>",
  ["\"Lale Sok.\" → \"Lale sok\"", "\"İzmirde\" → \"İzmir'de\"", "\"vakit geçiriyoruz\" → \"vakit geçiriyoruz.\"", "\"Seni çok özledim\" → \"Seni çok özledim.\""], "A", "Kısaltmalardan sonra nokta konur; özel adlara gelen ekler kesme işaretiyle ayrılır.", "\"Lale Sok.\" zaten doğrudur; noktayı ve büyük harfi kaldırmak yanlıştır. Diğerleri doğru düzeltmelerdir.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: kesme işareti gerekir.", "C": "Doğru görünen yanlış sanma: cümle sonunda nokta gerekir.", "D": "Doğru görünen yanlış sanma: cümle sonunda nokta gerekir."}, beceri="kesme, kısaltma, nokta", mantik="K3 olumsuz", **V("V05")))
S.append(Q("Z", ["görselli", "metin", "levha"], "resim", R + "<b>Levhadaki kurallardan hangi ikisinde yazım ya da noktalama yanlışı vardır?</b>",
  ["3 ve 5", "1 ve 2", "2 ve 4", "1 ve 4"], "A", "Cümle sonuna nokta konur; belirli tarih bildirmeyen gün adları küçük harfle yazılır.", "3. maddenin sonunda nokta yoktur; 5. maddede \"Pazartesi günleri\" küçük harfle (\"pazartesi günleri\") yazılmalıdır.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: 1 ve 2 doğrudur.", "C": "Eksik adım: 2 ve 4 doğrudur.", "D": "Eksik adım: 1 ve 4 doğrudur."}, beceri="nokta, gün adı", mantik="K10b madde denetimi", **V("V06")))
S.append(Q("O", ["görselli", "metin", "kurum adı"], "resim", R + "<b>Gazetedeki haberde düzeltilmesi gereken yazım yanlışı hangisidir?</b>",
  ["\"Atatürk ilkokulu\" → \"Atatürk İlkokulu\"", "\"23 Nisan'da\" → \"23 nisanda\"", "\"Türkiye\" → \"türkiye\"", "\"oldu!\" → \"oldu?\""], "A", "Kurum adlarının her sözcüğü büyük harfle başlar.", "Okul adı bir kurum adıdır: \"Atatürk İlkokulu\". \"23 Nisan'da\" ve ünlem doğrudur.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: \"23 Nisan'da\" doğrudur.", "C": "Ters ilişki: ülke adı büyük yazılır.", "D": "Ters ilişki: sevinç ünlemle bildirilir."}, beceri="kurum adı", mantik="K2 belirleme", **V("V07")))
S.append(Q("K", ["görselli", "metin", "anı"], "resim", R + "<b>Anı defterindeki yanlışlar aşağıdakilerin hangisinde doğru düzeltilmiştir?</b>",
  ["babam la → babamla · Orda → Orada · eğlendik → eğlendik.", "babam la → babam ile · Orda → Ora da · eğlendik → eğlendik,", "babam la → Babamla · Orda → Orda. · Emre de → Emrede", "babam la → babamla · Emre'yi → Emreyi · eğlendik → eğlendik?"], "A", "\"ile\" eki bitişik yazılabilir; \"orada\" kısaltılmadan yazılır; cümle sonuna nokta konur.", "\"babamla\", \"Orada\" ve son cümle sonunda nokta doğrudur. \"Emre de\" ve \"Emre'yi\" zaten doğrudur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: \"Ora da\" ve virgül yanlıştır.", "C": "Ters ilişki: \"Emre de\" doğrudur.", "D": "Ters ilişki: \"Emre'yi\" doğrudur; soru işareti yanlıştır."}, beceri="ek yazımı", mantik="K5b çok sütunlu", **V("V08")))
S.append(Q("O", ["görselli", "metin", "kısaltma"], "resim", R + "<b>Levhalardan hangi ikisi yanlış yazılmıştır?</b>",
  ["\"Çiçek sok.\" ve \"Hastane 2 Km\"", "\"Atatürk Cad.\" ve \"İstanbul 120 km\"", "\"Atatürk Cad.\" ve \"Çiçek sok.\"", "\"İstanbul 120 km\" ve \"Hastane 2 Km\""], "A", "Sokak adı kısaltması büyük harfle (Sok.), ölçü birimi kısaltması küçük harfle (km) yazılır.", "\"Çiçek Sok.\" ve \"2 km\" olmalıdır.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: ikisi de doğrudur.", "C": "Eksik adım: \"Atatürk Cad.\" doğrudur.", "D": "Eksik adım: \"120 km\" doğrudur."}, beceri="kısaltmalar", mantik="K10 hata bulma", **V("V09")))
S.append(Q("Z", ["metin", "cümle", "de/da"], "metin", "<b>Aşağıdaki cümlelerin hangisinde \"de/da\" yazımı yanlıştır?</b>",
  ["Kardeşimde benimle parka gelecek.", "Kitabı çantamda unuttum.", "Sen de bize katıl.", "Bahçede çiçekler açtı."], "A", "Bağlaç olan \"de/da\" ayrı, bulunma eki olan \"-de/-da\" bitişik yazılır.", "A'da \"de\" bağlaçtır (\"Kardeşim de\"); ayrı yazılmalıdır. B ve D bulunma eki, C bağlaçtır ve doğrudur.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: bulunma ekidir.", "C": "Doğru görünen yanlış sanma: bağlaç ayrıdır.", "D": "Doğru görünen yanlış sanma: bulunma ekidir."}, beceri="de/da", mantik="K3b olumsuz", baglam=False))
S.append(Q("O", ["metin", "cümle", "ki"], "metin", "<b>Aşağıdaki cümlelerin hangisinde \"ki\" doğru yazılmıştır?</b>",
  ["Öyle yorulmuştu ki hemen uyudu.", "Duydumki yarın tatilmiş.", "Masada ki kitabı aldım.", "Bahçedeki ki ağaç büyüdü."], "A", "Bağlaç olan \"ki\" ayrı, sıfat yapan \"-ki\" eki bitişik yazılır.", "A'da \"ki\" bağlaçtır ve ayrı yazılmıştır. \"Duydum ki\" ayrı, \"Masadaki\" bitişik yazılmalıdır; D'de gereksiz \"ki\" vardır.", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: bağlaç ayrı yazılır.", "C": "Karıştırılan kavram: ek bitişik yazılır.", "D": "Karıştırılan kavram: gereksiz tekrar vardır."}, beceri="ki", mantik="K2c yazım", baglam=False))
S.append(Q("K", ["metin", "cümle", "virgül"], "metin", "<b>Aşağıdaki cümlelerin hangisinde virgül yanlış kullanılmıştır?</b>",
  ["Ali, okula gitti ve, ders çalıştı.", "Elma, armut ve muz aldık.", "Ece, bize gel.", "Sabah kalktım, yüzümü yıkadım, kahvaltı yaptım."], "A", "Virgül; eş görevli sözcükleri, seslenmeleri ve sıralı cümleleri ayırır; \"ve\" bağlacından sonra konmaz.", "A'da \"ve\"den sonra virgül konmuştur; bu yanlıştır.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: eş görevli sözcükleri ayırır.", "C": "Doğru görünen yanlış sanma: seslenmeden sonra konur.", "D": "Doğru görünen yanlış sanma: sıralı cümleleri ayırır."}, beceri="virgül", mantik="K3c olumsuz", baglam=False))
S.append(Q("Z", ["metin", "paragraf", "eşleştirme"], "metin", "Noktalama işaretleri:\na) Soru işareti  b) Ünlem  c) İki nokta\n\nCümleler:\n1. Çantama şunları koydum ___ kalem, silgi, defter.\n2. Yarın gelecek misin ___\n3. Eyvah, otobüsü kaçırdık ___\n\n<b>Noktalama işaretleri cümlelerle nasıl eşleştirilmelidir?</b>",
  ["a-2, b-3, c-1", "a-1, b-2, c-3", "a-3, b-2, c-1", "a-2, b-1, c-3"], "A", "Soru cümlesinin sonuna soru işareti, heyecan bildiren cümleye ünlem, açıklama yapılacaksa iki nokta konur.", "Soru (2), heyecan (3), açıklama/örnek (1).", "Doğru eşleştirme A'dadır.",
  {"B": "Karıştırılan kavram: işaretler kaymıştır.", "C": "Karıştırılan kavram: soru ile ünlem yer değiştirmiştir.", "D": "Karıştırılan kavram: ünlem ile iki nokta yer değiştirmiştir."}, beceri="noktalama", mantik="K6 eşleştirme", baglam=False))
S.append(Q("O", ["metin", "paragraf", "görüş"], "metin", "\"Hafta sonu dedemlerin köyü Yeşilova'ya gittik.\" cümlesi için öğrenciler şunları söyledi:\nSelin: \"Yeşilova bir yer adı olduğu için büyük harfle başlamıştır.\"\nBerk: \"'Yeşilova'ya' sözcüğündeki kesme işareti doğru kullanılmıştır.\"\nDefne: \"'Hafta sonu' bitişik yazılmalıdır.\"\n\n<b>Hangi öğrencilerin söyledikleri doğrudur?</b>",
  ["Selin ve Berk", "Yalnız Selin", "Berk ve Defne", "Selin, Berk ve Defne"], "A", "Yer adları büyük harfle başlar ve aldıkları ekler kesmeyle ayrılır; \"hafta sonu\" ayrı yazılır.", "Selin ve Berk doğrudur. \"Hafta sonu\" ayrı yazılır; Defne yanlıştır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: Berk de doğrudur.", "C": "Ters ilişki: Defne yanlıştır.", "D": "Ters ilişki: Defne yanlıştır."}, beceri="özel ad, kesme", mantik="K13 görüş", sabit_sira=True, baglam=False))
S.append(Q("K", ["metin", "uzun şıklı", "karar"], "metin", "<b>Aşağıdaki paragraflardan hangisi yazım ve noktalama kurallarına tamamen uygundur?</b>",
  ["29 Ekim'de okulumuzda bir tören yapıldı. Törende Ece, Kaan ve ben şiir okuduk. Müdürümüz konuşmasında şöyle dedi: \"Cumhuriyet'imizi koruyacağız!\" Tören çok güzeldi.", "29 ekimde okulumuzda bir tören yapıldı. Törende ece, kaan ve ben şiir okuduk. Müdürümüz konuşmasında şöyle dedi \"Cumhuriyetimizi koruyacağız\" Tören çok güzeldi", "29 Ekim'de okulumuzda bir tören yapıldı? Törende Ece Kaan ve ben şiir okuduk. Müdürümüz konuşmasında şöyle dedi: Cumhuriyet'imizi koruyacağız. Tören çok güzeldi!", "29 Ekim'de okulumuz da bir tören yapıldı. Törende Ece, Kaan ve, ben şiir okuduk. Müdürümüz konuşmasında şöyle dedimi: \"Cumhuriyet'imizi koruyacağız!\" Tören çok güzeldi."], "A",
  "Paragrafta büyük harf, kesme, virgül, iki nokta, tırnak ve cümle sonu işaretleri birlikte denetlenir.", "A bütün kurallara uygundur. B'de büyük harf ve noktalama, C'de soru işareti ve virgül, D'de \"okulumuz da\", virgül ve \"dedimi\" yanlıştır.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: büyük harf ve noktalama yanlışları vardır.", "C": "Eksik adım: soru işareti ve virgül yanlıştır.", "D": "Eksik adım: ek ve virgül yanlışları vardır."}, beceri="paragraf denetimi", mantik="Tip3k karar", baglam=False))
S.append(Q("O", ["metin", "cümle", "düzeltme"], "metin", "Kerem'in cümlesi: \"annem ile ankaraya gittik ve orda anıtkabiri ziyaret ettik\"\n\n<b>Bu cümlenin doğru yazılışı hangisidir?</b>",
  ["Annem ile Ankara'ya gittik ve orada Anıtkabir'i ziyaret ettik.", "Annem ile Ankaraya gittik ve orda Anıtkabiri ziyaret ettik.", "annem ile Ankara'ya gittik ve Orada anıtkabir'i ziyaret ettik.", "Annem ile Ankara'ya gittik, ve orada Anıtkabir'i ziyaret ettik?"], "A", "Cümle büyük harfle başlar, özel adlara gelen ekler kesmeyle ayrılır, cümle sonuna nokta konur.", "A'da cümle başı büyük harf, \"Ankara'ya\", \"orada\", \"Anıtkabir'i\" ve nokta doğrudur.", "Doğru cevap A'dır.",
  {"B": "Eksik adım: kesme işaretleri ve nokta yoktur.", "C": "Eksik adım: cümle başı küçük, özel ad küçük yazılmıştır.", "D": "Ters ilişki: \"ve\"den önce virgül ve soru işareti yanlıştır."}, beceri="cümle düzeltme", mantik="Tip3d düzeltme", baglam=False))
S.append(Q("Z", ["görselli", "metin", "dönüştürme"], "resim", R + "<b>Mesajlarda yer alan \"Teşekkür ederim Zeynep\" ifadesinin doğru yazılışı aşağıdakilerden hangisidir?</b>",
  ["Teşekkür ederim, Zeynep.", "Teşekkür ederim zeynep.", "Teşekkür ederim, Zeynep?", "teşekkür ederim Zeynep"], "A", "Seslenmeden önce virgül konur; kişi adları büyük harfle başlar; cümle sonuna nokta konur.", "\"Zeynep\" seslenmedir, önüne virgül konur; cümle bitmiştir, sonuna nokta konmalıdır.", "Doğru cevap A'dır.",
  {"B": "Ters ilişki: kişi adı büyük yazılır.", "C": "Karıştırılan kavram: soru cümlesi değildir.", "D": "Eksik adım: cümle başı küçük, virgül ve nokta yoktur."}, beceri="nokta, virgül, özel ad", mantik="K8 düzeltme seçme", **V("V02")))
S.append(Q("K", ["görselli", "metin", "doğru kullanım"], "resim", R + "<b>Davetiyede aşağıdakilerden hangisi kurala <u>uygun</u> yazılmıştır?</b>",
  ["Saat: 14.00", "20 aralık 2026", "Gül sokak", "Adres: Gül sokak No: 5"], "A", "Saat yazılırken saat ve dakika arasına nokta konur.", "\"Saat: 14.00\" doğrudur. Ay adı ve sokak adı büyük harfle yazılmalıdır.", "Doğru cevap A'dır.",
  {"B": "Doğru görünen yanlış sanma: ay adı büyük yazılmalıdır.", "C": "Doğru görünen yanlış sanma: sokak adı büyük yazılmalıdır.", "D": "Doğru görünen yanlış sanma: sokak adı büyük yazılmalıdır."}, beceri="saat yazımı", mantik="K4 seçme", **V("V04")))
S.append(Q("O", ["metin", "cümle", "boşluk"], "metin", "\"Öğretmenimiz bize şu soruyu sordu ___ ___Bir ağaç kaç yılda büyür___\"\n\n<b>Boşluklara sırasıyla hangi işaretler getirilmelidir?</b>",
  ["İki nokta, tırnak açma, soru işareti ve tırnak kapama", "Nokta, virgül, ünlem", "Virgül, tırnak açma, nokta ve tırnak kapama", "İki nokta, virgül, nokta"], "A", "Aktarılan söz iki noktadan sonra tırnak içinde verilir; soru cümlesi soru işaretiyle biter.", "Doğrusu: ...sordu: \"Bir ağaç kaç yılda büyür?\"", "Doğru cevap A'dır.",
  {"B": "Karıştırılan kavram: aktarılan söz için iki nokta ve tırnak gerekir.", "C": "Eksik adım: soru cümlesi soru işaretiyle biter.", "D": "Eksik adım: tırnak ve soru işareti yoktur."}, beceri="iki nokta, tırnak", mantik="K8b boşluk", baglam=False))

O = []
O.append(M("K", "resim", R,
  [("a", "Duyurudaki iki yazım ve noktalama yanlışını bulup doğrusunu yazınız.", "gelirmisiniz → gelir misiniz · bekliyoruz → bekliyoruz.", 6),
   ("b", "\"15 Kasım Cuma\" ifadesinde ay ve gün adının neden büyük harfle başladığını açıklayınız.", "Belirli bir tarih bildirdiği için", 4)],
  "a ve b doğru: 10 puan.", "a'da her düzeltme 3; b 4 puan.", "Yanlışlar bulunamamış.", **W("V01")))
O.append(M("O", "resim", R,
  [("a", "Kartpostaldaki üç yanlışı bulup doğrusunu yazınız.", "İzmirde → İzmir'de · geçiriyoruz → geçiriyoruz. · özledim → özledim.", 9),
   ("b", "\"Lale Sok.\" yazısındaki noktanın görevini yazınız.", "Kısaltmanın sonuna konan noktadır.", 3)],
  "a ve b doğru: 12 puan.", "a'da her düzeltme 3; b 3 puan.", "Yanlışlar bulunamamış.", **W("V05")))
O.append(M("O", "resim", R,
  [("a", "Anı defterindeki metni yazım ve noktalama yanlışlarını düzelterek yeniden yazınız.", "Dün akşam babamla parka gittik. Orada arkadaşım Emre'yi gördüm. Emre de bisikletini getirmişti. Birlikte bisiklet sürdük, top oynadık. Çok eğlendik.", 9),
   ("b", "\"Emre de\" ifadesindeki \"de\"nin neden ayrı yazıldığını açıklayınız.", "Bağlaç olduğu için (cümleden çıkarılınca anlam bozulmaz)", 3)],
  "a ve b doğru: 12 puan.", "a'da her düzeltme 3; b 3 puan.", "Düzeltme yapılamamış.", **W("V08")))
O.append(M("Z", "resim", R,
  [("a", "Tabeladaki yazım yanlışlarını düzelterek tabelayı yeniden yazınız.", "Pazartesi kapalıdır. / Simit: 10 TL", 6),
   ("b", "Fırına \"Yarın Açığız\" yazılı bir tabela daha asılacak. Bu tabelayı belirli bir tarih bildirecek biçimde, gün ve ay adını kullanarak doğru yazınız.", "Örnek: 21 Aralık Pazartesi günü açığız.", 6)],
  "a ve b doğru: 12 puan.", "a'da her düzeltme 3; b'de büyük harf 3, noktalama 3 puan.", "Düzeltme yapılamamış.", **W("V03")))
O.append(M("Z", "metin", "Okulunuzun kütüphanesinde yapılacak \"Kitap Şenliği\" için velilere bir davet mektubu yazınız. Mektubunuz en az 7 cümle olsun. Mektubunuzda şunlar bulunsun: tarih (gün ve ay adıyla), saat, okulunuzun tam adı, bir sokak adı, bir şehir adına gelen ek (Ankara'da gibi), bir soru cümlesi, bir ünlem cümlesi, iki noktadan sonra yapılan bir sıralama. Yazdıktan sonra yazım ve noktalama kurallarını denetleyip kullandığınız dört kuralı mektubun altına yazınız.",
  [], "Ölçütlerin tamamı: 54 puan.", "Mektup düzeni (hitap, gövde, kapanış) 6; tarih ve saatin doğru yazımı 6; kurum ve sokak adının büyük harfle yazımı 6; özel ada gelen ekte kesme 5; soru ve ünlem cümlesi 8; iki nokta ile sıralama 5; dört kuralın doğru açıklanması 12; genel yazım-noktalama doğruluğu 6.", "Mektup yazılmamış.",
  puan=54, beklenen="\"Sayın Velilerimiz,\" hitabıyla başlayan; 15 Ocak Cuma, Saat: 14.00, Atatürk İlkokulu, Gül Sokak, Ankara'da gibi doğru yazımlar, bir soru ve bir ünlem cümlesi, iki noktadan sonra etkinlik sıralaması içeren ve kullanılan dört kuralı açıklayan mektup.", cevap_mm=140))

bitir(5, K, MET, H, "T5_Y16", "Yazım ve Noktalama", S, O, kok)
