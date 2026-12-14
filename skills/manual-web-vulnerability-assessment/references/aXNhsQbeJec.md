# Bad TodoでSQLインジェクションの最初の検出パターンを判定する

徳丸浩「Bad Todoで、いちばん簡単なSQLインジェクションを試してみた」。[元動画](https://www.youtube.com/watch?v=aXNhsQbeJec)。公開日2023-03-13。2026-12-15、字幕0〜1110秒・391行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[33秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=33s)から内容の紹介（ネタバレ注意）。[69秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=69s)から前提環境（WSLのUbuntu上のDocker、Git、VS Code、Burp Community）。[199秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=199s)からDockerの起動確認とコンテナのビルド・起動。[332秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=332s)からWSL上の設定ファイルをBurpへ読み込む方法。[417秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=417s)から上流プロキシの確認。[477秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=477s)から診断箇所をログイン画面とし、正常ログインを先に確認。[540秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=540s)からウェブ健康診断仕様の紹介。[583秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=583s)からSQLインジェクションの検出パターン1を試す方針。[617秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=617s)から、検査対象でないパラメータには正常値を入れる理由（入力検証で止まりSQLまで届かない可能性）。[639秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=639s)からDBのエラーが表示された結果。[654秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=654s)から仕様の備考にあるDBMSエラーの4つの判断基準を一つずつ当てはめる。[779秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=779s)から該当数による「SQLインジェクション」と「疑い」の区別、[805秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=805s)から確度を上げるため他の検出パターンも検査するという説明。[837秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=837s)からAdminerでテーブルと列を確認し、[917秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=917s)から権限を表す列が分かる（重大なヒント）という説明。[935秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=935s)からDBコンテナのクエリーログを表示し、[1054秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=1054s)から構文エラーになったSQLを特定。[1094秒](https://www.youtube.com/watch?v=aXNhsQbeJec&t=1094s)から、通常のブラックボックス検査ではSQLは見えず、演習の理解のための補助であるという注意。

## Skillへ整理した内容と補正

動画の主張: 一つのパラメータだけを変え、他は正常値にして、応答をウェブ健康診断仕様の判定基準に一つずつ照らす。基準の大半に該当すれば脆弱性、一部ならば疑いとし、確度は別の検出パターンで上げる。クエリーログやDB閲覧は実習での理解の補助。

独自補足（manual-web-vulnerability-assessmentへ反映）: 判定は「確認済み／疑い／未判定」と根拠（送った値・応答の抜粋・該当した基準）で記録する。エラーが出ないことは脆弱性がない証明にならない（エラー表示を抑止していても脆弱な場合がある）。補助情報で分かったことは「ホワイトボックス情報で確認」と明記する。修正の確認は、プレースホルダによるSQLの組み立てへ変更した後に同じ検査値で再試行し、通常のログイン・検索が動くこと、エラー詳細が利用者へ出ないことを両方確かめる。権限列を書き換える等、成立した後の悪用は確認範囲に含めない。

現行の一次資料で確認・補正した点（2026-12-15確認）:

- [ウェブ健康診断仕様](https://www.ipa.go.jp/security/vuln/websecurity/ug65p900000196e2-att/000017319.pdf)（IPA、別冊）: SQLインジェクションの検出パターンは3つで、パターン3は検索キーが数値の場合のみ。DBMSエラーの判断基準4項目は動画の説明どおり。仕様自身が、判定される挙動は「脆弱性がある可能性が高い」ことで100%の保証ではなく、「異常は検出されなかった」は安全と同義ではないと述べている。動画の「該当数で判断」は仕様の明文ではなく講師の実務上の目安として扱う。旧URLは移動している。
- [OWASP SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html): 修正の第一はパラメータ化。テーブル名・列名・ソート方向はバインドできないため、アプリが持つ固定値への対応付け（許可リスト）で選ぶ。手作業のエスケープは推奨されない。
- [MySQL 8.4 General Query Log](https://dev.mysql.com/doc/refman/8.4/en/query-log.html): MySQLでは構文解析できない文はパスワード書き換えの都合で一般クエリーログに書かれないとある。動画のMariaDB環境では構文エラーの文が表示されており、DB製品・版によってログで見えるものが異なる。ログには入力値（個人情報等）がそのまま残るため、実習外で有効にする場合は保護と停止を計画する。Bad Todoのログの場所は[使い方](https://github.com/ockeghem/badtodo/blob/main/docs/usage.md)に記載。

## 限界

動画は検出パターン1のみを扱い、他のパターン、修正、再検査は実演していない。エラー画面の具体的な表示やクエリーログの内容は字幕から読み取った範囲で、映像で照合していない。本作業でBad Todoを起動して再現はしていない。
