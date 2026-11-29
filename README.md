# jidou_nyuryoku

履歴書の情報を書いたテキストファイルを読み込み、テンプレートに自動で流し込むPythonのソフトです。

## 使い方

`data.txt`(個人情報のため非公開)を読み込み、`template.txt` に流し込みます。

`main.py` を実行すると、`output` フォルダに、履歴書の人物名のテキストファイルができます。

## 画面で使う(Streamlit版)

1. Streamlit を入れる(初回のみ)

```
pip install streamlit
```

2. `jidou_nyuryoku` フォルダに移動して起動する

```
cd jidou_nyuryoku
streamlit run app.py
```

3. ブラウザが開いたら、`data.txt` をドロップする
4. 「結果をダウンロード」を押すと、履歴書のテキストファイルを保存できる

止めるときは、ターミナルで Ctrl + C を押します。

## 試してみる

`sample_data.txt`(架空の人物のデータ)を画面にドロップすると、動きを確認できます。

自分のデータで使うときは、職歴の行の区切りを半角スペースにしてください。全角スペースだとエラーになります。