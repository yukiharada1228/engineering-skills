# 常時HTTPSでもCookieのSecure属性が必要な理由

徳丸浩「TCP/IPを理解している人ほど間違いやすい 常時SSLでもCookieのSecure属性が必要な理由」。[元動画](https://www.youtube.com/watch?v=yXNOJE9kGK8)。公開日2020-08-11。2026-12-15、字幕0〜602秒・144行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[26秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=26s)からSecure属性の意味。[59秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=59s)から公衆無線LANでの盗聴という典型状況。[77秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=77s)からWPA2-PSKでパスワードを共有する場合の危険（総務省の資料の引用）。[151秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=151s)から偽アクセスポイント。[191秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=191s)からHTTPとHTTPSの混在コンテンツで平文のCookieが送られる例。[260秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=260s)から全体がHTTPSでも罠ページからHTTPのURLへ誘導されると送られること。[310秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=310s)から「80番ポートを閉じれば大丈夫」という意見と3ウェイハンドシェイク。[400秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=400s)から443番ポートへ平文HTTPを送らせる方法と、要求にCookieが含まれればレスポンスのステータスは無関係という点。[479秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=479s)からまとめ。[542秒](https://www.youtube.com/watch?v=yXNOJE9kGK8&t=542s)からSameSiteやサードパーティCookie制限との関係（範囲外）。

## Skillへ整理した内容と補正

動画の主張: Secure属性のないCookieは平文HTTPの要求にも付く。80番ポートを閉じても、`http://対象:443/`のように平文HTTPをHTTPSのポートへ送らせれば、TCP接続は確立し要求にCookieが載るため盗聴され得る。中間者がいれば別の方法もある。Secure属性には欠点がないので常時HTTPSでも付ける。

独自補足: レビューでは「ポートを閉じた」「全ページHTTPS」を理由にSecureを省かない判断とし、要求側にCookieが載るかを確認する検証に置き換えた。

現行資料で確認: [MDN Strict-Transport-Security](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security) によれば、HSTSホストへの`http`URLはポート80なら443へ、明示された他のポートはそのままHTTPSで接続されるため、HSTSを知っているブラウザでは動画の443番ポートへの平文送信は成立しない。ただし初回接続前やHSTSの対象外のホストでは残るため、Secureは引き続き必要。[MDN Mixed content](https://developer.mozilla.org/en-US/docs/Web/Security/Mixed_content) によれば、現行ブラウザはHTTPSページ内の画像等をHTTPSへ自動昇格し、他の種類は遮断する（IPアドレスのホストは遮断）。動画の混在コンテンツの例は当時の挙動として扱う。罠ページ自体が攻撃者のHTTPページの場合は混在コンテンツではない。SameSiteの既定値はブラウザにより異なり（[MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)）、送信されない場合があっても、それをSecureの代わりにしない。

## 限界

2020年の動画。パケットキャプチャ画面・デモは未照合。各ブラウザの現行の混在コンテンツやSameSite既定値の実機確認は未実施。
