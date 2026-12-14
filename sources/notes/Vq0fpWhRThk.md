# 脆弱な旧版WordPressを隔離した実習環境へ入れる

徳丸浩「脆弱なWordPressを脆弱性実習環境用に徳丸本VMにインストールする」。[元動画](https://www.youtube.com/watch?v=Vq0fpWhRThk)。公開日2020-04-22。2026-12-15、字幕1〜408秒・82行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[1秒](https://www.youtube.com/watch?v=Vq0fpWhRThk&t=1s)から目的（脆弱性実習用に脆弱なWordPressを徳丸本VMへ入れる）。[44秒](https://www.youtube.com/watch?v=Vq0fpWhRThk&t=44s)からApacheのサイト設定（PHP 7.0、.htaccess有効化、mod_rewrite）。[110秒](https://www.youtube.com/watch?v=Vq0fpWhRThk&t=110s)からWordPress 4.7.1の取得と配置、所有者の変更。[172秒](https://www.youtube.com/watch?v=Vq0fpWhRThk&t=172s)から自動更新を止める設定（止めないと更新されて脆弱性が消えるため）。[200秒](https://www.youtube.com/watch?v=Vq0fpWhRThk&t=200s)からphpMyAdminでDBユーザー・DBの作成。[270秒](https://www.youtube.com/watch?v=Vq0fpWhRThk&t=270s)からインストーラーの実行。[318秒](https://www.youtube.com/watch?v=Vq0fpWhRThk&t=318s)から実習用の弱い管理パスワード。[362秒](https://www.youtube.com/watch?v=Vq0fpWhRThk&t=362s)から更新通知が出ても更新しないこと。[389秒](https://www.youtube.com/watch?v=Vq0fpWhRThk&t=389s)から完了。

## Skillへ整理した内容と補正

動画の主張: 既知脆弱性の検証には、該当する旧版を自動更新を止めて固定し、更新しないまま使う。実習用なのでパスワードも弱いものを使う。

Skillでは、これを「既知脆弱性の根本原因を調べるための隔離した再現環境」の準備条件として扱う。自動更新の停止・弱いパスワード・旧版の固定は、外部から到達できない隔離環境でのみ許される設定であり、本番や共有ネットワーク上の環境へ持ち込まないこと、作業後に破棄することを明記する。徳丸本VMの一般的な使い方はG2の担当範囲とし、ここではWordPressの旧版固定に限る。

一次資料による確認:

- [WordPress 自動更新の設定](https://developer.wordpress.org/advanced-administration/upgrade/upgrading/): 既存のインストールは既定でマイナー（保守・セキュリティ）更新を自動で受ける。AUTOMATIC_UPDATER_DISABLEDは全自動更新を止め、強く非推奨とされる。WP_AUTO_UPDATE_COREでコア更新を制御できる。動画が使った定数名は字幕から特定できないが、実習用に止める意図は確認できる。
- [WordPress 4.7.2の追加脆弱性の開示](https://make.wordpress.org/core/2017/02/01/disclosure-of-additional-security-fix-in-wordpress-4-7-2/): 4.7と4.7.1が影響を受け、4.7.2の自動更新で多数のサイトが保護された。旧版を4.7.1に固定する理由（Ys56eHNmXTgの題材）と整合する。

## 限界

設定ファイルの内容、パスワード値、URLは字幕の誤認識が多く再掲しない。インストールの再現は未実施。
