# iモードの簡単ログインとキャリア依存の認証

徳丸浩「セキュリティの制約でiモードが発展できなかった理由（わけ）」（YouTubeライブ）。[元動画](https://www.youtube.com/watch?v=747evh4mlRI)。公開日2021-12-16。2026-12-15、字幕4〜3626秒・1351行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

冒頭の[4秒](https://www.youtube.com/watch?v=747evh4mlRI&t=4s)〜605秒は開演前の雑談と告知で、当時話題のLog4jの脆弱性と所属会社のWAF製品の紹介を含む。[614秒](https://www.youtube.com/watch?v=747evh4mlRI&t=614s)から本編。[698秒](https://www.youtube.com/watch?v=747evh4mlRI&t=698s)から大きな事件が少なかった理由（パスワードレス、PCからの接続拒否、国外から使えない）。[786秒](https://www.youtube.com/watch?v=747evh4mlRI&t=786s)から公式メニューとキャリア決済。[873秒](https://www.youtube.com/watch?v=747evh4mlRI&t=873s)から勝手サイト。[943秒](https://www.youtube.com/watch?v=747evh4mlRI&t=943s)からキャリアゲートウェイの構成。[1000秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1000s)からURLのuidパラメータを変換する公式サイトの方式。[1065秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1065s)から簡単ログインとiモードID。[1117秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1117s)からゲートウェイIPの公開とファイアウォール前提の認証。[1227秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1227s)から実際になりすましできた事例の報告。[1265秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1265s)からiモードブラウザ2.0のJavaScript導入。[1317秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1317s)から販売停止と強制アップデートによる無効化。[1411秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1411s)から非公表の原因に関する推測（スクリプトから識別子ヘッダを設定できた可能性）。[1524秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1524s)からDNSリバインディングによる突破の公表とガイドライン。[1753秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1753s)からHostヘッダ検査とバーチャルホストによる対策。[1807秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1807s)からHostを書き換えられる端末の存在。[1843秒](https://www.youtube.com/watch?v=747evh4mlRI&t=1843s)からHTTPSではゲートウェイの検査を通らない問題。[2044秒](https://www.youtube.com/watch?v=747evh4mlRI&t=2044s)から携帯をモデムにするなどネットワーク経由の迂回。[2163秒](https://www.youtube.com/watch?v=747evh4mlRI&t=2163s)から全サイトへ同じ固有IDを送ることのプライバシー問題。[2249秒](https://www.youtube.com/watch?v=747evh4mlRI&t=2249s)からまとめ。[2722秒](https://www.youtube.com/watch?v=747evh4mlRI&t=2722s)から質疑（他キャリアの場合、キャリア別のネットワーク分離）。[2945秒](https://www.youtube.com/watch?v=747evh4mlRI&t=2945s)から実機レンタルとマニュアルで当たりをつけた調査方法。[3118秒](https://www.youtube.com/watch?v=747evh4mlRI&t=3118s)から公表・連絡の判断。[3313秒](https://www.youtube.com/watch?v=747evh4mlRI&t=3313s)から独自仕様でなければ発展したかという質問と、[3443秒](https://www.youtube.com/watch?v=747evh4mlRI&t=3443s)からブラウザを更新できない構造とゲートウェイへのこだわり。

## Skillへ整理した内容と補正

動画の主張は、iモードの簡単ログインが「キャリアのゲートウェイが付与する端末固有IDを、ゲートウェイのIPからだけ受け付ける」というネットワーク前提の素朴な認証で、JavaScript、HTTPS、Hostヘッダ、別経路の接続など前提の外側が増えるたびに破られ得たこと、そして閉じた仕様と更新しにくいブラウザが発展を止めたことである。事件が少なかったのは原理的に安全だったからではなく、攻撃経路の制約と攻撃動機の小ささによるという評価も述べている。

これをSkill「ambient-identity-auth-review」へ、現在のシステムで同じ構造（リバースプロキシや認証プロキシが付与するヘッダ、送信元IPの許可リスト、端末・回線由来の識別子）を認証の根拠にする設計の点検として整理した。iモード固有の仕様の再現や、DNSリバインディング等の攻撃手順はSkillに含めない。キャリア別の挙動、端末の機種名、DNSリバインディングの詳細な手順は動画の説明であり、現行で確認していない。

独自補足として、識別子を認証の根拠にする場合は「誰がその値を付与し、途中で誰が書き換え・追加できるか」「その値が届く経路が本当に一つか」「平文・暗号化・別ネットワークなど経路が増えた時に前提が崩れないか」を分けて確認する。同じ固有IDを全サイトへ送る設計は、認証の弱さとは別にサイト間の名寄せという利用者のプライバシー問題を生む。

現行仕様の補正:
- ドコモのiモードとFOMAは2026-03-31に終了した。動画の仕組みは過去の事例として扱う。[ドコモ「FOMA」および「iモード」サービス終了のご案内](https://www.docomo.ne.jp/info/3g_closed/)。
- 動画も1959秒付近で触れる通り、現行のブラウザではHostはスクリプトから設定できない禁止ヘッダである。[Fetch Standard](https://fetch.spec.whatwg.org/)のforbidden request-header nameにHost、Cookie、Origin等が含まれることを確認した。ただし禁止ヘッダはブラウザ上のスクリプトの制約であり、ブラウザ以外のクライアントは任意のヘッダを送れる。サーバー側の受け入れ条件を禁止ヘッダの存在で代用しない。
- 3118秒以降の公表・連絡の判断（各サイトで対策するしかないものは公表、有効な対策がないものは事業者へ連絡）は登壇者の当時の判断として記録し、Skillの手順にはしない。発見した脆弱性の扱いは、現行の届出制度や契約・法令を確認して決める。

## 限界

字幕は自動生成で、機種名・ヘッダ名・URLに誤認識がある（例: 「xd cmv ド」等はiモードIDのヘッダ名の誤認識とみられるが、スライドで正確な名称を確認していない）。スライド・デモ画面は未確認。iモードIDの仕様や各キャリアのゲートウェイの挙動、販売停止の原因は一次資料で確認しておらず、原因は動画自身も推測と述べている。
