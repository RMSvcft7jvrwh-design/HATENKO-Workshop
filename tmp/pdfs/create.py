from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
pdfmetrics.registerFont(TTFont('JP', 'C:/Windows/Fonts/meiryo.ttc', subfontIndex=0))
out='output/pdf/提出用_ワイヤーフレーム_サイトマップ.pdf'
c=canvas.Canvas(out,pagesize=A4); W,H=A4
font='JP'
def txt(x,y,s,size=9,color='#222222'):
 c.setFillColor(colors.HexColor(color)); c.setFont(font,size); c.drawString(x,y,s)
def box(x,y,w,h,label,fill='#f3f3f3',size=9):
 c.setStrokeColor(colors.HexColor('#777777')); c.setFillColor(colors.HexColor(fill)); c.rect(x,y,w,h,fill=1,stroke=1); txt(x+7,y+h/2-3,label,size)
def head(title,sub,n):
 txt(38,H-46,'HATENKO × inimu  |  制作実習',9,'#666666'); txt(38,H-75,title,19); txt(38,H-94,sub,9,'#555555'); c.setStrokeColor(colors.HexColor('#aaaaaa')); c.line(38,H-105,W-38,H-105); txt(W-85,25,str(n)+' / 3',9,'#777777')
def end(): c.showPage()
head('サイトマップ','1ページ構成・ページ内リンクと表示される画面',1)
box(170,690,255,35,'トップページ  index.html  #top','#dedede',11)
txt(49,665,'スクロール順',10)
items=[('01  ヒーロー','メイン画像・キャッチコピー'),('02  体験の流れ  #how','香りを選ぶ → まとう・重ねる → 浅草を歩く'),('03  香りの世界  #fragrances','浮世五香 / 時巡五景・ギャラリー'),('04  聞き重ね  #layering','浅草の聞き重ね・ギャラリー'),('05  浅草を歩く  #walks','門前 / 抜裏 / 河岸 → 各コース詳細'),('06  料金・予約  #price','体験料金・予約ボタン'),('07  アクセス  #access','店舗情報・地図 → Googleマップ'),('08  よくあるご質問  #faq','質問を開閉して回答を表示'),('09  予約への案内  #final','予約ボタン → デモ案内'),('10  フッター','ブランド・外部リンク（未設定）・注意書き')]
y=641
for a,b in items:
 box(48,y-25,245,29,a,'#eeeeee',9); box(303,y-25,244,29,b,'#ffffff',8); y-=37
txt(48,236,'画面内の操作・遷移',10)
box(48,195,245,28,'コースカード → コース詳細モーダル','#ffffff',8)
box(303,195,244,28,'予約ボタン → 予約デモ案内','#ffffff',8)
box(48,155,499,28,'ナビゲーション → 該当セクションへ移動 / ロゴ → ページ先頭','#ffffff',8)
txt(48,126,'※ 別ページへの予約遷移はありません。予約は受け付けない実習用デモです。',8)
txt(48,109,'※ Googleマップは外部サイト。フッターの外部リンク先は未設定です。',8)
end()
head('ワイヤーフレーム  PC','ページ全体の情報配置（模式図・縦方向を圧縮）',2)
x=68; w=458
box(x,690,w,18,'実習作品・予約を受け付けない旨の案内','#dddddd',8)
box(x,664,w,24,'ロゴ　　　　体験の流れ　｜　香りの世界　｜　浅草を歩く　｜　アクセス','#eeeeee',8)
box(x,590,w,70,'メインビジュアル　／　キャッチコピー・説明文','#dedede',10)
box(x,527,w,57,'体験の流れ　　01 香りを選ぶ　｜　02 まとう・重ねる　｜　03 歩く','#ffffff',8)
box(x,448,w,73,'香りの世界　　浮世五香 / 時巡五景　［画像ギャラリー　〈　〉］','#f3f3f3',8)
box(x,389,w,53,'聞き重ね　　［画像ギャラリー　〈　〉］','#ffffff',9)
box(x,327,w,56,'浅草を歩く　　 ［門前］　　［抜裏］　　［河岸］ → 詳細','#f3f3f3',9)
box(x,270,w,51,'料金　¥1,000　　　　　　　［体験を予約する］','#dddddd',9)
box(x,210,w,54,'アクセス　　　［地図］　　　　　　　　店舗情報 / 地図リンク','#ffffff',9)
box(x,158,w,46,'よくあるご質問　　　質問 ＋　／　クリックで回答を表示','#f3f3f3',9)
box(x,115,w,37,'予約への案内　　　　　　　　［体験を予約する］','#dddddd',9)
box(x,72,w,37,'フッター　ロゴ / リンク / 架空サイトに関する注意書き','#eeeeee',8)
end()
head('ワイヤーフレーム  スマートフォン','縦積みの構成と、操作時に開く画面',3)
x=48; w=200
box(x,682,w,23,'実習作品についての案内','#dddddd',8)
box(x,656,w,22,'ロゴ　　　　　　　☰ メニュー','#eeeeee',8)
box(x,605,w,47,'メイン画像 / キャッチコピー','#dedede',8)
box(x,559,w,42,'体験の流れ  01 → 02 → 03','#ffffff',8)
box(x,505,w,50,'香りの世界 / 2つのギャラリー','#f3f3f3',8)
box(x,462,w,39,'聞き重ね / ギャラリー','#ffffff',8)
box(x,412,w,46,'散策コース / 3コース','#f3f3f3',8)
box(x,367,w,41,'料金 / 予約ボタン','#dddddd',8)
box(x,322,w,41,'アクセス / 地図・店舗情報','#ffffff',8)
box(x,277,w,41,'FAQ / 質問を開閉','#f3f3f3',8)
box(x,232,w,41,'予約案内 / フッター','#eeeeee',8)
txt(283,695,'操作時の表示',11)
box(283,622,261,55,'メニュー：ページ内の各項目へ移動','#eeeeee',9)
box(283,526,261,78,'散策コース詳細','#eeeeee',10)
txt(293,550,'コース地図 / 紹介文 / 立ち寄り先 / 写真',8)
box(283,432,261,76,'予約デモ案内','#eeeeee',10)
txt(293,454,'実際の予約は受け付けない旨を表示',8)
box(283,350,261,62,'FAQ：質問を押すと回答を開閉','#ffffff',9)
txt(48,190,'※ 画面構成を説明するための模式図です。実際の表示比率や装飾とは異なります。',8)
txt(48,172,'※ ナビゲーション項目は画面幅により異なります。',8)
txt(48,150,'対象：破天荒 × inimu  架空サイト / 職業訓練 制作実習作品',8)
c.save()

