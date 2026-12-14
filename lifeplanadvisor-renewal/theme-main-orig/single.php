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

  <?php while ( have_posts() ) : the_post(); ?>
    <?php the_content(); ?>
  <?php endwhile; ?>

<?php else : ?>

<?php endif; ?>
</div>

</main>

<?php get_footer(); ?>