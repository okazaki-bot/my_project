<!DOCTYPE html>
<html lang="ja">
<!--[if IE 9]> <html class="ie9"> <![endif]-->
<head>

<meta charset="utf-8">
<meta http-equiv="X-UA-Compatible" content="IE=edge">
<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no" />
<meta name="format-detection" content="telephone=no">

<link rel="stylesheet" href="<?php echo lpa_asset( 'css/fox.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/normalize.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/slick.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/slick-theme.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/top.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/drawer.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/hover.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/common.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/flow.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/education.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/house.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/old.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/about.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/adviser.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/privacy.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/voice.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/member.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/inquiry.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/outline.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/activity.css' ); ?>">
<link rel="stylesheet" href="<?php echo lpa_asset( 'css/theme-a.css' ); ?>">

<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">

<?php wp_head(); ?>
<script>
  (function(i,s,o,g,r,a,m){i['GoogleAnalyticsObject']=r;i[r]=i[r]||function(){
  (i[r].q=i[r].q||[]).push(arguments)},i[r].l=1*new Date();a=s.createElement(o),
  m=s.getElementsByTagName(o)[0];a.async=1;a.src=g;m.parentNode.insertBefore(a,m)
  })(window,document,'script','https://www.google-analytics.com/analytics.js','ga');

  ga('create', 'UA-77775053-2', 'auto');
  ga('send', 'pageview');

</script>

</head>

<body>
<div class="site_content">
	<header class="pc_none">
		<div class="header">
			<div class="header_logo">
				<div class="contentArea__inner content_center">
					<a href="<?php echo home_url(); ?>"><img class="logo_img" src="<?php echo get_template_directory_uri(); ?>/img/top/logo_img.png" alt="一般社団法人 ライフプランアドバイザー協会"></a>
				</div>
			</div>
			<div class="header_navi">
				<ul>
					<li>
						<a href="<?php echo home_url(); ?>/inquiry/">
							<div class="sp_head_contact">
								<img src="<?php echo get_template_directory_uri(); ?>/img/top/contact_ico.png">
								<p>お問合せ</p>
							</div>
						</a>
					</li>
				</ul>
				<div class="drawer drawer--top contentArea__inner content_center">
					<button type="button" class="drawer-toggle drawer-hamburger">
						<span class="sr-only">toggle</span>
						<span class="drawer-hamburger-icon"></span>
						<p class="eng drawer_tit">MENU</p>
					</button>
					<nav class="drawer-nav">
							<ul class="drawer-menu">
								<li>
									<div class="menu_inner">
										<a href="<?php echo home_url(); ?>/about/"><span class="arrow_ico">当協会について</span></a>
									</div>
								</li>
								<li>
									<div class="menu_inner spending_menu">
										<span class="arrow_ico">人生の三大支出</span><br>
										<ul class="sub_menu fx-row">
											<li class="fx-col fx-col-33-xs"><a href="<?php echo home_url(); ?>/house/">住宅購入とお金</a></li>
											<li class="fx-col fx-col-33-xs"><a href="<?php echo home_url(); ?>/education/">教育とお金</a></li>
											<li class="fx-col fx-col-33-xs"><a href="<?php echo home_url(); ?>/old/">老後とお金</a></li>
										</ul>
									</div>
								</li>
								<li>
									<div class="menu_inner">
										<a href="<?php echo home_url(); ?>/flow/"><span class="arrow_ico">相談の流れ</span></a>
									</div>
								</li>
								<li>
									<div class="menu_inner">
										<a href="<?php echo home_url(); ?>/advisor/"><span class="arrow_ico">アドバイザー紹介</span></a>
									</div>
								</li>
								<li>
									<div class="menu_inner">
										<a href="<?php echo home_url(); ?>/voice/"><span class="arrow_ico">お客様の声</span></a>
									</div>
								</li>
								<li>
									<div class="menu_inner">
										<a href="<?php echo home_url(); ?>/activity/"><span class="arrow_ico">活動情報</span></a>
									</div>
								</li>
								<li>
									<div class="menu_inner">
										<a href="<?php echo home_url(); ?>/inquiry/"><span class="arrow_ico">加入希望の方へ</span></a>
									</div>
								</li>
								<li>
									<div class="menu_inner spending_menu member_menu">
										<span class="arrow_ico">加入企業様</span><br>
										<ul class="sub_menu fx-row">
											<li class="fx-col fx-col-50-xs"><a href="<?php echo home_url(); ?>/seminar/">マネーセミナー</a></li>
											<li class="fx-col fx-col-50-xs"><a href="<?php echo home_url(); ?>/cubic/">CUBIC適性検査</a></li>
											<li class="fx-col fx-col-50-xs"><a href="<?php echo home_url(); ?>/members_downloadpage/">ニュースレターDL</a></li>
										</ul>
									</div>
								</li>
								<div class="kuhaku pc_none"></div>
							</ul>
					</nav>
				</div>
			</div>
		</div>
	</header>
	<header class="sp_none">
		<div class="header">
			<div class="header_top-cnt cf">
				<div class="contentArea__inner content_center">
					<div class="header_logo">
							<a href="<?php echo home_url(); ?>"><img class="logo_img" src="<?php echo get_template_directory_uri(); ?>/img/top/logo_img.png" alt="一般社団法人 ライフプランアドバイザー協会"></a>
					</div>
					<div class="link_area">
						<ul>
							<li><a href="<?php echo home_url(); ?>/inquiry/" class="link_button-str"><span>協会加入希望の方はこちら</span></a></li>
							<li class="member_drop">
								<button type="button" class="member_drop_btn" aria-haspopup="true">協会加盟店の方はこちら</button>
								<ul class="member_drop_menu">
									<li><a href="<?php echo home_url(); ?>/seminar/">マネーセミナー</a></li>
									<li><a href="<?php echo home_url(); ?>/cubic/">CUBIC適性検査</a></li>
									<li><a href="<?php echo home_url(); ?>/members_downloadpage/">ニュースレターDL</a></li>
								</ul>
							</li>
						</ul>
					</div>
				</div>
			</div>
			<div class="header_nav-area">
		          	<nav>
		                <ul class="header_nav">
		                    <li><a href="<?php echo home_url(); ?>/about/">当協会について</a></li>
		                    <li class="menu__single">
		                    	<a href="#">人生の三大支出</a>
		                    	<ul class="menu__second-level">
							        <li><a href="<?php echo home_url(); ?>/house/">住宅購入とお金</a></li>
							        <li><a href="<?php echo home_url(); ?>/education/">教育とお金</a></li>
							        <li><a href="<?php echo home_url(); ?>/old/">老後とお金</a></li>
							    </ul>
		                    </li>
		                    <li><a href="<?php echo home_url(); ?>/flow/">相談の流れ</a></li>
		                    <li><a href="<?php echo home_url(); ?>/advisor/">アドバイザー紹介</a></li>
		                    <li><a href="<?php echo home_url(); ?>/voice/">お客様の声</a></li>
		                    <li><a href="<?php echo home_url(); ?>/activity/" class="menu_inner">活動情報</a></li>
		                    <li class="menu__single">
		                    	<a href="#">加入企業様</a>
		                    	<ul class="menu__second-level">
							        <li><a href="<?php echo home_url(); ?>/seminar/">マネーセミナー</a></li>
							        <li><a href="<?php echo home_url(); ?>/cubic/">CUBIC適性検査</a></li>
							        <li><a href="<?php echo home_url(); ?>/members_downloadpage/">ニュースレターDL</a></li>
							    </ul>
		                    </li>
		                </ul>
		            </nav>
		     </div>
		</div>
	</header>