# Bad Todoツアー：診断前に機能を一通り試す

徳丸浩「Bad Todoツアー～Bad Todoの機能を一通り試す～」。[元動画](https://www.youtube.com/watch?v=8MopUnF7pUw)。公開日2023-03-14。2026-12-15、字幕0〜1567秒・526行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[20秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=20s)からサイト調査（クローリング）が診断の大切な一歩であること、今回は記録を省くこと。[63秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=63s)から組み込みユーザーではなく会員登録から始める方針。[85秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=85s)から診断用と分かるユーザーIDを付けること。[180秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=180s)からBurpのTargetタブで訪問済み・未訪問のパスを見分けること。[224秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=224s)からTodo追加（期限、公開設定、メモ、添付、URL）。[336秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=336s)から添付削除のPOSTに含まれるCookie・トークン・項目IDの確認。[437秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=437s)からXMLのインポート・エクスポート。[537秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=537s)から、診断ではエクスポートした実物を雛形にして改変・インポートする順序がよいという助言。[600秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=600s)からメール重複確認がJavaScriptからAPIを呼んでいること。[666秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=666s)から変更したパスワード等を必ず記録する注意。[716秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=716s)から空欄で送ったときの挙動確認、IDも変更できること。[758秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=758s)から退会は巡回できなくなるので後回しにすること。[774秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=774s)から問い合わせ。[803秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=803s)から本番環境で巡回する場合は診断用と分かる入力にする注意。[834秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=834s)から送信メールのヘッダ・本文の確認と、[928秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=928s)から外部入力がメールへ入る箇所をメモすること。[964秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=964s)から検索・曖昧検索。[1001秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1001s)から完了・エクスポート・削除の一括操作と、[1045秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1045s)から他人の項目を選んだときの挙動。[1123秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1123s)から削除リクエストのパラメータ。[1160秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1160s)から未訪問の機能（退会、パスワードリセット）の洗い出し。[1200秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1200s)からパスワードリセットの結果がおかしいこと、[1276秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1276s)から「納得できない点」をメモする助言。[1291秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1291s)から退会。[1324秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1324s)から管理者でログインして増えるメニュー（会員一覧、他ユーザーの変更、管理者の追加）。[1495秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1495s)から管理者権限のオン・オフ。[1537秒](https://www.youtube.com/watch?v=8MopUnF7pUw&t=1537s)から、巡回結果を表にまとめ、それをもとに診断対象画面を決めるという流れ。

## Skillへ整理した内容と補正

動画の主張: 診断の前に、利用者が通る順に正常系の機能を一通り操作し、画面・リクエスト・パラメータを記録する（実務では表計算ソフトの画面一覧表）。破壊的・状態を失う操作（退会）は最後に回す。役割（一般・管理者）ごとに見える機能を確かめる。違和感は診断の材料としてメモする。

独自補足（manual-web-vulnerability-assessmentへ反映）: 画面一覧表へ、機能、URL・メソッド、パラメータと由来（フォーム、hidden、Cookie、JSON、ファイル）、必要な権限、状態変化、副作用（メール送信、外部取得、ファイル保存）、トークンの有無、疑義メモを列として持たせる。テストデータと変更した認証情報を記録し、診断後の後始末（作成アカウント・データの削除、初期化）につなげる。

補正: 動画の「本番で巡回する場合」の注意は、契約・許可のある診断に限った話として扱う。許可のない第三者サイトでの巡回・改変は対象外。現行Bad Todo（v2.1.0、[CHANGELOG](https://github.com/ockeghem/badtodo/blob/main/CHANGELOG.md)）ではURL登録時のプレビュー機能が追加されており、動画時点の機能一覧と異なる。データの初期化は[使い方](https://github.com/ockeghem/badtodo/blob/main/docs/usage.md)の初期化スクリプトで行える（2026-12-15確認）。

## 限界

字幕から機能名・操作を読み取ったもので、各画面やBurpの表示は映像で確認していない。動画は記録を省略しているため、画面一覧表の列構成は独自の提案である。動画中の疑わしい挙動（リセット、他人の項目、管理者権限）の真偽はこの動画では判定しておらず、本作業でも再現していない。
