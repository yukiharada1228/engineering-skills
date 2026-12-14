# Nessus Essentialsの導入

徳丸浩「Nessusの無料版(Nessus Essentials)をインストールしてみよう」。[元動画](https://www.youtube.com/watch?v=SegCYc4_21U)。公開日2020-05-20。2026-12-15、字幕0〜497秒・114行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した（字幕では「Nessus」が「ねサス」「目指す」等に誤認識されている）。

[40秒](https://www.youtube.com/watch?v=SegCYc4_21U&t=40s)からNessusの位置付け（プラットフォーム診断ツール）。[50秒](https://www.youtube.com/watch?v=SegCYc4_21U&t=50s)からプラットフォーム診断（サーバー・ネットワーク機器・端末の既知の脆弱性）とWebアプリケーション診断（自作アプリの未知の脆弱性）の違い。[80秒](https://www.youtube.com/watch?v=SegCYc4_21U&t=80s)から既知の脆弱性はCVE番号付きで膨大なためスキャナが必要という説明。[106秒](https://www.youtube.com/watch?v=SegCYc4_21U&t=106s)から当時のEssentialsの条件（旧Homeからの緩和、商用利用可、対象先の制限なし、16 IPまで）。[161秒](https://www.youtube.com/watch?v=SegCYc4_21U&t=161s)から登録とアクティベーションコード、プラグイン準備に約3時間かかること。[194秒](https://www.youtube.com/watch?v=SegCYc4_21U&t=194s)からWindowsでの導入、WinPcap、再起動。[303秒](https://www.youtube.com/watch?v=SegCYc4_21U&t=303s)からWebクライアント（自己署名証明書の警告）での初期設定とプラグインのダウンロード・コンパイル。[376秒](https://www.youtube.com/watch?v=SegCYc4_21U&t=376s)から徳丸本VMへの最初のスキャンと中程度の指摘（Tomcatの既定ファイル、SMTPの平文認証）。[441秒](https://www.youtube.com/watch?v=SegCYc4_21U&t=441s)からまとめ。

## Skillへ整理した内容と補正

動画の主張のうち、プラットフォーム診断とWebアプリ診断の区別、Nessusのアプリ診断機能は限定的でおまけと考える点、既定設定の最初のスキャンでは検出が少ない点をSkillの判断に使う。

**ライセンス条件は動画時点から大きく変わっている。** 2026-12-15にTenableの[Nessus Essentials製品ページ](https://www.tenable.com/products/nessus/nessus-essentials)を確認したところ、Essentialsは最大5 IP、短期評価・PoC・小さな家庭内ネットワーク向け、非商用（趣味・学生等）に限られ、商用導入やコンサルティングには有償のNessus Professionalが必要と記載されている。登録は30日の無料ライセンスとして案内され、プラグイン更新の30日遅延、レポート・データエクスポートなしなどの制限、有償のEssentials Plus（20 IP、認証済みの学生・教員は無料）への案内もある。動画の「商用利用可」「16 IP」「スモールビジネスで自社用に使える場合も」は2020年当時の条件で、現在の判断に使わない。条件は今後も変わり得るため、利用前に公式ページと利用規約を確認する。アクティベーションコードの扱いは[Manage Activation Code](https://docs.tenable.com/nessus/Content/ManageActivationCode.htm)を参照。

独自補足: スキャンは自分の管理下または書面で許可された対象に限る（続編1TDP8Rlsdncで動画も許可なき公開サーバーへの実行を厳禁としている）。

## 限界

インストール画面の現行版との差（WinPcap/Npcap等）は確認していない。ライセンス条項全文は読んでおらず、製品ページの記載にとどまる。
