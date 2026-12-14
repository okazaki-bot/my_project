
<?php if ( !is_home() && !is_front_page() ) : ?>
<div class="breadcrumbs">
	<div class="contentArea__inner content_center cf">
    <?php if(function_exists('bcn_display'))
    {
        bcn_display();
    }?>
    </div>
</div>
<?php endif; ?>

<div class="pagetop mb_30">
			<a href="#" class="pagetop_button eng"><span>PAGE&nbsp;TOP</span></a>
		</div>
	<footer class="footer_content">
		<div class="contentArea__inner content_center cf">
			<div class="footer_content_left">
				<img src="<?php echo get_template_directory_uri(); ?>/img/top/footer_logo.png" alt="一般社団法人ライフプランアドバイザー協会">
			</div>
			<div class="footer_content_right fx-row">
				<ul class="footer_nav01 fx-col-33-s fx-col-50-xs">
					<li><a href="<?php echo home_url(); ?>">トップ</a></li>
					<li><a href="<?php echo home_url(); ?>/about/">当協会について</a></li>
					<li><a href="<?php echo home_url(); ?>/flow/">相談の流れ</a></li>
					<li><a href="<?php echo home_url(); ?>/advisor/">アドバイザー紹介</a></li>
					<li><a href="<?php echo home_url(); ?>/voice/">お客様の声</a></li>
					<li><a href="<?php echo home_url(); ?>/activity/">活動情報</a></li>
				</ul>
				<ul class="footer_nav02 fx-col-33-s fx-col-50-xs">
					<li><a href="<?php echo home_url(); ?>/about/#about_spending">人生の三大支出</a></li>
					<li class="ico_type2"><a href="<?php echo home_url(); ?>/house/">住宅購入とお金</a></li>
					<li class="ico_type2"><a href="<?php echo home_url(); ?>/education/">教育とお金</a></li>
					<li class="ico_type2"><a href="<?php echo home_url(); ?>/old/">老後とお金</a></li>
					<li class="footer_heading">加入企業様</li>
					<li class="ico_type2"><a href="<?php echo home_url(); ?>/seminar/">マネーセミナー</a></li>
					<li class="ico_type2"><a href="<?php echo home_url(); ?>/cubic/">CUBIC適性検査</a></li>
					<li class="ico_type2"><a href="<?php echo home_url(); ?>/members_downloadpage/">ニュースレターDL</a></li>
				</ul>
				<ul class="footer_nav03 fx-col-33-s fx-col-50-xs">
					<!-- <li><a href="<?php echo home_url(); ?>/">ブログ</a></li> -->
					<li><a href="<?php echo home_url(); ?>/inquiry/">加入希望者の方へ</a></li>
					<li><a href="<?php echo home_url(); ?>/outline/">協会概要</a></li>
					<li><a href="<?php echo home_url(); ?>/privacy/">プライバシーポリシー</a></li>
				</ul>
			</div>
		</div>
		<div class="copyright">COPYRIGHT (C) <script type="text/javascript">document.write(new Date().getFullYear());</script> 一般社団法人ライフプランアドバイザー協会 All Rights Reserved.</div>
	</footer>
</div>

<?php wp_footer(); ?>
</body>
</html>