# CVE-2018-17082とHTTPキャッシュ汚染

徳丸浩「CVE-2018-17082に学ぶHTTPキャッシュ汚染攻撃」。[元動画](https://www.youtube.com/watch?v=jhyB5bcrdyo)。公開日2020-06-07。2026-12-15、字幕0〜688秒・170行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[17秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=17s)からおさらいと前提環境（徳丸本VM上のWordPress、ZAP）。[77秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=77s)から被害者のブラウザが壊れたリクエストを送れないためXSSとしては成立しない理由。[106秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=106s)からキャッシュポイズニングの一般形（攻撃者の要求で汚れた応答が保存され、一般利用者へ配信される）。[152秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=152s)からHTTPレスポンス分割という古典例。[169秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=169s)から実習VMでは前段のnginxが矛盾した要求を通さず成立しないという観察。[227秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=227s)からApache自身のmod_cacheで汚染できる構成。[280秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=280s)から実習環境の作成（Apacheへ直接接続）。[360秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=360s)からmod_cache_diskの有効化。[427秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=427s)から管理画面をキャッシュ対象外にしつつ、アプリのCache-Controlを無視する設定（ネットでよく見るがセキュリティ上危険と注意）。[472秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=472s)から未ログイン時に60秒キャッシュさせるテーマ側コード。[510秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=510s)から攻撃者役の操作。[565秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=565s)から別ブラウザの被害者役で汚染された応答を受ける確認。[607秒](https://www.youtube.com/watch?v=jhyB5bcrdyo&t=607s)からまとめ（対策は個別脆弱性の解消、キャッシュ汚染単独の対策は難しい、nginxキャッシュも別の脆弱性で汚染され得る）。

## Skillへ整理した内容と補正

動画の主張: 単体ではXSSにならない応答への混入も、共有キャッシュがその応答を保存すると他の利用者へ配信される。前段のnginxが矛盾した要求を除去したのは実習VMでの実験結果であり、Apache自身のキャッシュやアプリのキャッシュ指示を無視する設定で成立した。根本対策は元の脆弱性の解消。

Skillでは、根本修正に加えて独自補足として、共有キャッシュが「何をキー」に「どの応答を」保存するかの設計確認、アプリのCache-Controlを上書きする設定の点検、汚染の影響範囲（TTL・パージ手順）を扱う。動画の「キャッシュ汚染単独の対策は難しい」は、脆弱性そのものを消すことを優先するという意味で受け取り、キャッシュ側の多層防御を否定する主張とはしない。

一次資料による確認:

- [Apache mod_cache](https://httpd.apache.org/docs/2.4/mod/mod_cache.html): CacheIgnoreCacheControlは要求のno-cacheを無視して古い内容を返し得る、CacheStoreNoStore・CacheStorePrivateはアプリが保存を拒んだ応答も保存する（機密情報の保存警告あり）、既定のCacheQuickHandler onはアクセス制御の段階を迂回する、と警告がある。字幕の設定名は聞き取れないため、動画が使った具体的なディレクティブは特定していない。
- [RFC 9111](https://www.rfc-editor.org/rfc/rfc9111.html) 2章: キャッシュキーは少なくともメソッドと対象URI。4.1章: Varyで指定した要求ヘッダが一致しない保存応答は再検証なしに使えない。キーに含まれない要求の違い（ヘッダ・本文）で応答が変わる場合、その差は全利用者へ共有され得る。
- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html) 15.1: 経験則で保存してよい状態コードは200・404等に限られ、400は含まれない。ただし明示的な鮮度指定があれば保存され得るため、アプリ側が一律に長いmax-ageを付ける設計は点検対象になる（独自補足）。

## 限界

実習で使った設定ファイルとテーマのコードは字幕から概要しか分からない。nginxの挙動は動画のVMでの観察であり、現行版での確認はしていない。再現は未実施。
