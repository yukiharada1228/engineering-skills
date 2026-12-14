# Qiitaの記事を読みながら指摘する配信

徳丸浩「お昼休みにQiitaの記事を見ながらだらだらライブ配信するよ」（YouTubeライブ）。[元動画](https://www.youtube.com/watch?v=8Ta-IQjGB64)。公開日2021-02-02。2026-12-15、字幕3〜1517秒・523行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[73秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=73s)からユーザー指定の条件でSQLを組み立てる記事（値まで連結せず、条件文にはプレースホルダ、値は配列に集めて後でバインド）。[211秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=211s)からフロント向けセキュリティ対策の記事。[242秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=242s)からJavaScript側の検証は改変できるのでサーバー側の対策が必要という指摘と、OSコマンドを呼ぶAPIの選び方。[302秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=302s)からXSSの対策は狭義のバリデーションでなく表示時のエスケープで、現代のフレームワークは通常の使い方で行うという説明。[384秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=384s)からDOM-based XSSはフロント側で対策すべきという指摘。[437秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=437s)から記事の質はピラミッド状で読み手も見る目が必要という話。[470秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=470s)からnginxのプロキシキャッシュの記事、[523秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=523s)からSet-Cookie付きレスポンスもキャッシュさせる設定、[550秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=550s)から同じセッションIDが多数の利用者に配られる問題。[598秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=598s)からSet-Cookieを隠す対症療法の懸念と、[637秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=637s)からキャッシュしてよいページとしてはいけないページの分離（Cache-Control、ディレクトリ単位のポリシー）。[709秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=709s)から著書のキャッシュからの情報漏洩の項目、[777秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=777s)からクラウドやCDNのキャッシュを効かせたい時の注意。[827秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=827s)からCORSの記事とコピペの連鎖。[949秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=949s)からCORSはCSRF対策ではなくCSRFは独立に対策するという考え方。[1026秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=1026s)からワイルドカード許可が妥当な公開API。[1065秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=1065s)からクッキー付きの要求。[1141秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=1141s)から資格情報付きではワイルドカードが使えないこと。[1184秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=1184s)からExpressのcorsで`origin: true`と資格情報許可を組み合わせる設定の問題、[1263秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=1263s)から自作のローカルアプリで任意のOriginが反射される様子を確認する実演。[1393秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=1393s)から診断で同様のサイトが増えているという話。[1436秒](https://www.youtube.com/watch?v=8Ta-IQjGB64&t=1436s)からセミナー告知。

## Skillへ整理した内容と補正

動画は、記事として広まった実装・設定を読み、どこが危ないかを具体的に指摘する。動的SQLの値の連結、フロントだけの検証、狭義のバリデーションでXSSを防ぐ説明、Set-Cookieを無視させるキャッシュ設定、Originを反射しつつ資格情報を許すCORS設定が中心である。これを「inherited-web-code-pitfall-review」へ、記事・Q&A由来の実装を取り込む前の点検項目として整理した。

CORSの一般的な診断は既存の「cors-diagnosis」の範囲、XSS対策記事の詳細はG6（ライブ: XSS対策記事等）、Cookie・CORSの体系的な扱いはG3の範囲である。ここでは「Originの反射と資格情報の組み合わせ」を取り込み時の誤りの型としてだけ扱う。1263秒の実演は自分で起動したローカルの最小アプリへの確認であり、Skillでも自分が管理する環境での確認に限定した。

現行仕様の補正:
- nginxは既定ではSet-Cookieを含むレスポンスをキャッシュせず、`proxy_ignore_headers`でSet-Cookieを無視させるとこの抑止が外れる。[nginx ngx_http_proxy_module](https://nginx.org/en/docs/http/ngx_http_proxy_module.html)（proxy_cache_valid、proxy_ignore_headers）。
- Expressのcorsミドルウェアの`origin: true`は要求のOriginを反射する。[expressjs/cors](https://github.com/expressjs/cors)。
- 資格情報付きの要求では`Access-Control-Allow-Origin: *`は使えず、明示したOriginが必要である。[MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS)。
- 動画のSameSite Cookieへの言及は簡単なもので、現行の主要ブラウザのSameSite既定値やサードパーティCookieの扱いは今回確認していない。CSRFはCORSと独立に対策するという結論だけを使う。

## 限界

取り上げた記事の本文・URLは字幕から特定できず、記事が後で修正されている可能性がある。画面のコードは字幕の読み上げから推測した。実演のアプリやヘッダの値は確認していない。
