# Bad Todoでオープンリダイレクトを診断する

徳丸浩「Bad Todoでオープンリダイレクトを脆弱性診断してみよう（ネタバレ注意）」。[元動画](https://www.youtube.com/watch?v=gtt8UtFukYc)。公開日2023-08-11。2026-12-15、字幕0〜1215秒・422行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[21秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=21s)から原理・診断方法・対策を扱うという予告。[68秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=68s)からオープンリダイレクト（任意の外部サイトへ遷移させられる状態）の定義。[79秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=79s)から悪用の型（偽ログイン画面、偽情報、偽ダウンロードへの誘導）。[108秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=108s)からログイン後の遷移先をクエリ文字列で受け取る正常な設計。[174秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=174s)から、正規ドメインのURLを入口にするため見分けにくいという説明。[243秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=243s)から実習環境での診断開始。[382秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=382s)からログイン画面のURLに遷移先パラメータがあることへの着目。[396秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=396s)からログイン処理のPOSTパラメータと、[427秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=427s)から302応答のLocationヘッダとの対応の推測。[463秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=463s)からBurpのRepeaterで同じリクエストを再送。[521秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=521s)からサイト内の別ページへ変えてLocationが追従することを確認し、[557秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=557s)から別ドメインのURLを指定。[589秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=589s)から、別ドメインへのLocationが出た時点で脆弱性ありとして検査を終えるという判断。[602秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=602s)から、POSTだけでは攻撃性が薄く見えるが、[637秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=637s)からログイン画面のGETパラメータからPOSTへ値が引き継がれるため、リンク一つで成立すること。[698秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=698s)から、実習環境の罠区画に正規画面を模したページを置いて影響を再現する実演。[912秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=912s)から問い合わせ機能経由で管理者へ誘導する筋書き。[1088秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=1088s)から、正しい認証情報を入れても「違います」と表示される罠への遷移。[1119秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=1119s)から正規ドメインを経由するので通常のフィッシングより引っかかりやすいという説明。[1141秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=1141s)から診断報告での指摘例（危険度・攻撃難易度・説明・影響・対策）。[1176秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=1176s)から対策（遷移先の固定、または番号などでの指定）。[1196秒](https://www.youtube.com/watch?v=gtt8UtFukYc&t=1196s)からまとめ（外部パラメータでリダイレクトする処理に発生しうる、遷移先をパラメータで直接指定しない）。

## Skillへ整理した内容と補正

動画の主張: 遷移先を受け取るパラメータを探し、値を変えたときにLocationがそのまま変わるか、別ドメインを受け付けるかで判定する。POSTでも、前段のGETから値が引き継がれていれば成立しうる。報告には影響と対策を書き、対策は遷移先を直接パラメータで指定しないこと。

独自補足（open-redirect-reviewへ反映）: 入力点はクエリ文字列だけでなく、hidden、Cookie、セッションに保存した戻り先、Refererを使う戻り処理も含める。出力点はLocationに加えてmeta refresh、JavaScriptでのlocation代入も見る（ウェブ健康診断仕様の判定基準も同じ範囲）。修正では、文字列の前方一致や「http」を含むかの検査は迂回されやすいため、固定の対応表か、パース後の要素（スキーム・ホスト・ポート）での許可リスト、または自サイト内パスであることを検証する。修正後は、自サイト内の正常な戻り先が維持されることと、別ドメイン・スキーム相対・バックスラッシュ・userinfo等の紛らわしい表記が拒否されることを、自分の管理する環境で再検証する。罠ページによる影響の再現は隔離した実習環境に限り、資格情報を集める処理は作らない（動画も収集処理は省略している）。

現行の一次資料で確認・補正した点（2026-12-15確認）:

- [ウェブ健康診断仕様](https://www.ipa.go.jp/security/vuln/websecurity/ug65p900000196e2-att/000017319.pdf)（IPA）: (H)意図しないリダイレクトは危険度「中」、受動的攻撃。Location、meta refresh、JavaScriptのlocation.href/assign/replaceに検査値が出れば判定し、ログイン機能以外も対象。バナー広告専用のリダイレクタは「差し支えない」とする注がある。動画の指摘例の「危険度ミディアム」と整合する。
- [OWASP Unvalidated Redirects and Forwards Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Unvalidated_Redirects_and_Forwards_Cheat_Sheet.html): リダイレクトを避ける、遷移先をユーザー入力で受けない、IDとURLのサーバー側対応表、フレームワークのローカルURL判定、外部先はパースしたスキーム・ホスト・ポートで許可リスト、前方・後方一致の文字列照合は危険、PHPでは`header()`の後に`exit`する、を確認。
- [CWE-601](https://cwe.mitre.org/data/definitions/601.html): URL Redirection to Untrusted Site。許可リスト、ID対応、確認画面（その画面のXSSに注意）などの緩和策。

## 限界

Burpの画面・罠ページの見た目は字幕から読み取った範囲で映像未照合。動画は修正の実装と再検査を扱っておらず、修正手順と迂回表記の観点は一次資料に基づく独自補足である。本作業でBad Todoを起動しての再現はしていない。
