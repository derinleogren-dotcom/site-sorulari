export const meta = {
  name: 'femily-toparla',
  description: 'Gece işlerini toparla: OYSS kurallarını standarda ve skill\'lere işle, skill paketlerini yeniden üret, günlük kayıtlarını kapat, yerel commit',
  phases: [{ title: 'Skill' }, { title: 'Kapanış' }],
}
const R = '/Users/ykp/Desktop/FeWrite'
const ORTAK = `Ortam: Proje kullanıcının Mac'inde. Mac dosyaları için Bash/Read/Write/Edit çağrılarına "_host": "yakup-macbook-pro" ekle, mutlak yol kullan (zsh). Mac korumalı alanı /tmp'ye yazmayı reddeder. Dosya yazmak için Write aracını kullan (Bash heredoc değil). Alt ajan çalıştırma. Türkçe.`
const OZ = { type: 'object', properties: { yapilan: { type: 'array', items: { type: 'string' } }, dosyalar: { type: 'array', items: { type: 'string' } }, dogrulama: { type: 'string' }, acik: { type: 'array', items: { type: 'string' } } }, required: ['yapilan', 'dosyalar', 'dogrulama', 'acik'] }

phase('Skill')
const skill = await agent(`Skill'leri güncelle (kullanıcı istedi: "skill'leri güncelle").
${ORTAK}
1) OYSS kuralları Mac'te standart/ altında yok. Bulut dosyası /home/user/femily/oyss/OYSS_Yazim_ve_Puanlama_Kurallari.md (_host YOK, Read ile oku) → ${R}/standart/OYSS_Yazim_ve_Puanlama_Kurallari.md olarak Write ile yaz (içerik birebir; başa bir satır: '> Kaynak: OYSS kılavuzu + MEB 9/10/11 hazırlık kitapçıkları incelemesi (13.12.2026); 221 soruluk OYSS havuzunda uygulandı (14.12.2026).'). Aynı klasördeki oyss_kurallar.json ve oyss_plan.json'u da ${R}/standart/oyss_kaynak/ altına kopyala (varsa üzerine yazma; farklıysa _yeni ekiyle yaz).
2) ${R}/standart/skill_derle.py'yi incele: hangi standart dosyası hangi skill'in references'ına gidiyor. OYSS belgesini açık uçlu soru yazan/denetleyen skill'lere (soru-motoru ve femily; adları koddan doğrula) ekle; Femily ajan rolleri (skills/femily/ajanlar/grafit.md, platin.md, argon-denetim.md) OYSS işinde bu belgeye başvursun diye birer satır ekle (kaynak dosya skill_derle'nin kopyaladığı yerdeyse orada değiştir). Mevcut yapıyı bozma.
3) OSYM_Yazim_ve_Dizgi_Kurallari.md ve Femily_Kural_Matrisi'nin skill kopyalarının güncel olduğunu doğrula (ÖSYM 3. tur yaptı).
3b) ÖSYM 3. tur Prizma bulgularını gider (önce değiştireceğin dosyaları ${R}/soru-havuzu/revizyon/osym-dizgi/v3/_yedek/toparla/ altına kopyala):
 - standart/soru_tipleri.json satır ~1119 'Buna göre bu durumun, … sonuçlarından' → virgülsüz; satır ~916 ve ~929 'hangisi hatalıdır?' → '__hatalıdır__' (biçim/girinti korunacak, JSON geçerli).
 - standart/Gorsel_Standardi.md TB1 ve Femily_Kural_Matrisi TB1-a (json+md+femily_matris tsv birlikte; tsv parçalama: başlıksız 7 sütun, parça ≤30.000 bayt açgözlü): soru içi veri tablosu ÖY-T2'ye bağlansın (ince düz siyah, köşesiz, krem başlık normal, gövde beyaz); kırmızı/yuvarlak görünüm yalnız .cvt, öğretmen anahtarı ve künye tablolarında.
 - standart/OSYM_Yazim_ve_Dizgi_Kurallari.md ve Dizgi_Standardi.md: eskimiş ifadeleri güncelle (T16 hatalıdır veri turu yapıldı: 3 kayıt 9-3-4/447, 9-3-5/533, 10-2-3/330; app.html K2'ye göre değişti; ÖY-T2 durumu 'uyuyor').
 - standart/Soru_Tipi_Kartlari.html'i derle_kartlar.py ile soru_tipleri.json'dan yeniden üret.
 - v2/dizgi_deneme/girdi/osym_dizgi_deneme.json: S6 kökü '__uymaz__'; S1'e manometre değerleri ekle (anahtar A tutarlı olsun); deneme HTML'ini ferrum_dizgi.py ile yeniden üret. Boş v2/_gecici klasörünü sil.
 - soru-havuzu/kaynak/app.html: OYSS öğretmen anahtarı tabloları (oyssTablo, .oyss-anahtar table.tb) K2 istisnası: Ferrum rengi (eski table.tb görünümü) kalsın; yalnız bu seçiciyi ekle, başka yere dokunma. Ayrıca OYSS Prizma küçük bulguları: oyssAnahtarMetni() düzenli ifadesinde 'TAM PUAN (n PUAN):' iki noktası düşüyor → '$&' ile koru; derle.py oyss_data() yalnız ^\\d+-\\d+$ adlı klasörleri okusun (başka klasör derlemeyi durdurmasın). KP aktarımı Argon bulguları (önce taslak/konu/10-2-1 ve 9-1-1 sorular.json'u v3/_yedek/toparla/ altına kopyala; JSON biçimini koru): 10-2-1/189 notunun sonuna '10-2-1/190 ile aynı teste koyma.', 190 notunun sonuna '10-2-1/189 ile aynı teste koyma.' ekle; 9-1-1/185 kk'sini havuzdaki hata bulma kökü etiketine çevir (havuzda 'yanlış verilmiştir' kalıplı soruların kk değerine bak; yoksa 'Tek doğru'). Sonra soru-havuzu/kaynak/derle.py çalıştır (çıkış 0) — bu, gecenin SON derlemesi olsun (KP ve OYSS aktarımları bitmiş olmalı; window.OYSS ve yeni KP soruları HTML'de var mı kontrol et).
4) python3 ${R}/standart/skill_derle.py --paket. Uyarı çıkarsa yaz. skills/*/references ile standart/ aynılığını ve paket/*.skill arşivlerinin yenilendiğini doğrula.
Döndür: yapilan, dosyalar, dogrulama, acik.`, { label: 'skill', phase: 'Skill', schema: OZ })

phase('Kapanış')
const kapan = await agent(`Gece işlerini kapat.
${ORTAK}
1) ${R}/ORTAK_GUNLUK.md: 'devam ediyor' başlıklı şu Claude kayıtlarını 'bitti' yap ve altına kısa '- **Sonuç (14.12):**' satırı ekle (başka kayda, Codex kayıtlarına dokunma): KP boşlukları (sonuç: ${R}/soru-havuzu/revizyon/kp-bosluk/v1/RAPOR.md'den), OYSS havuzu (sonuç: 221 soru taslak/oyss'e aktarıldı, havuz sayfasında OYSS sekmesi), ÖSYM kuralları 2. tur (3. tur dahil; ${R}/soru-havuzu/revizyon/osym-dizgi/v3/RAPOR3.md varsa ondan), Codex görsel hattı (sahneler bulutta, B1–B7 kapı geçmediği için havuza girmedi). 'Femily: çok ajanlı yayın sistemi' kaydını açık bırak. Ayrıca yeni bir 'bitti' kaydı ekle: skill güncellemesi (özet: ${JSON.stringify(skill).slice(0, 1500)}).
2) git (${R}, dal ortak-calisma): git status ile değişenleri gör. Commit'e girmemesi gerekenleri ayıkla: _gecici klasörleri, .DS_Store, büyük ikili/sahne dosyaları (>20 MB; listele), sırlar. Kalanları ekle ve TEK yerel commit at; mesaj Türkçe, başlık: 'Gece işleri: KP 141 soru, OYSS 221 soru + sekme, ÖSYM 2-3. tur, skill güncellemesi'; gövdede kısa döküm. Mesajın sonuna şu iki satırı ekle:
Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01Ty1uPdAyBXqhRjtxnG1uDP
PUSH YAPMA (uzak depo tanımlı değil, gh oturumu geçersiz, korumalı alan GitHub'ı engelliyor).
Döndür: yapilan (commit hash dahil), dosyalar, dogrulama, acik (commit dışı bırakılanlar).`, { label: 'kapanis', phase: 'Kapanış', schema: OZ })
return { skill, kapan }
