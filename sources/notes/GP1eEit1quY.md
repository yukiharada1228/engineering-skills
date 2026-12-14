# 常時HTTPSでもCookieは改ざんされ得る

徳丸浩「常時SSLでもCookieの改ざんはできるワケ」。[元動画](https://www.youtube.com/watch?v=GP1eEit1quY)。公開日2020-08-16。2026-12-15、字幕0〜905秒・217行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[10秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=10s)から前回のおさらいと「盗聴は防げても改ざんは防げない」という主題。[31秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=31s)から偽アクセスポイントによる中間者の構成。[122秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=122s)から平文HTTPへの誘導で応答を返しSet-Cookieとリダイレクトを行う流れ。[184秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=184s)から旧Edgeでは既存のSecure付きCookieが上書きされたデモ。[244秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=244s)からChromeではブロックされたデモ。[308秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=308s)からブラウザ別の挙動のまとめと、2016年頃のChrome・Firefoxの変更。[355秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=355s)から別ホストで親ドメインをDomain属性に指定する考え方。[472秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=472s)からSafariで同名Cookieが追加され使われたデモ。[549秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=549s)からSafari・WebKit系（iOSのChrome含む）での挙動のまとめ。[584秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=584s)からログアウト時にCookieを消すべきかという余談。[642秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=642s)から改ざんで生じる脅威（セッション固定化、Cookie由来のXSS、ダブルサブミットCookieの回避、意味のある値の変更）。[726秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=726s)から対策としてのHSTSとその限界。[758秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=758s)から改ざんされても致命的にならない使い方。[840秒](https://www.youtube.com/watch?v=GP1eEit1quY&t=840s)からまとめ。

## Skillへ整理した内容と補正

動画の主張: 中間者は平文HTTPの応答でCookieを注入できる。既存のSecure付きCookieがあると上書きを拒否するブラウザが多いが、Cookieがない場合や、別ホストから親ドメインを指定した同名Cookieでは防げないブラウザがある。HSTSは有効だが別ホストまで考えると完全には難しい。したがって、ログイン時のセッションID再生成、Cookie値の出力時エスケープ、重大な場面でのダブルサブミットCookieの回避、Cookieには乱数（セッションID・トークン）だけを入れる、自分の正当なCookieを他人へ注入される場合も考える、という「改ざん前提の設計」を取る。

独自補足: Skillでは「Cookieの完全性は保証されない」を前提に、注入された値が何に使われるかを列挙して点検する手順にした。中間者の構築手順（ルーター化、転送設定）は再掲しない。

現行資料で確認: [RFC 6265bis draft-22](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-rfc6265bis) の5.7節は、非セキュアな要求からSecure属性付きCookieの保存を無視し、既存のSecure付き同名Cookieとドメインがどちらかの向きでdomain-matchしパスが一致する場合も新しいCookieを無視すると定める。仕様上は動画の親ドメイン指定による同名Cookieも拒否対象になるが、現行Safariでの挙動は未確認。また別名のCookieの注入やパスの非対称な条件は残る。[MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie) によれば、`__Secure-`はHTTPSからSecure付きでしか、`__Host-`はさらにDomainなし・`Path=/`でしか設定できない（非対応ブラウザでは保証なし）。[OWASP CSRF Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html) は単純なダブルサブミットCookieがサブドメインや平文HTTPからのCookie注入に弱いとし、セッションに結び付けた署名付き方式と`__Host-` prefixを推奨しており、動画の指摘と整合する。HSTSの`includeSubDomains`・preloadの条件は[MDN Strict-Transport-Security](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security)で確認した。

## 限界

2020年の動画で、ブラウザ別の挙動は当時の実験結果。現行ブラウザでの再現は未実施。デモ画面は未照合。
