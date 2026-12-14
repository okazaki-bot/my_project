set -e
W="/opt/php-7.4/bin/php /usr/bin/wp"
IMG=wp-content/themes/main/img/adviser
C=$($W post create --post_type=lpa_company --post_status=draft --menu_order=10 --post_title='辻木材株式会社' --porcelain 2>/dev/null)
$W post meta update $C area hokkaido >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92049-0111+%E5%8C%97%E6%B5%B7%E9%81%93%E5%8C%97%E6%96%97%E5%B8%82%E4%B8%83%E9%87%8D%E6%B5%9C%EF%BC%98%E4%B8%81%E7%9B%AE%EF%BC%99%E2%88%92%EF%BC%91%EF%BC%92/@41.8236679,140.6872195,17z/data=!3m1!4b1!4m5!3m4!1s0x5f9ef6cdfd37f8b1:0x57953bdd0e089540!8m2!3d41.8236639!4d140.6894082' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒049-0111 北海道北斗市七重浜8-9-12' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 0138-49-6030 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C freedial 0120-36-1370 >/dev/null 2>&1; $W post meta update $C _freedial field_lpa_co_free >/dev/null 2>&1
$W post meta update $C email tsujinet@ms5.ncv.ne.jp >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='加藤 宏樹' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'かとう ひろき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'ライフプランから始まる家づくり' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '人生の三大資金と言われている住宅・教育・老後のことまでをしっかり考えて、今支払っていける金額ではなく、将来にわたって安心・安全に支払っていける金額を計画し、ご提案いたします。
無理のないご計画で、楽しい家づくりをお手伝いさせていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_katou.jpg" ] && $W media import "$IMG/adviser_katou.jpg" --post_id=$A --featured_image --title='加藤 宏樹' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_katou.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=20 --post_title='畠山 正浩' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'はたけやま まさひろ' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '楽しい『家づくり』はライフプランから' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '『家づくり』は、一生涯にわたる重大な計画のひとつです。
私たちは、将来ご家族が安心して生活できる様に住まいや教育、老後などたくさんの事を一緒に考えライフプランを進めてから無理のない借入計画をご提案させていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_hatakeyama.jpg" ] && $W media import "$IMG/adviser_hatakeyama.jpg" --post_id=$A --featured_image --title='畠山 正浩' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_hatakeyama.jpg"
echo "company $C draft 辻木材株式会社"
C=$($W post create --post_type=lpa_company --post_status=draft --menu_order=20 --post_title='ワコウ建設株式会社' --porcelain 2>/dev/null)
$W post meta update $C area touhoku >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92031-0823+%E9%9D%92%E6%A3%AE%E7%9C%8C%E5%85%AB%E6%88%B8%E5%B8%82%E6%B9%8A%E9%AB%98%E5%8F%B0%EF%BC%91%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%99%E2%88%92%EF%BC%91%EF%BC%92/@40.5073449,141.5344021,17z/data=!3m1!4b1!4m5!3m4!1s0x5f9b525a21a7d6e7:0xc0585dea375ffa79!8m2!3d40.5073408!4d141.5365908' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒031-0823 青森県八戸市湊高台1-19-12' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 0178-35-3700 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C email fukahata@wacohome.co.jp >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
$W post meta update $C url http://www.wacohome.co.jp/ >/dev/null 2>&1; $W post meta update $C _url field_lpa_co_url >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='深畑 浩之' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'ふかはた ひろゆき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '住宅ローンの返済を月々返済で考えていませんか？' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '「住宅ローンはいくら借りられるか？」で考えてはいけません。いくらなら返していけるか？だと私は思います。ただし、単純に月々返済で住宅ローンを考えるのではなく、家族が仲良く居られる、趣味や生きがいを持って毎日充実した生活を送る事ができる様に、ライフプランから逆算してご提案する資金計画を行っています。
ライフプランを通し、お客様が今以上に幸せになる為の家づくりをお手伝いします。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_fukahata.jpg" ] && $W media import "$IMG/adviser_fukahata.jpg" --post_id=$A --featured_image --title='深畑 浩之' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_fukahata.jpg"
echo "company $C draft ワコウ建設株式会社"
C=$($W post create --post_type=lpa_company --post_status=publish --menu_order=30 --post_title='太田建設株式会社' --porcelain 2>/dev/null)
$W post meta update $C area touhoku >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92992-0023+%E5%B1%B1%E5%BD%A2%E7%9C%8C%E7%B1%B3%E6%B2%A2%E5%B8%82%E4%B8%8B%E8%8A%B1%E6%B2%A2%EF%BC%93%E4%B8%81%E7%9B%AE%EF%BC%98%E2%88%92%EF%BC%96%EF%BC%90/@37.9181008,140.1288885,17z/data=!3m1!4b1!4m5!3m4!1s0x5f8af05bc1faacc5:0x4bc62fc1c1802c72!8m2!3d37.9180966!4d140.1310772' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒992-0023 山形県米沢市下花沢3-8-60' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 0238-21-1611 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C url http://www.ohta-kensetu.co.jp >/dev/null 2>&1; $W post meta update $C _url field_lpa_co_url >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='青木 寛' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'あおき ひろし' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '末永いお付き合いでロングサポート' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'ご家族皆さまの将来まで考えた、バランスの取れたライフプランをご提案します。
住宅ローンやメンテナンスも含めた、将来に渡ったお付き合いができるように、ご計画のお手伝いをさせていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_aoki.jpg" ] && $W media import "$IMG/adviser_aoki.jpg" --post_id=$A --featured_image --title='青木 寛' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_aoki.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=20 --post_title='鈴木 智和' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'すずき ともかず' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '明るいご家庭はライフプランから' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'ほとんどの方は、住宅を購入されるとき住宅ローンを組まれます。なかには、無理なローンを組み苦労されている方もおられます。マイホームを持つことはとても素晴らしいことですが、その為にご家族やご自分の趣味などを犠牲にしてしまうのはとても悲しい事だと思います。
我々、ライフプランアドバイザーは、皆さまのご家族が明るく幸せに暮せるように、将来にわたり安心・安全な資金計画をご提案いたします。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_suzuki.jpg" ] && $W media import "$IMG/adviser_suzuki.jpg" --post_id=$A --featured_image --title='鈴木 智和' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_suzuki.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=30 --post_title='髙橋 将太' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'たかはし しょうた' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'ライフプランが家づくりの第一歩' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'お客様のほとんどが、「家を建てるには何からはじめれば良いか分からない」と感じています。家づくりで一番最初にするべきことは、ライフプランと資金計画を通して、無理なく返済できる金額を把握することだと思います。家を建てて終わりではなく、そこからが新生活の始まりです。新生活をより充実したものにする為に、ひとりひとりに寄り添ったライフプランと資金計画をご提案します。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_takahashi_s.jpg.jpg" ] && $W media import "$IMG/adviser_takahashi_s.jpg.jpg" --post_id=$A --featured_image --title='髙橋 将太' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_takahashi_s.jpg.jpg"
echo "company $C publish 太田建設株式会社"
C=$($W post create --post_type=lpa_company --post_status=draft --menu_order=40 --post_title='株式会社建装' --porcelain 2>/dev/null)
$W post meta update $C area touhoku >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92990-0805+%E5%B1%B1%E5%BD%A2%E7%9C%8C%E5%B1%B1%E5%BD%A2%E5%B8%82%E6%AA%80%E9%87%8E%E5%89%8D%EF%BC%91%EF%BC%93%E2%88%92%EF%BC%92/@38.2952718,140.3213973,17z/data=!3m1!4b1!4m5!3m4!1s0x5f8bc8681e4c1dbd:0xd44f0f800d4eeab!8m2!3d38.2952676!4d140.323586' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒990-0805 山形県山形市壇野前13-2' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 023-684-7553 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C freedial 0120-847-553 >/dev/null 2>&1; $W post meta update $C _freedial field_lpa_co_free >/dev/null 2>&1
$W post meta update $C fax 023-681-7609 >/dev/null 2>&1; $W post meta update $C _fax field_lpa_co_fax >/dev/null 2>&1
$W post meta update $C email iiie@kenso.biz >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
$W post meta update $C url http://www.kenso.biz/ >/dev/null 2>&1; $W post meta update $C _url field_lpa_co_url >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='長谷部 由香' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'はせべ ゆか' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '建てた後も安心な家づくりをしませんか？' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '建てた後も、ご家族が笑顔で安心して過ごしていただける資金計画を提案いたします！' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_hasebe.jpg" ] && $W media import "$IMG/adviser_hasebe.jpg" --post_id=$A --featured_image --title='長谷部　由香' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_hasebe.jpg"
echo "company $C draft 株式会社建装"
C=$($W post create --post_type=lpa_company --post_status=draft --menu_order=50 --post_title='株式会社江原工務店' --porcelain 2>/dev/null)
$W post meta update $C area kanto >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92250-0852+%E7%A5%9E%E5%A5%88%E5%B7%9D%E7%9C%8C%E5%B0%8F%E7%94%B0%E5%8E%9F%E5%B8%82%E6%A0%A2%E5%B1%B1%EF%BC%92%EF%BC%97%EF%BC%92%EF%BC%93%E2%88%92%EF%BC%91/@35.3119277,139.1404687,17z/data=!3m1!4b1!4m5!3m4!1s0x6019a6e9d6c9a24b:0x8dffee70293279b4!8m2!3d35.3119233!4d139.1426574' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒250-0852 神奈川県小田原市栢山2723-1' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C freedial 0800-111-1710 >/dev/null 2>&1; $W post meta update $C _freedial field_lpa_co_free >/dev/null 2>&1
$W post meta update $C email info@ebarakoumuten.co.jp >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='蓬田 勝彦' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'よもぎた かつひこ' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '幸せな家族づくりはライフプランから' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '家づくりに大切なことは、借りられる金額ではなく返せる金額を把握されること。
今、支払える金額ではなく、今後必要となる教育・住宅・老後の資金をライフプラン（人生計画）から、無理のない資金計画を提案します。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_yomogita.jpg" ] && $W media import "$IMG/adviser_yomogita.jpg" --post_id=$A --featured_image --title='蓬田 勝彦' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_yomogita.jpg"
echo "company $C draft 株式会社江原工務店"
C=$($W post create --post_type=lpa_company --post_status=draft --menu_order=60 --post_title='株式会社秋葉工務店' --porcelain 2>/dev/null)
$W post meta update $C area kanto >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92266-0026+%E5%8D%83%E8%91%89%E7%9C%8C%E5%8D%83%E8%91%89%E5%B8%82%E7%B7%91%E5%8C%BA%E5%8F%A4%E5%B8%82%E5%A0%B4%E7%94%BA%EF%BC%94%EF%BC%97%EF%BC%94%E2%88%92%EF%BC%93%EF%BC%99/@35.5491141,140.1466794,17z/data=!3m1!4b1!4m5!3m4!1s0x60229a2ec41bb109:0x8d33dfe2667c0804!8m2!3d35.5491098!4d140.1488681' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒266-0026 千葉県千葉市緑区古市場町474-39' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 043-266-6874 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C email akiba-k@tbm.t-com.ne.jp >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='秋葉 智' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'あきば さとし' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '将来を見据えたライフプランで賢く家づくり' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '将来への不安はその先に何が起きるかがわからないからではないでしょうか？人生設計を建てて提案する「ライフプラン」で大切な家族が安心して暮らせるように資金面からサポートさせていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/advisor_akiba.satoshi.jpg" ] && $W media import "$IMG/advisor_akiba.satoshi.jpg" --post_id=$A --featured_image --title='秋葉 智' --porcelain >/dev/null 2>&1 || echo "NOIMG advisor_akiba.satoshi.jpg"
echo "company $C draft 株式会社秋葉工務店"
C=$($W post create --post_type=lpa_company --post_status=publish --menu_order=70 --post_title='株式会社エスホーム' --porcelain 2>/dev/null)
$W post meta update $C area kanto >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92321-0901+%E6%A0%83%E6%9C%A8%E7%9C%8C%E5%AE%87%E9%83%BD%E5%AE%AE%E5%B8%82%E5%B9%B3%E5%87%BA%E7%94%BA%EF%BC%93%EF%BC%95%EF%BC%96%EF%BC%93%E2%88%92%EF%BC%93/@36.5848047,139.9361142,17z/data=!3m1!4b1!4m5!3m4!1s0x601f60cd1dde4c0d:0x7addad8758969c1a!8m2!3d36.5848004!4d139.9383029' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒321-0901 栃木県宇都宮市平出町3563-3' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 028-613-6606 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C email mail@shome.co.jp >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=10 --post_title='西村 寛' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'にしむら ひろし' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '一番の悩みを解決します！' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '家づくりの心配事で一番多い事はお金の事。
ここで間違えると、あなたの人生が大きく変わってしまいます。
競売物件の売却を仕事にしていた私だからこそ実感するその事実。
将来まで安心できる家づくりを一緒にしましょう！' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_nishimura.jpg" ] && $W media import "$IMG/adviser_nishimura.jpg" --post_id=$A --featured_image --title='西村 寛' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_nishimura.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=20 --post_title='手塚 出' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'てつか いずる' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '貯金が出来る家づくりで、建てた後も安心' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '家づくりは、一生での一大イベントです。ライフプランを御提案することにより、家計に無理のない家づくりが実現できる事でしょう。いくら借りられるではなく、いくら返せるか。そしていくら貯金できるかが重要なのです。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_tetsuka.jpg" ] && $W media import "$IMG/adviser_tetsuka.jpg" --post_id=$A --featured_image --title='手塚 出' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_tetsuka.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=30 --post_title='大関 あかり' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'おおぜき あかり' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'ずっと幸せで安心な暮らしを続けるために' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'お家づくりはとても高価なお買い物です。そして、人生ではそれ以外にも様々なことでたくさんお金がかかります。ライフプランできちんと将来のシミュレーションをして、お金の不安を取り除き、幸せな暮らしを築いていきましょう。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/advisor_ozeki.jpg" ] && $W media import "$IMG/advisor_ozeki.jpg" --post_id=$A --featured_image --title='大関 あかり' --porcelain >/dev/null 2>&1 || echo "NOIMG advisor_ozeki.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=40 --post_title='金井 博之' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'かない ひろゆき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '借りられる額と無理なく返済できる額は違います' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'みなさんにとって住まい作りでもっとも大切な事は何ですか？間取りですが？それともデザインですか？私は新築住宅提案と不動産販売の経験があります。不動産販売では泣く泣く家を手放される方も見てきました。せっかくご縁を頂いたお客様にそんな悲しい思いをして欲しくありません。しっかり将来を見据えたライフプランのお手伝いをさせて頂きます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_kanai.jpg" ] && $W media import "$IMG/adviser_kanai.jpg" --post_id=$A --featured_image --title='金井 博之' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_kanai.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=50 --post_title='寺内 裕俊' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'てらうち ひろとし' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '幸せの家作りはライフプランから' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '自身も家作りの際に、ライフプランの提案をされたことで、安心して家作りと向き合うことが出来ました。建てて終わりではなく、建ててからも安心、幸せな家作りをサポートします。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_terauchi.jpg.jpg" ] && $W media import "$IMG/adviser_terauchi.jpg.jpg" --post_id=$A --featured_image --title='寺内 裕俊' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_terauchi.jpg.jpg"
echo "company $C publish 株式会社エスホーム"
C=$($W post create --post_type=lpa_company --post_status=draft --menu_order=80 --post_title='とちの木ホーム(塚本産業株式会社)' --porcelain 2>/dev/null)
$W post meta update $C area kanto >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%81%A8%E3%81%A1%E3%81%AE%E6%9C%A8%E3%83%9B%E3%83%BC%E3%83%A0(%E5%A1%9A%E6%9C%AC%E7%94%A3%E6%A5%AD%E6%A0%AA%E5%BC%8F%E4%BC%9A%E7%A4%BE)/@36.4388431,140.0211107,17z/data=!3m1!4b1!4m5!3m4!1s0x6021fd59fd3851e1:0x6845f28eab856b24!8m2!3d36.4388388!4d140.0233047?hl=ja' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒321-4305 栃木県真岡市荒町57-18' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 0129-951-677 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C url http://www.tsuka-ie.com/ >/dev/null 2>&1; $W post meta update $C _url field_lpa_co_url >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='中村 正則' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'なかむら まさのり' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '安心、安全な家づくりをサポート致します！' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '住宅購入は、多くの方にとって、一生に一度の大事業。絶対に失敗をして頂きたくないですし、後悔もして頂きたくない。では、失敗しない為には、どうすればよいのか？その最善の選択が、ライフプランを作成することだと確信しております。ライフプランを作成することによって、今後のご家族の資産の増減を明確にし、将来を見通すことが出来ます。将来に対する、漠然とした不安から解放され、安心して家づくりに取り組んでいただけます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_nakamura.jpg" ] && $W media import "$IMG/adviser_nakamura.jpg" --post_id=$A --featured_image --title='中村　正則' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_nakamura.jpg"
echo "company $C draft とちの木ホーム(塚本産業株式会社)"
C=$($W post create --post_type=lpa_company --post_status=publish --menu_order=90 --post_title='株式会社アニバーサリーホーム' --porcelain 2>/dev/null)
$W post meta update $C area chubu >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92474-0053+%E6%84%9B%E7%9F%A5%E7%9C%8C%E5%A4%A7%E5%BA%9C%E5%B8%82%E6%9F%8A%E5%B1%B1%E7%94%BA%EF%BC%93%E4%B8%81%E7%9B%AE%EF%BC%92%EF%BC%93%EF%BC%96/@35.0180015,136.9478249,17z/data=!3m1!4b1!4m5!3m4!1s0x60037d7b671a6fbb:0x6d07b6f9bd3ef671!8m2!3d35.0179971!4d136.9500136' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒474-0053 愛知県大府市柊山町3-236' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 0562-45-6337 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C freedial 0120-65-6337 >/dev/null 2>&1; $W post meta update $C _freedial field_lpa_co_free >/dev/null 2>&1
$W post meta update $C fax 0562-44-6355 >/dev/null 2>&1; $W post meta update $C _fax field_lpa_co_fax >/dev/null 2>&1
$W post meta update $C url http://www.anniversary-home.jp/ >/dev/null 2>&1; $W post meta update $C _url field_lpa_co_url >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=10 --post_title='中西 雅種' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'なかにし まさかず' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '将来の安心は家族の現状把握からスタート' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '資金計画、人生計画は現状把握そして統計、情報と詳細な計算を基に無理のないライフプランを提案します。特に30代のご夫婦で先が見えない、不安をお持ちのかたには、初めの資金計画から購入後の人生設計までアドバイスしています。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_nakanishi.jpg" ] && $W media import "$IMG/adviser_nakanishi.jpg" --post_id=$A --featured_image --title='中西 雅種' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_nakanishi.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=20 --post_title='橋本 浩晃' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'はしもと ひろあき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'まずはライフプランから' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '理想の住まいづくりは資金計画からのスタートになります。
創造通りの家が出来たとしても返済に追われ、以前の生活よりも貧しい生活なんて・・・。
まずはご相談ください。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_hashimoto.jpg" ] && $W media import "$IMG/adviser_hashimoto.jpg" --post_id=$A --featured_image --title='橋本 浩晃' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_hashimoto.jpg"
echo "company $C publish 株式会社アニバーサリーホーム"
C=$($W post create --post_type=lpa_company --post_status=publish --menu_order=100 --post_title='伊藤建設株式会社' --porcelain 2>/dev/null)
$W post meta update $C area chubu >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92937-0033+%E5%AF%8C%E5%B1%B1%E7%9C%8C%E9%AD%9A%E6%B4%A5%E5%B8%82%E5%B3%B6%E5%B0%BB%EF%BC%91%EF%BC%93%EF%BC%94%EF%BC%96/@36.7898294,137.468744,17z/data=!3m1!4b1!4m5!3m4!1s0x5ff7bafb1071e06f:0x2f8f7e4b60cfc64a!8m2!3d36.7898251!4d137.4709327' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒937-0033 富山県魚津市島尻1346' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 0765-32-8380 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C fax 0765-32-8841 >/dev/null 2>&1; $W post meta update $C _fax field_lpa_co_fax >/dev/null 2>&1
$W post meta update $C email info@eliane-home.net >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=10 --post_title='伊藤 甚宰' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'いとう じんさい' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'バラ色の人生を送るためには！' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '失敗しない家づくりをするためには、資金計画が最も重要です。『無理なく返せる、月々の住宅ローン返済額』を把握すると共に、これら50年後の家族全員の人生設計を行い、『人生の優先順位』を決めていただきたいと思います。計画をしても、計画通りに人生を送れる事はありません。
しかしながら、計画もしていないのに、計画以上の人生を送れる事も、まずあり得ないのです。バラ色の人生、老後を送れるように、私がライフプラン作成のお手伝いをさせていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_itou_j.jpg" ] && $W media import "$IMG/adviser_itou_j.jpg" --post_id=$A --featured_image --title='伊藤 甚宰' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_itou_j.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=20 --post_title='進藤 早由' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'しんどう さゆき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '家づくりの始めの一歩をサポートします！' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '安心安全な家づくりのためには住宅資金の他に、教育費や老後資金など、『いつ』『どんな目的』でお金が必要なのか将来の収支を可視化するライフプランを作成することが重要です。家づくりの始めの一歩を安心して踏み出せるようにサポートさせていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_shindo.jpg.JPG" ] && $W media import "$IMG/adviser_shindo.jpg.JPG" --post_id=$A --featured_image --title='進藤 早由' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_shindo.jpg.JPG"
echo "company $C publish 伊藤建設株式会社"
C=$($W post create --post_type=lpa_company --post_status=publish --menu_order=110 --post_title='株式会社竹田木材' --porcelain 2>/dev/null)
$W post meta update $C area chubu >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92939-1315+%E5%AF%8C%E5%B1%B1%E7%9C%8C%E7%A0%BA%E6%B3%A2%E5%B8%82%E5%A4%AA%E7%94%B0%EF%BC%94%EF%BC%97%EF%BC%90/@36.6253636,136.9796883,17z/data=!3m1!4b1!4m5!3m4!1s0x5ff7878ec03f540d:0x8631a1ef43a45993!8m2!3d36.6253593!4d136.981877' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒939-1315 富山県砺波市太田470' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 0763-32-1294 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C email info@tulip-h.com >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=10 --post_title='竹田 敏信' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'たけだ としのぶ' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'ライフプランから始める失敗しない家づくりのススメ！' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '家づくりを始めると、どうしても家を建てる事だけを最優先に考えてしまいます。しかし、家を建てた後には住宅ローンの支払いが待ってますし、たとえ現金で建てた人であっても、当然維持費などのお金は必要になってきます。
また、その他にも教育費など様々のお金の支出は増えていきます。そこで、事前に将来必要になるであろうお金の事も含めて、人生予測をしておく事、ご家族のライフプランをまず最初に考えておくことが、家づくりを進める上では最も大事なことだと思います。
『ライフプランから始める失敗しない家づくり』、私はおススメします。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_takeda_t.jpg" ] && $W media import "$IMG/adviser_takeda_t.jpg" --post_id=$A --featured_image --title='竹田 敏信' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_takeda_t.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=20 --post_title='竹田 昌代' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'たけだ まさよ' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '家計の収支分析から始めましょう' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '住宅購入を考えたら、まずは家計を見直し、将来のライフプランを立ててみましょう。人生三大支出、住宅購入、子供の教育資金、老後の生活に安心を持って頂けるよう、精一杯お手伝いします。
ライフプランのご提案から住宅資金計画まで、総合的にサポートします。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_takeda_m.jpg" ] && $W media import "$IMG/adviser_takeda_m.jpg" --post_id=$A --featured_image --title='竹田 昌代' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_takeda_m.jpg"
echo "company $C publish 株式会社竹田木材"
C=$($W post create --post_type=lpa_company --post_status=draft --menu_order=120 --post_title='株式会社ホームアシスト' --porcelain 2>/dev/null)
$W post meta update $C area chubu >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92417-0056+%E9%9D%99%E5%B2%A1%E7%9C%8C%E5%AF%8C%E5%A3%AB%E5%B8%82%E6%97%A5%E4%B9%83%E5%87%BA%E7%94%BA%EF%BC%91%EF%BC%91%EF%BC%97%E2%88%92%EF%BC%93/@35.1647058,138.6642118,17z/data=!4m13!1m7!3m6!1s0x601bd4ccd56f5d45:0xd825dba7f28820f2!2z44CSNDE3LTAwNTYg6Z2Z5bKh55yM5a-M5aOr5biC5pel5LmD5Ye655S677yR77yR77yX4oiS77yT!3b1!8m2!3d35.1647014!4d138.6664005!3m4!1s0x601bd4ccd56f5d45:0xd825dba7f28820f2!8m2!3d35.1647014!4d138.6664005?hl=ja&authuser=0' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒417-0056 静岡県富士市日乃出町117−3' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel '545−53-1468' >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C email home@h-assist.com >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
$W post meta update $C url http://h-assist.com/ >/dev/null 2>&1; $W post meta update $C _url field_lpa_co_url >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='清水 康行' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'しみず やすゆき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '私には、家を建てて頂くお客様を守る責任があります' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'どんな素敵なお家でも、その中で⽣活するご家族が幸せでなければ、何の意味もありません。だから私はライフプランを第⼀に考え幸せな家族を増やしたいという思いで、本当に安⼼して家作りをする為のお⼿伝いをさせて頂きます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/advisor_shimizu.jpg" ] && $W media import "$IMG/advisor_shimizu.jpg" --post_id=$A --featured_image --title='清水 康行' --porcelain >/dev/null 2>&1 || echo "NOIMG advisor_shimizu.jpg"
echo "company $C draft 株式会社ホームアシスト"
C=$($W post create --post_type=lpa_company --post_status=publish --menu_order=130 --post_title='大井建設工業株式会社' --porcelain 2>/dev/null)
$W post meta update $C area chubu >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92389-0207+%E9%95%B7%E9%87%8E%E7%9C%8C%E5%8C%97%E4%BD%90%E4%B9%85%E9%83%A1%E5%BE%A1%E4%BB%A3%E7%94%B0%E7%94%BA%E9%A6%AC%E7%80%AC%E5%8F%A3%EF%BC%91%EF%BC%96%EF%BC%97%EF%BC%90%E2%88%92%EF%BC%97%EF%BC%94/@36.328599,138.5130967,17z/data=!3m1!4b1!4m5!3m4!1s0x601dcc2e9760adbf:0x63ed902d8f81d93c!8m2!3d36.328599!4d138.5130967?hl=ja&authuser=0' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒389-0207 長野県北佐久郡御代田町馬瀬口1670-74' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 0267-32-3333 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C email info@ooi-kensetsu.co.jp >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=10 --post_title='木田 卓也' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'きだ たくや' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '将来を見据えた、無理のない資金計画を提案します！' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '多くの方々にとって、人生で一番大きい買い物と言っても過言ではない夢のマイホーム。
ただ、家は建てて終わりではなく、その後の暮らしが豊かで幸せであることが大前提です。
私は皆様の家づくりについて、ライフプランのご提案からサポートさせて頂きます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/advisor_kida.t.jpg" ] && $W media import "$IMG/advisor_kida.t.jpg" --post_id=$A --featured_image --title='木田 卓也' --porcelain >/dev/null 2>&1 || echo "NOIMG advisor_kida.t.jpg"
echo "company $C publish 大井建設工業株式会社"
C=$($W post create --post_type=lpa_company --post_status=publish --menu_order=140 --post_title='株式会社モリシタ・アット・ホーム' --porcelain 2>/dev/null)
$W post meta update $C area kinki >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92670-0085+%E5%85%B5%E5%BA%AB%E7%9C%8C%E5%A7%AB%E8%B7%AF%E5%B8%82%E5%B1%B1%E5%90%B9%EF%BC%92%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%92%E2%88%92%EF%BC%93%EF%BC%90/@34.8573263,134.6604538,17z/data=!3m1!4b1!4m5!3m4!1s0x35551e2aa9412e59:0x1756fd29685921f0!8m2!3d34.8573219!4d134.6626425' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒670-0085　兵庫県姫路市山吹2-12-30' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 079-295-2110 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C freedial 0120-736-066 >/dev/null 2>&1; $W post meta update $C _freedial field_lpa_co_free >/dev/null 2>&1
$W post meta update $C email newh@m-house.co.jp >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='森下 泰成' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'もりした やすなり' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '成功する家づくりは建ててからが大事！' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '家づくりは建てて終わりでなく、建ててからがスタートです。家族が健康で仲良く暮らすことがなにより大事です。そのためには背伸びしない無理ないお支払い計画と、大きな視野での人生設計（ライフプラン）が不可欠となります。家づくりは料理と似ています。
きちんとした『下ごしらえ』があってこそ、いい人生が築けます。
まずは『人生の出汁』ライフプランをしてから家づくりをスタートされてみませんか？' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_morishita.jpg" ] && $W media import "$IMG/adviser_morishita.jpg" --post_id=$A --featured_image --title='森下 泰成' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_morishita.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=20 --post_title='蔭山 亜希' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'かげやま あき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'ライフプランは家づくりの第一歩！' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '家は同じものが建てれても、ライフプランが同じ人なんていません。家を買うタイミングも条件も違えば資金計画のアドバイスもかわってきます。ですから家を売るアドバイザー側もみな同じ資金計画ではいけないと私は思います。
家づくりで一番大事なのはいくら払うのかではなく、最後まできちんと払っていけるのかどうかなのです。ライフプランの先にはきっと楽しい家づくりが待ってます！' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_kageyama.jpg" ] && $W media import "$IMG/adviser_kageyama.jpg" --post_id=$A --featured_image --title='蔭山 亜希' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_kageyama.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=30 --post_title='山下 友凡' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'やました ともつね' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'ライフプランからの無理のない資金計画' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'ライフプランを立てるということは、人生の優先順位（何にお金をかけるか？）を明確にすることにより、生涯のお金の収支を把握することができます。また、自分たちでは把握できていない使途不明金額もはっきりできますので、家計の見直しもできます。
まずはしっかりとライフプランをたて、無理のない資金計画をたて、安心して暮らしていただけるお手伝いをさせていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_yamashita.jpg" ] && $W media import "$IMG/adviser_yamashita.jpg" --post_id=$A --featured_image --title='山下 友凡' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_yamashita.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=40 --post_title='山﨑 敏宏' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'やまさき としひろ' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '人生の地図、それがライフプランです！' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '人生の終わりは何処へ向かうのか！？誰もが考える時がやってきます。生まれて、結婚して、子育てして老いていく。その人生の中でいろんな出来事があります。出来事のたびにお金というものがついてまわります。その最たるものが家づくりです。そのことを考えた人生の地図を造り上げる事が『ライフプラン』です。この地図は必ずお役にたちます。
一緒に造りませんか？いつでもお声掛けください。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_yamasaki.jpg" ] && $W media import "$IMG/adviser_yamasaki.jpg" --post_id=$A --featured_image --title='山﨑 敏宏' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_yamasaki.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=50 --post_title='近藤 芳城' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'こんどう よしき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'ライフプランで安心な家づくりを' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '家づくりを進めるにあたって避けて通れない資金の問題。ライフプランを通して、無理のない返済計画をしっかりと行い、将来の人生設計をサポートします。住宅を購入して人生が終了するわけではありません。ご家族の未来まで考えたライフプランを提案させていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/advisor_kondo.yo.jpg" ] && $W media import "$IMG/advisor_kondo.yo.jpg" --post_id=$A --featured_image --title='近藤 芳城' --porcelain >/dev/null 2>&1 || echo "NOIMG advisor_kondo.yo.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=60 --post_title='岩本 智世' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'いわもと ともよ' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '人生の不安はライフプランで解消しましょう。' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '子供の教育資金、老後の資金、そして家づくり。。。
不安の多い人生ですが、少し先が見通せると安心できると思いませんか？
人生で一番大きな支出の家づくりですが、建ててゴールではなく、
建てた後に笑顔で安心して暮らしていけることが大事です。
そのためにライフプランで少し先を確認してみましょう。
無理の無い資金計画をたて、笑顔で暮らしていただけるお手伝いをさせていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_iwamoto.jpg" ] && $W media import "$IMG/adviser_iwamoto.jpg" --post_id=$A --featured_image --title='岩本 智世' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_iwamoto.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=70 --post_title='鳥取 由実子' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'とっとり ゆみこ' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'まずライフプランをお勧め致します。' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '「月々〇万円なら支払える」から、借り入れできる金額を計算する事が多いですがその金額が変化する生活スタイルの中でも支払っていけるのか？はまた別の話です。まず、しっかりと生涯のライフプランを立て変化する生活スタイルの中でも無理なく返済できる計画をご提案させて頂きます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_tottori.jpg" ] && $W media import "$IMG/adviser_tottori.jpg" --post_id=$A --featured_image --title='鳥取 由実子' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_tottori.jpg"
echo "company $C publish 株式会社モリシタ・アット・ホーム"
C=$($W post create --post_type=lpa_company --post_status=publish --menu_order=150 --post_title='株式会社トミタ' --porcelain 2>/dev/null)
$W post meta update $C area kinki >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92629-2503+%E4%BA%AC%E9%83%BD%E5%BA%9C%E4%BA%AC%E4%B8%B9%E5%BE%8C%E5%B8%82%E5%A4%A7%E5%AE%AE%E7%94%BA%E5%91%A8%E6%9E%B3%EF%BC%91%EF%BC%99%EF%BC%95%EF%BC%94%E2%88%92%EF%BC%91/@35.5866336,135.093338,17z/data=!3m1!4b1!4m5!3m4!1s0x5fff961967338ceb:0x2ed8d82ea07f6ee7!8m2!3d35.5866293!4d135.0955267' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒629-2503 京都府京丹後市大宮町周枳1954-1' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C freedial 0120-046-855 >/dev/null 2>&1; $W post meta update $C _freedial field_lpa_co_free >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=10 --post_title='冨田 健吾' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'とみた けんご' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '漠然とした将来への不安を確信に変えるお手伝い' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '「今の家賃分くらいなら払っていけそう」と多くの方が漠然とおっしゃられます。本当にそうでしょうか？家を建てた後も、子育てや車の買い替え、老後の生活までライフイベントは盛りだくさん。しかし、安易な資金計画はそれらを妨げてしまいます。
そんな漠然とした不安を見える化し、安心して家づくりに臨んでいただくお手伝いをいたします。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_tomita_k.jpg" ] && $W media import "$IMG/adviser_tomita_k.jpg" --post_id=$A --featured_image --title='冨田 健吾' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_tomita_k.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=20 --post_title='冨田 広樹' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'とみた ひろき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'ライフプランから始まるマイホーム計画' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body '子どもさんの成長を含めた、将来のライフプランのご提案をもとに、家づくりをトータル的にサポートさせていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/adviser_tomita_h.jpg" ] && $W media import "$IMG/adviser_tomita_h.jpg" --post_id=$A --featured_image --title='冨田 広樹' --porcelain >/dev/null 2>&1 || echo "NOIMG adviser_tomita_h.jpg"
echo "company $C publish 株式会社トミタ"
C=$($W post create --post_type=lpa_company --post_status=publish --menu_order=160 --post_title='株式会社ダイコーホーム' --porcelain 2>/dev/null)
$W post meta update $C area kinki >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.co.jp/maps/place/%E3%80%92520-0106+%E6%BB%8B%E8%B3%80%E7%9C%8C%E5%A4%A7%E6%B4%A5%E5%B8%82%E5%94%90%E5%B4%8E%EF%BC%91%E4%B8%81%E7%9B%AE%EF%BC%91%EF%BC%96%E2%88%92%EF%BC%92%EF%BC%91/@35.0494442,135.8708739,17z/data=!3m1!4b1!4m5!3m4!1s0x60010b73270b9479:0x3f31aa0df3dbcfdd!8m2!3d35.0494398!4d135.8730626?hl=ja&authuser=0' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒520-0106 滋賀県大津市唐崎１丁目16-21' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 077-577-2755 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
$W post meta update $C email ikka@daikhome.jp >/dev/null 2>&1; $W post meta update $C _email field_lpa_co_mail >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=publish --menu_order=10 --post_title='寺本 将貴' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'てらもと まさき' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch 'あなたの人生における優先順位はなんでしょうか。一緒に考えてみませんか？' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'あなたの人生における優先順位はなんですか？「お家づくり」「子育て」「趣味」「仕事」「家族」「友人」など、人それぞれ大切にしたいものは違います。あなたの話を聞かせてください。大切にしたいものを考えることで、あなただけのライフプランをつくることが出来ます。いつ、どのくらいお金が必要になるのか？住宅ローンは？教育資金は？老後の蓄えは？漠然とした不安に向き合い、根拠を持って整理していくお手伝いをさせていただきます。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/advisor_teramoto.so.jpg" ] && $W media import "$IMG/advisor_teramoto.so.jpg" --post_id=$A --featured_image --title='寺本 将貴' --porcelain >/dev/null 2>&1 || echo "NOIMG advisor_teramoto.so.jpg"
echo "company $C publish 株式会社ダイコーホーム"
C=$($W post create --post_type=lpa_company --post_status=draft --menu_order=170 --post_title='シーキューブ建築設計' --porcelain 2>/dev/null)
$W post meta update $C area kinki >/dev/null 2>&1; $W post meta update $C _area field_lpa_co_area >/dev/null 2>&1
$W post meta update $C map_url 'https://www.google.com/maps/place/%E3%80%92581-0832+%E5%A4%A7%E9%98%AA%E5%BA%9C%E5%85%AB%E5%B0%BE%E5%B8%82%E5%A0%A4%E7%94%BA%EF%BC%91%E4%B8%81%E7%9B%AE%EF%BC%95%EF%BC%92%E2%88%92%EF%BC%92/@34.6338113,135.6124031,17z/data=!3m1!4b1!4m6!3m5!1s0x600120b400e79333:0xad98566cfa693266!8m2!3d34.6338113!4d135.614978!16s%2Fg%2F1q5bnmp4n!5m1!1e1?entry=ttu&g_ep=EgoyMDI1MDkyOC4wIKXMDSoASAFQAw%3D%3D?hl=ja&authuser=0' >/dev/null 2>&1; $W post meta update $C _map_url field_lpa_co_map >/dev/null 2>&1
$W post meta update $C address '〒581-0832　大阪府八尾市堤町1-52-2' >/dev/null 2>&1; $W post meta update $C _address field_lpa_co_address >/dev/null 2>&1
$W post meta update $C tel 0120-036-833 >/dev/null 2>&1; $W post meta update $C _tel field_lpa_co_tel >/dev/null 2>&1
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=10 --post_title='大澤 康史' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'おおさわ やすふみ' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '家づくりはパートナー選びです' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'ライフプランをすると私には何が一番あってるのかが、わかります。年齢、家族の人数が違うのに同じ予算でいいのでしょうか？車のローン、奨学金があるのに家を建ててもいいのだろうか？まずはご相談下さい。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/1advisor_osawa.jpg" ] && $W media import "$IMG/1advisor_osawa.jpg" --post_id=$A --featured_image --title='大澤 康史' --porcelain >/dev/null 2>&1 || echo "NOIMG 1advisor_osawa.jpg"
A=$($W post create --post_type=lpa_advisor --post_status=draft --menu_order=20 --post_title='北川 舞' --porcelain 2>/dev/null)
$W post meta update $A company $C >/dev/null 2>&1; $W post meta update $A _company field_lpa_ad_company >/dev/null 2>&1
$W post meta update $A kana 'きたがわ まい' >/dev/null 2>&1; $W post meta update $A _kana field_lpa_ad_kana >/dev/null 2>&1
$W post meta update $A catch '' >/dev/null 2>&1; $W post meta update $A _catch field_lpa_ad_catch >/dev/null 2>&1
$W post meta update $A body 'お家を建てた後も、今後のお楽しみや、家族との過ごす時間を楽しんで、安心して過ごせるように人生のお金の収支の計画を立ててみましょう。' >/dev/null 2>&1; $W post meta update $A _body field_lpa_ad_body >/dev/null 2>&1
[ -f "$IMG/advisor_kitagawa.jpg" ] && $W media import "$IMG/advisor_kitagawa.jpg" --post_id=$A --featured_image --title='北川 舞' --porcelain >/dev/null 2>&1 || echo "NOIMG advisor_kitagawa.jpg"
echo "company $C draft シーキューブ建築設計"
