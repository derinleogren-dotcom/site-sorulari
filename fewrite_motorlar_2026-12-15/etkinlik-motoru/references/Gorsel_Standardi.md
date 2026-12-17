# Ferrum Görsel Standardı

**Durum:** ✅ onaylı (07.12.2026) · sürüm 1.1 · Araçlar: `grafik.py` (grafik, tablo), `model3b.py` (molekül, kristal, orbital)

**Kaynak:** kullanıcı kuralı (06.12.2026): "1. Aşama denemesindeki görselleri iyi incele, kalite hiçbir zaman onun altına düşmesin." ve "hiçbir zaman özgünlüğü atlama."
**Taban:** Orbital 1. Aşama Deneme (18 deneme), Orbital 11. Sınıf Soru Bankası (256 s.) ve Orbital TYT Soru Bankası (312 s.). Tabana kalitede ulaşılır; çizimi, kompozisyonu ve bağlamı kopyalanmaz.

## 1. Kurallar (GS)

| Kod | Kural |
|---|---|
| **GS1 Taban** | Her görsel, §2'deki kendi türünün tabanını karşılar. Karşılamayan görsel basılmaz; yeniden çizilir. Kaynağın kendi zayıf çizimleri (düz pistonlu kap, düz renk balon, Rutherford şeması) taban sayılmaz. |
| **GS2 Özgünlük** | Yayınlardan kopya, iz sürme ve aynı kompozisyon yok. Aynı düzenek gerekiyorsa farklı bakış, farklı kurulum ya da farklı bağlam seçilir. |
| **GS3 Doğruluk** | Güzel ama yanlış görsel basılmaz. Tanecik sayısı mol ile, gaz yüksekliği hacimle, sıvı farkı basınçla orantılı; gaz çıkış borusu sıvıya girmez; ısıtılan düzenek kapalı kalmaz; soğutma suyu alttan girer; suyun O ucu katyona, H ucu anyona döner. |
| **GS4 Yazı** | Resmin içine yazı çizdirilmez. Etiket ve sayı vektör Arial'dır, baskıda en az 6,5 pt; düzeneğin, çizginin üstüne binmez; düzenekte ince oklu çizgiyle, sahnede beyaz kutuyla gösterilir. |
| **GS5 Boy** | Sütunda düzenek ve sahne 70–85 mm, küçük modeller en az 60 mm. Yer yetmezse görsel küçültülmez; soru taşınır. |
| **GS6 Orta boşluk** | Metin ve görsel orta çizgiye yapışmaz (sütun arası 14 mm). |

### Periyodik tablo

Tam görünüm ve kesit, periyodik tablonun gerçek sütun boşlukları korunarak aralıklı karelerle ve ince sınırlarla çizilir. Simge koyu kırmızı renkte hücreye ortalanır. Tam görünüm yedi periyodu gösterir. Kesit 1. periyottan başlar, en az ilk dört periyodu ve d blokunu içerir. Soru daha alt bir periyot gerektiriyorsa çizim o satıra kadar sürer. Grup ve periyot etiketleri soru metni bunlara atıf yaptığında kullanılır. Hücre konumları ve taramalar sorunun verisinden alınır.

## 2. Türlere göre taban

| Tür | Taban | Yasak |
|---|---|---|
| Kap, piston, deney düzeneği | Yarı gerçekçi 3B cam ve metal, yansıma ve gölge, beyaz zemin | Düz çizgiyle dikdörtgen kap |
| Tanecik ve molekül | Gölgeli 3B küre (CPK renk), çubuk, kristal; renk açıklaması; öncesi/sonrası aynı ölçekte | Düz boyalı daire |
| Orbital, atom | Gölgeli 3B lob, kart içinde | Düz oval |
| Bağlam sahnesi | Gerçekçi, tam dolu sahne. Yalnız durumu tanıtan sahnede en çok 2–3 etiket. Veri taşıyan bağlam görseli (BK11) panellidir: önce/sonra, numaralı aşama ya da etiketli düzenek; makro sahne ile mikro modeli (büyüteç dairesi, ok, ortak renk) ve gerekiyorsa sembolik düzeyi (formül, denklem) birleştirir; lejant ve renk skalası taşır. Taban: kullanıcının 13.12.2026 örnekleri (BK13) | Simge, emoji, hazır klip; düz kutu şema; yalnız metni yineleyen resim; tek düz tabloyla geçiştirilen bağlam |
| Grafik | §4 (GR1–GR8) | §4'teki yasaklar |
| Tablo | §5 (TB1–TB7) | §5'teki yasaklar |
| Süreç ve kesit (tesis, hücre, kristalleşme) | Gerçekçi kesit, yuvarlak büyüteçle ayrıntı, soldan sağa akış | Gri kutuda hazır resim, koyu zeminde okunmayan yazı |

## 3. Yöntem
1. **Boş düzeneği ya da sahneyi** görüntü üreticisine (Codex) çizdir: yazı, sayı, ok yok; düzenekte beyaz zemin ve tam karşıdan bakış.
2. **GS3 denetimi:** yanlışsa aynı görseli tek tek hatayı yazarak düzelttir.
3. **Kesin katmanı** vektörle ekle: tanecik, sıvı düzeyi, hacim, etiket, ölçü, grafik ve tablo (`grafik.py`); molekül, kristal, orbital (`model3b.py`).
4. Sayfayı bas, gözle bak: GS1–GS6, grafikte GR, tabloda TB. Biri tutmuyorsa yeniden çiz.

Görüntü üreticisi yoksa kap, düzenek ve sahne geçişli (gradyan) vektörle çizilir. Tabanın altında kalan çizim yeniden çizilir; yine olmazsa PDF onsuz basılır, çizim ayrıca **taslak** diye gösterilir ve kullanıcı onaylarsa eklenir (GS1).

## 4. Grafik kuralları (GR)

| Kod | Kural |
|---|---|
| **GR1 Eksen** | İnce koyu eksen, ucu oklu. Nicelik adı ve birimi yazılır: y adı eksenin üstünde yatay, x adı sağ altta. Yalnız yatay, kolay okunan yazı. |
| **GR2 Izgara** | Çok açık gri; eğriden her zaman soluk. Değer okunmayan (nitel) grafikte ızgara ve sayı yok. |
| **GR3 Eğri** | Renk sırası: kırmızı, mavi, yeşil, turuncu. Renk tek başına ayırt ettirmez; her eğride ayrıca çizgi türü (düz, kesikli) ya da işaret (daire, kare) değişir. Siyah-beyaz fotokopide de ayrılır. |
| **GR4 Ad** | Eğrinin adı kendi renginde, eğrinin yanında. Açıklama kutusu yalnız sütun grafiğinde. Hiçbir yazı çizgiye binmez. |
| **GR5 İzdüşüm** | Sorunun istediği değerler eksene ince kesikli çizgiyle iner. Cevabı doğrudan veren işaret konmaz. |
| **GR6 Doğruluk** | Eğri elle değil denklemle ya da veriyle çizilir (denge sabiti, pH, gaz yasası, dağılım). Sütun ekseni sıfırdan başlar; aralıklar eşittir. Ölçüm dışına uzatma kesiklidir. |
| **GR7 Boy** | Sütunda 75–86 mm; yazı en az 6,5 pt. Seçenek grafiği en az 25 mm, beşi de aynı ölçekte. |
| **GR8 Sütun** | Düz (2B) sütun, açık renk ya da tarama, değeri üstünde. |

**Yasak:** 3B sütun, bulanık (piksel) grafik, koyu sık ızgara, dik ya da çapraz yazı, değer yazılıp ekseni boş bırakılan grafik.

**Türler:** derişim–zaman (denge bölgeleri bantlı), hız–zaman, potansiyel enerji (Eₐ ve ΔH oklu), kinetik enerji dağılımı (E ≥ Eₐ taralı), titrasyon (indikatör bandı), ısınma/soğuma, P–V, V–T, P–T (uzatma kesikli), çözünürlük, iyonlaşma enerjisi, eşik bölgeli düzlem, sütun, seçenek grafikleri.

## 5. Tablo kuralları (TB)

| Kod | Kural |
|---|---|
| **TB1 Görünüm** | Soru içi veri tablosu (soru gövdesi ve bağlam sahnesi) ÖY-T2'ye uyar: ince (≈0,5 pt / 0,2 mm) düz siyah (#000) çerçeve, köşesiz; başlık satırı krem (#FEF4DA) ve normal ağırlıkta, gövde beyaz (`OSYM_Yazim_ve_Dizgi_Kurallari.md`, K2). Köşesi yuvarlak ince kırmızı çerçeve, açık kırmızı başlık, koyu kırmızı kalın başlık yazısı ve bir beyaz bir çok açık gri satır görünümü yalnız öğretmen/cevap (`.cvt`), öğretmen anahtarı ve künye tablolarında kullanılır. Orbital'in sarı-mavi tablosu kullanılmaz. *ÖY-T2'ye bağlandı (14.12.2026).* |
| **TB2 Başlık** | Birim başlıkta; hücrede yalnız değer. Ortak başlık iki katlı birleştirilir. |
| **TB3 Hizalama** | Sayı, sembol ve kısa yazı ortada; açıklama cümlesi solda. Satır adı olan ilk sütun başlık rengindedir. |
| **TB4 Sayı** | Ondalık virgül; aynı sütunda aynı basamak sayısı; alt ve üst simge tam. |
| **TB5 Boy** | Sütun genişliğinde; yazı en az 8,5 pt. 4 sütunu aşan uzun metinli tablo tam sayfa enine yazılır. |
| **TB6 Ad** | Soruda birden çok tablo ya da grafik varsa "Tablo 1", "Grafik 1" diye adlanır. Tek ise ad konmaz; yalnız yazılıda (Sınıf5) MEB biçimi sürer: "Tablo: …". |
| **TB7 İşlev** | Sorunun kullanmadığı satır ve sütun konmaz; çeldirici için gerekli veri kalır. |

**Yasak:** kalın siyah ızgara, boş sütun, hücreye sıkışmış yazı, kelime ortasından bölünen başlık, eksik karakter (□).

**Türler:** veri tablosu, yatay veri şeridi (Zaman / Değer), ✓–✗ tablosu, eşleştirme (I–III / a–c), açıklamalı tablo, görselli tablo, seçenek tablosu (çizgisiz, altı çizili başlık).

## 6. Çizim aracı (`grafik.py`)

Çıktı, testin JSON'unda `gv` içine yazılır; tablo biçimleri `ferrum_dizgi.py` içinde hazırdır.

```python
import sys; sys.path.insert(0, "<skill>/scripts")
import grafik as G
g = G.Grafik((0,400), (0,8), "Sıcaklık (K)", "Hacim (L)", xt=[(v,str(v)) for v in range(0,401,100)], yt=[(v,str(v)) for v in range(0,9,2)])
g.egri([(200,1.64),(300,2.46),(400,3.28)], "mavi", "0,1 mol He", yer=(300,1.4), isaret="kare")   # yer: ad; kes="kesik"; isaret="daire"|"kare"
g.izdusum(300, 2.46)                       # kesikli izdüşüm; g.ok(), g.alan(), g.not_() da var
gorsel = g.svg("Hacim-sıcaklık grafiği")   # _{..} alt, ^{..} üst simge
tablo = G.tablo([[("Deney",1,2),("Derişim (M)",2,1)],["[X]","[Y]"]], [["1","0,1","0,1"]])   # (yazı, sütun, satır) birleştirir; satbas=True: ilk sütun başlık
```

`G.eslestirme`, `G.sik_tablo` ve örnek grafikler (`denge`, `pe`, `maxwell`, `titrasyon`, `sutun`, `vt`, `siklar`) aynı dosyadadır. Örnekler yöntemi gösterir; soruya aynı veri ve bağlamla konmaz (GS2).

## Vektör ders kitabı stili (SİTE SORULARI projesi, Mert onayı 11.12.2026)

- Zemin saf beyaz; sahne gerekiyorsa tek düz zemin şeridi; koyu zemin yok.
- Kontur koyu gri (#333), her yerde aynı ince kalınlık; dolgu düz renk; geçiş, gölge ve parlama yok.
- Palet 6–8 orta doygunlukta renk; gri tonlamalı fotokopide ayrışır.
- Görselde yazı yok; etiketler vektör katman olarak eklenir; etiket için boş bant bırakılır.
- Çocuk karakter normal oranlı; aynı sette aynı karakter aynı kıyafetle.
- Gemini istemlerinin sonuna gemini_kuyruk/_relay/00_STIL_EKI_VEKTOR.txt eklenir.
- Gemini'ye gitmez, motor SVG ile çizer: veri grafikleri [mevcut kural] + (Mert onayı 11.12.2026) ölçünün cevabı
  belirlediği geometri, devre ve ışın şemaları, yazısı esas İngilizce belgeler.
