# 安全でないデシリアライゼーションの応用と対策

徳丸浩「安全でないデシリアライゼーション入門～応用編～」。[元動画](https://www.youtube.com/watch?v=KwaMa5b9_5E)。公開日2020-04-17。2026-12-15、字幕0〜1090秒・259行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[11秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=11s)から基礎編のおさらい。[90秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=90s)からより現実的な例へ。[114秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=114s)から本来のシリアライズ対象とは別の、悪用されるクラスがどこかに定義されている構成。[133秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=133s)からデストラクタが動的関数呼び出しを行うことが問題という説明。[155秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=155s)からVS Codeとデバッガでの確認。[382秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=382s)からより現実にありそうな、引数なしの動的呼び出しの例。[466秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=466s)から引数を指定できない場合でも情報表示はできる点。[654秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=654s)から単独では任意コード実行にならないこと。[670秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=670s)から複数クラスの組み合わせでメソッド呼び出しを連鎖させ任意コマンド実行に至る構造。[946秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=946s)から都合のよいクラスが実在するかという疑問。[967秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=967s)からフレームワーク等では動的呼び出しがよく使われる点。[980秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=980s)からWordPressプラグインで悪用可能なクラスが見つかっている例。[1020秒](https://www.youtube.com/watch?v=KwaMa5b9_5E&t=1020s)から対策（JSON等の安全な形式、セッション変数のように外部から書き換えられない場所、やむを得なければHMAC等の改ざん検知）。

## Skillへ整理した内容と補正

動画の主張: 一つのクラスでは危険に見えなくても、デシリアライズで任意のプロパティを持つ複数のオブジェクトを作れるため、自動呼び出しと動的呼び出しを持つクラスの組み合わせで任意コード実行に至る。アプリ自身のコードが単純でも、フレームワーク・プラグインのクラスが材料になる。最善の対策はシリアライズ形式をやめJSON等にすること。

Skillへは対策の優先順位（形式の置換＞外部から書き換えられない保存場所＞改ざん検知）と、「危険なクラスがないから安全」という判断を採らない理由を整理した。具体的なクラス構成・連鎖（ガジェットチェーン）は記載しない。

一次資料による確認・補正:

- [PHP unserialize](https://www.php.net/manual/en/function.unserialize.php): allowed_classesの値にかかわらず信頼できない入力を渡すなと警告。JSONの使用と、外部保存データにはhash_hmacによる検証を勧める。動画の対策と一致する。allowed_classesでクラスを絞ることは補助であり安全の根拠にしない。
- [OWASP Top 10 2021 A08](https://top10.owasp.org/2021/A08_2021-Software_and_Data_Integrity_Failures): CWE-502を含む。

独自補足: HMACを使う場合も、鍵の秘匿・ローテーション、比較の定数時間化（hash_equals）、署名対象に用途・期限を含めることが必要で、鍵が漏れれば攻撃が成立する。署名を検証してからデシリアライズする順序を守る。JSONへ置換しても、デコード後に型・範囲を検証しない限り別の注入は残る。

## 限界

デモのコードとクラス構成は字幕からの概要で、映像を確認していない。言及されたプラグインのクラスや現行の修正状況は調べていない。再現は未実施。
