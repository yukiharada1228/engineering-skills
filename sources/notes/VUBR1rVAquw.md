# CVE-2018-17082とHTTP Request Smugglingの基礎

徳丸浩「CVE-2018-17082に学ぶHTTP Request Smuggling(HRS)入門」。[元動画](https://www.youtube.com/watch?v=VUBR1rVAquw)。公開日2020-06-01。2026-12-15、字幕0〜381秒・92行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[28秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=28s)からCVE-2018-17082はXSSとされるが実際にはXSS攻撃にはならないという話。[63秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=63s)からTransfer-EncodingとContent-Lengthを両方含むリクエストで本文が応答末尾に出るという現象。[98秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=98s)からchunked転送の仕組み（16進の長さ、長さ0の終端）。[160秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=160s)から両ヘッダを同時に送れてしまう点。[175秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=175s)からRFC 2616・7230ではTransfer-Encodingが優先すること。[215秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=215s)から実装がRFC通りとは限らないこと。[220秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=220s)からHRSの定義（矛盾するリクエストに対するソフトウェア間の解釈差の悪用）。[258秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=258s)から矛盾するリクエストの例（Content-Length複数、両ヘッダ併存、本文付きGET）。[284秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=284s)から本CVEではPHPがContent-Lengthを無視せず、本文がApacheとの連携バッファに残ったという原因。[329秒](https://www.youtube.com/watch?v=VUBR1rVAquw&t=329s)からまとめ。

## Skillへ整理した内容と補正

動画の主張: HRSは、リバースプロキシ・WAF・Webサーバー・言語処理系など複数の構成要素が、長さの矛盾したリクエストを異なる境界で解釈することを悪用する。仕様上は両ヘッダ併存時にTransfer-Encodingが優先するが、実装が従うとは限らない。

Skillでは、要求の区切り（framing）の解釈をプロキシとバックエンドで一致させる設計・設定確認と、矛盾したリクエストを拒否・正規化しているかの検証手順にした。攻撃リクエストの組み立ては書かない。

現行仕様による補正:

- 動画が引くRFC 7230は[RFC 9112](https://www.rfc-editor.org/rfc/rfc9112.html)で置き換えられた。6.1でサーバーは両ヘッダを含む要求を拒否するか、Transfer-Encodingだけで処理でき、いずれの場合も応答後に接続を閉じなければならない。6.3でこの状態はスマグリングの兆候としてエラー扱いが望ましく、転送する中継者はContent-Lengthを除去してからTransfer-Encodingで処理しなければならない。値の異なる複数Content-Lengthは400で応答し接続を閉じる。動画の「TEが優先」は現在も正しいが、現行仕様は「拒否または接続を閉じる」まで求めている点を加える。
- [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html) 8.2.2: HTTP/2ではTransfer-Encoding等の接続固有ヘッダを含むメッセージは不正。8.1.1でcontent-lengthとDATAの合計の不一致も不正。HTTP/2で受けてHTTP/1.1へ変換する中継がこれらを検査しないと、変換後に矛盾が生じ得る（独自補足、動画では扱っていない）。
- [PHP Bug #76582](https://bugs.php.net/bug.php?id=76582): 原因はapache2handlerで未消費の入力がエラー応答に混入したこと。動画の説明と整合する。

## 限界

スライドのRFC引用や図は字幕からの推測。現行のプロキシ製品ごとの既定動作は調べていない。実機検証は未実施。
