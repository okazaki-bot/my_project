<?php
global $wpdb;
$c = get_post_field( 'post_content', 82, 'raw' );
$old = '<img class="mb_60" src="[tpl_url]/img/top/director_img.png" alt="代表理事 岡崎充輝">';
$new = '<img class="mb_60 director_photo" src="[tpl_url]/img/top/director.webp" width="560" height="700" alt="代表理事 岡崎充輝" loading="lazy">';
if ( substr_count( $c, $old ) !== 1 ) { echo "pattern count: ", substr_count( $c, $old ), "\n"; return; }
$wpdb->update( $wpdb->posts, array( 'post_content' => str_replace( $old, $new, $c ) ), array( 'ID' => 82 ) );
clean_post_cache( 82 );
echo "about director replaced\n";
