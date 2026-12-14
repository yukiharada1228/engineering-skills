# 徳丸本VMのM1 Mac対応、第3版の構想、数学の必要性

徳丸浩「10月20日18:00～ライブ」（徳丸浩のウェブセキュリティ講座、YouTubeライブ）。[元動画](https://www.youtube.com/watch?v=9s3k4TK72sY)。公開日2021-10-20。2026-12-15、字幕11〜2709秒・1039行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[63秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=63s)から研修・試験の告知。[217秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=217s)から書籍の実習環境（VirtualBoxのVM）。[283秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=283s)から他者のサイトで試さず自分の環境で実習する理由。[387秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=387s)からゲストVMの構成。[677秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=677s)からVirtualBoxがM1 Macで動かない問題。[700秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=700s)からUTM等のエミュレーションとParallels。[921秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=921s)からDocker for Macでの全部入りコンテナの試作。[1103秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=1103s)から意図的に古い脆弱な版を含める難しさ。[1171秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=1171s)から第3版を仮に出すなら（予定はない）。[1265秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=1265s)からSSRF。[1317秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=1317s)からフレームワーク利用時の脆弱性と特定版前提の陳腐化。[1506秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=1506s)からセキュリティエンジニアに数学は必要か。[1830秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=1830s)から必要条件・十分条件の区別。[1964秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=1964s)から知識の学習と手を動かす練習。[2070秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=2070s)から問題解決能力と難問への挑戦。[2515秒](https://www.youtube.com/watch?v=9s3k4TK72sY&t=2515s)からまとめ。

## Skillへ整理した内容と補正

告知・書籍の実習環境・学習とキャリアの雑談が中心で、G6のXSS・CSRF・ヘッダの判断手順には使わず、Skill化しない。実習環境はG2（徳丸本VM実習）、数学・キャリアはG5の主題に近い。

動画の主張: 脆弱性の実習は他者のサイトではなく手元の隔離環境で行う。入門者でも扱える構成を優先し、M1 Mac向けにはDocker上の全部入りコンテナを試作中。第3版の予定はないが、追加するならSSRFとフレームワーク前提の脆弱性で、特定フレームワーク版を前提にすると陳腐化が早い。数学の知識が生のまま必要な場面は診断では少ないが、必要条件と十分条件の区別や難問を解く訓練による論理的思考力は役立つ。

現行との差: VirtualBoxは7.1.0（2024-09-09）でmacOS/ArmホストでのArm仮想化（Linux・BSDのVM）に対応した。x86用VMイメージがそのままApple Siliconで動くことは確認していない。SSRFはOWASP Top 10 2021でA10として独立した項目になった。

## 確認した一次資料

- [VirtualBox 7.1 Changelog](https://www.virtualbox.org/wiki/Changelog-7.1)
- [OWASP Top 10:2021 A10 SSRF](https://top10.owasp.org/A10_2021-Server-Side_Request_Forgery_%28SSRF%29)

## 限界

試作中だったコンテナ版の配布状況、現在の実習環境の公式手順は確認していない。数学・学習に関する内容は話者の見解で、一般化された調査結果ではない。
