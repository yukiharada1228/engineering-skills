# 徳丸本実習環境Docker版の導入

徳丸浩「徳丸本実習環境Docker版をWindows10/11に30分で導入する」。[元動画](https://www.youtube.com/watch?v=07k-7Q2xGzY)。公開日2023-02-04。2026-12-15、字幕1〜1497秒・413行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[12秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=12s)から導入するもの（Docker Desktop、実習環境コンテナ、Firefox、Java、ZAP）。[46秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=46s)からWSL2の有効化（BIOSの仮想化設定が前提）。[214秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=214s)からDocker Desktopの導入。[417秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=417s)からhello-worldでの動作確認と不要なコンテナ・イメージの削除。[503秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=503s)からサポートサイトで書籍記載の認証情報を入れて実習環境を取得。[612秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=612s)から `docker compose up -d` で5つのコンテナを起動し、ホスト側にはlocalhostのプロキシ用ポートが一つだけ公開されること。[728秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=728s)からFirefoxの導入。[802秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=802s)からJavaとZAPの導入（当時最新2.12はJava11以上を要求するため2.11を選択）。[1050秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=1050s)からZAPの設定（上流プロキシにコンテナのプロキシを指定、ローカルプロキシのポート衝突時の変更）。[1166秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=1166s)からManual ExploreでHUDを無効にしてブラウザを起動。[1228秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=1228s)からFirefoxのTotal Cookie Protectionを実習サイトで無効にする設定。[1304秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=1304s)から付属ツール（メール確認、DB管理、phpinfo）。[1405秒](https://www.youtube.com/watch?v=07k-7Q2xGzY&t=1405s)から最初の実習でリクエスト・レスポンスを並べて見る方法。

## Skillへ整理した内容と補正

導入手順の実演が中心で、判断の分岐が少ないためSkill化しない。関連Skillへの追記候補として、意図的に脆弱な実習環境は外部へポートを公開せず、診断プロキシ経由のlocalhostだけで使うこと、実習用の架空ドメイン（example.jp等）をコンテナ内プロキシで解決させる構成、上流プロキシとローカルプロキシのポートの区別を残す。

現行資料での補正:
- ZAP: 2026-12-15時点の最新版は2.17.1で、Windows・Linux版はJava 17以上が必要、Java同梱はmacOS版のみ（[ZAP Download](https://www.zaproxy.org/download/)）。動画の「一般配布のJavaは8なので2.11を使う」は2023年時点の回避策であり、現在は対応するJava 17以上を入れて現行版を使う。古いZAPを固定しない。
- Docker Desktop: 個人・教育・非商用OSS・従業員250人未満かつ年間売上1,000万ドル未満の企業は無償、それ以外の業務利用は有償サブスクリプション（[Docker Desktop license](https://docs.docker.com/subscription/desktop-license/)）。動画の注意（企業利用は有償の場合あり）を現行条件で確認した。
- Firefoxの追跡防止設定やサポートサイトの手順は変わり得るため、サポートサイト（https://wasbook.org/）の最新の案内を優先する。

## 限界

サポートサイトの配布物、compose定義、コンテナの内部構成は読んでいない。Windows 11・macOSでの手順や、現行ZAPで同じ設定画面になるかは確認していない。
