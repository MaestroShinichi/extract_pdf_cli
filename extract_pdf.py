import argparse
import os
import sys
from pypdf import PdfReader, PdfWriter


def extract_pages(input_path, start_page, end_page, output_path):
    # 入力ファイルの存在確認
    if not os.path.exists(input_path):
        print(
            f"エラー: 入力ファイル '{input_path}' が見つかりません。",
            file=sys.stderr,
        )
        sys.exit(1)

    try:
        reader = PdfReader(input_path)
        total_pages = len(reader.pages)

        # ページ番号の妥当性チェック
        if start_page < 1 or end_page > total_pages or start_page > end_page:
            print(
                f"エラー: ページ指定が不正です（全 {total_pages} ページ中、"
                f"{start_page} 〜 {end_page} ページが指定されました）。",
                file=sys.stderr,
            )
            sys.exit(1)

        writer = PdfWriter()

        # 人間が数えるページ番号(1始まり)をPythonのインデックス(0始まり)に変換して抽出
        for page_num in range(start_page - 1, end_page):
            writer.add_page(reader.pages[page_num])

        # 出力先のディレクトリが存在しない場合は自動作成
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # ファイル保存
        with open(output_path, "wb") as f:
            writer.write(f)

        print(
            f"完了: '{input_path}' の {start_page}〜{end_page} ページを "
            f"'{output_path}' に保存しました。"
        )

    except Exception as e:
        print(f"処理中にエラーが発生しました: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    # コマンドライン引数の定義
    parser = argparse.ArgumentParser(
        description="PDFから指定したページ範囲を抽出して保存します。"
    )
    parser.add_argument("input_path", help="1: 入力PDFファイル名（パス）")
    parser.add_argument(
        "start_page", type=int, help="2: 最初のページ番号（1始まり）"
    )
    parser.add_argument(
        "end_page", type=int, help="3: 最後のページ番号（1始まり）"
    )
    parser.add_argument("output_path", help="4: 出力PDFファイル名（パス）")

    args = parser.parse_args()

    extract_pages(
        args.input_path, args.start_page, args.end_page, args.output_path
    )