# CVE-2018-17082の有無からPHPの版と修正状況を推定する

徳丸浩「脆弱性診断: CVE-2018-17082を用いてPHPのバージョンを特定する」。[元動画](https://www.youtube.com/watch?v=-JbTCJIuxxQ)。公開日2020-06-01。2026-12-15、字幕0〜732秒・179行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[40秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=40s)から版を特定する理由。[52秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=52s)からディストリビューション標準パッケージでは見かけの版と脆弱性の有無が対応しない点。[80秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=80s)から診断に使いやすい脆弱性の三条件（設定に依存しない、外部から判別しやすい、対象への悪影響がない・極めて小さい）。[120秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=120s)からCVE-2018-17082の影響範囲（apache2handlerのみ）。[194秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=194s)から三条件での評価。[245秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=245s)から実習VMでの確認。[259秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=259s)からリバースプロキシ経由では発現せずApacheへ直接接続した点。[337秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=337s)から結果の解釈。[353秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=353s)からApache側のCVE-2015-3183対策版でのみ発現するという説明。[380秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=380s)からRHEL/CentOS 6・7では標準パッケージにパッチがない話。[425秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=425s)からDebian/Ubuntuではパッチ提供。[431秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=431s)から診断結果への活用。[474秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=474s)から実習VMの応答からの推論。[575秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=575s)からCentOS 6で全パッチ適用時に逆に発現する例。[638秒](https://www.youtube.com/watch?v=-JbTCJIuxxQ&t=638s)からまとめ。

## Skillへ整理した内容と補正

動画の主張: 脆弱性情報は版に対応するため、外部から観測できる無害な脆弱性の有無は版と修正状況の推定材料になる。ただし発現は接続方式（apache2handler）、前段のプロキシ、Apacheの版、ディストリビューションの修正方針に依存するため、Serverヘッダ等の他の情報と総合して判断する。一つの観測で分かることは限られる。

Skillでは、これを自分が管理する、または許可を得た診断対象の「影響有無と修正状況の判定」へ使う。外部推定は補助であり、管理者側ではパッケージのchangelogやディストリビューションのセキュリティトラッカーで確定する方を優先する。第三者のサーバーを版特定の目的で探る手順にはしない。

一次資料による確認・補正:

- [Debian security tracker CVE-2018-17082](https://security-tracker.debian.org/tracker/CVE-2018-17082): 上流は5.6.38・7.0.32・7.1.22・7.2.10・7.3.0RC1で修正。stretchのphp7.0は7.0.33-0+deb9u1（DSA-4353-1）で修正。動画の実習VMは修正前のstretch標準パッケージという説明と矛盾しない。
- [Red Hat CVE-2018-17082](https://access.redhat.com/security/cve/CVE-2018-17082): RHEL 6は修正予定なし、RHEL 7は「将来の更新で対応し得る」、影響度Moderate。動画の「6・7は標準パッケージにパッチなし」は確認時点の表記と整合する。2026年時点では両者とも通常サポート外のため、運用中なら移行の問題として扱う。
- [PHP Bug #76582](https://bugs.php.net/bug.php?id=76582): apache2handlerで、未消費のリクエスト本文がApacheのエラー応答とともに返る不具合。報告者はApache版の範囲を特定していない。
- [Apache httpd 2.4 脆弱性一覧](https://httpd.apache.org/security/vulnerabilities_24.html): CVE-2015-3183（チャンク形式の解析によるリクエストスマグリング）は2.4.16と2.2.31で修正。動画の「この修正済みApacheでのみPHP側が発現する」という依存関係は、動画が参照した記事を読んでおらず一次資料で未確認として扱う。

独自補足: ディストリビューションのバックポートにより、`php -v`の上流版番号だけでは修正有無を判断できない。管理者はパッケージのリリース番号とセキュリティ勧告番号で判定する。外部観測で「発現しない」ことは、前段のプロキシ・接続方式・別の修正の影響もあり得るため「修正済み」の証明にしない。

## 限界

字幕の版番号は誤認識が多く、一次資料で読み替えた。動画が示したレスポンスやスライドの参考記事は確認していない。実機での再現は未実施。
