# WordPress 4.7.1のREST API脆弱性をデバッガで追う

徳丸浩「WordPressの脆弱性をVisual Studio Codeで解析しよう」。[元動画](https://www.youtube.com/watch?v=Ys56eHNmXTg)。公開日2020-04-27。2026-12-15、字幕1〜615秒・127行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[11秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=11s)から題材CVE-2017-1001000（4.7.1までのREST APIで、世界中で改ざんが多発）。[40秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=40s)からサーバーへのXdebug導入と設定。[132秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=132s)からVS CodeのPHP Debug拡張とSFTP同期でサーバーのコードを手元へ取得。[226秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=226s)から実行構成。[245秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=245s)からREST APIの投稿コントローラーへのブレークポイント。[288秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=288s)からデバッガの基本（停止・再開・ステップ・変数とウォッチ）。[362秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=362s)から検証用フォームの意味（未認証の更新要求）。[402秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=402s)から数値でないIDで検査をすり抜ける点。[426秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=426s)から正常系（数値IDでは権限検査で401）。[507秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=507s)から異常系。[526秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=526s)から権限検査で投稿が取得できずnullになり、各条件を素通りして許可が返る観察。[560秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=560s)から更新処理側では整数へキャストされ実在の投稿が更新される点。[583秒](https://www.youtube.com/watch?v=Ys56eHNmXTg&t=583s)から改ざん結果の確認。

## Skillへ整理した内容と補正

動画の主張: 既知脆弱性の原因は、正常系と異常系の同じ要求をデバッガで並べ、権限検査と更新処理で変数がどう違うかを見ると理解できる。本件では、権限検査は「対象が見つからない」場合を拒否せず、更新処理は別の型変換で実在の対象を指していた。

Skillへは、「認可を判定した対象」と「実際に操作した対象」が同じ値・同じ型変換から来ているかを確認する観点、正常系と異常系の差分トレース、修正版との差分比較を一般化した。具体的な攻撃要求の値は載せない。

一次資料による確認・補正:

- [CVE-2017-1001000の記録](https://cveawg.mitre.org/api/cve/CVE-2017-1001000): 4.7.x の4.7.2未満で、REST APIの投稿エンドポイントが整数のIDを要求せず、数値と非数値を混ぜた値で任意の投稿を変更できた。動画の観察と整合する。
- [4.7.2の追加脆弱性の開示](https://make.wordpress.org/core/2017/02/01/disclosure-of-additional-security-fix-in-wordpress-4-7-2/): 影響は4.7と4.7.1。WAFでの暫定保護と自動更新の配布を待って開示を1週間遅らせた。
- [Xdebug 3 アップグレードガイド](https://xdebug.org/docs/upgrade_guide): 動画（2020年、Debian 9のパッケージ）当時の設定名は現行のXdebug 3では変わっている。remote_enableはxdebug.mode=debugへ、remote_host/remote_portはclient_host/client_portへ、既定ポートは9000から9003へ。動画の設定をそのまま写さず、導入した版の文書に従う。

独自補足: デバッガ（Xdebug）を外部から接続可能な状態で残すことは、それ自体が危険な設定であり、隔離環境に限る。

## 限界

ブレークポイントの行番号・設定内容は字幕からの推測で、映像を確認していない。修正差分そのもの（4.7.1→4.7.2）は読んでいない。再現は未実施。
