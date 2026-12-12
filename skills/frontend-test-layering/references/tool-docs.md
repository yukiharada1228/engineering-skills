# テスト関連の公式資料の確認

source-id: maintainer-notes-design-frontend-2026

2026-12-12に確認。版により変わるため、導入時に利用する版の文書を再確認する。

- [Testing Library queries priority](https://testing-library.com/docs/queries/about#priority): `getByRole`を最優先とし、`getByTestId`はroleやtextで特定できない場合の最後の手段とする。
- [Playwright test.fixme](https://playwright.dev/docs/api/class-test): 「直す予定」として印を付け、その呼出し以降を実行しない。失敗を期待して実行する`test.fail()`とは別。Vitestで未実装の観点を並べる場合は`test.todo`を使う。
- [Vitest環境](https://vitest.dev/guide/environment): `// @vitest-environment jsdom`等の制御コメントでファイルごとに環境を選べる。
- [Vitest projects](https://vitest.dev/guide/projects): `projects`の各項目に`include`と`environment`を設定し、ファイル名のパターンで実行環境と設定を分けられる。
- [MSW setupServer](https://mswjs.io/docs/api/setup-server): Node環境のテストでは`msw/node`の`setupServer`を使う。ブラウザ側のworker APIの文書は確認時にページを取得できなかった。
- [Oxlint plugins](https://oxc.rs/docs/guide/usage/linter/plugins.html): jsx-a11yは組込みで既定は無効。
