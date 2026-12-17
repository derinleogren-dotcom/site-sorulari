export const meta = {
  name: 'femily-codex-gorsel',
  description: 'Femily görsel hattı: Krom çizim görevini yazar, Codex (bulutta) çizer, Prizma bağımsız denetler; en çok 2 düzeltme turu; küçük dosyalar Mac revizyonuna teslim',
  phases: [{ title: 'Krom' }, { title: 'Codex' }, { title: 'Prizma' }, { title: 'Düzeltme' }, { title: 'Teslim' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const IS = '/home/user/femily/is/gorsel'
const T6 = `${R}/soru-havuzu/revizyon/9-3/v1/femily/B1-B7/t6`
const B1ESKI = '/home/user/codex-is/B1'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde: Mac dosyaları için Bash, Read, Write çağrılarına "_host": "yakup-macbook-pro" ekle (Mac zsh, mutlak yol). Codex ve çizim çalışma klasörleri BULUTTA (_host YOK): ${IS}. Asıl havuza (soru-havuzu/taslak, soru-havuzu/kaynak), ORTAK_GUNLUK.md'ye, git'e ve ${R}/soru-havuzu/revizyon/9-3/v1/femily/ klasörüne YAZMA (orası başka bir akışın; yalnız oku). ${R}/soru-havuzu/revizyon/9-3/v1/gorsel/B1/ altındaki mevcut dosyalara dokunma. Alt ajan çalıştırma. Her şey Türkçe.`
const KROM = { type: 'object', properties: { degisiklik: { type: 'boolean' }, klasor: { type: 'string' }, kaynak_surum: { type: 'string' }, kritik_sartlar: { type: 'array', items: { type: 'string' } }, not: { type: 'string' } }, required: ['degisiklik', 'klasor', 'kaynak_surum', 'not'] }
const CDX = { type: 'object', properties: { tamam: { type: 'boolean' }, cikis: { type: 'string' }, dosyalar: { type: 'array', items: { type: 'string' } }, rapor: { type: 'string' }, not: { type: 'string' } }, required: ['tamam', 'not'] }
const BULGU = { type: 'object', properties: { ajan: { type: 'string' }, kural_kodu: { type: 'string' }, yer: { type: 'string' }, kanit: { type: 'string' }, oneri: { type: 'string' }, agirlik: { type: 'string', enum: ['kritik', 'onemli', 'kucuk'] } }, required: ['kural_kodu', 'yer', 'kanit', 'oneri', 'agirlik'] }
const DEN = { type: 'object', properties: { bulgular: { type: 'array', items: BULGU }, not: { type: 'string' } }, required: ['bulgular', 'not'] }
const KDZ = { type: 'object', properties: { dosya: { type: 'string' }, maddeler: { type: 'number' }, reddedilen: { type: 'array', items: { type: 'string' } }, not: { type: 'string' } }, required: ['dosya', 'not'] }
const TES = { type: 'object', properties: { mac_klasor: { type: 'string' }, kopyalanan: { type: 'array', items: { type: 'string' } }, bulutta_kalan: { type: 'array', items: { type: 'string' } }, not: { type: 'string' } }, required: ['mac_klasor', 'not'] }

const dirOf = it => `${IS}/9-3-1/${it.ad}`
const macOf = it => it.ad === 'B1' ? `${R}/soru-havuzu/revizyon/9-3/v1/gorsel/B1/t6` : `${R}/soru-havuzu/revizyon/9-3/v1/gorsel/${it.ad}`

function paketAdimi(it) {
  return `Kaynak sürüm: Mac'te ${T6}/ altındaki en yüksek numaralı v* klasörü (ls ile bul; t6 yoksa ${R}/soru-havuzu/revizyon/9-3/v1/femily/B1-B7/t5/v3). Oradaki sorular.json ve baglamlar.json kullanılır.
Cevapsız paket (Codex cevap anahtarı ve çözüm görmez, Femily §5): Mac'te mkdir -p ${macOf(it)} ve
python3 ${R}/standart/araclar/kor_paket.py <sürüm>/sorular.json <sürüm>/baglamlar.json ${it.ids.join(',')} ${macOf(it)}/paket.json
(betik c, cz, kaynak, kart, banka alanlarını dışarıda bırakır ve öncüllü sorularda os kodunu "secenek" olarak açar). Sonra bu paket.json'u Mac'ten Read ile oku ve bulutta ${dirOf(it)}/${it.ad}_set.json olarak aynen yaz (python ile iki tarafın soru sayısını ve bağlam cizim uzunluğunu karşılaştır).`
}

function kromPrompt(it) {
  const dir = dirOf(it)
  const b1 = it.ad === 'B1'
  return `Sen Femily sisteminde KROM'sun (görsel tasarım; çizimi Codex yapar, sen görevi yazarsın). Rol: Mac'te ${R}/skills/femily/ajanlar/krom.md ve ${R}/skills/gorsel-motoru/SKILL.md oku.
${ORTAK}
GÖREV (kullanıcı: "codex'i de çalıştır, görselde yatmasın"): 9-3-1 bağlam seti ${it.ad} (sorular ${it.ids.join(', ')}) için bağlam sahnesinin çizim görevini hazırla.
${paketAdimi(it)}
${b1 ? `B1 ÖZEL: B1 sahnesi daha önce bulutta çizildi: ${B1ESKI} (GOREV.md, DUZELTME_1.md, B1_set.json, B1-sahne.svg/png, RAPOR.md). Yeni sürümdeki B1 bağlam metnini, sahne tarifini (baglam cizim) ve soruları ${B1ESKI}/B1_set.json ile karşılaştır. Sahneyi etkileyen bir değişiklik YOKSA hiçbir şey kopyalama, degisiklik:false döndür ve not'a karşılaştırmanı yaz. Değişiklik VARSA: cp -r ${B1ESKI} ${dir} (bulutta; mkdir -p ${IS}/9-3-1), ${dir}/B1_set.json dosyasını yeni cevapsız paketle DEĞİŞTİR (eski dosyada cevap var; kalmasın), ${dir}/B1-onizleme.pdf ve sayfa-2.png'yi sil (öğretmen sayfası cevap içeriyordu), sonra ${dir}/DUZELTME_2.md yaz: değişen her şeyi numaralı ve somut madde olarak (ölçü, sayı, etiket), önizlemenin artık YALNIZ öğrenci sayfası olacağını, ÖSYM dizgi kurallarını (kaynak/OSYM_Yazim_ve_Dizgi_Kurallari.md: ${dir}/kaynak/ altına /home/user/femily/osym/OSYM_Yazim_ve_Dizgi_Kurallari.md dosyasını kopyala) ve "Bana soru sorma; karar gereken yerde en makul seçeneği uygula ve RAPOR'a yaz." kapanışını ekle. degisiklik:true döndür.` : `Çalışma klasörü (bulut): ${dir}. Hazırla:
- mkdir -p ${dir}/kaynak ${dir}/ornekler; cp ${B1ESKI}/kaynak/*.md ${B1ESKI}/kaynak/*.py ${dir}/kaynak/; cp ${B1ESKI}/ornekler/* ${dir}/ornekler/; cp ${B1ESKI}/B1-sahne.png ${dir}/ornekler/seri-B1-sahne.png; cp /home/user/femily/osym/OSYM_Yazim_ve_Dizgi_Kurallari.md ${dir}/kaynak/.
- Mac'ten ${R}/soru-havuzu/baglam-bankasi/Baglam_Kurallari.md (BK10–BK13) ve ${R}/standart/Gorsel_Standardi.md dosyalarını oku, bulutta ${dir}/kaynak/ altına yaz (Gorsel_Standardi'yi güncel Mac sürümüyle değiştir).
- Mac'te python3 ${R}/standart/araclar/gorsel_parca.py bul <sahnedeki ana nesneler> ile hazır parça var mı bak; varsa GOREV'de adını ve verisini ver.
- ${dir}/GOREV.md yaz: şablon ${B1ESKI}/GOREV.md (oku; aynı yapı ve kurallar). Değişenler: set adı ve soru numaraları (${it.ids.join('–')}); "Çizim ${it.ad}_set.json içindeki baglam cizim (sahne:) tarifine göre yapılır; tarifte YOK ya da gösterilmeyecek denen hiçbir şey çizilmez"; tariften çıkardığın KRİTİK şartları numaralı listele (panel sayısı ve yerleşim, her nesne, tanecik sayıları, etiketler, ok yönleri, renk kodu, gösterilmeyecekler); seri tutarlılığı: "ornekler/seri-B1-sahne.png aynı bölümün ilk sahnesi: aynı görsel dil (ışık sol üstten, renk kodu, büyüteç biçimi, lejant yeri, yazı tipi), farklı kompozisyon"; çıktılar: ${it.ad}-sahne.svg ve ${it.ad}-sahne.png (300 dpi, 170 × en çok 85 mm), ${it.ad}-onizleme.pdf YALNIZ öğrenci sayfası (paket cevapsızdır; öğretmen sayfası YOK) ve sayfa-1.png; önizlemede kaynak/OSYM_Yazim_ve_Dizgi_Kurallari.md uygulanır (seçenek harfi normal, öncül girişi ve soru kökü kalın, olumsuz sözcük kalın ve altı çizili, öncüller alt alta); yöntem: gerçekçi katman yerleşik imagegen aracıyla yazısız/oksuz/sayısız, kesin katman (tanecikler, etiketler, oklar, lejant) vektör; baskı kuralları (mask, feDropShadow, geçişli opacity yok); python3 kaynak/gorsel_olc.py dosya ${it.ad}-sahne.svg --en 170 ile ölçüm; RAPOR.md (yöntem, ölçüm, imagegen istemi, emin olunmayanlar); "Soru ve bağlam metnini değiştirme; hata görürsen RAPOR'a yaz"; "Bana soru sorma; karar gereken yerde en makul seçeneği uygula ve RAPOR'a yaz." degisiklik:true döndür.`}
Döndür: degisiklik, klasor (${dir}), kaynak_surum (kullandığın v* yolu), kritik_sartlar (GOREV/DUZELTME'deki şartlar, kısa), not.`
}

function codexPrompt(dir, etiket) {
  return `Görev: Codex çizim çalıştırması (${etiket}). Hepsi BULUTTA (_host YOK). Klasör: ${dir}.
1) Başlat: cd ${dir} && rm -f codex_bitti && (nohup bash -c 'bash /home/user/femily/femily_codex.sh ciz ${dir}; echo $? > ${dir}/codex_bitti' > ${dir}/codex_calistir.log 2>&1 &)
2) Bekle: şu komutu codex_bitti dosyası oluşana kadar tekrar tekrar çalıştır (her biri en çok ~9,5 dk; toplam en çok 10 kez): timeout 570 bash -c 'until [ -f ${dir}/codex_bitti ]; do sleep 20; done'; ls -la ${dir} | tail -25
3) Bitince: cat ${dir}/codex_bitti; tail -20 ${dir}/codex_calistir.log; ls -la ${dir}; RAPOR.md'nin tamamını oku. Çıkış 0 değilse ya da RAPOR.md yoksa codex_err_ciz.log son 30 satırını oku ve bir kez daha 1–3'ü uygula.
Codex'in yazdığı hiçbir dosyayı değiştirme.
Döndür: tamam (RAPOR.md var ve çıkış 0), cikis, dosyalar (ad + boyut), rapor (RAPOR.md metni, en çok 5000 karakter), not.`
}

function prizmaPrompt(it, dir, tur) {
  return `Sen Femily sisteminde PRİZMA'sın: BAĞIMSIZ görsel ve baskı denetçisi. Rol: Mac'te ${R}/skills/femily/ajanlar/prizma.md; kural listen ${R}/standart/Femily_Kural_Matrisi.md içinde denetçisi "prizma" olan kurallar (oku). DOSYA YAZMAZSIN, DÜZELTMEZSİN; yalnız bulgu döndürürsün (yalnız bulutta ${dir}/_prizma${tur}/ altına geçici görüntü üretebilirsin).
${ORTAK}
Denetlenen: 9-3-1 ${it.ad} bağlam sahnesi, tur ${tur}. Klasör (bulut): ${dir}. Girdi: ${it.ad}_set.json (bağlam metni, baglam cizim sahne tarifi, sorular; cevap yok), en son DUZELTME_*.md (varsa) ya da GOREV.md, kaynak/Gorsel_Standardi.md, kaynak/Baglam_Kurallari.md, kaynak/gorsel-motoru-SKILL.md, kaynak/OSYM_Yazim_ve_Dizgi_Kurallari.md, ornekler/ (kalite tabanı ve seri-B1-sahne.png).
Bak: ${it.ad}-sahne.png dosyasını Read ile AÇ; ayrıntı için convert ile dörde böl ve büyüt (convert ${it.ad}-sahne.png -crop 2x2@ +repage ${dir}/_prizma${tur}/p_%d.png) ve her parçayı aç. Önizleme PDF'sini pdftoppm -r 110 -png ile sayfalara çevirip her sayfayı aç. Ölç: cd ${dir} && python3 kaynak/gorsel_olc.py dosya ${it.ad}-sahne.svg --en 170; ls -la; grep -c '<image' ${it.ad}-sahne.svg.
Denetle, her sorun ayrı bulgu:
1) Tarife birebir uyum: her panel ve nesne, tanecik sayıları ve boyları, etiketler, ok yönleri, önce/sonra, renk kodu ve lejant; "gösterilmeyecek/YOK" denenler gerçekten yok mu.
2) Bilimsel doğruluk (GS3): tanecik modeli, iyon yükü ve boyu, elektron denizi, düzenek, ölçek, fiziksel olarak mümkün mü.
3) Metin ve soru uyumu: görseldeki her sayı ve etiket bağlam/soru metniyle aynı mı; soruları KENDİN çöz ve görselin bir sorunun cevabını doğrudan verip vermediğine bak.
4) Okunurluk ve baskı: yazı baskıda en az 6,5 pt, çakışma, kesik, gri kutu, boş bant; imagegen katmanında sahte yazı, harf, sayı ya da ok kalmış mı.
5) Ölçü: 170 × en çok 85 mm; gorsel_olc.py ✗ var mı.
6) Önizleme sayfası: ÖSYM dizgisi (seçenek harfi normal, öncül girişi ve kök kalın, olumsuz sözcük kalın ve altı çizili, öncüller alt alta), taşma, kesilme; öğrenci sayfasında cevap ya da kaynak etiketi YOK.
7) Seri tutarlılığı (B1 ile aynı görsel dil).
Codex'in RAPOR.md'sini kendi bakışını yazdıktan SONRA oku; onun "doğruladım" dediğini kendi gözünle doğrulamadan kabul etme.
Bulgu: {ajan:"prizma", kural_kodu (GS1–GS6, BK10–BK13, GORSEL-*, ÖY-* ya da kısa ad), yer (dosya/panel/bölge), kanit, oneri (somut: ölçü, sayı, renk), agirlik: kritik (bilimsel hata, tarife aykırı sayı/nesne, cevabı veren görsel, okunmayan zorunlu etiket) | onemli | kucuk}. Sorun yoksa boş dizi ve not'a neye baktığını yaz.`
}

function duzeltPrompt(it, dir, bulgular, tur) {
  return `Sen Femily sisteminde KROM'sun. Rol: Mac'te ${R}/skills/femily/ajanlar/krom.md.
${ORTAK}
Klasör (bulut): ${dir}. Prizma'nın ${tur}. tur bulgularını işle. Haklı bulguları Codex'e somut talimat olarak yeni bir DUZELTME dosyasına yaz: ${dir} içindeki mevcut en büyük DUZELTME_n numarasının bir fazlası (hiç yoksa DUZELTME_1.md). Biçim örneği: ${B1ESKI}/DUZELTME_1.md (numaralı maddeler; ölçü, sayı, renk, konum ver; "Bana soru sorma; karar gereken yerde en makul seçeneği uygula ve RAPOR'a yaz." kapanışı). Haksız bulguyu DUZELTME'ye koyma; reddedilen listesinde gerekçesiyle yaz.
Ayrıca kaynak sürüm değişmiş mi bak: Mac'te ${T6}/ altında en yüksek numaralı v* klasörünü bul. ${it.ad}_set.json'un üretildiği sürümden daha yeniyse cevapsız paketi yeniden üret (Mac: python3 ${R}/standart/araclar/kor_paket.py <yeni sürüm>/sorular.json <yeni sürüm>/baglamlar.json ${it.ids.join(',')} ${macOf(it)}/paket.json; sonra Read ile okuyup bulutta ${dir}/${it.ad}_set.json üzerine yaz) ve bağlam/soru/tarif değişikliklerini de DUZELTME maddesi yap.
Bulgular: ${JSON.stringify(bulgular)}
Döndür: dosya (yazdığın DUZELTME yolu), maddeler (sayı), reddedilen (gerekçeli), not.`
}

function teslimPrompt(it, dir, ozet) {
  return `Görev: teslim (${it.ad}). Bulut klasörü: ${dir}. Mac klasörü: ${macOf(it)} (mkdir -p).
${ORTAK}
Mac'e yaz:
- RAPOR.md: bulutta ${dir}/RAPOR.md metni aynen (Read ile oku, Write _host ile yaz).
- PRIZMA.md: aşağıdaki son denetim özeti, okunur Markdown.
- DOSYALAR.md: buluttaki çıktıların listesi (yol, boyut, md5; ls -la ve md5sum ile) ve "PNG/PDF/büyük SVG bulutta: ${dir}; kullanıcıya önizleme sayfasıyla gösterilecek" notu.
- ${it.ad}-sahne.svg: YALNIZ dosya 300 KB'tan küçükse ve içinde <image> yoksa kopyala: bulutta gzip -9c ${dir}/${it.ad}-sahne.svg | base64 -w0 çıktısını al, Mac'te echo '<çıktı>' | base64 -d | gunzip > ${macOf(it)}/${it.ad}-sahne.svg; iki taraf md5 aynı olmalı. Değilse kopyalama, bulutta_kalan'a yaz.
PNG ve PDF'yi kopyalama.
Son denetim özeti: ${JSON.stringify(ozet).slice(0, 6000)}
Döndür: mac_klasor, kopyalanan, bulutta_kalan, not.`
}

const sonuc = await pipeline(args, async it => {
  const dir = dirOf(it)
  const k = await agent(kromPrompt(it), { label: `krom:${it.ad}`, phase: 'Krom', schema: KROM })
  if (!k) return { ad: it.ad, hata: 'Krom görevi hazırlayamadı' }
  if (k.degisiklik === false) return { ad: it.ad, durum: 'mevcut çizim geçerli', not: k.not }
  const gecmis = []
  let son = null
  let c = await agent(codexPrompt(dir, '1. çizim'), { label: `codex:${it.ad}#1`, phase: 'Codex', effort: 'low', model: 'haiku', schema: CDX })
  for (let tur = 1; tur <= 3; tur++) {
    if (!c || !c.tamam) {
      gecmis.push({ tur, codex: 'başarısız', not: c && c.not })
      c = await agent(codexPrompt(dir, `${tur}. tur yeniden`), { label: `codex:${it.ad}#${tur}b`, phase: 'Codex', effort: 'low', model: 'haiku', schema: CDX })
      if (!c || !c.tamam) { son = { durum: 'Codex çizemedi', gecmis }; break }
    }
    const p = await agent(prizmaPrompt(it, dir, tur), { label: `prizma:${it.ad}#${tur}`, phase: 'Prizma', schema: DEN })
    const b = (p && p.bulgular) || []
    const agir = b.filter(x => x.agirlik !== 'kucuk')
    gecmis.push({ tur, bulgu: b.length, agir: agir.length, kritik: b.filter(x => x.agirlik === 'kritik').length })
    if (!p) { son = { durum: 'Prizma denetimi yok', gecmis }; break }
    if (!agir.length || tur === 3) { son = { durum: agir.length ? 'açık bulgu' : 'temiz', gecmis, acik: agir, kucuk: b.filter(x => x.agirlik === 'kucuk'), prizma_not: p.not, codex_rapor: (c.rapor || '').slice(0, 1500) }; break }
    const d = await agent(duzeltPrompt(it, dir, b, tur), { label: `krom:düzelt:${it.ad}#${tur}`, phase: 'Düzeltme', schema: KDZ })
    gecmis[gecmis.length - 1].duzeltme = d ? { dosya: d.dosya, maddeler: d.maddeler, reddedilen: (d.reddedilen || []).length } : 'yok'
    c = await agent(codexPrompt(dir, `${tur + 1}. çizim`), { label: `codex:${it.ad}#${tur + 1}`, phase: 'Codex', effort: 'low', model: 'haiku', schema: CDX })
  }
  const t = await agent(teslimPrompt(it, dir, son), { label: `teslim:${it.ad}`, phase: 'Teslim', effort: 'low', model: 'haiku', schema: TES })
  return { ad: it.ad, klasor: dir, kaynak_surum: k.kaynak_surum, ...son, teslim: t }
})
return sonuc.filter(Boolean)
