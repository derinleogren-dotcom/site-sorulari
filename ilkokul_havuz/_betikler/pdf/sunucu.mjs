// bas.py'nin açık tuttuğu tek tarayıcı. Satır: no<TAB>html-adresi<TAB>pdf-yolu  → yanıt: {no, rapor|hata}. En çok 2 paralel sayfa.
import { createRequire } from 'module';
import { execSync } from 'child_process';
import rl from 'readline';
const { chromium } = createRequire(execSync('npm root -g').toString().trim() + '/')('playwright');
const b = await chromium.launch({ args: ['--no-sandbox', '--allow-file-access-from-files'] });
const kuyruk = [], bekleyen = []; let bitti = false;
const al = () => kuyruk.length ? Promise.resolve(kuyruk.shift()) : bitti ? Promise.resolve(null) : new Promise(r => bekleyen.push(r));
async function isci() {
  for (let is; (is = await al());) {
    const [no, adres, cikti] = is, p = await b.newPage(); let js = null; p.on('pageerror', e => { js = 'sayfa betiği: ' + e.message; });
    try {
      await p.goto(adres, { waitUntil: 'load', timeout: 120000 });
      for (let i = 0; !await p.evaluate('!!window.RAPOR'); i++) { if (js || i > 600) throw new Error(js || 'sayfa hazır olmadı'); await new Promise(r => setTimeout(r, 100)); }
      const rapor = await p.evaluate('window.RAPOR');
      await p.pdf({ path: cikti, preferCSSPageSize: true, printBackground: true, timeout: 120000 });
      console.log(JSON.stringify({ no, rapor }));
    } catch (e) { console.log(JSON.stringify({ no, hata: String(e).split('\n')[0] })); }
    await p.close().catch(() => 0);
  }
}
console.log('READY');
const isler = [isci(), isci()];
for await (const s of rl.createInterface({ input: process.stdin })) {
  const is = s.split('\t'); bekleyen.length ? bekleyen.shift()(is) : kuyruk.push(is);
}
bitti = true; bekleyen.splice(0).forEach(r => r(null));
await Promise.all(isler); await b.close();
