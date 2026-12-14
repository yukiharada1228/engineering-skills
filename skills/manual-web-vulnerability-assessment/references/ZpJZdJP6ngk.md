# Bad TodoをWindows 10へ導入する

徳丸浩「脆弱性てんこ盛り～やられアプリBad TodoをWindows10にインストールする」。[元動画](https://www.youtube.com/watch?v=ZpJZdJP6ngk)。公開日2023-02-28。2026-12-15、字幕0〜902秒・290行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[28秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=28s)から導入対象（Docker Desktop、Git for Windows、Bad Todoコンテナ、Burp Suite Community Edition）と想定環境（Windows 10 22H2）。[105秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=105s)からGitの導入。[170秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=170s)から改行コード変換を「そのまま」にする設定。[242秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=242s)からclone。[302秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=302s)からコンテナのビルド・起動。[328秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=328s)から4コンテナの起動確認。[348秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=348s)から、ポートへ直接接続するとプロキシ設定を促す案内が出ること。[379秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=379s)からBurpの導入。[527秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=527s)から付属のユーザー設定の読み込み。[572秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=572s)から上流プロキシの確認（Bad Todo用の2ホスト、他は徳丸本実習環境用で不要なら外す）。[611秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=611s)から組み込みChromiumの起動。[672秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=672s)からHTTP historyで通信がBurpを経由していることの確認。[684秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=684s)から日本語表示のフォント設定。[730秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=730s)からWebメール、[755秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=755s)からAdminer、[786秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=786s)から罠サイト区画、[821秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=821s)からphpinfo。[835秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=835s)から組み込みユーザーでのログインと、[871秒](https://www.youtube.com/watch?v=ZpJZdJP6ngk&t=871s)から通信を改変しながら仕様に沿って診断するという案内。

## Skillへ整理した内容と補正

動画の主張: 実習環境は「アプリ（コンテナ）→上流プロキシ→Burp→診断専用ブラウザ」の経路で使い、通信履歴に記録されること、日本語が読めることを確認してから診断を始める。

独自補足（manual-web-vulnerability-assessmentへ反映）: 診断前の準備完了条件として、(1) 対象ホストの通信がプロキシ履歴に記録される、(2) 対象外ホストへ通信が流れない、(3) 補助ツール（メール受信、DB閲覧）が動く、(4) 初期化手順がある、を確認する。手順のクリック操作はツールの版で変わるため、Skillには固定しない。

現行の一次資料で確認・補正した点（2026-12-15確認）:

- [Bad Todoインストール手順](https://github.com/ockeghem/badtodo/blob/main/docs/install.md): 現行は`docker compose up -d`表記、設定ファイルは`materials/badtodo_user.json`。既定でポートは127.0.0.1にのみ公開され、名前解決はプロキシ側で行うためhostsの変更は不要。ポート等は`.env`で変更できる。
- [Docker Desktopのライセンス](https://docs.docker.com/subscription/desktop-license/): 動画の注意（企業利用は有償の場合あり）は現行も有効。従業員250人未満かつ年間売上1,000万ドル未満の小規模事業、個人、教育、非商用OSSは無償、それ以外の業務利用は有償契約が必要。
- [Burp Suite Connections設定](https://portswigger.net/burp/documentation/desktop/settings/network/connections): 現行のメニューはSettings > Network > Connections > Upstream proxy servers。
- [Windows 10 Home and Proのライフサイクル](https://learn.microsoft.com/en-us/lifecycle/products/windows-10-home-and-pro): 22H2が最終版で、2025-10-14にサポートが終了している。動画の想定OSは当時のものとして扱い、現行の導入先はサポート中のOSを選ぶ。

## 限界

導入画面の操作は字幕から読み取れる範囲で、各ダイアログの映像は確認していない。本作業でBad Todoの導入は実施していない。Burp Suiteのメール登録・ダウンロードの画面は変わっている可能性がある。
