"""8 · T.8.4.14 · Araştırma sonuçlarını yazılı sunma."""
import sys; sys.path.insert(0, "/home/user/repo/ortaokul_turkce/_uretim")
from ortak8s import *
K = "T.8.4.14"; MET = "Araştırmalarının sonuçlarını yazılı olarak sunar."; H = "Yazma · araştırma raporu"
TARIF = plan(K); kok, SET, V, W = kur(8, K, TARIF, {}); D = betim(K)
ILKE = "Araştırma sonuçları rapor biçiminde sunulur: giriş (araştırma sorusu ve amaç), gelişme (yöntem, veriler, grafik ve tablolar, bulguların yorumu), sonuç (bulguların özeti, öneriler) ve kaynakça. Bilgiler güvenilir ve çeşitli kaynaklardan toplanır; alıntılar tırnak içinde ve kaynağı belirtilerek verilir; nesnel ve açık bir dil kullanılır; veriler doğru aktarılır; taslak gözden geçirilip düzeltilir."
q, t = yapici(K, ILKE, "araştırma raporu", D, V)
om = lambda z, v, g, tam, kis, tur="resim": M(z, tur, R + D[v].strip(), g, tam, kis, "Yanıt yok.", **W(v))
S = []
S.append(q("K", ["süreç"], "V01", "", "<b>Karelere göre Elif'in araştırmasında kullanmadığı veri toplama yolu hangisidir?</b>",
  ["Deney yapmak", "Basılı kaynak incelemek", "İnternette araştırma yapmak", "Anket uygulamak"], "Deney yok.",
  {"B": "1.", "C": "2.", "D": "3."}, "K1 veri toplama yolları"))
S.append(q("O", ["taslak"], "V02", "", "<b>Rapor taslağında küçük grafiğin yeşil (gelişme) bölümünde yer alması neyi gösterir?</b>",
  ["Verilerin ve bulguların raporun gelişme bölümünde sunulduğunu", "Grafiğin kaynakça olduğunu", "Raporun grafikle bittiğini", "Girişte sonuçların verildiğini"], "Bulgular gelişmede.",
  {"B": "Değil.", "C": "Sonuç turuncu.", "D": "Ters."}, "K2 bölüm yapısı"))
S.append(q("Z", ["sütun"], "V03", "", "<b>Bu anket sonuçlarını rapora aktaran cümlelerden hangisi <u>yanlıştır</u>?</b>",
  ["Kitap okumayı tercih edenler, spor yapanlardan fazladır.", "Öğrencilerin en çok tercih ettiği etkinlik ekran başında vakit geçirmektir.", "El sanatları en az tercih edilen etkinliktir.", "Spor yapanlar, müzikle uğraşanların iki katından fazladır."], "18<25.",
  {"B": "40.", "C": "5.", "D": "25>24."}, "K3 veri aktarımı olumsuz", tur="grafikli"))
S.append(q("K", ["kaynaklar"], "V04", "", "<b>Masadaki kaynaklardan hangisi birinci elden (doğrudan kişiden) alınmış bilgidir?</b>",
  ["Dede ile yapılan söyleşinin ses kaydı", "Ansiklopedi", "Atlas", "Gazete"], "Söyleşi.",
  {"B": "Basılı.", "C": "Basılı.", "D": "Basılı."}, "K4 kaynak türü"))
S.append(q("O", ["pasta"], "V05", "", "<b>Grafiğe dayanarak raporun sonuç bölümüne yazılabilecek en uygun cümle hangisidir?</b>",
  ["Öğrencilerin yaklaşık yarısı okula yürüyerek gelmektedir; bu nedenle okul çevresindeki kaldırımların güvenliği önemlidir.", "Öğrencilerin çoğu aile aracıyla gelmektedir.", "Servisle gelenler en büyük gruptur.", "Toplu taşıma hiç kullanılmamaktadır."], "%45.",
  {"B": "%10.", "C": "%30.", "D": "%15."}, "K5 pasta sonuç", tur="grafikli"))
S.append(q("Z", ["poster"], "V06", "", "<b>Posterin tik ve ampul simgeli sağ bölümünde araştırmanın hangi kısmı yer almalıdır?</b>",
  ["Sonuçlar ve öneriler", "Araştırma sorusu", "Veriler ve grafik", "Kaynakça"], "Sağ=sonuç.",
  {"B": "Sol.", "C": "Orta.", "D": "Değil."}, "K6 poster bölümü"))
S.append(q("K", ["kaynakça kartları"], "V07", "", "<b>Web simgeli kaynakça kartına yazılması gereken bilgiler hangisidir?</b>",
  ["Sayfa başlığı, internet adresi ve erişim tarihi", "Kitabın yayınevi ve baskı yılı", "Söyleşi yapılan kişinin adı ve söyleşi tarihi", "Gazetenin adı ve sayfa numarası"], "Web.",
  {"B": "Kitap.", "C": "Mikrofon.", "D": "Gazete."}, "K7 kaynakça bilgisi"))
S.append(q("O", ["çizgi"], "V08", "", "<b>Grafiğe göre raporda fidanların büyümesiyle ilgili hangi bulgu yazılmalıdır?</b>",
  ["Fidanlar kış aylarında çok az büyümüş, Şubat'tan sonra hızla büyümüştür.", "Fidanlar her ay aynı miktarda büyümüştür.", "Fidanlar Ocak'ta en çok büyümüştür.", "Fidanların boyu beş ayda kısalmıştır."], "30-31-31-34-42.",
  {"B": "Değil.", "C": "0.", "D": "Ters."}, "K8 çizgi bulgu", tur="grafikli"))
S.append(q("Z", ["taslak-son"], "V09", "", "<b>Defne'nin yaptığı çalışma araştırma raporu yazmanın hangi aşamasıdır?</b>",
  ["Taslağı gözden geçirip düzelterek son metni oluşturma", "Araştırma sorusunu belirleme", "Anket uygulama", "Kaynak toplama"], "Düzeltme.",
  {"B": "Değil.", "C": "Değil.", "D": "Değil."}, "K9 düzeltme aşaması"))
S.append(q("K", ["tablo"], "V10", "", "<b>Tablodaki bayrak simgeli satırın \"ne yazılır\" sütununa hangisi yazılmalıdır?</b>",
  ["Bulguların kısa özeti ve öneriler", "Araştırma sorusu ve amacı", "Anket verileri ve grafikler", "Teşekkür ve ithaf"], "Sonuç.",
  {"B": "Kapı.", "C": "Merdiven.", "D": "Değil."}, "K10 tablo sonuç"))
S.append(q("O", ["anket"], "V11", "", "<b>Emre'nin uyguladığı anketin sonuçlarını rapora aktarırken hangisine dikkat etmelidir?</b>",
  ["Kaç kişiye anket uygulandığını belirtip yanıtları değiştirmeden aktarmaya", "Yalnızca beğendiği yanıtları yazmaya", "Yanıtları tahminle tamamlamaya", "Kişilerin adlarını izinsiz yayımlamaya"], "Doğruluk.",
  {"B": "Taraflı.", "C": "Uydurma.", "D": "Etik."}, "K11 anket aktarımı"))
S.append(q("Z", ["gruplu"], "V12", "", "<b>Grafiğe göre raporda yer alabilecek en uygun yorum hangisidir?</b>",
  ["Her sınıf düzeyinde kızların okuma süresi erkeklerden fazladır ve sınıf yükseldikçe iki grupta da okuma süresi azalmaktadır.", "Erkeklerin okuma süresi sınıf yükseldikçe artmaktadır.", "8. sınıfta erkekler kızlardan çok okumaktadır.", "Okuma süresi bütün sınıflarda aynıdır."], "30/25→20/15.",
  {"B": "Ters.", "C": "15<20.", "D": "Değişir."}, "K12 gruplu yorum", tur="grafikli"))
S.append(q("K", ["alıntı"], "V13", "", "<b>Görselde gösterilen alıntılama biçiminin doğru olmasının nedeni hangisidir?</b>",
  ["Aktarılan cümlenin tırnak içinde verilmesi ve kaynağının belirtilmesi", "Cümlenin kendi sözcükleriyle değiştirilmesi", "Kaynağın gizlenmesi", "Cümlenin rapor başlığı yapılması"], "Tırnak+kaynak.",
  {"B": "Değil.", "C": "Ters.", "D": "Değil."}, "K13 alıntı kuralı"))
S.append(t("O", ["öncüllü"], "\"I. Araştırma sorusunu girişte belirtmek\nII. Verileri grafikle desteklemek\nIII. Kaynakları gizlemek\nIV. Sonuçta öneri sunmak\"\n\n<b>Bunlardan hangileri araştırma raporunda yapılmalıdır?</b>",
  ["I, II ve IV", "I ve III", "II ve III", "Yalnız IV"], "III yanlış.",
  {"B": "III.", "C": "III.", "D": "Eksik."}, "K14 öncüllü rapor"))
S.append(t("Z", ["nesnel dil"], "<b>Araştırma raporunda kullanılmaya en uygun cümle hangisidir?</b>",
  ["Ankete katılan 100 öğrenciden 40'ı boş zamanını ekran başında geçirmektedir.", "Bence öğrenciler çok fazla ekrana bakıyor, bu berbat bir durum.", "Herkes bilgisayar oyunu oynuyor galiba.", "Ekranlar insanı tembel yapar, bunu herkes bilir."], "Nesnel.",
  {"B": "Öznel.", "C": "Belirsiz.", "D": "Genelleme."}, "K15 nesnel dil"))
S.append(t("K", ["olumsuz"], "<b>Araştırma sonuçlarını yazarken aşağıdakilerden hangisi <u>yapılmamalıdır</u>?</b>",
  ["Beklentiye uymayan verileri rapordan çıkarmak", "Verileri tablo ya da grafikle göstermek", "Kaynakları kaynakçada belirtmek", "Sonuçlara dayalı öneriler sunmak"], "Taraflılık.",
  {"B": "Yapılır.", "C": "Yapılır.", "D": "Yapılır."}, "K16 olumsuz"))
S.append(t("O", ["sıra"], "\"1) Sonuç ve öneriler 2) Araştırma sorusu 3) Verilerin toplanması 4) Bulguların yorumlanması\"\n\n<b>Bir araştırma raporunun bölümleri doğru sırayla hangisinde verilmiştir?</b>",
  ["2 – 3 – 4 – 1", "1 – 2 – 3 – 4", "3 – 2 – 1 – 4", "2 – 4 – 3 – 1"], "Soru→veri→yorum→sonuç.",
  {"B": "Sonuç başta.", "C": "Veri önce.", "D": "Yorum önce."}, "K17 bölüm sırası"))
S.append(t("Z", ["plan"], "<b>Araştırma planı hazırlayan bir grubun \"yöntem\" sütununa yazacağı ifade hangisidir?</b>",
  ["Okuldaki 100 öğrenciye anket uygulanacak.", "Neden az kitap okuyoruz?", "Elif ve Can", "15 Mart"], "Yöntem.",
  {"B": "Soru.", "C": "Sorumlu.", "D": "Tarih."}, "K18 plan sütunu"))
S.append(t("K", ["güvenilirlik"], "<b>Araştırmada kullanılacak kaynaklardan hangisi en güvenilirdir?</b>",
  ["Resmî kurumların yayımladığı istatistikler", "Kimin yazdığı belli olmayan bir sosyal medya paylaşımı", "Bir arkadaşın tahmini", "Reklam broşürü"], "Resmî.",
  {"B": "Belirsiz.", "C": "Tahmin.", "D": "Taraflı."}, "K19 güvenilir kaynak"))
S.append(t("O", ["uzun şıklı"], "<b>Araştırma sonuçlarını yazılı olarak sunan bir öğrencinin izlemesi gereken en uygun yol hangisidir?</b>",
  ["Girişte araştırma sorusunu ve amacını belirtir; gelişmede yöntemini açıklayıp verileri tablo ve grafiklerle nesnel biçimde sunar ve yorumlar; sonuçta bulguları özetleyip öneriler getirir; alıntıları tırnak içinde verip kaynakçayı ekler, taslağını gözden geçirerek düzeltir.", "Yalnızca grafikleri art arda ekler.", "Kişisel görüşlerini veri gibi sunar.", "Kaynakları belirtmeden başka metinlerden kopyalar."], "Süreç.",
  {"B": "Eksik.", "C": "Öznel.", "D": "İntihal."}, "K20 rapor süreci"))
O = []
O.append(om("K", "V14", [("a", "\"Okulumuzda su tüketimi\" araştırması için plan panosundaki dört sütuna birer örnek yazınız.", "Uygun", 8), ("b", "Seçtiğiniz yöntemin neden uygun olduğunu açıklayınız.", "Uygun", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("O", "V15", [("a", "Dergide yayımlanan araştırmaya bir başlık yazınız.", "Uygun", 3), ("b", "Bu araştırmanın giriş bölümünü (soru ve amaç) iki cümleyle yazınız.", "Uygun", 9)], "a ve b doğru: 12 puan.", "a 3; b 9."))
O.append(om("O", "V07", [("a", "Kitap ve söyleşi kartları için birer kaynakça örneği yazınız.", "Yazar, kitap, yayınevi, yıl; kişi, tarih", 8), ("b", "Kaynakça yazmanın neden gerekli olduğunu açıklayınız.", "Güvenilirlik, emeğe saygı", 4)], "a ve b doğru: 12 puan.", "a 8; b 4."))
O.append(om("Z", "V03", [("a", "Anketteki en yüksek ve en düşük iki değeri yazınız.", "Ekran 40, el sanatları 5", 5), ("b", "Bu verilere dayanarak raporun sonuç bölümüne bir öneri yazınız.", "Ekran süresi azaltılmalı vb.", 6)], "a ve b doğru: 11 puan.", "a 5; b 6.", tur="grafik"))
O.append(M("Z", "metin", "Sınıfınızda \"En sevilen ders\" konulu küçük bir araştırma yaptığınızı düşünerek sonuçlarını rapor biçiminde yazınız. Raporunuzda giriş (soru ve amaç), yöntem, en az bir tablo ya da veri cümlesi, sonuç-öneri ve bir kaynakça satırı bulunsun.",
  [], "Ölçütlerin tamamı: 53 puan.", "Giriş (8); yöntem (8); veri sunumu (12); sonuç-öneri (10); kaynakça (5); nesnel dil ve yazım (10).", "Metin yok.",
  puan=53, beklenen="Bölümleri tam araştırma raporu.", cevap_mm=140))
bitir(8, K, MET, H, "T8_4_14", "Araştırma raporu", S, O, kok)
