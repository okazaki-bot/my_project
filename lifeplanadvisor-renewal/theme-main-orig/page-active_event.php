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

<h4 class="tit_type04 mb_30">2018年</h4>

<ul class="activity_list">
	<?php
  $args = array(
    'post_type' => 'post',
    'posts_per_page' => 100
  );
  $st_query = new WP_Query( $args );
?>
<?php if ( $st_query->have_posts() ): ?>
  <?php while ( $st_query->have_posts() ) : $st_query->the_post(); ?>
	<li class="fx-row">
			<time class="time fx-col fx-col-100-xs fx-col-25-s"><?php echo esc_html( $post->日時 ); ?></time>
			<div class="activity_content fx-col fx-col-100-xs fx-col-75-s">
				<a href="<?php the_field('サイトページ'); ?>" target="_blank" class="activity_title mb_15"><?php the_title(); ?><?php get_field('URL') ?></a>
				<ul>
					<li class="teacher_name">講師：<?php echo esc_html( $post->講師 ); ?></li>
					<li>場所：<?php echo esc_html( $post->場所 ); ?></li>
				</ul>
			</div>
	</li>
	 <?php endwhile; ?>
<?php else: ?>
  <p>新しい記事はありません</p>
<?php endif; ?>
</div>

</main>

<?php get_footer(); ?>