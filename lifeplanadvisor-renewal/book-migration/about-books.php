<?php
global $wpdb;
$c = get_post_field( 'post_content', 82, 'raw' );
$n = preg_replace( '#<ul class="book_list">.*?</ul>#s', '[lpa_books]', $c, 1, $cnt );
if ( $cnt !== 1 ) { echo "pattern not found\n"; return; }
$wpdb->update( $wpdb->posts, array( 'post_content' => $n ), array( 'ID' => 82 ) );
clean_post_cache( 82 );
echo "replaced; length ", strlen( $c ), " -> ", strlen( $n ), "\n";
