# 偽Wi-FiアクセスポイントとHTTPS・HSTS

徳丸浩「偽Wi-Fiアクセスポイントで本当にパスワードは盗聴できるか試してみた」。[元動画](https://www.youtube.com/watch?v=k0xBCjWPqcU)。公開日2022-04-06。2026-12-15、字幕0〜1026秒・359行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[13秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=13s)から主題（サイト運営者・利用者の立場での対策）。[33秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=33s)から架空のカフェでの偽アクセスポイントの構成。[168秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=168s)からキャプティブポータルの仕組みと、それ自体が正規の応答の差し替えであること。[262秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=262s)から偽の場合はWi-Fi・DHCP・DNS・ポータルすべてが偽物になり、Wi-Fiの暗号化の有無は無関係になること。[360秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=360s)からHTTPSの銀行サイトでは証明書エラーになること。[400秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=400s)からHTTPで開いてもリダイレクトでHTTPSになること。[437秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=437s)から中間者が利用者側だけHTTPのまま中継する方法。[485秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=485s)から本人の口座でHTTPのままログインし、IDとパスワードが中間者から見えるデモ。[615秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=615s)から振込の改ざんとトランザクション認証。[664秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=664s)から証明書警告を無視した場合。[770秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=770s)からHSTSを使うサイトでは307 Internal Redirectで最初からHTTPSになり、警告を越えられないこと。[812秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=812s)からHSTSのmax-ageとincludeSubDomains。[870秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=870s)から初回接続の問題とpreload。[911秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=911s)から利用者側の三つの行動指針。[969秒](https://www.youtube.com/watch?v=k0xBCjWPqcU&t=969s)からまとめ。

## Skillへ整理した内容と補正

動画の主張: HTTPSを正しく使えば中身は盗聴されない（ホスト名が正しく証明書エラーがないこと）。サーバーのHTTP→HTTPSリダイレクトだけでは、中間者が利用者側をHTTPのまま中継できる。HSTSを設定するとブラウザが最初からHTTPSで接続し、証明書エラーを越える操作もできなくなる。初回接続はpreloadで補う。費用がかからないので積極的に使う。利用者はブックマーク等の信頼できるURLから始め、アドレスバーでHTTPSを確認し、証明書エラーが出たらアクセスをやめる。オンラインバンキングでは盗聴・改ざん下でもワンタイムパスワードは中継され得るため、トランザクション認証等が有効。

独自補足: Skillではサイト運営者側の判断（リダイレクトだけで済ませない、HSTSの段階導入、preloadの前提確認）を中心にし、利用者向け指針は成果物の注意事項に回した。中間者の構築方法・ツール設定は再掲しない。

現行資料で確認: [MDN Strict-Transport-Security](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Strict-Transport-Security) で、初回接続の弱点とpreload、preloadには`max-age`1年以上と`includeSubDomains`が必要なこと、証明書エラー時にクリックスルーできないこと、HSTSは無効化も安全な接続でしか反映されないこと（`max-age=0`）、HTTPの応答にはHSTSヘッダーを付けずHTTPSへ恒久リダイレクトすることを確認した。preloadリストは[hstspreload.org](https://hstspreload.org/)で管理され、各ブラウザが使うが仕様の一部ではない（MDNの記載）。

## 限界

2022年の動画。デモは登壇者が自分の口座で自分の管理する偽アクセスポイントを使ったもの。銀行・Amazonの現行の設定は確認していない。各ブラウザの警告画面の文言は版により異なる。
