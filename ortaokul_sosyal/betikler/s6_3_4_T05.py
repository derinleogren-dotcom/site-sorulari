from s6_3_4_ortak import *
G = {}; S = []; T = "T05"

G[f"{T}_01"] = vv("V02", bant={0: "Saltuklular", 1: "Mengücekliler", 2: "?", 3: "Artuklular", 4: "Çaka Beyliği"})
S.append(Q("Haritada Malazgirt Savaşı'ndan sonra Anadolu'da kurulan ilk Türk beyliklerinin yaklaşık yerleri renklerle gösterilmiştir. Sarı renkli beyliğin adı soru işaretiyle boş bırakılmıştır. Bu beylik Sivas, Tokat ve Kayseri çevresinde kurulmuştur.\n\nSoru işaretli yere aşağıdakilerden hangisi yazılmalıdır?",
           ["Danişmentliler", "Karamanoğulları", "Osmanoğulları", "Germiyanoğulları"], "A", "orta", "Tip2a", "görselli + harita", "harita", f"gorseller/{T}_01.svg", "a",
           "Danişmentliler Orta Anadolu'da kurulan ilk beyliklerdendir.", "Sivas, Tokat ve Kayseri çevresinde kurulan ilk Türk beyliği Danişmentlilerdir. Cevap A.",
           {"B": "Karamanoğulları XIII. yüzyılın ikinci yarısında kurulan sonraki dönem beyliklerindendir.", "C": "Osmanoğulları XIII. yüzyılın sonunda kurulmuştur.", "D": "Germiyanoğulları XIII. yüzyılın sonlarında Kütahya'da kurulmuştur."}, cizim=cz("harita", "İlk beylikler (V02)")))

G[f"{T}_02"] = v05_bos("Türk beyliklerinin kurulması", fs=46)
S.append(Q("Şemada Malazgirt Savaşı'nın bazı sonuçları gösterilmiştir: çadır Türkmenlerin Anadolu'ya göçünü, cami Anadolu'nun İslamlaşmasını, kervansaray ticaretin gelişmesini, sağ alttaki kutu ise Türk beyliklerinin kurulmasını göstermektedir.\n\nBu sonuçlardan hangisi siyasi bir gelişmedir?",
           ["Türk beyliklerinin kurulması", "Türkmenlerin Anadolu'ya göçü", "Anadolu'nun İslamlaşması", "Ticaretin gelişmesi"], "A", "orta", "Tip2d", "görselli + sınıflama", "şema", f"gorseller/{T}_02.svg", "b",
           "Devlet ve beylik kurmak siyasi bir gelişmedir.", "Beyliklerin kurulması yönetimle ilgili siyasi bir gelişmedir. Göç toplumsal, İslamlaşma dinî, ticaret ekonomik bir sonuçtur. Cevap A.",
           {"B": "Göç toplumsal bir gelişmedir.", "C": "İslamlaşma dinî ve kültürel bir gelişmedir.", "D": "Ticaret ekonomik bir gelişmedir."}, cizim=cz("neden-sonuç", "Malazgirt'in sonuçları (V05)")))

G[f"{T}_03"] = etiketle(vv("V06", bant={0: ""}), [(250, 630, 190, 50, "Antalya"), (600, 620, 170, 50, "Alanya"), (840, 125, 150, 50, "Sinop")])
S.append(Q("Haritada Türkiye Selçuklularının aldığı üç liman şehri gösterilmiştir.\n\nBu limanların alınış sırası aşağıdakilerin hangisinde doğru verilmiştir?",
           ["Antalya – Sinop – Alanya", "Sinop – Antalya – Alanya", "Alanya – Sinop – Antalya", "Antalya – Alanya – Sinop"], "A", "kolay", "Tip5c", "görselli + kronoloji", "harita", f"gorseller/{T}_03.svg", "a",
           "Olaylar tarihlerine göre sıralanır.", "1207 Antalya, 1214 Sinop, 1221 Alanya. Cevap A.",
           {"B": "Sinop 1214'te, Antalya'dan sonra alınmıştır.", "C": "Sıra tersten verilmiştir.", "D": "Alanya 1221'de, Sinop'tan sonra alınmıştır."}, cizim=cz("harita", "Limanlar (V06)")))

G[f"{T}_04"] = vv("V09", bant={0: "Türkmen göçleri"})
S.append(Q("Haritada XI. yüzyılda Türkmenlerin Horasan'dan Anadolu'ya göç yolları oklarla, Malazgirt kırmızı noktayla gösterilmiştir.\n\nTürkmenlerin Anadolu'ya göç etmesinin nedenlerinden biri aşağıdakilerden hangisidir?",
           ["Malazgirt zaferiyle Anadolu'nun kapılarının açılması ve yeni yurt arayışı", "Haçlıların Türkmenleri Anadolu'ya davet etmesi", "Bizans'ın Türkmenlere toprak satması", "Anadolu'da hiç yerleşik halk bulunmaması"], "A", "orta", "Tip3j", "görselli + neden", "harita", f"gorseller/{T}_04.svg", "a",
           "Malazgirt zaferi Türkmenlere Anadolu'nun yolunu açmıştır.", "Türkmenler otlak ve yeni yurt arıyordu; Malazgirt zaferiyle Anadolu'nun kapıları açılınca Anadolu'ya yöneldiler. Cevap A.",
           {"B": "Haçlılar Türklerin düşmanıydı.", "C": "Bizans Türkmenlerin gelmesini engellemeye çalışmıştır.", "D": "Anadolu'da Bizans yönetiminde yaşayan bir halk vardı."}, cizim=cz("harita", "Türkmen göçü (V09)")))

G[f"{T}_05"] = karsilastir(("Malazgirt Savaşı (1071)", ["Büyük Selçuklu – Bizans", "Komutan: Alparslan", "Bizans ordusu yenildi."]), ("Miryokefalon Savaşı (1176)", ["Türkiye Selçuklu – Bizans", "Komutan: II. Kılıç Arslan", "Anadolu'nun Türk yurdu olduğu kesinleşti."]))
S.append(Q("Görselde iki savaş karşılaştırılmıştır.\n\nBu karşılaştırmaya göre iki savaşın ortak özelliği aşağıdakilerden hangisidir?",
           ["İkisi de Bizans'a karşı kazanılmış ve Anadolu'nun Türkleşmesini güçlendirmiştir.", "İkisi de aynı hükümdar döneminde yapılmıştır.", "İkisi de Haçlılara karşı yapılmıştır.", "İkisinde de Türkler yenilmiştir."], "A", "orta", "Tip3b", "görselli + karşılaştırma", "kart", f"gorseller/{T}_05.svg", "c",
           "Karşılaştırmada ortak özellik, iki tarafta da bulunan bilgidir.", "İki savaşta da karşı taraf Bizans'tır ve ikisinin sonucu da Anadolu'nun Türkleşmesini güçlendirmiştir. Cevap A.",
           {"B": "Komutanlar farklıdır.", "C": "Karşı taraf Bizans'tır.", "D": "İki savaşı da Türkler kazanmıştır."}, cizim=cz("karşılaştırma", "İki savaş", "kod (svg)")))

G[f"{T}_06"] = kartlar([("Ahlat'taki mezarlık", "Bitlis'in Ahlat ilçesindeki Selçuklu Meydan Mezarlığı'nda, çoğu XII-XV. yüzyıllara ait binlerce mezar taşı bulunur. Taşların üzerinde Arap harfleriyle yazılar ve Türk süsleme motifleri vardır.", {})], sutun=1, baslik="Bir kaynak")
S.append(Q("Kartta Doğu Anadolu'daki bir tarihî mezarlık tanıtılmıştır.\n\nBu kaynak aşağıdakilerden hangisini en iyi kanıtlar?",
           ["Türklerin Doğu Anadolu'ya yerleşip uzun süre kalıcı olarak yaşadığını", "Ahlat'ta hiç Türk yaşamadığını", "Türklerin Arap alfabesini hiç kullanmadığını", "Ahlat'ın Haçlıların merkezi olduğunu"], "A", "orta", "Tip3g", "görselli + kaynak", "kart", f"gorseller/{T}_06.svg", "a",
           "Mezar taşları bir yerde yaşayan topluluk hakkında bilgi verir.", "Yüzyıllar boyunca dikilmiş binlerce Türk-İslam mezar taşı, Türklerin bu bölgeye yerleşip kalıcı olarak yaşadığını gösterir. Cevap A.",
           {"B": "Mezar taşları burada Türklerin yaşadığını gösterir.", "C": "Taşlarda Arap harfleri vardır.", "D": "Kartta Haçlılardan söz edilmez."}, cizim=cz("bilgi kartı", "Ahlat", "kod (svg)")))

S.append(Q("Türkiye Selçukluları döneminde ticaretle ilgili şu ifadeler verilmiştir:\n\nI. Ticaret yolları üzerinde kervansaraylar yaptırılmıştır.\nII. Yolda zarara uğrayan tüccarların zararı devlet tarafından karşılanmıştır.\nIII. Ticaret yalnızca Bizans tüccarlarına açık tutulmuştur.\n\nBu ifadelerden hangileri doğrudur?",
           ["Yalnız I", "I ve II", "I ve III", "II ve III"], "B", "orta", "Tip1", "öncüllü + bilgi", "metin", None, "a",
           "Türkiye Selçukluları ticareti korumak için çeşitli önlemler almıştır.", "Yollara kervansaraylar yapılmış (I), zarara uğrayan tüccarların zararı devletçe karşılanmıştır (II). Ticaret farklı ülkelerin tüccarlarına açıktı (III yanlış). Cevap B.",
           {"A": "II de doğrudur.", "C": "III yanlıştır.", "D": "III yanlış, I doğrudur."}))

S.append(Q("Haçlı Seferleri XI. yüzyılın sonunda başlamış ve uzun yıllar sürmüştür.\n\nAşağıdakilerden hangisi Haçlı Seferleri ile ilgili söylenemez?",
           ["Türkler tarafından düzenlenmiştir.", "Amaçlarından biri Kudüs'ü almaktır.", "Haçlı orduları Anadolu'dan geçmiştir.", "Türkiye Selçuklularının başkentini değiştirmesine yol açmıştır."], "A", "orta", "Tip3a", "olumsuz + bilgi", "metin", None, "a",
           "Haçlı Seferleri'ni Avrupalılar düzenlemiştir.", "Haçlı Seferleri Avrupalılar tarafından düzenlenmiştir. Cevap A.",
           {"B": "Haçlıların amacı Kudüs'ü almaktı.", "C": "Haçlılar karadan Anadolu üzerinden ilerlemiştir.", "D": "İznik'in kaybedilmesiyle başkent Konya'ya taşınmıştır."}, kok_tipi="olumsuz"))

G[f"{T}_09"] = balonlar([("Arda", "Malazgirt'ten sonra Anadolu'da İslamiyet hızla yayıldı.", dict(kiz=False, giysi=PAL[3], sac=0))])
S.append(Q("Görselde Arda'nın bir görüşü verilmiştir.\n\nAşağıdakilerden hangisi Arda'nın görüşünü destekleyen bir kanıttır?",
           ["Anadolu şehirlerinde cami ve medreselerin yapılması", "Bizans'ın başkentinin İstanbul olması", "Haçlıların Anadolu'dan geçmesi", "Kösedağ'da Moğolların kazanması"], "A", "orta", "Tip3k", "görselli + kanıt seçme", "konuşma", f"gorseller/{T}_09.svg", "c",
           "Dinî yapılar bir bölgedeki inancın yayıldığını gösterir.", "Cami ve medreseler İslamiyet'in Anadolu'da yayıldığını ve yerleştiğini gösterir. Cevap A.",
           {"B": "Bu bilgi İslamiyet'in yayılmasıyla ilgili değildir.", "C": "Haçlıların geçişi İslamiyet'in yayıldığını göstermez.", "D": "Bu, siyasi bir yenilgidir; görüşü desteklemez."}, cizim=cz("konuşma balonu", "Arda'nın görüşü", "kod (svg)")))

S.append(Q("Anadolu'ya gelen Haçlı orduları, Türkiye Selçukluları ile Danişmentlilerin birlikte hareket etmesiyle ağır yenilgilere uğratılmıştır.\n\nTürkiye Selçukluları ile Danişmentliler Haçlılara karşı birlikte hareket etmeseydi aşağıdakilerden hangisi beklenirdi?",
           ["Haçlılara karşı Anadolu'yu savunmak zorlaşırdı.", "Haçlı Seferleri hiç başlamazdı.", "Malazgirt Savaşı kaybedilirdi.", "Kudüs Türklerin başkenti olurdu."], "A", "orta", "Tip3c", "bağlam + varsayım", "metin", None, "c",
           "Ortak tehlikeye karşı birlik olmak savunmayı güçlendirir.", "Metne göre Haçlılar iki Türk devletinin birlikte hareket etmesiyle yenilmiştir. Bu birlik olmasaydı Anadolu'yu savunmak zorlaşırdı. Cevap A.",
           {"B": "Haçlı Seferleri Avrupa'da alınan kararla başlamıştır.", "C": "Malazgirt 1071'de, Haçlı Seferleri'nden önce yapılmıştır.", "D": "Bu dayanaksız bir yorumdur."}))

S.append(Q("Kösedağ Savaşı'ndan (1243) sonra Türkiye Selçuklu Devleti zayıflamış, Anadolu'da yeni Türk beylikleri güçlenmiştir. Bu beyliklerden biri olan Osmanlı Beyliği zamanla büyük bir devlete dönüşmüştür.\n\nBu gelişmelerle ilgili en uygun yorum aşağıdakilerden hangisidir?",
           ["Merkezî yönetimin zayıflaması yeni Türk siyasi yapılarının ortaya çıkmasına yol açmış, Anadolu'daki Türk varlığı sürmüştür.", "Kösedağ'dan sonra Anadolu'daki Türk varlığı tamamen sona ermiş ve bölge yeniden, eskisi gibi Bizans'ın yönetimine geçmiştir.", "Kösedağ'dan sonra kurulan beyliklerin hepsi Moğollar tarafından kurulmuş ve Moğol kültürünü Anadolu'ya yaymıştır.", "Selçuklu Devleti zayıflayınca Türkmenler Anadolu'yu terk ederek topluca Orta Asya'ya geri dönmüştür."], "A", "zor", "Tip3f", "uzun şıklı + yorum", "metin", None, "c",
           "Devletler zayıflasa da toplumun varlığı farklı siyasi yapılarla sürebilir.", "Selçuklu yönetimi zayıflayınca Türk beylikleri güçlenmiş, Osmanlı gibi yeni devletler ortaya çıkmıştır. Türk varlığı Anadolu'da sürmüştür. Cevap A.",
           {"B": "Türk varlığı Anadolu'da sürmüştür.", "C": "Beylikleri Türkmen beyleri kurmuştur.", "D": "Türkmenler Anadolu'da kalmıştır."}))

S.append(Q("Bir şehri ya da kaleyi ele geçirerek o yeri kendi topraklarına katmaya ne ad verilir?",
           ["Fetih", "Göç", "Antlaşma", "İskân"], "A", "kolay", "Tip4a", "bağlam + kavram", "metin", None, "a",
           "Fetihler Anadolu'nun Türkleşmesinde önemli rol oynamıştır.", "Bir yeri ele geçirip topraklara katmaya fetih denir. Cevap A.",
           {"B": "Göç insanların yaşadığı yeri değiştirmesidir.", "C": "Antlaşma devletler arasında yapılan anlaşmadır.", "D": "İskân, bir topluluğu bir yere yerleştirmektir."}))

G[f"{T}_13"] = sutun_grafik("Ziyaret edilen Selçuklu kervansarayları", ["Sultanhanı", "Ağzıkarahan", "Karatay Han", "Sarıhan"], [16, 10, 8, 6], eksen="Ziyaret sayısı", ymax=18, adim=2, deger_yaz=True)
S.append(Q("Grafikte bir yıl içinde okul gezilerinde ziyaret edilen Selçuklu kervansaraylarının ziyaret sayıları gösterilmiştir.\n\nEn çok ziyaret edilen kervansaray ile en az ziyaret edilen kervansarayın ziyaret sayıları arasındaki fark kaçtır?",
           ["10", "6", "22", "8"], "A", "kolay", "Tip5a", "grafikli + işlem", "grafik", f"gorseller/{T}_13.svg", "a",
           "Fark, büyük değerden küçük değer çıkarılarak bulunur.", "En çok Sultanhanı (16), en az Sarıhan (6); 16 − 6 = 10. Cevap A.",
           {"B": "Sultanhanı ile Ağzıkarahan arasındaki farktır.", "C": "İki değerin toplamıdır.", "D": "Sultanhanı ile Karatay Han arasındaki farktır."}, cizim=cz("sütun grafik", "Kervansaray gezileri", "kod (svg)")))

G[f"{T}_14"] = akis([("1", "Türkmenlerin uç bölgelerine yerleşmesi"), ("2", "Bizans topraklarına akınlar"), ("3", "?"), ("4", "Batı Anadolu'nun Türkleşmesi")], yon='yatay')
S.append(Q("Görseldeki akışta Batı Anadolu'nun Türkleşme süreci gösterilmiştir. Üçüncü kutu boş bırakılmıştır.\n\nBoş kutuya aşağıdakilerden hangisi yazılmalıdır?",
           ["Yeni yerlerin fethedilerek yurt edinilmesi", "Türkmenlerin Horasan'a geri dönmesi", "Haçlıların Anadolu'ya yerleşmesi", "Bizans'ın Konya'yı başkent yapması"], "A", "orta", "Tip3i", "görselli + sıralama", "şema", f"gorseller/{T}_14.svg", "c",
           "Akınlar fetihlerle, fetihler yerleşmeyle sonuçlanmıştır.", "Uçlardaki Türkmenlerin akınları sonucunda yeni yerler fethedilmiş ve yurt edinilmiş, Batı Anadolu Türkleşmiştir. Cevap A.",
           {"B": "Türkmenler Anadolu'da kalmıştır.", "C": "Haçlılar Anadolu'ya yerleşmemiştir.", "D": "Konya Türkiye Selçuklularının başkentidir."}, cizim=cz("akış", "Batı Anadolu", "kod (svg)")))

anahtar_s(S, 3405, {6: "B"})
yaz_set(KAZ, T, BAS + "Test 05", OC, S, G)
