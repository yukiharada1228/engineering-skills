# TAKT

nrslib/takt「TAKT Agent Koordination Topology」。[リポジトリ](https://github.com/nrslib/takt)。2026-12-12にmainブランチのREADME、docs/cli-reference.md、docs/workflows.mdを確認。版番号は特定できず、インストール・実行は未実施。MITライセンス。

## 文書に書かれていること

- AIコーディングエージェントの計画・実装・レビュー・修正ループ・人の確認点・権限・出力契約をYAMLのワークフローとして定義するCLI。各stepはpersona、権限、文脈、遷移ルールを持ち、`rules`の`next`で他のstepか`COMPLETE`/`ABORT`へ進む。レビューの結果は修正stepへ戻る。
- キューのタスクは既定で隔離したgit worktreeで実行され、ログとレポートが残る。
- `takt make`はWorkflow Makerを起動し、新規または既存のワークフローを土台に対話で定義を作る。Executeを選ぶまで書き出さず、成果物は`.takt/make/<時刻>/`に置かれ、タスク・worktree・commit・PRは作らない。`takt workflow doctor`で参照・遷移先・到達不能stepを検証できる。
- `loop_monitors`でreview→fixの循環を監視し、閾値と判定者を設定できる。
- 既定プロバイダはClaude Agent SDK。Codex、Copilot、Cursor等も選べる。プロバイダのAPI費用や利用規約、CIでの事前インストール等の注意がある。

## Skillへの反映

ユーザーメモの「dynamic workflowより効率がよいかも」は未検証の印象として扱い、比較結果として採用しない。固定した手順・レビューの戻り・人の承認点を先に定義する道具の一つとして位置づけ、導入前に版と権限・費用を確認する手順にする。
