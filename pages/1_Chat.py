import streamlit as st
from openai import OpenAI
import time

if not st.session_state.get('openai_api_key'): st.warning("🚨 Key를 먼저 입력하세요."); st.stop()
client = OpenAI(api_key=st.session_state['openai_api_key'])
MODEL = "gpt-5-mini" 
st.title("💬 Chat 페이지")
if "messages" not in st.session_state: st.session_state.messages = []

def clear_chat_history(): # 콜백 함수
    st.session_state.messages = []

st.button("🧹 Clear 버튼: 대화 내용 삭제", on_click=clear_chat_history) # on_click 사용 

for message in st.session_state.messages:
    with st.chat_message(message["role"]): st.markdown(message["content"])

if prompt := st.chat_input("질문을 입력하세요..."): 
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"): st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("응답 생성 중..."):
            # ... (LLM 호출 및 응답 처리 로직) ...
            pass