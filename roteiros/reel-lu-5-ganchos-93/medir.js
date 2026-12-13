// Verifica as zonas seguras do Reels (360x640 = 1080x1920 / 3): topo 220, fundo 420, esquerda 60, direita 120 px reais.
// Mede cada letra visível (texto) e cada bloco de conteúdo (data-box) em vários momentos de cada cena. Fundos (data-bg) não contam.
const { chromium } = require('playwright'); const path = require('path');
const SAFE = { l: 20, t: 220 / 3, r: 360 - 40, b: 640 - 140 };
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 360, height: 640 } });
  await p.goto('file://' + path.join(__dirname, 'video.html'), { waitUntil: 'networkidle' }); await p.evaluate(() => document.fonts.ready);
  const total = await p.evaluate(() => window.TOTAL);
  let bad = 0; const seen = new Set();
  for (let t = 0; t < total; t += 0.1) {
    await p.evaluate(t => setT(t), t);
    const v = await p.evaluate(S => {
      const s = [...document.querySelectorAll('.sc')].find(x => x.style.visibility === 'visible'), out = [];
      const vis = e => { for (let o = e; o && o !== s.parentElement; o = o.parentElement) if (+getComputedStyle(o).opacity < .05) return false; return true; };
      const chk = (r, lab) => { const f = []; if (r.left < S.l - .5) f.push('esq ' + r.left.toFixed(0)); if (r.right > S.r + .5) f.push('dir ' + r.right.toFixed(0)); if (r.top < S.t - .5) f.push('topo ' + r.top.toFixed(0)); if (r.bottom > S.b + .5) f.push('fundo ' + r.bottom.toFixed(0)); if (f.length) out.push(lab + ' → ' + f.join(', ')); };
      s.querySelectorAll('[data-box]').forEach(b => { if (!b.closest('[data-bg]') && vis(b)) chk(b.getBoundingClientRect(), '[bloco] ' + b.textContent.trim().slice(0, 20)); });
      const w = document.createTreeWalker(s, NodeFilter.SHOW_TEXT); let n;
      while (n = w.nextNode()) { const e = n.parentElement; if (!n.textContent.trim() || e.closest('[data-bg]') || e.closest('[data-box]') || !vis(e)) continue;
        const rg = document.createRange(); rg.selectNodeContents(n); for (const r of rg.getClientRects()) if (r.width) chk(r, n.textContent.trim().slice(0, 24)); }
      return out;
    }, SAFE);
    for (const x of v) { const key = x.split(' → ')[0]; if (!seen.has(key)) { seen.add(key); bad++; console.log(`${t.toFixed(1)}s  ${x}`); } }
  }
  console.log(bad ? `${bad} elementos passam a zona segura` : 'tudo dentro da zona segura em todos os momentos');
  await b.close();
})();
