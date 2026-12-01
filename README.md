# 科学的に怒られない魔法入門 / Magical Sciences

魔法を、既知の物理法則に魔力場を一つ加えた体系として記述する研究リポジトリ。
公理・定義・仮説・導出を Quarto の書籍として管理する。

- 構想（青写真）: [docs/blueprint/magical_sciences_plan.md](docs/blueprint/magical_sciences_plan.md)
- 文体規約: [STYLE.md](STYLE.md)

## ビルド

必要なもの: [Quarto](https://quarto.org/)、Python 3.11 以上。

```sh
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt   # Windows
# .venv/bin/python -m pip install -r requirements.txt     # macOS / Linux

quarto preview   # ローカルサーバーで表示。保存すると自動更新
quarto render    # _book/ に HTML を出力
```

Microsoft Store 版の Python を使う場合は、`QUARTO_PYTHON` に `.venv` の python を指定する。

Python のコードを含む章の実行結果は `_freeze/` に保存され、コミットされる。
GitHub Actions はこの結果を使って Python なしでビルドし、GitHub Pages に公開する。
コードを書き換えたら、ローカルで `quarto render` してから `_freeze/` ごとコミットする。

## 文体チェック

```sh
tools/style_lint.sh
```
