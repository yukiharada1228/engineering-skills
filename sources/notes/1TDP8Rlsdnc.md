# 徳丸本VMのNessusによるプラットフォーム診断と結果の読み方

徳丸浩「初めてのNessus: 徳丸本VMをNessusでプラットフォーム診断してみよう」。[元動画](https://www.youtube.com/watch?v=1TDP8Rlsdnc)。公開日2020-05-21。2026-12-15、字幕0〜985秒・234行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[21秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=21s)から前提環境と、許可なく公開サーバーへスキャナを使うことは厳禁という注意。[41秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=41s)から流れ（ポリシー設定、スキャン設定、実行。数十分〜数時間）。[95秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=95s)から前回のホスト発見・基本スキャンの結果。[139秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=139s)からAdvanced Scanのポリシー（精度の上書きで「誤検知の可能性も表示」、Webアプリ診断、クロールの開始点にリンクされていない `/wp/` を追加、認証情報は今回未設定）。[233秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=233s)からスキャンの作成と起動。[303秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=303s)から診断中の注意（対象がダウンすることがあるので監視する）。[379秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=379s)から結果のグループ表示。[408秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=408s)からPHPのサポート切れ判定（Debian標準パッケージの版はまだサポート中でも一律に判定される）。[475秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=475s)から意図的に古いWordPressの検出とCVE。[530秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=530s)から版の検出だけで判定するため、個別パッチや緩和策があれば実際には問題ない可能性。[573秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=573s)からScript Source Integrityの指摘がJSONPで適用不能な誤検知であること。[654秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=654s)からオープンリレー（内部からの判定、意図した設定かは確認が必要）。[716秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=716s)から自己署名のSSL関連。[730秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=730s)からディレクトリリスティングと、一覧中に個人情報風のファイルがあれば重大になること（ツールでは区別しにくい）。[805秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=805s)からクリックジャッキング（潜在的な指摘。社内利用なら対策ヘッダを出して済ませる判断もある）。[853秒](https://www.youtube.com/watch?v=1TDP8Rlsdnc&t=853s)からまとめ（読み取りには総合的な力が必要、版のみの判定の誤検知にはクレデンシャルスキャンが有効）。

## Skillへ整理した内容と補正

動画の主張: ツールの結果を鵜呑みにしない。版のバナーだけの判定は、ディストリビューションのバックポートや個別パッチ・緩和策で誤検知になる。オープンリレーやディレクトリリスティングは設定の意図や中身次第で重大度が変わる。潜在的な指摘は、悪用可能性を詳細に判断するか、安価な対策なら直してしまうかを立場で選ぶ。

現行資料での確認: Debianは安定版で上流の新版へ上げずに修正をバックポートし、安全かはchangelogやDSA記載の版と比較して判断する（[Debian Security FAQ](https://www.debian.org/security/faq)）。したがって上流の版番号と上流のCVE一覧の照合だけでは判断できない。Nessus Essentialsの現行条件は SegCYc4_21U のメモを参照（5 IP、非商用等）。

独自補足: 指摘ごとに「検出の根拠（バナー・応答・ローカルのパッケージ情報）」「確認方法」「判定（真・偽・未判定・受容）」を分けて記録する。WordPress等の意図的に古い実習環境はローカル隔離環境でのみ動かす。スキャンでの未到達経路（リンクされていないパス等）は問題なしに含めない。

## 限界

設定画面の名称は字幕と当時の版に依存し、現行Nessusの設定名を画面で照合していない。個々のプラグインIDや最新の判定ロジックは確認していない。
