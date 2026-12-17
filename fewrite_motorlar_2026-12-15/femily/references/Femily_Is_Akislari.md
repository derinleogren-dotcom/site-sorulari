# Femily iş akışları (Workflow) — işletim kılavuzu

> 13–14.12.2026 gece işlerinde kullanılan çok ajanlı akışlar, kurallar, kararlar ve dersler. Betikler: `scripts/femily_is/` (kaynak `standart/araclar/femily_is/`). Akışlar Claude Code'un Workflow aracıyla çalışır: `Workflow({scriptPath, args})`; sürdürme `Workflow({scriptPath, resumeFromRunId, args})`.

## 1. Ortam ve sınırlar
- Proje Mac'te (`/Users/ykp/Desktop/FeWrite`); bulut oturumu Mac'e `_host: "yakup-macbook-pro"` ile erişir. Ajan istemlerinde her Mac çağrısına `_host` ve mutlak yol yazılır.
- Mac korumalı alanı: `/tmp`'ye, masaüstüne (`~/Desktop`), `.claude/agents/`'a yazmaz; GitHub'a (api.github.com) çıkmaz; Chrome/PDF basımı ve npm kurulumu engelli. Geçici dosyalar iş klasörünün `_gecici/` altına yazılır, iş bitince silinir. Dosya yazmak için **Write aracı** kullanılır; uzun Bash heredoc Mac'te takılabilir (ÖSYM 3. turda 26 dk takıldı).
- Büyük dosya (≥ birkaç MB: derlenmiş HTML, Codex sahne SVG/PNG) bulut ↔ Mac aktarılamaz; küçük metin/JSON aktarılır (gerekirse sıkıştırıp parça parça).
- Codex bulutta: `femily_codex.sh coz|denetle|tartis|ciz <klasor>` (xhigh akıl yürütme). `ciz` imagegen + vektör çizer (2–5 MB SVG); bu yüzden sahneler bulutta kalır, Mac'e yalnız RAPOR/PRIZMA/DOSYALAR .md gider.
- Workflow: bir akışta aynı anda en çok 2 ajan; bu yüzden büyük işler **iş başına ayrı akış** (KP parti başına, OYSS parça başına) olarak açılır.
- Model dağılımı: haiku → Codex koşturucu ajanlar, OYSS-codex paket, görsel teslim; sonnet → Argon-Denetim, Rodyum; opus (varsayılan) → Grafit, Platin, Titrasyon-Denetim, Prizma, Krom, Kobalt.

## 2. Kullanım sınırı ve sürdürme
- 5 saatlik kullanım sınırına takılan ajan `null` döner. Eski betikler null denetçiyi süzüp parçayı yanlışlıkla "temiz" sayıyordu. **Kural:** zorunlu denetçi düşerse `durum: 'denetim eksik'`, Grafit düzeltmesi düşerse `'düzeltme yapılamadı'` döner; Codex isteğe bağlıdır (`eksik_codex`).
- Düzeltme ajanı sürüm kopyasını (`tur<n>/`, `codex-tur<n>/`, `toplu-tur<n>/`) **üzerine yazmaz**.
- Sınır sıfırlanınca (hata metnindeki "resets HH:MM UTC"): sorunlu her koşu `kayit.json`'daki script+args ile `resumeFromRunId` ile sürdürülür. Biten ajanlar önbellekten gelir. **Çalışan koşu yeniden başlatılmaz** (journal'da ajan dosyası son 15 dk içinde değiştiyse çalışıyordur).
- Takılan ajan (15 dk+ yazmayan): `TaskStop` → istemi düzelt (ör. "Write aracı kullan") → resume; önceki ajanlar önbellekten gelir.
- Kayıt: `kayit.json` = [{is, ad, run, script, args, durum}]; `kontrol.py` = her koşu için etiket başına son ajan, biten/başlayan, `yarım`; `kaydet.py` (OYSS parça durumu + codex koşusu), `kp_bitti.py <bildirim çıktısı>` (KP sonucunu `kp_acik_<parti>.json`'a yazar).
- Pano: `pano/yap.py "<saat>" '<kp>' '<oyss>'` → `index.html`; publish_files ile pano artifact'ına `son_surum.txt` sürümü üzerine yayımlanır. Çalışan ajan = etiket başına son ajan ve transkripti 15 dk içinde değişmiş. 5 dk'lık nöbet CronCreate ile (oturumla ölür).

## 3. Akışlar
| Betik | İş | Aşamalar | Args |
|---|---|---|---|
| femily-kp-soru.js / femily-kp-devam.js | KP boşlukları: karşılanmayan MEB/MEBİ maddelerine yeni soru | Grafit yazar → kurul (Platin, Titrasyon-Denetim, Codex kör çözüm; Argon-Denetim, Rodyum) → en çok 2 düzeltme + yeniden denetim | `[{p:[{grup,madde,kota}], y?:{sayi,anahtar}, h1?}]` (parti başına bir akış) |
| femily-kp-aktar.js | Temiz KP sorularını ana havuza | yedek → ÖSYM biçimi + yeni id → ham() doğrulama → derle.py → RAPOR → Argon-Denetim | `{liste, ozet}` |
| femily-oyss-soru.js / femily-oyss-devam.js | OYSS açık uçlu soru yazımı | Grafit → Platin + Argon-Denetim → en çok 2 düzeltme | `[{grup,parca,kota,id0,oc:[…], y?}]` |
| femily-oyss-codex.js | OYSS karşı denetim | haiku paket (anahtarsız) → Codex `denetle` → Platin karşılaştırma (TAM PUAN alır mı) → Grafit düzelt → Platin | parça kaydı (y'siz) |
| femily-oyss-acik.js | Açık OYSS bulguları toplu düzeltme | Grafit → Platin, en çok 2 tur | `[{grup,parca,bulgular}]` |
| femily-oyss-aktar.js | OYSS → taslak/oyss + window.OYSS + OYSS sekmesi | aktar → sayfa → Prizma | – |
| femily-oyss-etiket.js | OYSS kaynak etiketi (KE1–KE5) | Kobalt → Rodyum → düzeltme → yazım + kartta Kaynak satırı | grup listesi |
| femily-oyss-uyaran.js / -duzelt.js / femily-uyaran-standart.js | OYSS kök ve uyaran kataloğu | Ferrum + MEB tarama → sentez → Argon doğrulama → düzeltme → standarda/skill'e | – / `{bulgular}` |
| femily-hatti.js | Bağlam seti kurulu (B1–B7) | kör paket (kor_paket.py) → kurul + Codex → tartışma → düzeltme → kapı | `{ad, sorular, baglamlar, idler, cikti, kurul, codex, kip, tur, havuz}` |
| femily-codex-gorsel.js | Bağlam sahnesi çizimi | Krom GÖREV → Codex `ciz` (nohup + `codex_bitti` yoklama) → Prizma → Krom DÜZELTME (en çok 2) → teslim | `[{ad, ids}]` |
| femily-kaynak-etiketi.js | Havuz kaynak etiketi | Kobalt → Rodyum → düzeltme | grup listesi |
| osym-dizgi.js, osym-uygula.js, osym-duzelt2.js, osym-duzelt3.js | ÖSYM yazım ve dizgi kuralları: çıkarma → uygulama → 2. ve 3. tur | hazırlık → Argon onayı → yazım → Prizma | – |
| femily-toparla.js | Kapanış | skill güncelle → günlük kapat → yerel commit | – |

## 4. Kurallar ve kararlar (kullanıcı)
- ORTAK_GUNLUK.md: dosya değiştirmeden önce "devam ediyor" kaydı ve dosya listesi; bitince "bitti" + Sonuç. Codex'in açık kaydındaki dosyalara dokunulmaz.
- Asıl havuz değişmez; revizyonlar sürümlü kopyaya (`soru-havuzu/revizyon/...`). Derlenmiş HTML elle değiştirilmez; yalnız `derle.py`.
- Commit/push/silme kullanıcı onayıyla; 14.12'de genel onay verildi ("her iznin var"). Push Mac'ten yapılamıyor (uzak depo yok, gh belirteci geçersiz, korumalı alan): kullanıcı `git remote add origin https://github.com/yferrum/FeWrite.git` ve `git push -u origin ortak-calisma`.
- ÖSYM: "Buna göre" virgülsüz, öncül girişi kalın noktalamasız; olumsuz yüklemde yalnız olumsuzluk sözcüğü çizilir; **"hatalıdır" çizilir** (K1); hata bulma kalıpları ("yanlış verilmiştir") çizilmez; **soru içi veri tablosu ince düz siyah, köşesiz, başlık krem normal, gövde beyaz; öğretmen/cevap (.cvt), künye ve OYSS anahtar tabloları Ferrum rengi** (K2).
- KP aktarım: açık kritik/önemli bulgulu soru aktarılmaz; yalnız ÖSYM virgülü bulgusu olan aktarılıp düzeltilir. Konu id aralığı `konu*100 < id < (konu+1)*100` (99 soru) — doluysa aktarılamaz (9-2-5 vb. 18 soru bekliyor; karar gerekli).
- OYSS: `zumre_uygun:false`, `kullanim:"hazirlik"`; eski 36 deneme sorusu göç ettirilmez.
- Kaynak etiketi (KE1–KE5): MEB/MEBİ/OGM/program; piyasa ve Ferrum adı yok; sayfa açılmadan yazılmaz; boş ya da "karşılığı yok" olmaz.

## 5. Dersler
- Workflow sonucu kesik gelirse çıktı dosyasından JSON okunur (`result` alanı); kesik metne bakıp karar verilmez.
- Sayı iddialarını kaynaktan say: OYSS 207 soru (221 diye yanlış raporlandı; düzeltildi).
- Denetim bulgusu yakınsamıyorsa (KP'de tur 3'te bulgu artışı) daha fazla tur yerine açık bulgulu soru ayrılır, temizler aktarılır.
- Aynı havuz dosyalarına yazan işler (ÖSYM turu, KP aktarım, OYSS aktarım) **sırayla** çalışır; hepsi derle.py çalıştırır, en sona bir "son derleme" konur.
- Rodyum kapsam denetimi bütün partiyi düşürebilir (10-4-2: madde 10-4-1 ile zaten karşılanmış) — parti seçmeden önce kaynak-etiketi kapsama tablosuna bakılır.

## 6. 14–15.12.2026 eklemeleri
### Ortam
- Mac host adı bulut işçisi değişince değişebilir (15.12'de `yakup-macbook-pro` → `mac`). Klasör koparsa: `list_computer_folders` → `request_computer_folder`. Önbellekten sürdürülecek koşular için betiğin eski host adlı kopyası (`*-eski.js`) tutulur; istem değişirse önbellek bozulur. Ajan "No machine named …" görünce yeni ada geçer.
- Mac uykuya dalarsa teslim ajanları "başarısız" sonucunu önbelleğe yazar. Kurtarma: koşuyu durdur → `journal.jsonl`'u yedekle (`.yedek`) → kötü `result` satırlarını sil → aynı istemli betikle `resumeFromRunId`.
- Bulut → Mac dosya aktarımı: `gzip -9c | base64 -w0` → Mac'te Write ile `.b64` → `base64 -D -i x.b64 | gunzip > hedef` → iki tarafta md5. Write uzun dizide karakter bozabilir: >10 KB'yi 3–6 KB parçalara böl, her parçanın md5'ini karşılaştır.
- Mac auto-mode sınıflandırıcısı bazı adımları reddeder (mkdir, sorular.json bağlama betiği). Ajan başka yoldan denemez; aynı komut ana oturumdan bir kez çalıştırılır ve kullanıcıya söylenir.
- Codex çizimi: `femily_codex.sh ciz <dir>` nohup ile; `codex_bitti` yoklanır. PNG: `araclar/svg2png.js` (Playwright, bulut).

### Yeni akışlar
| Betik | İş | Aşamalar |
|---|---|---|
| femily-oyss-uretim2.js, -oyss-v2-acik.js, -oyss-codex-v2.js, -oyss-aktar-v2.js | OYSS 2. üretim (ihtiyaç analizi) | Grafit → Platin ∥ Argon → düzeltme → Codex karşı denetim → aktarım |
| femily-oyss-gorsel.js | OYSS görsel tarifinden çizim | hazırlık → Codex `ciz` → Prizma → en çok 2 Krom düzeltmesi → Mac `revizyon/oyss/gorsel/` teslim (md5) |
| femily-oyss-gorsel-bagla.js | Görsel bağlama | `taslak/oyss/<grup>/gorsel/`, oyss.json `<alan>_svg` (dizi görselde liste), derle |
| femily-etkinlik-kur/-uretim/-duzelt/-son.js | Etkinlik Havuzu | şema + sayfa → üretim → Platin/Argon/Rodyum/Prizma + güvenlik → düzeltme |
| femily-olimpiyat-derlem.js, -olimpiyat-meta-duzelt.js | Olimpiyat derlemi | geçmiş sınav meta kataloğu (yalnız meta + ≤25 sözcük kendi özetimiz) → düzeltme |
| femily-ib-temel/-etiket/-duzelt/-acik/-ciz.js | IB Kimya | blok etiketi → düzenleme → açık bulgu kapatma → şekil çizimi (`ib_havuz.py dogrula/cevapsiz/anahtar`) |
| femily-uni-katalog.js | Üniversite Ü1 | ders kitabı tarzı kök kataloğu (UK1–UK34) + Rodyum |
| femily-uni-u2.js, -uni-u2-kapat.js | Üniversite Ü2 | Grafit kök/kurgu + `kalip` etiketi → Platin ∥ Titrasyon kör ∥ Argon → en çok 2 düzeltme; kapanış: telif, künye, şekil işlevi, fakülte |
| femily-uni-gorsel-denetim.js, -uni-gorsel-ciz.js, -uni-yeni-ciz.js | Üniversite Ü3 | SVG denetimi → Codex düzeltme/yeniden çizim → Prizma → teslim + `blok_derle`; yeni şekil + `gorsel` bağlama |

### Kurallar ve kararlar
- Telif: olimpiyat, IB, ders kitabı geçmiş soru metni kopyalanmaz; yalnız meta ve en çok 20–25 sözcüklük kendi özetimiz, 6 sözcüklük örtüşme 0. **IB metni, geçmiş sorusu ve logosu kullanılmaz.** Künye yalnız doğrulanmışsa; değilse "UKx — özgün".
- Üniversite önceliği: organik → genel kimya → fizikokimya → diğerleri. TUS bölümleri hariç. ORG2 yalnız fen/mühendislik fakültesi etiketi taşır.
- Haftalık kullanımın en çok %80'i; yetmezse önce Etkinlik hafifletilir/ertelenir. Kullanıcı (15.12): onay ve oran sorulmaz, karar bütçe tahminine göre verilir.
- Mac'te silme yok, `rm` yok; `_gecici` klasörleri kalır, temizlik komutu sonda toplu önerilir.
- Havuz sekmeleri: Soru Havuzu, OYSS, Olimpiyat, IB, Üniversite (`window.EK_SEKMELER`). Kaynak dosyalar değişince yalnız `derle.py` yeniden çalıştırılır.

### Dersler
- Sınıra takılan denetçi `null` döner ve eski Ü2 betiği bölümü "temiz" sayar: sınır bildiriminde `failures` listesi varsa sonuç "temiz" olsa da koşu resume edilir.
- Teslim ajanına "Write yerine parçalı aktarım + md5" açıkça yazılır; tek parça 14 KB+ b64 sık bozuluyor.
- Commit'e `_aktarim`, `_gecici`, `_yedek` girmemeli: `git add` sonrası `git diff --cached --name-only | grep` ile denetle.

## 7. Durum (14.12.2026) ve sıradaki iş
- Havuz: 5.315 soru (KP 123 eklendi). OYSS: 207 soru, KE etiketli, U/K kodlu; OYSS sekmesi (kart, öğretmen anahtarı, Kaynak satırı, uyaran/kök çip ve süzgeci).
- B1–B7 bağlam setleri kapı geçmedi (15 önemli bulgu); sahneler bulutta, önizleme artifact'ı yayımlandı.
- Sıradaki (haftalık sınır sıfırlanınca): `soru-havuzu/revizyon/oyss/ihtiyac/OYSS_Ihtiyac_Analizi.md` — 61 yeni OYSS sorusu (49 hikâyeli + görselli, 12 özel uyaranlı), 88 alt soruya gerekçelendirme (K2) revizyonu, 14 görsel tarifinin çizimi, 4 boş uyaran kodu, 5 "yorumlayınız" kökü.
- Kullanıcı onayı ("devam", 14.12): haftalık sınır sıfırlanınca OYSS üretimiyle birlikte **Etkinlik Havuzu** kurulur. Şu an etkinlik havuzu yok; yalnız üretim kuralları var (`standart/Etkinlik_Katalogu.md`, ESınıf1–6, ETip1–11; dayanak `Etkinlik_Analizi.md`, 107 kitap / 1.998 etkinlik). Adımlar: (1) veri şeması — her etkinlik ÖÇ, ESınıf, ETip, çalışma biçimi (bireysel/grup/deney), KE kaynak etiketi, süre, malzeme, güvenlik, öğretmen notu; (2) sayfa — soru havuzu ve Bağlam Bankası gibi (süzgeç, kart, öğretmen notu), derle.py ile; (3) ÖÇ × etkinlik türü ihtiyaç analizi (OYSS ihtiyaç analizi gibi); (4) Femily hattıyla üretim (yazar → Platin/Argon/Rodyum/Prizma, güvenlik denetimi) ve aktarım.


## 8. Durum (15.12.2026)
- OYSS: 2. üretim aktarıldı; 80 görsel çizildi ve bağlandı (66 yeni + 14), dizi görsel desteği; yerel commit e564417.
- Havuz: Olimpiyat (720), IB (918), Üniversite (2.970, 8 ders) sekmeleri; commit 7fabb82.
- IB: 34 blok etiket + düzenleme + 6 şekil (commit 96b7415). 161 blok boşluğu için yeni soru kararı bekliyor.
- Üniversite: Ü1 katalog, Ü3 (organik/GK/FK SVG denetimi) bitti; Ü2 organik + kapanış bitti, Ü2 GK sürüyor; Ü2 FK bütçeye bağlı.
- Etkinlik: haftaya ertelendi (4 koşu `resumeFromRunId` ile sürdürülecek).
- Olimpiyat: 720 soruya "yıl · soru — benzeri" etiketi ve düzenleme bekliyor.
