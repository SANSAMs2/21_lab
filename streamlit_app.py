import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="21차 Lab", layout="wide")
st.title("🚀 메인 페이지 - API Key 설정")

if 'openai_api_key' not in st.session_state: # Session State 초기화
    st.session_state['openai_api_key'] = ''

api_key_input = st.text_input(
    "OpenAI API Key를 입력하세요:",
    type="password",
    value=st.session_state['openai_api_key']
)

if api_key_input:
    st.session_state['openai_api_key'] = api_key_input
    st.success("✅ API Key가 저장되었습니다.")

@st.cache_data(show_spinner=False) # 캐싱 적용
def get_chatbot_response(prompt, client):
    if not client: return "오류: API Key를 먼저 입력해주세요."
    try:
        response = client.chat.completions.create(
            model="gpt-5-mini", 
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"API 호출 오류: {e}"