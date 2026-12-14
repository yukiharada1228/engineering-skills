# 業界未経験者のセキュリティエンジニア就職（主に脆弱性診断員）

徳丸浩「業界未経験者のセキュリティエンジニア就職に関する独り言（主に脆弱性診断員、Q&Aタイムあり）」（ライブ配信、Clubhouse同時配信）。[元動画](https://www.youtube.com/watch?v=aa9RILidGes)。公開日2021-03-13（説明文の配信予定は2月）。2026-12-15、字幕2〜3018秒・766行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[50秒](https://www.youtube.com/watch?v=aa9RILidGes&t=50s)から趣旨（イメージだけでなく仕事の中身と就職の実態を話す）。[143秒](https://www.youtube.com/watch?v=aa9RILidGes&t=143s)からセキュリティ人材の職種の幅と、目指す職種を具体化すること。[231秒](https://www.youtube.com/watch?v=aa9RILidGes&t=231s)からWebアプリケーション診断（未知の脆弱性）とプラットフォーム診断（既知の脆弱性）の区別。[340秒](https://www.youtube.com/watch?v=aa9RILidGes&t=340s)からペネトレーションテストとの違い（目標設定、網羅性）。[378秒](https://www.youtube.com/watch?v=aa9RILidGes&t=378s)からリモート診断（ブラックボックス）。[425秒](https://www.youtube.com/watch?v=aa9RILidGes&t=425s)から診断の流れとクローリング（画面一覧の作成）の重要性。[639秒](https://www.youtube.com/watch?v=aa9RILidGes&t=639s)からプロキシツールでの画面一覧作成の実演。[906秒](https://www.youtube.com/watch?v=aa9RILidGes&t=906s)からクローリング漏れ（機能や条件付きパラメータの見落とし）が診断漏れになること。[987秒](https://www.youtube.com/watch?v=aa9RILidGes&t=987s)から公開の診断ガイドと検査文字列、判定は目視が基本であること。[1038秒](https://www.youtube.com/watch?v=aa9RILidGes&t=1038s)から報告書（危険度・攻撃難易度・利用者関与）と文書作成、機能把握の負荷。[1208秒](https://www.youtube.com/watch?v=aa9RILidGes&t=1208s)から診断の面白さは内部構造の仮説と検証であること。[1308秒](https://www.youtube.com/watch?v=aa9RILidGes&t=1308s)からDBエラーの判別（SQL構文エラーと一意制約違反の取り違え）とSQL・英語の必要性。[1458秒](https://www.youtube.com/watch?v=aa9RILidGes&t=1458s)から未経験者の求人の実態と長期的なキャリア。[1648秒](https://www.youtube.com/watch?v=aa9RILidGes&t=1648s)から自社の採用方法（筆記、診断体験での仮説検証、事故シナリオの面接）。[1921秒](https://www.youtube.com/watch?v=aa9RILidGes&t=1921s)から未経験で入社した社員の例。[2117秒](https://www.youtube.com/watch?v=aa9RILidGes&t=2117s)から学習の前提知識（HTML、サーバーサイド、JavaScript、HTTP）。[2191秒](https://www.youtube.com/watch?v=aa9RILidGes&t=2191s)からオープンソースソフトウェアの脆弱性を自分の環境で探し届け出た経験と、公開サイトを無断で検査しないこと。[2418秒](https://www.youtube.com/watch?v=aa9RILidGes&t=2418s)からQ&A（ツールの業界標準、年齢、報告書レビュー、資格、市場、育成、残業）。

## Skillへ整理した内容と補正

キャリア相談・採用の実態・Q&Aが中心で、個人の就職判断はSkillの判断手順にならないためSkill化しない。ただし診断業務の部分には実務へ転用できる観点がある。

- クローリング（画面一覧）は診断の網羅性を決める。機能を丸ごと、または特定条件でのみ現れるパラメータを落とすと診断漏れになる。
- 判定は自動の照合だけでなく、応答を見て内部構造の仮説を立て、検証で確かめる。
- DBエラーが出ただけでSQLインジェクションとしない。SQL構文の問題を示すエラーか、一意制約違反のような正常な業務エラーかを区別する。
- 報告では明確な脆弱性と、攻撃条件が厳しい・影響が限定的な指摘の扱いを分けて記述し、レビューする。
- 脆弱性の探索は自分が管理する環境へ導入したソフトウェアで行い、公開サイトを無断で検査しない。

これらは既存のlocal-app-security-testing（自分が管理するアプリのDAST・SAST、範囲と認証状態、検出結果の切り分け）への追記候補として報告する。動画で触れたツールの機能差、求人・給与・残業等の市場の話、試験・資格の評価は2021年時点の個人の見解・観察であり、本作業で確認していない。届出制度やCVEの採番方法の現行手順も確認していない。

## 限界

字幕のみに基づき、画面共有したツール・書籍・報告書の画面は確認していない。Clubhouseの音声トラブル区間を含む。採用基準や業界の状況を一般化しない。診断ツールで扱った検査文字列は記録していない。
