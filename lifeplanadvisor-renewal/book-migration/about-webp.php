<?php
global $wpdb;
$c = get_post_field( 'post_content', 82, 'raw' );
$n = preg_replace( '#\[tpl_url\]/img/about/(event0[1-3]_img)\.jpg#', '[tpl_url]/img/about/$1.webp', $c, -1, $cnt );
if ( $cnt !== 3 ) { echo "count $cnt, abort\n"; return; }
$wpdb->update( $wpdb->posts, array( 'post_content' => $n ), array( 'ID' => 82 ) );
clean_post_cache( 82 );
echo "about event images -> webp ($cnt)\n";
