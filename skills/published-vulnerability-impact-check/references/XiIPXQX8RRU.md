# PHP-CGIのCVE-2012-1823の影響条件と検証

徳丸浩「もっとも悪用されたPHPの脆弱性CVE-2012-1823を検証する」。[元動画](https://www.youtube.com/watch?v=XiIPXQX8RRU)。公開日2020-05-03。2026-12-15、字幕1〜544秒・127行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[18秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=18s)から徳丸本VMでは脆弱なPHPが入っているが本CVEは無効化されている話。[60秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=60s)からPHPをCGIとして動かす場合の問題であり、レンタルサーバーに多い構成という説明。[88秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=88s)から`=`を含まないクエリ文字列がCGIのコマンド引数になる仕様。[120秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=120s)から実習VMで無効化を外す手順（ラッパースクリプトをCGI版バイナリへの直接リンクへ置換）。[201秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=201s)からプロセス一覧を表示するスクリプトでクエリと引数の対応を観察。[312秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=312s)から起動オプションで設定を変えられることが攻撃に使われる原理。[368秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=368s)からソース表示の再現。[390秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=390s)からソース表示だけでなくリモートコード実行が容易だった点。[480秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=480s)からOWASP ZAPの再送信での再現。[521秒](https://www.youtube.com/watch?v=XiIPXQX8RRU&t=521s)からまとめ。

## Skillへ整理した内容と補正

動画の主張: 本CVEはPHPをCGIとして動かす構成に限られ、`=`を含まないクエリ文字列がphp-cgiのコマンドライン引数として渡ることで、PHPのオプション（ソース表示・設定変更）を外部から指定できた。php.iniで危険な設定を無効にしていても、起動オプションで上書きされるため設定に頼れなかった。実習VMでは無害化のラッパーが入っており、検証時に外していた。

Skillでは、攻撃文字列の作り方ではなく、影響条件（SAPI・版・ラッパーの有無）を自分の構成で確定し、修正版の適用と緩和を確認する手順として使う。動画内の具体的な攻撃リクエストは再掲しない。

一次資料による補正:

- [CVE-2012-1823の記録](https://cveawg.mitre.org/api/cve/CVE-2012-1823): PHP 5.3.12未満と5.4.x の5.4.2未満、php-cgiとして構成した場合。動画字幕の版表記は誤認識を含むため、この記録を基準にする。
- [PHP 2012年ニュースアーカイブ](https://www.php.net/archive/2012.php): 5.3.12/5.4.2は修正が不完全で、5.3.13/5.4.3（CVE-2012-2311）で修正を完了。mod_phpとphp-fpmは影響を受けないと明記。修正前の暫定策として、`=`を含まずハイフンを含むクエリを拒否するmod_rewrite規則も示された（正当なクエリも拒否し得る注意付き）。したがって「5.3.12/5.4.2へ更新すれば十分」とは書かない。
- [GHSA-3qgc-jrrr-25jv（CVE-2024-4577）](https://github.com/php/php-src/security/advisories/GHSA-3qgc-jrrr-25jv): Windows版PHPのCGIで、Best-Fit変換を行うコードページ（932・936・950等）では本CVEの修正を回避できた。8.1.29・8.2.20・8.3.8で修正。動画公開後の事象であり、「2012年の古い問題」とせず、CGI構成が残っていないかの棚卸しに含める。

独自補足: 影響判定は「PHPの版」だけでなく、実行方式（CGI／mod_php／FPM）、CGIラッパーの有無と引数の渡し方、OS・コードページで分岐する。ディストリビューションのパッケージは版番号と修正状況が一致しない場合がある（-JbTCJIuxxQの出典メモ参照）。

## 限界

字幕は誤認識が多く、デモ画面のコマンドや設定値は確認していない。実際の再現・修正確認は未実施。脆弱な処理系は自分が管理する隔離環境だけで扱う前提で整理した。
