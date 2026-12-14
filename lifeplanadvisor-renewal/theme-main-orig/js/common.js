jQuery(function($){
// 設定
var $width =$(window).width(); // 横幅
var $height =390; // 高さ
var $interval = 3000; // 切り替わりの間隔（ミリ秒）
var $fade_speed = 1000; // フェード処理の早さ（ミリ秒）
$("#slide ul li").css({"position":"relative","overflow":"hidden","width":$width,"height":$height});
$("#slide ul li").hide().css({"position":"absolute","top":0,"left":0});
$("#slide ul li:first").addClass("active").show();
setInterval(function(){
var $active = $("#slide ul li.active");
var $next = $active.next("li").length?$active.next("li"):$("#slide ul li:first");
$active.fadeOut($fade_speed).removeClass("active");
$next.fadeIn($fade_speed).addClass("active");
},$interval);
});

jQuery(function($){
// 設定
var $width =$(window).width(); // 横幅
var $height =390; // 高さ
var $interval = 3000; // 切り替わりの間隔（ミリ秒）
var $fade_speed = 1000; // フェード処理の早さ（ミリ秒）
$("#slide_pc ul li").css({"position":"relative","overflow":"hidden","width":$width,"height":$height});
$("#slide_pc ul li").hide().css({"position":"absolute","top":0,"left":0});
$("#slide_pc ul li:first").addClass("active").show();
setInterval(function(){
var $active = $("#slide_pc ul li.active");
var $next = $active.next("li").length?$active.next("li"):$("#slide_pc ul li:first");
$active.fadeOut($fade_speed).removeClass("active");
$next.fadeIn($fade_speed).addClass("active");
},$interval);
});


$(document).ready(function() {
	  $(".drawer").drawer();
	});







jQuery(function($){

$('.book_slider').slick({
  slidesToShow: 5,
  slidesToScroll: 1,
  autoplay: false,
  autoplaySpeed: 2000,
  dots:true,
  responsive: [{
               breakpoint: 768,
                    settings: {
                         slidesToShow: 3,
                         slidesToScroll: 3,
               }
          },{
               breakpoint: 480,
                    settings: {
                         slidesToShow: 2,
                         slidesToScroll: 2,
                    }
               }
          ]
});
});


jQuery(function($){
	var topBtn=$('.pagetop_button');
topBtn.click(function(){
  $('body,html').animate({
  scrollTop: 0},500);
  return false;
});
});


/* 郵便番号自動入力 */
jQuery(function($){
  $('#zip').keyup(function(event){
    AjaxZip3.zip2addr('address01','','address02','address03');
  })
});


/* telタグをPCでは無効に */
jQuery(function($) {
    if (!isPhone())
        return;

    $('[data-action=call]').each(function() {
        var $ele = $(this);
        $ele.wrap('<a href="tel:' + $ele.data('tel') + '"></a>');
    });
});
function isPhone() {
    return (navigator.userAgent.indexOf('iPhone') > 0 || navigator.userAgent.indexOf('Android') > 0);
}




$(function(){
   // #で始まるアンカーをクリックした場合に処理
   $('a[href^=#]').click(function() {
      // スクロールの速度
      var speed = 400; // ミリ秒
      // アンカーの値取得
      var href= $(this).attr("href");
      // 移動先を取得
      var target = $(href == "#" || href == "" ? 'html' : href);
      // 移動先を数値で取得
      var position = target.offset().top;
      // スムーススクロール
      $('body,html').animate({scrollTop:position}, speed, 'swing');
      return false;
   });
});