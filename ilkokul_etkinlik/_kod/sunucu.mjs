// bas.py'nin açık tuttuğu tek tarayıcı: satır başına "html-adresi<TAB>pdf-yolu" okur, OK ya da ERR yazar.
import { createRequire } from 'module';
import { execSync } from 'child_process';
import rl from 'readline';
const kok = execSync('npm root -g').toString().trim();
const { chromium } = createRequire(kok + '/')('playwright');
const b = await chromium.launch({ args: ['--no-sandbox', '--allow-file-access-from-files'] });
console.log('READY');
for await (const satir of rl.createInterface({ input: process.stdin })) {
  const [adres, cikti] = satir.split('\t');
  const p = await b.newPage();
  try {
    await p.goto(adres, { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready.then(() => 1));
    await p.pdf({ path: cikti, preferCSSPageSize: true, printBackground: true });
    console.log('OK');
  } catch (e) { console.log('ERR ' + String(e).split('\n')[0]); }
  await p.close();
}
await b.close();
