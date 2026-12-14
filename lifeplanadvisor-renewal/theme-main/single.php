<?php get_header(); ?>

<main class="activity">
<div class="other_tit mb_60">
	<div class="contentArea__inner">
		<h2 class="tit_type03"><?php the_title(); ?></h2>
		<p><?php echo esc_html( $post->page_tit_eng ); ?></p>
	</div>
</div>

<div class="contentArea__inner activity-single">
<?php if ( have_posts() ) : ?>

  <?php while ( have_posts() ) : the_post(); $item = lpa_activity_item( get_the_ID() ); ?>
    <ul class="act_detail mb_30">
      <li><?php echo lpa_activity_badge( $item['status'] ); ?><?php if ( $item['cat'] && $item['cat']->term_id !== 1 ) : ?><span class="act_cat"><?php echo esc_html( $item['cat']->name ); ?></span><?php endif; ?></li>
      <?php if ( $item['when'] ) : ?><li>日時：<?php echo esc_html( $item['when'] ); ?></li><?php endif; ?>
      <?php if ( $post->講師 ) : ?><li>講師：<?php echo esc_html( $post->講師 ); ?></li><?php endif; ?>
      <?php if ( $post->場所 ) : ?><li>場所：<?php echo esc_html( $post->場所 ); ?></li><?php endif; ?>
    </ul>
    <?php the_content(); ?>
    <p class="mb_30"><a class="link_button-nor" href="<?php echo esc_url( home_url( '/activity/' ) ); ?>"><span>活動情報の一覧へ戻る</span></a></p>
  <?php endwhile; ?>

<?php else : ?>

<?php endif; ?>
</div>

</main>

<?php get_footer(); ?>