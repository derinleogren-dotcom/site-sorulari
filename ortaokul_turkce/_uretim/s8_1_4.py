"""8 · T.8.1.4 · Dinlediklerine yönelik sorulara cevap verme."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.1.4"; MET = "Dinlediklerine/izlediklerine yönelik sorulara cevap verir."; H = "1. Tema · dinlediğine yönelik sorular"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Dinlenen/izlenen metne yönelik sorular; kim, ne, nerede, ne zaman, nasıl, niçin gibi sorularla metindeki bilgiye dikkatle dinleyerek, metne dayalı ve doğru cevap vermeyi gerektirir."
q, t = yapici(K, ILKE, "dinlediğine yönelik soru cevaplama", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["dinleme"], "V01", "Spiker: \"Yarın İstanbul'da sağanak yağış bekleniyor; vatandaşların şemsiyelerini yanlarına almaları öneriliyor.\"\n\n", "<b>Ali'ye \"Spiker dinleyicilere ne öneriyor?\" diye sorulursa vereceği doğru cevap hangisidir?</b>",
  ["Şemsiyelerini yanlarına almalarını", "İstanbul'a gitmemelerini", "Evden hiç çıkmamalarını", "Radyoyu kapatmalarını"], "Metinde.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K1 ne sorusu"))
S.append(q("O", ["tören"], "V02", "Öğretmen: \"Bugün 29 Ekim; Cumhuriyetimizin ilanının yıl dönümünü kutluyoruz.\"\n\n", "<b>\"Tören hangi amaçla yapılmaktadır?\" sorusunun doğru cevabı hangisidir?</b>",
  ["Cumhuriyetin ilanının yıl dönümünü kutlamak", "Okulun açılışını yapmak", "Bayrak direğini tanıtmak", "Öğrencilere ödül vermek"], "Niçin.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K2 niçin sorusu"))
S.append(q("K", ["müze"], "V03", "Rehber: \"Bu çini tabak, 16. yüzyılda İznik atölyelerinde yapılmıştır.\"\n\n", "<b>Can'a \"Tabak nerede yapılmış?\" diye sorulursa doğru cevabı hangisidir?</b>",
  ["İznik atölyelerinde", "Müzede", "16. yüzyılda", "Vitrinde"], "Nerede.",
  {"B": "Bulunduğu yer.", "C": "Ne zaman.", "D": "Bulunduğu yer."}, "K3 nerede sorusu"))
S.append(q("O", ["hava durumu"], "V04", "Sunucu: \"Yarın Ankara'da kar, İzmir'de güneşli, Trabzon'da yağmurlu, Bursa'da bulutlu bir hava bekleniyor.\"\n\n", "<b>Dedenin \"Trabzon'a giden torunum yanına ne almalı?\" sorusuna en uygun cevap hangisidir?</b>",
  ["Şemsiye ve yağmurluk", "Güneş gözlüğü", "Kar botu ve atkı", "Hiçbir şey almasına gerek yok"], "Yağmur.",
  {"B": "İzmir.", "C": "Ankara.", "D": "Yanlış."}, "K4 çıkarımlı cevap"))
S.append(q("Z", ["grafik"], "V05", "", "<b>Grafiğe göre öğrencilerin cevaplamakta en çok zorlandığı soru türü ve doğru cevap oranı hangisidir?</b>",
  ["Neden – %55", "Kim – %90", "Nasıl – %60", "Ne zaman – %70"], "En düşük.",
  {"B": "En yüksek.", "C": "İkinci düşük.", "D": "Değil."}, "K5 grafik en düşük", tur="grafikli"))
S.append(q("O", ["yol tarifi"], "V06", "Arkadaşı telefonda: \"Okuldan çık, parkın yanından geç, fırının yanındaki ev bizim.\"\n\n", "<b>Can'ın \"Arkadaşımın evi nerede?\" sorusuna vereceği cevap hangisidir?</b>",
  ["Fırının yanında", "Okulun içinde", "Parkın ortasında", "Fırının içinde"], "Tarif.",
  {"B": "Çıkış.", "C": "Geçiş.", "D": "Yanlış."}, "K6 yol tarifi"))
S.append(q("K", ["anons"], "V07", "Anons: \"Ankara'ya gidecek tren 3 numaralı perondan 14.30'da kalkacaktır.\"\n\n", "<b>Elif'in \"Tren saat kaçta kalkacak?\" sorusunun doğru cevabı hangisidir?</b>",
  ["14.30", "3.00", "14.00", "13.30"], "Metin.",
  {"B": "Peron.", "C": "Yanlış.", "D": "Yanlış."}, "K7 ne zaman sorusu"))
S.append(q("Z", ["gruplu sütun"], "V08", "", "<b>Grafiğe göre not alan ve almayan gruplar arasındaki farkın en küçük olduğu soru türü hangisidir?</b>",
  ["Kim", "Nerede", "Ne zaman", "Neden"], "9-8=1.",
  {"B": "2.", "C": "3.", "D": "3."}, "K8 gruplu fark", tur="grafikli"))
S.append(q("O", ["belgesel"], "V09", "Belgesel: \"Güneş sisteminde sekiz gezegen vardır; Güneş'e en yakın olanı Merkür'dür.\"\n\n", "<b>Emre'ye \"Güneş'e en yakın gezegen hangisidir?\" diye sorulursa doğru cevabı hangisidir?</b>",
  ["Merkür", "Dünya", "Mars", "Venüs"], "Metin.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K9 bilgi sorusu"))
S.append(q("Z", ["sıralama"], "V10", "Dinlenen hikâye: \"Köy evinde doğan Ahmet, okula gitmek için her gün yürürdü. Ailesi şehre taşınmaya karar verdi; otobüsle uzun bir yolculuk yaptılar ve bir apartmana yerleştiler.\"\n\n", "<b>\"Hikâyedeki olaylar hangi sırayla gerçekleşmiştir?\" sorusuna doğru cevap hangisidir?</b>",
  ["Köy evi – okul – otobüs – apartman", "Apartman – otobüs – köy evi – okul", "Okul – köy evi – apartman – otobüs", "Otobüs – köy evi – okul – apartman"], "Sıra.",
  {"B": "Ters.", "C": "Bozuk.", "D": "Bozuk."}, "K10 olay sırası"))
S.append(q("K", ["pasta"], "V11", "", "<b>Grafiğe göre öğrencilerin en az hatırladığı bölüm hangisidir?</b>",
  ["Giriş", "Gelişme", "Sonuç", "Tümü eşit"], "%20.",
  {"B": "%30.", "C": "%50.", "D": "Değil."}, "K11 pasta en az", tur="grafikli"))
S.append(q("O", ["dinleti"], "V12", "Sunucu: \"Sanatçımız saz çalmaya yedi yaşında, dedesinden öğrenerek başlamış.\"\n\n", "<b>\"Sanatçı saz çalmayı kimden öğrenmiş?\" sorusunun cevabı hangisidir?</b>",
  ["Dedesinden", "Babasından", "Öğretmeninden", "Kendi kendine"], "Kim.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K12 kim sorusu"))
S.append(q("Z", ["çizgi"], "V15", "", "<b>Grafiğe göre dinleyicinin soruları en çok kaçırma olasılığı bulunan bölüm hangi dakikalar arasıdır?</b>",
  ["15-20. dakikalar", "0-5. dakikalar", "5-10. dakikalar", "20-25. dakikalar"], "En düşük dikkat.",
  {"B": "Yüksek.", "C": "Yüksek.", "D": "Yükseliş."}, "K13 çizgi dikkat", tur="grafikli"))
S.append(t("K", ["soru türü"], "\"Dinlenen metin: 'Kütüphanemiz hafta içi her gün 09.00-17.00 saatleri arasında açıktır.'\"\n\n<b>Bu metne göre aşağıdaki sorulardan hangisinin cevabı <u>verilemez</u>?</b>",
  ["Kütüphanede kaç kitap vardır?", "Kütüphane hangi günler açıktır?", "Kütüphane saat kaçta açılır?", "Kütüphane saat kaçta kapanır?"], "Metinde yok.",
  {"B": "Var.", "C": "Var.", "D": "Var."}, "K14 cevaplanamayan soru"))
S.append(t("O", ["hatalı"], "\"Öğretmen dinletilen metinle ilgili 'Kahraman neden köyden ayrıldı?' diye sordu. Burak, 'Bence köy çok sıkıcıydı.' cevabını verdi; oysa metinde kahramanın okumak için şehre gittiği söyleniyordu.\"\n\n<b>Burak'ın cevabındaki yanlış hangisidir?</b>",
  ["Metne dayanmadan kendi görüşüyle cevap vermesi", "Soruyu cevaplaması", "Kısa cevap vermesi", "Kahramanın adını söylememesi"], "Metin dışı.",
  {"B": "Değil.", "C": "Değil.", "D": "İlgisiz."}, "K15 metin dışı cevap"))
S.append(t("Z", ["öncüllü"], "\"Dinlenen metin: 'Kaplumbağalar binlerce kilometre yüzerek doğdukları kumsala yumurtlamaya döner. Yumurtalar kumda yaklaşık iki ay kalır.'\"\nI. Kaplumbağalar nereye yumurtlar?\nII. Yumurtalar kumda ne kadar kalır?\nIII. Bir kaplumbağa kaç yıl yaşar?\n\n<b>Numaralanmış sorulardan hangileri metne göre cevaplanabilir?</b>",
  ["I ve II", "Yalnız I", "II ve III", "I, II ve III"], "III yok.",
  {"B": "II de.", "C": "III yok.", "D": "III yok."}, "K16 öncüllü cevaplanabilirlik"))
S.append(t("O", ["nasıl"], "\"Dinlenen metin: 'Usta, hamuru önce yoğurdu, sonra dinlendirdi, en son taş fırında pişirdi.'\"\n\n<b>\"Ekmek nasıl yapılmıştır?\" sorusunun en doğru cevabı hangisidir?</b>",
  ["Hamur yoğrulup dinlendirildikten sonra taş fırında pişirilmiştir.", "Taş fırında.", "Usta tarafından.", "Önce pişirilip sonra yoğrulmuştur."], "Nasıl = süreç.",
  {"B": "Nerede.", "C": "Kim.", "D": "Sıra bozuk."}, "K17 nasıl sorusu"))
S.append(t("K", ["strateji"], "<b>Dinlediği metinle ilgili sorulara doğru cevap vermek isteyen bir öğrencinin dinleme sırasında yapması gereken en uygun davranış hangisidir?</b>",
  ["Önemli bilgileri kısa notlarla kaydetmek", "Dinlerken başka bir işle uğraşmak", "Yalnızca metnin başını dinlemek", "Konuşmacının sözünü sık sık kesmek"], "Not.",
  {"B": "Ters.", "C": "Eksik.", "D": "Ters."}, "K18 dinleme stratejisi"))
S.append(t("Z", ["uzun şıklı"], "\"Dinlenen metin: 'Elif'in bisikleti bozulunca okula yürüyerek gitmek zorunda kaldı ve derse geç kaldı. Öğretmeni durumu öğrenince ona anlayış gösterdi.'\"\n\n<b>\"Elif derse neden geç kalmıştır?\" sorusuna verilen cevaplardan hangisi en doğrudur?</b>",
  ["Bisikleti bozulduğu için okula yürüyerek gitmek zorunda kaldığından geç kalmıştır.", "Öğretmeni ona anlayış gösterdiği için geç kalmıştır.", "Okula gitmek istemediği için geç kalmıştır.", "Sabah uyuyakaldığı için geç kalmıştır."], "Neden.",
  {"B": "Sonuç.", "C": "Metin dışı.", "D": "Metin dışı."}, "K19 neden sorusu"))
S.append(t("O", ["çıkarım"], "\"Dinlenen metin: 'Deniz, sınavdan önceki gece erkenden uyudu ve sabah kahvaltısını yaptıktan sonra okula gitti. Sınavda kendini dinç hissetti.'\"\n\n<b>\"Deniz sınavda neden kendini dinç hissetmiştir?\" sorusuna metne dayanarak verilebilecek cevap hangisidir?</b>",
  ["İyi uyuyup kahvaltı yaptığı için", "Sınav kolay olduğu için", "Okula erken gittiği için", "Arkadaşları ona yardım ettiği için"], "Metne dayalı.",
  {"B": "Yok.", "C": "Yok.", "D": "Yok."}, "K20 çıkarımlı cevap"))
O = []
O.append(om("K", "V07", [("a", "Anonsta trenle ilgili hangi bilgilerin verileceğini tahmin ederek üç soru yazınız.", "Nereye, saat, peron", 6), ("b", "Elif'in anonsu dikkatle dinlemesinin önemini açıklayınız.", "Treni kaçırmamak", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V14", [("a", "Öğretmenin dinletilen bir metinle ilgili sorabileceği iki farklı türde (ne, niçin) soru yazınız.", "Uygun sorular", 6), ("b", "Bu sorulara doğru cevap vermek için öğrencilerin dinleme sırasında yapması gerekenleri yazınız.", "Not alma, dikkat", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("O", "V13", [("a", "Defne'nin sesli kitabı dinlerken anlamadığı bir yeri nasıl giderebileceğini yazınız.", "Geri sarıp tekrar dinlemek", 6), ("b", "Sesli kitapla ilgili soruları cevaplamak için iki öneri yazınız.", "Not almak, özetlemek", 6)], "a ve b doğru: 12 puan.", "a 6; b 6."))
O.append(om("Z", "V08", [("a", "Not alan ve almayan grupların 'ne zaman' sorularındaki doğru cevap sayılarını yazınız.", "8 ve 5", 5), ("b", "Grafikten not almanın etkisiyle ilgili bir sonuç çıkarınız.", "Not almak doğru cevabı artırır", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Okulunuzda bir yazarla söyleşi yapılacaktır. Söyleşiyi dinledikten sonra okul gazetesi için bir yazı hazırlayacaksınız. Söyleşide yazara sorulabilecek beş soruyu (kim, ne, nerede, ne zaman, niçin/nasıl türlerinden) yazınız; ardından bu sorulardan ikisine yazarın verebileceği cevapları tahmin ederek söyleşiyi dinleyen biri gibi kısa bir haber metni yazınız.",
  [], "Ölçütlerin tamamı: 53 puan.", "Beş farklı türde soru (20); iki cevap (12); haber metninin tutarlılığı (14); yazım (7).", "Metin yok.",
  puan=53, beklenen="Farklı türde beş soru ve bunlara dayalı kısa haber metni.", cevap_mm=140))
bitir(8, K, MET, H, "T8_1_4", "Dinlediğine yönelik sorular", S, O, kok)
