# Webサイトでパスワードを保護する方法

徳丸浩「超入門：ウェブサイトのパスワード保護～ウェブサイトでパスワードを保護する方法～」（3回シリーズの第3回）。[元動画](https://www.youtube.com/watch?v=5jHALFTQ0ow)。公開日2020-06-26。2026-12-15、字幕0〜957秒・326行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[33秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=33s)から暗号化ではなくハッシュを使う理由（鍵管理、管理者にも平文を知られない）。[113秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=113s)からハッシュでも総当たりで平文が判明する理由。[184秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=184s)から平文以外は攻撃者に知られている前提。[216秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=216s)から同じパスワードが同じハッシュになる問題。[286秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=286s)からソルトの役割と要件。[363秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=363s)から登録時の保存とログイン時の照合の流れ。[508秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=508s)からストレッチングの効果と限界。[597秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=597s)からストレッチング回数とサーバー負荷・サービス妨害。[627秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=627s)からペッパーの考え方と期待・懸念。[759秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=759s)から多段のハッシュと暗号化を組み合わせた事例。[827秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=827s)からバイナリの前処理ハッシュをbcryptへ渡す危険（ヌルバイトでの切り詰め）。[882秒](https://www.youtube.com/watch?v=5jHALFTQ0ow&t=882s)からまとめ（ライブラリの素直な利用、ヒントや秘密の質問を平文保存しない）。

## Skillへ整理した内容と補正

動画の主張: 暗号化は鍵を攻撃者から隠す手段がなく、管理者やヘルプデスクも平文を得られるため、パスワードはハッシュで保存する。ハッシュでも候補を総当たりすれば平文が判明するため、利用者ごとに異なるソルト（秘密ではなく、ハッシュと一緒に保存）で同一パスワードの判別と一括解析を防ぎ、ストレッチングで計算を遅くする。ストレッチングは弱いパスワードの救済であり、辞書に載るパスワードは救えない。回数はサーバー負荷・サービス妨害との兼ね合いで決める。ペッパー（サイト共通の秘密）はDBと別経路で守れれば効果があるが、侵入前提では守り切りにくく、独自実装の危険もある。前処理でSHA-512のバイナリをbcryptへ渡すと途中のヌルバイトで入力が縮退しうるため、PHPのpassword_hash等のライブラリ機能を素直に使う。パスワードのヒントや秘密の質問の答えも平文保存しない。

独自補足: 「ソルト＋ストレッチング」を自前で組むのではなく、パスワード専用のアルゴリズム（Argon2id、scrypt、bcrypt、FIPS要件があればPBKDF2）をライブラリ経由で使い、方式とコストをハッシュ文字列に保持し、ログイン成功時に再ハッシュで移行する手順へ整理した。動画の「1万回程度」「1文字長くすると約90回分」は当時の目安として扱い、現行のパラメータは一次資料と自サーバーの計測で決める。

現行資料との差:

- OWASP Password Storage Cheat Sheetは、Argon2id（最小m=19 MiB、t=2、p=1）を第一候補、scrypt（N=2^17、r=8、p=1）、旧システムのbcrypt（work factor 10以上）、FIPS-140が必要な場合のPBKDF2-HMAC-SHA256（600,000回）を挙げる。ハッシュ計算は1秒未満を目安に自サーバーで計測し、コストは段階的に上げる。
- bcryptは入力72バイトまで。前処理ハッシュのヌルバイト問題はOWASPも危険として挙げ、エンコード（base64等）やペッパー付きHMACで回避する方法を示す。動画の警告は現行資料と一致する。
- ペッパーはOWASPでは多層防御の扱いで、DB外（secrets vault・HSM）に置く。漏洩時は利用者の再設定が必要になる。NIST SP 800-63B-4は、ソルト32ビット以上、承認済みの鍵導出関数、方式とコストの保存に加え、検証者だけが知る鍵による鍵付きハッシュまたは暗号化の追加をSHOULDとする（HSM等での保管が望ましい）。動画時点より「やって損はない」から推奨寄りへ変わっている。
- PHPのpassword_hashはPASSWORD_DEFAULTがbcrypt、PHP 8.4で既定costが10から12へ上がった。PHP 8.0以降は明示的なsaltを無視する。結果の保存列は60バイト超（255が目安）にする。
- NIST SP 800-63B-4は未認証者が見られるヒントと、パスワード設定時の秘密の質問の利用を禁止する。動画の「できればヒントは使わない」より強い。

確認した一次資料:

- [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html) 3.1.1、[CSRCの出版情報](https://csrc.nist.gov/pubs/sp/800/63/b/4/final)
- [PHP manual: password_hash](https://www.php.net/manual/en/function.password-hash.php)（既定アルゴリズム、cost、72バイト、salt、列長、変更履歴）

## 限界

字幕のみに基づき、スライドの図・ハッシュ値は確認していない。動画で紹介された他社の多段方式の現在の実装は確認しておらず、その方式が実際に脆弱だったとはしない。各アルゴリズムの実測や移行の再現は行っていない。
