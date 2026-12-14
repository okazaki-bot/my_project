<?php
/**
 * 代表著書（カスタム投稿 lpa_book）
 * - 管理画面「書籍」で追加・編集。ISBNを入れるとAmazon商品ページへのリンクを自動生成
 * - 表紙はアイキャッチ（「表紙画像を設定」）。未設定なら書名入りのカードを表示
 * - 並び順は刊行日の新しい順。下書きにすると非表示
 * - 表示箇所: トップページの「代表著書」スライダー / 当協会についてページ（ショートコード [lpa_books]）
 */

add_action( 'init', function () {
	register_post_type( 'lpa_book', array(
		'labels'        => array(
			'name'                  => '書籍',
			'singular_name'         => '書籍',
			'add_new'               => '新規追加',
			'add_new_item'          => '書籍を追加',
			'edit_item'             => '書籍を編集',
			'all_items'             => '書籍一覧',
			'featured_image'        => '表紙画像',
			'set_featured_image'    => '表紙画像を設定',
			'remove_featured_image' => '表紙画像を削除',
			'use_featured_image'    => '表紙画像として使う',
		),
		'public'        => false,
		'show_ui'       => true,
		'show_in_menu'  => true,
		'menu_position' => 22,
		'menu_icon'     => 'dashicons-book',
		'supports'      => array( 'title', 'thumbnail' ),
	) );
} );

add_action( 'acf/init', function () {
	if ( ! function_exists( 'acf_add_local_field_group' ) ) {
		return;
	}
	acf_add_local_field_group( array(
		'key'      => 'group_lpa_book',
		'title'    => '書籍情報',
		'fields'   => array(
			array(
				'key'          => 'field_lpa_bk_isbn',
				'label'        => 'ISBN',
				'name'         => 'isbn',
				'type'         => 'text',
				'required'     => 1,
				'instructions' => '13桁（978から始まる番号）または10桁。ハイフンはあってもなくても構いません。Amazonへのリンクはこの番号から自動で作られます。',
			),
			array(
				'key'   => 'field_lpa_bk_publisher',
				'label' => '出版社',
				'name'  => 'publisher',
				'type'  => 'text',
			),
			array(
				'key'            => 'field_lpa_bk_pubdate',
				'label'          => '刊行日',
				'name'           => 'pubdate',
				'type'           => 'date_picker',
				'display_format' => 'Y年n月j日',
				'return_format'  => 'Ymd',
				'first_day'      => 0,
				'instructions'   => '一覧は刊行日の新しい順に並びます。日が分からなければ1日で構いません。',
			),
			array(
				'key'           => 'field_lpa_bk_top',
				'label'         => 'トップページに表示',
				'name'          => 'show_top',
				'type'          => 'true_false',
				'ui'            => 1,
				'default_value' => 1,
				'instructions'  => 'オフにすると「当協会について」ページにだけ表示します。',
			),
			array(
				'key'          => 'field_lpa_bk_url',
				'label'        => 'リンク先URL（任意）',
				'name'         => 'link_url',
				'type'         => 'url',
				'instructions' => '空欄ならISBNからAmazonの商品ページを自動で作ります。別のページに飛ばしたいときだけ入力してください。',
			),
		),
		'location' => array( array( array( 'param' => 'post_type', 'operator' => '==', 'value' => 'lpa_book' ) ) ),
		'position' => 'normal',
	) );
} );

/** ISBN-13 → ISBN-10（AmazonのdpはISBN-10で開く） */
function lpa_isbn10( $isbn ) {
	$isbn = strtoupper( preg_replace( '/[^0-9X]/i', '', (string) $isbn ) );
	if ( strlen( $isbn ) === 10 ) {
		return $isbn;
	}
	if ( strlen( $isbn ) !== 13 || substr( $isbn, 0, 3 ) !== '978' ) {
		return '';
	}
	$core = substr( $isbn, 3, 9 );
	$sum  = 0;
	for ( $i = 0; $i < 9; $i++ ) {
		$sum += (int) $core[ $i ] * ( 10 - $i );
	}
	$check = ( 11 - ( $sum % 11 ) ) % 11;
	return $core . ( $check === 10 ? 'X' : (string) $check );
}

function lpa_book_url( $post_id ) {
	$url = get_post_meta( $post_id, 'link_url', true );
	if ( $url ) {
		return $url;
	}
	$isbn10 = lpa_isbn10( get_post_meta( $post_id, 'isbn', true ) );
	return $isbn10 ? 'https://www.amazon.co.jp/dp/' . $isbn10 : '';
}

/** 公開中の書籍（刊行日の新しい順） */
function lpa_books( $top_only = false ) {
	$ids = get_posts( array(
		'post_type'      => 'lpa_book',
		'post_status'    => 'publish',
		'posts_per_page' => -1,
		'orderby'        => 'title',
		'order'          => 'ASC',
		'fields'         => 'ids',
		'no_found_rows'  => true,
	) );
	if ( $top_only ) {
		$ids = array_filter( $ids, function ( $id ) {
			$v = get_post_meta( $id, 'show_top', true );
			return $v === '' || (bool) $v;
		} );
	}
	// 刊行日の新しい順（刊行日が空の本は最後）
	usort( $ids, function ( $a, $b ) {
		return strcmp( (string) get_post_meta( $b, 'pubdate', true ), (string) get_post_meta( $a, 'pubdate', true ) );
	} );
	return array_values( $ids );
}

/** 表紙（img）。未設定なら書名入りのカード */
function lpa_book_cover( $post_id ) {
	$title = get_the_title( $post_id );
	if ( has_post_thumbnail( $post_id ) ) {
		$img = get_the_post_thumbnail( $post_id, 'full', array( 'alt' => esc_attr( $title ), 'loading' => 'lazy' ) );
		return preg_replace( '/\s(width|height|sizes|srcset)="[^"]*"/', '', $img );
	}
	return '<span class="book_nocover" role="img" aria-label="' . esc_attr( $title ) . '"><span>' . esc_html( $title ) . '</span></span>';
}

/** 当協会についてページ用 [lpa_books] */
add_shortcode( 'lpa_books', function () {
	$ids = lpa_books();
	if ( ! $ids ) {
		return '';
	}
	ob_start();
	echo '<ul class="book_list">';
	foreach ( $ids as $id ) {
		$url = lpa_book_url( $id );
		echo '<li><div>';
		echo lpa_book_cover( $id );
		echo '<b data-mh="title">' . esc_html( get_the_title( $id ) ) . '</b>';
		if ( $url ) {
			echo '<a href="' . esc_url( $url ) . '" class="link_button-nor" target="_blank" rel="noopener"><span>詳細を見る</span></a>';
		}
		echo '</div></li>';
	}
	echo '</ul>';
	return ob_get_clean();
} );

/* 管理画面の一覧に 表紙・ISBN・刊行日 を表示し、刊行日順に並べる */
add_filter( 'manage_lpa_book_posts_columns', function ( $cols ) {
	$new = array();
	foreach ( $cols as $k => $v ) {
		if ( $k === 'title' ) {
			$new['lpa_cover'] = '表紙';
		}
		$new[ $k ] = $v;
		if ( $k === 'title' ) {
			$new['lpa_isbn']    = 'ISBN';
			$new['lpa_pubdate'] = '刊行日';
			$new['lpa_top']     = 'トップ表示';
		}
	}
	unset( $new['date'] );
	return $new;
} );
add_action( 'manage_lpa_book_posts_custom_column', function ( $col, $id ) {
	if ( $col === 'lpa_cover' ) {
		echo has_post_thumbnail( $id ) ? get_the_post_thumbnail( $id, array( 40, 60 ), array( 'style' => 'width:40px;height:auto' ) ) : '<span style="color:#b32d2e">未設定</span>';
	} elseif ( $col === 'lpa_isbn' ) {
		echo esc_html( get_post_meta( $id, 'isbn', true ) );
	} elseif ( $col === 'lpa_pubdate' ) {
		$d = get_post_meta( $id, 'pubdate', true );
		echo $d ? esc_html( substr( $d, 0, 4 ) . '/' . (int) substr( $d, 4, 2 ) . '/' . (int) substr( $d, 6, 2 ) ) : '—';
	} elseif ( $col === 'lpa_top' ) {
		$v = get_post_meta( $id, 'show_top', true );
		echo ( $v === '' || $v ) ? '○' : '—';
	}
}, 10, 2 );
add_action( 'pre_get_posts', function ( $q ) {
	if ( is_admin() && $q->is_main_query() && $q->get( 'post_type' ) === 'lpa_book' && ! $q->get( 'orderby' ) ) {
		// 刊行日が未入力の本も一覧から消えないよう NOT EXISTS も含める
		$q->set( 'meta_query', array(
			'relation' => 'OR',
			'lpa_pd'   => array( 'key' => 'pubdate', 'compare' => 'EXISTS' ),
			array( 'key' => 'pubdate', 'compare' => 'NOT EXISTS' ),
		) );
		$q->set( 'orderby', array( 'lpa_pd' => 'DESC', 'title' => 'ASC' ) );
	}
} );
