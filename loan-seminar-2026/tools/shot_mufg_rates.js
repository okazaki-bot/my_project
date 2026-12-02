// 三菱UFJ銀行（ネット住宅ローン・三菱UFJ信託銀行専用ページ）の新規金利表を撮影
// 住宅ローンセミナー 45枚目の3画像（変動／固定3・10・20年／全期間固定26〜40年）用
// 使い方: NODE_PATH=<puppeteer-coreのnode_modules> node shot_mufg_rates.js <出力ディレクトリ>
const puppeteer = require('puppeteer-core');
const OUT = process.argv[2];
(async () => {
  const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: 'new' });
  const p = await b.newPage();
  await p.setViewport({ width: 1280, height: 1000, deviceScaleFactor: 2.5 });
  await p.goto('https://www.bk.mufg.jp/kariru/jutaku/lp/mutb/index.html', { waitUntil: 'networkidle0' });
  // 新規お借り入れ: table0=変動, table1=固定期間選択, table2=全期間固定
  const specs = [
    { name: 'mufg_hendo.png', table: 0, rows: [1] },
    { name: 'mufg_kotei.png', table: 1, rows: [1, 2, 3] },
    { name: 'mufg_zenkikan.png', table: 2, rows: [2, 3, 4] },
  ];
  const info = await p.evaluate(() => {
    const t = document.body.innerText.match(/20\d\d年\d+月\d+日現在/);
    return { asof: t && t[0], tables: [...document.querySelectorAll('table')].slice(0, 3).map((x) => x.innerText.replace(/\s+/g, ' ')) };
  });
  console.log(JSON.stringify(info, null, 1));
  for (const s of specs) {
    const clip = await p.evaluate(({ table, rows }) => {
      const t = document.querySelectorAll('table')[table];
      t.scrollIntoView();
      const rs = rows.map((i) => t.rows[i].getBoundingClientRect());
      const x = Math.min(...rs.map((r) => r.left)), y = Math.min(...rs.map((r) => r.top));
      const r = Math.max(...rs.map((r) => r.right)), bt = Math.max(...rs.map((r) => r.bottom));
      return { x: x + window.scrollX, y: y + window.scrollY, width: r - x, height: bt - y };
    }, s);
    await p.screenshot({ path: `${OUT}/${s.name}`, clip, captureBeyondViewport: true });
    console.log(s.name, clip);
  }
  await b.close();
})();
