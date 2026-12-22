SON = " Clean flat vector-style educational illustration, soft natural colors, crisp outlines. No text, no letters, no numbers, no watermark. Do NOT draw any empty box, frame or blank band; the picture fills the whole width."
q = lambda s: ("?", s)
V = q("✓"); B = q("")
o = lambda s: ("o", s)
def kart(n, c, yas, boy, *d): return (f"{n}. genç · {c}", [("Başladığı yaş", str(yas)), ("Bedeninde", f"Bir yılda {boy} cm uzadı. " + d[0]), ("Duygularında", d[1])])
E = dict(
 kod="FB.6.3.8", sinif=6, tur="Yapılandırma (konu sırasında)", baslik="Çizgi Filmin Sesi Değişince", bicim="Grup çalışması (3 kişi)", sure="35 dakika",
 kazanim="Çocukluktan ergenliğe geçişte oluşan bedensel ve ruhsal değişimleri genelleyebilme",
 amac="Ergenliğe geçişteki değişimlerden hangilerinin ortak olduğunu verilerden bulup bir genelleme yazmak.",
 istem={"FB.6.3.8_E2_G1": "Inside a cartoon dubbing studio with sound-absorbing foam walls. Two microphones on stands. At the left microphone a boy about thirteen with headphones holds a script, one hand near his throat, cheeks slightly red, surprised because his voice just cracked. At the right microphone a girl about the same age, slightly taller than the boy, with headphones, looks at him with a kind, reassuring smile and an open palm gesture. Behind a glass window in the background a woman director smiles and gives a calm thumbs-up. On a screen between the microphones, a simple cartoon rabbit character. Exactly two children. Front view, landscape 16:9." + SON},
 sayfalar=[[
  dict(t="uyaran", gorsel="FB.6.3.8_E2_G1", en=74, metin="<p>Sevilen bir çizgi filmin tavşanını dört yıldır aynı çocuk seslendiriyor. Bir gün kayıtta çocuğun sesi çatallanıyor. Yönetmen Deniz Hanım soruyor: “Bu, bütün oyuncularımın başına gelir mi?”</p><p>Aile hekimi ona ergenliğe giren altı gencin adsız kartlarını veriyor. Kartlardaki örüntüyü siz bulacaksınız.</p>"),
  dict(t="kart", k=3, m=[
   kart(1, "Kız", 10, 8, "Koltuk altında kıllanma başladı. Göğüsleri gelişti, âdet görmeye başladı. Sivilceleri çıktı.", "Gün içinde neşesi çabuk değişiyor."),
   kart(2, "Erkek", 12, 7, "Koltuk altında kıllanma başladı. Sesi belirgin kalınlaştı, bıyıkları terledi.", "Küçük şeylere çabuk sinirleniyor, sonra gülüyor."),
   kart(3, "Kız", 12, 6, "Koltuk altında kıllanma başladı. Göğüsleri gelişti, âdet görmeye başladı.", "Bir gün çok istekli, ertesi gün isteksiz."),
   kart(4, "Erkek", 13, 9, "Koltuk altında kıllanma başladı. Sesi belirgin kalınlaştı, bıyıkları terledi. Sivilceleri çıktı.", "Sevinci ve üzüntüsü çabuk değişiyor."),
   kart(5, "Kız", 11, 7, "Koltuk altında kıllanma başladı. Göğüsleri gelişti, âdet görmeye başladı. Sivilceleri çıktı.", "Kolay duygulanıyor, çabuk toparlanıyor."),
   kart(6, "Erkek", 11, 8, "Koltuk altında kıllanma başladı. Sesi belirgin kalınlaştı, bıyıkları terledi.", "Bazen yalnız kalmak, bazen konuşmak istiyor.")]),
  dict(t="gorev", no=1, tur="Kartları oku, işaretle", k="Her değişimin görüldüğü gençleri ✓ ile işaretleyiniz.",
       tablo=dict(yuk=7, gen=["62mm", "", "", "", "", "", ""], bas=["Değişim", "1 (K)", "2 (E)", "3 (K)", "4 (E)", "5 (K)", "6 (E)"], satir=[
        [o("Boyun hızlı uzaması")] + [o("✓")]*6,
        ["Koltuk altında kıllanma"] + [V]*6, ["Duyguların çabuk değişmesi"] + [V]*6,
        ["Göğüslerin gelişmesi, âdet"] + [V, B]*3, ["Sesin belirgin kalınlaşması, bıyık"] + [B, V]*3, ["Sivilce", V, B, B, V, V, B]])),
  dict(t="gorev", no=2, tur="Grupla", k="Tablodaki altı değişimi uygun sütuna yazınız.",
       tablo=dict(yuk=17, gen=["31%", "23%", "23%", "23%"], bas=["Altı gençte de var", "Yalnız kızlarda", "Yalnız erkeklerde", "Kişiden kişiye değişiyor"], satir=[[q("Boyun uzaması, koltuk altında kıllanma, duyguların çabuk değişmesi"), q("Göğüslerin gelişmesi, âdet"), q("Sesin belirgin kalınlaşması, bıyık"), q("Sivilce")]])),
 ],[
  dict(t="gorev", no=3, tur="Yaş çizelgesini doldur", k="Her genç için, ergenliğin başladığı yaşın kutusuna bir çarpı koyunuz. Çizelgede gördüğünüzü bir cümleyle yazınız.",
       ciz='<svg viewBox="0 0 600 92" width="150mm"><path d="M40 62H570" stroke="#333" stroke-width="2"/>' + "".join(f'<path d="M{60+i*98} 56v12" stroke="#333" stroke-width="2"/><rect x="{38+i*98}" y="8" width="44" height="42" fill="#fff" stroke="#bbb" stroke-dasharray="4 3"/><text x="{60+i*98}" y="86" font-size="14" text-anchor="middle">{9+i} yaş</text>' for i in range(6)) + '</svg>', satir=2,
       cev="10 yaşta 1, 11 yaşta 2, 12 yaşta 2, 13 yaşta 1 çarpı. Ergenlik herkeste aynı yaşta başlamaz; bu altı kartta 10–13 yaş arasında başlamıştır."),
  dict(t="gorev", no=4, tur="Genellemeni yaz", k="Deniz Hanım için ergenliği anlatan bir genelleme yazınız. Cümlelerinizde “herkeste”, “yalnız” ve “kişiden kişiye” sözleri geçsin.", satir=5,
       cev="Ergenlikte herkeste hızlı büyüme, kıllanma ve duygularda çabuk değişme görülür. Bazı değişimler yalnız kızlarda (göğüslerin gelişmesi, âdet), bazıları yalnız erkeklerde (sesin belirgin kalınlaşması, bıyık) olur. Başlama yaşı ve sivilce kişiden kişiye değişir."),
  dict(t="gorev", no=5, tur="Genellemeni sına", k="Hekim iki yeni kart daha açacak. Kartları görmeden “beklenir”, “beklenmez” ya da “bilinemez” yazınız.",
       tablo=dict(yuk=9.5, gen=["40mm", "", "", "", ""], bas=["Yeni genç", "Boyu hızlı uzar", "Âdet görür", "Sesi belirgin kalınlaşır", "Sivilcesi çıkar"], satir=[
        ["<b>7.</b> Kız, 11 yaşında", q("Beklenir"), q("Beklenir"), q("Beklenmez"), q("Bilinemez")],
        ["<b>8.</b> Erkek, 13 yaşında", q("Beklenir"), q("Beklenmez"), q("Beklenir"), q("Bilinemez")]])),
  dict(t="gorev", no=6, tur="Planı düzelt", k="Yönetmen yardımcısı şu planı yazdı: “13 yaşına gelen bütün oyuncuların sesi kalınlaşır. Doğum gününde hepsinin rolünü değiştirelim.” Plandaki iki yanlışı bulup düzeltiniz.", satir=4,
       cev="Sesin belirgin kalınlaşması erkeklerde beklenir, bütün oyuncularda değil. Değişimin yaşı kişiden kişiye değişir; 13. doğum gününde başlaması gerekmez. Karar, sesin değişip değişmediğine bakılarak verilmelidir."),
  dict(t="gorev", no=7, tur="Saygılı davran", k="Görseldeki kızın davranışını inceleyiniz. Sesi çatallanan arkadaşına söyleyebileceği nazik ve bilimsel iki cümle yazınız.", satir=4,
       cev="Örnek: “Sesinin çatallanması olağan, ergenlikte ses telleri uzayıp kalınlaşıyor. Biraz su iç, hazır olunca devam ederiz.”"),
 ]],
 ogretmen=[
  ("Süreç bileşenleri", "a) bilgi toplama (1), b) ortak olanları belirleme (2), c) ortak olmayanları belirleme (2, 3), ç) örüntüden genelleme yapma (4–6)."),
  ("Uygulama", ["15 dk: 1 ve 2. görev. Her üye iki kartı okur.", "12 dk: 3–5. görev. 4. görevde önce herkes kendi cümlesini yazar, sonra grup uzlaşır.", "8 dk: 6 ve 7. görev bireysel."]),
  ("Mahremiyet", "Öğrenciden kendisi ya da arkadaşı hakkında bilgi istemeyiniz, örnekler yalnız kartlardan verilir. Kartların neden adsız olduğunu sorunuz: Beden bilgisi kişiye özeldir."),
  ("Dikkat", "Genelleme öğrenciye baştan verilmez. Altı kart, bir genelleme için azdır; hekimlerin çok sayıda gençle aynı sonuca ulaştığını belirtiniz."),
  ("Kabul edilen farklı yanıtlar", ["5. görev: “Âdet görür” için 7. gençte “Beklenir ama zamanı bilinemez.” de doğrudur.", "Kızların sesi de biraz değişir; bu yüzden tabloda “belirgin kalınlaşma” yazılmıştır."]),
  ("Olası yanılgılar ve sorulacak soru", ["“Ergenliğe geç giren hastadır.” Sorunuz: Kartlarda en erken ve en geç başlayan yaş arasında kaç yıl var?", "“Sivilcesi çıkmayan ergenliğe girmemiştir.” Sorunuz: 2, 3 ve 6. gençte hangi değişimler var?", "“Duygu değişimi yalnız kızlarda olur.” Sorunuz: Üçüncü satırda kaç ✓ var?"]),
  ("İsteğe bağlı puanlama", "Örüntüyü bulma, genellemeyi yazma ve sınama için 1–3 puan; toplam 9 puan."),
  ("Destek", "1. görevde her değişimin sözcüğünü kartlarda aynı renkle çizdiriniz."),
  ("Zenginleştirme", "Stüdyonun soyunma odasına asılacak “Ergenlikte bakım ve temizlik” kartı için dört öneri yazsınlar: duş, temiz giysi, yüz temizliği, düzenli uyku."),
  ("Dayanak", "Program FB.6.3.8. Stüdyo ve kartlar kurgudur; yaşlar ve yıllık uzama değerleri ergenlik için olağan aralıktan seçilmiştir."),
 ])
