---
name: security-header-evaluation
description: 自分が管理するサイトのセキュリティ関連レスポンスヘッダを設定・レビューするとき、または診断結果のヘッダ指摘の重大度を判断するとき、Referrer-Policy・HSTS・nosniff・X-Frame-Options/frame-ancestors・X-XSS-Protectionの効果と副作用を現行仕様で評価する。
---

# セキュリティヘッダの効果を評価する

DRAFT: 字幕全文に基づく独自の手順。音声付き全編視聴・映像照合は未実施。登壇者の公式・監修済みSkillではない。出典は[徳丸浩のライブ（セキュリティのHTTPレスポンスヘッダ）の出典メモ](references/NRaU_dRvncQ.md)。2024年の評価をOWASP HTTP Headers Cheat SheetとMDNで補正している。

## 使う場面

- 新規サイトのヘッダ方針を決めるとき、既存設定を見直すとき。
- 診断報告にヘッダの未設定が並び、修正の優先度や重大度を判断するとき。

CSPの設計そのもの、CORSの調査（cors-diagnosis）、Cookie属性の詳細は扱わない。

## 判断の基本

ヘッダの有無で安全性を判定せず、どの攻撃をどの条件で防ぐか、現行ブラウザがそのヘッダを実装しているか、既定値で既に守られているか、副作用は何かを個別に書く。ヘッダは脆弱性の修正の代わりではない。

## ヘッダ別の判断

- Referrer-Policy: 主要ブラウザの既定は`strict-origin-when-cross-origin`で、クロスオリジンにはパスやクエリを送らない。OWASPは既定に頼らず同値を明示することを勧める。遷移元のオリジンも知られたくないなら`same-origin`や`no-referrer`を選ぶ。`unsafe-url`や`no-referrer-when-downgrade`を明示していないか確認する。根本はURLにセッションID等の秘密を載せないこと。
- Strict-Transport-Security: サーバー側のHTTPSリダイレクトでは、最初のHTTP通信を中間者に奪われる攻撃（盗聴・改ざん、Cookieの上書き、SameSiteの回避）を防げない。全体が常時HTTPSなら設定する。証明書の失効・誤設定時にmax-ageの間接続できなくなること、`includeSubDomains`でHTTPのみのサブドメインが使えなくなること、preloadは取り消しに時間がかかることを確認し、短いmax-ageから段階的に延ばす。
- X-Content-Type-Options: `nosniff`を設定し、全レスポンスのContent-Typeを正しくする。誤ったMIME型で読み込んでいたscript等が動かなくなるため、導入前に全画面を試験する。
- X-Frame-Options / CSP frame-ancestors: クリックジャッキング対策。対応ブラウザではframe-ancestorsが優先する。埋め込みを許さないなら`DENY`/`'none'`、許すなら許可先を限定する。ブラウザのCookie保護で攻撃が成立しにくい場合も増えたが、`SameSite=None`のCookieやサードパーティCookieを許可する環境（Chromeは既定で廃止しない方針に転換）が残るため、当面は設定する。
- X-XSS-Protection: 主要ブラウザで機能が廃止され、過去にはフィルタ自体が悪用された。設定しないか`0`にし、XSSは出力側の修正とCSPで扱う（[xss-defense-review](../xss-defense-review/SKILL.md)）。`1; mode=block`を推奨する古いガイドラインを根拠にしない。

## 診断指摘の重大度を決める

ヘッダの欠如だけを一律に高・中にしない。例えばX-Frame-Optionsの欠如は、フレーム内で意味のある操作（投稿、設定変更、購入等）があり、ログイン状態がフレーム内で維持されるかで判断する。HSTSの欠如は、HTTPで到達可能か、Cookieの属性、中間者を想定する利用環境で判断する。根拠が弱い項目は情報レベルとし、理由を併記する。コンプライアンス上の指摘として残す場合も、実際の効果が薄いことを書く。

## 検証する結果

自分の管理する環境で、主要な画面・API・静的ファイル・エラー画面・リダイレクト応答のヘッダを取得し、値が一貫していることを確認する（`curl -sI`やブラウザの開発者ツール）。nosniff導入後に読み込みエラーがないこと、frame-ancestors適用後に正規の埋め込み先が動くこと、HSTSを段階的に延ばす間に証明書とサブドメインの問題がないことを確かめる。

## 成果物

ヘッダごとの設定値、防ぐ攻撃と条件、既定値との差、副作用と試験結果、診断指摘ごとの重大度と根拠、未確認のブラウザを残す。

[ウェブセキュリティ基礎試験の予行問題](references/LMJSU9OlpRo.md)はX-Frame-OptionsやHttpOnly等を問う例題であり、出題時点の知識として読む。現行の推奨は本文と一次資料で確認する。

