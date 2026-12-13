const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'slides'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 420, height: 525 }, deviceScaleFactor: 1080 / 420 });
  await p.goto('file://' + path.join(__dirname, 'index.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1500);
  console.log('fonts', await p.evaluate(() => [document.fonts.check('900 16px Inter'),document.fonts.check('italic 16px "Playfair Display"'),document.fonts.check('16px Caveat')]));
  await p.evaluate(() => {
    document.querySelectorAll('.ig-header,.ig-dots').forEach(e => e.style.display = 'none');
    document.querySelector('.ig-frame').style.cssText = 'width:420px;border-radius:0;box-shadow:none;margin:0';
    document.body.style.cssText = 'padding:0;margin:0;display:block;overflow:hidden';
  });
  const n = await p.evaluate(() => document.querySelectorAll('.slide').length);
  for (let i = 0; i < n; i++) {
    await p.evaluate(i => { const t = document.querySelector('.carousel-track'); t.style.transition = 'none'; t.style.transform = `translateX(${-i * 420}px)`; }, i);
    await p.waitForTimeout(150);
    await p.screenshot({ path: path.join(out, `${String(i + 1).padStart(2, '0')}.png`), clip: { x: 0, y: 0, width: 420, height: 525 } });
  }
  await b.close(); console.log('exportados', n);
})();
