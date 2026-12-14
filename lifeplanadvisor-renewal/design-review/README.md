# デザイン見直し 案A「信頼感・すっきり」（2026-12-14 本番反映）

- 案の比較: Claudeキャンバス「協会サイト デザイン見直し案」 https://claude.ai/artifact/CNqMjzsYuoZ5SMCuMcUKiu
- 実装: `theme-main/css/theme-a.css`（最後に読み込む上書きCSS）＋ 既存CSSの色の一括置換
  - #2c74c4 / #2772c7 → #1f3a5f（紺）、#185293 → #16293f、#e8f1f8 → #f4f7fa、#e56330 → #e8541e、#d5d5d5 → #e3e8ee
- フォント: Noto Sans JP（Google Fonts、header.php で読み込み）。本文は太さ400、PC本文15px
- 元に戻す: サーバーの ~/backup-renewal-20261214/theme-main-before-design-a.tar.gz を展開
- 画像のまま残っているもの: トップの見出し「人生とお金のことを…」、三大支出アイコン（水色・ピンク・緑）、日本地図

## トップページ作り直し（2026-12-14 本番反映）
- ヒーローを文字の見出し＋右側の写真（3枚がゆっくり切り替わる）＋2つのボタン＋数字（加盟店数・アドバイザー数・相談無料）に変更
- 三大支出を写真カードに、各見出しに英字ラベル（FOR YOU / ADVISOR / LIFE PLAN / ABOUT / VOICE / NEWS）
- 「ライフプランとは」を紺の帯に。お客様の声はトップ・お客様の声ページとも引用符付きカード
- 新しく書いた見出し: 「人生の三大支出、いっしょに考えます」、ボタン「お近くのアドバイザーを探す」
- 戻す: サーバー ~/backup-renewal-20261214/theme-main-before-top-renewal.tar.gz
- 注意: お客様の声ページの本文に全角スペースが混ざっており、grid/flex にすると崩れるため float の2列で組んでいる
