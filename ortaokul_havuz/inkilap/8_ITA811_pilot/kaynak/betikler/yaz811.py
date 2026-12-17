import json, sys
OC = "İTA.8.1.1 Avrupa'daki gelişmelerin etkisiyle Osmanlı Devleti'nin 20. yüzyılın başlarındaki siyasi ve sosyal durumunu kavrar."
S = []
def q(**k):
    k.setdefault("ogrenme_ciktisi", OC); k.setdefault("baglam", False); k.setdefault("uyaranlar", []); k.setdefault("surum", 1)
    k["tur"] = "açık uçlu"; k["no"] = len(S) + 1
    k["puan"] = sum(p["puan"] for p in k["parts"]); k["beklenen"] = " ".join(f"{p['label']}) {p['beklenen']}" for p in k["parts"])
    S.append(k)

q(zorluk="kolay", uyaran="metin", kok_tipi="olumlu",
  kok="1789'da Fransa'da başlayan ihtilal, Avrupa'da krallara karşı halkın haklarını savunan yeni fikirleri yaydı. Bu fikirler kısa sürede Fransa sınırlarını aştı ve farklı milletleri bir arada yöneten imparatorlukları sarstı.\n\nMetne göre aşağıdaki soruları yanıtlayınız.",
  parts=[{"label": "a", "kok": "Fransız İhtilali'nin yaydığı fikirlerden iki tanesini yazınız.", "puan": 10,
          "beklenen": "Milliyetçilik, eşitlik, özgürlük, adalet, insan hakları, demokrasi fikirlerinden herhangi ikisi (her biri 5 puan)."},
         {"label": "b", "kok": "Bu fikirlerden hangisinin Osmanlı Devleti'ni en çok etkilediğini nedeniyle birlikte açıklayınız.", "puan": 15,
          "beklenen": "Milliyetçilik (5 puan). Osmanlı çok uluslu bir devlet olduğu için farklı topluluklar kendi devletlerini kurmak istemiş, isyanlar çıkmış ve devlet dağılma sürecine girmiştir (10 puan). Bu doğrultudaki yanıtlar doğru kabul edilir."}],
  ilke="Fransız İhtilali'nin yaydığı milliyetçilik çok uluslu devletleri parçalamıştır.",
  sonuc="a) Milliyetçilik, eşitlik, özgürlük… b) Milliyetçilik; çok uluslu yapı nedeniyle isyan ve dağılma.")

q(zorluk="orta", uyaran="tablo", kok_tipi="olumlu",
  kok="Sanayi İnkılabı, Avrupa'nın ekonomik yapısını değiştirdiği gibi Osmanlı Devleti'ni de etkiledi.\n\nAşağıdaki tabloda boş bırakılan yerleri doldurunuz.",
  tablo={"baslik": ["Sanayi İnkılabı'nın etkisi", "Avrupa devletlerine", "Osmanlı Devleti'ne"],
         "satirlar": [["Üretimde", "a) ……………………", "b) ……………………"],
                      ["Ticarette", "c) ……………………", "Avrupa malları için açık pazar oldu."]]},
  parts=[{"label": "a", "kok": "Sanayi İnkılabı'nın Avrupa'da üretime etkisini yazınız.", "puan": 8,
          "beklenen": "Fabrikalarda seri, hızlı, ucuz ve bol üretim yapılmaya başlandı; makineler el emeğinin yerini aldı."},
         {"label": "b", "kok": "Sanayi İnkılabı'nın Osmanlı'da üretime etkisini yazınız.", "puan": 8,
          "beklenen": "Ucuz Avrupa malları karşısında el tezgâhları ve yerli üretim geriledi; esnaf zarar gördü."},
         {"label": "c", "kok": "Sanayi İnkılabı'nın Avrupa'da ticarete etkisini yazınız.", "puan": 9,
          "beklenen": "Avrupa devletleri ham madde ve yeni pazar arayışına girdi; sömürgecilik hızlandı."}],
  ilke="Sanayi İnkılabı Avrupa'yı üreten, Osmanlı'yı tüketen konuma getirmiştir.",
  sonuc="a) Seri üretim b) Yerli üretimin gerilemesi c) Ham madde ve pazar arayışı, sömürgecilik.")

q(zorluk="orta", uyaran="metin", kok_tipi="olumlu",
  kok="Osmanlı Devleti 19. yüzyılda şu düzenlemeleri yaptı:\n• 1839 Tanzimat Fermanı: Padişah, herkesin can ve mal güvenliğini sağlayacağına söz verdi; yetkilerini ilk kez sınırlandırdı.\n• 1856 Islahat Fermanı: Gayrimüslimlere yeni haklar tanındı.\n• 1876 Kanun-i Esasi: İlk anayasa ilan edildi, Meclis-i Mebusan açıldı.",
  parts=[{"label": "a", "kok": "Osmanlı Devleti'nin bu düzenlemeleri hangi amaçla yaptığını yazınız.", "puan": 10,
          "beklenen": "Devletin dağılmasını önlemek; azınlıkların isyanlarını engellemek ve Avrupa devletlerinin iç işlere karışmasını önlemek. Bu doğrultudaki yanıtlar doğru kabul edilir."},
         {"label": "b", "kok": "Kanun-i Esasi'nin ilanıyla Osmanlı yönetiminde ortaya çıkan değişikliği açıklayınız.", "puan": 15,
          "beklenen": "Osmanlı'da ilk kez anayasa ve seçilmiş temsilcilerden oluşan bir meclis oldu; meşrutiyete geçildi, halk temsilcileri aracılığıyla yönetime katıldı, padişahın yetkileri sınırlandı."}],
  ilke="Islahatların ortak amacı devleti dağılmaktan kurtarmaktır.",
  sonuc="a) Dağılmayı önlemek b) Meşrutiyete geçiş; halk yönetime katıldı.")

q(zorluk="zor", uyaran="metin", kok_tipi="olumlu",
  kok="1838 Balta Limanı Ticaret Antlaşması ile İngiliz mallarından düşük gümrük vergisi alınmaya başlandı. Kırım Savaşı sırasında ilk dış borcunu alan Osmanlı Devleti, borçlarını ödeyemeyince 1881'de Düyun-ı Umumiye İdaresi kuruldu ve bazı vergi gelirleri alacaklı devletlere bırakıldı.",
  parts=[{"label": "a", "kok": "Metinde Osmanlı Devleti'nin ekonomik bağımsızlığını zedeleyen iki gelişmeyi yazınız.", "puan": 10,
          "beklenen": "Balta Limanı Antlaşması ile düşük gümrük vergisi; dış borçlar ve Düyun-ı Umumiye ile vergi gelirlerinin alacaklılara bırakılması (her biri 5 puan)."},
         {"label": "b", "kok": "Bir devletin ekonomik bağımsızlığını kaybetmesinin siyasi bağımsızlığını nasıl etkileyebileceğini açıklayınız.", "puan": 15,
          "beklenen": "Ekonomisi başka devletlere bağlı olan devlet kendi kararlarını özgürce alamaz; yabancı devletler iç işlere karışır, siyasi bağımsızlık da zayıflar. Tam bağımsızlık ekonomik bağımsızlıkla birlikte sağlanır. Bu doğrultudaki yanıtlar doğru kabul edilir."}],
  ilke="Ekonomik bağımlılık siyasi bağımlılığı da beraberinde getirir.",
  sonuc="a) Balta Limanı, Düyun-ı Umumiye b) Ekonomik bağımlılık siyasi kararları kısıtlar.")

d = {"kademe": "ortaokul", "ders": "T.C. İnkılap Tarihi ve Atatürkçülük", "ders_kod": "inkilap", "sinif": 8, "program": "2018",
     "baslik": "İTA.8.1.1 · Avrupa'daki Gelişmeler ve Osmanlı · Ortak Yazılı Hazırlık", "sinav_profili": "ortak sınav", "sorular": S}
json.dump(d, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
