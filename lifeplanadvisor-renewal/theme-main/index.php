<?php get_header(); ?>

	<main class="top">
		<?php list( $lpa_co_n, $lpa_ad_n ) = lpa_advisor_counts(); ?>
		<section class="hero2">
			<div class="hero2_photo" aria-hidden="true">
				<img src="<?php echo get_template_directory_uri(); ?>/img/top/slide_img02.webp" alt="">
				<img src="<?php echo get_template_directory_uri(); ?>/img/top/slide_img03.webp" alt="">
				<img src="<?php echo get_template_directory_uri(); ?>/img/top/slide_img01.webp" alt="">
			</div>
			<div class="contentArea__inner hero2_inner">
				<div class="hero2_txt">
					<p class="sec_eyebrow">LIFE PLAN ADVISOR</p>
					<h1 class="hero2_tit"><em>人生</em>と<em>お金</em>のことを、<br>真剣に考えてみませんか？</h1>
					<p class="hero2_lead">結婚・マイホーム・子どもの進学・自分たちの老後・・・<br>人生には思っているよりもお金がかかります。<br>ライフプランとは、その時々に必要なご家族の予算を年表形式に描き、<br class="sp_none">見える化をすることです。<br>長い人生、しっかりと先を見据えて備えましょう。</p>
					<div class="hero2_btns">
						<a href="<?php echo home_url(); ?>/advisor/" class="link_button-str"><span>お近くのアドバイザーを探す</span></a>
						<a href="<?php echo home_url(); ?>/about/" class="hero2_ghost"><span>当協会について</span></a>
					</div>
					<ul class="hero2_stats">
						<li><span class="num"><?php echo (int) $lpa_co_n; ?></span><span class="unit">社</span><span class="lbl">全国の加盟店</span></li>
						<li><span class="num"><?php echo (int) $lpa_ad_n; ?></span><span class="unit">名</span><span class="lbl">アドバイザー</span></li>
						<li><span class="num">0</span><span class="unit">円</span><span class="lbl">相談は何度でも無料</span></li>
					</ul>
				</div>
			</div>
		</section>

		<section class="purpose2">
			<div class="contentArea__inner">
				<p class="sec_eyebrow t_align-center">FOR YOU</p>
				<h2 class="tit_type01 t_align-center mb_30">人生の三大支出、いっしょに考えます</h2>
				<div class="purpose2_list">
					<a href="<?php echo home_url(); ?>/house/" class="purpose2_card">
						<img src="<?php echo get_template_directory_uri(); ?>/img/about/event01_img.webp" width="680" height="480" alt="" loading="lazy">
						<span class="purpose2_body"><span class="purpose2_tag">住宅購入とお金</span><span class="purpose2_tit">住宅購入を検討されている方</span><span class="purpose2_more">くわしく見る</span></span>
					</a>
					<a href="<?php echo home_url(); ?>/education/" class="purpose2_card">
						<img src="<?php echo get_template_directory_uri(); ?>/img/about/event02_img.webp" width="680" height="480" alt="" loading="lazy">
						<span class="purpose2_body"><span class="purpose2_tag">教育とお金</span><span class="purpose2_tit">お子さんがいらっしゃる方</span><span class="purpose2_more">くわしく見る</span></span>
					</a>
					<a href="<?php echo home_url(); ?>/old/" class="purpose2_card">
						<img src="<?php echo get_template_directory_uri(); ?>/img/about/event03_img.webp" width="680" height="480" alt="" loading="lazy">
						<span class="purpose2_body"><span class="purpose2_tag">老後とお金</span><span class="purpose2_tit">老後が心配な方</span><span class="purpose2_more">くわしく見る</span></span>
					</a>
				</div>
			</div>
		</section>

		<section class="lifeplan_cons cf">
			<div class="contentArea__inner">
			
				
				
				<div class="lifeplan_cons_left cf">
					<p class="sec_eyebrow">ADVISOR</p>
					<h3 class="tit_type01 mb_30">
						全国各地ライフプランアドバイザーに<br class="sp_none">どんなことでもお気軽にご相談ください。
					</h3>
					<p class="normal_txt mb_30">ライフプランとは、いわば人生の収支計画。<br>もっと厳しい言い方をすると、人生における優先順位を決めることです。<br>どの項目にいくら必要かを計算し、分配して安心安全な資金計画をアドバイスいたします。何度相談されても無料です。相談したからといって、売り込みなどは一切ございません。</p>
					<ul class="advisers fx-row">
						<li class="fx-col fx-col-25-xs fx-col-25-s"><img src="<?php echo get_template_directory_uri(); ?>/img/top/adviser_img01.jpg"></li>
						<li class="fx-col fx-col-25-xs fx-col-25-s"><img src="<?php echo get_template_directory_uri(); ?>/img/top/adviser_img02.jpg"></li>
						<li class="fx-col fx-col-25-xs fx-col-25-s"><img src="<?php echo get_template_directory_uri(); ?>/img/top/adviser_img03.jpg"></li>
						<li class="fx-col fx-col-25-xs fx-col-25-s"><img src="<?php echo get_template_directory_uri(); ?>/img/top/adviser_img04.jpg"></li>
					</ul>
					<ul class="advisers fx-row">
						<li class="fx-col fx-col-25-xs fx-col-25-s"><img src="<?php echo get_template_directory_uri(); ?>/img/top/adviser_img05.jpg"></li>
						<li class="fx-col fx-col-25-xs fx-col-25-s"><img src="<?php echo get_template_directory_uri(); ?>/img/top/adviser_img06.jpg"></li>
						<li class="fx-col fx-col-25-xs fx-col-25-s"><img src="<?php echo get_template_directory_uri(); ?>/img/top/adviser_img07.jpg"></li>
						<li class="fx-col fx-col-25-xs fx-col-25-s"><img src="<?php echo get_template_directory_uri(); ?>/img/top/adviser_img08.jpg"></li>
					</ul>
				</div>
				<div class="lifeplan_cons_right">
					<div class="lpa_map mb_30">
						<img src="<?php echo get_template_directory_uri(); ?>/img/top/map_img_notext.webp" width="691" height="695" alt="全国のライフプランアドバイザー所属エリア">
						<p class="lpa_map_count"><span>全国<b><?php echo (int) $lpa_co_n; ?></b>社</span><span>アドバイザー<b><?php echo (int) $lpa_ad_n; ?></b>名</span><span>所属中</span></p>
					</div>
					<a class="link_button-nor" href="<?php echo home_url(); ?>/advisor/"><span>アドバイザー一覧はこちら</span></a>
				</div>
			</div>
		</section>

		<section class="what_lifeplan">
				<div class="contentArea__inner">
					<div class="lifeplan_left">
						<p class="sec_eyebrow">LIFE PLAN</p>
						<h2 class="tit_type02 mb_15">ライフプランとは<br>人生における優先順位を決めること</h2>
						<p class="mb_30">優先順位を決めるということは、将来必要となる資金を予測し、逆算することです。<br>人生の３大資金（教育資金・住宅購入資金・老後の資金）で無理のない計画を立てるためには、アドバイザーと共に、将来のことについてしっかりと考え、お金の裏付けを取る必要があります。行き当たりばったりではなく、その都度修正しながらライフプランを組み、人生に補助線を入れましょう。</p>
					</div>
					<div class="lifeplan_right">
						<div class="sidecolor-btn">
							<a class="hvr-sweep-to-left" href="<?php echo home_url(); ?>/about/#about_spending">
								<p class="three_spending">人生の三大支出</p>
							</a>
						</div>
						<div class="sidecolor-btn">
							<a class="hvr-sweep-to-left" href="<?php echo home_url(); ?>/flow/">
								<p class="consultation_flow">ライフプラン相談の流れ</p>
							</a>
						</div>
					</div>
				</div>
		</section>

		<section class="about_cont">
				<div class="contentArea__inner">
					<p class="sec_eyebrow t_align-center">ABOUT</p>
					<h3 class="tit_type01 t_align-center mb_30">当協会について</h3>
					<p class="mb_30 t_align-center">ライフプランアドバイザー協会は、保険代理店やFPコンサルタント、住宅会社などが集まり、<br>
					お客様それぞれの人生の見通しを明らかにし、安心・安全な資金計画を立てることができるアドバイザーを養成する活動をしています。</p>

					<div class="fx-row">
						<div class="fx-col fx-col-100-xs fx-col-50-s">
							<div class="director_name mb_30">代表理事<span class="f_size32">岡崎&nbsp;充輝</span><span class="f_size14">(おかざき&nbsp;みつき)</span></div>
							<div class="profile_box mb_30">
								<div class="sub_tit01">
									<p class="eng">PROFILE</p>
								</div>
								<p class="normal_txt">
									中小企業の経理指導・経営指導をするかたわら独学でファイナンシャルプランナー資格を取得。<br>
									年間100名以上の家計相談をこなす一方、年間30回以上のセミナーの講師・地元FM局のパーソナリティを務めるなど精力的に活動中。<br>
									現在、ライフプランアドバイザー協会の代表理事を務める。
									著書に『図解 50歳からでも間に合う かんたん資産運用術』『定年までに知らないとヤバイお金の話【最新版】』『〈図解〉知らないとヤバイお金の話』（以上、彩図社）、『住宅ローンの相談を銀行にしてはいけません』（総合法令出版）などがある。
								</p>
							</div>
						</div>
						<div class="fx-col fx-col-100-xs fx-col-50-s">
							<img class="mb_60 director_photo" src="<?php echo lpa_asset( 'img/top/director.webp' ); ?>" width="560" height="700" alt="代表理事 岡崎充輝" loading="lazy">
						</div>
					</div>

					<div class="reco_book">
						<div class="contentArea__inner">
							<h3>代表著書</h3>
							<ul class="book_slider">
<?php foreach ( lpa_books( true ) as $lpa_bk ) : $lpa_bk_url = lpa_book_url( $lpa_bk ); ?>
								<li>
									<a href="<?php echo esc_url( $lpa_bk_url ? $lpa_bk_url : home_url( '/about/' ) ); ?>" class="book_slider-box"<?php echo $lpa_bk_url ? ' target="_blank" rel="noopener"' : ''; ?>>
										<?php echo lpa_book_cover( $lpa_bk ); ?>
										<p class="book_name" data-mh="book_name"><?php echo esc_html( get_the_title( $lpa_bk ) ); ?></p>
									</a>
								</li>
<?php endforeach; ?>
							</ul>

							<a class="link_button-nor" href="<?php echo home_url(); ?>/about/"><span>当協会についてはこちら</span></a>
						</div>
					</div>
				</div>
		</section>

		<section class="voice_cont">
				<div class="contentArea__inner">
					<p class="sec_eyebrow t_align-center">VOICE</p>
					<h3 class="tit_type01 t_align-center mb_60">お客様の声</h3>
					<div class="voice_list fx-row">
						<div class="voice_box mb_30 fx-col fx-col-100-xs fx-col-50-s">
							<p class="fukidashi" data-mh="fukidashi">
								人生プランを客観的に確かめることができました
							</p>
							<p class="voice_txt">
								今まで安易に考えていた家づくりでしたが、『ライフプラン』をお願いしてからは、これからの子供たちのことや定年後の人生設計を選択しながら確かめる大切さもわかりました。それからの私たちの家づくりは<span class="txt_label">前向きな『楽しい家づくり』に変わりました。</span>アドバイスを頂き感謝してます。
							</p>
							<p class="client_info">新潟県 W様</p>
						</div>
						<div class="voice_box mb_30 fx-col fx-col-100-xs fx-col-50-s">
							<p class="fukidashi" data-mh="fukidashi">
								銀行さんより判りやすい
							</p>
							<p class="voice_txt">
							ハウスメーカー数社と山田さんを掛け持ち、その資料を持って融資相談に銀行の貸し付け窓口に行きました。<span class="txt_label">アレ？ハウスメーカーさんより銀行さんより山田さんの話が判りやすいぞ！</span>初めはいろんな事を聞かれチョットどころか大いに憤慨していたのですが、それは私達家族を思っての事だったのです。5年10年30年先を見越しての資金計画。本当にありがとうございました。
							</p>
							<p class="client_info">新潟県 H様</p>
						</div>
						<div class="voice_box mb_30 fx-col fx-col-100-xs fx-col-50-s">
							<p class="fukidashi" data-mh="fukidashi">
								相談して本当に良かった
							</p>
							<p class="voice_txt">
								「一緒にライフプランをやっていきましょう」と言われたとき何のことか理解するのに時間が掛かりました。今まで住宅を建てる事に精一杯でそこまで考えたことが無かったなと思いました。<span class="txt_label">将来の事、子供の事、いろいろな場面で相談させていただきました。とても感謝しています。</span>
							</p>
							<p class="client_info">新潟県 H様</p>
						</div>
						<div class="voice_box mb_30 fx-col fx-col-100-xs fx-col-50-s">
							<p class="fukidashi" data-mh="fukidashi">
								安心して家づくりができました
							</p>
							<p class="voice_txt">
								家づくりをはじめるとき、住宅ローンが組めるのか？組んでも支払っていけるのか？すごく不安でしたが、<span class="txt_label">ライフプランで家計を見直し、無理のない資金計画をしていただき、安心して家づくりをすすめる事ができました。</span>家づくりをはじめる前に、ライフプランをしていただき本当に良かったです。
							</p>
							<p class="client_info">山形県 W様</p>
						</div>
					</div>

					<a class="link_button-nor" href="<?php echo home_url(); ?>/voice/"><span>その他のお客様の声はこちら</span></a>
				</div>
		</section>



		<section class="info_cont">
				<div class="info_link contentArea__inner fx-row">
					<div class="info fx-col fx-col-100-xs fx-col-100-s">
						<p class="sec_eyebrow">NEWS</p>
						<h3 class="tit_type01 mb_30">活動情報</h3>
							<ul class="fx-row">
							<?php
							  $args = array(
							    'post_type' => 'post',
							    'posts_per_page' => 4
							  );
							  $st_query = new WP_Query( $args );
							?>
							<?php if ( $st_query->have_posts() ): ?>
							  <?php while ( $st_query->have_posts() ) : $st_query->the_post(); ?>
								<?php $item = lpa_activity_item( get_the_ID() ); ?>
								<li class=" fx-col fx-col-100-xs fx-col-50-s"><div class="event_time"><?php echo lpa_activity_badge( $item['status'] ); ?><?php echo esc_html( $item['when'] ); ?></div>
									<a class="event_tit" href="<?php echo esc_url( $item['link'] ); ?>"<?php if ( $item['external'] ) echo ' target="_blank" rel="noopener"'; ?>><?php echo esc_html( lpa_activity_title( get_the_ID() ) ); ?></a>
								</li>
								<?php endwhile; ?>
	<?php else: ?>
	  <p>新しい記事はありません</p>
	<?php endif; ?>
							</ul>
					</div>
<a class="link_button-nor" href="<?php echo home_url(); ?>/activity/"><span>その他の活動情報の一覧はこちら</span></a>
				</div>
		</section>
	</main>
<?php get_footer(); ?>