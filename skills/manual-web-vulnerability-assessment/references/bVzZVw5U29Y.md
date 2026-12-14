# やられアプリBad Todoの公開と実習環境の構成

徳丸浩「脆弱性てんこ盛り やられアプリ Bad Todo 公開の儀」（YouTubeライブ）。[元動画](https://www.youtube.com/watch?v=bVzZVw5U29Y)。公開日2023-02-28。2026-12-15、字幕26〜3671秒・1102行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[49秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=49s)からリポジトリ公開の趣旨。[89秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=89s)から、教材のサンプルより本物に近いやられアプリが必要という説明。[175秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=175s)からウェブ健康診断仕様の由来（地方公共団体向け無料診断事業の仕様、後にIPAへ移管）。[339秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=339s)から13番目「クローラへの耐性」が追加された経緯。[557秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=557s)からGitHubで公開へ変更する操作。[714秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=714s)からWSL上でのclone・イメージ取得の失敗（名前解決）と、デモの中断。[1181秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1181s)からREADMEの説明。[1222秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1222s)から、現代の処理系では起きにくいHTTPヘッダ・インジェクションをPHPに手を入れて再現した話。[1274秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1274s)から手作りのセッション管理機構とクローラ耐性。[1457秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1457s)から「健康診断仕様の大項目が全部入っている」ことがヒントになるという説明。[1486秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1486s)からOWASP Top 10等の対応。[1538秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1538s)から作者の診断結果表（約40画面、同じ脆弱性でも複数の変種）。[1665秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1665s)から政府向け脆弱性診断ガイドラインが挙げる競合状態の不整合。[1795秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1795s)からBurp Suite前提の理由。[1873秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1873s)から組み込みChromiumの利点（プロキシ設定済み、普段のブラウザへ診断用CA証明書を入れない）。[1934秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1934s)から巡回→画面一覧表→仕様に沿った診断→報告→後始末の流れ。[1987秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=1987s)から受動的攻撃の確認用の罠ページ区画。[2049秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=2049s)からAdminerでDBを「カンニング」できること。[2219秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=2219s)から利用条件（非営利の個人）。[2416秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=2416s)からBurpの上流プロキシ設定。[2569秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=2569s)から日本語表示のフォント設定。[2610秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=2610s)からメール受信確認用のMailCatcher。[2697秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=2697s)からCTF的なヒント機能はなく「ただのアプリ」である点。[2745秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=2745s)からログイン応答のLocationヘッダへの着目。[2900秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=2900s)から4コンテナ構成（フォワードプロキシ経由、キャッシュ系脆弱性のためのリバースプロキシ）。[3001秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=3001s)から本題外の質疑。[3133秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=3133s)から公開期間と、発見記事を書く際のネタバレ注意。[3245秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=3245s)から競合状態の質問。[3499秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=3499s)から競合状態の再現が環境（CPUコア数）に依存し、ソースコード診断で見るのもよいという説明。[3606秒](https://www.youtube.com/watch?v=bVzZVw5U29Y&t=3606s)から競合状態の定義とDB上の競合。

## Skillへ整理した内容と補正

動画の主張: やられアプリは脆弱性の所在を学ぶための教材で、巡回して画面一覧表を作り、ウェブ健康診断仕様などの観点で診断し、報告するという実務の流れで使う。DBの閲覧や罠ページ区画は学習の補助であり、ヒント機能を持たない。競合状態は環境に依存して再現しにくい。

独自補足（manual-web-vulnerability-assessmentへ反映）: 補助機能（DB閲覧、クエリーログ、ソースコード）で得た知見と、ブラックボックスの通信だけで確認できた事実を報告で区別する。再現できなかった項目を「問題なし」にせず、未確認・再現条件依存として残す。診断用CA証明書は専用ブラウザ・プロファイルに閉じる。

現行の一次資料で確認・補正した点（2026-12-15確認）:

- [Bad Todoリポジトリ](https://github.com/ockeghem/badtodo)、[インストール手順](https://github.com/ockeghem/badtodo/blob/main/docs/install.md)、[使い方](https://github.com/ockeghem/badtodo/blob/main/docs/usage.md)、[CHANGELOG](https://github.com/ockeghem/badtodo/blob/main/CHANGELOG.md): 動画時点はv2.0.0（2023-02-28）。現在の最新リリースはv2.1.0（2023-06-05）で、URLプレビュー機能や脆弱性の追加がある。手順は`docker compose up -d`（Compose v2）表記。公開ポートは既定で127.0.0.1に束縛され、入口はフォワードプロキシ（既定23128）、直接アクセスは4080/4443。Burp設定ファイルは`materials/badtodo_user.json`。データ初期化・Nginxキャッシュ削除のスクリプト、クエリーログの場所（`/var/lib/mysql/query.log`）が記載されている。
- 利用条件はREADMEのとおりCC BY-NC-ND 4.0で、非営利の個人に限る。動画の説明に加え、現行READMEでは条件を満たす学校・教育機関が申請で利用できる旨がある。業務・研修での利用は作者への確認が必要。
- 動画は「HTTPヘッダ・インジェクションはPHP 5.1.1か5.1.2で修正」と迷っている。[PHP 5 ChangeLog](https://www.php.net/ChangeLog-5.php)のVersion 5.1.2に「ヘッダを1行に制限してヘッダ・インジェクションを防ぐ」修正がある。Bad TodoはPHP 5.3.3を改変して脆弱にしており、現行PHPで同じ挙動を期待しない。
- [IPA 安全なウェブサイトの作り方](https://www.ipa.go.jp/security/vuln/websecurity/about.html): 動画・Bad Todo文書の旧URLから移動している。改訂第7版（第4刷 2021-03-31）が最新で、別冊としてウェブ健康診断仕様（2012-12-26）を掲載。
- [Burp Suite Connections設定](https://portswigger.net/burp/documentation/desktop/settings/network/connections): 上流プロキシはSettings > Network > Connectionsで、ユーザー単位とプロジェクト単位がある。
- デジタル庁の「政府情報システムにおける脆弱性診断導入ガイドライン」（DS-221、初版2022-06-30）は動画の紹介を記録したのみで、現行版の該当表は未確認。

## 限界

ライブ中のトラブルでインストールの実演は失敗しており、動作の説明の多くは事前録画とREADMEの読み上げである。作者の診断結果（正解表）は公開されていない。Bad Todo自体の起動・各脆弱性の再現は本作業で実施していない。質疑（ホワイトリスト型対策、競合状態の事例）は主題外として要点のみ記録した。
