<?php
global $wpdb;
$c = get_post_field( 'post_content', 82, 'raw' );
$n = preg_replace( '/著書に『32歳まで.*?がある。/us', '著書に『図解 50歳からでも間に合う かんたん資産運用術』『定年までに知らないとヤバイお金の話【最新版】』『〈図解〉知らないとヤバイお金の話』（以上、彩図社）、『住宅ローンの相談を銀行にしてはいけません』（総合法令出版）などがある。', $c, 1, $cnt );
if ( $cnt !== 1 ) { echo "count $cnt, abort\n"; return; }
$wpdb->update( $wpdb->posts, array( 'post_content' => $n ), array( 'ID' => 82 ) );
clean_post_cache( 82 );
echo "about profile books updated\n";
