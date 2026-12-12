# 動画・Skillを追加する

## 取得と確認

1. `python3 scripts/add_source.py 'https://www.youtube.com/watch?v=XXXXXXXXXXX' --speaker '登壇者' --topic '主題'` で未確認の出典を登録する。
2. Python仮想環境へ `pip install -r requirements-research.txt`。ffmpeg/ffprobeと、yt-dlpが必要とするJSランタイムも用意する。既存の環境を上書きしない。
3. `python3 scripts/prepare.py download --id=XXXXXXXXXXX` で動画・メタデータ・日本語字幕をローカルへ取得する。取得不能なら失敗を記録し、未取得のまま確認済みにしない。
4. `python3 scripts/prepare.py index --id=XXXXXXXXXXX` でタイトル・尺を更新し、全文字幕を時刻付きテキストにする。動画はffprobeで尺を比較し、SHA-256をローカルへ記録する。
5. `python3 scripts/prepare.py frames --id=XXXXXXXXXXX` で補助の静止画を作れる。これは全編視聴の代わりではない。音声・画面を確認し、聞き取れない用語、無音区間、実演の意味を追う。確認した区間・方法・未確認範囲を残す。

## 記事・スライド・リポジトリ・メモを追加する

動画以外の出典は `sources/documents.json` に `id`（英小文字・数字・ハイフン）、`kind`（article / slides / repository / book / user-notes）、`url`、`title`、`author`、`published`、`review`（`status`、`reviewed_on`、`scope`）を登録する。本文を実際に読んだものだけ `status: read` とし、読めた範囲（本文全体、スライドの抽出テキストのみ等）を`scope`へ書く。有料・取得失敗で読めなかった資料は `unreadable` として登録し、Skillの根拠にしない。URLのない聴講メモ等は `user-notes` とし、referenceに `source-id: <id>` を書いて紐付ける。登壇者が記録されていないメモを特定の人の主張として書かない。出典メモは `sources/notes/<id>.md` に置き、referenceへ同じ内容を同梱する。

## 内容の整理

`sources/notes/<id>.md` に、実際の登壇者、主題、話題の時刻リンク、適用条件、未実施の提案、当時の仕様、解釈の限界を書く。自動字幕の誤認識や説明の簡略化をそのまま手順にしない。仕様の補正には対象バージョンの一次資料を使い、講演の主張とは区別する。全文字幕やスライドの転記を配布しない。

`skills/<name>/SKILL.md` は `name` と `description` を持つfrontmatterから始める。概要の要約だけで終わらず、適用する場面、判断の分岐、実際にすること、検証する結果を書き、不要な場面で広く発火させない。詳細は `references/` へ入れ、SKILL.mdからリンクする。Skillを別フォルダへコピーしても参照が成立するようにする。

元動画を追加するたびに新Skillを作る必要はない。判断や利用場面が同じなら既存Skillのreferenceを増やす。異なる場面なら分ける。テーマや登壇者だけで機械的に分類しない。

## 検証と完了条件

- `python3 scripts/validate.py` で配布物とリンクを検証する。
- `npx skills add . --list` でSkillが検出されることを確認する。導入方法はREADMEのnpx skillsを使う。
- `python3 scripts/coverage_audit.py` で精読済み出典から導入可能なSkillまでの対応を監査する。全登録動画の確認完了を検査するときは `--require-complete`、原資料のある環境で字幕ハッシュ・全文再構成と入力の存在も検査するときは `--local` を付ける。
- 現実的な依頼でSkillを試し、判断が変わるか確認する。文章の一致をテストするだけで品質を証明しない。
- 字幕の精読、必要な映像での誤認識の解消、重要な時刻と主張の照合、実務適用の検証が終わるまでDRAFT表示を維持する。音声付き全編確認は必須条件ではなく、実施方法を正確に残す。
- 正式化するときはSkillの状態、manifest、確認記録、導入スクリプトのdraft制御を一貫させて変更する。確認していない出典まで一括で確認済みにしない。

## 再生リストを追加する

```sh
python3 scripts/playlists.py add --yt-dlp .venv/bin/yt-dlp --url 'https://www.youtube.com/playlist?list=PLAYLIST_ID' --topic 'シリーズ名' --speaker '講師名'
python3 scripts/playlists.py fetch --yt-dlp .venv/bin/yt-dlp --workers 1
# 動画本体も取得する場合
python3 scripts/playlists.py fetch --yt-dlp .venv/bin/yt-dlp --media --workers 1
python3 scripts/playlists.py merge
python3 scripts/playlists.py report
```

動画IDで重複を除去し、同じ動画の複数リストへの所属を残す。`--id VIDEO_ID`は複数指定できる。再実行は取得済みの素材を再利用する。`merge`で取得状況だけを反映し、精読済みにはしない。内容確認後、動画ごとの`review.caption_analysis`と出典メモを更新する。未読動画を根拠にSkillを作成しない。取得中断や字幕欠落は`local/raw/<id>/download.log`を確認する。

字幕精読の記録には`reviewed_on`、`caption_review_range_seconds`、確認した`transcript.txt`の`caption_transcript_sha256`を残す。実際の字幕の開始・終了時刻を覆う範囲とし、存在しない0秒の字幕を仮定しない。`full_audiovisual_review`は字幕精読を理由にtrueへ変更しない。Skill・referenceの追加後に`python3 scripts/coverage_audit.py --local --write`と`python3 scripts/playlists.py catalog`で対応表と一覧を更新する。新たな未読動画を登録した場合は、READMEの全件完了表示もその範囲に合わせて更新する。
