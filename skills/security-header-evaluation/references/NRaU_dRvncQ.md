# セキュリティ関連のHTTPレスポンスヘッダの効果

徳丸浩「セキュリティのHTTPレスポンスヘッダでどれくらい安全になる?」（徳丸浩のウェブセキュリティ講座、YouTubeライブ）。[元動画](https://www.youtube.com/watch?v=NRaU_dRvncQ)。公開日2024-04-08。2026-12-15、字幕8〜3756秒・1125行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[202秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=202s)から今回の範囲（効果が微妙なヘッダ、CSPは除外）。[253秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=253s)からRefererの説明。[355秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=355s)からURL中の秘密情報がRefererで漏れる問題。[433秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=433s)からURLにセッションIDを載せた学習用アプリでの実演。[692秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=692s)からReferrer-Policyの値と既定値の変化。[978秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=978s)から既定で十分という評価とASVS。[1036秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1036s)からHSTS。[1204秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1204s)から「リダイレクトしているから不要」という誤解。[1235秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1235s)からCookie改ざんとSameSiteの回避。[1340秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1340s)からHSTSの弊害に関する質疑。[1392秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1392s)からX-Content-Type-OptionsとIEのMIMEスニッフィング。[1555秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1555s)から現行ブラウザでの効果（script読み込み時のMIME型の検査）。[1666秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1666s)から誤ったContent-Typeで動かなくなる副作用。[1700秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1700s)からX-Frame-Optionsとクリックジャッキング。[1843秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1843s)からブラウザ既定での防御状況。[1884秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=1884s)からSameSite=Noneの場合。[2103秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=2103s)からサードパーティCookieの制限。[2238秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=2238s)から当面はX-Frame-Options/CSPを設定すべきという結論。[2377秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=2377s)からX-XSS-Protection。[2581秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=2581s)から主要ブラウザでの廃止とCSPへの移行。[2632秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=2632s)からXSSフィルタ自体を悪用する攻撃。[2668秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=2668s)からまとめ。[2745秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=2745s)から診断報告での重大度の付け方。[3254秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=3254s)からCSRF未対策サイトが影響を受ける条件。[3305秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=3305s)からFirefoxのLax既定化の撤回。[3436秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=3436s)から既定Laxの2分間の例外。[3505秒](https://www.youtube.com/watch?v=NRaU_dRvncQ&t=3505s)から質疑（ブラウザの脆弱性、VPN、ファイアウォール）。

## Skillへ整理した内容と補正

動画の主張: Referrer-Policyは既定値が安全側に変わったため、遷移元すら知られたくない場合以外は通常変えなくてよい。そもそもURLに秘密情報を載せない。HSTSはリダイレクトだけでは防げない中間者によるHTTPへの誘導（盗聴・改ざん、Cookie改ざん、SameSiteの回避）を防ぐため設定すべきで、常時HTTPSなら弊害はない。X-Content-Type-Options: nosniffは現行ブラウザも実装し、誤ったContent-Typeのscript読み込み等をエラーにするため設定するとよいが、既存の誤ったContent-Typeが動かなくなるので導入時に試験する。X-Frame-Optionsはブラウザ既定のCookie保護で多くの場合守られるようになったが、SameSite=Noneやサードパーティ Cookie許可の環境が残るため当面は設定する。X-XSS-Protectionは主要ブラウザで廃止され、フィルタ自体が悪用されることもあり、CSPを使う。診断では実際の攻撃可能性で重大度を決めるべきで、ヘッダの有無だけで高い重大度にしない。

当時と現行の差（2026-12-15確認）: 動画の「現在の既定値」は自動字幕で「オリジンフエンクロスオリジン」となっているが、MDNでは既定は`strict-origin-when-cross-origin`（2020年11月の仕様改訂以前は`no-referrer-when-downgrade`）。現行OWASP HTTP Headers Cheat Sheetは同値を推奨しつつ、ブラウザ既定に頼らず明示することを勧めており、動画の「変えなくてよい」とは方針が異なる。HSTSについてOWASPは、誤設定や証明書の問題でmax-ageの間正規利用者が接続できなくなる危険と、preload登録前の要件確認を挙げる。includeSubDomainsはHTTPのみのサブドメインがあれば影響する（独自補足）。X-Frame-OptionsはDENYを推奨し、可能ならCSP frame-ancestorsを使う（対応ブラウザではframe-ancestorsがX-Frame-Optionsを置き換える）。X-XSS-Protectionは設定しないか`0`で無効化し、MDNは非推奨・非標準で、場合によりXSSを生むと警告する。

ChromeのサードパーティCookie: 動画は2024年1月の段階的廃止開始の記事を紹介しているが、Googleは2024年7月に廃止を見直し、2025年4月には単独の選択プロンプトも導入せず現行の設定方式を維持すると発表した。ChromeでサードパーティCookieが既定で遮断される前提でクリックジャッキングやフレーム内CSRFの防御を考えない。

## 確認した一次資料

- [OWASP HTTP Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)（2026-12-15確認）
- [MDN Referrer-Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy)
- [MDN X-XSS-Protection](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/X-XSS-Protection)
- [Privacy Sandbox: Next steps for Privacy Sandbox and tracking protections in Chrome](https://privacysandbox.google.com/blog/privacy-sandbox-next-steps)（2025年4月の方針。検索結果の要旨で確認し、本文全体は未読）

## 限界

X-XSS-Protectionの廃止版数（Chrome 78等）はChromiumの変更履歴では再確認していない。各ブラウザでのクリックジャッキングの成否は動画内の2023〜2024年の実験結果で、現行版では再現していない。実演に使われたのは学習用の脆弱なアプリで、手順は扱わない。CSPの設計は動画の範囲外。
