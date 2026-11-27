import streamlit as st
from main import make_resume

st.title('履歴書　自動入力')
uploaded = st.file_uploader('data.txtをここにドロップ', type ='txt')
if uploaded:
    text = uploaded.read().decode('utf-8')
    name, result = make_resume(text)
    st.text(result)
    st.download_button('結果をダウンロード', result, file_name=name + '.txt')
