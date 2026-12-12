# リンターの公式資料の確認

source-id: maintainer-notes-design-frontend-2026

聴講メモに出たツールの仕様を2026-12-12に公式文書で確認した。版により変わるため、導入時は利用する版の文書を再確認する。

- [Biome設定](https://biomejs.dev/guides/configure-biome/): 設定ファイルとして`biome.json`/`biome.jsonc`等を探索する。jsoncならルールの意図をコメントで残せる。
- [Biome Linter Plugins](https://biomejs.dev/linter/plugins/): `plugins`に`.grit`ファイルを並べ、GritQLのパターンで診断を出せる。書換えによる修正も提案できる。全ファイルに適用され、意味モデルやファイルパスは使えないため、パス単位の依存の向きを表すルールには向かない。安定度の記載はGritQLについて確認できなかった。
- [Oxlint plugins](https://oxc.rs/docs/guide/usage/linter/plugins.html): jsx-a11yは組込みだが既定では無効。設定の`plugins`（指定すると既定集合を上書き）か`--jsx-a11y-plugin`で有効にする。
- [Oxlint JS plugins](https://oxc.rs/docs/guide/usage/linter/js-plugins.html): ESLint v9以降と互換のAPIで独自ルールを書けるが、確認時点ではalpha。
- [import-x no-restricted-paths](https://github.com/un-ts/eslint-plugin-import-x/blob/master/docs/rules/no-restricted-paths.md): `zones`の`target`と`from`でフォルダ間のimportを制限できる。
- [eslint-plugin-boundaries](https://github.com/javierbrea/eslint-plugin-boundaries): フォルダを要素型に分類し、どの型がどの型へ依存できるかを既定拒否で定義できる。
- [ESLint no-restricted-imports](https://eslint.org/docs/latest/rules/no-restricted-imports): import文字列のパターンで制限するため、相対パスを含むフォルダ間の向きを網羅するには不向きな場合がある。
