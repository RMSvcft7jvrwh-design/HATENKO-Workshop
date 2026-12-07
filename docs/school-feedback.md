# 破天荒：学校フィードバック対応
基準：`main` の `0aed6d4`。改修は `school-feedback` のみ。

## 1. 散策コースのモーダル
- `index.html` / `style.css` / `script.js`。タイトルと閉じるボタンを上段に固定。PCは地図45：解説55とし、地図の後に写真を配置。スマホはタイトル、地図、概要・詳細、写真の順。縦横比は維持。
- 完了条件：3コースで地図が読み込まれ、字切れや横スクロールがなく、縦にスクロールしても閉じられること。PC・iPhone 14相当のWebKitで通過。従来のカルーセルと予約デモも確認。
- コミット：`53c1d68`

## 2. 浅草の聞き重ね
- `index.html` / `style.css`。サムネイルに見出し、各レシピに名称と香り・プッシュ数を既存のalt表記から追加。公式画像ファイルとaltは変更なし。
- 完了条件：4枚のキャプションが表示され、前後へ動き、3レシピの名称・プッシュ数が一致すること。PC・iPhone 14相当で通過。
- コミット：`45b6ade`

## 3. 散策地図の軽量化
- `index.html` / `script.js` / `assets/photos/walk/course-maps/`。3枚を1536×1024のWebP（品質92）に変更。縦横比3:2を維持。未使用のSVG原稿には触れず、PNGはGit履歴に保持。
- 完了条件：3枚ともWebPで読み込まれ、地名・経路が保たれること。PC・iPhone 14相当で開き、iPhone表示幅の変換画像を目視確認。

| コース | PNG（バイト） | WebP（バイト） | 削減率 |
| --- | ---: | ---: | ---: |
| 門前 | 12,132,236 | 378,104 | 96.88% |
| 抜裏 | 12,129,439 | 379,140 | 96.87% |
| 河岸 | 12,095,306 | 382,108 | 96.84% |
| 合計 | 36,356,981 | 1,139,352 | 96.87% |

- コミット：`8a03462`

## 4. リンク
- `index.html` / `script.js`。フッターの3つの仮リンクと散策モーダルの仮リンクを差し替え。既存のページ内アンカーと店舗地図を維持。入力・外部遷移のない予約デモと非公式の注意書きは変更なし。
- [破天荒公式](https://www.hatenko.jp/)、[inimu公式](https://inimu.jp/)、[破天荒公式Instagram](https://www.instagram.com/hatenkofragrances/)（破天荒公式サイトのニュース記事に掲載されたリンク先）。Instagramは公式サイト側のリンクで確認。アカウント自体は検索ツールから閲覧できなかった。
- 散策ルートは[inimu浅草店](https://inimu.jp/pages/store-list)を起点に、既存コースの主要スポットを指定した参考徒歩ルート。門前は[浅草寺の境内案内](https://www.senso-ji.jp/guide/)、抜裏は[台東区の伝法院通り](https://t-navi.city.taito.lg.jp/spot/1267)と[浅草六区案内](https://t-navi.city.taito.lg.jp/features/95)、河岸は[東京都公園協会の隅田川散策地図](https://www.tokyo-park.or.jp/water/terrace/assets/sumidagawa_map20240614.pdf)と[長命寺桜もち公式](https://sakura-mochi.com/info/)で主要地点を照合。
- [Google Maps URLsの仕様](https://developers.google.com/maps/documentation/urls/get-started)に従い、モバイルブラウザ向けに経由地を3つ以内に絞った。全立ち寄り先や地図の線を再現するものではなく、実際に提案される歩行経路はGoogle側で決まる。現地での歩行／iPhone実機は未検証。
- 完了条件：仮リンクや無効なページ内アンカーがなく、3コースで別々の徒歩ルートURLが生成され、新規タブ指定と予約デモが保たれていること。PC・iPhone 14相当で総合確認。

## 総合確認の再実行
PythonのPlaywrightとWebKitを用意し、リポジトリのルートで `python3 tests/school_feedback_smoke.py` を実行。WebKitの実行ファイルを指定する場合は `HT_WEBKIT_EXECUTABLE` を設定。ローカルのテストサーバーで実行し、外部サイトへの遷移はせずに生成されたURLとリンク属性を確認する。
