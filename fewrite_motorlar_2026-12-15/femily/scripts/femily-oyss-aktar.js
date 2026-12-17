export const meta = {
  name: 'femily-oyss-aktar',
  description: 'OYSS: 27 parçalık yeni açık uçlu soruları taslak havuza aktarır, derle.py window.OYSS gömer, app.html OYSS sekmesi ekler; bağımsız denetim',
  phases: [{ title: 'Aktarım' }, { title: 'Sayfa' }, { title: 'Denetim' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const H = R + '/soru-havuzu'
const OV = H + '/revizyon/oyss/v1'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash/Read/Write/Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan (zsh). Mac korumalı alanı /tmp'ye yazmayı reddeder; geçici dosyaları ${OV}/_aktar/_gecici/ altına yaz, bitince sil. Dosya yazmak için Write aracını kullan (Bash heredoc değil). OYSS kuralları bulutta (_host YOK): /home/user/femily/oyss/OYSS_Yazim_ve_Puanlama_Kurallari.md. ORTAK_GUNLUK.md'ye ve git'e DOKUNMA. Alt ajan çalıştırma. Türkçe.
Kullanıcı kararı (genel onay, 14.12.2026): yeni OYSS soruları taslak/oyss/<grup>/oyss.json'a aktarılır, her soruda zumre_uygun:false ve kullanim:"hazirlik"; derle.py bunları window.OYSS olarak gömer; app.html'e OYSS sekmesi (soru kartı + öğretmen anahtarı) eklenir. ${H}/taslak/ altındaki ESKİ 36 OYSS sorusu (varsa; YONERGE.md'ye bak) göç ettirilmez, dokunulmaz.`
const OZ = { type: 'object', properties: { yapilan: { type: 'array', items: { type: 'string' } }, dosyalar: { type: 'array', items: { type: 'string' } }, dogrulama: { type: 'string' }, acik: { type: 'array', items: { type: 'string' } } }, required: ['yapilan', 'dosyalar', 'dogrulama', 'acik'] }

phase('Aktarım')
const aktar = await agent(`OYSS yeni sorularını taslak havuza aktar.
${ORTAK}
Kaynak: ${OV}/<grup>/p<n>.json (27 parça, 221 soru; tur*/codex-tur*/toplu-tur* klasörleri eski sürümlerdir, KULLANMA). Hepsi Platin + Argon-Denetim + Codex karşı denetimi + toplu düzeltmeden temiz geçti.
1) Önce ${H}/taslak/ yapısını, YONERGE.md'yi ve eski OYSS verisini (varsa) incele; şemayı onunla uyumlu tut, eskilere dokunma.
2) ${H}/taslak/oyss/<grup>/oyss.json yaz (grup = 9-1 … 11-6): parçaları id sırasıyla birleştir, her soruya zumre_uygun:false, kullanim:"hazirlik" ekle; id'ler benzersiz kalsın (tüm gruplar arasında çakışma denetle). Soru içeriğine, puanlamaya dokunma.
3) Doğrula: soru sayısı = kaynak toplamı; her sorunun puanlama toplamları tutarlı (kısmi ≤ tam, alt soru numaraları); JSON geçerli. Betik: ${OV}/_aktar/aktar.py (--kuru, sonra gerçek).
Döndür: yapilan, dosyalar, dogrulama (sayılar), acik.`, { label: 'oyss-aktar', phase: 'Aktarım', schema: OZ })

phase('Sayfa')
const sayfa = aktar ? await agent(`Havuz sayfasına OYSS desteği ekle.
${ORTAK}
Önce ${H}/kaynak/derle.py, ${H}/kaynak/app.html ve ${H}/Ferrum_Soru_Havuzu.html'yi ${OV}/_aktar/_yedek/ altına kopyala.
1) derle.py: ${H}/taslak/oyss/*/oyss.json dosyalarını okuyup derlenmiş HTML'e window.OYSS = {<grup>: [...]} olarak göm (mevcut window.* gömme kalıbını izle; başka veriyi değiştirme). Dosya yoksa boş nesne.
2) app.html: mevcut sekme/gezinme yapısına uyan bir "OYSS" sekmesi: grup seçici; soru kartı (bağlam, görev metinleri X.Y numaralı, puan rozetleri; tablolar mevcut table.tb biçiminde); "Öğretmen anahtarı" aç/kapa (puanlama: tam, kısmi, alternatif, sıfır notları); "Hazırlık · zümre için değil" etiketi (zumre_uygun:false). ÖSYM dizgi kuralları ve mevcut stil değişkenlerini kullan; var olan sekmeleri bozma. Baskı görünümü gerekmez (acik'a not düş).
3) Ana <script>'i ${OV}/_aktar/_gecici/ altına çıkarıp node --check; derle.py çıkış 0; derlenmiş HTML'de window.OYSS ve soru sayısını doğrula (node ile window.OYSS'i ayrıştır, toplam = ${'${N}'}).
Aktarım özeti: ${JSON.stringify(aktar).slice(0, 3000)}
Döndür: yapilan, dosyalar, dogrulama, acik.`.replace('${N}', 'aktarılan soru sayısı'), { label: 'oyss-sayfa', phase: 'Sayfa', schema: OZ }) : null

phase('Denetim')
const den = await agent(`Sen Femily sisteminde PRİZMA'sın: ${R}/skills/femily/ajanlar/prizma.md. OYSS aktarımını ve havuz sayfasındaki OYSS sekmesini denetle; DOSYA DEĞİŞTİRME.
${ORTAK}
Kontrol: (1) taslak/oyss/*/oyss.json: kaynak parçalarla (${OV}/<grup>/p<n>.json) soru soru aynı içerik, yalnız zumre_uygun/kullanim eklenmiş; id benzersiz; eski OYSS verisi değişmemiş. (2) derle.py ve app.html değişiklikleri: yalnız OYSS ile ilgili; yedekle (${OV}/_aktar/_yedek/) farkı incele; var olan sekmeler/kod bozulmamış. (3) OYSS sekmesi: kart, X.Y numaraları, puan rozetleri, öğretmen anahtarı aç/kapa, tablo biçimi (ince düz siyah çerçeve, köşesiz), 'hazırlık' etiketi; mümkünse HTML'i node/jsdom ile ya da kaynak okuyarak doğrula (Mac Chrome korumalı alanda açılmayabilir; açılmazsa yaz). (4) Derlenmiş HTML güncel ve window.OYSS soru sayısı doğru.
Özetler: aktarım ${JSON.stringify(aktar).slice(0, 2500)} | sayfa ${JSON.stringify(sayfa).slice(0, 2500)}
Bulgu: {yer, sorun, oneri, agirlik: kritik|onemli|kucuk}. Sonunda 'temiz' ya da bulgu listesi.`, { label: 'oyss-prizma', phase: 'Denetim' })
return { aktar, sayfa, den }
