# 住宅ローンセミナー 毎月の金利スライド更新手順

マネーセミナー開催の **7日前** に、住宅ローンセミナーの18枚目・45枚目を最新の金利に更新する。
定期タスク `loan-seminar-rate-update`（毎日8:30）がこの手順書を読んで実行する。

## 0. 実行するか判定
1. Googleカレンダー（primary）で、今日から14日先までのタイトルに「マネーセミナー」を含む予定を探す。
   - 「女性のためのマネーセミナー」「シングル女性のための〜」「打ち合わせ」「ミーティング」は**除外**。
   - 終日予定・時間指定予定どちらも対象（例：「マネーセミナー」「マネーセミナー（既存客セミナー兼）」）。
2. 開催日 − 今日 が **7日以下かつ1日以上** で、`state.json` の `done` にその開催日が無ければ実行。それ以外は「対象なし」で終了（何も変更しない）。
   - アプリが閉じていて7日前ちょうどに動けなかった場合も、6日前〜前日に追いつきで実行される。

## 1. 対象ファイル
`/Users/okazakimitsuruakira/Library/CloudStorage/GoogleDrive-okazaki@helplife.jp/共有ドライブ/ライフプランアドバイザー協会/セミナー関連/マネーセミナー2026/`
の中で、ファイル名が `住宅ローンセミナー` で始まる .pptx のうち **更新日時が最新のもの**（「借り換えセミナー」は除外）。
作業前に18枚目に「変動金利」、45枚目に「三菱UFJ銀行」の文字があることを確認し、無ければ構成が変わったと判断して**変更せず報告**する。

## 2. 撮影（ユーザーのChrome＝claude-in-chrome を使う）
headless puppeteer はUA偽装が拒否されるので使わない。Chromeで開き、`computer` の `zoom`（save_to_disk: true）で範囲を撮影する。保存先は `loan-seminar-2026/assets/monthly/YYYY-MM/`（YYYY-MMは開催月）。

### 45枚目：三菱UFJ銀行
URL: https://www.bk.mufg.jp/kariru/jutaku/lp/mutb/index.html
- 「新規お借り入れの金利」の table[0]〜[2] を使う（ページ内 `document.querySelectorAll('table')`）。
  - `mufg_hendo.png` = table[0] の rows[1]（変動金利）
  - `mufg_kotei.png` = table[1] の rows[1〜3]（固定3年・10年・20年）
  - `mufg_zenkikan.png` = table[2] の rows[2〜4]（全期間固定26〜30／31〜35／36〜40年）
- JSで対象テーブルを `scrollIntoView` → 行の getBoundingClientRect の範囲（left, top, right, bottom）を取り、その範囲を zoom。
- ページ上の「YYYY年M月D日現在」を確認し、見出しに使う月（M月）を決める。

### 18枚目：モゲチェック 変動金利ランキング
URL: https://mogecheck.jp/mortgage-ranking/purchase/floating
- 「金利ランキング 1位 2位…」で始まる table（class `table-fixed`）を探す。
- 行 rows[0]（金利ランキング）〜 rows[6]（詳細情報）、横は親要素 `.wrap` の left〜right（約1000px、1〜6位が写る幅）。
- **固定ヘッダーが被らないよう**、scrollIntoView の後 `window.scrollBy(0,-150)` してから座標を取り直す。マウスカーソルは表の外（例: (100,700)）へ hover しておく。
- 保存名 `mogecheck_hendo_rank.png`。

撮影後、画像を Read で目視確認（ヘッダー被り・切れ・カーソル写り込みが無いか）。不良なら撮り直す。

## 3. 差し替え
```
cd /Users/okazakimitsuruakira/Documents/my_project/loan-seminar-2026
python3 tools/update_monthly_rates.py "<対象pptx>" --month YYYY年M月 \
  --mufg assets/monthly/YYYY-MM/mufg_hendo.png assets/monthly/YYYY-MM/mufg_kotei.png assets/monthly/YYYY-MM/mufg_zenkikan.png \
  --rank assets/monthly/YYYY-MM/mogecheck_hendo_rank.png
```
- 上書き前に `backup/` へ自動退避される。
- 45枚目の見出しは「三菱UFJ銀行　YYYY年M月金利」になる（M = MUFGページの「現在」日付の月）。

## 4. 確認
対象pptxをscratchpadへコピーし `soffice --headless --convert-to pdf` → `pdftoppm -f 18 -l 18` と `-f 45 -l 45` でPNG化して目視確認（はみ出し・重なりが無いか）。

## 5. 18枚目の小見出し（テキスト ボックス 7）
現在の文言を読み、最新の金利動向（日銀会合の結果・利上げ観測、変動金利の動き）とずれていないか WebSearch で確認する。
- **ずれていれば書き換える**（元の小見出しと同じくらいの長さ＝1行に収まる30字前後。runs[0] に入れて残りの run は削除）。
- 書き換えた場合は新旧の文言と根拠を報告する。
- 判断がつかない場合は書き換えずに、提案文を報告する。

## 6. 記録と報告
- `state.json` の `done` に開催日（YYYY-MM-DD）を追加。
- 報告：開催日、対象ファイル、MUFGの主な金利（変動・固定10年・全期間31〜35年）と前月からの変化、モゲチェック1〜6位の銀行と金利、小見出しの扱い、バックアップ名。
- 失敗（Chrome未接続・サイト構成変更など）の場合は、pptxを変更せず理由を報告。`done` には追加しない（翌日に再試行される）。
