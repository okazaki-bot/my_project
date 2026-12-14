<?php
/*
Template Name: アドバイザー紹介（会員企業から自動表示）
*/
?>
<?php get_header(); ?>

<main class="<?php echo esc_attr( get_post( $wp_query->post->ID )->post_name ); ?>">
<div class="other_tit mb_60">
	<div class="contentArea__inner">
		<h2 class="tit_type03"><?php the_title(); ?></h2>
		<p class="eng"><?php echo esc_html( $post->page_tit_eng ); ?></p>
	</div>
</div>

<div class="contentArea__inner other">
<?php if ( have_posts() ) : while ( have_posts() ) : the_post(); ?>
	<div><?php the_content(); ?></div>
<?php endwhile; endif; ?>

<?php
	$areas  = lpa_advisor_areas();
	$groups = lpa_companies_by_area();
?>
	<ul class="registration_area cf">
	<?php foreach ( $groups as $slug => $list ) : ?>
		<li><a href="#<?php echo esc_attr( $slug ); ?>"><?php echo esc_html( $areas[ $slug ] ); ?></a></li>
	<?php endforeach; ?>
	</ul>

<?php foreach ( $groups as $slug => $list ) : ?>
	<div id="<?php echo esc_attr( $slug ); ?>" class="area_contents <?php echo esc_attr( $slug ); ?>">
		<h3 class="tit_type04 mb_30"><?php echo esc_html( $areas[ $slug ] ); ?></h3>
	<?php foreach ( $list as $row ) :
		$c   = $row['company'];
		$m   = function ( $k ) use ( $c ) { return trim( (string) get_post_meta( $c->ID, $k, true ) ); };
		$map = $m( 'map_url' );
		if ( $map === '' && $m( 'address' ) !== '' ) {
			$map = 'https://www.google.com/maps/search/?api=1&query=' . rawurlencode( preg_replace( '/^〒[0-9\-]+\s*/u', '', $m( 'address' ) ) );
		}
	?>
		<h5 class="tit_type05 mb_30"><?php echo esc_html( get_the_title( $c ) ); ?></h5>
		<div class="adviser_list">
			<ul class="fx-row mb_30">
			<?php foreach ( $row['advisors'] as $a ) :
				$kana  = get_post_meta( $a->ID, 'kana', true );
				$catch = get_post_meta( $a->ID, 'catch', true );
				$body  = get_post_meta( $a->ID, 'body', true );
			?>
				<li class="fx-col fx-col-100-xs fx-col-50-s">
					<div class="adviser_img fx-row">
						<div class="fx-col fx-col-40-xs fx-col-40-s"><?php
							if ( has_post_thumbnail( $a ) ) {
								$img = get_the_post_thumbnail( $a, 'full', array( 'alt' => esc_attr( get_the_title( $a ) ), 'loading' => 'lazy' ) );
								echo preg_replace( '/\s(width|height|sizes|srcset)="[^"]*"/', '', $img );
							}
						?></div>
						<div class="adviser_prof_txt fx-col fx-col-60-xs fx-col-60-s">
							<p class="adviser_name"><?php echo esc_html( get_the_title( $a ) ); ?><?php if ( $kana ) : ?><span class="common_annotation">（<?php echo esc_html( $kana ); ?>）</span><?php endif; ?></p>
							<?php if ( $catch ) : ?><p class="txt_change01"><?php echo esc_html( $catch ); ?></p><?php endif; ?>
							<?php if ( $body ) : ?><p class="f_size12"><?php echo nl2br( esc_html( $body ) ); ?></p><?php endif; ?>
						</div>
					</div>
				</li>
			<?php endforeach; ?>
			</ul>
		</div>
		<table class="common_table mb_45">
			<tbody>
				<tr class="first_tr"><th>会社名</th><td><?php echo esc_html( get_the_title( $c ) ); ?></td></tr>
				<?php if ( $m( 'address' ) ) : ?><tr><th>住所</th><td><?php echo esc_html( $m( 'address' ) ); ?>
					<?php if ( $map ) : ?><a class="common_small_btn" href="<?php echo esc_url( $map ); ?>" target="_blank" rel="noopener">Google map</a><?php endif; ?></td></tr><?php endif; ?>
				<?php if ( $m( 'tel' ) ) : ?><tr><th>電話番号</th><td><?php echo lpa_tel_html( $m( 'tel' ) ); ?></td></tr><?php endif; ?>
				<?php if ( $m( 'freedial' ) ) : ?><tr><th>フリーダイヤル</th><td><?php echo lpa_tel_html( $m( 'freedial' ) ); ?></td></tr><?php endif; ?>
				<?php if ( $m( 'fax' ) ) : ?><tr><th>FAX</th><td><?php echo esc_html( $m( 'fax' ) ); ?></td></tr><?php endif; ?>
				<?php if ( $m( 'email' ) ) : ?><tr><th>E-mail</th><td><a class="link_color01" href="mailto:<?php echo esc_attr( antispambot( $m( 'email' ) ) ); ?>"><?php echo esc_html( antispambot( $m( 'email' ) ) ); ?></a></td></tr><?php endif; ?>
				<?php if ( $m( 'url' ) ) : ?><tr><th>URL</th><td><a class="link_color01" href="<?php echo esc_url( $m( 'url' ) ); ?>" target="_blank" rel="noopener"><?php echo esc_html( $m( 'url' ) ); ?></a></td></tr><?php endif; ?>
			</tbody>
		</table>
	<?php endforeach; ?>
	</div>
<?php endforeach; ?>
</div>

</main>

<?php get_footer(); ?>
