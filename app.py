import streamlit as st
from main import make_resume

st.title('履歴書　自動入力')
st.write('テキストのデータを、履歴書の書式に自動で流し込むデモです。')
st.write('① サンプルデータをダウンロード → ② 下の欄にドロップ')
st.write('※公開デモなので、本物の個人情報は入れないでください。')

with open('sample_data.txt', encoding='utf-8') as f:
    st.download_button('サンプルデータをダウンロード', f.read(), file_name='sample_data.txt')

uploaded = st.file_uploader('テキストファイル(.txt)をここにドロップ', type='txt')
if uploaded:
    text = uploaded.read().decode('utf-8')
    name, result = make_resume(text)
    st.text(result)
    st.download_button('結果をダウンロード', result, file_name=name + '.txt')
