import json,sys
T=lambda rows,head,cls="ft": f'<table class="{cls}"><thead><tr>'+"".join(f"<th>{h}</th>" for h in head)+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f'<td class="sol">{c}</td>' if i==1 or len(r)==2 else f"<td>{c}</td>" for i,c in enumerate(r))+"</tr>" for r in rows)+"</tbody></table>"
esl=T([["1","Fransız İhtilali",""],["2","Sanayi İnkılabı",""],["3","Tanzimat Fermanı",""],["4","Düyun-ı Umumiye",""]],["No","Gelişme","Harf"])
acik='<div class="yng"><b>Açıklamalar</b><ol type="a"><li>Osmanlı\'nın vergi gelirlerinin bir kısmını alacaklı devletler adına toplayan kurum</li><li>Milliyetçilik fikrini yayarak çok uluslu devletleri sarsan gelişme</li><li>Padişahın yetkilerini ilk kez sınırlandırdığı belge</li><li>Fabrikalarda seri üretimi başlatıp ham madde ve pazar arayışını doğuran gelişme</li><li>Osmanlı\'nın ilk anayasası</li></ol></div>'
zincir=T([["Sanayi İnkılabı başladı.","Avrupa ham madde ve pazar aradı.","",""]],["1. Neden","2. Sonuç","3. Osmanlı ekonomisine etkisi","4. Osmanlı esnafına etkisi"],"ft cvt").replace("<td></td>",'<td style="height:24mm"></td>')
dy=T([["Osmanlı'da ilk isyan eden millet Sırplardır.","",""],["Sanayi İnkılabı Osmanlı'yı fabrika ürünü satan bir ülke yaptı.","",""],["Kanun-i Esasi ile Meclis-i Mebusan açıldı.","",""],["Islahat Fermanı ile azınlık isyanları tamamen sona erdi.","",""],["Avrupa devletleri azınlıkları bahane ederek Osmanlı'nın iç işlerine karıştı.","",""]],["İfade","D","Y"])
d={"tur":"ESınıf3","no":1,"baslik":"Avrupa'dan Esen Rüzgâr","kod":"İTA.8.1.1 · aktarım (🟡)","ilk_sayfa":1,
 "kunye":{"Amaç":"Avrupa'daki gelişmelerin Osmanlı Devleti'ne siyasi, ekonomik ve sosyal etkilerini ilişkilendirme","Süre":"25 dk","Çalışma":"👤 Bireysel → 👥 ikili kontrol"},
 "sayfalar":[{"tek":[
  '<div class="yng"><b>Yönerge</b><ol><li>Görevleri sırayla tek başınıza yapınız.</li><li>Bitirince sıra arkadaşınızla cevaplarınızı karşılaştırınız.</li><li>Farklı cevap verdiğiniz maddeyi birlikte gerekçelendiriniz.</li></ol></div>',
  1, acik, esl, 2, zincir, 3, dy, 4]}],
 "sorular":[{"no":1,"kok":"<b>Eşleştirme.</b> Tablodaki gelişmeleri aşağıdaki açıklamalarla eşleştirip harfini yazınız. Bir açıklama boşta kalacaktır."},
            {"no":2,"kok":"<b>Neden–sonuç zinciri.</b> Boş kutuları doldurarak zinciri tamamlayınız."},
            {"no":3,"kok":"<b>Doğru mu, yanlış mı?</b> İfadeler doğruysa D, yanlışsa Y sütununu işaretleyiniz."},
            {"no":4,"kok":"Osmanlı Devleti'nin ekonomik olarak dışa bağımlı hâle gelmesi, devletin kendi kararlarını alabilmesini nasıl etkilemiş olabilir? İki üç cümleyle yazınız.","bosluk":22}],
 "ogretmen":[["<h2>Öğretmen Sürümü</h2>",
  "<div><h3>Kazanım</h3><p>İTA.8.1.1 · ESınıf3 Pekiştirme · ETip3 Eşleştirme, ETip11 Akış, ETip2 D/Y. Konu işlendikten sonra uygulanır.</p></div>",
  "<div><h3>Cevaplar</h3><ul><li><b>1.</b> 1-b, 2-d, 3-c, 4-a. Boşta kalan: e (Kanun-i Esasi).</li><li><b>2.</b> 3: Osmanlı Avrupa'ya ham madde satan, ondan hazır ürün alan açık pazar hâline geldi. 4: Ucuz Avrupa malları karşısında el sanatları ve yerli üretim geriledi, esnaf işsiz kaldı.</li><li><b>3.</b> D, Y, D, Y, D.</li><li><b>4.</b> Ekonomisi başkalarına bağlı devlet kararlarını özgürce alamaz; borç veren devletler iç işlere karışır, siyasi bağımsızlık zayıflar. Bu doğrultudaki yanıtlar kabul edilir.</li></ul></div>",
  '<div><h3>Olası Yanılgılar</h3><table class="ft"><thead><tr><th>Yanılgı</th><th>Çürüten bilgi</th></tr></thead><tbody><tr><td class="sol">Milliyetçilik Sanayi İnkılabı ile yayıldı.</td><td class="sol">Milliyetçiliği yayan Fransız İhtilali\'dir; Sanayi İnkılabı ekonomik sonuçlar doğurdu.</td></tr><tr><td class="sol">Islahatlar isyanları durdurdu.</td><td class="sol">İsyanlar ve toprak kayıpları 20. yüzyılda da sürdü.</td></tr><tr><td class="sol">Tanzimat ilk anayasadır.</td><td class="sol">Tanzimat bir fermandır; ilk anayasa 1876 Kanun-i Esasi\'dir.</td></tr></tbody></table></div>',
  "<p><b>Bağlam:</b> banka dışı. Bütün tarih ve olaylar ders programı kapsamındadır.</p>"]]}
json.dump(d,open(sys.argv[1],"w",encoding="utf-8"),ensure_ascii=False,indent=1)
