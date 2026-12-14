# 安全でないデシリアライゼーションの基礎

徳丸浩「安全でないデシリアライゼーション入門～基礎編～」。[元動画](https://www.youtube.com/watch?v=fwk-aThG6ik)。公開日2020-04-15。2026-12-15、字幕1〜539秒・124行を全文精読。日本語自動字幕・メタデータを取得。動画本体は未取得、音声付き全編視聴・映像照合は未実施。字幕を逐語転載せず独自に整理した。

[11秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=11s)からOWASP Top 10 2017でA8として追加された話。[29秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=29s)から概要（Cookie等から送ったシリアライズデータで任意のオブジェクトが生成され、破棄時のデストラクタを経て攻撃に至る）。[66秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=66s)からPHPのコンストラクタとデストラクタ。[140秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=140s)から参照がなくなるとデストラクタが動くこと。[147秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=147s)からシリアライズ・デシリアライズの意味。[237秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=237s)からnewしなくてもデシリアライズで生成したオブジェクトのデストラクタが動くこと。[277秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=277s)から問題点（外部のバイト列から任意のクラスのオブジェクトを作れる）。[310秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=310s)から作れるのは既存のクラスに限られ、既存クラスで何ができるかが問題になる点。[339秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=339s)から極端な脆弱例（デストラクタでプロパティをシェルコマンドへ渡す）。[408秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=408s)からプロパティの改変でコマンドが注入される例。[460秒](https://www.youtube.com/watch?v=fwk-aThG6ik&t=460s)からまとめ。

## Skillへ整理した内容と補正

動画の主張: デシリアライズはデータの読み込みでなく、攻撃者が選んだクラス・プロパティでのオブジェクト生成であり、その後の自動呼び出し（デストラクタ等）が既存コードを動かす。攻撃の可否は、アプリと読み込まれたライブラリにあるクラスの振る舞いで決まる。

Skillでは、信頼境界を越える入力にネイティブのシリアライズ形式を使わない設計、既存箇所の洗い出し、代替（JSON等）への移行、移行できない場合の改ざん検知を扱う。極端な例のコマンド注入部分（シェルへ文字列を連結する実装）も別の脆弱性であり、レビュー観点に含める。

一次資料による確認・補正:

- [OWASP Top 10 2021 A08](https://top10.owasp.org/2021/A08_2021-Software_and_Data_Integrity_Failures): 現行では「Software and Data Integrity Failures」に含まれ、CWE-502（信頼できないデータのデシリアライズ）が対応付けられている。
- [OWASP Top 10 2025](https://top10.owasp.org/2025): A08:2025 Software or Data Integrity Failuresが同系統。2025版のCWE対応は一覧ページでは確認できず、A08に含まれるかは推測にとどめる。
- [PHP unserialize](https://www.php.net/manual/en/function.unserialize.php): allowed_classesの値にかかわらず信頼できない入力を渡すなと警告。生成とオートロードでコードが読み込まれ実行され得る。外部とのやり取りにはJSON（json_decode/json_encode）を使い、外部保存データの検証にはhash_hmacを検討するよう示す。

独自補足: デストラクタ以外にも、PHPでは__wakeup・__unserialize・__toString等の自動呼び出しがあり、他言語（Java・.NET・Pythonのpickle・Rubyのmarshal等）にも同じ構造がある。

## 限界

スライドのコードは字幕から概要だけを把握した。デモは再現していない。
