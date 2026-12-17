---
name: hat-motoru
description: MEB dışındaki ürün hatlarını (Kimya Olimpiyatı, IB Kimya, Üniversite Kimyası ve sonra açılacaklar) kurar, bloklarını ve ders bölümlerini paralel ajanlarla doldurur, öz denetimden ve kör çözümden geçirir, görselini, sınavını ve havuzunu çıkarır, Codex'e teslim eder; hattın ne durumda olduğunu ve bitip bitmediğini tek komutla söyler. Kullanıcı "olimpiyat", "TÜBİTAK 1. Aşama", "2. Aşama", "IChO", "IB", "Paper 1A/1B/2", "markscheme", "SL/HL", "üniversite", "fakülte", "vize", "final", "TUS", "Genel Kimya", "Organik", "Fizikokimya", "Analitik", "<ders>'i de aynı şekilde doldur", "S1.4'ü yaz", "sıradaki blok", "olimpiyat ne durumda", "kaç blok bitti", "olimpiyatta nerede kaldık", "sence bitti mi", "Codex nasıl alacak", "havuzdan vize kur", "mock kur", "tam deneme kur" dediğinde ya da bu hatlardan birinde soru, ders notu, kart, sınav veya havuz istendiğinde bu skill'i kullan. Tek MEB sorusu, testi, denemesi ya da bölümü için soru, test, deneme ve bölüm motorları kullanılır.
---

# Hat Motoru

Kullanıcı hattı ve işi söyler: "Fizikokimya 2'yi de aynı şekilde doldur." Motor hattın profilini okur, durumu ölçer ve işi sonuna kadar götürür. Kullanıcıya yalnız onay noktalarında sorulur: Kur'da konu akışı ve pilot blok, iş bitince durum ve en çok 3–5 karar.

## Dosyalar

| Dosya | Ne zaman |
|---|---|
| `references/Hat_Motoru_Katalogu.md` | Her istekte. Biçimler §1, Kur §3, Doldur §4 (HA1–HA8, HD1–HD10), Denetle §5, Görsel §6, Sınav §7, durum zinciri §8, Teslim §9, bitti ölçütü §10 (HB1–HB11), kusur defteri §11, açık işler ve kararlar §14 |
| `references/brans_<hat>_Hat_Profili.md` | Yalnız istenen hattın profili: kurallar, klasörler, komutlar, kör çözüm dosyaları, açık sorular |
| `references/Soru_Tipleri_Yazim_Standardi.md` | Soru yazdırırken ve kör çözümü değerlendirirken: kimyasız çözülen soru kuralı (§0.6, K) |
| `references/Denetim_Katalogu.md` | Kör çözüm paketi, mühür ve PDF kapısı (denetim-motoru'nun kuralları) |
| `references/Hat_Kalite_Standardi.md` | **Her soru yazımında ve baskıda.** Kalite en az YKS düzeyi (kullanıcı kararı, 10.12.2026): dizgi HK1, `tablo` alanı HK2, `cizim` alanı HK3, ders başına görsel oranı tabanı HK4, sınav ve havuz dağılımı HK5, yalnız Ferrum dizgisiyle baskı HK6, görselliye çevirme HK7 |
| `references/Gorsel_Standardi.md` | Görsel tarifi yazdırırken ve çizimi incelerken |
| `references/Mufredat_ve_MEB_Mantigi.md`, `Kimya_Ogrenme_Ciktilari.md` | Köprü sorusu yazarken (MEB sınırı) ve olimpiyatta hesabın serbestliğini (M5) ararken |
| Hattın yönergesi ve konu akışı (profil §2) | Blok yazdırmadan önce. Ajana yönergenin tamamı verilir. |

Komutlar FeWrite klasöründe çalışır: `python3 standart/araclar/hat.py …` (skill kuruluysa `scripts/hat.py` de olur).

## Hat seçimi

| Kullanıcının sözü | Hat |
|---|---|
| olimpiyat, TÜBİTAK, IChO, OLİ, 1. Aşama, 2. Aşama, mini deneme, izleme sınavı | `olimpiyat` |
| IB, DP1, DP2, SL, HL, AHL, Paper 1A, 1B, 2, markscheme, mock, blok kodu (S1.4, R2.3) | `ib` |
| üniversite, fakülte, vize, final, TUS, ders kodu (ör. GK1, GK2, ORG1, ORG2, FK1, FK2, AK1, AK2, TUS), Fizikokimya, Analitik, Organik | `universite` |

Hat belli değilse `hat.py durum` üç hattın özetini verir; tek cümleyle sor.

## Her başlayışta

Sıra katalog §2'dekidir:

1. `ORTAK_GUNLUK.md`'nin son kayıtlarına bak. Hattın dosyalarında başka bir oturumun ya da Codex'in "devam ediyor" kaydı varsa o dosyalara dokunma. Hattın adıyla da ara (`grep -n -i "olimpiyat" ORTAK_GUNLUK.md | head`): Codex'in bekleyen işi ve demonun son güncellemesi oradadır.
2. Durumu ölç:
   ```bash
   python3 standart/araclar/hat.py durum <hat>      # ör. durum olimpiyat
   ```
   Blokların aşamasını, bitti ölçütünü (HB1–HB9) ve sıradaki işi verir. Derleme sütunu için hattın salt okuyan denetimini çalıştırır (olimpiyat ve üniversitede `blok_derle.py`'nin `denetle`'si, IB'de `ib_havuz.py`'nin `dogrula`'sı). Betik hiçbir dosya yazmaz; derleme, sınav ve havuz betikleri yazar (profil §14).
   - `--tekrar` aynı soruyu ya da aynı problemi başka sözle soran çiftleri listeler. İki sayı kelime ve veri benzerliğidir (0–1). Liste şüphedir; okuyup karar ver. Gerçek tekrarı yeniden yazdır; tekrar olmayan çifti gerekçesiyle `standart/brans/<hat>/tekrar_kabul.txt`'ye yaz (`A ~ B | gerekçe`).
   - `--fark` kör cevabı anahtarı tutmayan soruları listeler (IB'de açık bulgulu soruları). Olimpiyat ve üniversitede kör cevap sorunun `surum`una bağlıdır: sorunun sürümünden eski kör cevap sayılmaz, soru çözülmemiş görünür. IB'de soru durumundan okunur; kör dosyadan sonra değişen bloklar "Not:" satırında yazılır.
   - `--json` makine için çıktı verir.
3. Hattın profilini oku. Dosya değiştireceksen kendi kaydını aç.

## Biçimler

### Kur (yeni hat) → katalog §3

Araştır ve anlat. Yasal kaynakları incele. Codex'e ekran istemi ver. Konu akışını ve havuz önerisini tek sayfada göster (**1. onay**). Profili ve yönergeyi yaz. Pilot bloğu yaz ve kör çözdür (**2. onay**).

### Doldur → katalog §4

1. `hat.py durum <hat>` eksik blokları verir. İstekle karşılaştır (katalog §4.0):
   - **Blok zaten yazılı ve derlemeden geçmiş:** yazma. Durumunu tek cümleyle söyle (soru sayısı, kör çözüm, eksik belge) ve üç yoldan hangisinin istendiğini sor: eksik belgeleri tamamlamak, yeniden yazmak (yalnız açık istekle; katalog §5.4) ya da kapsamı veya düzeyi değiştirmek (yeni tasarım). Hangisi seçilirse seçilsin önce günlüğe kayıt aç.
   - **Ders ya da blok başka bir oturumun açık kaydında yazılıyor:** dokunma. Kullanıcıya bunu söyle; o kayıt kapanınca devam edilir.
   - **Ders ya da blok konu akışında yok:** bu yeni tasarımdır. Bölüm tablosunu (klasör, modül, hafta, köprü ve köprünün kaynağı, fakülte kapsamı) kısa göster, onay al. Kullanıcı "sormadan" dediyse tabloyu yaz ve rapordaki ilk karar yap. Ajanlardan önce konu akışını, betik tablolarını ve profilin ders tablolarını güncelle (profil §14); betik tabloları güncellenmezse derleme kalır. Bu dosyalardan biri başka bir oturumun açık kaydındaysa dokunma; iznini tablo onayıyla aynı mesajda iste. "Sormadan" denmiş olsa da bu izin sorulur. "Aynı şekilde doldur" sözü tablo için onay sayılmaz (katalog §4.0, K4): tablo önce kullanıcıya gösterilir, tek satırlık onay yeter.
2. Profili, yönergeyi, profilin yönerge için yazdığı düzeltmeleri (profil §2) ve biçim örneğini oku: pilot blok ya da profilin gösterdiği blok.
3. Ajanlardan önce ortak ölçüleri sabitle, her ajana aynı metinle ver: sabit listesi (HD7), başlık biçimleri (klasik problem, köprü), biçim örneği blok ve aynı konuyu işleyen bloklar (HD2). Sabitler profilden alınır, biçim örneğinden kopyalanmaz.
4. Birden çok blok yazılacaksa her bloğu bir alt ajana ver (katalog §4.1); tek blok ana oturumda yazılır. Ajan HA1–HA8'e uyar. Türkçe hatlarda bağlamlı soru Bağlam Motoru'yla kurulur.
5. Her ajan bitince hattın derleme betiğini çalıştır, şüphelileri hattın denetim klasöründeki `BAKILACAKLAR.md`'ye topla.
6. Hepsi bitince HD1–HD10'u uygula. Tekrar için `hat.py durum <hat> --tekrar`: yeni bloklara değen her çifte karar ver; yalnız eski bloklar arasındaki çiftler açık kalabilir, rapora yaz.
7. Sınavları ve havuzu hattın betikleriyle yeniden kur (profil §14). Hattın öneri sayfası varsa (profil §2) sayılarını ve ders durumlarını güncelle; yeniden yayımlamadan önce kullanıcıya sor. Onay gelince sayfa daha önce yayımlandıysa yeni sayfa açma, aynı sayfanın yeni sürümünü yayımla; bağlantıyı günlüğe yaz.
8. Kör çözüm paketini hazırla. Kaydını "Haber: Codex" satırıyla kapat, kullanıcıya Codex'e yapıştıracağı istemi ver (katalog §5.1).
9. Rapor ver.

Her ajana Hat_Kalite_Standardi'nın tamamı verilir. Blok, HK4 oranını tutturmadan bitmiş sayılmaz. Ajan bloğu bitirince şu iki komutu çalıştırır:

- `python3 standart/araclar/hat_dizgi.py denetle <klasör>`: kusur 0 olmalı.
- `hat.py durum <hat>`: HB10 ✓ olmalı ve HB11'de blok hedefte olmalı.

Görselli soruların `cizim` istekleri Codex'e gider (Haber: Codex).

Kullanıcı "sormadan doldur" dediyse araya soru sokma; kararları rapora biriktir.

### Denetle → katalog §5–6

0. Önce cevap dosyasının güncel olduğuna bak: en yeni kör cevap dosyası paketten ve blokların son değişikliğinden yeni mi, Codex günlüğe "bitti" yazmış mı? Değilse kullanıcıdan dosyanın yolunu iste.
1. Codex'in kör cevaplarını anahtarla karşılaştır (`hat.py durum <hat> --fark`). Her farka ve nota kabul ya da ret kararı yaz. Olimpiyat ve üniversitede anahtarı tutmayan her soruyu karar dosyasına yaz: `denetim/<hat>/<tarih>-<hat>-KARARLAR.json`; `anahtar_dogru` farkı kapatır, `soru_duzeltildi` kapatmaz (katalog §5.2, K3).
2. K eleştirisi tartışmalıysa üç bakışla oylat.
3. Değişen soru taslağa döner ve yeniden kör çözülür; düzelttiğin sorunun `surum`unu bir artır (katalog §5.4, K2). Bu yüzden K taramasını açık bulgular kapandıktan sonra yaptır; yoksa düzeltilen soru yeniden taranır.
4. Görselleri ölç ve soruyla yan yana incele.

### Sınav → katalog §7

0. Kurmadan önce bak: fakülte dersin kapsamında mı (üniversitede `sinav_kur.DERS_FAK`), havuzda profil §7'nin istediği kadar uygun soru var mı? Yoksa kurma, kullanıcıya söyle. Kurucu kapsam dışı fakülte için boş, soru yetmezse eksik sınav yazar.
1. Sınavı hattın kurucu betiğiyle havuzdan kur (profil §7 ve §14). Üniversitede tohum 1 (varsayılan) ve `--hepsi` asıl dosyanın üzerine yazar; başka tohum `_t<tohum>` ekli ayrı dosya açar.
2. Çıktıyı oku: harf, zorluk, konu ve problem ayrımı. Denge tutmuyorsa sınavı elle yamama; kurucunun kuralını düzelt.
3. `--hepsi` başka kayıtların sınav dosyalarını da yeniden yazar; yalnız istenen dersi kur.

### Durum → katalog §10

`hat.py durum <hat>` çıktısını kısaca söyle: kaç blok geçti, kör çözüm ne durumda, hangi HB maddesi eksik, sıradaki iş ne.
- "Not:" satırlarını profil §15'le yorumla. Kör cevabın soru sürümüne bağlı olduğunu (`surum`), farkların `--fark` ile listelendiğini ve `anahtar_dogru` kararlı soruların Not satırında sayıldığını söyle.
- Günlükte hattın adıyla ara. Codex'in bekleyen işini yaz. Demonun kaynağın gerisinde kalıp kalmadığını söyle: hattın son demo kaydı, içeriği değiştiren son "bitti" kaydından eskiyse demo geridedir.
- Karar gerekiyorsa en çok 3 tane sor; onları ilk açık HB maddelerinden seç.
- "Sence bitti mi" sorusunun cevabı HB1–HB11'dir (HB10 dizgi, HB11 görsel oranı). ✗ ya da ? kalan madde varsa "bitmedi" de; eksiği, "Not:" satırlarını ve profil §17'deki açık soruları yaz. HB9, hattın profilini ya da betiklerini değiştiren kaydı da açık iş sayar.

### Teslim → katalog §9

Codex'e yapıştırılacak kısa istemi `text` kod bloğunda ver. Kaydını kapatırken Haber satırına Codex'e iş kaldıysa `Codex`, kalmadıysa `yok` yaz. Codex'in bekleyen işi yoksa bunu söyle ve sıranın kimde olduğunu yaz. Yalnız soru cevaplamak kayıt açmaz. PDF onaylı DZ11 tasarımıyla basılır ve Denetim Motoru'nun kapısından geçer. Yayın yalnız kullanıcının açık onayıyla yapılır.

## Sınırlar

- Codex'i kendiliğinden çalıştırma. Commit, GitHub'a gönderme, silme ve yayın yalnız kullanıcının açık onayıyla yapılır.
- Başka bir oturumun açık kaydındaki dosyaya dokunma.
- Hat sorusu MEB havuzuna, MEB testine ya da denemesine girmez. MEB işleri soru, test, deneme ve bölüm motorlarındadır.
- Kör çözüm, mühür ve PDF kapısı denetim-motoru'nda; görsel gorsel-motoru'nda; yeni kaynak ve kural değişikliği motorlari-egit'tedir. Kataloğun ve profillerin kurallarını onaysız değiştirme. Yeni ders ya da bloğun tablo satırını eklemek Doldur'un parçasıdır.

## Rapor

Kısa ve tek seferde yaz:
- hazır olan parçalar, dosya bağlantılarıyla;
- kör çözüm sonucu;
- HB maddelerinden eksik kalanlar;
- kullanıcının vereceği en çok 3–5 karar;
- gerekiyorsa Codex'e yapıştırılacak istem.
