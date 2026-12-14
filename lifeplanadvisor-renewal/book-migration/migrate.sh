#!/bin/bash
# usage: migrate.sh <php-bin>  (run in WP root; covers in ~/book-covers/)

WP="$1 /usr/bin/wp"
if [ "$($WP post list --post_type=lpa_book --post_status=any --format=count 2>/dev/null)" != "0" ]; then echo "lpa_book already exists, abort"; exit 1; fi
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='図解 50歳からでも間に合う かんたん資産運用術' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784801306561 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '彩図社' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20230328 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
$WP media import ~/book-covers/9784801306561.jpg --post_id=$ID --featured_image --title='図解 50歳からでも間に合う かんたん資産運用術' --porcelain >/dev/null 2>&1
echo "$ID 図解 50歳からでも間に合う かんたん資産運用術"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='定年までに知らないとヤバイお金の話【最新版】' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784801305953 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '彩図社' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20220427 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
$WP media import ~/book-covers/9784801305953.jpg --post_id=$ID --featured_image --title='定年までに知らないとヤバイお金の話【最新版】' --porcelain >/dev/null 2>&1
echo "$ID 定年までに知らないとヤバイお金の話【最新版】"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='〈図解〉知らないとヤバイお金の話' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784801304239 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '彩図社' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20200101 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
echo "$ID 〈図解〉知らないとヤバイお金の話"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='32歳までに知らないとヤバイお金の話' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784801302068 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '彩図社' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20170215 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
echo "$ID 32歳までに知らないとヤバイお金の話"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='【図解】定年までに知らないとヤバイお金の話' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784801301979 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '彩図社' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20161227 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
$WP media import wp-content/themes/main/img/about/book03_img.png --post_id=$ID --featured_image --title='【図解】定年までに知らないとヤバイお金の話' --porcelain >/dev/null 2>&1
echo "$ID 【図解】定年までに知らないとヤバイお金の話"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='気を抜くと誰もが貧乏になる時代の「お金」の基礎力' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784861998799 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '三才ブックス' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20161101 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
$WP media import wp-content/themes/main/img/about/book09_img.png --post_id=$ID --featured_image --title='気を抜くと誰もが貧乏になる時代の「お金」の基礎力' --porcelain >/dev/null 2>&1
echo "$ID 気を抜くと誰もが貧乏になる時代の「お金」の基礎力"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='必ず知っておきたい お金の貯め方・使い方' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784791624607 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '西東社' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20161001 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
$WP media import wp-content/themes/main/img/about/book01_img.png --post_id=$ID --featured_image --title='必ず知っておきたい お金の貯め方・使い方' --porcelain >/dev/null 2>&1
echo "$ID 必ず知っておきたい お金の貯め方・使い方"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='これからかかるお金で困らない本' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784534052568 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '日本実業出版社' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20150201 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
$WP media import wp-content/themes/main/img/about/book06_img.png --post_id=$ID --featured_image --title='これからかかるお金で困らない本' --porcelain >/dev/null 2>&1
echo "$ID これからかかるお金で困らない本"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='知らないとヤバイシングルのためのお金の話' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784883929979 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '彩図社' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20140527 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
$WP media import ~/book-covers/9784883929979.jpg --post_id=$ID --featured_image --title='知らないとヤバイシングルのためのお金の話' --porcelain >/dev/null 2>&1
echo "$ID 知らないとヤバイシングルのためのお金の話"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='知らないとヤバイ生命保険の話' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784883928897 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '彩図社' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20121101 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
$WP media import ~/book-covers/9784883928897.jpg --post_id=$ID --featured_image --title='知らないとヤバイ生命保険の話' --porcelain >/dev/null 2>&1
echo "$ID 知らないとヤバイ生命保険の話"
ID=$($WP post create --post_type=lpa_book --post_status=publish --post_title='住宅ローンの相談を銀行にしてはいけません' --porcelain 2>/dev/null)
$WP post meta update $ID isbn 9784862802699 >/dev/null 2>&1; $WP post meta update $ID _isbn field_lpa_bk_isbn >/dev/null 2>&1
$WP post meta update $ID publisher '総合法令出版' >/dev/null 2>&1; $WP post meta update $ID _publisher field_lpa_bk_publisher >/dev/null 2>&1
$WP post meta update $ID pubdate 20110901 >/dev/null 2>&1; $WP post meta update $ID _pubdate field_lpa_bk_pubdate >/dev/null 2>&1
$WP post meta update $ID show_top 1 >/dev/null 2>&1; $WP post meta update $ID _show_top field_lpa_bk_top >/dev/null 2>&1
$WP media import wp-content/themes/main/img/about/book07_img.png --post_id=$ID --featured_image --title='住宅ローンの相談を銀行にしてはいけません' --porcelain >/dev/null 2>&1
echo "$ID 住宅ローンの相談を銀行にしてはいけません"
