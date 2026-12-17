# T.4.1.10 Dinlediği/izlediği hikâye edici metinleri canlandırır · 4. sınıf Türkçe · 50 test + 15 OYSS
import sys; sys.path.insert(0, '/home/user/tr4_betik')
from yerel import derle
from sozel3 import S, O
from tr4_ciz import *
KOD = 'T.4.1.10'
G = 'gorseller/turkce/5/'
K6 = G + 'T.K.5.6/T5_K6_V03.png'; D3 = G + 'T.D.5.3/T5_D3_V06.png'; K2 = G + 'T.K.5.2/T5_K2_V03.png'
K8 = lambda n: G + f'T.K.5.8/T5_K8_V{n:02d}.png'
K20 = lambda n: G + f'T.K.5.20/T5_K20_V{n:02d}.png'
C = lambda n: f'gorseller/turkce/4/{KOD}/{KOD}_C{n:02d}.png'
B = "<br><b>"; E = "</b>"
def M(t): return "<i>Dinleme metni:</i> “" + t + "”"

kartlar(C(1), [('Tilki', 'Kurnaz ve tatlı dilli. Yumuşak, övücü bir sesle konuşur.'), ('Karga', 'Kendini beğenmiş. Övülünce gururlanır, başını dik tutar.'),
               ('Anlatıcı', 'Olayları sakin ve açık bir sesle aktarır.'), ('Ağaç', 'Konuşmaz; kollarını dal gibi açarak durur.')], sutun=2, baslik='“Tilki ile Karga” · rol kartları', kart_h=120, fs=11)
tablo(C(2), ['Sahne', 'Yer', 'Kişiler', 'Gerekli eşya'],
      [['1', 'Orman', 'Anlatıcı, Karga', 'Peynir'], ['2', 'Ağacın altı', 'Tilki, Karga', 'Ağaç, peynir'], ['3', 'Ormanın içi', 'Tilki, Anlatıcı', 'Peynir']],
      baslik='“Tilki ile Karga” · sahne planı')
yuzler(C(3), [('1', 'mutlu'), ('2', 'uzgun'), ('3', 'saskin'), ('4', 'kizgin')])
not_defteri(C(4), 'Canlandırma hazırlığı', ['Hikâyeyi dikkatle dinle.', 'Kahramanları ve özelliklerini belirle.', 'Rolleri paylaş.', 'Prova yap.', 'Canlandırmayı sergile.'])

TIL = M("Karga, ağzında bir peynirle dala kondu. Tilki onu görünce ‘Ne güzel tüylerin var! Sesin de tüylerin kadar güzeldir herhâlde.’ dedi. Övgüye kanan karga ötmek için ağzını açınca peynir düştü. Tilki peyniri kaptığı gibi uzaklaştı.")
KAZ = M("Nasreddin Hoca komşusundan bir kazan ödünç aldı. Geri verirken içine küçük bir tencere koydu: ‘Kazanın doğurdu.’ dedi. Komşu sevinçle tencereyi aldı. Bir süre sonra Hoca kazanı yine ödünç aldı ama geri getirmedi: ‘Kazanın öldü.’ dedi. Komşu şaşırdı: ‘Kazan ölür mü?’ Hoca gülümsedi: ‘Doğurduğuna inandın da öldüğüne neden inanmıyorsun?’")
ASL = M("Ormanda uyuyan aslanın üzerinde küçük bir fare koşturdu. Aslan uyandı, fareyi pençesiyle yakaladı. Fare titreyerek ‘Beni bırak, bir gün sana yardım ederim.’ dedi. Aslan gülerek onu bıraktı. Günler sonra aslan bir avcının ağına düştü. Fare ipleri kemirip aslanı kurtardı.")
KAP = M("Yağmurlu bir akşam yaşlı bir kadın kapıyı çaldı. Kapıyı açan Elif, kadının sırılsıklam olduğunu görünce onu içeri aldı, sıcak bir çay ikram etti. Kadın teşekkür ederken gözleri doldu.")

T = [
# ---------- C01 rol kartları
S('K2 · tek doğru', 'kolay', 'görsel', "Görselde bir masalın canlandırılması için hazırlanan rol kartları verilmiştir." + B + "Tilki rolünü alan öğrenci nasıl konuşmalıdır?" + E,
  'Yumuşak ve övücü bir sesle', [('Bağırarak ve öfkeyle', 'Kartta tatlı dilli olduğu yazıyor.'), ('Hiç konuşmadan', 'Konuşmayan rol ağaçtır.'), ('Sakin ve açık bir anlatıcı sesiyle', 'Bu, anlatıcının özelliği.')],
  'Kartta tilkinin yumuşak, övücü bir sesle konuştuğu belirtilmiştir.', gorsel=C(1)),
S('K3 · olumsuz kök', 'orta', 'görsel', "Görseldeki rol kartları incelenmiştir." + B + "Hangi rolde öğrencinin konuşması <u>gerekmez</u>?" + E,
  'Ağaç', [('Tilki', 'Tilki konuşur.'), ('Karga', 'Karga konuşmasa da ötmeye çalışır, tepki verir.'), ('Anlatıcı', 'Olayları anlatır.')],
  'Ağaç kartında “Konuşmaz” yazmaktadır.', gorsel=C(1)),
S('GS · resim okuma', 'zor', 'görsel', TIL + "<br>Rol kartlarına göre, tilki kargayı övdüğünde Karga rolündeki öğrenci ne yapmalıdır?" + B + "Doğru cevap hangisidir?" + E,
  'Başını dik tutup gururlanmalıdır.', [('Kollarını dal gibi açmalıdır.', 'Bu ağaç rolüdür.'), ('Sakin sesle olayı anlatmalıdır.', 'Bu anlatıcının görevidir.'), ('Ağlamaya başlamalıdır.', 'Karga övülünce gururlanır.')],
  'Kartta karganın övülünce gururlanıp başını dik tuttuğu yazar.', gorsel=C(1)),
# ---------- C02 sahne planı
S('GR · tablo okuma', 'kolay', 'görsel', "Tabloda masalın canlandırılması için sahne planı verilmiştir." + B + "Tilki hangi sahnelerde yer almaktadır?" + E,
  '2 ve 3', [('1 ve 2', 'Tilki 1. sahnede yok.'), ('Yalnız 1', 'Tilki 1. sahnede yok.'), ('1, 2 ve 3', 'Tilki 1. sahnede yok.')],
  'Tilki 2. ve 3. sahnelerin kişiler sütununda yazılıdır.', gorsel=C(2)),
S('K8 · boşluk doldurma', 'orta', 'görsel', "Sahne planına göre şu cümle tamamlanacaktır: “Bütün sahnelerde kullanılan tek eşya ...... dir.”" + B + "Boşluğa hangisi gelmelidir?" + E,
  'peynir', [('ağaç', 'Yalnızca 2. sahnede.'), ('kılıç', 'Planda yok.'), ('taç', 'Planda yok.')],
  'Peynir üç sahnede de yazılıdır.', gorsel=C(2)),
S('K10 · hata bulma', 'zor', 'görsel', "Ece sahne planını okuyunca: “1. sahnede de ağaç kullanılmalıydı.” dedi." + B + "Ece’nin düşüncesinin dayanağı nedir?" + E,
  'Masalda karga ilk sahneden itibaren bir dalda durmaktadır; dal için ağaç gerekir.', [('Masalda ağaç hiç geçmemektedir.', 'Karga dala konuyor.'), ('Tilki 1. sahnede konuşmaktadır.', 'Tilki 1. sahnede yok.'), ('Peynir 1. sahnede gereksizdir.', 'Peynir karganın ağzındadır.')],
  'Karga dala konarak sahneye girer; ağaç ilk sahnede de olmalıdır.', gorsel=C(2)),
# ---------- C03 yüz ifadeleri
S('K2 · tek doğru', 'kolay', 'görsel', TIL + "<br>Görselde dört yüz ifadesi verilmiştir." + B + "Peyniri kaptıran karganın yüz ifadesi hangisi olmalıdır?" + E,
  '2. yüz', [('1. yüz', 'Mutlu ifade uygun değil.'), ('3. yüz', 'Şaşkınlık olabilir ama üzüntü daha uygundur.'), ('4. yüz', 'Kızgınlık metinde vurgulanmıyor.')],
  'Peynirini kaybeden karga üzgündür.', gorsel=C(3)),
S('K13 · görüş', 'orta', 'görsel', KAZ + "<br>Komşu rolündeki öğrenciler “Kazan ölür mü?” sözünü söylerken görseldeki hangi ifadeyi kullanmalı?<br>Can: “3. yüzü.” Elif: “1. yüzü.”" + B + "Hangisi doğrudur?" + E,
  'Can haklıdır; komşu şaşırmıştır.', [('Elif haklıdır; komşu sevinmiştir.', 'Bu sözde komşu sevinmiyor, şaşırıyor.'), ('İkisi de haklıdır.', '1. yüz uygun değil.'), ('İkisi de haksızdır.', '3. yüz uygundur.')],
  'Metinde “Komşu şaşırdı.” denmektedir.', gorsel=C(3)),
S('K6 · neden-sonuç', 'zor', 'görsel', KAP + "<br>Görseldeki yüz ifadeleri canlandırmada kullanılacaktır." + B + "Kapıyı açan Elif rolündeki öğrenci kadını ıslak görünce hangi ifadeyle başlamalı, kadını içeri aldıktan sonra hangisine geçmelidir?" + E,
  'Önce 2. yüz, sonra 1. yüz', [('Önce 4. yüz, sonra 3. yüz', 'Elif kızmıyor.'), ('Önce 1. yüz, sonra 4. yüz', 'Metne aykırı.'), ('Baştan sona 4. yüz', 'Elif yardımseverdir.')],
  'Elif kadının hâline üzülür, yardım edince sevinir.', gorsel=C(3)),
# ---------- C04 hazırlık adımları
S('K7 · sıralama', 'kolay', 'görsel', "Defterde canlandırma hazırlığının adımları verilmiştir." + B + "Rolleri paylaştıktan hemen sonra ne yapılmalıdır?" + E,
  'Prova yapılmalıdır.', [('Hikâye dinlenmelidir.', 'İlk adımdır.'), ('Kahramanlar belirlenmelidir.', 'Rol paylaşımından öncedir.'), ('Canlandırma hemen sergilenmelidir.', 'Önce prova yapılır.')],
  'Sıra: dinle → kahramanları belirle → rolleri paylaş → prova → sergile.', gorsel=C(4)),
S('T3k · karar', 'orta', 'görsel', "Mert’in grubu hikâyeyi dinledikten hemen sonra rolleri paylaştı; ama kimin hangi kahramanın nasıl biri olduğunu bilmediğini fark ettiler." + B + "Defterdeki adımlara göre grup hangi adımı atlamıştır?" + E,
  'Kahramanları ve özelliklerini belirleme', [('Hikâyeyi dinleme', 'Hikâyeyi dinlemişler.'), ('Prova yapma', 'Henüz o aşamaya gelmediler.'), ('Canlandırmayı sergileme', 'Son adım.')],
  'Kahramanların özelliklerini bilmemeleri 2. adımın atlandığını gösterir.', gorsel=C(4)),
S('K9 · doğru-yanlış', 'zor', 'görsel', "Defterdeki adımlarla ilgili şu yargılar yazılmıştır:<br>1. Prova, canlandırmadan önce yapılır.<br>2. Roller hikâye dinlenmeden paylaşılmalıdır.<br>3. Kahramanların özellikleri, nasıl oynanacaklarını belirler." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, Y, D', [('D, D, D', 'Roller hikâyeyi dinledikten sonra paylaşılır.'), ('Y, Y, D', 'Prova sergilemeden önce yapılır.'), ('D, Y, Y', 'Özellikler rolün nasıl oynanacağını belirler.')],
  'Adımların sırası ve amacı düşünülmelidir.', gorsel=C(4)),
# ---------- K6 V03 kukla
S('GS · resim okuma', 'kolay', 'görsel', "Görselde bir öğrenci kukla sahnesinin arkasında, önünde iki izleyici vardır." + B + "Bu öğrenci hikâyeyi nasıl canlandırmaktadır?" + E,
  'Kuklalarla', [('Kostüm giyerek sahnede', 'Öğrenci kukla sahnesinin arkasında.'), ('Resim çizerek', 'Resim çizmiyor.'), ('Şarkı söyleyerek dans ederek', 'Görselde yok.')],
  'Elinde kedi ve tavşan kuklaları vardır.', gorsel=K6),
S('K2 · tek doğru', 'orta', 'görsel', "Görseldeki öğrenci kedi ile tavşanın tartıştığı bir hikâyeyi kuklalarla canlandırıyor." + B + "İki kahramanın farklı olduğunu izleyicilere göstermek için en çok ne yapmalıdır?" + E,
  'Her kukla için farklı bir ses tonu kullanmalıdır.', [('Kuklaları hiç hareket ettirmemelidir.', 'Canlandırma donuk olur.'), ('Bütün konuşmaları aynı sesle yapmalıdır.', 'Kahramanlar ayırt edilemez.'), ('İzleyicilere sırtını dönmelidir.', 'Zaten perde arkasında; bu bir yöntem değil.')],
  'Farklı sesler kahramanları ayırt ettirir.', gorsel=K6),
S('US · uzun şıklı', 'zor', 'görsel', "Görseldeki kukla gösterisini izleyen iki küçük öğrenci, gösteriden sonra hikâyeyi hatırlayamadı." + B + "Gösteriyi yapan öğrenci bir dahaki sefere ne yaparsa izleyicilerin hikâyeyi daha iyi anlamasını sağlar?" + E,
  'Olayları sırasıyla canlandırıp kahramanların konuşmalarını açık ve anlaşılır bir sesle söylemelidir.',
  [('Kuklaların sayısını artırıp sahneye daha çok renkli süs eklemelidir.', 'Süs anlamayı sağlamaz.'), ('Gösteriyi daha hızlı bitirip izleyicilere hemen soru sormalıdır.', 'Hız anlamayı zorlaştırır.'), ('Hikâyenin yalnızca sonunu canlandırıp başını atlamalıdır.', 'Olay örgüsü bozulur.')],
  'Olay sırası ve anlaşılır ses, hikâyenin anlaşılmasını sağlar.', gorsel=K6),
# ---------- D3 V06 tiyatro perde
S('GS · resim okuma', 'kolay', 'görsel', "Görselde kapalı bir tiyatro perdesinin önünde bazı eşyalar ve seyirciler vardır." + B + "Perde önündeki eşyalara bakılırsa canlandırılacak hikâyede hangi kahraman büyük olasılıkla yer alır?" + E,
  'Kral ya da kraliçe', [('Astronot', 'Uzay eşyası yok.'), ('Aşçı', 'Mutfak eşyası yok.'), ('Doktor', 'Stetoskop vb. yok.')],
  'Taç bir kral ya da kraliçeyi düşündürür.', gorsel=D3),
S('K6 · neden-sonuç', 'orta', 'görsel', "Görseldeki taç ve tahta kılıç canlandırmada kullanılacaktır." + B + "Canlandırmada böyle eşyaların kullanılmasının nedeni nedir?" + E,
  'Kahramanları ve hikâyenin geçtiği dünyayı izleyiciye tanıtmak', [('Sahneyi kalabalık göstermek', 'Amaç bu değil.'), ('Oyunun süresini uzatmak', 'İlgisi yok.'), ('İzleyicinin dikkatini dağıtmak', 'Tersine dikkati toplar.')],
  'Eşyalar rolü ve ortamı tanıtır.', gorsel=D3),
S('K10 · hata bulma', 'zor', 'görsel', "Görseldeki oyunda kral rolündeki öğrenci, tacını takmış ama sahneye kamburlaşarak çıkıp mırıldanarak konuşmuştur." + B + "Öğrencinin hatası nedir?" + E,
  'Duruşu ve sesi rolündeki kahramanın özelliklerine uymamaktadır.', [('Taç takmamıştır.', 'Taç takmıştır.'), ('Rolünü çok iyi oynamıştır.', 'Kral genellikle dik ve güçlü sesle konuşur.'), ('Sahneye perde açılmadan çıkmıştır.', 'Verilmemiş.')],
  'Canlandırmada beden ve ses de role uygun olmalıdır.', gorsel=D3),
# ---------- K2 V03 sahnede canlandırma
S('K2 · tek doğru', 'kolay', 'görsel', "Görselde iki öğrenci sahnede bir öyküyü canlandırıyor." + B + "Kız öğrencinin yaptığı hareket ne anlatıyor olabilir?" + E,
  'Uzaktaki bir şeyi göstermesini', [('Uyuduğunu', 'Ayakta ve hareketli.'), ('Ağladığını', 'Yüzü gülüyor.'), ('Koştuğunu', 'Yerinde duruyor.')],
  'Eliyle yukarıyı işaret ediyor.', gorsel=K2),
S('K13 · görüş', 'zor', 'görsel', "Görselde kız öğrenci bir yeri işaret ediyor, erkek öğrenci o yöne bakıyor.<br>Ada: “Erkek öğrenci rolüne uygun tepki veriyor.”<br>Efe: “İki öğrenci birbirini hiç dinlemiyor.”" + B + "Hangisi görsele göre doğrudur?" + E,
  'Yalnız Ada', [('Yalnız Efe', 'Erkek öğrenci gösterilen yöne bakıyor.'), ('Her ikisi', 'Efe’nin yorumu yanlış.'), ('Hiçbiri', 'Ada haklı.')],
  'Canlandırmada karşıdaki kahramana tepki vermek önemlidir.', gorsel=K2),
S('BG · bilgi', 'orta', 'görsel', "Görseldeki canlandırmada iki öğrenci sahnededir, önlerinde izleyiciler vardır." + B + "Canlandırma yapan öğrenciler izleyicilere göre nasıl durmalıdır?" + E,
  'Yüzleri izleyicilere görünecek biçimde', [('İzleyicilere sırtını dönerek', 'İfadeleri görülmez.'), ('Perdenin arkasına saklanarak', 'Kukla gösterisi değil.'), ('Sahnenin dışında', 'Canlandırma sahnede yapılır.')],
  'Yüz ifadeleri ve jestler izleyiciye görünmelidir.', gorsel=K2),
# ---------- K8 V06 dede masal
S('BG · bilgi', 'kolay', 'görsel', "Görselde dede, torunlarına masal anlatıyor; ses dalgası inişli çıkışlı çizilmiştir." + B + "İnişli çıkışlı ses dalgası neyi gösterir?" + E,
  'Dedenin sesini olaylara göre değiştirdiğini', [('Dedenin hiç konuşmadığını', 'Ses dalgası var.'), ('Pencerenin açık olduğunu', 'İlgisi yok.'), ('Torunların uyuduğunu', 'Dinliyorlar.')],
  'Ses tonunu değiştirmek anlatımı canlandırır.', gorsel=K8(6)),
S('K7 · sıralama', 'orta', 'görsel', "Görseldeki dede “Aslan ile Fare” masalını anlattı. Torunlar şimdi masalı canlandıracak:" + ASL + B + "Canlandırmada ilk olarak hangi olay gösterilmelidir?" + E,
  'Farenin uyuyan aslanın üzerinde koşturması', [('Aslanın ağa düşmesi', 'Ortadaki olay.'), ('Farenin ipleri kemirmesi', 'Sondaki olay.'), ('Aslanın fareyi bırakması', 'Yakalamadan sonra.')],
  'Olaylar dinlenen sırayla canlandırılır.', gorsel=K8(6)),
S('K3 · olumsuz kök', 'zor', 'görsel', "Görseldeki torunlar dedelerinden dinledikleri masalı canlandıracak:" + ASL + B + "Fare rolündeki öğrencinin aşağıdakilerden hangisini yapması masala <u>uygun düşmez</u>?" + E,
  'Aslana bağırarak emir vermesi', [('Yakalanınca titreyerek konuşması', 'Metinde titreyerek konuşuyor.'), ('İpleri kemirir gibi yapması', 'Metinde var.'), ('Küçük adımlarla hızlıca koşması', 'Fareye uygun.')],
  'Fare küçük ve korkmuştur; emir veren bir tavır uygun değildir.', gorsel=K8(6)),
# ---------- K8 V02 ses şiddeti
S('GR · grafik okuma', 'kolay', 'görsel', "Görselde aynı öğrencinin üç farklı ses şiddeti çubuklarla gösterilmiştir." + B + "Canlandırmada dev rolündeki öğrenci bağırıyormuş gibi konuşacaksa hangi panele uygun ses kullanmalıdır?" + E,
  'Üçüncü panel', [('Birinci panel', 'En kısık ses.'), ('İkinci panel', 'Orta ses.'), ('Hiçbiri', 'Üçüncü panel en yüksek sestir.')],
  'Çubukların hepsinin dolu olduğu panel en yüksek sesi gösterir.', gorsel=K8(2)),
S('T3k · karar', 'orta', 'görsel', "Canlandırmada bir kahraman, uyuyan bebeği uyandırmamak için kardeşine bir şey fısıldayacak." + B + "Bu kahramanı oynayan öğrenci görseldeki hangi ses düzeyini seçmelidir?" + E,
  'Birinci paneldeki', [('İkinci paneldeki', 'Fısıltı için fazla.'), ('Üçüncü paneldeki', 'Bebek uyanır.'), ('İkinci ve üçüncü arası', 'Fısıltı en kısık sestir.')],
  'Fısıldama en düşük ses düzeyidir.', gorsel=K8(2)),
S('K8 · boşluk doldurma', 'zor', 'görsel', "Görseldeki ses çubukları düşünülerek şu cümle yazılmıştır: “Canlandırmada ses şiddeti, kahramanın ...... ve bulunduğu duruma göre ayarlanmalıdır.”" + B + "Boşluğa hangisi gelmelidir?" + E,
  'duygusuna', [('boyuna', 'Ses şiddetini duygu ve durum belirler.'), ('kıyafetine', 'Kıyafet sesi belirlemez.'), ('adına', 'Ad sesi belirlemez.')],
  'Kızgın, korkmuş, sevinçli kahramanlar farklı ses şiddetiyle konuşur.', gorsel=K8(2)),
# ---------- K8 V03 konuşma hızı
S('K2 · tek doğru', 'orta', 'görsel', "Görselin solunda sıkışık satırlar ve tavşan, sağında düzenli satırlar ve onay işareti vardır." + B + "Canlandırmada repliklerin söylenmesiyle ilgili görselin verdiği mesaj nedir?" + E,
  'Replikler anlaşılır bir hızda söylenmelidir.', [('Replikler olabildiğince hızlı söylenmelidir.', 'Sol panel olumsuz örnektir.'), ('Replikleri tavşan oynamalıdır.', 'Tavşan hızı simgeler.'), ('Replikler yazılı okunmalıdır.', 'Görselin mesajı hızla ilgilidir.')],
  'Onay işareti düzenli, uygun hızı gösterir.', gorsel=K8(3)),
S('K10 · hata bulma', 'orta', 'görsel', "Kemal canlandırmada heyecanlanıp bütün repliklerini görselin sol panelindeki gibi söyledi." + B + "Bunun sonucu ne olur?" + E,
  'İzleyiciler konuşmaları anlamakta zorlanır.', [('Canlandırma daha anlaşılır olur.', 'Hızlı konuşma anlaşılırlığı azaltır.'), ('Kahramanın duyguları daha iyi anlaşılır.', 'Hız bunu sağlamaz.'), ('Sahne daha renkli görünür.', 'İlgisi yok.')],
  'Çok hızlı konuşma anlaşılmayı engeller.', gorsel=K8(3)),
S('US · uzun şıklı', 'kolay', 'görsel', "Görseldeki iki paneli inceleyen öğretmen, canlandırma öncesi öğrencilere öneride bulundu." + B + "Öğretmenin önerisi hangisi olabilir?" + E,
  'Repliklerinizi acele etmeden, her kelimeyi anlaşılır biçimde söyleyin.',
  [('Repliklerinizi çabucak bitirin ki oyun kısa sürsün ve herkes evine gitsin.', 'Sol panel bunu olumsuz gösterir.'), ('Repliklerinizi kâğıttan okuyun, izleyicilere hiç bakmayın.', 'Görselle ilgisi yok.'), ('Repliklerinizi tavşan gibi zıplayarak söyleyin, böylece eğlenceli olur.', 'Tavşan hızı simgeler.')],
  'Sağ panel uygun hızı, sol panel aşırı hızı gösterir.', gorsel=K8(3)),
# ---------- K20 V03 jestler
S('K2 · tek doğru', 'orta', 'görsel', "Görselde bir öğrencinin üç farklı jesti gösterilmiştir. Canlandırmada kahraman “Size çok teşekkür ederim.” diyecek." + B + "Öğrenci hangi jesti kullanmalıdır?" + E,
  'Üçüncü paneldeki, eli göğüste', [('Birinci paneldeki, işaret etme', 'Bir yeri göstermek içindir.'), ('İkinci paneldeki, kolları açma', 'Büyüklük anlatır.'), ('Hiçbiri', 'Üçüncü jest uygundur.')],
  'Eli göğse koymak teşekkür ve içtenlik bildirir.', gorsel=K20(3)),
S('K9 · doğru-yanlış', 'orta', 'görsel', "Görseldeki jestlerle ilgili şu yargılar yazılmıştır:<br>1. “Şu dağın tepesinde yaşarmış.” derken 1. jest kullanılabilir.<br>2. “Kocaman bir dev çıkagelmiş.” derken 2. jest kullanılabilir.<br>3. “Çok üzgünüm.” derken 2. jest kullanılmalıdır." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, Y, Y', 'Kolları açmak büyüklüğü anlatır.'), ('Y, D, D', 'İşaret etmek bir yeri göstermek içindir.'), ('D, D, D', 'Kolları açmak üzüntü anlatmaz.')],
  'Jestler söylenen sözle uyumlu olmalıdır.', gorsel=K20(3)),
S('K6 · neden-sonuç', 'zor', 'görsel', "Görseldeki jestler canlandırmada kullanılmıştır." + B + "Canlandırmada sözlerle uyumlu jestler kullanmanın sonucu nedir?" + E,
  'İzleyiciler olayı ve kahramanın duygusunu daha kolay anlar.', [('Repliklerin ezberlenmesine gerek kalmaz.', 'Jestler sözlerin yerini tutmaz.'), ('Canlandırma daha uzun sürer.', 'Amaç bu değil.'), ('Kahramanların sayısı artar.', 'İlgisi yok.')],
  'Uyumlu jestler anlatımı destekler.', gorsel=K20(3)),
# ---------- K20 V04 aşırı hareket
S('GS · resim okuma', 'orta', 'görsel', "Görselin solunda öğrenci sürekli sallanıyor, sağında tek bir jestle sakince duruyor." + B + "Canlandırmada hangisi doğru olandır?" + E,
  'Sağdaki gibi, gerektiği kadar jest kullanmak', [('Soldaki gibi sürekli hareket etmek', 'Dikkati dağıtır.'), ('Hiç kımıldamadan heykel gibi durmak', 'Sağdaki öğrenci de jest yapıyor.'), ('Sahneye sırtını dönmek', 'Görselde yok.')],
  'Aşırı hareket dikkati dağıtır; amaçlı jest anlatımı güçlendirir.', gorsel=K20(4)),
S('K13 · görüş', 'zor', 'görsel', "Görselin sol panelindeki öğrenci, canlandırmada sürekli sallandığı için eleştirildi.<br>Öğrenci: “Ama ben heyecanlı bir kahramanı oynuyordum.”" + B + "Bu savunmaya verilebilecek en uygun cevap hangisidir?" + E,
  'Heyecanı yüz ifadesi ve ses tonuyla da gösterebilirdin; sürekli sallanmak dikkati dağıtır.', [('Haklısın, heyecanlı kahramanlar hep sallanmalıdır.', 'Aşırı hareket anlatımı bozar.'), ('Heyecanlı kahramanlar canlandırılamaz.', 'Yanlış.'), ('Bir dahaki sefere hiç konuşma.', 'Çözüm değil.')],
  'Duygu, abartılı hareket yerine ifade ve sesle verilir.', gorsel=K20(4)),
S('K7 · sıralama', 'zor', 'görsel', "Görseldeki öğrenci sol paneldeki durumdan sağdaki duruma geçmek için çalışıyor." + B + "Hangi çalışma sırası en uygundur?" + E,
  'Kendini kaydedip izlemek → fazla hareketleri fark etmek → az ve amaçlı jestle prova yapmak', [('Prova yapmadan sahneye çıkmak → sonra izlemek', 'Düzeltme olmaz.'), ('Jestleri tamamen bırakmak → sahneye çıkmak', 'Sağ panelde de jest var.'), ('Daha hızlı sallanmak → kaydetmek', 'Ters yön.')],
  'Fark etme → düzeltme → prova sırası izlenir.', gorsel=K20(4)),
# ---------- sözel
S('K2 · tek doğru', 'kolay', 'sözel', KAZ + B + "Bu fıkra canlandırılacaksa kaç kahraman rolü gerekir?" + E,
  '2', [('1', 'Hoca ve komşu vardır.'), ('3', 'Üçüncü kişi yok.'), ('4', 'Fazla.')],
  'Nasreddin Hoca ve komşu.'),
S('K3 · olumsuz kök', 'kolay', 'sözel', KAZ + B + "Bu fıkranın canlandırılmasında hangisine <u>gerek yoktur</u>?" + E,
  'Bir ağaç', [('Bir kazan', 'Fıkrada kazan var.'), ('Küçük bir tencere', 'Fıkrada tencere var.'), ('Hoca’nın kavuğu', 'Hoca’yı tanıtır.')],
  'Fıkrada ağaç geçmez.'),
S('K8 · boşluk doldurma', 'kolay', 'sözel', KAZ + "<br>Komşu rolündeki öğrenci “Kazanın doğurdu.” sözünü duyunca ...... bir yüz ifadesi takınmalıdır." + B + "Boşluğa hangisi gelmelidir?" + E,
  'sevinçli', [('öfkeli', 'Komşu sevinçle tencereyi aldı.'), ('korkmuş', 'Metinde yok.'), ('uykulu', 'İlgisiz.')],
  'Metinde komşunun sevinçle aldığı söylenir.'),
S('T3k · karar', 'kolay', 'sözel', ASL + B + "Aslan rolünü alan öğrenci fareyi bırakırken nasıl davranmalıdır?" + E,
  'Gülerek, güçlü bir tavırla', [('Ağlayarak', 'Metinde gülerek bıraktı.'), ('Korkarak titreyerek', 'Bu farenin tavrı.'), ('Uyuyarak', 'Uyanmıştır.')],
  'Metinde “Aslan gülerek onu bıraktı.” denir.'),
S('GR · tablo okuma', 'orta', 'sözel', ASL + "<br>Canlandırma için sahneler: 1. Ormanda uyku 2. Yakalanma ve söz 3. Ağa düşme 4. Kurtuluş" + B + "“Beni bırak, bir gün sana yardım ederim.” sözü hangi sahnede söylenir?" + E,
  '2. sahnede', [('1. sahnede', 'Aslan uyuyor.'), ('3. sahnede', 'Aslan ağa düşüyor.'), ('4. sahnede', 'Fare aslanı kurtarıyor.')],
  'Fare yakalanınca bu sözü söyler.'),
S('US · uzun şıklı', 'orta', 'sözel', KAP + B + "Bu metnin canlandırılmasında yaşlı kadın rolündeki öğrencinin yapması gerekenleri en iyi anlatan hangisidir?" + E,
  'Üşümüş gibi titreyerek kapıyı çalmalı, çay ikram edilince teşekkür ederken duygulanmalıdır.',
  [('Neşeyle koşarak içeri girmeli, çay ikram edilince kızgın bir sesle reddetmelidir.', 'Metne aykırı.'), ('Kapıyı çalmadan içeri girmeli, hiç konuşmadan sahneden ayrılmalıdır.', 'Metne aykırı.'), ('Şemsiyesini açıp sahnede dans etmeli, Elif’e şarkı söylemelidir.', 'Metinde yok.')],
  'Kadın ıslanmıştır ve teşekkür ederken gözleri dolar.'),
S('BG · bilgi', 'zor', 'sözel', "Canlandırmada “anlatıcı” rolü de bulunabilir." + B + "Anlatıcının görevi hangisidir?" + E,
  'Kahramanların konuşmalarıyla verilemeyen olayları ve ortamı izleyiciye aktarmak', [('Bütün kahramanların yerine konuşmak', 'Kahramanlar kendi repliklerini söyler.'), ('Sahne eşyalarını taşımak', 'Bu görevlilerin işi.'), ('İzleyicileri susturmak', 'Görevi değil.')],
  'Anlatıcı, olay ve ortam bilgisini aktarır.'),
S('K9 · doğru-yanlış', 'orta', 'sözel', "Canlandırmayla ilgili şu yargılar yazılmıştır:<br>1. Kahramanın duygusu yüz ifadesiyle gösterilir.<br>2. Olaylar dinlenen sıraya göre canlandırılır.<br>3. Canlandırmada sesimizi hiç değiştirmemeliyiz." + B + "Yargıların doğru (D) ya da yanlış (Y) olma sırası hangisidir?" + E,
  'D, D, Y', [('D, Y, Y', 'Olay sırası korunur.'), ('Y, D, Y', 'Duygu yüz ifadesiyle gösterilir.'), ('D, D, D', 'Ses kahramana göre değişebilir.')],
  'Ses tonu kahramana ve duyguya göre değişir.'),
S('K10 · hata bulma', 'kolay', 'sözel', TIL + "<br>Canlandırmada Tilki rolündeki öğrenci kargaya bağırarak “Hemen öt!” dedi." + B + "Öğrencinin hatası nedir?" + E,
  'Tilkinin tatlı dilli, kurnaz özelliğine uymayan bir tavır sergilemiştir.', [('Repliğini çok yavaş söylemiştir.', 'Sorun tavırdadır.'), ('Peyniri yere düşürmüştür.', 'Peynir kargada.'), ('Hiç konuşmamıştır.', 'Konuştu.')],
  'Tilki kargayı överek kandırır, bağırmaz.'),
S('K6 · neden-sonuç', 'orta', 'sözel', "Grup, canlandırmadan önce iki kez prova yaptı." + B + "Provanın canlandırmaya katkısı nedir?" + E,
  'Eksikleri fark edip düzeltmelerini sağlar.', [('Canlandırmayı gereksiz kılar.', 'Prova hazırlıktır.'), ('Rollerin sayısını artırır.', 'İlgisi yok.'), ('Hikâyeyi değiştirir.', 'Değiştirmez.')],
  'Prova, hataları önceden görmeyi sağlar.'),
S('K13 · görüş', 'kolay', 'sözel', ASL + "<br>Nil: “Fare rolü küçük olduğu için önemsizdir.”<br>Ali: “Fare olmasa aslan kurtulamazdı; rol çok önemlidir.”" + B + "Hangi öğrencinin görüşü masala uygundur?" + E,
  'Ali', [('Nil', 'Fare masalın sonucunu belirler.'), ('İkisi', 'Nil’in görüşü masala aykırı.'), ('Hiçbiri', 'Ali haklı.')],
  'Fare aslanı kurtarır; rolü önemlidir.'),
S('T3k · karar', 'zor', 'sözel', KAZ + "<br>Sınıfta fıkra iki grup tarafından canlandırıldı. 1. grupta Hoca son sözünü öfkeyle bağırarak, 2. grupta gülümseyerek ve sakin bir sesle söyledi." + B + "Hangi grubun canlandırması fıkraya daha uygundur?" + E,
  '2. grup; çünkü Hoca komşusuna nükteli bir ders veriyor ve metinde gülümsediği söyleniyor.', [('1. grup; çünkü Hoca komşusuna çok kızmıştır.', 'Metinde “Hoca gülümsedi” denir.'), ('İki grup da aynı derecede uygundur.', 'Öfke metne aykırıdır.'), ('Hiçbiri; Hoca bu sözü söylememelidir.', 'Söz fıkranın esprisidir.')],
  'Fıkranın sonunda Hoca gülümseyerek konuşur.'),
S('K2 · tek doğru', 'zor', 'sözel', TIL + "<br>Canlandırmada karga “ötmek için ağzını açtığında” peynir düşecek; ama karganın konuşan bir repliği yok." + B + "Karga rolündeki öğrenci bu anı izleyiciye en iyi nasıl gösterir?" + E,
  'Gururla başını kaldırıp ağzını açar, elindeki peyniri yere bırakır ve şaşkın bir ifade takınır.', [('Anlatıcının yerine bütün olayı kendisi anlatır.', 'Rolünün dışına çıkar.'), ('Sahneden çıkar, peyniri tilkiye uzatır.', 'Metinde peynir düşer, verilmez.'), ('Hiçbir şey yapmadan bekler.', 'Olay izleyiciye aktarılmaz.')],
  'Konuşmasız anlar beden ve yüz ifadesiyle canlandırılır.'),
S('K13 · görüş', 'zor', 'sözel', KAP + "<br>Defne: “Bu metinde konuşma az, canlandırılamaz.”<br>Kaan: “Konuşma az olsa da hareketler ve yüz ifadeleriyle canlandırılabilir; gerekirse anlatıcı eklenir.”" + B + "Hangi görüş doğrudur?" + E,
  'Kaan’ın görüşü', [('Defne’nin görüşü', 'Hareket ve ifadeyle canlandırılabilir.'), ('İkisinin de görüşü', 'Defne yanılıyor.'), ('Hiçbirinin görüşü', 'Kaan haklı.')],
  'Canlandırma yalnız sözle değil, beden diliyle de yapılır.'),
]

O_ = [
O('rol kartı', 'kolay', "Rol kartlarını inceleyiniz.", [("Karga rolündeki öğrenci nasıl durmalıdır?", 2, 'Başını dik tutarak, gururlu.', '2 p.'), ("Anlatıcının sesi nasıl olmalıdır?", 2, 'Sakin ve açık.', '2 p.')], gorsel=C(1)),
O('sahne planı', 'kolay', "Sahne planını inceleyiniz.", [("Ağaç hangi sahnede kullanılır?", 1, '2. sahne', '1 p.'), ("Karga hangi sahnelerde yer alır?", 2, '1 ve 2', '2 p.'), ("Planda eksik gördüğünüz bir şeyi yazınız.", 1, '1. sahnede dal/ağaç', '1 p.')], gorsel=C(2)),
O('yüz ifadeleri', 'kolay', TIL, [("Tilki kargayı överken hangi yüz ifadesini (1–4) takınmalıdır?", 2, '1. yüz', '2 p.'), ("Peyniri kaybeden karga için hangisi uygundur? Neden?", 2, '2. yüz, üzüldüğü için', '2 p.')], gorsel=C(3)),
O('hazırlık', 'kolay', "Defterdeki adımları inceleyiniz.", [("Prova neden yapılır?", 2, 'Eksikleri görmek için', '2 p.'), ("Hikâyeyi dinlemeden rol paylaşırsak ne olur?", 2, 'Kahramanları bilemeyiz.', '2 p.')], gorsel=C(4)),
O('kukla', 'orta', "Görseldeki kukla gösterisini inceleyiniz.", [("Kedi ve tavşan kuklaları için iki farklı ses özelliği yazınız.", 2, 'Kedi ince, tavşan hızlı...', '2 p.'), ("Küçük izleyiciler için gösteride nelere dikkat edilmelidir?", 2, 'Açık ses, kısa replik', '2 p.')], gorsel=K6),
O('tiyatro', 'orta', "Görseldeki perde önündeki eşyaları inceleyiniz.", [("Bu eşyalarla canlandırılabilecek bir hikâye kahramanı yazınız.", 2, 'Kral, şövalye', '2 p.'), ("Bu kahramanın sesi ve duruşu nasıl olmalıdır?", 2, 'Dik, güçlü ses', '2 p.')], gorsel=D3),
O('sahne', 'orta', "Görseldeki iki öğrenci sahnede bir öyküyü canlandırıyor.", [("Kızın jestine uygun bir replik yazınız.", 2, 'Bak, şurada bir kale var!', '2 p.'), ("Erkek öğrencinin cevabını yazınız.", 2, 'Açık uçlu uygun replik', '2 p.')], gorsel=K2),
O('masal', 'orta', ASL, [("Masalı dört sahneye ayırınız.", 4, 'uyku / yakalanma / ağ / kurtuluş', 'Her sahne 1 p.')], gorsel=K8(6)),
O('ses şiddeti', 'orta', "Görseldeki ses düzeylerini inceleyiniz.", [("Fısıldayan bir kahraman hangi paneli kullanmalıdır?", 1, '1. panel', '1 p.'), ("Bağıran bir dev hangi paneli kullanmalıdır?", 1, '3. panel', '1 p.'), ("Sizce ses şiddeti neye göre ayarlanmalıdır?", 2, 'Duyguya ve duruma göre', '2 p.')], gorsel=K8(2)),
O('hız', 'zor', "Görseldeki iki paneli inceleyiniz.", [("Hangi panel canlandırmaya uygundur? Neden?", 2, 'Sağ; anlaşılır hız', '2 p.'), ("Heyecanlanınca hızlı konuşan bir arkadaşınıza öneride bulununuz.", 2, 'Nefes al, yavaş...', '2 p.')], gorsel=K8(3)),
O('jestler', 'zor', "Görseldeki üç jesti inceleyiniz.", [("Her jest için uygun birer replik yazınız.", 3, 'Şuraya bakın! / Kocaman! / Teşekkürler.', 'Her biri 1 p.'), ("Jest ile söz uyumsuz olursa ne olur?", 1, 'İzleyici karışır.', '1 p.')], gorsel=K20(3)),
O('hareket', 'zor', "Görseldeki iki paneli inceleyiniz.", [("Soldaki öğrencinin hatasını yazınız.", 2, 'Sürekli sallanıyor.', '2 p.'), ("Bu hatayı düzeltmek için iki öneri yazınız.", 2, 'Kayıt izlemek, prova', '2 p.')], gorsel=K20(4)),
O('fıkra', 'kolay', KAZ, [("Fıkrayı canlandırmak için gereken eşyaları yazınız.", 2, 'Kazan, tencere, kavuk', '2 p.'), ("Hoca’nın son sözünü nasıl bir ses tonuyla söylemeliyiz? Neden?", 2, 'Gülümseyerek, şakacı', '2 p.')]),
O('kapı', 'zor', KAP, [("Elif’in kadına söyleyebileceği iki replik yazınız.", 2, 'Buyurun içeri...', '2 p.'), ("Kadının son sahnedeki duygusunu nasıl gösterirsiniz?", 2, 'Gözleri dolu, teşekkür', '2 p.')]),
O('tilki', 'zor', TIL, [("Tilkinin repliğini canlandırmaya uygun biçimde yeniden yazınız.", 2, 'Ne güzel tüylerin var...', '2 p.'), ("Canlandırmada anlatıcının söyleyeceği bir cümle yazınız.", 2, 'Karga ağzında peynirle dala kondu.', '2 p.')]),
]

derle(kod=KOD, cikti='Dinlediği/izlediği hikâye edici metinleri canlandırır.', ders='Türkçe', ders_kod='turkce',
      ders_klasor='turkce', konu='Hikâye edici metinleri canlandırma', T=T, O_=O_, seed=4110, gorsel_hedef=0.6, sinif=4,
      not_='4. sınıf, 2019 programı; 4 şık. Dinleme/izleme metinleri kökte verilmiştir.')
