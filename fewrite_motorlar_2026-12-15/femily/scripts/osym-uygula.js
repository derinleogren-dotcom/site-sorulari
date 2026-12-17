export const meta = {
  name: 'osym-uygula',
  description: 'ÖSYM dizgi kurallarını uygula: havuz sayfası, PDF dizgisi, standartlar/skill, veri dönüşüm listesi → bağımsız onay → yazım → son denetim',
  phases: [{ title: 'Hazırlık' }, { title: 'Onay' }, { title: 'Yazım' }, { title: 'Son denetim' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const DOC = '/home/user/femily/osym/OSYM_Yazim_ve_Dizgi_Kurallari.md'
const JS = '/home/user/femily/osym/osym_kurallar.json'
const V = R + '/soru-havuzu/revizyon/osym-dizgi/v1'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash/Read/Write/Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan (zsh; uzun işler için python3 betiği). ÖSYM kural belgesi BULUTTA (_host yok): ${DOC} ve ${JS} — önce oku. Kullanıcı kararı: 2026 biçimi esas ("Buna göre" virgülsüz, öncül girişi noktalamasız). ORTAK_GUNLUK.md'ye, git'e ve sana verilmeyen dosyalara DOKUNMA. Alt ajan çalıştırma. Türkçe.
VERİ SÖZLEŞMESİ (doğrulandı): öncüllü soruda soruHTML sırası on → ks2 → onc → ks. ks2 = öncül ÖNCESİ giriş ('Kimyanın alt disiplinleriyle ilgili,' / 'Buna göre'), ks = öncül SONRASI kapanış ('ifadelerinden hangileri doğrudur?'). 1.264 öncüllü soruda ks2 var; 81 soruda ks2 yok ve giriş 'on' alanının sonunda. ÖSYM'de ks2 ve ks ikisi de kalın.`
const OZ = { type: 'object', properties: { yapilan: { type: 'array', items: { type: 'string' } }, dosyalar: { type: 'array', items: { type: 'string' } }, dogrulama: { type: 'string' }, acik: { type: 'array', items: { type: 'string' } } }, required: ['yapilan', 'dosyalar', 'dogrulama', 'acik'] }

phase('Hazırlık')
const [app, dizgi, std, tara] = await parallel([
  () => agent(`Havuz sayfası görünümünü ÖSYM kurallarına uyarla. YALNIZ ${R}/soru-havuzu/kaynak/app.html dosyasını değiştir, sonra ${R}/soru-havuzu/kaynak/derle.py ile HTML'yi yeniden üret (önce ${R}/soru-havuzu/Ferrum_Soru_Havuzu.html ve app.html'yi ${V}/_yedek/ altına kopyala).
${ORTAK}
Yapılacaklar (belge §8 sıra 1–5): (1) seçenek harfi normal: .secenek .h, table.iki td.h ve table.iki th font-weight:400 (altı çizgi korunur) — ÖY-S1, T1. (2) soru kartında ks2 (öncül sonrası kapanış) ve öncül ÖNCESİ giriş kalın basılsın: kartı üreten fonksiyonu (~satır 4150–4300) oku; ÖSYM'de öncüllü soruda öncül öncesi giriş ('Buna göre', '… ile ilgili') ve kapanış ikisi de kalın — verinin yapısına bak (ks önce mi ks2 sonra mı; on alanında kalan girişler veri dönüşümüyle taşınacak) ve doğru alanı kalın yap — ÖY-K1, K2. (3) seçenekte asılı girinti: .secenek>div grid (auto 1fr); uzun tek sütun seçenekler arasında ~yarım–bir satır — ÖY-S5. (4) dizilim: kısa (her seçenek ≤ ~6 karakter, ör. Roma rakamı/kısa sayı) tek satır 5'li; 'Yalnız I' türü ve kısa sıralamalar 3+2 (D ve E alt satırda, üst satırın aralıklarına kaydırılmış); 1–3 sözcüklük terimler 2+2+1 (E ortada); uzunlar tek sütun — mevcut s3/s1 seçim mantığını genişlet — ÖY-S2. (5) veri tablosu (table.tb ya da eşdeğeri) başlığı normal ağırlık, başlık satırı zemini #FEF4DA, gövde beyaz — ÖY-T2. (6) Kaynak satırı (.kaynak-satir) kartın içinde soldan taşıyor: gövdeyle aynı iç boşluğu ver (padding 0 16px gibi). Sayfanın dz11/PDF önizleme bölümlerini bozma.
Doğrula: <script> içeriğini çıkarıp node --check; derle.py çalışsın; değişen CSS/JS satırlarının listesini ver.`, { label: 'app', phase: 'Hazırlık', schema: OZ }),
  () => agent(`PDF dizgisini ÖSYM kurallarına uyarla: ${R}/standart/araclar/ferrum_dizgi.py (aynı dosyanın kopyası ${R}/skills/soru-motoru/scripts/ferrum_dizgi.py — ikisi aynıysa ikisine de aynı değişikliği uygula; farklıysa yalnız standart/araclar'ı değiştir ve not et). Önce ikisini ${V}/_yedek/ altına kopyala.
${ORTAK}
Yapılacaklar (belge §8 sıra 6): .fs th normal ağırlık (altı çizili kalır) — ÖY-T1; görselli/r4 2×2 ızgarada 5. seçenek (E) ortalı (grid-column:1/-1; justify-self:center) — ÖY-T4, S2; veri tablosu başlığı normal + #FEF4DA — ÖY-T2; ortak parça yönerge kutusu kalın (~2pt) siyah düz çerçeve, numara 'NN - NN.' — ÖY-G6; ks2/öncül öncesi giriş kalın — ÖY-K2 (varsa). Doğrula: python3 -m py_compile; betiğin örnek girdisiyle (scripts/dizgi_ornek_*.json) bir HTML/PDF üret (çıktıyı ${V}/dizgi_deneme/ altına), hata yoksa yeter.`, { label: 'dizgi', phase: 'Hazırlık', schema: OZ }),
  () => agent(`ÖSYM kurallarını standartlara ve skill'lere al.
${ORTAK}
1) Belgeyi Mac'e kopyala: ${R}/standart/OSYM_Yazim_ve_Dizgi_Kurallari.md (bulut dosyasını Read ile oku, Mac'e Write; '/home/user/...' yollarını 'standart/osym_kaynak (bulutta)' notuyla değiştir).
2) ${R}/standart/Soru_Tipleri_Yazim_Standardi.md Bölüm 0.4 ve ilgili K maddeleri; ${R}/standart/Dizgi_Standardi.md; ${R}/skills/soru-motoru/references/Tip_Katalogu.md örnekleri (kaynak: standart/Tip_Katalogu.md varsa orası asıl; skill_derle kopyalar — önce ${R}/standart/skill_derle.py PLAN'ına bakıp asıl dosyayı bul ve ONU düzenle); ${R}/skills/soru-motoru/SKILL.md'ye kısa bir "ÖSYM dizgisi" bölümü. İçerik (belge §8 sıra 11): seçenek harfi normal; öncül öncesi giriş ve kapanış kalın; olumsuzluğu taşıyan sözcük kalın+altı çizili (yüklem dışı 'olmadığı' dahil), 'yanlış kullanılmıştır/yanlışlık yapılmıştır' çizilmez, 'kesinlikle' ve olumlu vurgu çizilmez; dört seçenek dizilimi; öbek öncül küçük harf + virgül, sonuncusu noktalamasız, cümle öncül büyük harf + nokta; 'Buna göre' virgülsüz, öncül girişi noktalamasız (2026); kapanış adları (yargılarından/ifadelerinden/…); yan cümle seçenekleri; Fen şekil etiketi ('1. düzenek', 'Şekil' yok); Fen harf serisi en çok 2; veri tablosu başlığı normal + krem. Her kurala ÖY kodunu yaz. Mevcut onaylı kurallarla çelişen yerde eski kuralı silme: "ÖSYM 2026'ya göre güncellendi (13.12.2026)" notuyla değiştir.
3) ${R}/standart/Femily_Kural_Matrisi.json ve .md: ÖY kurallarını ekle (üretici: grafit; denetçi: argon-denetim — dil/kök/vurgu/noktalama; prizma — dizilim/tablo/görsel/sayfa; titrasyon-denetim — ÖY-C cevap dağılımı). Mevcut biçime uy; JSON geçerli kalsın.
4) python3 ${R}/standart/skill_derle.py ile skill'leri ve paketleri yeniden üret (komutun kullanımını dosyanın başından oku; hedef varsayılanı proje içi skills/ ise öyle çalıştır).`, { label: 'standart', phase: 'Hazırlık', schema: OZ }),
  () => agent(`Havuz verisinde ÖSYM kurallarına aykırı yerlerin DEĞİŞİKLİK LİSTESİNİ çıkar (hiçbir havuz dosyasına YAZMA).
${ORTAK}
Havuzun bütün soruları: python ile ${R}/denetim/tarama/kaynak.py içindeki ham() (sys.path'e denetim/tarama ekle) → {anahtar: (soru, bağlam, yer)}; yer: konu (taslak/konu/<kod>/sorular.json), js (kaynak/*.js), deneme ve duz (kaynak/denemeler.json). Alanlar: on, onc, os, ks, ks2, sec ...; kalın **…**, altı çizili __…__.
Önce havuzda öncüllü soruların yapısını incele (ks ve ks2 hangi sırada basılıyor; app.html'de kartı üreten fonksiyona bak).
Listelenecek dönüşümler (her kayıt: {anahtar, yer, kural, alan, eski, yeni, guven: yuksek|dusuk, not}):
 T7 (ÖY-K2): öncüllü soruda 'on' alanının SONUNDA duran öncül girişi ('… ile ilgili,', 'Buna göre,' vb. — öncüllere bağlanan kök parçası) → giriş kök alanına taşınır (hangi alan öncül öncesi kök olarak basılıyorsa). on'un geri kalanı aynı kalır.
 T8 (ÖY-V1/V2): kökte (ks/ks2) olumsuzluğu taşıyan sözcük __işaretsiz__ ise → **__sözcük__** ya da mevcut biçime uygun __sözcük__ (havuzdaki işaretli köklerin biçimine bak ve aynısını kullan). İstisnalar çizilmez: 'yanlış kullanılmıştır', 'yanlışlık yapılmıştır', 'yazım yanlışı', 'kesinlikle', olumlu vurgu.
 T9 (ÖY-G3): kökün içine gömülen isim öbeği öncüller (cümle olmayan) → küçük harfle başlar (özel ad, formül, simge, kısaltma ise büyük kalır: guven=dusuk), virgülle biter, sonuncusu noktalamasız. Cümle öncüller (yüklemli) büyük harf + nokta.
 T10 (ÖY-K4/G4): 'Buna göre,' → 'Buna göre'; öncül girişinin sonundaki ',' ya da ';' kaldırılır (yalnız öncüllerden hemen önce gelen giriş parçası).
Betiği ${V}/_betik/liste.py olarak yaz, çıktıyı ${V}/liste.json (dizi) ve özet sayıları ${V}/LISTE_OZET.md olarak yaz. Döndür: her dönüşümden kaç kayıt, örnekler, belirsizlikler.`, { label: 'tara', phase: 'Hazırlık', schema: OZ }),
])

phase('Onay')
const ONAY = { type: 'object', properties: { kabul: { type: 'number' }, red: { type: 'number' }, duzelt: { type: 'number' }, dosya: { type: 'string' }, not: { type: 'string' } }, required: ['kabul', 'red', 'duzelt', 'dosya', 'not'] }
const onaylar = (await parallel([0, 1].map(i => () => agent(`Sen Femily sisteminde ARGON-DENETİM'sin (bağımsız dil ve dizgi denetçisi): rol dosyan ${R}/skills/femily/ajanlar/argon-denetim.md. Havuz verisine uygulanacak ÖSYM değişiklik listesini kayıt kayıt denetle.
${ORTAK}
Liste: ${V}/liste.json (dizi). Sen YALNIZ indeksi ${i === 0 ? 'çift' : 'tek'} olan kayıtlara bakarsın (0,2,4… ya da 1,3,5…).
Her kayıt için karar: kabul | red | duzelt (yeni değeri sen yaz). Ölçüt: ÖSYM kuralına (belge) uygun mu; anlam değişiyor mu; özel ad/formül/simge yanlışlıkla küçültülüyor mu; T7'de taşınan parça gerçekten öncüllere bağlanan giriş mi (bağlam cümlesini kesmiyor mu); T8'de çizilen sözcük gerçekten olumsuzluğu taşıyor mu (V2 istisnaları). Emin değilsen red.
Kararlarını python ile ${V}/onay_${i}.json dosyasına yaz: [{indeks, karar, yeni?, gerekce}]. Kendin havuza yazma.`, { label: `onay:${i}`, phase: 'Onay', schema: ONAY })))).filter(Boolean)

phase('Yazım')
const yaz = await agent(`Onaylanan ÖSYM değişikliklerini havuza yaz.
${ORTAK}
Girdiler: ${V}/liste.json, ${V}/onay_0.json, ${V}/onay_1.json (karar 'kabul' → kaydın 'yeni' değeri; 'duzelt' → onaydaki 'yeni'; 'red' ya da kararı olmayan → uygulanmaz).
Önce yedek: taslak/konu/*/sorular.json, kaynak/*.js, kaynak/denemeler.json → ${V}/_yedek/havuz/ (klasör yapısını koru).
Yazım yöntemi: dosyanın biçimini BOZMA — örnek ve yardımcı mantık için ${R}/soru-havuzu/revizyon/kaynak-etiketi/v1/_betik/aktar.py dosyasını oku (JSON dosyalarında metin düzeyinde değiştirme + json.loads ile beklenen yapı karşılaştırması; JS dosyalarında metin düzeyinde değiştirme). Her değişiklikte eski değerin dosyada tam bir kez geçtiğini doğrula; geçmiyorsa atla ve listele. Betiği ${V}/_betik/yaz.py olarak kaydet.
Sonra doğrula: kaynak.ham() yeniden yüklenip her uygulanan kaydın alanı 'yeni' değere eşit mi; soru sayısı değişmedi mi; JS dosyaları jsc ile hâlâ yükleniyor mu (ham() çalışıyorsa yüklenmiştir). En sonda python3 ${R}/soru-havuzu/kaynak/derle.py çalıştır. Sonuç raporunu ${V}/RAPOR.md olarak yaz (uygulanan/atlanan sayıları dönüşüm başına).`, { label: 'yaz', phase: 'Yazım', schema: OZ })

phase('Son denetim')
const son = await agent(`Sen Femily sisteminde PRİZMA'sın (bağımsız görsel/dizgi denetçisi): ${R}/skills/femily/ajanlar/prizma.md. Yapılan ÖSYM uygulamasını denetle; DOSYA DEĞİŞTİRME.
${ORTAK}
Kontrol et: (1) app.html değişiklikleri belgeye uyuyor mu (seçenek harfi 400, giriş+kapanış kalın, asılı girinti, dizilimler, tablo başlığı, kaynak satırı hizası); script node --check temiz mi. (2) ferrum_dizgi.py değişiklikleri. (3) Rastgele 30 değişmiş soruyu ${V}/_yedek/havuz ile karşılaştır: değişiklik doğru ve yalnız hedeflenen yerde mi. (4) Standartlar/skill/matris güncellemeleri belgeyle tutarlı mı; skill_derle çıktısı güncel mi. Bulguları {yer, sorun, oneri, agirlik} listesiyle döndür.`, { label: 'prizma', phase: 'Son denetim' })
return { app, dizgi, std, tara, onaylar, yaz, son }
