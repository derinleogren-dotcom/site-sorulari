import sys; sys.path.insert(0, "/mnt/project-files/ilkokul_etkinlik/turkce/_kaynak")
from h import *
SEC = [a for a in sys.argv[1:] if not a.startswith("-")]
def yap(k): return not SEC or k in SEC

# ---------------- T.4.3.1 ----------------
if yap("T.4.3.1"): E(4, "T.4.3.1", None, "Noktalamaya Dikkat!", [
 [
  metin("Metni önce sessiz, sonra noktalama işaretlerine dikkat ederek sesli oku.", "Ayşe kapıyı açınca şaşırdı: “Bu ne güzel bir sürpriz!” Masada pasta, balonlar ve hediyeler vardı. "
        "Annesi gülümseyerek sordu: “Doğum günün kutlu olsun, beğendin mi?” Ayşe annesine sarıldı. Sevinçten gözleri parlıyordu.", gorsel_ekle=("4/T.4.3.17/V10", 24)),
  tablo("Metindeki noktalama işaretlerini bul. Okurken ne yaparsın?", ["İşaret", "Metindeki örnek", "Okurken ne yaparım?"], [
   ["Nokta (.)", "?Masada pasta… vardı.", "?Kısa durur, sesimi alçaltırım."], ["Ünlem (!)", "?Bu ne güzel bir sürpriz!", "?Heyecanla, vurgulu okurum."],
   ["Soru (?)", "?…beğendin mi?", "?Sesimi yükselterek soru gibi okurum."]], yuk=9, ikon="oku"),
  isaret("Sessiz okurken nelere dikkat ederim?", [("Dudaklarımı kıpırdatmam.", 1), ("Parmağımla satır takip etmem gerekmez.", 1), ("Kelimeleri fısıldarım.", 0)]),
 ],
 [
  resim("Aynı cümleyi üç farklı işaretle oku. Anlam nasıl değişti? Yaz.", "4/T.4.3.22/V06", gyuk=20, ikon="oku", alt=[
   M("Yarın okul tatil.  /  Yarın okul tatil?  /  Yarın okul tatil!")], satir=2,
   cevap="Nokta bilgi verir, soru işareti soru sorar, ünlem sevinç ya da şaşkınlık bildirir."),
  resim("Ayşe sahnede şiir okuyor. Sesli okumada nelere dikkat etmeli? İki şey yaz.", "3/T.D.3.1/V10", gyuk=22, satir=1, cevap="Noktalamaya uygun durmalı, sesi duyulmalı, tonlama yapmalı."),
  adim("Eşinle metni sırayla sesli okuyun. Birbirinizi dinleyip değerlendirin.", ["Biri okurken diğeri noktalamaya uyup uymadığını izlesin.", "Rolleri değiştirin."],
       rozet="İkili", ikon="grup", cevap="Gözlem."),
 ]],
 ["Noktalama işaretlerine dikkat ederek sesli okuyabiliyorum.", "Sessiz okurken dudaklarımı kıpırdatmıyorum.", "İşaretlerin okumaya etkisini biliyorum."],
 amac="Öğrenci noktalama işaretlerine dikkat ederek sesli ve sessiz okur.",
 materyal=["Etkinlik sayfası"], uygulama=["Metni önce siz model olarak okuyun.", "4. görevi koro hâlinde okutun."], destek="Noktalamaları renkli kalemle işaretlesin.",
 zengin="Kısa bir diyalog yazıp sesli okusun.", olcme="Noktalamaya uygun durak ve tonlama yapıyor mu?", bicim="ikili")

# ---------------- T.4.3.2 ----------------
if yap("T.4.3.2"): E(4, "T.4.3.2", None, "Vurgu ve Tonlama", [
 [
  resim("Cümleyi her seferinde altı çizili kelimeyi vurgulayarak oku. Anlam nasıl değişiyor?", "4/T.4.3.22/V15", gyuk=18, ikon="oku", alt=[
   T(["Cümle", "Ne anlatıyor?"], [["<u>Ece</u> kitabı okudu.", "?Kitabı okuyan Ece'dir, başkası değil."], ["Ece <u>kitabı</u> okudu.", "?Ece'nin okuduğu şey kitaptır."],
                                  ["Ece kitabı <u>okudu</u>.", "?Ece kitabı okumayı bitirdi/yaptı."]], yuk=9)],
   cevap="Vurgulanan kelime cümlenin en önemli bilgisini gösterir."),
  esl("Kahramanların sözlerini uygun ses tonuyla eşleştir.", ["“Yaşasın, kazandık!”", "“Kedim kayboldu…”", "“Dikkat, yol kaygan!”"], ["Uyaran ton", "Sevinçli ton", "Üzgün ton"],
      "Kazandık → sevinçli · Kedim kayboldu → üzgün · Dikkat → uyaran", gorsel_ekle=("4/T.4.3.17/V15", 18)),
  isaret("Telaffuzu doğru okunan kelimeleri işaretle.", [("“geliyorum” yerine “geliyom”", 0), ("“herkes” (her-kes)", 1), ("“yalnız” (yal-nız)", 1), ("“yanlız”", 0)]),
 ],
 [
  metin("Şiiri vurgu ve tonlamaya dikkat ederek oku.", "<b>Yağmur</b><br>Tıp tıp vurur camıma,<br>Selam verir kapıma.<br>Bulut ağlar, toprak güler,<br>Çiçek açar bahçeme!",
        gorsel_ekle=("3/T.O.3.2/V07", 22)),
  yazi("Şiirin hangi dizesini daha coşkulu okudun? Neden?", "Örnek: Son dizeyi; ünlem var, sevinç bildiriyor.", satir=1, ikon="dusun"),
  adim("Tonlama tiyatrosu: “Ne yaptın?” sorusunu kızgın, şaşkın, sevinçli ve meraklı tonlarla söyleyin. Arkadaşlarınız duyguyu tahmin etsin.", ["Kart çek.", "Söyle.", "Tahmin edilsin."],
       rozet="Oyun", cevap="Gözlem."),
 ]],
 ["Vurguyla anlamın değiştiğini fark ediyorum.", "Duyguya uygun tonlama yapıyorum.", "Kelimeleri doğru telaffuz ediyorum."],
 amac="Öğrenci vurgu, tonlama ve telaffuza dikkat ederek okur.",
 materyal=["Etkinlik sayfası", "Duygu kartları"], uygulama=["1. görevi yüksek sesle modelleyin.", "6. görevi sınıfça oynayın."], destek="Önce öğretmeni taklit ederek okusun.",
 zengin="Şiiri ezberleyip sınıfta okusun.", olcme="Tonlaması anlama uygun mu?")

# ---------------- T.4.3.3 ----------------
if yap("T.4.3.3"): E(4, "T.4.3.3", None, "Şiir Okuyorum", [
 [
  metin("Şiiri oku.", "<b>Kar</b><br>Lapa lapa yağar kar,<br>Beyaz olur damlar.<br>Kardan adam yaparız,<br>Burnu havuç, gözü kömür.<br><br>Ellerimiz üşür ama,<br>Kalbimizde bahar var.<br>Annem çağırır pencereden:<br>“Gelin, sıcak çorba var!”",
        gorsel_ekle=("3/T.Y.3.2/V06", 26)),
  tablo("Şiiri incele.", ["Kaç kıta?", "Her kıtada kaç dize?", "Şiirin konusu"], [["?2", "?4", "?Kar ve karda oynayan çocuklar"]], yuk=11, ikon="oku"),
  esl("Şiirdeki ifadeleri anlamlarıyla eşleştir.", ["lapa lapa", "dam", "kalbimizde bahar var"], ["Evin çatısı", "İri iri, bol bol", "Çok mutluyuz, içimiz sıcak"],
      "lapa lapa → iri iri · dam → çatı · kalbimizde bahar → mutluluk"),
 ],
 [
  resimler("Şiirde hangi mevsim anlatılıyor? Altına ✓ koy.", [("4/T.4.3.20/V02", "", "✓", [0, 0, .25, 1]), ("4/T.4.3.20/V02", "", "", [.25, 0, .5, 1]),
   ("4/T.4.3.20/V02", "", "", [.5, 0, .75, 1]), ("4/T.4.3.20/V02", "", "", [.75, 0, 1, 1])], gyuk=18, sutun=25, bos_en=10, cevap="Kış"),
  yazi("Şiirde birbiriyle ses benzerliği olan kelimeleri (uyak) bul ve yaz.", "kar - var · damlar - (yaparız) · bahar - var", satir=1),
  adim("Şiiri grubunuzla koro hâlinde okuyun.", ["Her kıtayı bir grup okusun.", "Son dizeyi hep birlikte söyleyin.", "Duyguya uygun ses tonu kullanın."], rozet="Grup",
       gorsel_ekle=("3/T.D.3.1/V10", 18), cevap="Gözlem."),
 ]],
 ["Şiiri anlamına uygun okuyabiliyorum.", "Şiirin kıta ve dizelerini tanıyorum.", "Şiirdeki duyguyu fark edebiliyorum."],
 amac="Öğrenci şiiri ahenk, vurgu ve tonlamaya dikkat ederek okur; kıta, dize, uyak kavramlarını tanır.",
 materyal=["Etkinlik sayfası"], uygulama=["Şiiri önce siz okuyun.", "6. görevde grupları sırayla okutun."], destek="Şiirin bir kıtasını okusun.",
 zengin="Şiire bir kıta ekleyip okusun.", olcme="Dize sonlarında uygun duruyor mu?", bicim="grup")

# ---------------- T.4.3.5 ----------------
if yap("T.4.3.5"): E(4, "T.4.3.5", None, "Farklı Yazılar Okuyorum", [
 [
  metin("Aynı cümlenin farklı yazı karakterleriyle yazılmış hâllerini oku.",
        "Kitap okumak bizi geliştirir.<br>"
        "<i>Kitap okumak bizi geliştirir.</i><br><b>KİTAP OKUMAK BİZİ GELİŞTİRİR.</b>", gorsel_ekle=("3/T.O.3.1/V11", 20)),
  resim("Gazete sayfasına bak. Başlıklar neden büyük ve kalın yazılır?", "3/T.O.3.2/V14", gyuk=24, satir=1, cevap="Dikkat çekmek ve önemli bilgiyi öne çıkarmak için."),
  esl("Yazı türlerini nerede gördüğünle eşleştir.", ["Büyük harfli yazılar", "El yazısı", "Eğik (italik) yazı"], ["Mektup, kart", "Afiş ve levha başlıkları", "Kitapta önemli kelimeler"],
      "Büyük harf → afiş/levha · El yazısı → mektup · Eğik → önemli kelimeler"),
 ],
 [
  resim("Levhalardaki yazıları oku. Ne anlatıyorlar?", "4/T.4.3.22/V09", gyuk=22, satir=2, cevap="Kütüphane, kafe, otobüs durağı ve hastane yerini gösterir."),
  yazi("El yazısıyla yazılmış bu notu oku ve ne istendiğini yaz.", "Kerem'den çöpü çıkarması ve marketten ekmek alması istenmiş.", satir=1,
       balon="<i>Kerem, okuldan gelince çöpü çıkar, marketten ekmek al. Annen</i>"),
  adim("Sınıfta “yazı avı” yapın: Farklı yazı karakterleri bulun ve okuyun.", ["Kitap, dergi, afiş, ambalaj inceleyin.", "Bulduklarınızı birbirinize okuyun."],
       rozet="Grup", alt=[Y(1)], cevap="Öğrenciye özgü."),
 ]],
 ["Farklı yazı karakterleriyle yazılmış metinleri okuyabiliyorum.", "El yazısını okuyabiliyorum.", "Yazı karakterinin neden seçildiğini anlıyorum."],
 amac="Öğrenci farklı yazı karakterleri ile yazılmış yazıları okur.",
 materyal=["Etkinlik sayfası", "Dergi, ambalaj, afiş örnekleri"], uygulama=["6. görev için sınıfa farklı basılı materyaller getirin."], destek="Büyük harfli yazılarla başlayın.",
 zengin="Kendi adını üç farklı yazı karakteriyle yazsın.", olcme="Farklı karakterleri akıcı okuyabiliyor mu?", bicim="grup")

# ---------------- T.4.3.6 ----------------
if yap("T.4.3.6"): E(4, "T.4.3.6", None, "Okuma Stratejilerim", [
 [
  resim("Kerem büyüteçle ansiklopediye bakıyor. Bir bilgiyi hızla bulmak için ne yapmalı?", "3/T.O.3.1/V04", gyuk=24, satir=1,
        cevap="Göz gezdirerek (tarayarak) okumalı, başlık ve anahtar kelimelere bakmalı."),
  esl("Okuma stratejilerini açıklamalarıyla eşleştir.", ["Göz gezdirme", "Soru sorarak okuma", "Not alarak okuma", "Tahmin ederek okuma"],
      ["Önemli bilgileri yazarım.", "Sonra ne olacağını kestiririm.", "Metne hızla bakıp genel fikir edinirim.", "Okurken kendime sorular sorarım."],
      "Göz gezdirme → hızla bakma · Soru sorma → sorular · Not alma → yazma · Tahmin → kestirme"),
  metin("Metni oku. Okumadan önce başlığa bakıp bir soru yaz.", "<b>Neden Sonbaharda Yapraklar Sararır?</b><br>Yapraklar yeşil rengini klorofil denen maddeden alır. Sonbaharda günler kısalır, "
        "ağaçlar klorofil üretmeyi azaltır. Yeşil renk kaybolunca yapraklardaki sarı ve turuncu renkler görünür. Sonra yapraklar dökülür.",
        alt=[Y(1)], gorsel_ekle=("4/T.4.3.28/V04", 18), cevap="Örnek soru: Yapraklar neden renk değiştirir?"),
 ],
 [
  tablo("Okurken not al.", ["Neden?", "Sonuç"], [["?Günler kısalır.", "?Ağaç az klorofil üretir."], ["?Yeşil renk kaybolur.", "?Sarı, turuncu renkler görünür."]], yuk=10, ikon="yaz"),
  isaret("Bu metni okurken hangi stratejileri kullandın?", [("Başlığa bakıp soru sordum.", 0), ("Not aldım.", 0), ("Bilmediğim kelimeyi (klorofil) metinden çıkardım.", 0)],
         cevap="Öğrenciye özgü."),
  adim("Eşinle “Okuma Dedektifi” olun: Birinize bir bilgi sorulsun, metinde göz gezdirerek en hızlı bulan kazansın.", ["Soru sorun.", "Metinde arayın.", "Bulduğunuz cümleyi okuyun."],
       rozet="Oyun", cevap="Gözlem.", gorsel_ekle=("3/T.O.3.1/V14", 16)),
 ]],
 ["Amacıma uygun okuma stratejisi seçebiliyorum.", "Okurken soru sorup not alabiliyorum.", "Göz gezdirerek bilgi bulabiliyorum."],
 amac="Öğrenci okuma stratejilerini (göz gezdirme, soru sorma, not alma, tahmin) uygular.",
 materyal=["Etkinlik sayfası"], uygulama=["Stratejileri birer örnekle modelleyin."], destek="Önce yalnız göz gezdirmeyle çalışsın.",
 zengin="Bir bilgi metni için kendi soru listesini hazırlasın.", olcme="Amaca uygun strateji seçiyor mu?", bicim="ikili")

# ---------------- T.4.3.7 ----------------
if yap("T.4.3.7"): E(4, "T.4.3.7", None, "Zıt Anlamlar", [
 [
  resimler("Resimlerin altına zıt anlamlı kelime çiftlerini yaz.", [("4/T.4.3.7/V01", "", "büyük - küçük", None), ("4/T.4.3.7/V02", "", "dolu - boş", None),
   ("4/T.4.3.7/V04", "", "uzun - kısa", None), ("4/T.4.3.7/V08", "", "gündüz - gece", None)], gyuk=20, sutun=25, bos_en=30, cevap="büyük-küçük · dolu-boş · uzun-kısa · gündüz-gece"),
  esl("Zıt anlamlıları eşleştir.", ["ağır", "hızlı", "yaşlı", "sıcak"], ["genç", "soğuk", "hafif", "yavaş"], "ağır-hafif · hızlı-yavaş · yaşlı-genç · sıcak-soğuk",
      gorsel_ekle=("4/T.4.3.7/V15", 20)),
  metin("Metindeki altı çizili kelimelerin zıt anlamlılarını yaz.", "Sabah <u>erken</u> kalktım. Hava çok <u>soğuktu</u>. Kalın montumu giydim. Okula <u>yavaş</u> yürüdüm. Sınıf <u>kalabalıktı</u>.",
        alt=[O(["erken ↔ …", "soğuk ↔ …", "yavaş ↔ …", "kalabalık ↔ …"])], cevap="geç · sıcak · hızlı · tenha/boş"),
 ],
 [
  yazi("Zıt anlamlı iki kelimeyi aynı cümlede kullan.", "Örnek: Kedi ağacın tepesine çıktı ama dibine inemedi.", satir=1, gorsel_ekle=("4/T.4.3.7/V10", 20)),
  dy("Doğru mu?", [("“açık” kelimesinin zıt anlamlısı “kapalı”dır.", "D"), ("“mutlu” ile “sevinçli” zıt anlamlıdır.", "Y"), ("“iç” ile “dış” zıt anlamlıdır.", "D")],
     duz="2. Mutlu ile sevinçli yakın anlamlıdır; mutlunun zıttı üzgündür."),
  adim("Zıt anlam oyunu: Biri kelime söylesin, diğeri zıttını hareketle göstersin (büyük-küçük, yukarı-aşağı).", ["Sırayla oynayın.", "Doğru bilen puan alır."], rozet="Hareketli",
       cevap="Gözlem."),
 ]],
 ["Kelimelerin zıt anlamlılarını bulabiliyorum.", "Zıt anlamlıları cümlede kullanabiliyorum.", "Zıt anlam ile yakın anlamı ayırabiliyorum."],
 amac="Öğrenci kelimelerin zıt anlamlılarını bulur ve kullanır.",
 materyal=["Etkinlik sayfası"], uygulama=["6. görevi sınıfta ayakta oynayın."], destek="Resimli kartlarla eşleştirsin.", zengin="Zıt anlamlı kelimelerle bir dörtlük yazsın.",
 olcme="Zıt anlamı doğru buluyor mu, eş anlamla karıştırıyor mu?")

# ---------------- T.4.3.8 ----------------
if yap("T.4.3.8"): E(4, "T.4.3.8", None, "Eş Anlamlılar", [
 [
  esl("Eş anlamlı kelimeleri eşleştir.", ["okul", "öğrenci", "cevap", "kırmızı", "hekim"], ["al", "talebe", "doktor", "yanıt", "mektep"],
      "okul-mektep · öğrenci-talebe · cevap-yanıt · kırmızı-al · hekim-doktor", gorsel_ekle=("4/T.4.1.1/V03", 18)),
  metin("Metindeki altı çizili kelimelerin yerine eş anlamlılarını yaz.", "Dedem <u>ihtiyar</u> ama çok <u>çalışkandır</u>. Her sabah erkenden <u>kalkar</u>, bahçeye <u>gider</u>. "
        "<u>Yaşlı</u> çınarın altında kitap okur.", alt=[Y(2)], cevap="ihtiyar → yaşlı · kalkar → uyanır · yaşlı → ihtiyar (çalışkan → gayretli)"),
  resim("Resimdeki varlığın iki farklı adını yaz.", "4/T.4.3.20/V09", gyuk=22, satir=1, cevap="doktor - hekim; hastane - şifahane"),
 ],
 [
  sinif("Kelimeleri eş anlamlı ve zıt anlamlı çiftler olarak ayır.", [("Eş anlamlı", "A, C, E"), ("Zıt anlamlı", "B, D")],
        ogeler=["A. siyah - kara", "B. siyah - beyaz", "C. soru - sual", "D. eski - yeni", "E. ak - beyaz"], yuk=12),
  yazi("“güzel” kelimesinin eş anlamlısını kullanarak bir cümle yaz.", "Örnek: Bahçemizdeki çiçekler çok hoş kokuyor. (hoş, şirin)", satir=1, gorsel_ekle=("3/T.Y.3.2/V02", 18)),
  adim("Eş anlamlı hafıza oyunu: Kelimeleri kartlara yazın, ters çevirin, eş anlamlı çiftleri bulun.", ["Kartları karıştırın.", "İki kart açın.", "Eş anlamlıysa alın."],
       rozet="Oyun", cevap="Gözlem."),
 ]],
 ["Kelimelerin eş anlamlılarını bulabiliyorum.", "Eş anlamlıları cümlede kullanabiliyorum.", "Eş ve zıt anlamlıları ayırt edebiliyorum."],
 amac="Öğrenci kelimelerin eş anlamlılarını bulur ve kullanır.", materyal=["Etkinlik sayfası", "Kelime kartları"],
 uygulama=["6. görev için kartları önceden hazırlayın."], destek="İki seçenekten eş anlamlıyı seçsin.", zengin="Eş anlamlılar sözlüğü hazırlasın.",
 olcme="Eş anlamlıyı bağlama uygun kullanıyor mu?")

# ---------------- T.4.3.9 ----------------
if yap("T.4.3.9"): E(4, "T.4.3.9", None, "Eş Sesli Kelimeler", [
 [
  resimler("“Yüz” kelimesinin iki anlamı: Resimlerin altına hangi anlamda olduğunu yaz.", [("4/T.4.3.7/V13", "", "insan yüzü", [0, 0, .5, 1]), ("3/T.D.3.2/V08", "", "suda yüzmek", None)],
   gyuk=22, sutun=50, bos_en=36, cevap="1. yüz (surat) · 2. yüzmek (gölde yüzme)"),
  tablo("Altı çizili kelimelerin anlamlarını yaz.", ["Cümle", "Anlamı"], [["Dedem bahçede <u>gül</u> yetiştiriyor.", "?Bir çiçek"], ["Fıkrayı duyunca çok <u>gül</u>dük.", "?Gülmek eylemi"],
   ["Kapıdaki <u>ben</u>im.", "?Kendini gösterme sözü"], ["Yanağında küçük bir <u>ben</u> var.", "?Deride koyu leke"]], yuk=9, ikon="oku"),
  esl("Eş sesli kelimeleri anlamlarıyla eşleştir.", ["çay (içecek)", "çay (akarsu)", "yaz (mevsim)", "yaz (eylem)"], ["Küçük akarsu", "Defterine bir şey yazmak", "Sıcak mevsim", "Demlenip içilen sıcak içecek"],
      "çay içecek → demlenen içecek · çay akarsu → küçük akarsu · yaz mevsim → sıcak mevsim · yaz eylem → yazmak", gorsel_ekle=("3/T.K.3.2/V10", 16)),
 ],
 [
  dy("Doğru mu?", [("Eş sesli kelimelerin yazılışı aynı, anlamları farklıdır.", "D"), ("“kara” hem renk hem de toprak/kara parçası anlamına gelir.", "D"), ("“koş” ve “kış” eş seslidir.", "Y")]),
  yazi("“dal” kelimesini iki farklı anlamda iki cümlede kullan.", "Örnek: Kuş dala kondu. Havuza daldık. (dal: ağaç kolu / dalmak)", satir=2, gorsel_ekle=("2/T.D.2.3/V07", 18)),
  adim("Resimli bilmece: Grubunuzla bir eş sesli kelime seçin, iki anlamını çizin; diğer gruplar tahmin etsin.", ["Kelime seçin.", "İki resim çizin.", "Tahmin ettirin."],
       rozet="Grup", cevap="Gözlem."),
 ]],
 ["Eş sesli kelimeleri tanıyorum.", "Eş sesli kelimelerin anlamını cümleden çıkarabiliyorum.", "Bir kelimeyi farklı anlamlarda kullanabiliyorum."],
 amac="Öğrenci eş sesli kelimelerin anlamlarını cümledeki kullanımından ayırt eder.", materyal=["Etkinlik sayfası", "Kâğıt, boya"],
 uygulama=["Anlamın cümleden anlaşıldığını vurgulayın."], destek="Resimli kartlarla çalışsın.", zengin="Eş sesli kelimelerle fıkra/bilmece yazsın.",
 olcme="Anlamı bağlamdan doğru çıkarıyor mu?", bicim="grup")

# ---------------- T.4.3.10 ----------------
if yap("T.4.3.10"): E(4, "T.4.3.10", None, "Gerçek, Mecaz, Terim", [
 [
  resimler("“Ağır” kelimesi iki cümlede farklı anlamda. Resimleri cümlelerle eşleştir.", [("4/T.4.3.7/V09", "", "Gerçek", [0, 0, .5, 1]), ("4/T.4.3.17/V09", "", "Mecaz", None)],
   gyuk=22, sutun=50, bos_en=24, alt=[M("A. Bu çanta çok ağır.  B. Ağır bir hastalık geçirdi.")], cevap="Ağırlık resmi: A (gerçek) · Hüzünlü çocuk: B (mecaz)"),
  tablo("Altı çizili kelimeler gerçek mi, mecaz mı?", ["Cümle", "Gerçek / Mecaz"], [["Kedinin <u>tatlı</u> bir yüzü var.", "?Mecaz"], ["Bu kek çok <u>tatlı</u>.", "?Gerçek"],
   ["Ece <u>soğuk</u> davrandı.", "?Mecaz"], ["Kışın hava <u>soğuk</u>.", "?Gerçek"]], yuk=9, ikon="dusun"),
  esl("Terim anlamlı kelimeleri ait oldukları alanla eşleştir.", ["mikroskop", "kesir", "cümle", "pas (futbol)"], ["Matematik", "Türkçe", "Spor", "Fen"],
      "mikroskop → fen · kesir → matematik · cümle → Türkçe · pas → spor", gorsel_ekle=("4/T.4.3.16/V14", 18)),
 ],
 [
  isaret("Hangi cümlelerde altı çizili kelime mecaz anlamdadır?", [("Kerem <u>taş</u> kalpli değildir.", 1), ("Bahçede büyük bir <u>taş</u> var.", 0), ("Dedemin <u>eli açık</u>tır.", 1),
         ("Kapı <u>açık</u> kalmış.", 0)]),
  yazi("“Keskin” kelimesini gerçek ve mecaz anlamda iki cümlede kullan.", "Gerçek: Bıçak çok keskin. Mecaz: Kartalın keskin gözleri var.", satir=2),
  adim("Gerçek-mecaz oyunu: Öğretmen cümle okusun; gerçekse ayağa kalk, mecazsa otur.", ["Dikkatle dinle.", "Hızlı karar ver."], rozet="Hareketli", cevap="Gözlem.",
       gorsel_ekle=("3/T.K.3.3/V07", 16)),
 ]],
 ["Kelimenin gerçek anlamını biliyorum.", "Mecaz anlamı cümleden anlayabiliyorum.", "Terim anlamlı kelimeleri tanıyorum."],
 amac="Öğrenci okuduğu metindeki gerçek, mecaz ve terim anlamlı sözcükleri belirler.", materyal=["Etkinlik sayfası"],
 uygulama=["Gerçek anlamın ilk akla gelen anlam olduğunu, mecazın yeni anlam kazandığını örneklerle gösterin."], destek="Gerçek-mecaz çiftlerini resimle eşleştirsin.",
 zengin="Mecaz anlamlı söz öbekleri listesi yapsın.", olcme="Mecaz anlamı bağlamdan çıkarıyor mu?")

# ---------------- T.4.3.11 ----------------
if yap("T.4.3.11"): E(4, "T.4.3.11", None, "Deyim ve Atasözleri", [
 [
  metin("Metni oku.", "Ayşe sınav için hiç çalışmamıştı. Sınavdan önceki gece <u>gözüne uyku girmedi</u>. Sabah annesi ona “<u>Damlaya damlaya göl olur.</u> Her gün biraz çalışsaydın "
        "bu kadar zorlanmazdın.” dedi. Ayşe annesini dinledi ve ertesi günden itibaren her gün biraz çalıştı. Bir sonraki sınavda <u>yüzü güldü</u>.", gorsel_ekle=("4/T.4.3.25/V12", 22)),
  tablo("Metindeki deyim ve atasözlerinin anlamını yaz.", ["Söz", "Anlamı"], [["gözüne uyku girmemek", "?Endişeden uyuyamamak"], ["Damlaya damlaya göl olur.", "?Küçük birikimler zamanla büyür."],
   ["yüzü gülmek", "?Sevinmek, mutlu olmak"]], yuk=9, ikon="dusun"),
  isaret("Atasözü metne nasıl bir katkı sağlamış?", [("Annenin öğüdünü kısa ve etkili anlatmış.", 1), ("Metni daha anlaşılmaz yapmış.", 0), ("Ana fikri güçlendirmiş.", 1)]),
 ],
 [
  esl("Deyimleri anlamlarıyla eşleştir.", ["kulak vermek", "eli ayağı tutmak", "göz kulak olmak", "ağzı kulaklarına varmak"], ["Çok sevinmek", "Dikkatle dinlemek", "Korumak, gözetmek", "Sağlıklı olmak"],
      "kulak vermek → dinlemek · eli ayağı tutmak → sağlıklı · göz kulak olmak → korumak · ağzı kulaklarına varmak → çok sevinmek", gorsel_ekle=("4/T.4.3.17/V10", 18)),
  resim("Resme uygun bir atasözü yaz.", "4/T.4.3.16/V07", gyuk=20, satir=1, cevap="Damlaya damlaya göl olur. / Sakla samanı gelir zamanı."),
  adim("Deyim pandomimi: Grupça bir deyim seçin, sözsüz canlandırın; diğerleri bulsun.", ["Deyimi seçin.", "Hareketlerle gösterin.", "Bulan grup puan alır."], rozet="Oyun", cevap="Gözlem."),
 ]],
 ["Metindeki deyim ve atasözlerinin anlamını biliyorum.", "Bu sözlerin metne katkısını açıklayabiliyorum.", "Uygun durumda atasözü kullanabiliyorum."],
 amac="Öğrenci deyim ve atasözlerinin metnin anlamına katkısını kavrar.", materyal=["Etkinlik sayfası"], uygulama=["6. görevi gruplarla oynayın."],
 destek="Deyimleri resimli kartlarla çalışsın.", zengin="Bir atasözünü anlatan kısa bir hikâye yazsın.", olcme="Anlamı mecaz yönüyle kavrıyor mu?", bicim="grup")

# ---------------- T.4.3.12 ----------------
if yap("T.4.3.12"): E(4, "T.4.3.12", None, "Bağlamdan Anlam Tahmini", [
 [
  metin("Metni oku. Altı çizili kelimelerin anlamını tahmin et.", "Dedem köydeki <u>ambar</u>dan buğday çıkardı. Buğdayları <u>değirmen</u>e götürdük. Değirmen taşı döndükçe buğdaylar un oldu. "
        "Akşam ninem <u>sac</u>ın üstünde ince ince yufka pişirdi. Sofraya oturduğumuzda herkesin yüzü <u>güleç</u>ti.", gorsel_ekle=("4/T.4.3.28/V15", 22)),
  tablo("Tahminini yaz, sonra sözlükten kontrol et.", ["Kelime", "Tahminim", "Sözlük anlamı"], [["ambar", "?", "?Tahıl saklanan yer"], ["değirmen", "?", "?Tahılı un yapan yer/araç"],
   ["sac", "?", "?Yufka pişirilen bombeli demir levha"], ["güleç", "?", "?Güler yüzlü"]], yuk=8, ikon="dusun"),
  isaret("Anlamı tahmin ederken neye baktın?", [("Kelimenin geçtiği cümleye", 1), ("Önceki ve sonraki cümlelere", 1), ("Kelimenin uzunluğuna", 0)]),
 ],
 [
  resimler("Bu araçların adlarını metinden bul ve altına yaz.", [("4/T.4.1.1/V09", "", "Buğday tarlası / değirmen", None), ("3/T.O.3.2/V13", "", "Fırın", None)], gyuk=22, sutun=50, bos_en=40,
   cevap="Buğday tarlası ve un fabrikası (değirmen) · köy fırını"),
  yazi("“güleç” kelimesini kendi cümlende kullan.", "Örnek: Yeni öğretmenimiz çok güleç biri.", satir=1),
  adim("Kelime tahmin oyunu: Eşin bilmediğin bir kelimeyi bir cümle içinde söylesin, sen anlamını tahmin et.", ["Sırayla oynayın.", "Tahminleri sözlükle kontrol edin."],
       rozet="İkili", cevap="Gözlem.", gorsel_ekle=("3/T.O.3.1/V01", 14)),
 ]],
 ["Bilmediğim kelimenin anlamını bağlamdan tahmin edebiliyorum.", "Tahminimi sözlükle kontrol edebiliyorum.", "Yeni kelimeleri cümlede kullanabiliyorum."],
 amac="Öğrenci bağlamdan yararlanarak bilmediği kelime ve kelime gruplarının anlamını tahmin eder.", materyal=["Etkinlik sayfası", "Sözlük"],
 uygulama=["Tahmin ile sözlük anlamını karşılaştırın."], destek="Kelimenin geçtiği cümleyi birlikte okuyun.", zengin="Metinden yeni kelimeler için kelime kartları yapsın.",
 olcme="Tahminleri bağlama uygun mu?", bicim="ikili")

# ---------------- T.4.3.15 ----------------
if yap("T.4.3.15"): E(4, "T.4.3.15", None, "Okuduğumu Anlatıyorum", [
 [
  metin("Metni oku.", "<b>Çanakkale'de Bir Kahraman</b><br>Seyit Onbaşı, Çanakkale Savaşı'nda bir topçu askeriydi. Bir gün düşman gemileri boğaza yaklaştı. "
        "Siperdeki topun mermi kaldıran vinci kırılmıştı. Mermiler çok ağırdı, kimse kaldıramıyordu. Seyit Onbaşı mermiyi sırtına alıp topa taşıdı. "
        "Atılan mermi düşman gemisine isabet etti. Seyit Onbaşı'nın bu cesareti yıllarca anlatıldı.", gorsel_ekle=("4/T.4.3.17/V07", 22)),
  tablo("Metni ana hatlarıyla özetlemek için tabloyu doldur.", ["Kim?", "Nerede?", "Sorun ne?", "Nasıl çözdü?"], [["?Seyit Onbaşı", "?Çanakkale'de", "?Vinç kırıldı, mermi ağırdı.",
   "?Mermiyi sırtında taşıdı."]], yuk=14, gorsel_ekle=("4/T.4.3.20/V08", 18)),
  isaret("Özet yaparken neleri yazarız?", [("Önemli olayları", 1), ("Olayların sırasını", 1), ("Her ayrıntıyı tek tek", 0)]),
 ],
 [
  yazi("Metni üç cümleyle anlat.", "Çanakkale Savaşı'nda vinç kırıldı. Seyit Onbaşı ağır mermiyi sırtında topa taşıdı. Mermi düşman gemisine isabet etti.", satir=3,
       gorsel_ekle=("4/T.4.1.1/V10", 18)),
  dy("Metne göre doğru mu?", [("Seyit Onbaşı bir topçu askeriydi.", "D"), ("Mermiler hafifti.", "Y"), ("Atılan mermi düşman gemisine isabet etti.", "D")], duz="2. Mermiler çok ağırdı."),
  adim("Okuduğunu eşine bir dakikada anlat; eşin önemli bir olay unutup unutmadığını söylesin.", ["Anlat.", "Eşin dinlesin ve kontrol etsin."], rozet="İkili", ikon="konus", cevap="Gözlem."),
 ]],
 ["Okuduklarımı ana hatlarıyla anlatabiliyorum.", "Önemli olayları seçebiliyorum.", "Olay sırasını koruyabiliyorum."],
 amac="Öğrenci okuduklarını ana hatlarıyla anlatır.", materyal=["Etkinlik sayfası"], uygulama=["Metni Millî Mücadele temasıyla ilişkilendirin."],
 destek="Tablodaki dört soruya cevap vererek anlatsın.", zengin="Başka bir kahramanlık hikâyesini araştırıp özetlesin.", olcme="Özeti kısa ve sıralı mı?", bicim="ikili")

# ---------------- T.4.3.16 ----------------
if yap("T.4.3.16"): E(4, "T.4.3.16", None, "Metnin Konusu", [
 [
  metin("Metni oku.", "Kerem, dedesiyle parka gitti. Dedesi elindeki küçük fidanı gösterdi: “Bunu birlikte dikelim.” Toprağı kazdılar, fidanı yerleştirdiler, su verdiler. "
        "Dede, “Bu fidan büyüyünce sana gölge, kuşlara yuva olacak.” dedi. Kerem her hafta gelip fidanını sulamaya karar verdi.", gorsel_ekle=("4/T.4.3.16/V01", 24)),
  isaret("Metnin konusu hangisidir?", [("Parkta fidan dikmek", 1), ("Kuşların yuva yapması", 0), ("Dedenin bahçesi", 0)]),
  resimler("Resimlerdeki konuyu yaz.", [("4/T.4.3.16/V10", "", "Temizlik", None), ("4/T.4.3.16/V15", "", "Kitap okuma", None), ("4/T.4.3.16/V06", "", "Tarım", None)],
   gyuk=20, sutun=33, bos_en=30, cevap="Kişisel temizlik · kitap okuma/kütüphane · tarım"),
 ],
 [
  esl("Metin parçalarını konularıyla eşleştir.", ["Diş fırçalamak için günde iki kez…", "Yaya geçidinden geçerken ışığa bakmalıyız…", "Kumbaramda biriktirdiğim paralarla…"],
      ["Tasarruf", "Ağız ve diş sağlığı", "Trafik kuralları"], "Diş → ağız sağlığı · Yaya geçidi → trafik · Kumbara → tasarruf"),
  yazi("Konusu “sokak hayvanları” olan iki cümle yaz.", "Örnek: Kışın sokak hayvanları üşür. Onlara su ve mama bırakmalıyız.", satir=2, gorsel_ekle=("4/T.4.3.16/V08", 18)),
  adim("Grubunuzla kütüphaneden üç kitap seçip konularını belirleyin.", ["Kitabın başlığına ve arka kapağına bakın.", "Konuyu birkaç kelimeyle yazın."], rozet="Grup", alt=[Y(1)],
       cevap="Öğrenciye özgü."),
 ]],
 ["Okuduğum metnin konusunu belirleyebiliyorum.", "Konuyu birkaç kelimeyle söyleyebiliyorum.", "Verilen konuya uygun cümleler yazabiliyorum."],
 amac="Öğrenci okuduğu metnin konusunu belirler.", materyal=["Etkinlik sayfası", "Kütüphane kitapları"], uygulama=["Konunun “Metin ne hakkında?” sorusunun cevabı olduğunu vurgulayın."],
 destek="Seçeneklerden konuyu seçsin.", zengin="Bir gazete haberinin konusunu yazsın.", olcme="Konuyu kısa ve doğru ifade ediyor mu?", bicim="grup")

# ---------------- T.4.3.17 ----------------
if yap("T.4.3.17"): E(4, "T.4.3.17", None, "Ana Fikir ve Ana Duygu", [
 [
  metin("Metni oku.", "Market dönüşü Kerem, yolda ağır torbalar taşıyan komşu nineyi gördü. Hemen koştu: “Teyzeciğim, yardım edeyim.” Torbaları ninenin kapısına kadar taşıdı. "
        "Nine ona dua etti, Kerem'in içi ısındı. Eve gelince annesine anlattı. Annesi “İyilik yapan, iyilik bulur.” dedi.", gorsel_ekle=("4/T.4.3.17/V01", 24)),
  isaret("Metnin ana fikri hangisidir?", [("Yardımlaşmak bizi ve çevremizi mutlu eder.", 1), ("Market alışverişi yorucudur.", 0), ("Nineler ağır torba taşımamalıdır.", 0)]),
  resimler("Bu resimlerin ana duygusunu yaz.", [("4/T.4.3.17/V09", "", "Hüzün", None), ("4/T.4.3.17/V11", "", "Özlem", None), ("4/T.4.3.17/V14", "", "Korku", None)],
   gyuk=20, sutun=33, bos_en=28, cevap="Hüzün · özlem · korku/gerilim"),
 ],
 [
  esl("Resim ve olayları ana fikirleriyle eşleştir.", ["Bulduğu parayı öğretmenine verdi.", "Sandviçini arkadaşıyla paylaştı.", "Kütüphanede sessizce okudu."],
      ["Ortak alan kurallarına uymalıyız.", "Paylaşmak güzeldir.", "Dürüstlük değerlidir."], "Para → dürüstlük · Sandviç → paylaşmak · Kütüphane → kurallar", gorsel_ekle=("4/T.4.3.17/V02", 18)),
  yazi("Konu ile ana fikir arasındaki fark nedir? Bu metin üzerinden açıkla.", "Konu: Kerem'in nineye yardım etmesi. Ana fikir: Yardımlaşmak mutluluk verir (iyilik yapan iyilik bulur).", satir=2,
       ikon="dusun"),
  adim("Grubunuzla “iyilik” ana fikrine uygun kısa bir olay canlandırın.", ["Olay seçin.", "Canlandırın.", "İzleyenler ana fikri söylesin."], rozet="Grup", cevap="Gözlem."),
 ]],
 ["Metnin ana fikrini bulabiliyorum.", "Metnin ana duygusunu fark edebiliyorum.", "Konu ile ana fikri ayırt edebiliyorum."],
 amac="Öğrenci metnin ana fikri/ana duygusunu belirler.", materyal=["Etkinlik sayfası"], uygulama=["Ana fikri “Yazar bize ne öğretmek istiyor?” sorusuyla buldurun."],
 destek="Seçeneklerden ana fikri seçsin.", zengin="Aynı ana fikirle başka bir hikâye yazsın.", olcme="Ana fikri konudan ayırabiliyor mu?", bicim="grup")
