# OWASP CSRF防御チートシートを読む

徳丸浩「OWASP CSRF防御チートシートにツッコミをいれる」（徳丸浩のウェブセキュリティ講座、YouTubeライブ）。[元動画](https://www.youtube.com/watch?v=IL5Im3mzz1o)。公開日2021-11-04。2026-12-15、字幕5〜2716秒・1013行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[127秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=127s)からチートシートの改訂の多さとJPCERT/CC訳（2015年版）。[207秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=207s)からCSRFの前提（更新処理、Cookieによるセッション管理、Bearerトークンは影響外）。[354秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=354s)からセッションに保存するトークンの照合。[459秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=459s)から「フレームワークの保護を使う」という要約。[485秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=485s)からステートフル／ステートレスの区別。[576秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=576s)から「XSSは全てのCSRF緩和策を破る」という記述。[678秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=678s)からSamyワームの説明。[910秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=910s)からXHRとwithCredentials、XSSは同一オリジンからの要求になる点。[1010秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=1010s)から「XSSがあればCSRFでできることは全てできる、対策は別々に行う」。[1113秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=1113s)から二重送信Cookie（double submit）の仕組み。[1380秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=1380s)から中間者によるHTTP経由のCookie注入で突破される問題。[1589秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=1589s)からHSTSでの反論。[1643秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=1643s)からHMACによる改ざん検知案。[1673秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=1673s)からLaravelのXSRF-TOKENは実はセッション保存のトークン。[1798秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=1798s)からステートレスAPIならBearerトークンを使う案。[1907秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=1907s)からSameSite属性とChromeのLax既定。[2041秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=2041s)からGETで更新できてしまう診断事例。[2234秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=2234s)からRefererの確認。[2257秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=2257s)からカスタムヘッダとプリフライト、緩いCORS設定の懸念。[2313秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=2313s)からまとめ。[2669秒](https://www.youtube.com/watch?v=IL5Im3mzz1o&t=2669s)から質疑（POSTをGETに変えて送る確認）。

## Skillへ整理した内容と補正

動画の主張: CSRFはCookie等で自動的に認証情報が送られる更新処理の問題。まずフレームワークのCSRF保護を素直に使い、独自の工夫で弱めない。セッションに保存するトークン（synchronizer token）が最も枯れた方式。素朴なdouble submit cookieは中間者やHTTP側からのCookie注入で突破されうる。ステートレスにしたい理由がAPIなら、Cookieを使わないBearerトークンも選択肢。セッションCookieにはSameSite=Laxを付け、開発者ツールで確認する。どの場合もGETで更新処理が走ってはならず、POSTをGETに変えて送る等で確認する。XSSがあればトークンは読めてしまうが、それはXSSとして対策し、CSRFの文脈で混ぜる必要はない。

当時と現行の差（2026-12-15に現行OWASPチートシートで確認）: 現行版は、フレームワークの保護を優先し、ステートフルならsynchronizer token、ステートレスならセッションに結び付けたHMAC署名付きdouble submit cookieを推奨し、素朴なdouble submitは参照用として非推奨にしている。Fetch Metadataの`Sec-Fetch-Site`を、最新ブラウザを対象とするなら主たるシグナルとして使える方式として扱い、その実装にはOrigin/Refererでのフォールバックを必須としている。Origin/Referer照合、SameSite、`__Host-`接頭辞は多層防御とされ、SameSiteは多くの構成で正規のCSRF対策の代わりにならないとする。`__Host-`接頭辞は動画のCookie注入問題（サブドメインやHTTP経由の上書き）を緩和する手段にあたる。「XSSは全CSRF緩和策を破る」は現行版にも残る。カスタムヘッダはプリフライトに依存し、緩いCORS（全サブドメイン許可等）で弱まると現行版にもある。

ChromeのLax既定は2020年に段階適用され、SameSite未指定のCookieは発行から2分以内ならトップレベルのクロスサイトPOSTでも送られる暫定措置（Lax+POST）がある。Firefoxの既定Lax化の撤回は動画とNRaU_dRvncQで触れられた2024年時点の状況で、現行Firefoxの状態は本作業で再確認していない。

独自補足: Bearerトークンでも、Basic認証、クライアント証明書、IPアドレスによる許可等、ブラウザが自動で付ける認証があればCSRFの対象になる。

## 確認した一次資料

- [OWASP Cross-Site Request Forgery Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html)（2026-12-15確認）
- [MDN Set-Cookie](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Set-Cookie)（SameSite既定とLax+POSTの2分、`__Host-`の条件）
- [Chromium SameSite Updates](https://www.chromium.org/updates/same-site/)（Lax既定の適用時期とLax+POST）

## 限界

動画で表示されたチートシートは2021年11月時点の英語版のGoogle翻訳とJPCERT/CC訳で、両方の全文は確認していない。Laravelの内部実装やフレームワーク各種の現行のCSRF機能は再確認していない。中間者のCookie注入の詳細はG3（Cookie・中間者攻撃）の担当範囲とし、実演の手順は扱わない。
