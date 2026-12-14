# DNSリバインディングの対策箇所と結論

徳丸浩「DNSリバインディングにどう立ち向かうべきか（対策編）」。[元動画](https://www.youtube.com/watch?v=gjWo2OYBYf8)。公開日2022-09-28。2026-12-15、字幕0〜865秒・365行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[26秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=26s)から対策できる4箇所（攻撃対象のサーバー、ブラウザ、プロキシ、DNSリゾルバー）。[72秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=72s)から攻撃対象での対策（Host検査、認証と安全なパスワード）。[153秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=153s)からHostヘッダーは現在スクリプトから変更できないこと。[180秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=180s)からダミーの仮想ホストによる対策。[224秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=224s)からブラウザのDNSピニング。[250秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=250s)から主要ブラウザのピニング時間の実測（Chrome約1分、Firefox 1〜70秒、Safari 15〜30秒）と、CDNの普及で短くなった傾向。[297秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=297s)からピニングを回避する手法が知られていること。[350秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=350s)からnginxのkeepaliveが実験結果に影響した点。[391秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=391s)からChrome 94以降のPrivate Network Accessと、プロキシ経由では効かないこと。[475秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=475s)からSquidでのIPアドレスによるアクセス制御と特定ドメインの例外。[551秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=551s)からSquidのDNS TTL設定と副作用。[609秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=609s)から主要リゾルバーのTTL下限・IPアドレス拒否リスト機能。[681秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=681s)からBINDのドキュメントの「主にアプリケーションで守るべき」という記述。[809秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=809s)から結論（ブラウザ・プロキシ・リゾルバーはどれも完全ではなく、Webサーバー設定でのHost確認が簡単で確実）。[840秒](https://www.youtube.com/watch?v=gjWo2OYBYf8&t=840s)からIPアドレス直撃の総当たりにも効くことと、閉域でも認証を行うこと。

## Skillへ整理した内容と補正

動画の主張: 本質的な対策は攻撃対象側のHost検査と認証。ブラウザのピニング、Chromeのプライベートネットワーク保護、プロキシのIP制御、リゾルバーのフィルタは補助であり、どれも完全ではない。プロキシではTTLの調整より宛先IPのアクセス制御が無難。

独自補足: Skillでは、層ごとの対策を「補助」として記録しつつ、合否判定はサーバー側の未知Host拒否と認証で行う構成にした。ピニング回避の具体的な手順は再掲しない。

現行資料で確認:
- [Chrome: Private Network Access on hold](https://developer.chrome.com/blog/pna-on-hold)（2024-10-09）: PNAのプリフライト強制（Chrome 130予定）は互換性問題で保留。プライベートネットワークへの要求をセキュアコンテキストに限る制限は有効で、deprecation trialがある。動画の「Chrome 94以降」の版番号はこの記事では確認できなかった。
- [Chrome: Local Network Access](https://developer.chrome.com/blog/local-network-access) と[LNAガイド](https://developer.chrome.com/docs/modern-web-guidance/guides/security/local-network-access): PNAに代わり、public→local→loopbackへの要求を利用者の許可プロンプトで制御する。2025-09-29の追記はChrome 142での提供開始としているが、最終的な版は未確認。HTTPのトップレベルでは自動拒否。ガイドはDNSリバインディングやサーバー側のHost検証に言及していない。ブラウザ側の制御は版・設定・利用者の許可に依存するため、サーバー側対策の代わりにしない（独自補足）。
- [BIND 9 Reference](https://bind9.readthedocs.io/en/latest/reference.html): `deny-answer-addresses`等のフィルタの説明に、リバインディングは主にDNSを使うアプリケーションで守るべきで、フィルタは他に手段がない運用環境の支援として提供され一般に推奨しない、という記述が現行版にもある。`min-cache-ttl`は90秒が上限で、動画の説明と一致する。
- [MDN Forbidden request header](https://developer.mozilla.org/en-US/docs/Glossary/Forbidden_request_header): `Host`はスクリプトから設定できない。
- Squidの設定項目の現行の意味、各リゾルバーの対応表、ブラウザのピニング時間は確認していない。動画時点の実測として扱う。

## 限界

2022年の動画。対応表・設定画面は未照合。ブラウザ・プロキシ・リゾルバーでの再現は未実施。
