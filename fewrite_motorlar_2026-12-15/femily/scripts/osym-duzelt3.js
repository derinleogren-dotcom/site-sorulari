export const meta = {
  name: 'osym-duzelt3',
  description: 'ÖSYM uygulaması 3. tur: 2. tur Prizma bulguları + kararlar (hatalıdır altı çizilir; soru içi veri tablosu ince düz siyah çerçeve) → veri onayı → yazım → son denetim',
  phases: [{ title: 'Hazırlık' }, { title: 'Onay' }, { title: 'Yazım' }, { title: 'Son denetim' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const V2 = R + '/soru-havuzu/revizyon/osym-dizgi/v2'
const V = R + '/soru-havuzu/revizyon/osym-dizgi/v3'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash/Read/Write/Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan (zsh; uzun işler için python3 betiği; Mac korumalı alanı /tmp'ye yazmayı reddeder, geçici dosyaları ${V}/_gecici/ altına yaz ve iş bitince sil). ÖSYM kuralları: ${R}/standart/OSYM_Yazim_ve_Dizgi_Kurallari.md. Önceki tur raporları: ${V2}/RAPOR2.md. ORTAK_GUNLUK.md'ye, git'e ve sana verilmeyen dosyalara DOKUNMA; ${R}/standart/izotop/ altındaki kullanıcı talimatı dosyalarını DEĞİŞTİRME. Alt ajan çalıştırma. Türkçe.
KULLANICI KARARLARI (14.12.2026, genel onay): (K1) 'hatalıdır' ÖY-V1 kapsamındadır: olumsuz/yanlışlık bildiren yüklem olarak ALTI ÇİZİLİR (__hatalıdır__), V2 istisnası değildir. (K2) Soru içindeki veri tabloları (soru gövdesi ve bağlam sahnesi tabloları) ÖSYM gibi İNCE DÜZ SİYAH çerçeveli ve köşesizdir (≈0,5 pt / 0,2 mm, #000; başlık satırı krem zemin ve normal ağırlık kalır, gövde beyaz). Öğretmen/cevap tabloları (.cvt), künye ve uygulama arayüzü tabloları Ferrum renginde kalır.`
const OZ = { type: 'object', properties: { yapilan: { type: 'array', items: { type: 'string' } }, dosyalar: { type: 'array', items: { type: 'string' } }, dogrulama: { type: 'string' }, acik: { type: 'array', items: { type: 'string' } } }, required: ['yapilan', 'dosyalar', 'dogrulama', 'acik'] }

phase('Hazırlık')
const STDP = () => agent(`ÖSYM 3. tur: standartlar. Önce değiştireceğin her dosyayı ${V}/_yedek/standart/ altına kopyala.
${ORTAK}
1) ${R}/standart/soru_tipleri.json (satır ~99, 285, 581, 593, 1124, 1614, 1700): virgüllü girişleri ('"giris": "Buna göre,"', '… ile ilgili,', 'Buna göre, I. …') 2026 biçimine getir (virgülsüz; giriş kalın ks2 olarak düşünülür). JSON geçerli kalsın, biçimi (girinti) koru. grep ile kalan virgüllü giriş olmadığını doğrula.
2) ${R}/standart/OSYM_Yazim_ve_Dizgi_Kurallari.md: ÖY-K1 örneği (satır ~46) '… ile ilgili' (virgülsüz). 'Uygulama sonucu' bölümüne 2. tur veri yazımını ekle (RAPOR2.md: 104 kayıt — T14 44, T12 12, T13 4, T11 43, T15 1; red 10-2-1/184) ve eskiyen cümleleri güncelle. K1 ve K2 kararlarını ilgili kurallara işle: ÖY-V1/V2 ('hatalıdır' çizilir, kanıt: kullanıcı kararı 14.12.2026), tablo kuralları (ÖY-T…) ince düz siyah çerçeve, köşesiz; öğretmen/künye tabloları Ferrum rengi.
3) Aynı K1/K2 güncellemesini şu yerlere yap: ${R}/standart/Soru_Tipleri_Yazim_Standardi.md ('hatalıdır: kullanıcı kararı bekliyor' satırları ~58, ~556 → 'hatalıdır çizilir (ÖY-V1; kullanıcı kararı 14.12.2026)'), ${R}/standart/Dizgi_Standardi.md (§5 ve tablo bölümü), ${R}/standart/Femily_Kural_Matrisi.json ve .md (ÖY-V2 ve ilgili T kuralı metni; JSON biçimini bayt düzeyinde koru: json.dumps(indent=1, ensure_ascii=False) ile aynı biçim; md ile tutarlı).
4) ${R}/standart/femily_matris/tum.tsv ve parca_*.tsv: Femily_Kural_Matrisi.json'dan yeniden üret. Önce mevcut dosyaların sütun yapısını ve parçalama mantığını (satır sayısı/parça) incele; varsa üretici betiği (grep -rl 'tum.tsv' ${R}/standart ${R}/skills) kullan, yoksa aynı yapıda yeniden üret. Satır sayısı = JSON kural sayısı olmalı.
5) ${V2}/dizgi_deneme/girdi/osym_dizgi_deneme.json: S6 anahtarını D yap (8×0,6=4,8≠4), S1 gövdesini bildirim cümlesine çevir; deneme HTML'ini betikle yeniden üret.
6) python3 ${R}/standart/skill_derle.py --paket. Uyarı çıkarsa yaz.
Döndür: yapilan, dosyalar, dogrulama (JSON geçerliliği, grep, tsv satır sayısı), acik.`, { label: 'standart3', phase: 'Hazırlık', schema: OZ })
const ARACP = () => agent(`ÖSYM 3. tur: dizgi aracı ve havuz sayfasında tablo görünümü (K2) ve satır başlığı. Önce ${R}/standart/araclar/ferrum_dizgi.py, ${R}/skills/soru-motoru/scripts/ferrum_dizgi.py, ${R}/soru-havuzu/kaynak/app.html ve ${R}/soru-havuzu/Ferrum_Soru_Havuzu.html'yi ${V}/_yedek/ altına kopyala.
${ORTAK}
A) ferrum_dizgi.py (satır ~160–200 tablo CSS'i): (1) ':is(.q,.bt) :is(.t,.ft):not(.cvt) th{font-weight:normal}' — bütün satır/sütun başlıkları normal ağırlık (app.html ile aynı). (2) K2: aynı kapsamdaki tabloların çerçevesi ince düz siyah (≈0.5pt solid #000), köşesiz (border-radius:0), hücre çizgileri de ince siyah; başlık satırı krem, gövde beyaz. .cvt ve diğer tablolar DEĞİŞMEZ. (3) Başlığı yalnız ilk sütunda olan yatay tablo (her satırın ilk hücresi th, thead yok): ilk sütun th'leri krem olsun (ör. 'tbody tr>th:first-child' + thead yoksa); bunu thead'li tablolardaki satır başlıklarını bozmadan yap. İki kopyaya aynı değişiklik; cmp ile aynı. py_compile (PYTHONPYCACHEPREFIX=${V}/_gecici). Deneme: ${V2}/dizgi_deneme/girdi/osym_dizgi_deneme.json'a DOKUNMA (başka ajan düzeltiyor); kendi deneme girdini ${V}/dizgi_deneme/girdi/ altına yaz: thead'li tablo, satır başlıklı tablo, yatay (ilk sütun başlıklı) tablo, bağlam sahnesi tablosu, .cvt cevap tablosu; HTML üret ve CSS'ten doğrula.
B) app.html: havuz sayfasında soru içi veri tabloları (table.tb ve soru gövdesi/bağlam tabloları; seçicileri koddan bul) K2'ye göre ince düz siyah çerçeve, köşesiz; başlık krem/normal kalır. Öğretmen anahtarı, künye, arayüz tabloları değişmez. Baskı (#baski / dz11) görünümünde de aynı. Değişiklikten sonra ana <script>'i ${V}/_gecici/ altına çıkarıp node --check; ${R}/soru-havuzu/kaynak/derle.py çalıştır (çıkış 0).
Döndür: yapilan (değişen satırlar), dosyalar, dogrulama, acik.`, { label: 'arac3', phase: 'Hazırlık', schema: OZ })
const TARAP = () => agent(`ÖSYM 3. tur: havuz verisi DEĞİŞİKLİK LİSTESİ (hiçbir havuz dosyasına YAZMA). Havuzun bütün soruları: python ile ${R}/denetim/tarama/kaynak.py ham() (sys.path'e denetim/tarama ekle) + konular.json'da olmayan taslak konular (taslak/konu/10-6-1, 11-4-1, 9-3-5, 9-5-1 sorular.json). Altı çizili __…__.
${ORTAK}
T16 (K1): soru kökünde (ks / soru cümlesi) yüklem olarak geçen 'hatalıdır' / 'hatalı …dır' / 'hatalı olan' gibi yanlışlık bildiren yüklem altı çizili değilse → __hatalıdır__ (yalnız olumsuzluğu taşıyan sözcük çizilir, ÖY-V1 çok sözcüklü çizgi kuralı gibi). Önceki turda reddedilen 10-2-3/330 ve 9-3-4/447 bunlardandır. 'hata yapmıştır', 'yanlış verilmiştir' gibi hata BULMA kalıpları V2 istisnası olarak çizilmez — onlara dokunma. Gövde/öncül/seçenek içindeki 'hatalı' sözcüğüne dokunma (yalnız kök).
Her kayıt: {anahtar, yer, kural:'T16', alan, eski, yeni, guven, not}. Dosyaları Mac'e Write aracıyla ("_host": "yakup-macbook-pro") yaz, Bash heredoc kullanma; uzun Bash komutlarından kaçın. Betik ${V}/_betik/liste3.py (önceki denemeden yarım bir dosya kalmış olabilir, üzerine yaz), çıktı ${V}/liste3.json ve ${V}/LISTE3_OZET.md. Döndür: kayıt sayısı, örnekler, belirsizlikler.`, { label: 'tara3', phase: 'Hazırlık', schema: OZ })
// araç ve tarama paralel; standart sonra (skill_derle --paket yeni ferrum_dizgi.py'yi de paketlesin)
const [arac, tara] = await parallel([ARACP, TARAP])
const std = await STDP()

phase('Onay')
const onay = await agent(`Sen Femily sisteminde ARGON-DENETİM'sin: rol dosyan ${R}/skills/femily/ajanlar/argon-denetim.md. ÖSYM 3. tur değişiklik listesini (${V}/liste3.json) kayıt kayıt denetle. DOSYA YAZMA, yalnız ${V}/onay3.json.
${ORTAK}
Her kayıt: kabul | red | duzelt (yeni değer ver). Ölçüt: K1'e uygun mu, yalnız kökteki yüklem mi çiziliyor, hata bulma kalıbı (V2) yanlışlıkla çizilmiş mi, başka metin değişiyor mu. Bağlam için kaynak.ham() ile oku.
${V}/onay3.json: [{i, karar, yeni?, gerekce}]. Döndür: sayılar ve not.`, { label: 'onay3', phase: 'Onay', schema: { type: 'object', properties: { kabul: { type: 'number' }, red: { type: 'number' }, duzelt: { type: 'number' }, not: { type: 'string' } }, required: ['kabul', 'red', 'duzelt', 'not'] } })

phase('Yazım')
const yaz = (onay && (onay.kabul + onay.duzelt) > 0) ? await agent(`Onaylanan ÖSYM 3. tur değişikliklerini havuza yaz. Girdi: ${V}/liste3.json ve ${V}/onay3.json (kabul ve duzelt; red uygulanmaz).
${ORTAK}
Önce yedek: etkilenecek havuz dosyalarını ${V}/_yedek/havuz/ altına klasör yapısıyla kopyala, bayt bayt doğrula. ${V2}/_betik/yaz2.py'yi aynı güvenlik kurallarıyla ${V}/_betik/yaz3.py olarak uyarla (soru id tekil, alanın şimdiki değeri 'eski'ye eşit, yalnız o metin değişir, JSON/JS yapı eşitliği, SHA-256); önce --kuru. Sonra kaynak.ham() ile doğrula (soru sayısı aynı, her kayıtta alan yeni değere eşit, liste dışında değişiklik yok) ve ${R}/soru-havuzu/kaynak/derle.py çalıştır. ${V}/RAPOR3.md yaz (bu turun bütün işlerini — standart, araç, veri — özetle; hazırlık özetleri: standart ${'${STD}'} araç ${'${ARAC}'}).
Döndür: yapilan, dosyalar, dogrulama, acik.`.replace('${STD}', JSON.stringify(std).slice(0, 2500)).replace('${ARAC}', JSON.stringify(arac).slice(0, 2500)), { label: 'yaz3', phase: 'Yazım', schema: OZ }) : null

phase('Son denetim')
const son = await agent(`Sen Femily sisteminde PRİZMA'sın: ${R}/skills/femily/ajanlar/prizma.md. ÖSYM uygulamasının 3. turunu denetle; DOSYA DEĞİŞTİRME (geçici betikleri ${V}/_gecici/ altında çalıştırıp sil).
${ORTAK}
2. turda senin 8 bulgun vardı (soru_tipleri.json virgüllü kalıplar; ferrum_dizgi.py satır başlığı kalınlığı ve yatay tablo; ÖY-K1 örneği; Uygulama sonucu bölümü; deneme verisi S6/S1; teslim paketi eski kopya [kapsam dışı, yalnız raporla]; izotop talimatı [dokunulmaz]; tum.tsv). Kontrol et: giderildiler mi; K1 ('hatalıdır' çizilir) ve K2 (soru içi veri tablosu ince düz siyah, köşesiz; .cvt/öğretmen/künye Ferrum rengi) standartlara, matrise, ferrum_dizgi.py'nin iki kopyasına, app.html'e ve derlenmiş HTML'e doğru işlenmiş mi; skills/ ve paket/ kopyaları standart/ ile aynı mı; veri: ${V}/_yedek/havuz ile karşılaştır, yalnız onaylı T16 kayıtları ve yalnız hedef alan değişmiş mi.
Hazırlık özetleri: standart ${JSON.stringify(std).slice(0, 2500)} | araç ${JSON.stringify(arac).slice(0, 2500)} | tara ${JSON.stringify(tara).slice(0, 1500)} | onay ${JSON.stringify(onay).slice(0, 1200)} | yazım ${JSON.stringify(yaz).slice(0, 2000)}
Bulgu biçimi: {yer, sorun, oneri, agirlik: kritik|onemli|kucuk}. Sonunda 'temiz' ya da bulgu listesi.`, { label: 'prizma3', phase: 'Son denetim' })
return { std, arac, tara, onay, yaz, son }
