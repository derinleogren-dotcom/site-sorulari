SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
def camur():
    s = '<svg viewBox="0 0 620 178" width="166mm"><path d="M60 30H610V172H60z" fill="#c9b08d"/><path d="M60 30H610V16H60z" fill="#d6ecf8"/><path d="M60 30H610" stroke="#7a5a30" stroke-width="2.5"/><g font-size="12" text-anchor="end">'
    for c in range(0, 14): s += f'<path d="M{52 if c%5 else 46} {30+c*10}H60" stroke="#333"/>' + (f'<text x="42" y="{34+c*10}">{c}</text>' if c % 5 == 0 else "")
    s += '</g><text x="4" y="12" font-size="12">Derinlik (cm)</text>'
    for x, ad in ((130, "Halkalı cılıbıt"), (300, "Kızılbacak"), (470, "Kervançulluğu")): s += f'<text x="{x}" y="12" font-size="12.5" font-weight="700" text-anchor="middle">{ad}</text><path d="M{x} 17v10m-4-4l4 5 4-5" fill="none" stroke="#c01f1f" stroke-width="2"/>'
    for x in (180, 350, 520):
        s += f'<path d="M{x} 36q5-5 10 0t10 0" fill="none" stroke="#fff" stroke-width="4"/><path d="M{x} 60q7-8 14 0t14 0 14 0" fill="none" stroke="#a5342b" stroke-width="4"/><path d="M{x} 130q9-10 18 0t18 0 18 0" fill="none" stroke="#4b2b52" stroke-width="7"/>'
    s += '<g font-size="12"><text x="545" y="41">Larva</text><text x="565" y="65">Kurt</text><text x="541" y="152">Kum solucanı</text></g>'
    return s + '</svg>'
def bardak():
    s = '<svg viewBox="0 0 640 176" width="168mm"><path d="M40 14L56 164H164L180 14" fill="#fff" stroke="#3b7ea6" stroke-width="2.5"/><path d="M44 48H176L164 163H56z" fill="#f3ead3"/>'
    for y, n in ((62, 7), (103, 6), (144, 6)):
        for i in range(n): s += f'<circle cx="{62+i*(96/(n-1)):.0f}" cy="{y}" r="6" fill="#d9a35b" stroke="#8a6230"/>'
    s += '<g font-size="12.5"><path d="M176 62H210M172 103H210M168 144H210" stroke="#555"/><text x="214" y="66">Üst katman (1 cm)</text><text x="214" y="107">Orta katman (4 cm)</text><text x="214" y="148">Alt katman (7 cm)</text><path d="M178 34L204 24" stroke="#555"/><text x="208" y="26">Şeffaf bardak, pirinç, nohut</text>'
    for x, l, ad in ((400, 28, "Kısa gaga"), (490, 70, "Orta gaga"), (580, 112, "Uzun gaga")):
        s += f'<path d="M{x-9} 10L{x-5} 160M{x+9} 10L{x+5} 160" stroke="#c98d4b" stroke-width="7"/><path d="M{x-12} 18h24" stroke="#c01f1f" stroke-width="6"/><path d="M{x-14} {160-l}h28" stroke="#2f6fb0" stroke-width="4"/><path d="M{x+18} {160-l}V160m-4 0h8m-8-{l}h8" stroke="#333"/><text x="{x+24}" y="{164-l/2:.0f}">{l//14} cm</text><text x="{x}" y="175" text-anchor="middle" font-weight="700">{ad}</text>'
    return s + '</g></svg>'
E = dict(
 kod="F.8.2.4.1", sinif=8, tur="Deney", baslik="Aynı Çamurda Üç Farklı Sofra", bicim="Deney · Grup (4 kişi)", sure="40 dakika",
 kazanim="Canlıların yaşadıkları çevreye uyumlarını gözlem yaparak açıklar.",
 amac="Kıyı kuşlarının gagalarını gözlemlemek, bir modelle deneyerek çevreye uyumlarını açıklamak.",
 istem={"F.8.2.4.1_E4_G1": "One wide seaside mudflat at low tide, side view. Exactly three wading birds stand in a row on the wet mud, all facing left, well separated, drawn at correct relative size. Left: a small plump ringed plover with a white breast, one black breast band and a very short stubby orange bill, picking at the mud surface. Middle: a medium common redshank, brown, with long bright red legs and a straight medium-length bill about as long as its head, its bill tip just entering the mud. Right: a large Eurasian curlew, streaky brown, with a very long, thin, downward-curved bill about three times as long as its head, its bill pushed deep into the mud. Small worm casts on the mud, shallow water and low reeds in the background." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.4.1_E4_G1", en=92, metin="<p>Kuş halkacısı Defne, bir deltada sular çekilince aynı çamurda üç kuş türünün yan yana beslendiğini görüyor. Kuşlar saatlerce aynı yerde kalıyor ama besin için pek kavga etmiyor.</p><p>Defne üç kuşun gagasını ölçüyor: halkalı cılıbıt 1,5 cm, kızılbacak 4 cm, kervançulluğu 13 cm.</p>"),
  dict(t="gorev", no=1, tur="Ölçekli çiz", k="Çamur kesitinde her okun ucundan aşağıya, kuşun gagasını soldaki ölçeğe göre çiziniz. Sonra gaganın erişebildiği canlıları tabloya yazınız.", ciz=camur(),
       tablo=dict(yuk=8, gen=["34mm", "", "", ""], bas=["", "Halkalı cılıbıt", "Kızılbacak", "Kervançulluğu"], satir=[["<b>Eriştiği canlılar</b>", ("?", "Larva"), ("?", "Larva, kurt"), ("?", "Larva, kurt, kum solucanı")]]),
       cev="Gaga boyları çamur yüzeyinden başlayarak 1,5 cm, 4 cm ve 13 cm çizilir. Kervançulluğunun gagası kıvrık da çizilebilir."),
  dict(t="iki", b=[
   dict(t="guv", m=["Çubukları yüzünüze yaklaştırmayınız, elinizde çubukla dolaşmayınız.", "Yere dökülen pirinç kaydırır; hemen toplayınız.", "Deneyde kullanılan pirinç ve nohudu yemeyiniz."]),
   dict(t="mal", m=["10 cm’den yüksek şeffaf bardak", "2 su bardağı pirinç, 24 nohut", "6 geniş dondurma çubuğu, 3 paket lastiği", "Karton parçası, renkli bant, cetvel, süreölçer"])]),
  dict(t="gorev", no=2, tur="Hipotez kur", k="Gagaların modelini çubuklarla, çamuru pirinçle kuracaksınız. “Gaga uzadıkça …” diye başlayan bir hipotez yazınız.", satir=2,
       cev="Gaga uzadıkça kuş daha derindeki besine ulaşır. (Yanlış tahmin de deneyle sınanacağı için kabul edilir.)"),
 ],[
  dict(t="bas", m=["Her gaga için iki çubuğun arasına, üst uçlarına katlanmış karton koyunuz. Aynı ucu lastikle sarınız; çubuklar maşa gibi açılıp kapanmalı.", "Alt uçtan ölçerek kısa gagada 2 cm’ye, orta gagada 5 cm’ye, uzun gagada 8 cm’ye bant yapıştırınız.", "Bardağı katman katman doldurunuz: 1 cm pirinç, 8 nohut, 2 cm pirinç, 8 nohut, 2 cm pirinç, 8 nohut, 1 cm pirinç.", "Kısa gagayla 30 saniye nohut toplayınız. Bant pirincin altına girmemeli; pirinç karıştırılmamalı.", "Topladığınız nohutları geldikleri katmana göre sayınız.", "Bardağı yeniden aynı biçimde doldurunuz, orta ve uzun gagayla deneyi yineleyiniz."]),
  dict(t="uyaran", metin=f'<div class="cz">{bardak()}</div>'),
  dict(t="gorev", no=3, tur="Değişkenleri belirle", k="İşlem basamaklarına bakarak deneyin değişkenlerini yazınız.",
       tablo=dict(yuk=11, gen=["33%", "33%", "34%"], bas=["Bağımsız değişken", "Bağımlı değişken", "Kontrol edilen iki değişken"], satir=[[("?", "Gaganın uzunluğu"), ("?", "Nohut toplanan katmanlar"), ("?", "Süre, nohut sayısı (ayrıca pirinç, çubuk)")]])),
  dict(t="gorev", no=4, tur="Ölç ve kaydet", k="Her katmandan toplanan nohut sayısını yazınız.",
       tablo=dict(yuk=9, bas=["Model gaga", "Üst katman (1 cm)", "Orta katman (4 cm)", "Alt katman (7 cm)", "Erişilen katman sayısı"], satir=[["Kısa (2 cm)", ("?", "6"), ("?", "0"), ("?", "0"), ("?", "1")], ["Orta (5 cm)", ("?", "4"), ("?", "3"), ("?", "0"), ("?", "2")], ["Uzun (8 cm)", ("?", "3"), ("?", "2"), ("?", "2"), ("?", "3")]])),
  dict(t="gorev", no=5, tur="Sonuca ulaş", k="Üç kuş aynı çamurda neden uzun süre birlikte beslenebiliyor? Deneyinizden sayılar kullanarak açıklayınız.", satir=3,
       cev="Gagalar farklı derinliklere ulaşır. Kısa gaga yalnız üst katmandan 6 nohut topladı, alt katmana yalnız uzun gaga indi. Kuşların besinleri büyük ölçüde ayrılır; her tür gagasının erişebildiği besinle yaşar."),
 ],[
  dict(t="gorev", no=6, tur="Hata kaynağını bul", k="Bir grup, 2 cm’lik kısa gagayla orta katmandan 3 nohut topladığını yazmış. Bu sonucun nedenini tahmin ediniz ve deneyin nasıl düzeltileceğini yazınız.", satir=3,
       cev="Bant pirincin altına sokulmuş, pirinç karıştırıldığı için nohutlar yukarı çıkmış ya da katmanlar yanlış kalınlıkta doldurulmuş olabilir. Bardak yeniden doldurulmalı, çubuk düz daldırılıp düz çekilmelidir."),
  dict(t="gorev", no=7, tur="Veriyi yorumla", k="Bir kıyıda üst çamur yıllar içinde kurumuş, solucanlar derine inmiştir. Aynı kervançulluğu topluluğunda gaga boyları tablodaki gibidir. İki yıl arasındaki farkı, sağ kalma ve üreme sözcükleriyle açıklayınız.",
       tablo=dict(yuk=8, bas=["Topluluktaki kuşlar", "Kısa gagalılar (11–12 cm)", "Uzun gagalılar (13–14 cm)"], satir=[["Kurumadan önce", "%60", "%40"], ["Birçok kuşak sonra", "%35", "%65"]]), satir=4,
       cev="Toplulukta baştan beri kısa ve uzun gagalı kuşlar vardı. Çamur kuruyunca uzun gagalılar derindeki besine daha kolay ulaştı, daha çoğu sağ kaldı ve üredi. Gaga uzunluğu kalıtsal olduğu için yavrularına geçti, uzun gagalıların oranı arttı."),
  dict(t="gorev", no=8, tur="Yanlışı düzelt", k="Bir gezgin, Defne’ye “Kuşlar derine uzanmaya çalıştıkça gagaları uzamış, uzayan gaga yavrulara geçmiş.” diyor. Yanlış iki düşünceyi bulup doğrularını yazınız.",
       tablo=dict(yuk=13, gen=["50%", "50%"], bas=["Yanlış düşünce", "Doğrusu"], satir=[[("?", "Kuş çabaladıkça gagası uzar."), ("?", "Gaga uzunluğu genlerle belirlenir, çabayla uzamaz.")], [("?", "Yaşarken kazanılan özellik yavruya geçer."), ("?", "Yavruya yalnız kalıtsal özellikler geçer; adaptasyon kalıtsaldır.")]])),
  dict(t="rubrik", m=[["Plan", "Hipotez ya da değişken yok", "Değişkenlerin bir kısmı doğru", "Hipotez ve bütün değişkenler doğru"], ["Ölçüm ve kayıt", "Ölçümler eksik", "Üç gaga denenmiş, katmanlar karışmış", "Bütün katmanlar doğru kaydedilmiş"], ["Sonuç", "Deneye dayanmıyor", "Gaga ile besin ilişkisi var, sayı yok", "İlişki deney sayılarıyla açıklanmış"], ["Kalıtsallık", "Değişim çabaya bağlanmış", "Kalıtsal denmiş, açıklanmamış", "Sağ kalma, üreme ve kalıtım birlikte kullanılmış"]]),
 ]],
 ogretmen=[
  ("Hazırlık (10 dk)", ["Dondurma çubukları yaklaşık 11 cm olmalı. Bir gaga yapıp önceden deneyiniz; pirinç içinde açılıp kapanmalı.", "Nohutların kalınlığıyla birlikte katmanlar yüzeyden yaklaşık 1, 4 ve 7 cm derinde olur; ölçüleri değiştirmeyiniz.", "Beş grup için 10 su bardağı pirinç, 120 nohut, 30 çubuk gerekir."]),
  ("Uygulama", ["10 dk: Metin, 1 ve 2. görev.", "18 dk: Gagaların yapımı ve deney (3 ve 4. görev).", "12 dk: 5–8. görev."]),
  ("Beklenen sonuç", "Kırmızı sayılar örnek ölçümdür, gruptan gruba değişir. Değişmeyen sonuç: kısa gaga yalnız üst, orta gaga iki, uzun gaga üç katmana erişir. Uzun gaganın toplamı daha büyük çıkmayabilir; bu da “uzun gaga her yerde üstündür” düşüncesini tartıştırır."),
  ("Malzeme yoksa", "4. görevdeki örnek sayıları tahtaya yazınız; 5–8. görevler bu sayılarla tamamlanır."),
  ("Hata kaynakları", ["Bandın pirincin altına girmesi", "Pirincin karıştırılması", "Katman kalınlıklarının eşit doldurulmaması"]),
  ("Kabul edilen farklı yanıtlar", "5. görevde “besinleri farklı olduğu için yarışmazlar” yanıtı, en az bir deney sayısı varsa yeterlidir."),
  ("Olası yanılgılar ve sorulacak soru", ["“Canlı ihtiyacı olan özelliği kazanır.” Sorunuz: Kısa gagalı bir çulluk uğraşsa gagası uzar mı?", "“En uzun gaga her yerde en iyisidir.” Sorunuz: Besin yalnız yüzeyde olsa hangi kuş daha hızlı toplar?", "“Adaptasyon bir bireyde birkaç günde olur.” Sorunuz: Tablodaki değişim kaç kuşak sürmüş?"]),
  ("Atık ve temizlik", "Pirinç ve nohut elenip bir kavanozda sonraki deneyler için saklanır, yenmez."),
  ("Puanlama", "Dört ölçüt, her biri 1–3 puan. Not = toplam ÷ 12 × 100."),
  ("Destek", "Üç gagayı hazır veriniz. 7. görevde önce “Hangi kuşlar aç kalır?” diye sorunuz."),
  ("Zenginleştirme", "Nohutları yalnız üst katmana koyup üç gagayla yeniden denesinler; hangi çevrede hangi gaganın uygun olduğunu tartışsınlar."),
  ("Dayanak", "Program F.8.2.4.1. Gaga boyları türlerin yaklaşık değerleridir. Çamur kesiti sadeleştirilmiştir; Defne’nin öyküsü ve 7. görevin yüzdeleri kurgudur."),
 ])
