# CORSのプリフライトと資格情報付きレスポンス

徳丸浩「今日こそ理解するCORS」。[元動画](https://www.youtube.com/watch?v=yBcnonX8Eak)。公開日2021-11-18。2026-12-15、字幕0〜1068秒・408行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[28秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=28s)からCORS以前は同一オリジンのみ通信できたこと。[112秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=112s)から別オリジンAPIへCookie付きで送り、結果を受け取りたいという目的。[164秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=164s)から単に制約を緩めるとCSRFと情報漏洩が起きること。[222秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=222s)からオリジンを基準にAPIサーバーが信頼を判断する保護戦略。[296秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=296s)からプリフライトの全体像。[411秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=411s)からOPTIONS、Origin、Access-Control-Request-Method/Headersの意味。[471秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=471s)からプリフライト応答の各ヘッダー。[530秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=530s)から本番要求とレスポンス受取りの許可。[573秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=573s)からAccess-Control-Allow-Originの書き方（1つのオリジンか`*`）。[616秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=616s)からCookie付き要求とAllow-Credentials。[676秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=676s)から「プリフライトは本当に必要か」。[734秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=734s)からDELETEはフォームで送れないためCSRF対策を省いていた可能性。[811秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=811s)から単純リクエストの考え方。[957秒](https://www.youtube.com/watch?v=yBcnonX8Eak&t=957s)からまとめと、プリフライトの有無に関わらずCSRF対策を行う推奨。

## Skillへ整理した内容と補正

動画の主張: CORSの防御はプリフライト（送る前の確認）とレスポンス受取りの許可の二つ。Allow-Originは1オリジンか`*`で、カンマ区切りの複数指定は誤り。`*`は公開情報向け。Cookie付き要求ではクライアント側の資格情報指定、明示したオリジン、`Access-Control-Allow-Credentials: true`の三つが必要。プリフライトの要否は判断を誤りやすいので、CSRF対策は常に行う。

既存Skill `cors-diagnosis` と重なるため新規Skillにせず追記提案の根拠とする。特に「プリフライトが出ない要求（単純リクエスト）は副作用が先に起こり得るので、CORSの失敗を修正する際もCSRF対策を外さない」「Allow-Originに複数オリジンを並べない」は同Skillの手順を補強する。

現行資料で確認: [MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) で、Allow-Originは1オリジンか`*`、動的に返すなら`Vary: Origin`、資格情報付きではAllow-Origin・Allow-Headers・Allow-Methods・Expose-Headersに`*`を使えないこと、fetchでは`credentials: "include"`で指定することを確認した。サードパーティCookieの制限やSameSiteにより、サーバーが資格情報を許可してもCookieが送られない場合がある点は動画にない現行の補足。

## 限界

2021年の動画で、XHRの`withCredentials`を中心に説明している。ブラウザでの再現は未実施。
