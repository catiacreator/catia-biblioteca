// Exporta cada slide a 1080x1350 e faz uma folha de pré-visualização por estilo.
// Uso: node exportar.js [preview|export]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const MODO = process.argv[2] || 'preview';
const ESTILOS = process.argv[3] ? process.argv.slice(3) : ['editorial', 'so-texto', 'colagem'];

(async () => {
  const browser = await chromium.launch();
  for (const e of ESTILOS) {
    const scale = MODO === 'export' ? 1080 / 420 : 1;
    const page = await browser.newPage({ viewport: { width: 420, height: 525 }, deviceScaleFactor: scale });
    await page.goto('file://' + path.join(__dirname, e + '.html'), { waitUntil: 'networkidle' });
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(1200);
    await page.evaluate(() => {
      document.querySelectorAll('.ig-header,.ig-dots,.ig-actions,.ig-caption').forEach(el => el.style.display = 'none');
      document.querySelector('.ig-frame').style.cssText = 'width:420px;height:525px;border-radius:0;box-shadow:none;overflow:hidden;margin:0;';
      document.body.style.cssText = 'padding:0;margin:0;display:block;overflow:hidden;';
    });
    const out = path.join(__dirname, MODO === 'export' ? e : 'preview-' + e);
    fs.mkdirSync(out, { recursive: true });
    const TOTAL = await page.evaluate(() => document.querySelectorAll('.slide').length);
    for (let i = 0; i < TOTAL; i++) {
      await page.evaluate(i => {
        const t = document.querySelector('.carousel-track');
        t.style.transition = 'none'; t.style.transform = `translateX(${-i * 420}px)`;
      }, i);
      await page.waitForTimeout(150);
      await page.screenshot({ path: path.join(out, String(i + 1).padStart(2, '0') + '.png'), clip: { x: 0, y: 0, width: 420, height: 525 } });
    }
    await page.close();
    console.log('ok', e);
  }
  await browser.close();
})();
