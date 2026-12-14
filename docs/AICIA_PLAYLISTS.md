# 再生リスト追加記録

2026-12-15T00:45:29+09:00時点のmanifestから生成したスナップショット。最新のローカル取得状況は`python3 scripts/playlists.py merge`の後に`report`で確認する。

26再生リスト、延べ275本、重複除外224本。実メタデータの総尺は約84.91時間。
日本語字幕取得: 209/224。本体取得: 161/224。字幕精読: 209/224。

未精読の登録動画が残っている。取得済みは精読済みではなく、タイトルだけからSkillを生成しない。元動画・全文字幕はGitに含めない。

## 処理する順序

ユーザー指定により下記の提示順で内容を確認する。取得処理は先行してよい。同じ動画は一度確認し、複数のシリーズから参照する。ベイズ第1回は順序指定前に先行確認した。

## 導入可能な追加Skill

- [因子分析とPCA](../skills/factor-analysis-vs-pca/SKILL.md): 因子分析・PCA・比較の3本。
- [偏相関と無向グラフ](../skills/gaussian-graphical-modeling/SKILL.md): 導入1本。
- [ベイジアンネットワークの仮定](../skills/bayesian-network-assumptions/SKILL.md): 導入1本。
- [SEMのモデル設計](../skills/sem-model-design/SKILL.md): 導入1本。
- [潜在変数のベイズモデル](../skills/bayesian-latent-model-framing/SKILL.md): 導入1本。
- [数量化I〜IV類の選択](../skills/quantification-method-selection/SKILL.md): 導入4本。
- [有限仮説のベイズ更新](../skills/bayes-conditioning/SKILL.md): 第1回のみ。
- [ニューラルネットの学習計画](../skills/neural-training-framing/SKILL.md): 冒頭4本。
- [CNNの設計確認](../skills/cnn-design-check/SKILL.md): 5〜7本目。
- [系列タスクの整理](../skills/sequence-task-framing/SKILL.md): 8〜12本目。
- [CNNブロックの比較](../skills/cnn-block-tradeoffs/SKILL.md): 13〜19本目。
- [言語モデル評価](../skills/language-model-evaluation/SKILL.md): 20本目。
- [単語埋め込みの目的](../skills/word-embedding-objectives/SKILL.md): 21〜22本目。
- [文書ベクトルの推定](../skills/document-vector-inference/SKILL.md): 23本目。
- [系列間のAttention](../skills/attention-alignment-design/SKILL.md): 24本目。
- [文字n-gramによる単語表現を点検する](../skills/subword-embedding-check/SKILL.md): 25本目。
- [翻訳の品質とデコードの負担を評価する](../skills/translation-decoding-tradeoffs/SKILL.md): 26本目。
- [クラスタ別の疎な文書表現を設計する](../skills/sparse-document-vector-design/SKILL.md): 27本目。
- [TransformerのAttentionとマスクを点検する](../skills/transformer-attention-check/SKILL.md): 28〜29本目。
- [文脈表現の層を選んで混合する](../skills/contextual-layer-mixing/SKILL.md): 30本目。
- [言語モデルを下流タスクへ転移する](../skills/language-model-transfer-plan/SKILL.md): 31本目。
- [BERTの事前学習とタスク適用を点検する](../skills/bert-task-adaptation/SKILL.md): 32本目。
- [追加学習なしの言語タスク評価を設計する](../skills/zero-shot-language-evaluation/SKILL.md): 33本目。
- [順序を変える事前学習と系列メモリを整理する](../skills/permutation-memory-pretraining/SKILL.md): 34〜35本目。
- [事前学習の改善要因を切り分ける](../skills/pretraining-comparison-design/SKILL.md): 36本目。
- [パラメータ共有の効果とコストを比較する](../skills/shared-parameter-model-design/SKILL.md): 37本目。
- [言語タスクをテキスト入出力へ揃える](../skills/text-to-text-task-design/SKILL.md): 38本目。
- [言語モデルの規模と計算予算を検討する](../skills/language-model-scaling-plan/SKILL.md): 39本目。
- [疎なAttentionの接続と実行コストを点検する](../skills/sparse-attention-tradeoffs/SKILL.md): GPT-3シリーズ。
- [文脈内の例示と評価条件を設計する](../skills/in-context-example-design/SKILL.md): GPT-3シリーズ。
- [言語モデルの影響と介入を評価する](../skills/language-model-impact-review/SKILL.md): GPT-3シリーズ。
- [等式制約付きの停留点と最適性を点検する](../skills/equality-constrained-stationarity/SKILL.md): 数量化理論の数理編冒頭3本。
- [数量化II類の分散比と固有値問題を点検する](../skills/quantification-discriminant-solver/SKILL.md): 数量化II類の数理4本。
- [数量化III類の重み付き得点とSVD](../skills/categorical-correspondence-scoring/SKILL.md): 数理4本。
- [類似度から数量化IV類の配置を点検する](../skills/similarity-spectral-layout/SKILL.md): 数量化IV類の数理1本。
- [少数回の成功率を尤度と事後分布で評価する](../skills/beta-binomial-estimation/SKILL.md): ベイズ統計第2〜5回。
- [成功率の個体差と観測誤差](../skills/hierarchical-rate-estimation/SKILL.md): ベイズ統計第6回。
- [語の頻度と長さから検索順位を診断する](../skills/lexical-search-ranking-diagnosis/SKILL.md): 自然言語処理の検索3本。
- [BLEUを再現可能な条件で比較する](../skills/bleu-evaluation-protocol/SKILL.md): BLEU解説1本。
- [ブラウン運動とSDEの時間刻み](../skills/brownian-sde-simulation/SKILL.md): 確率微分方程式第1〜2回。
- [伊藤積分の評価点と変数変換](../skills/ito-integral-transform/SKILL.md): 確率微分方程式第3〜4・6〜7回。
- [ブラック＝ショールズのモデルと解](../skills/black-scholes-model-check/SKILL.md): 確率微分方程式第5回の導出・解法。
- [漸化式を固有基底へ移して解く](../skills/linear-recurrence-eigenbasis/SKILL.md): 時系列分析第1〜2回。
- [ARMAの誤差項とショックの持続を調べる](../skills/arma-shock-dynamics/SKILL.md): 時系列分析第3回。
- [VARで条件付きの予測関係を調べる](../skills/var-predictive-causality/SKILL.md): 時系列分析第4回。
- [VARの応答とショックの識別を点検する](../skills/var-impulse-response-identification/SKILL.md): 時系列分析第5回。
- [行列積の列・行・形状を対応させる](../skills/matrix-vector-interpretation/SKILL.md): 行列第1〜3回。
- [列ベクトルの係数を連立方程式で取り出す](../skills/basis-coordinate-recovery/SKILL.md): 行列第4〜5回。
- [固有基底で線形変換と反復計算を点検する](../skills/eigenbasis-operator-check/SKILL.md): 行列第6〜7回。
- [対称行列の二次形式を直交方向へ分解する](../skills/symmetric-quadratic-decomposition/SKILL.md): 行列第19・22回。
- [強化学習の課題と方策を定義する](../skills/reinforcement-task-framing/SKILL.md): 強化学習第1〜5・8回。
- [期待割引収益と方策の価値を点検する](../skills/discounted-policy-value-check/SKILL.md): 強化学習第6〜8回。
- [ベルマン方程式の平均・最大化・境界を点検する](../skills/bellman-backup-check/SKILL.md): 強化学習第9〜10回。
- [表形式のMDPを方策反復・価値反復で解く](../skills/tabular-mdp-planning/SKILL.md): 強化学習第11〜12回。
- [一段のTD更新で固定方策の価値を推定する](../skills/tabular-td-prediction/SKILL.md): 強化学習第13回。
- [Q学習とSARSAの標的・探索・評価を分ける](../skills/tabular-td-control/SKILL.md): 強化学習第14〜16回。
- [n-step収益とλ-returnの範囲・重みを点検する](../skills/multistep-return-check/SKILL.md): 強化学習第17〜18回。
- [累積traceの更新と前方・後方の関係を点検する](../skills/eligibility-trace-check/SKILL.md): 強化学習第19〜21回（第20回は前後編）。
- [深層強化学習の近似対象と目的を対応させる](../skills/deep-rl-objective-framing/SKILL.md): 強化学習第22回。
- [方策勾配の目的・標本分布・baselineを点検する](../skills/policy-gradient-estimator-check/SKILL.md): 強化学習第23回・第24回前半。
- [平均報酬の方策勾配と差分価値の条件を点検する](../skills/average-reward-policy-check/SKILL.md): 強化学習第24回後半。
- [REINFORCEの収益標的と更新を点検する](../skills/reinforce-monte-carlo-update/SKILL.md): 強化学習第25回。
- [Actor-Criticの標的・勾配・traceを点検する](../skills/actor-critic-update-check/SKILL.md): 強化学習第26〜27回。
- [DQNの訓練標的とデータ処理を点検する](../skills/dqn-training-check/SKILL.md): 強化学習第28回。
- [決定論的方策勾配の微分と訪問重みを点検する](../skills/deterministic-policy-gradient-check/SKILL.md): 強化学習第29回前後編。
- [TRPOの代理目的とKL制約を点検する](../skills/trpo-update-check/SKILL.md): 強化学習第30回。
- [DDPGの行動・標的・勾配を点検する](../skills/ddpg-update-check/SKILL.md): 強化学習第31回。
- [Double DQNの選択と評価を点検する](../skills/double-dqn-target-check/SKILL.md): 強化学習第32回。
- [優先度付きreplayの確率と重みを点検する](../skills/prioritized-replay-check/SKILL.md): 強化学習第33回。
- [Dueling Qの分解と勾配を点検する](../skills/dueling-q-decomposition-check/SKILL.md): 強化学習第34回。
- [ゲームの方策・価値学習](../skills/game-policy-value-training/SKILL.md)、[方策・価値MCTS](../skills/policy-value-mcts-check/SKILL.md): 強化学習第35回。
- [A3Cの局所学習と共有更新](../skills/a3c-worker-update-check/SKILL.md): 強化学習第36回。
- [ICMの予測・報酬・勾配](../skills/intrinsic-curiosity-check/SKILL.md): 強化学習第37回。
- [PPO-Clipの標本・分岐・更新幅](../skills/ppo-clip-update-check/SKILL.md): 強化学習第38回。
- [Categorical DQNの分布標的と投影](../skills/categorical-dqn-projection-check/SKILL.md): 強化学習第39回。
- [NoisyNetのパラメータ摂動と再抽選](../skills/noisy-network-exploration-check/SKILL.md): 強化学習第40回。
- [logitの差と確率の変化](../skills/logit-probability-check/SKILL.md): 解析学のsigmoid・softmax。
- [誤差評価からε–δの証明を完成する](../skills/epsilon-delta-proof-check/SKILL.md): 解析学のε–δ論法。
- [生成対象の分布と潜在変数の整理](../skills/generative-latent-model-framing/SKILL.md): 生成モデル第1〜2回。
- [KLの向きと損失の点検](../skills/kl-divergence-objective-check/SKILL.md): 生成モデル第3回。
- [ELBOの分解と学習目的の点検](../skills/elbo-objective-check/SKILL.md): 生成モデル第4〜5回。
- [二値ボルツマンマシンの分布と予測の点検](../skills/boltzmann-joint-model-check/SKILL.md): 生成モデル第6回。
- [ボルツマン学習の二つの相の照合](../skills/boltzmann-learning-phase-check/SKILL.md): 生成モデル第7回。
- [DBNの生成・推定・学習の点検](../skills/deep-belief-training-check/SKILL.md): 生成モデル第8回。
- [VAEの損失と再パラメータ化の点検](../skills/vae-reparameterization-check/SKILL.md): 生成モデル第9回。
- [GANの目的関数と交互更新の点検](../skills/gan-alternating-update-check/SKILL.md): 生成モデル第10回。
- [NICEの可逆変換と密度の照合](../skills/nice-density-transform-check/SKILL.md): 生成モデル第11回。
- [拡散の前向き過程と逆生成の点検](../skills/diffusion-process-check/SKILL.md): 生成モデル第12回。
- [拡散モデルのELBOと学習損失の点検](../skills/diffusion-elbo-training-check/SKILL.md): 生成モデル第13回。
- [画素の自己回帰生成の点検](../skills/pixel-autoregressive-check/SKILL.md): 生成モデル第14回。
- [アフィン結合の密度の点検](../skills/affine-coupling-density-check/SKILL.md): 生成モデル第15回。
- [変分Flowの事後分布の点検](../skills/variational-flow-posterior-check/SKILL.md): 生成モデル第16回。
- [最適輸送による分布の距離の点検](../skills/optimal-transport-distance-check/SKILL.md): 生成モデル第17回。
- [Wasserstein criticの学習の点検](../skills/wasserstein-critic-training-check/SKILL.md): 生成モデル第18回。

いずれもDRAFT。字幕の確認範囲・代表映像の有無・独自補足は各referenceに記録した。

```sh
npx skills add yukiharada1228/engineering-skills --skill factor-analysis-vs-pca
python3 scripts/playlists.py merge
python3 scripts/playlists.py report
python3 scripts/playlists.py catalog
```

## 1. いろんな分析シリーズ

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxJGiLwq2CRS87J51ZPU5IEM) / 11本 / 字幕精読 11本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【相関から構造を推定】因子分析の気持ちを理解する【いろんな分析 vol. 1 】#049 #VRアカデミア](https://www.youtube.com/watch?v=ZJfytzsqI1o) | 取得 | 取得 | [字幕精読](../sources/notes/ZJfytzsqI1o.md) |
| 2 | [【相関で情報を圧縮】主成分分析の気持ちを理解する【いろんな分析 vol. 2 】 #051 #VRアカデミア](https://www.youtube.com/watch?v=mMmTHoZKWTI) | 取得 | 取得 | [字幕精読](../sources/notes/mMmTHoZKWTI.md) |
| 3 | [【もう二度と迷わない】因子分析と主成分分析は何が違うの？【いろんな分析 vol. 3 】 #053 #VRアカデミア](https://www.youtube.com/watch?v=M6wCZCv28EQ) | 取得 | 取得 | [字幕精読](../sources/notes/M6wCZCv28EQ.md) |
| 4 | [【偽物の相関を見極めろ！】グラフィカルモデリングで変数の相関関係を把握する【いろんな分析 vol. 4 】 #056 #VRアカデミア](https://www.youtube.com/watch?v=hh_KPDZ1D2Y) | 取得 | 取得 | [字幕精読](../sources/notes/hh_KPDZ1D2Y.md) |
| 5 | [【因果を利用した分析】ベイジアンネットワークで見る変数の因果関係【いろんな分析 vol. 5 】 #060 #VRアカデミア](https://www.youtube.com/watch?v=knCbMFQJXxY) | 取得 | 取得 | [字幕精読](../sources/notes/knCbMFQJXxY.md) |
| 6 | [【潜在変数の関係を探る】構造方程式モデリング - 実応用の豊富な基礎分析なのです【いろんな分析 vol. 6 】 #063 #VRアカデミア](https://www.youtube.com/watch?v=GCuT6NY4ins) | 取得 | 取得 | [字幕精読](../sources/notes/GCuT6NY4ins.md) |
| 7 | [【構造を仮定→本質を推定】階層ベイズモデリング - 具体例とともに紹介。面白い動画はどれ！？【いろんな分析 vol. 7 】 #065 #VRアカデミア](https://www.youtube.com/watch?v=DOnSapmaev4) | 取得 | 取得 | [字幕精読](../sources/notes/DOnSapmaev4.md) |
| 8 | [【質的変数の数値化】数量化I類とその数式 - カテゴリ変数を反応に合わせて数値化する【いろんな分析 vol. 8 】 #071 #VRアカデミア #またの名をカテゴリ変数の回帰分析](https://www.youtube.com/watch?v=ry63Qw5S69k) | 取得 | 取得 | [字幕精読](../sources/notes/ry63Qw5S69k.md) |
| 9 | [【質的変数の数値化】数量化II類とその数式 - 判別分析を利用してカテゴリ変数をベクトル化する技術【いろんな分析 vol. 9 】 #073 #VRアカデミア](https://www.youtube.com/watch?v=gqrrsAxM3r0) | 取得 | 取得 | [字幕精読](../sources/notes/gqrrsAxM3r0.md) |
| 10 | [【数量化理論】数量化III類とその数式 - 反応データからカテゴリ変数をベクトル化する技術【いろんな分析 vol. 10 】 #074 #VRアカデミア](https://www.youtube.com/watch?v=SfUtRvsjcqs) | 取得 | 取得 | [字幕精読](../sources/notes/SfUtRvsjcqs.md) |
| 11 | [【数量化理論】数量化IV類とその数式 - 類似度データからベクトルデータを復元する技術【いろんな分析 vol. 11 】 #075 #VRアカデミア](https://www.youtube.com/watch?v=xSoAy0wXu8s) | 取得 | 取得 | [字幕精読](../sources/notes/xSoAy0wXu8s.md) |

## 2. Deep Learning の世界

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxKXf__soUoAEOrbLAOnVHCP) / 43本 / 字幕精読 43本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【深層学習】ディープラーニングとは関数近似器である【ディープラーニングの世界 vol. 1 】 #050 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=SyWwoMpP_P4) | 取得 | 取得 | [字幕精読](../sources/notes/SyWwoMpP_P4.md) |
| 2 | [【深層学習】学習 - なぜ必要なのか？何をするのか？【ディープラーニングの世界 vol. 2 】 #052 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=RLlTmbyJORM) | 取得 | 取得 | [字幕精読](../sources/notes/RLlTmbyJORM.md) |
| 3 | [【深層学習】関数 - なぜ「深さ」が AI を生み出しているのか？【ディープラーニングの世界 vol. 3 】 #054 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=Mw4j4yPsFtg) | 取得 | 取得 | [字幕精読](../sources/notes/Mw4j4yPsFtg.md) |
| 4 | [【深層学習】全結合層 - それはいちばん大事な部品のお話【ディープラーニングの世界 vol. 4 】 #055 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=FYDJ439Va_Y) | 取得 | 取得 | [字幕精読](../sources/notes/FYDJ439Va_Y.md) |
| 5 | [【深層学習】畳み込み層の本当の意味、あなたは説明できますか？【ディープラーニングの世界 vol. 5 】 #057 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=vU-JfZNBdYU) | 取得 | 取得 | [字幕精読](../sources/notes/vU-JfZNBdYU.md) |
| 6 | [【深層学習】プーリング層 - シンプルだけど大きな役割を担う層【ディープラーニングの世界 vol. 6 】 #058 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=MLixg9K6oeU) | 取得 | 取得 | [字幕精読](../sources/notes/MLixg9K6oeU.md) |
| 7 | [【深層学習】CNN 実装してみた【ディープラーニングの世界 vol. 7 】 #059 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=GsofrxoAsow) | 取得 | 取得 | [字幕精読](../sources/notes/GsofrxoAsow.md) |
| 8 | [【深層学習】RNN の意味を徹底解説！【ディープラーニングの世界 vol. 8 】 #062 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=NJdrYvYgaPM) | 取得 | 取得 | [字幕精読](../sources/notes/NJdrYvYgaPM.md) |
| 9 | [【深層学習】RNN の3通りの使い方 - RNN の混乱ポイントを倒す！【ディープラーニングの世界 vol. 9 】 #064 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=IcCIu5Gx6uA) | 取得 | 取得 | [字幕精読](../sources/notes/IcCIu5Gx6uA.md) |
| 10 | [【深層学習】GRU - RNN に記憶をもたせる試みその1【ディープラーニングの世界 vol. 10 】 #066 #VRアカデミア #DeepLearning #GatedRecurrentUnit](https://www.youtube.com/watch?v=K8ktkhAEuLM) | 取得 | 取得 | [字幕精読](../sources/notes/K8ktkhAEuLM.md) |
| 11 | [【深層学習】LSTM - RNN に記憶をもたせる試みその2【ディープラーニングの世界 vol. 11 】 #067 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=oxygME2UBFc) | 取得 | 取得 | [字幕精読](../sources/notes/oxygME2UBFc.md) |
| 12 | [【深層学習】bi-LSTM - 前後の文脈を利用する Recurrent layer【ディープラーニングの世界 vol. 12 】 #070 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=O1PCh_aaprE) | 取得 | 取得 | [字幕精読](../sources/notes/O1PCh_aaprE.md) |
| 13 | [【深層学習】CNN紹介 "LeNet" 1990年代に活躍したCNN【ディープラーニングの世界 vol. 13 】 #076 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=-tWolA2WvFI) | 取得 | 取得 | [字幕精読](../sources/notes/-tWolA2WvFI.md) |
| 14 | [【深層学習】CNN紹介 "AlexNet" 2012年に登場し、画像処理に革命を起こしたモデル【ディープラーニングの世界 vol. 14 】 #077 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=KebUnMbOGU8) | 取得 | 取得 | [字幕精読](../sources/notes/KebUnMbOGU8.md) |
| 15 | [【深層学習】CNN紹介 "GoogLeNet" ILSVRC2014をInceptionで制したモデル【ディープラーニングの世界 vol. 15】#078 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=p-SflGf3m2Y) | 取得 | 取得 | [字幕精読](../sources/notes/p-SflGf3m2Y.md) |
| 16 | [【深層学習】 CNN 紹介 "VGGNet" シンプルで強い転移学習の味方【ディープラーニングの世界 vol. 16】#079 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=IANRZujgLT8) | 取得 | 取得 | [字幕精読](../sources/notes/IANRZujgLT8.md) |
| 17 | [【深層学習】 CNN 紹介 "ResNet" 言わずとしれた CNN の標準技術が登場！【ディープラーニングの世界 vol. 17】#080 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=WslQrSO94qE) | 取得 | 取得 | [字幕精読](../sources/notes/WslQrSO94qE.md) |
| 18 | [【深層学習】 CNN 紹介 "Xception" 大胆仮説でパラメタ削減と汎化を達成【ディープラーニングの世界 vol. 18】#081 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=9KOb-_oy45g) | 取得 | 取得 | [字幕精読](../sources/notes/9KOb-_oy45g.md) |
| 19 | [【深層学習】SENet - 「圧縮興奮機構」による性能向上【ディープラーニングの世界 vol. 19】#082 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=vDL3Ivtef0U) | 取得 | 取得 | [字幕精読](../sources/notes/vDL3Ivtef0U.md) |
| 20 | [【深層学習】RNNLM - 自然言語処理に革命を起こした RNN について【ディープラーニングの世界 vol. 20】#087 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=__-vWa8jyVc) | 取得 | 取得 | [字幕精読](../sources/notes/__-vWa8jyVc.md) |
| 21 | [【深層学習】word2vec - 単語の意味を機械が理解する仕組み【ディープラーニングの世界 vol. 21】#089 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=0CXCqxQAKKQ) | 取得 | 取得 | [字幕精読](../sources/notes/0CXCqxQAKKQ.md) |
| 22 | [【深層学習】word2vec の数理 - なぜ単語の計算が可能なのか【ディープラーニングの世界 vol. 22】#090 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=jlmt4nY0-o0) | 取得 | 取得 | [字幕精読](../sources/notes/jlmt4nY0-o0.md) |
| 23 | [【深層学習】doc2vec - 文章の意味を機械が理解する仕組み【ディープラーニングの世界 vol. 23】#093 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=lJocgM6Pa18) | 取得 | 取得 | [字幕精読](../sources/notes/lJocgM6Pa18.md) |
| 24 | [【深層学習】Attention - 全領域に応用され最高精度を叩き出す注意機構の仕組み【ディープラーニングの世界 vol. 24】#095 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=bPdyuIebXWM) | 取得 | 取得 | [字幕精読](../sources/notes/bPdyuIebXWM.md) |
| 25 | [【深層学習】fasttext - 単語の内部構造を利用した版 word2vec 【ディープラーニングの世界 vol. 25】#097 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=3YUq_wTOo68) | 取得 | 取得 | [字幕精読](../sources/notes/3YUq_wTOo68.md) |
| 26 | [【深層学習】GNMT - Google翻訳の中身を解説！(2016)【ディープラーニングの世界 vol. 26】#103 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=AByKltWQMl8) | 取得 | 取得 | [字幕精読](../sources/notes/AByKltWQMl8.md) |
| 27 | [【深層学習】SCDV - 文章ベクトルをソフトクラスタとスパース化で精度アップ！【ディープラーニングの世界 vol. 27】#104 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=gnnnB3gd_0U) | 取得 | 取得 | [字幕精読](../sources/notes/gnnnB3gd_0U.md) |
| 28 | [【深層学習】Transformer - Multi-Head Attentionを理解してやろうじゃないの【ディープラーニングの世界vol.28】#106 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=50XvMaWhiTY) | 取得 | 取得 | [字幕精読](../sources/notes/50XvMaWhiTY.md) |
| 29 | [【深層学習】忙しい人のための Transformer と Multi-Head Attention【ディープラーニングの世界 vol.29 】#107 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=FFoLqib6u-0) | 取得 | 取得 | [字幕精読](../sources/notes/FFoLqib6u-0.md) |
| 30 | [【深層学習】ELMo - 複数粒度の文脈情報を持つ単語ベクトルで広範囲のタスク性能改善【ディープラーニングの世界vol.30】#108 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=hMrOcH5dcGM) | 取得 | 取得 | [字幕精読](../sources/notes/hMrOcH5dcGM.md) |
| 31 | [【深層学習】GPT - 伝説の始まり。事前学習とファインチューニングによるパラダイムシフト【ディープラーニングの世界vol.31】#109 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=wDXPXgn5hX4) | 取得 | 取得 | [字幕精読](../sources/notes/wDXPXgn5hX4.md) |
| 32 | [【深層学習】BERT - 実務家必修。実務で超応用されまくっている自然言語処理モデル【ディープラーニングの世界vol.32】#110 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=IaTCGRL41_k) | 取得 | 取得 | [字幕精読](../sources/notes/IaTCGRL41_k.md) |
| 33 | [【深層学習】GPT-2 - 大規模言語モデルの可能性を見せ、社会もざわつかせたモデルの仕組み【ディープラーニングの世界vol.33】#113 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=3BUk7mtf10M) | 取得 | 取得 | [字幕精読](../sources/notes/3BUk7mtf10M.md) |
| 34 | [【深層学習】XLNet 前編 - BERT の事前学習を工夫して強くなりました【ディープラーニングの世界vol.34-1】#114 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=AhEb8kICwIQ) | 取得 | 取得 | [字幕精読](../sources/notes/AhEb8kICwIQ.md) |
| 35 | [【深層学習】XLNet 後編 - 事前学習と推論時のモデルの違いを押さえよう【ディープラーニングの世界vol.34-2】#115 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=tG-WI9qMluE) | 取得 | 取得 | [字幕精読](../sources/notes/tG-WI9qMluE.md) |
| 36 | [【深層学習】RoBERTa - データと学習方法だけで XLNet を超えたモデル【ディープラーニングの世界vol.35】#118 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=T7nbrIJtYlE) | 取得 | 取得 | [字幕精読](../sources/notes/T7nbrIJtYlE.md) |
| 37 | [【深層学習】ALBERT - BERT の軽量版！Multi-Head Attention の新たな可能性【ディープラーニングの世界vol.36】#119 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=du-hz9SVjj8) | 取得 | 取得 | [字幕精読](../sources/notes/du-hz9SVjj8.md) |
| 38 | [【深層学習】T5 - 入出力をテキストにする Transformer の新利用法【ディープラーニングの世界vol.37】#122 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=-x08lNz3Qfo) | 取得 | 取得 | [字幕精読](../sources/notes/-x08lNz3Qfo.md) |
| 39 | [【深層学習】Scaling Law - 大きい Transformer は強い【ディープラーニングの世界vol.38】#123 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=n1QYofU3_hY) | 取得 | 取得 | [字幕精読](../sources/notes/n1QYofU3_hY.md) |
| 40 | [【深層学習】GPT-3 ①-1 モデルと Sparse Transformer について【ディープラーニングの世界vol.39】#124 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=CBZWzQVcXE4) | 取得 | 取得 | [字幕精読](../sources/notes/CBZWzQVcXE4.md) |
| 41 | [【深層学習】GPT-3 ①-2 追加学習なしでタスクに対応する仕組み【ディープラーニングの世界vol.39-2】#125 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=hMQG-oF9pgw) | 取得 | 取得 | [字幕精読](../sources/notes/hMQG-oF9pgw.md) |
| 42 | [【深層学習】GPT-3 ② 限界と今後の研究テーマ【ディープラーニングの世界vol.40】#126 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=-rI5n5M8oSg) | 取得 | 取得 | [字幕精読](../sources/notes/-rI5n5M8oSg.md) |
| 43 | [【深層学習】GPT-3 ③ 社会的影響編 - AIを誤用しないために【ディープラーニングの世界vol.41】#127 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=szY-gk3ANdU) | 取得 | 取得 | [字幕精読](../sources/notes/szY-gk3ANdU.md) |

## 3. 数量化理論

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxLWGdDoO02yntwGaVJHR5oq) / 14本 / 字幕精読 14本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【質的変数の数値化】数量化I類とその数式 - カテゴリ変数を反応に合わせて数値化する【いろんな分析 vol. 8 】 #071 #VRアカデミア #またの名をカテゴリ変数の回帰分析](https://www.youtube.com/watch?v=ry63Qw5S69k) | 取得 | 取得 | [字幕精読](../sources/notes/ry63Qw5S69k.md) |
| 2 | [【質的変数の数値化】数量化II類とその数式 - 判別分析を利用してカテゴリ変数をベクトル化する技術【いろんな分析 vol. 9 】 #073 #VRアカデミア](https://www.youtube.com/watch?v=gqrrsAxM3r0) | 取得 | 取得 | [字幕精読](../sources/notes/gqrrsAxM3r0.md) |
| 3 | [【数量化理論】数量化III類とその数式 - 反応データからカテゴリ変数をベクトル化する技術【いろんな分析 vol. 10 】 #074 #VRアカデミア](https://www.youtube.com/watch?v=SfUtRvsjcqs) | 取得 | 取得 | [字幕精読](../sources/notes/SfUtRvsjcqs.md) |
| 4 | [【数量化理論】数量化IV類とその数式 - 類似度データからベクトルデータを復元する技術【いろんな分析 vol. 11 】 #075 #VRアカデミア](https://www.youtube.com/watch?v=xSoAy0wXu8s) | 取得 | 取得 | [字幕精読](../sources/notes/xSoAy0wXu8s.md) |
| 5 | [【ラグランジュの未定乗数法】あの計算の意味、説明できますか？【幾何的イメージも解説】#094 #VRアカデミア](https://www.youtube.com/watch?v=2-E4XiHQEcM) | 取得 | 取得 | [字幕精読](../sources/notes/2-E4XiHQEcM.md) |
| 6 | [【数量化II類の数理①】データの行列表現と共分散計算【数量化理論 - 数理編 vol. 1】 #099 #VRアカデミア](https://www.youtube.com/watch?v=7gy5jplHExI) | 取得 | 取得 | [字幕精読](../sources/notes/7gy5jplHExI.md) |
| 7 | [【数量化II類の数理②】実践！ Lagrange の未定乗数法と固有値・固有ベクトル【数量化理論 - 数理編 vol. 2】 #100 #VRアカデミア](https://www.youtube.com/watch?v=XjirFbccIkQ) | 取得 | 取得 | [字幕精読](../sources/notes/XjirFbccIkQ.md) |
| 8 | [【数量化II類の数理③】対称行列を直交行列で対角化する←どういう意味？【数量化理論 - 数理編 vol. 3】 #101 #VRアカデミア](https://www.youtube.com/watch?v=aXx9LScCHzY) | 取得 | 取得 | [字幕精読](../sources/notes/aXx9LScCHzY.md) |
| 9 | [【数量化II類の数理④】謎の固有値問題は正規化後の比率最大化なのだ【数量化理論 - 数理編 vol. 4】 #102 #VRアカデミア](https://www.youtube.com/watch?v=GCPEMJe6epY) | 取得 | 取得 | [字幕精読](../sources/notes/GCPEMJe6epY.md) |
| 10 | [【数量化III類の数理①】相関係数を選好行列から計算する - 線形代数の演舞！【数量化理論 - 数理編 vol. 5】 #116 #VRアカデミア](https://www.youtube.com/watch?v=49-dUOnzyTo) | 取得 | 取得 | [字幕精読](../sources/notes/49-dUOnzyTo.md) |
| 11 | [【数量化III類の数理②】Lagrange の未定乗数法による最適化【数量化理論 - 数理編 vol. 6】 #117 #VRアカデミア](https://www.youtube.com/watch?v=Adm9vv61mjg) | 取得 | 取得 | [字幕精読](../sources/notes/Adm9vv61mjg.md) |
| 12 | [【数量化III類の数理③】特異値分解とはなにか【数量化理論 - 数理編 vol. 7】 #120 #VRアカデミア](https://www.youtube.com/watch?v=dWSdlX8-YMc) | 取得 | 取得 | [字幕精読](../sources/notes/dWSdlX8-YMc.md) |
| 13 | [【数量化III類の数理④】謎の固有値問題は特異値分解による往復移動なのだ【数量化理論 - 数理編 vol. 8】 #121 #VRアカデミア](https://www.youtube.com/watch?v=pAOV6RWt-xM) | 取得 | 取得 | [字幕精読](../sources/notes/pAOV6RWt-xM.md) |
| 14 | [【数量化IV類の数理】対称行列を直交行列で対角化するだけです【数量化理論 - 数理編 vol. 9】 #128 #VRアカデミア](https://www.youtube.com/watch?v=NjS6-tleDX0) | 取得 | 取得 | [字幕精読](../sources/notes/NjS6-tleDX0.md) |

## 4. ベイズ統計

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxIU4Hd1G1UdIVzHpgKfyEnw) / 6本 / 字幕精読 6本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【ベイズ統計その①】条件付き確率と Bayes の定理【時間の流れを意識せよ！】 #VRアカデミア #014](https://www.youtube.com/watch?v=mX_NpDD7wwg) | 取得 | 取得 | [字幕精読](../sources/notes/mX_NpDD7wwg.md) |
| 2 | [【ベイズ統計その②】この推定、もっとももっともらしいってよ…！【最尤推定のお話だよ！】 #VRアカデミア #015](https://www.youtube.com/watch?v=5iSZqYh9wOs) | 取得 | 取得 | [字幕精読](../sources/notes/5iSZqYh9wOs.md) |
| 3 | [【ベイズ統計その③】宇宙一わかりやすいベイズ推定【本気の解説】 #VRアカデミア #016](https://www.youtube.com/watch?v=I3le5FVPcnw) | 取得 | 取得 | [字幕精読](../sources/notes/I3le5FVPcnw.md) |
| 4 | [【ベイズ統計④】ベイズ推定の気持ちと、指数型分布族と、共役事前分布【本気の解説】 #VRアカデミア #017](https://www.youtube.com/watch?v=S9sDKg5hWsk) | 取得 | 取得 | [字幕精読](../sources/notes/S9sDKg5hWsk.md) |
| 5 | [【ベイズ統計⑤】ベイズの定理とベイズ統計の気持ち【ベイズってるー？】 #VRアカデミア #020](https://www.youtube.com/watch?v=dfrZ0cBjPbs) | 取得 | 取得 | [字幕精読](../sources/notes/dfrZ0cBjPbs.md) |
| 6 | [【ベイズ統計⑥】最終回！階層ベイズとMCMC【してやんよ】 #VRアカデミア #021](https://www.youtube.com/watch?v=UjhB_qL0eLY) | 取得 | 取得 | [字幕精読](../sources/notes/UjhB_qL0eLY.md) |

## 5. 自然言語処理シリーズ

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxL4XdCRjUCC0_flR00A6tJR) / 28本 / 字幕精読 28本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【自然言語処理】tf-idf 単語の情報量を加味した類似度分析【Elasticsearch への道①】#084 #VRアカデミア](https://www.youtube.com/watch?v=nsEbfO3U2pY) | 取得 | 取得 | [字幕精読](../sources/notes/nsEbfO3U2pY.md) |
| 2 | [【自然言語処理】BM25 - tf-idfの進化系の実践類似度分析【Elasticsearch への道②】#085 #VRアカデミア](https://www.youtube.com/watch?v=_HSOX0oh2ns) | 取得 | 取得 | [字幕精読](../sources/notes/_HSOX0oh2ns.md) |
| 3 | [【自然言語処理】Elasticsearch 徹底解説 - スコアリングのロジックについて【Elasticsearch への道③】#086 #VRアカデミア](https://www.youtube.com/watch?v=V7WVdlUSOco) | 取得 | 取得 | [字幕精読](../sources/notes/V7WVdlUSOco.md) |
| 4 | [【深層学習】RNNLM - 自然言語処理に革命を起こした RNN について【ディープラーニングの世界 vol. 20】#087 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=__-vWa8jyVc) | 取得 | 取得 | [字幕精読](../sources/notes/__-vWa8jyVc.md) |
| 5 | [【深層学習】word2vec - 単語の意味を機械が理解する仕組み【ディープラーニングの世界 vol. 21】#089 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=0CXCqxQAKKQ) | 取得 | 取得 | [字幕精読](../sources/notes/0CXCqxQAKKQ.md) |
| 6 | [【深層学習】word2vec の数理 - なぜ単語の計算が可能なのか【ディープラーニングの世界 vol. 22】#090 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=jlmt4nY0-o0) | 取得 | 取得 | [字幕精読](../sources/notes/jlmt4nY0-o0.md) |
| 7 | [【深層学習】doc2vec - 文章の意味を機械が理解する仕組み【ディープラーニングの世界 vol. 23】#093 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=lJocgM6Pa18) | 取得 | 取得 | [字幕精読](../sources/notes/lJocgM6Pa18.md) |
| 8 | [【深層学習】Attention - 全領域に応用され最高精度を叩き出す注意機構の仕組み【ディープラーニングの世界 vol. 24】#095 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=bPdyuIebXWM) | 取得 | 取得 | [字幕精読](../sources/notes/bPdyuIebXWM.md) |
| 9 | [【深層学習】fasttext - 単語の内部構造を利用した版 word2vec 【ディープラーニングの世界 vol. 25】#097 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=3YUq_wTOo68) | 取得 | 取得 | [字幕精読](../sources/notes/3YUq_wTOo68.md) |
| 10 | [【深層学習】GNMT - Google翻訳の中身を解説！(2016)【ディープラーニングの世界 vol. 26】#103 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=AByKltWQMl8) | 取得 | 取得 | [字幕精読](../sources/notes/AByKltWQMl8.md) |
| 11 | [【深層学習】SCDV - 文章ベクトルをソフトクラスタとスパース化で精度アップ！【ディープラーニングの世界 vol. 27】#104 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=gnnnB3gd_0U) | 取得 | 取得 | [字幕精読](../sources/notes/gnnnB3gd_0U.md) |
| 12 | [【自然言語処理】BLEU - 定義は？どういう意味？何で利用されてるの？【機械翻訳の評価指標】#105 #VRアカデミア](https://www.youtube.com/watch?v=aZJAizFSTWg) | 取得 | 取得 | [字幕精読](../sources/notes/aZJAizFSTWg.md) |
| 13 | [【深層学習】Transformer - Multi-Head Attentionを理解してやろうじゃないの【ディープラーニングの世界vol.28】#106 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=50XvMaWhiTY) | 取得 | 取得 | [字幕精読](../sources/notes/50XvMaWhiTY.md) |
| 14 | [【深層学習】忙しい人のための Transformer と Multi-Head Attention【ディープラーニングの世界 vol.29 】#107 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=FFoLqib6u-0) | 取得 | 取得 | [字幕精読](../sources/notes/FFoLqib6u-0.md) |
| 15 | [【深層学習】ELMo - 複数粒度の文脈情報を持つ単語ベクトルで広範囲のタスク性能改善【ディープラーニングの世界vol.30】#108 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=hMrOcH5dcGM) | 取得 | 取得 | [字幕精読](../sources/notes/hMrOcH5dcGM.md) |
| 16 | [【深層学習】GPT - 伝説の始まり。事前学習とファインチューニングによるパラダイムシフト【ディープラーニングの世界vol.31】#109 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=wDXPXgn5hX4) | 取得 | 取得 | [字幕精読](../sources/notes/wDXPXgn5hX4.md) |
| 17 | [【深層学習】BERT - 実務家必修。実務で超応用されまくっている自然言語処理モデル【ディープラーニングの世界vol.32】#110 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=IaTCGRL41_k) | 取得 | 取得 | [字幕精読](../sources/notes/IaTCGRL41_k.md) |
| 18 | [【深層学習】GPT-2 - 大規模言語モデルの可能性を見せ、社会もざわつかせたモデルの仕組み【ディープラーニングの世界vol.33】#113 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=3BUk7mtf10M) | 取得 | 取得 | [字幕精読](../sources/notes/3BUk7mtf10M.md) |
| 19 | [【深層学習】XLNet 前編 - BERT の事前学習を工夫して強くなりました【ディープラーニングの世界vol.34-1】#114 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=AhEb8kICwIQ) | 取得 | 取得 | [字幕精読](../sources/notes/AhEb8kICwIQ.md) |
| 20 | [【深層学習】XLNet 後編 - 事前学習と推論時のモデルの違いを押さえよう【ディープラーニングの世界vol.34-2】#115 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=tG-WI9qMluE) | 取得 | 取得 | [字幕精読](../sources/notes/tG-WI9qMluE.md) |
| 21 | [【深層学習】RoBERTa - データと学習方法だけで XLNet を超えたモデル【ディープラーニングの世界vol.35】#118 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=T7nbrIJtYlE) | 取得 | 取得 | [字幕精読](../sources/notes/T7nbrIJtYlE.md) |
| 22 | [【深層学習】ALBERT - BERT の軽量版！Multi-Head Attention の新たな可能性【ディープラーニングの世界vol.36】#119 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=du-hz9SVjj8) | 取得 | 取得 | [字幕精読](../sources/notes/du-hz9SVjj8.md) |
| 23 | [【深層学習】T5 - 入出力をテキストにする Transformer の新利用法【ディープラーニングの世界vol.37】#122 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=-x08lNz3Qfo) | 取得 | 取得 | [字幕精読](../sources/notes/-x08lNz3Qfo.md) |
| 24 | [【深層学習】Scaling Law - 大きい Transformer は強い【ディープラーニングの世界vol.38】#123 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=n1QYofU3_hY) | 取得 | 取得 | [字幕精読](../sources/notes/n1QYofU3_hY.md) |
| 25 | [【深層学習】GPT-3 ①-1 モデルと Sparse Transformer について【ディープラーニングの世界vol.39】#124 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=CBZWzQVcXE4) | 取得 | 取得 | [字幕精読](../sources/notes/CBZWzQVcXE4.md) |
| 26 | [【深層学習】GPT-3 ①-2 追加学習なしでタスクに対応する仕組み【ディープラーニングの世界vol.39-2】#125 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=hMQG-oF9pgw) | 取得 | 取得 | [字幕精読](../sources/notes/hMQG-oF9pgw.md) |
| 27 | [【深層学習】GPT-3 ② 限界と今後の研究テーマ【ディープラーニングの世界vol.40】#126 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=-rI5n5M8oSg) | 取得 | 取得 | [字幕精読](../sources/notes/-rI5n5M8oSg.md) |
| 28 | [【深層学習】GPT-3 ③ 社会的影響編 - AIを誤用しないために【ディープラーニングの世界vol.41】#127 #VRアカデミア #DeepLearning](https://www.youtube.com/watch?v=szY-gk3ANdU) | 取得 | 取得 | [字幕精読](../sources/notes/szY-gk3ANdU.md) |

## 6. 確率微分方程式

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxIhf-iRKYTVOSXPqDGgfRFP) / 9本 / 字幕精読 9本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【ブラックショールズ方程式への道①】ランダムウォークとブラウン運動【確率微分方程式の基礎】 #VRアカデミア #039](https://www.youtube.com/watch?v=NE1W0wJH8q8) | 取得 | 取得 | [字幕精読](../sources/notes/NE1W0wJH8q8.md) |
| 2 | [【ブラックショールズ方程式への道②】確率微分方程式と微分方程式との本質的な差異【確率微分方程式の基礎】 #VRアカデミア #040](https://www.youtube.com/watch?v=3rtFlKhGj3c) | 取得 | 取得 | [字幕精読](../sources/notes/3rtFlKhGj3c.md) |
| 3 | [【ブラックショールズ方程式への道③】伊藤積分【確率微分方程式の基礎】 #VRアカデミア #041](https://www.youtube.com/watch?v=X2f1VsGCdDE) | 取得 | 取得 | [字幕精読](../sources/notes/X2f1VsGCdDE.md) |
| 4 | [【ブラックショールズ方程式への道④】伊藤の公式【確率微分方程式の基礎】 #VRアカデミア #042](https://www.youtube.com/watch?v=mrExmReKrcM) | 取得 | 取得 | [字幕精読](../sources/notes/mrExmReKrcM.md) |
| 5 | [【ブラックショールズ方程式への道⑤】ブラック=ショールズ方程式の導出【確率微分方程式の基礎】 #VRアカデミア #043](https://www.youtube.com/watch?v=HHOyFzn6NZ0) | 取得 | 取得 | [字幕精読](../sources/notes/HHOyFzn6NZ0.md) |
| 6 | [【ブラックショールズ方程式への道⑤-2】ブラック=ショールズ方程式の解法【確率微分方程式の基礎】 #VRアカデミア #044](https://www.youtube.com/watch?v=CFrochh5UOg) | 取得 | 取得 | [字幕精読](../sources/notes/CFrochh5UOg.md) |
| 7 | [【ブラックショールズ方程式への道⑥】伊藤の公式のこころを理解する【確率微分方程式の基礎】#VRアカデミア #045](https://www.youtube.com/watch?v=H1UmUtppWg8) | 取得 | 取得 | [字幕精読](../sources/notes/H1UmUtppWg8.md) |
| 8 | [【ブラックショールズ方程式への道⑦】Dive into 伊藤積分【確率微分方程式の基礎】#VRアカデミア #047](https://www.youtube.com/watch?v=PrYPWD8nEmI) | 取得 | 取得 | [字幕精読](../sources/notes/PrYPWD8nEmI.md) |
| 9 | [【ブラックショールズ方程式への道⑦-2】さいごの伊藤積分【確率微分方程式の基礎】#VRアカデミア #048](https://www.youtube.com/watch?v=_XwVB11x034) | 取得 | 取得 | [字幕精読](../sources/notes/_XwVB11x034.md) |

## 7. 時系列分析

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxJV9Az0hJs0Ralu2N81mO8R) / 5本 / 字幕精読 5本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【時系列分析①】漸化式と線型代数その1【特性方程式の謎を解く！】 #VRアカデミア #023](https://www.youtube.com/watch?v=d0EGcXZlpJ4) | 取得 | 取得 | [字幕精読](../sources/notes/d0EGcXZlpJ4.md) |
| 2 | [【時系列分析②】漸化式と線型代数その2  ~固有値、固有ベクトル、対角化を攻略！~【めざせ線型代数マスター！】 #VRアカデミア #024](https://www.youtube.com/watch?v=P_204LIcsFk) | 取得 | 取得 | [字幕精読](../sources/notes/P_204LIcsFk.md) |
| 3 | [【時系列分析③】ARMA過程と誤差項の意味【ついに時系列の始まり！】 #VRアカデミア #033](https://www.youtube.com/watch?v=Ja7OZzu1s7w) | 取得 | 取得 | [字幕精読](../sources/notes/Ja7OZzu1s7w.md) |
| 4 | [【時系列分析④】VAR過程と因果について【Granger 因果検定】 #VRアカデミア #036](https://www.youtube.com/watch?v=fTql4nO8Dnw) | 取得 | 取得 | [字幕精読](../sources/notes/fTql4nO8Dnw.md) |
| 5 | [【時系列分析⑤】インパルス応答関数を用いて時系列データの関係を定量的に求める #VRアカデミア #038](https://www.youtube.com/watch?v=e3bcZQzSuIc) | 取得 | 取得 | [字幕精読](../sources/notes/e3bcZQzSuIc.md) |

## 8. 線型代数つまみぐい

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxKW4fdRvBu3P3cMPpxSXEu1) / 15本 / 字幕精読 15本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【時系列分析①】漸化式と線型代数その1【特性方程式の謎を解く！】 #VRアカデミア #023](https://www.youtube.com/watch?v=d0EGcXZlpJ4) | 取得 | 取得 | [字幕精読](../sources/notes/d0EGcXZlpJ4.md) |
| 2 | [【時系列分析②】漸化式と線型代数その2  ~固有値、固有ベクトル、対角化を攻略！~【めざせ線型代数マスター！】 #VRアカデミア #024](https://www.youtube.com/watch?v=P_204LIcsFk) | 取得 | 取得 | [字幕精読](../sources/notes/P_204LIcsFk.md) |
| 3 | [【数量化II類の数理①】データの行列表現と共分散計算【数量化理論 - 数理編 vol. 1】 #099 #VRアカデミア](https://www.youtube.com/watch?v=7gy5jplHExI) | 取得 | 取得 | [字幕精読](../sources/notes/7gy5jplHExI.md) |
| 4 | [【数量化II類の数理②】実践！ Lagrange の未定乗数法と固有値・固有ベクトル【数量化理論 - 数理編 vol. 2】 #100 #VRアカデミア](https://www.youtube.com/watch?v=XjirFbccIkQ) | 取得 | 取得 | [字幕精読](../sources/notes/XjirFbccIkQ.md) |
| 5 | [【数量化II類の数理③】対称行列を直交行列で対角化する←どういう意味？【数量化理論 - 数理編 vol. 3】 #101 #VRアカデミア](https://www.youtube.com/watch?v=aXx9LScCHzY) | 取得 | 取得 | [字幕精読](../sources/notes/aXx9LScCHzY.md) |
| 6 | [【数量化II類の数理④】謎の固有値問題は正規化後の比率最大化なのだ【数量化理論 - 数理編 vol. 4】 #102 #VRアカデミア](https://www.youtube.com/watch?v=GCPEMJe6epY) | 取得 | 取得 | [字幕精読](../sources/notes/GCPEMJe6epY.md) |
| 7 | [【行列の積の意味】行列とベクトルの積は電車の乗り継ぎ【行列②行列とベクトルの積】 #131 #VRアカデミア #線型代数入門](https://www.youtube.com/watch?v=xM_fYlreWCU) | 取得 | 取得 | [字幕精読](../sources/notes/xM_fYlreWCU.md) |
| 8 | [【Axは内積なのだ】Deep Learning や数理統計の観点【行列③行列とベクトルの積と内積】 #132 #VRアカデミア #線型代数入門](https://www.youtube.com/watch?v=eZWh8jMSlZM) | 取得 | 取得 | [字幕精読](../sources/notes/eZWh8jMSlZM.md) |
| 9 | [【逆行列①攻略！】逆行列は縦ベクトルを1に戻すんです【行列④逆行列の基本公式】 #133 #VRアカデミア #線型代数入門](https://www.youtube.com/watch?v=Sw9ph4465dg) | 取得 | 取得 | [字幕精読](../sources/notes/Sw9ph4465dg.md) |
| 10 | [【逆行列②】逆行列は成分抽出なのです【行列⑤逆行列の真髄】 #134 #VRアカデミア #線型代数入門](https://www.youtube.com/watch?v=5dJAh9EzpV0) | 取得 | 取得 | [字幕精読](../sources/notes/5dJAh9EzpV0.md) |
| 11 | [【対角化①】対角化は変換の表現技法なのです【行列⑥対角化】 #135 #VRアカデミア #線型代数入門](https://www.youtube.com/watch?v=2FHmdkEl-jQ) | 取得 | 取得 | [字幕精読](../sources/notes/2FHmdkEl-jQ.md) |
| 12 | [【対角化②】Aはpiをλi倍するのです - 哲学の次は計算を学ぼう【行列⑦対角化】 #136 #VRアカデミア #線型代数入門](https://www.youtube.com/watch?v=G_5qattH6Bw) | 取得 | 取得 | [字幕精読](../sources/notes/G_5qattH6Bw.md) |
| 13 | [【線形代数シリーズ開始！】行列の理解はまずここから！【行列①単位ベクトルの行き先】 #130 #VRアカデミア #線型代数入門](https://www.youtube.com/watch?v=wVipLySksnE) | 取得 | 取得 | [字幕精読](../sources/notes/wVipLySksnE.md) |
| 14 | [【対称行列の対角化⑥】準備はできた！数式の意味を正面から捉える！【行列19対称行列の対角化の数式④】 #160 #VRアカデミア #線型代数入門](https://www.youtube.com/watch?v=F1UcwlLfcfk) | 取得 | 取得 | [字幕精読](../sources/notes/F1UcwlLfcfk.md) |
| 15 | [【線形代数】対称行列の直交行列での対角化の証明 - 2次関数を直交した奴らに分解するよ。幾何と代数と解析全部登場！【行列22証明】 #169 #VRアカデミア #線型代数入門](https://www.youtube.com/watch?v=sLAmM48R20k) | 取得 | 取得 | [字幕精読](../sources/notes/sLAmM48R20k.md) |

## 9. 強化学習の探検

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxI1OywfnxXCDTWGtYL2NxJR) / 43本 / 字幕精読 43本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【強化学習】強化学習は行動選択の科学である【広大な分野だけどコアはこれ！】RL vol. 1 #151 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=jwHVLrtkt5w) | 取得 | 取得 | [字幕精読](../sources/notes/jwHVLrtkt5w.md) |
| 2 | [【強化学習】教師あり学習とは何が同じで何が違う？【実は共通点も多い！】RL vol. 2 #152 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=7ACqHSZwI5M) | 取得 | 取得 | [字幕精読](../sources/notes/7ACqHSZwI5M.md) |
| 3 | [【強化学習】全体像を見据えておこう【2つのループが特徴】RL vol. 3 #153 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=_DX4HoyjnNU) | 取得 | 取得 | [字幕精読](../sources/notes/_DX4HoyjnNU.md) |
| 4 | [【強化学習】マルコフ決定過程 - 強化学習の問題設定を決めてくれるやつ【5つのうち大事なのは2つ！】RL vol. 4 #155 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=R8CyNE8Vgg4) | 取得 | 取得 | [字幕精読](../sources/notes/R8CyNE8Vgg4.md) |
| 5 | [【強化学習】方策 - 行動選択の担い手【こいつを学習します】RL vol. 5 #157 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=Rlkc50IVK-w) | 取得 | 取得 | [字幕精読](../sources/notes/Rlkc50IVK-w.md) |
| 6 | [【強化学習】収益 - 「期待」「割引」収益ってなんだ！？【こいつを最大化します】RL vol. 6 #159 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=kpviydgB2KQ) | 取得 | 取得 | [字幕精読](../sources/notes/kpviydgB2KQ.md) |
| 7 | [【強化学習】価値関数 - 最適化の主役はこいつ！【価値関数を通して収益最大化】RL vol. 7 #161 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=SI6CfIzEMF8) | 取得 | 取得 | [字幕精読](../sources/notes/SI6CfIzEMF8.md) |
| 8 | [【強化学習】GPIと構造図 - 4つの対象の関係を図示して混乱と決別する！【強化学習は、探索と学習のループ】RL vol. 8 #164 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=vvtURKlaVos) | 取得 | 取得 | [字幕精読](../sources/notes/vvtURKlaVos.md) |
| 9 | [【強化学習】ベルマン期待方程式 - 2手先を読んで価値を算出【強化学習の基礎方程式】RL vol. 9 #166 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=7nRgyYjMpas) | 取得 | 取得 | [字幕精読](../sources/notes/7nRgyYjMpas.md) |
| 10 | [【強化学習】ベルマン最適方程式 - 最適方策は収益が最大なのだ【強化学習の基礎方程式②】RL vol. 10 #168 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=BWcXCecwLcI) | 取得 | 取得 | [字幕精読](../sources/notes/BWcXCecwLcI.md) |
| 11 | [【強化学習】方策反復法 - 方策評価と方策更新の繰り返しで最適方策を見つけよう！【GPIの元ネタ】RL vol. 11 #170 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=iMqByZlwHvA) | 取得 | 取得 | [字幕精読](../sources/notes/iMqByZlwHvA.md) |
| 12 | [【強化学習】価値反復法 - いきなり最適方策を推定！【GPIの元ネタ】RL vol. 12 #172 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=BYh4uwRgNnk) | 取得 | 取得 | [字幕精読](../sources/notes/BYh4uwRgNnk.md) |
| 13 | [【強化学習】TD法 - 期待と不安が交じるベルマン作用素のデータ近似【強化学習の基礎アルゴリズム】RL vol. 13 #174 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=Mv62VMRczUo) | 取得 | 取得 | [字幕精読](../sources/notes/Mv62VMRczUo.md) |
| 14 | [【強化学習】Q学習 - データを用いて最適方策を学習【強化学習の基礎アルゴリズム】RL vol. 14 #176 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=JPt5JYmcngc) | 取得 | 取得 | [字幕精読](../sources/notes/JPt5JYmcngc.md) |
| 15 | [【強化学習】SARSA - こいつもデータを用いて最適方策を学習！【強化学習の基礎アルゴリズム】RL vol. 15 #178 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=K69r80Ih544) | 取得 | 取得 | [字幕精読](../sources/notes/K69r80Ih544.md) |
| 16 | [【強化学習】On-policy と Off-policy - 実は定義が曖昧な概念【強化学習の基礎概念】RL vol. 16 #180 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=iRhxxRB_TKI) | 取得 | 取得 | [字幕精読](../sources/notes/iRhxxRB_TKI.md) |
| 17 | [【強化学習】n-step TD 法 - 一番使われる基礎的手法だよ【強化学習の基礎アルゴリズム】RL vol. 17 #182 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=oHm0eNd1yvE) | 取得 | 取得 | [字幕精読](../sources/notes/oHm0eNd1yvE.md) |
| 18 | [【強化学習】TD(λ) - 短期と長期の目線の合せ技。【強化学習の基礎アルゴリズム】RL vol. 18 #185 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=TfoOugDRajM) | 取得 | 取得 | [字幕精読](../sources/notes/TfoOugDRajM.md) |
| 19 | [【強化学習】後方観測TD(λ) と eligibility trace【強化学習の基礎アルゴリズム】RL vol. 19 #187 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=uvxmmIWnJS4) | 取得 | 取得 | [字幕精読](../sources/notes/uvxmmIWnJS4.md) |
| 20 | [【強化学習】eligibility trace - 前方から後方観測へ！【強化学習の基礎アルゴリズム】RL vol. 20-1 #188 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=E1r0vkv4lkk) | 取得 | 取得 | [字幕精読](../sources/notes/E1r0vkv4lkk.md) |
| 21 | [【強化学習】eligibility trace 後半 - 数式徹底解説！【強化学習の基礎アルゴリズム】RL vol. 20-2 #188 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=LdL3UrYSDLw) | 取得 | 取得 | [字幕精読](../sources/notes/LdL3UrYSDLw.md) |
| 22 | [【強化学習】忙しい人のための eligibility trace RTA【強化学習の基礎アルゴリズム】RL vol. 21 #190 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=qyzfDt84OWM) | 取得 | 取得 | [字幕精読](../sources/notes/qyzfDt84OWM.md) |
| 23 | [【強化学習】深層強化学習入門 - 全体像を見ていこう！【いざ深層強化学習】RL vol. 22 #193 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=2k5y3blCMbw) | 取得 | 取得 | [字幕精読](../sources/notes/2k5y3blCMbw.md) |
| 24 | [【強化学習】Policy Gradient - なぜ？　のギモンに答える概要編！【方策勾配法①】RL vol. 23 #195 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=qyWev-rj5gg) | 取得 | 取得 | [字幕精読](../sources/notes/qyWev-rj5gg.md) |
| 25 | [【強化学習】Policy Gradient - 証明！　混乱の原因と証明との向き合い方【方策勾配法②】RL vol. 24-1 #197 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=-IRybgttzMo) | 取得 | 取得 | [字幕精読](../sources/notes/-IRybgttzMo.md) |
| 26 | [【強化学習】Policy Gradient - ガチ勢向け証明 for 無限の場合【方策勾配法③】RL vol. 24-2 #198 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=0KzrjmlJ42A) | 取得 | 取得 | [字幕精読](../sources/notes/0KzrjmlJ42A.md) |
| 27 | [【強化学習】REINFORCE - 【方策勾配法④】RL vol. 25 #200 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=H_cx9IZseK0) | 取得 | 取得 | [字幕精読](../sources/notes/H_cx9IZseK0.md) |
| 28 | [【強化学習】Actor-Critic - 行動者と評価者を同時に学習！【方策勾配法⑤】RL vol. 26 #202 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=JjSlfur0GvI) | 取得 | 取得 | [字幕精読](../sources/notes/JjSlfur0GvI.md) |
| 29 | [【強化学習】Actor-Critic と eligibility trace【方策勾配法⑥】RL vol. 27 #206 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=pXJigtsFiaA) | 取得 | 取得 | [字幕精読](../sources/notes/pXJigtsFiaA.md) |
| 30 | [【強化学習】DQN - 深層強化学習時代の到来を告げる超すごいモデル！【Atari 攻略①】RL vol. 28 #210 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=hE2A-IxHWc4) | 取得 | 取得 | [字幕精読](../sources/notes/hE2A-IxHWc4.md) |
| 31 | [【強化学習】決定論的方策勾配定理 - 連続な場合も勾配が計算できるよ！【深層強化学習】RL vol. 29-1 #211 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=tqvOn1JZRXM) | 取得 | 取得 | [字幕精読](../sources/notes/tqvOn1JZRXM.md) |
| 32 | [【強化学習】決定論的方策勾配定理の証明 - 一度は見てね！　気合で計算！！【深層強化学習】RL vol. 29-2 #215 #VRアカデミア #ReinforcementLearning215](https://www.youtube.com/watch?v=5SgBrP4UYgQ) | 取得 | 取得 | [字幕精読](../sources/notes/5SgBrP4UYgQ.md) |
| 33 | [【強化学習】TRPO - 近似誤差と戦う！　KL divergence で更新幅を制限【深層強化学習】RL vol. 30 #218 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=1pw0Fgu7y60) | 取得 | 取得 | [字幕精読](../sources/notes/1pw0Fgu7y60.md) |
| 34 | [【強化学習】DDPG - ロボット学習攻略の先駆け ← DPG x DQN【深層強化学習】RL vol. 31 #220 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=S1oZmLAvDVI) | 取得 | 取得 | [字幕精読](../sources/notes/S1oZmLAvDVI.md) |
| 35 | [【強化学習】Double DQN - 過大評価バイアスに対処して学習を安定化！【深層強化学習】RL vol. 32 #223 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=XpP2VllJhBM) | 取得 | 取得 | [字幕精読](../sources/notes/XpP2VllJhBM.md) |
| 36 | [【強化学習】Prioritized Experience Replay - TD誤差は驚き！【深層強化】RL vol. 33 #225 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=ZLt_YLUbTKI) | 取得 | 取得 | [字幕精読](../sources/notes/ZLt_YLUbTKI.md) |
| 37 | [【強化学習】Dueling Network - Q を水準と差分に分解して学習効率爆上げ！【深層強化学習】RL vol. 34 #227 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=1nVjUeY1EWU) | 取得 | 取得 | [字幕精読](../sources/notes/1nVjUeY1EWU.md) |
| 38 | [【強化学習】AlphaGo - 非同期！深層学習！MCTS！詰め合わせて人類に勝利！【ゲームAI】RL vol. 35 #230 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=nIfnfN7dY0Y) | 取得 | 取得 | [字幕精読](../sources/notes/nIfnfN7dY0Y.md) |
| 39 | [【強化学習】A3C - 非同期処理で On-Policy アルゴリズム & 学習高速化！【ゲームAI】RL vol. 36 #233 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=XwYKCiKT7t8) | 取得 | 取得 | [字幕精読](../sources/notes/XwYKCiKT7t8.md) |
| 40 | [【強化学習】ICM - 内発的報酬と好奇心で超絶 spaese 報酬でも OK！【ゲームAI】RL vol. 37 #237 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=5xwwIwZ9--I) | 取得 | 取得 | [字幕精読](../sources/notes/5xwwIwZ9--I.md) |
| 41 | [【強化学習】PPO - 現代の定番学習手法。clip で暴走を防ぎ、min で逆走を防ぐ【深層強化学習】RL vol. 38 #239 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=TneXkV82xf8) | 取得 | 取得 | [字幕精読](../sources/notes/TneXkV82xf8.md) |
| 42 | [【強化学習】Categorical DQN - 分布強化学習を活用しQ学習の不安定性を打破【深層強化学習】RL vol. 39 #241 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=3lmg849YTOU) | 取得 | 取得 | [字幕精読](../sources/notes/3lmg849YTOU.md) |
| 43 | [【強化学習】Noisy Network - パラメタにノイズを加え、探索度合いも自動調整【深層強化学習】RL vol.40 #243 #VRアカデミア #ReinforcementLearning](https://www.youtube.com/watch?v=2U4CBglQzqQ) | 取得 | 取得 | [字幕精読](../sources/notes/2U4CBglQzqQ.md) |

## 10. 解析学つまみぐい

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxLRTcq54cgSKaQGAkogxsw_) / 4本 / 字幕精読 4本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【あなたはS？】logistic sigmoid function について語るよ！【関数語り】 #VRアカデミア #010](https://www.youtube.com/watch?v=gVZ5qCoRxgo) | 取得 | 取得 | [字幕精読](../sources/notes/gVZ5qCoRxgo.md) |
| 2 | [【機械学習に取り組むあなたにささげる】softmax function について語るよ！【関数がたり】 #VRアカデミア #011](https://www.youtube.com/watch?v=5CwLT-IQB9E) | 取得 | 取得 | [字幕精読](../sources/notes/5CwLT-IQB9E.md) |
| 3 | [【試験対策！】ε-δ論法を使えるようになろう！【使ってみるのが大事】 #VRアカデミア #034](https://www.youtube.com/watch?v=yfu3_G4eyCk) | 取得 | 取得 | [字幕精読](../sources/notes/yfu3_G4eyCk.md) |
| 4 | [【ラグランジュの未定乗数法】あの計算の意味、説明できますか？【幾何的イメージも解説】#094 #VRアカデミア](https://www.youtube.com/watch?v=2-E4XiHQEcM) | 取得 | 取得 | [字幕精読](../sources/notes/2-E4XiHQEcM.md) |

## 11. 生成モデルに潜入

[再生リスト](https://www.youtube.com/playlist?list=PLhDAH9aTfnxK8oE2MV-9_OUL2Row_C0bF) / 18本 / 字幕精読 18本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [【生成モデル】生成モデルは確率分布の創造である【この3要点をおさえるべし】GM vol. 1 #209 #VRアカデミア #GenAI #generativemodels](https://www.youtube.com/watch?v=cav2X8Zd6ps) | 取得 | 取得 | [字幕精読](../sources/notes/cav2X8Zd6ps.md) |
| 2 | [【生成モデル】生成と識別 - 本質担当の潜在変数を活用せよ【生成モデルのパラダイム】GM vol. 2 #212 #VRアカデミア #GenAI #generativemodels](https://www.youtube.com/watch?v=WSPhuhtlDRA) | 取得 | 取得 | [字幕精読](../sources/notes/WSPhuhtlDRA.md) |
| 3 | [【生成モデル】KL divergence - 確率分布間の距離 ← これだけ分かれば OK【Kullback-Leibler divergence】GM vol. 3 #213 #VRアカデミア](https://www.youtube.com/watch?v=TpFkU6hKU9k) | 取得 | 取得 | [字幕精読](../sources/notes/TpFkU6hKU9k.md) |
| 4 | [【生成モデル】変分自由エネルギー / ELBO - 不可能を可能にする神 Loss【変分下限とも言うよ】GM vol. 4 #217 #VRアカデミア](https://www.youtube.com/watch?v=shfTAx-x00c) | 取得 | 取得 | [字幕精読](../sources/notes/shfTAx-x00c.md) |
| 5 | [【生成モデル】変分自由エネルギーの5つの姿 - 変幻自在な数式変形。便利だが混乱の元凶 ← これを倒す！【変分下限と仲良くね】GM vol. 5 #219 #VRアカデミア](https://www.youtube.com/watch?v=4VgjKYFi2BI) | 取得 | 取得 | [字幕精読](../sources/notes/4VgjKYFi2BI.md) |
| 6 | [【生成モデル】Boltzmann Machine - 概要編 - エネルギー関数に情報を埋め込め！【黎明期を探訪しよう】GM vol. 6 #222 #VRアカデミア](https://www.youtube.com/watch?v=FW2tEPyMc7A) | 取得 | 取得 | [字幕精読](../sources/notes/FW2tEPyMc7A.md) |
| 7 | [【生成モデル】Boltzmann Machine - 学習編 - 統計力学で学習方法を導出【黎明期を探訪しよう】GM vol. 7 #224 #VRアカデミア](https://www.youtube.com/watch?v=Yv5NQMLXZe4) | 取得 | 取得 | [字幕精読](../sources/notes/Yv5NQMLXZe4.md) |
| 8 | [【生成モデル】Deep Belief Networks - 手書き数字生成に成功！　大変な学習もガチ解説【黎明期を探訪しよう】GM vol. 8 #226 #VRアカデミア](https://www.youtube.com/watch?v=ZWhOR26jge0) | 取得 | 取得 | [字幕精読](../sources/notes/ZWhOR26jge0.md) |
| 9 | [【生成モデル】VAE - 現代でも活用される基礎部品！【VAE】GM vol. 9 #228 #VRアカデミア](https://www.youtube.com/watch?v=wqmSkzDVKUE) | 取得 | 取得 | [字幕精読](../sources/notes/wqmSkzDVKUE.md) |
| 10 | [【生成モデル】GAN - めちゃシンプルなアイデアで超高品質生成が可能に！【GAN】GM vol. 10 #229 #VRアカデミア](https://www.youtube.com/watch?v=PnwkEwccPEE) | 取得 | 取得 | [字幕精読](../sources/notes/PnwkEwccPEE.md) |
| 11 | [【生成モデル】NICE - Jacobian を制御して最尤法で学習【Normalizing Flow】GM vol. 11 #231 #VRアカデミア](https://www.youtube.com/watch?v=EiUx0AyyDMU) | 取得 | 取得 | [字幕精読](../sources/notes/EiUx0AyyDMU.md) |
| 12 | [【生成モデル】拡散モデル - 非平衡統計力学にアイデアを得た、ノイズ除去の生成モデル！【Diffusion Models】GM vol. 12 #232 #VRアカデミア](https://www.youtube.com/watch?v=BP8jnfFUD3E) | 取得 | 取得 | [字幕精読](../sources/notes/BP8jnfFUD3E.md) |
| 13 | [【生成モデル】拡散モデルの学習 - あの計算も、数式の気持ちに寄り添えば分かる！【Diffusion Models】GM vol. 13 #234 #VRアカデミア](https://www.youtube.com/watch?v=qecFyYS9qcI) | 取得 | 取得 | [字幕精読](../sources/notes/qecFyYS9qcI.md) |
| 14 | [【生成モデル】PixelCNN - 自己回帰でピクセル予測で画像生成の初期モデル【Autoregressive】GM vol. 14 #236 #VRアカデミア](https://www.youtube.com/watch?v=btVMtIVRF-E) | 取得 | 取得 | [字幕精読](../sources/notes/btVMtIVRF-E.md) |
| 15 | [【生成モデル】RealNVP - 1次関数の単純さと可逆性をフル活用【Normalizing Flow】GM vol. 15 #238 #VRアカデミア](https://www.youtube.com/watch?v=N_DNVb97XFg) | 取得 | 取得 | [字幕精読](../sources/notes/N_DNVb97XFg.md) |
| 16 | [【生成モデル】Normalizing Flow - 識別の分布の表現力がボトルネックなのだ【Normalizing Flow】GM vol. 16 #240 #VRアカデミア](https://www.youtube.com/watch?v=-qmjI9wnvyQ) | 取得 | 取得 | [字幕精読](../sources/notes/-qmjI9wnvyQ.md) |
| 17 | [【生成モデル】最適輸送入門 - 距離を加味した確率分布の比較が KL divergence の限界を打ち破る！【Oitimal Transport】GM vol. 17 #242 #VRアカデミア](https://www.youtube.com/watch?v=pLTt6lTGRCI) | 取得 | 取得 | [字幕精読](../sources/notes/pLTt6lTGRCI.md) |
| 18 | [【生成モデル】Wasserstein GAN - GAN の学習困難性を打破！ with 最適輸送！【GAN】GM vol. 18 #245 #VRアカデミア](https://www.youtube.com/watch?v=HFpVEoYMwWk) | 取得 | 取得 | [字幕精読](../sources/notes/HFpVEoYMwWk.md) |

## 12. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLzxPw23mQniahM_kPH_EsVH) / 5本 / 字幕精読 5本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [Bad Todoで、いちばん簡単なSQLインジェクションを試してみた](https://www.youtube.com/watch?v=aXNhsQbeJec) | 取得 | 未取得 | [字幕精読](../sources/notes/aXNhsQbeJec.md) |
| 2 | [脆弱性てんこ盛り～やられアプリBad TodoをWindows10にインストールする](https://www.youtube.com/watch?v=ZpJZdJP6ngk) | 取得 | 未取得 | [字幕精読](../sources/notes/ZpJZdJP6ngk.md) |
| 3 | [脆弱性てんこ盛り やられアプリ Bad Todo 公開の儀](https://www.youtube.com/watch?v=bVzZVw5U29Y) | 取得 | 未取得 | [字幕精読](../sources/notes/bVzZVw5U29Y.md) |
| 4 | [Bad Todoツアー～Bad Todoの機能を一通り試す～](https://www.youtube.com/watch?v=8MopUnF7pUw) | 取得 | 未取得 | [字幕精読](../sources/notes/8MopUnF7pUw.md) |
| 5 | [Bad Todoでオープンリダイレクトを脆弱性診断してみよう（ネタバレ注意）](https://www.youtube.com/watch?v=gtt8UtFukYc) | 取得 | 未取得 | [字幕精読](../sources/notes/gtt8UtFukYc.md) |

## 13. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLwBixm0dRosyiJbe3FCoD9t) / 3本 / 字幕精読 3本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [DNSリバインディング(DNS Rebinding)入門](https://www.youtube.com/watch?v=s4EZgsfftL8) | 取得 | 未取得 | [字幕精読](../sources/notes/s4EZgsfftL8.md) |
| 2 | [DNSリバインディングにどう立ち向かうべきか（脅威編）](https://www.youtube.com/watch?v=o3IbELB08_E) | 取得 | 未取得 | [字幕精読](../sources/notes/o3IbELB08_E.md) |
| 3 | [DNSリバインディングにどう立ち向かうべきか（対策編）](https://www.youtube.com/watch?v=gjWo2OYBYf8) | 取得 | 未取得 | [字幕精読](../sources/notes/gjWo2OYBYf8.md) |

## 14. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLw7Uu1IrMqXO84PduryFB76) / 3本 / 字幕精読 3本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [脆弱なWordPressを脆弱性実習環境用に徳丸本VMにインストールする](https://www.youtube.com/watch?v=Vq0fpWhRThk) | 取得 | 未取得 | [字幕精読](../sources/notes/Vq0fpWhRThk.md) |
| 2 | [WordPressプラグインの脆弱性をVisual Studio Codeで解析しよう](https://www.youtube.com/watch?v=32iZDXbYl6k) | 取得 | 未取得 | [字幕精読](../sources/notes/32iZDXbYl6k.md) |
| 3 | [WordPressの脆弱性をVisual Studio Codeで解析しよう](https://www.youtube.com/watch?v=Ys56eHNmXTg) | 取得 | 未取得 | [字幕精読](../sources/notes/Ys56eHNmXTg.md) |

## 15. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLxlVpAwWzZyiEQZAEtjYxaE) / 4本 / 字幕精読 3本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [偽Wi-Fiアクセスポイントで本当にパスワードは盗聴できるか試してみた](https://www.youtube.com/watch?v=k0xBCjWPqcU) | 取得 | 未取得 | [字幕精読](../sources/notes/k0xBCjWPqcU.md) |
| 2 | [常時SSLでもCookieの改ざんはできるワケ](https://www.youtube.com/watch?v=GP1eEit1quY) | 取得 | 未取得 | [字幕精読](../sources/notes/GP1eEit1quY.md) |
| 3 | [TCP/IPを理解している人ほど間違いやすい 常時SSLでもCookieのSecure属性が必要な理由](https://www.youtube.com/watch?v=yXNOJE9kGK8) | 取得 | 未取得 | [字幕精読](../sources/notes/yXNOJE9kGK8.md) |
| 4 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=fpdQAEjgxOc) | 未取得 | 未取得 | 未精読 |

## 16. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLzax6ThnKxHqoZXW5IW9QMn) / 16本 / 字幕精読 12本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [セキュリティの制約でiモードが発展できなかった理由（わけ）](https://www.youtube.com/watch?v=747evh4mlRI) | 取得 | 未取得 | [字幕精読](../sources/notes/747evh4mlRI.md) |
| 2 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=ylfDiAyzJXs) | 未取得 | 未取得 | 未精読 |
| 3 | [OWASP CSRF防御チートシートにツッコミをいれる](https://www.youtube.com/watch?v=IL5Im3mzz1o) | 取得 | 未取得 | [字幕精読](../sources/notes/IL5Im3mzz1o.md) |
| 4 | [Teratailの質問を見ながらだらだら配信するよ](https://www.youtube.com/watch?v=xqcEiXd90aM) | 未取得 | 未取得 | 未精読 |
| 5 | [10月20日18:00～ライブ](https://www.youtube.com/watch?v=9s3k4TK72sY) | 取得 | 未取得 | [字幕精読](../sources/notes/9s3k4TK72sY.md) |
| 6 | [『誰一人取り残さない、人にやさしいデジタル化』実現のカギ～『人にやさしいセキュリティ』を考える～](https://www.youtube.com/watch?v=JuEzVi3Xp6s) | 取得 | 未取得 | [字幕精読](../sources/notes/JuEzVi3Xp6s.md) |
| 7 | [レンタルサーバーにクレジットカード情報を保存できるかについての独り言](https://www.youtube.com/watch?v=XgUie6yvOuE) | 取得 | 未取得 | [字幕精読](../sources/notes/XgUie6yvOuE.md) |
| 8 | [業界未経験者のセキュリティエンジニア就職に関する独り言（主に脆弱性診断員、Q&Aタイムあり）](https://www.youtube.com/watch?v=aa9RILidGes) | 取得 | 未取得 | [字幕精読](../sources/notes/aa9RILidGes.md) |
| 9 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=LvmttQW4LLI) | 未取得 | 未取得 | 未精読 |
| 10 | [『クロスサイトスクリプティング対策』でGoogle検索した上位記事にツッコミを入れる](https://www.youtube.com/watch?v=rEAEUJ1oDjA) | 取得 | 未取得 | [字幕精読](../sources/notes/rEAEUJ1oDjA.md) |
| 11 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=60hcLvkRmBI) | 未取得 | 未取得 | 未精読 |
| 12 | [お昼休みにQiitaの記事を見ながらだらだらライブ配信するよ](https://www.youtube.com/watch?v=8Ta-IQjGB64) | 取得 | 未取得 | [字幕精読](../sources/notes/8Ta-IQjGB64.md) |
| 13 | [Teratailの質問を見ながらだらだら配信するよ](https://www.youtube.com/watch?v=vFVc_lzf-rA) | 取得 | 未取得 | [字幕精読](../sources/notes/vFVc_lzf-rA.md) |
| 14 | [2007年「例えば、PHPを避ける」と言われてしまった当時を懐かしむ](https://www.youtube.com/watch?v=CV4ooXEG2P8) | 取得 | 未取得 | [字幕精読](../sources/notes/CV4ooXEG2P8.md) |
| 15 | [脆弱性てんこ盛り やられアプリ Bad Todo 公開の儀](https://www.youtube.com/watch?v=bVzZVw5U29Y) | 取得 | 未取得 | [字幕精読](../sources/notes/bVzZVw5U29Y.md) |
| 16 | [セキュリティのHTTPレスポンスヘッダでどれくらい安全になる?](https://www.youtube.com/watch?v=NRaU_dRvncQ) | 取得 | 未取得 | [字幕精読](../sources/notes/NRaU_dRvncQ.md) |

## 17. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLxWcxiLnwfXNsOJw1ENi0vm) / 3本 / 字幕精読 3本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [「ウェブ・セキュリティ実務知識試験」ベーター試験開始にあたり吉政忠志x徳丸浩バーチャル対談を実施いたしました。](https://www.youtube.com/watch?v=wVV92iKB2zs) | 取得 | 未取得 | [字幕精読](../sources/notes/wVV92iKB2zs.md) |
| 2 | [ウェブセキュリティ基礎試験予行問題集](https://www.youtube.com/watch?v=LMJSU9OlpRo) | 取得 | 未取得 | [字幕精読](../sources/notes/LMJSU9OlpRo.md) |
| 3 | [ウェブセキュリティ基礎試験開始にあたり吉政忠志x徳丸浩バーチャル対談](https://www.youtube.com/watch?v=Fp-TpV7suuU) | 取得 | 未取得 | [字幕精読](../sources/notes/Fp-TpV7suuU.md) |

## 18. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLx8lbno3zZEinqu5C19hwET) / 7本 / 字幕精読 6本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [クロスサイトスクリプティング(XSS)対策としてCookieのHttpOnly属性でどこまで安全になるのか](https://www.youtube.com/watch?v=4JREwhSC2dQ) | 取得 | 未取得 | [字幕精読](../sources/notes/4JREwhSC2dQ.md) |
| 2 | [TCP/IPを理解している人ほど間違いやすい 常時SSLでもCookieのSecure属性が必要な理由](https://www.youtube.com/watch?v=yXNOJE9kGK8) | 取得 | 未取得 | [字幕精読](../sources/notes/yXNOJE9kGK8.md) |
| 3 | [常時SSLでもCookieの改ざんはできるワケ](https://www.youtube.com/watch?v=GP1eEit1quY) | 取得 | 未取得 | [字幕精読](../sources/notes/GP1eEit1quY.md) |
| 4 | [今日こそ理解するCORS](https://www.youtube.com/watch?v=yBcnonX8Eak) | 取得 | 未取得 | [字幕精読](../sources/notes/yBcnonX8Eak.md) |
| 5 | [CORSの原理を知って正しく使おう](https://www.youtube.com/watch?v=ryztmcFf01Y) | 取得 | 未取得 | [字幕精読](../sources/notes/ryztmcFf01Y.md) |
| 6 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=t23FHC5hRDk) | 未取得 | 未取得 | 未精読 |
| 7 | [OWASP CSRF防御チートシートにツッコミをいれる](https://www.youtube.com/watch?v=IL5Im3mzz1o) | 取得 | 未取得 | [字幕精読](../sources/notes/IL5Im3mzz1o.md) |

## 19. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLwlMMAmRwSZGnh2gl-kG4T7) / 2本 / 字幕精読 2本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [ウェブセキュリティ基礎試験開始にあたり吉政忠志x徳丸浩バーチャル対談](https://www.youtube.com/watch?v=Fp-TpV7suuU) | 取得 | 未取得 | [字幕精読](../sources/notes/Fp-TpV7suuU.md) |
| 2 | [ウェブセキュリティ基礎試験予行問題集](https://www.youtube.com/watch?v=LMJSU9OlpRo) | 取得 | 未取得 | [字幕精読](../sources/notes/LMJSU9OlpRo.md) |

## 20. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLzLBM4bvlLJTbFV70GMx6H7) / 3本 / 字幕精読 3本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [超入門：ウェブサイトのパスワード保護～ウェブサイトへのパスワード攻撃の現状～](https://www.youtube.com/watch?v=p_2tiP0qclQ) | 取得 | 未取得 | [字幕精読](../sources/notes/p_2tiP0qclQ.md) |
| 2 | [超入門：ウェブサイトのパスワード保護～ウェブサイトのパスワード管理に対する誤解～](https://www.youtube.com/watch?v=D2ZK2z7hCj8) | 取得 | 未取得 | [字幕精読](../sources/notes/D2ZK2z7hCj8.md) |
| 3 | [超入門：ウェブサイトのパスワード保護～ウェブサイトでパスワードを保護する方法～](https://www.youtube.com/watch?v=5jHALFTQ0ow) | 取得 | 未取得 | [字幕精読](../sources/notes/5jHALFTQ0ow.md) |

## 21. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLwa1RODTOnvu1HzTlhc7_LY) / 4本 / 字幕精読 4本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [脆弱性診断: CVE-2018-17082を用いてPHPのバージョンを特定する](https://www.youtube.com/watch?v=-JbTCJIuxxQ) | 取得 | 未取得 | [字幕精読](../sources/notes/-JbTCJIuxxQ.md) |
| 2 | [CVE-2018-17082に学ぶHTTP Request Smuggling(HRS)入門](https://www.youtube.com/watch?v=VUBR1rVAquw) | 取得 | 未取得 | [字幕精読](../sources/notes/VUBR1rVAquw.md) |
| 3 | [CVE-2018-17082に学ぶHTTPキャッシュ汚染攻撃](https://www.youtube.com/watch?v=jhyB5bcrdyo) | 取得 | 未取得 | [字幕精読](../sources/notes/jhyB5bcrdyo.md) |
| 4 | [CVE-2018-17082に学ぶHTTPキャッシュ汚染攻撃](https://www.youtube.com/watch?v=jhyB5bcrdyo) | 取得 | 未取得 | [字幕精読](../sources/notes/jhyB5bcrdyo.md) |

## 22. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLyTqLuCZH-x8Udwtpo6VHkQ) / 3本 / 字幕精読 3本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [Nessusの無料版(Nessus Essentials)をインストールしてみよう](https://www.youtube.com/watch?v=SegCYc4_21U) | 取得 | 未取得 | [字幕精読](../sources/notes/SegCYc4_21U.md) |
| 2 | [初めてのNessus: 徳丸本VMをNessusでプラットフォーム診断してみよう](https://www.youtube.com/watch?v=1TDP8Rlsdnc) | 取得 | 未取得 | [字幕精読](../sources/notes/1TDP8Rlsdnc.md) |
| 3 | [Nessus Essentialsのクレデンシャルスキャンによりパッチ適用状況を確認してみよう](https://www.youtube.com/watch?v=VrP9B8tdW0g) | 取得 | 未取得 | [字幕精読](../sources/notes/VrP9B8tdW0g.md) |

## 23. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLzET56FepZ7tgT_QbpkdELU) / 9本 / 字幕精読 1本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=fXVasf_Kyhs) | 未取得 | 未取得 | 未精読 |
| 2 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=y7wulJ2whQo) | 未取得 | 未取得 | 未精読 |
| 3 | [（取得不可: 削除）](https://www.youtube.com/watch?v=XNgVeH12dEE) | 未取得 | 未取得 | 未精読 |
| 4 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=fYAT9e-RmWk) | 未取得 | 未取得 | 未精読 |
| 5 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=NSVGtxAQ5yQ) | 未取得 | 未取得 | 未精読 |
| 6 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=Vvgmeu128ak) | 未取得 | 未取得 | 未精読 |
| 7 | [視聴者からの質問に答えるよ、カード情報をサイトに保持するサイトは非保持化に逆行?](https://www.youtube.com/watch?v=BcotMnV-ovc) | 取得 | 未取得 | [字幕精読](../sources/notes/BcotMnV-ovc.md) |
| 8 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=FpCabifwhKg) | 未取得 | 未取得 | 未精読 |
| 9 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=oh1gyuqdcH8) | 未取得 | 未取得 | 未精読 |

## 24. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLwW2Z2oxXWuKJrZsPm4yeTK) / 1本 / 字幕精読 1本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [もっとも悪用されたPHPの脆弱性CVE-2012-1823を検証する](https://www.youtube.com/watch?v=XiIPXQX8RRU) | 取得 | 未取得 | [字幕精読](../sources/notes/XiIPXQX8RRU.md) |

## 25. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLyeD3RSzCP5NZbI4Zpz0fSp) / 14本 / 字幕精読 12本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [脆弱なWordPressを脆弱性実習環境用に徳丸本VMにインストールする](https://www.youtube.com/watch?v=Vq0fpWhRThk) | 取得 | 未取得 | [字幕精読](../sources/notes/Vq0fpWhRThk.md) |
| 2 | [WordPressの脆弱性をVisual Studio Codeで解析しよう](https://www.youtube.com/watch?v=Ys56eHNmXTg) | 取得 | 未取得 | [字幕精読](../sources/notes/Ys56eHNmXTg.md) |
| 3 | [WordPressプラグインの脆弱性をVisual Studio Codeで解析しよう](https://www.youtube.com/watch?v=32iZDXbYl6k) | 取得 | 未取得 | [字幕精読](../sources/notes/32iZDXbYl6k.md) |
| 4 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=fpdQAEjgxOc) | 未取得 | 未取得 | 未精読 |
| 5 | [（取得不可: 非公開）](https://www.youtube.com/watch?v=aGS26pW2gY4) | 未取得 | 未取得 | 未精読 |
| 6 | [Nessusの無料版(Nessus Essentials)をインストールしてみよう](https://www.youtube.com/watch?v=SegCYc4_21U) | 取得 | 未取得 | [字幕精読](../sources/notes/SegCYc4_21U.md) |
| 7 | [初めてのNessus: 徳丸本VMをNessusでプラットフォーム診断してみよう](https://www.youtube.com/watch?v=1TDP8Rlsdnc) | 取得 | 未取得 | [字幕精読](../sources/notes/1TDP8Rlsdnc.md) |
| 8 | [会員登録が混雑するとIDが重複してしまうサイトを作ってみた](https://www.youtube.com/watch?v=VfGrpX3V6j8) | 取得 | 未取得 | [字幕精読](../sources/notes/VfGrpX3V6j8.md) |
| 9 | [大抵の解説記事に存在するファイル名重複チェック時のTOCTOU競合脆弱性](https://www.youtube.com/watch?v=wAMs2x_Ysa4) | 取得 | 未取得 | [字幕精読](../sources/notes/wAMs2x_Ysa4.md) |
| 10 | [脆弱性診断: CVE-2018-17082を用いてPHPのバージョンを特定する](https://www.youtube.com/watch?v=-JbTCJIuxxQ) | 取得 | 未取得 | [字幕精読](../sources/notes/-JbTCJIuxxQ.md) |
| 11 | [徳丸本VMに1行追加するだけでメールアドレス改ざんの実習環境を作ろう](https://www.youtube.com/watch?v=1MpNWGLTP1g) | 取得 | 未取得 | [字幕精読](../sources/notes/1MpNWGLTP1g.md) |
| 12 | [CVE-2018-17082に学ぶHTTPキャッシュ汚染攻撃](https://www.youtube.com/watch?v=jhyB5bcrdyo) | 取得 | 未取得 | [字幕精読](../sources/notes/jhyB5bcrdyo.md) |
| 13 | [クロスサイトスクリプティング(XSS)対策としてCookieのHttpOnly属性でどこまで安全になるのか](https://www.youtube.com/watch?v=4JREwhSC2dQ) | 取得 | 未取得 | [字幕精読](../sources/notes/4JREwhSC2dQ.md) |
| 14 | [徳丸本実習環境Docker版をWindows10/11に30分で導入する](https://www.youtube.com/watch?v=07k-7Q2xGzY) | 取得 | 未取得 | [字幕精読](../sources/notes/07k-7Q2xGzY.md) |

## 26. ウェブセキュリティ

[再生リスト](https://www.youtube.com/playlist?list=PLWiFLcGkQgLzwCT3H5B9HprjkxXMjsbBn) / 2本 / 字幕精読 2本

| 順 | 動画 | 字幕 | 本体 | 内容確認 |
|---:|---|---|---|---|
| 1 | [安全でないデシリアライゼーション入門～基礎編～](https://www.youtube.com/watch?v=fwk-aThG6ik) | 取得 | 未取得 | [字幕精読](../sources/notes/fwk-aThG6ik.md) |
| 2 | [安全でないデシリアライゼーション入門～応用編～](https://www.youtube.com/watch?v=KwaMa5b9_5E) | 取得 | 未取得 | [字幕精読](../sources/notes/KwaMa5b9_5E.md) |

