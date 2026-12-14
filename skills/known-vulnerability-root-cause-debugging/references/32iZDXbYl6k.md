# 公開停止されたWordPressプラグインの脆弱性を解析する

徳丸浩「WordPressプラグインの脆弱性をVisual Studio Codeで解析しよう」。[元動画](https://www.youtube.com/watch?v=32iZDXbYl6k)。公開日2020-04-28。2026-12-15、字幕0〜708秒・169行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[13秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=13s)から目的（プラグイン脆弱性の解析手法と、公開停止されたプラグインの入手）。[38秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=38s)から題材WP Mobile Detector（2016年5月から攻撃、6月に更新版）。[98秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=98s)からセキュリティ企業のブログで悪用の要求が明示されていた点。[122秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=122s)からプラグインが公開停止され、ダウンロードできない状態。[158秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=158s)からプラグインのSubversionリポジトリには各版のタグが残っていること。[196秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=196s)から隔離VMでのチェックアウトと配置。[291秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=291s)からファイル所有者をWebサーバーのユーザーへ合わせる必要。[362秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=362s)から管理画面で、脆弱なのに更新を求められない（リポジトリから削除されているため）という観察。[418秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=418s)からSFTP同期とブレークポイント設定。[548秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=548s)から画像縮小用スクリプトでのステップ実行。[579秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=579s)から外部URLの内容を取得し、検証なしにWeb公開ディレクトリへ書き込む処理の観察。[598秒](https://www.youtube.com/watch?v=32iZDXbYl6k&t=598s)から作成されたファイルの確認と、それが実行される結果。

## Skillへ整理した内容と補正

動画の主張: 公開停止されたプラグインもリポジトリに旧版が残り、解析できる。脆弱なプラグインが公開停止されると管理画面に更新通知が出ないため、利用者は気付きにくい。原因は、外部から指定されたURLの内容を種類を確かめずに実行可能な場所へ保存していたこと。

Skillへは、(1) 公開停止・更新停止のプラグインは「更新通知がない＝安全」ではないので棚卸しで別に確認する、(2) 外部入力からファイル書き込みまでをデバッガで追い、保存先・拡張子・取得先の検証を確認する、(3) 修正版がある場合は差分で何を検証するようになったかを見る、という観点を一般化した。動画のWebシェルや攻撃URLは再掲しない。

一次資料による確認・補正:

- [CVE-2016-15043の記録](https://cveawg.mitre.org/api/cve/CVE-2016-15043): WP Mobile Detector 3.5以下、resize.phpでファイル種別の検証がなく、未認証で任意ファイルをアップロードでき、リモートコード実行に至り得る。CVE採番は2016年当時ではなく後年である点に注意（動画はCVE番号に触れていない）。
- [WordPress.org プラグインページ](https://wordpress.org/plugins/wp-mobile-detector/): 2016-11-21にクローズされダウンロード不可。理由は「Unknown」。動画の「提供元の会社が倒産したようだ」は一次資料で未確認。
- [プラグインのSVNタグ一覧](https://plugins.svn.wordpress.org/wp-mobile-detector/tags/): 2026-12-15時点でも各版のタグが閲覧できることを確認。

## 限界

解析した行・変数名は字幕からの推測で、プラグインのコードは読んでいない。修正版との差分は確認していない。再現は未実施。
