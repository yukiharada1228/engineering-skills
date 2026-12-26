# Engineering Skills

日本語の技術・プレゼン動画35本に基づく32個のAgent Skills、AIcia Solid Projectの数学・機械学習11再生リストに基づく95個、記事・スライド・聴講メモなど動画以外の資料に基づく5個、発表資料を作り直したときの指摘の記録に基づく1個、徳丸浩のウェブセキュリティ講座15再生リストに基づく19個、管理者が自分で作った業務ヒアリング用の2個を加えた全154個です。独自に再構成した資料であり、登壇者・著者による公式・監修済みのSkillsではありません。

**現在は全154個ともDRAFTです。** 前回の12本は字幕を読み、代表映像を確認しました。2026-11-25にユーザーから字幕中心の確認でよいとの了承があり、音声付き全編視聴を必須の完了条件から外しました。実施していない視聴を実施済みとは記録しません。

AIcia追加分は11リスト・延べ196本、重複を除いて161本・約67時間です。**全161本の字幕全文を精読し、95個のSkillへ整理しました。今回依頼された範囲のSkill化は完了しています。** 動画由来の32個と合わせて127個で、動画以外の資料に基づく5個（デザインシステム、フロントエンドのルールとテスト、TAKT、ゼロデイ対応）、徳丸浩のウェブセキュリティ講座の19個、LTの作り方の1個、管理者が作った業務フローの聞き出しと設計の下書きの2個が加わり全154個です。動画本体と日本語字幕も全161本取得済みです。

[動画ごとのSkill対応と監査結果](docs/AICIA_COVERAGE.md)、[再生リスト一覧](docs/AICIA_PLAYLISTS.md)、[確認記録](docs/REVIEW_STATUS.md)から出典と確認範囲を辿れます。全件DRAFTを維持し、音声付き全編視聴・全図表の照合・各モデルの学習性能の再現を完了したとはしていません。

## 導入

### npx skillsで導入（推奨）

Node.js / npmとGitがあれば導入できます。publicリポジトリのため、GitHubへのログインは不要です。

```sh
# 利用可能なSkillを表示（インストールしない）
npx skills add yukiharada1228/engineering-skills --list

# 必要なSkillをCodexのユーザー領域へ導入
npx skills add yukiharada1228/engineering-skills --skill presentation-story-rehearsal -a codex -g

# 全154個をCodexへ導入（全件DRAFT）
npx skills add yukiharada1228/engineering-skills --skill '*' -a codex -g
```

`-g`を外すと実行したプロジェクトへ導入します。別のエージェントは `-a claude-code` 等を指定できます。対話なしで実行する場合は `-y`、リンクではなくファイルをコピーする場合は `--copy` を加えます。`'*'` はシェルで展開されないよう引用符で囲みます。

既存の同名Skillがある場合は、差分と導入先を確認してから実行してください。CLIの対応オプションは [skills公式リファレンス](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)を参照してください。

## Skill一覧

| Skill | 使う場面 | 主な出典 |
|---|---|---|
| [functional-domain-modeling](skills/functional-domain-modeling/SKILL.md) | TypeScript、状態別の型、Result、I/O境界 | 伊藤直也 3本 |
| [legacy-tdd](skills/legacy-tdd/SKILL.md) | テストのないコードへの足場、Extract/Sprout、TDD | 和田卓人 実録レガシー改善 |
| [quality-and-delivery](skills/quality-and-delivery/SKILL.md) | 納期、内部品質、自動化、学習の循環 | 和田卓人 質とスピード |
| [clean-architecture-boundaries](skills/clean-architecture-boundaries/SKILL.md) | API/DB未完成の先行開発、依存方向 | 成瀬允宣 クリーンアーキテクチャ |
| [event-storming-workshop](skills/event-storming-workshop/SKILL.md) | 業務イベント、判断、責務、境界の発見 | 成瀬允宣・福井厚 |
| [microservice-migration](skills/microservice-migration/SKILL.md) | 分割の判断、組織、段階移行 | 福井厚 |
| [sqs-lambda-processing](skills/sqs-lambda-processing/SKILL.md) | 非同期Consumer、冪等性、失敗処理 | 白石一乃 |
| [data-system-design](skills/data-system-design/SKILL.md) | データ量、整合性、技術選定 | りょうま DDIA紹介 |
| [database-performance-diagnosis](skills/database-performance-diagnosis/SKILL.md) | 計測、EXPLAIN、Index、資源制約 | りょうま・ひろ |
| [cors-diagnosis](skills/cors-diagnosis/SKILL.md) | Origin、OPTIONS、Headerの切り分け | りょうま CORS |
| [factor-analysis-vs-pca](skills/factor-analysis-vs-pca/SKILL.md) | 潜在構造と線形圧縮の目的・評価の選択 | AIcia 因子分析と主成分分析の比較 |
| [bayes-conditioning](skills/bayes-conditioning/SKILL.md) | 条件の向き、事前確率、尤度、正規化 | AIcia ベイズ統計 第1回 |
| [gaussian-graphical-modeling](skills/gaussian-graphical-modeling/SKILL.md) | 偏相関、正規性、無向グラフの独立性 | AIcia グラフィカルモデリング |
| [bayesian-network-assumptions](skills/bayesian-network-assumptions/SKILL.md) | DAG、条件付き分布、因果の仮定、時間 | AIcia ベイジアンネットワーク |
| [sem-model-design](skills/sem-model-design/SKILL.md) | 潜在変数、測定、パス図、識別と適合 | AIcia SEM導入 |
| [bayesian-latent-model-framing](skills/bayesian-latent-model-framing/SKILL.md) | 潜在特性の生成モデルとベイズ推定の計画 | AIcia 階層ベイズ導入 |
| [quantification-method-selection](skills/quantification-method-selection/SKILL.md) | 数量化I〜IV類の選択、得点と図の解釈 | AIcia 数量化I〜IV類 |
| [neural-training-framing](skills/neural-training-framing/SKILL.md) | 入出力、損失、関数族、Dense、学習実験 | AIcia Deep Learning 冒頭4本 |
| [cnn-design-check](skills/cnn-design-check/SKILL.md) | 畳み込み、pooling、形状、チャネル、比較実験 | AIcia Deep Learning 5〜7本目 |
| [sequence-task-framing](skills/sequence-task-framing/SKILL.md) | 系列の入出力、状態、Encoder/Decoder、長さ | AIcia Deep Learning 8〜12本目 |
| [cnn-block-tradeoffs](skills/cnn-block-tradeoffs/SKILL.md) | Inception、残差、分離畳み込み、SE | AIcia Deep Learning 13〜19本目 |
| [language-model-evaluation](skills/language-model-evaluation/SKILL.md) | PPL、WER、候補再採点の評価 | AIcia Deep Learning 20本目 |
| [word-embedding-objectives](skills/word-embedding-objectives/SKILL.md) | CBOW、Skip-gram、学習目的と埋め込み | AIcia Deep Learning 21本目 |
| [document-vector-inference](skills/document-vector-inference/SKILL.md) | doc2vecの方式、未知文書の推定と評価 | AIcia Deep Learning 23本目 |
| [attention-alignment-design](skills/attention-alignment-design/SKILL.md) | 系列間Attention、正規化軸、maskと評価条件 | AIcia Deep Learning 24本目 |
| [subword-embedding-check](skills/subword-embedding-check/SKILL.md) | 文字n-gramによる単語表現を点検する | AIcia Deep Learning 25本目 |
| [translation-decoding-tradeoffs](skills/translation-decoding-tradeoffs/SKILL.md) | 翻訳の品質とデコードの負担を評価する | AIcia Deep Learning 26本目 |
| [sparse-document-vector-design](skills/sparse-document-vector-design/SKILL.md) | クラスタ別の疎な文書表現を設計する | AIcia Deep Learning 27本目 |
| [transformer-attention-check](skills/transformer-attention-check/SKILL.md) | TransformerのAttentionとマスクを点検する | AIcia Deep Learning 28〜29本目 |
| [contextual-layer-mixing](skills/contextual-layer-mixing/SKILL.md) | 文脈表現の層を選んで混合する | AIcia Deep Learning 30本目 |
| [language-model-transfer-plan](skills/language-model-transfer-plan/SKILL.md) | 言語モデルを下流タスクへ転移する | AIcia Deep Learning 31本目 |
| [bert-task-adaptation](skills/bert-task-adaptation/SKILL.md) | BERTの事前学習とタスク適用を点検する | AIcia Deep Learning 32本目 |
| [zero-shot-language-evaluation](skills/zero-shot-language-evaluation/SKILL.md) | 追加学習なしの言語タスク評価を設計する | AIcia Deep Learning 33本目 |
| [permutation-memory-pretraining](skills/permutation-memory-pretraining/SKILL.md) | 順序を変える事前学習と系列メモリを整理する | AIcia Deep Learning 34〜35本目 |
| [pretraining-comparison-design](skills/pretraining-comparison-design/SKILL.md) | 事前学習の改善要因を切り分ける | AIcia Deep Learning 36本目 |
| [shared-parameter-model-design](skills/shared-parameter-model-design/SKILL.md) | パラメータ共有の効果とコストを比較する | AIcia Deep Learning 37本目 |
| [text-to-text-task-design](skills/text-to-text-task-design/SKILL.md) | 言語タスクをテキスト入出力へ揃える | AIcia Deep Learning 38本目 |
| [language-model-scaling-plan](skills/language-model-scaling-plan/SKILL.md) | 言語モデルの規模と計算予算を検討する | AIcia Deep Learning 39本目 |
| [sparse-attention-tradeoffs](skills/sparse-attention-tradeoffs/SKILL.md) | 疎なAttentionの接続と実行コストを点検する | AIcia GPT-3シリーズ |
| [in-context-example-design](skills/in-context-example-design/SKILL.md) | 文脈内の例示と評価条件を設計する | AIcia GPT-3シリーズ |
| [language-model-impact-review](skills/language-model-impact-review/SKILL.md) | 言語モデルの影響と介入を評価する | AIcia GPT-3シリーズ |
| [equality-constrained-stationarity](skills/equality-constrained-stationarity/SKILL.md) | 等式制約付きの停留点と最適性を点検する | AIcia 数量化理論 数理編 |
| [quantification-discriminant-solver](skills/quantification-discriminant-solver/SKILL.md) | 数量化II類の分散比と固有値問題を点検する | AIcia 数量化理論 数理編 |
| [categorical-correspondence-scoring](skills/categorical-correspondence-scoring/SKILL.md) | 数量化III類の周辺重み、中心化、SVDと得点復元 | AIcia 数量化III類の数理4本 |
| [similarity-spectral-layout](skills/similarity-spectral-layout/SKILL.md) | 類似度から数量化IV類の配置を点検する | AIcia 数量化IV類 数理編 |
| [beta-binomial-estimation](skills/beta-binomial-estimation/SKILL.md) | 少数回の成功率を尤度と事後分布で評価する | AIcia ベイズ統計 第2〜5回 |
| [hierarchical-rate-estimation](skills/hierarchical-rate-estimation/SKILL.md) | 成功率の個体差、観測誤差、階層モデルと推定診断 | AIcia ベイズ統計 第6回 |
| [lexical-search-ranking-diagnosis](skills/lexical-search-ranking-diagnosis/SKILL.md) | 語の頻度と長さから検索順位を診断する | AIcia TF-IDF・BM25・Lucene |
| [bleu-evaluation-protocol](skills/bleu-evaluation-protocol/SKILL.md) | BLEUを再現可能な条件で比較する | AIcia BLEU |
| [brownian-sde-simulation](skills/brownian-sde-simulation/SKILL.md) | ブラウン増分、二次変分、SDE近似と典型軌道 | AIcia 確率微分方程式 第1〜2回 |
| [ito-integral-transform](skills/ito-integral-transform/SKILL.md) | 伊藤積分の評価点、変数変換、分布と経路依存 | AIcia 確率微分方程式 第3〜4・6〜7回 |
| [black-scholes-model-check](skills/black-scholes-model-check/SKILL.md) | 欧州型オプションの複製、PDE、熱方程式と公式の検算 | AIcia 確率微分方程式 第5回の導出・解法 |
| [linear-recurrence-eigenbasis](skills/linear-recurrence-eigenbasis/SKILL.md) | 漸化式の特性根、シフト作用素、固有基底と一般項 | AIcia 時系列分析 第1〜2回 |
| [arma-shock-dynamics](skills/arma-shock-dynamics/SKILL.md) | ARMAの誤差項とショックの持続を調べる | AIcia 時系列分析 第3回 |
| [var-predictive-causality](skills/var-predictive-causality/SKILL.md) | VARで条件付きの予測関係を調べる | AIcia 時系列分析 第4回 |
| [var-impulse-response-identification](skills/var-impulse-response-identification/SKILL.md) | VARの応答とショックの識別を点検する | AIcia 時系列分析 第5回 |
| [matrix-vector-interpretation](skills/matrix-vector-interpretation/SKILL.md) | 行列積の列・行・形状を対応させる | AIcia 行列 第1〜3回 |
| [basis-coordinate-recovery](skills/basis-coordinate-recovery/SKILL.md) | 列ベクトルの係数を連立方程式で取り出す | AIcia 行列 第4〜5回 |
| [eigenbasis-operator-check](skills/eigenbasis-operator-check/SKILL.md) | 固有基底で線形変換と反復計算を点検する | AIcia 行列 第6〜7回 |
| [symmetric-quadratic-decomposition](skills/symmetric-quadratic-decomposition/SKILL.md) | 対称行列の二次形式を直交方向へ分解する | AIcia 行列 第19・22回 |
| [reinforcement-task-framing](skills/reinforcement-task-framing/SKILL.md) | 状態・行動・報酬・同時遷移・方策と探索率 | AIcia 強化学習 第1〜5・8回 |
| [discounted-policy-value-check](skills/discounted-policy-value-check/SKILL.md) | 割引収益・収束条件・方策別のV/Qと評価 | AIcia 強化学習 第6〜8回 |
| [bellman-backup-check](skills/bellman-backup-check/SKILL.md) | ベルマン式の平均・最大化・割引・境界と残差 | AIcia 強化学習 第9〜10回 |
| [tabular-mdp-planning](skills/tabular-mdp-planning/SKILL.md) | 既知MDPの方策反復・価値反復と停止精度 | AIcia 強化学習 第11〜12回 |
| [tabular-td-prediction](skills/tabular-td-prediction/SKILL.md) | 固定方策のTD(0)・標本誤差・学習率と訪問 | AIcia 強化学習 第13回 |
| [tabular-td-control](skills/tabular-td-control/SKILL.md) | Q学習・SARSAの標的と収集方策・探索・収束条件 | AIcia 強化学習 第14〜16回 |
| [multistep-return-check](skills/multistep-return-check/SKILL.md) | n-step収益・λ-returnの重み・終端・方策条件 | AIcia 強化学習 第17〜18回 |
| [eligibility-trace-check](skills/eligibility-trace-check/SKILL.md) | 累積traceの再帰・更新順・リセットと同値条件 | AIcia 強化学習 第19〜21回（20回は前後編） |
| [deep-rl-objective-framing](skills/deep-rl-objective-framing/SKILL.md) | 深層RLの近似対象・目的・勾配と標本分布 | AIcia 強化学習 第22回 |
| [policy-gradient-estimator-check](skills/policy-gradient-estimator-check/SKILL.md) | 方策勾配の時間割引・標本・baselineの条件 | AIcia 強化学習 第23回・第24回前半 |
| [average-reward-policy-check](skills/average-reward-policy-check/SKILL.md) | 平均報酬・差分価値と定常分布の条件 | AIcia 強化学習 第24回後半 |
| [reinforce-monte-carlo-update](skills/reinforce-monte-carlo-update/SKILL.md) | REINFORCEの収益標的・収集方策・baseline回帰 | AIcia 強化学習 第25回 |
| [actor-critic-update-check](skills/actor-critic-update-check/SKILL.md) | TD標的・更新順・パラメータtraceの条件 | AIcia 強化学習 第26〜27回 |
| [dqn-training-check](skills/dqn-training-check/SKILL.md) | DQNの固定標的・replay・同期と環境処理 | AIcia 強化学習 第28回 |
| [deterministic-policy-gradient-check](skills/deterministic-policy-gradient-check/SKILL.md) | 決定論的方策のJacobian・Qの行動微分と訪問重み | AIcia 強化学習 第29回前後編 |
| [trpo-update-check](skills/trpo-update-check/SKILL.md) | TRPOの代理目的・KL制約と更新の受入条件 | AIcia 強化学習 第30回 |
| [ddpg-update-check](skills/ddpg-update-check/SKILL.md) | DDPGの行動・標的・勾配とsoft update | AIcia 強化学習 第31回 |
| [double-dqn-target-check](skills/double-dqn-target-check/SKILL.md) | Double DQNの行動選択・評価と過大評価の限界 | AIcia 強化学習 第32回 |
| [prioritized-replay-check](skills/prioritized-replay-check/SKILL.md) | PERの優先度・抽出確率・補正重みとloss | AIcia 強化学習 第33回 |
| [dueling-q-decomposition-check](skills/dueling-q-decomposition-check/SKILL.md) | Dueling Qの中心化・VとAの意味・共有層の勾配 | AIcia 強化学習 第34回 |
| [game-policy-value-training](skills/game-policy-value-training/SKILL.md) | ゲームの模倣・自己対戦・価値回帰と手番ラベル | AIcia 強化学習 第35回 |
| [policy-value-mcts-check](skills/policy-value-mcts-check/SKILL.md) | 方策・価値MCTS、符号付きbackupとvirtual loss | AIcia 強化学習 第35回 |
| [a3c-worker-update-check](skills/a3c-worker-update-check/SKILL.md) | A3Cの局所return・共有更新・entropyと遅れ | AIcia 強化学習 第36回 |
| [intrinsic-curiosity-check](skills/intrinsic-curiosity-check/SKILL.md) | ICMの順逆モデル・内発報酬・ノイズと課題目的 | AIcia 強化学習 第37回 |
| [ppo-clip-update-check](skills/ppo-clip-update-check/SKILL.md) | PPO-Clipの旧方策・両符号の分岐・GAEと更新幅 | AIcia 強化学習 第38回 |
| [categorical-dqn-projection-check](skills/categorical-dqn-projection-check/SKILL.md) | C51の収益分布・質量投影・平均とCE | AIcia 強化学習 第39回 |
| [noisy-network-exploration-check](skills/noisy-network-exploration-check/SKILL.md) | NoisyNetの平均・尺度・ノイズ分布と再抽選 | AIcia 強化学習 第40回 |
| [logit-probability-check](skills/logit-probability-check/SKILL.md) | sigmoid/softmaxのodds・確率比・数値安定性 | AIcia 関数がたり sigmoid・softmax |
| [epsilon-delta-proof-check](skills/epsilon-delta-proof-check/SKILL.md) | ε–δの誤差評価・量化順序・局所条件と証明 | AIcia ε–δ論法の演習 |
| [generative-latent-model-framing](skills/generative-latent-model-framing/SKILL.md) | 生成対象の分布・潜在変数・生成器と推定器・制御と資源 | AIcia 生成モデル 第1〜2回 |
| [kl-divergence-objective-check](skills/kl-divergence-objective-check/SKILL.md) | KLの向き・支持・cross-entropyと局所近似・正規化 | AIcia 生成モデル 第3回 |
| [elbo-objective-check](skills/elbo-objective-check/SKILL.md) | ELBOの分解・符号・勾配と改善保証の範囲 | AIcia 生成モデル 第4〜5回 |
| [boltzmann-joint-model-check](skills/boltzmann-joint-model-check/SKILL.md) | 二値エネルギー・周辺化・条件付きMAPと分布の評価 | AIcia 生成モデル 第6回 |
| [boltzmann-learning-phase-check](skills/boltzmann-learning-phase-check/SKILL.md) | 可視KL・クランプ分布・正負の相・Gibbsと学習勾配 | AIcia 生成モデル 第7回 |
| [deep-belief-training-check](skills/deep-belief-training-check/SKILL.md) | DBNの有向・無向構造・別重み・事前学習とup-down | AIcia 生成モデル 第8回 |
| [vae-reparameterization-check](skills/vae-reparameterization-check/SKILL.md) | VAEのlog分散・解析的KL・尤度と再パラメータ化 | AIcia 生成モデル 第9回 |
| [gan-alternating-update-check](skills/gan-alternating-update-check/SKILL.md) | GANの実偽loss・交互更新・勾配とモード崩壊 | AIcia 生成モデル 第10回 |
| [nice-density-transform-check](skills/nice-density-transform-check/SKILL.md) | NICEの可逆性・Jacobian・スケールと尤度の尺度 | AIcia 生成モデル 第11回 |
| [diffusion-process-check](skills/diffusion-process-check/SKILL.md) | 前向きノイズ・累積係数・終端事前と逆生成の整合性 | AIcia 生成モデル 第12回 |
| [diffusion-elbo-training-check](skills/diffusion-elbo-training-check/SKILL.md) | 拡散ELBOの端点・Gaussian KL・分散と時刻の重み | AIcia 生成モデル 第13回 |
| [pixel-autoregressive-check](skills/pixel-autoregressive-check/SKILL.md) | 画素と色の順序・未来の漏洩・離散尤度と逐次生成 | AIcia 生成モデル 第14回 |
| [affine-coupling-density-check](skills/affine-coupling-density-check/SKILL.md) | アフィン結合の逆・体積補正・数値安定性 | AIcia 生成モデル 第15回 |
| [variational-flow-posterior-check](skills/variational-flow-posterior-check/SKILL.md) | 変分Flowの条件付き密度・ELBO・planarの可逆性 | AIcia 生成モデル 第16回 |
| [optimal-transport-distance-check](skills/optimal-transport-distance-check/SKILL.md) | 輸送計画の制約・基礎距離・Wassersteinの計算 | AIcia 生成モデル 第17回 |
| [wasserstein-critic-training-check](skills/wasserstein-critic-training-check/SKILL.md) | WGANの符号・Lipschitz制約・有限criticと品質評価 | AIcia 生成モデル 第18回 |
| [sql-antipattern-review](skills/sql-antipattern-review/SKILL.md) | 関連の格納、NULL、制約、文脈と例外 | 和田卓人 SQLアンチパターン第2版 |
| [local-app-security-testing](skills/local-app-security-testing/SKILL.md) | ZAPの範囲・認証、SAST、検出結果の判定 | Kyohei DAST・SAST実演 |
| [frontend-performance-investigation](skills/frontend-performance-investigation/SKILL.md) | クリティカルパス、通信・CPU、遮断・差替え | mizchi LAPRAS公開調査 |
| [ai-code-verification-loop](skills/ai-code-verification-loop/SKILL.md) | 受け入れ条件、観測、検査とレビューの評価 | 数理の弾丸 コーディングAIの検証 |
| [multibrand-system-integration](skills/multibrand-system-integration/SKILL.md) | 統合の主体、体験の差分、共通UIと改善体制 | 伊藤直也 ヤフートラベル・一休の統合 |
| [react-server-component-boundaries](skills/react-server-component-boundaries/SKILL.md) | Server/Client境界、Context、ライブラリの配置 | ふろらぼ RSC概要・実践編 |
| [next-cache-revalidation](skills/next-cache-revalidation/SKILL.md) | パス・タグの再検証、即時失効、SWR | ふろらぼ RSCキャッシュ編 |
| [event-sourcing-consistency](skills/event-sourcing-consistency/SKILL.md) | Saga・Outbox・CQRS、イベント保存・再構築と並行更新 | 成瀬允宣 イベントソーシング |
| [typescript-boundary-contract-check](skills/typescript-boundary-contract-check/SKILL.md) | TypeScriptの境界解析・unknown・段階移行と型検査 | アルゴリズムの誤算 型システム |
| [oidc-workload-federation-check](skills/oidc-workload-federation-check/SKILL.md) | OIDCの信頼条件・短命認証情報・長期キーからの移行 | ムーザルちゃんねる OIDCフェデレーション |
| [next-app-router-data-security](skills/next-app-router-data-security/SKILL.md) | DTOの転送境界・Server Actionsの本人確認と対象認可 | ムーザルちゃんねる Next.jsセキュリティ |
| [reversible-development-workflow](skills/reversible-development-workflow/SKILL.md) | 原因仮説、技術検証、価値の増分、戻せる変更と作業履歴 | 和田卓人 私の開発ワークフロー |
| [presentation-story-rehearsal](skills/presentation-story-rehearsal/SKILL.md) | プレゼン構成、話と表示の同期、つかみと画面の情報量、録画練習、質疑 | リ レウォン 漢字ミッションの発表、前田鎌利 2本 |
| [design-system-layout-governance](skills/design-system-layout-governance/SKILL.md) | 複数製品のデザインシステム、レイアウト原則の言語化、版と要望の判断 | OPTiM記事2本・聴講メモ |
| [deterministic-frontend-rules](skills/deterministic-frontend-rules/SKILL.md) | 配置・依存の向き・書き方のリンター化、画面とユースケースの対応 | 弁護士ドットコム スライド2本・聴講メモ |
| [frontend-test-layering](skills/frontend-test-layering/SKILL.md) | テストの種類と実行時機、getByRole、観点の雛形、MSWの環境分け | 聴講メモ・弁護士ドットコム カバレッジ100% |
| [takt-agent-workflow-design](skills/takt-agent-workflow-design/SKILL.md) | AIエージェントの手順・レビューの戻り・承認点をTAKTで定義 | nrslib/takt文書・聴講メモ |
| [zero-day-preventive-stop](skills/zero-day-preventive-stop/SKILL.md) | 修正版公開前の予防停止、入手経路の棚卸し、案内と再開 | コドモン PHP2Shell振り返り |
| [manual-web-vulnerability-assessment](skills/manual-web-vulnerability-assessment/SKILL.md) | 許可範囲での手動診断、画面一覧表、判定基準と再検証 | 徳丸浩 Bad Todo 5本ほか |
| [open-redirect-review](skills/open-redirect-review/SKILL.md) | リダイレクトの入出力点、遷移先の固定と許可リスト | 徳丸浩 Bad Todo |
| [check-then-act-race-fix](skills/check-then-act-race-fix/SKILL.md) | 確認してから更新する処理の競合、一意制約と原子的操作 | 徳丸浩 徳丸本VM 2本 |
| [account-update-authorization-check](skills/account-update-authorization-check/SKILL.md) | メールアドレス等の変更の認可・再認証・通知 | 徳丸浩 徳丸本VM |
| [platform-scan-triage](skills/platform-scan-triage/SKILL.md) | プラットフォーム診断の範囲、認証付きスキャン、誤検知判定 | 徳丸浩 Nessus 3本 |
| [session-cookie-transport-check](skills/session-cookie-transport-check/SKILL.md) | Cookie属性、HTTPS・HSTS、改ざん前提の点検 | 徳丸浩 Cookie・中間者攻撃 4本 |
| [dns-rebinding-defense](skills/dns-rebinding-defense/SKILL.md) | Host許可リストと認証による内部サービスの防御 | 徳丸浩 DNSリバインディング 3本 |
| [published-vulnerability-impact-check](skills/published-vulnerability-impact-check/SKILL.md) | CVEの影響判定、実行方式・構成・バックポート | 徳丸浩 PHP CVE 2本 |
| [http-smuggling-cache-poisoning-review](skills/http-smuggling-cache-poisoning-review/SKILL.md) | プロキシとバックエンドの解釈の一致、キャッシュキー | 徳丸浩 CVE-2018-17082 2本 |
| [known-vulnerability-root-cause-debugging](skills/known-vulnerability-root-cause-debugging/SKILL.md) | 隔離環境とデバッガでの既知脆弱性の原因調査 | 徳丸浩 WordPress 3本 |
| [untrusted-deserialization-review](skills/untrusted-deserialization-review/SKILL.md) | 信頼できない入力のデシリアライズの洗い出しと置換 | 徳丸浩 デシリアライゼーション 2本 |
| [web-password-protection](skills/web-password-protection/SKILL.md) | パスワード保存方式、試行制限、多要素認証 | 徳丸浩 パスワード保護 3本 |
| [ec-card-data-protection](skills/ec-card-data-protection/SKILL.md) | カード情報の非保持化、決済方式、改ざん対策 | 徳丸浩 カード情報 2本 |
| [xss-defense-review](skills/xss-defense-review/SKILL.md) | 出力文脈ごとのエスケープ、補助策の位置づけ | 徳丸浩 XSS記事ライブ |
| [csrf-defense-selection](skills/csrf-defense-selection/SKILL.md) | トークン、Fetch Metadata、SameSiteの選択 | 徳丸浩 CSRFチートシートほか |
| [security-header-evaluation](skills/security-header-evaluation/SKILL.md) | セキュリティヘッダの効果・副作用・重大度 | 徳丸浩 ヘッダライブ |
| [ambient-identity-auth-review](skills/ambient-identity-auth-review/SKILL.md) | IP・中継ヘッダ・端末IDを本人確認に使う設計 | 徳丸浩 iモードライブ |
| [phishing-aware-auth-design](skills/phishing-aware-auth-design/SKILL.md) | フィッシング耐性、登録・復旧経路、利用者負担 | 徳丸浩 人にやさしいセキュリティ |
| [inherited-web-code-pitfall-review](skills/inherited-web-code-pitfall-review/SKILL.md) | 記事・Q&A・古いPHPから流用するコードの点検 | 徳丸浩 Q&A・PHP史ライブ |
| [internal-approval-presentation](skills/internal-approval-presentation/SKILL.md) | 社内決裁の目的・判断基準の仮説、質疑とリスクの準備、資料の文字量 | 前田鎌利 社内プレゼンの技術 |
| [sales-meeting-presentation](skills/sales-meeting-presentation/SKILL.md) | 社外商談のつかみ、相手別の資料、短い説明と議論、次回設定 | 前田鎌利 社外プレゼンの技術 |
| [remote-presentation-meeting](skills/remote-presentation-meeting/SKILL.md) | リモート発表の時間割、チャットの質問、画面共有、会議の役割と議事録 | 前田鎌利 リモートプレゼンの技術 |
| [lightning-talk-deck-build](skills/lightning-talk-deck-build/SKILL.md) | 5分LTの一つの言葉と数字、弱点とお願い、話し言葉の台本、画面の整理と確認 | 管理者の指摘の記録、前田鎌利 3本、孫正義 2本 |
| [business-flow](skills/business-flow/SKILL.md) | 業務ヒアリングの台本、文字起こしからのアクティビティ図、確認済みと推測の区別、次に聞く質問 | 管理者が作ったSkillの取り込み（スクリプト付き） |
| [flow-to-system](skills/flow-to-system/SKILL.md) | 業務フローからイベントストーミングの下書きと用語集を作り、足りない点を質問に戻す（試作） | 管理者が作ったSkillの取り込み（スクリプト付き） |
| [account-deletion-design](skills/account-deletion-design/SKILL.md) | 退会・解約で残すデータと消すデータ、外部サービスや検証環境の複製、即時と非同期の削除 | ムーザルちゃんねる 退会処理 |
| [tdd-cycle-practice](skills/tdd-cycle-practice/SKILL.md) | TODOリストへの分解、仮実装・三角測量・明白な実装の使い分け、仕様が読めるテストへの構造化と不要なテストの削除 | 和田卓人 TDD Boot Camp 2020 Online 基調講演 |
| [automated-test-strategy](skills/automated-test-strategy/SKILL.md) | 自動テストの目的、偽陽性と偽陰性、失敗の出力、テストサイズでの比率と実行順、テストダブルと設計でのサイズダウン | 和田卓人 開発生産性の観点から考える自動テスト |
| [core-domain-investment](skills/core-domain-investment/SKILL.md) | 競争優位（コアドメイン）の見定めと声明文、目的ごとのモデル、コアの蒸留と隔離、人と設計の手間の集中、サブの委託 | ミノ駆動 アーキテクチャレベルで考える開発生産性 |
| [test-case-design](skills/test-case-design/SKILL.md) | 確認・探索・妥当性確認、テストレベルの選択、同値分割・境界値・デシジョンテーブル・ペアワイズ・状態遷移、AIが書いたテストの点検 | MIXI 26新卒技術研修 QA・ソフトウェアテスト |
| [prescriptive-sales](skills/prescriptive-sales/SKILL.md) | ヒアリングより先にあるべき姿を示す、要望の見立て直し、買い手の検討の流れと共有の行動計画、状況伺いをやめる | PIVOT 山本剛義 最短で顧客に信頼されるには（スポンサー番組） |

$factor-analysis-vs-pca は潜在構造の解釈と圧縮を選び分ける場面、$bayes-conditioning は逆確率の計算に使えます。

使用例: `$legacy-tdd このハンドラーにテストがありません。既存動作を保護して仕様変更したいです。`

元の分類を実際のタイトルで補正しています。伊藤さんの3本は関数型・型システム・GraphQLが中心、「質とスピード」はTDD手順の実演ではありません。DDIA紹介動画は書籍の網羅講義ではありません。

## 構成と拡張

```text
skills/<name>/SKILL.md           判断・実行手順
skills/<name>/references/       同梱する出典メモ
sources/playlists.json          シリーズ別一覧・重複する所属
sources/videos.json             URL、取得タイトル、尺、元の指定
sources/documents.json          記事・スライド・リポジトリ・聴講メモ等の動画以外の出典
sources/notes/<id>.md           独自メモ、時刻リンク、限界
scripts/                        取得、追加、検証、対応監査
local/                          元動画・字幕・画像・取得ログ（Git対象外）
docs/                           確認状態と拡張手順
```

追加するときは [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。`python3 scripts/validate.py` はローカルとGitHub Actionsで実行できます。参照整合性、ID、時刻範囲、配布物への生メディア混入を検査します。`python3 scripts/coverage_audit.py --require-complete`では全登録動画の精読記録とSkill対応を監査でき、原資料のある環境では`--local`で字幕ハッシュと全文の再構成も照合できます。

## 元資料と権利

動画・字幕・スライドは各権利者の資料です。GitHubには元動画、全文字幕、抽出画像を含めません。ローカルの `local/raw/<video-id>/` に保存します。配布するのは自作の手順・要点・出典リンクです。各Skillのreferenceにも出典を同梱し、切り出して導入しても追跡できるようにしています。

2026-12-15に、徳丸浩のウェブセキュリティ講座の15再生リスト（延べ79本・重複除外63本）を登録しました。取得できた48本（約17.8時間）の字幕全文を精読し、19個のSkillを追加、cors-diagnosisとlocal-app-security-testingに追記しました。残り15本は取得時に非公開・削除済み・配信予定で、確認していません。動画本体は取得しておらず、映像の照合は未実施です。古い動画の仕様・製品条件は現行の一次資料で補正しています。防御と、自分の管理下または許可された範囲での診断のためのSkillで、攻撃手順や攻撃コードは含めていません。

ソースごとの原資料は [sources/videos.json](sources/videos.json)、[sources/documents.json](sources/documents.json) と [sources/notes](sources/notes) から参照できます。

2026-12-12に、デザインシステム・フロントエンド設計・テスト・AIエージェントの手順・脆弱性対応に関する記事3本、スライド3本、TAKTの文書と聴講メモを確認し、5個のSkillを追加しました。動画以外の出典は`sources/documents.json`へ登録し、本文を読めなかった資料（有料のZennの章）は根拠にしていません。聴講メモは登壇者が記録されていないため、特定の登壇者の主張としては扱いません。

2026-11-27に新規指定4本の動画・字幕を取得し、字幕全文を精読して4個のSkillを追加しました。SQLは書籍の案内と具体例、フロントエンドは性能の調査、LLM枠はAI生成コードの検証が対象です。当時残っていたAIciaの未精読分は、2026-12-01までに全件の確認とSkill化を完了しました。この追加時点ではローカル導入は行っていません。

2026-11-29にシステム統合1本・RSCシリーズ3本を追加し、字幕全文を精読。3個のSkillsに整理し、RSCの説明・キャッシュAPIを公式資料と照合しました。新規3個のローカル導入は未実施です。

2026-11-30にイベントソーシングの動画1本を追加し、字幕全文を精読して1個のSkillへ整理しました。利用例: `$event-sourcing-consistency 注文DBの更新後に通知が失敗します。Outboxで足りるか、イベント保存を正本にする必要があるか整理してください。`
