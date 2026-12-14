<?php
/**
 * アドバイザー紹介（2026-12 リニューアル）
 *
 * 管理画面の「会員企業」に会社を、「アドバイザー」に担当者を1人ずつ登録する。
 * アドバイザーは所属会社を選び、写真は「アイキャッチ画像」に入れる。
 * 非表示にしたいときは「下書き」に戻す。並び順は「順序」の数字（小さい順）。
 */

if ( ! defined( 'ABSPATH' ) ) exit;

// エリア（並び順もこの順）
function lpa_advisor_areas() {
	return array(
		'hokkaido' => '北海道エリア',
		'touhoku'  => '東北エリア',
		'kanto'    => '関東エリア',
		'chubu'    => '中部エリア',
		'kinki'    => '近畿エリア',
		'chugoku'  => '中国エリア',
		'shikoku'  => '四国エリア',
		'kyushu'   => '九州・沖縄エリア',
	);
}

add_action( 'init', function () {
	register_post_type( 'lpa_company', array(
		'labels' => array(
			'name'          => '会員企業',
			'singular_name' => '会員企業',
			'add_new'       => '新規追加',
			'add_new_item'  => '会員企業を追加',
			'edit_item'     => '会員企業を編集',
			'all_items'     => '会員企業一覧',
			'search_items'  => '会員企業を検索',
		),
		'public'       => false,
		'show_ui'      => true,
		'show_in_menu' => true,
		'menu_position'=> 21,
		'menu_icon'    => 'dashicons-building',
		'supports'     => array( 'title', 'page-attributes' ),
		'hierarchical' => false,
	) );
	register_post_type( 'lpa_advisor', array(
		'labels' => array(
			'name'               => 'アドバイザー',
			'singular_name'      => 'アドバイザー',
			'add_new'            => '新規追加',
			'add_new_item'       => 'アドバイザーを追加',
			'edit_item'          => 'アドバイザーを編集',
			'all_items'          => 'アドバイザー一覧',
			'search_items'       => 'アドバイザーを検索',
			'featured_image'     => '顔写真',
			'set_featured_image' => '顔写真を設定',
		),
		'public'       => false,
		'show_ui'      => true,
		'show_in_menu' => true,
		'menu_position'=> 22,
		'menu_icon'    => 'dashicons-groups',
		'supports'     => array( 'title', 'thumbnail', 'page-attributes' ),
		'hierarchical' => false,
	) );
} );

// タイトル欄の案内文
add_filter( 'enter_title_here', function ( $text, $post ) {
	if ( $post->post_type === 'lpa_company' ) return '会社名（例：株式会社○○工務店）';
	if ( $post->post_type === 'lpa_advisor' ) return '氏名（例：岡崎 充輝）';
	return $text;
}, 10, 2 );

add_action( 'acf/init', function () {
	if ( ! function_exists( 'acf_add_local_field_group' ) ) return;

	acf_add_local_field_group( array(
		'key'    => 'group_lpa_company',
		'title'  => '会社情報',
		'fields' => array(
			array( 'key' => 'field_lpa_co_area', 'label' => 'エリア', 'name' => 'area', 'type' => 'select',
				'choices' => lpa_advisor_areas(), 'required' => 1, 'return_format' => 'value' ),
			array( 'key' => 'field_lpa_co_address', 'label' => '住所', 'name' => 'address', 'type' => 'text',
				'placeholder' => '〒000-0000 ○○県○○市…' ),
			array( 'key' => 'field_lpa_co_map', 'label' => 'GoogleマップのURL', 'name' => 'map_url', 'type' => 'url',
				'instructions' => '空欄なら住所から自動で地図リンクを作ります。' ),
			array( 'key' => 'field_lpa_co_tel', 'label' => '電話番号', 'name' => 'tel', 'type' => 'text' ),
			array( 'key' => 'field_lpa_co_free', 'label' => 'フリーダイヤル', 'name' => 'freedial', 'type' => 'text' ),
			array( 'key' => 'field_lpa_co_fax', 'label' => 'FAX', 'name' => 'fax', 'type' => 'text' ),
			array( 'key' => 'field_lpa_co_mail', 'label' => 'メールアドレス', 'name' => 'email', 'type' => 'email' ),
			array( 'key' => 'field_lpa_co_url', 'label' => 'ホームページURL', 'name' => 'url', 'type' => 'url' ),
		),
		'location' => array( array( array( 'param' => 'post_type', 'operator' => '==', 'value' => 'lpa_company' ) ) ),
		'instructions' => '',
		'hide_on_screen' => array( 'the_content' ),
	) );

	acf_add_local_field_group( array(
		'key'    => 'group_lpa_advisor',
		'title'  => 'アドバイザー情報',
		'fields' => array(
			array( 'key' => 'field_lpa_ad_company', 'label' => '所属会社', 'name' => 'company', 'type' => 'post_object',
				'post_type' => array( 'lpa_company' ), 'post_status' => array( 'publish', 'draft' ),
				'return_format' => 'id', 'required' => 1, 'ui' => 1 ),
			array( 'key' => 'field_lpa_ad_kana', 'label' => 'ふりがな', 'name' => 'kana', 'type' => 'text',
				'placeholder' => 'おかざき みつき' ),
			array( 'key' => 'field_lpa_ad_catch', 'label' => '見出し（ひとこと）', 'name' => 'catch', 'type' => 'text',
				'placeholder' => '例：ライフプランから始まる家づくり' ),
			array( 'key' => 'field_lpa_ad_body', 'label' => '紹介文', 'name' => 'body', 'type' => 'textarea',
				'rows' => 5, 'new_lines' => 'br' ),
		),
		'location' => array( array( array( 'param' => 'post_type', 'operator' => '==', 'value' => 'lpa_advisor' ) ) ),
	) );
} );

// 管理画面の一覧に列を追加
add_filter( 'manage_lpa_company_posts_columns', function ( $cols ) {
	$cols['lpa_area']  = 'エリア';
	$cols['lpa_count'] = 'アドバイザー数';
	$cols['lpa_order'] = '順序';
	return $cols;
} );
add_action( 'manage_lpa_company_posts_custom_column', function ( $col, $id ) {
	$areas = lpa_advisor_areas();
	if ( $col === 'lpa_area' ) { $a = get_post_meta( $id, 'area', true ); echo esc_html( isset( $areas[ $a ] ) ? $areas[ $a ] : '' ); }
	if ( $col === 'lpa_count' ) echo (int) count( lpa_company_advisors( $id, array( 'publish' ) ) );
	if ( $col === 'lpa_order' ) echo (int) get_post_field( 'menu_order', $id );
}, 10, 2 );
add_filter( 'manage_lpa_advisor_posts_columns', function ( $cols ) {
	$new = array();
	foreach ( $cols as $k => $v ) {
		if ( $k === 'title' ) $new['lpa_photo'] = '写真';
		$new[ $k ] = $v;
		if ( $k === 'title' ) { $new['lpa_company'] = '所属会社'; $new['lpa_order'] = '順序'; }
	}
	return $new;
} );
add_action( 'manage_lpa_advisor_posts_custom_column', function ( $col, $id ) {
	if ( $col === 'lpa_photo' ) echo get_the_post_thumbnail( $id, array( 48, 48 ) );
	if ( $col === 'lpa_company' ) { $c = (int) get_post_meta( $id, 'company', true ); echo $c ? esc_html( get_the_title( $c ) ) : ''; }
	if ( $col === 'lpa_order' ) echo (int) get_post_field( 'menu_order', $id );
}, 10, 2 );

// 管理画面の一覧は「順序」順
add_action( 'pre_get_posts', function ( $q ) {
	if ( is_admin() && $q->is_main_query() && in_array( $q->get( 'post_type' ), array( 'lpa_company', 'lpa_advisor' ), true ) && ! $q->get( 'orderby' ) ) {
		$q->set( 'orderby', array( 'menu_order' => 'ASC', 'title' => 'ASC' ) );
	}
} );

// 会社に所属するアドバイザー
function lpa_company_advisors( $company_id, $status = array( 'publish' ) ) {
	return get_posts( array(
		'post_type'      => 'lpa_advisor',
		'post_status'    => $status,
		'posts_per_page' => -1,
		'meta_key'       => 'company',
		'meta_value'     => (int) $company_id,
		'orderby'        => array( 'menu_order' => 'ASC', 'ID' => 'ASC' ),
	) );
}

// エリアごとの公開中の会社（アドバイザーが1人以上いる会社のみ）
function lpa_companies_by_area() {
	$out = array();
	foreach ( lpa_advisor_areas() as $slug => $label ) $out[ $slug ] = array();
	$companies = get_posts( array(
		'post_type'      => 'lpa_company',
		'post_status'    => 'publish',
		'posts_per_page' => -1,
		'orderby'        => array( 'menu_order' => 'ASC', 'ID' => 'ASC' ),
	) );
	foreach ( $companies as $c ) {
		$area = get_post_meta( $c->ID, 'area', true );
		if ( ! isset( $out[ $area ] ) ) continue;
		$advisors = lpa_company_advisors( $c->ID );
		if ( ! $advisors ) continue;
		$out[ $area ][] = array( 'company' => $c, 'advisors' => $advisors );
	}
	return array_filter( $out );
}

// 電話番号（スマホでタップ発信）
function lpa_tel_html( $tel ) {
	$digits = preg_replace( '/[^0-9]/', '', $tel );
	return '<a class="link_color01" href="tel:' . esc_attr( $digits ) . '">' . esc_html( $tel ) . '</a>';
}

/** 公開中の会員企業数とアドバイザー数（トップの地図に表示） */
function lpa_advisor_counts() {
	$companies = 0;
	$advisors  = 0;
	foreach ( lpa_companies_by_area() as $list ) {
		foreach ( $list as $row ) {
			$companies++;
			$advisors += count( $row['advisors'] );
		}
	}
	return array( $companies, $advisors );
}
