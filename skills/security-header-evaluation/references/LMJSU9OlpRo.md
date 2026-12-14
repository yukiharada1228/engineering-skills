# ウェブセキュリティ基礎試験の予行問題

徳丸浩「ウェブセキュリティ基礎試験予行問題集」。[元動画](https://www.youtube.com/watch?v=LMJSU9OlpRo)。公開日2020-07-16。2026-12-15、字幕0〜526秒・123行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[31秒](https://www.youtube.com/watch?v=LMJSU9OlpRo&t=31s)から問題1（CookieのHttpOnly属性の効果）。[70秒](https://www.youtube.com/watch?v=LMJSU9OlpRo&t=70s)から解説（JavaScriptから参照できなくなる、SameSiteやDomain属性との違い）。[112秒](https://www.youtube.com/watch?v=LMJSU9OlpRo&t=112s)から問題2（ディレクトリトラバーサルの正しい対策）。[171秒](https://www.youtube.com/watch?v=LMJSU9OlpRo&t=171s)から解説（ファイル名からディレクトリ部分を取り除く、権限設定やディレクトリ一覧の禁止は根本対策ではない）。[267秒](https://www.youtube.com/watch?v=LMJSU9OlpRo&t=267s)から問題3（X-Frame-Optionsと関連の深い脆弱性）。[296秒](https://www.youtube.com/watch?v=LMJSU9OlpRo&t=296s)からクリックジャッキングの原理と対策（DENY・SAMEORIGIN、サーバー設定での一括出力）。[445秒](https://www.youtube.com/watch?v=LMJSU9OlpRo&t=445s)から試験の出題方針（特定言語に依存しない、JavaScriptは出題、診断入門の章は対象外）。

## Skillへ整理した内容と補正

試験対策の例題であり、本グループの主題（パスワード保護・カード情報）と異なるためSkill化しない。内容はCookie属性・パストラバーサル・クリックジャッキング対策の基礎で、Cookie・ヘッダーの主題は他グループ（Cookie・CORS等、セキュリティヘッダ等のライブ）が扱う。

当時の説明と現行の差として、解説の「SameSite属性は書籍の版に間に合わなかった」は2018年頃の書籍事情であり、現在の主要ブラウザはSameSite属性を実装している。クリックジャッキング対策は現行ではCSPのframe-ancestorsディレクティブも使われ、X-Frame-Optionsと併用される。これらの現行仕様は本作業では一次資料を読んで確認しておらず、該当グループのSkillで確認する前提とする。試験の出題範囲は2020年時点の説明である。

## 限界

字幕のみに基づき、スライドの選択肢とコード例は字幕の読み上げから復元した。選択肢の正誤を現行の試験の正答として扱わない。
