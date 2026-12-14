# XSS対策の検索上位記事を読み比べる

徳丸浩「『クロスサイトスクリプティング対策』でGoogle検索した上位記事にツッコミを入れる」（徳丸浩のウェブセキュリティ講座、YouTubeライブ・Clubhouse同時配信）。[元動画](https://www.youtube.com/watch?v=rEAEUJ1oDjA)。公開日2021-03-02。2026-12-15、字幕0〜3304秒・869行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[244秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=244s)から2012年の同趣旨の記事と今回の趣旨。[317秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=317s)から「安全なウェブサイトの作り方」の最低限の対策（エスケープ、javascriptスキームの禁止、script要素の動的生成の回避）。[432秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=432s)から検索1位の記事。[628秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=628s)からCookie窃取の例とHttpOnly。[674秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=674s)から入力値制限を先頭に置く構成への指摘。[754秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=754s)から「エスケープは攻撃をかわすだけ」という記述への反論。[840秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=840s)から人の見落としとWAFの位置づけ。[1031秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=1031s)から「根本的解決」と「保険的対策」の使い分け。[1155秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=1155s)から古い公的資料が検索上位に残る問題。[1259秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=1259s)から「改ざん」という表現の誤解。[1355秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=1355s)からDOM-based XSS。[1420秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=1420s)からフレームワーク・ライブラリの更新。[1506秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=1506s)から利用者側対策（不審なURL、JavaScript無効化）への疑問。[1621秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=1621s)から不十分な対策を先に書く順序とコピーし合う記事。[1734秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=1734s)から「攻撃の入力自体は防げない」前提。[1929秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=1929s)からフィッシングとの区別。[2066秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=2066s)からセキュリティソフト・IDS・URLフィルタの効果。[2210秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=2210s)から循環論法の対策記述。[2458秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=2458s)からWAFがDOM-basedを防げない点。[2785秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=2785s)からまとめ（検索順位と品質は比例しない）。[2847秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=2847s)からフレームワーク任せの限界と組織の取り決め。[2956秒](https://www.youtube.com/watch?v=rEAEUJ1oDjA&t=2956s)から質疑（診断者のキャリア）。

## Skillへ整理した内容と補正

動画の主張: 出力時のエスケープはどんな文字が来ても成立させる根本的解決であり、「攻撃をかわすだけ」ではない。入力値の検証は文字種を自由にできない項目が多いため保険的対策で、先頭に置くと優先順位を誤らせる。WAFは見落としへの備えとしては妥当だがDOM-basedには効かない。利用者側のウイルス対策ソフト・JavaScript無効化・URLフィルタはXSS対策としてはほぼ期待できない。攻撃文字列の入力自体は避けられず、何が来ても安全に出力する設計にする。「改ざん」「フィッシング」を被害の中心に書くと誤解を招く。HttpOnlyが一般的になりCookie窃取は被害説明として強調しにくい。フレームワークは全部をやってくれないため、対応範囲を組織で決める。検索順位・企業規模は記事の品質を保証しない。

話者の利害関係: 話者は動画内で、取り上げたWAFベンダー2社の取締役であると開示している。WAF関連の評価はこの点を踏まえて読む。

独自補足（現行の一次資料で確認）: エスケープは出力する文脈（HTML本文、引用符付き属性、URL属性、JavaScript、CSS）ごとに方式が違い、HTMLエスケープだけでhref等のURLスキームやscript内の値は守れない。動画も317秒で安全なウェブサイトの作り方のjavascriptスキーム禁止に触れている。現行OWASP XSS Prevention Cheat Sheetは、フレームワークの自動エスケープを使いつつ、`dangerouslySetInnerHTML`・`bypassSecurityTrustAs*`等の抜け道を監査対象にし、利用者がHTMLを書く場合はDOMPurify等のサニタイザを使い、サニタイズ後に加工しないとする。入力検証は保護の代わりにならず、CSPは主防御ではなく多層防御、WAFは脆弱なコードを直せず全XSSを防げない、Cookie属性は被害を限定するが実行自体は防がないとしている。HttpOnlyでもXSSは同一セッション内で操作・情報取得ができるため、HttpOnlyを理由にXSSを軽く扱わない。動画中のエスケープ対象文字（スラッシュの要否等）の評価は再検証していない。

## 確認した一次資料

- [OWASP Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)（2026-12-15確認）
- [MDN X-XSS-Protection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection)（CSPを代替とする記述、2026-12-15確認）

## 限界

取り上げられた個別記事は2021年3月時点の検索結果で、現在の内容・順位は確認していない。記事名・企業名を評価の根拠として転記せず、評価の観点だけを使う。IPA「安全なウェブサイトの作り方」の現行版の該当箇所は本作業で再確認していない。実アプリでのエスケープ・CSPの効果は検証していない。
