// 住宅ローンシミュレーター（本番サイト）でギャップの比較表を作りスクショを撮る
const puppeteer = require('puppeteer-core');
const OUT = process.argv[2];
(async () => {
  const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
  const p = await b.newPage();
  await p.setViewport({ width: 1100, height: 900, deviceScaleFactor: 2 });
  await p.goto('https://loan-calc.lifeplanadvisor.or.jp/', { waitUntil: 'networkidle0' });
  const info = await p.evaluate(() => {
    const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
    const set = (id, v) => { $('#' + id).value = v; };
    for (const L of ['A', 'B']) { set('principal' + L, 3500); set('years' + L, 35); set('bonus' + L, 0); set('ratetype' + L, 'step'); }
    // プランA：3.0%で計画
    $('#ratesA .r-pct').value = 3.0;
    // プランB：変動金利（想定）＋5年・125%ルール
    $('#ratesB .r-pct').value = 1.39;
    for (const [y, r] of [[2, 1.8], [3, 2.4], [6, 3.0], [11, 3.5]]) {
      $('.add-rate[data-plan="B"]').click();
      const row = $$('#ratesB .rate-row').at(-1);
      row.querySelector('.r-from').value = y; row.querySelector('.r-pct').value = r;
    }
    $('#rule5B').checked = true; $('#rule125B').checked = true;
    $('#rule5A').checked = false;
    $$('#prepsA .prep-row, #prepsB .prep-row').forEach((r) => r.remove());
    $('#principalA').dispatchEvent(new Event('input', { bubbles: true }));
    // 表示を1〜11年目に絞る（スライド用）
    $$('#compare table.cmp tbody tr').forEach((tr, i) => { if (i >= 11) tr.style.display = 'none'; });
    const rows = $$('#compare table.cmp tbody tr').slice(0, 11).map((tr) => tr.innerText.replace(/\s+/g, ' '));
    return { head: $('#compare table.cmp-head').innerText.replace(/\s+/g, ' '), rows };
  });
  console.log(JSON.stringify(info, null, 1));
  const el = await p.$('#compare .cmp-wrap');
  await el.screenshot({ path: OUT });
  await b.close();
})();
