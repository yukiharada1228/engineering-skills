# 再生リスト動画とSkillの対応監査

監査日: 2026-12-15 JST。登録済み再生リストのスナップショット。

26リスト・延べ275本・重複除外224本。字幕精読209本、Skill対応209本、対応するSkillは116個。

SKILL.mdから辿れる同梱referenceと出典メモ、確認日・範囲・字幕SHA-256を点検。字幕精読の記録を監査するもので、未実施の視聴やモデル性能を認定しない。全件DRAFT。

再実行: `python3 scripts/coverage_audit.py --require-complete`。原資料のある環境では `--local`、対応表の更新には `--write` を追加する。

| 動画 | 字幕確認範囲（秒） | 対応するSkill |
|---|---:|---|
| [【相関から構造を推定】因子分析の気持ちを理解する【いろんな分析 vol. 1 】#049 #VRアカデミア](../sources/notes/ZJfytzsqI1o.md) | 0〜1269 | [factor-analysis-vs-pca](../skills/factor-analysis-vs-pca/SKILL.md) |
| [【相関で情報を圧縮】主成分分析の気持ちを理解する【いろんな分析 vol. 2 】 #051 #VRアカデミア](../sources/notes/mMmTHoZKWTI.md) | 0〜1486 | [factor-analysis-vs-pca](../skills/factor-analysis-vs-pca/SKILL.md) |
| [【もう二度と迷わない】因子分析と主成分分析は何が違うの？【いろんな分析 vol. 3 】 #053 #VRアカデミア](../sources/notes/M6wCZCv28EQ.md) | 0〜1078 | [factor-analysis-vs-pca](../skills/factor-analysis-vs-pca/SKILL.md) |
| [【偽物の相関を見極めろ！】グラフィカルモデリングで変数の相関関係を把握する【いろんな分析 vol. 4 】 #056 #VRアカデミア](../sources/notes/hh_KPDZ1D2Y.md) | 0〜1897 | [gaussian-graphical-modeling](../skills/gaussian-graphical-modeling/SKILL.md) |
| [【因果を利用した分析】ベイジアンネットワークで見る変数の因果関係【いろんな分析 vol. 5 】 #060 #VRアカデミア](../sources/notes/knCbMFQJXxY.md) | 1〜1638 | [bayesian-network-assumptions](../skills/bayesian-network-assumptions/SKILL.md) |
| [【潜在変数の関係を探る】構造方程式モデリング - 実応用の豊富な基礎分析なのです【いろんな分析 vol. 6 】 #063 #VRアカデミア](../sources/notes/GCuT6NY4ins.md) | 0〜1499 | [sem-model-design](../skills/sem-model-design/SKILL.md) |
| [【構造を仮定→本質を推定】階層ベイズモデリング - 具体例とともに紹介。面白い動画はどれ！？【いろんな分析 vol. 7 】 #065 #VRアカデミア](../sources/notes/DOnSapmaev4.md) | 0〜1520 | [bayesian-latent-model-framing](../skills/bayesian-latent-model-framing/SKILL.md) |
| [【質的変数の数値化】数量化I類とその数式 - カテゴリ変数を反応に合わせて数値化する【いろんな分析 vol. 8 】 #071 #VRアカデミア #またの名をカテゴリ変数の回帰分析](../sources/notes/ry63Qw5S69k.md) | 0〜1065 | [quantification-method-selection](../skills/quantification-method-selection/SKILL.md) |
| [【質的変数の数値化】数量化II類とその数式 - 判別分析を利用してカテゴリ変数をベクトル化する技術【いろんな分析 vol. 9 】 #073 #VRアカデミア](../sources/notes/gqrrsAxM3r0.md) | 0〜1696 | [quantification-method-selection](../skills/quantification-method-selection/SKILL.md) |
| [【数量化理論】数量化III類とその数式 - 反応データからカテゴリ変数をベクトル化する技術【いろんな分析 vol. 10 】 #074 #VRアカデミア](../sources/notes/SfUtRvsjcqs.md) | 0〜1822 | [quantification-method-selection](../skills/quantification-method-selection/SKILL.md) |
| [【数量化理論】数量化IV類とその数式 - 類似度データからベクトルデータを復元する技術【いろんな分析 vol. 11 】 #075 #VRアカデミア](../sources/notes/xSoAy0wXu8s.md) | 0〜1013 | [quantification-method-selection](../skills/quantification-method-selection/SKILL.md) |
| [【深層学習】ディープラーニングとは関数近似器である【ディープラーニングの世界 vol. 1 】 #050 #VRアカデミア #DeepLearning](../sources/notes/SyWwoMpP_P4.md) | 0〜528 | [neural-training-framing](../skills/neural-training-framing/SKILL.md) |
| [【深層学習】学習 - なぜ必要なのか？何をするのか？【ディープラーニングの世界 vol. 2 】 #052 #VRアカデミア #DeepLearning](../sources/notes/RLlTmbyJORM.md) | 0〜1021 | [neural-training-framing](../skills/neural-training-framing/SKILL.md) |
| [【深層学習】関数 - なぜ「深さ」が AI を生み出しているのか？【ディープラーニングの世界 vol. 3 】 #054 #VRアカデミア #DeepLearning](../sources/notes/Mw4j4yPsFtg.md) | 0〜1282 | [neural-training-framing](../skills/neural-training-framing/SKILL.md) |
| [【深層学習】全結合層 - それはいちばん大事な部品のお話【ディープラーニングの世界 vol. 4 】 #055 #VRアカデミア #DeepLearning](../sources/notes/FYDJ439Va_Y.md) | 0〜1078 | [neural-training-framing](../skills/neural-training-framing/SKILL.md) |
| [【深層学習】畳み込み層の本当の意味、あなたは説明できますか？【ディープラーニングの世界 vol. 5 】 #057 #VRアカデミア #DeepLearning](../sources/notes/vU-JfZNBdYU.md) | 0〜1451 | [cnn-design-check](../skills/cnn-design-check/SKILL.md) |
| [【深層学習】プーリング層 - シンプルだけど大きな役割を担う層【ディープラーニングの世界 vol. 6 】 #058 #VRアカデミア #DeepLearning](../sources/notes/MLixg9K6oeU.md) | 0〜588 | [cnn-design-check](../skills/cnn-design-check/SKILL.md) |
| [【深層学習】CNN 実装してみた【ディープラーニングの世界 vol. 7 】 #059 #VRアカデミア #DeepLearning](../sources/notes/GsofrxoAsow.md) | 0〜561 | [cnn-design-check](../skills/cnn-design-check/SKILL.md) |
| [【深層学習】RNN の意味を徹底解説！【ディープラーニングの世界 vol. 8 】 #062 #VRアカデミア #DeepLearning](../sources/notes/NJdrYvYgaPM.md) | 0〜975 | [sequence-task-framing](../skills/sequence-task-framing/SKILL.md) |
| [【深層学習】RNN の3通りの使い方 - RNN の混乱ポイントを倒す！【ディープラーニングの世界 vol. 9 】 #064 #VRアカデミア #DeepLearning](../sources/notes/IcCIu5Gx6uA.md) | 0〜746 | [sequence-task-framing](../skills/sequence-task-framing/SKILL.md) |
| [【深層学習】GRU - RNN に記憶をもたせる試みその1【ディープラーニングの世界 vol. 10 】 #066 #VRアカデミア #DeepLearning #GatedRecurrentUnit](../sources/notes/K8ktkhAEuLM.md) | 0〜1032 | [sequence-task-framing](../skills/sequence-task-framing/SKILL.md) |
| [【深層学習】LSTM - RNN に記憶をもたせる試みその2【ディープラーニングの世界 vol. 11 】 #067 #VRアカデミア #DeepLearning](../sources/notes/oxygME2UBFc.md) | 0〜1568 | [sequence-task-framing](../skills/sequence-task-framing/SKILL.md) |
| [【深層学習】bi-LSTM - 前後の文脈を利用する Recurrent layer【ディープラーニングの世界 vol. 12 】 #070 #VRアカデミア #DeepLearning](../sources/notes/O1PCh_aaprE.md) | 0〜428 | [sequence-task-framing](../skills/sequence-task-framing/SKILL.md) |
| [【深層学習】CNN紹介 "LeNet" 1990年代に活躍したCNN【ディープラーニングの世界 vol. 13 】 #076 #VRアカデミア #DeepLearning](../sources/notes/-tWolA2WvFI.md) | 0〜1068 | [cnn-block-tradeoffs](../skills/cnn-block-tradeoffs/SKILL.md) |
| [【深層学習】CNN紹介 "AlexNet" 2012年に登場し、画像処理に革命を起こしたモデル【ディープラーニングの世界 vol. 14 】 #077 #VRアカデミア #DeepLearning](../sources/notes/KebUnMbOGU8.md) | 0〜993 | [cnn-block-tradeoffs](../skills/cnn-block-tradeoffs/SKILL.md) |
| [【深層学習】CNN紹介 "GoogLeNet" ILSVRC2014をInceptionで制したモデル【ディープラーニングの世界 vol. 15】#078 #VRアカデミア #DeepLearning](../sources/notes/p-SflGf3m2Y.md) | 0〜1482 | [cnn-block-tradeoffs](../skills/cnn-block-tradeoffs/SKILL.md) |
| [【深層学習】 CNN 紹介 "VGGNet" シンプルで強い転移学習の味方【ディープラーニングの世界 vol. 16】#079 #VRアカデミア #DeepLearning](../sources/notes/IANRZujgLT8.md) | 0〜595 | [cnn-block-tradeoffs](../skills/cnn-block-tradeoffs/SKILL.md) |
| [【深層学習】 CNN 紹介 "ResNet" 言わずとしれた CNN の標準技術が登場！【ディープラーニングの世界 vol. 17】#080 #VRアカデミア #DeepLearning](../sources/notes/WslQrSO94qE.md) | 0〜1471 | [cnn-block-tradeoffs](../skills/cnn-block-tradeoffs/SKILL.md) |
| [【深層学習】 CNN 紹介 "Xception" 大胆仮説でパラメタ削減と汎化を達成【ディープラーニングの世界 vol. 18】#081 #VRアカデミア #DeepLearning](../sources/notes/9KOb-_oy45g.md) | 0〜1044 | [cnn-block-tradeoffs](../skills/cnn-block-tradeoffs/SKILL.md) |
| [【深層学習】SENet - 「圧縮興奮機構」による性能向上【ディープラーニングの世界 vol. 19】#082 #VRアカデミア #DeepLearning](../sources/notes/vDL3Ivtef0U.md) | 0〜1410 | [cnn-block-tradeoffs](../skills/cnn-block-tradeoffs/SKILL.md) |
| [【深層学習】RNNLM - 自然言語処理に革命を起こした RNN について【ディープラーニングの世界 vol. 20】#087 #VRアカデミア #DeepLearning](../sources/notes/__-vWa8jyVc.md) | 0〜1269 | [language-model-evaluation](../skills/language-model-evaluation/SKILL.md) |
| [【深層学習】word2vec - 単語の意味を機械が理解する仕組み【ディープラーニングの世界 vol. 21】#089 #VRアカデミア #DeepLearning](../sources/notes/0CXCqxQAKKQ.md) | 0〜2200 | [word-embedding-objectives](../skills/word-embedding-objectives/SKILL.md) |
| [【深層学習】word2vec の数理 - なぜ単語の計算が可能なのか【ディープラーニングの世界 vol. 22】#090 #VRアカデミア #DeepLearning](../sources/notes/jlmt4nY0-o0.md) | 0〜1235 | [word-embedding-objectives](../skills/word-embedding-objectives/SKILL.md) |
| [【深層学習】doc2vec - 文章の意味を機械が理解する仕組み【ディープラーニングの世界 vol. 23】#093 #VRアカデミア #DeepLearning](../sources/notes/lJocgM6Pa18.md) | 0〜1192 | [document-vector-inference](../skills/document-vector-inference/SKILL.md) |
| [【深層学習】Attention - 全領域に応用され最高精度を叩き出す注意機構の仕組み【ディープラーニングの世界 vol. 24】#095 #VRアカデミア #DeepLearning](../sources/notes/bPdyuIebXWM.md) | 1〜2195 | [attention-alignment-design](../skills/attention-alignment-design/SKILL.md) |
| [【深層学習】fasttext - 単語の内部構造を利用した版 word2vec 【ディープラーニングの世界 vol. 25】#097 #VRアカデミア #DeepLearning](../sources/notes/3YUq_wTOo68.md) | 0〜1217 | [subword-embedding-check](../skills/subword-embedding-check/SKILL.md) |
| [【深層学習】GNMT - Google翻訳の中身を解説！(2016)【ディープラーニングの世界 vol. 26】#103 #VRアカデミア #DeepLearning](../sources/notes/AByKltWQMl8.md) | 0〜2568 | [translation-decoding-tradeoffs](../skills/translation-decoding-tradeoffs/SKILL.md) |
| [【深層学習】SCDV - 文章ベクトルをソフトクラスタとスパース化で精度アップ！【ディープラーニングの世界 vol. 27】#104 #VRアカデミア #DeepLearning](../sources/notes/gnnnB3gd_0U.md) | 0〜1434 | [sparse-document-vector-design](../skills/sparse-document-vector-design/SKILL.md) |
| [【深層学習】Transformer - Multi-Head Attentionを理解してやろうじゃないの【ディープラーニングの世界vol.28】#106 #VRアカデミア #DeepLearning](../sources/notes/50XvMaWhiTY.md) | 0〜2372 | [transformer-attention-check](../skills/transformer-attention-check/SKILL.md) |
| [【深層学習】忙しい人のための Transformer と Multi-Head Attention【ディープラーニングの世界 vol.29 】#107 #VRアカデミア #DeepLearning](../sources/notes/FFoLqib6u-0.md) | 0〜411 | [transformer-attention-check](../skills/transformer-attention-check/SKILL.md) |
| [【深層学習】ELMo - 複数粒度の文脈情報を持つ単語ベクトルで広範囲のタスク性能改善【ディープラーニングの世界vol.30】#108 #VRアカデミア #DeepLearning](../sources/notes/hMrOcH5dcGM.md) | 0〜610 | [contextual-layer-mixing](../skills/contextual-layer-mixing/SKILL.md) |
| [【深層学習】GPT - 伝説の始まり。事前学習とファインチューニングによるパラダイムシフト【ディープラーニングの世界vol.31】#109 #VRアカデミア #DeepLearning](../sources/notes/wDXPXgn5hX4.md) | 0〜1527 | [language-model-transfer-plan](../skills/language-model-transfer-plan/SKILL.md) |
| [【深層学習】BERT - 実務家必修。実務で超応用されまくっている自然言語処理モデル【ディープラーニングの世界vol.32】#110 #VRアカデミア #DeepLearning](../sources/notes/IaTCGRL41_k.md) | 0〜1847 | [bert-task-adaptation](../skills/bert-task-adaptation/SKILL.md) |
| [【深層学習】GPT-2 - 大規模言語モデルの可能性を見せ、社会もざわつかせたモデルの仕組み【ディープラーニングの世界vol.33】#113 #VRアカデミア #DeepLearning](../sources/notes/3BUk7mtf10M.md) | 0〜1325 | [zero-shot-language-evaluation](../skills/zero-shot-language-evaluation/SKILL.md) |
| [【深層学習】XLNet 前編 - BERT の事前学習を工夫して強くなりました【ディープラーニングの世界vol.34-1】#114 #VRアカデミア #DeepLearning](../sources/notes/AhEb8kICwIQ.md) | 0〜1424 | [permutation-memory-pretraining](../skills/permutation-memory-pretraining/SKILL.md) |
| [【深層学習】XLNet 後編 - 事前学習と推論時のモデルの違いを押さえよう【ディープラーニングの世界vol.34-2】#115 #VRアカデミア #DeepLearning](../sources/notes/tG-WI9qMluE.md) | 0〜755 | [permutation-memory-pretraining](../skills/permutation-memory-pretraining/SKILL.md) |
| [【深層学習】RoBERTa - データと学習方法だけで XLNet を超えたモデル【ディープラーニングの世界vol.35】#118 #VRアカデミア #DeepLearning](../sources/notes/T7nbrIJtYlE.md) | 0〜518 | [pretraining-comparison-design](../skills/pretraining-comparison-design/SKILL.md) |
| [【深層学習】ALBERT - BERT の軽量版！Multi-Head Attention の新たな可能性【ディープラーニングの世界vol.36】#119 #VRアカデミア #DeepLearning](../sources/notes/du-hz9SVjj8.md) | 0〜1211 | [shared-parameter-model-design](../skills/shared-parameter-model-design/SKILL.md) |
| [【深層学習】T5 - 入出力をテキストにする Transformer の新利用法【ディープラーニングの世界vol.37】#122 #VRアカデミア #DeepLearning](../sources/notes/-x08lNz3Qfo.md) | 0〜1585 | [text-to-text-task-design](../skills/text-to-text-task-design/SKILL.md) |
| [【深層学習】Scaling Law - 大きい Transformer は強い【ディープラーニングの世界vol.38】#123 #VRアカデミア #DeepLearning](../sources/notes/n1QYofU3_hY.md) | 0〜1323 | [language-model-scaling-plan](../skills/language-model-scaling-plan/SKILL.md) |
| [【深層学習】GPT-3 ①-1 モデルと Sparse Transformer について【ディープラーニングの世界vol.39】#124 #VRアカデミア #DeepLearning](../sources/notes/CBZWzQVcXE4.md) | 0〜1038 | [sparse-attention-tradeoffs](../skills/sparse-attention-tradeoffs/SKILL.md) |
| [【深層学習】GPT-3 ①-2 追加学習なしでタスクに対応する仕組み【ディープラーニングの世界vol.39-2】#125 #VRアカデミア #DeepLearning](../sources/notes/hMQG-oF9pgw.md) | 0〜1179 | [in-context-example-design](../skills/in-context-example-design/SKILL.md) |
| [【深層学習】GPT-3 ② 限界と今後の研究テーマ【ディープラーニングの世界vol.40】#126 #VRアカデミア #DeepLearning](../sources/notes/-rI5n5M8oSg.md) | 0〜1014 | [in-context-example-design](../skills/in-context-example-design/SKILL.md)、[language-model-impact-review](../skills/language-model-impact-review/SKILL.md) |
| [【深層学習】GPT-3 ③ 社会的影響編 - AIを誤用しないために【ディープラーニングの世界vol.41】#127 #VRアカデミア #DeepLearning](../sources/notes/szY-gk3ANdU.md) | 0〜1009 | [language-model-impact-review](../skills/language-model-impact-review/SKILL.md) |
| [【ラグランジュの未定乗数法】あの計算の意味、説明できますか？【幾何的イメージも解説】#094 #VRアカデミア](../sources/notes/2-E4XiHQEcM.md) | 0〜1917 | [equality-constrained-stationarity](../skills/equality-constrained-stationarity/SKILL.md) |
| [【数量化II類の数理①】データの行列表現と共分散計算【数量化理論 - 数理編 vol. 1】 #099 #VRアカデミア](../sources/notes/7gy5jplHExI.md) | 0〜1857 | [quantification-discriminant-solver](../skills/quantification-discriminant-solver/SKILL.md) |
| [【数量化II類の数理②】実践！ Lagrange の未定乗数法と固有値・固有ベクトル【数量化理論 - 数理編 vol. 2】 #100 #VRアカデミア](../sources/notes/XjirFbccIkQ.md) | 0〜1097 | [quantification-discriminant-solver](../skills/quantification-discriminant-solver/SKILL.md) |
| [【数量化II類の数理③】対称行列を直交行列で対角化する←どういう意味？【数量化理論 - 数理編 vol. 3】 #101 #VRアカデミア](../sources/notes/aXx9LScCHzY.md) | 0〜1632 | [quantification-discriminant-solver](../skills/quantification-discriminant-solver/SKILL.md) |
| [【数量化II類の数理④】謎の固有値問題は正規化後の比率最大化なのだ【数量化理論 - 数理編 vol. 4】 #102 #VRアカデミア](../sources/notes/GCPEMJe6epY.md) | 0〜1404 | [quantification-discriminant-solver](../skills/quantification-discriminant-solver/SKILL.md) |
| [【数量化III類の数理①】相関係数を選好行列から計算する - 線形代数の演舞！【数量化理論 - 数理編 vol. 5】 #116 #VRアカデミア](../sources/notes/49-dUOnzyTo.md) | 0〜1565 | [categorical-correspondence-scoring](../skills/categorical-correspondence-scoring/SKILL.md) |
| [【数量化III類の数理②】Lagrange の未定乗数法による最適化【数量化理論 - 数理編 vol. 6】 #117 #VRアカデミア](../sources/notes/Adm9vv61mjg.md) | 0〜1185 | [categorical-correspondence-scoring](../skills/categorical-correspondence-scoring/SKILL.md) |
| [【数量化III類の数理③】特異値分解とはなにか【数量化理論 - 数理編 vol. 7】 #120 #VRアカデミア](../sources/notes/dWSdlX8-YMc.md) | 0〜1514 | [categorical-correspondence-scoring](../skills/categorical-correspondence-scoring/SKILL.md) |
| [【数量化III類の数理④】謎の固有値問題は特異値分解による往復移動なのだ【数量化理論 - 数理編 vol. 8】 #121 #VRアカデミア](../sources/notes/pAOV6RWt-xM.md) | 0〜1616 | [categorical-correspondence-scoring](../skills/categorical-correspondence-scoring/SKILL.md) |
| [【数量化IV類の数理】対称行列を直交行列で対角化するだけです【数量化理論 - 数理編 vol. 9】 #128 #VRアカデミア](../sources/notes/NjS6-tleDX0.md) | 0〜1149 | [similarity-spectral-layout](../skills/similarity-spectral-layout/SKILL.md) |
| [【ベイズ統計その①】条件付き確率と Bayes の定理【時間の流れを意識せよ！】 #VRアカデミア #014](../sources/notes/mX_NpDD7wwg.md) | 0〜874 | [bayes-conditioning](../skills/bayes-conditioning/SKILL.md) |
| [【ベイズ統計その②】この推定、もっとももっともらしいってよ…！【最尤推定のお話だよ！】 #VRアカデミア #015](../sources/notes/5iSZqYh9wOs.md) | 0〜1049 | [beta-binomial-estimation](../skills/beta-binomial-estimation/SKILL.md) |
| [【ベイズ統計その③】宇宙一わかりやすいベイズ推定【本気の解説】 #VRアカデミア #016](../sources/notes/I3le5FVPcnw.md) | 0〜2265 | [beta-binomial-estimation](../skills/beta-binomial-estimation/SKILL.md) |
| [【ベイズ統計④】ベイズ推定の気持ちと、指数型分布族と、共役事前分布【本気の解説】 #VRアカデミア #017](../sources/notes/S9sDKg5hWsk.md) | 0〜1026 | [beta-binomial-estimation](../skills/beta-binomial-estimation/SKILL.md) |
| [【ベイズ統計⑤】ベイズの定理とベイズ統計の気持ち【ベイズってるー？】 #VRアカデミア #020](../sources/notes/dfrZ0cBjPbs.md) | 0〜985 | [beta-binomial-estimation](../skills/beta-binomial-estimation/SKILL.md) |
| [【ベイズ統計⑥】最終回！階層ベイズとMCMC【してやんよ】 #VRアカデミア #021](../sources/notes/UjhB_qL0eLY.md) | 0〜1347 | [hierarchical-rate-estimation](../skills/hierarchical-rate-estimation/SKILL.md) |
| [【自然言語処理】tf-idf 単語の情報量を加味した類似度分析【Elasticsearch への道①】#084 #VRアカデミア](../sources/notes/nsEbfO3U2pY.md) | 0〜1003 | [lexical-search-ranking-diagnosis](../skills/lexical-search-ranking-diagnosis/SKILL.md) |
| [【自然言語処理】BM25 - tf-idfの進化系の実践類似度分析【Elasticsearch への道②】#085 #VRアカデミア](../sources/notes/_HSOX0oh2ns.md) | 0〜1413 | [lexical-search-ranking-diagnosis](../skills/lexical-search-ranking-diagnosis/SKILL.md) |
| [【自然言語処理】Elasticsearch 徹底解説 - スコアリングのロジックについて【Elasticsearch への道③】#086 #VRアカデミア](../sources/notes/V7WVdlUSOco.md) | 0〜1147 | [lexical-search-ranking-diagnosis](../skills/lexical-search-ranking-diagnosis/SKILL.md) |
| [【自然言語処理】BLEU - 定義は？どういう意味？何で利用されてるの？【機械翻訳の評価指標】#105 #VRアカデミア](../sources/notes/aZJAizFSTWg.md) | 0〜1355 | [bleu-evaluation-protocol](../skills/bleu-evaluation-protocol/SKILL.md) |
| [【ブラックショールズ方程式への道①】ランダムウォークとブラウン運動【確率微分方程式の基礎】 #VRアカデミア #039](../sources/notes/NE1W0wJH8q8.md) | 0〜2210 | [brownian-sde-simulation](../skills/brownian-sde-simulation/SKILL.md) |
| [【ブラックショールズ方程式への道②】確率微分方程式と微分方程式との本質的な差異【確率微分方程式の基礎】 #VRアカデミア #040](../sources/notes/3rtFlKhGj3c.md) | 0〜1871 | [brownian-sde-simulation](../skills/brownian-sde-simulation/SKILL.md) |
| [【ブラックショールズ方程式への道③】伊藤積分【確率微分方程式の基礎】 #VRアカデミア #041](../sources/notes/X2f1VsGCdDE.md) | 0〜2762 | [ito-integral-transform](../skills/ito-integral-transform/SKILL.md) |
| [【ブラックショールズ方程式への道④】伊藤の公式【確率微分方程式の基礎】 #VRアカデミア #042](../sources/notes/mrExmReKrcM.md) | 0〜1946 | [ito-integral-transform](../skills/ito-integral-transform/SKILL.md) |
| [【ブラックショールズ方程式への道⑤】ブラック=ショールズ方程式の導出【確率微分方程式の基礎】 #VRアカデミア #043](../sources/notes/HHOyFzn6NZ0.md) | 0〜2089 | [black-scholes-model-check](../skills/black-scholes-model-check/SKILL.md) |
| [【ブラックショールズ方程式への道⑤-2】ブラック=ショールズ方程式の解法【確率微分方程式の基礎】 #VRアカデミア #044](../sources/notes/CFrochh5UOg.md) | 0〜2547 | [black-scholes-model-check](../skills/black-scholes-model-check/SKILL.md) |
| [【ブラックショールズ方程式への道⑥】伊藤の公式のこころを理解する【確率微分方程式の基礎】#VRアカデミア #045](../sources/notes/H1UmUtppWg8.md) | 0〜1653 | [ito-integral-transform](../skills/ito-integral-transform/SKILL.md) |
| [【ブラックショールズ方程式への道⑦】Dive into 伊藤積分【確率微分方程式の基礎】#VRアカデミア #047](../sources/notes/PrYPWD8nEmI.md) | 0〜1596 | [ito-integral-transform](../skills/ito-integral-transform/SKILL.md) |
| [【ブラックショールズ方程式への道⑦-2】さいごの伊藤積分【確率微分方程式の基礎】#VRアカデミア #048](../sources/notes/_XwVB11x034.md) | 0〜1291 | [ito-integral-transform](../skills/ito-integral-transform/SKILL.md) |
| [【時系列分析①】漸化式と線型代数その1【特性方程式の謎を解く！】 #VRアカデミア #023](../sources/notes/d0EGcXZlpJ4.md) | 0〜1658 | [linear-recurrence-eigenbasis](../skills/linear-recurrence-eigenbasis/SKILL.md) |
| [【時系列分析②】漸化式と線型代数その2  ~固有値、固有ベクトル、対角化を攻略！~【めざせ線型代数マスター！】 #VRアカデミア #024](../sources/notes/P_204LIcsFk.md) | 0〜1882 | [linear-recurrence-eigenbasis](../skills/linear-recurrence-eigenbasis/SKILL.md) |
| [【時系列分析③】ARMA過程と誤差項の意味【ついに時系列の始まり！】 #VRアカデミア #033](../sources/notes/Ja7OZzu1s7w.md) | 0〜1502 | [arma-shock-dynamics](../skills/arma-shock-dynamics/SKILL.md) |
| [【時系列分析④】VAR過程と因果について【Granger 因果検定】 #VRアカデミア #036](../sources/notes/fTql4nO8Dnw.md) | 0〜1568 | [var-predictive-causality](../skills/var-predictive-causality/SKILL.md) |
| [【時系列分析⑤】インパルス応答関数を用いて時系列データの関係を定量的に求める #VRアカデミア #038](../sources/notes/e3bcZQzSuIc.md) | 0〜1772 | [var-impulse-response-identification](../skills/var-impulse-response-identification/SKILL.md) |
| [【行列の積の意味】行列とベクトルの積は電車の乗り継ぎ【行列②行列とベクトルの積】 #131 #VRアカデミア #線型代数入門](../sources/notes/xM_fYlreWCU.md) | 0〜644 | [matrix-vector-interpretation](../skills/matrix-vector-interpretation/SKILL.md) |
| [【Axは内積なのだ】Deep Learning や数理統計の観点【行列③行列とベクトルの積と内積】 #132 #VRアカデミア #線型代数入門](../sources/notes/eZWh8jMSlZM.md) | 0〜503 | [matrix-vector-interpretation](../skills/matrix-vector-interpretation/SKILL.md) |
| [【逆行列①攻略！】逆行列は縦ベクトルを1に戻すんです【行列④逆行列の基本公式】 #133 #VRアカデミア #線型代数入門](../sources/notes/Sw9ph4465dg.md) | 0〜972 | [basis-coordinate-recovery](../skills/basis-coordinate-recovery/SKILL.md) |
| [【逆行列②】逆行列は成分抽出なのです【行列⑤逆行列の真髄】 #134 #VRアカデミア #線型代数入門](../sources/notes/5dJAh9EzpV0.md) | 0〜1019 | [basis-coordinate-recovery](../skills/basis-coordinate-recovery/SKILL.md) |
| [【対角化①】対角化は変換の表現技法なのです【行列⑥対角化】 #135 #VRアカデミア #線型代数入門](../sources/notes/2FHmdkEl-jQ.md) | 0〜1552 | [eigenbasis-operator-check](../skills/eigenbasis-operator-check/SKILL.md) |
| [【対角化②】Aはpiをλi倍するのです - 哲学の次は計算を学ぼう【行列⑦対角化】 #136 #VRアカデミア #線型代数入門](../sources/notes/G_5qattH6Bw.md) | 0〜726 | [eigenbasis-operator-check](../skills/eigenbasis-operator-check/SKILL.md) |
| [【線形代数シリーズ開始！】行列の理解はまずここから！【行列①単位ベクトルの行き先】 #130 #VRアカデミア #線型代数入門](../sources/notes/wVipLySksnE.md) | 0〜685 | [matrix-vector-interpretation](../skills/matrix-vector-interpretation/SKILL.md) |
| [【対称行列の対角化⑥】準備はできた！数式の意味を正面から捉える！【行列19対称行列の対角化の数式④】 #160 #VRアカデミア #線型代数入門](../sources/notes/F1UcwlLfcfk.md) | 0〜1282 | [symmetric-quadratic-decomposition](../skills/symmetric-quadratic-decomposition/SKILL.md) |
| [【線形代数】対称行列の直交行列での対角化の証明 - 2次関数を直交した奴らに分解するよ。幾何と代数と解析全部登場！【行列22証明】 #169 #VRアカデミア #線型代数入門](../sources/notes/sLAmM48R20k.md) | 0〜2238 | [symmetric-quadratic-decomposition](../skills/symmetric-quadratic-decomposition/SKILL.md) |
| [【強化学習】強化学習は行動選択の科学である【広大な分野だけどコアはこれ！】RL vol. 1 #151 #VRアカデミア #ReinforcementLearning](../sources/notes/jwHVLrtkt5w.md) | 0〜578 | [reinforcement-task-framing](../skills/reinforcement-task-framing/SKILL.md) |
| [【強化学習】教師あり学習とは何が同じで何が違う？【実は共通点も多い！】RL vol. 2 #152 #VRアカデミア #ReinforcementLearning](../sources/notes/7ACqHSZwI5M.md) | 0〜580 | [reinforcement-task-framing](../skills/reinforcement-task-framing/SKILL.md) |
| [【強化学習】全体像を見据えておこう【2つのループが特徴】RL vol. 3 #153 #VRアカデミア #ReinforcementLearning](../sources/notes/_DX4HoyjnNU.md) | 0〜757 | [reinforcement-task-framing](../skills/reinforcement-task-framing/SKILL.md) |
| [【強化学習】マルコフ決定過程 - 強化学習の問題設定を決めてくれるやつ【5つのうち大事なのは2つ！】RL vol. 4 #155 #VRアカデミア #ReinforcementLearning](../sources/notes/R8CyNE8Vgg4.md) | 0〜1137 | [reinforcement-task-framing](../skills/reinforcement-task-framing/SKILL.md) |
| [【強化学習】方策 - 行動選択の担い手【こいつを学習します】RL vol. 5 #157 #VRアカデミア #ReinforcementLearning](../sources/notes/Rlkc50IVK-w.md) | 0〜657 | [reinforcement-task-framing](../skills/reinforcement-task-framing/SKILL.md) |
| [【強化学習】収益 - 「期待」「割引」収益ってなんだ！？【こいつを最大化します】RL vol. 6 #159 #VRアカデミア #ReinforcementLearning](../sources/notes/kpviydgB2KQ.md) | 0〜2078 | [discounted-policy-value-check](../skills/discounted-policy-value-check/SKILL.md) |
| [【強化学習】価値関数 - 最適化の主役はこいつ！【価値関数を通して収益最大化】RL vol. 7 #161 #VRアカデミア #ReinforcementLearning](../sources/notes/SI6CfIzEMF8.md) | 0〜1053 | [discounted-policy-value-check](../skills/discounted-policy-value-check/SKILL.md) |
| [【強化学習】GPIと構造図 - 4つの対象の関係を図示して混乱と決別する！【強化学習は、探索と学習のループ】RL vol. 8 #164 #VRアカデミア #ReinforcementLearning](../sources/notes/vvtURKlaVos.md) | 0〜975 | [discounted-policy-value-check](../skills/discounted-policy-value-check/SKILL.md)、[reinforcement-task-framing](../skills/reinforcement-task-framing/SKILL.md) |
| [【強化学習】ベルマン期待方程式 - 2手先を読んで価値を算出【強化学習の基礎方程式】RL vol. 9 #166 #VRアカデミア #ReinforcementLearning](../sources/notes/7nRgyYjMpas.md) | 0〜2400 | [bellman-backup-check](../skills/bellman-backup-check/SKILL.md) |
| [【強化学習】ベルマン最適方程式 - 最適方策は収益が最大なのだ【強化学習の基礎方程式②】RL vol. 10 #168 #VRアカデミア #ReinforcementLearning](../sources/notes/BWcXCecwLcI.md) | 0〜1671 | [bellman-backup-check](../skills/bellman-backup-check/SKILL.md) |
| [【強化学習】方策反復法 - 方策評価と方策更新の繰り返しで最適方策を見つけよう！【GPIの元ネタ】RL vol. 11 #170 #VRアカデミア #ReinforcementLearning](../sources/notes/iMqByZlwHvA.md) | 0〜2095 | [tabular-mdp-planning](../skills/tabular-mdp-planning/SKILL.md) |
| [【強化学習】価値反復法 - いきなり最適方策を推定！【GPIの元ネタ】RL vol. 12 #172 #VRアカデミア #ReinforcementLearning](../sources/notes/BYh4uwRgNnk.md) | 0〜1136 | [tabular-mdp-planning](../skills/tabular-mdp-planning/SKILL.md) |
| [【強化学習】TD法 - 期待と不安が交じるベルマン作用素のデータ近似【強化学習の基礎アルゴリズム】RL vol. 13 #174 #VRアカデミア #ReinforcementLearning](../sources/notes/Mv62VMRczUo.md) | 0〜2257 | [tabular-td-prediction](../skills/tabular-td-prediction/SKILL.md) |
| [【強化学習】Q学習 - データを用いて最適方策を学習【強化学習の基礎アルゴリズム】RL vol. 14 #176 #VRアカデミア #ReinforcementLearning](../sources/notes/JPt5JYmcngc.md) | 0〜2042 | [tabular-td-control](../skills/tabular-td-control/SKILL.md) |
| [【強化学習】SARSA - こいつもデータを用いて最適方策を学習！【強化学習の基礎アルゴリズム】RL vol. 15 #178 #VRアカデミア #ReinforcementLearning](../sources/notes/K69r80Ih544.md) | 0〜1365 | [tabular-td-control](../skills/tabular-td-control/SKILL.md) |
| [【強化学習】On-policy と Off-policy - 実は定義が曖昧な概念【強化学習の基礎概念】RL vol. 16 #180 #VRアカデミア #ReinforcementLearning](../sources/notes/iRhxxRB_TKI.md) | 0〜801 | [tabular-td-control](../skills/tabular-td-control/SKILL.md) |
| [【強化学習】n-step TD 法 - 一番使われる基礎的手法だよ【強化学習の基礎アルゴリズム】RL vol. 17 #182 #VRアカデミア #ReinforcementLearning](../sources/notes/oHm0eNd1yvE.md) | 0〜1647 | [multistep-return-check](../skills/multistep-return-check/SKILL.md) |
| [【強化学習】TD(λ) - 短期と長期の目線の合せ技。【強化学習の基礎アルゴリズム】RL vol. 18 #185 #VRアカデミア #ReinforcementLearning](../sources/notes/TfoOugDRajM.md) | 0〜1091 | [multistep-return-check](../skills/multistep-return-check/SKILL.md) |
| [【強化学習】後方観測TD(λ) と eligibility trace【強化学習の基礎アルゴリズム】RL vol. 19 #187 #VRアカデミア #ReinforcementLearning](../sources/notes/uvxmmIWnJS4.md) | 0〜1699 | [eligibility-trace-check](../skills/eligibility-trace-check/SKILL.md) |
| [【強化学習】eligibility trace - 前方から後方観測へ！【強化学習の基礎アルゴリズム】RL vol. 20-1 #188 #VRアカデミア #ReinforcementLearning](../sources/notes/E1r0vkv4lkk.md) | 0〜2516 | [eligibility-trace-check](../skills/eligibility-trace-check/SKILL.md) |
| [【強化学習】eligibility trace 後半 - 数式徹底解説！【強化学習の基礎アルゴリズム】RL vol. 20-2 #188 #VRアカデミア #ReinforcementLearning](../sources/notes/LdL3UrYSDLw.md) | 0〜2189 | [eligibility-trace-check](../skills/eligibility-trace-check/SKILL.md) |
| [【強化学習】忙しい人のための eligibility trace RTA【強化学習の基礎アルゴリズム】RL vol. 21 #190 #VRアカデミア #ReinforcementLearning](../sources/notes/qyzfDt84OWM.md) | 0〜818 | [eligibility-trace-check](../skills/eligibility-trace-check/SKILL.md) |
| [【強化学習】深層強化学習入門 - 全体像を見ていこう！【いざ深層強化学習】RL vol. 22 #193 #VRアカデミア #ReinforcementLearning](../sources/notes/2k5y3blCMbw.md) | 0〜974 | [deep-rl-objective-framing](../skills/deep-rl-objective-framing/SKILL.md) |
| [【強化学習】Policy Gradient - なぜ？　のギモンに答える概要編！【方策勾配法①】RL vol. 23 #195 #VRアカデミア #ReinforcementLearning](../sources/notes/qyWev-rj5gg.md) | 0〜1959 | [policy-gradient-estimator-check](../skills/policy-gradient-estimator-check/SKILL.md) |
| [【強化学習】Policy Gradient - 証明！　混乱の原因と証明との向き合い方【方策勾配法②】RL vol. 24-1 #197 #VRアカデミア #ReinforcementLearning](../sources/notes/-IRybgttzMo.md) | 0〜2548 | [policy-gradient-estimator-check](../skills/policy-gradient-estimator-check/SKILL.md) |
| [【強化学習】Policy Gradient - ガチ勢向け証明 for 無限の場合【方策勾配法③】RL vol. 24-2 #198 #VRアカデミア #ReinforcementLearning](../sources/notes/0KzrjmlJ42A.md) | 0〜2670 | [average-reward-policy-check](../skills/average-reward-policy-check/SKILL.md) |
| [【強化学習】REINFORCE - 【方策勾配法④】RL vol. 25 #200 #VRアカデミア #ReinforcementLearning](../sources/notes/H_cx9IZseK0.md) | 0〜1609 | [reinforce-monte-carlo-update](../skills/reinforce-monte-carlo-update/SKILL.md) |
| [【強化学習】Actor-Critic - 行動者と評価者を同時に学習！【方策勾配法⑤】RL vol. 26 #202 #VRアカデミア #ReinforcementLearning](../sources/notes/JjSlfur0GvI.md) | 0〜1882 | [actor-critic-update-check](../skills/actor-critic-update-check/SKILL.md) |
| [【強化学習】Actor-Critic と eligibility trace【方策勾配法⑥】RL vol. 27 #206 #VRアカデミア #ReinforcementLearning](../sources/notes/pXJigtsFiaA.md) | 0〜2704 | [actor-critic-update-check](../skills/actor-critic-update-check/SKILL.md) |
| [【強化学習】DQN - 深層強化学習時代の到来を告げる超すごいモデル！【Atari 攻略①】RL vol. 28 #210 #VRアカデミア #ReinforcementLearning](../sources/notes/hE2A-IxHWc4.md) | 0〜2561 | [dqn-training-check](../skills/dqn-training-check/SKILL.md) |
| [【強化学習】決定論的方策勾配定理 - 連続な場合も勾配が計算できるよ！【深層強化学習】RL vol. 29-1 #211 #VRアカデミア #ReinforcementLearning](../sources/notes/tqvOn1JZRXM.md) | 0〜1704 | [deterministic-policy-gradient-check](../skills/deterministic-policy-gradient-check/SKILL.md) |
| [【強化学習】決定論的方策勾配定理の証明 - 一度は見てね！　気合で計算！！【深層強化学習】RL vol. 29-2 #215 #VRアカデミア #ReinforcementLearning215](../sources/notes/5SgBrP4UYgQ.md) | 0〜2142 | [deterministic-policy-gradient-check](../skills/deterministic-policy-gradient-check/SKILL.md) |
| [【強化学習】TRPO - 近似誤差と戦う！　KL divergence で更新幅を制限【深層強化学習】RL vol. 30 #218 #VRアカデミア #ReinforcementLearning](../sources/notes/1pw0Fgu7y60.md) | 0〜2771 | [trpo-update-check](../skills/trpo-update-check/SKILL.md) |
| [【強化学習】DDPG - ロボット学習攻略の先駆け ← DPG x DQN【深層強化学習】RL vol. 31 #220 #VRアカデミア #ReinforcementLearning](../sources/notes/S1oZmLAvDVI.md) | 0〜2521 | [ddpg-update-check](../skills/ddpg-update-check/SKILL.md) |
| [【強化学習】Double DQN - 過大評価バイアスに対処して学習を安定化！【深層強化学習】RL vol. 32 #223 #VRアカデミア #ReinforcementLearning](../sources/notes/XpP2VllJhBM.md) | 0〜1450 | [double-dqn-target-check](../skills/double-dqn-target-check/SKILL.md) |
| [【強化学習】Prioritized Experience Replay - TD誤差は驚き！【深層強化】RL vol. 33 #225 #VRアカデミア #ReinforcementLearning](../sources/notes/ZLt_YLUbTKI.md) | 0〜894 | [prioritized-replay-check](../skills/prioritized-replay-check/SKILL.md) |
| [【強化学習】Dueling Network - Q を水準と差分に分解して学習効率爆上げ！【深層強化学習】RL vol. 34 #227 #VRアカデミア #ReinforcementLearning](../sources/notes/1nVjUeY1EWU.md) | 0〜1097 | [dueling-q-decomposition-check](../skills/dueling-q-decomposition-check/SKILL.md) |
| [【強化学習】AlphaGo - 非同期！深層学習！MCTS！詰め合わせて人類に勝利！【ゲームAI】RL vol. 35 #230 #VRアカデミア #ReinforcementLearning](../sources/notes/nIfnfN7dY0Y.md) | 0〜3457 | [game-policy-value-training](../skills/game-policy-value-training/SKILL.md)、[policy-value-mcts-check](../skills/policy-value-mcts-check/SKILL.md) |
| [【強化学習】A3C - 非同期処理で On-Policy アルゴリズム & 学習高速化！【ゲームAI】RL vol. 36 #233 #VRアカデミア #ReinforcementLearning](../sources/notes/XwYKCiKT7t8.md) | 0〜775 | [a3c-worker-update-check](../skills/a3c-worker-update-check/SKILL.md) |
| [【強化学習】ICM - 内発的報酬と好奇心で超絶 spaese 報酬でも OK！【ゲームAI】RL vol. 37 #237 #VRアカデミア #ReinforcementLearning](../sources/notes/5xwwIwZ9--I.md) | 0〜2261 | [intrinsic-curiosity-check](../skills/intrinsic-curiosity-check/SKILL.md) |
| [【強化学習】PPO - 現代の定番学習手法。clip で暴走を防ぎ、min で逆走を防ぐ【深層強化学習】RL vol. 38 #239 #VRアカデミア #ReinforcementLearning](../sources/notes/TneXkV82xf8.md) | 0〜2308 | [ppo-clip-update-check](../skills/ppo-clip-update-check/SKILL.md) |
| [【強化学習】Categorical DQN - 分布強化学習を活用しQ学習の不安定性を打破【深層強化学習】RL vol. 39 #241 #VRアカデミア #ReinforcementLearning](../sources/notes/3lmg849YTOU.md) | 0〜1464 | [categorical-dqn-projection-check](../skills/categorical-dqn-projection-check/SKILL.md) |
| [【強化学習】Noisy Network - パラメタにノイズを加え、探索度合いも自動調整【深層強化学習】RL vol.40 #243 #VRアカデミア #ReinforcementLearning](../sources/notes/2U4CBglQzqQ.md) | 0〜1171 | [noisy-network-exploration-check](../skills/noisy-network-exploration-check/SKILL.md) |
| [【あなたはS？】logistic sigmoid function について語るよ！【関数語り】 #VRアカデミア #010](../sources/notes/gVZ5qCoRxgo.md) | 0〜1356 | [logit-probability-check](../skills/logit-probability-check/SKILL.md) |
| [【機械学習に取り組むあなたにささげる】softmax function について語るよ！【関数がたり】 #VRアカデミア #011](../sources/notes/5CwLT-IQB9E.md) | 0〜1363 | [logit-probability-check](../skills/logit-probability-check/SKILL.md) |
| [【試験対策！】ε-δ論法を使えるようになろう！【使ってみるのが大事】 #VRアカデミア #034](../sources/notes/yfu3_G4eyCk.md) | 0〜1207 | [epsilon-delta-proof-check](../skills/epsilon-delta-proof-check/SKILL.md) |
| [【生成モデル】生成モデルは確率分布の創造である【この3要点をおさえるべし】GM vol. 1 #209 #VRアカデミア #GenAI #generativemodels](../sources/notes/cav2X8Zd6ps.md) | 0〜887 | [generative-latent-model-framing](../skills/generative-latent-model-framing/SKILL.md) |
| [【生成モデル】生成と識別 - 本質担当の潜在変数を活用せよ【生成モデルのパラダイム】GM vol. 2 #212 #VRアカデミア #GenAI #generativemodels](../sources/notes/WSPhuhtlDRA.md) | 0〜811 | [generative-latent-model-framing](../skills/generative-latent-model-framing/SKILL.md) |
| [【生成モデル】KL divergence - 確率分布間の距離 ← これだけ分かれば OK【Kullback-Leibler divergence】GM vol. 3 #213 #VRアカデミア](../sources/notes/TpFkU6hKU9k.md) | 1〜1682 | [kl-divergence-objective-check](../skills/kl-divergence-objective-check/SKILL.md) |
| [【生成モデル】変分自由エネルギー / ELBO - 不可能を可能にする神 Loss【変分下限とも言うよ】GM vol. 4 #217 #VRアカデミア](../sources/notes/shfTAx-x00c.md) | 0〜1220 | [elbo-objective-check](../skills/elbo-objective-check/SKILL.md) |
| [【生成モデル】変分自由エネルギーの5つの姿 - 変幻自在な数式変形。便利だが混乱の元凶 ← これを倒す！【変分下限と仲良くね】GM vol. 5 #219 #VRアカデミア](../sources/notes/4VgjKYFi2BI.md) | 0〜1974 | [elbo-objective-check](../skills/elbo-objective-check/SKILL.md) |
| [【生成モデル】Boltzmann Machine - 概要編 - エネルギー関数に情報を埋め込め！【黎明期を探訪しよう】GM vol. 6 #222 #VRアカデミア](../sources/notes/FW2tEPyMc7A.md) | 0〜2161 | [boltzmann-joint-model-check](../skills/boltzmann-joint-model-check/SKILL.md) |
| [【生成モデル】Boltzmann Machine - 学習編 - 統計力学で学習方法を導出【黎明期を探訪しよう】GM vol. 7 #224 #VRアカデミア](../sources/notes/Yv5NQMLXZe4.md) | 0〜3170 | [boltzmann-learning-phase-check](../skills/boltzmann-learning-phase-check/SKILL.md) |
| [【生成モデル】Deep Belief Networks - 手書き数字生成に成功！　大変な学習もガチ解説【黎明期を探訪しよう】GM vol. 8 #226 #VRアカデミア](../sources/notes/ZWhOR26jge0.md) | 0〜1929 | [deep-belief-training-check](../skills/deep-belief-training-check/SKILL.md) |
| [【生成モデル】VAE - 現代でも活用される基礎部品！【VAE】GM vol. 9 #228 #VRアカデミア](../sources/notes/wqmSkzDVKUE.md) | 0〜2197 | [vae-reparameterization-check](../skills/vae-reparameterization-check/SKILL.md) |
| [【生成モデル】GAN - めちゃシンプルなアイデアで超高品質生成が可能に！【GAN】GM vol. 10 #229 #VRアカデミア](../sources/notes/PnwkEwccPEE.md) | 0〜1496 | [gan-alternating-update-check](../skills/gan-alternating-update-check/SKILL.md) |
| [【生成モデル】NICE - Jacobian を制御して最尤法で学習【Normalizing Flow】GM vol. 11 #231 #VRアカデミア](../sources/notes/EiUx0AyyDMU.md) | 0〜1946 | [nice-density-transform-check](../skills/nice-density-transform-check/SKILL.md) |
| [【生成モデル】拡散モデル - 非平衡統計力学にアイデアを得た、ノイズ除去の生成モデル！【Diffusion Models】GM vol. 12 #232 #VRアカデミア](../sources/notes/BP8jnfFUD3E.md) | 0〜2306 | [diffusion-process-check](../skills/diffusion-process-check/SKILL.md) |
| [【生成モデル】拡散モデルの学習 - あの計算も、数式の気持ちに寄り添えば分かる！【Diffusion Models】GM vol. 13 #234 #VRアカデミア](../sources/notes/qecFyYS9qcI.md) | 0〜2993 | [diffusion-elbo-training-check](../skills/diffusion-elbo-training-check/SKILL.md) |
| [【生成モデル】PixelCNN - 自己回帰でピクセル予測で画像生成の初期モデル【Autoregressive】GM vol. 14 #236 #VRアカデミア](../sources/notes/btVMtIVRF-E.md) | 0〜1064 | [pixel-autoregressive-check](../skills/pixel-autoregressive-check/SKILL.md) |
| [【生成モデル】RealNVP - 1次関数の単純さと可逆性をフル活用【Normalizing Flow】GM vol. 15 #238 #VRアカデミア](../sources/notes/N_DNVb97XFg.md) | 0〜1534 | [affine-coupling-density-check](../skills/affine-coupling-density-check/SKILL.md) |
| [【生成モデル】Normalizing Flow - 識別の分布の表現力がボトルネックなのだ【Normalizing Flow】GM vol. 16 #240 #VRアカデミア](../sources/notes/-qmjI9wnvyQ.md) | 0〜1307 | [variational-flow-posterior-check](../skills/variational-flow-posterior-check/SKILL.md) |
| [【生成モデル】最適輸送入門 - 距離を加味した確率分布の比較が KL divergence の限界を打ち破る！【Oitimal Transport】GM vol. 17 #242 #VRアカデミア](../sources/notes/pLTt6lTGRCI.md) | 0〜1509 | [optimal-transport-distance-check](../skills/optimal-transport-distance-check/SKILL.md) |
| [【生成モデル】Wasserstein GAN - GAN の学習困難性を打破！ with 最適輸送！【GAN】GM vol. 18 #245 #VRアカデミア](../sources/notes/HFpVEoYMwWk.md) | 0〜2703 | [wasserstein-critic-training-check](../skills/wasserstein-critic-training-check/SKILL.md) |
| [Bad Todoで、いちばん簡単なSQLインジェクションを試してみた](../sources/notes/aXNhsQbeJec.md) | 0〜1110 | [manual-web-vulnerability-assessment](../skills/manual-web-vulnerability-assessment/SKILL.md) |
| [脆弱性てんこ盛り～やられアプリBad TodoをWindows10にインストールする](../sources/notes/ZpJZdJP6ngk.md) | 0〜902 | [manual-web-vulnerability-assessment](../skills/manual-web-vulnerability-assessment/SKILL.md) |
| [脆弱性てんこ盛り やられアプリ Bad Todo 公開の儀](../sources/notes/bVzZVw5U29Y.md) | 26〜3671 | [manual-web-vulnerability-assessment](../skills/manual-web-vulnerability-assessment/SKILL.md) |
| [Bad Todoツアー～Bad Todoの機能を一通り試す～](../sources/notes/8MopUnF7pUw.md) | 0〜1567 | [manual-web-vulnerability-assessment](../skills/manual-web-vulnerability-assessment/SKILL.md) |
| [Bad Todoでオープンリダイレクトを脆弱性診断してみよう（ネタバレ注意）](../sources/notes/gtt8UtFukYc.md) | 0〜1215 | [manual-web-vulnerability-assessment](../skills/manual-web-vulnerability-assessment/SKILL.md)、[open-redirect-review](../skills/open-redirect-review/SKILL.md) |
| [DNSリバインディング(DNS Rebinding)入門](../sources/notes/s4EZgsfftL8.md) | 0〜800 | [dns-rebinding-defense](../skills/dns-rebinding-defense/SKILL.md) |
| [DNSリバインディングにどう立ち向かうべきか（脅威編）](../sources/notes/o3IbELB08_E.md) | 0〜943 | [dns-rebinding-defense](../skills/dns-rebinding-defense/SKILL.md) |
| [DNSリバインディングにどう立ち向かうべきか（対策編）](../sources/notes/gjWo2OYBYf8.md) | 0〜865 | [dns-rebinding-defense](../skills/dns-rebinding-defense/SKILL.md) |
| [脆弱なWordPressを脆弱性実習環境用に徳丸本VMにインストールする](../sources/notes/Vq0fpWhRThk.md) | 1〜408 | [known-vulnerability-root-cause-debugging](../skills/known-vulnerability-root-cause-debugging/SKILL.md) |
| [WordPressプラグインの脆弱性をVisual Studio Codeで解析しよう](../sources/notes/32iZDXbYl6k.md) | 0〜708 | [known-vulnerability-root-cause-debugging](../skills/known-vulnerability-root-cause-debugging/SKILL.md) |
| [WordPressの脆弱性をVisual Studio Codeで解析しよう](../sources/notes/Ys56eHNmXTg.md) | 1〜615 | [known-vulnerability-root-cause-debugging](../skills/known-vulnerability-root-cause-debugging/SKILL.md) |
| [偽Wi-Fiアクセスポイントで本当にパスワードは盗聴できるか試してみた](../sources/notes/k0xBCjWPqcU.md) | 0〜1026 | [session-cookie-transport-check](../skills/session-cookie-transport-check/SKILL.md) |
| [常時SSLでもCookieの改ざんはできるワケ](../sources/notes/GP1eEit1quY.md) | 0〜905 | [session-cookie-transport-check](../skills/session-cookie-transport-check/SKILL.md) |
| [TCP/IPを理解している人ほど間違いやすい 常時SSLでもCookieのSecure属性が必要な理由](../sources/notes/yXNOJE9kGK8.md) | 0〜602 | [session-cookie-transport-check](../skills/session-cookie-transport-check/SKILL.md) |
| [（取得不可: 非公開）](../sources/notes/fpdQAEjgxOc.md) | 未確認 | 未対応 |
| [セキュリティの制約でiモードが発展できなかった理由（わけ）](../sources/notes/747evh4mlRI.md) | 4〜3626 | [ambient-identity-auth-review](../skills/ambient-identity-auth-review/SKILL.md) |
| [（取得不可: 非公開）](../sources/notes/ylfDiAyzJXs.md) | 未確認 | 未対応 |
| [OWASP CSRF防御チートシートにツッコミをいれる](../sources/notes/IL5Im3mzz1o.md) | 5〜2716 | [csrf-defense-selection](../skills/csrf-defense-selection/SKILL.md) |
| [Teratailの質問を見ながらだらだら配信するよ](../sources/notes/xqcEiXd90aM.md) | 未確認 | 未対応 |
| [10月20日18:00～ライブ](../sources/notes/9s3k4TK72sY.md) | 11〜2709 | [manual-web-vulnerability-assessment](../skills/manual-web-vulnerability-assessment/SKILL.md) |
| [『誰一人取り残さない、人にやさしいデジタル化』実現のカギ～『人にやさしいセキュリティ』を考える～](../sources/notes/JuEzVi3Xp6s.md) | 7〜3926 | [ambient-identity-auth-review](../skills/ambient-identity-auth-review/SKILL.md)、[phishing-aware-auth-design](../skills/phishing-aware-auth-design/SKILL.md) |
| [レンタルサーバーにクレジットカード情報を保存できるかについての独り言](../sources/notes/XgUie6yvOuE.md) | 5〜1703 | [ec-card-data-protection](../skills/ec-card-data-protection/SKILL.md) |
| [業界未経験者のセキュリティエンジニア就職に関する独り言（主に脆弱性診断員、Q&Aタイムあり）](../sources/notes/aa9RILidGes.md) | 2〜3018 | [local-app-security-testing](../skills/local-app-security-testing/SKILL.md) |
| [（取得不可: 非公開）](../sources/notes/LvmttQW4LLI.md) | 未確認 | 未対応 |
| [『クロスサイトスクリプティング対策』でGoogle検索した上位記事にツッコミを入れる](../sources/notes/rEAEUJ1oDjA.md) | 0〜3304 | [xss-defense-review](../skills/xss-defense-review/SKILL.md) |
| [（取得不可: 非公開）](../sources/notes/60hcLvkRmBI.md) | 未確認 | 未対応 |
| [お昼休みにQiitaの記事を見ながらだらだらライブ配信するよ](../sources/notes/8Ta-IQjGB64.md) | 3〜1517 | [cors-diagnosis](../skills/cors-diagnosis/SKILL.md)、[inherited-web-code-pitfall-review](../skills/inherited-web-code-pitfall-review/SKILL.md) |
| [Teratailの質問を見ながらだらだら配信するよ](../sources/notes/vFVc_lzf-rA.md) | 0〜960 | [cors-diagnosis](../skills/cors-diagnosis/SKILL.md)、[inherited-web-code-pitfall-review](../skills/inherited-web-code-pitfall-review/SKILL.md) |
| [2007年「例えば、PHPを避ける」と言われてしまった当時を懐かしむ](../sources/notes/CV4ooXEG2P8.md) | 3〜4792 | [inherited-web-code-pitfall-review](../skills/inherited-web-code-pitfall-review/SKILL.md) |
| [セキュリティのHTTPレスポンスヘッダでどれくらい安全になる?](../sources/notes/NRaU_dRvncQ.md) | 8〜3756 | [csrf-defense-selection](../skills/csrf-defense-selection/SKILL.md)、[security-header-evaluation](../skills/security-header-evaluation/SKILL.md) |
| [「ウェブ・セキュリティ実務知識試験」ベーター試験開始にあたり吉政忠志x徳丸浩バーチャル対談を実施いたしました。](../sources/notes/wVV92iKB2zs.md) | 7〜376 | [manual-web-vulnerability-assessment](../skills/manual-web-vulnerability-assessment/SKILL.md) |
| [ウェブセキュリティ基礎試験予行問題集](../sources/notes/LMJSU9OlpRo.md) | 0〜526 | [security-header-evaluation](../skills/security-header-evaluation/SKILL.md) |
| [ウェブセキュリティ基礎試験開始にあたり吉政忠志x徳丸浩バーチャル対談](../sources/notes/Fp-TpV7suuU.md) | 9〜391 | [manual-web-vulnerability-assessment](../skills/manual-web-vulnerability-assessment/SKILL.md) |
| [クロスサイトスクリプティング(XSS)対策としてCookieのHttpOnly属性でどこまで安全になるのか](../sources/notes/4JREwhSC2dQ.md) | 0〜812 | [session-cookie-transport-check](../skills/session-cookie-transport-check/SKILL.md) |
| [今日こそ理解するCORS](../sources/notes/yBcnonX8Eak.md) | 0〜1068 | [cors-diagnosis](../skills/cors-diagnosis/SKILL.md) |
| [CORSの原理を知って正しく使おう](../sources/notes/ryztmcFf01Y.md) | 0〜885 | [cors-diagnosis](../skills/cors-diagnosis/SKILL.md) |
| [（取得不可: 非公開）](../sources/notes/t23FHC5hRDk.md) | 未確認 | 未対応 |
| [超入門：ウェブサイトのパスワード保護～ウェブサイトへのパスワード攻撃の現状～](../sources/notes/p_2tiP0qclQ.md) | 0〜505 | [web-password-protection](../skills/web-password-protection/SKILL.md) |
| [超入門：ウェブサイトのパスワード保護～ウェブサイトのパスワード管理に対する誤解～](../sources/notes/D2ZK2z7hCj8.md) | 0〜620 | [web-password-protection](../skills/web-password-protection/SKILL.md) |
| [超入門：ウェブサイトのパスワード保護～ウェブサイトでパスワードを保護する方法～](../sources/notes/5jHALFTQ0ow.md) | 0〜957 | [web-password-protection](../skills/web-password-protection/SKILL.md) |
| [脆弱性診断: CVE-2018-17082を用いてPHPのバージョンを特定する](../sources/notes/-JbTCJIuxxQ.md) | 0〜732 | [published-vulnerability-impact-check](../skills/published-vulnerability-impact-check/SKILL.md) |
| [CVE-2018-17082に学ぶHTTP Request Smuggling(HRS)入門](../sources/notes/VUBR1rVAquw.md) | 0〜381 | [http-smuggling-cache-poisoning-review](../skills/http-smuggling-cache-poisoning-review/SKILL.md) |
| [CVE-2018-17082に学ぶHTTPキャッシュ汚染攻撃](../sources/notes/jhyB5bcrdyo.md) | 0〜688 | [http-smuggling-cache-poisoning-review](../skills/http-smuggling-cache-poisoning-review/SKILL.md) |
| [Nessusの無料版(Nessus Essentials)をインストールしてみよう](../sources/notes/SegCYc4_21U.md) | 0〜497 | [platform-scan-triage](../skills/platform-scan-triage/SKILL.md) |
| [初めてのNessus: 徳丸本VMをNessusでプラットフォーム診断してみよう](../sources/notes/1TDP8Rlsdnc.md) | 0〜985 | [platform-scan-triage](../skills/platform-scan-triage/SKILL.md) |
| [Nessus Essentialsのクレデンシャルスキャンによりパッチ適用状況を確認してみよう](../sources/notes/VrP9B8tdW0g.md) | 1〜436 | [platform-scan-triage](../skills/platform-scan-triage/SKILL.md) |
| [（取得不可: 非公開）](../sources/notes/fXVasf_Kyhs.md) | 未確認 | 未対応 |
| [（取得不可: 非公開）](../sources/notes/y7wulJ2whQo.md) | 未確認 | 未対応 |
| [（取得不可: 削除）](../sources/notes/XNgVeH12dEE.md) | 未確認 | 未対応 |
| [（取得不可: 非公開）](../sources/notes/fYAT9e-RmWk.md) | 未確認 | 未対応 |
| [（取得不可: 非公開）](../sources/notes/NSVGtxAQ5yQ.md) | 未確認 | 未対応 |
| [（取得不可: 非公開）](../sources/notes/Vvgmeu128ak.md) | 未確認 | 未対応 |
| [視聴者からの質問に答えるよ、カード情報をサイトに保持するサイトは非保持化に逆行?](../sources/notes/BcotMnV-ovc.md) | 0〜381 | [ec-card-data-protection](../skills/ec-card-data-protection/SKILL.md) |
| [（取得不可: 非公開）](../sources/notes/FpCabifwhKg.md) | 未確認 | 未対応 |
| [（取得不可: 非公開）](../sources/notes/oh1gyuqdcH8.md) | 未確認 | 未対応 |
| [もっとも悪用されたPHPの脆弱性CVE-2012-1823を検証する](../sources/notes/XiIPXQX8RRU.md) | 1〜544 | [published-vulnerability-impact-check](../skills/published-vulnerability-impact-check/SKILL.md) |
| [（取得不可: 非公開）](../sources/notes/aGS26pW2gY4.md) | 未確認 | 未対応 |
| [会員登録が混雑するとIDが重複してしまうサイトを作ってみた](../sources/notes/VfGrpX3V6j8.md) | 0〜402 | [check-then-act-race-fix](../skills/check-then-act-race-fix/SKILL.md) |
| [大抵の解説記事に存在するファイル名重複チェック時のTOCTOU競合脆弱性](../sources/notes/wAMs2x_Ysa4.md) | 0〜958 | [check-then-act-race-fix](../skills/check-then-act-race-fix/SKILL.md) |
| [徳丸本VMに1行追加するだけでメールアドレス改ざんの実習環境を作ろう](../sources/notes/1MpNWGLTP1g.md) | 0〜632 | [account-update-authorization-check](../skills/account-update-authorization-check/SKILL.md) |
| [徳丸本実習環境Docker版をWindows10/11に30分で導入する](../sources/notes/07k-7Q2xGzY.md) | 1〜1497 | [manual-web-vulnerability-assessment](../skills/manual-web-vulnerability-assessment/SKILL.md) |
| [安全でないデシリアライゼーション入門～基礎編～](../sources/notes/fwk-aThG6ik.md) | 1〜539 | [untrusted-deserialization-review](../skills/untrusted-deserialization-review/SKILL.md) |
| [安全でないデシリアライゼーション入門～応用編～](../sources/notes/KwaMa5b9_5E.md) | 0〜1090 | [untrusted-deserialization-review](../skills/untrusted-deserialization-review/SKILL.md) |
