"""サイトを組み立てる。使い方: python3 tools/build.py /tmp/kaigo-out → 確かめてからリポジトリ直下へ上書きコピー（CNAME・.nojekyll・tools は消さない）"""
import json,html,os,shutil,re,sys
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE)
OUT=sys.argv[1] if len(sys.argv)>1 else "/tmp/kaigo-out"
from theme import *
HOST='kaigo.shiokonbu.com';NAME='親の介護 はじめの90日'
FIRST='2026-12-25'   # 最初に公開した日
DATES={}             # 直したページだけ {'/okane/':'2027-01-10'} のように書く
CHECKED='2026年12月25日'  # 出典を確かめた日。数字を直したら必ず更新する

# ---------- 出典（数字はここに書いたページで確かめたものだけを使う）
S=dict(
 kyugyo=('https://www.mhlw.go.jp/seisakunitsuite/bunya/koyou_roudou/koyoukintou/ryouritsu/kaigo/leave/','厚生労働省「介護休業」（介護休業制度特設サイト）'),
 kyuka=('https://www.mhlw.go.jp/seisakunitsuite/bunya/koyou_roudou/koyoukintou/ryouritsu/kaigo/shorttime-leave/','厚生労働省「介護休暇」（介護休業制度特設サイト）'),
 point=('https://www.mhlw.go.jp/seisakunitsuite/bunya/koyou_roudou/koyoukintou/ryouritsu/kaigo/balance/','厚生労働省「仕事と介護の両立ポイント」'),
 kyufu=('https://www.mhlw.go.jp/content/11600000/001741883.pdf','厚生労働省「介護休業給付の内容及び支給申請手続について」'),
 nintei=('https://www.mhlw.go.jp/content/12300000/001349395.pdf','厚生労働省「要介護認定について」'),
 kikan=('https://www.mhlw.go.jp/content/12300000/001469244.pdf','厚生労働省「認定審査期間等の公表について」'),
 flow=('https://www.kaigokensaku.mhlw.go.jp/commentary/flow.html','厚生労働省 介護サービス情報公表システム「サービス利用までの流れ」'),
 hou=('https://www.mhlw.go.jp/web/t_doc?dataId=82998034','厚生労働省 法令等データベース「介護保険法」（第27条〜第29条）'),
 shikumi=('https://www.mhlw.go.jp/file/05-Shingikai-11901000-Koyoukintoujidoukateikyoku-Soumuka/0000126240.pdf','厚生労働省「要介護認定の仕組みと手順」'),
 chosain=('https://www.mhlw.go.jp/file/06-Seisakujouhou-12300000-Roukenkyoku/0000077237.pdf','厚生労働省「認定調査員テキスト2009改訂版」'),
 tokutei=('https://www.mhlw.go.jp/content/12300000/001564291.pdf','厚生労働省「介護を社会で支え合い、老後の不安を軽減しましょう」（40歳になった方へのリーフレット）'),
 kigen=('https://www.pref.saitama.lg.jp/a0609/riyouhouhou/user06.html','埼玉県「要介護認定の有効期間・更新」の案内'),
 fufuku=('https://www.fukushi.metro.tokyo.lg.jp/kourei/hoken/kaigo_lib/yokyu','東京都「介護保険の審査請求（不服申立て）」'),
 fee=('https://www.kaigokensaku.mhlw.go.jp/commentary/fee.html','厚生労働省 介護サービス情報公表システム「サービスにかかる利用料」'),
 myna=('https://www.mhlw.go.jp/stf/newpage_22682.html','厚生労働省「マイナンバーカードの健康保険証利用のメリット」'),
 jili=('https://www.jili.or.jp/lifeplan/lifesecurity/1116.html','生命保険文化センター「介護にはどれくらいの費用・期間がかかる？」（2024年度調査）'),
 ryoritsu=('https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/koyoukintou/ryouritsu/index.html','厚生労働省「仕事と介護の両立 ～介護離職を防ぐために～」'),
 meti=('https://www.meti.go.jp/policy/mono_info_service/healthcare/kaigo/kaigo_guideline.html','経済産業省「仕事と介護の両立支援に関する経営者向けガイドライン」'),
 sk_shinsei=('https://www.city.sakura.lg.jp/soshiki/kaigohokenka/10/32/3463.html','佐倉市「【要介護認定】申請から認定までの流れ」'),
 sk_online=('https://www.city.sakura.lg.jp/soshiki/kaigohokenka/10/32/20968.html','佐倉市「介護認定にかかる手続きのオンライン申請について」'),
 sk_hokatsu=('https://www.city.sakura.lg.jp/material/files/group/18/houkatupanfu3.pdf','佐倉市「高齢者の相談窓口 地域包括支援センター」'),
 sk_kaishu=('https://www.city.sakura.lg.jp/material/files/group/19/20230512.pdf','佐倉市「介護保険 住宅改修の手引き」'),
 sk_form=('https://www.city.sakura.lg.jp/soshiki/kaigohokenka/dl_kaigohoken/yoshiki_kaigonintei/4627.html','佐倉市「介護保険 要介護・要支援認定申請書」'),
)
A=lambda k,t=None:f'<a href="{S[k][0]}">{t or S[k][1]}</a>'
SRC=lambda *ks:'<h2>出典</h2><ul class="n">'+''.join(f'<li>{A(k)}</li>' for k in ks)+f'</ul><p class="n">確認日：{CHECKED}。制度や金額は変わることがあります。手続きの前に、必ず窓口で確かめてください。</p>'
T=lambda rows,r=():'<div class="t"><table>'+''.join('<tr>'+''.join(f'<{"th" if i==0 or j==0 else "td"}{" class=r" if j in r else ""}>{c}</{"th" if i==0 or j==0 else "td"}>' for j,c in enumerate(row))+'</tr>' for i,row in enumerate(rows))+'</table></div>'
NW=lambda t:f'<span style="white-space:nowrap">{t}</span>'   # 表の短い見出しを、途中で折り返さない
L=lambda xs,o='ul':f'<{o}>'+''.join(f'<li>{x}</li>' for x in xs)+f'</{o}>'
JA='<h2>アクセス解析について</h2><p>サイトをよくするために、Google LLC（アメリカ）のアクセス解析を使っています。</p><ul><li><b>送られる情報</b>：見たページのURL、直前に見たページ、道具を使った回数、ブラウザや端末の種類、IPアドレス、クッキーなどのID</li><li><b>送られない情報</b>：入力した文字や、選んだ項目の中身</li><li><b>使う目的</b>：見られたページや回数を集計し、内容を直すため</li><li><b>止め方</b>：<a href="https://tools.google.com/dlpage/gaoptout?hl=ja">Googleの無効化アドオン</a>か、ブラウザのクッキー設定で止められます</li></ul>'

# ---------- 市区町村の窓口（どれも、その市の公式ページで確かめたものだけ。src が出典）
# hokatsu: (名前, 住所, 電話, 担当の地区)。担当の地区が公式の表にない市は '' にして、areaUrl の一覧へ案内する
CITIES=dict(
 sakura=dict(name='佐倉市',pref='千葉県',
  hokatsu=[('志津北部地域包括支援センター','西ユーカリが丘6丁目12-3（イオンタウンユーカリが丘東街区1階）','043-462-9531','志津北部'),
   ('志津南部地域包括支援センター','上志津1672-7（志津市民プラザ1階）','043-460-7700','志津南部'),
   ('臼井・千代田地域包括支援センター','王子台1丁目23（レイクピアウスイ3階）','043-488-3731','臼井・千代田'),
   ('佐倉地域包括支援センター','宮前3丁目12-1','043-488-5151','佐倉'),
   ('南部地域包括支援センター','大篠塚1587（南部地域福祉センターB棟1階）','043-483-5520','根郷・和田・弥富')],
  hours='日曜〜金曜の午前8時30分〜午後5時30分（土曜・祝日・12月29日〜1月3日は休み）',
  extra='相談は無料で、予約はいりません。状況によっては、家まで来て相談にのってもらえます。',
  areaUrl='https://www.city.sakura.lg.jp/material/files/group/18/houkatupanfu3.pdf',
  contact=('高齢者福祉課 地域支援班','043-484-6343'),nintei=('介護保険課 介護認定班','043-484-1771'),
  apply=[('地域包括支援センターの窓口','担当の地区のセンターへ。日曜も開いています'),('市役所の窓口','介護保険課 介護認定班（社会福祉センター1階）。平日のみ。窓口の受付は午前9時〜午後4時30分'),('郵送','〒285-8501 佐倉市海隣寺町97番地 佐倉市役所 福祉部 介護保険課 介護認定班。市役所に届いた日が申請日になります'),('オンライン','マイナポータルの「ぴったりサービス」。マイナンバーカードと、読み取れるスマートフォンが必要')],
  docs=['申請書（「介護保険 要介護認定・要支援認定申請書」）','問診票。入院中の人、介護の施設に入っている人はいりません','40〜64歳の人は、医療保険の加入が分かるもの（「資格情報のお知らせ」か「資格確認書」）'],
  after='市の案内では、結果が届くのは申請から原則30日以内です。',
  applyUrl='https://www.city.sakura.lg.jp/soshiki/kaigohokenka/10/32/3463.html',
  src=[('https://www.city.sakura.lg.jp/soshiki/kaigohokenka/10/32/3463.html','佐倉市「【要介護認定】申請から認定までの流れ」'),('https://www.city.sakura.lg.jp/material/files/group/18/houkatupanfu3.pdf','佐倉市「高齢者の相談窓口 地域包括支援センター」'),('https://www.city.sakura.lg.jp/soshiki/kaigohokenka/10/32/20968.html','佐倉市「介護認定にかかる手続きのオンライン申請について」'),('https://www.city.sakura.lg.jp/soshiki/kaigohokenka/dl_kaigohoken/yoshiki_kaigonintei/4627.html','佐倉市「介護保険 要介護・要支援認定申請書」')]),
 kashiwa=dict(name='柏市',pref='千葉県',
  hokatsu=[('柏北部地域包括支援センター','小青田1-2-7 アスタリスク102号','04-7140-8818','田中'),
   ('柏北部第2地域包括支援センター','西原2-9-4 ネオス1階','04-7154-0200','西原、柏の葉'),
   ('北柏地域包括支援センター','布施1-3 介護老人保健施設はみんぐ1階','04-7130-7800','富勢'),
   ('北柏第2地域包括支援センター','大山台2-3 モラージュ柏2階','04-7179-5500','松葉、高田・松ヶ崎'),
   ('柏西口地域包括支援センター','豊四季台1-3-1','04-7142-8008','豊四季台'),
   ('柏西口第2地域包括支援センター','豊町2-5-25 イオンモール柏3階','04-7147-8001','新富、旭町'),
   ('柏東口地域包括支援センター','東上町2-6 久大マンション1階','04-7168-7070','柏中央、新田原'),
   ('柏東口第2地域包括支援センター','中央2-9-12 リッツハウスC号室','04-7192-6610','富里、永楽台'),
   ('光ケ丘地域包括支援センター','今谷南町4-20','04-7160-0003','光ケ丘、酒井根'),
   ('柏南部地域包括支援センター','南増尾58-3 リフレッシュプラザ柏1階','04-7160-0002','藤心、南部'),
   ('柏南部第2地域包括支援センター','加賀3-16-8 ほのぼのプラザますお内','04-7170-9300','増尾'),
   ('沼南地域包括支援センター','風早1-2-2 沼南社会福祉センター1階','04-7190-1900','風早北部、風早南部、手賀'),
   ('沼南地域包括支援センター 高柳相談窓口','高柳1-6-6 ヤオコー柏高柳駅前店3階','04-7199-3660','風早北部、風早南部、手賀')],
  hours='月曜〜土曜の午前8時30分〜午後5時15分（日曜・祝日・年末年始は休み）。北柏第2と柏西口第2は午前10時〜午後6時、高柳相談窓口は午前9時〜午後5時15分',
  extra='住所によって、担当のセンターが決まっています。',
  areaUrl='https://www.city.kashiwa.lg.jp/chikihokatsu/sodanyobo/search_hokatsu.html',
  contact=('地域包括支援課','04-7167-2318'),nintei=('高齢者支援課（認定審査）','04-7167-1134'),
  apply=[('市役所の窓口','高齢者支援課（別館2階11番窓口）'),('沼南支所','窓口で出せます。出張所では受け付けていません'),('地域包括支援センターの窓口','担当の地区のセンターへ'),('郵送','介護保険被保険者証の原本を同封します（40〜64歳の人は、2回目以降の申請のときだけ）')],
  docs=['申請書（「介護保険（要介護認定・要支援認定・要介護変更）申請書」）','「要介護認定のための日常生活状況申出書」。主治医が意見書を書くときの参考になる問診票です','介護保険被保険者証の原本（40〜64歳の人は、2回目以降の申請のときだけ）','資格確認書など、医療保険の加入が分かるもの。くわしい条件は市の案内で確かめてください','主治医の名前と医療機関が分かるメモや診察券'],
  after='市の案内では、結果が出るまで30日程度です。主治医の意見書や調査が遅れると、1か月以上かかる場合もあります。',
  applyUrl='https://www.city.kashiwa.lg.jp/kourei/anshinanzen/covid19/tetsuzuki/yuso/yokaigo.html',
  src=[('https://www.city.kashiwa.lg.jp/chikihokatsu/sodanyobo/hokatsushien.html','柏市「柏市地域包括支援センター」（2026年7月29日更新）'),('https://www.city.kashiwa.lg.jp/chikihokatsu/sodanyobo/search_hokatsu.html','柏市「お住まいの地域の包括支援センターを探す」'),('https://www.city.kashiwa.lg.jp/kourei/anshinanzen/covid19/tetsuzuki/yuso/yokaigo.html','柏市「要介護・要支援認定の申請方法」'),('https://www.city.kashiwa.lg.jp/kourei/kaigo/kaigohoken/yokaigoninte/shitsumon.html','柏市「要介護・要支援認定のよくある質問」'),('https://www.city.kashiwa.lg.jp/kourei/kaigo/kaigohoken/yokaigoninte/nagare.html','柏市「要介護認定・要支援認定の流れ」')]),
 kawagoe=dict(name='川越市',pref='埼玉県',
  hokatsu=[('川越市地域包括支援センターきた','石原町1-27-7','049-299-6760',''),
   ('川越市地域包括支援センター中央ひがし','小仙波町2-53-1 川越市医師会館1階','049-227-7878',''),
   ('川越市地域包括支援センター中央にし','中原町2-1-9 川越市子育て安心施設4階','049-229-5332',''),
   ('川越市地域包括支援センターひがし','並木新町2-5 桜ビル2階','049-235-7731',''),
   ('川越市地域包括支援センターひがし分室','大字鴨田3355-1','049-298-7807',''),
   ('川越市地域包括支援センターたかしな','砂新田4-1-4','049-291-6003',''),
   ('川越市地域包括支援センターみなみ','中台南1-19-4','049-241-3676',''),
   ('川越市地域包括支援センターだいとう','南台2-11-4','049-249-7766',''),
   ('川越市地域包括支援センターかすみ','かすみ野1-1-5 Hauskaaかすみ野1階','049-234-8181',''),
   ('川越市地域包括支援センターにし','吉田204-2','049-239-0003',''),
   ('川越市地域包括支援センターにし分室','霞ケ関東1-8-11 1階','049-299-6161','')],
  hours='月曜〜土曜の午前8時30分〜午後5時15分（祝日・年末年始は原則休み）。分室は月曜〜金曜の午前9時30分〜午後4時',
  extra='担当のセンターは、自治会ごとに決まっています。',
  areaUrl='https://www.city.kawagoe.saitama.jp/_res/projects/default_project/_page_/001/006/927/260701_hokatsu.pdf',
  contact=('地域包括ケア推進課 地域包括担当','049-224-6087'),nintei=('介護保険課 認定担当','049-224-6405'),
  apply=[('市役所の窓口','介護保険課（本庁舎3階 5番窓口）'),('郵送','介護保険被保険者証を同封します'),('オンライン','マイナポータルの「ぴったりサービス」。マイナンバーカードが必要'),('代わりに出してもらう','地域包括支援センターや、居宅介護支援事業所に頼めます')],
  docs=['申請書（「介護保険要介護認定・要支援認定申請書」）','介護保険被保険者証（65歳以上の人。40〜64歳の人は、すでに持っている場合）','40〜64歳の人は、医療保険の加入が分かるもの。マイナ保険証があり、申請書に個人番号を書けばいりません','申請のとき、かかりつけの医師の名前と病院の名前を聞かれます'],
  after='',
  applyUrl='https://www.city.kawagoe.saitama.jp/kenko/fukushi/1006853/1006863/1006864.html',
  src=[('https://www.city.kawagoe.saitama.jp/kenko/fukushi/1006925/1006927.html','川越市「川越市地域包括支援センター」（2026年7月1日更新）'),('https://www.city.kawagoe.saitama.jp/_res/projects/default_project/_page_/001/006/927/260701_hokatsu.pdf','川越市「地域包括支援センター担当地区一覧表」（2026年7月1日現在）'),('https://www.city.kawagoe.saitama.jp/kenko/fukushi/1006853/1006863/1006864.html','川越市「要介護認定の申請のしかた」'),('https://www.city.kawagoe.saitama.jp/kurashi/koseki/1001935/1013498.html','川越市「マイナポータル（ぴったりサービス）における行政手続の申請受付」')]),
 yachiyo=dict(name='八千代市',pref='千葉県',
  hokatsu=[('勝田台地域包括支援センター','勝田台1-16 京成サンコーポ勝田台E棟111号室','047-481-3515','勝田台・勝田・勝田台南'),
   ('阿蘇・睦地域包括支援センター','米本団地5-33-101','047-488-9525','米本・米本団地・神野・保品・下高野・堀の内・上高野の一部・桑納・麦丸・桑橋・吉橋・尾崎・島田・島田台・神久保・小池・真木野・佐山・平戸・大学町'),
   ('村上地域包括支援センター','村上団地2-7-104','047-405-4177','村上・村上南・村上団地・下市場・上高野の一部・勝田台北'),
   ('八千代台地域包括支援センター','八千代台南1-7-2 新緑ビル1階','047-406-5576','八千代台東・西・南・北'),
   ('高津・緑が丘地域包括支援センター','高津団地1-13-112','047-489-4655','高津・高津東・緑が丘・緑が丘西・高津団地・大和田新田の一部'),
   ('大和田地域包括支援センター','ゆりのき台4-1-12 リリーマンションNsビル1階A号室','047-484-6611','大和田・萱田・萱田町・ゆりのき台・大和田新田の一部')],
  hours='月曜〜金曜の午前8時30分〜午後5時（祝日は休み）',
  extra='住んでいる地区によって、担当のセンターが決まっています。',
  areaUrl='https://www.city.yachiyo.lg.jp/soshiki/97/30435.html',
  contact=('福祉総合相談課 地域包括ケア推進班','047-421-6738'),nintei=('長寿支援課 認定班','047-421-6736'),
  apply=[('市役所の窓口','長寿支援課'),('支所','窓口で出せます'),('郵送','長寿支援課あて'),('オンライン','「ちば電子申請サービス」（メールアドレスが必要）か、マイナポータルの「ぴったりサービス」（マイナンバーカードが必要）')],
  docs=['申請書（「介護保険認定申請書」。新規・更新・区分変更で同じ様式です）','40〜64歳の人は、医療保険の加入が分かるもの（マイナポータルの資格情報の画面、「資格情報のお知らせ」、「資格確認書」のどれか）'],
  after='',
  applyUrl='https://www.city.yachiyo.lg.jp/soshiki/24/2859.html',
  src=[('https://www.city.yachiyo.lg.jp/soshiki/97/30435.html','八千代市「地域包括支援センター」'),('https://www.city.yachiyo.lg.jp/uploaded/attachment/36837.pdf','八千代市「高齢者の地域生活支援のしおり」（2025年度版）'),('https://www.city.yachiyo.lg.jp/soshiki/24/2859.html','八千代市「申請・届出様式のダウンロード」'),('https://www.city.yachiyo.lg.jp/soshiki/24/44231.html','八千代市「介護保険に係るぴったりサービスを利用した電子申請について」'),('https://www.city.yachiyo.lg.jp/soshiki/24/66639.html','八千代市「第2号被保険者の要介護・要支援認定申請における医療保険情報の確認方法について」')]),
)
ORDER=['sakura','kashiwa','yachiyo','kawagoe']   # 道具の選択肢と一覧に出す順
tel=lambda n:f'<a class="tel" href="tel:{n.replace("-","")}">{n}</a>'

# ---------- 行程表の道具（/plan/）
PLAN_FORM='''<form id="f" onsubmit="return false">
<fieldset class="q"><legend>1. いまの状況に、いちばん近いものは？</legend><div class="ch">
<label><input type="radio" name="s" value="in" required><span>入院している<small>退院の日は、まだ決まっていない</small></span></label>
<label><input type="radio" name="s" value="out"><span>退院が近い<small>退院の日が決まった、または「そろそろ」と言われた</small></span></label>
<label><input type="radio" name="s" value="home"><span>家にいるが、ひとりでは難しくなってきた<small>転びやすい、家事や入浴が大変になった、など</small></span></label>
<label><input type="radio" name="s" value="mem"><span>もの忘れが気になる<small>同じことを何度も聞く、薬やお金の管理が難しい、など</small></span></label>
</div></fieldset>
<fieldset class="q"><legend>2. 介護が必要な方の年齢</legend><div class="ch two">
<label><input type="radio" name="a" value="65" checked><span>65歳以上</span></label>
<label><input type="radio" name="a" value="40"><span>40〜64歳</span></label>
</div></fieldset>
<fieldset class="q"><legend>3. その方が住んでいる市区町村<small>一覧にある市は、窓口の電話番号まで出ます。ない場合は「それ以外」のままで使えます。</small></legend><select id="c" name="c">__OPTS__<option value="other" selected>それ以外</option></select><div class="sub" id="cw"><label for="cn">市区町村の名前（書かなくても使えます）</label><input type="text" id="cn" maxlength="20" placeholder="例：千葉市" autocomplete="off"></div></fieldset>
<fieldset class="q"><legend>4. あなたの家からの距離</legend><div class="ch two">
<label><input type="radio" name="d" value="near" checked><span>同居、または近い</span></label>
<label><input type="radio" name="d" value="far"><span>離れている<small>通うのに片道1時間以上</small></span></label>
</div></fieldset>
<fieldset class="q"><legend>5. あなたの働き方</legend><div class="ch">
<label><input type="radio" name="j" value="emp" checked><span>会社などに雇われている<small>正社員、契約社員、パート、アルバイト</small></span></label>
<label><input type="radio" name="j" value="self"><span>自営・フリーランス</span></label>
<label><input type="radio" name="j" value="none"><span>いまは働いていない</span></label>
</div></fieldset>
<fieldset class="q"><legend>6. いつ始まりましたか<small>入院した日、または「これは大変だ」と気づいた日。分からなければ今日のままで大丈夫です。</small></legend><input type="date" id="d0"></fieldset>
<p><button id="mk" type="submit" class="go" style="border:0">行程表をつくる</button></p>
<p class="n">選んだ内容は、この端末の中だけで使います。どこにも送られません。</p>
</form>
<div id="out" hidden aria-live="polite"></div>'''

PLAN_JS=r'''<script>
(function(){
var CT=__CITIES__,SRC=__SRC__;
var $=function(s){return document.querySelector(s)},f=$('#f'),out=$('#out'),KEY='kaigo90';
var esc=function(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
var val=function(n){var e=f.querySelector('input[name="'+n+'"]:checked');return e?e.value:''};
var W=['日','月','火','水','木','金','土'];
function day(d0,n){var d=new Date(d0.getTime());d.setDate(d.getDate()+n);return (d.getMonth()+1)+'月'+d.getDate()+'日（'+W[d.getDay()]+'）'}
function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
function a(k,t){return '<a href="'+SRC[k]+'">'+t+'</a>'}
function tel(n){return '<a class="tel" href="tel:'+n.replace(/-/g,'')+'">'+n+'</a>'}
var d0=$('#d0');d0.value=iso(new Date());d0.max=iso(new Date());
var cs=$('#c');f.addEventListener('change',function(){$('#cw').hidden=cs.value!=='other'});

function tasks(o){
  var ct=CT[o.c]||null,sk=!!ct,who=o.a==='40'?'ご家族':'親',T={};
  var city=sk?ct.name:(o.cn||'');
  // 地域包括支援センター
  var hk=sk?'<p>'+ct.name+'には'+ct.hokatsu.length+'か所あります。相談は無料です。開いているのは'+ct.hours+'です。</p><ul>'+ct.hokatsu.map(function(h){return '<li>'+(h[3]?'<b>'+h[3]+'</b>：':'')+h[0]+'<br>'+tel(h[2])+'</li>'}).join('')+'</ul><p class="n">どのセンターか分からないときは、市の'+ct.contact[0]+'へ。'+tel(ct.contact[1])+'　担当の地区は<a href="'+ct.areaUrl+'">市の案内</a>で確かめられます。</p>'
    :'<p>'+who+'の住む地域ごとに、担当のセンターが決まっています。相談は無料です。</p><ul><li>'+(city?'<a href="https://www.google.com/search?q='+encodeURIComponent(city+' 地域包括支援センター')+'">「'+esc(city)+' 地域包括支援センター」を検索する</a>':'「（市区町村の名前） 地域包括支援センター」で検索する')+'</li><li>見つからなければ、市区町村の役所の「高齢者の担当」に電話して、担当のセンターを聞く</li></ul>';
  T.hokatsu={t:'地域包括支援センターに電話する',b:'<p>介護の最初の相談先です。家族だけでも相談できます。'+(o.d==='far'?'<b>窓口は、あなたの住む市ではなく、'+who+'が住んでいる市区町村です。</b>':'')+'</p>'+hk+'<div class="say"><i>電話でこう言う</i>「'+(o.a==='40'?'家族':'親')+'の介護のことで相談したいです。'+({in:'いま入院していて、退院後の生活が心配です。',out:'退院の日が近く、要介護認定の申請はまだしていません。',home:'家でひとりで過ごすのが難しくなってきました。',mem:'もの忘れが増えて、心配しています。'}[o.s])+'要介護認定の申請と、これからの進め方を教えてください。」</div>'};
  T.msw={t:'病院の相談員に、面談を申し込む',b:'<p>多くの病院には、退院後の生活の相談にのる人がいます。「医療ソーシャルワーカー」「地域連携室」「患者相談窓口」など、名前は病院によって違います。病棟の看護師に「退院後の相談をしたい」と伝えると、つないでもらえます。</p><p><b>聞くことは3つ</b></p><ul><li>退院は、いつごろになりそうか</li><li>退院したあと、どんな手助けが必要になりそうか</li><li>要介護認定は、いつ申請するのがよいか</li></ul>'};
  T.msw_out={t:'病院の相談員に、今日中に伝える',b:'<p>病棟の看護師に「退院後の相談をしたい」と伝えて、相談員（医療ソーシャルワーカー、地域連携室など）につないでもらいます。</p><div class="say"><i>こう伝える</i>「要介護認定の申請がまだです。退院の日までに何を準備すればよいか、教えてください。」</div><p><b>聞くことは3つ</b></p><ul><li>退院の日に、家で必要になるもの（ベッド、手すり、車いすなど）</li><li>退院してすぐに必要な手助け（食事、入浴、トイレ、薬）</li><li>退院の日を、準備に合わせて相談できるか</li></ul>'};
  T.doc={t:'かかりつけの医師に伝える',b:'<p>要介護認定には、主治医の意見書が必要です。意見書は市区町村が医師に頼みますが、先に「要介護認定を申請します」と医師に伝えておくと、進みやすくなります。</p><p>かかりつけ医がいない場合は、地域包括支援センターに相談してください。</p>'};
  T.doc_mem={t:'かかりつけの医師に相談する',b:'<p>気になっていることを、日付と一緒にメモにして持っていきます。必要なら、専門の医療機関を紹介してもらえます。</p><p>本人が受診をいやがるときは、無理に連れて行かず、地域包括支援センターに相談してください。'+(o.c==='sakura'?'佐倉市のセンターには、認知症の相談を受ける担当者がいます。':'')+'</p>'};
  T.work={t:'職場に「家族の介護が始まった」と伝える',b:'<p>上司か人事に伝えます。2025年4月から、申し出た人に使える制度を個別に知らせ、どうしたいかを確かめることが、会社の義務になりました。</p><div class="say"><i>こう伝える</i>「家族に介護が必要になりました。使える制度を教えてください。」</div><p><b>すぐ使える休み：介護休暇</b></p><ul><li>対象の家族1人につき年5日まで（2人以上なら年10日）</li><li>1時間単位で取れます。役所の手続きや、病院の付き添いに使えます</li><li>給料が出るかどうかは、会社の決まりによります</li></ul><p class="n">'+a('kyuka','厚生労働省「介護休暇」')+'</p>'};
  T.hosp={t:'入院費の払い方を確かめる',b:'<p>医療費には、ひと月の自己負担の上限があります（高額療養費）。</p><ul><li>病院でマイナ保険証を使っていれば、手続きなしで、窓口の支払いが上限までになります</li><li>使っていない場合は、加入している医療保険に「限度額適用認定証」を申請します</li><li>食事代と、個室などの差額ベッド代は、上限の対象外です</li></ul><p class="n">'+a('myna','厚生労働省の説明')+'</p>'};
  var ap=sk?'<p><b>'+ct.name+'の申請先</b></p><ul>'+ct.apply.map(function(x){return '<li><b>'+x[0]+'</b>：'+x[1]+'</li>'}).join('')+'</ul><p>問い合わせは、'+ct.nintei[0]+'へ。'+tel(ct.nintei[1])+'</p><p><b>必要なもの</b></p><ul>'+ct.docs.map(function(x){return '<li>'+x+'</li>'}).join('')+'</ul>'+(ct.after?'<p>'+ct.after+'</p>':'')+'<p class="n"><a href="'+ct.applyUrl+'">'+ct.name+'の案内</a></p>'
    :'<p><b>申請先</b>は、'+who+'が住む市区町村の介護保険の窓口か、地域包括支援センターです。郵送やオンラインで受け付けている市区町村もあります。必要な書類は市区町村で少し違うので、電話で確かめてください。</p>';
  T.apply={t:'要介護認定を申請する',b:'<p>介護保険のサービスを使うには、市区町村の「認定」が必要です。<b>家族が申請できます。</b>地域包括支援センターなどに、代わりに出してもらうこともできます。</p>'+(o.s==='in'?'<p>入院中でも申請できます。時期は、病院の相談員と相談して決めてください。</p>':'')+(o.s==='out'?'<p>退院が近いので、<b>今日か明日</b>に出してください。認定は、申請した日までさかのぼって有効になります。</p>':'')+ap+'<p>申請から結果までの流れは、<a href="/nintei/">介護認定を受けるには</a>にまとめています。</p>'+(o.d==='far'?'<p>離れて暮らしている場合は、郵送やオンライン、センターへの代行の依頼が便利です。</p>':'')};
  T.sib={t:'家族で、役割を決める',b:'<p>決めるのは3つです。</p><ul><li><b>窓口になる人</b>：病院、役所、ケアマネジャーとの連絡を1人にまとめる</li><li><b>お金を見る人</b>：介護の費用を、'+who+'本人の年金や貯金から出す場合、誰が管理するか</li><li><b>動ける日</b>：通院の付き添いや、調査の日に、誰が行けるか</li></ul><p>この行程表は、下の「家族に送る」でそのまま共有できます。</p>'};
  T.chosa={t:'認定の調査に立ち会う',b:'<p>申請のあと、調査員が本人に会い、体や暮らしの様子を聞き取ります。'+(o.s==='in'||o.s==='out'?'入院中は、病院で行われます。':'')+'</p><ul><li>家族が同席して、ふだんの様子を伝える</li><li>できないこと、困っていることを、先にメモにして渡す</li><li>本人は「できます」と答えがちなので、実際の様子を補う</li></ul>'+(o.d==='far'?'<p>日程の連絡が来たら、同席できる日を伝えてください。介護休暇は1時間単位で使えます。</p>':'')};
  T.kekka={t:'結果を待つあいだも、サービスは使える',b:'<p>結果の通知は、法律では申請から原則30日以内です。ただし、平均で30日以内に収まっていたのは、全国で66の保険者（市区町村など）だけでした（2023年度の申請分）。<b>遅れる前提で動いてください。</b></p><ul><li>認定は、申請した日までさかのぼって有効になります</li><li>結果が出る前でも、仮の計画（暫定ケアプラン）でサービスを使えます</li><li>注意：認定が見込みより軽いと、上限を超えた分は全額が自己負担になります。使う量は、ケアマネジャーと相談して決めてください</li></ul><p class="n">'+a('kikan','厚生労働省の公表')+'・'+a('nintei','厚生労働省「要介護認定について」')+'</p>'};
  T.cm={t:'ケアマネジャーを決める',b:'<p>どのサービスを、週に何回使うか。その計画（ケアプラン）を一緒に作る人です。</p><ul><li>「要介護1〜5」の場合：居宅介護支援事業所のケアマネジャー</li><li>「要支援1・2」の場合：地域包括支援センター</li></ul><p>事業所は、地域包括支援センターや市区町村の窓口で教えてもらえます。国の<a href="https://www.kaigokensaku.mhlw.go.jp/">介護サービス情報公表システム</a>でも探せます。合わないと感じたら、あとから変えられます。</p>'};
  T.cm_out={t:'ケアマネジャーを決めて、仮の計画を作ってもらう',b:'<p>結果を待たずに、退院の日からサービスを使うための計画（暫定ケアプラン）を作ってもらいます。事業所は、病院の相談員か地域包括支援センターに教えてもらえます。</p><ul><li>退院の日と、家で必要な手助けを伝える</li><li>病院・ケアマネジャー・家族で話し合う場を、相談員に頼む</li><li>注意：認定が見込みより軽いと、上限を超えた分は全額が自己負担になります</li></ul>'};
  T.taiin={t:'退院の前に、家の準備をする',b:'<p>病院の相談員に頼んで、病院・ケアマネジャー・家族で話し合う場を作ってもらいます。</p><ul><li>ベッドや車いすは、買わずに借りられるものがあります。ケアマネジャーに相談してください</li><li>手すりや段差の工事は、<b>工事の前に</b>市区町村への申請が必要です。介護保険の対象になる工事費は20万円までで、そのうち1〜3割は自己負担です</li><li>退院の日の移動手段（車いすのまま乗れるタクシーなど）を決める</li></ul>'+(o.c==='sakura'?'<p class="n">'+a('sk_kaishu','佐倉市「住宅改修の手引き」')+'</p>':'')};
  T.start={t:'サービスを使い始めて、1か月後に見直す',b:'<p>デイサービス、訪問介護、福祉用具など、ケアプランに沿って始まります。</p><ul><li>手すりや段差の工事は、<b>工事の前に</b>市区町村への申請が必要です。介護保険の対象になる工事費は20万円までで、そのうち1〜3割は自己負担です</li><li>1か月使って合わないところは、ケアマネジャーに伝えれば変えられます</li><li>状態が大きく変わったら、認定のやり直し（区分変更）を申請できます</li></ul>'};
  T.minaoshi={t:'1か月使って、合わないところを直す',b:'<ul><li>回数や時間が合わなければ、ケアマネジャーに伝えれば変えられます</li><li>状態が大きく変わったら、認定のやり直し（区分変更）を申請できます</li><li>あなた自身が休めているかも、確かめてください</li></ul>'};
  T.okane={t:'毎月かかるお金の上限を知る',b:'<p>介護サービスの自己負担は、かかった費用の1〜3割です。さらに、ひと月の上限があります（高額介護サービス費）。</p><ul><li>住民税がかかっている一般的な世帯：月44,400円まで</li><li>世帯の全員が住民税非課税：月24,600円まで</li></ul><p>上限を超えた分は、申請すると戻ります。食費や部屋代は、この上限の対象外です。くわしくは<a href="/okane/">介護にかかるお金</a>へ。</p>'};
  T.kyugyo={t:'介護休業を使うか決める',b:'<p>まとまって休める制度です。対象の家族1人につき、<b>通算93日</b>まで、3回に分けて取れます。</p><ul><li>休む2週間前までに、会社に書面などで申し出る</li><li>休んだ期間は、賃金のおよそ67%の給付金が出ます（雇用保険に入っている人。上限あり）</li><li>国は「自分で介護をする期間ではなく、仕事と両立できる体制を整える期間」と説明しています</li></ul><div class="sub"><label for="wg">月給（額面・万円）を入れると、給付金の目安が出ます</label><input type="number" id="wg" min="5" max="200" step="1" inputmode="numeric" placeholder="例：30" style="width:9em"> <span id="wr" class="n"></span></div><p class="n">'+a('kyugyo','厚生労働省「介護休業」')+'・'+a('kyufu','給付金の説明')+'</p>'};
  T.self={t:'仕事を止めずに済む形を、先に作る',b:'<p>介護休業や給付金は、雇われて働く人の制度です。自営・フリーランスの場合は、サービスを多めに組んで、仕事の時間を先に確保してください。</p><ul><li>ケアマネジャーに、仕事をしている曜日と時間を最初に伝える</li><li>通院の付き添いなどは、介護保険の外のサービスも使える場合があります</li></ul>'};
  return T;
}
function plan(o){
  var T=tasks(o),e=o.j==='emp',P;
  if(o.s==='in')P=[['まず1週間',7,['msw','hokatsu',e&&'work','hosp']],['2週間目まで',14,['apply','sib']],['1か月まで',30,['chosa','kekka','cm']],['3か月まで',90,['taiin','okane',e?'kyugyo':(o.j==='self'&&'self'),'minaoshi']]];
  else if(o.s==='out')P=[['今日と明日',2,['msw_out','hokatsu','apply']],['1週間まで',7,['cm_out','taiin',e&&'work']],['1か月まで',30,['chosa','kekka','hosp','sib']],['3か月まで',90,['okane',e?'kyugyo':(o.j==='self'&&'self'),'minaoshi']]];
  else if(o.s==='home')P=[['まず1週間',7,['hokatsu','doc',e&&'work']],['2週間目まで',14,['apply','sib']],['1か月まで',30,['chosa','kekka','cm']],['3か月まで',90,['start','okane',e?'kyugyo':(o.j==='self'&&'self')]]];
  else P=[['まず1週間',7,['hokatsu','doc_mem',e&&'work']],['2週間目まで',14,['sib','apply']],['1か月まで',30,['chosa','kekka','cm']],['3か月まで',90,['start','okane',e?'kyugyo':(o.j==='self'&&'self')]]];
  return P.map(function(p){return{h:p[0],n:p[1],ks:p[2].filter(Boolean),T:T}});
}
function render(o,done){
  var d=new Date(o.d0+'T00:00:00'),P=plan(o),h='',txt=[];
  var past=Math.floor((new Date().setHours(0,0,0,0)-d.getTime())/864e5);
  h+='<h2 style="margin-top:0">あなたの行程表</h2><p class="lead">'+({in:'いまは、退院後の暮らしを準備する時間です。',out:'急ぎです。上から順に、今日できるものから進めてください。',home:'急がなくて大丈夫です。ただ、申請から結果まで1か月以上かかるので、早めに動き始めてください。',mem:'急がなくて大丈夫です。まず相談先を作るところから始めます。'}[o.s])+'期限は目安です。</p>';
  if(o.a==='40')h+='<div class="note"><b>40〜64歳の方へ</b><br>介護保険を使えるのは、国が決めた16の病気（特定疾病）が原因の場合です。当てはまるかは、主治医に確かめてください。</div>';
  if(past>3)h+='<p class="note">始まった日から'+past+'日たっています。過ぎた期限のものから、先に進めてください。</p>';
  P.forEach(function(p,pi){
    h+='<section class="ph"><h2>'+p.h+'</h2><p class="by">'+day(d,p.n)+'まで</p>';txt.push('■'+p.h+'（'+day(d,p.n)+'まで）');
    p.ks.forEach(function(k){var t=p.T[k],c=done.indexOf(k)>=0;h+='<div class="tk'+(c?' done':'')+'"><label><input type="checkbox" data-k="'+k+'"'+(c?' checked':'')+'><b>'+t.t+'</b></label><details class="bd"'+(pi===0?' open':'')+'><summary>やり方を見る</summary>'+t.b+'</details></div>';txt.push('□ '+t.t)});
    h+='</section>'});
  if(o.j==='emp')h+='<p class="note">介護休業を今日から続けて取った場合、93日目は<b>'+day(new Date(new Date().setHours(0,0,0,0)),92)+'</b>です。使い切る前に、ふだんの勤務で回る形を作ってください。</p>';
  h+='<div class="act"><button id="cp" type="button">家族に送る（コピー）</button><button id="pr" type="button">印刷する</button><button id="rs" type="button">最初からやり直す</button></div><p class="n" id="cm" role="status"></p>';
  h+='<h2>出典</h2><ul class="n">'+['ryoritsu','kyugyo','kyuka','point','kyufu','nintei','kikan','fee','myna'].concat(o.c==='sakura'?['sk_kaishu']:[]).map(function(k){return '<li><a href="'+SRC[k]+'">'+SRC['_'+k]+'</a></li>'}).join('')+(CT[o.c]?CT[o.c].src.map(function(x){return '<li><a href="'+x[0]+'">'+x[1]+'</a></li>'}).join(''):'')+'</ul><p class="n">確認日：__CHECKED__。制度や金額は変わることがあります。手続きの前に、必ず窓口で確かめてください。このページは、医療や法律の助言ではありません。</p>';
  out.innerHTML=h;out.hidden=false;
  out.dataset.txt='親の介護 はじめの90日（行程表）\n'+txt.join('\n')+'\n\nhttps://kaigo.shiokonbu.com/plan/';
}
function save(o,done){try{localStorage.setItem(KEY,JSON.stringify({o:o,done:done}))}catch(e){}}
function load(){try{return JSON.parse(localStorage.getItem(KEY)||'null')}catch(e){return null}}
var cur=null,done=[];
f.addEventListener('submit',function(){
  if(!val('s')){f.querySelector('input[name="s"]').focus();return}
  cur={s:val('s'),a:val('a'),c:cs.value,d:val('d'),j:val('j'),cn:$('#cn').value.trim(),d0:d0.value||iso(new Date())};done=[];
  render(cur,done);save(cur,done);out.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
});
out.addEventListener('change',function(e){
  var t=e.target;if(t.matches('input[type=checkbox][data-k]')){var k=t.dataset.k,i=done.indexOf(k);if(t.checked&&i<0)done.push(k);if(!t.checked&&i>=0)done.splice(i,1);t.closest('.tk').classList.toggle('done',t.checked);save(cur,done)}
});
out.addEventListener('input',function(e){
  if(e.target.id!=='wg')return;var w=parseFloat(e.target.value),r=$('#wr');
  if(!(w>0)){r.textContent='';return}
  var m=Math.max(96090,Math.min(w*10000,546600)),g=Math.floor(m*0.67);
  r.textContent='→ 1か月休むと、およそ'+g.toLocaleString('ja-JP')+'円（目安。会社から賃金が出ると減ることがあります。上限額は2027年7月まで）';
});
out.addEventListener('click',function(e){
  var id=e.target.id,m=$('#cm');
  if(id==='pr')window.print();
  if(id==='rs'){try{localStorage.removeItem(KEY)}catch(x){}out.hidden=true;out.innerHTML='';f.reset();cs.value='other';d0.value=iso(new Date());$('#cw').hidden=false;f.scrollIntoView()}
  if(id==='cp'){var t=out.dataset.txt;
    var cpy=function(){if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){m.textContent='コピーしました。LINEやメールに貼り付けて送れます。'},function(){m.textContent='コピーできませんでした。印刷をお使いください。'});else m.textContent='この端末ではコピーできません。印刷をお使いください。'};
    if(navigator.share)navigator.share({text:t}).catch(function(x){if(!x||x.name!=='AbortError')cpy()});else cpy()}
});
var hot=window.claude&&window.claude.hot;if(hot&&hot.snapshot)hot.snapshot(function(){return{o:cur,done:done}});
var s=(hot&&hot.data&&hot.data.o)?hot.data:load();
if(s&&s.o){cur=s.o;done=s.done||[];['s','a','d','j'].forEach(function(n){var e=f.querySelector('input[name="'+n+'"][value="'+cur[n]+'"]');if(e)e.checked=true});if(!CT[cur.c])cur.c='other';cs.value=cur.c;$('#cn').value=cur.cn||'';d0.value=cur.d0;$('#cw').hidden=cur.c!=='other';render(cur,done)}
})();
</script>'''
PLAN_FORM=PLAN_FORM.replace('__OPTS__',''.join(f'<option value="{k}">{CITIES[k]["pref"]}{CITIES[k]["name"]}</option>' for k in ORDER))
PLAN_JS=PLAN_JS.replace('__CITIES__',json.dumps(CITIES,ensure_ascii=False)).replace('__SRC__',json.dumps({k:v[0] for k,v in S.items()}|{'_'+k:v[1] for k,v in S.items()},ensure_ascii=False)).replace('__CHECKED__',CHECKED)

# ---------- ページ
LIMIT=[('要支援1',50320),('要支援2',105310),('要介護1',167650),('要介護2',197050),('要介護3',270480),('要介護4',309380),('要介護5',362170)]
yen=lambda n:f'{n:,}円'
pages=[
('/','親が倒れたら何をする？最初の90日の行程表｜親の介護 はじめの90日','親の入院や介護が始まったとき、最初の90日にやることを、状況に合わせた1枚の行程表にします。要介護認定の申請、退院の準備、仕事の休み方まで。無料・登録不要。',
f'<div class="hero full"><div><h1>親が倒れた。最初の90日で、やること。</h1><p>入院、退院、要介護認定、仕事の休み。やることの順番と期限を、あなたの状況に合わせて1枚にします。会員登録はいりません。入力は、どこにも送られません。</p><a class="go" href="/plan/">行程表をつくる（1分）</a></div>{DAYS}</div>'
f'<p class="n" style="margin-top:22px">丸1つが1日、1行が1週間です。申請の14日目は、このサイトがすすめる目安です。結果の30日は法律上の原則で、実際はもっとかかることが多くあります。</p>'
f'<h2>なぜ「90日」なのか</h2><p>仕事を続けながら家族の介護をする人は、2030年に約318万人になると、国は試算しています。</p><p>会社員が介護のために休める「介護休業」は、通算で93日です。国はこの期間を「自分で介護をする期間ではなく、仕事と両立できる体制を整える期間」と説明しています。</p><p>つまり、最初の約90日で<b>「自分がいなくても回る形」を作れるかどうか</b>が、その後の数年を決めます。介護の期間は、平均で4年7か月です。</p>'
f'<h2>最初の電話は、2本だけ</h2>'+T([['どこへ','何を頼むか'],['病院の相談員','入院している場合。退院の時期と、退院後に必要な手助けを聞く'],['地域包括支援センター','親が住む地域の、介護の相談窓口。要介護認定の申請と、進め方を聞く']])+
'<p>そのあとの順番は、状況によって変わります。<a href="/plan/">行程表</a>で確かめてください。</p>'
'<h2>ガイド</h2><div class="cards"><a href="/plan/"><b>行程表をつくる</b>6つの質問に答えると、期限つきのやることリストができます</a><a href="/nintei/"><b>要介護認定の受け方</b>申請から結果までの流れと日数、調査の日に家族がすること</a><a href="/okane/"><b>介護にかかるお金</b>月にいくらかかるか。自己負担の上限はいくらか</a><a href="/area/"><b>市区町村の窓口</b>地域包括支援センターの一覧と、申請の出し先</a></div>'
+SRC('meti','kyugyo','jili','nintei')),

('/plan/','親の介護 行程表をつくる｜最初の90日のやることリスト','6つの質問に答えると、親の介護の最初の90日にやることが、期限つきの行程表になります。電話での伝え方、申請先、使える休みまで。無料・登録不要。',
'<h1>行程表をつくる</h1><p>6つの質問に答えてください。あなたの状況に合わせて、やることを期限の順に並べます。1分で終わります。</p><p>要介護認定の申請から結果までを先に知りたいときは、<a href="/nintei/">介護認定を受けるには</a>をご覧ください。</p>'+PLAN_FORM+PLAN_JS),

('/nintei/','介護認定を受けるには？申請から結果までの流れと日数｜親の介護 はじめの90日','介護認定（要介護認定）を受けるには、親が住む市区町村に申請します。申請できる人、必要なもの、認定調査の日に家族がすること、結果までの日数、待つあいだのサービスの使い方を、公式の情報でまとめました。',
'<h1>介護認定を受けるには。申請から結果までの流れ</h1><div class="k"><p>結論</p><p>親が住む市区町村の窓口か、地域包括支援センターで申請します。家族が代わりに出せます。結果は原則30日以内ですが、平均では40日近くかかっています。認定は申請した日から有効になるので、迷ったら早めに相談してください。</p></div>'
'<p>介護認定は、正式には「要介護認定」「要支援認定」といいます。介護保険のサービスを使う前に、どのくらい介護が必要かを市区町村に決めてもらう手続きです。</p>'
'<h2>介護認定の流れ</h2>'+T([['順番','何があるか','家族がすること'],[NW('1. 申請'),'市区町村が申請書を受け付ける','申請書を出す。主治医にも伝えておく'],[NW('2. 認定調査'),'調査員が本人に会い、心と体の様子を聞き取る','同席して、ふだんの様子を伝える'],[NW('3. 主治医の')+'<br>意見書','市区町村が主治医に頼む','なし。主治医がいなければ、市区町村が指定する医師の診察を受ける'],[NW('4. 審査'),'コンピューターの判定のあと、専門家の会議（介護認定審査会）が審査する','なし'],[NW('5. 結果'),'市区町村が決めて、通知を送る','結果に合わせて、計画を頼む先に連絡する']])+
f'<p>2と3は、並行して進みます。意見書の作成に、申請した人の負担はありません。<span class="n">{A("flow","介護サービス情報公表システム")}</span></p>'
'<h2>申請できるのは、どんな人か</h2>'+T([['年齢','条件'],['65歳以上','介護や手助けが必要になったとき。原因になった病気は問われません'],['40〜64歳','国が決めた16の病気（特定疾病）が原因で、介護や手助けが必要になったとき']])+
'<h3>16の病気（特定疾病）</h3>'+L(['がん（末期）','関節リウマチ','筋萎縮性側索硬化症','後縦靱帯骨化症','骨折を伴う骨粗鬆症','初老期における認知症','進行性核上性麻痺、大脳皮質基底核変性症、パーキンソン病','脊髄小脳変性症','脊柱管狭窄症','早老症','多系統萎縮症','糖尿病性の神経障害、腎症、網膜症','脳血管疾患','閉塞性動脈硬化症','慢性閉塞性肺疾患','両側の膝か股関節に、著しい変形を伴う変形性関節症'],'ol')+
f'<p>当てはまるかどうかは、主治医に確かめてください。<span class="n">{A("tokutei","厚生労働省のリーフレット")}</span></p>'
'<h2>介護保険の申請のしかた</h2><h3>どこに出すか</h3><p>親が住んでいる市区町村の、介護保険の窓口です。あなたの住む市ではありません。郵送やオンラインで受け付けている市区町村もあります。</p>'
'<h3>だれが出せるか</h3><p>本人のほか、家族が出せます。行けないときは、地域包括支援センターや、ケアマネジャーのいる居宅介護支援事業所などに、代わりに出してもらえます。</p>'
'<h3>必要なもの</h3>'+L(['申請書。市区町村の窓口かホームページで手に入ります','介護保険被保険者証（65歳以上の人）。いらない市区町村もあります','医療保険の加入が分かるもの（40〜64歳の人）','主治医の名前と、病院の名前が分かるもの'])+
'<p>必要なものは市区町村で少し違います。出す前に、電話かホームページで確かめてください。'+'、'.join(f'<a href="/{k}/">{CITIES[k]["name"]}</a>' for k in ORDER)+'は、申請先と必要なものをまとめてあります。</p>'
'<div class="say"><i>電話でこう言う</i>「親の要介護認定を申請したいです。必要なものと、出し方を教えてください。」</div>'
'<p>入院中でも申請できます。体の状態が変わりやすい時期なので、いつ申請するかは、病院の相談員と相談して決めてください。</p>'
'<h2>認定調査の日に、家族がすること</h2><p>調査員が、自宅や病院など、本人がふだん過ごしている場所に来ます。決まった74の項目について、本人と家族から聞き取ります。</p>'
+T([['聞かれること','たとえば'],['体の動き','起き上がり、立ち上がり、歩くこと'],['暮らしの動作','食事、トイレ、着替え'],['もの忘れや理解','いまの季節や場所が分かるか、直前のことを覚えているか'],['気持ちや行動','同じ話をくり返す、夜に起きてしまう'],['社会での暮らし','薬やお金の管理、買い物']])+
f'<p>国の調査員向けの手引きは、ふだんの様子を知っている家族などに、できるだけ立ち会ってもらうよう求めています。日程の連絡が来たら、同席できる日を伝えてください。<span class="n">{A("chosain","認定調査員テキスト")}</span></p>'
'<h3>前の日までに、メモを作る</h3><p>体の動きや手助けの多くは、調査の日までの約1週間の様子で判断されます。行動の変化は、約1か月の様子が見られます。その日だけ調子がよいこともあるので、メモにしておくと伝えもれを防げます。</p>'+L(['手助けをしていること（何を、週に何回くらい）','できる日と、できない日があること','転んだこと、火の消し忘れなど、困った出来事と日付','飲んでいる薬と、かかっている病院'])+
'<p>本人の前で言いにくいことは、メモで渡すか、別に話す時間をもらえるか、調査員に聞いてください。実際より重く言う必要はありません。ふだんのままを伝えてください。</p>'
'<h2>結果が出るまでの日数</h2><p>法律では、申請から30日以内と決まっています。ただし、特別な理由があるときは延ばせます。</p>'
'<div class="bars" role="img" aria-label="申請から結果までの日数。法律の原則は30日、全国の平均は39.5日"><div><b>法律の原則</b><span><i style="width:55%"></i>30日</span></div><div><b>全国の平均</b><span><i style="width:72.4%"></i>39.5日</span></div></div>'
f'<p>平均は、2022年10月〜2023年3月の申請分です。申請から、審査会の判定が出た日までを数えています。通知が届くのは、そのあとです。途中の主治医の意見書は、頼んでから届くまで平均17.8日かかっていました。<span class="n">{A("nintei","厚生労働省の資料")}</span></p>'
'<p>申請する前に「要介護認定を申請します」と主治医に伝え、しばらく受診していなければ、受診が必要かも聞いておくと安心です。</p>'
'<h2>結果を待つあいだも、サービスは使える</h2><p>認定は、申請した日までさかのぼって有効になります。急ぐときは、結果が出る前に、仮の計画（暫定ケアプラン）でサービスを始められます。</p><div class="note"><b>注意</b><br>認定が見込みより軽いと、上限を超えた分は全額が自己負担になります。「非該当」だった場合は、使った分の全額が自己負担になります。どこまで使うかは、地域包括支援センターかケアマネジャーと相談して決めてください。</div>'
'<h2>結果の見方と、次に連絡するところ</h2>'+T([['結果','次にすること'],[NW('要支援1・2'),'地域包括支援センターに連絡し、介護予防の計画を作ってもらう'],[NW('要介護1〜5'),'居宅介護支援事業所に連絡し、ケアマネジャーに計画（ケアプラン）を頼む'],[NW('非該当'),'介護保険のサービスは使えない。市区町村の別のサービスを使える場合があるので、地域包括支援センターに相談する']])+
'<p>数字が大きいほど、必要な介護が多い状態です。使える量の上限も変わります。金額は<a href="/okane/">介護にかかるお金</a>で確かめられます。</p>'
'<h2>結果に納得できないとき、状態が変わったとき</h2>'+L(['<b>まず、理由を聞く</b>：市区町村の介護保険の窓口で、説明を受けられます','<b>状態が変わったら、区分変更を申請する</b>：次の更新を待たずに、認定の見直しを頼めます','<b>決定に不服があるとき</b>：都道府県の介護保険審査会に、審査請求ができます。期限は原則、結果を知った日の翌日から3か月以内です'])+
f'<p class="n">{A("kigen","埼玉県の案内")}・{A("fufuku","東京都の案内")}</p>'
'<h2>認定には、期限がある</h2>'+T([['申請の種類','有効期間の原則','決められる範囲'],['はじめての申請','6か月','3〜12か月'],['更新の申請','12か月','3〜48か月']])+
f'<p>実際の期間は、人によって違います。期限は介護保険被保険者証で確かめてください。更新は、期限の60日前から申請できます。期限が切れる前に出してください。<span class="n">{A("kigen","埼玉県の案内")}</span></p>'
'<h2>申請のほかにも、やることがある</h2><p>仕事の休み方、退院の準備、家族の役割分担まで、あなたの状況に合わせて期限の順に並べます。</p><a class="go" href="/plan/">行程表をつくる（1分）</a>'
+SRC('flow','hou','nintei','shikumi','chosain','tokutei','kigen','fufuku')),

('/okane/','親の介護にかかるお金｜月いくら・自己負担の上限はいくら','親の介護にかかるお金を、公的な数字でまとめました。月の平均は9.0万円、在宅5.3万円・施設13.8万円。要介護度ごとの上限、払い戻しの制度、介護休業の給付金まで。',
'<h1>親の介護にかかるお金。月いくらで、上限はいくらか</h1><div class="k"><p>結論</p><p>月の平均は9.0万円です。ただし、家で介護するか、施設に入るかで、2倍以上の差があります。自己負担には月ごとの上限があり、超えた分は戻ります。</p></div>'
'<h2>実際にかかっている金額</h2><p>過去3年に介護を経験した人への調査（2024年度）です。介護保険の自己負担も含みます。</p>'
'<div class="bars" role="img" aria-label="月々の費用。在宅5.3万円、全体の平均9.0万円、施設13.8万円"><div><b>在宅</b><span><i style="width:28.8%"></i>5.3万円</span></div><div><b>平均</b><span><i style="width:48.9%"></i>9.0万円</span></div><div><b>施設</b><span><i style="width:75%"></i>13.8万円</span></div></div>'
+T([['項目','平均'],['月々の費用','9.0万円'],['一時的な費用（住宅の改修、介護用ベッドなど）','47.2万円'],['介護の期間','4年7か月']],r=(1,))+
f'<p>介護が4年を超えた人は、約4割でした。<span class="n">{A("jili","生命保険文化センターの調査")}</span></p>'
'<h2>介護サービスの自己負担は、1〜3割</h2><p>介護保険のサービスは、かかった費用の1割を払います。所得が一定以上の人は、2割か3割です。</p><p>家で使うサービスには、要介護度ごとに、ひと月に使える上限があります。上限を超えた分は、全額が自己負担になります。</p>'
+T([['認定','ひと月の上限','1割負担なら']]+[[a,yen(n),'最大 '+yen(n//10)] for a,n in LIMIT],r=(1,2))+
f'<p class="n">金額は標準的な地域の場合で、地域によって少し変わります。{A("fee","介護サービス情報公表システム")}</p>'
'<h2>払いすぎた分は、戻ってくる</h2><p>ひと月の自己負担の合計が上限を超えると、超えた分が戻ります（高額介護サービス費）。世帯で合算できます。</p>'
+T([['世帯の区分','ひと月の上限'],['課税所得690万円以上の人がいる','140,100円（世帯）'],['課税所得380万円以上690万円未満の人がいる','93,000円（世帯）'],['住民税がかかっている世帯（上の2つ以外）','44,400円（世帯）'],['世帯の全員が住民税非課税','24,600円（世帯）'],['うち、年金などの収入が一定額以下の人','15,000円（個人）'],['生活保護を受けている人','15,000円']],r=(1,))+
f'<p>施設での食費や部屋代、福祉用具の購入、住宅の改修は、この上限の対象外です。申請は市区町村の窓口です。区分のこまかい条件は、窓口で確かめてください。<span class="n">{A("fee","介護サービス情報公表システム")}</span></p>'
'<h2>仕事を休んだときの、給付金</h2><p>雇用保険に入っている人が介護休業を取ると、休んだ期間の賃金のおよそ67%が出ます（介護休業給付金）。</p>'
+T([['休む前の月給（額面）','1か月休んだときの給付金の目安'],['20万円','約13.4万円'],['30万円','約20.1万円'],['40万円','約26.8万円'],['54.66万円以上','366,222円（上限）']],r=(1,))+
f'<p>対象の家族1人につき、通算93日、3回までです。上限額は2027年7月31日までのものです。休業中に会社から賃金が出ると、減ることがあります。<span class="n">{A("kyufu","厚生労働省の説明")}</span></p>'
'<h2>先に確かめておくと、困らないこと</h2><p>介護は平均で4年7か月続きます。費用を親本人の年金や貯金から出せるかどうかで、家族の負担は大きく変わります。年金の額、通帳のある場所、入っている保険を、話せるうちに聞いておいてください。</p><a class="go" href="/plan/">行程表をつくる</a>'
+SRC('jili','fee','kyufu','kyugyo')),


('/about/','このサイトについて｜親の介護 はじめの90日','親の介護 はじめの90日の運営と、ページの作り方について。',
'<h1>このサイトについて</h1>'+T([['項目','内容'],['運営','個人（SHIOKONBU）'],['していること','親の介護が始まった人のための、手続きと段取りの情報提供'],['していないこと','介護の事業所や施設の紹介、申請の代行、医療や法律の助言'],['ページの作り方','国や市区町村の公式の情報をAIが読んで下書きし、出典と確認日を付けています。介護や医療の専門家による監修は、まだ受けていません'],['お金','事業所や施設から、掲載料や紹介料は受け取っていません（2026年12月時点）。広告もありません'],['入力した内容','行程表で選んだ内容は、あなたの端末の中にだけ保存されます。「最初からやり直す」で消せます'],['誤りの連絡','<a href="https://github.com/NORI-silver/kaigo-lp/issues">GitHubの連絡ページ</a>から。公開の場なので、個人情報は書かないでください']])+JA),
]

def city_page(k):
    c=CITIES[k];n=c['name'];hk=c['hokatsu'];has=any(h[3] for h in hk)
    rows=[(['地区','センター','電話'] if has else ['センター','電話'])]+[([h[3]] if has else [])+[f'{h[0]}<br><span class="n">{h[1]}</span>',tel(h[2])] for h in hk]
    body=(f'<h1>{n}で親の介護が始まったら。窓口と申請先</h1><div class="k"><p>結論</p><p>最初の相談は、親が住む地区の地域包括支援センターへ。相談は無料です。要介護認定の申請は、{c["apply"][0][0]}などで出せます。</p></div>'
     f'<h2>地域包括支援センター（{len(hk)}か所）</h2><p>{c["hours"]}。{c["extra"]}</p>'+T(rows)+
     f'<p>担当の地区は、<a href="{c["areaUrl"]}">市の案内</a>で確かめられます。分からないときは、市の{c["contact"][0]}へ。{tel(c["contact"][1])}</p>'
     '<h2>要介護認定の申請先</h2><p>本人のほか、家族が申請できます。</p>'+T([['出し方','くわしく']]+[list(x) for x in c['apply']])+
     f'<p>申請の問い合わせは、{c["nintei"][0]}へ。{tel(c["nintei"][1])}</p>'
     '<h2>必要なもの</h2>'+L(c['docs'])+f'<p>申請書の様式と最新の案内は、<a href="{c["applyUrl"]}">市のページ</a>で確かめてください。</p>'
     '<h2>申請のあと</h2>'+L(['調査員が本人に会い、体や暮らしの様子を聞き取ります','市が主治医に意見書を頼みます','審査のあと、結果が届きます'],'ol')+(f'<p>{c["after"]}</p>' if c['after'] else '')+
     f'<p>調査の日に家族がすることや、結果までの日数は、<a href="/nintei/">介護認定を受けるには</a>にまとめています。</p><a class="go" href="/plan/">{n}の行程表をつくる</a>'
     '<h2>出典</h2><ul class="n">'+''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in c['src'])+f'</ul><p class="n">確認日：{CHECKED}。窓口や受付時間は変わることがあります。出かける前に、必ず電話で確かめてください。</p>')
    return (f'/{k}/',f'{n}の地域包括支援センター一覧と要介護認定の申請先',f'{c["pref"]}{n}で親の介護が始まったときの窓口。地域包括支援センター{len(hk)}か所の住所・電話・開いている時間と、要介護認定の申請先・必要なものをまとめました。',body)
AREA=('/area/','市区町村から窓口を探す｜地域包括支援センターと要介護認定の申請先','親が住む市区町村の、介護の相談窓口（地域包括支援センター）と要介護認定の申請先を、市の公式ページで確かめてまとめています。',
 '<h1>市区町村から、窓口を探す</h1><p>親が住んでいる市区町村を選んでください。地域包括支援センターの電話と、要介護認定の申請先が分かります。市の公式ページで確かめたものだけを載せています。</p><div class="cards">'+''.join(f'<a href="/{k}/"><b>{CITIES[k]["pref"]}{CITIES[k]["name"]}</b>地域包括支援センター{len(CITIES[k]["hokatsu"])}か所と、申請の出し先</a>' for k in ORDER)+'</div>'
 '<h2>一覧にない市区町村の場合</h2>'+L(['「（市区町村の名前） 地域包括支援センター」で検索する','見つからなければ、役所の「高齢者の担当」に電話して、担当のセンターを聞く','国の<a href="https://www.kaigokensaku.mhlw.go.jp/">介護サービス情報公表システム</a>でも探せます'])+'<p>窓口は、あなたの住む市ではなく、親が住んでいる市区町村です。市区町村は、順に増やしています。</p><a class="go" href="/plan/">行程表をつくる</a>')
pages[-1:-1]=[AREA]+[city_page(k) for k in ORDER]

def site(out,pages):
    shutil.rmtree(out,ignore_errors=True);e=html.escape
    nav=[('/plan/','行程表'),('/nintei/','要介護認定'),('/okane/','お金'),('/area/','市区町村')]
    foot='<p>このサイトは情報提供だけを行い、事業所や施設の紹介はしていません。制度や金額は、必ず窓口で確かめてください。</p><p><a href="/about/">このサイトについて・アクセス解析</a></p>'
    for p,t,d,body in pages:
        u=f'https://{HOST}{p}';h1=re.search(r'<h1>(.*?)</h1>',body)[1]
        ld={'@context':'https://schema.org','@type':'WebSite' if p=='/' else 'Article','name' if p=='/' else 'headline':NAME if p=='/' else re.sub('<.*?>','',h1),'url':u,'inLanguage':'ja'}
        if p!='/':ld|={'datePublished':FIRST,'dateModified':DATES.get(p,FIRST),'description':d}
        os.makedirs(out+p,exist_ok=True)
        open(out+p+'index.html','w').write(f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<title>{e(t)}</title><meta name="description" content="{e(d)}"><link rel="canonical" href="{u}">
<meta property="og:title" content="{e(t)}"><meta property="og:description" content="{e(d)}"><meta property="og:url" content="{u}"><meta property="og:site_name" content="{e(NAME)}"><meta property="og:type" content="{'website' if p=='/' else 'article'}">
<script src="/assets/ga.js" defer></script>
{HEAD}<style>{CSS}</style><script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script></head>
<body><header><div class="w"><a class="b" href="/">{NAME}</a>{''.join(f'<a href="{a}">{b}</a>' for a,b in nav)}</div></header><main class="w">{body}</main><footer><div class="w">{foot}</div></footer></body></html>''')
    open(out+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>https://{HOST}{p[0]}</loc><lastmod>{DATES.get(p[0],FIRST)}</lastmod></url>' for p in pages)+'</urlset>\n')
    open(out+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: https://{HOST}/sitemap.xml\n');open(out+'/CNAME','w').write(HOST+'\n');open(out+'/.nojekyll','w').close()
    os.makedirs(out+'/assets');open(out+'/assets/ga.js','w').write(open(HERE+'/ga.tpl.js').read().replace('__HOST__',HOST).replace('__TOOLS__','["mk","cp","pr"]'))
site(OUT,pages)
print('built',len(pages),'pages ->',OUT)
