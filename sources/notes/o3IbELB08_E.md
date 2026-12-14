# DNSリバインディングの脅威と事例

徳丸浩「DNSリバインディングにどう立ち向かうべきか（脅威編）」。[元動画](https://www.youtube.com/watch?v=o3IbELB08_E)。公開日2022-09-28。2026-12-15、字幕0〜943秒・398行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[28秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=28s)から定義（DNSを悪用するがDNS自体への攻撃ではない）。[61秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=61s)から通常のDNS問い合わせ。[158秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=158s)からリバインディングの原理。[218秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=218s)から歴史（2006年の名称、1996年のJavaアプレット）。[248秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=248s)から古典的な標的（ルーター、ファイアウォール、イントラネット、フィーチャーフォンの簡単ログイン）。[270秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=270s)から再注目の理由（IoT・家庭用機器、開発者のPC上の開発ツール、SSRFとの併用）。[305秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=305s)から登壇者がtwtr.jpの簡単ログインの脆弱性を届け出て当日修正された事例。[403秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=403s)からRails 6のホスト名確認機能（ローカルのRailsへのリモートコード実行の可能性）。[465秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=465s)からGoogle Nest Wifiのマニュアルにある保護機能。[527秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=527s)からAmazon EC2上でSSRFとの併用を検証したブログ記事。[552秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=552s)からイントラネット内WordPressへのデモの筋書き。[621秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=621s)からブラウザのDNSピニングで即座には切り替わらないこと。[686秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=686s)から弱いパスワードの推測でログインし、管理機能を経て内部のデータが持ち出されるデモ。[919秒](https://www.youtube.com/watch?v=o3IbELB08_E&t=919s)からまとめ。

## Skillへ整理した内容と補正

動画の主張: DNSリバインディングは古い攻撃だが、IoT機器、開発者のローカル開発ツール、SSRFとの組合せで再び注目されている。ファイアウォールは内向きの接続を防いでも内から外は通常通すため、内部サービスに侵入されると外部と通信される。認証があっても推測可能なパスワードなら破られる（デモのWordPress）。

独自補足: Skillでは、対象の棚卸しに「開発者PCのlocalhostで動くサーバー」「家庭・社内のIoT機器」を含め、認証は強いパスワードやレート制限とセットで評価する判断に整理した。デモの侵入手順（辞書攻撃、テーマのアップロード、リバースシェル、データ持ち出し）は再掲しない。

現行資料で確認: [Rails Guides: Configuring Rails Applications](https://guides.rubyonrails.org/configuring.html) で、`config.hosts`とHostAuthorizationミドルウェアがDNSリバインディング等のHostヘッダー攻撃を防ぐこと、development環境では既定で有効だが全IPアドレスとlocalhostを許可すること、それ以外の環境では既定で空のため検査されず、許可ホストを追加して有効化することを確認した。動画の「開発環境で既定で有効」は現行も同様だが、本番は明示が必要と補う。Google Nest Wifiの現行機能とEC2の記事は未確認。

## 限界

2022年の動画。事例・時系列は登壇者の説明に基づき、IPAの記録等は照合していない。デモ画面は未照合。
