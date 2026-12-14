<?php

// アイキャッチ画像を有効にする。
add_theme_support('post-thumbnails');
// アイキャッチ画像の表示の仕方を指定（切り抜き）
set_post_thumbnail_size(300, 300, false );

// カスタムヘッダー
add_theme_support( 'custom-header' );

//エディタスタイル
add_theme_support('editor-style');
add_editor_style('editor-style.css');
function custom_editor_settings( $initArray ){
	$initArray['body_class'] = 'editor-area';
	return $initArray;
}
add_filter( 'tiny_mce_before_init', 'custom_editor_settings' );

//画像に重ねる文字の色
define('HEADER_TEXTCOLOR', '');

//画像に重ねる文字を非表示にする
define('NO_HEADER_TEXT',true);

//投稿用ファイルを読み込む
get_template_part('functions/create-thread');

//カスタム背景
add_theme_support( 'custom-background' );

//ページャー機能
function pagination($pages = '', $range = 4)
{
     $showitems = ($range * 2)+1;

     global $paged;
     if(empty($paged)) $paged = 1;

     if($pages == '')
     {
         global $wp_query;
         $pages = $wp_query->max_num_pages;
         if(!$pages)
         {
             $pages = 1;
         }
     }  

     if(1 != $pages)
     {
         echo "<div class=\"pagination\"><span>Page ".$paged." of ".$pages."</span>";
         if($paged > 2 && $paged > $range+1 && $showitems < $pages) echo "<a href='".get_pagenum_link

(1)."'>&laquo; First</a>";
         if($paged > 1 && $showitems < $pages) echo "<a href='".get_pagenum_link($paged - 1)."'>&lsaquo; 

Previous</a>";

         for ($i=1; $i <= $pages; $i++)
         {
             if (1 != $pages &&( !($i >= $paged+$range+1 || $i <= $paged-$range-1) || $pages <= $showitems 

))
             {
                 echo ($paged == $i)? "<span class=\"current\">".$i."</span>":"<a href='".get_pagenum_link

($i)."' class=\"inactive\">".$i."</a>";
             }
         }

         if ($paged < $pages && $showitems < $pages) echo "<a href=\"".get_pagenum_link($paged + 

1)."\">Next &rsaquo;</a>";
         if ($paged < $pages-1 &&  $paged+$range-1 < $pages && $showitems < $pages) echo "<a 

href='".get_pagenum_link($pages)."'>Last &raquo;</a>";
         echo "</div>\n";
     }
}

//ウイジェット追加
if ( !function_exists('dynamic_sidebar') || !dynamic_sidebar(4) )
register_sidebars(1,
    array(
    'name'=>'サイドバー1',
    'before_widget' => '<ul><li>',
    'after_widget' => '</li></ul>',
    'before_title' => '<h4 class="menu_underh2">',
    'after_title' => '</h4>',
    ));
register_sidebars(1,
    array(
    'name'=>'スクロール広告用',
    'before_widget' => '<ul><li>',
    'after_widget' => '</li></ul>',
    'before_title' => '<h4 class="menu_underh2" style="text-align:left;">',
    'after_title' => '</h4>',
    ));
register_sidebars(1,
    array(
    'name'=>'Googleアドセンス用',
    'before_widget' => '',
    'after_widget' => '',
    'before_title' => '<h4 style="display:none">',
    'after_title' => '</h4>',
    ));

register_sidebars(1,
    array(
    'name'=>'Googleアドセンスのスマホ用width300',
    'before_widget' => '',
    'after_widget' => '',
    'before_title' => '<h4 style="display:none">',
    'after_title' => '</h4>',
    ));

//contents widthの指定
if ( ! isset( $content_width ) ) $content_width = 546;

//更新日の追加
function get_mtime($format) {
    $mtime = get_the_modified_time('Ymd');
    $ptime = get_the_time('Ymd');
    if ($ptime > $mtime) {
        return get_the_time($format);
    } elseif ($ptime === $mtime) {
        return null;
    } else {
        return get_the_modified_time($format);
    }
}

//ショートコードを外す
function stinger_noshotcode( $content ) {
    if ( ! preg_match( '/\[.+?\]/', $content, $matches ) ) {
        return $content;
    }

    $content = str_replace( $matches[0], '', $content );

    return $content;
}




/* jQueryの読み込み
------------------------------------------ */
if(!is_admin()){
	function load_external_jQuery() {
		wp_deregister_script( 'jquery' ); //あらかじめ登録されているjQueryを解除

		$url = 'http://ajax.googleapis.com/ajax/libs/jquery/1.11.3/jquery.min.js'; //チェックするGoogle CNDのURL
		$test_url = @fopen($url,'r'); //Google CDNが利用可能かチェック
		if( $test_url !== false ) {
			//Google CDNが利用可能であればGoogle Hosted LibrariesのjQueryを登録
			wp_register_script('jquery', '//ajax.googleapis.com/ajax/libs/jquery/1.11.3/jquery.min.js', array(), NULL , true);
		}
		else {
			//Google CDNが利用不可であればローカルのjQueryを登録する
			$local_url = get_template_directory_uri() . "/js/jquery-1.11.3.min.js";
			wp_register_script('jquery', $local_url, array(), NULL , true);
		}
		wp_enqueue_script( 'matchHeight', get_template_directory_uri()."/js/jquery.matchHeight.js", array('jquery'), NULL, true );
		wp_enqueue_script( 'flexnav', get_template_directory_uri()."/js/drawer.min.js", array('jquery'), NULL, true );
		wp_enqueue_script( 'remodal', get_template_directory_uri()."/js/iscroll.js", array('jquery'), NULL, true );
		wp_enqueue_script( 'slick', get_template_directory_uri()."/js/slick.js", array('jquery'), NULL, true );
		wp_enqueue_script( 'jquery-common', get_template_directory_uri()."/js/common.js", array('jquery'), NULL, true );

        // 郵便番号自動入力
        if(is_page('inquiry')) {
            wp_enqueue_script( 'ajaxzip', "https://ajaxzip3.github.io/ajaxzip3.js", array('jquery'), NULL, true );
        }
	}
	add_action('wp_enqueue_scripts', 'load_external_jQuery');
}

/* 固定ページでのタグ省略
------------------------------------------ */
// img パス省略  <img src="[tpl_url]/images/~>
function shortcode_template_directory() {
        return get_template_directory_uri();
}
add_shortcode('tpl_url', 'shortcode_template_directory');

// a パス省略
function shortcode_homeurl() {
        return home_url();
}
add_shortcode('url', 'shortcode_homeurl');


//ショートコードを使ったphpファイルの呼び出し方法
function Include_my_php($params = array()) {
    extract(shortcode_atts(array(
        'file' => 'default'
    ), $params));
    $file = preg_replace('/[^A-Za-z0-9_\-]/', '', $file);
    if ( $file === '' || ! file_exists( get_theme_root() . '/' . get_template() . "/$file.php" ) ) return '';
    ob_start();
    include(get_theme_root() . '/' . get_template() . "/$file.php");
    return ob_get_clean();
}
add_shortcode('myphp', 'Include_my_php');



remove_filter('the_content', 'wpautop');


/* フォームエラーメッセージ
------------------------------------------ */

// 【MW MW Form】エラーメッセージをカスタマイズ
function my_validation_rule( $Validation, $data, $Data ) {
    $Validation->set_rule( '姓', 'noEmpty', array( 'message' => '※必須項目を入力してください。' ) );
    $Validation->set_rule( 'メール', 'noEmpty', array( 'message' => '※必須項目を入力してください。' ) );
    $Validation->set_rule( 'メール', 'mail', array( 'message' => '※メールアドレスの形式ではありません。' ) );
    $Validation->set_rule( '内容', 'noEmpty', array( 'message' => '※必須項目を入力してください。' ) );
    return $Validation;
}
add_filter( 'mwform_validation_mw-wp-form-xxx', 'my_validation_rule', 10, 3 );



/* 固定ページ用phpファイル呼び出し
------------------------------------------ */
function my_php_Include($params = array()) {
 extract(shortcode_atts(array('file' => 'default'), $params));
 $file = preg_replace('/[^A-Za-z0-9_\-]/', '', $file);
 if ( $file === '' || ! file_exists( STYLESHEETPATH . "/$file.php" ) ) return '';
 ob_start();
 include(STYLESHEETPATH . "/$file.php");
 return ob_get_clean();
}
add_shortcode('myphp', 'my_php_Include');


/* パスワードページ
------------------------------------------ */
function my_password_form() {
return
'<p>メンバーページは各社ごとのマイページへと変更となりました。下記よりアクセスしてください。<p>
<a href="https://select-type.com/member/login/?mi=rtn83QJchNQ" target="_blank">https://select-type.com/member/login/?mi=rtn83QJchNQ</a>
</form>';
}
add_filter('the_password_form', 'my_password_form');

/* ===== 2026-12 リニューアル追加 ===== */

// アドバイザー紹介（会員企業・アドバイザーの登録画面）
require_once get_template_directory() . '/inc-advisor.php';
require_once get_template_directory() . '/inc-book.php';

/** テーマ内ファイルのURL（更新日時を付けてブラウザの古いキャッシュを避ける） */
function lpa_asset( $rel ) {
	$path = get_template_directory() . '/' . $rel;
	$ver  = file_exists( $path ) ? filemtime( $path ) : '';
	return get_template_directory_uri() . '/' . $rel . ( $ver ? '?ver=' . $ver : '' );
}

// ページごとの<title>をWordPress（All in One SEO）に出力させる
add_theme_support( 'title-tag' );

// 活動情報：開催日（日付選択）を追加。受付中／終了の表示と年見出しに使う
add_action( 'acf/init', function () {
	if ( ! function_exists( 'acf_add_local_field_group' ) ) return;
	acf_add_local_field_group( array(
		'key'      => 'group_lpa_activity_extra',
		'title'    => '活動情報：開催日',
		'fields'   => array(
			array(
				'key'            => 'field_lpa_event_date',
				'label'          => '開催日',
				'name'           => 'event_date',
				'type'           => 'date_picker',
				'instructions'   => '開催日を選ぶと「受付中／終了」が自動で表示されます。「日時」欄が空なら、ここから日付を表示します。',
				'display_format' => 'Y年n月j日',
				'return_format'  => 'Ymd',
				'first_day'      => 0,
			),
		),
		'location' => array( array( array( 'param' => 'post_type', 'operator' => '==', 'value' => 'post' ) ) ),
		'position' => 'acf_after_title',
		'menu_order' => 0,
	) );
} );

// 活動情報の1件分の表示用データ
function lpa_activity_item( $post_id ) {
	$ymd  = get_post_meta( $post_id, 'event_date', true );
	$when = trim( (string) get_post_meta( $post_id, '日時', true ) );
	$week = array( '日', '月', '火', '水', '木', '金', '土' );
	$ts   = $ymd ? strtotime( $ymd ) : false;
	// 開催日が未入力の古い投稿は「日時」の文字（例：2019年1月27日）から日付を読む
	if ( ! $ts && preg_match( '/^(\d{4})年(\d{1,2})月(\d{1,2})日/u', $when, $m ) ) {
		$ymd = sprintf( '%04d%02d%02d', $m[1], $m[2], $m[3] );
		$ts  = strtotime( $ymd );
	}
	if ( $when === '' && $ts ) {
		$when = date( 'Y年n月j日', $ts ) . '(' . $week[ (int) date( 'w', $ts ) ] . ')';
	}
	$status = '';
	if ( $ts ) {
		$status = ( $ymd >= current_time( 'Ymd' ) ) ? 'open' : 'closed';
	}
	$link = trim( (string) get_post_meta( $post_id, 'サイトページ', true ) );
	$external = ( $link !== '' && strpos( $link, home_url() ) !== 0 );
	if ( $link === '' ) $link = get_permalink( $post_id );
	$cats = get_the_category( $post_id );
	return array(
		'ymd'      => $ymd ? $ymd : '',
		'sort'     => ( $ymd ? $ymd : get_the_date( 'Ymd', $post_id ) ) . get_the_date( 'His', $post_id ),
		'when'     => $when,
		'year'     => $ts ? date( 'Y', $ts ) : get_the_date( 'Y', $post_id ),
		'status'   => $status,
		'link'     => $link,
		'external' => $external,
		'cat'      => $cats ? $cats[0] : null,
	);
}

// 受付中／終了ラベル
function lpa_activity_badge( $status ) {
	if ( $status === 'open' )   return '<span class="act_badge act_badge-open">受付中</span>';
	if ( $status === 'closed' ) return '<span class="act_badge act_badge-closed">終了</span>';
	return '';
}

// 一覧表示用タイトル（ラベルと重複する【終了】を外す）
function lpa_activity_title( $post_id ) {
	return preg_replace( '/^【終了】\s*/u', '', get_the_title( $post_id ) );
}


// 活動情報（公開カテゴリー）の投稿は WP-Members の会員限定ブロックをかけない
add_filter( 'wpmem_block', function ( $block, $args = array() ) {
	$post_id = is_array( $args ) && ! empty( $args['post_id'] ) ? (int) $args['post_id'] : 0;
	if ( $post_id && has_category( array( 'money-seminar', 'training', 'news', 'lecture' ), $post_id ) ) {
		return false;
	}
	return $block;
}, 10, 2 );

/* 廃止した /member/ を似た名前のページへ自動転送せず「見つかりません」にする（2026-12） */
add_filter( 'redirect_canonical', function ( $redirect_url, $requested_url ) {
	if ( is_404() && preg_match( '#^/member/?$#', (string) wp_parse_url( $requested_url, PHP_URL_PATH ) ) ) {
		return false;
	}
	return $redirect_url;
}, 10, 2 );
