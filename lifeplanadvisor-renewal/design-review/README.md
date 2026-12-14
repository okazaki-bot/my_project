# デザイン見直し 案A「信頼感・すっきり」（2026-12-14 本番反映）

- 案の比較: Claudeキャンバス「協会サイト デザイン見直し案」 https://claude.ai/artifact/CNqMjzsYuoZ5SMCuMcUKiu
- 実装: `theme-main/css/theme-a.css`（最後に読み込む上書きCSS）＋ 既存CSSの色の一括置換
  - #2c74c4 / #2772c7 → #1f3a5f（紺）、#185293 → #16293f、#e8f1f8 → #f4f7fa、#e56330 → #e8541e、#d5d5d5 → #e3e8ee
- フォント: Noto Sans JP（Google Fonts、header.php で読み込み）。本文は太さ400、PC本文15px
- 元に戻す: サーバーの ~/backup-renewal-20261214/theme-main-before-design-a.tar.gz を展開
- 画像のまま残っているもの: トップの見出し「人生とお金のことを…」、三大支出アイコン（水色・ピンク・緑）、日本地図
