# teratailの質問を読みながらの配信

徳丸浩「Teratailの質問を見ながらだらだら配信するよ」（YouTubeライブ、テスト配信）。[元動画](https://www.youtube.com/watch?v=vFVc_lzf-rA)。公開日2021-01-30。2026-12-15、字幕0〜960秒・330行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[38秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=38s)から質問サイトの紹介と趣旨（質問や回答を批判するのでなく感想を述べる）。[109秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=109s)から非常に古いWordPressと古いPHPで動くサイトを、サーバー移転前に更新したいという質問。[211秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=211s)から初めての作業を受注して納期が迫っている状況、[293秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=293s)から回答者の助言（断る、専門業者やクラウドソーシングへ依頼する）と、[409秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=409s)から厳しいコメントにめげず活用してほしいという話。[447秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=447s)からCORSの許可にlocalhostを加えた場合の危険を尋ねる質問、[550秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=550s)から受動的攻撃の前提ではlocalhostは被害者自身の端末なのでCORS単体では問題になりにくいという登壇者の回答。[660秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=660s)から質問者の退会と、質問サイトの削除の扱い。[744秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=744s)からクエリが一定の長さを超えるとCORSエラーになる質問、[813秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=813s)から原因がサーバーの500エラーでCORSヘッダが付かなかったという解決。[853秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=853s)からHTTPSで表示しているのにPHPの`$_SERVER['HTTPS']`が空になる質問。[899秒](https://www.youtube.com/watch?v=vFVc_lzf-rA&t=899s)から焦りすぎないようにという感想と終了。

## Skillへ整理した内容と補正

セキュリティに関わるのは、CORSの許可Originに開発用のlocalhostを含める評価、CORSエラーに見えて実はサーバーエラーだった切り分け、`$_SERVER['HTTPS']`に頼るHTTPS判定である。これらは「inherited-web-code-pitfall-review」で、Q&A由来の判断を取り込む時の確認項目として使った。古いWordPressの更新や受注の判断は実務手順にならないため、出典メモに留めた。

独自補足と現行仕様の補正:
- CORSの失敗では、ブラウザは詳細をJavaScriptに渡さない。[MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)。エラーレスポンスにCORSヘッダを付けない構成では、サーバー側の失敗もフロントからはCORSエラーに見えるため、ネットワーク・サーバーログでステータスを確認する。この切り分けは既存の「cors-diagnosis」の範囲で、追記候補として報告する。
- localhostの許可について、登壇者の「CORS単体では問題が小さい」という評価は受動的攻撃の前提に基づく。独自補足として、同じ端末上の他のローカルサービスや開発サーバーもそのOriginを名乗れること、本番設定へ開発用Originを混ぜると設定の取り違えや削除漏れが起きることから、本番と開発の許可リストを分けることを推奨とした。危険性を断定する一次資料は確認していない。
- `$_SERVER['HTTPS']`はHTTPSで要求された時に空でない値が入るとPHPマニュアルは説明する。[PHP $_SERVER](https://www.php.net/manual/en/reserved.variables.server.php)。TLSを前段のプロキシ・ロードバランサで終端する構成ではアプリに届く接続はHTTPであり、空になり得る。`X-Forwarded-Proto`等の転送ヘッダは、信頼するプロキシからの値に限って使う（独自補足、ambient-identity-auth-reviewと同じ考え方）。動画の回答本文は字幕から読めず、登壇者がどう回答したかは確認していない。

## 限界

テスト配信で、質問本文・回答本文の多くは画面にあり字幕に含まれない。質問の具体的なURLやコードは確認していない。
