---
name: csrf-defense-selection
description: 自分が管理するWebアプリやAPIのCSRF対策を選ぶ・レビューするとき、認証情報が自動送信されるか、フレームワーク保護、トークン方式、SameSite、Origin・Fetch Metadataの検証、GETでの更新の有無を点検する。
---

# CSRF対策を構成に合わせて選ぶ

DRAFT: 字幕全文に基づく独自の手順。音声付き全編視聴・映像照合は未実施。登壇者の公式・監修済みSkillではない。出典は[徳丸浩のライブ（OWASP CSRF防御チートシートを読む）の出典メモ](references/IL5Im3mzz1o.md)と、SameSiteの補足として[セキュリティヘッダのライブの出典メモ](references/NRaU_dRvncQ.md)。2021年のチートシートへの評価を、2026-12-15時点の現行版で補正している。

## 使う場面

- 新しい更新処理やAPIのCSRF対策を決めるとき、既存の対策をレビューするとき。
- CSRFの診断指摘を確認し、修正案を判断するとき。

Cookieの属性・中間者・DNSリバインディングの詳細はG3の主題（Cookie・CORS）で扱う。CORSの不具合調査はcors-diagnosis、Next.jsのServer Actionsの認可はnext-app-router-data-securityを使う。

## 影響を受けるか判定する

CSRFは、ブラウザが自動で付ける認証情報（Cookieのセッション、Basic認証、クライアント証明書、社内IPでの許可等）で、状態を変える処理が実行できるときに起きる。`Authorization: Bearer`をJavaScriptで明示的に付けるだけのAPIは通常対象外だが、Cookieも併用していれば対象になる。状態変更の入口（フォーム、API、WebSocketの接続、ログイン・ログアウト等）を列挙する。

## 方式を選ぶ

1. フレームワーク組み込みのCSRF保護を、既定どおりに全更新処理へ適用する。独自の除外や自作の照合で弱めない。
2. ステートフル（サーバーにセッションがある）なら、セッションに保存したトークンを要求ごとに照合する方式を基本にする。
3. ステートレスでCookieを使い続けるなら、セッションに結び付けたHMAC署名付きのdouble submit cookieにする。Cookieとパラメータの一致だけを見る素朴な方式は、サブドメインやHTTP経由でCookieを上書きされると突破されるため使わない。トークンCookieには`__Host-`接頭辞とSecureを付ける。
4. Cookieを使う理由が薄いAPIなら、Bearerトークンへ切り替えることも比較する。トークンの保存場所はXSS時の被害とあわせて別途判断する。
5. 最新ブラウザだけを対象にする場合、`Sec-Fetch-Site`による拒否を主たる判定に使える。ヘッダがない場合のOrigin/Refererでの判定を必ず用意する。

Origin/Refererの照合、SameSite、カスタムヘッダは多層防御として組み合わせる。ヘッダがない、または`Origin: null`の要求を同一オリジンとみなさない。カスタムヘッダ方式はプリフライトに依存するため、CORSで任意のオリジンや全サブドメインを資格情報付きで許可していないか確認する。

## SameSiteを過信しない

セッションCookieには`SameSite=Lax`（または業務上可能なら`Strict`）を明示する。Chromium系は未指定時にLaxとして扱うが、発行から2分以内のCookieはトップレベルのクロスサイトPOSTでも送られる例外があり、他のブラウザが同じ既定とは限らない。`SameSite=None`のCookie、同一サイト内の別サブドメイン、HTTPSを強制していない構成ではSameSiteの防御が働かない場合がある。SameSiteだけでトークン等の対策を省かない。

## GETで状態を変えない

ルーティングで更新処理がPOST等だけに限定されているか確認する。Laxでは別サイトからのGET遷移でCookieが送られるため、GETで更新できるとSameSiteの防御が無効になる。

## XSSとは分けて扱う

XSSがあれば同一オリジンのscriptがトークンを読めるため、どのCSRF対策も破られる。これはCSRF対策の不備ではなくXSSとして[xss-defense-review](../xss-defense-review/SKILL.md)で直す。CSRFの対策で、XSSを防ぐ目的のHttpOnly等を代用しない。

## 検証する結果

自分の管理する検証環境で次を確かめる。

- 開発者ツールでセッションCookieのSameSite・Secure・HttpOnlyと、トークンCookieの接頭辞を確認する。
- 各更新処理について、トークンなし・別セッションのトークン・改ざんしたトークンで拒否され、データが変わらないこと。
- POSTの要求をGETに変えて送り、更新されないこと（プロキシやルーター定義で確認）。
- 別オリジンから送った場合の`Sec-Fetch-Site`・Origin判定で拒否されること。
- CORSの許可オリジンと資格情報の設定。

## 成果物

状態変更の入口一覧、自動送信される認証情報、採用方式とその理由、SameSite等の属性、GETで更新されないことの確認結果、未確認のブラウザや経路を残す。
