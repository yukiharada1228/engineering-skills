# Nessusのクレデンシャルスキャンでパッチ適用状況を確認する

徳丸浩「Nessus Essentialsのクレデンシャルスキャンによりパッチ適用状況を確認してみよう」。[元動画](https://www.youtube.com/watch?v=VrP9B8tdW0g)。公開日2020-05-23。2026-12-15、字幕1〜436秒・110行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[21秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=21s)から前提と、許可なく公開サーバー・社内サーバーへスキャナを使うことは厳禁という注意。[39秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=39s)からクレデンシャルスキャン（対象にログインして内部からパッチ・設定を診断）の説明。[67秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=67s)から流れ（Credentialed Patch Audit、SSHのパスワード認証）。[118秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=118s)から実演の対象（全パッチ適用済みの徳丸本VM、未適用のVM、パッチが一部未適用のUbuntu 18.04）。[158秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=158s)からSSH認証情報の設定（実演ではroot）。[227秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=227s)から未適用VMの結果（Debianの多数のパッケージ、CVE番号と危険度）。[261秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=261s)から用途（すぐ当てにくい場合の緊急度判断、多数のサーバーでの適用漏れ確認）。[296秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=296s)から全適用済みの対象はinfoだけになること、ポートの開き具合の確認。[321秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=321s)からUbuntuの結果。[365秒](https://www.youtube.com/watch?v=VrP9B8tdW0g&t=365s)からまとめ（パッチのない脆弱性は検出されない、一括確認と危険度判定が利点）。

## Skillへ整理した内容と補正

動画の主張: クレデンシャルスキャンはパッケージのパッチ適用状況を内部から見るため、バナーの版だけの判定より正確にパッチ状況を判断できる。ただしパッチが存在しない脆弱性や設定・アプリ固有の問題は検出されない。

現行資料での確認: Linuxのcredentialed checkはSSH鍵またはユーザー認証とsudo/su等で行う。パッチレベル等の一部は非特権でも可能だが、構成やファイル権限を監査する完全なチェックにはrootが必要とされる。事前に、スキャナからSSHで `id` が実行できることを確認する（[Credentialed Checks on Linux](https://docs.tenable.com/nessus/Content/CredentialedChecksOnLinux.htm)）。必要なコマンドだけをsudoで許すための最小権限SSHスキャン手順もある（[Configure a Least-Privilege SSH Scan](https://docs.tenable.com/nessus/Content/configure-least-privilege-ssh-scan.htm)）。動画の「rootとパスワード」は実習VMの便宜であり、実環境では専用アカウント、鍵認証、最小権限、認証情報の保管・失効を選ぶ。結果では認証とローカルチェックが実際に成功したかを確認し、失敗した対象を「問題なし」にしない。Essentialsの現行条件（5 IP、非商用、コンプライアンスチェックなし等）は SegCYc4_21U のメモを参照。

## 限界

現行Nessusのテンプレート名と、認証成功を示すプラグインの番号は画面で照合していない。Ubuntu・Debianの各CVEの実際の状態は確認していない。
