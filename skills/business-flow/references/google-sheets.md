# Googleスプレッドシートにする

source-id: maintainer-business-flow-skills-2026

お客さんの情報をGoogleドライブに置いてよいか、使う人の了承を得てから行う。だめなら xlsx のまま渡す。

```bash
<skill>/scripts/upload_sheet.sh /絶対パス/業務名.xlsx "○○の業務フロー"            # 新規
<skill>/scripts/upload_sheet.sh /絶対パス/業務名.xlsx "○○の業務フロー" <既存のURL>  # 同じURLで差し替え
```

- 使う人がログインしている ego lite（`ego-browser`）を使う。
- **差し替えると、シートの中身は全部入れ替わる。** 「回答」欄やお客さんの直しが入っていることがあるので、先に今の内容を読み、flow.json に写してから行う。
- 出力の「確認用PDF」を画像にして、文字切れと線の重なりを見る。確認が終わったら、PDFは消してよい。
  ```bash
  uv run --with pypdfium2 --with pillow python -c "import sys,pypdfium2 as p; [d.render(scale=1.6).to_pil().save(f'{sys.argv[2]}/{i}.png') for i,d in enumerate(p.PdfDocument(sys.argv[1]))]" 確認用.pdf 出力フォルダ
  ```
- 新規のファイルは本人だけに見える。共有は使う人が画面で行う。共有する前に、「聞く理由」や「根拠になった発言」をお客さんに見せてよいかを見てもらう。
- 取り込みに使った xlsx の写しが、マイドライブの直下に残る。差し替えのたびに増えるので、終わったら自分が上げた分だけ（名前と作成時刻、IDで確かめて）ゴミ箱に移す。
- 失敗したら、エラーに出る画面の画像を見る。Google側の画面が変わっていたら、画面を見ながら「ファイル → インポート → アップロード → スプレッドシートを置換する」を手で進める。

