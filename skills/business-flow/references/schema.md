# flow.json の形

source-id: maintainer-business-flow-skills-2026

```json
{
  "title": "経費精算の業務フロー",
  "actors": [{"id": "staff", "name": "申請する人"}],
  "nodes": [
    {"id": "n1", "type": "start", "actor": "staff", "label": "経費が発生", "status": "confirmed", "evidence": "原文の引用"},
    {"id": "n2", "type": "action", "actor": "staff", "label": "申請書を書く",
     "input": "領収書", "output": "申請書", "system": "Excel", "time": "1件10分", "pain": "転記が面倒",
     "status": "confirmed", "evidence": "原文の引用"},
    {"id": "n3", "type": "decision", "actor": "boss", "label": "承認する？", "criteria": "3万円以下で用途が業務",
     "status": "inferred"}
  ],
  "edges": [{"from": "n2", "to": "n3", "via": "メール"}, {"from": "n3", "to": "n2", "condition": "不備あり"}],
  "exceptions": [{"node": "n3", "situation": "上長が不在", "handling": "", "status": "confirmed", "evidence": "原文の引用"}],
  "contradictions": [{"node": "n3", "summary": "上限が、Aさんは5万円、Bさんは3万円", "evidence": "両方の引用", "question": "聞く文"}],
  "questions": [{"node": "n3", "priority": 1, "question": "そのまま読む文", "ask": "上長", "why": "聞く理由", "answer": ""}]
}
```

## 決まり

- **type**: `start`（1つだけ）/ `action` / `decision`（行き先2つ以上、`edges` に `condition` が必須）/ `end`（複数可）
- **actors**: 左から、流れに出てくる順に並べる。線の交差が減る。部署や役割で書き、個人名は、その人にしかできない作業のときだけ使う。
- **担当者が分からない作業**: `{"id": "unknown", "name": "担当者不明"}` のレーンに置く。想像で誰かに割り当てない。
- **nodes の並び**: 問題なく終わる本筋を（終了まで）先に、差し戻しや例外の作業を後ろに書く。本筋が線でつながりやすい。
- **本筋の決まり方**: 図は1枚で、本筋がまっすぐ下に、例外がその横に並ぶ。本筋は、開始から「nodes で先に書かれた行き先」をたどって決まる。違う道が選ばれたら、本筋の線に `"main": true` を付ける。
- **分かれる所**: どちらか一方に進むなら、必ず `decision` を置いて `condition` を書く。作業から条件なしで2本以上出すと「両方を並行して進める」という意味になり、太い横棒で描かれる。並行した枝が全部そろう所は、待ち合わせの横棒になる。1つの `decision` の行き先は3つまで。4つ以上は線が重なるので、2段に分ける。
- **condition**: 図では [ ] の中に出る。「はい／いいえ」より、「在庫あり」「不備がある」のように、それだけで読める言葉にする。10文字くらいまで。
- **伝聞**: 「〜してると思います」と他の人の作業を話したものは、引用を付けて `inferred` にする。
- **edges の status**: つながりが推測のときは `"status": "inferred"` を付ける。線が灰色になる。
- **label**: 15文字くらいまで。「〜する」で書く。1つに2つの作業を入れない。
- **status**: `confirmed` は `evidence` が必須。`evidence` は文字起こしの**連続した1か所**をそのまま写す（途中を省略してつなげない）。
- **contradictions の evidence** は照合されない。両方の発言を並べて書く。
- 分からない項目は書かないか、空文字にする。「不明」と書くと、埋まっている扱いになる。
- **via**: 担当者が変わるときの渡し方（メール、紙を机に置く、システムの通知など）。
- 確認する作業と、その結果の分岐は分ける（「内容を確認する」→「不備がある？」）。
- 2回目以降は、同じ作業の `id` を変えない。答えが出た質問は `answer` に書き、消さない（「回答済み」のシートに分かれる）。
- **exceptions か nodes か**: 担当や行き先が変わり、動きが分かっているものは図（nodes）に入れる。動きが分からないもの、めったに起きないものは `exceptions` だけにする。
- **いつするか分からない作業**: 一番近い作業の後に置き、前後の `edges` を `inferred` にして、時点を質問に入れる。

