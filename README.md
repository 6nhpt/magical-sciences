<p align="center">
  <img src="assets/banner.svg" alt="科学的に怒られない魔法入門 / Magical Sciences" width="100%">
</p>

# 科学的に怒られない魔法入門

魔法を、既知の物理法則に魔力場を一つ加えた体系として記述する研究リポジトリ。
公理・定義・仮説・導出を Quarto の書籍として管理し、GitHub Pages で公開している。

**文書:** https://6nhpt.github.io/magical-sciences/

## 内容

| 部 | 内容 | 状態 |
|---|---|---|
| 基礎 | 記述規約、公理、定義と単位 | 初稿 |
| 魔力の物理学 | 場の方程式、静的な場、エネルギー、物質との相互作用 | 初稿 |
| 古典魔法の再解釈 | 属性。続いて魔法陣、杖、詠唱、箒、魔石、結界 | 属性のみ初稿 |
| 魔法工学 / 現代応用魔法学 / 魔法社会工学 | 回路、家庭用機器、魔力供給網など | 未着手 |

現在の作業モデルでは、魔力場を質量を持つベクトル場（Proca 型）とし、真空中の到達長を 300 m に置いている。
各命題には `AXIOM`、`HYPOTHESIS`、`DERIVED` などのステータスを付け、確度を区別する。

## ディレクトリ

| パス | 内容 |
|---|---|
| `00_foundations/` | 記述規約、公理、定義と単位、未解決問題 |
| `01_fundamental_physics/` | 魔力場の方程式とその帰結 |
| `02_phenomena/` | 古典魔法の再解釈 |
| `07_research/simulations/` | 数値検算のスクリプト |
| `docs/blueprint/` | 構想段階の計画書 |
| `STYLE.md` | 文体規約 |

## ビルド

必要なもの: [Quarto](https://quarto.org/)、Python 3.11 以上。

```sh
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt   # Windows
# .venv/bin/python -m pip install -r requirements.txt     # macOS / Linux

quarto preview   # ローカルサーバーで表示。保存すると自動更新
quarto render    # _book/ に HTML を出力
```

Microsoft Store 版の Python を使う場合は、環境変数 `QUARTO_PYTHON` に `.venv` の python を指定する。

Python のコードを含む章の実行結果は `_freeze/` に保存してコミットする。
GitHub Actions はこの結果を使って Python なしでビルドし、GitHub Pages に公開する。
コードを書き換えたら、ローカルで `quarto render` を実行してから `_freeze/` ごとコミットする。

## 検査

```sh
tools/style_lint.sh                                    # 文体規約の禁止表現
.venv/Scripts/python 07_research/simulations/verify_static.py   # 静的な場の数値検算
```
