// SVG listesini 1000 px genişlikte PNG'ye çizer: node svg_ciz.js liste.json klasör
const fs = require('fs'), path = require('path'), { chromium } = require('playwright');
(async () => {
  const l = JSON.parse(fs.readFileSync(process.argv[2])), b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  let i = 0;
  await Promise.all([0, 1, 2, 3].map(async () => {
    const p = await b.newPage({ viewport: { width: 1000, height: 800 } });
    while (i < l.length) {
      const n = i++;
      try {
        await p.goto('file://' + encodeURI(l[n]));
        const [w, h] = await p.evaluate(() => { const s = document.documentElement, v = s.viewBox.baseVal; return v && v.width ? [v.width, v.height] : [s.width.baseVal.value, s.height.baseVal.value]; });
        await p.evaluate(h => { const s = document.documentElement; if (!s.hasAttribute('viewBox')) s.setAttribute('viewBox', `0 0 ${s.width.baseVal.value} ${s.height.baseVal.value}`); s.removeAttribute('style'); s.setAttribute('width', 1000); s.setAttribute('height', h); }, Math.round(1000 * h / w));
        await p.setViewportSize({ width: 1000, height: Math.round(1000 * h / w) });
        await p.screenshot({ path: path.join(process.argv[3], n + '.png') });
      } catch (e) { console.error(l[n], e.message); }
    }
  }));
  await b.close();
})();
