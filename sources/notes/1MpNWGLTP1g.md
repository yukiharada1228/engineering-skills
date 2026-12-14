# メールアドレス変更の認可制御不備

徳丸浩「徳丸本VMに1行追加するだけでメールアドレス改ざんの実習環境を作ろう」。[元動画](https://www.youtube.com/watch?v=1MpNWGLTP1g)。公開日2020-06-04。2026-12-15、字幕0〜632秒・162行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[0秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=0s)から主題（認可制御不備によるメールアドレスの不正変更）。[32秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=32s)から着想元の事業者の発表（その事件の原因の推測ではないと概要欄で断っている）。[67秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=67s)から徳丸本VM付属のBad Todoのメール変更処理を1行変えて実習環境を作る概要。[117秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=117s)から一般利用者でのアカウント作成。[214秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=214s)から診断用プロキシで要求中の内部IDを書き換える実演。[250秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=250s)から管理者のメールアドレスが変わったことの確認。[270秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=270s)からパスワードリセット経由で管理者権限に至る流れ。[365秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=365s)から原因（POSTのIDがsessionのIDを上書きしてUPDATEの条件になる）。[419秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=419s)から「改ざん」という呼び方の由来（2002年のIPA資料のhiddenパラメータ改ざん）。[470秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=470s)から典型的な認可制御不備（URLのIDを変えて他人の情報を見る）の更新版であること。[512秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=512s)から対策。[558秒](https://www.youtube.com/watch?v=1MpNWGLTP1g&t=558s)からまとめと旧アドレスへの通知。

## Skillへ整理した内容と補正

動画の主張: 本人のユーザーIDはsessionにあるので要求で送らず、sessionの値を使う。仕様上操作対象のIDを指定する必要があるなら、ログイン中の利用者がその対象を操作する権限を、処理の直前（少なくともその要求の中）で確認する。メールアドレスを変えられるとパスワードリセットで乗っ取りまで進み得る。旧アドレスへの変更通知は改変を防げないが、本人が早く気付く緩和策になる。パラメータの書換えを「改ざん」と呼ぶのは大げさという見解も述べている（用語の評価で、手順ではない）。

独自補足・現行資料: OWASP Authentication Cheat Sheetの「Changing A User's Registered Email Address」は、認証状態の確認、MFAまたは現在のパスワードによる本人確認、旧アドレスへの通知（MFAなしでは旧アドレスでの確認も）、新アドレスでの確認、期限付きnonceを推奨する（[OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)、2026-12-15確認）。新アドレスの到達確認が済むまで復旧用アドレスとして使わない設計にすると、動画の連鎖の後半を断てる。実演のパスワードリマインダが平文パスワードを送る点は実習環境の別の脆弱性であり、動画も「イケてない」と述べている。

Bad Todo・徳丸本VMは脆弱性を意図的に含む実習用アプリであり、ローカル隔離環境でのみ使う。この出典メモは攻撃の再現手順を配布しない。

## 限界

変更したPHPファイルの全文、実習シナリオ（概要欄のGitHub）は読んでいない。着想元の事件の原因は不明で、動画も推測しないとしている。Bad Todo全体の診断はこのメモの範囲外。
