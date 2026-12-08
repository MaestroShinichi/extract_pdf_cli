# extract_pdf_cli

PDF ファイルから指定したページ範囲（開始ページ〜終了ページ）を抽出し、新しい PDF ファイルとして保存するシンプルな Python 製 CLI ツールです。

大きな資料から必要なページだけを切り出して共有・保存したいときに、ローカル環境で手軽に利用できます。

## 機能

* **`extract_pdf.py`**: 指定した開始ページから終了ページまで（1始まり・両端を含む）を抽出し、別ファイルへ書き出します。
* 出力先ディレクトリが存在しない場合は自動的に作成します。
* ページ範囲の指定ミス（総ページ数超過や開始・終了の逆転など）を事前にチェックします。

## 動作要件

* Python 3.8 以上
* [pypdf](https://pypi.org/project/pypdf/)

## セットアップ

リポジトリをクローンし、依存ライブラリをインストールします。

```bash
git clone https://github.com/MaestroShinichi/extract_pdf_cli.git
cd extract_pdf_cli

# 仮想環境を使う場合（推奨）
python3 -m venv .venv
source .venv/bin/activate

pip install pypdf
```

*(※ `requirements.txt` を配置する場合は `pip install -r requirements.txt` で導入可能です)*

## 使い方

```bash
python3 extract_pdf.py <入力PDFパス> <開始ページ> <終了ページ> <出力PDFパス>
```

* ページ番号は **1始まり** で指定します（例: 3〜5ページを指定すると、3・4・5ページ目の計3ページが抽出されます）。
* `-h` または `--help` オプションで引数の説明を確認できます。

### 実行例

**1. `document.pdf` の 2〜5 ページ目を抽出して `extracted.pdf` に保存する場合:**

```bash
python3 extract_pdf.py document.pdf 2 5 extracted.pdf
```

**2. 特定の1ページ（例: 10ページ目のみ）を抽出する場合:**

```bash
python3 extract_pdf.py document.pdf 10 10 page10.pdf
```

**3. 存在しないサブフォルダに出力する場合（フォルダは自動作成されます）:**

```bash
python3 extract_pdf.py input/manual.pdf 1 3 output/summary.pdf
```

## 注意事項

* 入力ファイルと出力ファイルに同じパスを指定すると元ファイルが上書きされるため、必ず別のファイル名・パスを指定してください。
* パスワード保護（暗号化）された PDF ファイルには対応していません。

## ライセンス

MIT License
