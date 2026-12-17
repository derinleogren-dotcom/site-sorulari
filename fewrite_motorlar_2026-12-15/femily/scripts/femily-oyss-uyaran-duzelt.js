export const meta = {
  name: 'femily-oyss-uyaran-duzelt',
  description: 'OYSS kök ve uyaran kataloğu: Argon-Denetim bulgularını düzelt, yeniden denetle (en çok 2 tur)',
  phases: [{ title: 'Düzeltme' }, { title: 'Yeniden denetim' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const OUT = R + '/soru-havuzu/revizyon/oyss/uyaran'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde; Mac dosyaları için Bash/Read/Write/Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol (zsh, python3; /tmp'ye yazma; dosya yazmak için Write aracı). Bulut (_host YOK): MEB/OGM OYSS kitapçık görüntüleri /home/user/femily/oyss/meb9|meb10|meb11/g-NN.png ve kılavuz /home/user/femily/oyss/kilavuz/. Kurallar: ${R}/standart/OYSS_Yazim_ve_Puanlama_Kurallari.md. Ferrum verisi ${R}/soru-havuzu/taslak/oyss/*/oyss.json; ham sınıflamalar ${OUT}/ferrum_siniflama.json, ${OUT}/meb_siniflama.json; sayım betiği ${OUT}/_katalog_sayim.py. Havuza, ORTAK_GUNLUK.md'ye ve git'e DOKUNMA; yalnız ${OUT}/ altına yaz. Alt ajan çalıştırma. Türkçe.`
let bul = args.bulgular, gecmis = []
for (let tur = 1; tur <= 2 && bul; tur++) {
  const d = await agent(`OYSS kök ve uyaran kataloğunu düzelt (tur ${tur}).
${ORTAK}
Dosya: ${OUT}/OYSS_Kok_ve_Uyaran_Katalogu.md. Önce ${OUT}/_surum/katalog_tur${tur}.md olarak kopyala (varsa üzerine yazma). Argon-Denetim bulguları aşağıda. Her bulguda kaynağı (görüntü, json, kurallar) yeniden aç; haklıysa düzelt, haksızsa kanıtla reddet. Özellikle: sayılar 207 soruluk güncel Ferrum havuzundan ve betikten üretilsin (eski 36 soruluk tespitler kaldırılsın); MEB alıntıları görüntüdeki metinle birebir; "verilen ifade" türleri (önerme, genelleme, hipotez, iddia/görüş, çıkarım, tahmin) ayrık tanımlansın: üst tür + alt türler, ayrım ölçütü (biçim, işlev, kaynak etiketi) açık ve örneklerle tutarlı; hipotez = sınanabilir genel neden-sonuç/orantı ilişkisi, tahmin = belirli durum için beklenen sonuç; çift kodlama kuralı açık. Sayım betiğini gerekiyorsa güncelle ve tabloları yeniden üret.
Bulgular: ${bul}
Döndür: her bulgu için düzeltildi/reddedildi + kısa gerekçe.`, { label: `katalog-duzelt#${tur}`, phase: 'Düzeltme' })
  if (!d) { gecmis.push({ tur, hata: 'düzeltme yok' }); break }
  const k = await agent(`Sen Femily sisteminde ARGON-DENETİM'sin: ${R}/skills/femily/ajanlar/argon-denetim.md. DOSYA YAZMA.
${ORTAK}
${OUT}/OYSS_Kok_ve_Uyaran_Katalogu.md düzeltildi. Önceki bulgular: ${bul}
Düzeltenin notu: ${String(d).slice(0, 6000)}
Her bulgunun giderilip giderilmediğine kaynağı açarak bak; reddedilenlerde gerekçeyi bağımsız değerlendir; düzeltmelerin yeni hata doğurup doğurmadığına bak (verilen-ifade alt türlerinin ayrıklığı, sayıların betikle yeniden üretilebilirliği, 6 MEB alıntısını görüntüde aç).
Yalnız HÂLÂ AÇIK ya da yeni bulguları {yer, sorun, oneri, agirlik} biçiminde yaz. Hiç önemli/kritik kalmadıysa son satır tam olarak: SONUÇ: temiz`, { label: `katalog-denetim#${tur}`, phase: 'Yeniden denetim' })
  gecmis.push({ tur, duzelt: String(d).slice(0, 3000), denetim: k })
  bul = (k && !/SONUÇ:\s*temiz/i.test(k)) ? k : null
}
return { gecmis, acik: bul }
