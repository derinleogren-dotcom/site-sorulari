# İnkılap 8 soru havuzu · Durum (11.12.2026, 17:00 TSİ civarı)

Kapsam: 1. dönem, İTA.8.1.1 – İTA.8.3.5 (17 kazanım). **Mert kararı (11.12, 17:00): kazanım başına 50 site testi sorusu + 15 OYSS** (100+30 iptal).
Kazanım listesi: `00_KAZANIM_LISTESI_VE_HAVUZ_ONERISI.md`.

## Yazılanlar (yalnız İTA.8.1.1)

| Set | Soru | Yer | Kör çözüm |
|---|---|---|---|
| Test 01 (pilot) | 12 | `8_ITA811_pilot/` | 12/12. Çeşitlilik kuralına göre K1 (4) ve K2 (4) fazla; 2-3 soru dönüştürülecek |
| OYSS 01 (pilot) | 4 | `8_ITA811_pilot/OYSS` | 4/4 uygun |
| Test 02 | 13 | `ITA811_havuz/setler/T02` | 11/13. Değişen 2 soru yeniden çözülecek (2 ve 4) |
| Test 03 | 13 | `ITA811_havuz/setler/T03` | 13/13 |
| Test 04 | 13 | `ITA811_havuz/setler/T04` | 11/13. Değişen 2 soru yeniden çözülecek (2 ve 5) |
| Test 05 | 13 | `ITA811_havuz/setler/T05` | 10/13. Değişen 3 soru yeniden çözülecek (4, 8, 9) |
| Test 06 | 13 | `ITA811_havuz/setler/T06` | Henüz çözülmedi |
| Test 07 | 13 | `ITA811_havuz/setler/T07` | Henüz çözülmedi |

İTA.8.1.1 toplamı: 90 test sorusu ve 4 OYSS maddesi.

**Ana 50 seçildi.** Her soruda `havuz_durum` alanı var: `ana` ya da `yedek`. Yedek sorular silinmedi. Liste: `ITA811_havuz/ana_50.json`.

Ana 50'nin dengesi:
- **Zorluk:** 17 kolay, 17 orta, 16 zor.
- **Görsel:** 38/50 (%76).
- **Soru mantığı:** 17 farklı mantık, hiçbiri 5'ten fazla değil (%10).
- **Kör çözüm:** 42'si güncel sürümüyle doğrulandı. 8'i yeniden çözülecek, bunların 2'si Gemini görselini bekliyor.

Her test setinin dengesi:
- **Görsel:** 13 sorunun 8 ya da 9'u görselli (%62–69). Ders kararı: İnkılap %55–65.
- **Zorluk:** 4 kolay, 5 orta, 4 zor.
- **Cevap harfleri:** dengeli.
- **Soru mantığı:** 10–12 farklı mantık; hiçbiri %20'yi geçmiyor. Her soruda `mantik` alanı var (K1–K13, Tip3c, Tip3d, Tip3k, H1). Denetim: `betikler/cesit.py`.

## Kalanlar (yarın)

1. Test 06 ve 07 kör çözümü, ayrıca T02, T04 ve T05'te değişen soruların yeniden çözümü. Paketler hazır: `/home/claude/fw/denetim/kademe/*_paket.md`.
2. İTA.8.1.1 test kısmı tamam (ana 50). Test 08 yazılmayacak.
3. Pilot Test 01'in çeşitlilik düzeltmesi.
4. İTA.8.1.1 OYSS: 11 madde daha yazılacak (toplam 15).
5. İTA.8.1.2 – İTA.8.3.5: 16 kazanım × (50 test + 15 OYSS). Set başına 13 soru × 4 set ≈ 50.

## Bekleyen Gemini görselleri

Kuyruk: `gemini_kuyruk/inkilap/`. Stil eki: `_relay/00_STIL_EKI_VEKTOR.txt`.

| Dosya | Soru |
|---|---|
| ITA811_T02_10.png | Matbaa ve kahvehane |
| ITA811_T03_10.png | Sanayi şehri |
| ITA811_T04_08.png | Bastil baskını |
| ITA811_T05_10.png | Selanik çarşısı |
| ITA811_T06_09.png | İdadi sınıfı |
| ITA811_T07_13.png | İzmir limanı |

Görseller gelince her biri ilgili setin `gorseller/<no>.svg` dosyasına yerleştirilecek, ardından soru kör çözülecek.

## Araçlar

- **Set betikleri:** `ITA811_havuz/betikler/ita811_t0N.py`. Çalışma kopyası `/home/claude/fw/setler/`.
- **Vektör görsel kiti:** `gkit.py`. Akış, zaman şeridi, kavram haritası, öğrenci kartları, küme şeması, daire grafik, numaralı not, olay kartları, D/Y ağacı ve eşleştirme şemalarını üretir.
- **Yardımcılar:** `hv.py` (soru ve set yazımı, `tasi` ile cevap harfi dengesi).
- **Baskı:** `sayfa_duzeni/kod/a_duzeni.py` (A düzeni, İnkılap rengi).
- **Not:** Container dosyaları geçicidir. Asıl kopyalar `/mnt/project-files/ortaokul_havuz/inkilap/` altında tutuluyor.

## 11.12.2026 · Görsel üretimi (1. dönem, 17 kazanım)
- 322 görsel: `gorseller/inkilap/8/<kazanım>/` (PNG 2400 px + SVG), her kazanımda GORSEL_PLANI.md ve sahneler.py.
- Ortak araçlar: `gorseller/inkilap/8/ink_ortak.py`, plan üretici `plan_uret.py`, harita modülü `vektor_cizim/vektorkit/harita.py`.
- Her kazanımda 5–7 konuya özel sahne/harita/grafik var, kalan 10–13 görsel boş etiketli şema (zaman şeridi, kart, ağaç, tablo, Venn, balon, belge).
- Yaklaşık çizimler: Sevr bölgeleri ve Sakarya ırmağı ölçekli değil.
- Bekleyen: Gemini dönem parçaları (EKSIK_PARCALAR.md, inkilap satırları). Gelince dönem figürleri gerektiren sahneler yenilenecek.
- Koordinatör notu (11.12 akşam): proje alanı 10 GB sınırına yakın. Yeni SVG'lerde kütüphane parçası gömülmeyecek, göreli href ile bağlanacak. Mevcut dosyalar silinmeyecek.

## 11.12.2026 21:30 · Yeni hedef (Mert): İnkılap toplam 3.000 soru
- 17 kazanım → kazanım başına ~135 test + ~41 OYSS. Görsel kazanım başına ~35 (bir görsel en çok 2-3 soruda).
- İTA.8.1.1: test 90 (ana 50 + yedek 40) → 45 daha; OYSS 15 → 26 daha.
- Soru yazımı başladı; sıra: 8.1.2 → 8.1.3 → ...

## 11.12.2026 gece · 1. ünite (bu dal yalnız İTA.8.1.x)
- İTA.8.1.2: T01–T07 hazır (98 test). Hepsi kör çözüm 14/14, KB1–KB8 ✓. Klasör: ITA812_havuz/ITA812/. Betikler: ITA811_havuz/betikler/setler/ita812_t0*.py
- İTA.8.1.2 OYSS 15 madde hazır (8_ITA812_Yazili), kör çözüm 15/15 uygun. Sıradaki: T06+.
- Not: ITA812_V12 kereste sahnesindeki adam günümüz kıyafetli; EKSIK_PARCALAR.md'ye tuccar_fesli_yan_gosteren eklendi.
- İTA.8.1.3: T01–T04 hazır (56 test, kör 14/14, KB1–KB8 ✓). Klasör: ITA813_havuz/ITA813/. Not: ITA813_V06 (1908 kutlaması) sahnesinde kalpaklı Millî Mücadele askeri ve günümüz kıyafetli kişiler var; dönem parçaları gelince yenilenmeli.
- Karar (koordinatör, Mert'e kart açık): İTA.8.1.2 112 testte kalacak, fark 8.1.4'e. Dar kazanımlarda toplam ünite içinde dengelenecek.
- Not: vektorkit SEHIR['Şam'] halkası kıyıya (Beyrut-Sayda arası) düşüyor; doğru konum ≈ (36.29, 33.51). ITA813_V03 haritasında küçük kayma.
- İTA.8.1.3 T05 hazır (kör çözüm 14/14) → İTA.8.1.3: T01–T05 (70 test).
- İTA.8.1.3 T06 hazır (kör çözüm 14/14) → İTA.8.1.3: T01–T06 (84 test). Not: V06 kutlama sahnesinde de çağdışı giysiler (kot, ekose) ve kalpaklı asker var; Gemini parçası gelince yenilenmeli.
- Ünite 1 denge planı: 8.1.1 135 · 8.1.2 112 · 8.1.3 112 · 8.1.4 182 (toplam 541).
- İTA.8.1.3 T07 hazır (kör çözüm 14/14) → T01–T07 (98 test). Not: V01 gizli toplantı figürleri de modern giysili.
- İTA.8.1.3 T08 hazır (kör çözüm 14/14) → İTA.8.1.3 TAMAM: T01–T08 (112 test). Sıradaki: İTA.8.1.4 (hedef 182 test, 13 set).
- İTA.8.1.4 T01 hazır (kör çözüm 14/14) → ITA814_havuz/ITA814/T01 (14 test). Not: 1916 generallik tarihi (1 Nisan 1916) Muş-Bitlis'ten (Ağustos 1916) öncedir; sorularda generalliği Muş-Bitlis'e bağlama.
- İTA.8.1.4 T02 hazır (kör çözüm 14/14) → T01–T02 (28 test). Not: ITA814_V10 sahnesindeki top eski tip (tunç, ağızdan dolma); V11 balon yazıları küçük kalıyor, gkit kartlar kullan.
- İTA.8.1.4 T03 hazır (kör çözüm 14/14) → T01–T03 (42 test).
- İTA.8.1.4 T04 hazır (kör çözüm 14/14) → T01–T04 (56 test).
- İTA.8.1.4 T05 hazır (kör çözüm 14/14) → T01–T05 (70 test).
- İTA.8.1.4 T06 hazır (kör çözüm 14/14) → T01–T06 (84 test).
- İTA.8.1.4 T07 hazır (14 test, kör 14/14, KB1–KB8 ✓). İTA.8.1.4: T01–T07 (98 test).
- İTA.8.1.4 T08 hazır (14 test, kör 14/14, KB1–KB8 ✓). İTA.8.1.4: T01–T08 (112 test). Not: Hasbıhal 1914'te Sofya'da yazıldı, 1918'de yayımlandı.
- İTA.8.1.4 T09 hazır (14 test, kör 14/14, KB1–KB8 ✓). İTA.8.1.4: T01–T09 (126 test).
- İTA.8.1.4 T10 hazır (14 test, kör 14/14, KB1–KB8 ✓). İTA.8.1.4: T01–T10 (140 test). Not: V06 sahnesinde telgraf masası ölçeği tuhaf.
- İTA.8.1.4 T11 hazır (14 test, kör 14/14, KB1–KB8 ✓). İTA.8.1.4: T01–T11 (154 test).
- İTA.8.1.4 T12 hazır (14 test, kör 14/14, KB1–KB8 ✓). İTA.8.1.4: T01–T12 (168 test).
- İTA.8.1.4 T13 hazır (14 test, kör 14/14, KB1–KB8 ✓). İTA.8.1.4 TAMAM: T01–T13 (182 test).
- İTA.8.1.2 T08 hazır (14 test, kör 14/14, KB1–KB8 ✓). İTA.8.1.2 TAMAM: T01–T08 (112 test).
- İTA.8.1.1 T08 hazır (15 test, kör 15/15, KB1–KB8 ✓). İTA.8.1.1: 105 test (hedef 135). Not: 1914'te Rusya'nın başkenti St. Petersburg.
- İTA.8.1.1 T09 hazır (15 test, kör 15/15, KB1–KB8 ✓). İTA.8.1.1: 120 test (hedef 135).
- İTA.8.1.1 T10 hazır (15 test, kör 15/15, KB1–KB8 ✓). İTA.8.1.1 TAMAM: T02–T10 (135 test). Ünite 1 test hedefi (541) tamamlandı; sırada OYSS havuzları.
- İTA.8.1.1 OYSS B seti hazır (8_ITA811_Yazili_B, 13 madde, görselli %69, kör çözüm 13/13 uygun, KB1–KB8 ✓). İTA.8.1.1 OYSS: 28 (hedef 41).
- İTA.8.1.1 OYSS C seti hazır (8_ITA811_Yazili_C, 13 madde, görselli %69, kör çözüm 13/13 uygun, KB1–KB8 ✓). İTA.8.1.1 OYSS TAMAM: 41 madde (15 + B 13 + C 13).
- İTA.8.1.2 OYSS B seti hazır (8_ITA812_Yazili_B, 13 madde, görselli %69, kör çözüm 13/13 uygun, KB1–KB8 ✓). Not: 4b, 8a ve 9a aynı okulu (Manastır Askerî İdadisi) soruyor; aynı sınavda birlikte seçilmemeli. İTA.8.1.2 OYSS: 28 (hedef 41).
- İTA.8.1.2 OYSS C seti hazır (8_ITA812_Yazili_C, 13 madde, görselli %69, kör çözüm 13/13 uygun, KB1–KB8 ✓). İTA.8.1.2 OYSS TAMAM: 41 madde.
- İTA.8.1.3 OYSS A seti hazır (8_ITA813_Yazili, 14 madde, görselli %64, kör çözüm 14/14 uygun, KB1–KB8 ✓). Puanlama notu: 2b'de 'Osmanlı Hürriyet Cemiyeti' yanıtı da kabul edilmeli. İTA.8.1.3 OYSS: 14 (hedef 41).
- İTA.8.1.3 OYSS B seti hazır (8_ITA813_Yazili_B, 14 madde, görselli %64, kör çözüm 14/14 uygun, KB1–KB8 ✓). Seçim notu: 1 ile 13 (Rousseau) ve 2c ile 3c (Balkan Savaşları) aynı sınavda birlikte seçilmemeli. İTA.8.1.3 OYSS: 28 (hedef 41).
- İTA.8.1.3 OYSS C seti hazır (8_ITA813_Yazili_C, 13 madde, görselli %69, kör çözüm 13/13 uygun, KB1–KB8 ✓). Seçim notu: 8b ile 12 (ordu-siyaset) aynı sınavda birlikte seçilmemeli. İTA.8.1.3 OYSS TAMAM: 41 madde.

## Ünite 3 (İTA.8.3.x) · Mert: "İnkılabı 3000" (kazanım başına 135 test + 41 OYSS)
- İTA.8.3.1 TAMAM: T01–T09 (135 test) + O01–O05 (41 OYSS). Örnek: ITA831_havuz/ornek/ITA831_Test04_*.pdf (11.12 yenilendi).
- İTA.8.3.2 TAMAM: 135 test + 41 OYSS, kör çözüm yapıldı.
- İTA.8.3.3 TAMAM: 135 test + 41 OYSS, kör çözüm yapıldı.
- İTA.8.3.4 TAMAM: 135 test (kör 134/135; T01_01 gerekçe anahtarla aynı) + 41 OYSS; düzeltmeler denetim/KOR_COZUM_GUNLUGU.md. Örnek: ITA834_Test05_*.pdf.
- İTA.8.3.5 TAMAM: 135 test (kör 135/135) + 41 OYSS (25 görselli); düzeltmeler denetim/KOR_COZUM_GUNLUGU.md. Örnek: ITA835_Test04_*.pdf. Not: meclis/Mudanya sahnelerindeki figürler günümüz kıyafetli, dönem sahnesi gelince yenilenmeli.
- Ünite 3 toplam: 675 test + 205 OYSS. Açı takibi: her havuzda KONU_TAKIP.md.
- İTA.8.1.4 OYSS A seti hazır (8_ITA814_Yazili, 14 madde, görselli %71, kör çözüm 14/14 uygun, KB1–KB8 ✓). Puanlama notu: 5a'da 16 Mayıs (İstanbul'dan ayrılış) da kabul edilebilir; 8b'de 24. madde (altı vilayet) örneği de kabul edilmeli. Seçim notu: 2 ile 9/13 (cepheler), 4 ile 14 (Conkbayırı) aynı sınavda birlikte seçilmemeli. İTA.8.1.4 OYSS: 14 (hedef 41).
- İTA.8.1.4 OYSS B seti hazır (8_ITA814_Yazili_B, 14 madde, görselli %71, kör çözüm 14/14 uygun, KB1–KB8 ✓). Seçim notu: 7 ile 2/5/10 (görevler), 1 ile 4 (unvan yılları), 12 ile 14 (planlılık) aynı sınavda birlikte seçilmemeli. İTA.8.1.4 OYSS: 28 (hedef 41).
- İTA.8.1.4 OYSS C seti hazır (8_ITA814_Yazili_C, 13 madde, görselli %69, kör çözüm 13/13 uygun, KB1–KB8 ✓). Puanlama notu: 1b'de 'Trablusgarp'ta İtalyanlara' düzeltmesi de kabul edilmeli; 10c'de fedakârlık da kabul edilebilir. Seçim notu: 6 ile 11 (25 Nisan), 2 ile 7 (Başkomutanlık) aynı sınavda birlikte seçilmemeli. İTA.8.1.4 OYSS TAMAM: 41 madde. Ünite 1 OYSS havuzu tamam: 164 madde (4 × 41).
