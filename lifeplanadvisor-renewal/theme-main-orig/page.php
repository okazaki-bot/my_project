<?php get_header(); ?>

<main class="<?php echo get_post($wp_query->post->ID)->post_name; ?>">
<!--<section class="other_mv">
</section>-->
<div class="other_tit mb_60">
	<div class="contentArea__inner">
		<h2 class="tit_type03"><?php the_title(); ?></h2>
		<p class="eng"><?php echo esc_html( $post->page_tit_eng ); ?></p>
	</div>
</div>

<div class="contentArea__inner other">
<?php if(have_posts()): while(have_posts()):the_post(); ?>
	<div><?php the_content(); ?></div>
<?php endwhile; endif; ?>
</div>

</main>

<?php get_footer(); ?>