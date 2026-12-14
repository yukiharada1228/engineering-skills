# 会員登録の同時実行によるID重複

徳丸浩「会員登録が混雑するとIDが重複してしまうサイトを作ってみた」。[元動画](https://www.youtube.com/watch?v=VfGrpX3V6j8)。公開日2020-05-22。2026-12-15、字幕0〜402秒・100行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[0秒](https://www.youtube.com/watch?v=VfGrpX3V6j8&t=0s)から主張（ユーザーIDに一意制約を付ける）。[30秒](https://www.youtube.com/watch?v=VfGrpX3V6j8&t=30s)から当時報道された助成金申請システムの事例。[91秒](https://www.youtube.com/watch?v=VfGrpX3V6j8&t=91s)から他人の情報が見える事故の典型原因（排他制御・一意制約の不備、キャッシュ制御の不備）。[121秒](https://www.youtube.com/watch?v=VfGrpX3V6j8&t=121s)から一意制約のないサイトでのID重複。[157秒](https://www.youtube.com/watch?v=VfGrpX3V6j8&t=157s)からMAX(id)+1で採番する再現スクリプトと一意制約のないテーブル。[178秒](https://www.youtube.com/watch?v=VfGrpX3V6j8&t=178s)から徳丸本VM上でab（同時実行の負荷テストツール）による50件の同時登録デモ。[219秒](https://www.youtube.com/watch?v=VfGrpX3V6j8&t=219s)から登録件数と最大IDの食い違いと重複の確認。[262秒](https://www.youtube.com/watch?v=VfGrpX3V6j8&t=262s)から二つの要求が同じ最大値を読む時系列の図解。[338秒](https://www.youtube.com/watch?v=VfGrpX3V6j8&t=338s)からまとめ（一意制約なしの排他制御だけでは難しい）。

## Skillへ整理した内容と補正

動画の主張: 最大値を読んでから+1して挿入する処理は、読み取りと挿入の間に別要求が入ると同じIDを生む。一意制約がなければDBは重複を受け入れる。まだ存在しない行をロックで守るのは難しく、テーブルロックやデッドロックの原因にもなり得るため、さしあたり一意制約を付けるべきとする。報道の実際の原因は推測であると動画自身が断っている。この出典メモも実事故の原因を特定したとは扱わない。

独自補足: 採番はDBのシーケンス・自動採番やUUID等に任せ、利用者が選ぶログインIDのような業務上一意の値には一意制約（一意index）を付け、違反を利用者向けの結果（既に使われています等）へ変換する。事前のSELECTによる重複確認は案内用に残してよいが、整合性の保証にはしない。

「存在しない行へのロックは難しい」は一般論として扱う。MySQL InnoDBではREPEATABLE READ時に、検索・index走査でgap lock/next-key lockが値の隙間への挿入を阻止する仕組みがあるが、indexや分離レベルで挙動が変わり、READ COMMITTEDでは検索時のgap lockが無効になる（[MySQL 8.4 InnoDB Locking](https://dev.mysql.com/doc/refman/8.4/en/innodb-locking.html)）。これに頼る設計より一意制約と原子的な挿入を優先する。PostgreSQLの `INSERT ... ON CONFLICT` は一意制約を裁定に使い、高い同時実行下でも挿入か更新のどちらかを原子的に成立させる（[PostgreSQL INSERT](https://www.postgresql.org/docs/current/sql-insert.html)）。

再現は自分の管理するローカル隔離環境（徳丸本VM等）に限り、公開サービスへ同時要求を送らない。

## 限界

動画の再現スクリプト本体（概要欄のGitHub）は読んでいない。ab実行の正確なオプション、徳丸本VMのPHP・MySQLの版、分離レベルは字幕から確定できない。DB製品ごとの挙動は独自に再現していない。
