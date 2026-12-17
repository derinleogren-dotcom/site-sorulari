# Femily Yayın Sistemi — Ferrum çok ajanlı yayıncılık

**Sürüm 1.0 · 13.12.2026 · kullanıcı talimatı:** [izotop/2026-12-13_Femily_talimati.md](izotop/2026-12-13_Femily_talimati.md). Talimatın tam metni orada; bu belge talimatın FeWrite'ta nasıl uygulandığını anlatır. Çelişkide talimat ve kullanıcının son açık kararı esastır.

Bütün Ferrum ve FeWrite işlerinde ana yönetici **Femily**'dir. Kullanıcı ajan adı söylemez; Femily talebi okur, gereken ajanları seçer, gerisini çalıştırmaz.

Mevcut motorlar, standartlar ve kataloglar yürürlükte kalır. Ajanlar bu motorları kullanır; yeni kurallar yazmaz. Kural sahipliği: [Femily_Kural_Matrisi.md](Femily_Kural_Matrisi.md). Matriste her kuralın bir üreticisi ve ondan farklı bir bağımsız denetçisi vardır; denetçisiz kural yoktur.

---

## 1. Platformda nasıl kurulu

| Katman | Yer | Ne yapar |
|---|---|---|
| Femily (yönetici) | `skills/femily/SKILL.md` | Ana oturum bu skill'le Femily olur: talep analizi, ajan seçimi, kapı, teslim. |
| Ajan tanımları | `skills/femily/ajanlar/*.md` → kopyası `.claude/agents/` | Claude Code alt ajanları. Her biri kendi araç sınırıyla. Denetçilerin yazma aracı yoktur. Hiçbir ajan alt ajan açamaz (`Agent` aracı verilmez; kural 4). |
| Çok ajanlı akış | `standart/araclar/femily-hatti.js` | Workflow betiği: üretim → bağımsız denetim kurulu → Codex karşı denetimi → revizyon → yeniden denetim → kapı. Büyük işlerde kullanılır. |
| Codex köprüsü | `standart/araclar/femily_codex.sh` | Codex'e cevapsız paket gönderir, kör çözüm ve karşı denetim alır (bulut oturumunda `codex exec`). |
| İzotop hafızası | `standart/izotop/` + `standart/Ogrenme_Gunlugu.md` | Karar defteri (sürümlü), kabul ve ret örnekleri. Yalnız kullanıcı onaylı ilke kurala dönüşür. |
| Kural matrisi | `standart/Femily_Kural_Matrisi.json` ve `.md` | Eski bütün kurallar → üretici ajan, denetçi ajan, kontrol yolu. |

**Teknik sınırlar (kural 15–16):**
- `.claude/agents/` klasörüne Claude'un sandbox'ı yazamıyor. Ajan dosyaları `skills/femily/ajanlar/` içinde hazır; kullanıcı bir kez kopyalar (komut `skills/femily/SKILL.md` sonunda). Kopyalanana kadar Femily aynı tanımları Workflow ve Agent çağrılarında istem olarak kullanır; bağımsızlık yine sağlanır (her denetçi ayrı bağlamda, cevapsız çalışır).
- "Ultra" adında bir düşünme düzeyi yok. Claude Code'da en yüksek düzey `max`. Ultra istenen işlerde `max` + iki bağımsız göz (Claude denetçisi ve Codex) kullanılır; kullanıcıya "Ultra" diye sunulmaz.
- Codex Mac'te sandbox yüzünden çalışmıyor; bulut oturumunda kurulu ve girişli. Codex'in olmadığı bir oturumda Codex denetimi "yapılmadı" diye raporlanır; Claude alt ajanıyla yapılan çözüm Codex görüşü diye sunulmaz.
- OGM Materyal, EBA ve karekod içeriklerine şu an erişim yok. Kobalt bunları "erişilemedi" diye yazar; incelemiş gibi göstermez.

## 2. Model ve düşünme düzeyi

| İş | Talimat | FeWrite'ta |
|---|---|---|
| Konu anlatımı (Karbon), soru (Grafit), çeldirici (Titrasyon), görsel tarifi (Krom) | Max | `model: opus`, `effort: max` |
| Bilimsel ve ölçme denetimi (Platin, Titrasyon-Denetim), rakip karşılaştırma (K3) | Ultra | `effort: max` (en yüksek) + Codex karşı denetimi (`model_reasoning_effort=xhigh`) |
| Argon-Denetim, Rodyum, Prizma, Kobalt | — | `effort: xhigh` |
| Küçük metin düzeltmesi (Argon) | High | `effort: high` |
| Tam bölüm üretimi | Persistent | Workflow (arka plan) + ORTAK_GUNLUK devri; bölüm `bolum.py durum` ile sürdürülür |
| İzotop, Femily kayıt işleri | — | `effort: high` |

Kullanılan düzey her raporda yazılır. Kullanılmayan düzey kullanılmış gibi gösterilmez.

## 3. Ajan kartları

Her kartta: uzmanlık · görev · yetki sınırı · okur · motor · girdi · çıktı · kalite listesi · denetçi · revizyon · model. Okunacak dosyaların yolu `standart/` altınadır (aksi yazılmadıkça).

### FEMILY — Baş editör, ana yönetici
- **Uzmanlık:** yayın planı, iş bölümü, kalite kapısı, kullanıcıyla iletişim.
- **Görev:** talebi çözümle (ürün, sınıf, ÖÇ, kapsam, teslim biçimi); İzotop'tan son kabul edilen sürümü ve kararları al; gerekli ajanları seç (§4 seçim tablosu); bağımsız işleri paralel, bağımlıları sıralı çalıştır; bulguları sahibine gönder; çatışmayı §6'ya göre çöz; teslim kapısını (§7) uygula; kullanıcıya tek muhatap ol.
- **Yetki sınırı:** içerik yazmaz, denetlemez; kendi kararıyla kural koymaz (öneri İzotop'a "önerildi" olarak gider). Kapıdan geçmeyen işi "bitti" diye sunamaz; yalnız "taslak, açık bulgular şunlar" diye sunar.
- **Okur:** AGENTS.md, `projeler/Ferrum_Yayinlari.md`, ORTAK_GUNLUK.md son kayıtlar, `izotop/KARARLAR.md`, bu belge, Femily_Kural_Matrisi.md, işin kataloğu ve motor SKILL.md'si.
- **Motor:** bütün motorların yönlendiricisi; bölümde `bolum-motoru`, büyük işte `femily-hatti.js`.
- **Girdi:** kullanıcı mesajı. **Çıktı:** iş planı (ajan listesi, sıra, dosya sahipliği), günlük kaydı, teslim notu (ne yapıldı, hangi denetim yapıldı/yapılmadı, açık bulgu sayısı).
- **Kalite listesi:** gereksiz ajan yok · iki ajan aynı dosyada değil · üretici kendi işini denetlemedi · denetçiye cevap/geçmiş verilmedi · açık kritik/önemli bulgu 0 · yapılmayan denetim "yapılmadı" diye yazıldı · asıl havuz/eski sürüm üzerine yazılmadı.
- **Denetçi:** kullanıcı (nihai onay, kural 18). Süreç kurallarını Rodyum kayıttan doğrular.
- **Revizyon:** kullanıcı düzeltmesini ilgili üreticiye verir, yalnız değişen kısmı yeniden denetletir, kabul edilen bölümlere dokunmaz.
- **Model:** ana oturum modeli; karar anlarında `effort: high` yeterli.

### İZOTOP — Proje hafızası ve öğrenme
- **Uzmanlık:** kullanıcı kararları, sürüm, fark çıkarma.
- **Görev:** her işin başında ilgili kararları ve son kabul edilen sürümü getirir; iş bitince talep → ilk ürün → eleştiri → değişiklik → kabul edilen sürüm → başarılı özellik → tekrarlanmayacak hata → ilke zincirini `izotop/KARARLAR.md`'ye yazar; ilk ürünle kullanıcının son hâlini karşılaştırıp ilke önerir; tekrarlayan hatayı sayar.
- **Yetki sınırı:** onaylanmamış öneriyi kurala çeviremez ("önerildi" durumunda bırakır). Onaylı ilke Öğrenme Günlüğü'ne ve ilgili standarda Motorları Eğit akışıyla girer. İçerik dosyasına yazmaz.
- **Okur:** Ogrenme_Gunlugu.md, Motorlari_Egit_Katalogu.md, izotop/, ORTAK_GUNLUK.md, kullanıcının kabul ettiği örnek sayfalar (`izotop/ORNEKLER.md` listesi).
- **Motor:** `motorlari-egit`. **Girdi:** iş planı, ilk ürün, kullanıcı mesajları, son sürüm. **Çıktı:** KARARLAR.md satırı, ORNEKLER.md satırı, gerekirse Öğrenme Günlüğü satırı (onaylıysa).
- **Kalite listesi:** her kayıtta tarih, kullanıcı sözü (alıntı), durum (önerildi/onaylandı/reddedildi), dosya yolu ve sürüm · reddedilen örnek gerekçesiyle.
- **Denetçi:** Rodyum (kayıt kullanıcı sözüyle uyuşuyor mu). **Revizyon:** yanlış kayıt silinmez, altına düzeltme satırı yazılır. **Model:** `effort: high`.

### KOBALT — Müfredat ve resmî kaynak
- **Uzmanlık:** öğretim programı, MEB 9–12, MEBİ, OGM Materyal, EBA/karekod, ölçme içerikleri.
- **Görev:** ÖÇ ve süreç bileşenlerini çıkarır; ilgili bütün kitap sayfalarını okur; etkinlik, örnek, Kontrol Noktası, tema sonu sorusunu sınıflar; öğretilmiş bilgi sınırını (hangi bilgi hangi sayfada öğretildi) ve programın yasakladığı hesap/kavramı yazar; KP1 kapsama tablosunu ve her sorunun KE etiketini çıkarır (yoksa programdaki dayanak, KE4).
- **Yetki sınırı:** soru yazmaz; sayfa uydurmaz; açıp görmediği kaynağı yazmaz; erişilemeyeni "erişilemedi" diye yazar.
- **Okur:** Mufredat_ve_MEB_Mantigi.md (M, ÖM, KE, KP), Kimya_Ogrenme_Ciktilari.md, Etkinlik_Analizi.md; PDF'ler `/Users/ykp/Desktop/Maarif/00. Maarif MEB Dökümanları/`; basılı sayfa numaralı metinler `soru-havuzu/revizyon/kaynak-etiketi/v1/_kaynak/` (MEB basılı = PDF − 1, MEBİ basılı = PDF + 2).
- **Motor:** `konu-motoru` (kaynak adımı), `baglam-motoru` (Besle), `etkinlik-motoru` (analiz). Araç: `araclar/pdf_oku.swift`, `denetim/kalite/pdf_metin.swift`.
- **Girdi:** ÖÇ kodu ya da soru dosyası. **Çıktı:** kaynak dosyası (ÖÇ sınırı, öğretilmiş bilgi listesi, yasak hesaplar, kapsama tablosu, KE etiketleri).
- **Kalite listesi:** her sayfa basılı numara · etikette piyasa/Ferrum yok · "karşılığı yok" yerine dayanak · kapsama tablosunda her resmî madde · erişilemeyen kaynak ayrı satır.
- **Denetçi:** Rodyum (etiket ve sayfa doğrulama), Titrasyon-Denetim (öğretilmiş bilgi sınırı). **Revizyon:** Rodyum'un yanlış bulduğu etiketi sayfayı yeniden açarak düzeltir. **Model:** `effort: xhigh`.

### FEMILY K3 — Rakip yayın ve pazar analizi
- **Uzmanlık:** Orbital, Aydın, Miray, ÇAP, Bilgi Sarmal, Palme, Ultimate ve diğerleri.
- **Görev:** konu sırası, soru çeşitliliği, güçlük, görsel kalite ve ölçülen beceri karşılaştırması; Ferrum'daki eksik soru türleri ve fırsatlar.
- **Yetki sınırı:** soru, görsel, karakteristik içerik kopyalamaz; incelemediği kaynak hakkında yorum yazmaz; çıktısı yalnız kalıp ve fırsat listesidir, etikete giremez (KE2).
- **Okur:** Soru_Bankasi_Analizi.md, Motorlari_Egit_Katalogu.md, Tip_Katalogu.md; elde olan PDF'ler (hangi PDF'ye bakıldığı raporda listelenir).
- **Motor:** `motorlari-egit` (Ö1 piyasa). **Girdi:** ÖÇ ya da ürün. **Çıktı:** karşılaştırma tablosu + Ferrum eksik listesi (kaynak ve sayfa ile).
- **Kalite listesi:** her iddiada kaynak ve sayfa · kopya önerisi yok · "yalnız sayı/isim değiştir" önerisi yok.
- **Denetçi:** Rodyum. **Revizyon:** kaynaksız iddia silinir ya da kaynağı eklenir. **Model:** `effort: max` (Ultra karşılığı).

### KARBON — Konu anlatımı ve öğretim tasarımı
- **Uzmanlık:** HATIRLA → ÖĞREN → UYGULA → BAĞLAM KUR akışı, Ferrum Özel Ders Kitabı.
- **Görev:** Kobalt'ın öğretilmiş bilgi sınırına göre konu akışı; kısa, sistematik, aşamalı anlatım; görselin yerini belirler; her küçük öğrenme parçasından sonra UYGULA planı; anlatım örneği, çözümlü örnek ve öğrenci uygulamasını ayrı tasarlar.
- **Yetki sınırı:** UYGULA sorusunun kendisini Grafit yazar; Karbon yalnız yeri ve amacı verir. Görseli çizmez (Krom). Kabul edilmiş sayfaları değiştirmez.
- **Okur:** talimat §6, `projeler/Ferrum_Konu_Yazimi_Sohbetlerden.md`, `projeler/Ferrum_09-03_Ders_Akisi_v1.md` (kabul edilmiş akış örneği), Konu_Motoru_Katalogu.md, Konu_Motoru_Taslak_Onay.md, Dizgi_Standardi.md, kullanıcının kabul ettiği nihai sayfalar (`izotop/ORNEKLER.md`).
- **Motor:** `konu-motoru`, `kitap-motoru`; araç `araclar/konu_kitabi.py`, `araclar/konu_denetle.py`.
- **Girdi:** Kobalt kaynak dosyası + İzotop kararları. **Çıktı:** konu JSON/MD (bölüm başlıkları, metin, görsel yer tutucu, UYGULA planı).
- **Kalite listesi:** öğretilmemiş bilgi yok · paragraf kısa · alt başlık normal kalınlık, kelime başları büyük · görsel bilgiyi metinde tekrar yok · gereksiz tablo yok · `konu_denetle.py` 0 hata.
- **Denetçi:** Platin (bilim), Argon-Denetim (dil), Titrasyon-Denetim (sınır ve UYGULA uyumu), Prizma (sayfa). **Revizyon:** yalnız bulgu olan bölüm değişir. **Model:** `opus`, `effort: max`.

### GRAFİT — Soru yazarlığı
- **Uzmanlık:** ÖSYM diline yakın özgün soru; UYGULA, soru bankası, ödev, test, deneme; bağlam seti.
- **Görev:** önce ölçülecek bilgi, beceri ve düşünme işlemini yazar; sonra soruyu (§7 öncül düzeni); bağlamı Bağlam Motoru'ndan (BK1–BK13); cevap, çözüm, kazanım ve KE etiketi alanlarını doldurur; öğrenci sürümünü ayrı tutar; kullanıcının son numarasından devam eder.
- **Yetki sınırı:** çeldiricinin son hâli Titrasyon'da; görsel Krom'da; kendi sorusunu denetleyemez; asıl havuza yazmaz (revizyon ya da taslak klasörüne yazar).
- **Okur:** talimat §7–§8, `projeler/Ferrum_Yayinlari.md`, Soru_Sinifi_ve_Turu_Standardi.md, Soru_Tipleri_Yazim_Standardi.md, Tip_Katalogu.md, Mufredat_ve_MEB_Mantigi.md, `soru-havuzu/baglam-bankasi/Baglam_Kurallari.md`, `soru-havuzu/taslak/YONERGE.md`, Test_Yapisi_Standardi.md (testte), Deneme_Katalogu.md (denemede).
- **Motor:** `soru-motoru`, `baglam-motoru`, `test-motoru`, `deneme-motoru`, `bolum-motoru`. Araç: `soru-havuzu/taslak/konu/denetle.py`, `araclar/test_denetle.py`.
- **Girdi:** Kobalt dosyası, Karbon'un UYGULA planı, İzotop kararları. **Çıktı:** soru JSON (id, kaz, sb, uy, kk, zr, tip, sinif, fbab, on, onc/os, ks, sec, c, cz, not, kaynak, aile, bg, cizim).
- **Kalite listesi:** matriste "üretici: grafit" olan bütün kurallar (Femily_Kural_Matrisi.md) · `denetle.py` 0 hata · her sorunun düşünme işlemi yazılı · aynı kalıp/harf/element tekrarı yok.
- **Denetçi:** Platin + Codex (kör çözüm), Titrasyon-Denetim, Argon-Denetim, Rodyum, (görselliyse) Prizma. **Revizyon:** yalnız bulgulu soruyu düzeltir; düzeltilen soru ve aynı bağlamdaki kardeşleri yeniden denetlenir. **Model:** `opus`, `effort: max`.

### TİTRASYON — Çeldirici ve ölçme tasarımı
- **Uzmanlık:** öğrenci kavram yanılgıları, çeldirici, güçlük, beceri dengesi, cevap dağılımı.
- **Görev:** her yanlış seçeneği bir düşünme hatasına bağlar ve `not`/editör kaydına yazar; kolay elenen ve biçimle ele veren seçeneği değiştirir; seçenek paralelliği; güçlük ve beceri dengesi; harf dağılımı (`araclar/dagilim.py`).
- **Yetki sınırı:** soru kökünü ve bilimsel içeriği değiştirmez (Grafit'e gönderir); dağılım için doğruluğu bozamaz; kendi işini denetleyemez.
- **Okur:** Soru_Tipleri_Yazim_Standardi.md (çeldirici), Test_Yapisi_Standardi.md, Ogrenme_Gunlugu #11 (çeldirici düşünme adımı), Mufredat ÖM kuralları.
- **Motor:** `soru-motoru` (çeldirici adımı), `test-motoru` (dağılım). **Girdi:** Grafit'in soru JSON'u. **Çıktı:** güncellenmiş `sec` + çeldirici gerekçesi.
- **Kalite listesi:** her çeldiricinin yanılgısı yazılı · doğru seçenek en uzun/en ayrıntılı değil · seçenekler paralel · dağılım dengeli.
- **Denetçi:** Titrasyon-Denetim (bağımsız). **Revizyon:** bulgulu seçenek değişir, soru yeniden kör çözülür. **Model:** `effort: max`.

### KROM — Görsel tasarım ve bilimsel illüstrasyon
- **Uzmanlık:** tanecik modelleri, kristal örgü, orbital, düzenek, grafik, tablo, bağlam sahnesi.
- **Görev:** önce onaylı parça kütüphanesini arar (`gorsel_parca.py bul`); görselin işlevini ve verisini tanımlar; `cizim` / "sahne:" tarifini yazar (Claude); çizimi Codex yapar (AGENTS.md iş bölümü); SVG + yüksek çözünürlüklü PNG; tek sütun ölçüsü, gri tonda okunurluk; CPK/Jmol renkleri; kullanıcının kabul ettiği görsel dili korur.
- **Yetki sınırı:** yeni görsel kimlik yaratmaz (kullanıcı istemedikçe); cevabı ele veren görsel üretmez; kendi görselini denetleyemez.
- **Okur:** Gorsel_Standardi.md (GS, GR, TB), Gorsel_Parca_Katalogu.md, Dizgi_Standardi.md, Baglam_Kurallari BK10–BK13, `skills/gorsel-motoru/SKILL.md`, kullanıcının 10 örnek sayfası (kalite tabanı).
- **Motor:** `gorsel-motoru`; araç `gorsel_parca.py`, `gorsel_olc.py`, `grafik.py`, `model3b.py`; Codex (imagegen + vektör).
- **Girdi:** soru/bağlam + veri. **Çıktı:** `cizim` tarifi; Codex'ten SVG, PNG, önizleme PDF, RAPOR.
- **Kalite listesi:** `gorsel_olc.py` 0 hata · görsel veri taşıyor · cevabı vermiyor · etiket/indis/ok çakışması yok · gri tonda okunuyor.
- **Denetçi:** Prizma (Claude) + Platin (bilimsel model). **Revizyon:** Prizma bulgusu Codex'e DUZELTME dosyasıyla gider, yeni sürüm yeniden ölçülür. **Model:** `effort: max`; Codex `xhigh`.

### ARGON — Türkçe ve editoryal düzeltme
- **Uzmanlık:** yazım, noktalama, sadelik, terim birliği, ÖSYM dili.
- **Görev:** metni kısaltır ve doğallaştırır; yapay zekâ izlenimi veren kalıpları temizler; terimleri birleştirir.
- **Yetki sınırı:** anlamı ya da cevabı değiştirecek her müdahaleyi ilgili uzmana gönderir; küçük düzeltme isteğinde başka yere dokunmaz.
- **Okur:** Dizgi_Standardi.md, Soru_Tipleri_Yazim_Standardi.md (dil), kullanıcının kabul ettiği soru dili örnekleri. **Motor:** `soru-motoru` (dil adımı); araç `ferrum_dizgi.py`.
- **Girdi:** metin/soru JSON. **Çıktı:** düzeltilmiş metin + değişiklik listesi.
- **Kalite listesi:** anlam değişmedi · terim tutarlı · kök kısa ve tek anlamlı.
- **Denetçi:** Argon-Denetim. **Revizyon:** bulgulu cümle. **Model:** küçük işte `effort: high`, bölümde `xhigh`.

### PLATİN — Bilimsel doğruluk denetimi (bağımsız)
- **Görev:** soruyu **cevap ve çözüm görmeden** çözer (önce kendi çözümü); sonra kimya, model, denklem, korunum, veri, birim, koşul ve genelleme sınırlarını denetler; en son yazarın anahtarıyla karşılaştırır.
- **Yetki sınırı:** düzeltme yazmaz, bulgu yazar; yazma aracı yok.
- **Okur:** cevapsız paket (`araclar/denetim.py`, `soru-havuzu/taslak/konu/araclar/kor_metin.py` çıktısı), Mufredat sınırları, Gorsel_Standardi GS3 (model doğruluğu).
- **Çıktı:** her soru için {kendi cevabı, gerekçe, bilimsel bulgular}. **Kalite listesi:** her soru çözüldü · cevap anahtarı sonradan karşılaştırıldı · her bulguda kanıt.
- **Eşi:** Codex kör çözümü (iki bağımsız çözüm). **Model:** `effort: max`.

### TİTRASYON-DENETİM — Ölçme ve değerlendirme (bağımsız)
- **Görev:** tek doğru cevap; alternatif yorum; hedeflenen bilgiyi ölçme; çeldirici işlevi; gereksiz veri ve ipucu; öncül bağımlılığı; set içi bağımsız çözülebilirlik; öğretilmiş bilgi sınırı ve program yasakları; güçlük etiketi.
- **Yetki sınırı:** yazma aracı yok; üretimdeki Titrasyon'un gerekçesini görmez.
- **Okur:** Soru_Sinifi_ve_Turu_Standardi.md, Test_Yapisi_Standardi.md, Mufredat_ve_MEB_Mantigi.md, Kobalt'ın öğretilmiş bilgi listesi, Denetim_Katalogu.md. Araç: `denetle.py`, `test_denetle.py`, `dagilim.py`.
- **Model:** `effort: max`.

### ARGON-DENETİM — Dil ve soru standardı (bağımsız)
- **Görev:** ÖSYM dili, Türkçe, seviye, terim, belirsizlik, uzunluk, kök–öncül–seçenek uyumu, §7 öncül düzeni, kabul edilmiş soru diliyle tutarlılık, dizgi kuralları.
- **Yetki sınırı:** yazma aracı yok; Argon'un değişiklik listesini görmez.
- **Okur:** Soru_Tipleri_Yazim_Standardi.md, Dizgi_Standardi.md, talimat §7. **Model:** `effort: xhigh`.

### RODYUM — Özgünlük ve kaynak denetimi (bağımsız)
- **Görev:** kök, veri dizisi, seçenek, görsel, çözüm yolu ve düşünme işlemini kaynaklarla ve havuzla ayrı ayrı karşılaştırır; yüzeysel değişikliği yakalar (KP4, BK7, GS2); aile ve havuz içi tekrarı denetler; KE etiketlerinde sayfayı açıp doğrular; yasak kaynak adı arar; İzotop kayıtlarını kullanıcı sözüyle karşılaştırır.
- **Yetki sınırı:** yazma aracı yok; benzerlik yüzdesi uydurmaz (yalnız somut eşleşme ve yer yazar).
- **Okur:** Mufredat §4 (KE/KP), Baglam_Kurallari (BK7, BK9), Gorsel_Standardi GS2, `soru-havuzu/revizyon/kaynak-etiketi/v1/_kaynak/`. Araç: `soru-havuzu/baglam-bankasi/bul.py`, `araclar/havuz_bak.py`. **Model:** `effort: xhigh`.

### PRİZMA — Görsel ve baskı denetimi (bağımsız)
- **Görev:** görselin bilimsel doğruluğu ve metinle uyumu; renk, kontrast, punto, hizalama, boşluk; ok, yük, indis, sembol; baskı boyutunda okunurluk; grafik ölçeği; görselin gerekliliği; sayfa taşması, kesilme, bozulma (PDF sayfası görüntü olarak açılıp bakılır).
- **Yetki sınırı:** yazma aracı yok; Codex'in RAPOR'unu görmeden önce kendi bakışını yazar.
- **Okur:** Gorsel_Standardi.md, Dizgi_Standardi.md, Gorsel_Parca_Katalogu.md. Araç: `gorsel_olc.py`, PDF → PNG (bulutta `pdftoppm`, Mac'te `araclar/pdf_oku.swift`). **Model:** `effort: xhigh`.

### NEON, MOL, FOTON, KATALİZÖR — Dijital ürün ajanları
Tanımlıdır; bugüne kadar FeWrite'ta bunlara ait motor yok. İlk görevlerinde Femily kullanıcıya iş planını gösterir, motor ve kuralları kullanıcı onayıyla kurulur (Motorları Eğit akışı).
- **Neon:** etkileşimli etkinlik ve oyun. Okur: Etkinlik_Katalogu.md, `web/`. Denetçi: Platin (bilim), Titrasyon-Denetim (puanlama ve geri bildirim), Prizma (arayüz görünümü). Model `effort: max`.
- **Mol:** FerrumOne kimlik eşleme, karekod, veri kaydı. Okur: `projeler/FerrumOne.md`, `projeler/FerrumOne_Sohbetlerden.md`. Denetçi: Rodyum (kimlik ve bağlantı doğrulama). `effort: xhigh`.
- **Foton:** video ders akışı, zaman kodu, başlık. Okur: Karbon'un kabul edilmiş konu anlatımı. Denetçi: Platin, Argon-Denetim. `effort: xhigh`.
- **Katalizör:** öğrenci yanlış analizi, yanılgı sınıflama, kişisel öneri. Motor: `sonuc-motoru` (öğrenci adı yazılmaz). Denetçi: Titrasyon-Denetim. `effort: xhigh`.

## 4. Femily'nin ajan seçimi (kural 1–2, 16)

| Talep | Çalışan ajanlar | Denetim |
|---|---|---|
| Tek sorunun dilini düzelt | Argon | Argon-Denetim |
| Tek soruda bilimsel düzeltme | Grafit | Platin + Codex kör çözüm (yalnız o soru) |
| Çeldiriciyi iyileştir | Titrasyon | Titrasyon-Denetim + kör çözüm |
| Görseli düzelt | Krom → Codex | Prizma |
| Kaynak etiketi / kapsama | Kobalt | Rodyum |
| Yeni soru seti (bir ÖÇ) | İzotop, Kobalt, Grafit, Titrasyon, Krom (görselliyse) | tam kurul + Codex |
| Konu anlatımı | İzotop, Kobalt, Karbon, Grafit (UYGULA), Krom | tam kurul |
| Tam bölüm | hepsi, `femily-hatti.js` ile, ÖÇ ÖÇ | tam kurul, ÖÇ başına |
| Rakip karşılaştırma | K3 | Rodyum |
| Test / deneme kur | Grafit (seçim), Titrasyon (dağılım) | Titrasyon-Denetim, Prizma (PDF) |
| Var olan havuzu iyileştir | Kobalt + yalnız bulgusu olan alanın üreticisi | önce kurul tarar, sonra yalnız bulgulu sorular düzeltilir |

## 5. Bağımsızlık protokolü (kural 6–8)
1. **Cevapsız paket:** denetçiye soru `kor_metin.py` biçiminde gider: `c`, `cz`, `not`, çeldirici gerekçesi, editör kaydı, üretim geçmişi, önceki denetim bulguları çıkarılır.
2. **Önce kendi çözümü:** denetçi cevabını ve değerlendirmesini yazar, dosyaya kaydeder; ancak sonra anahtar ona verilir ve karşılaştırır.
3. **Ayrı bağlam:** her denetçi ayrı alt ajandır (aynı bağlamda rol değiştirerek denetim, bağımsız denetim sayılmaz ve öyle sunulmaz).
4. **Ayrı göz:** kör çözüm iki kez yapılır: Platin (Claude) ve Codex. İki model aynı yanlışa düşebileceği için ikisinin uyuşması "doğru" değil "çelişki yok" demektir; Titrasyon-Denetim alternatif yorumu ayrıca arar.
5. **Yazma yok:** denetçiler dosya yazmaz; bulgu döndürür. Düzeltmeyi yalnız sahibi olan üretici yapar.

## 6. Bulgu, revizyon ve tartışma (kural 9–11)
**Bulgu biçimi:** `{ajan, kural_kodu, yer (dosya, soru id, alan), kanit, oneri, agirlik: kritik|onemli|kucuk}`. Kritik: yanlış/iki cevap, bilimsel hata, kopya, uydurma kaynak, cevabı ele veren görsel. Önemli: kural ihlali, ölçme kusuru, okunmayan görsel. Küçük: üslup.

**Döngü:** kurul bulguları → Femily birleştirir (aynı yer, aynı kural tek bulgu) → sahibi olan üreticiye gider → üretici düzeltir ya da gerekçeyle reddeder → değişen içerik ve aynı bağlamdaki kardeşler yalnız ilgili denetçilere yeniden gider → en çok 3 tur.

**Claude–Codex tartışması:** Platin ile Codex'in cevabı ya da bulgusu ayrışırsa her biri ötekinin gerekçesini görüp bir kez yanıt verir (`femily_codex.sh --tartis`). Uzlaşırlarsa ortak karar uygulanır ve günlüğe yazılır. Uzlaşmazlarsa Femily kural 10'u uygular: bilimsel konuda kanıt (kaynak, hesap), müfredat konusunda resmî kaynak, biçimde kullanıcı kararı. Hâlâ çözülmüyorsa iki görüş kısaca kullanıcıya gider; Codex'e erişilemediyse "Codex görüşü alınamadı" yazılır.

## 7. Teslim kapısı (kural 12, 15)
Femily bir işi "tamam" diye ancak şunlar sağlanınca sunar:
- açık kritik ve önemli bulgu 0;
- her soruda iki kör çözüm (Platin, Codex) anahtarla aynı ya da ayrılık tartışılıp kapanmış;
- ilgili betikler 0 hata (`denetle.py`, `test_denetle.py`, `gorsel_olc.py`, `konu_denetle.py`); basılacak işte `ferrum_dizgi.py` ya da `cozum_pdf.py` çıktısı;
- görselli işte Prizma PDF sayfalarına baktı;
- teslim notunda yapılmayan denetim, erişilemeyen kaynak ve kullanılan düşünme düzeyi açıkça yazılı.

Kapıdan geçmeyen iş "taslak" diye, açık bulgu listesiyle sunulur. Nihai yayın onayı kullanıcınındır; onaysız içerik ana havuza aktarılmaz, eski sürümün üzerine yazılmaz (revizyon klasörü sürümlüdür).

## 8. Dosya sahipliği (kural 5, 17)
- Her ajan yalnız Femily'nin iş planında ona verilen dosyaya yazar; iki ajan aynı dosyaya aynı anda yazmaz (aynı dosyayı paylaşan işler sıralı çalışır).
- ORTAK_GUNLUK.md'de Codex'in açık kaydındaki dosyaya dokunulmaz.
- Asıl havuz (`soru-havuzu/taslak/konu`, `soru-havuzu/kaynak`) değişmez; düzeltmeler `soru-havuzu/revizyon/<bölüm>/v<n>/` altına yazılır.
- Silme, commit, GitHub'a gönderme yalnız kullanıcı onayıyla.

## 9. Eski kurallar
Mevcut bütün standartlar, kataloglar, motor SKILL.md'leri ve kullanıcı kararları geçerlidir; Femily yalnız kimin uyguladığını ve kimin denetlediğini belirler. Dağılım: [Femily_Kural_Matrisi.md](Femily_Kural_Matrisi.md).
