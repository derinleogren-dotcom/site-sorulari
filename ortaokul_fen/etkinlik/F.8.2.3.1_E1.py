D = "ATGCCGTAATTGCACGGATCTAGC"
SERIT = '<svg viewBox="0 0 700 96" width="178mm"><text x="2" y="24" font-size="12.5">Asıl</text><text x="2" y="74" font-size="12.5">Kopya</text>' + "".join(f'<rect x="{46+i*27}" y="4" width="27" height="30" fill="#e6f5ef" stroke="#15936b"/><text x="{59.5+i*27}" y="25" font-size="17" font-weight="700" text-anchor="middle">{c}</text><rect x="{46+i*27}" y="54" width="27" height="34" fill="#fff" stroke="#666"/>' for i, c in enumerate(D)) + '</svg>'
E = dict(
 kod="F.8.2.3.1", sinif=8, tur="Keşif (konudan önce)", baslik="Kulağı Kıvrık Doğan Kedi", bicim="İkili çalışma", sure="10 dakika",
 kazanim="Örneklerden yola çıkarak mutasyonu açıklar.",
 amac="Ailesinden farklı doğan bir canlıyı gözlemek, farkın nereden gelmiş olabileceğini tahmin etmek.",
 sayfalar=[[
  dict(t="uyaran", gorsel="F.8.2.3.1_E1_G1", en=82, metin="<p>Yıl 1961. İskoçya’da bir çoban, komşu çiftliğin ahırında beyaz bir kedi görür. Kedinin adı Susie’dir. Kulakları, öteki kedilerinki gibi dik değildir; öne doğru kıvrıktır. Susie böyle doğmuştur, hasta ya da yaralı değildir.</p><p>Çoban, Susie’nin yavrularını merakla beklemeye başlar.</p>"),
  dict(t="gorev", no=1, tur="Gözlem", k="Susie’yi resimdeki öteki kedilerle karşılaştırınız. Farklı ve ortak birer özellik yazınız.", satir=2,
       cev="Farklı: Susie’nin kulakları öne kıvrık, ötekilerinki dik. Ortak: Hepsinin dört bacağı, bıyığı, uzun kuyruğu var."),
  dict(t="gorev", no=2, tur="Hızlı kopyala", k="15 saniyede şeridi kutulara kopyalayınız. Sonra kâğıtları değiştirip asıldan farklı ya da boş kalan kutuları işaretleyiniz.", ciz=SERIT,
       cev="Sonuç kişiden kişiye değişir; çoğu kopyada birkaç yanlış ya da boş kutu bulunur. Önemli olan, kopyalarken istemeden fark oluşabildiğini görmektir."),
  dict(t="gorev", no=3, tur="Tahmin et", k="Her durumda ne olacağını tahmin edip gerekçenizi yazınız. Son iki sütunu konu bitince dolduracaksınız.",
       tablo=dict(yuk=16, gen=["46mm","30mm","38mm","28mm",""], bas=["Durum", "Tahminim", "Gerekçem", "Konu sonunda: Doğru muydu?", "Düzeltmem"], satir=[
        ["Susie yavruladı. Yavruların kulakları nasıl olur?", ("?","Serbest"), ("?","Serbest"), ("?","Konu bitince"), ("?","Yavruların bir kısmı kıvrık, bir kısmı dik kulaklıdır.")],
        ["Kulağı kavgada yırtılan bir kedi yavruladı. Yavruların kulakları nasıl olur?", ("?",""), ("?",""), ("?",""), ("?","Yavruların kulakları yırtık olmaz; genler değişmemiştir.")],
        ["Kopya şeridindeki harfler DNA’daki bazlar olsaydı bir harfin değişmesi neye yol açardı?", ("?",""), ("?",""), ("?",""), ("?","Bilgi değişebilir; bir özellik farklılaşabilir ya da hiçbir etki görülmez.")]])),
  dict(t="gorev", no=4, tur="Bağ kur", k="Çevrenizde kardeşlerinden belirgin biçimde farklı doğmuş bir bitki ya da hayvan gördünüz mü? Bir örnek yazınız.", satir=2,
       cev="Örnek: Dört yapraklı yonca, iki renkli elma, tüyleri bembeyaz bir serçe. (Nedeni bu aşamada sorulmaz.)"),
 ]],
 ogretmen=[
  ("Dersteki yeri", "Mutasyon konusuna girmeden hemen önce yapılır, puanlanmaz. Kâğıtta “mutasyon” sözcüğü bilerek geçmez; tahminler görülmeden siz de kullanmayınız."),
  ("Uygulama", ["2 dk: Metin ve 1. görev.", "3 dk: 2. görev. Süreyi yüksek sesle başlatıp bitiriniz. Hiç hata çıkmazsa süreyi 10 saniyeye indiriniz.", "4 dk: 3. görev tek başına yazılır, ikilide karşılaştırılır.", "1 dk: 4. görev sözlü de alınabilir."]),
  ("Beklenen açıklama", "DNA’nın yapısında kendiliğinden ya da ışın, kimyasal madde gibi etkenlerle değişiklik olabilir. Susie’nin kıvrık kulağı böyle bir değişikliğin sonucudur. Değişiklik üreme hücresiyle yavruya geçebildiği için yavruların bir kısmı da kıvrık kulaklı doğmuştur. Kavgada yırtılan kulakta gen değişmez, bu yüzden yavruya geçmez."),
  ("Olası yanılgılar ve sorulacak soru", ["“Annede sonradan oluşan her fark yavruya geçer.” Sorunuz: Kulağı yırtılan kedinin yavrusu yırtık kulakla mı doğar?", "“DNA’daki her değişiklik canlıyı hasta eder.” Sorunuz: Şeritte bir harfi değişen kopya hâlâ büyük ölçüde aynı mı?", "“Canlı istediği için değişir.” Sorunuz: Şeridi kopyalarken yanlışları isteyerek mi yaptın?"]),
  ("Geri dönüş", "Üreme hücresi ve vücut hücresindeki mutasyonlar işlendikten sonra 3. görevin son iki sütunu doldurulur. Susie’nin öyküsü mutasyon örneği olarak yeniden okunur."),
  ("Destek", "Yazmakta zorlananlardan gerekçeyi sözlü alınız. Şeridin yalnız ilk 12 harfi kopyalatılabilir."),
  ("Zenginleştirme", "Kopyanın kopyası çıkarılsın: İkinci kişi, birincinin kopyasını kopyalasın. İlk kopyadaki yanlışın ikinciye geçip geçmediğine baksınlar."),
  ("Dayanak", "Program F.8.2.3.1. Susie 1961’de İskoçya’da Coupar Angus yakınlarında bulunmuştur; yavrularından bazıları da kıvrık kulaklıydı ve bu özellik baskın bir genle aktarılır. Aynı gen değişikliği kıkırdak ve kemikte ağrılı hastalığa yol açtığı için bazı ülkelerde bu kedilerin üretimi yasaktır. Harf şeridi kurgudur."),
 ],
 istem={"F.8.2.3.1_E1_G1": "Wide 16:9 scene in a rustic Scottish barn with straw, year 1961. Exactly three adult white and tabby cats sit side by side facing the viewer. The cat in the middle is pure white and both of her ears are small and clearly folded forward and down, lying flat against her round head. The cat on the left (grey tabby) and the cat on the right (orange tabby) both have normal, tall, upright pointed ears. All three have long tails and whiskers. In the background through the open barn door on the right, a shepherd in a flat cap stands on a green hill with a few sheep. Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."},
)
