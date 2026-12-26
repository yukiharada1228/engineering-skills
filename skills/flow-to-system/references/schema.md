# events.json の形

source-id: maintainer-business-flow-skills-2026

```json
{
  "title": "設備が故障した時の対応",
  "scenes": [{"id": "main", "name": "問題なく進む流れ"}],
  "aggregates": [{"id": "failure", "name": "故障の対応", "means": "1回の故障の始まりから終わり", "now": "今はどこに残っているか"}],
  "steps": [{"id": "e1", "scene": "main", "actor": "worker", "command": "異常を知らせる", "event": "異常が知らされた",
             "aggregate": "failure", "read": "判断に見る情報", "from": ["n8"]}],
  "policies": [{"id": "p1", "after": "e1", "if": "夜勤で保全係がいない", "then": "e9", "by": "human", "from": ["n9"]}],
  "hotspots": [{"id": "h1", "at": "e1", "kind": "ask", "summary": "社内向けの説明", "node": "n1",
                "priority": 2, "question": "そのまま読む文", "ask": "班長", "why": "聞く理由"}],
  "terms": [{"term": "対応の終わり", "meaning": "", "status": "split", "from": ["n5"], "avoid": ["完了"],
             "uses": [{"who": "班長", "means": "ラインが動いた時", "evidence": "原文の引用"}], "question": "確かめる質問", "note": "", "code": ""}],
  "skipped": [{"node": "n5", "reason": "流れの終わりの印"}]
}
```

- **steps**: シーンごとに、起きる順。`event` は過去形（〜た）。`actor` と `from` は flow.json の id。
- **要確認**は `from` の作業から自動で付く（1つでも `inferred` なら要確認）。発言にないものを足した時は `"status": "inferred"` を書く。
- **read**: 話に出た物だけ。頭の中の経験なら「（経験）」と書く。空欄は「分からない」。
- **policies.by**: `rule`（決まりとして話された）/ `human`（人がその場で決めている）。
- **aggregates**: 候補。名前の一致だけで決めず、始まりと終わりが同じものをまとめる。
- **terms.status**: `split`（意味が割れている。`uses` が2つ以上）/ `check`（まだ確かめていない）/ `agreed`（お客さんが確かめた。`agreed_by` に誰といつ、が必須）。
- **terms.uses.evidence**: flow.json の `evidence` にある文だけ。なければ空にする。
- **terms.question**: `questions` か `ask` のホットスポットにある文。まだ質問がなければ空にする（シートに「質問なし」と出る）。
- **terms.avoid**: 使わない言葉。コマンド・イベント・まとまりの名前と完全に同じなら点検でエラーになる。
- **terms.said_as**: 発言での形（「様子を見る」なら「様子を見」）。見出しは普通の形で書く。
- **terms.answer_to**: 聞き手の質問への答えとして割れている時に、その質問の要点を書く（発言に見出しの言葉が出ないため）。
- **terms.coined**: 現場の発言にない、こちらで付けた言葉なら `true`。
- **hotspots.kind**: `ask`（質問に戻す。`question`・`ask`・`why`・`node`・`priority` が必須）/ `covered`（`covered_by` に既存の質問文）/ `decide`（社内で決める）/ `later`（今回は入らない）。
- **hotspots.lens**: 決まりとの違いを見る印は `"rule"`。`ask`・`covered`・`later` のどれにも付けられる。
- **priority**: 未回答の質問の中で何番目に入れるか。後ろの質問はずれる。

