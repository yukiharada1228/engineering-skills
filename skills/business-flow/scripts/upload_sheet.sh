#!/bin/bash
# xlsx を Google スプレッドシートに取り込む（ego-browser で、ログイン中の本人として操作する）。
# 使い方: upload_sheet.sh <xlsxの絶対パス> <タイトル> [既存スプレッドシートのURL]
# URLを渡すと、同じURLのまま中身を全部置き換える。共有の設定は変えない。
set -eu
XLSX=$1 TITLE=$2 URL=${3:-https://docs.google.com/spreadsheets/create}
case "$XLSX" in /*) ;; *) echo "xlsxは絶対パスで渡す" >&2; exit 2;; esac
[ -f "$XLSX" ] || { echo "ファイルがない: $XLSX" >&2; exit 2; }
CFG=$(python3 -c 'import json,sys; print(json.dumps(sys.argv[1:]))' "$XLSX" "$TITLE" "$URL")
ego-browser nodejs <<EOF
const [xlsx, title, url] = $CFG;
const task = await createTaskSpace("business-flow " + Date.now());
const page = task.page("p1");
const shot = async (m) => { let f = "撮れなかった"; try { f = await page.screenshot(); } catch {} throw new Error(m + " 画面: " + f); };
const until = async (fn, m, ms = 30000) => {
  for (const t = Date.now(); Date.now() - t < ms; ) { const v = await fn(); if (v) return v; await page.waitForTimeout(500); }
  await shot(m);
};
// 画面の要素を、いまのスナップショットの ref で探す（取り込み画面は iframe の中にある）
const ref = async (re) => (await page.snapshot()).split("\n").filter((l) => re.test(l)).map((l) => l.match(/\[ref=(\d+)/)?.[1]).filter(Boolean).pop();
await page.goto(url);
await page.waitForSelector("#docs-file-menu", { timeout: 45000 });
await page.waitForTimeout(2000);
await page.click("#docs-file-menu");
const at = await until(() => page.evaluate(() => {
  const e = [...document.querySelectorAll("[role=menuitem]")].find((e) => e.offsetParent && /^(インポート|Import)/.test(e.innerText.trim()));
  if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + 40, r.y + r.height / 2];
}), "インポートのメニューが見つからない");
await page.mouse.click(at[0], at[1], { label: "open import dialog" });
const tab = await until(() => ref(/tab .*name="(アップロード|Upload)"/), "アップロードのタブが見つからない");
await page.click("@" + tab);
const btn = await until(() => ref(/button .*name="(参照|Browse)"/), "参照ボタンが見つからない");
const chooser = page.waitForFileChooser({ timeout: 15000 });
await page.click("@" + btn);
await (await chooser).setFiles(xlsx);
// 表示中の要素のうち、文字がぴったり合うものの中心を返す
const spot = (re, sel) => page.evaluate(({ src, sel }) => {
  const e = [...document.querySelectorAll(sel)].filter((e) => e.offsetParent && !e.closest(".goog-menuitem-disabled")).find((e) => new RegExp(src).test(e.innerText.trim()));
  if (!e) return null; const r = e.getBoundingClientRect(); return [r.x + r.width / 2, r.y + r.height / 2];
}, { src: re, sel });
const BTN = "button,[role=button]", REPLACE = "^(スプレッドシートを置換する|Replace spreadsheet)";
await until(() => spot("^(データをインポート|Import data)$", BTN), "取り込みの確認画面が出ない");
// 既存のシートへの差し替えでは、置き換え先が選ばれていないことがある
const chosen = () => ref(/^(?!.*(menuitem|dialog)).*listbox "(インポート場所|Import location)/);
const box = await chosen();
if (box) {
  await page.click("@" + box);
  const item = await until(() => spot(REPLACE, ".goog-menuitem"), "「スプレッドシートを置換する」が選べない");
  await page.mouse.click(item[0], item[1], { label: "choose replace spreadsheet" });
  await page.waitForTimeout(800);
}
await until(async () => /(text|listbox|combobox\w*) .*(スプレッドシートを置換する|Replace spreadsheet)/.test(await page.snapshot()), "置き換え先が「スプレッドシートを置換する」にならない");
const go = await spot("^(データをインポート|Import data)$", BTN);
await page.mouse.click(go[0], go[1], { label: "import data" });
await page.waitForTimeout(2500);
const ok = await spot("^(OK|はい|続行|置換|データをインポート|Import data)$", ".modal-dialog button, .modal-dialog [role=button]");
if (ok) await page.mouse.click(ok[0], ok[1], { label: "confirm replacing data" });
await until(() => page.evaluate(() => [...document.querySelectorAll(".docs-sheet-tab-name")].some((e) => e.innerText === "アクティビティ図")), "取り込みが終わらない", 45000);
const name = 'input[aria-label="名前を変更"], input[aria-label="Rename"]';
await page.fill(name, title);
await page.press(name, "Enter");
await page.waitForTimeout(4000);
const base = (await page.url()).split("/edit")[0];
const pdf = xlsx.replace(/\.xlsx$/, "") + "_確認用.pdf";
await page.fetch(base + "/export?format=pdf&portrait=true&fitw=true&gridlines=false&size=A3", { saveAs: pdf });
console.log("URL: " + base + "/edit");
console.log("確認用PDF: " + pdf);
await task.finish({ keep: [] });
EOF
