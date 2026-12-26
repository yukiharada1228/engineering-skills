# 編集できる図をGoogleスライドにする

source-id: maintainer-business-flow-skills-2026

お客さんの情報をGoogleドライブに置いてよいか、使う人の了承を得てから行う。`ego-browser` を使い、画面を見ながら進める（先に `ego-browser skill` を読む）。

1. 保存先のフォルダを開き、「新規 → ファイルのアップロード」で pptx を上げる。
2. 上げた pptx を `https://docs.google.com/presentation/d/<ID>/edit` で開き、「ファイル → Google スライドとして保存」を選ぶ。別のタブに、同じフォルダのGoogleスライドができる。
3. 名前を「〇〇のアクティビティ図」に直し、元の pptx をゴミ箱に移す。IDで選び、選ばれたのがそのファイルだけか確かめてから消す。
4. **編集画面とPDFの両方で見る。** 片方だけで「問題なし」としない。
   - 編集画面: 文字がPDFより少し広く出るので、PDFでは1行でも折り返すことがある。縦長の図は全体表示だと文字が読めないため、画面を大きくして撮り、部分ごとに切り出して全部の文字を見る。
     ```js
     await page.cdp("Emulation.setDeviceMetricsOverride", { width: 1700, height: 2000, deviceScaleFactor: 1.5, mobile: false });
     // スライドを開いて8秒ほど待つ
     const r = await page.cdp("Page.captureScreenshot", { format: "png" });
     (await import("fs")).writeFileSync("/tmp/slide.png", Buffer.from(r.data, "base64"));
     await page.cdp("Emulation.clearDeviceMetricsOverride", {});
     ```
   - PDF: `<URL>/export/pdf` を画像にし、文字切れと線のずれを見る。
   - 折り返していたら、文字の枠を広げるか、1行に収まる短い言い方にする。文の途中に改行を入れて合わせない。直したら、もう一度両方で見る。
   - 灰色の箱の「（推測）」が2行目に出るのは正しい。「掛」などの下の赤い波線はスペルチェックで、PDFとスライドショーには出ない。

- 矢印は箱の接続点につながっていて、箱を動かすとついてくる。条件や問いの文字は別の部品なので、ついてこない。
- 並行の太い横棒と、曲がりの多い一部の線は、箱につながらない。動かしたら線も手で直す。
- **作り直すと別のファイルになり、手で直した内容は入らない。** 先に今のスライドを読み、直しを flow.json に写してから作る。
- 共有は使う人が画面で行う。

