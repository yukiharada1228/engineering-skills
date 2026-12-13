#!/usr/bin/env python3
"""Inventory playlists and fetch research inputs with per-video status; no review inference."""
import argparse, concurrent.futures, datetime, json, pathlib, re, subprocess
ROOT=pathlib.Path(__file__).resolve().parents[1]

def read(path):return json.loads(path.read_text())
def write(path,value):
    temp=path.with_suffix(path.suffix+'.tmp')
    temp.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
    temp.replace(path)

def register(playlists, videos):
    by={v['id']:v for v in videos}
    for playlist in playlists:
        for entry in playlist.get('entries',[]):
            ident=entry['id']
            if not re.fullmatch(r'[\w-]{11}',ident):raise ValueError(f'Invalid video ID: {ident}')
            if ident not in by:
                by[ident]={'id':ident,'url':f'https://www.youtube.com/watch?v={ident}',
                    'title':entry['title'],'duration':entry.get('duration'),
                    'requested_speaker':playlist.get('requested_speaker','AIcia Solid Project'),'requested_topic':playlist['requested_topic'],
                    'status':'pending','playlist_ids':[],
                    'review':{'caption_analysis':'pending','full_audiovisual_review':False}}
                videos.append(by[ident])
            if playlist['id'] not in by[ident].setdefault('playlist_ids',[]):
                by[ident]['playlist_ids'].append(playlist['id'])
    return videos

def fetch(ident, executable, media):
    directory=ROOT/'local/raw'/ident;directory.mkdir(parents=True,exist_ok=True)
    captions=list(directory.glob('*.ja-orig.json3')) or list(directory.glob('*.ja.json3'))
    complete=(directory/f'{ident}.info.json').is_file() and bool(captions)
    if not complete or (media and not (directory/f'{ident}.mp4').exists()):
        cmd=[executable,'--continue','--no-progress','--write-info-json','--write-auto-subs','--write-subs',
            '--sub-langs','ja-orig,ja','--sub-format','json3','--retries','2','--extractor-retries','1',
            '--sleep-requests','1','--extractor-args','youtube:lang=ja',
            '-o',str(directory/'%(id)s.%(ext)s')]
        if media:cmd+=['-f','bv*[height<=480]+ba/b[height<=480]','--merge-output-format','mp4']
        else:cmd+=['--skip-download']
        try:
            with (directory/'download.log').open('a') as log:
                result=subprocess.run(cmd+['--',f'https://www.youtube.com/watch?v={ident}'],stdout=log,stderr=log,timeout=3600 if media else 180)
            code=result.returncode
        except subprocess.TimeoutExpired:code=124
    else:code=0
    captions=list(directory.glob('*.ja-orig.json3')) or list(directory.glob('*.ja.json3'))
    status={'id':ident,'metadata':(directory/f'{ident}.info.json').is_file(),
        'captions_downloaded':bool(captions),'media_downloaded':(directory/f'{ident}.mp4').is_file(),'returncode':code}
    if captions:
        lines=[]
        for event in read(captions[0]).get('events',[]):
            value=''.join(s.get('utf8','') for s in event.get('segs',[])).strip().replace('\n',' ')
            if value:lines.append(f"[{event['tStartMs']//1000:05d}] {value}")
        (directory/'transcript.txt').write_text('\n'.join(lines)+'\n');status['caption_lines']=len(lines)
    write(directory/'intake.json',status)
    return status

def merge(videos):
    for video in videos:
        if not video.get('playlist_ids'):continue
        directory=ROOT/'local/raw'/video['id'];metadata=directory/f'{video["id"]}.info.json'
        if metadata.exists():
            info=read(metadata)
            for key in ['title','duration','channel','upload_date']:video[key]=info.get(key)
        intake=directory/'intake.json'
        if intake.exists():
            data=read(intake);review=video.setdefault('review',{})
            review.update({'automatic_japanese_captions_downloaded':data['captions_downloaded'],
                'media_downloaded':data.get('media_downloaded',(directory/f'{video["id"]}.mp4').is_file()),
                'metadata_downloaded':data['metadata'],'last_acquisition_returncode':data['returncode']})
            # Downloading does not promote caption_analysis or human review status.
    return videos

def catalog(playlists,videos):
    by={v['id']:v for v in videos}
    selected=[v for v in videos if v.get('playlist_ids')]
    def count(key):return sum(bool(v.get('review',{}).get(key)) for v in selected)
    reviewed=sum(v.get('review',{}).get('caption_analysis')=='reviewed' for v in selected)
    lines=['# AIcia Solid Project 追加記録','',
        f"{datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).isoformat(timespec='seconds')}時点のmanifestから生成したスナップショット。最新のローカル取得状況は`python3 scripts/playlists.py merge`の後に`report`で確認する。",
        '',f"{len(playlists)}再生リスト、延べ{sum(len(p['entries']) for p in playlists)}本、重複除外{len(selected)}本。実メタデータの総尺は約{sum(v.get('duration') or 0 for v in selected)/3600:.2f}時間。",
        f"日本語字幕取得: {count('automatic_japanese_captions_downloaded')}/{len(selected)}。本体取得: {count('media_downloaded')}/{len(selected)}。字幕精読: {reviewed}/{len(selected)}。",
        '', ('登録動画すべての字幕精読を完了。動画ごとのSkillとの対応は[対応監査](AICIA_COVERAGE.md)を参照。' if selected and reviewed==len(selected) else '未精読の登録動画が残っている。取得済みは精読済みではなく、タイトルだけからSkillを生成しない。')+'元動画・全文字幕はGitに含めない。',
        '', '## 処理する順序','',
        'ユーザー指定により下記の提示順で内容を確認する。取得処理は先行してよい。同じ動画は一度確認し、複数のシリーズから参照する。ベイズ第1回は順序指定前に先行確認した。',
        '', '## 導入可能な追加Skill','',
        '- [因子分析とPCA](../skills/factor-analysis-vs-pca/SKILL.md): 因子分析・PCA・比較の3本。',
        '- [偏相関と無向グラフ](../skills/gaussian-graphical-modeling/SKILL.md): 導入1本。',
        '- [ベイジアンネットワークの仮定](../skills/bayesian-network-assumptions/SKILL.md): 導入1本。',
        '- [SEMのモデル設計](../skills/sem-model-design/SKILL.md): 導入1本。',
        '- [潜在変数のベイズモデル](../skills/bayesian-latent-model-framing/SKILL.md): 導入1本。',
        '- [数量化I〜IV類の選択](../skills/quantification-method-selection/SKILL.md): 導入4本。',
        '- [有限仮説のベイズ更新](../skills/bayes-conditioning/SKILL.md): 第1回のみ。',
        '- [ニューラルネットの学習計画](../skills/neural-training-framing/SKILL.md): 冒頭4本。',
        '- [CNNの設計確認](../skills/cnn-design-check/SKILL.md): 5〜7本目。',
        '- [系列タスクの整理](../skills/sequence-task-framing/SKILL.md): 8〜12本目。',
        '- [CNNブロックの比較](../skills/cnn-block-tradeoffs/SKILL.md): 13〜19本目。',
        '- [言語モデル評価](../skills/language-model-evaluation/SKILL.md): 20本目。',
        '- [単語埋め込みの目的](../skills/word-embedding-objectives/SKILL.md): 21〜22本目。',
        '- [文書ベクトルの推定](../skills/document-vector-inference/SKILL.md): 23本目。',
        '- [系列間のAttention](../skills/attention-alignment-design/SKILL.md): 24本目。',
        '- [文字n-gramによる単語表現を点検する](../skills/subword-embedding-check/SKILL.md): 25本目。',
        '- [翻訳の品質とデコードの負担を評価する](../skills/translation-decoding-tradeoffs/SKILL.md): 26本目。',
        '- [クラスタ別の疎な文書表現を設計する](../skills/sparse-document-vector-design/SKILL.md): 27本目。',
        '- [TransformerのAttentionとマスクを点検する](../skills/transformer-attention-check/SKILL.md): 28〜29本目。',
        '- [文脈表現の層を選んで混合する](../skills/contextual-layer-mixing/SKILL.md): 30本目。',
        '- [言語モデルを下流タスクへ転移する](../skills/language-model-transfer-plan/SKILL.md): 31本目。',
        '- [BERTの事前学習とタスク適用を点検する](../skills/bert-task-adaptation/SKILL.md): 32本目。',
        '- [追加学習なしの言語タスク評価を設計する](../skills/zero-shot-language-evaluation/SKILL.md): 33本目。',
        '- [順序を変える事前学習と系列メモリを整理する](../skills/permutation-memory-pretraining/SKILL.md): 34〜35本目。',
        '- [事前学習の改善要因を切り分ける](../skills/pretraining-comparison-design/SKILL.md): 36本目。',
        '- [パラメータ共有の効果とコストを比較する](../skills/shared-parameter-model-design/SKILL.md): 37本目。',
        '- [言語タスクをテキスト入出力へ揃える](../skills/text-to-text-task-design/SKILL.md): 38本目。',
        '- [言語モデルの規模と計算予算を検討する](../skills/language-model-scaling-plan/SKILL.md): 39本目。',
        '- [疎なAttentionの接続と実行コストを点検する](../skills/sparse-attention-tradeoffs/SKILL.md): GPT-3シリーズ。',
        '- [文脈内の例示と評価条件を設計する](../skills/in-context-example-design/SKILL.md): GPT-3シリーズ。',
        '- [言語モデルの影響と介入を評価する](../skills/language-model-impact-review/SKILL.md): GPT-3シリーズ。',
        '- [等式制約付きの停留点と最適性を点検する](../skills/equality-constrained-stationarity/SKILL.md): 数量化理論の数理編冒頭3本。',
        '- [数量化II類の分散比と固有値問題を点検する](../skills/quantification-discriminant-solver/SKILL.md): 数量化II類の数理4本。',
        '- [数量化III類の重み付き得点とSVD](../skills/categorical-correspondence-scoring/SKILL.md): 数理4本。',
        '- [類似度から数量化IV類の配置を点検する](../skills/similarity-spectral-layout/SKILL.md): 数量化IV類の数理1本。',
        '- [少数回の成功率を尤度と事後分布で評価する](../skills/beta-binomial-estimation/SKILL.md): ベイズ統計第2〜5回。',
        '- [成功率の個体差と観測誤差](../skills/hierarchical-rate-estimation/SKILL.md): ベイズ統計第6回。',
        '- [語の頻度と長さから検索順位を診断する](../skills/lexical-search-ranking-diagnosis/SKILL.md): 自然言語処理の検索3本。',
        '- [BLEUを再現可能な条件で比較する](../skills/bleu-evaluation-protocol/SKILL.md): BLEU解説1本。',
        '- [ブラウン運動とSDEの時間刻み](../skills/brownian-sde-simulation/SKILL.md): 確率微分方程式第1〜2回。',
        '- [伊藤積分の評価点と変数変換](../skills/ito-integral-transform/SKILL.md): 確率微分方程式第3〜4・6〜7回。',
        '- [ブラック＝ショールズのモデルと解](../skills/black-scholes-model-check/SKILL.md): 確率微分方程式第5回の導出・解法。',
        '- [漸化式を固有基底へ移して解く](../skills/linear-recurrence-eigenbasis/SKILL.md): 時系列分析第1〜2回。',
        '- [ARMAの誤差項とショックの持続を調べる](../skills/arma-shock-dynamics/SKILL.md): 時系列分析第3回。',
        '- [VARで条件付きの予測関係を調べる](../skills/var-predictive-causality/SKILL.md): 時系列分析第4回。',
        '- [VARの応答とショックの識別を点検する](../skills/var-impulse-response-identification/SKILL.md): 時系列分析第5回。',
        '- [行列積の列・行・形状を対応させる](../skills/matrix-vector-interpretation/SKILL.md): 行列第1〜3回。',
        '- [列ベクトルの係数を連立方程式で取り出す](../skills/basis-coordinate-recovery/SKILL.md): 行列第4〜5回。',
        '- [固有基底で線形変換と反復計算を点検する](../skills/eigenbasis-operator-check/SKILL.md): 行列第6〜7回。',
        '- [対称行列の二次形式を直交方向へ分解する](../skills/symmetric-quadratic-decomposition/SKILL.md): 行列第19・22回。',
        '- [強化学習の課題と方策を定義する](../skills/reinforcement-task-framing/SKILL.md): 強化学習第1〜5・8回。',
        '- [期待割引収益と方策の価値を点検する](../skills/discounted-policy-value-check/SKILL.md): 強化学習第6〜8回。',
        '- [ベルマン方程式の平均・最大化・境界を点検する](../skills/bellman-backup-check/SKILL.md): 強化学習第9〜10回。',
        '- [表形式のMDPを方策反復・価値反復で解く](../skills/tabular-mdp-planning/SKILL.md): 強化学習第11〜12回。',
        '- [一段のTD更新で固定方策の価値を推定する](../skills/tabular-td-prediction/SKILL.md): 強化学習第13回。',
        '- [Q学習とSARSAの標的・探索・評価を分ける](../skills/tabular-td-control/SKILL.md): 強化学習第14〜16回。',
        '- [n-step収益とλ-returnの範囲・重みを点検する](../skills/multistep-return-check/SKILL.md): 強化学習第17〜18回。',
        '- [累積traceの更新と前方・後方の関係を点検する](../skills/eligibility-trace-check/SKILL.md): 強化学習第19〜21回（第20回は前後編）。',
        '- [深層強化学習の近似対象と目的を対応させる](../skills/deep-rl-objective-framing/SKILL.md): 強化学習第22回。',
        '- [方策勾配の目的・標本分布・baselineを点検する](../skills/policy-gradient-estimator-check/SKILL.md): 強化学習第23回・第24回前半。',
        '- [平均報酬の方策勾配と差分価値の条件を点検する](../skills/average-reward-policy-check/SKILL.md): 強化学習第24回後半。',
        '- [REINFORCEの収益標的と更新を点検する](../skills/reinforce-monte-carlo-update/SKILL.md): 強化学習第25回。',
        '- [Actor-Criticの標的・勾配・traceを点検する](../skills/actor-critic-update-check/SKILL.md): 強化学習第26〜27回。',
        '- [DQNの訓練標的とデータ処理を点検する](../skills/dqn-training-check/SKILL.md): 強化学習第28回。',
        '- [決定論的方策勾配の微分と訪問重みを点検する](../skills/deterministic-policy-gradient-check/SKILL.md): 強化学習第29回前後編。',
        '- [TRPOの代理目的とKL制約を点検する](../skills/trpo-update-check/SKILL.md): 強化学習第30回。',
        '- [DDPGの行動・標的・勾配を点検する](../skills/ddpg-update-check/SKILL.md): 強化学習第31回。',
        '- [Double DQNの選択と評価を点検する](../skills/double-dqn-target-check/SKILL.md): 強化学習第32回。',
        '- [優先度付きreplayの確率と重みを点検する](../skills/prioritized-replay-check/SKILL.md): 強化学習第33回。',
        '- [Dueling Qの分解と勾配を点検する](../skills/dueling-q-decomposition-check/SKILL.md): 強化学習第34回。',
        '- [ゲームの方策・価値学習](../skills/game-policy-value-training/SKILL.md)、[方策・価値MCTS](../skills/policy-value-mcts-check/SKILL.md): 強化学習第35回。',
        '- [A3Cの局所学習と共有更新](../skills/a3c-worker-update-check/SKILL.md): 強化学習第36回。',
        '- [ICMの予測・報酬・勾配](../skills/intrinsic-curiosity-check/SKILL.md): 強化学習第37回。',
        '- [PPO-Clipの標本・分岐・更新幅](../skills/ppo-clip-update-check/SKILL.md): 強化学習第38回。',
        '- [Categorical DQNの分布標的と投影](../skills/categorical-dqn-projection-check/SKILL.md): 強化学習第39回。',
        '- [NoisyNetのパラメータ摂動と再抽選](../skills/noisy-network-exploration-check/SKILL.md): 強化学習第40回。',
        '- [logitの差と確率の変化](../skills/logit-probability-check/SKILL.md): 解析学のsigmoid・softmax。',
        '- [誤差評価からε–δの証明を完成する](../skills/epsilon-delta-proof-check/SKILL.md): 解析学のε–δ論法。',
        '- [生成対象の分布と潜在変数の整理](../skills/generative-latent-model-framing/SKILL.md): 生成モデル第1〜2回。',
        '- [KLの向きと損失の点検](../skills/kl-divergence-objective-check/SKILL.md): 生成モデル第3回。',
        '- [ELBOの分解と学習目的の点検](../skills/elbo-objective-check/SKILL.md): 生成モデル第4〜5回。',
        '- [二値ボルツマンマシンの分布と予測の点検](../skills/boltzmann-joint-model-check/SKILL.md): 生成モデル第6回。',
        '- [ボルツマン学習の二つの相の照合](../skills/boltzmann-learning-phase-check/SKILL.md): 生成モデル第7回。',
        '- [DBNの生成・推定・学習の点検](../skills/deep-belief-training-check/SKILL.md): 生成モデル第8回。',
        '- [VAEの損失と再パラメータ化の点検](../skills/vae-reparameterization-check/SKILL.md): 生成モデル第9回。',
        '- [GANの目的関数と交互更新の点検](../skills/gan-alternating-update-check/SKILL.md): 生成モデル第10回。',
        '- [NICEの可逆変換と密度の照合](../skills/nice-density-transform-check/SKILL.md): 生成モデル第11回。',
        '- [拡散の前向き過程と逆生成の点検](../skills/diffusion-process-check/SKILL.md): 生成モデル第12回。',
        '- [拡散モデルのELBOと学習損失の点検](../skills/diffusion-elbo-training-check/SKILL.md): 生成モデル第13回。',
        '- [画素の自己回帰生成の点検](../skills/pixel-autoregressive-check/SKILL.md): 生成モデル第14回。',
        '- [アフィン結合の密度の点検](../skills/affine-coupling-density-check/SKILL.md): 生成モデル第15回。',
        '- [変分Flowの事後分布の点検](../skills/variational-flow-posterior-check/SKILL.md): 生成モデル第16回。',
        '- [最適輸送による分布の距離の点検](../skills/optimal-transport-distance-check/SKILL.md): 生成モデル第17回。',
        '- [Wasserstein criticの学習の点検](../skills/wasserstein-critic-training-check/SKILL.md): 生成モデル第18回。',
        '', 'いずれもDRAFT。字幕の確認範囲・代表映像の有無・独自補足は各referenceに記録した。',
        '', '```sh',"npx skills add yukiharada1228/engineering-skills --skill factor-analysis-vs-pca",
        'python3 scripts/playlists.py merge','python3 scripts/playlists.py report','python3 scripts/playlists.py catalog','```','']
    for number,playlist in enumerate(playlists,1):
        entries=playlist['entries']
        done=sum(by[e['id']].get('review',{}).get('caption_analysis')=='reviewed' for e in entries)
        lines += [f"## {number}. {playlist['requested_topic']}",'',
            f"[再生リスト]({playlist['url']}) / {len(entries)}本 / 字幕精読 {done}本",'',
            '| 順 | 動画 | 字幕 | 本体 | 内容確認 |','|---:|---|---|---|---|']
        for index,entry in enumerate(entries,1):
            video=by[entry['id']];review=video.get('review',{})
            title=(video.get('title') or entry['title']).replace('|','／').replace('\n',' ')
            status='[字幕精読](../sources/notes/'+video['id']+'.md)' if review.get('caption_analysis')=='reviewed' else '未精読'
            lines.append(f"| {index} | [{title}]({video['url']}) | {'取得' if review.get('automatic_japanese_captions_downloaded') else '未取得'} | {'取得' if review.get('media_downloaded') else '未取得'} | {status} |")
        lines.append('')
    (ROOT/'docs/AICIA_PLAYLISTS.md').write_text('\n'.join(lines)+'\n')

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('action',choices=['add','register','fetch','merge','report','catalog'])
    parser.add_argument('--yt-dlp',default='yt-dlp')
    parser.add_argument('--media',action='store_true')
    parser.add_argument('--url')
    parser.add_argument('--topic')
    parser.add_argument('--speaker',default='AIcia Solid Project')
    parser.add_argument('--workers',type=int,choices=[1,2],default=1)
    parser.add_argument('--id',action='append')
    args=parser.parse_args()
    manifest=ROOT/'sources/videos.json';videos=read(manifest);playlists=read(ROOT/'sources/playlists.json')
    if args.action=='add':
        if not args.url or not args.topic:parser.error('add requires --url and --topic')
        match=re.search(r'[?&]list=([A-Za-z0-9_-]+)',args.url)
        if not match:parser.error('Missing playlist ID')
        ident=match[1];url=f'https://www.youtube.com/playlist?list={ident}'
        result=subprocess.run([args.yt_dlp,'--flat-playlist','--dump-single-json','--',url],capture_output=True,text=True,check=True,timeout=180)
        info=json.loads(result.stdout)
        playlist={'id':ident,'url':url,'requested_topic':args.topic,'requested_speaker':args.speaker,
            'title':info.get('title'),'entries':[{k:e.get(k) for k in ['id','title','duration','availability']} for e in info.get('entries',[]) if e and e.get('id')]}
        if any(p['id']==ident for p in playlists):
            playlists=[playlist if p['id']==ident else p for p in playlists]
        else:
            playlists.append(playlist)
        # Preserve previously registered videos and their review history on refresh.
        updated=register(playlists,videos)
        write(ROOT/'sources/playlists.json',playlists);write(manifest,updated)
        print(f'Registered {ident}: {len(playlist["entries"])} entries')
    elif args.action=='register':write(manifest,register(playlists,videos))
    elif args.action=='fetch':
        ids=list(dict.fromkeys(e['id'] for p in playlists for e in p.get('entries',[])))
        if args.id:
            unknown=set(args.id)-set(ids)
            if unknown:parser.error(f'Unknown IDs: {sorted(unknown)}')
            ids=[i for i in ids if i in args.id]
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            for result in pool.map(lambda i:fetch(i,args.yt_dlp,args.media),ids):print(json.dumps(result),flush=True)
        write(manifest,merge(read(manifest)))
    elif args.action=='merge':write(manifest,merge(read(manifest)))
    elif args.action=='catalog':catalog(playlists,videos)
    else:
        selected=[v for v in videos if v.get('playlist_ids')]
        print(json.dumps({'playlists':len(playlists),'playlist_entries':sum(len(p.get('entries',[])) for p in playlists),
            'unique_videos':len(selected),'duration_seconds':sum(v.get('duration') or 0 for v in selected),
            'captions_downloaded':sum(bool(v.get('review',{}).get('automatic_japanese_captions_downloaded')) for v in selected),
            'media_downloaded':sum(bool(v.get('review',{}).get('media_downloaded')) for v in selected),
            'caption_analysis_complete':sum(v.get('review',{}).get('caption_analysis')=='reviewed' for v in selected)},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
