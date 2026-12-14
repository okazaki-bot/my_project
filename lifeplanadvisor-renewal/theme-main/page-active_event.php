<?php
/*
Template Name: 投稿一覧用
*/
?>

<?php get_header(); ?>

<main class="activity">
<div class="other_tit mb_60">
	<div class="contentArea__inner">
		<h2 class="tit_type03"><?php the_title(); ?></h2>
		<p><?php echo esc_html( $post->page_tit_eng ); ?></p>
	</div>
</div>

<div class="contentArea__inner other">
<?php
	$tabs = array(
		''              => 'すべて',
		'money-seminar' => 'マネーセミナー',
		'training'      => '集合研修',
		'news'          => 'お知らせ',
		'lecture'       => '講演・登壇実績',
	);
	$current = isset( $_GET['type'] ) ? sanitize_key( wp_unslash( $_GET['type'] ) ) : '';
	if ( ! isset( $tabs[ $current ] ) ) $current = '';
	$base = get_permalink();
?>
	<ul class="act_tabs mb_30">
	<?php foreach ( $tabs as $slug => $label ) :
		if ( $slug !== '' && ! get_category_by_slug( $slug ) ) continue; ?>
		<li><a href="<?php echo esc_url( $slug === '' ? $base : add_query_arg( 'type', $slug, $base ) ); ?>"<?php if ( $slug === $current ) echo ' class="is-current"'; ?>><?php echo esc_html( $label ); ?></a></li>
	<?php endforeach; ?>
	</ul>
<?php
	$args = array(
		'post_type'      => 'post',
		'posts_per_page' => -1,
		'orderby'        => 'date',
		'order'          => 'DESC',
	);
	if ( $current !== '' ) $args['category_name'] = $current;
	$st_query = new WP_Query( $args );
	// 開催予定（受付中）を先頭に日付の早い順、それ以外は年ごとに新しい順
	$upcoming = array();
	$past     = array();
	foreach ( $st_query->posts as $p ) {
		$item = lpa_activity_item( $p->ID );
		$item['post'] = $p;
		if ( $item['status'] === 'open' ) $upcoming[] = $item; else $past[] = $item;
	}
	usort( $upcoming, function ( $a, $b ) { return strcmp( $a['ymd'], $b['ymd'] ); } );
	usort( $past, function ( $a, $b ) { return strcmp( $b['sort'], $a['sort'] ); } );
	$groups = array();
	if ( $upcoming ) $groups['開催予定'] = $upcoming;
	foreach ( $past as $item ) $groups[ $item['year'] . '年' ][] = $item;
?>
<?php if ( $groups ) : ?>
	<?php foreach ( $groups as $heading => $items ) : ?>
	<h4 class="tit_type04 mb_30"><?php echo esc_html( $heading ); ?></h4>
	<ul class="activity_list mb_60">
		<?php foreach ( $items as $item ) : $p = $item['post']; ?>
		<li class="fx-row">
			<time class="time fx-col fx-col-100-xs fx-col-25-s"><?php echo esc_html( $item['when'] ); ?></time>
			<div class="activity_content fx-col fx-col-100-xs fx-col-75-s">
				<p class="act_meta"><?php echo lpa_activity_badge( $item['status'] ); ?><?php if ( $item['cat'] && $item['cat']->term_id !== 1 ) : ?><span class="act_cat"><?php echo esc_html( $item['cat']->name ); ?></span><?php endif; ?></p>
				<a href="<?php echo esc_url( $item['link'] ); ?>"<?php if ( $item['external'] ) echo ' target="_blank" rel="noopener"'; ?> class="activity_title mb_15"><?php echo esc_html( lpa_activity_title( $p->ID ) ); ?></a>
				<ul>
					<?php if ( $p->講師 ) : ?><li class="teacher_name">講師：<?php echo esc_html( $p->講師 ); ?></li><?php endif; ?>
					<?php if ( $p->場所 ) : ?><li>場所：<?php echo esc_html( $p->場所 ); ?></li><?php endif; ?>
				</ul>
			</div>
		</li>
		<?php endforeach; ?>
	</ul>
	<?php endforeach; ?>
<?php else : ?>
	<p>新しい記事はありません</p>
<?php endif; ?>
</div>

</main>

<?php get_footer(); ?>
