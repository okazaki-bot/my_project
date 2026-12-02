// 住宅ローンシミュレーター本番サイトで「注意（返済額の中身）」「ギャップで繰り上げ返済」の表を撮る
// usage: node shot_loan_calc2.js <outdir>   （puppeteer-core が入ったディレクトリで実行）
const puppeteer = require('puppeteer-core');
const OUT = process.argv[2];
const PATH_B = [[2, 1.8], [3, 2.4], [6, 3.0], [11, 3.5]];

async function setup(p, { aRates, aRule5, bPrep }) {
  return p.evaluate((aRates, aRule5, bPrep, PATH_B) => {
    const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
    for (const L of ['A', 'B']) {
      $('#principal' + L).value = 3500; $('#years' + L).value = 35; $('#bonus' + L).value = 0; $('#ratetype' + L).value = 'step';
      $$('#rates' + L + ' .rate-row').slice(1).forEach((r) => r.remove());
      $$('#preps' + L + ' .prep-row').forEach((r) => r.remove());
    }
    const fill = (L, first, steps) => {
      $('#rates' + L + ' .r-pct').value = first;
      for (const [y, r] of steps) {
        $('.add-rate[data-plan="' + L + '"]').click();
        const row = $$('#rates' + L + ' .rate-row').at(-1);
        row.querySelector('.r-from').value = y; row.querySelector('.r-pct').value = r;
      }
    };
    fill('A', aRates[0], aRates[1]);
    fill('B', 1.39, PATH_B);
    $('#rule5A').checked = aRule5; $('#rule125A').checked = true;
    $('#rule5B').checked = true; $('#rule125B').checked = true;
    if (bPrep) {
      $('.add-prep[data-plan="B"]').click();
      const row = $$('#prepsB .prep-row').at(-1);
      row.querySelector('.p-year').value = bPrep.y; row.querySelector('.p-month').value = bPrep.m;
      row.querySelector('.p-amount').value = bPrep.man; row.querySelector('.p-type').value = 'reduce';
    }
    $('#principalA').dispatchEvent(new Event('input', { bubbles: true }));
  }, aRates, aRule5, bPrep, PATH_B);
}

(async () => {
  const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
  const p = await b.newPage();
  await p.setViewport({ width: 1100, height: 900, deviceScaleFactor: 2 });
  await p.goto('https://loan-calc.lifeplanadvisor.or.jp/', { waitUntil: 'networkidle0' });

  // ① 注意：プランB（変動・5年ルール）の中身。比較表からプランAの列と月額差を隠し、1〜11年目
  await setup(p, { aRates: [3.0, []], aRule5: false, bPrep: null });
  let rows = await p.evaluate(() => {
    const $$ = (s) => [...document.querySelectorAll(s)];
    const t = document.querySelector('#compare table.cmp');
    t.querySelectorAll('.grp-a').forEach((e) => (e.style.display = 'none'));
    t.querySelector('thead tr:first-child th:last-child').style.display = 'none';
    $$('#compare table.cmp tbody tr').forEach((tr, i) => {
      const tds = [...tr.children];
      tds.slice(1, 6).forEach((td) => (td.style.display = 'none'));
      tds.at(-1).style.display = 'none';
      if (i >= 11) tr.style.display = 'none';
    });
    t.style.width = 'auto';
    return $$('#compare table.cmp tbody tr').slice(0, 11).map((tr) => tr.innerText.replace(/\s+/g, ' '));
  });
  console.log('注意', JSON.stringify(rows, null, 1));
  await (await p.$('#compare table.cmp')).screenshot({ path: OUT + '/loan-calc_注意_返済額の中身.png' });

  // ② 繰り上げ返済：A＝変動・何もしない／B＝変動＋5年目12ヶ月目に176.454万円（返済額軽減型）
  await p.reload({ waitUntil: 'networkidle0' });
  await setup(p, { aRates: [1.39, PATH_B], aRule5: true, bPrep: { y: 5, m: 12, man: 176.454 } });
  rows = await p.evaluate(() => {
    const $$ = (s) => [...document.querySelectorAll(s)];
    $$('#compare table.cmp tbody tr').forEach((tr, i) => { if (i >= 12) tr.style.display = 'none'; });
    return $$('#compare table.cmp tbody tr').slice(0, 12).map((tr) => tr.innerText.replace(/\s+/g, ' '));
  });
  console.log('繰上', JSON.stringify(rows, null, 1));
  await (await p.$('#compare .cmp-wrap')).screenshot({ path: OUT + '/loan-calc_ギャップで繰り上げ返済.png' });
  await b.close();
})();
