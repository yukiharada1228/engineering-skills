# 確認記録

確認日: 2026-11-25 JST

2026-11-25追記: ユーザーが字幕中心の確認を了承。以下の全編視聴未実施という事実は維持するが、全編視聴を完了の必須条件とはしない。AIcia追加分は[別記録](AICIA_PLAYLISTS.md)を参照。

## 到達状態

動画本体12本をダウンロード。メタデータの総尺は39,498秒（10時間58分18秒）。日本語自動字幕を取得し、内容を読み進めて出典メモと10個のSkillへ整理した。各動画の代表映像を16枚ずつ、合計192枚のコンタクトシートで確認した。抽出画像全体の全件確認・音声付き全編視聴は完了していない。

これは全編視聴の完了報告ではない。字幕だけでは用語・否定・画面の実演・字幕のない部分を確認しきれない。字幕・画像による整理の限界と実務検証の不足があるため全SkillをDRAFTとする。

## 取得と映像確認

| ID | 実際のタイトル | 秒 | 本体の音声・映像 | 代表画像 | 状態 |
|---|---|---:|---|---:|---|
| [izV1h6o3hgQ](https://www.youtube.com/watch?v=izV1h6o3hgQ) | TypeScriptによるGraphQLバックエンド開発 ─ TypeScriptの型システムとデータフローに着目した宣言的プログラミング | 4890 | 両方あり | 16 / 81 | DRAFT |
| [qBf910_YiqA](https://www.youtube.com/watch?v=qBf910_YiqA) | TypeScript 関数型バックエンド開発のリアル - 伊藤 直也 / TSKaigi2024 Track1 | 2019 | 両方あり | 16 / 34 | DRAFT |
| [w0oLNoGsGLc](https://www.youtube.com/watch?v=w0oLNoGsGLc) | 関数型プログラミングと型システムのメンタルモデル / 株式会社一休 伊藤 直也氏 | 2513 | 両方あり | 16 / 42 | DRAFT |
| [-yPPfe13bb0](https://www.youtube.com/watch?v=-yPPfe13bb0) | [GS-1-2] 『質とスピード』特別編 〜 現代のソフトウェア開発にキャッチアップしていくヒント〜） / AWS Dev Day 2023 Tokyo #AWSDevDay | 3968 | 両方あり | 16 / 66 | DRAFT |
| [WQRU_BJaVoU](https://www.youtube.com/watch?v=WQRU_BJaVoU) | 【アーカイブ動画】t-wadaさんが後世に残したい、実録レガシーコード改善 | 3727 | 両方あり | 16 / 62 | DRAFT |
| [BvzjpAe3d4g](https://www.youtube.com/watch?v=BvzjpAe3d4g) | 実践クリーンアーキテクチャ 音ズレ修正Ver.【プログラミング】 | 6724 | 両方あり | 16 / 112 | DRAFT |
| [jC9lE4YqgyY](https://www.youtube.com/watch?v=jC9lE4YqgyY) | イベントストーミング入門【ノーカット版】 | 4865 | 両方あり | 16 / 81 | DRAFT |
| [XZ1uOKIYCD0](https://www.youtube.com/watch?v=XZ1uOKIYCD0) | [E-3] 実践！モノリスからマイクロサービス！Event Stormingによるドメイン駆動設計から実装まで / AWS Dev Day 2023 Tokyo #AWSDevDay | 2653 | 両方あり | 16 / 44 | DRAFT |
| [hT7Se0oFEkU](https://www.youtube.com/watch?v=hT7Se0oFEkU) | SQS + Lambda という非同期処理黄金パターン再入門  / AWS Dev Day 2022 Japan #AWSDevDay | 2390 | 両方あり | 16 / 40 | DRAFT |
| [oFnIravtgKE](https://www.youtube.com/watch?v=oFnIravtgKE) | データ指向アプリケーションデザインを読んで設計力が激変した話 | 1856 | 両方あり | 16 / 31 | DRAFT |
| [9gF_4C-EYYk](https://www.youtube.com/watch?v=9gF_4C-EYYk) | 【メガベン流】DBパフォーマンスチューニング入門 | 2520 | 両方あり | 16 / 42 | DRAFT |
| [5OjVLSFcaWQ](https://www.youtube.com/watch?v=5OjVLSFcaWQ) | CORSの雰囲気理解から卒業する【SOPやプリフライトリクエストまで徹底解説】 | 1373 | 両方あり | 16 / 23 | DRAFT |

## 再現可能な取得記録

各 `local/raw/<id>/acquisition.json` に、ffprobeによる実ファイルの尺とSHA-256を保存。元動画、字幕、transcript.txt、framesはGitに含めない。解像度は最大480pとして取得したため、細かなコード文字が読めない場合は元動画や原資料で再確認が必要。字幕のない部分を推測して埋めていない。

コンタクトシートの位置ラベルは1分刻みの抽出番号に基づく概算。厳密な引用や字幕同期の証明には使わない。出典メモの時刻も話題へ戻るための導線であり、逐語引用位置ではない。

## 誤認識や一般化を避けた点

- 伊藤直也の3本は、元指定のDDDだけでなく関数型設計・型システム・GraphQLを扱う。
- 和田卓人「質とスピード」はTDD入門の代わりにしない。テストの回数や投資回収期間は個別環境の保証にしない。
- 成瀬允宣の実演の色・地球マーク・Presenter省略・Message Busは採用事例として扱う。クリーンアーキテクチャをiOS専用のパターンと定義しない。
- DB性能の主な解説者はゲストのひろ。Seq Scanや低カーディナリティのIndexを一律に否定しない。
- 関数注入でI/Oの型を隠しても実行時の副作用は消えない。ResultだけではDBのrollbackを保証しない。
- SQS + Lambdaの受付能力と最終処理能力を分ける。2022年のTPS・料金を現行値として使わない。
- CORSを認証やCSRF対策の代わりにしない。画像表示とCanvas読取りを分ける。

## 実装時の補足資料

2026-11-24に次の一次・公式実装資料を参照した。講演の内容を補うもので、講演内の発言として帰属させない。

- [AWS LambdaとSQS](https://docs.aws.amazon.com/lambda/latest/dg/with-sqs.html): イベントソースマッピングと部分バッチ失敗。
- [PostgreSQL EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html): 計画の読み方、推定と実測。
- [MySQL 8.4 EXPLAIN](https://dev.mysql.com/doc/refman/8.4/en/explain.html): 実行計画の確認。
- [MDN CORS](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS): Origin・プリフライト・資格情報を伴う要求。

## 残っている作業

1. 必要な箇所で音声・映像を追加確認し、範囲・方法を記録する。全編連続視聴は任意の追加確認とする。
2. 特に成瀬允宣の2本の自動字幕の誤認識、実演の操作、字幕がない区間を照合する。
3. 各出典メモの重要な時刻をピンポイントで再確認する。
4. 代表的な実案件でSkillの判断と成果物を評価し、正式化の可否を決める。

自動のファイル検査やCIの成功は、この残作業を完了した証拠にならない。

## 2026-11-27の新規指定4本

以下は動画本体と日本語自動字幕を取得し、字幕全文を精読済み。音声付き全編視聴・紹介ツールの実行は未実施。再生リストの重複登録はせず、AIciaの精読33/161本という状態は維持する。

| 出典 | 確認記録 | Skill |
|---|---|---|
| 和田卓人 SQLアンチパターン第2版 | [記録](../sources/notes/mj62B0FlqKI.md) | [sql-antipattern-review](../skills/sql-antipattern-review/SKILL.md) |
| Kyohei セキュリティテスト | [記録](../sources/notes/6l7aZ07WptE.md) | [local-app-security-testing](../skills/local-app-security-testing/SKILL.md) |
| mizchi LAPRAS公開調査 | [記録](../sources/notes/j0MtGpJX81E.md) | [frontend-performance-investigation](../skills/frontend-performance-investigation/SKILL.md) |
| 数理の弾丸 コーディングAIを信頼するための模索 | [記録](../sources/notes/_H4lRPPdiMQ.md) | [ai-code-verification-loop](../skills/ai-code-verification-loop/SKILL.md) |

既存分はGitHubリポジトリ内に残す。ユーザーが削除したローカル導入先への再インストールは行わない。

## 2026-11-29の新規4本

4本の動画本体と字幕を取得し、字幕全文を精読。音声付き全編視聴や紹介コードの実行は未実施。AIciaの精読33/161本は変えていない。

| 出典 | 記録 | Skill |
|---|---|---|
| マルチブランドのシステム統合 | [確認記録](../sources/notes/JN4kGYbQMJ8.md) | [multibrand-system-integration](../skills/multibrand-system-integration/SKILL.md) |
| React Server Components概要 | [確認記録](../sources/notes/_B5TAFsOl5g.md) | [react-server-component-boundaries](../skills/react-server-component-boundaries/SKILL.md) |
| RSCの設計とClient境界 | [確認記録](../sources/notes/qOC5gMhNxA8.md) | [react-server-component-boundaries](../skills/react-server-component-boundaries/SKILL.md) |
| Next.jsのキャッシュとSWR | [確認記録](../sources/notes/efB4Ply2plI.md) | [next-cache-revalidation](../skills/next-cache-revalidation/SKILL.md) |

キャッシュ編159秒・167秒の画像を確認。updateTagの第2引数の例は公式APIと一致せず採用しない。Context・イベント・SWRの実行場所も公式仕様と照合し、出典メモへ訂正を分離した。

## 2026-11-30 イベントソーシング

[成瀬允宣の講義](../sources/notes/Jtcp9ry8ZcE.md)の動画本体・日本語字幕を取得し、字幕全文を精読。[event-sourcing-consistency](../skills/event-sourcing-consistency/SKILL.md)を追加。音声付き全編視聴・サンプルコードの実行・コード画像の全行照合は未実施。AIciaの精読は33/161本のまま。

## 2026-11-30 プレゼンSkillへの修正

ユーザーの意図に合わせ、誤って作成した learning-experience-validation を削除し、[presentation-story-rehearsal](../skills/presentation-story-rehearsal/SKILL.md)へ置換。[同じ動画の字幕全文](../sources/notes/cbmThPKfwpM.md)をプレゼンの観点で再読し、構成、審査員による同期の評価、発表者が述べた録画練習、質疑の論点を整理した。音声付き全編視聴・視覚演出の照合・同期の実測は未実施。動画数・AIciaの確認状況は変更なし。

## 2026-11-30 AIciaの未完了分を再開

提示順でDeep Learning第22〜24回の字幕全文を精読。word-embedding-objectivesに数理編を追加し、document-vector-inferenceとattention-alignment-designを新設。精読36/161本、残り125本。アナロジーの議論の限界、未知文書の推定、Attentionの評価条件を出典・独自補足に分けた。音声付き全編視聴・コード実行は未実施。

## 2026-11-30 Deep Learning第25〜27回

fastText・GNMT・SCDVの字幕全文を提示順で精読し、subword-embedding-check、translation-decoding-tradeoffs、sparse-document-vector-designを追加。精読39/161本、残り122本。GNMTの長さ補正の式とBLEUの単一参照、報酬改善と人手評価の違いは原論文と照合して補足。SCDVの集約後の変化を語の出現ごとの文脈化と区別した。音声付き全編視聴・モデル実行は未実施。

## 2026-11-30 Deep Learning第28〜31回

Transformer詳細編・短縮編、ELMo、GPT初代の4本を字幕全文で精読。transformer-attention-check、contextual-layer-mixing、language-model-transfer-planの3 Skillsを追加し、精読43/161本・残り118本となった。内積とノルム、線形射影と回転、学習と生成の並列化の違い、ELMoの凍結と混合、GPT初代のBooksCorpus・候補間正規化・補助LM目的を原論文と照合した。音声付き全編視聴・図の全行照合・モデル実行は未実施。

## 2026-11-30 Deep Learning第32〜34回（XLNet前後編）

BERT・GPT-2・XLNet前後編の4本を提示順で字幕全文精読。bert-task-adaptation、zero-shot-language-evaluation、permutation-memory-pretrainingを追加。精読47/161本・残り114本。MLMの置換規則、単一文の特殊token、順列とtoken位置、two-streamの対象情報、著者実装の末尾CLSを照合した。音声付き全編視聴・モデル実行は未実施。

## 2026-11-30 RoBERTa・ALBERT

提示順で2本を字幕全文精読。pretraining-comparison-designとshared-parameter-model-designを追加し、精読49/161本・残り112本。構造と学習条件の交絡、動的maskとNSP、埋め込み分解、層間共有とSOPを整理。LayerNormの学習パラメータの扱いと、重み削減が演算削減と同じではないことを補足。音声付き全編視聴・モデル実行は未実施。

## 2026-11-30 T5・Scaling Law

提示順で2本を字幕全文精読し、text-to-text-task-designとlanguage-model-scaling-planを追加。精読51/161本・残り110本。T5のsentinelと欠落spanのtarget、各タスクの出力解析、学習token量と経験則の条件を補足。2020年の配分を現在の万能な最適値とせず、後続研究との違いも独自補足として記録した。音声付き全編視聴・学習実行は未実施。

## 2026-11-30 GPT-3シリーズ

提示順で最後の4本を字幕全文精読し、sparse-attention-tradeoffs、in-context-example-design、language-model-impact-reviewを追加。Deep Learning全43本の確認が終わり、AIcia全体は55/161本・残り106本。denseとsparseの交互使用、重み更新のない例示、能力の限界と影響・介入・資源消費を整理した。歴史的な性能や脅威観測を現在へ流用しない。音声付き全編視聴・モデル実験は未実施。

## 2026-11-30 数量化理論の数理編冒頭3本

提示順のmanifestを再確認し、数量化理論には導入以外に未確認の数理編10本があると判明。Lagrange乗数法、数量化II類の行列表現、固有値問題への変形の3本を字幕全文で精読し、2 Skillsを追加。精読58/161本・残り103本。字幕で省略された正則性・最適性の条件を補い、Wの逆行列を必要としない導出へ修正した。次は対角化の幾何的解釈から継続する。音声付き全編視聴・著者コード実行は未実施。

## 2026-11-30 数量化II類の対角化・球面化

続く2本を提示順に字幕全文精読し、既存のquantification-discriminant-solverへ導出と座標変換の点検を追加。精読60/161本・残り101本。平方根行列による制約の球面化、対称なCと非対称になり得るV⁻¹Wの関係、得点の復元、重複固有値の自由度を整理した。積の対称性は左右の同じ因子を含む配置に基づくと補足。音声付き全編視聴・著者コード実行は未実施。

## 2026-11-30 数量化III類の数理4本

4本を提示順に字幕全文精読し、categorical-correspondence-scoringを追加。精読64/161本・残り97本。選ばれた組の相関、周辺重み、得点の水準と縮尺、左右の特異ベクトル、固有値との二乗の関係を整理した。周辺確率による定義と中心化を独自補足し、full rank必須・非自明な全軸が1未満という一般化を避けた。音声付き全編視聴・著者コード実行・実データ分析は未実施。

## 2026-11-30 数量化IV類・ベイズ統計第2〜3回

提示順に3本の字幕全文を精読し、similarity-spectral-layoutとbeta-binomial-estimationを追加。数量化理論の全14本が確認済みとなり、全体は67/161本・残り94本。IV類の二次形式・定数方向・非連結と負の類似度、二項/多項の尤度と境界、Betaの指数とMAP/平均/予測の区別を整理した。Bayesの事前の強さへの感度、MAPが真の順位を確定しないことは独自補足。音声付き全編視聴・著者コード実行・実データ分析は未実施。

## 2026-11-30 ベイズ統計第4〜6回

3本を提示順に字幕全文精読し、beta-binomial-estimationへ共役・擬似カウント・正規化を追加、hierarchical-rate-estimationを新設。ベイズ統計全6本が確認済みとなり、全体70/161本・残り91本。成功数の二項分布と単試行のBernoulliを区別し、観測率と潜在率の分散分解、母パラメータの実行可能域、MCMC診断・予測検査を補った。音声付き全編視聴・MCMC・著者コード・実データ分析は未実施。

## 2026-11-30 自然言語処理の未確認4本

提示順にTF-IDF・BM25・Luceneの旧スコア式・BLEUを字幕全文精読し、lexical-search-ranking-diagnosisとbleu-evaluation-protocolを追加。自然言語処理の全所属動画が確認済みとなり、AIcia全体は74/161本・残り87本。現在のBM25と歴史的Classicの違い、BLEUのn-gramごとのクリップ、コーパス集計、意味の正しさへの限界を補足。音声付き全編視聴・検索クラスタ実行・実データの品質検証は未実施。

## 2026-11-30 確率微分方程式第1〜2回

提示順に2本の字幕全文を精読し、brownian-sde-simulationを追加。全体76/161本・残り85本。ブラウン増分の√Δt尺度、独立性・連続性、二次変分と微分不可能性を補足した。SDEの有限刻みの近似と厳密な遷移、幾何ブラウン運動の平均・中央値・対数成長の違い、同じノイズを使う刻みの比較を整理。音声付き全編視聴・著者コード・実データ分析は未実施。伊藤積分以降の動画はまだ精読していない。

## 2026-11-30 伊藤積分・伊藤の公式

提示順に第3〜4回の2本を字幕全文精読し、ito-integral-transformを追加。全体78/161本・残り83本。左端和と二次変分の補正、評価点による積分の違い、適合性・可積分性、伊藤の連鎖律、logの定義域と逆変換を整理。周辺分布と過程の法則、形式計算と証明、log driftと平均値を区別する補足を加えた。音声付き全編視聴・著者コード・実データ分析は未実施。

## 2026-11-30 ブラック＝ショールズの導出・解法

提示順に第5回の分割2本を字幕全文精読し、black-scholes-model-checkを追加。全体80/161本・残り81本。自己金融の積分形と二次共変動、価格関数と確率過程、終端・境界条件、log座標と時間反転、熱核と公式の極限を整理。payoffと購入後の損益、現実の債券とモデルの無リスク勘定、期間延長の単調性に関する補足・修正を加えた。音声付き全編視聴・著者コード・市場データ分析は未実施。

## 2026-11-30 確率微分方程式の残り3本

第6回・第7回の分割2本を提示順に字幕全文精読し、ito-integral-transformへ分布と経路依存の判断を追加。確率微分方程式全9本が確認済みとなり、AIcia全体83/161本・残り78本。GBMの平均・中央値・初期値超過確率、時間積分の共分散と正規性、伊藤積分のχ²分布、affine係数と非線形係数の違いを整理。条件付き分散とブラウン橋による検算は独自補足。音声付き全編視聴・著者コード・市場データ分析は未実施。

## 2026-11-30 時系列分析第1〜2回

提示順に漸化式と線形代数の2本を字幕全文精読し、linear-recurrence-eigenbasisを追加。全体85/161本・残り76本。解空間と初期値基底、シフトの行列表現、特性根と等比数列、Vandermonde基底、座標変換と対角化を整理した。重根・共役根・零根、逆行列と転置の区別、数値計算の条件数を独自補足。音声付き全編視聴・著者コード・時系列データ分析は未実施。ARMA以降はまだ精読していない。

## 2026-11-30 時系列分析第3〜5回

ARMA・VARとGranger因果・インパルス応答の3本を提示順に字幕全文精読し、arma-shock-dynamics、var-predictive-causality、var-impulse-response-identificationを追加。時系列分析全5本が確認済みとなり、AIcia全体88/161本・残り73本。定数と平均、定常性と可逆性、残差と介入、予測上の因果と構造因果を区別した。動画の一般化IRFの呼称・p値の標本数依存・応答の再帰の名称等を修正し、出典と独自補足を分けて記録。音声付き全編視聴・著者コード・実データの因果効果の検証は未実施。

## 2026-11-30 線型代数の行列積・逆行列

既読の重複6本を除き、提示順に行列第2〜5回の4本を字幕全文精読し、matrix-vector-interpretationとbasis-coordinate-recoveryを追加。全体92/161本・残り69本。列の線形結合・行との内積・配列の軸、正則性・座標の一意性・双対行と転置の違いを整理。内積とcosine、逆行列と連立方程式、悪条件と小さい行列式、特異・長方形の場合の近似との違いを独自補足した。音声付き全編視聴・著者コード・実モデルの検証は未実施。

## 2026-11-30 線型代数の対角化・標準基底・対称行列

提示順に行列第6・7・1・19・22回の5本を字幕全文精読し、eigenbasis-operator-checkとsymmetric-quadratic-decompositionを追加、matrix-vector-interpretationへ標準基底の根拠を追記。線型代数リストの全15本（既読重複6本を含む）が確認済みとなり、AIcia全体97/161本・残り64本。一般の対角化の独立性・数体・数値条件と、対称行列の二次形式・直交基底・球面の極値と不変補空間の議論を分けた。音声付き全編視聴・著者コード・実データの検証は未実施。

## 2026-11-30 強化学習の課題設定・MDP・方策

提示順に強化学習第1〜5回の字幕全文を精読し、reinforcement-task-framingを追加。AIcia全体102/161本・残り59本。状態・行動・報酬の数値化、遅延した成果、相互作用と学習のループ、同時遷移・初期分布、決定的・確率的方策と探索率を整理。周辺分布と同時分布、マルコフ性と観測、GPIの定義、ε-greedyの実際の確率を補足・修正した。音声付き全編視聴・著者コード・実データ・モデル訓練は未実施。強化学習の第6回以降はまだ精読していない。

## 2026-12-01 強化学習の収益・価値関数・GPI

提示順に第6〜8回の字幕全文を精読し、discounted-policy-value-checkを追加、reinforcement-task-framingへGPIの参照を追記。全体105/161本・残り56本。割引和の収束と期待値の交換、時間単位と打切り誤差、方策の条件付きV/Qと初期分布の目的、データ・方策・価値・モデルの更新関係を整理。動画の有界な期待報酬という説明だけでは収束を保証できない点や、次状態の価値だけで行動を比べられない点を補足した。音声付き全編視聴・著者コード・実データ・モデル訓練は未実施。第9回以降は未精読。

## 2026-12-01 強化学習のベルマン期待・最適方程式

提示順に第9〜10回の字幕全文を精読し、bellman-backup-checkを追加。AIcia全体107/161本・残り54本。状態→行動→次状態の説明と一段の時間再帰、固定方策の平均と最適化のmax、割引と終端・有限期間、候補値のbackupと方程式の解を整理。期待値の線形性に独立性は不要な点、同点の確率的最適方策、最大値が存在する十分条件、期限付きの厳密な時間別の式を補足した。音声付き全編視聴・映像の全図照合・著者コード・実データ・モデル訓練は未実施。第11回以降は未精読。

## 2026-12-01 強化学習の方策反復・価値反復

提示順に第11〜12回の字幕全文を精読し、tabular-mdp-planningを追加。AIcia全体109/161本・残り52本。既知モデルでの評価・改善、連立方程式と期待backup、最適backupと方策抽出、最大誤差の縮小・同点・停止条件を整理。逆行列全体の構築は不要な点、価値反復にも反復がある点、近似評価と正確な方策改善の保証の違い、抽出方策の再評価を補足した。音声付き全編視聴・映像の全図照合・著者コード・実データ・実モデル訓練は未実施。第13回以降は未精読。

## 2026-12-01 TD(0)・Q学習・SARSA・オン／オフポリシー

提示順に強化学習第13〜16回の字幕全文を精読し、tabular-td-predictionとtabular-td-controlを追加。AIcia全体113/161本・残り48本。固定方策の状態価値の評価と制御、標本標的と期待backup、学習率の重みと訪問条件、maxと実行した次行動、収集方策と学習対象、探索と評価を整理した。固定学習率が単純平均ではない点、SARSAのGLIE、オン／オフの標準的な定義、過去データの利用条件を補足・修正。独自の有限MDPで更新と表形式の学習を検算し、著者コード・実データ・深層モデルの訓練は未実施。音声付き全編視聴・映像の全図照合は未実施。第17回以降は未精読。

## 2026-12-01 n-step TD・前方観測TD(λ)

提示順に強化学習第17〜18回の字幕全文を精読し、multistep-return-checkを追加。AIcia全体115/161本・残り46本。n個の報酬とbootstrap、期待値のγ^nの上界、標本の共分散、λの正規化・終端の残りの質量・端点を整理した。nやλと元の割引目的を分け、末尾のmaxだけでは中間行動の方策依存を消せない点を補足。独自の有限列・MDPを検算し、著者コード・実データ・深層モデルの訓練は未実施。音声付き全編視聴・映像の全図照合は未実施。後方観測の第19回以降は未精読。

## 2026-12-01 後方観測TD(λ)・eligibility trace

提示順に第19回・第20回前後編・第21回の4本を字幕全文で精読し、eligibility-trace-checkを追加。AIcia全体119/161本・残り42本。訪問和と累積traceの再帰、TD誤差の望遠和、更新と減衰の順、繰り返し状態・終端・リセットを整理。traceは因果的貢献や確率ではない点、凍結したoff-line増分の同値と通常online更新の違い、密な配列の費用、SARSAとWatkins型Qの境界を補足した。独自有限系列で検算し、著者コード・実データ・深層モデルの訓練は未実施。音声付き全編視聴・映像の全図照合は未実施。第22回以降は未精読。

## 2026-12-01 深層強化学習の全体像

第22回1本を字幕全文で精読し、deep-rl-objective-framingを追加。AIcia全体120/161本・残り41本。方策・価値・環境モデルの近似対象、最大化と最小化、標本分布と勾配範囲を整理。分類との類比、観測と状態、経験損失と真の収益、勾配式だけでは再現条件がそろわない点を補足した。音声付き全編視聴・著者コード・実環境や深層モデルの訓練は未実施。第23回以降は未精読。

## 2026-12-01 方策勾配・baselineと平均報酬

第23回・第24回前後編の3本を字幕全文で精読し、policy-gradient-estimator-checkとaverage-reward-policy-checkを追加。AIcia全体123/161本・残り38本。時間割引と訪問重み、状態baselineの期待値不変と標本ごとの改善の違い、平均報酬と差分価値を整理。周期・複数閉クラスの反例、極限の交換と三角配列の尾部の条件を独自補足した。音声付き全編視聴・著者コード・実環境や深層モデル訓練は未実施。第25回以降は未精読。

## 2026-12-01 REINFORCE・Actor-Criticとパラメータtrace

第25〜27回の3本を字幕全文で精読し、reinforce-monte-carlo-updateとactor-critic-update-checkを追加。AIcia全体126/161本・残り35本。Monte Carlo収益とbootstrap標的、baseline回帰と勾配の分離、TD誤差の近似バイアス、traceの勾配評価時点・時間重みを整理。非線形な勾配は更新後も同じとは限らない点、共有表現で過去状態全てを希望通り変えられない点、凍結した前方増分との同値条件を独自補足。音声付き全編視聴・著者コード・実環境や深層モデル訓練は未実施。第28回以降は未精読。

## 2026-12-01 DQN・replayと標的ネットワーク

第28回を字幕全文で精読し、dqn-training-checkを追加。AIcia全体127/161本・残り34本。2013年の構成と2015年の標的同期の区別、固定標的の回帰と全微分、replayの遷移、終端・打切り、フレーム履歴と行動反復を整理。損失と評価収益、報酬clipが課題を変え得ること、標本TD誤差の雑音を独自補足。音声付き全編視聴・著者コード・Atari実験・深層モデル訓練は未実施。第29回以降は未精読。

## 2026-12-01 決定論的方策勾配

第29回の導入・証明の2本を字幕全文で精読し、deterministic-policy-gradient-checkを追加。AIcia全体129/161本・残り32本。方策JacobianとQの行動微分、割引訪問測度と正規化、元のJと別方策の状態分布、criticの値と傾きの精度を整理。原論文と補足の正則性・証明を照合し、独自の連続状態・連続行動モデルの数値積分で検算。音声付き全編視聴・著者コード・ロボット実機・深層モデル訓練は未実施。第30回以降は未精読。

## 2026-12-01 TRPOの代理目的とKL制約

第30回を字幕全文で精読し、trpo-update-checkを追加。AIcia全体130/161本・残り31本。旧方策の固定、importance ratio、旧訪問重みの代理目的、KLの向き・最大と平均の違い、共役勾配・非線形line searchを整理。原論文のcostをrewardへ符号統一し、理想化した下界の非悪化と実用TRPOの保証を区別。音声付き全編視聴・著者コード・環境実験・深層モデル訓練は未実施。第31回以降は未精読。

## 2026-12-01 DDPGの四つのネットワークと更新

第31回を字幕全文で精読し、ddpg-update-checkを追加。AIcia全体131/161本・残り30本。記録した行動・現在actorの行動・target actorの次行動、criticとactorの勾配範囲、両targetのsoft update、探索と境界内の実行行動を整理。原論文v6を照合し、別の状態重みの目的と省略した微分項を区別する独自反例も補足。音声付き全編視聴・著者コード・ロボット実機・環境や深層モデルの訓練は未実施。第32回以降は未精読。

## 2026-12-01 Double DQNの行動選択と評価

第32回を字幕全文で精読し、double-dqn-target-checkを追加。AIcia全体132/161本・残り29本。onlineによるargmaxとtargetによる評価、勾配・同期と標的の値の変化を整理。原論文の標的を照合し、相関や選択誤りがある場合の偏り、不安定性をmaxだけに帰着しない補足を加えた。音声付き全編視聴・著者コード・Atariや深層モデルの訓練は未実施。第33回以降は未精読。

## 2026-12-01 PERの抽出確率と重要度補正

第33回を字幕全文で精読し、prioritized-replay-checkを追加。AIcia全体133/161本・残り28本。優先度と抽出確率、有効件数、β=1の補正、全体最大とbatch内正規化の違い、個別lossとpriority更新を整理。原論文の式を照合し、独自の有限例で補正の条件を点検。音声付き全編視聴・著者コード・Atariや深層モデルの訓練は未実施。第34回以降は未精読。

## 2026-12-01 Dueling Qの中心化と二stream

第34回を字幕全文で精読し、dueling-q-decomposition-checkを追加。AIcia全体134/161本・残り27本。VとAの合成、行動軸の平均と勾配、中心化後の差分と生のAの自由度、Vπとの意味の違いを整理。原論文の式と第3畳み込み層のサイズを照合。音声付き全編視聴・著者コード・Atariや深層モデルの訓練は未実施。第35回以降は未精読。

## 2026-12-01 AlphaGoの学習系と非同期MCTS

第35回を字幕1517行の全文で精読し、game-policy-value-trainingとpolicy-value-mcts-checkを追加。AIcia全体135/161本・残り26本。模倣・自己対戦・価値回帰、五モデルの用途、評価の手番視点、二種の非同期集計とvirtual lossを整理。2016年原論文の本文・Methodsを照合し、探索式はPDFの画像でも確認した。音声付き全編視聴・動画の全図確認・原著コード・実GPU並列処理・囲碁対局や深層モデルの訓練は未実施。第36回以降は未精読。

## 2026-12-01 A3Cのworker内returnと共有更新

第36回を字幕339行の全文で精読し、a3c-worker-update-checkを追加。AIcia全体136/161本・残り25本。局所snapshot、可変長return、actor・critic・entropy、共有optimizerと古い勾配を整理。原論文・Algorithm S2を照合し、字幕の遅いtargetや中央の待合せの説明を区別した。音声付き全編視聴・実worker並列処理・原著コード・環境や深層モデルの訓練は未実施。第37回以降は未精読。

## 2026-12-01 ICMの特徴予測と内発報酬

第37回を字幕938行の全文で精読し、intrinsic-curiosity-checkを追加。AIcia全体137/161本・残り24本。順逆モデルと特徴の共有、内発報酬の尺度・勾配、ノイズと新規性、外発報酬との目的の違い、事前学習の比較を整理。原論文とcommit固定の公開コードを読解し、次特徴への勾配とγを照合。音声付き全編視聴・原著コード実行・実環境や深層モデルの訓練は未実施。第38回以降は未精読。

## 2026-12-01 PPO-Clipの分岐と旧方策の固定

第38回を字幕980行の全文で精読し、ppo-clip-update-checkを追加。AIcia全体138/161本・残り23本。advantage両符号の分岐、旧方策と標本の固定、複数epoch、GAEの境界、clipと厳密な制約の違いを整理。原論文v2の式とAlgorithm 1を本文照合し、KLと実収益の独自反例を補足。音声付き全編視聴・原著コード・実環境や深層モデルの訓練は未実施。第39回以降は未精読。

## 2026-12-01 Categorical DQNの分布と質量投影

第39回を字幕640行の全文で精読し、categorical-dqn-projection-checkを追加。AIcia全体139/161本・残り22本。atom軸の分布、平均greedy、支持への投影、質量保存、CEと終端、範囲外の平均と理論の限界を整理。原論文の式・Algorithm 1・固定方策と制御の議論を照合した。音声付き全編視聴・原著コード・実環境や深層モデルの訓練は未実施。第40回以降は未精読。

## 2026-12-01 NoisyNetと強化学習リストの精読完了

第40回を字幕558行の全文で精読し、noisy-network-exploration-checkを追加。強化学習リストは全43本を確認済み。AIcia全体140/161本・残り21本。平均・ノイズ尺度の勾配、独立Gaussianとfactorised、DQNの独立サンプルとA3Cのrollout中の保持、最適化と探索の限界を整理。原論文v3の本文・Appendix A/Cを照合した。音声付き全編視聴・原著コード・実環境や深層モデルの訓練は未実施。解析学の追加3本と生成モデル18本は未精読。

## 2026-12-01 sigmoid・softmaxの確率解釈

sigmoidの331行、softmaxの343行の字幕全文を精読し、logit-probability-checkを追加。AIcia全体142/161本・残り19本。oddsと確率比、確率自体の増分、候補集合と軸、安定なlog確率とlossを整理。sigmoidのODEへの関係も初期値の条件を付けてノートへ記録した。音声付き全編視聴・動画全図の照合・実モデルの訓練や校正性能の検証は未実施。解析学のε-δの1本、生成モデル18本は未精読。

## 2026-12-01 ε–δの証明と解析学リストの精読完了

ε–δの字幕308行を全文精読し、1137秒の代表映像で演習のx³と1/(1+x²)を確認。epsilon-delta-proof-checkを追加。解析学リスト全4本は既確認の1本を含め確認済み。AIcia全体143/161本・残り18本で、残るのは生成モデルの全18本。量化順序、局所半径とδのmin、点での連続性と一様連続性、微分の目安の限界を整理した。音声付き全編視聴・動画の全図照合・形式証明システムによる検証は未実施。

## 2026-12-01 生成モデルの分布と潜在変数

生成モデル第1〜2回の字幕369行・336行を全文精読し、generative-latent-model-framingを追加。対象の同時分布、事前・生成・推定の役割、再構成と事前からの生成、制御性と計算費用を整理。低次元の意味的zや推定器の厳密な逆関数性を一般に保証しない。AIcia全体145/161本・残り16本。音声付き全編視聴・全図照合・生成モデルの訓練や性能再現は未実施。

## 2026-12-01 KLの向き・支持と損失

生成モデル第3回の字幕678行を全文精読し、kl-divergence-objective-checkを追加。期待値の向き、支持の不一致、cross-entropyの定数差、局所二次近似の前提、エネルギー表示の規格化定数を整理。講義と原論文の該当節を補足照合し、動画の直感を大域の距離や最小二乗法と同一視しない。AIcia全体146/161本・残り15本。音声付き全編視聴・全映像照合・実モデル訓練は未実施。

## 2026-12-01 ELBOの分解と保証の範囲

生成モデル第4〜5回の字幕503行・787行を全文精読し、elbo-objective-checkを追加。定義、エントロピー、事前KL、事後KLと下限の表現を整理し、θ/φの依存、期待値の計算と微分、MCの値と理論下限を区別。ELBO上昇から尤度増加と事後KL減少の両方は一般に導けない点を独自反例で限定した。AIcia全体148/161本・残り13本。音声付き全編視聴・全映像照合・実モデル訓練は未実施。

## 2026-12-01 二値ボルツマンマシンの同時分布と評価

生成モデル第6回の字幕896行を全文精読し、boltzmann-joint-model-checkを追加。0/1表現とspin表現、対称結合と辺の計数、閾値、規格化、隠れの周辺化、条件付きMAPと同時MAP、復元正解率と生成分布の評価を区別。原論文§2付近を補足照合した。AIcia全体149/161本・残り12本。音声付き全編視聴・全映像照合・原著の学習や実験再現は未実施。

## 2026-12-01 ボルツマン学習の相・クランプ分布と勾配

生成モデル第7回の字幕1272行を全文精読し、1607秒・2528秒の代表映像を確認。boltzmann-learning-phase-checkを追加。可視データの固定頻度と許容集合への制限付き分布の違いを原論文・独自例で照合し、動画の分配関数比による証明を一般の可視KLへ無条件に適用しない。正負の相、閾値とbias、温度、Gibbs更新、有限標本の混合・系列相関を区別した。AIcia全体150/161本・残り11本。音声付き全編視聴・全映像照合・原著の訓練や実験再現は未実施。

## 2026-12-01 DBNの構造と学習段階

生成モデル第8回の字幕886行を全文精読し、deep-belief-training-checkを追加。上位RBM・下位の有向生成、上向きrecognitionの別重み、層ごとの事前学習とup-down、厳密な下限改善とCDの近似を区別。有向Bernoulliの更新を共分散だけで代用しない反例も整理した。原論文の該当節を補足照合。AIcia全体151/161本・残り10本。音声付き全編視聴・全映像照合・歴史的MNIST実験の訓練や性能再現は未実施。

## 2026-12-01 VAEのKL・尤度と勾配経路

生成モデル第9回の字幕929行を全文精読し、vae-reparameterization-checkを追加。対角Gaussianのlog分散と標準偏差、観測尤度、解析的KL、再パラメータ化とencoderの勾配経路、集約軸を整理。原論文の該当式を補足照合し、分散低減と標本数の説明を一般保証にしない。AIcia全体152/161本・残り9本。音声付き全編視聴・全映像照合・深層VAEやMNISTの訓練・性能再現は未実施。

## 2026-12-01 GANの目的と交互更新

生成モデル第10回の字幕635行を全文精読し、gan-alternating-update-checkを追加。D/Gの最適化方向、非飽和目的、切る勾配と残す経路、理想のminimaxと有限更新、モード崩壊の検出可能性を整理。原論文の該当式を補足照合し、Dの更新を多くすれば必ず良い等の一般保証にはしない。AIcia全体153/161本・残り8本。音声付き全編視聴・全映像照合・実画像GANの訓練や性能再現は未実施。

## 2026-12-01 NICEの加算変換と密度

生成モデル第11回の字幕797行を全文精読し、nice-density-transform-checkを追加。同次元と可逆性、データから潜在へのlogdetの符号、加算層と最終スケール、逆順の復元、前処理の尤度への寄与を整理。大きいスケールを有限の次元削減や生成への無影響と断定しない。原論文の該当節を補足照合。AIcia全体154/161本・残り7本。音声付き全編視聴・全映像照合・画像NICEの訓練と性能再現は未実施。

## 2026-12-01 拡散の前向き過程と逆生成

生成モデル第12回の字幕958行を全文精読し、diffusion-process-checkを追加。ノイズ分散と標準偏差、一段と累積の係数、終端事前とのずれ、元画像の一意な復元と逆分布、予測対象とサンプラーの対応を整理。物理の背景や二乗誤差の形式だけで任意の改変の整合性は保証しない。原論文の該当節を補足照合。AIcia全体155/161本・残り6本。音声付き全編視聴・全映像照合・画像拡散モデルの訓練と性能再現は未実施。

## 2026-12-01 拡散モデルのELBOと学習損失

生成モデル第13回の字幕1274行を全文精読し、diffusion-elbo-training-checkを追加。固定過程の条件付きGaussian、中間KL、t=1の復元と終端、固定・学習分散、条件付き平均によるばらつき削減、時刻の補正とノイズ予測の重みを整理。省略された端点と、前状態への回帰が無効ではない点を独自に補足。DDPMの該当箇所を照合。AIcia156/161本・残り5本。音声付き全編視聴・全映像照合・画像モデルの性能再現は未実施。

## 2026-12-01 画素の自己回帰生成

生成モデル第14回の字幕453行を全文精読し、pixel-autoregressive-checkを追加。画素とRGBの順序、双方向の状態の結合で未来を漏らさない制約、mask A/B、教師の接頭辞と逐次生成、離散NLLの単位を整理。NLLを分散と同一視せず、分類の有用性も一般的な性能保証にしない。原論文の該当箇所を照合。AIcia157/161本・残り4本。音声付き全編視聴・全図表照合・画像モデルの学習は未実施。

## 2026-12-01 アフィン結合と変分Flow

生成モデル第15回626行・第16回545行の字幕全文を精読。affine-coupling-density-checkとvariational-flow-posterior-checkを追加。データ密度のモデルと近似事後のモデルを分け、アフィン逆とlog determinant、正規化と次元、条件付き密度の符号とELBO、planarの可逆性を整理。原論文の該当箇所も照合。AIcia159/161本・残り2本。音声付き全編視聴・全図表照合・画像モデルの学習性能の再現は未実施。

## 2026-12-01 最適輸送とWGAN

生成モデル第17回615行・第18回1260行の字幕全文を精読。optimal-transport-distance-checkとwasserstein-critic-training-checkを追加。輸送計画と周辺制約、基礎距離と次数、criticの双対・符号と勾配経路、Lipschitz制約と有限容量、収束の条件を整理。モード崩壊が不可能になる等の主張を実装の保証にしない。原論文と後続GP論文の該当箇所を補足照合。AIcia161/161本の字幕精読に到達。音声付き全編視聴・全図表照合・画像生成の学習性能の再現は未実施。全体の対応監査は別途記録する。

## 2026-12-01 登録範囲のSkill化完了

依頼された11再生リストの196件・重複除外161本すべての字幕全文の確認とSkillへの整理を完了。AIciaの95個と既存19個で全114個。取得json3から再構成した83,900行とローカル字幕、全ハッシュ、確認範囲、出典メモと導入可能なSkillへの経路を監査した。対応は[AICIA_COVERAGE.md](AICIA_COVERAGE.md)、検算と監査の条件は[VALIDATION.md](VALIDATION.md)を参照。

全件をDRAFTのまま配布する。これは字幕に基づくSkill化の完了であり、音声付き全編視聴・全図表の照合・各モデルの学習性能の再現、登壇者の公式監修を示さない。確認していない視聴を実施済みには記録していない。今後の追加動画は別途未確認で登録し、取得と内容確認を分ける。

## 2026-12-01 TypeScriptの型契約と入力境界

新規指定の5iwZbRdCTLUの動画・メタデータ・日本語自動字幕を取得し、字幕1〜3312秒・1446行を全文精読。typescript-boundary-contract-checkを追加。既存functional-domain-modelingとの重複を避け、unknownからの解析、解析出力と内部型、anyの段階削減、実行する型検査と型の複雑さの計測に絞った。歴史上の普及・特定企業の移行や性能に関する強い表現は、独立に裏付けた保証として採用しない。TypeScriptとZodの公式資料でassertion、網羅性、移行、parserの該当部分を照合。音声付き全編視聴・代表映像と全図表の照合は未実施。AIcia161/161本・95 Skillsは変更なし。全体は115 Skills・184出典、全件DRAFT。

## 2026-12-02 OIDCフェデレーション

zh1OXLbLZuwの動画本体・日本語自動字幕・メタデータを取得し、字幕1〜911秒・419行を全文精読。oidc-workload-federation-checkを追加。発行元・交換先・API、JWTの検証、信頼条件と操作権限、元トークンと交換済みセッションの期限、未対応APIのキー管理を整理。サービスごとの対応は公式資料で確認する手順とし、動画の対応表を普遍的な判定として採用しない。GitHub・AWSとRFCの該当本文で補足照合。音声付き全編視聴・映像照合・実クラウドでの認証とキー移行は未実施。全体116 Skills・185出典、全件DRAFT。AIciaの範囲は変更なし。

## 2026-12-02 Next.jsのデータ境界と認可

LolugLiLhHsの動画本体・日本語自動字幕・メタデータを取得し、字幕0〜952秒・365行を全文精読。next-app-router-data-securityを追加。ClientへのDTOの実体の投影、Server Actionsの実行者と操作対象、データに近い認証・認可を整理。2024年のMiddlewareの制約と現行Node.js/Proxyを分け、レンダーの順番を一律に仮定せずlayoutだけへ認可を任せない手順へ補正した。Next.js公式資料の該当部分を照合。音声付き全編視聴・映像照合・実ビルドでのRSC通信や直接POSTの再現は未実施。全体117 Skills・186出典、全件DRAFT。AIciaの範囲は変更なし。

## 2026-12-03 可逆な開発ワークフロー

IQ7lDefJLtkの動画本体・メタデータ・日本語自動字幕を取得し、0〜2440秒・949行を全文精読。reversible-development-workflowを追加。症状と原因仮説、技術検証と価値の増分、戻せる範囲、Git・テスト・チケットをつなぐ手順に整理。Git revert、Parallel Change、Conventional Commitsの一次資料で補足照合し、共有履歴の破棄や失敗CIの恒常化を推奨しない形へ整理。音声付き全編視聴・映像照合・講演の実装や配備の再現は未実施。全体118 Skills・187出典、全件DRAFT。AIciaの範囲は変更なし。

## 2026-12-12 デザインシステム・フロントエンド設計・テスト・エージェント手順・脆弱性対応

動画以外の出典を`sources/documents.json`へ登録できるよう検証処理を拡張。OPTiMのデザインシステム記事2本、弁護士ドットコムのスライド3本（決定的なフロントエンドアーキテクチャ、Lintの層の再編、カバレッジ100%強制）、nrslib/taktのREADME・CLIリファレンス・ワークフロー文書、コドモンのPHP2Shell振り返り記事の本文を確認。リポジトリ管理者の聴講メモ（登壇者・イベント名の記録なし）と合わせ、design-system-layout-governance、deterministic-frontend-rules、frontend-test-layering、takt-agent-workflow-design、zero-day-preventive-stopを追加。スライドは抽出テキストのみで、発表音声・画像内の図は未確認。Zennのコンテナ・プレゼンテーションパターンの章は有料のため本文を読めず、根拠にしていない。聴講メモのテスト運用・ツールの記述はスライドに出てこないため、メモ由来として区別し、Biome・Oxlint・Testing Library・Playwright・Vitest・MSW・ESLint系の公式文書で仕様を確認した。TAKTの実行、ルール・テスト設定の実プロジェクトでの再現は未実施。全体123 Skills・187動画・8文書（読めなかった1件を除く）、全件DRAFT。

## 2026-12-15 徳丸浩のウェブセキュリティ講座

@websecstudyの15再生リスト（延べ79本・重複除外63本）を登録。日本語自動字幕・メタデータを取得できた48本・約17.8時間・19,918行の字幕全文を精読し、48本の出典メモを作成。動画本体は取得せず、音声付き全編視聴・映像照合は未実施。15本は取得時に非公開（13本）・ガイドライン違反で削除（1本）・配信予定（1本）のため取得できず、`status: unavailable`として記録し、Skillの根拠にしていない。

19個のSkill（manual-web-vulnerability-assessment、open-redirect-review、check-then-act-race-fix、account-update-authorization-check、platform-scan-triage、session-cookie-transport-check、dns-rebinding-defense、published-vulnerability-impact-check、http-smuggling-cache-poisoning-review、known-vulnerability-root-cause-debugging、untrusted-deserialization-review、web-password-protection、ec-card-data-protection、xss-defense-review、csrf-defense-selection、security-header-evaluation、ambient-identity-auth-review、phishing-aware-auth-design、inherited-web-code-pitfall-review）を追加。CORSの2本はcors-diagnosisへ、診断員Q&Aはlocal-app-security-testingへ追記。試験の告知・例題、実習環境導入、雑談の5本はSkill化せず、関連Skillの補足資料として紐付けた。

動画時点の情報を現行の一次資料で補正した主な点: Nessus Essentialsの条件（5 IP・非商用等）、OWASP CSRF Cheat Sheet（署名付きdouble submit、Fetch Metadata）、X-XSS-Protectionの非推奨、ChromeのPrivate Network AccessからLocal Network Accessへの移行、RFC 9110〜9113、Xdebug 3、PHP 8の比較・password_hashの既定、NIST SP 800-63B-4、クレジットカード・セキュリティガイドライン6.x、PCI DSS v4.0.1の決済ページ要件。読解はグループごとに並行して行い、統合時に出典メモとreferenceの一致、時刻リンク、重複・相互参照を確認した。実アプリでの再現・診断は未実施。全体142 Skills、全件DRAFT。

## 2026-12-25 前田鎌利のプレゼン3本（社内・社外・リモート）

PIVOT 公式チャンネルの前田鎌利出演回3本（Z6fy72dWR1E 社内プレゼン、R8gn1w5xsto 社外プレゼン、nu9YbjCqQP0 リモートプレゼン、2023年4月）の日本語自動字幕・メタデータを取得し、字幕0〜1431秒・611行、0〜1488秒・615行、0〜1645秒・682行を全文精読。動画本体は未取得、音声付き全編視聴・映像照合は未実施。社内の決裁、社外の商談、リモートの発表と会議運営は場面と判断が異なるため、internal-approval-presentation、sales-meeting-presentation、remote-presentation-meetingを追加。つかみ・画面の情報量は事業ピッチと共通するため、presentation-story-rehearsalへ追記し、社内・社外の回のreferenceを同梱した。13文字・40文字・105文字・8分・20秒・15分・2割増し等は講師の経験則として扱い、規則や科学的根拠としない。メラビアンの法則はMehrabian本人の注記に従いカメラオンの根拠に採用せず、Yahoo!ニュースの見出し文字数の変遷とメイリオの同梱状況を現行資料で補正した。会議ツールの挙動、講師の紹介した調査の原典は未確認。実際の決裁・商談・会議での検証は未実施。全体145 Skills、全件DRAFT。

## 2026-12-25 5分LTの作り方

管理者が社内向け5分LTのスライドと台本をAIエージェントと作り直した過程の指摘と修正を、`maintainer-notes-lt-review-2026`（user-notes）として記録し、lightning-talk-deck-buildを追加。作る前に決める7項目（言いたい一つの言葉、主役の数字、弱点と確かめ方、お願い、理念とのつながり、事実の範囲、見た目の方針）、構成の型、話し言葉の台本、AIが作ったように見える書き方の点検、画面の整理、渡す前の確認を手順にした。前田鎌利のPIVOT出演回3本の出典メモ（字幕精読済み）も根拠に含める。案件名・人名・社名は記録していない。発表の本番と聴き手の反応は未確認。「孫正義のようなプレゼン」という希望の解釈であり、本人の講演は確認していない。presentation-story-rehearsalに相互参照を追記。全体146 Skills、全件DRAFT。

## 2026-12-25 孫正義 SoftBank World 特別講演（話し方と構成）

ソフトバンク公式チャンネルの SoftBank World 2026 特別講演（dTO-tYqZOZg、字幕17〜3935秒・1148行）と2025 特別講演（2TMANDp9v3w、字幕0〜2841秒・778行）の日本語自動字幕を全文精読。内容の要約ではなく、話し方と構成の特徴（冒頭、繰り返し、数字の導入と言い直し、自問自答、文末、批判への応じ方、締め）を、字幕の文字列から数えて出典メモにした。回数は概数。動画本体は取得せず、スライドの見た目・間・抑揚・会場の反応は未確認。lightning-talk-deck-buildに「基調講演の話し方から移すもの・移さないもの」を追加し、2本に共通していた点だけを採用した。当初の「数字は一つだけ」「白地・大きな数字」という解釈は、前者を「主役は一つ、冒頭・山場・最後で言う」に改め、後者は管理者の好みとして書き分けた。講演中の予測や数値の正しさは検証していない。観察は2本のみ。

## 2026-12-26 業務フローの聞き出しと設計の下書き（管理者のSkillの取り込み）

管理者が業務ヒアリング用に作った非公開のSkill 2つを、`maintainer-business-flow-skills-2026`（user-notes）として登録し、business-flowとflow-to-systemを追加。動画・記事を出典としない初めてのSkillで、手順とスクリプト8本（点検、UMLのアクティビティ図、xlsx、pptx、Googleスプレッドシートへの取り込み、イベントの点検、質問の戻し、設計の下書き）を同梱する。Googleへの取り込みは ego-browser を前提にしたまま取り込んだ。評価用の架空事例は取り込んでいない。案件名・人名・社名は元のSkillにも記録にも含まれない。質問の数の上限や聞き方は管理者の経験による目安で、実際のヒアリングでの有効性は未確認。flow-to-systemは試作で、To-Beと要件は扱わない。全体148 Skills、全件DRAFT。
