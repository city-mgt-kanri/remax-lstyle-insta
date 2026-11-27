# remax-lstyle-insta
Instagram（賃貸・入居希望者向け）の投稿用画像と台本。公開リポジトリのため、個人情報は入れない。

- `weeks/YYYY-MM-DD.json` … 週ごとの台本データ（7本）
- `build_images.py` … JSONから画像（1080×1350）とcaption.txtを生成
- `fonts/` … BIZ UDゴシック（SIL Open Font License 1.1）
- `images/` … 生成画像　`reports/` … 週次レポート
- `rules.md` / `topics.md` … ルールとネタ帳

使い方: `pip install pillow` → `python build_images.py weeks/2026-12-15.json`
