# DNSリバインディング入門

徳丸浩「DNSリバインディング(DNS Rebinding)入門」。[元動画](https://www.youtube.com/watch?v=s4EZgsfftL8)。公開日2022-05-09。2026-12-15、字幕0〜800秒・290行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[27秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=27s)から定義（時間差で異なるIPアドレスを返し、到達できないサーバーをブラウザ経由で攻撃する、TTLを0〜5秒程度にする）。[62秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=62s)から通常のDNS問い合わせとキャッシュ。[158秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=158s)からリバインディング時の問い合わせ。[226秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=226s)からイントラネット内サーバーの情報を罠サイトのスクリプトが読み、持ち出す流れ。[341秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=341s)から徳丸本の実習用VMにある、アクセス制御のないファイルを読むデモ。[466秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=466s)から対策の前提（Hostヘッダーは罠サイトのホスト名で、対象のCookieは送られずセッションは奪われない）。[502秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=502s)からHostヘッダーの検査。[522秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=522s)から認証、ルーター・IoT機器の初期パスワード変更。[554秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=554s)からnginxで全ホストを受け付ける設定と、ダミーのdefault_serverを置く対策。[653秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=653s)からXSS・CSRFとの比較（それらでも内部へ攻撃できるがURL等の詳細が必要）。[723秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=723s)からリバインディングはIPアドレスが分かれば画面遷移を探れること。[754秒](https://www.youtube.com/watch?v=s4EZgsfftL8&t=754s)からまとめ（公開サイトでは価値が低く、閉域のルーター・ファイアウォール・IoT機器・イントラネットのサーバーが狙われる、SSRFとの組合せ）。

## Skillへ整理した内容と補正

動画の主張: DNSリバインディングでは要求のHostが罠サイトのホスト名になり、正規ホスト名のCookieは付かない。対策は、サーバーで正規のHostだけを受け付けること（Webサーバーの仮想ホスト設定だけでもよい）か、認証を設けること。ネットワークで到達できないことを認証の代わりにしない。

独自補足: Skillでは自分の管理するローカル・内部サービスの棚卸し、Host許可リスト、認証、未知Hostで保護対象が返らないことの検証へ整理した。デモの攻撃スクリプトは再掲しない。徳丸本VMは自分のローカル隔離環境で使う前提とする。

現行資料で確認: [MDN Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden_request_header) で`Host`はスクリプトから設定できないことを確認し、Host検査の前提を補強した。[nginx: How nginx processes a request](https://nginx.org/en/docs/http/request_processing.html) で、Hostがどのserver_nameにも一致しない・ない要求はそのポートのdefault serverへ送られること、`default_server`の指定、`return 444`の例を確認した。ポートごとに既定サーバーがあるため、HTTPSのポートや別の待受アドレスにも同じ扱いが必要（独自補足）。

## 限界

2022年の動画。nginx設定の画面とデモは未照合。SSRFとの組合せの詳細は扱っていない。
