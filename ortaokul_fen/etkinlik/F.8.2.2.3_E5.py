def b(x, y, no, c, dolu=0, gen=None, kx=23, ky=2):
    f = "#5b6770" if dolu else "#fff"; t = "#fff" if dolu else "#222"
    s = f'<rect x="{x-17}" y="{y-17}" width="34" height="34" fill="{f}" stroke="#333" stroke-width="2"/>' if c == "e" else f'<circle cx="{x}" cy="{y}" r="18" fill="{f}" stroke="#333" stroke-width="2"/>'
    s += f'<text x="{x}" y="{y+5}" font-size="14" font-weight="700" fill="{t}" text-anchor="middle">{no}</text>'
    return s + (f'<text x="{x+24}" y="{y+18}" font-size="14" font-weight="700">{gen}</text>' if gen else f'<rect x="{x+kx}" y="{y+ky}" width="34" height="20" rx="3" fill="#fffbe8" stroke="#b58a00" stroke-dasharray="3 2"/>')
SOY = '<svg viewBox="0 0 700 292" width="170mm"><g stroke="#333" stroke-width="2" fill="none"><path d="M267 30H433M350 30V72M245 72H455M245 72V84M455 72V84M137 102H227M182 102V152M473 102H563M518 102V152"/><path d="M200 168H500M200 174H500M350 174V232"/></g>' + b(250,30,1,"e",0,"Aa")+b(450,30,2,"k",0,"AA")+b(120,102,3,"k",0,"AA")+b(245,102,4,"e")+b(455,102,5,"k")+b(580,102,6,"e",0,"AA")+b(182,171,7,"k",kx=-58,ky=-10)+b(518,171,8,"e",ky=-10)+b(350,250,9,"e",1,"aa") + '<g font-size="12"><rect x="10" y="222" width="13" height="13" fill="#fff" stroke="#333"/><text x="28" y="233">Sağlıklı erkek</text><circle cx="17" cy="248" r="7" fill="#fff" stroke="#333"/><text x="28" y="252">Sağlıklı kadın</text><rect x="10" y="262" width="13" height="13" fill="#5b6770" stroke="#333"/><text x="28" y="273">Hasta çocuk</text><path d="M520 246h26M520 251h26" stroke="#333" stroke-width="1.6"/><text x="552" y="253">Akraba evliliği</text></g></svg>'
V=("?","✓"); X=("?","✗")
E = dict(
 kod="F.8.2.2.3", sinif=8, tur="Karar etkinliği (konu sonu)", baslik="Hastalık Neden Yeniden Ortaya Çıktı?", bicim="Grup çalışması (4 kişi)", sure="40 dakika",
 kazanim="Akraba evliliklerinin genetik sonuçlarını tartışır.",
 amac="Akraba evliliğinin genetik sonuçlarını bir soy ağacıyla açıklamak ve kanıtlara dayanarak karar vermek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.2.3_E5_G1", en=70, metin="<p>Dağların arasındaki bir vadide aileler uzun yıllardır birbirleriyle evleniyor. Çekinik bir genle aktarılan bir kas hastalığı, büyüklerin hiçbirinde görülmediği hâlde bir çocukta ortaya çıkıyor.</p><p>Siz vadinin sağlık kurulusunuz. Önce bu olayı çözecek, sonra dört projeden hangisinin destekleneceğine karar vereceksiniz.</p>"),
  dict(t="gorev", no=1, tur="Genin izini sür", k="Hastalık geni a, sağlıklı gen A’dır. Sarı kutulara genotipleri yazınız, a geninin 1 numaradan 9 numaraya ulaştığı yolları renkli kalemle çiziniz.", ciz=SOY,
       cev="4, 5, 7 ve 8 numaraların hepsi Aa’dır. İki yol vardır: 1 → 4 → 7 → 9 ve 1 → 5 → 8 → 9. Aynı a geni iki koldan gelip 9 numarada buluşmuştur (aa)."),
  dict(t="gorev", no=2, tur="Çiftleri karşılaştır", k="Üç çiftin çocuklarında beklenen olasılıkları yazınız. Gerekirse arka yüze çaprazlama tablosu çiziniz.",
       tablo=dict(yuk=11, gen=["72mm","38mm","38mm","34mm"], bas=["Çift", "Sağlıklı, geni taşımıyor", "Sağlıklı, taşıyıcı", "Hasta"], satir=[
        ["<b>K:</b> İki kuzen de taşıyıcı (Aa × Aa)", ("?","%25"), ("?","%50"), ("?","%25")],
        ["<b>L:</b> Kuzenlerden biri taşıyıcı (Aa × AA)", ("?","%50"), ("?","%50"), ("?","%0")],
        ["<b>M:</b> Kuzen değiller, ikisi de taşıyıcı (Aa × Aa)", ("?","%25"), ("?","%50"), ("?","%25")]])),
  dict(t="gorev", no=3, tur="Riski açıkla", k="K ve M çiftlerinin sonucu aynı. Öyleyse akraba evliliği neden daha risklidir?", satir=3,
       cev="Kuzenler ortak büyükanne ve büyükbabadan aynı çekinik geni almış olabilir. Bu yüzden ikisinin de aynı hastalık genini taşıma olasılığı, akraba olmayan iki kişiye göre daha yüksektir."),
  ],[
  dict(t="kart", k=2, m=[
   ("Proje A · Köy toplantıları", [("Nasıl", "Hekim her köyde akraba evliliğinin risklerini anlatır."), ("Güçlü yönü", "En ucuz projedir, bir ayda bütün vadiye ulaşır."), ("Kimi saptar", "Kimin taşıyıcı olduğunu göstermez."), ("Ne zaman, kime bilgi verir", "Evlilikten önce, herkese genel bilgi verir.")]),
   ("Proje B · Evlilik öncesi test", [("Nasıl", "Evlenecek çiftlerden kan alınır, genetik danışman sonucu açıklar."), ("Güçlü yönü", "Çift, çocuklarıyla ilgili riski bilir; kararı kendisi verir."), ("Kimi saptar", "Aranan hastalık için sağlıklı taşıyıcıları bulur."), ("Ne zaman, kime bilgi verir", "Evlilikten önce, yalnız çiftin kendisine verir.")]),
   ("Proje C · Bebek taraması", [("Nasıl", "Her bebeğin topuğundan birkaç damla kan alınır."), ("Güçlü yönü", "Hasta bebeğin tedavisi ilk haftalarda başlar."), ("Kimi saptar", "Yalnız hasta doğan bebekleri bulur."), ("Ne zaman, kime bilgi verir", "Doğumdan sonra, yalnız anne babaya verir.")]),
   ("Proje D · Aile listesi", [("Nasıl", "Hasta çocuğu olan ailelerin adı köy panosuna asılır."), ("Güçlü yönü", "Evlenecek herkes listeyi kolayca görür."), ("Kimi saptar", "Hasta çocuğu olmayan taşıyıcılar listede yer almaz."), ("Ne zaman, kime bilgi verir", "Evlilikten önce, bütün köye açıklar.")])]),
  dict(t="gorev", no=4, tur="Ölçütlerle sına ve karar ver", k="Ölçütü karşılayana ✓, karşılamayana ✗ koyunuz. Sonra desteklenecek projeyi gerekçesiyle yazınız.", satir=3,
       tablo=dict(yuk=7, gen=["","20mm","20mm","20mm","20mm"], bas=["Ölçüt", "A", "B", "C", "D"], satir=[
        ["Sağlıklı görünen bütün taşıyıcı eş adaylarını bulabilmeli", X, V, X, X], ["Çocuk doğmadan önce bilgi vermeli", V, V, X, V], ["Kişisel sağlık bilgisi gizli kalmalı", V, V, V, X]]),
       cev="Proje B. Üç ölçütü birlikte karşılayan tek projedir. A kimin taşıyıcı olduğunu göstermez, C’nin bilgisi doğumdan sonra gelir, D sağlık bilgisini herkese açıklar ve taşıyıcıların çoğunu kaçırır."),
  dict(t="gorev", no=5, tur="Görüşleri tartış", k="Köy toplantısında iki görüş çıkıyor. Grup ikiye ayrılsın; her taraf bir görüşün doğru ve yanlış yanını soy ağacına ya da olasılık tablosuna dayanarak yazsın.",
       tablo=dict(yuk=27, gen=["50%","50%"], bas=["“Kuzeniyle evlenen herkesin çocuğu hasta doğar.”", "“Ailemizde hiç hasta yok, bizim için risk de yok.”"], satir=[[("?","Doğru yanı: Kuzen evliliğinde risk artar.<br>Yanlış yanı: Kesinlik yoktur. L çiftinde hasta çocuk beklenmez, K çiftinde olasılık %25’tir."), ("?","Doğru yanı: Hasta olmaması iyi bir işarettir.<br>Yanlış yanı: Taşıyıcılar sağlıklıdır. Soy ağacında 1, 4, 5, 7 ve 8 hasta değildi ama geni taşıyordu.")]])),
  dict(t="gorev", no=6, tur="Kararın sınırı", k="Seçtiğiniz projenin tek başına çözemeyeceği bir durum yazınız. Hangi projeyle desteklenebilir?", satir=2,
       cev="Örnek: Test yalnız aranan hastalığı gösterir, hasta doğan bebeği tedavi etmez; C ile desteklenebilir. İnsanlar testin önemini bilmezse gelmez; A ile desteklenebilir."),
  dict(t="rubrik", m=[["Soy ağacı", "Genotiplerin çoğu hatalı", "Genotipler doğru, yol eksik", "Genotipler ve iki yol doğru"], ["Olasılık ve risk", "Hesaplar hatalı", "Hesap doğru, açıklama eksik", "Hesap ve ortak ata açıklaması doğru"], ["Karar", "Gerekçe yok", "Gerekçe tek ölçüte dayanıyor", "Gerekçe üç ölçüte dayanıyor"], ["Tartışma", "Yalnız görüş var", "Bir yanı değerlendirmiş", "İki yanı kanıtla değerlendirmiş"]]),
 ]],
 ogretmen=[
  ("Uygulama", ["15 dk: 1–3. görev. Önce 9 numaranın genlerinin nereden geldiği sorulur, yukarı doğru gidilir.", "12 dk: Kartlar paylaşılır, 4. görev yapılır.", "10 dk: 5. görevde ikişer kişilik iki taraf görüşünü savunur, sonra yer değiştirir.", "3 dk: 6. görev bireysel yazılır."]),
  ("Duyarlılık", "Hiç kimseye kendi ailesindeki evlilikler ya da hastalıklar sorulmaz. Akraba evliliği yapan aileler için yargılayıcı söz kullanılmaz. Etkinlik tıbbi tavsiye değildir; bilgi için aile hekimine başvurulur."),
  ("Kararın anahtarı", "Yalnız B üç ölçütü karşılar. A ucuzluğuyla, C erken tedavisiyle, D kolay görülmesiyle çeker; her biri en az bir ölçütte elenir."),
  ("Kabul edilen farklı yanıtlar", ["4. görevde başka projelerin yararı da yazılabilir; karar üç ölçüte dayanmalıdır.", "6. görevde “Çift sonucu öğrense de evlenebilir.” yanıtı kabul edilir; karar çiftindir."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Akraba evliliği yeni hastalık geni oluşturur.” Sorunuz: a geni soy ağacında ilk kimde vardı?", "“%25, dört çocuktan biri mutlaka hasta demektir.” Sorunuz: Her çocukta olasılık yeniden mi başlar?", "“Akraba olmayanların çocuğunda çekinik hastalık görülmez.” Sorunuz: M çiftinin satırında ne yazıyor?"]),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Soy ağacında 9’dan başlatınız: “Bir a’yı annesinden, bir a’yı babasından aldı. Öyleyse 7’de en az bir a olmalı.”"),
  ("Zenginleştirme", "4 numara AA olsaydı 9 numara bu hastalıkla doğabilir miydi? Soy ağacını yeniden doldursunlar. (Doğmazdı; 7 numara AA olur, çocuk annesinden a alamaz.)"),
  ("Bilgi notu", "Türkiye’de evlenecek çiftlere aile hekimliği üzerinden ücretsiz SMA taşıyıcı taraması 27 Aralık 2021’den beri yapılmaktadır. Yenidoğan bebekler topuk kanıyla taranır."),
  ("Dayanak", "Program F.8.2.2.3. Vadi, aile, projeler ve ölçütler kurgudur. Olasılıklar tek genle aktarılan çekinik hastalık için hesaplanmıştır; soy ağacında yeni bir gen değişikliği olmadığı kabul edilmiştir."),
 ],
 istem={"F.8.2.2.3_E5_G1": "Wide 16:9 scene of a green mountain valley in Turkey with three small villages of stone houses, very close to each other at the valley floor, surrounded by high snowy mountains, one single narrow road leading out on the right. In the foreground on the left, a female doctor in a white coat with a stethoscope and a backpack walks toward the villages, facing right; beside a stone fountain at the center, an elderly couple and a young couple stand and greet her. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
)
