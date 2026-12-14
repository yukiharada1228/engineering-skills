# CookieのHttpOnly属性とXSSの影響範囲

徳丸浩「クロスサイトスクリプティング(XSS)対策としてCookieのHttpOnly属性でどこまで安全になるのか」。[元動画](https://www.youtube.com/watch?v=4JREwhSC2dQ)。公開日2020-07-25。2026-12-15、字幕0〜812秒・211行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[27秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=27s)からCookieの送受信とJavaScriptからの参照の復習。[88秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=88s)からHttpOnly属性の意味と、XSSの緩和策という位置付け。[135秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=135s)から徳丸本第2版付属の実習用アプリ（Bad Todo）でHttpOnlyなしのCookieが読める様子。[185秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=185s)からアプリ側とPHP設定でHttpOnlyを付ける変更。[256秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=256s)から「HttpOnlyならXSSの被害はないか」という問い。[269秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=269s)からページ内容（DOM）の読み取り。[291秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=291s)から同一オリジンの別ページを読む要求にもCookieが付くこと。[403秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=403s)からCORSの資格情報設定やSameSiteがXSSには関係しない理由。[435秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=435s)からパスワード変更画面とCSRFトークン。[520秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=520s)からHttpOnly下でもXSS経由でパスワードが変更されるデモ。[687秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=687s)からまとめ。[744秒](https://www.youtube.com/watch?v=4JREwhSC2dQ&t=744s)から再認証という別の緩和策。

## Skillへ整理した内容と補正

動画の主張: HttpOnlyはJavaScriptからのCookieの参照・更新を禁じるが、XSSで動くスクリプトは同一オリジンとして正規のスクリプトと区別できない。DOMの読み取り、同一オリジンへのXHR/fetch（Cookieは自動付与）、CSRFトークンを先に読んでの更新要求ができるため、影響の軽減は小さい。SameSiteやCORSの設定はXSSには効かない。パスワード変更時の現在パスワード要求（再認証）は、場面は限られるがHttpOnlyより効く緩和策になることがある。

独自補足: これをCookie設計のレビューで「HttpOnly=XSS対策済み」と扱わない判断へ整理した。XSSの根本対策は出力文脈に応じたエスケープ等であり、本Skillでは扱わずレビュー時に別途確認する事項とした。重要操作の再認証は、XSSのほかセッション窃取後の被害範囲も狭める設計として扱う。デモの攻撃コードは再掲しない。Bad Todoは自分の管理するローカル隔離環境で使う前提とする。

現行資料で確認: [MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) は、HttpOnly付きCookieもfetchやXMLHttpRequestの要求には送られ、XSSの「緩和」と説明しており、動画の主張と一致する。同ページには、Set-Cookieでしか設定できないことを示す新しい`__Http-`・`__Host-Http-` prefixの記載があるが、[RFC 6265bis draft-22](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-rfc6265bis)には定義がなく、ブラウザの対応状況は未確認。

## 限界

2020年の動画で、PHPの設定方法（`.user.ini`等）はその環境に固有。デモの内容は字幕から再構成したもので、画面・コードは未照合。XSS以外のCookie窃取経路は別動画（yXNOJE9kGK8、GP1eEit1quY）で扱う。
