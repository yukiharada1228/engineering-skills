# CORSの原理と設計上の前提

徳丸浩「CORSの原理を知って正しく使おう」。[元動画](https://www.youtube.com/watch?v=ryztmcFf01Y)。公開日2020-09-28。2026-12-15、字幕0〜885秒・221行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[19秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=19s)から同一オリジンポリシーがない架空の世界での情報漏洩。[83秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=83s)からオリジン（scheme・host・port）と同一オリジンポリシーの定義。[173秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=173s)から柔軟性の不足とJSONP等の回避策。[210秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=210s)からCORSの設計目標（後方互換性、従来安全なサイトを危険にしない）。[261秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=261s)からヘッダーによる許可の仕組み。[302秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=302s)から許可がない場合・ある場合の挙動。[374秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=374s)から無条件送信とCSRFのリスク。[405秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=405s)から「PUTはフォームから来ないのでCSRF対策不要」という前提の例。[494秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=494s)からプリフライトの考え方。[547秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=547s)から単純リクエストの条件。[600秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=600s)から不許可・許可時のプリフライトの流れ。[778秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=778s)からCORS導入による残る小さいリスク。[813秒](https://www.youtube.com/watch?v=ryztmcFf01Y&t=813s)からまとめ。

## Skillへ整理した内容と補正

動画の主張: CORSは、従来フォーム等で送れたクロスオリジン要求と同程度なら無条件に送信し（単純リクエスト）、それを超える要求は事前に送信先へ許可を問う（プリフライト）。単純リクエストは送信自体は行われ、レスポンスをJavaScriptへ渡すかだけをヘッダーで決めるため、CSRF対策は従来通りアプリ側に必要。プリフライトにはCookieが付かない。ファイルアップロードのCSRFや、XHRで取得したHTMLをそのまま表示するサイト等で少しリスクが増える。

この内容は既存Skill `cors-diagnosis` と判断・利用場面が重なるため、新規Skillにはせず、同Skillへの追記提案の根拠とする（CORSは認証・CSRF対策の代替にならない、単純リクエストは送信される、など）。

現行資料で確認: [MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS) では、単純リクエストの条件に、単一範囲の`Range`ヘッダー、`XMLHttpRequest.upload`のリスナーがないこと、`ReadableStream`を使わないことも含まれ、動画のスライドの条件より細かい。プリフライトに資格情報を含めない点は一致する。CORSレスポンスで設定・送信されるCookieはサードパーティCookieの制限やSameSiteの影響も受ける。内部ネットワークのAPIを外部ページから呼ぶ例については、Chromeでは[Private Network Accessのプリフライト強制が保留](https://developer.chrome.com/blog/pna-on-hold)され、[Local Network Accessの許可プロンプト](https://developer.chrome.com/blog/local-network-access)へ移行している（DNSリバインディングの出典メモgjWo2OYBYf8を参照）。

## 限界

2020年時点の説明で、XHR中心の例である。動画が参照する書籍の該当項は未確認。ブラウザでの再現は未実施。
